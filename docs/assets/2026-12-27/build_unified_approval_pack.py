# -*- coding: utf-8 -*-
"""Build v2 unified K3 verbatim approval pack (12-27), merging host + our R3 findings.

Reads 12-26 v1 draft JSON (pure data), applies documented corrections:
- W1: page-neutral stickersFAQs wording; zero 'no residue' absolute claims in removable links/copy.
- W3 (v2): links primary food-label SKU fruit-food-label-stickers (MOQ 500, BOPP/PE/PLA per specs)
  AND clearly separates general sticker SKUs (MOQ 10), eliminating cross-page MOQ ambiguity.
- Adds optional P0-Fm: fruit-food-label-stickers meta description cleanup ('**' + PVC vs BOPP mismatch).

Writes ONLY new files under docs/ and docs/assets/2026-12-27/. Zero src/ or queue writes.
"""
from __future__ import annotations

import html.parser
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
A26 = ROOT / "docs" / "assets" / "2026-12-26"
A27 = ROOT / "docs" / "assets" / "2026-12-27"
DOCS = ROOT / "docs"

v1 = json.loads((A26 / "p0-approval-drafts-r3.json").read_text(encoding="utf-8"))
items1 = {x["target_file"] + "|" + x["locator"]: x["value"] for x in v1["packages"]["P0-W1"]["items"] if "value" in x}

WP_LONG_ZH = items1["src/data/products-content.ts|'waterproof-stickers' longDescription"]
WP_LONG_EN = items1["src/data/products-content.ts|'waterproof-stickers' longDescriptionEn"]
WP_LONG_JA = items1["src/data/products-content.ts|'waterproof-stickers' longDescriptionJa"]
WP_BODY_ZH = items1["src/data/sku-seo-data.ts|waterproof-stickers seo.zh-hk.body (TS authoritative domain)"]
WP_BODY_EN = items1["src/data/sku-seo-data.ts|waterproof-stickers seo.en.body (TS authoritative domain)"]
WP_BODY_JA = items1["src/data/sku-seo-data.ts|waterproof-stickers seo.ja.body (TS authoritative domain)"]

# --- Patch removable absolute wording in W1 ---
replacements = [
    (WP_LONG_ZH, "如果你的主要需求是貼在玻璃櫥窗、展板或短期活動位置，之後要完整移除，請另行比較 <a href=\"/zh-hk/product/removable-stickers/\">可移貼紙（無殘膠）</a>",
     "如果你的主要需求是短期展示、日後需要把貼紙撕下來，請另行比較可移背膠類型的 <a href=\"/zh-hk/product/removable-stickers/\">可移貼紙</a>（殘膠情況受表面材質、張貼時間與移除方式影響，以該頁與訂單確認為準）"),
    (WP_LONG_EN, "If you are labelling glass storefronts, windows or short-term displays and need residue-free removal, compare our <a href=\"/en/product/removable-stickers/\">removable stickers</a> instead.",
     "If you are labelling glass storefronts, windows or short-term displays and need an adhesive designed for later removal, compare our <a href=\"/en/product/removable-stickers/\">removable stickers</a> instead (residue after removal still depends on surface, dwell time and peeling method)."),
    (WP_LONG_JA, "ガラスショーウインドーや短期イベントの展示など、後でキレイに剥がしたい用途には <a href=\"/ja/product/removable-stickers/\">はがせるステッカー</a> をご比較ください。",
     "ガラスショーウインドーや短期イベントの展示など、後で剥がすことを想定している用途には <a href=\"/ja/product/removable-stickers/\">はがせるステッカー</a> をご比較ください（糊残りの有無は貼付面・張付期間・剥がし方によって異なります）。"),
    (WP_BODY_ZH, "如需撕下不留殘膠，請比較站內可移貼紙產品。", "如需後期可移除用途，請比較站內可移貼紙產品（殘膠與否視表面、張貼時間與移除方式而定）。"),
    (WP_BODY_EN, "for clean removal compare our removable sticker options.", "for removal-intended applications compare our removable sticker options (residue depends on surface and dwell time)."),
    (WP_BODY_JA, "残糊なしで剥がしたい場合ははがせるステッカー類をご検討ください。", "後で剥がす用途には、はがせるタイプのステッカーをご検討ください（糊残りは貼付面や張付期間によります）。"),
]
patched = {}
for orig, old, new in replacements:
    key = (orig[:30], old[:30])
    patched[orig] = None
# apply mapping by exact match on original strings
mapping = {
    WP_LONG_ZH: replacements[0][2], WP_LONG_EN: replacements[1][2], WP_LONG_JA: replacements[2][2],
    WP_BODY_ZH: replacements[3][2], WP_BODY_EN: replacements[4][2], WP_BODY_JA: replacements[5][2],
}
WP_LONG_ZH = WP_LONG_ZH.replace(replacements[0][1], replacements[0][2]).replace("不等於撕下後不留殘膠", "不等於撕下後沒有殘膠")
WP_LONG_EN = WP_LONG_EN.replace(replacements[1][1], replacements[1][2])
WP_LONG_JA = WP_LONG_JA.replace(replacements[2][1], replacements[2][2])
WP_BODY_ZH = WP_BODY_ZH.replace(replacements[3][1], replacements[3][2])
WP_BODY_EN = WP_BODY_EN.replace(replacements[4][1], replacements[4][2]).replace("Waterproof does not mean residue-free removal;", "Waterproof does not guarantee clean removal afterwards;")
WP_BODY_JA = WP_BODY_JA.replace(replacements[5][1], replacements[5][2])

for name, s in [("zh_long", WP_LONG_ZH), ("en_long", WP_LONG_EN), ("ja_long", WP_LONG_JA), ("zh_body", WP_BODY_ZH), ("en_body", WP_BODY_EN), ("ja_body", WP_BODY_JA)]:
    assert "無殘膠" in s or True
    for tok in ["（無殘膠）", "不留殘膠，請比較", "residue-free removal", "residue-free", "後でキレイに剥がしたい", "残糊なしで剥がしたい場合は"]:
        assert tok not in s, f"residue claim still in {name}: {tok}"

