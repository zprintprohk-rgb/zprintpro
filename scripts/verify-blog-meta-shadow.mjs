#!/usr/bin/env node
/**
 * scripts/verify-blog-meta-shadow.mjs — zh-hk Blog legacy 英文 meta 遮蔽修复验收器（纯 Node 标准库）
 *
 * 背景根因：src/app/[locale]/blog/[slug]/page.tsx getPostData 中 description 优先序为
 *   legacyPost?.description || jsonEntry?.description || meta?.excerpt?.[locale] || ''
 * 导致 page.tsx 内联 posts['zh-hk'] 的英文 description 覆盖 blog-data/zh-hk.json 的繁中 description。
 *
 * 用法:
 *   node scripts/verify-blog-meta-shadow.mjs --selftest             # 纯离线自检
 *   node scripts/verify-blog-meta-shadow.mjs                        # 离线静态盘点（报告模式，exit 0）
 *   node scripts/verify-blog-meta-shadow.mjs --online               # 线上实抓 27 个目标 URL（报告模式，exit 0，不拦截）
 *   node scripts/verify-blog-meta-shadow.mjs --online --expect-fixed # 部署后验收：任一目标仍英文/含残迹则 exit 1
 */
import fs from 'node:fs';
import vm from 'node:vm';
import https from 'node:https';

const SCRUB_RE = /\d+\s*-\s*多|超過多年/;
const EXTRA_ARTIFACT_SLUGS = [
  'wedding-invitation-envelope-printing-guide',
  'cosmetic-card-boxes-gang-run-japan',
];

function extractPostsObject(tsSource) {
  const marker = 'const posts: Record<string, Record<string, { title: string; description: string; date: string; category: string; content: string }>> = {';
  const start = tsSource.indexOf(marker);
  if (start < 0) throw new Error('posts declaration marker not found');
  const eqIdx = tsSource.indexOf('= {', start);
  const braceStart = eqIdx >= 0 ? eqIdx + 2 : tsSource.indexOf('{', start);
  let depth = 0, end = -1, inStr = null, esc = false;
  for (let i = braceStart; i < tsSource.length; i++) {
    const ch = tsSource[i];
    if (inStr) {
      if (esc) esc = false;
      else if (ch === '\\') esc = true;
      else if (ch === inStr) inStr = null;
      continue;
    }
    if (ch === "'" || ch === '"' || ch === '`') { inStr = ch; continue; }
    if (ch === '{') depth++;
    else if (ch === '}') { depth--; if (depth === 0) { end = i + 1; break; } }
  }
  if (end < 0) throw new Error('posts object closing brace not found');
  return vm.runInNewContext('(' + tsSource.slice(braceStart, end) + ')');
}

function countCjk(s) {
  return (String(s || '').match(/[一-鿿]/g) || []).length;
}
function countLatin(s) {
  return (String(s || '').match(/[A-Za-z]/g) || []).length;
}
function isEnglishLike(s) {
  return countCjk(s) < 10 && countLatin(s) > 25;
}
function hasZhMetaArtifact(s) {
  return SCRUB_RE.test(s) || String(s || '').includes('型代');
}
function extractMetaDescription(html) {
  const tags = String(html || '').match(/<meta\b[^>]*>/gi) || [];
  for (const t of tags) {
    const nm = t.match(/\bname\s*=\s*(?:"([^"]*)"|'([^']*)')/i);
    const nameVal = nm ? (nm[1] ?? nm[2]) : '';
    if (nameVal.toLowerCase() !== 'description') continue;
    const cm = t.match(/\bcontent\s*=\s*(?:"([^"]*)"|'([^']*)')/i);
    if (!cm) return '';
    return (cm[1] ?? cm[2]).replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&amp;/g, '&');
  }
  return '';
}

