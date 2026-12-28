#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Selftest for 2026-12-27 lane-preflight UTF-8 decode + board atomic concurrency fix.

- Does NOT acquire lane.lock, write bus rows, or touch real coordination-board.json / queue / src.
- Cleans its own temporary directory under .hermes/tmp (low-privilege, no elevation prompts).
"""
from __future__ import annotations

import ast
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFLIGHT_PATH = ROOT / "scripts" / "lane-preflight.py"
BOARD_PATH = ROOT / "scripts" / "build-coordination-board.py"

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_ast_all_subprocess_run_utf8() -> dict:
    tree = ast.parse(PREFLIGHT_PATH.read_text(encoding="utf-8"))
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "subprocess" and node.func.attr == "run":
                kw = {k.arg: k.value for k in node.keywords if k.arg}
                enc = kw.get("encoding")
                err = kw.get("errors")
                enc_val = isinstance(enc, ast.Constant) and enc.value == "utf-8"
                err_val = isinstance(err, ast.Constant) and err.value == "replace"
                found.append({"line": node.lineno, "encoding_ok": enc_val, "errors_ok": err_val})
    bad = [f for f in found if not (f["encoding_ok"] and f["errors_ok"])]
    assert len(found) >= 1 and not bad, f"non-UTF-8 subprocess.run calls remain: {bad}"
    return {"subprocess_run_sites_checked": len(found), "all_utf8_replace": True}


def test_utf8_child_decode_and_gbK_counterproof(pf) -> dict:
    msg = "coordination board build failed: PermissionError: [WinError 32] 另一个程序正在使用此文件，进程无法访问。"
    code = f"import sys; sys.stderr.reconfigure(encoding='utf-8'); sys.stderr.write({msg!r} + '\\n'); sys.exit(1)"
    r = pf.run_utf8([sys.executable, "-c", code], cwd=str(ROOT), timeout=30)
    assert r.returncode == 1, r.returncode
    assert msg in r.stderr, f"stderr lost or garbled: {r.stderr!r}"
    assert pf.compact_tail(r.stderr) in r.stderr and "另一个程序正在使用此文件" in pf.compact_tail(r.stderr)
    # Prove legacy bare text=True (default GBK on Windows) would choke on these exact UTF-8 bytes:
    raw = r.stderr.encode("utf-8")
    legacy_failed = False
    try:
        raw.decode("gbk")
    except UnicodeDecodeError:
        legacy_failed = True
    assert legacy_failed, "expected Chinese UTF-8 stderr to fail strict GBK decode"
    return {"utf8_decoded_ok": True, "legacy_gbk_decode_raises": True, "stderr_sample": pf.compact_tail(r.stderr, 120)}


def test_concurrent_builders_and_reader() -> dict:
    tmp_dir = ROOT / ".hermes" / "tmp" / f"selftest-board-{os.getpid()}-{int(time.time())}"
    tmp_dir.mkdir(parents=True, exist_ok=False)
    out = tmp_dir / "board.json"
    out.write_text('{"seed": true}\n', encoding="utf-8")
    stop = threading.Event()
    read_errors = []

    def read_once_with_os_lock_retry():
        # Torn content (JSONDecodeError) must fail IMMEDIATELY. On Windows, os.replace can briefly
        # block open() with PermissionError/SharingViolation for a few ms; only transient OS lock
        # errors get a bounded retry budget.
        last_os_err = None
        for _ in range(25):
            try:
                txt = out.read_text(encoding="utf-8")
            except (PermissionError, FileNotFoundError) as e:
                last_os_err = e
                time.sleep(0.01)
                continue
            if txt:
                json.loads(txt)  # JSONDecodeError propagates immediately (atomicity violation)
            return True
        raise AssertionError(f"persistent OS lock beyond 250ms budget: {last_os_err}")

    def reader_loop():
        # Continuously open/read the target file during os.replace to simulate concurrent readers
        while not stop.is_set():
            try:
                read_once_with_os_lock_retry()
            except Exception as e:
                read_errors.append(f"{type(e).__name__}: {e}")
            time.sleep(0.01)

    t = threading.Thread(target=reader_loop, daemon=True)
    t.start()
    procs = []
    try:
        for _ in range(12):
            procs.append(subprocess.Popen(
                [sys.executable, str(BOARD_PATH), "--repo", str(ROOT), "--date", "2026-12-27", "--output", str(out)],
                cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                encoding="utf-8", errors="replace",
            ))
        results = []
        for p in procs:
            so, se = p.communicate(timeout=120)
            results.append((p.returncode, se))
        stop.set()
        t.join(timeout=5)
        failed = [(rc, se[-300:]) for rc, se in results if rc != 0]
        assert not failed, f"concurrent builder failures: {failed}"
        assert not read_errors, f"reader saw torn/missing file: {read_errors[:3]}"
        read_once_with_os_lock_retry()
        final_board = json.loads(out.read_text(encoding="utf-8"))
        assert final_board.get("schema_version") == 1 and isinstance(final_board.get("tasks"), list)
        leftovers = [f for f in os.listdir(tmp_dir) if f.endswith(".tmp")]
        assert not leftovers, f"leftover temp files: {leftovers}"
        return {"concurrent_processes": 12, "exit0_count": len(results), "reader_errors": len(read_errors), "leftover_tmp": len(leftovers)}
    finally:
        stop.set()
        t.join(timeout=5)
        for _ in range(5):
            try:
                shutil.rmtree(tmp_dir)
                break
            except OSError:
                time.sleep(0.2)
    assert not tmp_dir.exists(), f"selftest temp dir not cleaned: {tmp_dir}"


def main() -> int:
    pf = load_module(PREFLIGHT_PATH, "lane_preflight_selftest")
    results = {
        "ast_utf8_check": test_ast_all_subprocess_run_utf8(),
        "utf8_decode_check": test_utf8_child_decode_and_gbK_counterproof(pf),
        "concurrency_stress": test_concurrent_builders_and_reader(),
    }
    print(json.dumps({"ok": True, "selftest": "selftest-lane-board-preflight", "results": results}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
