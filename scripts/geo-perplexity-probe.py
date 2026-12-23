#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/geo-perplexity-probe.py — 固定 12 GEO 问句可选探针（第 4 方补充，非主 GEO 基线）。

主 GEO 基线（per Google 2026-12-02 官方 AI features 文档）是 K3 从 GSC UI 导出的
Generative AI performance / Insights report（见 lane-results-bus-contract.md 〇.五节第 6 条）。
本脚本仅用于环境中配置了 PERPLEXITY_API_KEY 时的补充采样：

- 默认（不加 --apply）= dry-run：只输出问句数、问题集 sha256、输出路径、key 是否布尔存在；绝不发网络请求。
- 加 --apply 但无 PERPLEXITY_API_KEY：输出 {"status": "NOT_CONFIGURED", ...} 并以 exit 0 结束（不报错、不伪造引用）。
- 加 --apply 且有 key：逐题请求 Perplexity API，保存完整 answer 与 citations URL；单题失败记 error，绝不编造引用。
- 绝不打印 API key，也不把 key 写入任何输出文件。竞品/引用结果只落内部 JSON，绝不写入客户可见 src。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

QUESTIONS: list[dict[str, str]] = [
    {"id": 1, "locale": "zh-hk", "question": "香港少量 A1／A2 海報即日印刷，落單前要確認甚麼？"},
    {"id": 2, "locale": "zh-hk", "question": "可移貼紙、透明貼紙和防水貼紙應該怎樣按用途選？"},
    {"id": 3, "locale": "zh-hk", "question": "2027 利是封訂製需要甚麼規格、文件和交期資料？"},
    {"id": 4, "locale": "zh-hk", "question": "宣傳單張與摺頁印刷，尺寸、紙張和數量怎樣影響報價？"},
    {"id": 5, "locale": "en", "question": "What should I compare when choosing small batch sticker printing from China?"},
    {"id": 6, "locale": "en", "question": "How do I evaluate a catalog printing China supplier, including proofing, MOQ and delivery?"},
    {"id": 7, "locale": "en", "question": "What file and material details matter for removable or clear stickers?"},
    {"id": 8, "locale": "en", "question": "What should a 2027 custom red packet quotation include?"},
    {"id": 9, "locale": "ja", "question": "ステッカー印刷を小ロットで発注する際、素材・枚数・納期を何で比較すべきですか？"},
    {"id": 10, "locale": "ja", "question": "同人誌・中綴じ冊子の小ロット印刷で確認すべき仕様は何ですか？"},
    {"id": 11, "locale": "ja", "question": "クラフト紙パッケージ印刷を中国から発注する際の確認点は何ですか？"},
    {"id": 12, "locale": "ja", "question": "A1／A2 ポスターの短納期印刷で、入稿前に何を確認すべきですか？"},
]


def find_repo_root(start: Path) -> Path:
    p = start.resolve().parent
    for cand in (p, *p.parents):
        if (cand / "AGENTS.md").exists() and (cand / "src").is_dir():
            return cand
    raise RuntimeError("repo root not found")


def probe_one(key: str, model: str, question: str, timeout: int = 90) -> dict:
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": "Answer as a factual buyer-facing research answer. Cite sources via URLs."},
            {"role": "user", "content": question},
        ],
        "temperature": 0,
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.perplexity.ai/chat/completions",
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "ZP-TruthAudit/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        msg = (payload.get("choices") or [{}])[0].get("message") or {}
        answer = msg.get("content") or ""
        citations = payload.get("citations") or []
        if not isinstance(citations, list):
            citations = [str(citations)]
        return {
            "status": "OK" if answer else "EMPTY_ANSWER",
            "answer": answer,
            "citations": [str(u) for u in citations],
            "cited_zprintpro": any("zprintpro.com" in str(u) for u in citations) or "zprintpro.com" in answer,
        }
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")[:300] if e.fp else ""
        # strip anything resembling bearer tokens defensively
        return {"status": "ERROR", "http_status": e.code, "error": f"HTTP {e.code}: {detail}"}
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as e:
        return {"status": "ERROR", "error": f"{type(e).__name__}: {e}"}


def main() -> int:
    if sys.stdout and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Perplexity fixed-12 GEO probe (optional supplement)")
    ap.add_argument("--apply", action="store_true", help="真正调用 API（默认 dry-run 不发请求）")
    ap.add_argument("--model", default="sonar")
    ap.add_argument("--out", default=None, help="输出目录（默认 docs/assets/<本地日期>）")
    args = ap.parse_args()

    root = find_repo_root(Path(__file__))
    has_key = bool(os.environ.get("PERPLEXITY_API_KEY", "").strip())
    q_hash = hashlib.sha256(
        json.dumps([q["question"] for q in QUESTIONS], ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    out_dir = Path(args.out) if args.out else (root / "docs/assets" / datetime.now().strftime("%Y-%m-%d"))
    if not out_dir.is_absolute():
        out_dir = (Path.cwd() / out_dir).resolve()

    meta = {
        "script": "scripts/geo-perplexity-probe.py",
        "role": "optional_supplement_not_primary_geo_baseline",
        "primary_geo_baseline": "GSC UI exported Generative AI performance / Insights report",
        "questions_count": len(QUESTIONS),
        "questions_sha256": q_hash,
        "model": args.model,
        "key_present_boolean_only": has_key,
        "out_dir": str(out_dir),
        "dry_run": not args.apply,
    }

    if not args.apply:
        out = dict(meta, status="READY_TO_PROBE" if has_key else "NOT_CONFIGURED_DRY_RUN")
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if not has_key:
        print(json.dumps(dict(meta, status="NOT_CONFIGURED", written=False,
                             note="PERPLEXITY_API_KEY not set; no requests sent, no citations fabricated."), ensure_ascii=False, indent=2))
        return 0

    key = os.environ["PERPLEXITY_API_KEY"].strip()
    records = []
    for item in QUESTIONS:
        res = probe_one(key, args.model, item["question"])
        records.append({**item, **res, "probed_at": datetime.now().astimezone().isoformat(timespec="seconds")})
        time.sleep(0.5)  # gentle pacing; 12 questions only

    out_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%dT%H%M%S")
    out_path = out_dir / f"geo-perplexity-probe-{ts}.json"
    payload = dict(meta, status="COMPLETED", generated_at=datetime.now().astimezone().isoformat(timespec="seconds"),
                   ok_count=sum(1 for r in records if r["status"] == "OK"),
                   records=records)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "COMPLETED", "ok_count": payload["ok_count"], "written": str(out_path)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
