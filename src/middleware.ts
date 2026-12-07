/**
 * Next.js Middleware
 * - 统一URL规范：非www + https + 尾部斜杠
 * - 修复 /quote 无斜杠 → /quote/（带查询参数场景）
 * - 修复缺少 locale 前缀的路径（如 /about/ → /zh-hk/about/）
 * - 确保单次301直达，避免重定向链
 * - 添加 Security Headers
 * 
 * 执行顺序（优先级递减）：
 *   1. www → non-www
 *   2. HTTP → HTTPS
 *   3. 缺少 locale 前缀 → 添加默认 locale
 *   4. /quote 无斜杠 → /quote/（带查询参数）
 *   5. 全局尾部斜杠兜底
 * 
 * 每个条件匹配后立即 return，确保单次重定向
 */

import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

// 需要强制加斜杠的 quote 路径（不包含文件扩展名）
const BARE_QUOTE_PATHS = ['/quote', '/en/quote', '/ja/quote', '/zh-hk/quote'];

// 支持的 locale 列表
const LOCALES = ['/zh-hk/', '/en/', '/ja/'];

// 默认 locale（香港繁中）
const DEFAULT_LOCALE = '/zh-hk/';

// A/B 测试（2026-10-15 A2 CPU 治理起全客户端化）: 文案变体常量在 lib/analytics.ts,
// 分组由客户端（HeroBanner useEffect 内）自持 cookie, SSR 恒渲染 A 变体;
// middleware 不再注入 A/B cookie 与响应头（此前每个响应 Set-Cookie 导致 CF 边缘无法缓存 HTML）。
// 详情见 docs/2026-10-15-cf-workers-cpu-limit-root-cause-and-plan.md
/**
 * quote?product=xxx → /product/xxx/ 产品 slug 映射表
 * 所有通过 /quote?product=xxx 被错误索引的页面，301 跳转到正确的产品详情页
 */
