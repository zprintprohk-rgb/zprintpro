'use client';

import React, { useState } from 'react';
import Image from 'next/image';
import { getBlogImage } from '@/data/blog-m3-images';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Menu, X, Phone, Mail, ShoppingCart, ChevronDown } from 'lucide-react';
import { Locale, getWebLogoUrl, getWebLogoAlt } from '@/lib/seo';
import { useCart } from '@/lib/cart-context';
import { getWhatsAppLinkProps } from '@/lib/whatsapp';
import { trackPhoneClick } from '@/lib/tracking';
import { SearchDropdown } from './SearchDropdown';

interface HeaderProps {
  locale: Locale;
}

const translations = {
  'zh-hk': {
    phone: '+86 198 8085 1334',
    email: 'zprintpro@outlook.com',
    whatsapp: 'WhatsApp',
    support: '24/7 客戶服務',
    searchPlaceholder: '搜尋印刷產品 (傳單/貼紙/包裝盒/海報...)',
    search: '搜尋',
    cart: '購物車',
    home: '首頁',
    knowledge: '印刷知識',
    contact: '聯絡我們',
    getQuote: '免費報價',
    noResults: '沒有相關結果, 試試其他關鍵字?',
    categories: {
      'paper-bags': '紙袋印刷',
      'flyers': '宣傳單張',
      'stickers': '貼紙印刷',
      'packaging': '包裝盒訂製',
      'posters': '海報印刷',
      'books': '書刊印刷',
      'educational': '學校印刷',
    },
    navOrder: ['flyers', 'stickers', 'packaging', 'posters', 'books', 'educational'] as const,
  },
  en: {
    phone: '+86 198 8085 1334',
    email: 'zprintpro@outlook.com',
    whatsapp: 'WhatsApp',
    support: '24/7 Customer Service',
    searchPlaceholder: 'Search printing products (Flyers/Cards/Stickers...)',
    search: 'Search',
    cart: 'Cart',
    home: 'Home',
    knowledge: 'Knowledge',
    contact: 'Contact Us',
    getQuote: 'Get Quote',
    noResults: 'No results found. Try other keywords?',
    categories: {
      'paper-bags': 'Paper Bags',
      'flyers': 'Flyers',
      'stickers': 'Stickers',
      'packaging': 'Packaging',
      'posters': 'Posters',
      'books': 'Booklet Printing',
      'educational': 'School Printing',
    },
    navOrder: ['flyers', 'stickers', 'packaging', 'posters', 'books', 'educational'] as const,
  },
  ja: {
    phone: '+86 198 8085 1334',
    email: 'zprintpro@outlook.com',
    whatsapp: 'WhatsApp',
    support: '24時間年中無休サポート',
    searchPlaceholder: '印刷製品を検索 (チラシ/紙袋/ステッカー...)',
    search: '検索',
    cart: 'カート',
    home: 'ホーム',
    knowledge: '印刷知識',
    contact: 'お問い合わせ',
    getQuote: '見積もり',
    noResults: '結果が見つかりません。他のキーワードをお試しください。',
    categories: {
      'paper-bags': '紙袋印刷',
      'flyers': 'チラシ印刷',
      'stickers': 'ステッカー印刷',
      'packaging': 'パッケージ印刷',
      'posters': 'ポスター印刷',
      'books': '冊子印刷',
      'educational': '教科書印刷',
    },
    navOrder: ['flyers', 'stickers', 'packaging', 'posters', 'books', 'educational'] as const,
  },
};

const categorySubItems: Record<string, string[]> = {
  'paper-bags': ['kraft-paper-bags', 'white-card-bags', 'gift-bags', 'eco-paper-bags', 'handle-bags', 'large-bags'],
  'flyers': ['a4-flyers', 'a5-flyers', 'double-sided-flyers', 'folded-leaflets', 'thick-paper-flyers', 'same-day-flyers'],
  'stickers': ['waterproof-stickers', 'transparent-stickers', 'foil-stickers', 'die-cut-stickers', 'removable-stickers', 'fruit-food-label-stickers'],
  'packaging': ['cosmetic-boxes', 'food-boxes', 'mailer-boxes', 'folding-boxes', 'rigid-boxes', 'magnetic-closure-gift-box'],
  'posters': ['a2-posters', 'a1-posters', 'outdoor-posters', 'display-posters', 'art-posters', 'adhesive-posters'],
  'educational': ['exercise-books', 'certificates', 'school-flyers', 'textbooks'],
  'books': ['catalog-printing', 'saddle-stitch-booklets', 'perfect-bound-books', 'hardcover-books', 'spiral-notebooks'],
};

// 印刷知識下拉菜單內容（文章分類）— 公司新聞置頂
const knowledgeSubItems: Record<string, string[]> = {
  'zh-hk': ['公司新聞', '畫冊知識', '貼紙知識', '包裝盒知識', '印刷工藝', '常見問題'],
  'en': ['Company News', 'Brochure Guide', 'Sticker Guide', 'Packaging Guide', 'Printing Techniques', 'FAQ'],
  'ja': ['会社ニュース', 'パンフレット知識', 'ステッカー知識', '包装箱知識', '印刷技術', 'よくある質問'],
};

