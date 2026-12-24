#!/usr/bin/env node
/**
 * scripts/guards/single-blog-module-guard.js — 单篇·单 locale·单条目·单字段 Blog 小模块护栏
 *
 * 为什么存在（2026-12-24 晚实测取证）:
 *   TASK-20261226-AEO-SPEC-CTR-CALENDAR-PAPERBAG 只允许改 en.json 的 calendar-printing-guide 的
 *   「首屏直答 + 尺寸速查表 + 单向内链」正文模块（不动 title / description / 其他 slug / 其他 locale）。
 *   但 blog 内联 prompt 要求「必跑 blog-quality-12-rules-guard」——实测该门童:
 *     ① --slug=calendar-printing-guide 会同时扫 en/ja/zh-hk 三语共 36 段；
 *     ② 现状三语共有 5 个存量 FAIL（缺 LinkedIn+FDA、en/ja 缺客户案例）；
 *     ③ --baseline 模式下基线台账未收录这 5 条，会误报「5 条新增 FAIL」并 exit 1。
 *   若直接拿它的退出码当门禁，车道要么假 BLOCKED，要么被迫去改三篇文章、硬塞 FDA/LinkedIn，
 *   彻底破坏单变量。
 *
 * 本护栏的口径:
 *   - 以任务开工时 --capture 的 per-slug SHA-256 快照为基准，对比当前 3 个 blog-data JSON：
 *     只允许目标 locale 的指定 slug 发生变化；其他 slug 增/删/改 = 0，其他 locale 增/删/改 = 0。
 *   - 目标条目内部只允许白名单字段变化（默认仅 content），title / description / slug / date / category 禁动。
 *   - 12 段门童通过只读 require('./blog-quality-12-rules-guard.js').run({slug}) 复用（绝不触发基线写盘）：
 *     只比较目标 locale 的「新增 FAIL 段号」（post FAIL segs - pre FAIL segs 必须为空）；
 *     存量 FAIL 如实列出但不阻断、不要求车道顺手修。
 *   - 校验必需内链存在、禁用 href（如死链 slug）不存在，可选最小 content 长度门。
 *   - 本脚本默认只写用户显式指定的 --json-out 报告；--capture 只写用户指定的快照路径，绝不改 src 或基线台账。
 *
 * 用法:
 *   node scripts/guards/single-blog-module-guard.js --selftest
 *   # 开工前拍快照（写入 .hermes/tmp/，不碰 git）：
 *   node scripts/guards/single-blog-module-guard.js --capture .hermes/tmp/blog-guard-before.json --slug calendar-printing-guide --locale en
 *   # 改完后验收（必须 exit 0 才可提交该卡）：
 *   node scripts/guards/single-blog-module-guard.js --verify .hermes/tmp/blog-guard-before.json --slug calendar-printing-guide --locale en \
 *     --allowed-fields content --require-href /en/blog/calendar-sizes-print-reference/ --forbid-href-pattern calendar-sizes-reference --json-out .hermes/reports/blog-module-verify.json
 *
 * 退出码: 0 = PASS / 1 = FAIL / 2 = 用法或读取错误
 */
'use strict';

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const LOCALES = ['zh-hk', 'en', 'ja'];
const blogDir = () => path.resolve(process.cwd(), 'src/data/blog-data');

function sha256Text(s) {
  return crypto.createHash('sha256').update(s, 'utf8').digest('hex');
}

function loadLocaleData(locale, dir = blogDir()) {
  return JSON.parse(fs.readFileSync(path.join(dir, `${locale}.json`), 'utf8'));
}

function entryHashMap(data) {
  const out = {};
  for (const k of Object.keys(data)) out[k] = sha256Text(JSON.stringify(data[k]));
  return out;
}

function diffHashMaps(before, after) {
  const bKeys = Object.keys(before);
  const aKeys = Object.keys(after);
  const added = aKeys.filter((k) => !(k in before)).sort();
  const removed = bKeys.filter((k) => !(k in after)).sort();
  const changed = bKeys.filter((k) => k in after && before[k] !== after[k]).sort();
  return { added, removed, changed };
}

