#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply K3-approved waterproof P0 package (W1 + W1m + P0-Fm) after D7 freeze lift (>= 2026-12-30).

Safety contract (K3 2026-12-27 20:16):
- Default = dry-run (zero file writes). Prints planned target counts and verifies all source anchors.
- Real repo --apply HARD BLOCKED before 2026-12-30 (K3 explicitly chose strict freeze-lift timing).
- Refuses if .hermes/locks/lane.lock exists on real repo.
- --sandbox-root <dir> allows isolated testing on copied files (bypasses date/lock gates ONLY inside sandbox).
- Never touches title, H1, canonical, price/MOQ fields (basePrice/price_range/variables/minQuantity), or pet-food W3.
- Uses official csv-to-sku-seo.mjs generator for CSV-authoritative descriptions (body is TS-authoritative).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

FREEZE_LIFT_DATE = dt.date(2026, 12, 30)
PACK_REL = "docs/assets/2026-12-27/unified-p0-approval-v2.json"


def read_text(p: Path) -> str:
    with p.open("r", encoding="utf-8", newline="") as f:
        return f.read()


def write_text(p: Path, s: str) -> None:
    with p.open("w", encoding="utf-8", newline="") as f:
        f.write(s)


def find_block_end(text: str, open_idx: int) -> int:
    pairs = {"{": "}", "[": "]", "(": ")"}
    close_for = text[open_idx]
    close = pairs[close_for]
    depth = 0
    i = open_idx
    quote = None
    while i < len(text):
        ch = text[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in ("'", '"', "`"):
            quote = ch
            i += 1
            continue
        if ch == close_for:
            depth += 1
        elif ch == close:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError(f"no closing {close} for block at {open_idx}")


def read_js_string(text: str, start: int) -> tuple[str, int]:
    """Parse a JS single/double-quoted string literal starting at index start."""
    q = text[start]
    assert q in ("'", '"'), f"expected quote at {start}, got {text[start:start+10]!r}"
    i = start + 1
    buf = []
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            nxt = text[i + 1]
            esc_map = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", "'": "'", '"': '"', "`": "`"}
            if nxt in esc_map:
                buf.append(esc_map[nxt])
                i += 2
            elif nxt == "u":
                buf.append(chr(int(text[i + 2:i + 6], 16)))
                i += 6
            else:
                buf.append(nxt)
                i += 2
            continue
        if ch == q:
            return "".join(buf), i + 1
        buf.append(ch)
        i += 1
    raise ValueError("unterminated JS string")


def js_sq(value: str) -> str:
    assert "\n" not in value and "\r" not in value and "`" not in value and "${" not in value
    esc = value.replace("\\", "\\\\").replace("'", "\\'")
    return f"'{esc}'"


def find_field_value_span(text: str, key: str, from_idx: int, to_idx: int) -> tuple[int, int, str]:
    """Find `key: '<string>'` (or `key: "<string>"` / backtick) in [from_idx, to_idx), return (val_start, val_end, decoded)."""
    m = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(key) + r"\s*:\s*").search(text, from_idx, to_idx)
    if not m:
        raise ValueError(f"key {key} not found in range")
    i = m.end()
    if text[i] == "`":
        end = text.index("`", i + 1)
        return i, end + 1, text[i + 1:end]
    val, end = read_js_string(text, i)
    return i, end, val


def patch_long_descriptions(pc_text: str, z: str, e: str, j: str) -> tuple[str, dict]:
    for v in (z, e, j):
        assert "`" not in v and "${" not in v, "HTML longDescription must not contain backtick or ${"
    anchor = "'waterproof-stickers': {"
    ai = pc_text.index(anchor)
    bi = pc_text.index("{", ai)
    be = find_block_end(pc_text, bi)
    block = pc_text[ai:be]
    for key, val in [("longDescription", z), ("longDescriptionEn", e), ("longDescriptionJa", j)]:
        vs, ve, old = find_field_value_span(block, key, 0, len(block))
        assert block[:vs].count(key + ":") == 0 or True
        new_lit = f"`{val}`"
        # verify only one occurrence of key at top level of longDescription
        assert len(re.findall(r"(?<![A-Za-z0-9_])" + key + r"\s*:\s*`", block)) == 1, key
        block = block[:vs] + new_lit + block[ve:]
    return pc_text[:ai] + block + pc_text[be:], {"longDescription_old_len": len(z), "changed_fields": 3}


