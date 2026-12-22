/**
 * PDP v9.1 — 樣板路由渲染層（C1 2026-09-10 起 zh-hk 全 SKU 門控；原僅 waterproof-stickers）
 * 藍本: design/pdp-v9.html 逐 section 映射；頁眉/頁腳沿用現有組件（凍結區）
 * 數據全部取自現有數據源（內容零改動）：
 *   - Hero/meta/規格: products.ts（sku_code/minQuantity/specs/features）
 *   - 價格階梯: price-data.generated.ts 真實檔位（getPriceTableForSlug）
 *   - 產品詳情 5 手風琴: products-content.ts longDescription 按 <h3> 切分（內容逐字節不變）
 *   - 場景長文: sku-seo-data.ts body（交稿規範段落拆為側欄規格卡，其餘逐字渲染）
 *   - 6 步流程: category-conversion-blocks orderFlow（與 PLP 同源）
 *   - FAQ: product-faqs coreProductFAQMap；相關產品: getProductsByCategory 同源邏輯
 * 執行卡: 2026-09-09-autoclaw-plp-pdp-v91-execution-card.md (v1.3) 鎖定點 1-5
 */
import Image from 'next/image';
import { Locale } from '@/lib/seo';
import {
  Product,
  getProductDisplayTitle,
  getProductsByCategory,
  getCategoryName,
  getProductImageAlt,
} from '@/data/products';
import { getProductImages, getProductMainImage } from '@/lib/product-image';
import { getDisplayAnchor, getPriceUnitWord } from '@/lib/pricing';
import { getPriceTableForSlug } from '@/lib/price-injector';
import { getConversionBlocks } from '@/data/category-conversion-blocks';
import { generateWhatsAppLink } from '@/lib/whatsapp';
import { formatPriceForLocale, getIndependentPrice, convertToFromPrice } from '@/lib/pricing';
import { GalleryV9 } from './GalleryV9';
import { MoqQaBlock } from './MoqQaBlock';
import { TrustBadgeBlock } from '@/app/[locale]/category/[slug]/v9/TrustBadgeBlock';
// Step 4 (方案 (a)): 規格值三語化 — products.ts 規格三欄 (material/printMethod/finishing) 原文 -> 本地化值;
// 查不到 -> fallback 中文原文 (不報錯/不留空); zh-hk 值 = 原文逐字 ⇒ zh-hk 渲染輸出零改動
import { localizeSpecValue, localizeSpecField } from '@/data/product-specs-i18n';
// 2026-09-19 K3 裁决 1: v10.1 决策 1-B 展示层 MOQ 口径 (数码线书刊/本册类 5 SKU = 1 本起印)
import { getDisplayMinOrder, isDigitalLineBook, MOQ_AEO, MOQ_STANDARD_PARAGRAPH, isPaperGoodsSmallBatch, PAPER_GOODS_MOQ } from '@/data/print-method-policy';
import { parseInlineLinks } from '@/utils/parseInlineLinks';
import PdpPurchaseButtons from '@/components/product/PdpPurchaseButtons';

const normalizeTitle = (s: string): string => s.replace(/\s+/g, ' ').trim();

// K3 2026-12-08 SPLIT: money-category terms have one canonical conversion hub.
// PDPs remain order/contact pages; these links clarify comparison scope without
// changing titles, canonicals, redirects, prices or the Blog layer.
const ZH_HK_SPLIT_HUB_LINKS: Record<string, { href: string; label: string }> = {
  'a2-posters': { href: '/zh-hk/category/posters/', label: '查看全部海報款式、尺寸與批量報價' },
  'small-batch-stickers': { href: '/zh-hk/category/stickers/', label: '比較全部貼紙材質、用途與批量報價' },
  'custom-calendars': { href: '/zh-hk/category/calendars/', label: '查看全部月曆款式與企業訂製方案' },
  'food-boxes': { href: '/zh-hk/category/packaging/', label: '比較包裝盒、紙盒與禮盒訂製方案' },
};

/* C2 (v9.2.3): PDP v9 模板 per-locale 文案表 (zh-hk = 蓝本逐字不变; en 本地化; C3 (2026-09-11): ja 本地化)
   数据源: 现有组件/页面 en/ja 文案 (legacy PDP translations + 首页 Hero en/ja + TrustBadgeBlock en/ja + RegionalContent en/ja + RushDeliveryBadge ja) */
