#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate and update the five live DSH lane prompts through schedule/view + schedule/edit.

Default mode is read-only preparation. --apply changes prompt only; it never writes the
DSH schedule store directly and never triggers a lane. Credentials are read only from a
workspace-local copy supplied by --credentials.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import hmac
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "docs" / "assets" / "2026-12-25"
START = "<!-- DSH_INLINE_START -->"
END = "<!-- DSH_INLINE_END -->"
LANES = [
    ("ZP-k3-review", "schedule-a06b8b25-9676-46b2-8c75-1c6e2ff0423e", "harness-independent-review-20261120.md"),
    ("ZP-cron-watchdog", "schedule-2d434142-0b91-4692-88ba-662879f7153e", "harness-cron-watchdog-20261225.md"),
    ("ZP-daily-content", "schedule-9a8c0290-8fa1-41cf-92c0-494444eebd0a", "harness-daily-growth-20261120.md"),
    ("ZP-weekly-meta", "schedule-8596c619-64b0-4cdc-a78b-d933c4a92c62", "harness-weekly-monthly-review-20261120.md"),
    ("ZP-blog-deepfix", "schedule-ac2b45a5-94ec-47c4-ac84-3b225b691f33", "harness-blog-single-fix-20261120.md"),
]
COMMON_REQUIRED = [
    "scripts\\lane-bus.cmd start --lane ",
    "scripts\\lane-bus.cmd finish --lane ",
    "2026-12-20-three-site-money-word-review-and-next-flywheel-strategy.md",
    "2026-12-24-three-site-money-word-review-and-recursive-flywheel-strategy.md",
    "2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md",
    "deliverables-",
    "host-lane-finalize.py",
    "fixed_set_summary",
    "ANALYSIS_ONLY_NOT_EXECUTION_APPROVAL",
    "Disabled",
]
FORBIDDEN_INLINE = ["23:47", "每周合格询盘数为主指标", "Task Scheduler 觸發"]
MUTABLE_REVISION_FIELDS = {"prompt", "updatedAt", "involvedSessionIds"}


def now_iso() -> str:
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def dump(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_prompts() -> dict[str, dict]:
    result: dict[str, dict] = {}
    lane_names = {x[0] for x in LANES}
    for lane, schedule_id, filename in LANES:
        path = ROOT / ".hermes" / "cron-prompts" / filename
        text = path.read_text(encoding="utf-8")
        assert text.count(START) == 1 and text.count(END) == 1, f"{filename}: marker count"
        prompt = text.split(START, 1)[1].split(END, 1)[0].strip()
        assert prompt.startswith(f"你是 `{lane}`"), f"{lane}: wrong opening"
        assert prompt.count("`") % 2 == 0, f"{lane}: unclosed backtick"
        assert len(prompt) < 12000, f"{lane}: prompt too large"
        for token in COMMON_REQUIRED:
            assert token in prompt, f"{lane}: missing {token}"
        assert "合格询盘" in prompt or "合格詢盤" in prompt, f"{lane}: missing qualified-inquiry chain"
        assert "CTA 点击不" in prompt or "CTA 點擊不" in prompt, f"{lane}: missing CTA truth boundary"
        for token in FORBIDDEN_INLINE:
            assert token not in prompt, f"{lane}: stale token {token}"
        mentioned = set(re.findall(r"ZP-(?:daily-content|weekly-meta|blog-deepfix|k3-review|cron-watchdog)", prompt))
        assert mentioned == {lane}, f"{lane}: cross-lane tokens {sorted(mentioned)}"
        result[lane] = {
            "schedule_id": schedule_id,
            "source": str(path.relative_to(ROOT)).replace("\\", "/"),
            "sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
            "characters": len(prompt),
            "prompt": prompt,
        }
    assert set(result) == lane_names and len(result) == 5
    return result


def b64u(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def unb64u(value: str) -> bytes:
    return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))