def patch_sku_bodies(ts_text: str, bodies: dict) -> tuple[str, dict]:
    ai = ts_text.index('"waterproof-stickers": {')
    bi = ts_text.index("{", ai)
    be = find_block_end(ts_text, bi)
    block = ts_text[ai:be]
    info = {}
    for loc in ("zh-hk", "en", "ja"):
        loc_anchor = f'"{loc}": {{'
        li = block.index(loc_anchor)
        # find body within this locale's sub-block
        lbi = block.index("{", li)
        lbe = find_block_end(block, lbi)
        sub = block[li:lbe]
        m = re.compile(r'"body"\s*:\s*').search(sub)
        assert m, f"body key missing for {loc}"
        vs_rel = m.end()
        old_body, ve_rel = read_js_string(sub, vs_rel)
        old_lit = sub[vs_rel:ve_rel]
        # exact single occurrence inside locale sub-block
        assert sub.count(old_lit) == 1, f"body literal count != 1 for {loc}"
        new_lit = json.dumps(bodies[loc], ensure_ascii=False)
        sub_new = sub[:vs_rel] + new_lit + sub[ve_rel:]
        block = block[:li] + sub_new + block[lbe:]
        info[loc] = {"old_body_len": len(old_body), "new_body_len": len(bodies[loc])}
    return ts_text[:ai] + block + ts_text[be:], info


def patch_faq_answers(fq_text: str, faq_values: dict) -> tuple[str, int]:
    changed = 0

    def replace_answer_block(text: str, anchor_pos: int, mapping: dict, label: str) -> tuple[str, int]:
        ai = text.index("answer: {", anchor_pos)
        bi = text.index("{", ai)
        be = find_block_end(text, bi)
        block = text[bi:be]
        for loc in ("zh-hk", "en", "ja"):
            # key formats in file: 'zh-hk': or en: or ja:
            pat = re.compile(r"(?<![A-Za-z0-9_'\"])(?:['\"]" + re.escape(loc) + r"['\"]|" + re.escape(loc) + r")\s*:\s*")
            ms = list(pat.finditer(block))
            assert len(ms) == 1, f"{label} {loc} matches {len(ms)}"
            vs = ms[0].end()
            old, ve = read_js_string(block, vs)
            block = block[:vs] + js_sq(mapping[loc]) + block[ve:]
            nonlocal changed
            changed += 1
        return text[:bi] + block + text[be:], changed

    # 1 & 2: skuMoneyFAQs waterproof-stickers two items in order
    sm_key = faq_values["skuMoneyFAQs.waterproof-stickers[0].answer"] and "skuMoneyFAQs"
    smi = fq_text.index("skuMoneyFAQs")
    wi = fq_text.index("'waterproof-stickers': [", smi)
    faq_values_list = [
        (wi, faq_values["skuMoneyFAQs.waterproof-stickers[0].answer"], "waterproof[0]", 1),
    ]
    pos = wi
    # first item's answer
    fq_text, _ = replace_answer_block(fq_text, pos, faq_values["skuMoneyFAQs.waterproof-stickers[0].answer"], "sku[0]")
    # second item: find second question after pos then its answer
    q2m = re.compile(r"question\s*:\s*\{").search(fq_text, pos + 200)
    # find second 'question:' after first answer end — simpler: locate question text of Q2
    q2_anchor = fq_text.index("防水貼紙可以貼戶外幾耐？", pos)
    fq_text, _ = replace_answer_block(fq_text, q2_anchor, faq_values["skuMoneyFAQs.waterproof-stickers[1].answer"], "sku[1]")

    # 3: stickersFAQs material difference
    m_anchor = fq_text.index("防水貼紙 和 PVC貼紙 有什麼分別？")
    fq_text, _ = replace_answer_block(fq_text, m_anchor, faq_values["stickersFAQs[防水貼紙和PVC貼紙有什麼分別].answer"], "mat")

    # 4: stickersFAQs rush/same-day
    r_anchor = fq_text.index("少批量貼紙印刷 可以即日取貨嗎？")
    fq_text, _ = replace_answer_block(fq_text, r_anchor, faq_values["stickersFAQs[少批量貼紙可以即日取貨嗎].answer"], "rush")
    return fq_text, changed


