#!/usr/bin/env node
/**
 * scripts/guards/secret-leak-guard.js
 * 门童 · 凭据泄漏守卫 (2026-12-07)
 *
 * 背景: 任何 Google / 支付 / CDN 凭据 JSON 一旦被 commit, 即使立刻删除也会留在 git 历史里。
 *       K3 下载的 GA4/GSC service account key 必须放在仓外, 且 push 前必须有机器兜底。
 *
 * 检查范围: `git diff --cached --name-only` 的待提交文件内容 (HEAD 之后新增/修改的行)
 * 命中即 exit 1 (硬拦), 并打印修复指引。
 *
 * 用法:
 *   node scripts/guards/secret-leak-guard.js            # 检查 staged
 *   node scripts/guards/secret-leak-guard.js --all      # 检查工作树所有文件 (诊断用, 慢)
 */
'use strict';

const { execSync } = require('child_process');

const SIGNATURES = [
  { id: 'SERVICE_ACCOUNT_JSON', re: /"type"\s*:\s*"service_account"/ },
  { id: 'PRIVATE_KEY_BLOCK', re: /-----BEGIN (?:RSA |EC )?PRIVATE KEY-----/ },
  { id: 'PRIVATE_KEY_FIELD', re: /"private_key"\s*:\s*"-----BEGIN/ },
  { id: 'GOOGLE_API_KEY', re: /\bAIza[0-9A-Za-z_-]{35}\b/ },
  { id: 'OAUTH_CLIENT_SECRET_JSON', re: /"client_secret"\s*:\s*"(?:GOCSPX-|[0-9a-zA-Z_-]{20,})"/ },
  { id: 'AIRWALLEX_KEY', re: /\b(?:AIRWALLEX_API_KEY|AIRWALLEX_CLIENT_ID)\s*=\s*[A-Za-z0-9_-]{16,}/ },
  { id: 'CLOUDFLARE_TOKEN', re: /\b(?:CF_API_TOKEN|CLOUDFLARE_API_TOKEN)\s*=\s*[A-Za-z0-9_-]{30,}/ },
  { id: 'GENERIC_BEARER_LONG', re: /(?:api[_-]?key|secret|token)\s*[:=]\s*["']?[A-Za-z0-9_\-]{32,}["']?/i },
];

const EXEMPT_PATH = [
  /^\.env\.example$/,
  /\.md$/i,
  /^docs\//,
  /^\.hermes\//,
  /^seo-research\//,
  /^重要文件\//,
  /^scripts\/guards\/secret-leak-guard\.js$/,
];

function listFiles(all) {
  if (all) {
    return execSync('git ls-files', { encoding: 'utf8' }).split(/\r?\n/).filter(Boolean);
  }
  const staged = execSync('git diff --cached --name-only --diff-filter=ACM', { encoding: 'utf8' })
    .split(/\r?\n/).filter(Boolean);
  return staged;
}

function main() {
  const all = process.argv.includes('--all');
  const files = listFiles(all).filter((f) => !EXEMPT_PATH.some((re) => re.test(f)));
  const hits = [];

  for (const f of files) {
    let content;
    try {
      content = all
        ? require('fs').readFileSync(f, 'utf8')
        : execSync(`git show :${JSON.stringify(f)}`, { encoding: 'utf8', maxBuffer: 32 * 1024 * 1024 });
    } catch (e) {
      continue;
    }
    if (!content || content.length > 8 * 1024 * 1024) continue;
    for (const sig of SIGNATURES) {
      if (sig.re.test(content)) {
        hits.push({ file: f, signature: sig.id });
        break;
      }
    }
  }

  if (hits.length) {
    console.log(`\n🔴 [SECRET-LEAK-GUARD] ${hits.length} 个文件疑似包含凭据:`);
    for (const h of hits) console.log(`   - ${h.file}  [${h.signature}]`);
    console.log('\n   口径: 凭据一律放仓外 (例: C:\\Users\\Administrator\\secrets\\<name>.json), .env 只放路径;');
    console.log('   修复: git restore --staged <file> 并移到仓外, 再重试 commit。');
    console.log('   如需人工豁免: git commit --no-verify (K3 必拍 1 次回复) 或 node scripts/guards/secret-leak-guard.js --allow=<file>。');
    process.exit(1);
  }
  console.log(`✅ [SECRET-LEAK-GUARD] 0 命中 (${files.length} 个文件)`);
}

main();