const categoryCounts: Record<string, number> = {
  'paper-bags': 6,
  'flyers': 7,
  'stickers': 9,
  'packaging': 10,
  'posters': 6,
  'educational': 4,
  'books': 5,
};

// 下拉菜單對齊偏移（居中以按鈕中心為基準，再偏移）
const dropdownOffsets: Record<string, string> = {
  'paper-bags': 'translateX(calc(-50% - 240px))',
  'flyers': 'translateX(calc(-50% + 160px))',
  'stickers': 'translateX(calc(-50% + 80px))',
  'packaging': 'translateX(-50%)',
  'posters': 'translateX(calc(-50% - 80px))',
  'educational': 'translateX(calc(-50% - 240px))',
  'books': 'translateX(calc(-50% - 160px))',
  'blog': 'translateX(calc(-50% - 240px))',
};

const subItemNames: Record<string, Record<string, string>> = {
  'zh-hk': {
    'kraft-paper-bags': '牛皮紙袋', 'white-card-bags': '白卡紙袋', 'gift-bags': '禮品袋',
    'eco-paper-bags': '環保紙袋', 'handle-bags': '手提紙袋', 'large-bags': '大號紙袋',
    'a4-flyers': 'A4宣傳單張', 'a5-flyers': 'A5宣傳單張', 'double-sided-flyers': '雙面宣傳單張',
    'folded-leaflets': '摺頁宣傳單', 'thick-paper-flyers': '厚紙宣傳單', 'same-day-flyers': '即日宣傳單張',
    'waterproof-stickers': '防水貼紙', 'transparent-stickers': '透明貼紙',
    'foil-stickers': '燙金貼紙', 'die-cut-stickers': '異形貼紙', 'removable-stickers': '可移除貼紙',
    'fruit-food-label-stickers': '水果食品貼紙',
    'cosmetic-boxes': '化妝品盒', 'food-boxes': '食品包裝盒',
    'mailer-boxes': '快遞紙盒', 'folding-boxes': '摺疊盒', 'rigid-boxes': '硬盒',
    'magnetic-closure-gift-box': '磁吸翻蓋禮盒', 'electronics-packaging-box': '電子產品包裝盒',
    'kraft-paper-packaging-box': '牛皮紙包裝盒', 'gang-run-card-boxes': '拼版白卡彩盒',
    'a2-posters': 'A2海報', 'a1-posters': 'A1海報', 'outdoor-posters': '戶外海報',
    'display-posters': '展示海報', 'art-posters': '藝術海報', 'adhesive-posters': '背膠海報',
    'exercise-books': '練習簿', 'certificates': '證書', 'school-flyers': '學校傳單', 'textbooks': '教科書',
    'catalog-printing': '畫冊印刷', 'saddle-stitch-booklets': '騎馬釘小冊子', 'perfect-bound-books': '無線膠裝書籍', 'hardcover-books': '精裝書籍', 'spiral-notebooks': '線圈筆記本',
  },
  en: {
    'kraft-paper-bags': 'Kraft Paper Bags', 'white-card-bags': 'White Card Bags', 'gift-bags': 'Gift Bags',
    'eco-paper-bags': 'Eco Paper Bags', 'handle-bags': 'Handle Bags', 'large-bags': 'Large Bags',
    'a4-flyers': 'A4 Flyers', 'a5-flyers': 'A5 Flyers', 'double-sided-flyers': 'Double-sided Flyers',
    'folded-leaflets': 'Folded Leaflets', 'thick-paper-flyers': 'Thick Paper Flyers', 'same-day-flyers': 'Same-day Flyers',
    'waterproof-stickers': 'Waterproof Stickers', 'transparent-stickers': 'Transparent Stickers',
    'foil-stickers': 'Foil Stickers', 'die-cut-stickers': 'Die-cut Stickers', 'removable-stickers': 'Removable Stickers',
    'fruit-food-label-stickers': 'Fruit & Food Label Stickers',
    'cosmetic-boxes': 'Cosmetic Boxes', 'food-boxes': 'Food Boxes',
    'mailer-boxes': 'Mailer Boxes', 'folding-boxes': 'Folding Boxes', 'rigid-boxes': 'Rigid Boxes',
    'magnetic-closure-gift-box': 'Magnetic Closure Gift Box', 'electronics-packaging-box': 'Electronics Packaging Box',
    'kraft-paper-packaging-box': 'Kraft Paper Packaging Box', 'gang-run-card-boxes': 'Gang-Run White Card Boxes',
    'a2-posters': 'A2 Posters', 'a1-posters': 'A1 Posters', 'outdoor-posters': 'Outdoor Posters',
    'display-posters': 'Display Posters', 'art-posters': 'Art Posters', 'adhesive-posters': 'Adhesive Posters',
    'exercise-books': 'Exercise Books', 'certificates': 'Certificates', 'school-flyers': 'School Flyers', 'textbooks': 'Textbooks',
    'catalog-printing': 'Catalog Printing', 'saddle-stitch-booklets': 'Saddle-Stitch Booklets', 'perfect-bound-books': 'Perfect-Bound Books', 'hardcover-books': 'Hardcover Books', 'spiral-notebooks': 'Spiral Notebooks',
  },
  ja: {
    'kraft-paper-bags': 'クラフト紙袋', 'white-card-bags': '白卡紙袋', 'gift-bags': 'ギフトバッグ',
    'eco-paper-bags': 'エコ紙袋', 'handle-bags': '手提げ紙袋', 'large-bags': '大判紙袋',
    'a4-flyers': 'A4チラシ', 'a5-flyers': 'A5チラシ', 'double-sided-flyers': '両面チラシ',
    'folded-leaflets': '折りパンフレット', 'thick-paper-flyers': '厚紙チラシ', 'same-day-flyers': '即日チラシ',
    'waterproof-stickers': '防水ステッカー', 'transparent-stickers': '透明ステッカー',
    'foil-stickers': '燙金ステッカー', 'die-cut-stickers': 'ダイカットステッカー', 'removable-stickers': '剥がせるステッカー',
    'fruit-food-label-stickers': 'フルーツ・食品ラベル',
    'cosmetic-boxes': '化粧品箱', 'food-boxes': '食品箱',
    'mailer-boxes': '配送箱', 'folding-boxes': '組み立て箱', 'rigid-boxes': '化粧箱',
    'magnetic-closure-gift-box': 'マグネット蓋ギフト箱', 'electronics-packaging-box': '電子製品包装箱',
    'kraft-paper-packaging-box': 'クラフト包装箱', 'gang-run-card-boxes': '合版ホワイトカードボックス',
    'a2-posters': 'A2ポスター', 'a1-posters': 'A1ポスター', 'outdoor-posters': '屋外ポスター',
    'display-posters': '展示ポスター', 'art-posters': 'アートポスター', 'adhesive-posters': '粘着ポスター',
    'exercise-books': 'ワークブック', 'certificates': '証明書', 'school-flyers': '学校チラシ', 'textbooks': '教科書',
    'catalog-printing': 'カタログ印刷', 'saddle-stitch-booklets': '中綴じ冊子', 'perfect-bound-books': '無線綴じ書籍', 'hardcover-books': 'ハードカバー書籍', 'spiral-notebooks': 'スパイラルノート',
  },
};

