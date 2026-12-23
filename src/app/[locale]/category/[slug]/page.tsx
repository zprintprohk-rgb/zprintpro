/**
 * 产品分类页 (PLP - Product Listing Page)
 * 对标 e-print.com.hk 二级页面布局
 * 顶部 1320×300 banner → 左侧分类导航 → 右侧 3列产品卡片（最多6个SKU）
 */

import { Metadata } from 'next';
import { notFound } from 'next/navigation';
import {
  getCategoryBySlug,
  getProductsByCategory,
  getCategoryName,
  categories,
  products
} from '@/data/products';
import {
  generateCategoryMetadata,
  generateBreadcrumbJsonLd,
  generateBusinessJsonLd,
  Locale
} from '@/lib/seo';
import {
  generateCategoryItemListJsonLd,
  generateHowToJsonLd,
  generateSpeakableJsonLd,
  getCategoryHowToSteps,
  standardSpeakableSelectors,
} from '@/lib/seo/schema-extensions';
import Image from 'next/image';
import { JsonLd } from '@/components/JsonLd';
import { CategorySidebar } from '@/components/category/CategorySidebar';
import { CategoryProductsPanel } from '@/components/category/CategoryProductsPanel';
import { CategoryPillarContent, generateFaqSchema } from '@/components/CategoryPillarContent';
import { CategoryConversionBlocks } from '@/components/category/CategoryConversionBlocks';
import { getConversionBlocks, getConversionFaqs } from '@/data/category-conversion-blocks';
import { CategoryIndustries } from '@/components/category/CategoryIndustries';
import { CategorySharpHooks } from '@/components/category/CategorySharpHooks';
import { CategoryViewTracker } from '@/components/tracking/CategoryViewTracker';
import { RegionalContent, RegionalCta, RegionalTrustBadges } from '@/components/seo/RegionalContent';
import { CategoryPageV9 } from './v9/CategoryPageV9';

// 生成静态参数 - 13分类 × 3语言 = 39个路径
// 2026-10-15 A2 CPU 治理: 未知 slug 一律静态 404 (dynamicParams=false),
// 不再为扫描器/猜测 URL 做动态渲染 (此前免费层 10ms CPU 下致 1102/500)
export const dynamicParams = false;

export function generateStaticParams() {
  const params: { locale: string; slug: string }[] = [];

  const locales: Locale[] = ['zh-hk', 'en', 'ja'];
  const categorySlugs = categories.map((c) => c.slug);

  locales.forEach((locale) => {
    categorySlugs.forEach((slug) => {
      params.push({ locale, slug });
    });
  });

  return params;
}

// 生成页面元数据
export async function generateMetadata({
  params,
}: {
  params: { locale: Locale; slug: string };
}): Promise<Metadata> {
  const { locale, slug } = params;
  const category = getCategoryBySlug(slug);

  if (!category) {
    return { title: 'Not Found' };
  }

  return generateCategoryMetadata(locale, category.slug, category.name, category.nameEn, category.nameJa);
}

// 2026-12-22 P1-1: FAQPage JSON-LD answer text 剥 inline markdown 链接语法 [label](url) -> label
const stripInlineMd = (s: string) => (s || '').replace(/\[([^\]]+)\]\(([^)]+)\)/g, '$1');