function entryFieldDiff(beforeEntry, afterEntry, allowedFields) {
  const keys = [...new Set([...Object.keys(beforeEntry || {}), ...Object.keys(afterEntry || {})])].sort();
  const changedFields = keys.filter((k) => JSON.stringify(beforeEntry?.[k]) !== JSON.stringify(afterEntry?.[k]));
  const disallowedFields = changedFields.filter((k) => !allowedFields.includes(k));
  return { changed_fields: changedFields, disallowed_fields: disallowedFields };
}

function segmentFailSet(rows, locale) {
  return (rows || []).filter((r) => r.locale === locale && r.status === 'FAIL').map((r) => Number(r.seg)).sort((a, b) => a - b);
}

function extractHrefs(html) {
  const out = [];
  const re = /\bhref\s*=\s*(?:"([^"]*)"|'([^']*)')/gi;
  let m;
  while ((m = re.exec(String(html || ''))) !== null) out.push(m[1] || m[2] || '');
  return out;
}

function evaluateVerify({ beforeMaps, afterMaps, beforeEntry, afterEntry, beforeFailSegs, afterFailSegs,
  targetLocale, targetSlug, allowedFields, requiredHrefs = [], forbidHrefPatterns = [], minContentChars = 0 }) {
  const failures = [];
  const perLocaleDiff = {};
  for (const loc of LOCALES) {
    const d = diffHashMaps(beforeMaps[loc] || {}, afterMaps[loc] || {});
    perLocaleDiff[loc] = d;
    if (loc !== targetLocale && (d.added.length || d.removed.length || d.changed.length)) {
      failures.push(`locale_out_of_scope_changed:${loc} added=${d.added.length} removed=${d.removed.length} changed=${d.changed.slice(0, 5).join(',')}`);
    }
  }
  const td = perLocaleDiff[targetLocale];
  const otherChanged = td.changed.filter((s) => s !== targetSlug);
  if (td.added.length || td.removed.length || otherChanged.length) {
    failures.push(`other_slugs_out_of_scope:added=${td.added.join(',')} removed=${td.removed.join(',')} changed=${otherChanged.slice(0, 10).join(',')}`);
  }
  if (!afterEntry || typeof afterEntry !== 'object') {
    failures.push(`target_entry_missing_or_invalid:${targetLocale}/${targetSlug}`);
  }
  if (targetSlug in afterMapOrEmpty(afterMaps, targetLocale) && !td.changed.includes(targetSlug) && !failures.some((f) => f.startsWith('target_entry_missing'))) {
    failures.push(`target_slug_unchanged_no_edit_performed:${targetLocale}/${targetSlug}`);
  }

  const fd = entryFieldDiff(beforeEntry || {}, afterEntry || {}, allowedFields);
  if (fd.disallowed_fields.length) failures.push(`disallowed_entry_fields_changed:${fd.disallowed_fields.join(',')}`);

  const content = String(afterEntry?.content || '');
  const contentLen = content.length;
  if (contentLen < minContentChars) failures.push(`content_length_below_min:${contentLen}<${minContentChars}`);

  const hrefs = extractHrefs(content);
  for (const req of requiredHrefs) {
    const found = hrefs.some((h) => h.includes(req)) || content.includes(req);
    if (!found) failures.push(`required_href_missing:${req}`);
  }
  const badHrefRe = forbidHrefPatterns.map((p) => new RegExp(p, 'i'));
  const forbiddenHits = hrefs.filter((h) => badHrefRe.some((re) => re.test(h)));
  if (forbiddenHits.length) failures.push(`forbidden_href_present:${forbiddenHits.slice(0, 5).join(',')}`);

  const beforeSet = new Set(beforeFailSegs || []);
  const newFailSegs = (afterFailSegs || []).filter((s) => !beforeSet.has(s));
  if (newFailSegs.length) failures.push(`new_12rule_segment_fail_segs:${newFailSegs.join(',')}`);

  return {
    ok: failures.length === 0,
    failures,
    evidence: {
      target: `${targetLocale}/${targetSlug}`,
      per_locale_slug_diff: perLocaleDiff,
      entry_field_diff: fd,
      content_chars_before: String(beforeEntry?.content || '').length,
      content_chars_after: contentLen,
      '12rule_target_locale_pre_fail_segs': beforeFailSegs || [],
      '12rule_target_locale_post_fail_segs': afterFailSegs || [],
      '12rule_new_fail_segs': newFailSegs,
      '12rule_pre_existing_fail_segs_not_in_scope': (beforeFailSegs || []).filter((s) => (afterFailSegs || []).includes(s)),
      required_hrefs_checked: requiredHrefs,
      forbidden_href_hits: forbiddenHits,
    },
  };
}

