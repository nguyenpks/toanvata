/* Toán và Tiếng Anh – khung bài Tiểu học (lớp 1–5), 01/01/2027.
   Trang bài chỉ chứa dữ liệu (JSON trong <script id="kid-data">, sinh bởi tools/mb_kid.py); tệp này vẽ hình và chạy các hoạt động.
   Bài gồm các bước (steps); mỗi bước có một hoặc nhiều hoạt động (acts):
     flash  thẻ nhớ lật hai mặt        count  chạm để đếm            add / sub  gộp thêm, bớt đi
     pair   nối từng đôi để so sánh    split  tách một số (mấy và mấy) take     nhặt đủ số
     slides hình kèm lời, câu chuyện   words  nghe rồi chỉ hình      write    xem viết số
     make   chọn 2 đĩa đủ số           match  ghép cặp               quiz     em thử sức       home  việc nhỏ ở nhà
   Lời viết theo cặp [tiếng Việt, tiếng Anh]. Mức 1 chỉ hiện tiếng Việt; Mức 2 hiện cả hai.
   Không tính giờ, không hiện điểm: sai lần đầu thì gợi ý, sai lần hai thì chỉ đáp án. */
(function () {
  'use strict';
  const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)];
  const D = JSON.parse($('#kid-data').textContent), root = $('#kk'), body = document.body;
  const BASE = (() => { const s = $('script[src*="kid-kit.js"]').getAttribute('src'); return s.replace(/js\/kid-kit\.js.*$/, ''); })();
  const KEY = 'mathbridge_learning_mode', SAVE = 'tvta_kid:' + D.id, BOX = 'tvta_cards';
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* bị chặn: vẫn học bình thường */ } };
  const rnd = (n) => Math.floor(Math.random() * n), pick = (a) => a[rnd(a.length)];
  const mix = (a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const seq = (n) => Array.from({ length: n }, (_, i) => i);

  let lv = 1; try { lv = localStorage.getItem(KEY) === 'level1' || !localStorage.getItem(KEY) ? 1 : 2; } catch (e) { /* mặc định Mức 1 */ }
  let st = Object.assign({ step: 0, did: [] }, get(SAVE, {})), act = 0, run = 0;
  if (st.step >= D.steps.length) st.step = 0;

  /* ---------- Vẽ hình ---------- */
  const im = (k) => `<img src="${BASE}img/kid/${k}.svg" alt="" draggable="false">`;
  const cols = (n, c) => Math.max(1, Math.min(c || 5, n));
  const COL = { blue: ['#3d8bea', '#1d5fb4'], red: ['#ef5a4c', '#b32a1e'], yellow: ['#ffcf33', '#c08a00'], green: ['#3bb273', '#1c7a48'], purple: ['#9b6bdb', '#6a3fae'], orange: ['#ff9a3c', '#c86400'] };
  const ex = (s) => `<span class="ex">${String(s).split(' ').map((x) => x === '?' ? '<q>?</q>' : /^\[.*\]$/.test(x) ? `<q class="f">${x.slice(1, -1)}</q>` : `<span>${x.replace('<', '&lt;').replace('-', '−')}</span>`).join('')}</span>`;
  const V = {
    set: (p) => p.n ? `<span class="set" style="--c:${cols(p.n, p.c)}">${seq(p.n).map((i) => `<i class="ob${p.x && i >= p.n - p.x ? ' cut' : ''}">${im(p.k)}${p.tag ? `<b class="tag">${i + 1}</b>` : ''}</i>`).join('')}</span>` : '<span class="set" style="--c:1"></span>',
    mat: (p) => `<span class="mat ${p.m || ''}">${V.set(p)}</span>`,
    two: (p) => `<span class="duo"><span class="mat">${V.set({ k: p.k, n: p.a, c: p.c || 3, tag: p.tag })}</span><span class="mat b">${V.set({ k: p.k2 || p.k, n: p.b, c: p.c || 3 })}</span></span>`,
    ten: (p) => `<span class="ten">${seq(10).map((i) => `<i class="${i < p.a ? 'p' : i < p.a + (p.b || 0) ? 'q' : ''}"></i>`).join('')}</span>`,
    cmp: (p) => { const c = Math.max(p.a, p.b), m = Math.min(p.a, p.b), l = p.l == null ? m : p.l, row = (k, n) => seq(c).map((i) => i < n ? `<i class="ob${p.l == null && i >= m ? ' left' : ''}">${im(k)}</i>` : '<i class="ob"></i>').join(''); return `<span class="cmp" style="--c:${c}">${row(p.k, p.a)}${seq(c).map((i) => `<u class="${i < l ? 'on' : ''}"></u>`).join('')}${row(p.k2, p.b)}</span>`; },
    ex: (p) => ex(p.s),
    num: (p) => `<span class="big">${p.s}</span>`,
    bond: (p) => { const c = (x, y, t, f, s) => `<circle cx="${x}" cy="${y}" r="29" fill="${f}" stroke="${s}" stroke-width="4"${t === '?' ? ' stroke-dasharray="8 6"' : ''}/><text x="${x}" y="${y + 12}" text-anchor="middle" font-size="35" font-weight="700" fill="#123428">${t}</text>`; return `<svg class="fig" width="${p.w || 230}" viewBox="0 0 230 164" role="img" aria-label="Sơ đồ tách gộp"><path d="M96 60L69 100M134 60l27 40" stroke="#4b675c" stroke-width="5" stroke-linecap="round"/>${c(115, 34, p.n, '#fff', '#046b4d')}${c(54, 126, p.a, '#eaf3ff', '#3d8bea')}${c(176, 126, p.b, '#fff2df', '#ee8a1c')}</svg>`; },
    shape: (p) => { const [f, s] = COL[p.c || 'blue'], z = p.z || 1, g = { square: '<rect x="18" y="18" width="64" height="64"/>', rect: '<rect x="8" y="27" width="84" height="46"/>', circle: '<circle cx="50" cy="50" r="36"/>', triangle: '<path d="M50 14L90 82H10z"/>', tri2: '<path d="M14 82V22l72 60z"/>', oval: '<ellipse cx="50" cy="50" rx="42" ry="25"/>', star5: '<path d="M50 10l12 27 29 3-22 20 6 29-25-15-25 15 6-29L9 40l29-3z"/>', quad: '<path d="M18 26l56-8 14 60-70-8z"/>' }[p.s]; return `<svg class="fig" width="${Math.round((p.w || 92) * z)}" viewBox="0 0 100 100" aria-hidden="true"><g fill="${f}" stroke="${s}" stroke-width="4" stroke-linejoin="round" transform="rotate(${p.r || 0} 50 50)">${g}</g></svg>`; },
    solid: (p) => { const [f, s] = COL[p.c || 'blue'], [w, h, d] = p.s === 'cube' ? [62, 62, 26] : p.s === 'tall' ? [44, 92, 22] : [100, 48, 26], W = w + d + 8, H = h + d + 8, y = 4 + d; return `<svg class="fig" width="${Math.round(W * (p.z || 1))}" viewBox="0 0 ${W} ${H}" aria-hidden="true"><g stroke="${s}" stroke-width="3" stroke-linejoin="round"><path d="M4 ${y}h${w}v${h}H4z" fill="${f}"/><path d="M4 ${y}l${d}-${d}h${w}l-${d} ${d}z" fill="${f}"/><path d="M4 ${y}l${d}-${d}h${w}l-${d} ${d}z" fill="#fff" fill-opacity=".45"/><path d="M${4 + w} ${y}l${d}-${d}v${h}l-${d} ${d}z" fill="${f}"/><path d="M${4 + w} ${y}l${d}-${d}v${h}l-${d} ${d}z" fill="#000" fill-opacity=".2"/></g></svg>`; },
    obj: (p) => `<span style="--s:${p.w || 72}px"><i class="ob">${im(p.k)}</i></span>`,
    table: (p) => { const it = (k, x, y) => k ? `<image href="${BASE}img/kid/${k}.svg" x="${x}" y="${y}" width="70" height="70"/>` : ''; return `<svg class="fig" width="290" viewBox="0 0 290 224" aria-hidden="true"><path d="M10 214h270" stroke="#c9d8d0" stroke-width="5" stroke-linecap="round"/><path d="M56 104h14v110H56zM220 104h14v110h-14z" fill="#a86a35"/><rect x="34" y="88" width="222" height="20" rx="7" fill="#c98a4b"/>${it(p.top, 110, 18)}${it(p.under, 110, 142)}</svg>`; },
    line: (p) => `<span class="row" style="flex-wrap:nowrap;gap:14px;--s:${p.w || 62}px">${p.o.map((k) => `<i class="ob">${im(k)}</i>`).join('')}</span>`,
    who: (p) => `<span class="who">${im(p.w)}${P(p.p)}</span>`,
    row: (p) => `<span class="row">${p.o.map(P).join(p.j ? `<b class="ex">${p.j}</b>` : '')}</span>`,
    col: (p) => `<span class="mid" style="gap:${p.g || 12}px">${p.o.map(P).join('')}</span>`,
    txt: (p) => `<span class="txt">${T(p.s)}</span>`,
    puz: (p) => `<svg class="fig" width="${p.w || 220}" viewBox="${p.v}" aria-hidden="true"><g stroke="#123428" stroke-width="2.5" stroke-linejoin="round">${p.d.map(([t, a, c]) => t === 'c' ? `<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" fill="${COL[c][0]}"/>` : `<path d="${a}" fill="${COL[c][0]}"/>`).join('')}</g></svg>`
  };
  const P = (p) => p == null ? '' : typeof p !== 'object' ? `<span class="big">${p}</span>` : V[p.t](p);
  /* Hình trong ô phương án: tối đa 3 vật một hàng; ô rộng khi có từ 3 vật hoặc khung 10 ô */
  const PO = (p) => P(p && (p.t === 'set' || p.t === 'mat') ? Object.assign({}, p, { t: 'set', c: 3 }) : p);
  const wide = (o) => o.some((p) => p && (((p.t === 'set' || p.t === 'mat') && p.n > 2) || p.t === 'ten' || p.t === 'ex' || p.t === 'bond')) ? ' wide' : o.length === 4 ? ' four' : '';
  /* Chữ song ngữ: Mức 1 chỉ tiếng Việt; Mức 2 thêm dòng tiếng Anh */
  const T = (t) => !t ? '' : typeof t === 'string' ? t : t[0] + (lv === 2 && t[1] ? `<span class="en" lang="en">${t[1]}</span>` : '');

  /* ---------- Giọng đọc của thiết bị ---------- */
  const tts = window.speechSynthesis; let turn = 0;
  if (tts) try { tts.getVoices(); } catch (e) { /* bỏ qua */ }
  const plain = (s) => String(s).replace(/<[^>]+>/g, ' ');
  function say(text, lang) {
    const k = ++turn, miss = () => msg(lang === 'vi' ? 'Máy này chưa có giọng đọc tiếng Việt.' : 'Máy này chưa có giọng đọc tiếng Anh.');
    if (!tts) return miss();
    const vs = tts.getVoices(), v = vs.find((x) => x.lang.replace('_', '-').toLowerCase().startsWith(lang === 'vi' ? 'vi' : 'en-us')) || vs.find((x) => x.lang.toLowerCase().startsWith(lang));
    if (vs.length && !v) return miss();
    let on = 0; setTimeout(() => { if (k === turn && !on) miss(); }, 2600);
    try { tts.cancel(); const u = new SpeechSynthesisUtterance(plain(text)); u.lang = lang === 'vi' ? 'vi-VN' : 'en-US'; if (v) u.voice = v; u.rate = .85; u.onstart = () => { on = 1; }; tts.speak(u); } catch (e) { miss(); }
  }
  const EAR = '<svg viewBox="0 0 24 24" fill="none" stroke="#046b4d" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9z" fill="#0f7a55"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>';

  /* ---------- Khung chung của một hoạt động ---------- */
  let card;
  function msg(t, k) { const m = $('.say', card); if (m) { m.className = 'say ' + (k || ''); m.innerHTML = t || ''; fit(); } }
  function show(q, mid, btns, dots) {
    turn++; if (tts) try { tts.cancel(); } catch (e) { /* bỏ qua */ }
    card.innerHTML = (q ? `<div class="ask"><div>${T(q)}</div><div class="ears"><button class="ear" data-ear="vi" aria-label="Nghe tiếng Việt">${EAR}${lv === 2 ? 'Việt' : ''}</button>${lv === 2 && q[1] ? `<button class="ear" data-ear="en" aria-label="Nghe tiếng Anh">${EAR}Anh</button>` : ''}</div></div>` : '') +
      (dots ? `<div class="dots" aria-label="Câu ${dots[0] + 1} trong ${dots[1]}">${seq(dots[1]).map((i) => `<i class="${i < dots[0] ? 'did' : i === dots[0] ? 'on' : ''}"></i>`).join('')}</div>` : '') +
      `<div class="mid">${mid}</div><p class="say" aria-live="polite"></p><div class="acts">${btns || ''}</div>`;
    $$('[data-ear]', card).forEach((b) => { b.onclick = () => say(b.dataset.ear === 'vi' ? q[0] : q[1], b.dataset.ear); });
    fit();
  }
  const btn = (label, fn, cls) => { const b = document.createElement('button'); b.className = cls || 'go'; b.innerHTML = label; b.onclick = fn; $('.acts', card).appendChild(b); fit(); return b; };
  const GOOD = [['Đúng rồi!', 'Correct!'], ['Giỏi quá!', 'Well done!'], ['Chính xác!', 'That is right!']];
  const praise = (more) => { const g = pick(GOOD); msg(g[0] + (more ? ' ' + more : '') + (lv === 2 ? ` <span class="en" lang="en">${g[1]}</span>` : ''), 'ok'); };
  function fit() { try { const f = window.frameElement; if (f && f.contentDocument === document) f.style.height = Math.ceil(body.getBoundingClientRect().height) + 8 + 'px'; } catch (e) { /* mở riêng hoặc khác nguồn */ } }
  window.addEventListener('resize', fit); window.mbFit = fit; window.addEventListener('load', fit);
  body.addEventListener('load', fit, true);

  const NVI = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín', 'mười'], NEN = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
  const word = (n) => T([NVI[n], NEN[n]]);
  /* Chạy lần lượt nhiều lượt của một hoạt động */
  const rounds = (list, fn, end) => { let i = 0; const go = () => i < list.length ? fn(list[i], () => { i++; go(); }, [i, list.length]) : end(); go(); };

  /* Báo hoàn thành và gửi kết quả cho thầy cô (học sinh không thấy điểm) */
  function done(right, total) {
    try {
      const M = window.MathBridgeProgress;
      if (M && total) M.recordQuiz(D.id, { level: lv, right, total, done: total, title: D.title[0] });
      if (window.parent !== window) window.parent.postMessage({ type: 'mathbridge:lesson-complete', lessonId: D.id, lang: lv }, window.location.origin);
      else if (M) M.markComplete(D.id, lv);
    } catch (e) { /* mở riêng: bỏ qua */ }
  }
  const TESTED = D.steps.some((s) => s.a.some((a) => a.t === 'quiz' && !a.free));

  /* ---------- Các hoạt động ---------- */
  const A = {
    count: (a, end) => rounds(a.r, (r, next, d) => {
      let c = 0;
      show(r.q || ['Chạm từng vật để đếm.', 'Tap each one to count.'], `<span class="mat"><span class="set" style="--c:${cols(r.n, r.c)}">${seq(r.n).map(() => `<button class="ob tap" aria-label="Đếm vật này">${im(r.k)}<b class="tag"></b></button>`).join('')}</span></span><div class="big" aria-hidden="true">&nbsp;</div>`, '', d);
      const big = $('.mid>.big', card), fin = () => { big.innerHTML = `<span class="pop" style="display:inline-block">${r.n}</span>`; msg(r.n ? T(r.t) : T(['Không có vật nào: số 0.', 'There are none: zero.']), 'ok'); btn('Tiếp tục', next); };
      if (!r.n) return fin();
      $$('.ob', card).forEach((o) => { o.onclick = () => { const t = $('.tag', o); if (t.textContent) return; t.textContent = ++c; o.classList.add('pop'); big.textContent = c; if (c === r.n) fin(); }; });
    }, end),

    add: (a, end) => rounds(a.r, (r, next, d) => {
      let c = 0;
      show(r.q, `<div class="duo"><span class="mat" id="ma">${V.set({ k: r.k, n: r.a, c: 3 })}</span><span class="mat b" id="mb"><span class="set" style="--c:${cols(r.b, 3)}">${seq(r.b).map(() => `<button class="ob tap" aria-label="Thêm vào">${im(r.k)}</button>`).join('')}</span></span></div><div id="eq">${ex(`${r.a} + ? = ?`)}</div>`, '', d);
      msg(T(r.b ? ['Chạm các vật ở khay cam để gộp vào khay xanh.', 'Tap the orange tray to put them together.'] : ['Khay cam không có gì để thêm.', 'There is nothing to add.']));
      const fin = () => { $('#eq', card).innerHTML = ex(`${r.a} + ${r.b} = [${r.a + r.b}]`); msg(T([`${r.a} cộng ${r.b} bằng ${r.a + r.b}.`, `${r.a} plus ${r.b} equals ${r.a + r.b}.`]), 'ok'); btn('Tiếp tục', next); };
      if (!r.b) return fin();
      $$('#mb .ob', card).forEach((o) => { o.onclick = () => { c++; o.style.visibility = 'hidden'; $('#ma', card).innerHTML = V.set({ k: r.k, n: r.a + c, c: 5 > r.a + r.b ? 3 : 4 }); $('#ma .ob:last-child', card).classList.add('pop'); $('#eq', card).innerHTML = ex(`${r.a} + ${c} = ?`); if (c === r.b) { $('#mb', card).style.display = 'none'; fin(); } else msg(T([`Đã thêm ${c}.`, `${c} added.`])); }; });
    }, end),

    sub: (a, end) => rounds(a.r, (r, next, d) => {
      let c = 0;
      show(r.q, `<span class="mat"><span class="set" style="--c:${cols(r.a, 5)}">${seq(r.a).map(() => `<button class="ob tap" aria-label="Bớt đi">${im(r.k)}</button>`).join('')}</span></span><div id="eq">${ex(`${r.a} - ? = ?`)}</div>`, '', d);
      msg(T(r.b ? [`Chạm để bớt đi ${r.b}.`, `Tap to take away ${r.b}.`] : ['Không bớt vật nào.', 'Take nothing away.']));
      const fin = () => { $('#eq', card).innerHTML = ex(`${r.a} - ${r.b} = [${r.a - r.b}]`); msg(T([`${r.a} trừ ${r.b} bằng ${r.a - r.b}.`, `${r.a} minus ${r.b} equals ${r.a - r.b}.`]), 'ok'); btn('Tiếp tục', next); };
      if (!r.b) return fin();
      $$('.ob', card).forEach((o) => { o.onclick = () => { if (c === r.b && !o.classList.contains('cut')) return; const on = o.classList.toggle('cut'); if (c === r.b) return o.classList.add('cut'); c += on ? 1 : -1; $('#eq', card).innerHTML = ex(`${r.a} - ${c} = ?`); if (c === r.b) fin(); }; });
    }, end),

    pair: (a, end) => rounds(a.r, (r, next, d) => {
      const m = Math.min(r.a, r.b); let l = 0;
      const draw = () => { $('.mid', card).innerHTML = `<span class="mat z">${V.cmp({ k: r.k, a: r.a, k2: r.k2, b: r.b, l: l < m ? l : null })}</span>`; };
      show(r.q, '', '', d); draw();
      const b = btn('Nối một đôi', () => { l++; draw(); if (l < m) return; b.remove(); msg(T(r.ask)); r.o.forEach((o, i) => btn(T(o), function () { if (i === r.x) { $$('.acts button', card).forEach((y) => y.remove()); praise(T(r.t)); btn('Tiếp tục', next); } else { this.classList.add('bad'); this.style.opacity = .4; msg(T(['Em nhìn xem bên nào còn thừa.', 'Which side has some left over?']), 'no'); } }, 'alt')); }, 'go');
    }, end),

    split: (a, end) => rounds(a.r, (r, next, d) => {
      const where = seq(r.n).map(() => 0), found = [], need = Math.min(3, r.n - 1);
      const draw = () => {
        const s = (w) => `<span class="mat ${w ? 'b' : ''}"><span class="set" style="--c:${cols(r.n, 3)};min-height:calc(var(--s)*${Math.ceil(r.n / 3)} + 8px)">${where.map((x, i) => x === w ? `<button class="ob tap" data-i="${i}" aria-label="Chuyển sang đĩa kia">${im(r.k)}</button>` : '').join('')}</span></span>`, b = where.filter((x) => x).length;
        $('.mid', card).innerHTML = `<div class="duo">${s(0)}${s(1)}</div>${V.bond({ n: r.n, a: r.n - b, b, w: 180 })}<div class="chips">${found.map((x) => `<span>${r.n} gồm ${x[0]} và ${x[1]}</span>`).join('')}</div>`;
        $$('.ob', card).forEach((o) => { o.onclick = () => { const i = +o.dataset.i; where[i] = 1 - where[i]; draw(); }; }); fit();
      };
      show(r.q, '', '', d); draw(); msg(T([`Tìm ${need} cách tách khác nhau.`, `Find ${need} different ways.`]));
      btn('Ghi cách này', () => { const b = where.filter((x) => x).length, k = [r.n - b, b]; if (!b || b === r.n) return msg('Mỗi đĩa có ít nhất 1 vật nhé.', 'no'); if (found.some((x) => x[0] === k[0])) return msg('Cách này em ghi rồi. Em chuyển thêm một vật nhé.', 'no'); found.push(k); draw(); msg(T([`${r.n} gồm ${k[0]} và ${k[1]}.`, `${k[0]} and ${k[1]} make ${r.n}.`]), 'ok'); if (found.length === need) { $('.acts', card).innerHTML = ''; btn('Tiếp tục', next); } });
    }, end),

    take: (a, end) => rounds(a.r, (r, next, d) => {
      let c = 0;
      show([`Chọn đủ ${r.n} ${r.w[0]}.`, `Choose ${r.n} ${r.n === 1 ? r.w[1] : r.w[2]}.`], `<span class="mat"><span class="set" style="--c:5">${seq(r.m || 10).map(() => `<button class="ob tap" aria-pressed="false" aria-label="${r.w[0]}">${im(r.k)}<b class="tag"></b></button>`).join('')}</span></span>`, '', d);
      const obs = $$('.ob', card), sel = [];
      obs.forEach((o) => { o.onclick = () => { const i = sel.indexOf(o); if (i >= 0) sel.splice(i, 1); else sel.push(o); obs.forEach((x) => { const j = sel.indexOf(x); $('.tag', x).textContent = j < 0 ? '' : j + 1; x.setAttribute('aria-pressed', j >= 0); }); c = sel.length; }; });
      const b = btn('Em chọn xong', () => { if (c === r.n) { b.remove(); praise(); btn('Tiếp tục', next); } else msg(T(c < r.n ? [`Em chọn ${c}, còn thiếu ${r.n - c}.`, `You need ${r.n - c} more.`] : [`Em chọn ${c}, thừa ${c - r.n}. Chạm lại để bỏ bớt.`, `That is ${c - r.n} too many.`]), 'no'); });
    }, end),

    slides: (a, end) => { let i = 0; const go = () => { const s = a.r[i]; show(s.q, P(s.p), '', a.r.length > 1 ? [i, a.r.length] : null); if (i) btn('Quay lại', () => { i--; go(); }, 'alt'); btn('Tiếp tục', () => { i++; i < a.r.length ? go() : end(); }); }; go(); },

    words: (a, end) => {
      const L = a.w, n = Math.min(a.n || 4, L.length), en = lv === 2;
      const learn = () => { let i = 0; const go = () => { const w = L[i]; show(en ? ['Nghe và nói theo.', 'Listen and repeat.'] : ['Em nghe rồi đọc to nhé.', ''], `<button class="flip" id="w">${P(w.p)}<span class="w">${en ? `<span class="en" lang="en">${w.w[1]}</span><small>${w.w[0]}</small>` : w.w[0]}</span></button>`, '', [i, L.length]); const s = () => say(en ? w.w[1] : w.w[0], en ? 'en' : 'vi'); $('#w', card).onclick = s; btn(`Nghe`, s, 'alt'); btn('Tiếp tục', () => { i++; i < L.length ? go() : (L.length > 2 ? test() : end()); }); }; go(); };
      const test = () => rounds(mix(L).slice(0, n), (w, next, d) => {
        const o = mix([w, ...mix(L.filter((x) => x !== w)).slice(0, 2)]); let shown = 0;
        show(['Nghe rồi chạm đúng hình.', 'Listen and tap the picture.'], `<button class="go" id="h">Nghe ${en ? 'tiếng Anh' : ''}</button><div class="opts${wide(o.map((x) => x.p))}">${o.map((x, i) => `<button class="opt" data-i="${i}" aria-label="Hình ${i + 1}">${PO(x.p)}</button>`).join('')}</div>`, '', d);
        const s = () => say(en ? w.w[1] : w.w[0], en ? 'en' : 'vi'); $('#h', card).onclick = s;
        btn('Hiện chữ', function () { shown = 1; msg(en ? w.w[1] : w.w[0]); this.remove(); }, 'alt');
        $$('.opt', card).forEach((b) => { b.onclick = () => { if (o[b.dataset.i] === w) { b.classList.add('good'); $$('.opt', card).forEach((x) => { x.onclick = null; }); $('.acts', card).innerHTML = ''; msg(en ? `${w.w[1]}: ${w.w[0]}` : w.w[0], 'ok'); btn('Tiếp tục', next); } else { b.classList.add('bad'); msg(shown ? 'Em đọc lại chữ nhé.' : 'Em nghe lại nhé.', 'no'); } }; });
      }, end);
      learn();
    },

    write: (a, end) => {
      const G = { 0: ['M30 8C8 8 8 92 30 92S52 8 30 8'], 1: ['M12 34L34 8', 'M34 8V92'], 2: ['M11 28C14 2 50 2 48 30C46 52 22 70 10 92', 'M10 92H52'], 3: ['M12 8H46', 'M46 8L28 42', 'M28 42C60 42 58 92 30 92C18 92 11 86 9 76'], 4: ['M34 8L8 66', 'M8 66H54', 'M39 42V92'], 5: ['M16 8H48', 'M16 8L13 44', 'M13 44C30 34 53 42 50 68C48 94 18 98 9 80'], 6: ['M45 13C20 10 10 44 10 64C10 100 50 100 50 68C50 42 14 42 10.500 62'], 7: ['M9 8H50', 'M50 8L25 92', 'M18 50H47'], 8: ['M30 48C8 42 8 8 30 8C52 8 52 42 30 48C4 54 4 92 30 92C56 92 56 54 30 48'], 9: ['M48 34C46 2 10 2 11 34C12 60 47 60 48 34', 'M48 34V64C48 90 22 98 12 82'] };
      let i = 0; const go = () => {
        const n = a.n[i], ds = String(n).split('');
        show([`Viết số ${n}.`, `Write the number ${n}.`], `<svg class="fig" width="${ds.length * 150 + 30}" viewBox="0 0 ${ds.length * 74 + 16} 116" role="img" aria-label="Cách viết số ${n}"><path d="M0 14h400M0 37h400M0 60h400M0 83h400M0 108h400" stroke="#c7dcf5" stroke-width="1.500"/>${ds.map((c, k) => `<g transform="translate(${14 + k * 74} 11)">${G[c].map((p) => `<path d="${p}" fill="none" stroke="#dfe9e4" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}${G[c].map((p) => `<path class="draw" d="${p}"/>`).join('')}</g>`).join('')}</svg>`, '', [i, a.n.length]);
        const paths = $$('.draw', card), play = () => { let t = 0; paths.forEach((p) => { const L = p.getTotalLength(), ms = Math.max(350, L * 9); p.style.strokeDasharray = L; p.getAnimations && p.getAnimations().forEach((x) => x.cancel()); p.style.strokeDashoffset = 0; if (p.animate) p.animate([{ strokeDashoffset: L }, { strokeDashoffset: 0 }], { duration: ms, delay: t, fill: 'backwards', easing: 'linear' }); t += ms + 220; }); };
        play(); msg(T(['Em nhìn nét viết, rồi viết vào vở.', 'Watch, then write it in your notebook.'])); btn('Xem lại', play, 'alt'); btn('Em viết xong rồi', () => { i++; i < a.n.length ? go() : end(); });
      }; go();
    },

    make: (a, end) => rounds(seq(a.times || 4), (_, next, d) => {
      const n = a.lo + rnd(a.hi - a.lo + 1), x = 1 + rnd(n - 1), o = [x, n - x]; while (o.length < 4) { const y = 1 + rnd(Math.min(6, n)); if (o.filter((z) => z === y).length < 2) o.push(y); }
      const L = mix(o); let sel = [];
      const draw = () => {
        const t = sel.reduce((s, i) => s + L[i], 0), two = sel.length === 2, ok = two && t === n;
        $('.mid', card).innerHTML = `<div class="opts wide">${L.map((v, i) => `<button class="opt${ok && sel.includes(i) ? ' good' : ''}" data-i="${i}" aria-pressed="${sel.includes(i)}" aria-label="Đĩa có ${v}" style="min-height:104px">${V.set({ k: a.k, n: v, c: 3 })}</button>`).join('')}</div>${two && t <= 10 ? V.ten({ a: L[sel[0]], b: L[sel[1]] }) : ''}`;
        $('.acts', card).innerHTML = '';
        if (ok) { praise(`${L[sel[0]]} ${a.plus ? '+' : 'và'} ${L[sel[1]]} ${a.plus ? '=' : 'được'} ${n}.`); btn('Tiếp tục', next); return; }
        if (two) msg(T(t > n ? [`Được ${t}, thừa ${t - n}. Em đổi một đĩa nhé.`, `That makes ${t}. Too many.`] : [`Được ${t}, thiếu ${n - t}. Em đổi một đĩa nhé.`, `That makes ${t}. Not enough.`]), 'no'); else msg(sel.length ? T(['Chọn thêm 1 đĩa nữa.', 'Choose one more plate.']) : '');
        $$('.opt', card).forEach((b) => { b.onclick = () => { const i = +b.dataset.i; if (sel.includes(i)) sel = sel.filter((y) => y !== i); else if (sel.length < 2) sel.push(i); else sel = [sel[1], i]; draw(); }; }); fit();
      };
      show([`Chọn 2 đĩa để có đủ ${n}.`, `Choose 2 plates to make ${n}.`], '', '', d); draw();
    }, end),

    match: (a, end) => rounds(seq(a.sets ? a.sets.length : a.times || 2), (t, next, d) => {
      const S = mix(a.sets ? a.sets[t] : a.p).slice(0, a.n || 3), R = mix(seq(S.length)); let cur = null, left = S.length;
      show(a.q || ['Ghép hai thẻ giống nhau về số.', 'Match the cards.'], `<div class="cols"><div>${S.map((p, i) => `<button class="opt" data-l="${i}" aria-label="Thẻ trái ${i + 1}">${PO(p[0])}</button>`).join('')}</div><div>${R.map((i) => `<button class="opt" data-r="${i}" aria-label="Thẻ phải">${PO(S[i][1])}</button>`).join('')}</div></div>`, '', d);
      msg(T(['Chạm một thẻ bên trái, rồi thẻ bên phải.', 'Tap a card on the left, then one on the right.']));
      $$('[data-l]', card).forEach((b) => { b.onclick = () => { if (b.classList.contains('good')) return; $$('[data-l]', card).forEach((x) => x.setAttribute('aria-pressed', x === b)); cur = b; }; });
      $$('[data-r]', card).forEach((b) => { b.onclick = () => { if (b.classList.contains('good')) return; if (!cur) return msg('Em chọn thẻ bên trái trước nhé.', 'no'); if (cur.dataset.l === b.dataset.r) { [cur, b].forEach((x) => { x.classList.add('good'); x.setAttribute('aria-pressed', 'false'); }); cur = null; if (--left) msg('Đúng rồi! Em ghép tiếp nhé.', 'ok'); else { praise(); btn('Tiếp tục', next); } } else msg('Hai thẻ này chưa khớp. Em thử thẻ khác nhé.', 'no'); }; });
    }, end),

    flash: (a, end) => {
      const box = get(BOX, {}), all = a.c, Q = seq(all.length), miss = [], day = Math.floor(Date.now() / 864e5), WAIT = [1, 3, 7];
      const go = () => {
        if (!Q.length) { put(BOX, box); return end(); }
        const i = Q[0], c = all[i], key = c.id || D.id + ':' + i; let up = 0;
        const draw = () => {
          show(c.q, `<button class="flip${up ? ' back' : ''}" aria-label="${up ? 'Mặt sau' : 'Lật thẻ'}">${up ? (c.b ? P(c.b) : '') + (c.w ? `<span class="w">${lv === 2 && c.w[1] ? `<span class="en" lang="en">${c.w[1]}</span><small>${c.w[0]}</small>` : c.w[0]}</span>` : '') : P(c.f)}</button>`, '', [all.length - new Set(Q).size, all.length]);
          $('.flip', card).onclick = () => { up = 1 - up; draw(); };
          msg(up ? T(['Em có nói đúng không?', 'Were you right?']) : T(['Em nói đáp án rồi chạm thẻ để lật.', 'Say the answer, then tap the card.']));
          if (!up) return;
          const mark = (ok) => { Q.shift(); if (ok) { if (!miss.includes(i)) { const o = box[key] || { b: -1, d: 0 }; if (o.d <= day) box[key] = { b: Math.min(2, o.b + 1), d: day + WAIT[Math.min(2, o.b + 1)] }; } } else { box[key] = { b: 0, d: day + 1 }; miss.push(i); Q.push(i); } go(); };
          if (lv === 2 && c.w && c.w[1]) btn('Nghe', () => say(c.w[1], 'en'), 'alt');
          btn('Chưa nhớ', () => mark(0), 'alt'); btn('Em nhớ rồi', () => mark(1));
        }; draw();
      }; go();
    },

    quiz: (a, end) => {
      const S = (a.s[lv] || a.s[1]).map(pick); let first = 0;
      rounds(S, (q, next, d) => {
        let tries = 0; const last = d[0] === d[1] - 1; window.KID.q = q;
        const good = () => { if (!tries) first++; praise(q.r ? T(q.r) : ''); btn(last ? 'Xong' : 'Câu tiếp theo', next); };
        const hint = (vi) => { msg(T(vi || q.h || ['Em nhìn kĩ lại nhé.', 'Look again.']), 'no'); if (q.hp) { const h = $('#hp', card); h.innerHTML = P(q.hp); } fit(); };
        const name = q.q;
        if (q.k === 'pick') {
          const txt = q.o.every((o) => typeof o === 'string' || Array.isArray(o)), long = txt && q.o.some((o) => (Array.isArray(o) ? o[0] : o).length > 3);
          show(name, `${P(q.p)}<div id="hp"></div><div class="opts${long ? ' wide' : wide(q.o)}"${q.wd ? ' style="grid-template-columns:1fr"' : ''}>${q.o.map((o, i) => `<button class="opt${long ? ' t' : ''}" data-i="${i}" aria-label="Phương án ${i + 1}">${Array.isArray(o) ? `<span>${T(o)}</span>` : typeof o === 'object' ? PO(o) : String(o).replace('<', '&lt;')}</button>`).join('')}</div>`, '', d);
          $$('.opt', card).forEach((b) => { b.onclick = () => { const i = +b.dataset.i, all = $$('.opt', card), stop = () => all.forEach((x) => { x.onclick = null; }); if (i === q.a) { b.classList.add('good'); stop(); good(); } else { tries++; b.classList.add('bad'); b.onclick = null; if (tries < 2) hint(); else { stop(); all[q.a].classList.add('good'); hint(['Đáp án là ô màu xanh.', 'The green one is the answer.']); btn(last ? 'Xong' : 'Câu tiếp theo', next); } } }; });
        } else if (q.k === 'pad') {
          show(name, `${P(q.p)}<div id="hp"></div><div class="pad">${seq(q.m || 11).map((i) => `<button data-n="${i}">${i}</button>`).join('')}</div>`, '', d);
          $$('.pad button', card).forEach((b) => { b.onclick = () => { const n = +b.dataset.n, stop = () => $$('.pad button', card).forEach((x) => { x.onclick = null; }), box = $('.ex q', card); if (n === q.a) { b.classList.add('good'); if (box) { box.textContent = n; box.className = 'f'; } stop(); good(); } else { tries++; b.style.opacity = .35; b.onclick = null; if (tries < 2) hint(); else { stop(); $(`.pad [data-n="${q.a}"]`, card).classList.add('good'); hint([`Đáp án là ${q.a}.`, `The answer is ${q.a}.`]); btn(last ? 'Xong' : 'Câu tiếp theo', next); } } }; });
        } else if (q.k === 'multi') {
          show(name, `<div class="opts">${q.o.map((o, i) => `<button class="opt" data-i="${i}" aria-pressed="false" aria-label="Hình ${i + 1}">${P(o)}</button>`).join('')}</div>`, '', d);
          const all = $$('.opt', card); all.forEach((b) => { b.onclick = () => b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); });
          const b = btn('Em chọn xong', () => { const s = all.filter((x) => x.getAttribute('aria-pressed') === 'true').map((x) => +x.dataset.i), wrong = s.filter((i) => !q.a.includes(i)).length, lack = q.a.filter((i) => !s.includes(i)).length; const fin = () => { b.remove(); all.forEach((x) => { x.onclick = null; x.setAttribute('aria-pressed', 'false'); if (q.a.includes(+x.dataset.i)) x.classList.add('good'); }); }; if (!wrong && !lack) { fin(); good(); } else { tries++; if (tries < 2) hint(wrong ? null : [`Còn thiếu ${lack} hình nữa.`, `Find ${lack} more.`]); else { fin(); hint(['Các hình đúng có màu xanh.', 'The green ones are right.']); btn(last ? 'Xong' : 'Câu tiếp theo', next); } } });
        } else if (q.k === 'order') {
          const want = [...q.o].sort((x, y) => q.dn ? y - x : x - y); let c = 0;
          show(name, `<div class="ex" id="ln">${want.map(() => '<q>&nbsp;</q>').join('')}</div><div class="opts">${q.o.map((n) => `<button class="opt" data-n="${n}">${n}</button>`).join('')}</div>`, '', d);
          $$('.opt', card).forEach((b) => { b.onclick = () => { if (+b.dataset.n === want[c]) { $$('#ln q', card)[c].textContent = want[c]; $$('#ln q', card)[c].className = 'f'; b.classList.add('used'); b.onclick = null; if (++c === want.length) good(); else msg(''); } else { tries++; hint(q.dn ? ['Em tìm số lớn nhất trong các số còn lại.', 'Find the greatest number left.'] : ['Em tìm số bé nhất trong các số còn lại.', 'Find the least number left.']); } }; });
        }
      }, () => { if (a.free) return end(); done(first, S.length); end(); });
    },

    home: (a, end) => { show(a.q, P(a.p) + (a.s ? `<p class="txt" style="font-weight:500">${T(a.s)}</p>` : ''), ''); btn('Em sẽ làm', end); }
  };

  /* ---------- Điều hướng các bước ---------- */
  const ICON = { warm: 'sun', see: 'magnifying-glass-tilted-left', name: 'speech-balloon', play: 'puzzle-piece', test: 'pencil', home: 'house', note: 'star', card: 'books' };
  function head() {
    body.setAttribute('data-level', lv);
    $('#lv', root).innerHTML = [1, 2].map((i) => `<button data-level="${i}" aria-pressed="${i === lv}">Mức ${i}</button>`).join('');
    $$('#lv button', root).forEach((b) => { b.onclick = () => { lv = +b.dataset.level; try { localStorage.setItem(KEY, 'level' + lv); } catch (e) { /* bỏ qua */ } head(); open(st.step); }; });
    $('#steps', root).innerHTML = D.steps.map((s, i) => `<button class="${i === st.step ? 'on' : ''} ${st.did.includes(i) ? 'did' : ''}" data-s="${i}"${i === st.step ? ' aria-current="step"' : ''}><i>${im(ICON[s.k])}</i>${s.t[0]}</button>`).join('');
    $$('#steps button', root).forEach((b) => { b.onclick = () => open(+b.dataset.s); });
  }
  function open(i) { st.step = i; put(SAVE, st); act = 0; head(); next(++run); }
  function next(r) {
    if (r !== run) return;
    const s = D.steps[st.step];
    if (act < s.a.length) { const a = s.a[act++]; window.KID.act = a; return A[a.t](a, () => next(r)); }
    if (!st.did.includes(st.step)) st.did.push(st.step);
    if (st.step < D.steps.length - 1) return open(st.step + 1);
    put(SAVE, st); head(); const all = st.did.length === D.steps.length; if (all && !TESTED) done(0, 0);
    card.innerHTML = `<div class="mid"><div class="end">${im(all ? 'glowing-star' : 'star')}<p class="txt">${T(all ? ['Em đã học xong bài này!', 'You finished this lesson!'] : ['Em còn bước chưa làm.', 'Some steps are left.'])}</p><p class="txt" style="font-weight:500">${T(D.can)}</p></div></div><p class="say"></p><div class="acts"></div>`;
    btn(all ? 'Học lại từ đầu' : 'Làm bước còn lại', () => open(all ? 0 : seq(D.steps.length).find((k) => !st.did.includes(k))), all ? 'alt' : 'go');
  }
  root.innerHTML = `<div class="kk-top"><div><h1><span class="vi">${D.title[0]}</span><span class="en" lang="en">${D.title[1]}</span></h1><p class="kk-sub">Lớp ${D.grade} · ${window.parent === window ? 'Bài ' + D.no : D.topic[0]}</p></div><div class="kk-lv" id="lv" role="group" aria-label="Mức ngôn ngữ"></div></div><nav class="kk-steps" id="steps" aria-label="Các bước"></nav><section class="kk-card" id="card"></section>`;
  card = $('#card'); window.KID = { D, P, open, pics: V };
  open(st.step);
})();