// specRows/metaRows/factory* 为结构值, 其余为字符串; 统一 any 以保持 ~30 处字符串查找可编译 (值全部为本表字面量)
const T: Record<'zh-hk' | 'en' | 'ja', Record<string, any>> = {
  'zh-hk': {
    home: '首頁',
    sameDayBadge: '印刷即日速遞送貨',
    sameDayBadgeSub: '| 今天下單 · 急件截稿與送達以報價確認',
    eachFrom: '每個低至 · ',
    fromSuffix: '起',
    batchLine: '起批 · 整批 ',
    noAnchor: '實價按規格報價',
    freeShip: '滿$500包郵',
    ctaQuote: '30 秒 AI 報價',
    ctaWa: 'WhatsApp 即時查詢',
    trustFactory: '深圳自有工廠',
    trustDesign: '免費設計',
    trustProof: 'AI即時報價',
    trustDelivery: '送貨上門',
    trustGuarantee: '品質問題免費重印或全額退款',
    ladderEyebrow: 'Price Ladder · 參考價',
    ladderTitle: '訂得越多，',
    ladderTitleEm: '每{unit}越平',
    ladderSave: '訂 {qty1} {unit} vs {qty2} {unit} · 每{unit}慳幾',
    bestValue: '最抵',
    perUnit: '/{unit} · 整批 ',
    ladderNote: '參考價 · 最終以 WhatsApp 正式報價為準',
    railQuote: '即時報價',
    stdDelivery: '標準交期',
    stdDeliveryVal: '以報價確認',
    rushLabel: '即日急件',
    rushValue: '今天下單 · 急件截稿與送達以報價確認',
    freeShipHK: '滿 HK$500',
    freeShipHKVal: '港九新界免運',
    svcStdTitle: '交期以報價確認',
    svcStdDesc: 'HP Indigo 15K B2 數碼產線 · 打稿與出貨時效以報價確認',
    svcDhlTitle: 'DHL 全球 2-4 天',
    svcDhlDesc: '順豐香港本地送貨 · 港島/九龍/新界 24 小時達 · DHL 全球 2-4 日',
    svcRushTitle: '即日急件',
    svcRushDesc: '今天下單 · 急件截稿與送達以報價確認 · 前往即日印刷服務 →',
    productDetails: '產品詳情',
    detEyebrow: 'Product Details',
    specsTitle: '規格參數',
    ufsTitle: '適用場景與檔案規格',
    ufsEyebrow: 'Use Cases & File Specs',
    specHead: '交稿規範',
    specRows: [['解析度', '300 DPI'], ['色彩模式', 'CMYK'], ['出血', '3 mm'], ['字體', '外框化'], ['免費數碼打稿', '時效以報價確認']] as [string, string][],
    faqTitle: '常見問題',
    faqHeading: '常見問題',
    ctaFooterTitle: '準備落單？免費打稿，時效以報價確認',
    ctaFooterDesc: 'WhatsApp 客服 +86 198 8085 1334 或點擊「30 秒 AI 報價」· 2 小時內回覆 · 免費設計諮詢',
    relatedTitle: '相關產品',
    viewAll: '查看全部 →',
    mrailQuote: '30 秒報價',
    metaRows: (unit: string): [string, string][] => [
      ['sku_code', '產品編號'],
      ['{q}' + unit, '最低訂購量'],
      ['以報價確認', '標準交期'],
      ['品質問題免費重印或退款', '品質保證'],
      ['港九新界順豐', '滿$500包郵'],
    ],
    factoryMain: { tag: '柯式印刷', cap: '海德堡柯式印刷機組' },
    factoryDigi: { tag: '數碼印刷', cap: 'HP Indigo 15K B2 數碼產線' },
    factoryLabel: { tag: '不乾膠專用', cap: '輪轉 UV 印刷機 · 貼紙標籤專線' },
    factoryQc: { tag: '品控', cap: 'ICC 色彩管理 · 對色實景' },
  },
  en: {
    home: 'Home',
    sameDayBadge: 'Same-Day Express Delivery',
    sameDayBadgeSub: '| order today · rush cutoff & delivery confirmed at quote',
    eachFrom: 'From ',
    fromSuffix: '',
    batchLine: ' batch · total ',
    noAnchor: 'Final quote by specs',
    freeShip: 'Free US shipping $99+',
    ctaQuote: '30-sec AI Quote',
    ctaWa: 'WhatsApp Us',
    trustFactory: 'Asia factory',
    trustDesign: 'Free design',
    trustProof: 'Free proof',
    trustDelivery: 'Door-to-door delivery',
    trustGuarantee: 'Free reprint or full refund for quality defects',
    ladderEyebrow: 'Price Ladder · Reference',
    ladderTitle: 'Order more, ',
    ladderTitleEm: 'pay less per {unit}',
    ladderSave: 'Order {qty1} {unit} vs {qty2} {unit} · save per {unit}',
    bestValue: 'Best value',
    perUnit: '/{unit} · batch ',
    ladderNote: 'Reference prices · final quote via WhatsApp',
    railQuote: 'Instant Quote',
    stdDelivery: 'Standard lead time',
    stdDeliveryVal: 'confirmed at quote',
    rushLabel: 'Rush same-day',
    rushValue: 'order today · rush cutoff & delivery confirmed at quote',
    freeShipHK: 'US orders $99+',
    freeShipHKVal: 'free shipping',
    svcStdTitle: 'Lead time confirmed at quote',
    svcStdDesc: 'HP Indigo 15K B2 digital line · free digital proof, timing and dispatch confirmed at quote',
    svcDhlTitle: 'DHL / FedEx worldwide shipping',
    svcDhlDesc: 'Free US shipping $99+ · DHL Express / FedEx · delivery timing confirmed at quote',
    svcRushTitle: 'Rush Printing',
    svcRushDesc: 'order today · rush cutoff & delivery confirmed at quote · go to rush printing service →',
    productDetails: 'Product Details',
    detEyebrow: 'Product Details',
    specsTitle: 'Specifications',
    ufsTitle: 'Use Cases & File Specs',
    ufsEyebrow: 'Use Cases & File Specs',
    specHead: 'File Specs',
    specRows: [['Resolution', '300 DPI'], ['Color mode', 'CMYK'], ['Bleed', '3 mm'], ['Fonts', 'Outlined'], ['Free digital proof', 'timing at quote']] as [string, string][],
    faqTitle: 'Frequently Asked Questions',
    faqHeading: 'Frequently Asked Questions',
    ctaFooterTitle: 'Ready to order? Free proof, timing confirmed at quote',
    ctaFooterDesc: 'WhatsApp +86 198 8085 1334 or click "30-sec AI Quote" · replies within 2 hours · free design consultation',
    relatedTitle: 'Related Products',
    viewAll: 'View all →',
    mrailQuote: 'Quote',
    metaRows: (unit: string): [string, string][] => [
      ['sku_code', 'SKU'],
      ['{q}' + unit, 'Minimum order'],
      ['confirmed at quote', 'Standard lead time'],
      ['Free reprint or refund for quality defects', 'Quality guarantee'],
      ['US $99+ free ship', 'Free shipping'],
    ],
    factoryMain: { tag: 'Offset', cap: 'Heidelberg offset press line' },
    factoryDigi: { tag: 'Digital', cap: 'HP Indigo 15K B2 digital line' },
    factoryLabel: { tag: 'Self-adhesive', cap: 'Rotary UV press · sticker & label line' },
    factoryQc: { tag: 'QC', cap: 'ICC color management · press-side proofing' },
  },
  /* C3 (2026-09-11): ja 列 — 复用现有 ja 条目 (源注释):
     - 徽章: RushDeliveryBadge ja (即日速達配送/本日注文・翌日12時まで)
     - 基础词: page.tsx legacy ja translations (ホーム/仕様/関連製品/最小注文数/製品番号/品質保証/納期)
     - 信任卡/CTA: TrustBadgeBlock JA_CARDS / RegionalCta ja / RegionalContent ja
     - v9 新 UI 元素: 最小功能标签 (已知偏差, 待老板复核, 同 B2/B3 SpecFinder 先例) */
  ja: {
    home: 'ホーム',
    sameDayBadge: '即日速達配送',
    sameDayBadgeSub: '| 本日注文・特急締切・配送は見積りで確認',
    eachFrom: '単価 ',
    fromSuffix: '〜',
    batchLine: ' · セット合計 ',
    noAnchor: '仕様により正式見積',
    freeShip: '$500相当以上 送料無料',
    ctaQuote: '30秒無料見積もり',
    ctaWa: 'WhatsAppで問い合わせ',
    trustFactory: 'アジア自社工場',
    trustDesign: '無料デザイン',
    trustProof: 'AI見積もり30秒',
    trustDelivery: '全国配送',
    trustGuarantee: '品質不良は無料再印刷・全額返金',
    ladderEyebrow: 'プライスラダー · 参考価格',
    ladderTitle: '注文数が多いほど、',
    ladderTitleEm: '1{unit}あたりがお得',
    ladderSave: '{qty1} {unit} と {qty2} {unit} を比較 · 1{unit}あたりお得',
    bestValue: '最安',
    perUnit: '/{unit} · セット ',
    ladderNote: '参考価格 · 最終金額は WhatsApp の正式見積もりによります',
    railQuote: '即時見積もり',
    stdDelivery: '標準納期',
    stdDeliveryVal: '見積りで確認',
    rushLabel: '即日特急',
    rushValue: '本日注文・特急締切・配送は見積りで確認',
    freeShipHK: '日本全国',
    freeShipHKVal: '配送対応',
    svcStdTitle: '納期は見積りで確認',
    svcStdDesc: 'HP Indigo 15K B2 デジタルライン · 校正・出荷の時期は見積りで確認',
    svcDhlTitle: 'DHL 世界配送 2-4 日',
    svcDhlDesc: '日本全国へ国際配送（航空便3-5日、税関対応可）· DHL/FedEx 追跡番号付き',
    svcRushTitle: '即日特急印刷',
    svcRushDesc: '本日注文・特急締切・配送は見積りで確認 · 即日印刷サービスへ →',
    productDetails: '製品詳細',
    detEyebrow: '製品詳細',
    specsTitle: '仕様',
    ufsTitle: '活用シーンと原稿仕様',
    ufsEyebrow: '活用シーンと原稿仕様',
    specHead: '原稿仕様',
    specRows: [['解像度', '300 DPI'], ['カラーモード', 'CMYK'], ['塗り足し', '3 mm'], ['フォント', 'アウトライン化'], ['無料デジタル校正', '時期は見積りで確認']] as [string, string][],
    faqTitle: 'よくある質問',
    faqHeading: 'よくある質問',
    ctaFooterTitle: 'ご注文の準備はできましたか？無料校正、時期は見積りで確認',
    ctaFooterDesc: 'WhatsApp +86 198 8085 1334 または「30秒無料見積もり」 · 2時間以内に返信 · 無料デザイン相談',
    relatedTitle: '関連製品',
    viewAll: 'すべて見る →',
    mrailQuote: '30秒見積もり',
    metaRows: (unit: string): [string, string][] => [
      ['sku_code', '製品番号'],
      ['{q}' + unit, '最小注文数'],
      ['見積りで確認', '標準納期'],
      ['品質不良は無料再印刷', '品質保証'],
      ['全国配送', '送料無料'],
    ],
    factoryMain: { tag: 'オフセット', cap: 'ハイデルベルグ オフセット印刷ライン' },
    factoryDigi: { tag: 'デジタル', cap: 'HP Indigo 15K B2 デジタルライン' },
    factoryLabel: { tag: '粘着ラベル', cap: 'ロータリーUV印刷機 · ステッカー・ラベル専用ライン' },
    factoryQc: { tag: '品質管理', cap: 'ICC カラーマネジメント · 色合わせ実機確認' },
  },
};

/* 中文单位词 → 英文 (阶梯/起订展示用) */
const EN_UNIT_MAP: Record<string, string> = {
  '張': 'pcs', '個': 'pcs', '本': 'copies', '套': 'sets', '枚': 'pcs',
  '盒': 'boxes', '卷': 'rolls', '冊': 'copies', '條': 'rolls', '米': 'meters',
  '塊': 'pcs', '張起': 'pcs', '本起': 'copies',
};

/* C3: 中文单位词 → 日文 (ja 阶梯/起订展示用; getIndependentPrice ja 实值优先) */
const JA_UNIT_MAP: Record<string, string> = {
  '張': '枚', '個': '個', '本': '冊', '套': 'セット', '枚': '枚',
  '盒': '箱', '卷': '巻', '冊': '冊', '條': '巻', '米': 'メートル',
  '塊': '枚', '張起': '枚', '本起': '冊',
};

/* 2026-12-15 P0 询盘承接：PDP WhatsApp 首条消息的固定字段标签。
   类别/SKU/数量由页面真值自动带入；交貨地/期望日期/檔案狀態保留待填位，
   让客服首轮即可按同一结构询价，不再逐项追问。 */
const PDP_WA_LABELS: Record<'zh-hk' | 'en' | 'ja', {
  category: string;
  delivery: string;
  expected: string;
  artwork: string;
  pending: string;
}> = {
  'zh-hk': {
    category: '品類：',
    delivery: '交貨地：',
    expected: '期望日期：',
    artwork: '檔案狀態：',
    pending: '待填',
  },
  en: {
    category: 'Category: ',
    delivery: 'Delivery location: ',
    expected: 'Expected date: ',
    artwork: 'Artwork status: ',
    pending: 'to be confirmed',
  },
  ja: {
    category: 'カテゴリ：',
    delivery: '納品先：',
    expected: '希望納期：',
    artwork: 'データ状況：',
    pending: '未定',
  },
};