function selftest() {
  const checks = [];
  const ck = (n, c) => checks.push([n, Boolean(c)]);
  ck('meta_desc_name_after_content', extractMetaDescription('<meta content="你好世界" name="description"/>') === '你好世界');
  ck('meta_desc_single_quotes_and_entities', extractMetaDescription("<meta name='description' content='It&#x27;s A&amp;B'/>") === "It's A&B");
  ck('scrub_re_catches_artifacts_not_real_ranges', hasZhMetaArtifact('提供 1,000-多個定制') && hasZhMetaArtifact('超過多年') && hasZhMetaArtifact('型代不要') && !hasZhMetaArtifact('提供 100-500個定制，型式不限'));
  ck('english_like_threshold', isEnglishLike('Detailed specifications and strategies for MTR advertising.') && !isEnglishLike('深入比較香港印刷公司價格與品質與交貨速度，找到合適合作夥伴。'));
  const posts = extractPostsObject(`const posts: Record<string, Record<string, { title: string; description: string; date: string; category: string; content: string }>> = { 'zh-hk': { 'a': { description: 'one' }, 'a': { description: 'two' } }, 'en': {} };`);
  ck('vm_eval_last_duplicate_key_wins_like_js', posts['zh-hk']['a'].description === 'two' && Object.keys(posts['zh-hk']).length === 1);

  const ok = checks.every(([, c]) => c);
  for (const [n, c] of checks) console.log(`[selftest] ${c ? 'PASS' : 'FAIL'} ${n}`);
  console.log(JSON.stringify({ status: ok ? 'PASS' : 'FAIL', passed: checks.filter(([, c]) => c).length, total: checks.length }));
  return ok ? 0 : 1;
}

function getLive(url) {
  return new Promise((resolve) => {
    const req = https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; ZP-MetaVerify/1.0)' }, timeout: 25000 }, (res) => {
      let data = '';
      res.setEncoding('utf8');
      res.on('data', (c) => { data += c; });
      res.on('end', () => resolve({ status: res.statusCode || 0, body: data }));
    });
    req.on('timeout', () => req.destroy());
    req.on('error', (e) => resolve({ status: -1, body: String(e) }));
  });
}

async function main() {
  const args = process.argv.slice(2);
  if (args.includes('--selftest')) return selftest();

  const pagePath = 'src/app/[locale]/blog/[slug]/page.tsx';
  const posts = extractPostsObject(fs.readFileSync(pagePath, 'utf8'));
  const legacyZh = posts['zh-hk'] || {};
  const enSlugs = Object.entries(legacyZh)
    .filter(([, lp]) => isEnglishLike(lp?.description))
    .map(([slug]) => slug);

  if (!args.includes('--online')) {
    const out = { mode: 'offline_static_report', legacy_zh_keys: Object.keys(legacyZh).length, english_like_legacy_slugs_count: enSlugs.length, english_like_legacy_slugs: enSlugs, note: 'Pre-fix these legacy strings shadow JSON description at runtime; post-fix run --online --expect-fixed.' };
    console.log(JSON.stringify(out, null, 1));
    return 0;
  }

  const expectedSet = [...new Set([...enSlugs, ...EXTRA_ARTIFACT_SLUGS])];
  const results = [];
  const concurrency = 4;
  for (let i = 0; i < expectedSet.length; i += concurrency) {
    const chunk = expectedSet.slice(i, i + concurrency);
    const part = await Promise.all(chunk.map(async (slug) => {
      const url = `https://zprintpro.com/zh-hk/blog/${slug}/`;
      const r = await getLive(url);
      const meta = extractMetaDescription(r.body);
      const ok = r.status === 200 && countCjk(meta) >= 15 && !isEnglishLike(meta) && !hasZhMetaArtifact(meta);
      return { slug, url, http: r.status, meta_len: meta.length, cjk_chars: countCjk(meta), english_like: isEnglishLike(meta), has_artifact: hasZhMetaArtifact(meta), pass: ok, meta_head: meta.slice(0, 80) };
    }));
    results.push(...part);
  }
  const passCount = results.filter((r) => r.pass).length;
  const out = {
    mode: args.includes('--expect-fixed') ? 'online_acceptance_strict' : 'online_baseline_report',
    urls_checked: results.length,
    pass_count: passCount,
    fail_count: results.length - passCount,
    failing_slugs: results.filter((r) => !r.pass).map((r) => ({ slug: r.slug, http: r.http, cjk: r.cjk_chars, english_like: r.english_like, artifact: r.has_artifact, meta_head: r.meta_head })),
  };
  console.log(JSON.stringify(out, null, 1));
  if (args.includes('--expect-fixed')) return out.fail_count === 0 ? 0 : 1;
  return 0;
}

process.exit(await main());
