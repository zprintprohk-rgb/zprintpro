/**
 * CategoryHubFirstAnswer — 四 SPLIT hub 首屏直答條 (2026-12-08 獨立單變量批)
 *
 * 背景: V9 模板第 1 區 quickAnswers 直答卡位於 hero 圖之下, 桌面首屏不可見
 * (SPLIT 審計: 海報印刷 510 imp / 月曆印刷 349 / 貼紙印刷 400 / 包裝盒印刷 165+35,
 *  承接 hub 首屏無直答)。本組件把同一數據源 (category-conversion-blocks quickAnswers,
 *  內容零改寫) 以緊湊條形式掛到 H1 文字塊之內、hero 圖之上, 僅四 hub × zh-hk。
 *
 * 紀律:
 *  - 只讀既有數據, 不改 title/H1/meta/價格/MOQ/交期/Blog/CTA;
 *  - 與今日四 PDP→hub 回鏈 (commit b2595edd) 為兩個獨立批次, 不互為因果;
 *  - data-hub-first-answer 屬性供生產探針斷言。
 */
import { getConversionBlocks } from '@/data/category-conversion-blocks';
import { parseInlineLinks } from '@/utils/parseInlineLinks';

/** 2026-12-08 SPLIT 審計四 hub (books 為 P2, 不在本批) */
const HUB_FIRST_ANSWER_SLUGS = ['posters', 'stickers', 'calendars', 'packaging'] as const;

const MAX_ANSWERS = 3;

export function CategoryHubFirstAnswer({ locale, slug }: { locale: string; slug: string }) {
  if (locale !== 'zh-hk') return null;
  if (!(HUB_FIRST_ANSWER_SLUGS as readonly string[]).includes(slug)) return null;

  const answers = (getConversionBlocks(slug, locale)?.quickAnswers ?? []).slice(0, MAX_ANSWERS);
  if (answers.length === 0) return null;

  return (
    <div
      data-hub-first-answer={slug}
      className="mt-4 grid gap-2.5 sm:grid-cols-3"
    >
      {answers.map((a) => (
        <div
          key={a.q}
          className="bg-white border border-[#E5E7EB] rounded-xl px-3.5 py-3 shadow-[0_1px_3px_rgba(16,24,40,0.07)]"
        >
          <p className="text-[13.5px] font-bold text-[#1F2937] leading-snug mb-1 flex gap-1.5 items-baseline">
            <span className="font-mono text-[11px] font-bold text-white bg-[#2873F5] rounded px-1 py-0.5 shrink-0 -translate-y-px">Q</span>
            {a.q}
          </p>
          <p className="text-[13px] text-[#6B7280] leading-[1.6]">{parseInlineLinks(a.a)}</p>
        </div>
      ))}
    </div>
  );
}