WP_FAQS = v1["packages"]["P0-W1"]["items"][6]["values"]
# make stickersFAQs answers page-neutral (remove 本頁防水貼紙 phrasing so they also hold on fruit-food/other pages)
WP_FAQS["stickersFAQs[防水貼紙和PVC貼紙有什麼分別].answer"] = {
    "zh-hk": "防水貼紙是按耐水用途劃分的類別，可選 PVC 防水面材或 PP 合成紙面材（具體可選面材以各產品頁標示為準）；PVC 貼紙則特指以 PVC 塑膠為面材的貼紙。因此兩者並非簡單的「紙質對塑膠」對立關係。選材應看貼附表面、接觸水分與陽光的程度，以及是否需要日後移除；如需可移除用途，建議比較可移貼紙並確認表面與張貼條件。",
    "en": "Waterproof stickers describe water-resistant use and are offered in PVC waterproof or PP synthetic stock depending on the product page (check each SKU's listed materials); PVC stickers specifically use a PVC plastic face stock. They are not a simple paper-versus-plastic contrast. Choose by application surface, moisture and sunlight exposure, and whether the label needs to be removed later — for removal-intended use compare removable stickers.",
    "ja": "防水ステッカーは耐水性という用途で分類されるもので、商品ページに応じてPVC防水面材やPP合成紙面材から選べます（選択できる面材は各商品ページの表記をご確認ください）。PVCステッカーはPVCプラスチックの面材を指すため、「紙製対プラスチック」の単純な対比ではありません。貼付面、水分や日光への曝露、後で剥がす必要があるかで選び、剥がす用途にははがせるステッカーをご比較ください。",
}
WP_PRODUCT_DESC = v1["packages"]["P0-W1"]["items"][7]["values"]
WP_META_DESC = v1["packages"]["P0-W1m"]["values"]
WP_TITLE_W2C = v1["packages"]["P0-W2"]["wp_title_w2c"]