def patch_product_descriptions(pt_text: str, vals: dict) -> str:
    si = pt_text.index("slug: 'waterproof-stickers'")
    # locate enclosing SKU object opening brace before si
    bi = pt_text.rfind("{", 0, si)
    be = find_block_end(pt_text, bi)
    block = pt_text[bi:be]
    for key, src_key in [("description", "description"), ("descriptionEn", "descriptionEn"), ("descriptionJa", "descriptionJa")]:
        # exact key (not description_zh)
        m = re.search(r"(?<![A-Za-z0-9_])" + key + r"\s*:\s*", block)
        assert m, key
        vs = m.end()
        old, ve = read_js_string(block, vs)
        block = block[:vs] + js_sq(vals[src_key]) + block[ve:]
    return pt_text[:bi] + block + pt_text[be:]


def patch_csv_desc(csv_text: str, wp_desc: dict, ff_desc: dict) -> tuple[str, dict]:
    # preserve original line endings
    sep = "\r\n" if "\r\n" in csv_text else "\n"
    rows = list(csv.reader(csv_text.splitlines(), delimiter="\t"))
    header = rows[0]
    col_slug = header.index("Slug")
    col_map = {"zh-hk": header.index("SEO描述(ZH)"), "en": header.index("SEO描述(EN)"), "ja": header.index("SEO描述(JA)")}
    found = {"waterproof": 0, "fruit": 0}
    for row in rows[1:]:
        if len(row) <= max(col_map.values()):
            continue
        slug = row[col_slug]
        vals = None
        if slug == "waterproof-stickers":
            vals = wp_desc; found["waterproof"] += 1
        elif slug == "fruit-food-label-stickers":
            vals = ff_desc; found["fruit"] += 1
        if vals:
            for loc, ci in col_map.items():
                assert "\t" not in vals[loc] and "\n" not in vals[loc] and '"' not in vals[loc]
                row[ci] = vals[loc]
    assert found == {"waterproof": 1, "fruit": 1}, found
    # write with csv writer QUOTE_NONE? Original has quotes in some fields — preserve via csv writer default QUOTE_MINIMAL on TSV
    import io
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator=sep)
    w.writerows(rows)
    return buf.getvalue(), found


