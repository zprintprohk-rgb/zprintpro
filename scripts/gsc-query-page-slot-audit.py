#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GSC query×page slot audit — which URL actually holds each money keyword?

Input : docs/assets/<date>/gsc-query-page-28d.csv (from scripts/fetch_gsc_data.py --dimensions query,page)
Output: console table + JSON (+ optional markdown summary)

SSoT for money keywords: docs/2026-10-26-dual-engine-seo-aeo-geo-deep-strategy.md §3 (23-word list)
Intended conversion URL = PDP (product detail) or category hub that can price/quote/order.
Blog pages are content assets — they must NOT be the ranking URL for a money keyword.

Usage:
  python scripts/gsc-query-page-slot-audit.py --csv docs/assets/2026-12-07/gsc-query-page-28d.csv
  python scripts/gsc-query-page-slot-audit.py --csv ... --json docs/assets/2026-12-07/slot-audit-28d.json
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# keyword -> intended conversion URL (site-relative path)
MONEY = {
    # ---- zh-hk (K3 keyword list + 23-word SSoT) ----
    # 即日印刷: 主承接 = 可下单 PDP（有价+可报价）; services/rush-printing-delivery 为支撑 hub
    # 2026-12-08 拍板: 大词必须落在能下单的详情页 → 用 same-day-flyers 作 intended
    '即日印刷': '/zh-hk/product/same-day-flyers/',
    '香港印刷': '/zh-hk/',
    '海報印刷': '/zh-hk/category/posters/',
    '利是封印刷': '/zh-hk/category/red-packets/',
    '月曆印刷': '/zh-hk/category/calendars/',
    '貼紙印刷': '/zh-hk/category/stickers/',
    '宣傳單張': '/zh-hk/category/flyers/',
    '宣傳單張印刷': '/zh-hk/category/flyers/',
    '摺頁印刷': '/zh-hk/product/folded-leaflets/',
    '印書': '/zh-hk/category/books/',
    '包裝盒訂製': '/zh-hk/category/packaging/',
    '包裝盒印刷': '/zh-hk/category/packaging/',
    '紙盒印刷': '/zh-hk/category/packaging/',
    '紙盒訂製': '/zh-hk/category/packaging/',
    '禮盒訂製': '/zh-hk/category/packaging/',
    '學校印刷': '/zh-hk/category/educational/',
    '易拉架印刷': '/zh-hk/product/roll-up-banners/',
    '喜帖印刷': '/zh-hk/category/wedding-invitations/',
    '小冊子印刷': '/zh-hk/product/saddle-stitch-booklets/',
    'a2印刷': '/zh-hk/product/a2-posters/',
    'a2 印刷': '/zh-hk/product/a2-posters/',
    '證書印刷': '/zh-hk/product/certificates/',
    '書籍印刷': '/zh-hk/category/books/',
    '可移貼紙': '/zh-hk/product/removable-stickers/',
    '書刊印刷': '/zh-hk/category/books/',
    # ---- en ----
    'poster printing': '/en/category/posters/',
    'sticker printing': '/en/category/stickers/',
    'flyer printing': '/en/category/flyers/',
    'catalog printing china': '/en/product/catalog-printing/',
    'catalogs printing china': '/en/product/catalog-printing/',
    'china catalog printing': '/en/product/catalog-printing/',
    'small batch sticker printing': '/en/product/small-batch-stickers/',
    'doujinshi printing': '/en/product/doujinshi-printing/',
    'book printing': '/en/category/books/',
    'custom packaging boxes': '/en/category/packaging/',
    'paper box printing': '/en/category/packaging/',
    'rigid box': '/en/product/rigid-boxes/',
    'school printing': '/en/category/educational/',
    'roll up banner': '/en/product/roll-up-banners/',
    'certificate printing': '/en/product/certificates/',
    'removable stickers': '/en/product/removable-stickers/',
    'wedding invitations': '/en/category/wedding-invitations/',
    # ---- ja ----
    'ポスター印刷': '/ja/category/posters/',
    'ステッカー印刷': '/ja/category/stickers/',
    'チラシ印刷': '/ja/category/flyers/',
    'カタログ印刷': '/ja/product/catalog-printing/',
    '同人誌印刷': '/ja/product/doujinshi-printing/',
    '教材印刷製本': '/ja/product/textbooks/',
    '教材 印刷 製本': '/ja/product/textbooks/',
    'パッケージ印刷': '/ja/category/packaging/',
    'オリジナルステッカー': '/ja/category/stickers/',
    '年賀状印刷': '/ja/category/greeting-cards/',
}