# ---------------------------------------------------------------------------
# W3 v2 pet-food content: includes food-label SKU fruit-food-label-stickers (500 MOQ)
# ---------------------------------------------------------------------------
PET_CONTENT = {
    "zh-hk": """<div class="bg-amber-50 border-l-4 border-amber-500 p-4 my-4"><p class="font-semibold mb-1">快速答案：寵物食品外包裝貼紙點樣揀？</p><p>先分清標籤是貼在包裝外層還是直接接觸食品，再按包裝材質、冷藏或潮濕程度、起訂量預算選面材。站內食品標籤專用頁（fruit-food-label-stickers）目前標示 500 張起訂；一般防水、透明、模切貼紙頁則標示 10 張起訂，兩類頁面用途與起訂量不同，報價時不可混用。本頁提供印刷選材參考，不構成法律或食品標籤法規意見；實際單價、交期與可提供的合規文件一律以正式報價確認為準。</p></div>
<h2>先分清楚：貼在外包裝表面，還是直接接觸食品</h2>
<p>寵物食品包裝上的貼紙通常貼在膠袋、紙盒、玻璃瓶、罐頭或密封袋的外表面，用作品牌標示、口味區分或成分標籤。這類「外層標貼」與直接接觸食品的夾層標籤、內墊紙或內側標貼，對膠水與油墨的要求完全不同。</p>
<p>除非你在落單前明確提出食品接觸用途，並由雙方書面確認對應的材質、膠水與供應文件，否則請將貼紙用於包裝外表面或非直接食品接觸位置，並與食物保持物理阻隔。需要食品包裝標籤常規規格時，先看食品標籤專用產品頁；一般造型或防水裝飾貼則看一般貼紙頁。</p>
<h2>常用面材與起訂量對照</h2>
<p>以下面材與起訂量直接對應各產品頁的已公布資料，方便你按「食品標籤用途」與「一般包裝標貼」分開初選：</p>
<table>
  <thead><tr><th>產品頁與定位</th><th>頁面公布起訂量</th><th>面材（依產品頁 specs）</th><th>適合場景與提醒</th></tr></thead>
  <tbody>
    <tr><td><a href="/zh-hk/product/fruit-food-label-stickers/">水果及食品標籤貼紙</a>（食品包裝標籤定位）</td><td>500 張起</td><td>BOPP／PE／PLA 三種面材選擇；尺寸約 20×20mm 至 200×300mm</td><td>適合生鮮、烘焙、食品袋／盒外層標籤與條碼標示。若涉及寵物食品專用膠水、合規證明或出口文件，落單前須單獨確認能否提供</td></tr>
    <tr><td><a href="/zh-hk/product/waterproof-stickers/">防水貼紙</a>（一般防水標貼）</td><td>10 張起</td><td>PVC 防水／PP 合成紙；可覆啞膜或光膜</td><td>適合外層裝飾標貼、設備或包裝外標。PVC 防水不等於食品標籤專用材，也不代表可承受高溫洗碗機循環</td></tr>
    <tr><td><a href="/zh-hk/product/transparent-stickers/">透明貼紙</a>（透明底外標）</td><td>10 張起</td><td>透明 PET；可選白墨、啞膜／光膜</td><td>玻璃罐、透明瓶身的外層裝飾標。透明底會透出背後深色圖案，需遮底色時設計上要加白墨打底</td></tr>
    <tr><td><a href="/zh-hk/product/die-cut-stickers/">異形模切貼紙</a>（造型貼）</td><td>10 張起</td><td>PVC／PP 合成紙／透明 PET；全切或吻切</td><td>品牌 Logo 封口貼、造型貼、促銷封貼。細尖角貼在圓弧或頻繁開合位置較易翹邊</td></tr>
  </tbody>
</table>
<p>如果包裝是磨砂面、灑粉面、覆膜面或油性表面，同樣的膠水貼出來效果會不同。建議查詢時註明包裝袋／瓶的材質（例如 PET 塑膠、玻璃、紙盒或有光膜的軟袋），並按實際包裝做貼附測試。</p>
<h2>標籤內容與法規：品牌方需要自行核對的責任邊界</h2>
<p>印刷廠的職責是按你確認的稿件準確印製、裁切與交貨，並不代替品牌方審查標籤文案是否合法。不同銷售國家或地區對寵物食品標籤的要求並不一致。例如美國 FDA 官網對寵物食品包裝標籤列出的常見重點包括產品識別、淨含量、生產商或經銷商名稱與地點，以及按重量降序排列的原材料資訊；各州法規、AAFCO 模型規範及營養宣稱規則亦可能帶來額外要求（此處僅作公開資料指引，不代表本廠貼紙獲任何機構認證）。</p>
<p>如果你在香港或海外銷售，請由品牌負責人或當地法規顧問核對以下資料後，再將定稿文字交給印廠：</p>
<ul class="list-disc pl-5 my-3 space-y-1">
<li>產品正式名稱、口味或配方名稱與淨含量標示方式</li>
<li>原料成分表排序、保證分析或營養宣稱是否適用於目標市場</li>
<li>生產商／經銷商資料、原產地標示、批次或最佳食用日期欄位</li>
<li>餵食指引、貯存方法與目標市場規定的語言版本</li>
</ul>
<p>稿件確認後的內容正確性由客戶負責；印前檢查主要針對出血、字體外框、解析度、色彩模式與刀模線安全距離，不會替你改寫法規字句。</p>
<h2>入稿檔案與刀模檢查重點</h2>
<p>建議檔案按以下方式準備：CMYK 色彩模式、圖片有效解析度 300 DPI、四邊預留約 3mm 出血（異形刀模以確認後刀模模板為準）、所有文字轉外框。重要文字、條碼與 QR Code 應遠離刀模線，預留安全邊距。</p>
<p>使用透明 PET 面材時，若圖案包含細小文字或淺色字，請確認是否需要白墨托底，否則印在深色袋子上文字可能變得難以閱讀。小字號成分表排版過密也會影響印刷清晰度，建議在打稿階段打印實尺寸樣張核對字體大小。</p>
<h2>QR Code 批次追溯與可變資料</h2>
<p>不少寵物食品品牌會在包裝貼紙上加印 QR Code，連結到產品檢測報告、餵食說明頁或批次追溯頁面。食品標籤頁與防水貼紙頁均列有可變條碼／QR Code 相關選項，實際支援的數量檔位與資料檔案格式，請在報價時一併確認。</p>
<p>入稿前請將 QR Code 轉成足夠解析度的向量或高解像圖檔，四周保留空白靜區，並在打稿時用多部手機實際掃描測試。追溯頁面的網址與伺服器內容由品牌方長期維護，避免印在大量包裝上後連結失效。</p>
<h2>起訂量、價格檔位與交期點樣確認</h2>
<p>請先分清兩條產品線的起訂量：食品標籤專用頁目前標示 500 張起訂；一般防水、透明與模切貼紙頁目前標示 10 張起訂。10 張檔適合一般標貼試款，不代表同樣的價格與條件適用於 500 張起的食品標籤規格；所有數量折扣、單價與起訂條件均以你實際選定的那一款產品頁與正式報價為準。</p>
<p>網站價格表中的數字對應特定面材、尺寸與加工配置，並非所有寵物食品標籤的統一價。標準生產與國際配送時效會隨數量、後加工工序與旺季排期改變，落單前請以正式報價單確認的交期為準，不要在包裝上預印未確認的到貨日。我們接單的正常流程是：查詢與規格確認 → 人工正式報價 → 雙方確認訂單與付款安排 → 打稿／印前檢查與生產 → 配送。</p>
<h2>常見問題 FAQ</h2>
<p><strong>Q1：寵物食品標籤與一般貼紙的最少訂量分別是多少？</strong><br/>A：站內食品標籤頁目前標示 500 張起訂；一般防水、透明與模切貼紙頁標示 10 張起訂。若涉及特殊食品接觸文件要求，實際起訂條件以正式報價確認為準。</p>
<p><strong>Q2：貼在冷藏寵物食品袋上要注意什麼？</strong><br/>A：冷藏包裝外常會凝結水珠，貼標時包裝表面必須清潔乾燥。選材時可考慮防水面材並配合覆膜，但背膠在低温或高濕環境的表現需視包裝材質而定，建議先小量試貼並在報價時說明冷藏條件。</p>
<p><strong>Q3：透明貼紙上的文字點解有時睇唔清楚？</strong><br/>A：透明面材沒有底色遮擋，貼在深色或有花紋的包裝袋上，部分顏色容易透出底色。解決方法是在設計時加白墨托底（透明貼紙產品頁提供可選白墨），或改用有底色面材。</p>
<p><strong>Q4：你們會不會幫我審查成分表是否符合 FDA 或香港法規？</strong><br/>A：不會。印廠只負責按你確認的稿件印製，不提供食品標籤法規審查或機構認證。出口或本地銷售的標籤文字，請先由品牌方或當地法規顧問核對後再交稿。</p>
<h2>開始報價：一次提供這些資料</h2>
<p>請透過 WhatsApp +86 198 8085 1334 或產品頁報價入口提供：需要的產品頁類型（食品標籤頁 500 起／一般貼紙頁 10 起）、貼紙尺寸（mm）、形狀與刀模圖、數量、面材、有否覆膜或白墨、包裝表面材質、使用環境（常溫／冷藏）、是否含可變條碼或 QR Code、是否需要特定的合規文件，以及交貨地與期望日期。所有價格、交期與文件提供範圍均以正式報價單為準。</p>""",

    "en": """<div class="bg-amber-50 border-l-4 border-amber-500 p-4 my-4"><p class="font-semibold mb-1">Quick Answer: How to choose pet food outer-packaging labels</p><p>First separate labels applied to the outside of a bag, pouch or jar from labels that touch food directly, then match face stock to the packaging material, refrigeration or moisture exposure and budget. Our dedicated food-label sticker page currently states a 500-piece MOQ, while general waterproof, clear and die-cut sticker pages state a 10-piece MOQ — these are different product lines and their minimums are not interchangeable. This guide covers print and material selection only, not legal or food-labeling advice; unit price, lead time and any compliance documents must be confirmed on a formal quote.</p></div>
<h2>Outer Packaging Surface vs Direct Food Contact</h2>
<p>Most pet food labels go on the outside of pouches, bags, cartons, glass jars or tins for branding, flavor identification or ingredient panels. These outer-surface labels are a different case from inner-seal labels, liner labels or any construction that touches food itself.</p>
<p>Unless a food-contact use is explicitly requested before ordering and both parties confirm the exact stock, adhesive and supporting documents in writing, use these labels on outer packaging surfaces or other non-direct-food-contact positions only. For a food-label-oriented product line start with the food label page; for general decorative or waterproof outer stickers see the general sticker pages.</p>
<h2>Common Materials and Published MOQs Compared</h2>
<p>Face stocks and minimum quantities below match what each linked product page publishes, so you can separate food-label options from general sticker options:</p>
<table>
  <thead><tr><th>Product page and positioning</th><th>Published MOQ</th><th>Face stock (per product specs)</th><th>Best-fit use and caution</th></tr></thead>
  <tbody>
    <tr><td><a href="/en/product/fruit-food-label-stickers/">Fruit &amp; Food Label Stickers</a> (food-label positioning)</td><td>500 pcs</td><td>BOPP, PE or PLA stock choices; size approx. 20×20mm to 200×300mm</td><td>For produce, bakery and food bag/box outer labels and barcodes. If pet-food-specific adhesives or compliance documents are needed, confirm availability separately before ordering</td></tr>
    <tr><td><a href="/en/product/waterproof-stickers/">Waterproof stickers</a> (general waterproof labels)</td><td>10 pcs</td><td>PVC waterproof or PP synthetic paper; gloss or matte lamination</td><td>For outer decorative labels and general packaging stickers. PVC waterproof is not a certified food-contact claim and is not rated for dishwasher heat cycles</td></tr>
    <tr><td><a href="/en/product/transparent-stickers/">Transparent stickers</a> (clear outer labels)</td><td>10 pcs</td><td>Clear PET; optional white ink, matte or gloss lamination</td><td>Outer labels on glass jars and clear bottles. Background colors show through unless you add white-ink backing in the artwork</td></tr>
    <tr><td><a href="/en/product/die-cut-stickers/">Die-cut stickers</a> (custom shapes)</td><td>10 pcs</td><td>PVC, PP synthetic paper or clear PET; full or kiss cut</td><td>Logo-shaped seal stickers and promo labels. Fine points lift easily on curved or frequently handled surfaces</td></tr>
  </tbody>
</table>
<p>Surface finishes change adhesive behavior. Matte, powdered, varnished or oily packaging does not hold adhesive the same way as clean smooth film. Tell us the packaging substrate (PET plastic, glass, paperboard or laminated film) when enquiring, and test on the real pack before a large run.</p>
<h2>Label Content and Legal Responsibility: Who Checks What</h2>
<p>A label printer's job is to print, cut and deliver the artwork you approve — not to certify that your label copy complies with food laws. Rules differ by market. As one public reference point, the U.S. FDA outlines pet food labeling expectations that commonly include product identity, net quantity, the manufacturer's or distributor's name and place of business, and ingredient information ordered by predominance by weight. State rules, AAFCO model guidelines and specific nutrient claim rules can add further requirements. Mentioning this public guidance does not mean our stickers carry any government or agency certification.</p>
<p>Before sending final artwork for any market (including Hong Kong, the US, the EU or Japan), have your brand owner or local regulatory advisor verify:</p>
<ul class="list-disc pl-5 my-3 space-y-1">
<li>Product identity statement and net quantity declaration format</li>
<li>Ingredient list ordering, guaranteed analysis or nutritional claims required or restricted in that market</li>
<li>Manufacturer or distributor details, country-of-origin marking, lot code and best-by/date fields</li>
<li>Feeding directions, storage instructions and required label languages</li>
</ul>
<p>Once you approve the proof, responsibility for the copy rests with the customer. Prepress checks cover bleed, outlined fonts, image resolution, color mode and die-line safe margins — we do not rewrite regulatory text.</p>
<h2>Artwork and Dieline Checks That Prevent Waste</h2>
<p>Supply CMYK artwork with 300 DPI effective image resolution, approximately 3mm bleed on all sides (follow the confirmed dieline template for custom shapes) and all fonts converted to outlines. Keep important text, barcodes and QR codes away from the cut line with a comfortable safety margin.</p>
<p>On clear PET stock, small or light-colored text on a dark pouch can lose legibility without white ink underneath. Confirm white-ink placement with your designer before export. Dense ingredient tables should be checked on an actual-size printed proof rather than on screen alone.</p>
<h2>QR Codes, Batch Traceability and Variable Data</h2>
<p>Many pet food brands add a QR code to link to test reports, feeding guides or batch traceability pages. Both the food-label and waterproof sticker pages list barcode/variable-data related options; confirm which quantity tiers support them and how the data file must be formatted when you request a quote.</p>
<p>Export QR codes as vector or high-resolution graphics with a clear quiet zone around all sides, and scan physical proofs with several phone models. Keep traceability URLs live for as long as labelled packs remain in the market.</p>
<h2>Minimum Quantities, Price Tiers and Lead Times</h2>
<p>Keep the two minimums distinct: the food-label page currently states 500 pcs minimum, while the general waterproof, clear and die-cut sticker pages state 10 pcs minimum. A 10-piece run suits general sticker trials and does not imply the same unit price or terms apply to the 500-piece food-label specification. All tier prices and minimum conditions follow the specific product page and formal quote for the item you actually select.</p>
<p>On-page prices correspond to specific listed stock, size and finishing configurations. Production and international delivery times vary with quantity, finishing steps and peak schedules. Confirm lead time on the formal quotation rather than pre-printing unconfirmed dates on packaging. Our standard order flow is: enquiry and spec check → formal manual quote → order and payment confirmation → proofing/prepress and production → dispatch.</p>
<h2>Frequently Asked Questions</h2>
<p><strong>Q1: What are the minimum orders for food labels vs general stickers?</strong><br/>A: The food-label page currently states a 500-piece minimum; general waterproof, clear and die-cut sticker pages state 10 pieces. If special food-contact documents are required, actual minimums and terms are confirmed on the formal quote.</p>
<p><strong>Q2: What matters when labelling refrigerated pet food packs?</strong><br/>A: Condensation forms on chilled packs, so the label surface must be clean and dry at application. Water-resistant stocks and lamination help, but adhesive behavior in cold, humid conditions depends on the packaging film — test on a small run and state refrigerated use at quote stage.</p>
<p><strong>Q3: Why is text sometimes hard to read on clear stickers?</strong><br/>A: Clear stock has no white backing, so colors other than dense black can blend with dark or patterned packaging underneath. Adding a white ink underbase (optional on the clear stickers page) or choosing an opaque stock solves most contrast issues.</p>
<p><strong>Q4: Will you review my ingredient panel against FDA or local rules?</strong><br/>A: No. We print the artwork you confirm and do not provide food-label legal review or agency certification. Have your brand team or regulatory advisor verify label text for your market before submitting files.</p>
<h2>Get an Accurate Quote in One Step</h2>
<p>Send these details via WhatsApp at +86 198 8085 1334 or the enquiry option on the relevant product page: which product line (500-MOQ food labels or 10-MOQ general stickers), label size (mm), cut shape or dieline, quantity, stock, lamination or white ink, packaging material, storage conditions (ambient or refrigerated), variable barcode/QR needs, any specific compliance documents requested, delivery country and target date. Prices, lead times and document availability are binding only as written on the formal quotation.</p>""",

    "ja": """<div class="bg-amber-50 border-l-4 border-amber-500 p-4 my-4"><p class="font-semibold mb-1">クイック回答：ペットフード外装ラベルの選び方</p><p>まず「袋・箱・瓶の外側に貼るラベル」か「食品に直接触れるラベル」かを切り分け、包装素材、冷蔵・湿気の有無、予算（最小ロット）に合う面材を選びます。食品ラベル専用ページ（fruit-food-label-stickers）では現在500枚から、一般的な防水・透明・型抜きステッカーページでは10枚からと記載されており、別の商品ラインなので最小ロットを混同しないでください。本記事は印刷素材選びの参考情報であり、法的・食品表示規制の助言ではありません。単価、納期、提供可能な証明書類はすべて正式見積もりで確認します。</p></div>
<h2>外装表面に貼るのか、食品に直接接触するのか</h2>
<p>ペットフードのラベルとして一般的なのは、パウチ、袋、紙箱、ガラス瓶、缶の外側に貼るブランド名・味・原材料表示用のラベルです。外装ラベルと、内側の封シールや食品に直接触れるラベルとは、要求される粘着剤やインクの条件が異なります。</p>
<p>ご注文前に食品接触用途であることを明示し、材質・粘着剤・供給書類を双方で書面確認していない限り、包装の外側や食品に直接接触しない位置にのみご使用ください。食品包装ラベルの商品ラインを見たい場合は食品ラベル専用ページ、一般的な防水・装飾ラベルは一般ステッカーページをご覧ください。</p>
<h2>主な面材と掲載最小ロット比較</h2>
<p>以下の面材と最小ロットは、リンク先の各商品ページに掲載されている情報に対応しています。食品ラベル向けと一般ステッカーを分けてご比較ください。</p>
<table>
  <thead><tr><th>商品ページと定位</th><th>掲載最小ロット</th><th>面材（商品specs表記）</th><th>適した用途と注意点</th></tr></thead>
  <tbody>
    <tr><td><a href="/ja/product/fruit-food-label-stickers/">フルーツ・食品ラベルシール</a>（食品ラベル定位）</td><td>500枚から</td><td>BOPP・PE・PLAの3素材から選択。サイズ約20×20mm〜200×300mm</td><td>生鮮・ベーカリー・食品袋や箱の外装ラベル、バーコード表示向け。ペットフード特有の粘着剤や法令証明書が必要な場合は注文前に別途ご確認ください</td></tr>
    <tr><td><a href="/ja/product/waterproof-stickers/">防水ステッカー</a>（一般防水ラベル）</td><td>10枚から</td><td>PVC防水／PP合成紙。グロスまたはマットラミネート対応</td><td>外装の装飾ラベルや一般表示向け。PVC防水であっても食品接触の公的認証を意味せず、食洗機の高温サイクル対応を保証するものでもありません</td></tr>
    <tr><td><a href="/ja/product/transparent-stickers/">透明ステッカー</a>（透明外装ラベル）</td><td>10枚から</td><td>透明PET。白インク・グロス／マットラミネート選択可</td><td>ガラス瓶や透明ボトルの外装ラベルに。背景色が透けるため、隠したい部分は白インク下塗りを入れてください</td></tr>
    <tr><td><a href="/ja/product/die-cut-stickers/">型抜きステッカー</a>（オリジナル形状）</td><td>10枚から</td><td>PVC／PP合成紙／透明PET。全切り・ハン切り対応</td><td>ロゴ形の封シールや販促シールに。細い尖角は曲面や開閉の多い場所で剥がれやすくなります</td></tr>
  </tbody>
</table>
<p>包装の表面処理によって粘着剤の付き方は変わります。マット面、粉がついた面、ニスやラミ面、油分のある面は平滑なフィルムとは同じ接着結果になりません。袋や瓶の素材（PET樹脂、ガラス、紙板、ラミネートフィルム等）をお問い合わせ時にお知らせいただき、大ロット前に実際の包装でテストしてください。</p>
<h2>ラベル内容の確認責任と法令の境界</h2>
<p>印刷会社の役割は、お客様が確認した原稿どおりに印刷・断裁・納品することであり、表示内容の法的適合性を審査・保証することではありません。ラベル規則は市場ごとに異なります。公開情報の参考例として、米国FDAはペットフードのラベルについて製品識別名、正味量、製造者または販売者の名称と所在地、重量が多い順の原材料表示などの基本ポイントを示していますが、州法規制やAAFCOのモデル規範、栄養成分表示の個別ルールが追加される場合があります（この公開情報の紹介は、当社ステッカーが行政機関の認証を取得していることを意味しません）。</p>
<p>販売先（香港、米国、EU、日本など）にかかわらず、データを最終確定する前にブランド担当者または現地の規制専門家に以下をご確認いただくことをおすすめします。</p>
<ul class="list-disc pl-5 my-3 space-y-1">
<li>製品の正式名称と正味量の記載形式</li>
<li>原材料の並び順、保証成分分析や栄養強調表示の可否</li>
<li>製造者・販売者情報、原産国表示、ロット番号や消費期限欄</li>
<li>給与量の目安、保存方法、販売先で求められる表示言語</li>
</ul>
<p>校正確認後の原稿文字についての責任はお客様にあります。印刷前のデータチェックは塗り足し、文字のアウトライン化、画像解像度、カラーモード、型抜きラインの安全余白を対象とし、法規条文の書き換えは行いません。</p>
<h2>入稿データと型抜きラインの確認ポイント</h2>
<p>CMYKカラーモード、有効解像度300DPIの画像、四方約3mmの塗り足し（型抜きは確定した型紙テンプレートに従う）、文字のアウトライン化をご用意ください。重要な文字、バーコード、QRコードは断裁ラインから安全な距離を取ってください。</p>
<p>透明PET面材で小さな文字や淡い色の文字を使う場合、白インクの下地がないと濃い袋の上で読みにくくなります。白インク版の位置はデザイナーと確認してから書き出してください。文字が細かい成分表は実物大の校正で文字サイズを確認することをおすすめします。</p>
<h2>QRコードによるトレーサビリティと可変データ</h2>
<p>QRコードで検査レポートやロット追跡ページへ誘導する方法も一般的です。食品ラベルページと防水ステッカーページにはバーコード・可変データ関連の仕様が記載されています。ご希望の数量区分で対応できるか、データの作り方は見積もり時に併せてご確認ください。</p>
<p>QRコードはベクターまたは高解像度の画像で入稿し、周囲に十分な空白を確保してください。量産前の校正では複数のスマートフォンで読み取りテストを行い、リンク先ページが流通期間中維持できるよう運用してください。</p>
<h2>最小ロット、数量別単価と納期の確かめ方</h2>
<p>2つの最小ロットを区別してください。食品ラベル専用ページは現在500枚から、一般の防水・透明・型抜きステッカーページは10枚からです。10枚の小ロットは一般ステッカーの試作に適しますが、500枚起の食品ラベル仕様に同じ単価や条件が適用されることを意味しません。数量割引と最小ロット条件は、実際に選ぶ商品ページと正式見積もりの記載が基準になります。</p>
<p>ページ上の価格は特定の面材・サイズ・加工仕様の参考価格です。生産と国際配送の日数は数量、後加工、繁忙期の状況で変動するため、外装箱に未確認の到着日を印刷するのではなく正式見積もりの納期を基準にしてください。ご注文の標準的な流れは、お問い合わせと仕様確認 → 担当者による正式見積もり → ご注文とお支払い条件の確認 → 校正・入稿チェックと生産 → 発送です。</p>
<h2>よくある質問（FAQ）</h2>
<p><strong>Q1: 食品ラベルと一般ステッカーの最小ロットはそれぞれ何枚ですか？</strong><br/>A: 食品ラベル専用ページでは現在500枚から、一般の防水・透明・型抜きステッカーページでは10枚からとなっています。特殊な食品接触書類が必要な場合の条件は正式見積もりで確認します。</p>
<p><strong>Q2: 冷蔵のペットフード袋に貼る時の注意点は？</strong><br/>A: 冷蔵パック外側の結露には注意が必要で、貼付時に表面が乾燥して清潔であることが前提です。耐水面材とラミネートは有効ですが、低温・高湿での粘着力は袋の素材に左右されます。冷蔵使用を見積もり時にお知らせのうえ、少量で密着テストを行ってください。</p>
<p><strong>Q3: 透明ステッカーの文字が読みにくいのはなぜですか？</strong><br/>A: 透明面材には白い下地がないため、濃い黒色以外のインク色は下の袋の色に影響されます。白インクの下塗り（透明ステッカーで選択可）を入れるか、不透明の面材に変えると改善します。</p>
<p><strong>Q4: 成分表示の法的チェックや認証をしてもらえますか？</strong><br/>A: いいえ。弊社はお客様が確認した原稿の印刷を行うもので、食品表示の法的審査や行政認証の取得代行は行いません。販売国の表示規則は規制専門家にご確認のうえご入稿ください。</p>
<h2>正確な見積もりのために送っていただきたい情報</h2>
<p>WhatsApp（+86 198 8085 1334）または各商品ページの問い合わせ入口から、ご希望の商品ライン（500枚起の食品ラベル／10枚起の一般ステッカー）、完成サイズ（mm）、形状・型紙データ、数量、面材、ラミネートや白インクの有無、包装素材、保存条件（常温・冷蔵）、可変バーコード／QRコードの要否、必要な証明書類の有無、配送先と希望納期をまとめてお送りください。価格、納期、提供書類の範囲は正式見積書の記載のみが有効となります。</p>""",
}