function afterMapOrEmpty(maps, loc) {
  return maps[loc] || {};
}

function selftest() {
  const mkMaps = (over = {}) => ({
    en: { a: 'h1', b: 'h2', ...(over.en || {}) },
    'zh-hk': { a: 'z1', ...(over.zh || {}) },
    ja: { a: 'j1', ...(over.ja || {}) },
  });
  const baseEntry = { slug: 'a', title: 'Title', description: 'Desc', content: '<p>old</p>' };
  const goodAfter = { ...baseEntry, content: '<p>new size table</p><a href="/en/blog/calendar-sizes-print-reference/">sizes</a>' };
  const base = {
    beforeMaps: mkMaps(), afterMaps: mkMaps({ en: { a: 'CHANGED' } }),
    beforeEntry: baseEntry, afterEntry: goodAfter,
    beforeFailSegs: [6, 7], afterFailSegs: [6, 7],
    targetLocale: 'en', targetSlug: 'a', allowedFields: ['content'],
    requiredHrefs: ['/en/blog/calendar-sizes-print-reference/'], forbidHrefPatterns: ['calendar-sizes-reference(?:/|$)'],
  };
  const checks = [];
  const ck = (name, cond) => checks.push([name, Boolean(cond)]);

  ck('clean_single_entry_edit_passes', evaluateVerify(base).ok === true);
  ck('preexisting_seg_fails_untouched_not_blocking', evaluateVerify(base).evidence['12rule_pre_existing_fail_segs_not_in_scope'].join(',') === '6,7');
  ck('other_slug_changed_fails', !evaluateVerify({ ...base, afterMaps: mkMaps({ en: { a: 'CHANGED', b: 'CHANGED2' } }) }).ok);
  ck('other_locale_changed_fails', !evaluateVerify({ ...base, afterMaps: mkMaps({ en: { a: 'CHANGED' }, ja: { a: 'j2' } }) }).ok);
  ck('title_field_change_fails', !evaluateVerify({ ...base, afterEntry: { ...goodAfter, title: 'Changed Title' } }).ok);
  ck('meta_description_field_change_fails', !evaluateVerify({ ...base, afterEntry: { ...goodAfter, description: 'Changed desc' } }).ok);
  ck('new_segment_fail_introduced_fails', !evaluateVerify({ ...base, afterFailSegs: [4, 6, 7] }).ok);
  ck('bad_forbidden_href_slug_fails_while_good_slug_ok',
    !evaluateVerify({ ...base, afterEntry: { ...goodAfter, content: goodAfter.content + '<a href="/en/blog/calendar-sizes-reference/">bad</a>' } }).ok);
  ck('missing_required_href_fails', !evaluateVerify({ ...base, requiredHrefs: ['/en/blog/nonexistent-link/'] }).ok);
  ck('target_slug_deleted_fails', !evaluateVerify({ ...base, afterMaps: mkMaps({ en: { b: 'h2' } }), afterEntry: null }).ok);
  ck('no_change_at_all_fails_when_edit_required', !evaluateVerify({ ...base, afterMaps: mkMaps() }).ok);
  ck('pure_ascii_meta_and_field_locked', evaluateVerify(base).evidence.entry_field_diff.changed_fields.join(',') === 'content');

  const failed = checks.filter(([, ok]) => !ok);
  for (const [n, ok] of checks) console.log(`[selftest] ${ok ? 'PASS' : 'FAIL'} ${n}`);
  console.log(JSON.stringify({ status: failed.length ? 'FAIL' : 'PASS', passed: checks.length - failed.length, total: checks.length }));
  return failed.length ? 1 : 0;
}