def read_secret(path: Path) -> bytes:
    text = path.read_text(encoding="utf-8")
    match = re.search(
        r"client-connection/browser-session:\s*\n(?:\s+.*\n)*?\s+secret:\s*['\"]?([^'\"\s]+)",
        text,
    )
    if not match:
        raise RuntimeError("workspace credential copy lacks client-connection/browser-session secret")
    return unb64u(match.group(1))


def cookie_for(secret: bytes, authority: str) -> str:
    name = "dsh-auth-" + b64u(hashlib.sha256(authority.encode()).digest())
    now = int(time.time() * 1000)
    payload = {
        "version": 1,
        "deviceKind": "desktop",
        "nonce": b64u(os.urandom(16)),
        "authority": authority,
        "issuedAt": now,
        "expiresAt": now + 3600_000,
    }
    body = b64u(json.dumps(payload, separators=(",", ":")).encode())
    signature = b64u(hmac.new(secret, body.encode(), hashlib.sha256).digest())
    return f"{name}=v1.{body}.{signature}"


class Rpc:
    def __init__(self, authority: str, secret: bytes):
        self.authority = authority
        self.cookie = cookie_for(secret, authority)

    def call(self, endpoint: str, args: dict, timeout: int = 30) -> dict:
        message = {
            "type": "client-request",
            "rpcId": str(uuid.uuid4()),
            "method": endpoint,
            "payload": {"args": args},
        }
        request = urllib.request.Request(
            f"http://{self.authority}/api/{endpoint}",
            data=json.dumps(message).encode(),
            method="POST",
            headers={"Content-Type": "application/json", "Cookie": self.cookie, "Host": self.authority},
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                envelope = json.loads(response.read().decode())
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")[:500]
            raise RuntimeError(f"{endpoint} HTTP {error.code}: {detail}") from error
        result = envelope.get("result", {})
        if not result.get("ok"):
            raise RuntimeError(f"{endpoint} rejected: {json.dumps(result, ensure_ascii=False)[:800]}")
        value = result.get("value")
        if not isinstance(value, dict):
            raise RuntimeError(f"{endpoint}: non-object result")
        return value


def candidate_authorities() -> list[str]:
    task = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, check=True)
    rows = list(csv.reader(task.stdout.decode("utf-8", "replace").splitlines()))
    pids = {
        row[1] for row in rows
        if len(row) > 1 and ("deepseek" in row[0].lower() or "harness" in row[0].lower())
    }
    netstat = subprocess.run(["netstat", "-ano"], capture_output=True, check=True)
    found: list[str] = []
    for line in netstat.stdout.decode("utf-8", "replace").splitlines():
        parts = line.split()
        if len(parts) >= 5 and parts[0] == "TCP" and parts[3] == "LISTENING" and parts[4] in pids:
            address = parts[1]
            if address.startswith("127.0.0.1:"):
                found.append(address)
    saved = ROOT / ".hermes" / "tmp" / "dsh_rpc_auth.json"
    if saved.exists():
        try:
            authority = json.loads(saved.read_text(encoding="utf-8")).get("authority")
            if authority in found:
                found.remove(authority)
                found.insert(0, authority)
        except (ValueError, AttributeError):
            pass
    return list(dict.fromkeys(found))


def connect(secret: bytes, requested: str | None, first_id: str) -> Rpc:
    candidates = [requested] if requested else candidate_authorities()
    if not candidates:
        raise RuntimeError("no DeepSeek Harness loopback listener found")
    errors = []
    for authority in candidates:
        rpc = Rpc(authority, secret)
        try:
            viewed = rpc.call("schedule/view", {"request": {"id": first_id}})
            if viewed.get("id") == first_id:
                return rpc
            errors.append(f"{authority}: schedule_not_found")
        except Exception as error:
            errors.append(f"{authority}: {str(error)[:240]}")
    raise RuntimeError("unable to connect to DSH schedule RPC: " + " | ".join(errors))