const bookHeroImageSlugs = new Set([
  'catalog-printing',
  'saddle-stitch-booklets',
  'perfect-bound-books',
  'hardcover-books',
  'spiral-notebooks',
]);

function getFeaturedImage(slug: string, locale: Locale): string {
  // 书刊 5 SKU 没有 categories/{slug}.webp 命名图，使用 products.ts 对应的真实本地化主图路径。
  if (bookHeroImageSlugs.has(slug)) {
    return `/images/products/v28_5/${slug}/zprintpro-books-${slug}-${locale}-hero.webp`;
  }
  return `/images/categories/${locale}/${slug}.webp`;
}

const featuredDescs: Record<string, Record<string, string>> = {
  'zh-hk': {
    'kraft-paper-bags': '環保耐用，10個起訂', 'white-card-bags': '高檔印刷，品牌首選', 'gift-bags': '精美包裝，送禮首選',
    'eco-paper-bags': '環保材質，綠色品牌', 'handle-bags': '手提設計，方便攜帶', 'large-bags': '大容量，多件裝載',
    'a4-flyers': '彩色印刷，即日可取', 'a5-flyers': '多種尺寸，宣傳必備', 'double-sided-flyers': '雙面印刷，信息加倍',
    'folded-leaflets': '摺頁設計，層次豐富', 'thick-paper-flyers': '厚紙質感，高端形象', 'same-day-flyers': '即日交貨，急件首選',
    'waterproof-stickers': '耐用防水，戶外適用', 'transparent-stickers': '清晰透明，質感出眾',
    'foil-stickers': '高檔質感，奢華體驗', 'removable-stickers': '可重複撕貼，靈活運用', 'die-cut-stickers': '任意形狀，創意無限',
    'fruit-food-label-stickers': '食品級材質，安全標籤',
    'cosmetic-boxes': '時尚外觀，品牌加分', 'food-boxes': '食品級材，安全衛生',
    'mailer-boxes': '快遞專用，運輸安全', 'folding-boxes': '摺疊設計，節省倉儲', 'rigid-boxes': '硬挺結構，高端禮盒',
    'magnetic-closure-gift-box': '磁吸開合，儀式感強', 'electronics-packaging-box': '防靜電設計，保護精密',
    'kraft-paper-packaging-box': '環保牛皮，自然質感', 'gang-run-card-boxes': '免刀模費，標準尺寸',
    'a2-posters': '大圖輸出，色彩鮮豔', 'a1-posters': '展覽專用，視覺震撼', 'outdoor-posters': '防水防曬，戶外耐用',
    'display-posters': '展示專用，吸引眼球', 'art-posters': '藝術級印刷，色彩細膩', 'adhesive-posters': '背膠設計，即貼即用',
    'exercise-books': '教育專用，品質保證', 'certificates': '正式場合，尊貴體驗', 'school-flyers': '學校宣傳，信息傳遞', 'textbooks': '教學必備，知識傳承',
    'catalog-printing': '頁數紙張 · 裝訂確認', 'saddle-stitch-booklets': '冊數尺寸 · 頁數確認', 'perfect-bound-books': '書脊頁數 · 用紙確認', 'hardcover-books': '封面材質 · 尺寸確認', 'spiral-notebooks': '內頁頁數 · 尺寸確認',
  },
  'en': {
    'kraft-paper-bags': 'Eco-friendly, min 100', 'white-card-bags': 'Premium, brand choice', 'gift-bags': 'Elegant, perfect gift',
    'eco-paper-bags': 'Eco material, green brand', 'handle-bags': 'Handle design, easy carry', 'large-bags': 'Large capacity, bulk items',
    'a4-flyers': 'Full color, same day', 'a5-flyers': 'Multi sizes, essential', 'double-sided-flyers': 'Double-sided, double info',
    'folded-leaflets': 'Folded design, rich layers', 'thick-paper-flyers': 'Thick paper, premium feel', 'same-day-flyers': 'Same-day delivery, urgent',
    'waterproof-stickers': 'Durable, outdoor use', 'transparent-stickers': 'Clear, premium feel',
    'foil-stickers': 'Luxury, elegant look', 'removable-stickers': 'Reusable, flexible', 'die-cut-stickers': 'Any shape, unlimited creativity',
    'fruit-food-label-stickers': 'Food-grade, safe labels',
    'cosmetic-boxes': 'Stylish, brand boost', 'food-boxes': 'Food-grade, hygienic',
    'mailer-boxes': 'Shipping safe', 'folding-boxes': 'Flat-fold, saves storage', 'rigid-boxes': 'Rigid structure, premium gift',
    'magnetic-closure-gift-box': 'Magnetic closure, ceremonial', 'electronics-packaging-box': 'Anti-static, precision protection',
    'kraft-paper-packaging-box': 'Eco kraft, natural texture', 'gang-run-card-boxes': 'No die-cut fee, standard sizes',
    'a2-posters': 'Large, vivid colors', 'a1-posters': 'Exhibition ready', 'outdoor-posters': 'Waterproof, outdoor durable',
    'display-posters': 'Display, eye-catching', 'art-posters': 'Art-grade, fine colors', 'adhesive-posters': 'Self-adhesive, stick & go',
    'exercise-books': 'Education quality', 'certificates': 'Formal, prestigious', 'school-flyers': 'School promo, info delivery', 'textbooks': 'Teaching essential',
    'catalog-printing': 'Pages, stock & binding options', 'saddle-stitch-booklets': 'Confirm pages and size', 'perfect-bound-books': 'Spine pages and paper', 'hardcover-books': 'Cover and size details', 'spiral-notebooks': 'Inner pages and size',
  },
  'ja': {
    'kraft-paper-bags': 'エコで耐久性あり', 'white-card-bags': '高級印刷，ブランド', 'gift-bags': 'ギフトに最適',
    'eco-paper-bags': 'エコ素材、グリーンブランド', 'handle-bags': '持ち手付き、持ち運び便利', 'large-bags': '大容量、まとめ買い向け',
    'a4-flyers': 'フルカラー当日', 'a5-flyers': '多サイズ必須', 'double-sided-flyers': '両面印刷、情報2倍',
    'folded-leaflets': '折りパンフ、層豊か', 'thick-paper-flyers': '厚紙質感、高級感', 'same-day-flyers': '即日納品、急ぎ対応',
    'waterproof-stickers': '防水耐久屋外', 'transparent-stickers': '透明高級感',
    'foil-stickers': '高級ラグジュアリー', 'removable-stickers': '繰り返し貼剥がし可', 'die-cut-stickers': '自由形状、創意無限',
    'fruit-food-label-stickers': '食品グレード、安全ラベル',
    'cosmetic-boxes': 'スタイリッシュ、ブランド力', 'food-boxes': '食品級、衛生的',
    'mailer-boxes': '配送安全専用', 'folding-boxes': '平置き折り、省スペース', 'rigid-boxes': '硬質構造、高級ギフト',
    'magnetic-closure-gift-box': 'マグネット蓋、儀式感', 'electronics-packaging-box': '帯電防止、精密保護',
    'kraft-paper-packaging-box': 'クラフト素材、自然風合', 'gang-run-card-boxes': '型代不要、標準サイズ',
    'a2-posters': '大判鮮やか色彩', 'a1-posters': '展示会専用', 'outdoor-posters': '防水耐候、屋外対応',
    'display-posters': '展示注目集める', 'art-posters': 'アート級、繊細色彩', 'adhesive-posters': '粘着付き、貼るだけ',
    'exercise-books': '教育品質保証', 'certificates': '格式高級体験', 'school-flyers': '学校宣伝、情報発信', 'textbooks': '教育必須',
    'catalog-printing': 'ページ・紙・製本確認', 'saddle-stitch-booklets': '部数・サイズ確認', 'perfect-bound-books': '背厚・ページ確認', 'hardcover-books': '表紙・サイズ確認', 'spiral-notebooks': '本文・サイズ確認',
  },
};