function parseArgs(argv) {
  const opt = (name) => {
    const p = `--${name}=`;
    const found = argv.find((a) => a.startsWith(p));
    if (found) return found.slice(p.length);
    const idx = argv.indexOf(`--${name}`);
    return idx >= 0 ? argv[idx + 1] : undefined;
  };
  const all = (name) => {
    const out = [];
    for (let i = 0; i < argv.length; i++) {
      if (argv[i] === `--${name}` && argv[i + 1]) out.push(argv[++i]);
      else if (argv[i].startsWith(`--${name}=`)) out.push(argv[i].slice(name.length + 3));
    }
    return out;
  };
  return { opt, all, has: (name) => argv.includes(`--${name}`) };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.has('selftest')) return selftest();

  const slug = args.opt('slug');
  const locale = args.opt('locale') || 'en';
  if (!slug) {
    console.error('usage: pass --slug <slug> and --capture <file> or --verify <file>');
    return 2;
  }

  const { run } = require('./blog-quality-12-rules-guard.js');
  const data = {};
  for (const loc of LOCALES) data[loc] = loadLocaleData(loc);
  const maps = Object.fromEntries(LOCALES.map((l) => [l, entryHashMap(data[l])]));

  if (args.opt('capture')) {
    const outPath = path.resolve(process.cwd(), args.opt('capture'));
    const snap = {
      schema_version: 1,
      captured_at: new Date().toISOString(),
      slug, locale,
      per_slug_hashes: maps,
      entry_before: data[locale][slug] ?? null,
      target_locale_pre_fail_segs: segmentFailSet(run({ slug }).rows, locale),
    };
    fs.mkdirSync(path.dirname(outPath), { recursive: true });
    fs.writeFileSync(outPath, JSON.stringify(snap, null, 2) + '\n', 'utf8');
    console.log(JSON.stringify({ status: 'CAPTURED', path: path.relative(process.cwd(), outPath).replace(/\\/g, '/'), slug, locale, pre_fail_segs: snap.target_locale_pre_fail_segs }));
    return 0;
  }

  if (args.opt('verify')) {
    const snapPath = path.resolve(process.cwd(), args.opt('verify'));
    if (!fs.existsSync(snapPath)) {
      console.error(`snapshot not found: ${snapPath}`);
      return 2;
    }
    const snap = JSON.parse(fs.readFileSync(snapPath, 'utf8'));
    const allowedFields = args.opt('allowed-fields') ? args.opt('allowed-fields').split(',').map((s) => s.trim()).filter(Boolean) : ['content'];
    const afterFailSegs = segmentFailSet(run({ slug }).rows, locale);
    const res = evaluateVerify({
      beforeMaps: snap.per_slug_hashes, afterMaps: maps,
      beforeEntry: snap.entry_before, afterEntry: data[locale]?.[slug],
      beforeFailSegs: snap.target_locale_pre_fail_segs, afterFailSegs,
      targetLocale: locale, targetSlug: slug,
      allowedFields,
      requiredHrefs: args.all('require-href'),
      forbidHrefPatterns: args.all('forbid-href-pattern'),
      minContentChars: Number(args.opt('min-content-chars') || 0),
    });
    const out = { status: res.ok ? 'PASS' : 'FAIL', slug, locale, ...res };
    const jsonOut = args.opt('json-out');
    if (jsonOut) {
      const full = path.resolve(process.cwd(), jsonOut);
      fs.mkdirSync(path.dirname(full), { recursive: true });
      fs.writeFileSync(full, JSON.stringify(out, null, 2) + '\n', 'utf8');
    }
    console.log(JSON.stringify(out, null, 2));
    return res.ok ? 0 : 1;
  }

  console.error('usage: pass --capture <file> or --verify <file>');
  return 2;
}

if (require.main === module) {
  try { process.exit(main()); } catch (e) { console.error(JSON.stringify({ status: 'ERROR', message: e.message })); process.exit(2); }
}

module.exports = { entryHashMap, diffHashMaps, entryFieldDiff, segmentFailSet, evaluateVerify };