// 分类页组件
// 2026-09-22 Cloudflare Workers CPU 修复: 不再服务端读 searchParams (排序/分页下沉客户端
// CategoryProductsPanel)。此前因 searchParams 本页被强制动态 SSR, 39 个类目页每次请求烧
// Worker CPU (免费版 10ms/请求, 24h 超限 100+ 次)。改为纯静态 SSG 后初始 HTML 与改造前
// 默认视图一致 (全部产品卡 +  popularity 顺序), SEO 无损。
export default function CategoryPage({
  params,
}: {
  params: { locale: Locale; slug: string };
}) {
  const { locale, slug } = params;
  const category = getCategoryBySlug(slug);

  // 分类不存在时返回404
  if (!category) {
    notFound();
  }

  // 获取分类下的产品
  const categoryProducts = getProductsByCategory(slug);

  // 类目名 (per locale)
  const localizedCategoryName = locale === 'zh-hk'
    ? category.name
    : locale === 'en'
      ? (category.nameEn || category.name)
      : (category.nameJa || category.name);

  // 排序/分页已下沉客户端 CategoryProductsPanel (2026-09-22 CPU 修复), 服务端仅按 popularity 原序输出

  // 获取分类名称
  const categoryName = getCategoryName(category, locale);

  // 自定义 H1 映射（按 v5 doc, 10 category × 3 locale = 30 个 custom H1）
  // 主营 6 (stickers/flyers/packaging/paper-bags/red-packets/labels-as-stickers-sub) + 次要 4 (posters/banners/menus/books/educational)
  // 不优化 (P3 跳过): stickers / calendars / envelopes / notebooks
  // 2026-07-09 PM+UX+SEO 美国市场优化 v5: en 全部类目 H1 加 "Free Shipping + Made for USA + FedEx/DHL" sharp hook
  const customH1Map: Record<string, Record<string, string>> = {
    'packaging': {
      // 2026-09-30 B1/D2 批: H1 头部词前置 (包裝盒訂製/custom packaging boxes/パッケージ印刷)
      'zh-hk': '香港包裝盒訂製 — 食品紙盒 / 食品紙袋 / 防油紙卡 / 禮盒 / 彩盒',
      'en': 'Custom Packaging Boxes Made for USA · Food-Safe Paper Boxes / Bags / Greaseproof Cards',
      'ja': 'パッケージ印刷 カスタム — 食品用紙箱 / 紙袋 / 耐油カード / ギフト箱',
    },
    'paper-bags': {
      'zh-hk': '香港牛皮紙袋訂製 — 牛皮紙袋 / 白卡紙袋 / 精品紙袋 / 環保紙袋',
      'en': 'Custom Paper Bags Free Shipping $99+ · 10 MOQ FSC Kraft Eco-Friendly',
      'ja': '紙袋印刷 カスタム — クラフト / ホワイトカード / エコ / ギフト',
    },
'flyers': {
      // 2026-07-09 SEO 复盘 v3: 即日 + 數碼快印前置 (吸收原本独立 nav 「即日服務」权重)
      // 2026-07-09 v5 美国市场: 加 Free Shipping + FedEx Ground + Same Day sharp hook
      'zh-hk': '香港 A5 宣傳單張印刷 — A4/A5 數碼快印 / 摺頁 / 開業傳單 / 24 小時急件',
      en: 'China Catalog Printing Free Shipping over $99 · 10 MOQ A4/A5 Digital + FedEx Ground · Catalog Printing China',
      ja: '香港即日チラシ印刷 — A4/A5 デジタル+オフセット / 折込 / 開業チラシ / 24時間特急',
    },
    'menus': {
      'zh-hk': '香港菜單印刷 — PVC菜單 / 紙質菜單 / 精裝菜單 / 一次性菜單',
      // 2026-09-30 B4 批: en H1 补「Menu Printing」头词 + MOQ 100→10 对齐 products.ts (pvc-menus minQuantity=10)
      'en': 'Menu Printing Free Shipping $99+ · 10 MOQ Waterproof PVC + Hardcover · Made for USA Restaurants',
      'ja': 'メニュー印刷 カスタム — PVC / 紙 / ハードカバー / 使い捨て',
    },
    'red-packets': {
      // 2026-08-30 K3 12:00 拍板窗 #3 + K3 12:51 暗示 "早执行 早收益": 加 11月前就位季节军令状 + 燙金 T1 词
      'zh-hk': '香港利是封印刷定製 11月前就位 — 燙金利是封 / 賀年紅包 / 卡通利是封 / 企業LOGO',
      'en': 'Custom Lai See Red Packets · 100 MOQ Foil in place by November + CNY Wedding · USA Chinese Communities',
      'ja': 'ポチ袋印刷 カスタム 11月前就位 — 箔押し / 旧正月 / キャラクター / 企業ロゴ',
    },
    'stickers': {
      'zh-hk': '香港小批量貼紙印刷定製 — 防水貼紙 / 透明貼紙 / 異形貼紙 / 標籤貼紙',
      'en': 'Small Batch Sticker Printing Free Shipping $99+ · 10 MOQ Die-Cut Vinyl Waterproof · Made for USA Small Business',
      'ja': 'ダイカットステッカー 防水印刷 — 防水 / 透明 / ダイカット / 商品ラベル',
    },
    'posters': {
      'zh-hk': '香港 A2 海報印刷 — A1/A2 海報 / 戶外海報 / 展覽海報 / 大圖輸出',
      'en': 'Custom Posters Free Shipping $99+ · A1/A2 Outdoor Waterproof 1 MOQ · USA Trade Show',
      'ja': 'ポスター印刷 カスタム — A1/A2 / 屋外 / 展示 / 大判出力',
    },
    'banners': {
      'zh-hk': '香港摺頁印刷 — 易拉寶 / 戶外橫幅 / 摺頁印刷 / 展覽橫幅 / 車身廣告',
      'en': 'Custom Banners Free Shipping $99+ · 1 MOQ Roll-Up X-Stand Waterproof UV · USA Trade Show',
      'ja': 'バナー印刷 カスタム — ロールアップ / 屋外 / 展示 / 車両広告',
    },
    'books': {
      'zh-hk': '香港書刊印刷 — 騎馬釘小冊子 / 膠裝書 / 精裝書 / 螺旋裝 / 兒童繪本',
      'en': 'Custom Book Printing Free Shipping $99+ · 10 MOQ Saddle Stitch, Perfect Bound & Hardcover · USA',
      'ja': '冊子印刷 カスタム — 中綴じ / 無線綴じ / 上製本 / スパイラル / 絵本',
    },
    'educational': {
      // 2026-09-30 A3 批: H1 主词前置 證書印刷/certificate printing/証明書印刷; en 去 MOQ 单数谎言 (证书100/作业簿10)
      // 2026-09-30 A3.2 批: 四窗口 GSC 实证 zh 需求头=學校印刷(70 imps)/en=school printing(作业簿教科書页1-2)/ja=教科書印刷(118 imps) → H1 换头词, 证书系降为品类词
      'zh-hk': '香港學校印刷 — 證書 / 作業簿 / 教材 / 學業簿',
      'en': 'School Printing Free Shipping $99+ · Exercise Books / Textbooks / Certificates Bulk · USA Schools',
      ja: '教科書印刷 カスタム — 証明書 / ワークブック / 教科書 / 学用品',
    },
    'envelopes': {
      'zh-hk': '香港信封印刷定製 — 牛皮信封 / 開窗信封 / 彩色信封 / 企業LOGO信封',
      en: 'Custom Envelopes Free Shipping $99+ · 100 MOQ Kraft Window Colored Corporate Logo',
      ja: '封筒印刷 カスタム — クラフト / 窓付き / カラー / 企業ブランディング',
    },
    'calendars': {
      // 2026-08-30 K3 12:00 拍板窗 #3 + K3 12:51 暗示 "早执行 早收益": 加 9月最後黃金窗季节军令状 + 燙金精裝 T1 词
      'zh-hk': '香港月曆印刷定製 2027 Q4旺季 — 座檯月曆 / 掛牆月曆 / 企業LOGO / 燙金精裝',
      'en': 'Custom Calendars 2027 Q4 Peak · 1 MOQ Bulk 300+ Desk Wall Hardcover Foil · USA Corporate Gifts',
      'ja': 'カレンダー印刷 2027 Q4繁忙期 — デスク / 壁掛け / 企業LOGO / 箔押し上製本',
    },
    'greeting-cards': {
      'zh-hk': '香港燙金賀卡印刷定製 — 聖誕卡 / 新年卡 / 婚禮感謝卡 / 燙金UV賀卡',
      // 2026-09-19 全站起訂量修正: 賀卡 100 → 10 張 (紙品線)
      'en': 'Greeting Cards Free Shipping $99+ · 10 MOQ Foil UV Christmas Wedding · Rush Available',
      'ja': 'グリーティングカード・年賀状印刷 — 箔押し / UV / クリスマス / 婚禮',
    },
    // 2026-07-09 PM+UX+SEO 复盘: japan-doujin 是 14 类目里唯一缺 customH1 的,
    // 走 fallback `categoryName` = 「同人周邊印刷」, 不够 sharp hook.
    // 加 NAP-脱钩 sharp hook: 10本起 / A5+B5 / Comiket 24h特急 / 3 周邊類型
    // 2026-09-23 SKU 压缩: can-badge 下架 (非业务范围) → H1 去 亞克力/缶バッジ/Can Badge
    'japan-doujin': {
      'zh-hk': '同人周邊印刷 10本起 · A5/B5 同人誌 / 明信片套裝 / 環保托特袋 Comiket 特急（報價確認）',
      en: 'Small Batch Doujinshi Printing Free Shipping $99+ · 10 MOQ Booklets Postcards Tote Bags · USA Anime Fans',
      // 2026-09-30 D3 批: ja H1 去「USA コミッション」残留, コミケ+印刷 同现强化
      ja: '同人誌印刷 10部〜 コミケ 特急（見積確認） · A5/B5 / ポストカード / エコトート',
    },
    'wedding-invitations': {
      'zh-hk': '香港燙金喜帖印刷定製 — 中式龍鳳 / 西式燙金 / Save the Date / 教堂婚禮',
      'en': 'Custom Foil Wedding Invitations Free Shipping $99+ · 50 MOQ Foil Embossed Save the Date · USA Wedding',
      'ja': '結婚式招待状 箔押し印刷 カスタム — 中式 / 西式 / 教会 / 集团婚禮 10部〜',
    },
    'place-cards': {
      'zh-hk': '香港婚宴枱卡印刷定製 — 枱卡 / 酒水牌 / 座位卡 / 餐廳枱卡 / 燙金',
      'en': 'Custom Place Cards Free Shipping $99+ · 50 MOQ Foil Wedding Drink Tokens Seat Cards · USA Wedding',
      'ja': '席札印刷 カスタム — 席札 / ドリンクトークン / 結婚式 / 箔押し 50部〜',
    },
  };
  const pageH1 = customH1Map[slug]?.[locale] || categoryName;

  // 面包屑数据
  const breadcrumbItems = [
    { name: locale === 'zh-hk' ? '首頁' : locale === 'en' ? 'Home' : 'ホーム', url: `https://zprintpro.com/${locale}/` },
    { name: categoryName, url: `https://zprintpro.com/${locale}/category/${slug}/` },
  ];

  // 面包屑JSON-LD
  const breadcrumbJsonLd = generateBreadcrumbJsonLd(breadcrumbItems);

  // Category ItemList Schema — 产品列表结构化数据
  // 2026-06-10 Phase B 修复 P0-5：改用 schema-extensions 中的 generateCategoryItemListJsonLd，
  // 强製 url 走 SITE_URL 兜底，name 按 locale 切换。
  const itemListJsonLd = generateCategoryItemListJsonLd(categoryName, categoryProducts, locale);

  // G2.2 (2026-09-11): CollectionPage schema — 分类页页型标注, mainEntity 内嵌 ItemList。
  // 三语言同结构; url 同 breadcrumb 硬编码口径 (SITE_URL 恒 https://zprintpro.com)。
  const collectionJsonLd = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: localizedCategoryName,
    url: `https://zprintpro.com/${locale}/category/${slug}/`,
    mainEntity: itemListJsonLd,
  };

  // 2026-06-10 Phase B 修复 P0-3：主钻 4 品类分类页注入 HowTo + Speakable。
  // 与产品页同源：让搜索/AI 知道"分类页工艺是什么"。
  const mainDrillingCategories = ['packaging', 'paper-bags', 'books', 'calendars'];
  const categoryHowto = mainDrillingCategories.includes(slug)
    ? getCategoryHowToSteps(slug, locale)
    : null;
  const howToJsonLd = categoryHowto
    ? generateHowToJsonLd(
        categoryHowto.name,
        categoryHowto.description,
        categoryHowto.steps,
        locale,
        categoryHowto.totalTime
      )
    : null;
  const speakableJsonLd = generateSpeakableJsonLd(
    standardSpeakableSelectors.category.xpath,
    standardSpeakableSelectors.category.cssSelector
  );

  // Business Schema — 按地區切換 LocalBusiness / Organization
  const businessJsonLd = generateBusinessJsonLd(locale);

  // 翻译文本
  const translations = {
    'zh-hk': {
      productsCount: '', // v9.2.1 裁决3: zh-hk 已走 v9 模板(计数行删除), 此键仅余类型占位, 永不渲染
      sortBy: '排序方式',
      priceAsc: '價格由低到高',
      priceDesc: '價格由高到低',
      popularity: '熱門程度',
      noProducts: '暫無產品',
      prev: '上一頁',
      next: '下一頁',
      bannerTitle: '專業品質，價格透明，快速交貨',
      bannerSubtitle: '香港領先的印刷服務平台',
      cta: '立即報價',
    },
    'en': {
      productsCount: `${categoryProducts.length} Products`,
      sortBy: 'Sort By',
      priceAsc: 'Price: Low to High',
      priceDesc: 'Price: High to Low',
      popularity: 'Popularity',
      noProducts: 'No products found',
      prev: 'Previous',
      next: 'Next',
      bannerTitle: 'Professional Quality, Transparent Pricing, Fast Delivery',
      bannerSubtitle: 'Hong Kong\'s Leading Printing Service Platform',
      cta: 'Get Quote',
    },
    'ja': {
      productsCount: `全 ${categoryProducts.length} 商品`,
      sortBy: '並び替え',
      priceAsc: '価格: 安い順',
      priceDesc: '価格: 高い順',
      popularity: '人気順',
      noProducts: '商品が見つかりません',
      prev: '前へ',
      next: '次へ',
      bannerTitle: 'プロ品質、透明な価格、迅速な納品',
      bannerSubtitle: '香港を代表する印刷サービスプラットフォーム',
      cta: 'お見積もり',
    },
  };

  const t = translations[locale];
  const localePrefix = `/${locale}`;

  // 2026-09-10 v9.2 任务 B1: zh-hk 全 16 品类走 v9 渲染层 (stickers 定型页泛化为可复用模板);
  // en/ja 渲染零影响 (legacy 分支原样保留, B2/B3 批次处理)。
  // 显式 :boolean 返回类型: 禁用 TS 5.5+ 推断类型谓词, 否则 else 分支 locale 被收窄为 'en'|'ja',
  // legacy 分支内既有的 locale==='zh-hk' 判断会报 TS2367。
  // v9.2.1 B2/B3 (2026-09-10): 门控扩至 en + ja (三 locale 全走 v9 模板; legacy 分支保留作回滚路径)。
  // 显式 :boolean 返回注解禁用 TS5.5 推断类型谓词, 防 legacy 分支 locale 收窄报 TS2367。
  const isV9 = (l: Locale): boolean => l === 'zh-hk' || l === 'en' || l === 'ja';

  // Sort options — 必须在 t 声明后 (依赖 t.popularity / t.priceAsc / t.priceDesc)
  const sortOptions: { value: string; label: string }[] = [
    { value: 'popularity', label: t.popularity },
    { value: 'price-asc', label: t.priceAsc },
    { value: 'price-desc', label: t.priceDesc },
  ];

  // 分类 Banner 背景图映射（按 locale 动态匹配 hero webp）
  // ⚠️ 2026-10-11 修复：基名必须等于实际文件名（v28.6 集为单数 hero-sticker / hero-greeting-card）；
  //    本表须与 CategoryPageV9.V9_HERO_BASE + scripts/generate-image-sitemap.js 的 HERO_BASE 三处同源，改图位必须同步改。
  const categoryBannerMap: Record<string, string> = {
    'paper-bags': 'hero-kraft-bag',
    'flyers': 'hero-flyer',
    'stickers': 'hero-sticker',
    'packaging': 'hero-gift-box',
    'posters': 'hero-poster',
    'banners': 'hero-banners',
    'books': 'hero-books',
    'menus': 'hero-menus',
    'envelopes': 'hero-envelopes',
    'calendars': 'hero-calendars',
    'red-packets': 'hero-red-packets',
    'educational': 'hero-educational',
    'greeting-cards': 'hero-greeting-card',
    'wedding-invitations': 'hero-wedding-invitations',
    'place-cards': 'hero-place-cards',
    'japan-doujin': 'hero-japan-doujin',
  };
  const bannerBase = categoryBannerMap[slug];
  const bannerImage = bannerBase ? `/images/hero/${bannerBase}-${locale}.webp` : undefined;
  const hasBannerImage = !!bannerImage;

  // 2026-10-23 类目页 meta description hoist 修复: Next 15 streaming metadata 在本适配器下未将
  // generateCategoryMetadata 的 description 落进 <head> (线上 3×3 确定性实测: 类目页无 name=description 标签,
  // 其余页型正常)。React 19 支持组件树内 <meta> 自动 hoist → 此处显式渲染兼底 (值与 metadata 同源)。
  const categoryMeta = generateCategoryMetadata(locale, category.slug, category.name, category.nameEn, category.nameJa);
  const categoryDesc = typeof categoryMeta.description === 'string' ? categoryMeta.description : '';

  return (
    <>
      {categoryDesc ? <meta name="description" content={categoryDesc} /> : null}
      {categoryDesc ? <meta property="og:description" content={categoryDesc} /> : null}
      {/* 2026-08-29 K3 拍板: 类目页 → category-view 事件 → tracking_events (009) */}
      <CategoryViewTracker category={localizedCategoryName} productSlug={slug} />
      {/* 结构化数据：面包屑 + 产品列表 + 本地商家 + FAQPage + HowTo + Speakable */}
      <JsonLd data={breadcrumbJsonLd} />
      {/* 2026-11-10 修复（重复 Product 节点）：itemListJsonLd 已作为 CollectionPage.mainEntity 嵌入下一行，
          此处再单独渲染会把同一份 ItemList 输出两次 → 每页 9 个 SKU 变成 18 个 Product 节点
          （线上实测 /zh-hk/category/stickers/ = 18 个，GSC「产品摘要」受影响项为此被重复计入）。
          保留 CollectionPage + mainEntity（页型信号 + 列表一次给全），删除本行重复发射。 */}
      <JsonLd data={collectionJsonLd} />
      <JsonLd data={businessJsonLd} />
      {howToJsonLd && <JsonLd data={howToJsonLd} />}
      <JsonLd data={speakableJsonLd} />
      {(() => {
        // G2.1 (2026-09-11): FAQPage 挂 3 直接答案卡 (问句即 H3) — quickAnswers 前置,
        // 再合并蓝本 seo.faq + conversion newFaqs, 全量按问题文本去重 (大小写/空白归一)。
        const baseFaq = generateFaqSchema(locale, slug);
        const extraFaqs = getConversionFaqs(slug, locale);
        const quickFaqs = getConversionBlocks(slug, locale)?.quickAnswers ?? [];
        const seen = new Set<string>();
        const isDup = (q: string): boolean => {
          const k = (q || '').trim().toLowerCase();
          if (!k || seen.has(k)) return true;
          seen.add(k);
          return false;
        };
        const mainEntity: unknown[] = [];
        for (const a of quickFaqs) {
          if (isDup(a.q)) continue;
          mainEntity.push({
            '@type': 'Question',
            name: a.q,
            acceptedAnswer: { '@type': 'Answer', text: stripInlineMd(a.a) },
          });
        }
        const baseMain = (baseFaq && (baseFaq as { mainEntity?: Array<{ name?: string }> }).mainEntity) || [];
        for (const q of baseMain) {
          if (!q.name || isDup(stripInlineMd(q.name))) continue;
          const bq = q as { name?: string; acceptedAnswer?: { text?: string; [key: string]: unknown } };
          mainEntity.push({
            ...q,
            name: stripInlineMd(q.name),
            ...(bq.acceptedAnswer
              ? { acceptedAnswer: { ...bq.acceptedAnswer, text: stripInlineMd(bq.acceptedAnswer.text || '') } }
              : {}),
          });
        }
        for (const f of extraFaqs) {
          if (isDup(f.q)) continue;
          mainEntity.push({
            '@type': 'Question',
            name: f.q,
            acceptedAnswer: { '@type': 'Answer', text: stripInlineMd(f.a) },
          });
        }
        if (mainEntity.length === 0) return null;
        return <JsonLd data={{ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity }} />;
      })()}

      {isV9(locale) ? (
        <CategoryPageV9
          locale={locale}
          slug={slug}
          categoryName={categoryName}
          categoryNameEn={category.nameEn ?? category.name}
          pageH1={pageH1}
          products={categoryProducts}
        />
      ) : (
      <main className="min-h-screen bg-gray-50">
        {/* Banner 区域 - v28.6 hero 原生 1320×525；lg 起按原生比例渲染（零裁剪、零 CLS），小屏维持 400 裁剪 */}
        <div className="max-w-[1320px] mx-auto">
          <div className="relative w-full h-[400px] lg:h-auto lg:aspect-[1320/525] overflow-hidden">
            {/* 背景图或渐变 */}
            {hasBannerImage ? (
              <>
                <Image
                  src={bannerImage}
                  alt={categoryName}
                  fill
                  className="object-cover object-center"
                  unoptimized
                  priority
                  sizes="1320px"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-black/20 to-transparent" />
              </>
            ) : (
              <div className="absolute inset-0 bg-gradient-to-r from-[#2873F5] via-[#3B82F6] to-[#1E5FD1]" />
            )}
            {/* Banner 内容 + 面包屑整合到底部 */}
            <div className="absolute inset-0 z-10 flex flex-col justify-end">
              <div className="max-w-[1320px] w-full mx-auto px-4 sm:px-6 lg:px-8 pb-6">
                {/* 面包屑 */}
                <nav aria-label="breadcrumb" className="text-white/80 text-sm mb-2">
                  <a href={`/${locale}/`} className="hover:text-white transition-colors">
                    {locale === 'zh-hk' ? '首頁' : locale === 'en' ? 'Home' : 'ホーム'}
                  </a>
                  <span className="mx-2">/</span>
                  <span className="text-white font-medium">{categoryName}</span>
                </nav>
                <h1 className="text-3xl md:text-4xl font-bold text-white drop-shadow-lg">
                  {pageH1}
                </h1>
                <p className="text-white/90 text-base md:text-lg mt-2 drop-shadow-md max-w-2xl">
                  {t.bannerTitle}
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Sharp Hook 视觉锚点 (2026-07-09 PM+UX+SEO 复盘) — banner 之后、产品列表之前
            修复 paper-bags 类目页 749 imps / 0.13% CTR 的核心问题：用户进类目页看不到"我能印什么"
            复用 CategoryIndustries 同源数据的前 3 个 Tier A 场景，紧凑呈现 */}
        <CategorySharpHooks locale={locale} categorySlug={slug} />

        {/* 主内容区 - 左侧分类 + 右侧产品 */}
        <div className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex flex-col lg:flex-row gap-6">
            {/* 左侧分类导航 */}
            <aside className="w-full lg:w-56 flex-shrink-0">
              <CategorySidebar locale={locale} currentCategorySlug={slug} />
            </aside>

            {/* 右侧产品列表 */}
            <div className="flex-1">
              {/* 排序栏 + 产品网格 + 分页 — 2026-09-22 起整体为客户端面板 (CPU 修复: 页面静态化, 初始 HTML 不变) */}
              <CategoryProductsPanel
                products={categoryProducts}
                locale={locale}
                slug={slug}
                t={{ productsCount: t.productsCount, sortBy: t.sortBy, noProducts: t.noProducts }}
                sortOptions={sortOptions}
              />
            </div>
          </div>
        </div>

        {/* Buying Guide CTA — 选购指南入口 */}
        <BuyingGuideCta locale={locale} categorySlug={slug} />

        {/* M1 大词攻坚转化区块 (B1 2026-09-04): 快速答案/信任状/比较表/6步流程/预填WhatsApp/新FAQ — 独立可回滚 */}
        <CategoryConversionBlocks locale={locale} categorySlug={slug} />

        {/* Pillar Content — SEO支柱内容区 */}
        <CategoryPillarContent locale={locale} categorySlug={slug} />

        {/* 行业场景卡片 (2026-07-09 PM+UX v2 优化) — 类目页 hub, cross-link 到已铺矩阵博客 */}
        <CategoryIndustries locale={locale} categorySlug={slug} />

        {/* 地區化內容區域 — CTA + 信任信號 */}
        <div className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 pb-16 pt-12">
          <div className="bg-gradient-to-b from-white to-blue-50/50 rounded-3xl border border-blue-100 p-8 md:p-12 space-y-8">
            {/* 主標題 */}
            <div className="text-center">
              <h3 className="text-2xl md:text-3xl font-bold text-[#333333] mb-5">
                {locale === 'zh-hk' ? '為何選擇智印港？' : locale === 'en' ? 'Why Choose ZprintPro?' : 'なぜZprintProを選ぶ？'}
              </h3>
              <RegionalTrustBadges locale={locale} />
            </div>
            {/* 專家介紹 */}
            <div className="bg-white rounded-2xl p-6 md:p-8 shadow-sm border border-blue-100/60">
              <p className="text-gray-600 text-base md:text-lg leading-relaxed text-center">
                <RegionalContent locale={locale} type="expertIntro" />
              </p>
            </div>
            {/* CTA區 */}
            <div className="text-center space-y-4">
              <p className="text-base md:text-lg text-gray-500">
                <RegionalContent locale={locale} type="shipping" />
              </p>
              <RegionalCta locale={locale} />
              <p className="text-sm text-gray-400">
                <RegionalContent locale={locale} type="pricingNote" />
              </p>
            </div>
          </div>
        </div>
      </main>
      )}
    </>
  );
}