export function ProductPageV9({
  locale,
  product,
  productTitle,
  productDescription,
  categoryName,
  h1,
  faqItems,
  longDesc,
  skuBody,
}: {
  locale: Locale;
  product: Product;
  productTitle: string;
  productDescription: string;
  categoryName: string;
  h1: string;
  faqItems: { q: string; a: string }[];
  longDesc: string;
  skuBody: string;
}) {
  const localePrefix = `/${locale}`;
  // C2/C3 (v9.2.3): per-locale 文案 + en/ja 单位词/币种助手 (zh-hk 输出逐字不变)
  const t = T[locale as 'zh-hk' | 'en' | 'ja'] || T['zh-hk'];
  const isEn = locale === 'en';
  const isJa = locale === 'ja';
  // C1 泛化 (2026-09-10): 单位词按产品 price_range 派生 (張/本/個/套…), 不再硬编码 張
  const unitWord = getPriceUnitWord(product.price_range) || '件';
  const displayUnit = isEn
    ? (getIndependentPrice(product.slug, 'en')?.unit || EN_UNIT_MAP[unitWord] || 'pcs')
    : isJa
    ? (getIndependentPrice(product.slug, 'ja')?.unit || JA_UNIT_MAP[unitWord] || unitWord)
    : unitWord;
  // 币种: zh-hk=HK$ 原样 / en=实时 USD / ja=实时 JPY (与站点换算同源, 禁编数字)
  const lc = (hkd: number): string => (isEn || isJa ? formatPriceForLocale(hkd, locale as 'en' | 'ja').text : `HK$${hkd.toFixed(2)}`);
  // 无 anchor 时的起价: en/ja 走换算 (convertToFromPrice 去区间上限), zh-hk 原样 price_range
  const fromPrice = (): string => (locale === 'zh-hk' ? product.price_range : convertToFromPrice(product.price_range, locale as 'en' | 'ja', product.category_slug, product.slug));
  const galleryImages = getProductImages(product, locale).length
    ? getProductImages(product, locale)
    : [getProductMainImage(product, locale)].filter(Boolean) as string[];

  const anchor = getDisplayAnchor(product.slug, locale);

  /* 價格階梯（真實檔位; C1: 按当前 SKU 查表, 无表 SKU 整段隐藏 — 禁编数字） */
  const table = getPriceTableForSlug(product.slug);
  const cfg = table ? table.configs?.[Math.max(0, table.defaultConfigIndex ?? 0)] ?? table.configs?.[0] : undefined;
  const tiers = cfg?.tiers ?? [];
  const rows = tiers.map((t) => ({ qty: t.qty, total: t.priceHKD, unit: t.qty > 0 ? t.priceHKD / t.qty : 0 }));
  const unitMax = rows.length ? Math.max(...rows.map((r) => r.unit)) : 1;
  const unitMin = rows.length ? Math.min(...rows.map((r) => r.unit)) : 1;
  const bestRow = rows.find((r) => r.unit === unitMin) ?? rows[rows.length - 1];
  const topRow = rows[rows.length - 1];
  const savePct = unitMax > 0 ? Math.round((1 - unitMin / unitMax) * 100) : 0;

  // C1 泛化: 6 步流程按所属品类取 (原硬编码 stickers 类目)
  const conv = getConversionBlocks(product.category_slug, locale);
  // 2026-12-15 P0 询盘承接：PDP WhatsApp 预填品类/SKU/数量 +
  // 交貨地/期望日期/檔案狀態三字段；不再使用只有方括号占位的类目模板。
  const waLocale = locale as 'zh-hk' | 'en' | 'ja';
  const waLabels = PDP_WA_LABELS[waLocale] || PDP_WA_LABELS['zh-hk'];
  const waProductName = isEn ? product.nameEn : isJa ? product.nameJa : product.name;
  const waUrl = generateWhatsAppLink(waLocale, {
    productName: waProductName,
    quantity: `${product.minQuantity} ${displayUnit}`,
    source: `pdp-${product.slug}`,
    extra: [
      `${waLabels.category}${categoryName}`,
      `SKU: ${product.sku_code}`,
      `${waLabels.delivery}${waLabels.pending}`,
      `${waLabels.expected}${waLabels.pending}`,
      `${waLabels.artwork}${waLabels.pending}`,
    ].join('\n'),
  });
  const quoteUrl = `${localePrefix}/quote/`;
  const rushUrl = `${localePrefix}/services/rush-printing-delivery/`;
  const splitHubLink = locale === 'zh-hk' ? ZH_HK_SPLIT_HUB_LINKS[product.slug] : undefined;

  /* 產品詳情: longDescription 按 <h3> 切分為手風琴（內容逐字節不變）
     修訂輪4 渲染層定向 transform（數據層凍結不動, 僅 v9 門控頁生效, 唐總指令）:
     ① 剔除重複的品牌介紹尾段（段內 DHL 句自我重複, 且與頁尾信任模塊重複）
     ② 已服務本地客戶: 客戶類型增補「政府部門及學校」 */
  const V9_STRIP_PARA = '<p><em>智印港 (ZprintPro) 為彩龍印刷旗下國際印刷服務品牌，深圳平湖廠房，DHL Express / FedEx 全球 2-4 天配送。DHL Express 全球 2-4 天配送。FSC 認證紙材、ISO 12647 色彩管理、品質管理。</em></p>';
  const V9_CLEAN_DESC = (longDesc ?? '')
    .split(V9_STRIP_PARA).join('')
    .split('咖啡店提供貼紙印製服務').join('咖啡店、政府部門及學校提供貼紙印製服務');
  const detailSections: { title: string; html: string }[] = [];
  V9_CLEAN_DESC.split(/<h3>/).forEach((part) => {
    if (!part.trim()) return;
    const end = part.indexOf('</h3>');
    if (end === -1) {
      detailSections.push({ title: '', html: part });
      return;
    }
    detailSections.push({ title: part.slice(0, end).trim(), html: part.slice(end + 5) });
  });

  /* 場景長文: sku-seo body 分段；交稿規範段拆為側欄規格卡（文字全部來自 body 本身）
     v9.2.2 裁决1: bodyMain 排除 bodyLead (paras[0]) —— 蓝本 lead 与正文第1段重复 bug */
  const paras = (skuBody ?? '').split('\n\n').map((p) => p.trim()).filter(Boolean);
  const bodyLead = paras[0] ?? '';
  const specPara = paras.find((p) => p.startsWith('交稿規範：') || p.startsWith('原稿仕様：') || p.startsWith('入稿仕様：'));
  const bodyMain = paras.filter((p) => p !== specPara && p !== bodyLead);
  const noteIdx = specPara ? Math.max(specPara.indexOf('如未有設計檔案'), specPara.indexOf('デザインデータがない場合'), specPara.indexOf('デザインファイルがない場合')) : -1;
  const specNote = noteIdx >= 0 ? specPara!.slice(noteIdx) : '';
  const specRows = t.specRows as [string, string][];

  /* 相關產品（與 RelatedProducts 同源選取邏輯） */
  const related = getProductsByCategory(product.category_slug)
    .filter((p) => p.sku_code !== product.sku_code)
    .slice(0, 4);

  // 2026-09-19 K3 裁决 1「1-B 落点修复」: 線上 PDP 的起訂量行由本組件渲染 (非 page.tsx)
  //   数码线书刊/本册类 5 SKU → 展示层改走 getDisplayMinOrder() (1 本起印口径)
  //   其余 SKU 一律维持原本的 minQuantity 数字 (零 churn)
  // 2026-09-19 全站起訂量修正: 紙品線 (傳單/貼紙/賀卡) 口徑改為 10 張起印。
  //   `minQuantity` 已由 products.ts 同步改為 10, 此處僅需不再回退成 1 (getDisplayMinOrder
  //   只認書刊名單, 紙品不在名單內), 故紙品走 PAPER_GOODS_MOQ 的權威常數
  //   → 口徑 SSoT = src/data/print-method-policy.ts, 與 price-table 小批量檔同源。
  const isDigitalBook = isDigitalLineBook(product.slug);
  const isPaperGoods = isPaperGoodsSmallBatch(product.slug);
  const moqForDisplay = isPaperGoods
    ? String(PAPER_GOODS_MOQ)
    : isDigitalBook
      ? getDisplayMinOrder(locale, product.slug, product.minQuantity)
      : String(product.minQuantity);
  const metaRows: [string, string][] = (t.metaRows as (unit: string) => [string, string][])(displayUnit).map(([v, l]) => [
    v === 'sku_code'
      ? product.sku_code
      : v.includes('{q}')
        // 2026-12-22 P1-3: digital-line books 的 MOQ_DISPLAY 已是完整短语（自带单位），不再叠加 displayUnit（原输出 "offsetpc"）
        ? (isDigitalBook ? v.replace('{q}' + displayUnit, moqForDisplay) : v.replace('{q}', moqForDisplay))
        : v.replace('{q}', String(product.minQuantity)),
    l,
  ]);
  /* C1 泛化: 工廠實拍按品类工艺对号入座 (任务C 清单 item 6 + 老板 9/10 指示:
     PDP 内凡柯式印刷图统一用 factory-heidelberg.webp 实拍机图, 即食品包裝線同款;
     文件 `ls public/images/factory/` 实证全部实存) */
  const HKD_MACHINE: [string, string, string] = ['/images/factory/factory-heidelberg.webp', (t.factoryMain as { tag: string; cap: string }).tag, (t.factoryMain as { tag: string; cap: string }).cap];
  const PROC_MAIN: Record<string, [string, string, string]> = {
    packaging: ['/images/factory/factory-hpindigo.webp', (t.factoryDigi as { tag: string; cap: string }).tag, (t.factoryDigi as { tag: string; cap: string }).cap],
    'paper-bags': ['/images/factory/factory-hpindigo.webp', (t.factoryDigi as { tag: string; cap: string }).tag, (t.factoryDigi as { tag: string; cap: string }).cap],
    banners: ['/images/factory/factory-hpindigo.webp', (t.factoryDigi as { tag: string; cap: string }).tag, (t.factoryDigi as { tag: string; cap: string }).cap],
  };
  const PROC_ALT: Record<string, [string, string, string]> = {
    stickers: ['/images/factory/factory-weigang-uv.webp', (t.factoryLabel as { tag: string; cap: string }).tag, (t.factoryLabel as { tag: string; cap: string }).cap],
  };
  const proofImages: [string, string, string][] = [
    PROC_MAIN[product.category_slug] ?? HKD_MACHINE,
    ['/images/factory/factory-color-chart.webp', (t.factoryQc as { tag: string; cap: string }).tag, (t.factoryQc as { tag: string; cap: string }).cap],
    PROC_ALT[product.category_slug] ??
      (PROC_MAIN[product.category_slug] ? HKD_MACHINE : ['/images/factory/factory-hpindigo.webp', (t.factoryDigi as { tag: string; cap: string }).tag, (t.factoryDigi as { tag: string; cap: string }).cap]),
  ];

  const renderRich = (s: string, key: string) =>
    s.split(/(\*\*.+?\*\*)/g).filter(Boolean).map((seg, i) => {
      const b = /^\*\*(.+?)\*\*$/.exec(seg);
      return b
        ? <strong key={`${key}-b${i}`}>{parseInlineLinks(b[1])}</strong>
        : <span key={`${key}-t${i}`}>{parseInlineLinks(seg)}</span>;
    });

  const renderBodyPara = (p: string, key: string) => {
    if (/^\*\*(常見問題|FAQ|FAQs|よくある質問|常见问题)\*\*$/.test(p)) {
      return <p key={key} className="font-bold text-[#1F2937] mt-7 mb-3 text-[17px]">{t.faqHeading}</p>;
    }
    if (p.startsWith('**Q')) {
      const clean = p.replace(/\*\*/g, '');
      const nl = clean.indexOf('\n');
      const q = nl >= 0 ? clean.slice(0, nl).trim() : clean.trim();
      const a = nl >= 0 ? clean.slice(nl + 1).trim() : '';
      return (
        <div key={key} className="mt-4">
          <p className="font-bold text-[#1F2937] text-[16.5px] mb-1.5">{q}</p>
          {a && <p className="text-[#3A4250] text-[16px] leading-[1.85] mb-3">{renderRich(a, key + "-a")}</p>}
        </div>
      );
    }
    if (p.startsWith('準備落單') || p.startsWith('Ready to order') || p.startsWith('ご注文はお気軽に') || p.startsWith('ご注文のご相談')) {
      return <p key={key} className="bg-[#FEF1E6] border-l-4 border-[#F87314] rounded-r-xl px-5 py-4 font-semibold text-[#1F2937] text-[16.5px] leading-[1.85]">{parseInlineLinks(p)}</p>;
    }
    return <p key={key} className="text-[#3A4250] text-[16.5px] leading-[1.9] text-justify mb-4">{renderRich(p, key)}</p>;
  };

  return (
    <main className="bg-white text-[#1F2937] text-[17.5px] leading-[1.75] pb-16 sm:pb-0">
      {/* ═══ 藍本 .bc 麵包屑（修訂輪3: PDP banner 撤回, 恢復原白底麵包屑條） ═══ */}
      <div className="max-w-[1320px] mx-auto px-6 py-3.5 text-[13px] text-[#6B7280]">
        <a href={`${localePrefix}/`} className="text-[#6B7280] hover:text-[#2873F5]">{t.home}</a>
        {' / '}
        <a href={`${localePrefix}/category/${product.category_slug}/`} className="text-[#6B7280] hover:text-[#2873F5]">{categoryName}</a>
        {' / '}
        <span>{productTitle}</span>
      </div>

      {/* ═══ 藍本 .hero 首屏: 左相冊 + 右決策區 ═══ */}
      <section className="max-w-[1320px] mx-auto px-6 pt-2 pb-12 grid gap-11 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)]">
        {/* 2026-10-13 利是封批修复: v9 线上渲染路径原来 alt=productTitle (短名), 绕过 getProductImageAlt
            全链 GEO alt (CSV→sku-seo-data→isValidImageAlt)。改接真链, productTitle 仅作兜底。 */}
        <GalleryV9 images={galleryImages} alt={getProductImageAlt(product, locale) || productTitle} locale={locale} />

        <div>
          {/* 即日徽章（沿用現有 RushDeliveryBadge 文案） */}
          <div className="inline-flex items-center gap-2 bg-[#FEF1E6] border-l-4 border-[#F87314] rounded-[0_10px_10px_0] px-[15px] py-2.5 text-[14.5px] font-bold text-[#EA580C] mb-3.5">
            <svg viewBox="0 0 24 24" className="w-4 h-4 fill-current" aria-hidden="true"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z" /></svg>
            <span>{t.sameDayBadge}</span>
            <span className="font-normal text-[#EA580C]/80">{t.sameDayBadgeSub}</span>
          </div>

          <h1 className="text-[clamp(23px,2.4vw,30px)] font-extrabold leading-[1.4] tracking-[-0.01em]">{h1}</h1>
          <p className="mt-2.5 text-[15.5px] text-[#6B7280] leading-[1.75]">{productDescription}</p>

          {/* v9.2.2 裁决3.1 (P1, 随 C2): AEO 答案块 — 首屏副标下 40-60 字「直接答案句」(价格+起订+交期三要素一句话); C3: ja 版 */}
          <p className="mt-3 bg-[#F2F6FF] rounded-[10px] px-4 py-3 text-[15px] text-[#17284C] leading-[1.75]">
            {isEn
              ? `${productTitle} from ${product.minQuantity} ${displayUnit}, from ${anchor?.big || convertToFromPrice(product.price_range, 'en', product.category_slug, product.slug)}; lead time and proof timing are confirmed at quote.`
              : isJa
              ? `${productTitle} は ${product.minQuantity}${displayUnit}から、${anchor?.big || fromPrice()} 〜。納期・校正の時期はお見積りで確認します。`
              : `${productTitle} ${product.minQuantity}${unitWord}起印，${anchor?.big || product.price_range} 起，交期與打稿時效以報價確認。`}
          </p>

          {/* G1 批1 頁3 直答塊（2026-11-27 A1 D2 批回填；a1-posters × zh-hk 單變量, en/ja 待 7d 復測門後再翻；
              文案 = 草案 Variant A, K3 2026-11-26 02:29 批准 + 02:48 裁決④(title 去價+產線標注);
              真值源: products.ts L2568-2575 + rush 服務頁二輪復測, 見 重要文件/2026-11-26-g1-direct-answer-blocks-3pages-draft-v1.md §1/§3.3） */}
          {product.slug === 'a1-posters' && locale === 'zh-hk' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="a1-posters">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">A1 海報 · 直接答案</p>
              <p>
                <strong>A1 海報（594×841mm）1 張都印</strong>。兩條產線：
                <strong>數碼急件線</strong>——少量印量最快即日，18:00 截單翌日中午前送到（24 小時內；海報 10 張急件參考價 HK$16/張起・大量檔，附加費以報價確認）；
                <strong>噴繪大圖線</strong>——成品 HK$290-7,200（不含安裝裱貼，以報價確認），戶外 PVC 抗 UV 可選。
                157-200g 銅版／相紙，PP 護膜、泡沫板裱貼、穿繩均可。
              </p>
            </div>
          )}

          {/* G1 批 Q1（2026-11-27 承接層對照批）：en 雙簇衝首頁直答塊 ×2。
              真值源 products.ts：catalog-printing L5086-5113（minQuantity 10 / basePrice_en 4.6 /
              157-200g 銅版或啞粉內頁 / 200-250g 封面 / 騎馬釘·膠裝·線裝·硬皮 / 免費排版+mockup / 30s AI quote）；
              small-batch-stickers L958-1003（minQuantity 10 / basePrice_en 0.45 / price_range HK$38-120/A4 /
              HP Indigo / Delta E ≤3 / PVC·PP·銅版·Kraft / 免費刀模 / 局部燙金 / 1-2 天交付 / 10×10mm-300×400mm）。
              單變量 en（a1-posters 先例：zh-hk 先行 en/ja 待 7d 復測門後再翻）；K3 13:55 開放式批准。 */}
          {product.slug === 'catalog-printing' && locale === 'en' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="catalog-printing">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">Catalog Printing · Direct Answer</p>
              <p>
                <strong>China catalog printing supplier — bulk catalog printing from 10 copies, from US$4.6 per book</strong>{' '}
                — quantity tiers: 10-99 copies digital, 100+ offset-eligible, 500 / 1,000+ volume tiers; exact unit price
                in a 30-second quote. A4 (210×297mm) or A5 (148×210mm), 157-200gsm coated or matte inner pages with
                200-250gsm covers, four-color offset (digital for short runs); saddle-stitch (8-64 pages), perfect bound,
                wire or case binding. Free layout and design mockup; files PDF/AI, 300 DPI, CMYK, 3mm bleed, fonts outlined;
                proof and lead time confirmed at quote, DHL 2-4 day worldwide delivery.
              </p>
            </div>
          )}
          {product.slug === 'small-batch-stickers' && locale === 'en' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="small-batch-stickers">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">Small Batch Sticker Printing · Direct Answer</p>
              <p>
                <strong>From 10 pieces with no bulk pressure — from US$0.45/pc on paper or kraft and US$0.60/pc on vinyl</strong>{' '}
                at 10 pcs (50 pcs: US$0.40 paper / US$0.55 vinyl), final price confirmed at quote. HP Indigo digital print
                with ICC color management (Delta E ≤3); waterproof PVC, PP synthetic, coated paper or kraft; free
                die-cutting for custom shapes, optional gold/silver foil. Typically 1–2 business days after artwork
                approval, confirmed at quote; sizes 10×10mm to 300×400mm.
              </p>
            </div>
          )}

          {/* G1 批 Q2（2026-11-27 承接層對照批勘誤後）：zh-hk 月曆+海報雙簇直答塊 ×2。
              真值源 products.ts：custom-calendars（minQuantity 1 / price_range HK$3-8/本 / 桌曆·掛曆·2027年曆）、
              a2-posters（minQuantity 10 / basePrice 16 / A2 420×594mm 尺寸語義源自 poster blog 12 鐵律文）；
              單變量 zh-hk（a1-posters 先例）；K3 14:10 開放式批准。 */}
          {product.slug === 'custom-calendars' && locale === 'zh-hk' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="custom-calendars">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">定製月曆 · 直接答案</p>
              <p>
                <strong>定製月曆 1 本起印，HK$3-8／本</strong>（起印價，量大批價以 30 秒 AI 報價確認）。
                桌曆／掛曆／2027 年曆多款式，適合企業禮品、地產代理客戶贈品、學校及社團訂製；
                交期與檔期以報價確認。
              </p>
            </div>
          )}
          {product.slug === 'a2-posters' && locale === 'zh-hk' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="a2-posters">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">A2 海報 · 直接答案</p>
              <p>
                <strong>A2 海報（420×594mm）10 張起印，HK$16／張起</strong>（大量階梯以報價確認）。
                數碼急件線最快即日，截單時效與附加費以報價確認；157-200g 銅版／相紙，
                PP 護膜、泡沫板裱貼、穿繩可選；A1 加大版同線供應。
              </p>
            </div>
          )}

          {/* G1 批2 頁2 直答塊（2026-12-12，transparent-stickers × zh-hk 單變量）。
              K3 2026-11-26 02:29 批准直答塊方案與排程；批2 順序 food-boxes → transparent-stickers。
              真值源: products.ts L795-853（minQuantity 10 / basePrice 0.38 / price_range HK$0.38-1.50 /
              10×2.35·100×1·500×0.75·1000×0.6 / 透明 PET·白墨·啞光膜·模切 20-120mm），
              線上 /zh-hk/product/transparent-stickers/ 首屏口徑（交期以報價確認）。
              交期不寫固定天數：products.ts 無 turnaround 字段，且同頁 5-7/3-5 待 K3 統一（k3 2026-12-12 尚未拍板）。
              不新增硬承諾；不碰 title/H1/meta/價格字段。 */}
          {product.slug === 'transparent-stickers' && locale === 'zh-hk' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="transparent-stickers">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">透明貼紙 · 直接答案</p>
              <p>
                <strong>透明貼紙 10 張起印，100 張 HK$0.38／張起</strong>（500 張 75 折、1,000 張 6 折；10 張試單可印，小批量單價以報價為準）。
                高透明 PET 面材，可選白墨打底，令圖案在玻璃與深色瓶身同樣實色；啞膜／光膜可選，防水與耐候依材質組合，
                適合玻璃瓶、化妝品、飲品標籤及冷鏈外貼。客製模切任何外形，常用寬邊 20–120mm。
              </p>
              <p>
                <strong>交期</strong>：打稿與生產時效以報價確認；本地送達 1-2 天，跨境 DHL 2-4 個工作天。
                貼紙品類可查詢 18:00 截單急件（翌日中午前，附加費與適用檔期以報價確認）。
              </p>
              <p>
                <strong>WhatsApp 落單請傳</strong>：① 尺寸／形狀 ② 材質（PET 透明／PVC 防水／PP 合成紙）③ 數量
                ④ 設計檔 ⑤ 是否要白墨 ⑥ 交貨地址／期望日期。
              </p>
            </div>
          )}

          {/* G1 批2 頁1 直答塊（2026-12-16，food-boxes × zh-hk 單變量）。
              K3 2026-11-26 02:29 批准直答塊方案與排程；批2 順序 food-boxes → transparent-stickers。
              真值源: products.ts（minQuantity 100 / basePrice 2.5 / price_range HK$2.5-18 /
              100×1·500×0.85·1000×0.7 / 350g 食品級白卡·400g 灰底白板 / PE·PLA 內層 /
              15×10×5cm~25×20×8cm / 四色柯式或數碼 / 燙金·窗口·局部 UV·可變 QR）。
              交期不寫固定天數：products.ts 無 turnaround 字段，頁面口徑並存（3-5 天 vs 以報價確認），
              以報價確認為準；不新增硬承諾；不碰 title/H1/meta/價格字段。 */}
          {product.slug === 'food-boxes' && locale === 'zh-hk' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="food-boxes">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">食品包裝盒 · 直接答案</p>
              <p>
                <strong>食品包裝盒 100 個起印，HK$2.5 起／個</strong>（100 個檔 HK$250；500 個 85 折、1,000 個 7 折，階梯以報價確認）。
                350g 食品級白卡／400g 灰底白板（食品級選項以訂單確認），可選 PE 淋膜或 PLA 內層防油防濕；
                四色柯式或數碼印刷，燙金／燙銀、PET 窗口、局部 UV、可變 QR Code 可選。
                盒型完全訂製，常見 15×10×5cm 至 25×20×8cm，天地蓋／書型盒／插口盒等結構皆可，免費刀模線模板。
              </p>
              <p>
                <strong>交期</strong>：打稿與生產時效以報價確認；港九新界順豐 1-2 個工作天（滿 HK$500 免運），跨境 DHL 2-4 個工作天。
                急件檔期與附加費以報價確認。
              </p>
              <p>
                <strong>WhatsApp 落單請傳</strong>：① 盒型／尺寸 ② 材質（350g 食品級白卡／400g 灰底白板、PE／PLA 內層）③ 數量
                ④ 設計檔（PDF/AI 300dpi）⑤ 交貨地址／期望日期 ⑥ 是否要窗口／燙金。
              </p>
            </div>
          )}

          {/* G1 批2 剩餘5頁之1 直答塊（2026-12-17，removable-stickers × zh-hk 單變量）。
              K3 2026-11-26 02:29 批准直答塊方案與排程；母提案頁5 = zh removable-stickers PDP
              （批2 其餘5頁：removable-stickers / certificates / en small-batch / red-packets / calendars）。
              真值源: products.ts ST-003（minQuantity 10 / basePrice 0.45 / price_range HK$0.45-1.60 /
              10×2.35·100×1·500×0.75×1000×0.6 / PP 合成紙·PET 透明膜·可移膠 /
              15×15mm~250×350mm / 四色數碼或柯式 / 模切·覆膜（啞膜／光膜）/ 3–5 次重貼）。
              交期不寫固定天數：products.ts 無 turnaround 字段，頁面並存 3-5 天 vs 以報價確認，
              以報價確認為準；不新增硬承諾；不碰 title/H1/meta/價格字段。 */}
          {product.slug === 'removable-stickers' && locale === 'zh-hk' && (
            <div className="mt-3 border border-[#BFDBFE] bg-[#EFF6FF] rounded-[10px] px-4 py-3.5 text-[15px] text-[#17284C] leading-[1.8]" data-direct-answer="removable-stickers">
              <p className="text-[13.5px] font-bold text-[#1D4ED8] mb-1.5">可移貼紙 · 直接答案</p>
              <p>
                <strong>可移貼紙 10 張起印，HK$0.45-1.60／張</strong>（按尺寸與數量；500 張 75 折、1,000 張 6 折；10 張試單可印，單價以報價為準）。
                特殊可移膠設計，移除後不留殘膠，適合車窗、玻璃櫥窗、短期展覽及試用品包裝；
                PP 合成紙／PET 透明膜可選，平滑面可重貼 3–5 次（24 小時初黏測試）。
              </p>
              <p>
                四色數碼或柯式（依數量）印刷，支援異形模切、啞膜／光膜覆膜及可變資料（序號／條碼／QR Code）；
                常見尺寸約 15×15mm 至 250×350mm。
              </p>
              <p>
                <strong>交期</strong>：打稿與生產時效以報價確認；港九新界順豐 1-2 個工作天（滿 HK$500 免運），跨境 DHL 2-4 個工作天。
                急件截稿與送達以報價確認。
              </p>
              <p>
                <strong>WhatsApp 落單請傳</strong>：① 尺寸／形狀 ② 材質（PP 合成紙／PET 透明膜）③ 數量
                ④ 設計檔 ⑤ 是否要覆膜／異形模切 ⑥ 交貨地址／期望日期。
              </p>
            </div>
          )}

          {splitHubLink && (
            <div className="mt-3 text-[14.5px] leading-[1.7] text-[#475467]" data-split-hub-link={product.slug}>
              <span>需要比較同類方案？</span>{' '}
              <a href={splitHubLink.href} className="font-semibold text-[#1D4ED8] underline underline-offset-2">
                {splitHubLink.label} →
              </a>
            </div>
          )}

          {/* 價格盒 */}
          <div className="mt-6 bg-[#FFF7ED] border border-[#FED7AA] rounded-[14px] p-5">
            <div className="text-[13px] font-semibold text-[#EA580C] uppercase tracking-[0.1em] mb-1">
              {anchor ? `${t.eachFrom}${anchor.big}` : fromPrice()}
            </div>
            <div className="flex items-baseline gap-1.5">
              <span className="font-mono text-[clamp(27px,3vw,38px)] font-bold text-[#F87314] tracking-[-0.02em]">{anchor ? anchor.big : fromPrice()}</span>
              <span className="text-[14px] text-[#6B7280]">{anchor ? `${anchor.unitLabel}${t.fromSuffix}` : ''}</span>
            </div>
            {!anchor && (
              <div className="text-[13.5px] text-[#6B7280] mt-1.5 font-medium">
                {topRow ? (isEn
                  ? `${topRow.qty.toLocaleString('en-US')} ${displayUnit}${t.batchLine}${lc(topRow.total)}`
                  : isJa
                  ? `${topRow.qty.toLocaleString('ja-JP')} ${displayUnit}${t.batchLine}${lc(topRow.total)}`
                  : `${topRow.qty.toLocaleString('en-US')} ${unitWord}起批 · 整批 HK$${topRow.total}`) : t.noAnchor}
              </div>
            )}
            <div className="text-[13.5px] text-[#6B7280] mt-0.5">{anchor ? anchor.sub : t.freeShip}</div>
          </div>

          {/* meta 行 */}
          <dl className="mt-4 border-t border-[#E5E7EB]">
            {metaRows.map(([val, label]) => (
              <div key={label} className="flex justify-between items-center py-2 border-b border-[#E5E7EB] text-[14.5px]">
                <span className="text-[#6B7280]">{label}</span>
                <span className="font-mono font-semibold text-[#1F2937]">{val}</span>
              </div>
            ))}
          </dl>

          {/* 2026-09-19 K3 裁决 1: v10.1 決策 1-B — 數碼線書刊/本冊類 SKU 的 AEO 快速答案塊 + 印刷方式統一說明
              (原本誤接在 page.tsx 未渲染的路徑上, 本次接入線上實際渲染的本組件) */}
          {isDigitalBook && (
            <div className="mt-4 bg-amber-50 border-l-4 border-amber-400 rounded-r-lg p-4">
              <p className="text-[13.5px] text-amber-900 leading-relaxed">
                <span className="font-semibold">⚡ {MOQ_AEO[locale].q}</span>{' '}
                {MOQ_AEO[locale].a}
              </p>
              <p className="text-xs text-amber-800/90 leading-relaxed mt-2">{MOQ_STANDARD_PARAGRAPH[locale]}</p>
            </div>
          )}

          {/* 2026-09-19 全站起訂量修正: 紙品線 (傳單/貼紙/賀卡) 10 張起印 AEO 塊
              口徑與 price-table 小批量檔同源 (開機費 + 隨量遞減單張價), 不含任何競品 MOQ 數字
              2026-09-23 Q-1 (交付物4): 手工注入路線废止 → 模板化派生组件 MoqQaBlock
              (价格阶梯之后渲染, 见下方); 此处块移除, 原硬编码内容不渲染 */}

          {/* K3 2026-10-29 拍板「立即購買」: 購買按鈕區 (數量 + 加入購物車 + 立即購買; 幣種口徑 = feed 同源) */}
          <PdpPurchaseButtons product={product} locale={locale} />

          {/* CTA 行 */}
          <div className="mt-5 grid grid-cols-2 gap-3">
            <a href={quoteUrl} className="text-center bg-[#F87314] text-white font-bold text-[16px] py-[15px] rounded-[10px] shadow-[0_8px_22px_rgba(248,115,20,0.3)] hover:brightness-95">
              {t.ctaQuote}
            </a>
            <a href={waUrl} target="_blank" rel="noopener noreferrer" className="text-center bg-[#25D366] text-white font-bold text-[16px] py-[15px] rounded-[10px] hover:brightness-95">
              {t.ctaWa}
            </a>
          </div>

          {/* trust 三點（文案 = 既有信任聲明） */}
          <ul className="mt-4 flex flex-wrap gap-x-5 gap-y-1.5 text-[13.5px] text-[#6B7280]">
            <li className="inline-flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-[#16A34A]" />{t.trustFactory}</li>
            <li className="inline-flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-[#16A34A]" />{t.trustDesign}</li>
            <li className="inline-flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-[#16A34A]" />{t.trustProof}</li>
            <li className="inline-flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-[#16A34A]" />{t.trustDelivery}</li>
            <li className="inline-flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-[#16A34A]" />{t.trustGuarantee}</li>
          </ul>
        </div>
      </section>

      {/* ═══ 藍本 .ladder 價格階梯（真實檔位數據; C1: 无价格表 SKU 整段隐藏, 禁编数字）+ .rail 側欄 ═══ */}
      {rows.length > 0 && (
      <section className="max-w-[1320px] mx-auto px-6 mb-16">
        <div className="flex items-center gap-2.5 text-[14px] font-bold tracking-[0.14em] text-[#2873F5] uppercase mb-2.5">
          <span className="inline-block w-[22px] h-[3px] bg-[#F87314] rounded-[2px]" aria-hidden="true" />
          {t.ladderEyebrow}
        </div>
        <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3] mb-5">
          {t.ladderTitle}<em className="not-italic text-[#F87314]">{t.ladderTitleEm.replace('{unit}', displayUnit)}</em>
        </h2>
        <div className="grid gap-9 lg:grid-cols-[minmax(0,15fr)_minmax(0,7fr)] items-stretch">
          <div>
            <div className="bg-white border border-[#E5E7EB] rounded-[18px] p-6 sm:p-7 shadow-[0_1px_3px_rgba(16,24,40,0.07)] flex flex-col h-full">
              <div className="flex items-end justify-between gap-5 mb-6">
                <div>
                  <div className="font-mono text-[clamp(34px,4vw,52px)] font-bold text-[#F87314] tracking-[-0.03em] leading-none">{savePct}%</div>
                  <div className="text-[16px] font-bold text-[#1F2937] mt-2">{t.ladderSave
                    .replace('{qty1}', (bestRow ? bestRow.qty : 1000).toLocaleString('en-US'))
                    .replace('{qty2}', (rows[0] ? rows[0].qty : 50).toLocaleString('en-US'))
                    .replace(/\{unit\}/g, displayUnit)}</div>
                </div>
                {cfg?.label?.['zh-hk'] && (
                  <div className="hidden sm:block text-[14px] text-[#6B7280] text-right max-w-[260px] leading-[1.7]">{cfg.label[locale] || cfg.label['zh-hk']}</div>
                )}
              </div>
              <div>
                {rows.map((r) => (
                  <div key={r.qty} className="relative grid grid-cols-[88px_1fr_150px] gap-4 items-center py-[11px] border-b border-dashed border-[#EBECEF] last:border-b-0">
                    {r.unit === unitMin && (
                      <span className="absolute right-0 top-[-9px] bg-[#F87314] text-white text-[13px] font-bold px-[9px] py-[2px] rounded-full">{t.bestValue}</span>
                    )}
                    <span className="font-mono font-bold text-[16.5px] text-right whitespace-nowrap">{r.qty} {displayUnit}</span>
                    <span className="relative h-[28px] bg-[#F3F4F6] rounded-[6px] overflow-hidden">
                      <span
                        className={`absolute left-0 top-0 bottom-0 rounded-[6px] min-w-[8px] ${r.unit === unitMin ? 'bg-[#F87314]' : 'bg-[#2873F5]'}`}
                        style={{ width: `${Math.max(8, Math.round((r.unit / unitMax) * 100))}%` }}
                      />
                    </span>
                    <span className="text-right whitespace-nowrap">
                      <span className={`font-mono font-bold text-[19px] ${r.unit === unitMin ? 'text-[#F87314]' : 'text-[#1F2937]'}`}>{lc(r.unit)}</span>
                      <span className="text-[14px] text-[#6B7280]">{isEn ? `/${displayUnit} · batch ${formatPriceForLocale(r.total, 'en').text}` : isJa ? `/${displayUnit} · セット ${formatPriceForLocale(r.total, 'ja').text}` : `/${unitWord} · 整批 ${r.total}`}</span>
                    </span>
                  </div>
                ))}
              </div>
              <p className="text-[14.5px] text-[#6B7280] mt-3.5">{t.ladderNote}</p>
            </div>
          </div>
          <div className="bg-white border border-[#E5E7EB] rounded-[18px] p-6 sm:p-7 self-stretch lg:sticky lg:top-[88px] shadow-[0_10px_30px_rgba(17,24,39,0.08)] flex flex-col justify-between h-full">
            <div className="text-[14px] font-bold uppercase tracking-[0.12em] text-[#2873F5] mb-2">{t.railQuote}</div>
            <div className="font-mono text-[26px] font-bold text-[#F87314] leading-tight">{isEn ? 'From ' : ''}{anchor ? anchor.big : fromPrice()}<span className="text-[15px] font-normal text-[#6B7280]">{anchor ? `${anchor.unitLabel}${t.fromSuffix}` : ''}</span></div>
            <div className="text-[14.5px] text-[#6B7280] mt-1 mb-4">{bestRow ? (isEn
              ? `${bestRow.qty.toLocaleString('en-US')} ${displayUnit}${t.batchLine}${lc(bestRow.total)}`
              : isJa
              ? `${bestRow.qty.toLocaleString('ja-JP')} ${displayUnit}${t.batchLine}${lc(bestRow.total)}`
              : `${bestRow.qty.toLocaleString('en-US')} ${unitWord}整批 HK$${bestRow.total}`) : ''}</div>
            <dl className="border-t border-[#F0F1F3]">
              <div className="flex justify-between py-2.5 border-b border-[#F0F1F3] text-[15px]"><dt className="text-[#6B7280]">{t.stdDelivery}</dt><dd className="font-semibold">{t.stdDeliveryVal}</dd></div>
              <div className="flex justify-between py-2.5 border-b border-[#F0F1F3] text-[15px] font-bold"><dt className="text-[#6B7280] font-normal">{t.rushLabel}</dt><dd className="font-bold">{t.rushValue}</dd></div>
              <div className="flex justify-between py-2.5 border-b border-[#F0F1F3] text-[15px]"><dt className="text-[#6B7280]">{t.freeShipHK}</dt><dd className="font-semibold">{t.freeShipHKVal}</dd></div>
            </dl>
            <div className="grid gap-2.5 mt-5">
              <a href={quoteUrl} className="text-center bg-[#F87314] text-white font-bold text-[16.5px] py-3 rounded-[10px] hover:brightness-95">{t.ctaQuote}</a>
              <a href={waUrl} target="_blank" rel="noopener noreferrer" className="text-center bg-[#25D366] text-white font-bold text-[16.5px] py-3 rounded-[10px] hover:brightness-95">{t.ctaWa}</a>
            </div>
          </div>
        </div>
      </section>
      )}

      {/* ═══ Q-1 (交付物4) MOQ 問答塊: 价格阶梯之后、产品详情之前 (模板化派生, 100% products.ts/price-table) ═══ */}
      {isPaperGoods && (
        <MoqQaBlock locale={locale} slug={product.slug} minQuantity={product.minQuantity} />
      )}

      {/* ═══ 服務承諾一體色塊（修訂輪8 #5: 三塊合併為一條皇家藏青大色塊，內含三部分內容；即日急件橙色塊整體可點，鏈接即日印刷服務） ═══ */}
      <section className="max-w-[1320px] mx-auto px-6 mb-16">
        <div
          className="rounded-[18px] p-6 sm:p-8 md:p-9 text-white"
          style={{ background: 'var(--color-royal-navy-grad)', boxShadow: 'inset 0 1px 0 rgba(255,255,255,0.12), 0 14px 30px rgba(15,31,61,0.24)' }}
        >
          <div className="grid gap-6 md:grid-cols-[1fr_1fr_320px]">
            <div className="p-5">
              <div className="font-extrabold text-[19px] mb-1.5 text-white">{t.svcStdTitle}</div>
              <p className="text-[15px] text-white/90 leading-[1.65]">{t.svcStdDesc}</p>
            </div>
            <div className="p-5">
              <div className="font-extrabold text-[19px] mb-1.5 text-white">{t.svcDhlTitle}</div>
              <p className="text-[15px] text-white/90 leading-[1.65]">{t.svcDhlDesc}</p>
            </div>
            <a href={rushUrl} className="block bg-[#F87314] rounded-[14px] p-5 group">
              <div className="font-extrabold text-[19px] mb-1.5 text-white">{t.svcRushTitle}</div>
              <p className="text-[15px] text-white/95 leading-[1.65]">{t.svcRushDesc}</p>
            </a>
          </div>
        </div>
      </section>

      {/* ═══ 藍本 .det 產品詳情手風琴（longDescription 逐字節內容） ═══ */}
      <section className="max-w-[1320px] mx-auto px-6 mb-16">
        <div className="flex items-center gap-2.5 text-[14px] font-bold tracking-[0.14em] text-[#2873F5] uppercase mb-2.5">
          <span className="inline-block w-[22px] h-[3px] bg-[#F87314] rounded-[2px]" aria-hidden="true" />
          {t.detEyebrow}
        </div>
        <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3] mb-5">{t.productDetails}</h2>
        <div>
          {detailSections.map((s, i) => (
            <details key={s.title || `sec-${i}`} className="group bg-white border border-[#E5E7EB] rounded-xl mb-2.5 shadow-[0_1px_3px_rgba(16,24,40,0.07)]" open={i === 0}>
              {s.title && (
                <summary className="cursor-pointer list-none px-[22px] py-[19px] font-bold text-[20px] flex justify-between items-center gap-4 [&::-webkit-details-marker]:hidden">
                  {s.title}
                  <span className="font-mono text-[22px] text-[#2873F5] transition-transform duration-200 group-open:rotate-45 shrink-0">+</span>
                </summary>
              )}
              <div className="px-[22px] pb-6 text-[#3A4250] text-[16px] leading-[1.85] [&_h3]:hidden [&_p]:mb-3 [&_ul]:mb-3 [&_li]:list-disc [&_li]:ml-6 [&_li]:mb-1 [&_table]:w-full [&_table]:border-collapse [&_table]:my-4 [&_table]:text-[15px] [&_th]:border [&_th]:border-[#E5E7EB] [&_th]:bg-[#F3F4F6] [&_th]:p-2.5 [&_th]:text-left [&_td]:border [&_td]:border-[#E5E7EB] [&_td]:p-2.5 [&_tr:nth-child(even)]:bg-[#F8FAFD]">
                <div dangerouslySetInnerHTML={{ __html: s.html }} />
              </div>
            </details>
          ))}
          {/* 規格參數 + 產品特點（products.ts specs/features 數據） */}
          <details className="group bg-white border border-[#E5E7EB] rounded-xl mb-2.5 shadow-[0_1px_3px_rgba(16,24,40,0.07)]">
            <summary className="cursor-pointer list-none px-[22px] py-[19px] font-bold text-[20px] flex justify-between items-center gap-4 [&::-webkit-details-marker]:hidden">
              {t.specsTitle}
              <span className="font-mono text-[22px] text-[#2873F5] transition-transform duration-200 group-open:rotate-45 shrink-0">+</span>
            </summary>
            <div className="px-[22px] pb-6 text-[#3A4250] text-[16px] leading-[1.85]">
              {product.specs && (
                <dl className="mb-4">
                  {Object.entries(product.specs).map(([k, v]) => (
                    v ? (
                      <div key={k} className="grid grid-cols-[128px_1fr] gap-4 py-2.5 border-b border-[#F0F1F3] text-[15.5px]">
                        {/* Step 5 (B2): 欄名 (dt) 也必須本地化 — 原本直出 Object.keys 的英文欄名, zh-hk 頁會顯示英文 */}
                        <dt className="font-bold text-[#1F2937]">{localizeSpecField(k, locale)}</dt>
                        <dd className="text-[#6B7280]">{localizeSpecValue(v, locale)}</dd>
                      </div>
                    ) : null
                  ))}
                </dl>
              )}
              {product.features && (
                <ul>
                  {product.features.map((f) => (
                    <li key={f} className="list-disc ml-6 mb-1">{localizeSpecValue(f, locale)}</li>
                  ))}
                </ul>
              )}
            </div>
          </details>
        </div>
      </section>

      {/* ═══ 藍本 .proof 工廠品控實證帶（工廠實拍 = 信任要素, 執行卡 §5③ 禁刪） ═══ */}
      <section className="max-w-[1320px] mx-auto px-6 mb-16">
        <div className="grid gap-4 lg:grid-cols-3">
          {proofImages.map(([src, tag, caption]) => (
            <figure key={src} className="relative rounded-[18px] overflow-hidden border border-[#E5E7EB] bg-[#F3F3F3]">
              <div className="relative [aspect-ratio:4/3]">
                <Image src={src} alt={caption} fill className="object-cover" unoptimized loading="lazy" sizes="(max-width: 1024px) 100vw, 420px" />
              </div>
              <figcaption className="absolute left-3.5 bottom-3.5 right-3.5 flex items-center gap-2.5 bg-[rgba(21,38,73,0.82)] text-white rounded-[9px] px-3.5 py-2.5 backdrop-blur-[3px]">
                <span className="font-mono text-[11.5px] font-bold tracking-[0.06em] bg-[#F87314] rounded-[5px] px-1.5 py-0.5 shrink-0">{tag}</span>
                <span className="text-[13.5px] font-semibold">{caption}</span>
              </figcaption>
            </figure>
          ))}
        </div>
      </section>

      {/* ═══ 藍本 .steps 6 步落單流程（數據: conversion orderFlow, 與 PLP 同源） ═══ */}
      {conv?.orderFlow && (
        <section className="max-w-[1320px] mx-auto px-6 mb-16 bg-[#F2F6FF] rounded-[22px] p-7 sm:p-8 lg:p-9">
          <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3] text-center mb-7">{conv.orderFlow.title}</h2>
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6">
            {conv.orderFlow.steps.map((s, i) => (
              <div key={s.title} className="relative px-3.5 text-center">
                {i < conv!.orderFlow!.steps.length - 1 && (
                  <span aria-hidden="true" className="absolute top-6 left-[calc(50%+30px)] right-[calc(-50%+30px)] border-t-2 border-dashed border-[#C9D6F2]" />
                )}
                <div className="w-12 h-12 rounded-full bg-white border-2 border-[#2873F5] text-[#2873F5] font-mono font-bold text-lg flex items-center justify-center mx-auto mb-3 relative z-[1]">
                  {i + 1}
                </div>
                <b className="block text-[15.5px] mb-1.5">{s.title}</b>
                <p className="text-[14px] text-[#6B7280] leading-[1.6]">{s.desc}</p>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* ═══ 藍本 .ufs 適用場景與檔案規格（sku-seo body 逐字; 交稿規範拆側欄卡; C1: 无 body SKU 整段隐藏防空段） ═══ */}
      {(bodyLead || bodyMain.length > 0) && (
      <section className="max-w-[1320px] mx-auto px-6 mb-16">
        <div className="flex items-center gap-2.5 text-[14px] font-bold tracking-[0.14em] text-[#2873F5] uppercase mb-2.5">
          <span className="inline-block w-[22px] h-[3px] bg-[#F87314] rounded-[2px]" aria-hidden="true" />
          {t.ufsEyebrow}
        </div>
        <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3] mb-5">{t.ufsTitle}</h2>
        <div className="grid gap-10 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)]">
          <div>
            <p className="text-[19px] text-[#1F2937] font-semibold leading-[1.85] mb-5 pb-5 border-b-2 border-[#1F2937]">{parseInlineLinks(bodyLead)}</p>
            {bodyMain.map((p, i) => renderBodyPara(p, `p-${i}`))}
          </div>
          <aside className="self-start lg:sticky lg:top-[88px]">
            <div className="bg-[#F2F6FF] border border-[#E5E7EB] rounded-[14px] p-[18px]">
              <b className="block text-[16.5px] mb-2.5">{t.specHead}</b>
              <dl>
                {specRows.map(([v, k]) => (
                  <div key={k} className="flex justify-between items-center py-2 border-b border-[#E5E7EB] text-[15px]">
                    <span className="text-[#6B7280]">{k}</span>
                    <span className="font-mono font-semibold text-[#1F2937]">{v}</span>
                  </div>
                ))}
              </dl>
              <p className="text-[14px] text-[#6B7280] leading-[1.75] mt-3.5">{specNote}</p>
            </div>
          </aside>
        </div>
      </section>
      )}

      {/* ═══ 為何選擇智印港 — 皇家藏青色塊（修訂輪4: PDP 用 navy 變體; PLP 保持 light; 組件復用 TrustBadgeBlock; C3: 传 locale 供 en/ja 走现有条目） ═══ */}
      <TrustBadgeBlock variant="navy" locale={locale} />

      {/* ═══ FAQ（數據: coreProductFAQMap, 藍本手風琴樣式） ═══ */}
      {faqItems.length > 0 && (
        <section className="max-w-[1320px] mx-auto px-6 mb-16">
          <div className="flex items-center gap-2.5 text-[14px] font-bold tracking-[0.14em] text-[#2873F5] uppercase mb-2.5">
            <span className="inline-block w-[22px] h-[3px] bg-[#F87314] rounded-[2px]" aria-hidden="true" />
            FAQ
          </div>
          <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3] mb-5">{t.faqTitle}</h2>
          <div>
            {faqItems.map((f, i) => (
              <details key={f.q} className="group bg-white border border-[#E5E7EB] rounded-xl mb-2.5 shadow-[0_1px_3px_rgba(16,24,40,0.07)]" open={i === 0}>
                <summary className="cursor-pointer list-none px-[22px] py-[19px] font-bold text-[16.5px] flex justify-between items-center gap-4 [&::-webkit-details-marker]:hidden">
                  {f.q}
                  <span className="font-mono text-[22px] text-[#2873F5] transition-transform duration-200 group-open:rotate-45 shrink-0">+</span>
                </summary>
                <div className="px-[22px] pb-5 text-[15.5px] text-[#444444] leading-[1.85]">{parseInlineLinks(f.a)}</div>
              </details>
            ))}
          </div>
        </section>
      )}

      {/* ═══ 頁底 CTA（修訂輪4: 皇家藏青色塊底色 + 上移至相關產品之前） ═══ */}
      <section className="max-w-[1320px] mx-auto px-6 mb-16">
        <div
          className="rounded-[20px] p-8 sm:p-12 text-center"
          style={{ background: 'var(--color-royal-navy-grad)', boxShadow: 'inset 0 1px 0 rgba(255,255,255,0.12), 0 14px 30px rgba(15,31,61,0.24)' }}
        >
          <h3 className="text-[clamp(22px,2.6vw,29px)] font-extrabold mb-2.5 text-white">{t.ctaFooterTitle}</h3>
          <p className="text-white/80 text-[16px] mb-6">{t.ctaFooterDesc}</p>
          <div className="flex gap-3.5 justify-center flex-wrap">
            <a href={quoteUrl} className="inline-flex items-center gap-2 bg-[#F87314] text-white font-bold text-[16.5px] px-[34px] py-[15px] rounded-[11px] shadow-[0_8px_22px_rgba(248,115,20,0.3)] hover:brightness-95">{t.ctaQuote}</a>
            <a href={waUrl} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 bg-[#25D366] text-white font-bold text-[16.5px] px-[34px] py-[15px] rounded-[11px] hover:brightness-95">{t.ctaWa}</a>
          </div>
        </div>
      </section>

      {/* ═══ 藍本 .related 相關產品（同源選取邏輯, 藍本卡片樣式） ═══ */}
      {related.length > 0 && (
        <section className="max-w-[1320px] mx-auto px-6 mb-16">
          <div className="flex items-center justify-between mb-5">
            <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3]">{t.relatedTitle}</h2>
            <a href={`${localePrefix}/category/${product.category_slug}/`} className="text-[15px] font-bold text-[#2873F5] hover:underline">{t.viewAll}</a>
          </div>
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            {related.map((p) => {
              const a = getDisplayAnchor(p.slug, locale);
              return (
                <article key={p.sku_code} className="bg-white border border-[#E5E7EB] rounded-[14px] overflow-hidden shadow-[0_1px_3px_rgba(16,24,40,0.07)] transition-[box-shadow,border-color] duration-200 hover:border-[#C9D6F2] hover:shadow-[0_8px_24px_rgba(40,115,245,0.09)]">
                  <a href={`${localePrefix}/product/${p.slug}/`} className="block relative [aspect-ratio:1/1] bg-[#F3F3F3] overflow-hidden">
                    <Image src={getProductMainImage(p, locale)} alt={normalizeTitle(getProductDisplayTitle(p, locale))} fill className="object-cover" unoptimized loading="lazy" sizes="(max-width: 1024px) 50vw, 320px" />
                  </a>
                  <div className="p-3.5 pb-4">
                    <h3 className="text-[15.5px] font-bold leading-[1.5] h-12 overflow-hidden line-clamp-2 mb-1.5">
                      <a href={`${localePrefix}/product/${p.slug}/`} className="hover:text-[#2873F5]">{normalizeTitle(getProductDisplayTitle(p, locale))}</a>
                    </h3>
                    <div className="font-mono text-[16px] font-bold text-[#F87314]">
                      {locale === 'en' ? 'From ' : ''}{a ? a.big : (locale === 'zh-hk' ? p.price_range : convertToFromPrice(p.price_range, locale, p.category_slug, p.slug))}
                      <span className="text-[13px] font-normal text-[#6B7280]">{a ? `${a.unitLabel}${t.fromSuffix}` : ''}</span>
                    </div>
                  </div>
                </article>
              );
            })}
          </div>
        </section>
      )}

      {/* 移動端吸底報價軌（藍本 .mrail; 價格 = 真實檔位錨點） */}
      <div className="flex sm:hidden fixed left-0 right-0 bottom-0 z-[60] bg-white border-t border-[#E5E7EB] px-3.5 py-2.5 gap-2.5 items-center shadow-[0_-4px_20px_rgba(0,0,0,0.08)]">
        <span className="whitespace-nowrap">
          <span className="font-mono font-bold text-[#F87314] text-[16px]">{anchor ? anchor.big : fromPrice()}</span>
          <span className="text-[12.5px] text-[#6B7280]">{bestRow ? (isEn
            ? ` · ${bestRow.qty.toLocaleString('en-US')} ${displayUnit}${t.batchLine}${lc(bestRow.total)}`
            : isJa
            ? ` · ${bestRow.qty.toLocaleString('ja-JP')} ${displayUnit}${t.batchLine}${lc(bestRow.total)}`
            : ` · ${bestRow.qty.toLocaleString('en-US')} ${unitWord}整批 HK$${bestRow.total}`) : ''}</span>
        </span>
        <a href={quoteUrl} className="flex-1 text-center bg-[#F87314] text-white font-bold text-[13.5px] py-[11px] rounded-[9px]">{t.mrailQuote}</a>
        <a href={waUrl} target="_blank" rel="noopener noreferrer" className="flex-1 text-center bg-[#25D366] text-white font-bold text-[13.5px] py-[11px] rounded-[9px]">WhatsApp</a>
      </div>
    </main>
  );
}
