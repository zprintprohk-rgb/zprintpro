#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts/hub-experiment-live-assert.py -- 12-08 四 hub 批次的线上技术验收器 (P0-003 预备)

为什么需要:
  P0-003 要求 12-15 D7 当天做「四条首屏直答 + 四条 PDP→hub 回链」的**独立线上断言**, 并把这部分
  与 GSC 方向读数分开。若当天才手打探针, 断言的字符串、正负样本、HTTP 有效性判定都会漂移。
  本脚本把断言固定成数据文件 + 统一判定, 让 D7 只剩「跑一条命令 + 读方向」。

断言口径:
  1. 正样本: 四个 zh-hk hub 的 HTML 必须含 `data-hub-first-answer="<slug>"`。
  2. 正样本: 四个 zh-hk PDP 必须含指向对应 hub 的 href。
  3. 负样本(单变量护栏): en / ja 的四个 hub **不得**出现该属性 (2026-12-08 批只做 zh-hk)。
  4. HTTP 非 200 / 正文过短 / 缺页面 marker => INVALID, **不**计入 PASS 也不计入 FAIL。
  5. 本脚本只判技术在位, 不判排名; 输出里不得出现任何因果措辞。

用法:
  python scripts/hub-experiment-live-assert.py            # 全部断言
  python scripts/hub-experiment-live-assert.py --json     # 机器可读
退出码: 0 = 全部 PASS / 1 = 有 FAIL / 2 = 有 INVALID (测量无效, 不得当通过)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

BASE = "https://zprintpro.com"
HUBS = ["posters", "stickers", "calendars", "packaging"]
# 2026-12-08 b2595edd: 四 PDP -> 对应 hub 回链
PDP_TO_HUB = {
    "a2-posters": "posters",
    "small-batch-stickers": "stickers",
    "custom-calendars": "calendars",
    "food-boxes": "packaging",
}
MIN_BYTES = 20000  # 低于此长度视为截断/错误页, 不当作"没命中"

PROXY = os.environ.get("HTTPS_PROXY") or "http://127.0.0.1:7890"


def fetch(url: str) -> tuple[int, str, str]:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": PROXY, "https": PROXY}))
    req = urllib.request.Request(url, headers={"User-Agent": "ZprintProProbe/1.0 (+assert; zh-hk)"})
    try:
        with opener.open(req, timeout=45) as r:
            body = r.read().decode("utf-8", errors="replace")
            return r.status, body, ""
    except urllib.error.HTTPError as e:  # noqa: PERF203
        return e.code, "", f"HTTP {e.code}"
    except Exception as e:  # noqa: BLE001
        return 0, "", f"{type(e).__name__}: {e}"


def judge(name: str, url: str, must: list[str], must_not: list[str]) -> dict:
    status, body, err = fetch(url)
    if status != 200:
        return {"assert": name, "url": url, "result": "INVALID", "detail": err or f"status {status}"}
    if len(body) < MIN_BYTES:
        return {"assert": name, "url": url, "result": "INVALID", "detail": f"body too short ({len(body)} bytes)"}
    missing = [m for m in must if m not in body]
    leaked = [m for m in must_not if m in body]
    if missing or leaked:
        return {"assert": name, "url": url, "result": "FAIL",
                "detail": f"missing={missing} unexpected={leaked}", "bytes": len(body)}
    return {"assert": name, "url": url, "result": "PASS", "bytes": len(body)}


def build_assertions() -> list[dict]:
    out = []
    for slug in HUBS:
        out.append({"name": f"zh-hk hub first-answer: {slug}",
                    "url": f"{BASE}/zh-hk/category/{slug}/",
                    "must": [f'data-hub-first-answer="{slug}"'], "must_not": []})
    for pdp, hub in PDP_TO_HUB.items():
        out.append({"name": f"zh-hk PDP->hub link: {pdp} -> {hub}",
                    "url": f"{BASE}/zh-hk/product/{pdp}/",
                    "must": [f"/zh-hk/category/{hub}/"], "must_not": []})
    for locale in ("en", "ja"):
        for slug in HUBS:
            out.append({"name": f"single-variable guard: {locale} hub {slug} must not carry zh-hk block",
                        "url": f"{BASE}/{locale}/category/{slug}/",
                        "must": [], "must_not": ["data-hub-first-answer"]})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    results = [judge(a["name"], a["url"], a["must"], a["must_not"]) for a in build_assertions()]
    counts = {k: sum(1 for r in results if r["result"] == k) for k in ("PASS", "FAIL", "INVALID")}

    if args.json:
        print(json.dumps({"generated_at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
                          "counts": counts, "results": results,
                          "note": "TECHNICAL_PRESENCE_ONLY_NOT_A_RANKING_VERDICT"}, ensure_ascii=False, indent=2))
    else:
        for r in results:
            print(f"[{r['result']:<7}] {r['assert']}  ({r.get('bytes', '-')} bytes) {r.get('detail', '')}")
        print(f"\nPASS={counts['PASS']} FAIL={counts['FAIL']} INVALID={counts['INVALID']}")
        print("口径: 只判技术在位; 排名方向必须另用 GSC 同词同页 cohort (same-query-same-page-cohort.py)")

    if counts["INVALID"]:
        return 2
    if counts["FAIL"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
