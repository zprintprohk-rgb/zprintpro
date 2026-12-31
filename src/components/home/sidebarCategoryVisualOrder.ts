/**
 * 首页左侧分类栏的「仅 CSS 视觉顺序」（2026-12-31 K3 拍板）。
 *
 * 重要边界：不修改 products.ts 的 categories 数组、不重排 DOM 链接节点。
 * HotProducts 仍按原数组顺序渲染，仅通过 flex item 的 order 改变视觉位置，
 * 因此分类 URL 集合、锚文本与 HTML 内链出现顺序保持不变。
 */
export const SIDEBAR_VISUAL_ORDER = [
  'stickers',
  'flyers',
  'packaging',
  'books',
  'posters',
  'educational',
  'paper-bags',
  'greeting-cards',
  'banners',
  'menus',
  'envelopes',
  'calendars',
  'red-packets',
  'japan-doujin',
  'wedding-invitations',
  'place-cards',
] as const;

export function getSidebarVisualRank(slug: string): number {
  const index = (SIDEBAR_VISUAL_ORDER as readonly string[]).indexOf(slug);
  return index >= 0 ? index : SIDEBAR_VISUAL_ORDER.length;
}