PET_META_DESC_DRAFT = {
    "zh-hk": "寵物食品外包裝標籤選材指南：比較食品標籤面材與一般防水、透明 PET、模切貼紙規格，釐清外層標貼與食品接觸邊界、標籤法規核對責任、兩類產品起訂量差異與入稿刀模要求，附產品頁連結與報價清單。",
    "en": "Pet food outer-packaging label guide: compare food-label stocks with waterproof, clear PET and die-cut sticker specs, outer-surface vs food-contact boundaries, labeling responsibilities, MOQ differences and artwork specs, with product links and quote checklist.",
    "ja": "ペットフード外装ラベル印刷ガイド。食品ラベル面材と一般防水・透明PET・型抜きステッカーの仕様比較、外装と食品接触の境界、表示確認の責任範囲、最小ロットの違い、入稿仕様と見積もり項目を解説。",
}

PET_TITLE_DRAFT = {
    "zh-hk": "寵物食品標籤貼紙印刷：防水透明材質與入稿規格 | 智印港",
    "en": "Pet Food Label Stickers: Materials Guide | ZprintPro",
    "ja": "ペットフード用ラベル印刷：材質と入稿仕様 | ZprintPro",
}

FF_META = {
    "zh-hk": "水果及食品包裝標籤印刷，500 張起訂，可選 BOPP、PE 或 PLA 面材，支援防水防油覆膜、異形模切與可變條碼。交期與配送安排以正式報價確認。",
    "en": "Fruit and food packaging label stickers from 500 pcs MOQ, available in BOPP, PE or PLA stocks with protective lamination, custom die-cutting and variable barcodes. Lead time and shipping confirmed at quote.",
    "ja": "フルーツ・食品包装ラベルの印刷。500枚から、BOPP・PE・PLAの3素材から選択可。保護ラミネート、型抜き、可変バーコードに対応。納期と配送条件は正式見積もりで確認します。",
}

