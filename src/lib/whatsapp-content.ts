/**
 * 渲染层 WhatsApp 链接统一改写（2026-11-30 P0-4）
 *
 * 背景（战略文件 §0.3 第 2 项 + 2026-11-30 P0 审计第 14 项）：
 *   blog-data 三语 + buying-guides 正文里仍有 365 条裸 `https://wa.me/8619880851334`，
 *   点击后没有任何上下文，客服必须重新问「哪篇文章 / 什么产品 / 多少数量」；
 *   而正文由 JSON 内容直接渲染，逐条改 365 处既易漏又污染内容资产。
 *
 * 本模块只在**渲染层**改写：
 *   - 已有 `?text=` 的链接：保留客户原有预填，只补 `#src=` 归因；
 *   - 裸链接：补 `?text=`（带文章/指南主题 + 来源）与 `#src=`；
 *   - 附加 `data-zp-content-link="1"` / `data-cf-source` / `data-zp-topic`，
 *     供全局点击监听（TrackingEvents）写入 quote_requests（status=micro_click）。
 *
 * 约束：
 *   - 纯字符串函数，无 React / 无 DOM / 无 Supabase，可在 server component 与 edge 使用；
 *   - 幂等：已带 `data-zp-content-link` 的标签原样返回，重复渲染不会叠加参数；
 *   - 不改 JSON 内容、不改 URL 路径、不动其他域名链接。
 */

export type ContentLocale = 'zh-hk' | 'en' | 'ja';

export interface WhatsAppLinkDecorateOptions {
  locale: ContentLocale;
  /** 归因来源，例如 `blog-design-file-specs` / `guide-poster-printing` */
  source: string;
  /** 文章/指南主题，进入 WhatsApp 首条预填消息 */
  topic?: string;
  /** 覆盖默认号码（默认 8619880851334） */
  phone?: string;
}

const DEFAULT_PHONE = '8619880851334';

/** 主题只保留可读部分，避免把整条 SEO title 塞进 WhatsApp 首条消息 */
export function normalizeWhatsAppTopic(topic?: string): string {
  if (!topic) return '';
  return topic
    // 去品牌后缀（三语常见写法）
    .replace(/\s*[|｜]\s*(ZprintPro|智印港|ジープリント)\s*$/i, '')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, 80);
}

function sanitizeSource(source: string): string {
  return (source || 'content')
    .trim()
    .replace(/[^\w.:-]+/g, '-')
    .replace(/-+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 80) || 'content';
}

function buildPrefill(locale: ContentLocale, topic: string, source: string): string {
  const subject = topic || (locale === 'en' ? 'printing services' : locale === 'ja' ? '印刷サービス' : '印刷服務');
  if (locale === 'en') {
    return `Hi, I'd like a quote for "${subject}".\nSource: ${source}`;
  }
  if (locale === 'ja') {
    return `「${subject}」の見積もりをお願いします。\n(Source: ${source})`;
  }
  return `你好，我想諮詢「${subject}」的報價。\n來源：${source}`;
}

function escapeAttr(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/"/g, '&quot;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

/** 统计一段 HTML 里匹配号码的 wa.me 链接数（验证用，不参与渲染） */
export function countWhatsAppLinks(html: string, phone: string = DEFAULT_PHONE): number {
  if (!html) return 0;
  const digits = phone.replace(/\D/g, '');
  const matches = html.match(new RegExp(`https?://wa\\.me/${digits}`, 'gi'));
  return matches ? matches.length : 0;
}

/**
 * 把 HTML 里的裸 WhatsApp 链接统一改写为「带上下文 + 可归因」的链接。
 *
 * @example
 *   decorateWhatsAppLinks(post.content, {
 *     locale,
 *     source: `blog-${params.slug}`,
 *     topic: post.title,
 *   })
 */
export function decorateWhatsAppLinks(html: string, options: WhatsAppLinkDecorateOptions): string {
  if (!html || !html.includes('wa.me/')) return html;

  const phone = (options.phone || DEFAULT_PHONE).replace(/\D/g, '');
  const source = sanitizeSource(options.source);
  const topic = normalizeWhatsAppTopic(options.topic);
  const prefill = encodeURIComponent(buildPrefill(options.locale, topic, source));

  // 只匹配 <a ... href="https://wa.me/<phone>...">，不碰纯文本提及
  const anchorPattern = new RegExp(
    `<a\\b([^>]*?)href="(https?:\\/\\/wa\\.me\\/${phone}[^"]*)"([^>]*)>`,
    'gi'
  );

  return html.replace(anchorPattern, (tag, before: string, href: string, after: string) => {
    // 幂等守卫：本函数已处理过的标签不再叠加
    if (/data-zp-content-link\s*=/i.test(tag)) return tag;

    const hashIndex = href.indexOf('#');
    const base = hashIndex >= 0 ? href.slice(0, hashIndex) : href;
    const hash = hashIndex >= 0 ? href.slice(hashIndex + 1) : '';

    // 已有预填（?text=）则尊重原内容，只补归因
    const nextBase = /[?&]text=/i.test(base)
      ? base
      : `${base}${base.includes('?') ? '&' : '?'}text=${prefill}`;

    const nextHash = /(^|&)src=/i.test(hash)
      ? hash
      : hash
        ? `${hash}&src=${encodeURIComponent(source)}`
        : `src=${encodeURIComponent(source)}`;

    const nextHref = `${nextBase}#${nextHash}`;
    const extraAttrs =
      ` data-zp-content-link="1"` +
      ` data-cf-source="${escapeAttr(source)}"` +
      (topic ? ` data-zp-topic="${escapeAttr(topic)}"` : '');

    // before 已含 href 之前的属性；after 为 href 之后的属性，末尾空一格不影响解析
    return `<a${before}href="${nextHref}"${after}${extraAttrs}>`;
  });
}