function CartBadge() {
  const { totalItems } = useCart();
  if (totalItems === 0) return null;
  return (
    <span className="absolute -top-2 -right-2 w-4 h-4 bg-[#F87314] text-white text-[10px] rounded-full flex items-center justify-center font-bold">
      {totalItems > 99 ? '99+' : totalItems}
    </span>
  );
}

export function Header({ locale }: HeaderProps) {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [activeDropdown, setActiveDropdown] = useState<string | null>(null);
  const pathname = usePathname() || '';
  const t = translations[locale];
  const localePrefix = `/${locale}`;

  const getSubItemName = (slug: string) => {
    return subItemNames[locale]?.[slug] || slug.split('-').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ');
  };

  const navLinkClass = (isActive: boolean) =>
    `flex-1 h-full w-full flex items-center justify-center text-[16px] font-medium transition-colors ${
      isActive ? 'bg-[#F87314] text-white' : 'text-white/90 hover:bg-white/10 hover:text-white'
    }`;

  const catNavLinkClass = (catSlug: string) =>
    `h-full w-full flex items-center justify-center gap-1 text-[16px] font-medium transition-colors ${
      pathname.includes(`/category/${catSlug}`) ? 'bg-[#F87314] text-white' : 'text-white/90 hover:bg-white/10 hover:text-white'
    }`;

  return (
    <header className="sticky top-0 z-50">
      <div className="max-w-[1320px] mx-auto bg-white shadow-sm">
        {/* Top Bar — 2026-06-07 重排: 删 24/7、WhatsApp 上移、电话/邮箱放大左移 */}
        <div className="bg-gray-50 border-b border-gray-100">
          <div className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 flex justify-between items-center text-sm sm:text-base py-2.5">
            {/* 左：电话 + 邮箱（放大 + 增强 hover）
                2026-07-27 移动端修复: 号码强制一行 (whitespace-nowrap), <360px 隐藏电话图标保号码 */}
            <div className="flex items-center text-gray-700 font-medium min-w-0">
              <a href={`tel:${t.phone.replace(/\D/g, '')}`} onClick={() => trackPhoneClick('header')} className="flex items-center gap-2 hover:text-[#2873F5] transition-colors pl-1 pr-4 border-r border-gray-300 whitespace-nowrap text-xs sm:text-sm lg:text-base">
                <Phone className="w-4 h-4 max-[359px]:hidden" />
                <span className="whitespace-nowrap">{t.phone}</span>
              </a>
              <a href={`mailto:${t.email}`} className="hidden sm:flex items-center gap-2 hover:text-[#2873F5] transition-colors px-4 border-r border-gray-300">
                <Mail className="w-4 h-4" />
                <span>{t.email}</span>
              </a>
            </div>
            {/* 右：WhatsApp (绿, 仅桌面端) + 语言切换
                2026-07-27: 顶部行 WhatsApp 按钮移动端移除 (页面下方已有 WhatsApp 浮动/联系入口, 重复),
                避免移动端把电话号码挤成竖排; 桌面端保持不变 */}
            <div className="flex items-center gap-2 sm:gap-4 shrink-0">
              {/* 2026-06-14 Phase B P0-6: JA locale 在 header 顶部加 LINE 入口
                  - 仅当 NEXT_PUBLIC_LINE_URL 配置后才显示 */}
              {locale === 'ja' && process.env.NEXT_PUBLIC_LINE_URL && (
                <a
                  href={process.env.NEXT_PUBLIC_LINE_URL}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center gap-2 text-[#06C755] hover:text-[#04A847] font-semibold transition-colors"
                  aria-label="LINE 公式アカウント"
                >
                  <svg className="w-4 h-4" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                    <path d="M12 2C6.477 2 2 5.926 2 10.748c0 4.341 3.577 7.945 8.32 8.6.323.07.764.214.876.493.1.252.066.65.032.906l-.143.86c-.044.252-.198.984.862.535 1.06-.448 5.717-3.366 7.798-5.764C20.78 14.43 22 12.694 22 10.748 22 5.926 17.523 2 12 2zm-3.6 9.6a.9.9 0 110-1.8.9.9 0 010 1.8zm5.4 0a.9.9 0 110-1.8.9.9 0 010 1.8z" />
                  </svg>
                  <span>LINE</span>
                </a>
              )}
              <a {...getWhatsAppLinkProps(locale, { source: 'header-top' })} className="hidden lg:flex items-center gap-2 text-green-600 hover:text-green-700 font-semibold transition-colors">
                <svg className="w-4 h-4" viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>
                WhatsApp
              </a>
              <div className="flex items-center gap-1 pl-2 sm:pl-3 border-l border-gray-300 shrink-0 whitespace-nowrap">
                <Link href="/zh-hk/" className={`px-2.5 py-0.5 rounded text-xs font-medium transition-colors ${locale === 'zh-hk' ? 'bg-[#2873F5] text-white' : 'text-gray-500 hover:text-[#2873F5]'}`}>繁</Link>
                <Link href="/en/" className={`px-2.5 py-0.5 rounded text-xs font-medium transition-colors ${locale === 'en' ? 'bg-[#2873F5] text-white' : 'text-gray-500 hover:text-[#2873F5]'}`}>EN</Link>
                <Link href="/ja/" className={`px-2.5 py-0.5 rounded text-xs font-medium transition-colors ${locale === 'ja' ? 'bg-[#2873F5] text-white' : 'text-gray-500 hover:text-[#2873F5]'}`}>日</Link>
              </div>
            </div>
          </div>
        </div>

        {/* Main Header */}
        <div className="bg-white">
          <div className="px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between items-center h-[58px] lg:h-[68px] gap-4">
              {/* 2026-07-18 移动端 P0 修复: logo.svg 宽高比 ~8:1, h-[52px] 下宽 416px,
                  390px 视口下把购物车+汉堡按钮挤出屏幕 (x=516), 用户看不到导航入口。
                  移动端限高 34px (宽约 272px), 腾出右侧按钮空间; 桌面保持原样 */}
              <Link href={`${localePrefix}/`} className="flex-shrink-0 ml-2 lg:ml-[30px]">
                {/* 2026-07-22 定稿 (user 拍板): web 横版按 locale 切 — zh-hk 智印港 / en+ja ZprintPro */}
                <Image
                  src={getWebLogoUrl(locale)}
                  alt={getWebLogoAlt(locale)}
                  width={200}
                  height={200}
                  className="h-[34px] sm:h-[44px] lg:h-[52px] w-auto"
                  priority
                />
              </Link>
              <div className="hidden md:flex flex-1 max-w-xl mx-4">
                <SearchDropdown
                  locale={locale}
                  placeholder={t.searchPlaceholder}
                  searchLabel={t.search}
                  viewAllLabel={t.search}
                  noResultsLabel={t.noResults}
                  variant="desktop"
                  className="w-full"
                />
              </div>
              <div className="flex items-center gap-3 lg:gap-5">
                <Link href={`${localePrefix}/cart/`} className="flex items-center gap-1.5 text-gray-600 hover:text-[#2873F5] transition-colors text-sm">
                  <div className="relative"><ShoppingCart className="w-5 h-5" /><CartBadge /></div>
                  <span className="hidden sm:inline">{t.cart}</span>
                </Link>
                <button className="lg:hidden p-2" onClick={() => setMobileMenuOpen(!mobileMenuOpen)}>{mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}</button>
              </div>
            </div>
          </div>
        </div>

        {/* Blue Navigation Bar */}
        <nav className="hidden lg:block bg-[#2873F5]">
          <div className="px-0">
            <div className="flex items-center h-[46px]">
<Link href={`${localePrefix}/`} className={navLinkClass(pathname === `${localePrefix}/`)}>{t.home}</Link>

              {/* 2026-08-26 K3 15:39 拍板: zh-hk 加 即日急件 nav 入口, 放传单印刷 (flyers) 前面
                  推翻 8/26 11:00 23b4feb "不动 nav" 红线 (K3 当前 turn 拍板 = 1 次回复 = §0.22 撞墙豁免) */}
              {locale === 'zh-hk' && (
                <Link
                  href={`${localePrefix}/services/rush-printing-delivery/`}
                  className={navLinkClass(pathname.includes('/services/rush-printing-delivery'))}
                >
                  即日急件
                </Link>
              )}

              {/* 2026-07-09 SEO 复盘: 移除顶部独立「即日服務」导航栏
                  GSC 数据证明分散权重的反模式 — 竞品 z-printpro.com 把「即日」全部落在类目页 (e.g. /products/poster-printing/24hour-poster-printing-* CTR 4-7%),
                  我们把 nav 权重集中到 14 类目页, 让 flyers 类目页接收「即日 + 数码印刷」权重
                  服务页 /services/rush-printing-delivery/ 保留 (不删 URL 避免 GSC rank 流失), 仅移除 nav 入口 */}

              {t.navOrder.map((catSlug) => (
                <div key={catSlug} className="relative h-full flex-1" onMouseEnter={() => setActiveDropdown(catSlug)} onMouseLeave={() => setActiveDropdown(null)}>
                  <Link href={`${localePrefix}/category/${catSlug}/`} className={catNavLinkClass(catSlug)}>
                    {t.categories[catSlug]}<ChevronDown className={`w-3.5 h-3.5 transition-transform ${activeDropdown === catSlug ? 'rotate-180' : ''}`} />
                  </Link>
                  {activeDropdown === catSlug && (
                    <div className="absolute top-full left-1/2 bg-white shadow-2xl rounded-b-lg overflow-hidden z-50 flex" style={{ transform: dropdownOffsets[catSlug], width: 950, minHeight: 320 }}>
                      {/* Left Column */}
                      <div className="w-[150px] p-4 flex flex-col">
                        <div className="pb-3 flex items-center gap-2">
                          <span className="w-1 h-4 bg-[#2873F5] rounded-full" />
                          <span className="text-[15px] font-bold text-gray-700">{locale === 'zh-hk' ? '產品分類' : locale === 'en' ? 'Categories' : 'カテゴリー'}</span>
                        </div>
                        <div className="border-b border-dotted border-gray-200" />
                        <div className="flex-1 flex flex-col justify-around py-2">
                          {categorySubItems[catSlug]?.map((subSlug) => (
                            <Link key={subSlug} href={`${localePrefix}/product/${subSlug}/`} className="block text-sm font-medium text-gray-600 hover:text-[#2873F5] transition-colors py-1.5">{getSubItemName(subSlug)}</Link>
                          ))}
                        </div>
                        <div className="border-t border-dotted border-gray-200" />
                        <div className="pt-3 h-[50px] flex items-center">
                          <Link href={`${localePrefix}/category/${catSlug}/`} className="block text-xs font-medium text-[#2873F5] hover:bg-gray-50 transition-colors">{locale === 'zh-hk' ? '查看全部 →' : locale === 'en' ? 'View All →' : 'すべて見る →'}</Link>
                        </div>
                      </div>
                      {/* Right Column */}
                      <div className="flex-1 bg-gray-50 p-4 border-l border-gray-100 flex flex-col">
                        <div className="pb-3 flex items-center gap-2">
                          <span className="w-1 h-4 bg-[#F87314] rounded-full" />
                          <span className="text-[15px] font-bold text-gray-700">{locale === 'zh-hk' ? '熱門產品' : locale === 'en' ? 'Hot Products' : '人気製品'}</span>
                        </div>
                        <div className="border-b border-transparent" />
                        <div className="flex-1 flex gap-4">
                          {categorySubItems[catSlug]?.slice(0, 3).map((subSlug, idx) => {
                            const tagText = idx < 2 ? (locale === 'zh-hk' ? '熱銷' : locale === 'en' ? 'Hot' : '人気') : (locale === 'zh-hk' ? '推薦' : locale === 'en' ? 'New' : '新着');
                            return (
                              <Link key={subSlug} href={`${localePrefix}/product/${subSlug}/`} className="block group flex-1 flex flex-col">
                                <div className="flex-1 relative overflow-hidden rounded-t-lg">
                                  <Image src={getFeaturedImage(subSlug, locale)} alt={getSubItemName(subSlug)} fill className="object-cover object-right group-hover:scale-105 transition-transform" unoptimized loading="lazy" decoding="async" />
                                  <span className="absolute top-2 left-2 bg-red-500 text-white text-xs font-bold px-2 py-0.5 rounded">{tagText}</span>
                                </div>
                                <div className="pt-2 h-[60px] flex flex-col justify-center">
                                  <p className="text-base font-medium text-gray-700 leading-tight text-center">{getSubItemName(subSlug)}</p>
                                  <p className="text-[13px] text-gray-400 leading-tight mt-1.5 text-center">{featuredDescs[locale]?.[subSlug] || ''}</p>
                                </div>
                              </Link>
                            );
                          })}
                        </div>
                      </div>
                    </div>
                  )}
                </div>
              ))}

              {/* 印刷知識 - 帶下拉菜單 */}
              <div className="relative h-full flex-1" onMouseEnter={() => setActiveDropdown('blog')} onMouseLeave={() => setActiveDropdown(null)}>
                <Link href={`${localePrefix}/blog/`} className={`h-full w-full flex items-center justify-center gap-1 text-[16px] font-medium transition-colors ${pathname.includes('/blog') ? 'bg-[#F87314] text-white' : 'text-white/90 hover:bg-white/10 hover:text-white'}`}>
                  {t.knowledge}<ChevronDown className={`w-3.5 h-3.5 transition-transform ${activeDropdown === 'blog' ? 'rotate-180' : ''}`} />
                </Link>
                {activeDropdown === 'blog' && (
                  <div className="absolute top-full left-1/2 bg-white shadow-2xl rounded-b-lg overflow-hidden z-50 flex" style={{ transform: dropdownOffsets['blog'], width: 950, minHeight: 320 }}>
                    <div className="w-[150px] p-4 flex flex-col">
                      <div className="pb-3 flex items-center gap-2">
                        <span className="w-1 h-4 bg-[#2873F5] rounded-full" />
                        <span className="text-[15px] font-bold text-gray-700">{locale === 'zh-hk' ? '內容分類' : locale === 'en' ? 'Topics' : 'トピック'}</span>
                      </div>
                      <div className="border-b border-dotted border-gray-200" />
                      <div className="flex-1 flex flex-col justify-around py-2">
                        {knowledgeSubItems[locale]?.map((item, idx) => (
                          <Link key={idx} href={`${localePrefix}/blog/`} className="block text-sm font-medium text-gray-600 hover:text-[#2873F5] transition-colors py-1.5">{item}</Link>
                        ))}
                      </div>
                      <div className="border-t border-dotted border-gray-200" />
                      <div className="pt-3 h-[50px] flex items-center">
                        <Link href={`${localePrefix}/blog/`} className="block text-xs font-medium text-[#2873F5] hover:bg-gray-50 transition-colors">{locale === 'zh-hk' ? '查看全部 →' : locale === 'en' ? 'View All →' : 'すべて見る →'}</Link>
                      </div>
                    </div>
                    <div className="flex-1 bg-gray-50 p-4 border-l border-gray-100 flex flex-col">
                      <div className="pb-3 flex items-center gap-2">
                        <span className="w-1 h-4 bg-[#F87314] rounded-full" />
                        <span className="text-[15px] font-bold text-gray-700">{locale === 'zh-hk' ? '推薦文章' : locale === 'en' ? 'Featured' : 'おすすめ'}</span>
                      </div>
                      <div className="border-b border-transparent" />
                      <div className="flex-1 flex gap-4">
                        {['company-intro', 'sticker-guide', 'sticker-design'].map((slug, idx) => (
                          <Link key={idx} href={`${localePrefix}/blog/`} className="block group flex-1 flex flex-col">
                            {/* 2026-09-12: 图片框尺寸对齐「热门产品」分类下拉 (同用 flex-1 自适应高度, 去掉固定 h-[120px]);
                                文字区 h-[60px] 与分类下拉一致, 保证两个下拉图片尺寸逐像素相同 */}
                            <div className="flex-1 relative overflow-hidden rounded-t-lg">
                              <Image src={getBlogImage(slug, locale) || `/images/blog/${locale}/${slug}.webp`} alt="" fill className="object-cover object-center group-hover:scale-105 transition-transform" unoptimized loading="lazy" decoding="async" />
                            </div>
                            <div className="pt-2 h-[60px] flex items-center justify-center">
                              <p className="text-base font-medium text-gray-700 leading-tight text-center">{knowledgeSubItems[locale]?.[idx] || ''}</p>
                            </div>
                          </Link>
                        ))}
                      </div>
                    </div>
                  </div>
                )}
              </div>

              <Link href={`${localePrefix}/contact/`} className={navLinkClass(pathname.includes('/contact'))}>{t.contact}</Link>

            </div>
          </div>
        </nav>
      </div>

      {/* 2026-07-20 移动端 priority+ 导航条: 横排 4 个核心类目(貼紙/傳單/紙袋/包裝盒),
          2026-08-12 §0.16 batch 1: paper-bags 调最后 + 传单/包裝盒 全繁體化 (zh-hk 不用"定制"+ 簡→繁"制→製")
          其余收进右侧 ☰ 全量菜单。仅移动端显示, 桌面蓝条导航保持不动 */}
      <nav className="lg:hidden bg-[#2873F5] overflow-x-auto" aria-label="Primary categories">
        <div className="flex items-center h-[42px] px-2 min-w-max">
          <Link
            href={`${localePrefix}/`}
            className={`px-3.5 h-full flex items-center text-[14px] font-medium whitespace-nowrap transition-colors ${
              pathname === `${localePrefix}/` ? 'bg-[#F87314] text-white' : 'text-white/90'
            }`}
          >
            {t.home}
          </Link>
          {(['stickers', 'flyers', 'packaging', 'paper-bags'] as const).map((catSlug) => (
            <Link
              key={catSlug}
              href={`${localePrefix}/category/${catSlug}/`}
              className={`px-3.5 h-full flex items-center text-[14px] font-medium whitespace-nowrap transition-colors ${
                pathname.includes(`/category/${catSlug}`) ? 'bg-[#F87314] text-white' : 'text-white/90'
              }`}
            >
              {t.categories[catSlug]}
            </Link>
          ))}
          {/* 2026-08-26 K3 拍板: 移动端 priority+ nav 也加 rush 入口, 跟桌面端同步 */}
          <Link
            href={`${localePrefix}/services/rush-printing-delivery/`}
            className={`px-3.5 h-full flex items-center text-[14px] font-medium whitespace-nowrap transition-colors ${
              pathname.includes('/services/rush-printing-delivery') ? 'bg-[#F87314] text-white' : 'text-white/90'
            }`}
          >
            {locale === 'zh-hk' ? '即日急件' : locale === 'ja' ? '当日急行' : 'Rush Delivery'}
          </Link>
        </div>
      </nav>

      {/* Mobile Menu — 平滑展开动画 (grid-rows 过渡) */}
      <div
        className={`lg:hidden bg-white border-t grid transition-all duration-300 ease-in-out ${
          mobileMenuOpen ? 'grid-rows-[1fr] opacity-100' : 'grid-rows-[0fr] opacity-0 border-t-0'
        }`}
      >
        <div className="overflow-hidden">
          <div className="px-4 py-4 space-y-3">
            <div className="md:hidden mb-4">
              <SearchDropdown
                locale={locale}
                placeholder={t.searchPlaceholder}
                searchLabel={t.search}
                viewAllLabel={t.search}
                noResultsLabel={t.noResults}
                variant="mobile"
                className="w-full"
              />
            </div>
            <Link href={`${localePrefix}/`} className="block font-medium text-[#333333] py-2" onClick={() => setMobileMenuOpen(false)}>{t.home}</Link>
            {t.navOrder.map((catSlug) => (
              <Link key={catSlug} href={`${localePrefix}/category/${catSlug}/`} className="block font-medium text-[#333333] py-2" onClick={() => setMobileMenuOpen(false)}>{t.categories[catSlug]}</Link>
            ))}
            <Link href={`${localePrefix}/blog/`} className="block font-medium text-[#333333] py-2" onClick={() => setMobileMenuOpen(false)}>{t.knowledge}</Link>
            <Link href={`${localePrefix}/quote/`} className="block font-bold text-white bg-[#F87314] rounded-lg py-2.5 px-4 text-center" onClick={() => setMobileMenuOpen(false)}>{t.getQuote}</Link>
            <Link href={`${localePrefix}/contact/`} className="block font-bold text-[#2873F5] bg-blue-50 rounded-lg py-2.5 px-4 text-center" onClick={() => setMobileMenuOpen(false)}>{t.contact}</Link>
            <div className="flex gap-2 pt-4 border-t">
              <Link href="/zh-hk/" className={`px-4 py-2 rounded text-sm ${locale === 'zh-hk' ? 'bg-[#2873F5] text-white' : 'border border-gray-200'}`}>繁</Link>
              <Link href="/en/" className={`px-4 py-2 rounded text-sm ${locale === 'en' ? 'bg-[#2873F5] text-white' : 'border border-gray-200'}`}>EN</Link>
              <Link href="/ja/" className={`px-4 py-2 rounded text-sm ${locale === 'ja' ? 'bg-[#2873F5] text-white' : 'border border-gray-200'}`}>日</Link>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}
