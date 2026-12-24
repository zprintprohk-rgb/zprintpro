"use client";
import { useState } from "react";
import Link from "next/link";
import { MessageCircle, Phone } from "lucide-react";
import styles from "./rush-page.module.css";
import { RUSH, track } from "./rush-data";
import { generateQuoteRef, generateQuoteSheetLink, type QuoteSheetContext } from "@/lib/whatsapp";

export default function RushCtaForm({ locale }: { locale?: string } = {}) {
  const [ok, setOk] = useState(false);
  const [sending, setSending] = useState(false);
  const loc: "zh-hk" | "en" | "ja" = locale === "en" || locale === "ja" ? locale : "zh-hk";

  async function onSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = e.currentTarget;
    const fd = new FormData(f);
    const name = String(fd.get("name") || "").trim();
    const email = String(fd.get("email") || "").trim();
    const phone = String(fd.get("phone") || "").trim();
    const product = String(fd.get("product") || "").trim();
    const company = String(fd.get("company") || "").trim();
    const qty = String(fd.get("qty") || "").trim();
    const time = String(fd.get("time") || "").trim();
    const note = String(fd.get("note") || "").trim();
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!name || !email || !phone || !product) { alert("請填寫姓名、電郵、電話同產品類型"); return; }
    if (!re.test(email)) { alert("請填寫有效嘅電郵地址"); return; }

    // 與主 QuoteForm 同源的業務表欄位 + 結構化 WA 降級單（先建 sheet，任何落庫異常都不丟客戶已填資料）
    const quantityNum = parseInt(qty.replace(/[^\d]/g, ""), 10) || 1;
    const ref = generateQuoteRef();
    const detailLines = [
      company ? `公司：${company}` : null,
      note || null,
      `頁面：${typeof window !== "undefined" ? window.location.href : ""}`,
    ].filter(Boolean).join("\n");
    const sheet: QuoteSheetContext = {
      ref,
      name,
      phone,
      email,
      productName: product,
      quantity: qty,
      turnaround: time || undefined,
      message: detailLines || "（待補充）",
    };

    track("form_submit", "rush-printing", loc);
    setSending(true);
    try {
      if (!process.env.NEXT_PUBLIC_SUPABASE_URL) throw new Error("Supabase not configured");
      const { supabase } = await import("@/lib/supabase");
      const { error } = await supabase.from("quotes").insert({
        customer_name: name,
        customer_email: email,
        customer_phone: phone,
        product_id: "rush-printing",
        product_name: product,
        quantity: quantityNum,
        size: null,
        design_notes: `[${ref}] ${product} × ${qty}${company ? `（公司：${company}）` : ""} 期望交付：${time || "未填"} 備註：${note || "無"} 頁面：${window.location.href}`,
        user_agent: navigator.userAgent,
        referrer: document.referrer || null,
      });
      if (error) throw error;

      import("@/lib/quote-tracking")
        .then(({ trackQuoteRequest }) => {
          trackQuoteRequest({
            source: "quote-form",
            locale: loc,
            customerName: name,
            customerEmail: email,
            customerPhone: phone,
            productSlug: "rush-printing",
            productName: product,
            quantity: qty,
            message: `[${ref}] ${note || ""}`,
          }).catch(() => {});
        })
        .catch(() => {});

      // 自有域名 Resend 郵件通知（同源通道 /api/quote-notify/），結果非阻塞主流程但明確記錄日誌
      try {
        const notifyRes = await fetch("/api/quote-notify/", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            ref, name, phone, email, product,
            quantity: qty, size: "", delivery: "", expected: time, artwork: "",
            message: detailLines || "(none)",
            locale: loc,
            referrer: document.referrer || window.location.href,
          }),
        });
        if (!notifyRes.ok) {
          console.warn("[rush quote-notify] HTTP", notifyRes.status);
        } else {
          const nj = await notifyRes.json().catch(() => null);
          if (nj && nj.skipped) console.warn("[rush quote-notify] skipped:", nj.skipped);
        }
      } catch (notifyErr) {
        console.warn("[rush quote-notify] error", notifyErr);
      }

      setOk(true); f.reset();
      setTimeout(() => setOk(false), 6000);
    } catch {
      // 落庫失敗：保留表單原值（不 reset），提醒並自動打開已預填全部資料的 WA 報價單；彈窗被攔時同頁跳轉保底
      alert("提交失敗，請直接 WhatsApp 我哋（回覆以電郵發出）。");
      const waSheetUrl = generateQuoteSheetLink(loc, sheet);
      const w = window.open(waSheetUrl, "_blank", "noopener,noreferrer");
      if (!w) window.location.href = waSheetUrl;
    } finally {
      setSending(false);
    }
  }

  return (
    <section className={styles.ctaForm} id="quote" aria-label="即日印刷詢價">
      <div className={styles.rushInner}>
        <h2 className={styles.ctaTitle}>立即獲取急件報價</h2>
        <p className={styles.ctaSub}>唔使等，而家就攞報價。</p>
        <div className={styles.ctaBtns}>
          <Link className={`${styles.btn} ${styles.btnPrimary}`} href={RUSH.whatsapp}
            onClick={() => track("whatsapp_click", "rush-printing")}
            data-event="whatsapp_click" data-source="rush-printing" data-locale="zh-hk">
            <MessageCircle size={18} /> WhatsApp 詢價
          </Link>
          <a className={`${styles.btn} ${styles.btnGhost}`} href={RUSH.tel}
            onClick={() => track("tel_click", "rush-printing")}
            data-event="tel_click" data-source="rush-printing" data-locale="zh-hk">
            <Phone size={18} /> 致電查詢
          </a>
          <a className={`${styles.btn} ${styles.btnGhost}`} href="#quote-form"
            onClick={() => track("form_open", "rush-printing")}
            data-event="form_open" data-source="rush-printing" data-locale="zh-hk">
            填寫詢價表
          </a>
        </div>
        <form className={styles.formCard} id="quote-form" onSubmit={onSubmit} data-event="form_submit" data-source="rush-printing" data-locale="zh-hk">
          <div className={styles.formGrid}>
            <div className={styles.formField}><label htmlFor="f-name">姓名 *</label><input id="f-name" name="name" type="text" required placeholder="點稱呼你" /></div>
            <div className={styles.formField}><label htmlFor="f-company">公司（可選）</label><input id="f-company" name="company" type="text" placeholder="公司名" /></div>
            <div className={styles.formField}><label htmlFor="f-email">電郵 *</label><input id="f-email" name="email" type="email" required placeholder="example@email.com（回覆會發到呢度）" /></div>
            <div className={styles.formField}><label htmlFor="f-phone">電話或 WhatsApp *</label><input id="f-phone" name="phone" type="tel" required placeholder="+852 / +86..." /></div>
            <div className={styles.formField}>
              <label htmlFor="f-type">產品類型 *</label>
              <select id="f-type" name="product" required defaultValue="">
                <option value="" disabled>揀產品</option>
                {["傳單", "海報", "貼紙", "紙袋", "畫冊", "易拉寶", "其他"].map((o) => <option key={o}>{o}</option>)}
              </select>
            </div>
            <div className={styles.formField}><label htmlFor="f-qty">數量 *</label><input id="f-qty" name="qty" type="text" required placeholder="例如 500 張" /></div>
            <div className={`${styles.formField} ${styles.formFull}`}><label htmlFor="f-time">期望交付時間</label><input id="f-time" name="time" type="text" placeholder="例如 聽日中午前" /></div>
            <div className={`${styles.formField} ${styles.formFull}`}><label htmlFor="f-msg">備註</label><textarea id="f-msg" name="note" placeholder="尺寸、材質、其他要求" /></div>
          </div>
          <button className={`${styles.btn} ${styles.btnPrimary} ${styles.formSubmit}`} type="submit" disabled={sending}>
            {sending ? "提交中…" : "提交詢價"}
          </button>
          <p className={styles.formNote}>提交後 2 小時內專人以電郵回覆</p>
          <div className={`${styles.formOk} ${ok ? styles.formOkShow : ""}`} role="status">
            多謝你嘅詢價！我哋會喺 2 小時內透過電郵回覆你（發送至你填寫嘅郵箱）。如需加急，可直接 WhatsApp 我哋。
          </div>
        </form>
      </div>
    </section>
  );
}
