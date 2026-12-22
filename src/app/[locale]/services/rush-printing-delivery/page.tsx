// 2026-08-26 K3 拍板 (gap-closure-card): 骨架重排 + 4 新组件 verbatim + metadata 3 locale + JSON-LD
// 数据来源: .cluster/rush-page-20260826/deliverable-A-rush-page.html (L204-440) + 8/26 11:38 K3 拍板
// 验收 8 条 grep 钉死 (per K3 卡 §3): 新 H1 / title 含 18:00 截單 聽日 12:00 前到 / 时间轴 3 时刻 / 场景卡 3 词 / data-event ≥8 / 禁词 0 / JSON-LD ≥3 / verify-deploy PASS

import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { Locale, generateServiceJsonLd } from '@/lib/seo';
import { JsonLd } from '@/components/JsonLd';
import RushHero from '@/components/services/RushHero';
import RushTimeline from '@/components/services/RushTimeline';
import RushScenarios from '@/components/services/RushScenarios';
import RushCapacity from '@/components/services/RushCapacity';
import RushPriceTable from '@/components/services/RushPriceTable';
import RushFaq from '@/components/services/RushFaq';
import RushCtaForm from '@/components/services/RushCtaForm';
import RushFloating from '@/components/services/RushFloating';

// 2026-10-15 A2 CPU 治理: 本页参数全部构建期确定, 未知参数一律静态 404 (dynamicParams=false),
// 消除 Node fallback 函数 (next-on-pages 要求动态路由全 edge, 带 fallback 即构建失败)
export const dynamicParams = false;

export function generateStaticParams() {
  return [
    { locale: 'zh-hk' },
    { locale: 'en' },
    { locale: 'ja' },
  ];
}

type Props = {
  params: { locale: Locale };
};

// 2026-08-26 K3 拍板 (gap-closure-card §2 Step 3): 3 locale 全换定稿
// zh-hk: 含 18:00 截單 + 順豐翌日中午 + WhatsApp 30 秒 (150-160 字符)
// en/ja: 不带 Shenzhen/Hong Kong 硬塞前缀 (per §13.10)
// 2026-09-19 全站起訂量修正: 三語 meta 同步 10 口徑 (傳單/貼紙 10 起; 紙袋 10 起另述);
//   並修一處既有矛盾 —— zh-hk desc 原寫「下午 3 時前落單即日交貨」, 與 title「18:00 截單・翌日 12:00」自相矛盾,
//   站上 timeline / FAQ / rush-data 一律 18:00 截單, 故統一為 18:00。
const metaMap: Record<string, { title: string; desc: string; keywords: string }> = {
  'zh-hk': {
    title: '即日印刷・即日急件｜18:00 截單・翌日 12:00 送到 | 智印港',
    desc: '即日印刷・即日急件服務：每日 18:00 前落單並確認稿件，通宵印刷、順豐翌日中午前送達。急件適用：傳單 100 張起（A4 上限 200／A5 上限 400）・小冊子 10–500 本・摺頁 50–500 份等（附加費）。宣傳單張／貼紙 10 張起印，1 小時內免費數碼打稿。30 秒 AI 報價，WhatsApp 即日回覆。',
    keywords: '即日印刷,即日急件,急件印刷,特急快印,同日印刷,18:00截單,順豐翌日中午,1 小時內免費數碼打稿,港九新界,免費順豐,宣傳單張,海報,貼紙,紙袋,畫冊,易拉寶,30 秒 AI 報價,WhatsApp 即日回覆,跨境電商,本地零售,品牌活動,演唱會,展覽籌備,深圳實體',
  },
  en: {
    title: 'Same-Day & Rush Printing | Order by 6pm, Next-Day 12pm | ZprintPro',
    desc: 'Same-day & rush printing with 6PM cut-off, delivered next-day 12pm. Rush eligible: flyers 100+ (A4 up to 200 / A5 up to 400), booklets 10–500, folded leaflets 50–500 (surcharge). WhatsApp 30-sec quote, 15-min email reply.',
    keywords: 'same-day printing,rush printing,overnight flyer printing,24 hour printing,next day leaflets,6pm cut-off,overnight print,next-day delivery,CMYK full color,flyers 10 moq,stickers 10 moq,posters,paper bags,booklets,roll-up banner,urgent print,in-house factory',
  },
  ja: {
    title: '即日印刷・特急印刷 激安・DHL全国・翌日届 10枚〜 | ZprintPro',
    desc: '即日印刷・特急印刷 18:00 締切、翌日 12 時前配送。特急対象：チラシ 100枚〜（A4 200枚／A5 400枚上限）・冊子 10–500 部・折りたたみリーフレット 50–500 部・紙袋10個から（翌日12時前、後加工の状況による）など（割増料金）。WhatsApp 30 秒見積もり、2 時間以内にメール返信。',
    keywords: '即日印刷,特急印刷,当日特急,チラシ印刷 即日,18:00締切,徹夜印刷,翌日12時,CMYK フルカラー,チラシ 10 枚,ステッカー 10 枚,ポスター,紙袋,冊子,ロールアップバナー,緊急印刷,自社工場',
  },
};

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { locale } = params;
  if (!['zh-hk', 'en', 'ja'].includes(locale)) notFound();
  const m = metaMap[locale];
  return {
    title: m.title,
    description: m.desc,
    // 2026-10-12 B1a: meta keywords 渲染全站移除
      alternates: {
        canonical: `https://zprintpro.com/${locale}/services/rush-printing-delivery/`,
        languages: {
          'zh-Hant-HK': 'https://zprintpro.com/zh-hk/services/rush-printing-delivery/',
          'en': 'https://zprintpro.com/en/services/rush-printing-delivery/',
          'ja': 'https://zprintpro.com/ja/services/rush-printing-delivery/',
          'x-default': 'https://zprintpro.com/zh-hk/services/rush-printing-delivery/',
        },
      },
  };
}