const QUOTE_PRODUCT_MAP: Record<string, string> = {
  'kraft-paper-bags': '/product/kraft-paper-bags/',
  'kraft-paper-packaging-box': '/product/kraft-paper-packaging-box/',
  // 2026-07-22 v6: gift-boxes 合并进 rigid-boxes (K3 拍板, GSC 28天数据互相抢词)
  'gift-boxes': '/product/rigid-boxes/',
  'cosmetic-boxes': '/product/cosmetic-boxes/',
  'gift-bags': '/product/gift-bags/',
  'mailer-boxes': '/product/mailer-boxes/',
  'rigid-boxes': '/product/rigid-boxes/',
  'drawer-slide-gift-box': '/product/rigid-boxes/',
  'gang-run-card-boxes': '/product/gang-run-card-boxes/',
  'magnetic-closure-gift-box': '/product/magnetic-closure-gift-box/',
  'electronics-packaging-box': '/product/electronics-packaging-box/',
  'food-boxes': '/product/food-boxes/',
  'folding-boxes': '/product/folding-boxes/',
  'waterproof-stickers': '/product/waterproof-stickers/',
  'die-cut-stickers': '/product/die-cut-stickers/',
  'removable-stickers': '/product/removable-stickers/',
  'security-stickers': '/product/security-stickers/',
  'transparent-stickers': '/product/transparent-stickers/',
  'small-batch-stickers': '/product/small-batch-stickers/',
  'foil-stickers': '/product/foil-stickers/',
  'roll-stickers': '/product/roll-stickers/', // 2026-10-12 新建
  'fluorescent-stickers': '/product/roll-stickers/', // 2026-10-12 退役 301 收拢 (K3 拍板)
  'display-posters': '/product/display-posters/',
  'outdoor-posters': '/product/outdoor-posters/',
  'a2-posters': '/product/a2-posters/',
  'a1-posters': '/product/a1-posters/',
  'art-posters': '/product/art-posters/',
  'adhesive-posters': '/product/adhesive-posters/',
  'perfect-bound-books': '/product/perfect-bound-books/',
  'saddle-stitch-booklets': '/product/saddle-stitch-booklets/',
  'hardcover-books': '/product/hardcover-books/',
  'custom-calendars': '/product/custom-calendars/',
  'wall-calendars': '/product/wall-calendars/',
  'desk-calendars': '/product/desk-calendars/',
  'same-day-flyers': '/product/same-day-flyers/',
  'thick-paper-flyers': '/product/thick-paper-flyers/',
  'folded-leaflets': '/product/folded-leaflets/',
  'a4-flyers': '/product/a4-flyers/',
  'a5-flyers': '/product/a5-flyers/',
  'business-envelopes': '/product/business-envelopes/',
  'colored-envelopes': '/product/colored-envelopes/',
  'large-envelopes': '/product/large-envelopes/',
  // 2026-09-22 SKU 压缩: mesh-banners 下架, 收拢到 outdoor-vinyl-banners (K3 指令)
  'mesh-banners': '/product/outdoor-vinyl-banners/',
  'outdoor-vinyl-banners': '/product/outdoor-vinyl-banners/',
  'roll-up-banners': '/product/roll-up-banners/',
  'paper-bags': '/product/paper-bags/',
  'white-card-bags': '/product/white-card-bags/',
  'eco-paper-bags': '/product/eco-paper-bags/',
  // === Business Cards → Greeting Cards (v3.2 §11 战略修正, 2026-08-18) ===
  // 咭片/名片 → 归并到贺卡 (K3 8/17 05:32 拍板 + 9/8 §0.0 终裁)
  // 9/8 紧急 404 修复: 原全指 /product/greeting-cards/ 但该产品页不存在 (1:1 改名 slug 或类目页承接)
  'premium-business-cards': '/product/premium-greeting-cards/',
  'thick-business-cards-400g': '/product/thick-greeting-cards-400g/',
  'foil-business-cards': '/product/foil-greeting-cards/',
  'spot-uv-business-cards': '/product/spot-uv-greeting-cards/',
  'matte-business-cards': '/product/matte-greeting-cards/',
  'rounded-corner-cards': '/product/rounded-corner-greeting-cards/',
  'double-sided-cards': '/category/greeting-cards/',
  'same-day-business-cards': '/category/greeting-cards/',
  'eco-business-cards': '/category/greeting-cards/',
  // === Handle Bags ===
  'handle-bags': '/product/handle-bags/',
  'small-bags': '/product/small-bags/',
  'large-bags': '/product/large-bags/',
  // === Eco Flyers ===
  'eco-flyers': '/product/eco-flyers/',
  'double-sided-flyers': '/product/double-sided-flyers/',
  // === Red Packets ===
  'foil-red-packets': '/product/foil-red-packets/',
  'embossed-red-packets': '/product/embossed-red-packets/',
  'custom-red-packets': '/product/custom-red-packets/',
  'cartoon-red-packets': '/product/cartoon-red-packets/',
  'eco-red-packets': '/product/eco-red-packets/',
  'large-red-packets': '/product/large-red-packets/',
  // === Mini Calendars ===
  'mini-calendars': '/product/mini-calendars/',
  'photo-frame-calendars': '/product/photo-frame-calendars/',
  'magnetic-calendars': '/product/magnetic-calendars/',
  // === Menus ===
  'pvc-menus': '/product/pvc-menus/',
  'laminated-menus': '/product/laminated-menus/',
  'hardcover-menus': '/product/hardcover-menus/',
  'drink-menus': '/product/drink-menus/',
  // 2026-09-22 SKU 压缩: disposable-menus 下架, 收拢到 laminated-menus (K3 指令)
  'disposable-menus': '/product/laminated-menus/',
  // === Additional Banners ===
  'adhesive-banners': '/product/adhesive-banners/',
  'vehicle-wraps': '/product/vehicle-wraps/',
  // === Books ===
  'catalog-printing': '/product/catalog-printing/',
  'spiral-notebooks': '/product/spiral-notebooks/',
  // === Envelopes ===
  'pearl-envelopes': '/product/pearl-envelopes/',
  // === Educational ===
  'exercise-books': '/product/exercise-books/',
  'certificates': '/product/certificates/',
  'school-flyers': '/product/school-flyers/',
  'textbooks': '/product/textbooks/',
};
// 2026-10-28 K3 拍板 P2-CONSOL-01: packaging-box-price-2026 退役 301 收拢到 pricing-2026 (en/zh-hk/ja 三语)
const RETIRED_BLOG_REDIRECTS: Record<string, string> = {
  'packaging-box-price-2026': '/blog/packaging-box-pricing-2026/',
};