BLOG_RE = re.compile(r'/blog/')


def load_csv(path: Path):
    rows = []
    with path.open(encoding='utf-8-sig', newline='') as f:
        r = csv.DictReader(f)
        for row in r:
            q = (row.get('热门查询') or '').strip()
            page = (row.get('页面') or '').strip()
            if not q or not page:
                continue
            rows.append({
                'query': q,
                'page': page,
                'clicks': float(row.get('点击次数') or 0),
                'impressions': float(row.get('展示') or 0),
                'position': float(row.get('排名') or 0),
            })
    return rows


def rel(page: str) -> str:
    m = re.match(r'https?://[^/]+(.*)$', page)
    p = m.group(1) if m else page
    return p if p.endswith('/') else p + '/'


def audit(rows, strict=True):
    by_q = defaultdict(list)
    for r in rows:
        by_q[r['query']].append(r)

    out = []
    for kw, intended in MONEY.items():
        pool = by_q.get(kw)
        if not pool and strict:
            # case-insensitive exact match fallback
            for q, pr in by_q.items():
                if q.lower() == kw.lower():
                    pool = pr
                    break
        if not pool:
            out.append({'keyword': kw, 'intended': intended, 'verdict': 'NO_DATA', 'pages': []})
            continue

        agg = defaultdict(lambda: {'clicks': 0.0, 'impressions': 0.0, 'pos': []})
        for r in pool:
            p = rel(r['page'])
            a = agg[p]
            a['clicks'] += r['clicks']
            a['impressions'] += r['impressions']
            if r['position'] > 0:
                a['pos'].append(r['position'])
        total_imp = sum(a['impressions'] for a in agg.values()) or 0
        pages = []
        for p, a in sorted(agg.items(), key=lambda kv: -kv[1]['impressions']):
            pages.append({
                'page': p,
                'clicks': round(a['clicks'], 1),
                'impressions': round(a['impressions'], 1),
                'share': round(a['impressions'] / total_imp, 3) if total_imp else 0,
                'avg_position': round(sum(a['pos']) / len(a['pos']), 2) if a['pos'] else None,
                'is_blog': bool(BLOG_RE.search(p)),
            })
        top = pages[0]
        intended_row = next((p for p in pages if p['page'] == intended), None)

        if intended_row and intended_row['page'] == top['page']:
            verdict = 'INTENDED_HOLDS'
        elif top['is_blog']:
            verdict = 'BLOG_SWALLOWS'
        elif intended_row:
            verdict = 'SPLIT'
        else:
            verdict = 'INTENDED_ABSENT'

        out.append({
            'keyword': kw,
            'intended': intended,
            'verdict': verdict,
            'total_impressions': round(total_imp, 1),
            'pages': pages[:5],
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', required=True)
    ap.add_argument('--json', default='')
    ap.add_argument('--loose', action='store_true', help='allow case-insensitive exact match')
    args = ap.parse_args()

    rows = load_csv(Path(args.csv))
    print(f'[input] rows={len(rows)} distinct_queries={len(set(r["query"] for r in rows))}')

    results = audit(rows, strict=not args.loose)
    counts = defaultdict(int)
    for r in results:
        counts[r['verdict']] += 1

    print('\n[verdict counts]', dict(counts))
    order = {'BLOG_SWALLOWS': 0, 'INTENDED_ABSENT': 1, 'SPLIT': 2, 'INTENDED_HOLDS': 3, 'NO_DATA': 4}
    for r in sorted(results, key=lambda r: (order[r['verdict']], -r.get('total_impressions', 0))):
        if r['verdict'] == 'NO_DATA':
            print(f"  {r['verdict']:16s} {r['keyword']}")
            continue
        top = r['pages'][0]
        ir = next((p for p in r['pages'] if p['page'] == r['intended']), None)
        irs = f" | intended imp={ir['impressions']} pos={ir['avg_position']}" if ir else ' | intended absent'
        print(f"  {r['verdict']:16s} {r['keyword'][:28]:28s} imp={r['total_impressions']:6.0f} top={top['page'][:52]:52s} pos={top['avg_position']}{irs}")

    if args.json:
        Path(args.json).parent.mkdir(parents=True, exist_ok=True)
        Path(args.json).write_text(json.dumps({
            'source_csv': str(args.csv),
            'money_keywords': len(MONEY),
            'verdicts': dict(counts),
            'results': results,
        }, ensure_ascii=False, indent=2), encoding='utf-8')
        print('\n[json]', args.json)


if __name__ == '__main__':
    main()