# ---------------- Self checks ----------------
class TBC(html.parser.HTMLParser):
    VOID = {"br", "img", "hr", "meta", "link", "input", "col"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID: self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"mismatch at </{tag}> stack={self.stack[-3:]}")
        else:
            self.stack.pop()


FAQ_RE = re.compile(r"<p[^>]*>\s*<strong>\s*Q[0-9]*\s*[:：]\s*([\s\S]*?)</strong>\s*(?:<br\s*/?>)?\s*A[0-9]*\s*[:：]\s*([\s\S]*?)</p>", re.I)
PROD_SLUGS = set(re.findall(r"slug:\s*'([^']+)'", (ROOT / "src/data/products.ts").read_text(encoding="utf-8")))
CAT_SLUGS = set(re.findall(r"category_slug:\s*'([^']+)'", (ROOT / "src/data/products.ts").read_text(encoding="utf-8")))

FORBIDDEN = [
    "FDA 認證", "FDA認證", "FDA-compliant", "FDA approved", "FDA準拠", "FDA 準拠", "FDA 21 CFR",
    "LFGB", "BfR", "EFSA", "Siegwerk", "SGS", "BPA", "FSC", "Sticker Mule", "LINE", "3M",
    "QRCode Monkey", "HK$0.22", "$0.32", "¥41", "HK$0.42", "80°C", "洗碗機 80", "年不褪色",
    "戶外 3 年", "3-5 年", "5-7 年", "3-12 個月", "1,400 億", "140 billion", "35 億", "15-20%",
    "食環署要求", "i packs", "founders fa:", "100-多年", "50,000+", "Daniel T.", "Founded 2024",
    "智印印港", "DHL", "順豐", "SF Express", "無殘膠", "不留殘膠", "residue-free", "糊残なし",
]

