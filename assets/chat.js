/* Khung chat AI của Cơm Nhà Phan Thiết.
   Gắn vào trang: <script src="/assets/chat.js" defer></script>
   Ngôn ngữ giao diện lấy theo <html lang>. Câu trả lời của AI theo ngôn ngữ khách gõ. */
(() => {
  "use strict";
  const API = document.currentScript?.dataset.api || "https://bot-com-nha.comnhaphanthiet.workers.dev/chat";
  const TEL = "0866461221";
  const T = {
    vi: { mo: "Hỏi quán", ten: "Bé Cơm", dong: "Đóng", moi: "Cuộc trò chuyện mới", nhap: "Nhập câu hỏi…", gui: "Gửi", goi: "Gọi quán",
      chao: "Dạ, Bé Cơm xin chào! Bé Cơm là trợ lý AI của Cơm Nhà Phan Thiết. Bạn cần xem món, hỏi giá hay đặt bàn nè?",
      luu: "Trợ lý AI, có thể trả lời sai. Tin nhắn được xử lý bằng Google Gemini.", cho: "Đang soạn câu trả lời",
      loi: "Bé Cơm đang bận. Bạn thử lại sau hoặc gọi 0866 461 221 nhé.", gioi_han: "Bạn đã gửi khá nhiều tin. Bạn thử lại sau hoặc gọi 0866 461 221 nhé.", tat: "Bé Cơm đang tạm nghỉ. Bạn gọi 0866 461 221 giúp quán nhé.",
      goi_y: ["Lẩu thả giá bao nhiêu?", "Đi 4 người nên gọi món gì?", "Mình muốn đặt bàn"] },
    en: { mo: "Ask us", ten: "Bé Cơm", dong: "Close", moi: "New conversation", nhap: "Type your question…", gui: "Send", goi: "Call us",
      chao: "Hello! I'm Bé Cơm, the AI assistant of Cơm Nhà Phan Thiết. Would you like to see dishes, prices or book a table?",
      luu: "AI assistant, answers may be wrong. Messages are processed with Google Gemini.", cho: "Writing a reply",
      loi: "The assistant is busy. Please try again later or call 0866 461 221.", gioi_han: "You have sent quite a few messages. Please try again later or call 0866 461 221.", tat: "The assistant is offline. Please call 0866 461 221.",
      goi_y: ["What are your signature dishes?", "What should 4 people order?", "I'd like to book a table"] },
    zh: { mo: "咨询餐厅", ten: "Bé Cơm", dong: "关闭", moi: "新对话", nhap: "请输入您的问题…", gui: "发送", goi: "致电餐厅",
      chao: "您好！我是 Bé Cơm，Cơm Nhà Phan Thiết 的 AI 助手。想了解菜品、价格，还是预订座位？",
      luu: "AI 助手的回答可能有误。消息由 Google Gemini 处理。", cho: "正在回复",
      loi: "助手正忙，请稍后再试，或致电 0866 461 221。", gioi_han: "您发送的消息较多，请稍后再试，或致电 0866 461 221。", tat: "助手暂时离线，请致电 0866 461 221。",
      goi_y: ["有什么招牌菜？", "4 个人点什么菜好？", "我想预订座位"] },
    ru: { mo: "Спросить", ten: "Bé Cơm", dong: "Закрыть", moi: "Новый диалог", nhap: "Введите вопрос…", gui: "Отправить", goi: "Позвонить",
      chao: "Здравствуйте! Я Bé Cơm, ИИ-ассистент ресторана Cơm Nhà Phan Thiết. Подсказать блюда, цены или помочь забронировать стол?",
      luu: "ИИ-ассистент может ошибаться. Сообщения обрабатываются с помощью Google Gemini.", cho: "Пишу ответ",
      loi: "Ассистент занят. Попробуйте позже или позвоните: 0866 461 221.", gioi_han: "Вы отправили много сообщений. Попробуйте позже или позвоните: 0866 461 221.", tat: "Ассистент сейчас недоступен. Позвоните: 0866 461 221.",
      goi_y: ["Какие у вас фирменные блюда?", "Что заказать на 4 человек?", "Хочу забронировать стол"] },
    ja: { mo: "質問する", ten: "Bé Cơm", dong: "閉じる", moi: "新しい会話", nhap: "ご質問を入力…", gui: "送信", goi: "電話する",
      chao: "こんにちは！Cơm Nhà Phan Thiết の AI アシスタント、Bé Cơm です。お料理、料金、ご予約についてお手伝いします。",
      luu: "AI の回答は誤っている場合があります。メッセージは Google Gemini で処理されます。", cho: "返信を作成中",
      loi: "ただいま混み合っています。後でもう一度お試しいただくか、0866 461 221 までお電話ください。", gioi_han: "送信回数の上限に達しました。後でお試しいただくか、0866 461 221 までお電話ください。", tat: "アシスタントは休止中です。0866 461 221 までお電話ください。",
      goi_y: ["おすすめ料理は何ですか？", "4人なら何を注文すればいい？", "席を予約したいです"] },
    ko: { mo: "문의하기", ten: "Bé Cơm", dong: "닫기", moi: "새 대화", nhap: "질문을 입력하세요…", gui: "보내기", goi: "전화하기",
      chao: "안녕하세요! Cơm Nhà Phan Thiết의 AI 도우미 Bé Cơm입니다. 메뉴, 가격, 예약 중 무엇을 도와드릴까요?",
      luu: "AI 답변은 틀릴 수 있습니다. 메시지는 Google Gemini로 처리됩니다.", cho: "답변 작성 중",
      loi: "도우미가 바쁩니다. 잠시 후 다시 시도하시거나 0866 461 221로 전화해 주세요.", gioi_han: "메시지를 많이 보내셨습니다. 잠시 후 다시 시도하시거나 0866 461 221로 전화해 주세요.", tat: "도우미가 쉬는 중입니다. 0866 461 221로 전화해 주세요.",
      goi_y: ["대표 메뉴가 뭐예요?", "4명이면 뭘 주문하면 좋을까요?", "자리를 예약하고 싶어요"] },
  };
  const t = T[(document.documentElement.lang || "vi").slice(0, 2)] || T.en;

  // Lưu trong sessionStorage: đóng tab là hết. Trình duyệt chặn lưu trữ thì vẫn chat được.
  const KHO = "cnpt-chat";
  const doc = () => { try { return JSON.parse(sessionStorage.getItem(KHO)); } catch { return null; } };
  const ghi = () => { try { sessionStorage.setItem(KHO, JSON.stringify(phien)); } catch { /* bỏ qua */ } };
  const phienMoi = () => ({ id: crypto.randomUUID(), tin: [] });
  let phien = doc() || phienMoi();
  let dangCho = false;

  const tao = (the, thuocTinh = {}, ...con) => {
    const x = document.createElement(the);
    for (const [k, v] of Object.entries(thuocTinh)) k === "text" ? (x.textContent = v) : x.setAttribute(k, v);
    x.append(...con);
    return x;
  };

  const goc = tao("div");
  const bong = goc.attachShadow({ mode: "open" });
  bong.innerHTML = `<style>
:host{--t:var(--teal,#1d5c63);--r:var(--red,#b23a2b);--p:var(--paper,#f7f0e0);--c:var(--card,#fffaf0);--i:var(--ink,#33241b);--m:var(--muted,#7d6a5b);--l:var(--line,#dccfb9);
  font-family:var(--fb,system-ui,sans-serif);font-size:15px;line-height:1.5;color:var(--i)}
*{box-sizing:border-box}button,textarea{font:inherit;color:inherit}[hidden]{display:none!important}
button:focus-visible,a:focus-visible,textarea:focus-visible{outline:2px solid var(--r);outline-offset:2px}
svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}
.mo{position:fixed;right:16px;bottom:calc(88px + env(safe-area-inset-bottom));z-index:60;display:flex;align-items:center;gap:8px;min-height:48px;padding:0 18px;
  border:2px solid #fff;border-radius:999px;background:var(--r);color:#fff;font-weight:700;cursor:pointer;box-shadow:0 8px 22px -8px rgba(0,0,0,.5)}
.khung{position:fixed;right:16px;bottom:calc(88px + env(safe-area-inset-bottom));z-index:61;width:372px;height:min(560px,calc(100dvh - 110px));display:flex;flex-direction:column;
  background:var(--p);border:3px double var(--t);box-shadow:0 24px 60px -18px rgba(0,0,0,.5)}
header{display:flex;align-items:center;gap:4px;padding:8px 8px 8px 14px;background:var(--t);color:#fff}
header b{flex:1;font-family:var(--fh,Georgia,serif);font-size:17px}
header button,header a{display:grid;place-items:center;width:44px;height:44px;border:0;background:none;color:#fff;cursor:pointer}
header :focus-visible{outline-color:#fff;outline-offset:-4px}
.luu{padding:7px 14px;font-size:12.5px;color:var(--m);border-bottom:1px solid var(--l);background:var(--c)}
.tin{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:14px;display:flex;flex-direction:column;gap:10px}
.b{max-width:86%;padding:9px 13px;white-space:pre-wrap;overflow-wrap:anywhere;background:var(--c);border:1px solid var(--l);align-self:flex-start;border-radius:2px 14px 14px 14px}
.b.k{align-self:flex-end;background:var(--t);border-color:var(--t);color:#fff;border-radius:14px 2px 14px 14px}
.b.e{border-color:var(--r)}.b a{color:var(--r);font-weight:600}
.gy{display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.gy button{min-height:40px;padding:7px 14px;border:1px solid var(--t);border-radius:999px;background:none;color:var(--t);cursor:pointer;text-align:left}
.gy button:hover{background:var(--c)}
.cho{display:flex;gap:5px;padding:14px}.cho i{width:7px;height:7px;border-radius:50%;background:var(--m);animation:n 1.1s infinite}.cho i:nth-child(2){animation-delay:.15s}.cho i:nth-child(3){animation-delay:.3s}
@keyframes n{0%,60%,100%{opacity:.3}30%{opacity:1}}
form{display:flex;align-items:flex-end;gap:8px;padding:10px;border-top:1px solid var(--l);background:var(--c)}
textarea{flex:1;height:44px;max-height:110px;resize:none;padding:9px 12px;border:1px solid var(--l);border-radius:10px;background:#fff;font-size:16px}
.g{display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:10px;background:var(--r);color:#fff;cursor:pointer}.g:disabled{opacity:.5;cursor:default}
@media(max-width:560px){.khung{inset:auto 0 0;width:auto;height:min(620px,88dvh);border-width:3px 0 0;padding-bottom:env(safe-area-inset-bottom)}}
@media(prefers-reduced-motion:reduce){.cho i{animation:none;opacity:.6}}
</style>`;
  const hinh = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
  const nut = (ten, svg, cls = "", loai = "button") => {
    const b = tao("button", { type: loai, "aria-label": ten, title: ten, class: cls });
    b.innerHTML = hinh(svg);
    return b;
  };

  const nutMo = tao("button", { type: "button", class: "mo", "aria-expanded": "false" });
  nutMo.innerHTML = hinh('<path d="M20 11.5a7.5 7.5 0 0 1-11 6.6L4 20l1.6-4.4A7.5 7.5 0 1 1 20 11.5z"/>');
  nutMo.append(t.mo);
  const nutMoi = nut(t.moi, '<path d="M4 12a8 8 0 1 0 2.6-5.9M4 4v4.5h4.5"/>');
  const nutDong = nut(t.dong, '<path d="M6 6l12 12M18 6L6 18"/>');
  const nutGoi = tao("a", { href: "tel:" + TEL, "aria-label": t.goi, title: t.goi });
  nutGoi.innerHTML = hinh('<path d="M6.5 3.5l3 .8 1 4-2 1.6a13 13 0 0 0 5.6 5.6l1.6-2 4 1 .8 3a2 2 0 0 1-2 2.5A17 17 0 0 1 4 5.5a2 2 0 0 1 2.5-2z"/>');
  const dsTin = tao("div", { class: "tin", role: "log", "aria-live": "polite", tabindex: "0", "aria-label": t.ten });
  const oNhap = tao("textarea", { maxlength: "500", rows: "1", placeholder: t.nhap, "aria-label": t.nhap, enterkeyhint: "send" });
  const nutGui = nut(t.gui, '<path d="M4 12l16-7-6 15-3-6z"/>', "g", "submit");
  const bieuMau = tao("form", {}, oNhap, nutGui);
  const khung = tao("section", { class: "khung", role: "dialog", "aria-label": t.ten, hidden: "" },
    tao("header", {}, tao("b", { text: t.ten }), nutGoi, nutMoi, nutDong), tao("div", { class: "luu", text: t.luu }), dsTin, bieuMau);
  bong.append(nutMo, khung);
  document.body.append(goc);

  // Chỉ biến link của quán, Google Maps và số hotline thành chỗ bấm; còn lại luôn là chữ thuần.
  const MAU_LINK = /(https:\/\/(?:www\.)?(?:comnhaphanthiet\.vn|google\.com\/maps)[^\s]*[^\s.,;:!?)]|0866 ?461 ?221)/g;
  function bongTin(vai, chu, loi) {
    const b = tao("div", { class: "b" + (vai === "k" ? " k" : "") + (loi ? " e" : "") });
    if (vai === "k") b.textContent = chu;
    else chu.split(MAU_LINK).forEach((p, i) => b.append(i % 2 === 0 ? p : p.startsWith("http")
      ? tao("a", { href: p, target: "_blank", rel: "noopener", text: p.includes("/maps") ? "Google Maps" : p.replace(/^https:\/\/(www\.)?/, "") })
      : tao("a", { href: "tel:" + TEL, text: p })));
    dsTin.append(b);
    dsTin.scrollTop = dsTin.scrollHeight;
  }

  function veLai() {
    dsTin.replaceChildren();
    bongTin("q", t.chao);
    if (!phien.tin.length) {
      dsTin.append(tao("div", { class: "gy" }, ...t.goi_y.map(c => {
        const b = tao("button", { type: "button", text: c });
        b.onclick = () => gui(c);
        return b;
      })));
    }
    phien.tin.forEach(x => bongTin(x.v, x.c));
  }

  async function gui(chu) {
    chu = chu.trim().slice(0, 500);
    if (!chu || dangCho) return;
    const cua = phien;
    dangCho = nutGui.disabled = true;
    dsTin.querySelector(".gy")?.remove();
    cua.tin.push({ v: "k", c: chu });
    bongTin("k", chu);
    const cho = tao("div", { class: "b cho", role: "status", "aria-label": t.cho }, tao("i"), tao("i"), tao("i"));
    dsTin.append(cho);
    dsTin.scrollTop = dsTin.scrollHeight;
    let kq;
    try {
      const r = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ id: cua.id, text: chu }) });
      kq = await r.json();
    } catch {
      kq = {};
    }
    cho.remove();
    dangCho = nutGui.disabled = false;
    if (cua !== phien) return; // khách đã bấm cuộc trò chuyện mới
    if (kq.ok && kq.text) {
      cua.tin.push({ v: "q", c: String(kq.text) });
      cua.tin = cua.tin.slice(-40);
      bongTin("q", String(kq.text));
    } else {
      bongTin("q", t[kq.ly_do] && typeof t[kq.ly_do] === "string" ? t[kq.ly_do] : t.loi, true);
    }
    ghi();
  }

  const mo = m => {
    khung.hidden = !m;
    nutMo.hidden = m;
    nutMo.setAttribute("aria-expanded", String(m));
    if (m) { dsTin.scrollTop = dsTin.scrollHeight; oNhap.focus(); } else nutMo.focus();
  };
  nutMo.onclick = () => mo(true);
  nutDong.onclick = () => mo(false);
  nutMoi.onclick = () => { phien = phienMoi(); ghi(); veLai(); oNhap.focus(); };
  khung.addEventListener("keydown", e => { if (e.key === "Escape") mo(false); });
  oNhap.addEventListener("input", () => { oNhap.style.height = "44px"; oNhap.style.height = Math.min(oNhap.scrollHeight + 2, 110) + "px"; });
  oNhap.addEventListener("keydown", e => {
    if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); bieuMau.requestSubmit(); } // isComposing: bộ gõ tiếng Việt, Nhật, Hàn
  });
  bieuMau.addEventListener("submit", e => {
    e.preventDefault();
    if (dangCho || !oNhap.value.trim()) return;
    const chu = oNhap.value;
    oNhap.value = "";
    oNhap.style.height = "44px";
    gui(chu);
  });
  veLai();
})();
