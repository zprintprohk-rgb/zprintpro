#!/usr/bin/env node
/**
 * scripts/safe-push.mjs — 唯一允许的生产 push 入口 (K3 2026-12-08 §0.25.11)
 *
 * 背景: 2026-12-08 实测一次 4 分钟撞车 —— push-gate-check 报 BLOCKED, 但命令用 `;` 串联
 * 导致 git push 仍执行。本脚本把「门禁 → 推送」做成原子操作: 门禁不过就**不推送**。
 *
 * 用法:
 *   node scripts/safe-push.mjs            # 默认 origin_ssh
 *   node scripts/safe-push.mjs origin     # 指定 remote
 *
 * 退出码: 0 = 已推送或窗口已开; 1 = 门禁拦下 (未推送); 2 = push 失败
 */
import { execFileSync } from 'node:child_process';

const remote = process.argv[2] || 'origin_ssh';

function run(cmd, args) {
  return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit'] }).trim();
}

// 1) 攒批检查: 至少 1 个 commit 待推
let ahead = '';
try {
  execFileSync('git', ['fetch', '--quiet', remote], { stdio: 'ignore' });
  ahead = run('git', ['log', `${remote}/main..HEAD`, '--oneline']);
} catch {
  console.error('[safe-push] 无法读取远端 main (fetch 失败)。');
  process.exit(1);
}
if (!ahead) {
  console.log('[safe-push] 无待推 commit — nothing to do.');
  process.exit(0);
}
console.log(`[safe-push] 待推 ${ahead.split('\n').length} 个 commit`);

// 2) 门禁: 10min 防撞 (§0.25.11)
let gateOk = false;
try {
  execFileSync(process.execPath, ['scripts/push-gate-check.mjs', remote], { stdio: 'inherit' });
  gateOk = true;
} catch {
  gateOk = false;
}
if (!gateOk) {
  console.error('[safe-push] 门禁未过 — 未推送。commit 留在本地, 下一周期再推 (§0.25.11)。');
  process.exit(1);
}

// 3) 推送
try {
  execFileSync('git', ['push', remote, 'main'], { stdio: 'inherit' });
  console.log('[safe-push] push OK');
} catch {
  console.error('[safe-push] git push 失败 — 检查网络/远端。');
  process.exit(2);
}

// 4) 2026-12-14: 记录真实 push 时刻。
// 背景: CF Pages 会为同一个 head 重新创建 check-run (12-14 实测 20:20 创建、20:22 被替换),
// push-gate 以 check-run 时间为「上次 push」→ 重跑一次 build 就把 10min 窗口重置,
// 导致已满足间隔的 push 被卡死。这里落一份权威记录, gate 优先读它。
try {
  const fs = await import('node:fs');
  const head = execFileSync('git', ['rev-parse', 'HEAD'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
  fs.appendFileSync('.hermes/logs/push-events.jsonl',
    JSON.stringify({ sha: head, remote, pushed_at: new Date().toISOString() }) + '\n', 'utf8');
} catch {
  console.error('[safe-push] 警告: push-events 记录写入失败 (push 已成功, 不影响部署)');
}