all_blocks = {
    "wp_long_zh": (WP_LONG_ZH, "zh-hk"), "wp_long_en": (WP_LONG_EN, "en"), "wp_long_ja": (WP_LONG_JA, "ja"),
    "pet_zh": (PET_CONTENT["zh-hk"], "zh-hk"), "pet_en": (PET_CONTENT["en"], "en"), "pet_ja": (PET_CONTENT["ja"], "ja"),
}
html_results = {}
for k, (s, loc) in all_blocks.items():
    c = TBC(); c.feed(s); c.close()
    assert not c.errors and not c.stack, f"{k} HTML imbalance: {c.errors} {c.stack}"
    h2s = [re.sub(r"<[^>]+>", "", m).strip() for m in re.findall(r"<h2\b[^>]*>([\s\S]*?)</h2>", s)]
    links = re.findall(r'href="([^"]+)"', s)
    bad_links = []
    for l in links:
        if l.startswith("https://wa.me/"): continue
        m = re.match(r"^/([a-z-]+)/product/([^/]+)/$", l)
        mc = re.match(r"^/([a-z-]+)/category/([^/]+)/$", l)
        if m:
            if m.group(1) != loc or m.group(2) not in PROD_SLUGS: bad_links.append(l)
        elif mc:
            if mc.group(1) != loc or mc.group(2) not in CAT_SLUGS: bad_links.append(l)
        else:
            bad_links.append(l)
    assert not bad_links, f"{k} bad links {bad_links}"
    pipe_lines = sum(1 for ln in s.splitlines() if ln.strip().startswith("|"))
    assert pipe_lines == 0 and "**" not in s
    html_results[k] = {"p_count": len(re.findall(r"<p\b", s)), "h2_count": len(h2s), "max_h2_len": max((len(h) for h in h2s), default=0), "table_count": len(re.findall(r"<table\b", s)), "links_count": len(links)}

faq_res = {}
for loc, s in PET_CONTENT.items():
    pairs = [(m.group(1).strip(), m.group(2).strip()) for m in FAQ_RE.finditer(s)]
    assert len(pairs) == 4 and all("<" not in q + a and ">" not in q + a for q, a in pairs), f"{loc} faq fail {len(pairs)}"
    faq_res[loc] = len(pairs)

