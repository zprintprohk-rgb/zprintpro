/**
 * HubPriceLadder — zh-hk 大词 hub 的「數量 × 總價 × 平均每件」價格階梯
 * 2026-12-22 P2-1 下一批: 海報印刷 / 宣傳單張印刷 hub 整页竞争力 (价格梯度)
 *
 * 数据源: src/lib/price-data.generated.ts (PRICE_TABLE_MAP, 由 price-tables JSON 生成)
 * - 只展示指定 SKU + 指定配置 (config 0) 的真实阶梯价, 不与跨规格价格混用 (CT-D1/D2)
 * - 单位: HKD; 平均每件 = 总价 / 数量 (显示两位小数)
 * - 仅 zh-hk 渲染 (P2-1 范围); 其他 locale 返回 null
 */
import { PRICE_TABLE_MAP } from '@/lib/price-data.generated';

interface LadderSku {
  sku: string;
}

const HUB_LADDERS: Record<string, LadderSku[]> = {
  posters: [{ sku: 'a2-posters' }, { sku: 'a1-posters' }],
  stickers: [{ sku: 'waterproof-stickers' }],
  flyers: [{ sku: 'a5-flyers' }],
};

const HUB_NOTES: Record<string, string> = {
  posters: '其他尺寸／材質（A1 噴繪、戶外防水 PVC、展架海報、藝術海報、背膠海報）按各 SKU 規格與數量即時報價。',
  stickers: '其他尺寸、材質（透明／可移／啞銀／燙金等）及異形切割按各 SKU 規格與數量即時報價；上表為指定配置（105×148 數碼標籤）之參考階梯價。',
  flyers: 'A4、其他紙材、摺頁及急件安排按各 SKU 規格與數量即時報價。',
};

const formatHkd = (n: number): string => {
  const fixed = Number.isInteger(n) ? n : Math.round(n * 100) / 100;
  return 'HK$' + fixed.toLocaleString('en-HK', { maximumFractionDigits: 2 });
};

export function HubPriceLadder({ categorySlug }: { categorySlug: string }) {
  const items = HUB_LADDERS[categorySlug];
  if (!items || items.length === 0) return null;

  const blocks = items
    .map(({ sku }) => {
      const data = PRICE_TABLE_MAP[sku];
      if (!data || !data.configs || data.configs.length === 0) return null;
      const cfg = data.configs[data.defaultConfigIndex] ?? data.configs[0];
      const tiers = [...(cfg.tiers ?? [])].filter((t) => t.qty > 0 && t.priceHKD > 0).sort((a, b) => a.qty - b.qty);
      if (tiers.length === 0) return null;
      return {
        sku,
        name: data.productName?.['zh-hk'] ?? sku,
        config: cfg.label?.['zh-hk'] ?? '',
        tiers,
      };
    })
    .filter(Boolean) as Array<{ sku: string; name: string; config: string; tiers: { qty: number; priceHKD: number }[] }>;

  if (blocks.length === 0) return null;

  return (
    <section className="mb-16" data-testid="hub-price-ladder">
      <div className="flex items-center gap-2.5 text-[14px] font-bold tracking-[0.14em] text-[#2873F5] uppercase mb-2.5">
        <span className="inline-block w-[22px] h-[3px] bg-[#F87314] rounded-[2px]" aria-hidden="true" />
        Price Ladder
      </div>
      <h2 className="text-[clamp(23px,2.6vw,30px)] font-extrabold tracking-[-0.01em] leading-[1.3]">
        價格階梯：數量 × 總價 × 平均每件
      </h2>
      <p className="mt-3 text-[15.5px] text-[#6B7280] leading-[1.8]">
        以下為指定規格（HKD 計價）的數量階梯價，數量愈大平均每件愈低；最終價格、交期及急件安排以即時報價確認為準。
      </p>

      <div className="mt-6 grid gap-5 md:grid-cols-2">
        {blocks.map((b) => (
          <div key={b.sku} className="bg-white border border-[#E5E7EB] rounded-[14px] overflow-hidden shadow-[0_1px_3px_rgba(16,24,40,0.07)]">
            <div className="px-[18px] py-4 bg-[#F2F6FF] border-b border-[#E5E7EB]">
              <a href={`/zh-hk/product/${b.sku}/`} className="font-extrabold text-[16.5px] text-[#1B3163] hover:text-[#F87314] transition-colors">
                {b.name} →
              </a>
              <p className="mt-1 text-[12.5px] text-[#6B7280] leading-[1.6]">{b.config}</p>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full border-separate border-spacing-0 text-[14.5px]">
                <thead>
                  <tr>
                    <th className="px-[16px] py-2.5 text-left font-bold text-[#374151] bg-[#F9FAFB] border-b border-[#F0F1F3]">數量</th>
                    <th className="px-[16px] py-2.5 text-left font-bold text-[#374151] bg-[#F9FAFB] border-b border-[#F0F1F3]">總價</th>
                    <th className="px-[16px] py-2.5 text-left font-bold text-[#374151] bg-[#F9FAFB] border-b border-[#F0F1F3]">平均每件</th>
                  </tr>
                </thead>
                <tbody>
                  {b.tiers.map((t) => (
                    <tr key={t.qty}>
                      <td className="px-[16px] py-2.5 border-b border-[#F0F1F3] font-semibold whitespace-nowrap">{t.qty.toLocaleString()} 張</td>
                      <td className="px-[16px] py-2.5 border-b border-[#F0F1F3] whitespace-nowrap">{formatHkd(t.priceHKD)}</td>
                      <td className="px-[16px] py-2.5 border-b border-[#F0F1F3] whitespace-nowrap text-[#F87314] font-bold">
                        {formatHkd(t.priceHKD / t.qty)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        ))}
      </div>

      <p className="mt-3 text-[12.5px] text-[#6B7280] leading-[1.7]">{HUB_NOTES[categorySlug]}</p>
    </section>
  );
}
