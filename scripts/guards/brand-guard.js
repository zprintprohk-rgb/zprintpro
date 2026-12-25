/**
 * scripts/guards/brand-guard.js
 * 门童 #3 品牌分层 (K3 9/1 15:06 拍板)
 *
 * 严重度: 🔴 red (硬拦, 品牌资产 §13.16 v2 红线)
 *
 * 5 类规则:
 * 1. BRAND_DOUBLE: 双品牌同时出现 (智印港 ZprintPro / ZprintPro 智印港 / 智印港 ジープリント)
 * 2. BRAND_TYPO: 错字 智印印港 (绝写, K3 §13.16 v2 红线)
 * 3. BRAND_LOCALE_MISMATCH: 跨语言品牌混用
 *    - zh-hk 文本内出现 ZprintPro / ジープリント
 *    - en 文本内出现 智印港 / ジープリント
 *    - ja 文本内出现 智印港 (ジープリント 单独埋点允许, per K3 8/8 02:52 §13.16.1)
 * 4. BRAND_JA_ALTERNATE: ja ジープリント 不与 ZprintPro 字面同时出现
 * 5. BRAND_CONSISTENCY: 同页面 brand 出现 > 2 次警告
 *
 * K3 §13.16 v2 单品牌分层 (9/1 02:54 拍板):
 *   - zh-hk = 智印港 (单品牌, 不加 ZprintPro 后缀)
 *   - en = ZprintPro (单品牌)
 *   - ja = ZprintPro (单品牌)
 *   - ja alternate "ジープリント" 单独埋点 (per K3 8/8 02:52 §13.16.1)
 *   - 双品牌 "智印港 ZprintPro" 不再同时出现
 *   - 错字「智印印港」禁写
 */

const path = require('path');
const common = require('./common.js');

const RULES = [
  {
    id: 'BRAND_DOUBLE',
    name: '双品牌同时出现',
    severity: 'red',
    pattern: /智印港\s*ZprintPro|ZprintPro\s*智印港|智印港\s*ジープリント|ジープリント\s*智印港/g,
    fix: '按 locale 单品牌分层: zh-hk=智印港 / en=ZprintPro / ja=ZprintPro (per K3 9/1 02:54 §13.16 v2)',
  },
  {
    id: 'BRAND_TYPO',
    name: '错字 智印印港',
    severity: 'red',
    pattern: /智印印港/g,
    fix: '改 智印港 (per K3 §13.16 v2 红线, 错字绝写)',
  },
  {
    id: 'BRAND_LOCALE_MISMATCH',
    name: '跨语言品牌混用',
    severity: 'red',
    pattern: /[一-鿿]+.*ZprintPro.*[一-鿿]+|ZprintPro.*[一-鿿]+/g,  // 简化: 中文字符上下文出现 ZprintPro
    fix: '按 locale 单品牌分层 (per K3 9/1 02:54 §13.16 v2)',
  },
  {
    id: 'BRAND_JA_ALTERNATE',
    name: 'ja ジープリント 不与 ZprintPro 字面同时出现',
    severity: 'orange',
    pattern: /ジープリント.*ZprintPro|ZprintPro.*ジープリント/g,
    fix: 'ja alternate ジープリント 单独埋点, 不与 ZprintPro 字面同时出现 (per K3 8/8 02:52 §13.16.1)',
  },
];

// locale 作用域的品牌混用检查 (2026-09-13, 取代 src/data 整树豁免)
//  矩阵 (K3 9/1 02:54 §13.16 v2 + 2026-09-13 ja 收口为 ZprintPro):
//    zh-hk 字段: 不得出现 ZprintPro / ジープリント   -> hit
//    en   字段: 不得出现 智印港 / ジープリント        -> hit
//    ja   字段: 不得出现 智印港 (ZprintPro 合法; ジープリント 单独出现合法) -> hit
const BRAND_TOKENS = [
  { re: /ZprintPro/g, badIn: ['zh-hk'] },                              // zh-hk 禁 ZprintPro; other(=en/ja 分支) 合法
  { re: /智印港/g, badIn: ['en', 'ja', 'other'] },                     // en/ja(含三元 else 分支) 禁 智印港
  { re: /ジープリント/g, badIn: ['zh-hk', 'en'] },                     // zh-hk/en 禁; ja 与 other 不判 (可能合法埋点)
];

