/* Điểm danh hằng ngày (18/12/2026)
   - Học sinh đăng nhập: mỗi ngày hiện một lần màn hình điểm danh (nếu hôm nay chưa điểm danh).
   - Đủ 14 ngày trong tháng: nhận ngẫu nhiên 10–20 điểm thưởng (máy chủ quyết định), cộng vào xếp hạng tuần.
   - Thẻ nhỏ trên trang Tổng quan (#ciBox) để mở lại màn hình bất cứ lúc nào. */
(function () {
  'use strict';
  const A = window.MathBridgeAccount;
  const $ = (s) => document.querySelector(s);
  const DOW = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'];
  let st = null, stKey = '', loading = null, busy = false;

  const isHs = () => !!(A && A.enabled && A.user() && A.user().role === 'hs');
  const vnToday = () => Math.floor((Date.now() + 7 * 3600e3) / 864e5);
  const key = () => (A.user() ? String(A.user().tk).toLowerCase() : '') + '|' + vnToday();
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } return null; }

  function load(force) {
    if (!isHs()) return Promise.resolve(null);
    if (!force && st && stKey === key()) return Promise.resolve(st);
    if (loading) return loading;
    loading = A.api('ci_status', {}).then((r) => { st = r; stKey = key(); return r; }).finally(() => { loading = null; });
    return loading;
  }

  /* ---------- Giao diện ---------- */
  function monthName(ym) { const [y, m] = ym.split('-'); return 'Tháng ' + (+m) + '/' + y; }
  function calHTML(s) {
    const on = {}; s.days.forEach((d) => { on[d] = 1; });
    let h = DOW.map((d) => `<span class="ci-dow">${d}</span>`).join('');
    for (let i = 0; i < s.firstDow; i++) h += '<span class="ci-day ci-pad"></span>';
    for (let d = 1; d <= s.len; d++) {
      const cls = on[d] ? 'ci-on' : d === s.today ? 'ci-today' : d < s.today ? 'ci-miss' : 'ci-future';
      const gift = s.bonus && s.bonus.day === d ? '<i class="ci-gift">🎁</i>' : '';
      h += `<span class="ci-day ${cls}" data-d="${d}"><b>${d}</b>${on[d] ? '<i class="ci-stamp">✓</i>' : ''}${gift}</span>`;
    }
    return `<div class="ci-cal">${h}</div>`;
  }
  function goalHTML(s) {
    const n = Math.min(s.count, s.goal), pct = Math.round(100 * n / s.goal);
    const msg = s.bonus ? `🎉 Tháng này em đã nhận <b>+${s.bonus.pts} điểm</b> thưởng chuyên cần!`
      : s.count >= s.goal ? 'Em đã đủ mốc điểm danh của tháng.'
        : `Còn <b>${s.goal - s.count}</b> ngày nữa để mở 🎁 hộp quà <b>${s.min}–${s.max} điểm</b> xếp hạng.`;
    return `<div class="ci-goal"><div class="ci-bar"><span style="width:${pct}%"></span><i class="ci-box${s.bonus ? ' open' : ''}">🎁</i></div>
      <p><b>${s.count}</b>/${s.goal} ngày điểm danh trong tháng${s.streak > 1 ? ` · 🔥 chuỗi <b>${s.streak}</b> ngày liên tiếp` : ''}</p><p class="small">${msg}</p></div>`;
  }
  function modalHTML(s) {
    return `<div class="ci-modal" role="dialog" aria-modal="true" aria-labelledby="ciTitle"><button class="ci-x" type="button" data-ci="close" aria-label="Đóng">×</button>
      <div class="ci-head"><div class="ci-sun" aria-hidden="true"><small>Th ${+s.ym.slice(5)}</small><b>${s.today}</b></div><div><h2 id="ciTitle">Điểm danh hằng ngày</h2><p class="muted small">${monthName(s.ym)} · Chào ${esc(firstName())}!</p></div></div>
      <div id="ciGoal">${goalHTML(s)}</div><div id="ciCal">${calHTML(s)}</div>
      <div id="ciReward" class="ci-reward" hidden></div>
      <div class="ci-actions">${s.done ? '<p class="ci-done">✅ Hôm nay em đã điểm danh. Hẹn gặp lại ngày mai!</p><button class="btn" type="button" data-ci="close">Vào học thôi</button>'
        : '<button class="btn ci-btn" type="button" data-ci="check">✋ Điểm danh hôm nay</button><button class="btn ghost" type="button" data-ci="later">Để sau</button>'}</div>
      <p class="muted small ci-rule">Mỗi ngày điểm danh một lần. Đủ ${s.goal} ngày trong một tháng được thưởng ngẫu nhiên ${s.min}–${s.max} điểm, cộng vào xếp hạng tuần.</p></div>`;
  }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); }
  function firstName() { const u = A.user(); return u ? String(u.ten || '').trim().split(/\s+/).pop() : ''; }

  function open(s) {
    close();
    const ov = document.createElement('div'); ov.className = 'ci-overlay'; ov.id = 'ciOverlay'; ov.innerHTML = modalHTML(s);
    document.body.appendChild(ov); document.body.classList.add('ci-lock');
    requestAnimationFrame(() => ov.classList.add('show'));
    const b = ov.querySelector('[data-ci="check"]') || ov.querySelector('[data-ci="close"]'); if (b) b.focus();
  }
  function close() { const ov = $('#ciOverlay'); if (ov) { ov.remove(); if (isHs()) store('mb_ci_later', key()); } document.body.classList.remove('ci-lock'); boxUI(); }

  function check(btn) {
    if (busy) return; busy = true; btn.disabled = true; btn.textContent = 'Đang điểm danh…';
    A.api('ci_check', {}).then((r) => {
      st = r; stKey = key(); busy = false;
      const hide = r.gained ? Object.assign({}, r, { bonus: null }) : r;   // chưa lộ điểm trước khi mở quà
      $('#ciCal').innerHTML = calHTML(hide); $('#ciGoal').innerHTML = goalHTML(hide);
      const cell = document.querySelector('#ciCal [data-d="' + r.today + '"]'); if (cell) cell.classList.add('ci-pop');
      const act = document.querySelector('#ciOverlay .ci-actions');
      act.innerHTML = '<p class="ci-done">✅ Điểm danh thành công!' + (r.streak > 1 ? ' Chuỗi ' + r.streak + ' ngày 🔥' : '') + '</p><button class="btn" type="button" data-ci="close">Vào học thôi</button>';
      if (r.gained) reward(r.gained, r);
    }).catch((e) => { busy = false; btn.disabled = false; btn.textContent = '✋ Điểm danh hôm nay'; alert(e.message); });
  }

  /* Hộp quà: lắc → mở → số chạy ngẫu nhiên rồi dừng ở điểm máy chủ trả về */
  function reward(pts, r) {
    const el = $('#ciReward'); el.hidden = false;
    el.innerHTML = `<div class="ci-giftbig shake" aria-hidden="true">🎁</div><div class="ci-num">?</div><p class="ci-rmsg">Em đã đủ ${r.goal} ngày điểm danh! Đang mở quà…</p>`;
    const num = el.querySelector('.ci-num'), gift = el.querySelector('.ci-giftbig');
    setTimeout(() => {
      gift.classList.remove('shake'); gift.classList.add('open'); gift.textContent = '✨';
      let t = 0; const spin = setInterval(() => { num.textContent = '+' + (r.min + Math.floor(Math.random() * (r.max - r.min + 1))); if ((t += 70) > 1400) { clearInterval(spin);
        num.textContent = '+' + pts; num.classList.add('land');
        el.querySelector('.ci-rmsg').innerHTML = `Chúc mừng! Em được thưởng <b>${pts} điểm</b>, cộng vào xếp hạng tuần này. 🎉`;
        confetti(el); $('#ciGoal').innerHTML = goalHTML(r); $('#ciCal').innerHTML = calHTML(r); } }, 70);
    }, 1100);
  }
  function confetti(host) {
    const C = ['#42c494', '#f5b82e', '#ef6f6c', '#4f8fe8', '#a47de0'];
    for (let i = 0; i < 40; i++) {
      const p = document.createElement('i'); p.className = 'ci-conf';
      p.style.left = (5 + Math.random() * 90) + '%'; p.style.background = C[i % C.length];
      p.style.animationDelay = (Math.random() * 0.35) + 's'; p.style.setProperty('--dx', (Math.random() * 120 - 60) + 'px');
      host.appendChild(p); setTimeout(() => p.remove(), 2200);
    }
  }

  /* Thẻ nhỏ trên trang Tổng quan */
  function boxUI() {
    const el = $('#ciBox'); if (!el) return;
    if (!isHs()) { el.innerHTML = ''; return; }
    load().then((s) => {
      if (!s || !document.body.contains(el)) return;
      const n = Math.min(s.count, s.goal);
      el.innerHTML = `<button type="button" class="card ci-card${s.done ? ' done' : ''}" data-ci="open"><span class="ci-cicon">${s.done ? '✅' : '✋'}</span>
        <span class="ci-ctext"><b>${s.done ? 'Hôm nay đã điểm danh' : 'Điểm danh hôm nay'}</b><small>${s.bonus ? '🎁 Đã nhận +' + s.bonus.pts + ' điểm tháng này' : n + '/' + s.goal + ' ngày · quà ' + s.min + '–' + s.max + ' điểm'}</small></span>
        <span class="ci-mini"><span style="width:${Math.round(100 * n / s.goal)}%"></span></span></button>`;
    }).catch(() => { el.innerHTML = ''; });
  }

  /* Tự hiện một lần mỗi ngày khi học sinh vào web (chưa điểm danh, chưa bấm "Để sau" hôm nay) */
  function maybe() {
    if (!isHs() || $('#ciOverlay')) return;
    const route = (location.hash.slice(1) || '/').split('?')[0].split('/')[1] || 'home';
    if (route === 'exam' || route === 'teacher') return;
    if (store('mb_ci_later') === key()) return;
    load().then((s) => { if (s && !s.done && !$('#ciOverlay') && store('mb_ci_later') !== key()) open(s); }).catch(() => {});
  }

  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-ci]'); if (!b) return;
    const a = b.dataset.ci;
    if (a === 'check') check(b);
    else if (a === 'close') close();
    else if (a === 'later') close();
    else if (a === 'open') load(true).then((s) => s && open(s)).catch((err) => alert(err.message));
  });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && $('#ciOverlay')) close(); });
  document.addEventListener('click', (e) => { if (e.target.id === 'ciOverlay') close(); });
  if (A) A.onChange(() => { if (!isHs()) { st = null; close(); } else maybe(); });
  /* Học sinh để web mở sẵn trong tab (điện thoại giữ trang từ hôm trước): quay lại tab là kiểm tra lại ngay */
  function wake() { if (document.visibilityState === 'visible') maybe(); }
  document.addEventListener('visibilitychange', wake);
  window.addEventListener('pageshow', (e) => { if (e.persisted) maybe(); });
  window.addEventListener('focus', wake);

  window.CheckIn = { maybe, boxUI, open: () => load(true).then((s) => s && open(s)) };
})();
