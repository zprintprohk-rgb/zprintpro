# -*- coding: utf-8 -*-
"""Execute K3-authorized queue cleanup on 2026-12-27 (queue-only; zero src writes).

Authorization: user message 2026-12-27 20:16 (adopts recommended ① strict freeze-lift to 12-30
for P0 quality repair; approves W1+W1m with P0-Fm option per optimal recommendation; authorizes
cleanup of overdue SCHEDULED and stale 12-15 WAITING_K3 cards).
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
QPATH = ROOT / ".hermes" / "logs" / "strategy-task-queue.json"
BK_DIR = ROOT / "docs" / "assets" / "2026-12-27" / "queue-cleanup-backup"
BK_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR = ROOT / "docs" / "assets" / "2026-12-27"

now_iso = datetime.now(timezone(timedelta(hours=8))).isoformat()
raw_orig = QPATH.read_bytes()
sha_before = hashlib.sha256(raw_orig).hexdigest()
(BK_DIR / "strategy-task-queue.before.json").write_bytes(raw_orig)

q = json.loads(raw_orig.decode("utf-8"))
tasks = q["tasks"]
by_id = {t["task_id"]: t for t in tasks}
changes = []


def record(tid, action, fields):
    t = by_id[tid]
    hist = t.setdefault("cleanup_history", [])
    before = {k: copy.deepcopy(t.get(k)) for k in fields}
    for k, v in fields.items():
        t[k] = v
    t["cleanup_history"] = hist  # keep position
    entry = {"at": now_iso, "by": "host on K3 2026-12-27 20:16 instruction", "action": action, "before": before}
    hist.append(entry)
    changes.append({"task_id": tid, "action": action, "before_keys": list(fields.keys())})


# 1) Four overdue SCHEDULED cards
record("GEO-20261103-AI-PROBE-S1", "close_stale_non_active_owner_lane", {
    "status": "CANCELLED",
    "closed_at": "2026-12-27",
    "result": "CANCELLED 2026-12-27 (host queue cleanup per K3 instruction): next_check 2026-11-03 is 54 days past; owner_lane ZP-gsc-feedback is not an active DSH lane; write_scope only logs/reports. Any future GEO AI probe must be a fresh dated card with an active lane or explicit manual host owner using a current-month kit — no backfill of Nov probes.",
})

record("REVIEW-20261101-MONTHLY", "close_historical_missing_monthly_window", {
    "status": "CANCELLED",
    "closed_at": "2026-12-27",
    "result": "CANCELLED 2026-12-27 (host queue cleanup per K3 instruction): preserves prior HISTORICAL_MISSING note (no fabrication/backfill of 2026-11-01 run). owner_lane ZP-monthly-matrix is not an active DSH entity. Current monthly resource review should run as a current-dated review under active k3-review cadence with current evidence.",
})

rollup_old_scope = copy.deepcopy(by_id["FIX-20261126-ROLLUP-NAMING-ALIGNMENT"].get("write_scope"))
record("FIX-20261126-ROLLUP-NAMING-ALIGNMENT", "normalize_owner_iso_next_check_single_url_scope", {
    "status": "SCHEDULED",
    "approval_gate_satisfied": False,
    "owner_lane": "ZP-daily-content",
    "next_check": "2026-12-30",
    "target": "/zh-hk/product/roll-up-banners/ PDP 正文可见「易拉架（易拉寶）」同义与规格对照（单 URL 单变量；不改 Blog、不动 title/H1/meta/slug）",
    "write_scope": [
        "仅改 roll-up-banners PDP 可见正文模块中的材质/名称规格描述（开工时 git grep 核实渲染源；在自然语句中加入香港买家常用词『易拉架』与站内既有名『易拉寶』对照及真实材质/规格，价格/MOQ 只取 products.ts 已核实字段，禁写无来源低价与绝对无残胶承诺）。",
        "不改 title/meta/H1/slug/canonical；不改 Blog roll-up-banner-printing-guide（Blog 侧同义对照属于 CONTENT-20261126-DEEP-BLOG-QUEUE-QPAGE 的 roll-up 子项，由 K3 在 WAITING_K3 中单独裁决，避免同轮双卡双 URL 变量混杂）。"
    ],
    "approval_gate": "SCHEDULED — 到期日顺延至 2026-12-30（D7 冻解后）且 approval_gate_satisfied=false，车道不得自升 READY。放行须 host/K3 明确批准，并核查 roll-up-banners PDP 与 roll-up-banner-printing-guide Blog 均不在其它活跃实验清洁窗内。",
    "cleanup_note_original_scope_preserved": f"original write_scope={json.dumps(rollup_old_scope, ensure_ascii=False)}",
})

wk_card = by_id["TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC"]
old_gate = wk_card["approval_gate"]
new_gate = old_gate.replace("门控到期日 2026-12-25（未到不得提前执行）", "顺延自 2026-12-25 门控至下一自然周窗 2027-01-01（12-25 weekly 因 approval 死锁 FAILED 未交付；host 不手工补跑历史窗口，由 ZP-weekly-meta 在 2027-01-01 19:23 自然轮执行）")
record("TASK-20261225-WEEKLY-FIXED-SET-AND-GEO-GSC", "reschedule_failed_weekly_gate_to_next_natural_window", {
    "status": "SCHEDULED",
    "approval_gate_satisfied": False,
    "owner_lane": "ZP-weekly-meta",
    "next_check": "2027-01-01",
    "approval_gate": new_gate,
})

# 2) Five WAITING_K3 cards with next_check == '2026-12-15' (actual count = 5, correcting earlier oral estimate of 7)
briefs = {
    "P0-20261208-RUSH-TRUTH": {
        "question_zh": "rush 服务页真值字段（MOQ/单位、11:00 与 18:00 截单条件、确稿与付款先后、A4<=200/A5<=400 适用档、当日/翌日边界、是否自取、附加费、报价入口）哪些确认可写？",
        "recommended_option": "只写线上已核实的条件化口径（如『急件截稿與送達以報價確認』与页面既有价格表条件），未核实数字一律不写固定承诺；12-30 后单变量落地并做线上探针。",
        "options": ["A：按上述保守真值条件口径批准单变量正文修正（推荐）", "B：K3 先向工厂确认具体截单/数量参数后再按确认值批准"],
        "freeze_constraint": "严格等 2026-12-30 D7 冻解后执行（K3 2026-12-27 20:16 拍板）",
    },
    "P1-20261208-EN-SMALLBATCH-NEARP1": {
        "question_zh": "en small-batch-stickers 是否做首屏答案或 description 单变量强化？",
        "recommended_option": "先只读核查：① 完成同簇 READY 卡 FIX-20261125-SMALLBATCH-WORDING-RESIDUAL（已受冻解约束）；② 美国用户 SERP 摘要与价格竞争力检查。当前 small batch stickers USA 主行 55 @8.62、small batch sticker printing 主行 20 @6.75（第 1 页但可见点击为 0），不动 title。",
        "options": ["A：批准先做只读美国 SERP 摘要诊断＋FIX-20261125 残片清理，再定单变量字段（推荐）", "B：K3 指定首屏答案或 description 其中一个字段及真值数值后另出逐字稿"],
        "freeze_constraint": "严格等 2026-12-30 D7 冻解后执行（K3 2026-12-27 20:16 拍板）",
    },
    "P1-20261208-ZH-REMOVABLE-STICKERS": {
        "question_zh": "removable 是否补表面/时长/移除条件正文，且真值源 products.ts 自带『無殘膠/不留殘膠/no residue』如何统一措辞？",
        "recommended_option": "先拍真值源 products.ts 措辞改为风险边界（『可移除背膠；殘膠情況視表面、張貼時間與移除方式，按訂單確認』，已含 host 12-27 建议），再按正文卡补表面/时长/移除条件；title/H1/name 另列逐字稿走 50–57 当量门禁，不与正文同变量混批。",
        "options": ["A：批准真值源去绝对化措辞＋单变量正文规格补充（title/H1 另批，推荐）", "B：暂只改正文不写绝对词，products.ts 原措辞另议"],
        "evidence_12_27": "removable zh PDP 385 曝光 2 点击 @24.94；`可移貼紙` 90 曝光主行 63 @13.1；本卡与 12-31 waterproof 卡存在互不抢跑约束",
        "freeze_constraint": "严格等 2026-12-30 D7 冻解后执行（K3 2026-12-27 20:16 拍板）",
    },
    "P1-20261208-ZH-CERTIFICATES": {
        "question_zh": "certificates PDP 强化字段与 blog 精准锚位置是否批准？",
        "recommended_option": "拆成单 URL 单变量并与新卡避让：PDP 规格/纸张/工艺字段先做（避开 12-30 TASK-20261230-CERT-GENERIC-FAQ-TRUTH 的 FAQ 真值卡与 01-01 meta 卡窗口）；Blog 内链锚另开一张卡或并入后续批次，不在一张卡混改两 URL。",
        "options": ["A：收窄为 PDP 单 URL 字段强化并排到 12-30 证书 FAQ 卡验收后（推荐）", "B：K3 关闭旧卡，以 12-30/01-01 新证书卡体系为准"],
        "freeze_constraint": "严格等 2026-12-30 D7 冻解后执行（K3 2026-12-27 20:16 拍板）",
    },
    "P1-20261208-ZH-HOME-HKPRINT": {
        "question_zh": "/zh-hk/ 首页深圳实体表述、跨境服务边界与香港交付承诺是否微调？",
        "recommended_option": "严格守首页已守住模块与 title/H1 冻结面，只核对 §0.32/§0.32补完 允许的品牌关系与实体表述（不出现实体注册信息硬违规）及『跨境配送/交期以报价确认』边界句；单变量小改。",
        "options": ["A：批准单变量边界句真值校准（title/H1 不动，推荐）", "B：保持首页不动，关闭本卡"],
        "freeze_constraint": "严格等 2026-12-30 D7 冻解后执行（K3 2026-12-27 20:16 拍板）",
    },
}

w12_ids = [t["task_id"] for t in tasks if t.get("status") == "WAITING_K3" and t.get("next_check") == "2026-12-15"]
assert set(w12_ids) == set(briefs.keys()) and len(w12_ids) == 5, w12_ids
for tid in sorted(w12_ids):
    record(tid, "refresh_stale_next_check_normalize_owner_keep_WAITING_K3", {
        "owner_lane": "ZP-daily-content",
        "next_check": "2026-12-30",
        "k3_decision_brief": briefs[tid],
    })

# 3) Link existing bridge card dependency (without changing its status/gate/approval)
br = by_id["TASK-20261231-WATERPROOF-OUTDOOR-STICKER-BRIDGE"]
br["depends_on_card"] = "QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE"
br["dependency_note"] = "Before executing this bridge/ranking card: prerequisite quality repair card QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE must be DONE_DEPLOYED and live-verified; then open a separate clean PT window and refresh query×page baseline so W1 quality repair and bridge variable are never mixed in one attribution window. approval_gate_satisfied and status unchanged."

# 4) Register K3-approved deferred quality repair card (no duplicate: checked by task_id)
NEW_ID = "QUALITY-20261230-WATERPROOF-TRUTH-W1-PACKAGE"
assert NEW_ID not in by_id, "card already exists"
new_card = {
    "task_id": NEW_ID,
    "source_strategy": "2026-12-25-three-site-money-keyword-homepage-flywheel-v2-execution-strategy.md §7.2 P0-B (quality_repair_package) + K3 2026-12-27 20:16 decision",
    "market": "zh-hk/en/ja waterproof-stickers (+ fruit-food-label-stickers meta-only P0-Fm)",
    "target": "/{zh-hk,en,ja}/product/waterproof-stickers/ 与 /{zh-hk,en,ja}/product/fruit-food-label-stickers/ 正文/FAQ/meta 真值修复（不动 title/H1/canonical/价格/MOQ 源字段）",
    "evidence": [
        "12-27 HKG 国家切片：戶外貼紙 481 曝光 0 点击，主行 waterproof-stickers PDP 163 @18.17；页级 waterproof-stickers zh 351 曝光 5 点击 @15.38",
        "线上审计证实防水首屏一页 4 价（0.22/0.42/7.10 与 title 0.22）、耐候 3-12月/3年/3-5年冲突、洗碗机80°C、ja LINE CTA、ja 长文 Sticker Mule 比价与编造数字",
        "fruit-food-label-stickers zh meta 含字面 ** 且写 PVC/PP 与 specs BOPP/PE/PLA 不符（P0-Fm 只清 meta）",
    ],
    "score": 95,
    "score_model": "k3-explicitly-approved-quality-repair",
    "status": "SCHEDULED",
    "next_check": "2026-12-30",
    "approval_gate_satisfied": True,
    "approval_gate": "范围已获 K3 2026-12-27 20:16 批准（W1+W1m，并按最优工程选择并入可选 P0-Fm 以合并一次 CSV regen 与一次部署）；K3 同时指定严格等 2026-12-30 D7 冻解后执行。仅允许 host/获授权主控会话在 DSH 沙箱外运行批准脚本执行；DSH 车道不得自升 READY、不得在车道内直接执行以免再触发 git commit approval 死锁。",
    "owner_lane": "host-manual-session",
    "execution_mode": "HOST_OUTSIDE_DSH_SANDBOX",
    "approved_packages": ["P0-W1", "P0-W1m", "P0-Fm_optional"],
    "not_approved_packages": ["P0-W3 (pet-food)", "P0-W2 (price engine / priceDisplay / title)"],
    "verbatim_source_json": "docs/assets/2026-12-27/unified-p0-approval-v2.json",
    "verbatim_sheet_md": "docs/2026-12-27-unified-p0-verbatim-approval.md",
    "applier_script": "scripts/apply-waterproof-w1-package.py",
    "applier_test_evidence": "docs/assets/2026-12-27/w1-package-apply-script-verification.json",
    "applier_command": "python scripts/apply-waterproof-w1-package.py (dry-run 预检，12-30 起加 --apply 实际写入；脚本内置 <2026-12-30 硬拒绝与 lane.lock 检查)",
    "write_scope": [
        "src/data/products-content.ts（仅 waterproof-stickers 的 longDescription/En/Ja 整段替换）",
        "src/data/sku-seo-data.ts（经官方 csv-to-sku-seo.mjs 同步：仅 waterproof body[TS权威] 与 waterproof/fruit-food description[CSV权威]；title/h1/keywords 不变）",
        "src/data/product-faqs.ts（仅 4 组 answer：skuMoneyFAQs waterproof 2 条 + stickersFAQs 2 条页面中性答案；问题文本与 FAQ 数不变；已知 stickersFAQs 跨贴纸页共享影响面已在逐字稿声明）",
        "src/data/products.ts（仅 waterproof description/descriptionEn/descriptionJa 可见文案，不改 basePrice/price_range/minQuantity/variables）",
        "zprintpro-sku-seo-data.csv（TAB 分隔；仅 waterproof 与 fruit-food 两行的 SEO描述 ZH/EN/JA 列）",
    ],
    "exit_criteria": "本地 guards（tsc、brand-mentions --strict、content/FAQ guards）通过 + 生成器二次 dry-run 字节级变化 0 + 经 safe-push.mjs 批量推送且 CF build success + 线上生产探针 6 个 URL（waterproof 与 fruit-food 各三语）200：body/meta 目标字段与逐字稿一致、无旧年限/80°C/Sticker Mule/LINE/无来源认证词、title/H1 与改前一致；priceDisplay 摘要卡与 title 价格列为已知 W2 挂账项如实登记，不谎报全价格一致；质量修复后排名变化只记 confounder。",
    "result": "",
    "created_at": now_iso,
}
tasks.append(new_card)

q["host_queue_cleanup_2026_12_27"] = {
    "executed_at": now_iso,
    "authorization": "K3 2026-12-27 20:16 消息『按最优推荐执行』（采纳①严格等 12-30 冻解后执行 P0；批准 W1+W1m 并按最优工程推荐并入 P0-Fm；授权清理过期 SCHEDULED 与 12-15 WAITING_K3 陈旧卡）",
    "count_correction": "精确逐条复核后，next_check == '2026-12-15' 的 WAITING_K3 实际为 5 张（此前口头汇总写 7 张系计数笔误，已更正；全部 5 张均已处理，未擅自扩大去改其余 5 张非 12-15 的 WAITING_K3 状态）",
    "invariants_preserved": [
        "未删除任何历史卡（关闭卡用 strategy-feedback 认可的终态 CANCELLED）",
        "除新批准的 QUALITY 包外，未将任何未获批 SEO 实验卡设为 approval_gate_satisfied=true 或 READY",
        "所有 5 张 WAITING_K3 保持 status=WAITING_K3 与原 approval_gate 问题文本，只刷新 next_check/owner_lane 并附决策简报",
        "未触碰任何 src/ 文件（P0 严格等 12-30）",
    ],
    "backup_file": "docs/assets/2026-12-27/queue-cleanup-backup/strategy-task-queue.before.json",
    "changes_count": len(changes),
    "changes": changes,
}

# TOCTOU check before atomic write
if hashlib.sha256(QPATH.read_bytes()).hexdigest() != sha_before:
    raise SystemExit("ABORT: strategy-task-queue.json changed during cleanup; no write performed")

fd, tmp = tempfile.mkstemp(prefix=".queue-clean-", suffix=".tmp", dir=str(QPATH.parent))
with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
    json.dump(q, f, ensure_ascii=False, indent=2)
    f.write("\n")
import time
last_err = None
for attempt in range(8):
    try:
        os.replace(tmp, QPATH)
        last_err = None
        break
    except PermissionError as e:
        last_err = e
        time.sleep(0.15 * (attempt + 1))
if last_err is not None:
    if os.path.exists(tmp):
        os.unlink(tmp)
    raise last_err

q2 = json.loads(QPATH.read_text(encoding="utf-8"))
from collections import Counter
status_counts = Counter(t.get("status") for t in q2["tasks"])
summary = {
    "ok": True,
    "tasks_before": len(tasks) - 1,
    "tasks_after": len(q2["tasks"]),
    "status_counts_after": dict(status_counts),
    "overdue_SCHEDULED_remaining_before_2026_12_27": [
        t["task_id"] for t in q2["tasks"]
        if t.get("status") == "SCHEDULED" and str(t.get("next_check") or "")[:10] < "2026-12-27"
    ],
    "WAITING_K3_12_15_remaining": [
        t["task_id"] for t in q2["tasks"]
        if t.get("status") == "WAITING_K3" and t.get("next_check") == "2026-12-15"
    ],
    "new_approved_card": NEW_ID,
    "backup": str((BK_DIR / "strategy-task-queue.before.json").relative_to(ROOT)),
}
(BK_DIR / "cleanup-result-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=2))