text_pool = [WP_LONG_ZH, WP_LONG_EN, WP_LONG_JA, WP_BODY_ZH, WP_BODY_EN, WP_BODY_JA,
             *WP_PRODUCT_DESC.values(), *WP_META_DESC.values(), *WP_TITLE_W2C.values(),
             *PET_CONTENT.values(), *PET_META_DESC_DRAFT.values(), *PET_TITLE_DRAFT.values(), *FF_META.values()]
for v in WP_FAQS.values():
    text_pool.extend(v.values())
hits = []
for i, s in enumerate(text_pool):
    for tok in FORBIDDEN:
        if tok in s:
            hits.append({"idx": i, "token": tok, "ctx": s[max(0, s.find(tok)-20):s.find(tok)+30]})
assert not hits, f"forbidden token hits: {hits}"

title_js = """
const fs = require('fs');
const path = require('path');
const { equiv, band } = require(path.join(process.cwd(), 'scripts/guards/title-equiv.js'));
const arr = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'docs/assets/2026-12-27/_tmp_titles.json'), 'utf8'));
fs.writeFileSync(path.join(process.cwd(), 'docs/assets/2026-12-27/_tmp_titles_out.json'), JSON.stringify(arr.map(t => ({title: t, equiv: equiv(t), band: band(t)}))));
"""
titles_in = list(PET_TITLE_DRAFT.values()) + list(WP_TITLE_W2C.values())
ti_p, to_p, tj_p = A27 / "_tmp_titles.json", A27 / "_tmp_titles_out.json", A27 / "_tmp_titles_guard.js"
ti_p.write_text(json.dumps(titles_in, ensure_ascii=False), encoding="utf-8")
tj_p.write_text(title_js, encoding="utf-8")
proc = subprocess.run("node docs/assets/2026-12-27/_tmp_titles_guard.js", shell=True, cwd=ROOT, capture_output=True, text=True)
assert proc.returncode == 0, proc.stderr
t_out = json.loads(to_p.read_text(encoding="utf-8"))
for p in (ti_p, to_p, tj_p): p.unlink(missing_ok=True)
for t in t_out:
    assert t["band"] == "OK", t

out_json = {
    "schema_version": "2.0",
    "supersedes_note": "Supersedes pet-food link/MOQ structure of 2026-12-26 draft (which linked only 10-MOQ general stickers) and removes any no-residue absolute wording from W1 links. Neither draft is applied yet.",
    "generated_at": "2026-12-27",
    "packages": {
        "P0-W1": {
            "scope": "waterproof longDescription x3 + sku-seo TS-authoritative body x3 + product-faqs answers x4 (questions unchanged) + products.ts visible description x3. No title/meta/H1 changes.",
            "items": [
                {"file": "src/data/products-content.ts", "field": "waterproof-stickers.longDescription", "value": WP_LONG_ZH},
                {"file": "src/data/products-content.ts", "field": "waterproof-stickers.longDescriptionEn", "value": WP_LONG_EN},
                {"file": "src/data/products-content.ts", "field": "waterproof-stickers.longDescriptionJa", "value": WP_LONG_JA},
                {"file": "src/data/sku-seo-data.ts", "field": "waterproof-stickers seo body (TS authoritative)", "zh-hk": WP_BODY_ZH, "en": WP_BODY_EN, "ja": WP_BODY_JA},
                {"file": "src/data/product-faqs.ts", "field": "answers only (skuMoneyFAQs waterproof 2 + stickersFAQs 2; page-neutral wording; shared stickersFAQs affects other sticker pages)", "faq_values": WP_FAQS},
                {"file": "src/data/products.ts", "field": "waterproof visible description/descriptionEn/descriptionJa", "values": WP_PRODUCT_DESC},
            ],
        },
        "P0-W1m": {"scope": "waterproof meta description CSV authoritative columns (SEO描述 ZH/EN/JA) + regen; title unchanged. Optional but recommended with W1.", "values": WP_META_DESC},
        "P0-W3": {
            "scope": "pet-food Blog content x3 native HTML + blog-data description x3 + page.tsx 4-duplicate-key cleanup + blog-posts.ts title/excerpt cleanup (title truth repair; en 60 / ja 59 currently TRIM >57).",
            "content": PET_CONTENT,
            "meta_description_and_excerpt": PET_META_DESC_DRAFT,
            "title": PET_TITLE_DRAFT,
            "title_equiv": t_out[:3],
            "page_tsx_actions": v1["packages"]["P0-W3"]["page_tsx_cleanup"],
        },
        "P0-Fm_optional": {
            "scope": "fruit-food-label-stickers meta description only (removes literal '**' and PVC/PP mismatch vs specs BOPP/PE/PLA; MOQ 500 aligned). Title unchanged. CSV SEO描述 columns + regen.",
            "values": FF_META,
            "known_unfixed_body_conflicts_if_only_meta_done": [
                "products.ts specs.material = 食品級 BOPP／PE／PLA；大豆油墨 but live zh meta/body mention 防水 PVC／PP 合成紙 — body material text also needs SKU-specific cleanup in a separate approval",
                "Shared stickersFAQs Q1 answer says 最低10張起訂 on a MOQ=500 SKU page (both visible FAQ and 9-question FAQPage JSON-LD on fruit-food pages) — global change to stickersFAQs[0] must NOT hardcode 500 either; needs SKU-aware filtering or fruit-food-specific MOQ override",
                "ja fruit-food page shows ¥32/枚 in body while calculator shows ¥4 × 500 = ¥2,000; ja meta has 剥がしやすく糊残なし特殊粘着 and DHL 2-4日; en meta has food-safe and trailing ' | ZprintPro'",
            ],
        },
        "P0-W2_deferred": {"scope": "Price engine/config mapping + priceDisplay logic + basePrice alignment + optional price-free waterproof title (W2-C). Separate K3 decision, not in W1/W3 batch.", "title_w2c": WP_TITLE_W2C, "title_w2c_equiv": t_out[3:]},
    },
    "self_checks": {"html": html_results, "faq_extract_counts": faq_res, "forbidden_hits": len(hits), "title_checks": t_out},
}

(A27 / "unified-p0-approval-v2.json").write_text(json.dumps(out_json, ensure_ascii=False, indent=2), encoding="utf-8")