// Buying Guide CTA Component
const categoryGuideMap: Record<string, string> = {
  'stickers': 'sticker-buying-guide',
  'flyers': 'flyer-buying-guide',
  'packaging': 'packaging-buying-guide',
  'posters': 'poster-buying-guide',
  'paper-bags': 'paper-bag-buying-guide',
  'banners': 'banner-buying-guide',
  'books': 'book-buying-guide',
  'menus': 'menu-buying-guide',
  'greeting-cards': 'greeting-card-buying-guide',
  'wedding-invitations': 'wedding-invitation-buying-guide',
  'place-cards': 'place-card-buying-guide',
  // 2026-08-30 K3 12:00 拍板窗 #3 + K3 12:51 暗示 "早执行 早收益": 月曆/利是封 季节军令状跨链到 9/15 硬截止 9月最后黄金窗 + 11月前就位 blog
  'calendars': '2027-calendar-printing-complete-guide',
  'red-packets': 'wedding-red-packet-printing-guide',
};

function BuyingGuideCta({ locale, categorySlug }: { locale: Locale; categorySlug: string }) {
  const guideSlug = categoryGuideMap[categorySlug];
  const hasSpecificGuide = !!guideSlug;

  const t = {
    'zh-hk': {
      label: '選購指南',
      cta: hasSpecificGuide ? '查看完整指南 →' : '瀏覽所有指南 →',
      title: '不知道怎麼選？看看我們的專業選購指南',
      desc: hasSpecificGuide ? '從材質、工藝到價格，為您詳細拆解選購要點。' : '涵蓋全部 13 個分類，從材質、工藝到價格，專家為您詳細拆解。',
    },
    'en': {
      label: 'Buying Guide',
      cta: hasSpecificGuide ? 'Read Full Guide →' : 'Browse All Guides →',
      title: 'Not Sure What to Choose?',
      desc: hasSpecificGuide ? 'From materials to finishes to pricing, our expert guide has you covered.' : 'Covering all 13 categories — from materials to finishes to pricing, our experts have you covered.',
    },
    'ja': {
      label: '選び方ガイド',
      cta: hasSpecificGuide ? 'ガイドを読む →' : 'すべてのガイドを見る →',
      title: 'どれを選べばいいか迷っていますか？',
      desc: hasSpecificGuide ? '材質から加工、価格まで、専門家のガイドで解決。' : '13カテゴリー全てをカバー。材質から加工、価格まで、専門家が解決します。',
    },
  }[locale];

  const localePrefix = `/${locale}`;
  const href = hasSpecificGuide
    ? `${localePrefix}/blog/${guideSlug}/`
    : `${localePrefix}/blog/`;

  return (
    <div className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 pb-8">
      <a
        href={href}
        className="block bg-gradient-to-r from-[#2873F5] to-[#1E5FD1] rounded-xl p-6 md:p-8 text-white hover:shadow-lg transition-shadow"
      >
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <div>
            <span className="inline-block bg-white/20 text-white text-xs font-medium px-2 py-1 rounded mb-2">
              {t.label}
            </span>
            <h3 className="text-xl md:text-2xl font-bold">{t.title}</h3>
            <p className="text-blue-100 mt-1 text-sm md:text-base">{t.desc}</p>
          </div>
          <span className="inline-flex items-center text-white font-semibold whitespace-nowrap">
            {t.cta}
          </span>
        </div>
      </a>
    </div>
  );
}

// CategoryIndustries moved to src/components/category/CategoryIndustries.tsx (2026-07-09 PM+UX v2)