function scanLocaleMismatch(content, file, rule) {
  const hits = [];
  let count = 0;
  // ★ 2026-09-19 K3 Step 3.5: 原在 count>=MAX 處 break ⇒ 超出部分從未被計數, 顯示的「50」是飽和偽值。
  //   改為: 持續掃描並計數, 只截斷**明細**; 真實計數登記 common.SCAN_STATS 供彙總輸出未截斷真值。
  let trueCount = 0;
  for (const tok of BRAND_TOKENS) {
    tok.re.lastIndex = 0;
    let m;
    while ((m = tok.re.exec(content)) !== null) {
      if (common.isCommentLine(content, m.index)) continue;
      const loc = common.resolveLocale(content, m.index, file);
      if (!loc || !tok.badIn.includes(loc)) continue;
      // 2026-09-14 K3 拍板 (第 3 次澄清): ZprintPro 是域名前缀/品牌词,
      //   zh-hk 页面**正文**出现 ZprintPro 单现 = 品牌+域名提示, 合法保留 (客户记住域名直接输入);
      //   **仅 title 类字段** (title/seoTitle/metaTitle/title_zh) 禁 ZprintPro (title 黄金位置不双品牌, zh-hk title 用智印港)。
      //   双品牌同现 (智印港 ZprintPro) 仍由 BRAND_DOUBLE 独立规则拦截。
      if (tok.re.source === 'ZprintPro' && loc === 'zh-hk' && !common.isInTitleField(content, m.index)) continue;
      trueCount++;
      if (count >= common.MAX_HITS_PER_RULE) continue;   // 只截斷明細, 仍持續計數
      hits.push({
        file: path.relative(process.cwd(), file).replace(/\\/g, '/'),
        line: common.findLineNumber(content, m.index),
        match: `${m[0]} (locale=${loc})`,
        severity: rule.severity,
        ruleId: rule.id,
        ruleName: rule.name,
        fix: rule.fix,
      });
      count++;
    }
  }
  if (common.addScanStat) common.addScanStat(rule.id, trueCount, count, rule.severity);
  return hits;
}

async function scan(files) {
  const allHits = [];
  for (const file of files) {
    // 2026-12-25 修复 (与 common.js FULL_EXEMPT_PATHS 口径对齐):
    //   「规则书 / 证据日志」类路径 (.hermes/logs|reports|memory|geo、AGENTS.md 等不上线内容) 为全规则豁免;
    //   本守卫此前仅 common.isExemptPath 放行 EXEMPT_PATHS, 而自定义 scanLocaleMismatch 不走 common.scanRule
    //   → .hermes/logs 审计 JSON 内逐字记录的页面文本必被 BRAND_LOCALE_MISMATCH 误拦 (2026-12-25 归档实证 407 命中)。
    //   上线面 (src/ public/) 强制扫描不变。
    if (common.isExemptPath(file) || (common.isFullExemptPath && common.isFullExemptPath(file))) continue;

    let content;
    try {
      content = require('fs').readFileSync(file, 'utf-8');
    } catch (e) { continue; }

    // 2026-09-13 K3 拍板: 一次性英文括注「智印港（ZprintPro）」**保留**(实体消歧别名用法, 与 6/17 alternateName 同源)
    //   -> 扫描前先剔除该形态, 不再计入品牌违规 (T1b 8 处的正式豁免)
    const GLOSS = /智印港\s*[（(]\s*ZprintPro\s*[）)]|ZprintPro\s*[（(]\s*智印港\s*[）)]|ジープリント\s*[（(]\s*ZprintPro\s*[）)]/g;
    // 2026-11-20 K3 拍板: 实体对外统一名「ZprintPro智印港」为正式实体写法 (AI 实体文件/目录/商家档案/llms 一致使用),
    //   与 2026-09-13「智印港（ZprintPro）」括注同理: 扫描前剔除, 不计双品牌违规;
    //   旧双品牌形态 (带空格/其它组合) 仍由 BRAND_DOUBLE / BRAND_LOCALE_MISMATCH 拦截。
    const ENTITY_NAME = /ZprintPro智印港/g;
    const scanContent = content.replace(GLOSS, (m) => '　'.repeat(m.length)).replace(ENTITY_NAME, (m) => '　'.repeat(m.length));

    for (const rule of RULES) {
      // BRAND_LOCALE_MISMATCH 走 locale 作用域自定义检查 (逐字面扫描在多语言文件上必然误报)
      // 2026-09-21 K3 D4 治本: scripts/ 生成器豁免本規則 (元組結構必誤報; 產出檔照常掃描)
      if (rule.id === 'BRAND_LOCALE_MISMATCH') {
        if (!common.isGeneratorScript(file)) allHits.push(...scanLocaleMismatch(scanContent, file, rule));
        continue;
      }
      const hits = common.scanRule(scanContent, file, rule);
      allHits.push(...hits);
    }
  }
  return allHits;
}

module.exports = { scan, RULES };