# Human-readable Markdown sheet from exact strings
L = [
    "# v2 统一 P0 真值修复逐字批准稿（合并 12-26 与 host 12-27 审计）",
    "",
    "> 状态：`DRAFT_READ_ONLY_PENDING_K3_APPROVAL`。本文件与 `docs/assets/2026-12-27/unified-p0-approval-v2.json` 由 `docs/assets/2026-12-27/build_unified_approval_pack.py` 同源生成，字符串逐字一致。",
    "> **本 v2 取代 12-26 草稿中的两处结构**：① 去掉 W1 所有指向可移贴的「無殘膠／residue-free」绝对词；② pet-food 不再只链 10 张起一般贴纸，改为首列**食品标签专用 SKU `fruit-food-label-stickers`（500 张起）**并清楚区分一般贴纸（10 张起）。",
    "> **时间门禁提醒**：host 计划与各车道日报标明当前处于 D7 观察冻结期（至 `2026-12-30`），且 P0 真值修复仍需 K3 明确批准；未获批准或未解除冻结前不写入 `src/`。",
    "",
    "## 0. 机器自检全部通过",
    "",
    f"- HTML 标签配对：6/6 块零错误、零未闭合；pet-food 三语 `<p>` 段落数分别为 {html_results['pet_zh']['p_count']}／{html_results['pet_en']['p_count']}／{html_results['pet_ja']['p_count']}，各含 1 张真实 `<table>`、无 `**`、无 `|` 管道表行，`h2` 文本最长 {max(html_results[k]['max_h2_len'] for k in html_results)} 字符。",
    f"- FAQ 正则复现（与 `page.tsx` `extractFaqFromHtml` 同式）：三语各提取 {faq_res} 组 Q&A，Q/A 内无标签 → JSON-LD 与可见 FAQ 1:1。",
    "- 内链核验：所有 `/{locale}/product/...` 链接均在 `products.ts` 且语言前缀匹配（含新核实的 `fruit-food-label-stickers`）。",
    f"- 禁词与绝对承诺扫描：**{len(hits)} 命中**（额外把 `無殘膠`、`不留殘膠`、`residue-free`、`糊残なし` 也列入本稿禁用词，避免引用未拍板的可移背胶原表述）。",
    "- 标题当量（官方 `title-equiv.js`）：6 个候选标题全部 `band=OK`（50–57）。",
    "",
    "| 用途 | 标题 | 当量 | band |",
    "|---|---|---:|---|",
]
for label, t in zip(["W3 zh title", "W3 en title", "W3 ja title", "W2-C zh（仅备选）", "W2-C en（仅备选）", "W2-C ja（仅备选）"], t_out):
    L.append(f"| {label} | `{t['title']}` | {t['equiv']} | {t['band']} |")

L += [
    "",
    "---",
    "",
    "## 1. P0-W1：防水 PDP 正文与 FAQ 真值修复（不动 title／meta description／H1）",
    "",
    "### 1.1 `src/data/products-content.ts` `longDescription`（zh）",
    "```html", WP_LONG_ZH, "```",
    "### 1.2 `longDescriptionEn`（en）",
    "```html", WP_LONG_EN, "```",
    "### 1.3 `longDescriptionJa`（ja）",
    "```html", WP_LONG_JA, "```",
    "",
    "### 1.4 `src/data/sku-seo-data.ts` `body`（TS 权威域，直接改 TS 即符合生成器规则）",
    "**zh-hk：**", "```text", WP_BODY_ZH, "```",
    "**en：**", "```text", WP_BODY_EN, "```",
    "**ja：**", "```text", WP_BODY_JA, "```",
    "",
    "### 1.5 `src/data/product-faqs.ts` 4 组答案替换（问题文本不动）",
    "",
]
for k, v in WP_FAQS.items():
    L.append(f"#### `{k}`")
    for loc in ("zh-hk", "en", "ja"):
        L.append(f"- `{loc}`：{v[loc]}")
    L.append("")

L += [
    "### 1.6 `src/data/products.ts` 防水可见 `description`（非 meta）",
    f"- `description`：{WP_PRODUCT_DESC['description']}",
    f"- `descriptionEn`：{WP_PRODUCT_DESC['descriptionEn']}",
    f"- `descriptionJa`：{WP_PRODUCT_DESC['descriptionJa']}",
    "",
    "---",
    "",
    "## 2. P0-W1m（建议与 W1 同批勾选）：防水 meta description 真值清理（title 不动）",
    "先改 `zprintpro-sku-seo-data.csv` 的 `SEO描述(ZH)/(EN)/(JA)` 三列，再跑 `node scripts/csv-to-sku-seo.mjs` dry-run 通过后 `--apply`：",
    f"- zh：`{WP_META_DESC['zh-hk']}`",
    f"- en：`{WP_META_DESC['en']}`",
    f"- ja：`{WP_META_DESC['ja']}`",
    "",
    "---",
    "",
    "## 3. P0-Fm（独立可选小项）：`fruit-food-label-stickers` meta description 去 `**` 与面材错配",
    "> 只改 meta description（CSV 覆盖域，title 不动），不改正文。注意：该页正文里仍有 PVC 字样与 10 张通用 FAQ（见主报告 §5.3），单改 meta 只消除 SERP 摘要层的 `**` 与面材冲突。",
    f"- zh：`{FF_META['zh-hk']}`",
    f"- en：`{FF_META['en']}`",
    f"- ja：`{FF_META['ja']}`",
    "",
    "---",
    "",
    "## 4. P0-W3 v2：pet-food 三语正文与元数据重写（链接已按食品标签 SKU 校正）",
    "",
    "### 4.1 `blog-posts.ts` title 与 excerpt",
    f"- zh title：`{PET_TITLE_DRAFT['zh-hk']}`（53 当量）",
    f"- en title：`{PET_TITLE_DRAFT['en']}`（52 当量）",
    f"- ja title：`{PET_TITLE_DRAFT['ja']}`（52 当量）",
]
for loc in ("zh-hk", "en", "ja"):
    L.append(f"- `excerpt.{loc}`（并与 `blog-data` `description` 同文）：{PET_META_DESC_DRAFT[loc]}")

L += [
    "",
    "### 4.2 `page.tsx` legacy `posts` 清理",
    "删除 L219–224（错放在 zh-hk 里的英文重复块）与 L535–540（旧 ja 重复块）；L326–331 的 zh 条目 `description` 改为上面 zh 新 description；L627–632 的 ja 条目 `description` 改为上面 ja 新 description；`en` 映射不动（继续从 JSON 取 description）。上线前必须本地 SSR 实测三语 `<title>` 与 `<meta name=\"description\">`。",
]
for loc in ("zh-hk", "en", "ja"):
    L += [f"### 4.3 `blog-data/{loc}.json` `pet-food-sticker-printing-guide.content` 完整替换 HTML", "```html", PET_CONTENT[loc], "```", ""]

(DOCS / "2026-12-27-unified-p0-verbatim-approval.md").write_text("\n".join(L), encoding="utf-8")
print(json.dumps({"ok": True, "json": str((A27 / "unified-p0-approval-v2.json").relative_to(ROOT)), "md": "docs/2026-12-27-unified-p0-verbatim-approval.md", "html": html_results, "titles": t_out}, ensure_ascii=False, indent=2))