def stable_fields(entry: dict) -> dict:
    return {key: value for key, value in entry.items() if key not in MUTABLE_REVISION_FIELDS}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="update live prompt only through official schedule/edit RPC")
    parser.add_argument("--authority", help="loopback host:port; default discovers the Harness listener")
    parser.add_argument(
        "--credentials",
        type=Path,
        default=ROOT / ".tmp" / "dsh-prompt-update-20261225" / ".credentials.yaml",
        help="workspace-local credential copy; never printed or included in evidence",
    )
    parser.add_argument("--evidence-dir", type=Path, default=EVIDENCE,
                        help="证据输出目录 (指定独立目录防覆盖历史 before 快照)")
    args = parser.parse_args()

    evidence_dir = args.evidence_dir
    prompts = load_prompts()
    plan = {
        "generated_at": now_iso(),
        "mode": "APPLY" if args.apply else "PREPARE_ONLY",
        "method": "official schedule/view -> schedule/edit(prompt only) -> schedule/view",
        "manual_trigger": False,
        "direct_schedule_store_write": False,
        "lanes": prompts,
    }
    dump(evidence_dir / "dsh-lane-prompt-update-plan.json", plan)
    print(f"PREPARE PASS: {len(prompts)} inline prompts validated")
    for lane, item in prompts.items():
        print(f"  {lane}: {item['characters']} chars sha256={item['sha256'][:12]}")
    if not args.apply:
        return 0
    if not args.credentials.is_file():
        raise RuntimeError(f"missing workspace credential copy: {args.credentials}")

    secret = read_secret(args.credentials)
    rpc = connect(secret, args.authority, LANES[0][1])
    print(f"CONNECTED: {rpc.authority}")
    before: dict[str, dict] = {}
    after: dict[str, dict] = {}
    try:
        for lane, schedule_id, _ in LANES:
            entry = rpc.call("schedule/view", {"request": {"id": schedule_id}})
            assert entry.get("id") == schedule_id, f"{lane}: view miss"
            assert entry.get("status") == "active", f"{lane}: not active"
            target = entry.get("target", {})
            create = target.get("create", {})
            assert create.get("cwd", "").lower() == str(ROOT).lower(), f"{lane}: wrong cwd"
            before[lane] = entry
        dump(evidence_dir / "dsh-lane-prompt-before.json", {"generated_at": now_iso(), "authority": rpc.authority, "entries": before})

        for lane, schedule_id, _ in LANES:
            previous = before[lane]
            edited = rpc.call("schedule/edit", {"request": {
                "id": schedule_id,
                "action": "update",
                "expectedUpdatedAt": previous.get("updatedAt"),
                "patch": {"prompt": prompts[lane]["prompt"]},
            }})
            assert edited.get("id") == schedule_id, f"{lane}: edit failed: {edited}"
            verified = rpc.call("schedule/view", {"request": {"id": schedule_id}})
            assert verified.get("prompt") == prompts[lane]["prompt"], f"{lane}: prompt mismatch after edit"
            assert stable_fields(verified) == stable_fields(previous), f"{lane}: non-prompt field changed"
            assert verified.get("lastDelivery") == previous.get("lastDelivery"), f"{lane}: delivery changed"
            after[lane] = verified
            print(f"UPDATED + VERIFIED: {lane}")
    finally:
        if before:
            dump(evidence_dir / "dsh-lane-prompt-before.json", {"generated_at": now_iso(), "authority": rpc.authority, "entries": before})
        dump(evidence_dir / "dsh-lane-prompt-update-verification.json", {
            "generated_at": now_iso(),
            "authority": rpc.authority,
            "verified_count": len(after),
            "all_five_verified": len(after) == 5,
            "prompt_only_verified": len(after) == 5,
            "schedule_and_target_unchanged": len(after) == 5,
            "last_delivery_unchanged": len(after) == 5,
            "manual_trigger": False,
            "entries": after,
        })
    print("APPLY PASS: all five live prompts updated; schedules/targets/deliveries unchanged")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)