export default function RushDeliveryPage({ params }: Props) {
  const { locale } = params;
  if (!['zh-hk', 'en', 'ja'].includes(locale)) notFound();

  return (
    <main className="pb-8 md:pb-12">
      {/* JSON-LD 1/3: Service (per K3 卡 §2 Step 5 — Organization address 深圳不变) */}
      <JsonLd
        data={generateServiceJsonLd({
          serviceType: 'Same-Day Printing Service',
          serviceName: locale === 'en' ? 'Same-Day Printing & Global Delivery' : locale === 'ja' ? '特急印刷・全球配送サービス' : '即日印刷・即日急件服務',
          description: metaMap[locale].desc,
          url: `https://zprintpro.com/${locale}/services/rush-printing-delivery/`,
          areaServed: ['US', 'GB', 'AU', 'CA', 'JP', 'HK'],
          offers: [
            { name: 'Flyer Printing', price: '0.04', priceCurrency: 'USD' },
            { name: 'Sticker Printing', price: '0.06', priceCurrency: 'USD' },
            { name: 'Poster Printing', price: '1.95', priceCurrency: 'USD' },
            { name: 'Booklet Printing', price: '0.50', priceCurrency: 'USD' },
            { name: 'Roll-up Banner Printing', price: '12.00', priceCurrency: 'USD' },
          ],
        })}
      />

      {/* JSON-LD 2/3: FAQPage (per K3 卡 §2 Step 5 — mainEntity 换成 RushFaq 新 6 条 verbatim) */}
      <JsonLd
        data={{
          '@context': 'https://schema.org',
          '@type': 'FAQPage',
          mainEntity: locale === 'zh-hk' ? [
            { '@type': 'Question', name: '即日印刷最快幾耐到？', acceptedAnswer: { '@type': 'Answer', text: '兩檔急件，24 小時內送到：100 張或以上傳單 HKT 11:00 前確認稿件，可當天交付（即日取，A4 上限 200 張、A5 上限 400 張）；其他急件每日 18:00 前落單並確認稿件，通宵印刷，順豐翌日中午 12:00 前送到。急件適用：傳單 100 張起（A4 上限 200／A5 上限 400）、小冊子 10–500 本、摺頁 50–500 份、紙袋 10 個起（翌日中午檔，視乎後工序）等，附加費另計。' } },
            { '@type': 'Question', name: '即日同普通件價錢差幾多？', acceptedAnswer: { '@type': 'Answer', text: '即日急件優先排產會有附加費，實際差價視乎品類同數量，WhatsApp 30 秒攞精準報價最準。' } },
            { '@type': 'Question', name: '過咗 18:00 仲得唔得？', acceptedAnswer: { '@type': 'Answer', text: '過咗截單時間可以 WhatsApp 我哋盡力協調，視乎排產情況安排，唔一定保證翌日中午前到。' } },
            { '@type': 'Question', name: '點樣收貨？', acceptedAnswer: { '@type': 'Answer', text: '順豐送貨上門，全港配送，我哋冇門市自取，落單時確認收貨地址即可。' } },
            { '@type': 'Question', name: '要準備咩文件？', acceptedAnswer: { '@type': 'Answer', text: 'PDF 或 AI 檔，300dpi，預留 3mm 出血位。唔熟排版可以 WhatsApp 我哋，免費幫你檢查稿件。' } },
            { '@type': 'Question', name: '落單後可唔可以改稿？', acceptedAnswer: { '@type': 'Answer', text: '上機印刷前都可以免費改稿，開印後就冇得改，所以落單後請盡快確認最終版本。' } },
          ] : locale === 'en' ? [
            { '@type': 'Question', name: 'How fast is same-day delivery?', acceptedAnswer: { '@type': 'Answer', text: 'Two rush tiers, delivered within 24 hours. Tier 1: 100+ flyers with artwork confirmed before 11AM HKT — same-day delivery (A4 up to 200 / A5 up to 400). Tier 2: order before 6PM with artwork confirmed — overnight print, SF Express delivers before noon next day. Rush eligible: flyers 100+ (A4 up to 200 / A5 up to 400), booklets 10–500, folded leaflets 50–500 (surcharge applies).' } },
            { '@type': 'Question', name: 'How much more is rush vs standard?', acceptedAnswer: { '@type': 'Answer', text: 'Rush priority production has a surcharge. Delta depends on product and quantity. 30-second WhatsApp quote is the fastest way.' } },
            { '@type': 'Question', name: 'Can I order after 6PM?', acceptedAnswer: { '@type': 'Answer', text: 'After cut-off please WhatsApp us, we will try to coordinate. Next-day-noon delivery is not guaranteed.' } },
            { '@type': 'Question', name: 'How do I receive?', acceptedAnswer: { '@type': 'Answer', text: 'SF Express door-to-door or SF Express delivery. No storefront self-pickup, choose your delivery method at order time.' } },
            { '@type': 'Question', name: 'What files do I need?', acceptedAnswer: { '@type': 'Answer', text: 'PDF or AI, 300dpi, 3mm bleed. Not sure about layout? WhatsApp us for free file check.' } },
            { '@type': 'Question', name: 'Can I change artwork after ordering?', acceptedAnswer: { '@type': 'Answer', text: 'Free revisions before printing. Once on press, no changes. Please confirm final version promptly.' } },
          ] : [
            { '@type': 'Question', name: '当日印刷の最速納期は？', acceptedAnswer: { '@type': 'Answer', text: '特急は2段階、どちらも24時間以内にお届け。1段目：チラシ100枚以上・データを11時（HKT）までに確定で当日仕上げ（A4 上限 200 枚・A5 上限 400 枚）。2段目：毎日18時までのご注文で徹夜印刷、SF翌朝12時前配送。特急対象：チラシ 100枚〜（A4 200枚／A5 400枚上限）・冊子 10–500 部・折りたたみリーフレット 50–500 部など（割増料金）。' } },
            { '@type': 'Question', name: '通常印刷との価格差は？', acceptedAnswer: { '@type': 'Answer', text: '特急割増料金あり。差額は商品と数量により異なります。WhatsApp 30秒見積もりで確定。' } },
            { '@type': 'Question', name: '18時過ぎでも対応できますか？', acceptedAnswer: { '@type': 'Answer', text: '締切後は WhatsApp でご相談ください。状況により対応、翌日午前中配送は保証できません。' } },
            { '@type': 'Question', name: '配送方法は？', acceptedAnswer: { '@type': 'Answer', text: 'SF配送または提携先受取。店舗受取はございません、ご注文時にお選びください。' } },
            { '@type': 'Question', name: '必要なデータは？', acceptedAnswer: { '@type': 'Answer', text: 'PDF または AI、300dpi、塗り足し 3mm。データ確認は WhatsApp で無料対応。' } },
            { '@type': 'Question', name: '発注後のデータ変更は？', acceptedAnswer: { '@type': 'Answer', text: '印刷開始前なら無料修正可能。刷了後は変更不可。最終版を速やかにご確認ください。' } },
          ],
        }}
      />

      {/* JSON-LD 3/3: BreadcrumbList (深圳地址) */}
      <JsonLd
        data={{
          '@context': 'https://schema.org',
          '@type': 'BreadcrumbList',
          itemListElement: [
            { '@type': 'ListItem', position: 1, name: locale === 'zh-hk' ? '首頁' : locale === 'ja' ? 'ホーム' : 'Home', item: `https://zprintpro.com/${locale}/` },
            { '@type': 'ListItem', position: 2, name: locale === 'zh-hk' ? '服務' : locale === 'ja' ? 'サービス' : 'Services', item: `https://zprintpro.com/${locale}/services/` },
            { '@type': 'ListItem', position: 3, name: locale === 'zh-hk' ? '即日印刷' : locale === 'ja' ? '当日印刷' : 'Same-Day Printing', item: `https://zprintpro.com/${locale}/services/rush-printing-delivery/` },
          ],
        }}
      />

      {/* S1 Hero — verbatim 加工厂图全屏 (K3 11:02 授权 viewport 满宽) */}
      <RushHero locale={locale} />

      {/* G4 (v9.2.3): 服务页 AEO 答案块 — Hero 下 40-60 字直接答案句 (18:00 截單→翌日中午 12:00 前到, §0.23 唯一口径, 取自本页 FAQ verbatim) */}
      <div className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 -mt-2">
        <div className="rounded-2xl border border-blue-100 bg-[#F2F6FF] px-6 md:px-8 py-5 md:py-6 flex items-start gap-3">
          <svg className="w-5 h-5 text-[#2873F5] mt-0.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12.75L11.25 15 15 9.75M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
          <p className="text-[15px] md:text-base leading-relaxed text-[#1D3465]">
            {locale === 'zh-hk'
              ? '即日印刷：兩檔急件，24 小時內送到——100 張或以上傳單 HKT 11:00 前確認稿件，當天交付（即日取，A4 上限 200 張、A5 上限 400 張）；每日 18:00 前落單並確認稿件，通宵印刷，順豐翌日中午 12:00 前送到。傳單／貼紙 10 張起印。急件適用：傳單 100 張起（A4 上限 200／A5 上限 400）、小冊子 10–500 本、摺頁 50–500 份等，附加費另計；紙袋 10 個起可安排翌日中午檔（視乎後工序）；包裝盒等重後加工品類不適用當日交付。'
              : locale === 'ja'
                ? '即日印刷：特急は2段階・24時間以内にお届け。チラシ100枚以上・データ11時（HKT）確定で当日仕上げ（A4 上限 200 枚・A5 上限 400 枚）。毎日18時までのご注文で徹夜印刷、SF翌日12時前にお届け。チラシ・ステッカーは10枚〜。特急対象：チラシ 100枚〜（A4 200枚／A5 400枚上限）・冊子 10–500 部・折りたたみリーフレット 50–500 部など（割増料金）。紙袋は10個から翌日12時前の特急に対応できます（後加工の状況による）。化粧箱など後加工の比重が大きい商品は当日仕上げの対象外です。その他はお見積もりにてご確認ください。'
                : 'Same-day printing: two rush tiers, delivered within 24 hours — 100+ flyers with artwork confirmed before 11AM HKT are delivered same day (A4 up to 200 / A5 up to 400); order before 6PM with artwork confirmed for overnight printing and SF Express delivery before noon next day. Flyers & stickers from 10 pcs. Rush eligible: flyers 100+ (A4 up to 200 / A5 up to 400), booklets 10–500, folded leaflets 50–500 (surcharge). Paper bags can take the next-day-noon tier from 10 pcs (subject to post-press finishing); packaging boxes and other finishing-heavy items are not eligible for same-day pickup — confirm other items by quote.'}
          </p>
        </div>
      </div>


      {/* S2 Timeline — 4 时刻 verbatim */}
      <RushTimeline locale={locale} />

      {/* S3 Scenarios — 6 场景卡 verbatim */}
      <RushScenarios locale={locale} />

      {/* S4 Capacity — 已上 (dad3d69) */}
      <RushCapacity locale={locale} />

      {/* S5 Price — 已上 (dad3d69) */}
      <RushPriceTable locale={locale} />

      {/* P1-2 (2026-12-22): zh-hk 即日印刷服務說明 block — 補即日印刷/即日急件/通宵印刷字族深度 + 品類內鏈 */}
      {locale === 'zh-hk' && (
        <section className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 py-10 md:py-12" aria-label="即日印刷服務說明">
          <div className="max-w-[80ch]">
            <p className="text-[13px] font-bold tracking-[0.14em] text-[#2873F5] uppercase mb-2">Instant Printing Guide</p>
            <h2 className="text-[clamp(24px,3vw,36px)] font-extrabold text-[#111827] leading-[1.25] mb-5">即日印刷係點計？即日急件、通宵印刷同截單時間一次講清</h2>
            <p className="text-[16px] md:text-[17px] text-[#3A4250] leading-[1.9] mb-4">即日印刷（又稱即日急件、通宵印刷）係指當日截單、通宵排產、翌日中午前送到嘅急件服務。每日 <strong>18:00 截單</strong>：喺 18:00 前落單並確認稿件，廠房通宵印刷，順豐翌日中午 12:00 前送到。若係 100 張或以上傳單，而且喺 HKT 11:00 前確認稿件，可安排<strong>即日取</strong>（A4 上限 200 張、A5 上限 400 張）。</p>
            <h3 className="text-[20px] md:text-[22px] font-bold text-[#1D3465] mb-2.5">即日印刷可印邊啲產品？</h3>
            <p className="text-[16px] md:text-[17px] text-[#3A4250] leading-[1.9] mb-4">價目表列出嘅常用急件包括：<a href="/zh-hk/category/flyers/" className="text-[#2873F5] underline">傳單印刷</a>（10 張起）、<a href="/zh-hk/category/posters/" className="text-[#2873F5] underline">海報印刷</a>（10 張起）、<a href="/zh-hk/category/stickers/" className="text-[#2873F5] underline">貼紙印刷</a>（10 張起）、<a href="/zh-hk/category/paper-bags/" className="text-[#2873F5] underline">紙袋印刷</a>（10 個起，視乎後工）、<a href="/zh-hk/product/catalog-printing/" className="text-[#2873F5] underline">畫冊印刷</a>（10 本起）同 <a href="/zh-hk/product/roll-up-banners/" className="text-[#2873F5] underline">易拉寶 / 噴繪</a>（1 個起）。包裝盒、信封屬常規 2-5 天交期，唔適用隔夜達服務。</p>
            <h3 className="text-[20px] md:text-[22px] font-bold text-[#1D3465] mb-2.5">即日印刷價錢點計？</h3>
            <p className="text-[16px] md:text-[17px] text-[#3A4250] leading-[1.9]">即日急件會按品類、數量同後加工加收急件附加費，實際差價以 WhatsApp 30 秒報價為準。表列價錢係大量檔參考價；起印量愈低，單張成本愈高。想睇完整急件流程、截單時間同常見問題，可以參考 <a href="/zh-hk/blog/rush-printing-hk-guide/" className="text-[#2873F5] underline">即日急件印刷全攻略</a>。</p>
          </div>
        </section>
      )}

      {/* S6 FAQ — 新 6 条 verbatim (⛔ 禁「自取點」) */}
      <RushFaq locale={locale} />

      {/* S7 CTA + Form — 已上 (dad3d69) */}
      <RushCtaForm locale={locale} />

      {/* Last Updated + 内部链接 — 8/19 5 件套保留 (F0 红线) */}
      <section className="max-w-[1320px] mx-auto px-4 sm:px-6 lg:px-8 mt-12 pt-6 border-t border-gray-200 text-sm text-gray-500">
        <p className="mb-3"><strong>最後更新：</strong>2026 年 11 月 21 日 · 智印港（彩龍印刷旗下）</p>
        <p className="mb-2"><strong>相關服務：</strong></p>
        <ul className="space-y-1 list-disc list-inside">
          <li><a href="/zh-hk/category/posters/" className="text-[#2873F5] hover:underline">海報印刷</a> · A1/A2 即日速遞，順豐港九新界翌日中午到</li>
          <li><a href="/zh-hk/category/flyers/" className="text-[#2873F5] hover:underline">宣傳單張</a> · A4/A5 10 張起印，即日截單翌日達</li>
          <li><a href="/zh-hk/category/stickers/" className="text-[#2873F5] hover:underline">貼紙印刷</a> · 防水 Vinyl 10 張起，連工藝完成 24 小時</li>
          <li><a href="/zh-hk/category/paper-bags/" className="text-[#2873F5] hover:underline">紙袋印刷</a> · 10 個起，活動 / 展會批量趕工</li>
          <li><a href="/zh-hk/category/calendars/" className="text-[#2873F5] hover:underline">月曆印刷</a> · 2027 掛曆 9 月開學季企業定制起量</li>
        </ul>
      </section>

      {/* S8 Floating — fixed 模式, 不受 1320px 容器约束 */}
      <RushFloating locale={locale} />
    </main>
  );
}