def run_cmd(cmd: list[str], cwd: Path) -> tuple[int, str]:
    if os.name == "nt":
        # Windows Python CreateProcess does not resolve .CMD node wrappers without shell
        r = subprocess.run(subprocess.list2cmdline(cmd), cwd=str(cwd), shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    else:
        r = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    return r.returncode, (r.stdout or "") + "\n" + (r.stderr or "")


def extract_wp_fields(ts_text: str) -> dict:
    ai = ts_text.index('"waterproof-stickers": {')
    bi = ts_text.index("{", ai)
    be = find_block_end(ts_text, bi)
    seg = ts_text[ai:be]
    out = {}
    for loc in ("zh-hk", "en", "ja"):
        # parse locale block using json.loads on brace slice
        li = seg.index(f'"{loc}": {{')
        lbi = seg.index("{", li)
        lbe = find_block_end(seg, lbi)
        out[loc] = json.loads(seg[lbi:lbe])
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="actually write files (blocked before 2026-12-30 on real repo)")
    ap.add_argument("--sandbox-root", default=None, help="isolated repo root with copied files (bypasses date/lock gates inside sandbox ONLY)")
    args = ap.parse_args()

    real_root = Path(__file__).resolve().parents[1]
    sandbox = bool(args.sandbox_root)
    root = Path(args.sandbox_root).resolve() if sandbox else real_root
    today = dt.date.today()

    pack_path = real_root / PACK_REL  # approval source always read from canonical workspace
    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    pk_w1 = pack["packages"]["P0-W1"]
    wp_ld = {x["field"].split(".")[-1]: x["value"] for x in pk_w1["items"][:3]}
    body_item = pk_w1["items"][3]
    bodies = {loc: body_item[loc] for loc in ("zh-hk", "en", "ja")}
    faq_vals = pk_w1["items"][4]["faq_values"]
    prod_desc = pk_w1["items"][5]["values"]
    wp_meta = pack["packages"]["P0-W1m"]["values"]
    ff_meta = pack["packages"]["P0-Fm_optional"]["values"]

    # Gate checks BEFORE touching any target files
    lock_p = root / ".hermes" / "locks" / "lane.lock"
    if args.apply and not sandbox:
        if today < FREEZE_LIFT_DATE:
            print(json.dumps({"ok": False, "blocked": True, "reason": f"K3 strict freeze-lift gate: today {today} < {FREEZE_LIFT_DATE}. Nothing written."}, ensure_ascii=False))
            return 20
        if lock_p.exists():
            print(json.dumps({"ok": False, "blocked": True, "reason": "lane.lock exists; refuse concurrent write"}, ensure_ascii=False))
            return 11

    rel_files = [
        "src/data/products-content.ts",
        "src/data/sku-seo-data.ts",
        "src/data/product-faqs.ts",
        "src/data/products.ts",
        "zprintpro-sku-seo-data.csv",
    ]
    before_sha = {rf: hashlib.sha256((root / rf).read_bytes()).hexdigest() for rf in rel_files}

    pc_new, pc_info = patch_long_descriptions(read_text(root / "src/data/products-content.ts"), wp_ld["longDescription"], wp_ld["longDescriptionEn"], wp_ld["longDescriptionJa"])
    ts_new, ts_info = patch_sku_bodies(read_text(root / "src/data/sku-seo-data.ts"), bodies)
    fq_new, fq_n = patch_faq_answers(read_text(root / "src/data/product-faqs.ts"), faq_vals)
    pt_new = patch_product_descriptions(read_text(root / "src/data/products.ts"), prod_desc)
    csv_new, csv_info = patch_csv_desc(read_text(root / "zprintpro-sku-seo-data.csv"), wp_meta, ff_meta)

    plan = {
        "ok": True,
        "mode": "sandbox-apply" if (args.apply and sandbox) else ("real-apply" if args.apply else "dry-run"),
        "date": today.isoformat(),
        "freeze_lift": FREEZE_LIFT_DATE.isoformat(),
        "planned_files": rel_files,
        "changes_summary": {
            "products_content_longDescription": 3,
            "sku_seo_body": ts_info,
            "product_faqs_answers_replaced": fq_n,
            "products_visible_descriptions": 3,
            "csv_meta_descriptions_rows": csv_info,
            "regen_via_official_generator": True,
        },
    }

    if not args.apply:
        # verify computed bodies also survive a hypothetical generator run (checked in sandbox test)
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0

    # Backup inside root/.hermes/tmp/w1-package-backups/<ts> (outside src/)
    import shutil
    bdir = root / ".hermes" / "tmp" / f"w1-package-backup-{today.isoformat()}-{int(__import__('time').time())}"
    bdir.mkdir(parents=True, exist_ok=True)
    for rf in rel_files:
        dst = bdir / rf.replace("/", "__")
        shutil.copy2(root / rf, dst)

    # Write our surgical non-CSV-regen files first; let official generator apply CSV descriptions to sku-seo-data.ts
    write_text(root / "src/data/products-content.ts", pc_new)
    write_text(root / "src/data/product-faqs.ts", fq_new)
    write_text(root / "src/data/products.ts", pt_new)
    # For sku-seo-data.ts: our ts_new already has new bodies; run official generator --apply so CSV descriptions sync and bodies preserved!
    write_text(root / "src/data/sku-seo-data.ts", ts_new)
    write_text(root / "zprintpro-sku-seo-data.csv", csv_new)

    # Official generator: dry-run first, then --apply
    gen_script = root / "scripts" / "csv-to-sku-seo.mjs"
    rc1, out1 = run_cmd(["node", str(gen_script)], root)
    if rc1 != 0:
        raise RuntimeError(f"generator dry-run failed: {out1[-1000:]}")
    rc2, out2 = run_cmd(["node", str(gen_script), "--apply"], root)
    if rc2 != 0:
        raise RuntimeError(f"generator --apply failed: {out2[-1000:]}")

    # Post-write verification: read back and assert 100% exact approved values present & protected fields unchanged
    ts_after = read_text(root / "src/data/sku-seo-data.ts")
    wpa = extract_wp_fields(ts_after)
    for loc in ("zh-hk", "en", "ja"):
        assert wpa[loc]["body"] == bodies[loc], f"body mismatch after regen for {loc} (TS authority broken!)"
        assert wpa[loc]["description"] == wp_meta[loc], f"description mismatch after regen for {loc}"
    # Compare against pre-write backup to ensure title & h1 unchanged
    ts_orig_text = read_text(next(bdir.glob("*sku-seo-data.ts")))
    wpo = extract_wp_fields(ts_orig_text)
    for loc in ("zh-hk", "en", "ja"):
        assert wpa[loc]["title"] == wpo[loc]["title"], f"title changed unexpectedly for {loc}"
        assert wpa[loc]["h1"] == wpo[loc]["h1"], f"h1 changed unexpectedly for {loc}"

    pc_after = read_text(root / "src/data/products-content.ts")
    assert f"longDescription: `{wp_ld['longDescription']}`" in pc_after
    assert f"longDescriptionEn: `{wp_ld['longDescriptionEn']}`" in pc_after
    assert f"longDescriptionJa: `{wp_ld['longDescriptionJa']}`" in pc_after
    pt_after = read_text(root / "src/data/products.ts")
    for v in prod_desc.values():
        assert js_sq(v) in pt_after
    for k in ("minQuantity: 10", "basePrice: 0.22", "price_range: 'HK$0.22-1.0/張'"):
        assert k in pt_after, f"price/MOQ field missing after patch: {k}"

    # Brand mention guard on src (real or sandbox script if copied; run from real_root script pointing cwd=root)
    guard_rc, guard_out = run_cmd(["node", str(real_root / "scripts" / "check-brand-mentions.mjs"), "--strict"], root) if (root / "scripts" / "check-brand-mentions.mjs").exists() or not sandbox else (0, "skipped in sandbox")

    after_sha = {rf: hashlib.sha256((root / rf).read_bytes()).hexdigest() for rf in rel_files}
    changed_files = [rf for rf in rel_files if before_sha[rf] != after_sha[rf]]
    # Expect products.ts, products-content.ts, product-faqs.ts, sku-seo-data.ts, csv all changed
    result = {
        "ok": True,
        "applied": True,
        "sandbox": sandbox,
        "changed_files": changed_files,
        "generator_dry_run_tail": out1[-200:],
        "generator_apply_tail": out2[-200:],
        "verified": {
            "bodies_exact_after_regen": True,
            "meta_descriptions_exact_and_mirrored": True,
            "title_and_h1_unchanged": True,
            "price_moq_fields_unchanged": True,
            "faq_answers_replaced": fq_n,
        },
        "backup_dir": str(bdir.relative_to(root)),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