// 2026-10-12 K3 拍板 SKU 压缩: 退役 PDP 直接 URL 301 收拢 (不影响 QUOTE_PRODUCT_MAP 既有映射)
// 2026-10-12 17:5x K3 拍板①改指真 PDP: 原 place-cards/wedding-invitations/greeting-cards
//   均非产品 SKU (仅分类页, 链终态 404 实锤 _chain_probe.py) → 改指现存最强相关真 PDP
const RETIRED_PRODUCT_REDIRECTS: Record<string, string> = {
  'fluorescent-stickers': '/product/roll-stickers/',
  'drink-tokens': '/product/premium-greeting-cards/',
  'cafe-table-cards': '/product/premium-greeting-cards/',
  'wedding-place-cards': '/product/premium-greeting-cards/',
  'save-the-date-cards': '/product/foil-wedding-invitations/',
  'wedding-seating-charts': '/product/foil-wedding-invitations/',
  'wedding-suite-bundle': '/product/foil-wedding-invitations/',
  'eco-tote-bag': '/product/paper-bags/',
  'postcard-set': '/product/premium-greeting-cards/',
};

export async function middleware(request: NextRequest) {
  const url = request.nextUrl.clone();
  const host = request.headers.get('host') || '';

  // 优先级1：www → 非www（301，立即返回）
  if (host === 'www.zprintpro.com') {
    url.host = 'zprintpro.com';
    return NextResponse.redirect(url, 301);
  }

  // 优先级2：HTTP → HTTPS（301，立即返回）
  // Dev 环境 localhost 跳过（无 SSL，curl 测试用）
  if (url.protocol === 'http:' && url.hostname !== 'localhost' && url.hostname !== '127.0.0.1') {
    url.protocol = 'https:';
    return NextResponse.redirect(url, 301);
  }

  const { pathname } = url;
  const isFile = /\.\w+$/.test(pathname);

  // 跳过静态文件/API路径的尾部斜杠处理
  if (
    pathname.startsWith('/_next') ||
    pathname.startsWith('/api') ||
    pathname.startsWith('/images') ||
    pathname.startsWith('/favicon.ico') ||
    pathname.startsWith('/robots.txt') ||
    pathname.startsWith('/sitemap') ||
    pathname.startsWith('/manifest.json') ||
    // 2026-07-24 M3 v9 任务卡: hidden internal tools (无 locale prefix 直达)
    pathname.startsWith('/quote-desk')
  ) {
    return thisResponseWithAbHeaders(request);
  }

  // 优先级2.5：非ASCII字符路径（日文/中文）→ 重定向到日文首页
  // 产品页价格标签中的日文字符（如 /個から、/個起）被搜索引擎错误索引为URL
  // 这些路径不存在，需要301重定向避免404
  const hasNonAscii = /[^\x00-\x7F]/.test(pathname);
  if (hasNonAscii && !pathname.startsWith('/ja') && !pathname.startsWith('/zh-hk') && !pathname.startsWith('/en')) {
    url.pathname = '/ja/';
    return NextResponse.redirect(url, 301);
  }

  // 优先级2.6：{locale} 字面量路径 → 重定向到英文版
  // 搜索引擎或外部工具错误地将模板变量 {locale} 当作实际URL路径
  if (pathname.startsWith('/{locale}')) {
    url.pathname = pathname.replace('/{locale}', '/en');
    if (!url.pathname.endsWith('/')) {
      url.pathname += '/';
    }
    return NextResponse.redirect(url, 301);
  }

  // 优先级2.65：退役 PDP slug → 301 收拢 (K3 2026-10-12 拍板: 荧光→卷裝 + Tier1 八收拢)
  const retiredMatch = pathname.match(/^\/(zh-hk|en|ja)\/product\/([a-z0-9-]+)\/?$/);
  if (retiredMatch) {
    const target = RETIRED_PRODUCT_REDIRECTS[retiredMatch[2]];
    if (target) {
      url.pathname = `/${retiredMatch[1]}${target}`;
      return NextResponse.redirect(url, 301);
    }
  }


  // 优先级2.66：退役 blog slug → 301 收拢 (K3 2026-10-28 P2-CONSOL-01)
  const retiredBlogMatch = pathname.match(/^\/(zh-hk|en|ja)\/blog\/([a-z0-9-]+)\/?$/);
  if (retiredBlogMatch) {
    const blogTarget = RETIRED_BLOG_REDIRECTS[retiredBlogMatch[2]];
    if (blogTarget) {
      url.pathname = `/${retiredBlogMatch[1]}${blogTarget}`;
      return NextResponse.redirect(url, 301);
    }
  }

  // 优先级3：locale 大小写归一化 — zh-HK/zh-hk/ 等统一为小写
  // hreflang 声明中用 zh-HK（IANA 标签标准是大小写敏感的），
  // 但路由只识别小写 zh-hk。Google 可能索引大写版本。
  const localeMatchCase = pathname.match(/^\/(zh-HK|ZH-HK|Zh-Hk)\b/);
  if (localeMatchCase) {
    url.pathname = pathname.replace(/^\/(zh-HK|ZH-HK|Zh-Hk)\b/, '/zh-hk');
    return NextResponse.redirect(url, 301);
  }

  // 优先级4：缺少 locale 前缀 → 添加默认 locale（如 /about/ → /zh-hk/about/，301）
  // 检查是否以已知 locale 开头
  const hasLocale = LOCALES.some(locale => pathname === locale.slice(0, -1) || pathname.startsWith(locale));
  if (!hasLocale && !isFile) {
    // 确保路径以斜杠开头和结尾，以便拼接
    let cleanPath = pathname;
    if (!cleanPath.endsWith('/')) {
      cleanPath += '/';
    }
    url.pathname = DEFAULT_LOCALE + cleanPath.substring(1); // 去掉开头的 / 避免双斜杠
    // 保留查询参数
    return NextResponse.redirect(url, 301);
  }

  // 优先级4：/quote 无斜杠 → /quote/（保留查询参数，301）
  // Next.js trailingSlash: true 不处理查询参数前的路径，需手动处理
  if (BARE_QUOTE_PATHS.includes(pathname)) {
    url.pathname += '/';
    return NextResponse.redirect(url, 301);
  }

  // 优先级5：quote?product=xxx → /{locale}/product/xxx/ 301重定向
  // 核心SEO修复：如果quote页面有product参数，直接跳转到产品详情页
  const isQuotePath = /^\/(zh-hk|en|ja)\/quote\/?$/.test(pathname);
  if (isQuotePath) {
    const product = url.searchParams.get('product');
    if (product && QUOTE_PRODUCT_MAP[product]) {
      // 提取当前的 locale
      const localeMatch = pathname.match(/^\/(zh-hk|en|ja)/);
      const locale = localeMatch ? localeMatch[1] : 'zh-hk';
      url.pathname = `/${locale}${QUOTE_PRODUCT_MAP[product]}`;
      // 移除 product 查询参数，避免传递
      url.searchParams.delete('product');
      url.searchParams.delete('locale');
      return NextResponse.redirect(url, 301);
    }
  }

  // 优先级6：全局尾部斜杠兜底（对非文件路径，301）
  if (!pathname.endsWith('/') && !isFile) {
    url.pathname += '/';
    return NextResponse.redirect(url, 301);
  }

  // 无重定向：添加 Security Headers + A/B 分组 cookie
  return thisResponseWithAbHeaders(request);
}

async function thisResponseWithAbHeaders(request: NextRequest) {
  const response = NextResponse.next();
  response.headers.set('X-Frame-Options', 'DENY');
  response.headers.set('X-Content-Type-Options', 'nosniff');
  response.headers.set('Referrer-Policy', 'strict-origin-when-cross-origin');
  response.headers.set(
    'Content-Security-Policy',
    // 2026-12-07: 原 CSP 只放行 plausible.io, 把 GA4 全封 (script-src 无 googletagmanager /
    // connect-src 无 google-analytics) → GA4 属性 537725675 30 天仅 16 sessions。
    // 现补 GA4 白名单, 与 layout.tsx 的 gtag 注入配套; Plausible 并存。
    "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval' https://plausible.io https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self'; connect-src 'self' https://*.supabase.co https://plausible.io https://www.google-analytics.com https://region1.google-analytics.com https://analytics.google.com https://stats.g.doubleclick.net; frame-src 'self';"
  );

  // 2026-10-15 A2: A/B cookie/header 注入已移除（全客户端化, 见文件头注释）; 安全头保留
  return response;
}

export const config = {
  matcher: [
    '/((?!_next|api|images|favicon.ico|robots.txt|sitemap|manifest.json).*)',
  ],
};