(function () {
  'use strict';
  const P = window.MathBridgeProgress;
  const A = window.MathBridgeAccount;
  const $ = (s) => document.querySelector(s);
  /* Ba cấp học. Bài học khai báo grade là số từ 1 đến 12 trong lessons.json. */
  let STAGES = [
    { id: 'th', name: 'Tiểu học', range: 'Lớp 1 – Lớp 5', grades: [1, 2, 3, 4, 5], color: 'mint', hidden: true,
      desc: 'Làm quen số, phép tính và hình học đầu tiên, cùng những từ Toán tiếng Anh đơn giản.' },
    { id: 'thcs', name: 'Trung học cơ sở', range: 'Lớp 6 – Lớp 9', grades: [6, 7, 8, 9], color: 'blue', hidden: true,
      desc: 'Xây nền đại số, hình học và thống kê, chuẩn bị bước vào chương trình trung học phổ thông.' },
    { id: 'thpt', name: 'Trung học phổ thông', range: 'Lớp 10 – Lớp 12', grades: [10, 11, 12], color: 'lavender',
      desc: 'Hàm số, giải tích, vectơ, thống kê và xác suất, học song song tiếng Việt và tiếng Anh.' }
  ]; /* Bản dự phòng. Nguồn chính: "stages" trong config/model.json (nạp ở init). */
  let GRADES = [], COLOR = {};
  const stageOf = (g) => STAGES.find((st) => st.grades.indexOf(g) >= 0);
  let ALL_STAGES = [];
  const applyStages = (arr) => { ALL_STAGES = arr.filter((st) => !st.hidden); scopeGrades(); };   /* cấp học có "hidden": true (tạm khóa) không hiện trên web */
  /* 11/12/2026: học sinh đăng nhập chỉ thấy khối lớp của mình (lấy từ tên lớp, ví dụ 10A3 → Lớp 10); khách và giáo viên thấy tất cả */
  function myGrade() {
    const u = A && A.enabled && A.user(); if (!u || u.role !== 'hs') return 0;
    return +((String(u.lop || '').match(/^\s*(\d{1,2})/) || [])[1]) || 0;
  }
  function scopeGrades() {
    const g = myGrade(), st = g && ALL_STAGES.find((x) => x.grades.indexOf(g) >= 0);
    STAGES = st ? [Object.assign({}, st, { grades: [g], range: 'Lớp ' + g })] : ALL_STAGES;
    GRADES = STAGES.reduce((a, x) => a.concat(x.grades), []); COLOR = {}; GRADES.forEach((x) => { COLOR[x] = stageOf(x).color; });
  }
  applyStages(STAGES);
  const gradeOptions = (cur, all) => (all ? '<option value="">Tất cả</option>' : '') + STAGES.map((st) =>
    `<optgroup label="${st.name}">${st.grades.map((x) => `<option value="${x}"${x === cur ? ' selected' : ''}>Lớp ${x}</option>`).join('')}</optgroup>`).join('');
  const LEVEL = { Beginner: 'Cơ bản', Intermediate: 'Trung bình', Advanced: 'Nâng cao' };
  let lessons = [], vocab = [], vidx = {}, error = null, currentId = null;

  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmt = (iso) => { try { return new Date(iso).toLocaleString('vi-VN'); } catch (e) { return iso; } };
  const live = () => lessons.filter((l) => !l.locked && GRADES.indexOf(l.grade) >= 0);   // bài tạm khóa / cấp học tạm khóa không tính vào tiến độ, gợi ý, điều hướng
  const byGrade = (g) => live().filter((l) => l.grade === g);
  const byId = (id) => lessons.find((l) => l.id === id);

  function stats(g) {
    const list = Array.isArray(g) ? live().filter((l) => g.indexOf(l.grade) >= 0) : g ? byGrade(g) : live();
    const done = list.filter((l) => P.isComplete(l.id)).length;
    return { total: list.length, done, pct: list.length ? Math.round(done / list.length * 100) : 0 };
  }
  const bar = (p) => `<div class="bar" role="progressbar" aria-valuenow="${p}" aria-valuemin="0" aria-valuemax="100"><span style="width:${p}%"></span></div>`;
  const box = (t) => `<div class="empty">${t}</div>`;
  const link = (id) => { const l = byId(id); return l && l.locked ? esc(ttl(l)) + ' (tạm khóa)' : l ? `<a href="#/lesson/${encodeURIComponent(id)}">${esc(ttl(l))}</a>` : esc(id); };

  function go(path, params) {
    const q = new URLSearchParams();
    Object.keys(params || {}).forEach((k) => { if (params[k]) q.set(k, params[k]); });
    const s = q.toString();
    location.hash = '#' + path + (s ? '?' + s : '');
  }

  const ttl = (l) => (l.no ? 'Bài ' + l.no + '. ' : '') + l.title;   // số bài theo SGK
  const desc = (l) => String(l.description || '').replace(/^Bài\s*\d+\s*[–-]\s*/, '').replace(/^./, (c) => c.toUpperCase());   // mô tả không lặp lại "Bài N –"
  /* Điểm học tập: hoàn thành bài ở Mức 1/2/3 = 5/8/10 điểm (13/12/2026) */
  const LVP = [0, 5, 8, 10];
  function learnStats() {
    const c = P.get().completed || {}, n = [0, 0, 0, 0];
    Object.keys(c).forEach((id) => { if (byId(id)) n[Math.max(1, Math.min(3, +c[id].lv || 1))]++; });
    return { pts: n[1] * 5 + n[2] * 8 + n[3] * 10, n };
  }
  function lessonCard(l) {
    if (l.locked) return `<div class="card locked" aria-disabled="true">
      <span class="chips"><span class="chip">Lớp ${l.grade}</span><span class="chip lock">Tạm khóa</span></span>
      <h3>${esc(l.title)}</h3><p>${esc(l.lockNote || 'Bài này tạm thời chưa mở.')}</p>
      <small>${esc(l.category)}</small></div>`;
    const done = P.isComplete(l.id), dlv = done ? (P.get().completed[l.id].lv || 1) : 0;
    return `<a class="card ${COLOR[l.grade] || 'blue'}" href="#/lesson/${encodeURIComponent(l.id)}">
      <span class="chips"><span class="chip">Lớp ${l.grade}</span><span class="chip">${esc(LEVEL[l.level] || l.level)}</span>${done ? `<span class="chip ok">✓ Mức ${dlv} · +${LVP[dlv]} điểm</span>` : ''}</span>
      <h3>${esc(ttl(l))}</h3><p>${esc(desc(l))}</p>
      <small>${esc(l.category)} – ${esc(l.estimatedMinutes)} phút</small></a>`;
  }
  /* Câu ví dụ trong từ điển có công thức TeX: đổi sang chữ thường đọc được (trang Từ vựng không chạy MathJax) */
  const TEXS = { pm: '±', circ: '°', pi: 'π', cdot: '·', times: '×', le: '≤', leq: '≤', ge: '≥', geq: '≥', ne: '≠', neq: '≠', infty: '∞', in: '∈', notin: '∉',
    cup: '∪', cap: '∩', subset: '⊂', emptyset: '∅', varnothing: '∅', alpha: 'α', beta: 'β', Delta: 'Δ', perp: '⊥', parallel: '∥', Rightarrow: '⇒', Leftrightarrow: '⇔',
    forall: '∀', exists: '∃', approx: '≈', sim: '~', angle: '∠', mathbb: '', mathrm: '', text: '', left: '', right: '', quad: ' ', ',': ' ', ';': ' ' };
  function texPlain(t) {
    return String(t).replace(/\\\(|\\\)|\\\[|\\\]|\$/g, '')
      .replace(/\\d?frac\{([^{}]*)\}\{([^{}]*)\}/g, '($1)/($2)').replace(/\\sqrt\{([^{}]*)\}/g, '√($1)')
      .replace(/\\overrightarrow\{([^{}]*)\}/g, '$1→').replace(/\\(?:over)?line\{([^{}]*)\}/g, '$1')
      .replace(/\\([A-Za-z]+|[,;])/g, (m, k) => (k in TEXS ? TEXS[k] : k)).replace(/\^\{?°\}?/g, '°').replace(/[{}]/g, '').replace(/\s+/g, ' ').trim();
  }
  function vocabCard(v) {
    return `<div class="vcard"><div class="vhead"><b class="vterm">${esc(v.term)}</b><button class="vsay" type="button" data-action="say" data-say="${esc(v.term)}" aria-label="Nghe phát âm ${esc(v.term)}" title="Nghe phát âm">🔊</button></div>
      <div class="vvi">${esc(v.vi)}</div>${v.example ? `<div class="vex">${esc(texPlain(v.example))}</div>` : ''}</div>`;
  }
  function nextFor(g) {
    const todo = byGrade(g).filter((l) => !P.isComplete(l.id));
    const ok = (id) => { const q = byId(id); return !q || q.locked || P.isComplete(id); };   // bài tiên quyết tạm khóa coi như đã đạt
    return todo.find((l) => (l.prerequisites || []).every(ok)) || todo[0] || null;
  }

  /* ===== CÁC TRANG ===== */
  function home() {
    const A = window.MathBridgeArt || { back: '', hero: '', stage: {} };
    const cards = STAGES.map((st) => { const sx = stats(st.grades), has = live().filter((l) => st.grades.indexOf(l.grade) >= 0).length;
      const chips = st.grades.filter((g) => byGrade(g).length).map((g) => `<a class="gchip" href="#/courses?grade=${g}">Lớp ${g}</a>`).join('');   // lớp chưa có bài: không hiện
      return `<div class="card stage ${st.color}"><span class="stage-art">${A.stage[st.id] || ''}</span>
        <h3><a href="#/courses?stage=${st.id}">${st.name}</a></h3><p class="range">${st.range}</p><p>${st.desc}</p>
        <div class="gchips">${chips}</div>${has ? bar(sx.pct) + `<small>${sx.done}/${sx.total} bài đã hoàn thành</small>` : '<small>Đang biên soạn nội dung.</small>'}</div>`; }).join('');
    const all = stats();
    const DEMO = (byId('g10-vec-05') && !byId('g10-vec-05').locked) ? 'g10-vec-05' : ((live()[0] || {}).id || '');
    return `<div class="home"><div class="home-art" aria-hidden="true">${A.back}</div>${assignBox(true)}
    <section class="hero card yellow"><div class="hero-art" aria-hidden="true">${A.hero}</div><div class="hero-text">
      <h1 class="slogan">Toán và Tiếng Anh</h1>
      <p class="lead">Hiểu Toán bằng tiếng Việt, làm quen Toán bằng tiếng Anh!</p>
      <p class="steps-line">Học từng bước – Hiểu bản chất – Tự tin khám phá.</p>
      <div class="row"><a class="btn" href="#/dashboard">Vào học thôi</a><a class="btn ghost" href="#/courses">Xem các bài học</a></div></div></section>
    <section class="levels-intro" aria-labelledby="lvTitle"><h2 id="lvTitle">Học Toán theo ba mức ngôn ngữ</h2>
      <p class="muted">Mỗi bài học có ba cách trình bày trên cùng một trang. Em tự chọn mức phù hợp và đổi mức bằng một nút bấm; nội dung Toán giữ nguyên.</p>
      <div class="grid levels">
        <div class="card blue lv"><span class="lv-no">Mức 1</span><h3>Tiếng Việt</h3><p>Lời giảng bằng tiếng Việt, thuật ngữ tiếng Anh in đậm đi kèm.</p></div>
        <div class="card mint lv"><span class="lv-no">Mức 2</span><h3>Song ngữ</h3><p>Đọc bằng tiếng Anh; bấm 🌐 VI để xem bản dịch tiếng Việt của từng đoạn khi cần.</p></div>
        <div class="card lavender lv"><span class="lv-no">Mức 3</span><h3>English Only</h3><p>Toàn bộ bài học bằng tiếng Anh, sẵn sàng cho đề Toán tiếng Anh.</p></div></div>
      <div class="row"><a class="btn" href="#/lesson/${encodeURIComponent(DEMO)}">Xem thử một bài</a></div></section>
    <h2>Chọn cấp học của bạn</h2><div class="grid stages">${cards}</div>
    <h2>Phương pháp học</h2><div class="grid">
      <div class="card blue"><h3>Học thuật ngữ trước</h3><p>Làm quen từ khóa tiếng Anh cùng nghĩa tiếng Việt trước khi vào bài.</p></div>
      <div class="card mint"><h3>Lời giải hai thứ tiếng</h3><p>Mỗi câu luyện tập có đáp án và lời giải bằng tiếng Việt và tiếng Anh.</p></div>
      <div class="card lavender"><h3>Kiểm tra qua bài</h3><p>Đề 20 câu (Nhận biết – Thông hiểu – Vận dụng), đạt từ 70% mới qua bài; chưa đạt thì làm đề mới tương đương.</p></div></div>
    <h2>Lộ trình học</h2><ol class="steps"><li>Chọn cấp học, lớp và chủ đề.</li><li>Học từng bài theo thứ tự gợi ý.</li><li>Làm phần Luyện tập: mỗi câu xem ngay đáp án và lời giải.</li><li>Làm bài Kiểm tra qua bài: đạt từ 70% là hoàn thành bài học.</li></ol>
    <h2>Tiến độ của bạn</h2><div class="card lavender">${bar(all.pct)}<p>${all.done}/${all.total} bài đã hoàn thành (${all.pct}%). Lưu trên trình duyệt này.</p></div>${window.AppInstall ? window.AppInstall.home() : ''}</div>`;
  }

  function dashboard() {
    const d = P.get(); const g = GRADES.includes(d.grade) ? d.grade : 10; const s = stats(g);
    const recent = [], seen = {};
    d.history.forEach((h) => { if (h.type === 'view' && !seen[h.id] && byId(h.id) && !byId(h.id).locked && recent.length < 4) { seen[h.id] = 1; recent.push(byId(h.id)); } });
    const nx = nextFor(g);
    setTimeout(() => { rankBoxLoad(); if (window.CheckIn) window.CheckIn.boxUI(); }, 0);
    return `<h1>Tổng quan học tập</h1><div id="ciBox"></div>${assignBox(false)}<div id="rankBox"></div>
    <label class="field">Khối lớp đang học
      <select id="gradeSel">${gradeOptions(g)}</select></label>
    ${(() => { const L = learnStats(); return `<div class="grid lpgrid">
      <div class="card yellow lpcard"><small>⭐ Điểm học tập</small><div class="stat">${L.pts}</div>
        <p class="small lplv"><span>Mức 1: <b>${L.n[1]}</b> bài × 5</span><span>Mức 2: <b>${L.n[2]}</b> bài × 8</span><span>Mức 3: <b>${L.n[3]}</b> bài × 10</span></p>
        <p class="small muted">Hoàn thành bài (đạt Kiểm tra qua bài) ở mức ngôn ngữ cao hơn được nhiều điểm hơn; học lại ở mức cao hơn được cộng thêm phần chênh.</p></div>
      <div class="card mint"><small>Đã hoàn thành lớp ${g}</small><div class="stat">${s.done}<small>/${s.total}</small></div>${bar(s.pct)}<p class="small">${s.pct}% số bài</p></div></div>`; })()}
    <h2>Bài học gợi ý tiếp theo</h2>${nx ? `<div class="grid">${lessonCard(nx)}</div>` : box(s.total ? 'Bạn đã hoàn thành mọi bài của lớp này.' : 'Lớp này chưa có bài học.')}
    <h2>Bài học gần đây</h2>${recent.length ? `<div class="grid">${recent.map(lessonCard).join('')}</div>` : box('Bạn chưa mở bài học nào.')}
    <h2>Truy cập nhanh</h2><div class="row"><a class="btn" href="#/vocab">Từ vựng Toán học</a><a class="btn ghost" href="#/courses?grade=${g}">Danh sách bài lớp ${g}</a></div>`;
  }

  function courses(p) {
    const g = +p.get('grade') || 0, cat = p.get('category') || '', q = (p.get('q') || '').trim();
    const stg = g ? stageOf(g) : STAGES.find((st) => st.id === p.get('stage'));
    const inScope = (l) => (g ? l.grade === g : stg ? stg.grades.indexOf(l.grade) >= 0 : true);
    const cats = [...new Set(live().filter(inScope).map((l) => l.category))];
    const ql = q.toLowerCase();
    const list = live().filter((l) => inScope(l) && (!cat || l.category === cat) &&
      (!ql || [l.title, l.description, l.category, (l.tags || []).join(' ')].join(' ').toLowerCase().includes(ql)));
    let out = `<h1>Chương trình học</h1>
    <form id="filterForm" class="filters">
      <label class="field">Từ khóa<input type="search" name="q" value="${esc(q)}" placeholder="Tên bài, từ khóa…"></label>
      <label class="field">Cấp học<select name="stage"><option value="">Tất cả</option>${STAGES.map((st) => `<option value="${st.id}"${stg && st.id === stg.id ? ' selected' : ''}>${st.name}</option>`).join('')}</select></label>
      <label class="field">Khối lớp<select name="grade">${gradeOptions(g, true)}</select></label>
      <label class="field">Chủ đề<select name="category"><option value="">Tất cả</option>${cats.map((c) => `<option${c === cat ? ' selected' : ''}>${esc(c)}</option>`).join('')}</select></label>
      <button class="btn" type="submit">Lọc</button></form>`;
    if (!live().length) return out + box('Chưa có bài học nào trong lessons.json.');
    if (!list.length) return out + box(!q && !cat && (g || stg) ? `${g ? 'Lớp ' + g : stg.name} đang được biên soạn, chưa có bài học. <a href="#/courses">Xem tất cả bài học</a>.` : 'Không tìm thấy bài học phù hợp. Hãy thử từ khóa khác hoặc bỏ bớt bộ lọc.');
    STAGES.forEach((st) => {
      const sl = list.filter((l) => st.grades.indexOf(l.grade) >= 0); if (!sl.length) return;
      out += `<h2 class="stage-h">${st.name} <small>${st.range}</small></h2>`;
      st.grades.forEach((x) => {
        const gl = sl.filter((l) => l.grade === x); if (!gl.length) return;
        out += `<h3 class="grade-h">Toán lớp ${x}</h3>`;
        [...new Set(gl.map((l) => l.category))].forEach((c) => {
          out += `<h4 class="cat">${esc(c)}</h4><div class="grid">${gl.filter((l) => l.category === c).sort((x, y) => (x.locked ? 1 : 0) - (y.locked ? 1 : 0)).map(lessonCard).join('')}</div>`; });
      });
    });
    return out;
  }

  function lessonView(id) {
    const l = byId(id);
    if (!l || l.locked || GRADES.indexOf(l.grade) < 0) return `<h1>Không tìm thấy bài học</h1>${box(`Không có bài học "${esc(id)}". <a href="#/courses">Quay lại chương trình học</a>.`)}`;
    if (l.locked) return `<h1>${esc(l.title)}</h1>${box(`Bài này đang <b>tạm khóa</b>: ${esc(l.lockNote || '')}. <a href="#/courses?grade=${l.grade}">Quay lại danh sách bài</a>.`)}`;
    currentId = id;
    const sib = byGrade(l.grade), i = sib.indexOf(l), prev = sib[i - 1], next = sib[i + 1];
    const preL = (l.prerequisites || []).filter((id) => { const q = byId(id); return q && !q.locked; });
    const pre = preL.length ? `<p><b>Cần học trước:</b> ${preL.map(link).join(', ')}</p>` : '';
    /* 10/12/2026: tên bài, mức độ, thời gian đã có ngay đầu bài học (trong khung) nên ở đây chỉ giữ đường dẫn và bài cần học trước */
    /* 10/12/2026: bỏ đường dẫn phía trên; số bài (theo SGK) được ghi ngay vào tên bài trong khung – xem numberTitle() */
    return `${assignNoteFor(l.id)}${pre ? `<div class="pre-line">${pre}</div>` : ''}
    <div id="frameWrap"><iframe id="lessonFrame" src="${esc(l.path)}" title="${esc(l.title)}"></iframe></div>
    <div id="completeBox" class="row"></div>
    <div class="row pager">${prev ? `<a class="btn ghost" href="#/lesson/${encodeURIComponent(prev.id)}">Bài trước</a>` : ''}<a class="btn ghost" href="#/courses?grade=${l.grade}">Danh sách bài</a>${next ? `<a class="btn" href="#/lesson/${encodeURIComponent(next.id)}">Bài tiếp theo</a>` : ''}</div>`;
  }
  function completeUI() {
    const b = $('#completeBox'); if (!b || !currentId) return;
    const kid = (byId(currentId) || {}).grade <= 5;   // bài Tiểu học: hoàn thành khi làm xong phần Thử sức (js/kid-kit.js)
    if (kid) { b.innerHTML = P.isComplete(currentId) ? '<span class="chip ok big">✓ Em đã học xong bài này</span>' : '<small class="muted">Em làm xong phần <b>Thử sức</b> là hoàn thành bài.</small>'; return; }
    b.innerHTML = P.isComplete(currentId)
      ? '<span class="chip ok big">✓ Em đã qua bài này (Kiểm tra qua bài đạt từ 70%)</span>'
      : `<span class="chip">Chưa hoàn thành</span><small class="muted">Bài được ghi hoàn thành khi em đạt từ 70% bài <a href="#" data-action="gotest">Kiểm tra qua bài</a> ở cuối bài học.</small>`;
  }
  function afterLesson(l) {
    completeUI();
    const f = $('#lessonFrame');
    fetch(l.path, { method: 'HEAD' }).then((r) => {
      if (!r.ok) $('#frameWrap').innerHTML = box('Bài học này chưa có nội dung (không tìm thấy file ' + esc(l.path) + ').');
    }).catch(() => {});
    if (f) {
      f.addEventListener('load', () => numberTitle(f, l));
      try { if (f.contentDocument && f.contentDocument.readyState === 'complete' && f.contentDocument.querySelector('h1')) numberTitle(f, l); } catch (e) { /* bỏ qua */ }
    }
    if (f) f.addEventListener('load', () => {
      try { if (!f.style.height || f.style.height === '0px') f.style.height = (f.contentDocument.documentElement.scrollHeight + 8) + 'px'; } catch (e) { /* giữ chiều cao mặc định */ }
    });
  }

  /* Thêm "Bài n." (Mức 3: "Lesson n.") trước tên bài trong khung, n theo số bài SGK (config/model.json lessonNo) */
  function numberTitle(f, l) {
    try {
      const d = f.contentDocument, h = d && d.querySelector('h1');
      if (!h || !l.no || h.querySelector('.les-no')) return;
      const en = h.querySelector('.en'), vi = h.querySelector('.vi');
      const tag = (t) => { const s = d.createElement('span'); s.className = 'les-no'; s.textContent = t; return s; };
      if (en && vi) { en.insertBefore(tag('Lesson ' + l.no + '. '), en.firstChild); vi.insertBefore(tag('Bài ' + l.no + '. '), vi.firstChild); }
      else h.insertBefore(tag('Bài ' + l.no + '. '), h.firstChild);
      if (f.contentWindow.mbFit) f.contentWindow.mbFit();
    } catch (e) { /* bỏ qua */ }
  }

  /* ===== TỪ VỰNG (10/12/2026) =====
     Lọc theo lớp và theo bài (data/vocab-index.json do tools/vocab_index.py sinh), tìm kiếm, lọc theo chữ cái đầu,
     mỗi lần hiện 30 thẻ ("Xem thêm"), nút 🔊 đọc thuật ngữ bằng giọng tiếng Anh của trình duyệt. */
  const VPAGE = 30;
  function vocabView(p) {
    const q = (p.get('q') || '').trim(), ql = q.toLowerCase(), lid = p.get('lid') || '', letter = p.get('ch') || '';
    const gs = GRADES.filter((g) => byGrade(g).length);
    let g = p.get('g') || '';
    if (!g) { const pg = P.get().grade; g = String(gs.indexOf(pg) >= 0 ? pg : (gs[0] || '')); }
    /* 31/12/2026: "Tất cả" không gồm thuật ngữ chỉ thuộc cấp học đang tạm khóa (config/model.json "hidden") */
    const openG = ALL_STAGES.reduce((a, x) => a.concat(x.grades), []);
    const opened = (v) => { const ids = vidx[v.id] || []; if (ids.length) return ids.some((id) => { const l = byId(id); return l && openG.indexOf(l.grade) >= 0; }); const m = /^g(\d+)-/.exec(v.id); return !m || openG.indexOf(+m[1]) >= 0; };
    const inGrade = (v) => g === 'all' ? opened(v) : (vidx[v.id] || []).some((id) => { const l = byId(id); return l && String(l.grade) === g && !l.locked; });
    const inLesson = (v) => !lid || (vidx[v.id] || []).indexOf(lid) >= 0;
    const match = (v) => !ql || [v.term, v.vi, v.example].join(' ').toLowerCase().includes(ql);
    const base = vocab.filter((v) => inGrade(v) && inLesson(v) && match(v)).sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
    const first = (v) => (v.term.replace(/^(the|a|an)\s+/i, '').match(/[a-z]/i) || ['#'])[0].toUpperCase();
    const letters = [...new Set(base.map(first))].sort();
    const list = letter ? base.filter((v) => first(v) === letter) : base;
    const n = Math.max(1, +p.get('n') || 1), shown = list.slice(0, n * VPAGE);
    const ls = g === 'all' ? [] : byGrade(+g);
    const keep = (extra) => Object.assign({ g, lid, q, ch: letter }, extra);
    const url = (extra) => { const o = keep(extra), u = new URLSearchParams(); Object.keys(o).forEach((k) => { if (o[k]) u.set(k, o[k]); }); return '#/vocab?' + u.toString(); };
    return `<h1>Từ vựng Toán học</h1>
    <form id="vocabForm" class="filters vfilters">
      <label class="field"><span class="flab">Lớp</span><select name="g" aria-label="Lớp">${gs.map((x) => `<option value="${x}"${String(x) === g ? ' selected' : ''}>Lớp ${x}</option>`).join('')}<option value="all"${g === 'all' ? ' selected' : ''}>Tất cả</option></select></label>
      ${ls.length ? `<label class="field"><span class="flab">Bài</span><select name="lid" aria-label="Bài"><option value="">Cả lớp ${esc(g)}</option>${ls.map((l) => `<option value="${esc(l.id)}"${l.id === lid ? ' selected' : ''}>${esc(ttl(l))}</option>`).join('')}</select></label>` : ''}
      <div class="vsearch"><input type="search" name="q" value="${esc(q)}" placeholder="Tìm tiếng Anh hoặc tiếng Việt" aria-label="Tìm thuật ngữ"><button class="btn" type="submit">Tìm</button></div></form>
    ${letters.length > 1 ? `<nav class="az" aria-label="Lọc theo chữ cái đầu"><a href="${url({ ch: '' })}"${!letter ? ' aria-current="true"' : ''}>Tất cả</a>${letters.map((c) => `<a href="${url({ ch: c })}"${c === letter ? ' aria-current="true"' : ''}>${c}</a>`).join('')}</nav>` : ''}
    <p class="muted vcount">${list.length} thuật ngữ${shown.length < list.length ? ` · đang hiện ${shown.length}` : ''}</p>
    ${!vocab.length ? box('Chưa có dữ liệu trong data/vocab.json.') : list.length ? `<div class="vgrid">${shown.map(vocabCard).join('')}</div>` : box('Không tìm thấy thuật ngữ phù hợp.')}
    ${shown.length < list.length ? `<p class="vmore"><a class="btn ghost" href="${url({ n: n + 1 })}" data-keep-scroll>Xem thêm ${Math.min(VPAGE, list.length - shown.length)} thẻ</a></p>` : ''}`;
  }
  function say(t) {
    try {
      const sp = window.speechSynthesis; if (!sp) return;
      sp.cancel(); const u = new SpeechSynthesisUtterance(t.replace(/\(.*?\)/g, '').replace(/\//g, ', ')); u.lang = 'en-US'; u.rate = 0.9;
      const en = sp.getVoices().find((v) => /^en(-|_)US/i.test(v.lang)) || sp.getVoices().find((v) => /^en/i.test(v.lang)); if (en) u.voice = en;
      sp.speak(u);
    } catch (e) { /* trình duyệt không hỗ trợ đọc */ }
  }

  function progressView() {
    const d = P.get(), done = Object.keys(d.completed).map(byId).filter(Boolean);
    const topics = [...new Set(done.map((l) => `Lớp ${l.grade} – ${l.category}`))];
    const seen = [...new Set(d.history.filter((h) => h.type === 'view').map((h) => h.id))].filter(byId).length;
    return `<h1>Tiến độ học tập</h1>
    ${A.user() ? `<div class="note">Tiến độ đang lưu vào tài khoản <b>${esc(A.user().tk)}</b> (${esc(A.user().ten)}, lớp ${esc(A.user().lop)}). Đăng nhập ở máy khác sẽ thấy cùng tiến độ.${A.status ? ' ' + esc(A.status) : ''}${A.pending() ? ` Còn ${A.pending()} hoạt động chờ gửi.` : ''}</div>`
      : `<div class="note">Bạn chưa đăng nhập: tiến độ chỉ lưu trên trình duyệt của thiết bị này.${A.enabled ? ' <a href="#/login">Đăng nhập</a> để lưu theo tài khoản và học tiếp trên máy khác.' : ''}</div>`}
    <div class="grid"><div class="card blue"><small>Số bài đã học (đã mở)</small><div class="stat">${seen}</div></div>
      <div class="card mint"><small>Số bài đã hoàn thành</small><div class="stat">${done.length}</div></div></div>
    <h2>Hoàn thành theo cấp học</h2><div class="grid">${STAGES.map((st) => { const s = stats(st.grades), gs = st.grades.filter((g) => byGrade(g).length).map((g) => { const t = stats(g); return `Lớp ${g}: ${t.done}/${t.total}`; }).join(' · ');
      return `<div class="card ${st.color}"><h3>${st.name}</h3><p class="range">${st.range}</p>${bar(s.pct)}<small>${s.total ? `${s.done}/${s.total} (${s.pct}%)` : 'Đang biên soạn'}</small>${gs ? `<p><small>${gs}</small></p>` : ''}</div>`; }).join('')}</div>
    <h2>Chủ đề đã học</h2>${topics.length ? `<p class="chips">${topics.map((t) => `<span class="chip">${esc(t)}</span>`).join('')}</p>` : box('Chưa có chủ đề nào hoàn thành.')}
    ${quizTable(d)}
    <h2>Lịch sử học tập</h2>${d.history.length ? `<ul class="hist">${d.history.slice(0, 20).map((h) => `<li>${fmt(h.at)} – ${h.type === 'complete' ? 'Hoàn thành' : 'Đã mở'}: ${link(h.id)}</li>`).join('')}</ul>` : box('Chưa có lịch sử.')}
    ${A.user() ? '' : '<p><button class="btn ghost" data-action="reset">Xóa toàn bộ tiến độ</button></p>'}`;
  }
  function quizTable(d) {
    const rows = Object.keys(d.quiz || {}).map((k) => d.quiz[k]).sort((a, b) => (a.lastAt < b.lastAt ? 1 : -1));
    if (!rows.length) return '';
    return `<h2>Kết quả luyện tập</h2><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Bài</th><th>Mức</th><th>Số lần nộp</th><th>Lần gần nhất</th><th>Cao nhất</th></tr></thead><tbody>${rows.map((q) =>
      `<tr><td>${link(q.id)}</td><td>Mức ${esc(q.level)}</td><td>${q.attempts}</td><td>${q.last}%</td><td>${q.best}%</td></tr>`).join('')}</tbody></table></div>`;
  }
  function loginView() {
    if (!A.enabled) return `<h1>Đăng nhập</h1>${box('Website chưa bật chức năng đăng nhập.')}`;
    const u = A.user();
    if (u) return `<h1>Tài khoản</h1><div class="card mint acct-card"><h3>${esc(u.ten)}</h3><p>${A.isTeacher() ? 'Giáo viên' + (u.lops && u.lops.length ? ' · Lớp: ' + esc(u.lops.join(', ')) : '') : 'Lớp ' + esc(u.lop)} · Tên đăng nhập: <b>${esc(u.tk)}</b></p>
      <p class="muted">${esc(A.isTeacher() ? 'Tài khoản giáo viên: giao bài và xem bảng điểm các lớp được giao.' : (A.status || 'Tiến độ học của bạn được lưu vào tài khoản.'))}</p>
      <div class="row">${A.isTeacher() ? '<a class="btn" href="#/teacher">Trang giáo viên</a>' : '<a class="btn" href="#/dashboard">Vào học</a><a class="btn ghost" href="#/progress">Xem tiến độ</a>'}<button class="btn ghost" data-action="logout">Đăng xuất</button></div></div>
      <form id="passForm" class="card login-card pass-card" autocomplete="off">
        <h2>Đổi mật khẩu</h2>
        <input type="text" name="username" value="${esc(u.tk)}" autocomplete="username" hidden>
        <label class="field">Mật khẩu hiện tại<input name="old" type="password" required autocomplete="current-password"></label>
        <label class="field">Mật khẩu mới<input name="new1" type="password" required minlength="6" maxlength="30" autocomplete="new-password" placeholder="Từ 6 đến 30 kí tự, không có dấu cách"></label>
        <label class="field">Nhập lại mật khẩu mới<input name="new2" type="password" required minlength="6" maxlength="30" autocomplete="new-password"></label>
        <p id="passMsg" class="err" role="alert"></p>
        <button class="btn" type="submit">Đổi mật khẩu</button>
        <p class="muted"><small>Quên mật khẩu hiện tại, hãy hỏi giáo viên để được cấp lại.</small></p>
      </form>`;
    return `<h1>Đăng nhập</h1>
    <form id="loginForm" class="card login-card" autocomplete="on">
      <label class="field">Tên đăng nhập<input name="user" required autocomplete="username" autocapitalize="none" spellcheck="false" placeholder="Tên đăng nhập do giáo viên cấp"></label>
      <label class="field">Mật khẩu<input name="pass" type="password" required autocomplete="current-password" placeholder="Mật khẩu do giáo viên cấp"></label>
      <p id="loginMsg" class="err" role="alert"></p>
      <button class="btn" type="submit">Đăng nhập</button>
      <p class="muted"><small>Tài khoản do giáo viên cấp. Quên mật khẩu, hãy hỏi giáo viên. Trên máy dùng chung, nhớ bấm Đăng xuất khi học xong.</small></p>
    </form>`;
  }
  /* ===== MÀN HÌNH CHÀO (bước đầu tiên khi vào trang) =====
     Chưa đăng nhập và chưa chọn "Học với tư cách khách" trong phiên này thì hiện màn hình chọn.
     Lựa chọn khách lưu ở sessionStorage: đóng trình duyệt rồi mở lại sẽ được hỏi lại (hợp với máy dùng chung). */
  const GUEST = 'mathbridge_guest';
  function isGuest() { try { return sessionStorage.getItem(GUEST) === '1'; } catch (e) { return true; } }
  function setGuest(on) { try { if (on) sessionStorage.setItem(GUEST, '1'); else sessionStorage.removeItem(GUEST); } catch (e) { /* bị chặn: bỏ qua */ } }
  function needGate() { return A.enabled && !A.user() && !isGuest(); }   // 10/12/2026: giữ màn hình chọn, làm gọn còn một khung
  function gateView() {
    return `<section class="gate" aria-labelledby="gateTitle">
      <div class="gate-box">
        <div class="gate-brand" id="gateTitle">TOÁN VÀ TIẾNG ANH<small>Toán thật dễ, Tiếng Anh thật hay</small></div>
        <form id="loginForm" class="gate-login" autocomplete="on">
          <input name="user" required autocomplete="username" autocapitalize="none" spellcheck="false" placeholder="Tên đăng nhập" aria-label="Tên đăng nhập">
          <input name="pass" type="password" required autocomplete="current-password" placeholder="Mật khẩu" aria-label="Mật khẩu">
          <p id="loginMsg" class="err" role="alert"></p>
          <button class="btn gate-guest" type="submit">Đăng nhập</button>
        </form>
        <div class="gate-or"><span>hoặc</span></div>
        <button class="btn ghost gate-guest" type="button" data-action="guest">Vào học với tư cách khách</button>
        <p class="gate-note">Khách: tiến độ chỉ lưu trên máy này. Tài khoản do giáo viên cấp: lưu tiến độ, học tiếp trên máy khác.</p>
      </div>${window.AppInstall ? window.AppInstall.gate() : ''}
    </section>`;
  }
  function acctUI() {
    try { guestBar(); } catch (e) { /* bỏ qua */ }
    const nt = $('#navTeacher'); if (nt) nt.hidden = !(A.enabled && A.isTeacher());
    const el = $('#acct'); if (!el) return;
    if (!A.enabled) { el.innerHTML = ''; return; }
    const u = A.user();
    let bell = '';
    if (u && u.role === 'hs') {          /* chuông đỏ: số bài được giao chưa làm, còn hạn */
      const st = A.assignments(), now = Date.now();
      const n = st && st.list ? st.list.filter((a) => !(a.mine && (a.mine.status === 'xong' || a.mine.status === 'muon')) && !(a.due && new Date(a.due) < now)).length : 0;
      if (n) bell = `<a class="acct-bell" href="#/dashboard" title="Có ${n} bài được giao chưa làm" aria-label="Có ${n} bài được giao chưa làm"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 22a2.5 2.5 0 0 0 2.45-2h-4.9A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.84V3.5a1.5 1.5 0 0 0-3 0v.66A7 7 0 0 0 5 11v5l-2 2v1h18v-1l-2-2z"/></svg><b>${n > 9 ? '9+' : n}</b></a>`;
    }
    el.innerHTML = bell + (u ? `<a class="acct-chip" href="#/login" title="Tài khoản"><span class="acct-dot">${esc((u.ten.split(' ').pop() || '?')[0])}</span><span class="acct-name">${esc(u.ten.split(' ').slice(-2).join(' '))}</span></a>`
      : `<span class="acct-guest">Khách</span><a class="btn small ghost" href="#/login">Đăng nhập</a>`);
  }

  /* ===== ĐIỀU HƯỚNG ===== */

  /* Menu "Chọn nhanh" bên trái: dựng từ các cấp học đang mở (config/model.json) và các lớp đã có bài.
     Mỗi cấp học là một liên kết; bên dưới là các lớp có bài (Lớp 9…), bấm vào mở thẳng danh sách bài của lớp. */
  function quickMenu(route, params) {
    const box = document.getElementById('quick'); if (!box) return;
    const g = +params.get('grade') || 0, sid = params.get('stage') || '';
    box.innerHTML = STAGES.map((st) => {
      const gs = st.grades.filter((x) => byGrade(x).length);
      const on = route === 'courses' && !g && sid === st.id;
      const sub = gs.map((x) => `<a class="qg${route === 'courses' && g === x ? ' on' : ''}" href="#/courses?grade=${x}">Lớp ${x}<small>${byGrade(x).length} bài</small></a>`).join('');
      return `<a class="qs${on ? ' on' : ''}" href="#/courses?stage=${st.id}">${st.name}<small>${st.grades.length > 1 ? `Lớp ${st.grades[0]} – ${st.grades[st.grades.length - 1]}` : `Lớp ${st.grades[0]}`}</small></a>${sub}`;
    }).join('');
  }

  /* ===== GIÁO VIÊN: lớp của tôi, giao bài, bảng điểm (10/12/2026) =====
     Dữ liệu lấy từ máy chủ (Cloudflare Workers) qua A.api(); máy chủ chỉ trả về các lớp giáo viên được giao. */
  /* Phương án đề kiểm tra (trùng với EXAM_FMT trên máy chủ) */
  const EFMT = [[1, '22 câu', '12 trắc nghiệm (0,25đ) · 4 đúng/sai (1đ) · 6 trả lời ngắn (0,5đ)'],
    [2, '11 câu', '6 trắc nghiệm (0,5đ) · 2 đúng/sai (2đ) · 3 trả lời ngắn (1đ)'],
    [3, '19 câu', '12 trắc nghiệm (0,25đ) · 4 đúng/sai (1đ) · 3 trả lời ngắn (1đ)'],
    [4, '17 câu', '14 trắc nghiệm (0,5đ) · 3 đúng/sai (1đ)']];
  const KIND = { exam: 'Đề kiểm tra', test: 'Kiểm tra qua bài', practice: 'Luyện tập', learn: 'Học bài' };
  const KIND_HINT = { exam: 'Đề theo dạng Công văn 7991, thang 10; mỗi học sinh một đề khác số liệu, chỉ làm 1 lần; đạt từ 7 điểm. Chọn đúng 1 bài.', test: 'Điểm = điểm cao nhất bài Kiểm tra qua bài (20 câu); đạt từ 70%.', practice: 'Điểm = điểm cao nhất phần Luyện tập trong bài.', learn: 'Tính là xong khi học sinh hoàn thành bài (đạt Kiểm tra qua bài).' };
  const ST = { chua: ['Chưa làm', 'st-no'], dang: ['Đang làm', 'st-mid'], xong: ['Đã xong', 'st-ok'], muon: ['Nộp muộn', 'st-late'] };
  const dt = (iso) => { if (!iso) return ''; const d = new Date(iso); if (isNaN(d)) return ''; const p2 = (n) => String(n).padStart(2, '0');
    return p2(d.getDate()) + '/' + p2(d.getMonth() + 1) + ' ' + p2(d.getHours()) + ':' + p2(d.getMinutes()); };
  const pct = (x) => (x == null ? '–' : (Math.round(x * 10) / 10).toLocaleString('vi-VN') + '%');
  const ten10 = (x) => (x == null ? '–' : (Math.round(x) / 10).toLocaleString('vi-VN', { minimumFractionDigits: 1, maximumFractionDigits: 1 }));
  const dueText = (iso) => { if (!iso) return 'Không hạn'; const ms = new Date(iso) - Date.now(), d = Math.floor(Math.abs(ms) / 864e5);
    return ms < 0 ? 'Đã hết hạn ' + dt(iso) : 'Hạn ' + dt(iso) + (d < 1 ? ' (còn dưới 1 ngày)' : ` (còn ${d} ngày)`); };
  const lessonName = (id, fallback) => { const l = byId(id); return l ? 'Lớp ' + l.grade + ' – ' + ttl(l) : (fallback || id); };
  let tReq = 0;
  /* Vẽ trang giáo viên: khung chờ ngay, dữ liệu máy chủ về thì vẽ lại (bỏ kết quả cũ nếu đã chuyển trang) */
  function tAsync(action, data, draw) {
    const my = ++tReq, view = $('#view');
    A.api(action, data).then((res) => { if (my === tReq) { view.innerHTML = draw(res); afterT(); } })
      .catch((e) => { if (my === tReq) { view.innerHTML = `<h1>Giáo viên</h1>${box(esc(e.message) + ' <a href="#/teacher">Thử lại</a>')}`; } });
    return `<h1>Giáo viên</h1><p class="muted tload">Đang tải dữ liệu từ máy chủ…</p>`;
  }
  function afterT() { if ($('#aStats')) statsLoad(); if ($('#assignForm')) syncAssignForm(); const w = $('#view'); if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([w]).catch(() => {}); }
  function teacherGuard() {
    if (!A.user()) return `<h1>Giáo viên</h1>${box('Thầy/cô hãy <a href="#/login">đăng nhập</a> bằng tài khoản giáo viên.')}`;
    if (!A.isTeacher()) return `<h1>Giáo viên</h1>${box('Trang này dành cho tài khoản giáo viên.')}`;
    return '';
  }
  function teacherView(parts, p) {
    const g = teacherGuard(); if (g) return g;
    const sub = parts[1] || '';
    if (sub === 'new') return tAsync('t_overview', {}, (r) => assignForm(r, p));
    if (sub === 'admin') return isAdmin() ? tAsync('a_list', parts[2] === 'lop' ? { lop: decodeURIComponent(parts[3] || '') } : {}, parts[2] === 'lop' ? adminClass : adminHome) : `<h1>Quản lý tài khoản</h1>${box('Chức năng này chỉ dành cho tài khoản giáo viên "Tất cả".')}`;
    if (sub === 'bots') return isAdmin() && window.BotLab ? window.BotLab.html() : `<h1>Kiểm thử bot</h1>${box('Chức năng này chỉ dành cho tài khoản quản trị.')}`;
    if (sub === 'a') return tAsync('t_report', { id: decodeURIComponent(parts[2] || '') }, reportView);
    if (sub === 'class') return tAsync('t_class', { lop: decodeURIComponent(parts[2] || '') }, classView);
    if (sub === 'rank') return tAsync('rank', { lop: decodeURIComponent(parts[2] || ''), w: +(p.get('w') || 0) }, rankView);
    if (sub === 'paper') return tAsync('t_paper', { id: decodeURIComponent(parts[2] || ''), tk: decodeURIComponent(parts[3] || '') }, (x) => paperTeacher(x, decodeURIComponent(parts[2] || '')));
    if (sub === 'preview') return tAsync('t_preview', { lesson: decodeURIComponent(parts[2] || ''), fmt: +(parts[3] || 1) }, (x) => `<p class="back"><a href="#/teacher">← Giáo viên</a></p><h1>Đề mẫu: ${esc(x.title)}</h1><p class="muted">Một đề rút ngẫu nhiên từ ngân hàng (mỗi học sinh nhận một đề khác số liệu, cùng dạng, cùng mức độ). Tải lại trang để xem đề khác.</p>${x.fmt ? `<p><b>${esc(x.fmt.name)}</b>: ${esc(x.fmt.desc)}</p>` : ''}${paperHTML(x.items, 'key', null, x.fmt)}`);
    return tAsync('t_overview', {}, overview);
  }
  function overview(r) {
    const u = A.user(), cls = r.classes || [], list = r.assignments || [];
    return `<h1>Giáo viên</h1><p class="muted">Chào ${esc(u.ten)}. Thầy/cô được xem ${cls.length} lớp.</p>${isAdmin() ? '<p><a class="btn ghost" href="#/teacher/admin">⚙️ Quản lý tài khoản</a></p>' : ''}
    <h2>Lớp của tôi</h2>${cls.length ? `<div class="tclasses">${cls.map((c) => `<span class="tclass"><a href="#/teacher/class/${encodeURIComponent(c.lop)}"><b>${esc(c.lop)}</b><small>${c.n} học sinh</small></a><a class="tcrank" href="#/teacher/rank/${encodeURIComponent(c.lop)}">🏆 Xếp hạng tuần</a></span>`).join('')}</div>`
      : box('Chưa có lớp nào được giao cho tài khoản này. Hãy nhờ quản trị thêm lớp cho tài khoản ở trang Quản lý tài khoản.')}
    <div class="row thead-row"><h2>Bài đã giao</h2><span class="row">${cls.length ? '<a class="btn" href="#/teacher/new">+ Giao bài mới</a>' : ''}<button class="btn ghost" type="button" data-action="trefresh" title="Tải lại số liệu mới nhất">↻ Làm mới</button></span></div>
    ${list.length ? `<div class="tlist">${list.map((a) => {
      const p100 = a.total ? Math.round(100 * a.done / a.total) : 0, over = a.due && new Date(a.due) < new Date();
      return `<a class="titem" href="#/teacher/a/${encodeURIComponent(a.id)}">
        <span class="chips"><span class="chip">${esc(a.lop)}</span><span class="chip kind-${a.kind}">${esc(KIND[a.kind] || a.kindVi)}</span>${over ? '<span class="chip st-late">Hết hạn</span>' : ''}</span>
        <b>${a.lessons.map((id, i) => esc(lessonName(id, a.titles[i]))).join('<br>')}</b>
        <small>${esc(dueText(a.due))}${a.note ? ' · ' + esc(a.note) : ''}</small>
        <span class="tbar">${bar(p100)}<small>${a.done}/${a.total} em đã xong · TB ${pct(a.avg)}</small></span></a>`; }).join('')}</div>`
      : box(cls.length ? 'Chưa giao bài nào. Bấm "Giao bài mới" để bắt đầu.' : '')}`;
  }
  function assignForm(r, p) {
    const cls = r.classes || []; if (!cls.length) return `<h1>Giao bài mới</h1>${box('Tài khoản chưa được giao lớp nào.')}`;
    const pre = p.get('lop') || '', g0 = +((pre.match(/^\d+/) || [])[0]) || (GRADES.find((x) => byGrade(x).length) || 10);
    const d = new Date(Date.now() + 7 * 864e5); d.setHours(21, 0, 0, 0);
    const local = new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 16);
    const gs = GRADES.filter((x) => byGrade(x).length);
    return `<p class="back"><a href="#/teacher">← Giáo viên</a></p><h1>Giao bài mới</h1>
    <form id="assignForm" class="tform">
      <fieldset><legend>1. Lớp</legend><div class="tchecks">${cls.map((c) => `<label class="tcheck"><input type="checkbox" name="lop" value="${esc(c.lop)}"${c.lop === pre || cls.length === 1 ? ' checked' : ''}> ${esc(c.lop)} <small>(${c.n})</small></label>`).join('')}</div></fieldset>
      <fieldset><legend>2. Loại bài</legend><div class="tchecks">${Object.keys(KIND).map((k, i) => `<label class="tcheck"><input type="radio" name="kind" value="${k}"${i === 0 ? ' checked' : ''}> ${KIND[k]}</label>`).join('')}</div>
        <p class="muted tkhint" id="kindHint">${KIND_HINT.exam}</p>
        <label class="field" id="limitBox">Thời gian làm bài (phút, để trống nếu không giới hạn)<input type="number" name="limit" min="5" max="180" step="5" value="45" inputmode="numeric"></label>
        <div id="fmtBox"><p class="small"><b>Số câu của đề</b></p><div class="tchecks">${EFMT.map((f, i) => `<label class="tcheck"><input type="radio" name="fmt" value="${f[0]}"${i === 0 ? ' checked' : ''}> <b style="white-space:nowrap">${f[1]}</b> <small>${f[2]}</small></label>`).join('')}</div></div></fieldset>
      <fieldset><legend>3. Bài học <small class="muted" id="lessonHint">(đề kiểm tra: chọn 1 bài có ngân hàng đề)</small></legend>
        <label class="field">Khối<select id="tGrade">${gs.map((x) => `<option value="${x}"${x === g0 ? ' selected' : ''}>Lớp ${x}</option>`).join('')}</select></label>
        <div id="tLessons" class="tlessons">${lessonChecks(g0)}</div>
        <p class="muted small" id="previewLink"></p></fieldset>
      <fieldset><legend>4. Hạn nộp và lời dặn</legend>
        <label class="field">Hạn nộp<input type="datetime-local" name="due" value="${local}"></label>
        <label class="field">Lời dặn (không bắt buộc)<input name="note" maxlength="300" placeholder="Ví dụ: làm ở Mức 2 – Song ngữ"></label></fieldset>
      <p id="assignMsg" class="err" role="alert"></p>
      <div class="row"><button class="btn" type="submit">Giao bài</button><a class="btn ghost" href="#/teacher">Huỷ</a></div>
    </form>`;
  }
  const picked = new Set();
  let examIdx = {};       // data/exam/index.json: các bài đã có ngân hàng đề kiểm tra (không chứa đáp án)
  const curKind = () => { const k = document.querySelector('#assignForm input[name=kind]:checked'); return k ? k.value : 'exam'; };
  function lessonChecks(g) {
    const ex = curKind() === 'exam';
    return byGrade(+g).map((l) => { const has = !!examIdx[l.id], dis = ex && !has;
      return `<label class="tcheck tl${dis ? ' dis' : ''}"><input type="checkbox" name="lesson" value="${esc(l.id)}"${picked.has(l.id) && !dis ? ' checked' : ''}${dis ? ' disabled' : ''}> <span>${esc(ttl(l))}<small>${esc(l.category)}${ex ? (has ? ' · <b class="okc">có đề</b>' : ' · chưa có đề') : ''}</small></span></label>`; }).join('') || box('Khối này chưa có bài.');
  }
  function syncAssignForm() {
    const ex = curKind() === 'exam';
    if (ex) { const keep = [...picked].filter((id) => examIdx[id]).slice(-1); picked.clear(); keep.forEach((id) => picked.add(id)); }
    const lb = $('#limitBox'); if (lb) lb.hidden = !ex; const fb = $('#fmtBox'); if (fb) fb.hidden = !ex;
    const lh = $('#lessonHint'); if (lh) lh.textContent = ex ? '(đề kiểm tra: chọn 1 bài có ngân hàng đề)' : '(tối đa 10 bài)';
    const g = $('#tGrade'); if (g) $('#tLessons').innerHTML = lessonChecks(g.value);
    const pv = $('#previewLink'), one = [...picked][0];
    if (pv) pv.innerHTML = ex && one ? `<a href="#/teacher/preview/${encodeURIComponent(one)}/${(document.querySelector('#assignForm input[name=fmt]:checked') || {}).value || 1}" target="_blank" rel="noopener">Xem thử một đề của bài này (kèm đáp án)</a>` : '';
  }
  function reportView(r) {
    if (r.exam) return examReport(r);
    const a = r.assignment, rows = r.rows || [], act = rows.filter((x) => x.active), done = act.filter((x) => x.status === 'xong' || x.status === 'muon');
    const sc = act.filter((x) => x.score != null).map((x) => x.score), avg = sc.length ? sc.reduce((s, x) => s + x, 0) / sc.length : null;
    const passN = a.kind === 'test' ? act.filter((x) => x.passed).length : null;
    const bands = [[90, 101, 'Từ 9 trở lên'], [70, 90, '7 – dưới 9'], [50, 70, '5 – dưới 7'], [0, 50, 'Dưới 5']].map((b) => [b[2], sc.filter((x) => x >= b[0] && x < b[1]).length]);
    const mx = Math.max(1, ...bands.map((b) => b[1]));
    const multi = a.lessons.length > 1;
    return `<p class="back"><a href="#/teacher">← Giáo viên</a></p>
    <h1>Bảng điểm lớp ${esc(a.lop)}</h1>
    <p><span class="chip kind-${a.kind}">${esc(KIND[a.kind] || a.kindVi)}</span> ${a.lessons.map((id, i) => link(id) || esc(a.titles[i])).join(', ')}</p>
    <p class="muted">Giao lúc ${esc(dt(a.created))} · ${esc(dueText(a.due))}${a.note ? ' · ' + esc(a.note) : ''}</p>
    <div class="grid tstats">
      <div class="card blue"><small>Đã làm xong</small><div class="stat">${done.length}/${act.length}</div></div>
      <div class="card mint"><small>Điểm trung bình</small><div class="stat">${ten10(avg)}</div><small>${pct(avg)}</small></div>
      ${passN != null ? `<div class="card lavender"><small>Đạt từ ${r.passMark}%</small><div class="stat">${passN}/${act.length}</div></div>` : ''}
    </div>
    ${sc.length ? `<div class="tbands">${bands.map((b) => `<div><span>${b[0]}</span><i style="width:${Math.round(100 * b[1] / mx)}%"></i><b>${b[1]}</b></div>`).join('')}</div>` : ''}
    <div class="row tactions"><button class="btn ghost" type="button" data-action="trefresh">↻ Làm mới</button><button class="btn ghost" type="button" data-action="tcsv">Tải bảng điểm (Excel)</button>
      <button class="btn ghost" type="button" data-action="tsort">Sắp theo điểm</button>
      ${a.by && A.user() && a.by.toLowerCase() === A.user().tk.toLowerCase() ? `<button class="btn ghost danger" type="button" data-action="tremove" data-id="${esc(a.id)}">Xoá lần giao này</button>` : ''}</div>
    <div class="twrap"><table class="ttable" id="tReport"><thead><tr><th>STT</th><th>Họ và tên</th>${multi ? a.lessons.map((id, i) => `<th title="${esc(lessonName(id, a.titles[i]))}">Bài ${esc((byId(id) || {}).no || i + 1)}</th>`).join('') : ''}<th>Điểm<br><small>(thang 10)</small></th><th>%</th><th>Lượt</th><th>Trạng thái</th><th>Lần cuối</th></tr></thead>
    <tbody>${rows.map((x) => `<tr class="${x.active ? '' : 'off'}" data-score="${x.score == null ? -1 : x.score}" data-stt="${esc(x.stt)}">
      <td>${esc(x.stt)}</td><td class="tname">${esc(x.ten)}${x.active ? '' : ' <small>(khoá)</small>'}</td>
      ${multi ? x.per.map((q) => `<td>${q.best != null ? pct(q.best) : q.late != null ? `<span class="st-late">${pct(q.late)}</span>` : '–'}</td>`).join('') : ''}
      <td><b>${ten10(x.score)}</b></td><td>${pct(x.score)}</td><td>${x.attempts || 0}</td>
      <td><span class="chip ${ST[x.status][1]}">${ST[x.status][0]}</span>${x.passed ? ' <span class="chip st-ok">Đạt</span>' : ''}</td><td>${esc(dt(x.last))}</td></tr>`).join('')}</tbody></table></div>
    <p class="muted small">Điểm của mỗi bài là kết quả cao nhất học sinh đạt được từ lúc giao đến hạn nộp. Làm sau hạn vẫn được ghi nhận nhưng đánh dấu "Nộp muộn". ${esc(KIND_HINT[a.kind] || '')}</p>`;
  }
  function classView(r) {
    const s = r.students || [];
    return `<p class="back"><a href="#/teacher">← Giáo viên</a></p><h1>Lớp ${esc(r.lop)}</h1>
    <div class="row tactions"><a class="btn" href="#/teacher/new?lop=${encodeURIComponent(r.lop)}">+ Giao bài cho lớp ${esc(r.lop)}</a><a class="btn ghost" href="#/teacher/rank/${encodeURIComponent(r.lop)}">🏆 Xếp hạng tuần</a><button class="btn ghost" type="button" data-action="tcsv">Tải danh sách (Excel)</button></div>
    <div class="twrap"><table class="ttable" id="tReport"><thead><tr><th>STT</th><th>Họ và tên</th><th>Tên đăng nhập</th><th>Bài hoàn thành</th><th>Điểm học tập</th><th>Lượt luyện tập</th><th>TB luyện tập</th><th>Lượt kiểm tra</th><th>Hoạt động gần nhất</th><th></th></tr></thead>
    <tbody>${s.map((x) => `<tr class="${x.active ? '' : 'off'}"><td>${esc(x.stt)}</td><td class="tname">${esc(x.ten)}</td><td><code>${esc(x.tk)}</code></td><td>${x.done}</td><td>${x.pts != null ? x.pts : ''}</td><td>${x.quizzes}</td><td>${pct(x.avg)}</td><td>${x.tests}</td><td>${esc(dt(x.last)) || '<span class="muted">Chưa học</span>'}</td>
      <td><button class="btn small ghost" type="button" data-action="treset" data-tk="${esc(x.tk)}" data-ten="${esc(x.ten)}">Cấp lại mật khẩu</button></td></tr>`).join('')}</tbody></table></div>
    ${s.length ? '' : box('Lớp chưa có học sinh trên trang HocSinh.')}`;
  }
  /* ===== NHẮC ĐĂNG NHẬP (13/12/2026): khách học không được tính điểm ===== */
  function guestBar() {
    let el = document.getElementById('guestBar');
    const show = A.enabled && !A.user() && !/^#\/login/.test(location.hash) && !(sessionStorage.getItem('mb_gbar') === 'off');
    if (!show) { if (el) el.remove(); return; }
    if (!el) { el = document.createElement('div'); el.id = 'guestBar'; el.className = 'guestbar'; const h = document.querySelector('header') || document.body.firstChild; h.parentNode.insertBefore(el, h.nextSibling); }
    el.innerHTML = `<span class="gbt">⚠️ Em đang học với tư cách <b>khách</b>: kết quả chỉ lưu trên máy này, <b>không được tính điểm, không có tên trên bảng xếp hạng</b>.</span><a class="btn small" href="#/login">Đăng nhập</a><button type="button" class="gbx" aria-label="Ẩn" onclick="sessionStorage.setItem('mb_gbar','off');this.parentNode.remove()">×</button>`;
  }
  function offerGuestImport() {
    if (!A.guestSummary || A.isTeacher()) return;
    const g = A.guestSummary(); if (!g) return;
    const msg = `Máy này có kết quả học khi CHƯA đăng nhập (${g.completed} bài hoàn thành, ${g.quizzes} phần luyện tập).\n\nĐó có phải bài của em không? Bấm OK để chuyển vào tài khoản ${A.user().tk}.\n(Bấm Hủy nếu là của bạn khác dùng chung máy.)`;
    if (confirm(msg)) { const n = A.importGuest(); setTimeout(() => alert('Đã chuyển ' + n + ' kết quả vào tài khoản của em.'), 300); }
    else if (confirm('Xoá kết quả học khi chưa đăng nhập trên máy này để không hỏi lại?')) A.dropGuest();
  }
  /* ===== QUẢN LÝ TÀI KHOẢN (12/12/2026) – chỉ tài khoản giáo viên "Tất cả" ===== */
  const isAdmin = () => { const u = A.user(); return !!(u && u.role === 'gv' && (u.lops || []).indexOf('Tất cả') >= 0 && /workers\.dev/.test(A.server || '')); };   // chỉ có trên máy chủ Cloudflare
  const onOff = (x) => (x ? '<span class="chip st-done">Hoạt động</span>' : '<span class="chip st-late">Đã khóa</span>');
  function adminHome(r) {
    const cls = r.classes || [], T = r.teachers || [];
    return `<p class="back"><a href="#/teacher">← Giáo viên</a></p><h1>⚙️ Quản lý tài khoản</h1>
    <p><a class="btn ghost" href="#/teacher/bots">🤖 Kiểm thử đăng nhập và hoạt động (bot)</a></p>
    <div id="aStats" class="astats"><p class="muted">Đang tải thống kê truy cập…</p></div>
    <p class="muted">Bấm vào một lớp để xem, khóa/mở, sửa hoặc cấp lại mật khẩu học sinh. Mật khẩu mới chỉ hiện một lần – thầy/cô ghi lại hoặc tải danh sách.</p>
    <h2>Lớp (${cls.length}) · ${cls.reduce((a, c) => a + c.n, 0)} học sinh</h2>
    <div class="tclasses">${cls.map((c) => `<span class="tclass"><a href="#/teacher/admin/lop/${encodeURIComponent(c.lop)}"><b>${esc(c.lop)}</b><small>${c.n} học sinh${c.act < c.n ? ' · ' + (c.n - c.act) + ' khóa' : ''}</small></a></span>`).join('')}</div>
    <details class="tform"><summary><b>+ Thêm học sinh cả lớp (dán từ Excel)</b></summary>
      <form id="aImportForm"><label class="field">Lớp<input name="lop" placeholder="Ví dụ 10A1" required></label>
      <label class="field">Danh sách: mỗi dòng một học sinh – STT, Họ và tên, Mã học sinh (chép 3 cột từ Excel rồi dán; chỉ có họ tên cũng được)
      <textarea name="rows" rows="8" placeholder="1&#9;Nguyễn Văn An&#9;2412345678&#10;2&#9;Trần Thị Bình"></textarea></label>
      <button class="btn" type="submit">Tạo tài khoản</button></form><div id="aImportOut"></div></details>
    <h2>Giáo viên (${T.length})</h2>
    <div class="twrap"><table class="ttable" id="tReport"><thead><tr><th>STT</th><th>Họ và tên</th><th>Tên đăng nhập</th><th>Các lớp</th><th>Trạng thái</th><th></th></tr></thead><tbody>
    ${T.map((x) => `<tr class="${x.active ? '' : 'off'}"><td>${esc(x.stt)}</td><td class="tname">${esc(x.ten)}</td><td><code>${esc(x.tk)}</code></td><td>${x.all ? '<b>Tất cả</b>' : esc(x.lops.join(', ')) || '<span class="muted">Chưa có</span>'}</td><td>${onOff(x.active)}</td>
      <td class="tbtns"><button class="btn small ghost" type="button" data-action="ateaedit" data-tk="${esc(x.tk)}" data-ten="${esc(x.ten)}" data-lops="${esc(x.all ? 'Tất cả' : x.lops.join(', '))}">Sửa lớp</button>
      <button class="btn small ghost" type="button" data-action="areset" data-who="gv" data-tk="${esc(x.tk)}" data-ten="${esc(x.ten)}">Cấp lại mật khẩu</button>
      <button class="btn small ghost" type="button" data-action="aactive" data-who="gv" data-tk="${esc(x.tk)}" data-on="${x.active ? 0 : 1}">${x.active ? 'Khóa' : 'Mở khóa'}</button></td></tr>`).join('')}</tbody></table></div>
    <details class="tform"><summary><b>+ Thêm giáo viên</b></summary>
      <form id="aTeaForm"><label class="field">Họ và tên<input name="ten" required></label>
      <label class="field">Tên đăng nhập (để trống: tự tạo, ví dụ Đỗ Quang Toan → DQToan)<input name="tk" autocapitalize="off"></label>
      <label class="field">Các lớp được xem (cách nhau dấu phẩy, ví dụ 10A1, 11B2; ghi "Tất cả" cho quản trị)<input name="lops"></label>
      <button class="btn" type="submit">Tạo tài khoản giáo viên</button></form><div id="aTeaOut"></div></details>`;
  }
  function statsLoad() {
    const el = $('#aStats'); if (!el) return;
    A.api('a_stats', {}).then((r) => {
      if (!document.body.contains(el)) return;
      const n = (x) => Number(x || 0).toLocaleString('vi-VN'), max = Math.max(1, ...r.days.map((d) => d.total));
      el.innerHTML = `<h2>📊 Lượt truy cập</h2>
      <div class="grid astatgrid">
        <div class="card mint"><small>Tổng lượt truy cập${r.since ? ' (từ ' + esc(r.since) + ')' : ''}</small><div class="stat">${n(r.total)}</div><p class="small">Khách ${n(r.guest)} · Học sinh ${n(r.hs)} · Giáo viên ${n(r.gv)}</p></div>
        <div class="card yellow"><small>Hôm nay · 7 ngày qua</small><div class="stat">${n(r.today)} <small>· ${n(r.week)}</small></div><p class="small">Thiết bị mới: ${n(r.newdev)} · Lượt đăng nhập: ${n(r.logins)}</p></div>
        <div class="card"><small>Học sinh</small><div class="stat">${n(r.students.used)}<small>/${n(r.students.active)}</small></div><p class="small">đã học trên website · hoạt động hôm nay ${n(r.students.d1)}, 7 ngày ${n(r.students.d7)}</p></div>
        <div class="card"><small>Giao bài · bài kiểm tra đã nộp</small><div class="stat">${n(r.assigns)} <small>· ${n(r.exams)}</small></div></div>
      </div>
      <div class="hitchart">${r.days.map((d) => `<div class="hcol" title="${esc(d.label)}: ${d.total} lượt (khách ${d.guest}, HS ${d.hs}, GV ${d.gv})"><b>${d.total || ''}</b><span class="hbar"><i class="h-hs" style="height:${(100 * d.hs / max).toFixed(1)}%"></i><i class="h-gv" style="height:${(100 * d.gv / max).toFixed(1)}%"></i><i class="h-guest" style="height:${(100 * d.guest / max).toFixed(1)}%"></i></span><small>${esc(d.label.slice(0, 5))}</small></div>`).join('')}</div>
      <div class="rlegend"><span><i class="h-hs"></i>Học sinh</span><span><i class="h-gv"></i>Giáo viên</span><span><i class="h-guest"></i>Khách</span></div>
      <p class="muted small">Mỗi lần mở website trên một trình duyệt tính 1 lượt (mở lại trong cùng phiên không tính thêm). Bắt đầu đếm từ khi chuyển sang máy chủ Cloudflare.</p>`;
    }).catch(() => { el.innerHTML = ''; });
  }
  function adminClass(r) {
    const S = r.students || [];
    return `<p class="back"><a href="#/teacher/admin">← Quản lý tài khoản</a></p><h1>Tài khoản lớp ${esc(r.lop)}</h1>
    <div class="row tactions"><button class="btn ghost" type="button" data-action="tcsv">Tải danh sách (Excel)</button></div>
    <div class="twrap"><table class="ttable" id="tReport"><thead><tr><th>STT</th><th>Họ và tên</th><th>Mã HS</th><th>Tên đăng nhập</th><th>Trạng thái</th><th></th></tr></thead><tbody>
    ${S.map((x) => `<tr class="${x.active ? '' : 'off'}"><td>${esc(x.stt)}</td><td class="tname">${esc(x.ten)}</td><td>${esc(x.ma)}</td><td><code>${esc(x.tk)}</code></td><td>${onOff(x.active)}</td>
      <td class="tbtns"><button class="btn small ghost" type="button" data-action="aedit" data-tk="${esc(x.tk)}" data-ten="${esc(x.ten)}" data-lop="${esc(r.lop)}" data-stt="${esc(x.stt)}" data-ma="${esc(x.ma)}">Sửa</button>
      <button class="btn small ghost" type="button" data-action="areset" data-who="hs" data-tk="${esc(x.tk)}" data-ten="${esc(x.ten)}">Cấp lại mật khẩu</button>
      <button class="btn small ghost" type="button" data-action="aactive" data-who="hs" data-tk="${esc(x.tk)}" data-on="${x.active ? 0 : 1}">${x.active ? 'Khóa' : 'Mở khóa'}</button></td></tr>`).join('')}</tbody></table></div>
    ${S.length ? '' : box('Lớp chưa có học sinh.')}
    <details class="tform"><summary><b>+ Thêm một học sinh vào lớp ${esc(r.lop)}</b></summary>
      <form id="aStuForm"><input type="hidden" name="lop" value="${esc(r.lop)}"><label class="field">Họ và tên<input name="ten" required></label>
      <label class="field">STT<input name="stt" inputmode="numeric" value="${S.length + 1}"></label><label class="field">Mã học sinh<input name="ma"></label>
      <label class="field">Tên đăng nhập (để trống: tự tạo theo quy ước, ví dụ NVAn${esc(r.lop.toLowerCase())})<input name="tk" autocapitalize="off"></label>
      <button class="btn" type="submit">Tạo tài khoản</button></form><div id="aStuOut"></div></details>`;
  }
  /* Bảng tài khoản vừa tạo + nút tải về (CSV mở bằng Excel) */
  function newAccTable(list, lop) {
    if (!list.length) return '';
    const csv = ['STT,Lớp,Họ và tên,Mã HS,Tên đăng nhập,Mật khẩu'].concat(list.map((x) => [x.stt || '', lop || x.lop || '', x.ten, x.ma || '', x.tk, x.pass].map((v) => '"' + String(v).replace(/"/g, '""') + '"').join(','))).join('\r\n');
    const href = URL.createObjectURL(new Blob(['﻿' + csv], { type: 'text/csv;charset=utf-8' }));
    return `<div class="newacc"><p><b>Đã tạo ${list.length} tài khoản.</b> Mật khẩu chỉ hiện lần này: <a class="btn small" href="${href}" download="Tai_khoan_moi_${esc(lop || 'gv')}.csv">Tải danh sách mật khẩu (Excel)</a></p>
      <div class="twrap"><table class="ttable"><thead><tr><th>STT</th><th>Họ và tên</th><th>Tên đăng nhập</th><th>Mật khẩu</th></tr></thead><tbody>${list.map((x) => `<tr><td>${esc(x.stt || '')}</td><td>${esc(x.ten)}</td><td><code>${esc(x.tk)}</code></td><td><b>${esc(x.pass)}</b></td></tr>`).join('')}</tbody></table></div></div>`;
  }
  function parseRows(txt) {
    return String(txt || '').split(/\r?\n/).map((l) => l.split(/\t|;|\s{2,}/).map((x) => x.trim()).filter(Boolean)).filter((c) => c.length && !c.some((x) => /^(stt|tt|số tt|h[oọ] (và )?t[eê]n|h[oọ] t[eê]n)$/i.test(x))).map((c) => {
      let stt = '', ten = '', ma = '';
      if (/^\d{1,3}$/.test(c[0])) { stt = c[0]; c = c.slice(1); }
      ten = c[0] || ''; ma = c[1] || '';
      if (/^\d{4,}$/.test(ten) && c[1]) { ma = ten; ten = c[1]; }
      return { stt, ten, ma };
    }).filter((x) => x.ten && !/^h[oọ] (và )?t[eê]n$/i.test(x.ten));
  }

  /* ===== XẾP HẠNG TUẦN (11/12/2026) ===== */
  const MEDAL = ['', '🥇', '🥈', '🥉'];
  const rankRule = (w) => `Điểm tuần = <b>Đề kiểm tra</b>: mỗi đề tối đa ${w.perExam || 50} điểm (điểm đề 10 → ${w.perExam || 50}, điểm 8 → ${(w.perExam || 50) * 0.8}), tính vào tuần hết hạn nộp; đề không làm thì không có điểm; luyện tập chỉ để qua bài, không tính vào phần này + <b>Tiến độ</b> tối đa ${w.lessons} điểm (mỗi bài hoàn thành trong tuần: Mức 1 = 5, Mức 2 = 8, Mức 3 = 10 điểm; học lại ở mức cao hơn được cộng phần chênh) + <b>Chuyên cần</b> ${w.days} điểm (học từ ${w.maxDays} ngày trở lên) + <b>Điểm danh</b>: đủ ${w.ciGoal || 14} ngày điểm danh trong tháng được thưởng ngẫu nhiên ${w.ciMin || 10}–${w.ciMax || 20} điểm, cộng vào tuần đạt mốc. Bằng điểm thì xét điểm đề kiểm tra. Tuần tính từ thứ Hai.`;
  function podium(top) {
    if (!top.length) return box('Tuần này lớp chưa có hoạt động học tập.');
    return `<div class="podium">${[2, 1, 3].map((k) => { const xs = top.filter((x) => x.rank === k); return xs.length ? `<div class="pod pod${k}"><div class="pmedal">${MEDAL[k]}</div>${xs.map((x) => `<b>${esc(x.ten)}</b>`).join('')}<small>${num10(xs[0].total)} điểm</small><div class="pstep">${k}</div></div>` : `<div class="pod pod${k} empty-pod"></div>`; }).join('')}</div>`;
  }
  function rankView(r) {
    const L = r.list || [], w = r.week || 0, W = r.weights;
    const weeks = Array.from({ length: 9 }, (_, i) => i);
    const SC = Math.max(W.max || 55, ...L.map((x) => x.total || 0));
    const seg = (v, cls, max) => (v > 0 ? `<span class="rseg ${cls}" style="width:${(100 * v / max).toFixed(2)}%"></span>` : '');
    return `<p class="back"><a href="#/teacher/class/${encodeURIComponent(r.lop)}">← Lớp ${esc(r.lop)}</a></p><h1>🏆 Xếp hạng tuần – Lớp ${esc(r.lop)}</h1>
    <div class="row tactions"><label class="field inline">Tuần <select id="rankWeek" data-lop="${esc(r.lop)}">${weeks.map((i) => `<option value="${i}"${i === w ? ' selected' : ''}>${i === 0 ? 'Tuần này' : i === 1 ? 'Tuần trước' : i + ' tuần trước'}</option>`).join('')}</select></label>
      <span class="muted">${esc(r.label)} · ${L.length}/${r.size} học sinh có học · ${r.examsAssigned || 0} đề kiểm tra được giao</span><button class="btn ghost" type="button" data-action="tcsv">Tải bảng (Excel)</button></div>
    <h2>Tuyên dương</h2>${podium(L.filter((x) => x.rank <= 3))}
    ${L.length ? `<h2>Biểu đồ điểm tuần</h2><div class="rlegend"><span><i class="rseg r-work"></i>Đề kiểm tra</span><span><i class="rseg r-les"></i>Tiến độ</span><span><i class="rseg r-day"></i>Chuyên cần</span><span><i class="rseg r-bon"></i>Điểm danh</span></div>
    <div class="rchart">${L.map((x) => `<div class="rrow${x.rank <= 3 ? ' rtop' : ''}"><span class="rname">${x.rank <= 3 ? MEDAL[x.rank] : x.rank + '.'} ${esc(x.ten)}</span><span class="rbar">${seg(x.work, 'r-work', SC)}${seg(x.lessonsPts, 'r-les', SC)}${seg(x.daysPts, 'r-day', SC)}${seg(x.bonusPts || 0, 'r-bon', SC)}</span><b class="rval">${num10(x.total)}</b></div>`).join('')}</div>
    <h2>Chi tiết</h2><div class="twrap"><table class="ttable" id="tReport"><thead><tr><th>Hạng</th><th>Họ và tên</th><th>Điểm tuần<br><small>tối đa ${W.max}</small></th><th>Đề kiểm tra<br><small>${W.work ? 'tối đa ' + W.work : 'tuần này không có đề'}</small></th><th>Điểm TB đề<br><small>/10</small></th><th>Số đề làm<br><small>/ số đề giao</small></th><th>Tiến độ<br><small>/${W.lessons}</small></th><th>Bài hoàn thành</th><th>Chuyên cần<br><small>/${W.days}</small></th><th>Số ngày học</th><th>Thưởng điểm danh</th></tr></thead>
    <tbody>${L.map((x) => `<tr><td>${x.rank <= 3 ? MEDAL[x.rank] + ' ' : ''}${x.rank}</td><td class="tname">${esc(x.ten)}</td><td><b>${num10(x.total)}</b></td><td>${num10(x.work)}</td><td>${num10(x.avg)}</td><td>${x.exams}/${x.examsAssigned || 0}</td><td>${num10(x.lessonsPts)}</td><td>${x.lessons}</td><td>${num10(x.daysPts)}</td><td>${x.days}</td><td>${x.bonusPts ? '🎁 ' + x.bonusPts : ''}</td></tr>`).join('')}</tbody></table></div>` : ''}
    <p class="muted small">${rankRule(W)} Học sinh chưa có hoạt động nào trong tuần không được xếp hạng.</p>`;
  }
  /* Học sinh: bảng vàng của lớp (tuần trước) và thứ hạng của em tuần này */
  function rankBoxLoad() {
    const el = $('#rankBox'); if (!el || !A.user() || A.isTeacher()) return;
    A.api('rank', {}).then((r) => {
      if (!document.body.contains(el)) return;
      const last = r.lastWeek || {}, me = (r.thisWeek || {}).me;
      el.innerHTML = `<h2>🏆 Bảng vàng lớp ${esc(r.lop)}</h2><div class="grid">
        <div class="card yellow"><small>Tuần trước (${esc(last.label || '')})</small>${last.top && last.top.length ? `<ol class="goldlist">${last.top.map((x) => `<li>${MEDAL[x.rank]} <b>${esc(x.ten)}</b> <span class="muted">${num10(x.total)} điểm</span></li>`).join('')}</ol>` : '<p class="muted">Tuần trước chưa có bạn nào được xếp hạng.</p>'}</div>
        <div class="card mint"><small>Tuần này của em (${esc((r.thisWeek || {}).label || '')})</small>${me ? `<div class="stat">${MEDAL[me.rank] || ''} Hạng ${me.rank}<small>/${r.thisWeek.n}</small></div><p class="small">${num10(me.total)} điểm = đề kiểm tra ${num10(me.work)} + tiến độ ${num10(me.lessonsPts)} + chuyên cần ${num10(me.daysPts)}${me.bonusPts ? ' + 🎁 điểm danh ' + me.bonusPts : ''}</p>` : '<p>Em chưa có hoạt động nào tuần này. Học một bài hoặc làm luyện tập để có tên trên bảng xếp hạng nhé!</p>'}</div></div>
        <p class="muted small">${rankRule(r.weights)}</p>`;
    }).catch(() => { el.innerHTML = ''; });
  }

  /* Xuất bảng đang xem ra CSV (Excel mở được, có dấu tiếng Việt) */
  function tableCsv() {
    const t = $('#tReport'); if (!t) return;
    const q = (v) => '"' + String(v).replace(/\s+/g, ' ').trim().replace(/"/g, '""') + '"';
    const lines = [...t.querySelectorAll('tr')].map((tr) => [...tr.children].filter((c) => !c.querySelector('button')).map((c) => q(c.innerText)).join(','));
    const blob = new Blob(['﻿' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8' });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob);
    a.download = (($('#view h1') || {}).textContent || 'bang-diem').replace(/[^\wÀ-ỹ -]+/g, '').trim().replace(/\s+/g, '-') + '.csv';
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  /* ===== ĐỀ KIỂM TRA THEO BÀI (10/12/2026) – đề do máy chủ phát, đáp án chỉ có trên máy chủ ===== */
  const LV = { NB: 'Nhận biết', TH: 'Thông hiểu', VD: 'Vận dụng' };
  const P2PTS = [0, 0.1, 0.25, 0.5, 1];
  const num10 = (x) => (x == null ? '–' : (Math.round(x * 100) / 100).toLocaleString('vi-VN'));
  /* Vẽ đề: mode 'do' (học sinh làm), 'result' (kết quả của em), 'key' (giáo viên: kèm đáp án, mức độ) */
  function paperHTML(items, mode, ans, fmt) {
    ans = ans || {};
    const pts = (fmt && fmt.pts) || [0.25, 1, 0.5];
    const parts = [[1, 'PHẦN I. Trắc nghiệm nhiều phương án lựa chọn', `Mỗi câu chọn một phương án (${num10(pts[0])} điểm/câu).`],
      [2, 'PHẦN II. Trắc nghiệm đúng sai', `Mỗi ý a), b), c), d) chọn Đúng hoặc Sai (tối đa ${num10(pts[1])} điểm/câu).`],
      [3, 'PHẦN III. Trắc nghiệm trả lời ngắn', `Ghi kết quả là một số (${num10(pts[2])} điểm/câu). Số thập phân dùng dấu phẩy.`]];
    let n = 0;
    return parts.map(([pn, title, note]) => {
      const list = items.filter((it) => it.part === pn); if (!list.length) return '';
      return `<section class="epart"><h2>${title}</h2><p class="muted small">${note}</p>${list.map((it, k) => {
        n++; const id = it.id, mine = mode === 'do' ? ans[id] : it.mine, key = it.key, okv = it.ok;
        const lv = mode === 'key' && it.lv ? `<span class="chip lvchip">${esc(String(it.lv).split(',').map((x) => LV[x] || x).join(' · '))}</span>` : '';
        const head = `<div class="eqhead"><b>Câu ${k + 1}.</b>${lv}${mode === 'result' && pn !== 2 ? (okv ? ' <span class="chip st-ok">Đúng</span>' : ' <span class="chip st-late">Sai</span>') : ''}</div>`;
        let body = '';
        if (pn === 1) body = `<div class="eopts">${it.opts.map((o, i) => {
          const chosen = mine != null && String(mine) === String(i), isKey = key != null && +key === i;
          return `<label class="eopt${chosen ? ' picked' : ''}${isKey ? ' key' : ''}${chosen && key != null && !isKey ? ' wrong' : ''}"><input type="radio" name="q_${id}" value="${i}"${chosen ? ' checked' : ''}${mode === 'do' ? '' : ' disabled'}><b>${'ABCD'[i]}.</b> <span>${o}</span></label>`; }).join('')}</div>`;
        else if (pn === 2) { const cur = String(mine || '----');
          body = `<div class="etf">${it.items.map((x, i) => { const c = cur.charAt(i), kc = key ? key.charAt(i) : '';
            const mark = mode === 'result' && Array.isArray(okv) ? (okv[i] ? ' <span class="okc">✓</span>' : ' <span class="badc">✗</span>') : '';
            return `<div class="etfrow"><span class="etfs"><b>${'abcd'[i]})</b> ${x.s}${mark}${kc ? ` <span class="chip ${kc === 'D' ? 'st-ok' : 'st-no'}">${kc === 'D' ? 'Đúng' : 'Sai'}</span>` : ''}</span>
              <span class="etfbtn"><label class="${c === 'D' ? 'on' : ''}"><input type="radio" name="tf_${id}_${i}" value="D"${c === 'D' ? ' checked' : ''}${mode === 'do' ? '' : ' disabled'}>Đúng</label><label class="${c === 'S' ? 'on' : ''}"><input type="radio" name="tf_${id}_${i}" value="S"${c === 'S' ? ' checked' : ''}${mode === 'do' ? '' : ' disabled'}>Sai</label></span></div>`; }).join('')}</div>`
            + (mode === 'result' && Array.isArray(okv) ? `<p class="small muted">Đúng ${okv.filter(Boolean).length}/4 ý → ${num10(P2PTS[okv.filter(Boolean).length] * pts[1])} điểm</p>` : ''); }
        else body = `<div class="eshort"><input type="text" name="s_${id}" value="${esc(mine == null ? '' : mine)}" inputmode="text" maxlength="8" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="Kết quả"${mode === 'do' ? '' : ' disabled'} aria-label="Đáp số câu ${k + 1}">${key != null ? ` <span class="chip st-ok">Đáp án: ${esc(key)}</span>` : ''}</div>`;
        return `<div class="eq" data-id="${esc(id)}" data-part="${pn}">${head}<div class="eqq">${it.q}</div>${body}${it.sol ? `<details class="esol"${mode === 'key' ? '' : ''}><summary>Lời giải</summary><div>${it.sol}</div></details>` : ''}</div>`;
      }).join('')}</section>`;
    }).join('');
  }
  function collectAnswers() {
    const out = {};
    document.querySelectorAll('#examForm .eq').forEach((q) => {
      const id = q.dataset.id, pn = +q.dataset.part;
      if (pn === 1) { const c = q.querySelector('input[type=radio]:checked'); if (c) out[id] = c.value; }
      else if (pn === 2) { let s = ''; for (let i = 0; i < 4; i++) { const c = q.querySelector(`input[name="tf_${id}_${i}"]:checked`); s += c ? c.value : '-'; } if (s !== '----') out[id] = s; }
      else { const v = (q.querySelector('input[type=text]') || {}).value; if (v && v.trim()) out[id] = v.trim(); }
    });
    return out;
  }
  let EX = null;   // bài đang làm: { aid, endsAt (ms, giờ máy này), timer, saveT, dirty }
  const exKey = (aid) => 'tvta_exam:' + ((A.user() || {}).tk || '') + ':' + aid;
  function examStop() { if (EX) { clearInterval(EX.timer); clearTimeout(EX.saveT); } EX = null; }
  function examView(parts) {
    examStop();
    if (!A.user()) return `<h1>Đề kiểm tra</h1>${box('Em hãy <a href="#/login">đăng nhập</a> để làm bài kiểm tra.')}`;
    const aid = decodeURIComponent(parts[1] || '');
    return tAsync('exam_open', { aid }, (r) => examScreen(r, aid));
  }
  function examHead(a) {
    return `<p class="back"><a href="#/dashboard">← Tổng quan học tập</a></p><h1>Đề kiểm tra: ${a.lessons.map((id, i) => esc(lessonName(id, a.titles[i]))).join(', ')}</h1>`;
  }
  function examScreen(r, aid) {
    const a = r.assignment;
    if (r.state === 'closed') return examHead(a) + box('Đã hết hạn làm bài (' + esc(dt(a.due)) + '). Em chưa làm bài này.');
    if (r.state === 'ready') return examHead(a) + `<div class="card mint eintro">
      <p><b>${esc(r.parts)}</b> – thang điểm 10, đạt từ 7 điểm.</p>
      <p>Thời gian: <b>${a.limit ? a.limit + ' phút' : 'không giới hạn'}</b>${a.due ? ' · Hạn nộp: <b>' + esc(dt(a.due)) + '</b>' : ''}.</p>
      <p>⚠️ Em làm <b>một lần</b>; nếu dưới 7 điểm, em được học lại bài và <b>làm lại 1 lần</b> (đề mới, lấy điểm lần sau). Bấm "Bắt đầu" là bắt đầu tính giờ; bài làm được lưu tự động, tải lại trang vẫn làm tiếp được.${a.limit ? ' Hết giờ, bài được nộp tự động.' : ''}</p>
      ${a.note ? `<p>Lời dặn của giáo viên: ${esc(a.note)}</p>` : ''}
      <button class="btn" type="button" data-action="exstart" data-aid="${esc(aid)}">Bắt đầu làm bài</button></div>`;
    if (r.state === 'done') return examHead(a) + resultHTML(r.result, a);
    setTimeout(() => examRun(r, aid), 0);
    let local = {}; try { local = JSON.parse(localStorage.getItem(exKey(aid)) || '{}') || {}; } catch (e) { /* bỏ qua */ }
    const ans = Object.assign({}, r.answers || {}, local);
    return examHead(a) + (r.attempt >= 2 ? `<div class="anote">🔁 <b>Làm lại lần 2</b> – đề mới; điểm lần này thay điểm lần 1 (${num10(r.prevScore)}).</div>` : '') + `<div class="etimer" id="eTimer" aria-live="polite"></div>
      <form id="examForm" data-aid="${esc(aid)}">${paperHTML(r.items, 'do', ans, a.fmt)}
      <div class="esubmit"><p class="muted small" id="eSaved"></p><button class="btn" type="submit">Nộp bài</button></div></form>`;
  }
  function examRun(r, aid) {
    const skew = Date.now() - new Date(r.now).getTime();          // chênh giờ máy em và máy chủ
    EX = { aid, a: r.assignment, total: (r.items || []).length || 22, endsAt: r.endsAt ? new Date(r.endsAt).getTime() + skew : null, dirty: false };
    const tick = () => {
      const el = $('#eTimer'); if (!el || !EX) return examStop();
      const n = Object.keys(collectAnswers()).length;
      if (!EX.endsAt) { el.innerHTML = `Đã làm <b>${n}/${EX.total}</b> câu · không giới hạn thời gian`; return; }
      const left = Math.max(0, EX.endsAt - Date.now()), mm = Math.floor(left / 6e4), ss = Math.floor(left / 1e3) % 60;
      el.innerHTML = `⏱ Còn <b>${mm}:${String(ss).padStart(2, '0')}</b> · đã làm <b>${n}/${EX.total}</b> câu`; el.classList.toggle('warn', left < 5 * 6e4);
      if (left <= 0) { examSubmit(true); }
    };
    tick(); EX.timer = setInterval(tick, 1000);
    if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([$('#view')]).catch(() => {});
  }
  function examChanged() {
    if (!EX) return; const ans = collectAnswers();
    try { localStorage.setItem(exKey(EX.aid), JSON.stringify(ans)); } catch (e) { /* bỏ qua */ }
    clearTimeout(EX.saveT);
    EX.saveT = setTimeout(() => { if (!EX) return; A.api('exam_save', { aid: EX.aid, answers: collectAnswers() }).then(() => { const s = $('#eSaved'); if (s) s.textContent = 'Đã lưu bài làm lúc ' + new Date().toLocaleTimeString('vi-VN'); }).catch(() => { const s = $('#eSaved'); if (s) s.textContent = 'Chưa lưu được lên máy chủ (mất mạng?) – bài làm vẫn giữ trên máy này.'; }); }, 2500);
  }
  function examSubmit(auto) {
    if (!EX || EX.sending) return;
    const ans = collectAnswers(), n = Object.keys(ans).length;
    if (!auto && !confirm(n < EX.total ? `Em mới làm ${n}/${EX.total} câu. Nộp bài ngay? Nộp rồi không làm lại được.` : 'Nộp bài? Nộp rồi không làm lại được.')) return;
    EX.sending = true; const aid = EX.aid, asg = EX.a; clearInterval(EX.timer);
    const btn = document.querySelector('#examForm button[type=submit]'); if (btn) { btn.disabled = true; btn.textContent = 'Đang nộp…'; }
    A.api('exam_submit', { aid, answers: ans }).then((r) => {
      examStop(); try { localStorage.removeItem(exKey(aid)); } catch (e) { /* bỏ qua */ }
      A.refresh(); $('#view').innerHTML = examHead(asg) + resultHTML(r.result, asg); window.scrollTo(0, 0); afterT();
    }).catch((e) => { EX.sending = false; if (btn) { btn.disabled = false; btn.textContent = 'Nộp bài'; } alert(e.message + ' Bài làm vẫn giữ trên máy, em bấm Nộp bài lại.'); });
  }
  /* "Phần I: 2,5/3 · Phần II: …" theo phương án đề (bỏ phần không có câu) */
  function partsLine(x, f) {
    const mx = (f && f.max) || [3, 4, 3];
    return [x.p1, x.p2, x.p3].map((p, i) => (mx[i] ? `Phần ${['I', 'II', 'III'][i]}: ${num10(p)}/${num10(mx[i])}` : '')).filter(String).join(' · ');
  }
  /* 11/12/2026: điểm dưới 7 → gợi ý học lại đúng bài của đề kiểm tra */
  function relearnHTML(a) {
    const ids = (a && a.lessons) || []; if (!ids.length) return '';
    return `<div class="card lavender relearn"><p><b>📚 Gợi ý ôn lại</b></p><p>Điểm chưa đạt 7. Em nên học lại bài dưới đây, làm phần Luyện tập (mỗi lần làm lại máy sinh bộ câu mới) rồi hỏi thầy cô khi cần.</p>
      <div class="row">${ids.map((id, i) => { const l = byId(id); return l && !l.locked ? `<a class="btn" href="#/lesson/${encodeURIComponent(id)}">Học lại: ${esc(ttl(l))}</a>` : `<span class="muted">${esc((a.titles || [])[i] || id)}</span>`; }).join('')}</div></div>`;
  }
  /* 13/12/2026: dưới 7 điểm → học lại bài, đạt Kiểm tra qua bài ≥70% → làm lại 1 lần (lấy điểm lần 2) */
  function retakeHTML(rt, a) {
    const id = rt.lesson || (a.lessons || [])[0], l = id && byId(id), name = l ? ttl(l) : ((a.titles || [])[0] || id);
    if (rt.used) return `<div class="card lavender relearn"><p><b>📚 Ôn lại</b></p><p>Em đã dùng lượt làm lại của đề này. Em vẫn nên học lại bài để nắm chắc kiến thức.</p>${l ? `<a class="btn ghost" href="#/lesson/${encodeURIComponent(id)}">Học lại: ${esc(name)}</a>` : ''}</div>`;
    if (rt.overdue || !rt.allowed) return relearnHTML(a);
    return `<div class="card lavender relearn retake"><p><b>🔁 Em được làm lại bài kiểm tra 1 lần</b></p>
      <ol class="rsteps"><li class="${rt.studied ? 'done' : 'now'}"><b>Học lại bài</b> ${esc(name)} và làm <b>Kiểm tra qua bài</b> ở cuối bài, đạt từ ${rt.passMark}%.
        ${rt.studied ? '<span class="chip st-ok">✓ Đã đạt</span>' : (l ? `<br><a class="btn small" href="#/lesson/${encodeURIComponent(id)}">📚 Học lại bài</a>` : '')}</li>
      <li class="${rt.studied ? 'now' : ''}"><b>Làm lại bài kiểm tra</b> – đề mới cùng dạng, điểm lần 2 <b>thay điểm lần 1</b>.${a.due ? ' Làm trước hạn ' + esc(dt(a.due)) + '.' : ''}
        <br><button class="btn small" type="button" data-action="exretake" data-aid="${esc(a.id)}"${rt.studied ? '' : ' disabled'}>Làm lại bài kiểm tra</button>${rt.studied ? '' : ' <span class="muted small">(mở khi em đạt bước 1)</span>'}</li></ol></div>`;
  }
  function resultHTML(x, a) {
    return `${x.passed ? '' : (x.retake ? retakeHTML(x.retake, a) : relearnHTML(a))}<div class="card ${x.passed ? 'mint' : 'yellow'} eres"><div class="eresbig">${num10(x.total)}<small>/10</small></div>
      <div><p><b>${x.passed ? '🎉 Đạt' : 'Chưa đạt'}</b> (đạt từ 7 điểm)${/Hết giờ/.test(x.status || '') ? ' · hết giờ, bài được nộp tự động' : ''}</p>
      <p class="small">${partsLine(x, x.fmt)}</p>${x.attempt >= 2 ? `<p class="small">Lần 2 · điểm lần 1: ${num10(x.prevScore)} (đã thay bằng điểm lần 2)</p>` : ''}</div></div>
      ${x.reveal ? '' : `<p class="anote">${x.retake && x.retake.allowed ? 'Đáp án và lời giải sẽ hiện sau khi em làm lại (hoặc sau hạn nộp), để em tự học lại bài trước.' : `Đáp án và lời giải sẽ hiện sau hạn nộp (${esc(dt(x.due))}) để các bạn chưa làm không biết trước.`}</p>`}
      ${paperHTML(x.items, 'result', null, x.fmt)}`;
  }
  function examReport(r) {
    const f = r.assignment.fmt || { name: '22 câu', desc: '', pts: [0.25, 1, 0.5], max: [3, 4, 3] }, PN = ['I', 'II', 'III'], show = [0, 1, 2].filter((i) => f.max[i]);
    const a = r.assignment, rows = r.rows || [], act = rows.filter((x) => x.active), done = act.filter((x) => x.status === 'xong' || x.status === 'muon');
    const sc = done.map((x) => x.score10), avg = sc.length ? sc.reduce((s2, x) => s2 + x, 0) / sc.length : null, passN = done.filter((x) => x.passed).length;
    const bands = [[9, 11, 'Từ 9 trở lên'], [7, 9, '7 – dưới 9'], [5, 7, '5 – dưới 7'], [0, 5, 'Dưới 5']].map((b) => [b[2], sc.filter((x) => x >= b[0] && x < b[1]).length]);
    const mx = Math.max(1, ...bands.map((b) => b[1]));
    return `<p class="back"><a href="#/teacher">← Giáo viên</a></p><h1>Bảng điểm lớp ${esc(a.lop)}</h1>
    <p><span class="chip kind-exam">Đề kiểm tra</span> ${a.lessons.map((id, i) => link(id) || esc(a.titles[i])).join(', ')} · <a href="#/teacher/preview/${encodeURIComponent(a.lessons[0])}/${a.fmt ? a.fmt.id : 1}">xem đề mẫu</a></p>
    <p class="muted">Giao lúc ${esc(dt(a.created))} · ${esc(dueText(a.due))} · ${a.limit ? a.limit + ' phút' : 'không giới hạn thời gian'} · ${esc(f.name)}${a.note ? ' · ' + esc(a.note) : ''}</p>
    <div class="grid tstats"><div class="card blue"><small>Đã nộp</small><div class="stat">${done.length}/${act.length}</div></div>
      <div class="card mint"><small>Điểm trung bình</small><div class="stat">${num10(avg)}</div></div>
      <div class="card lavender"><small>Đạt từ 7 điểm</small><div class="stat">${passN}/${act.length}</div></div></div>
    ${sc.length ? `<div class="tbands">${bands.map((b) => `<div><span>${b[0]}</span><i style="width:${Math.round(100 * b[1] / mx)}%"></i><b>${b[1]}</b></div>`).join('')}</div>` : ''}
    <div class="row tactions"><button class="btn ghost" type="button" data-action="trefresh">↻ Làm mới</button><button class="btn ghost" type="button" data-action="tcsv">Tải bảng điểm (Excel)</button><button class="btn ghost" type="button" data-action="tsort">Sắp theo điểm</button>
      ${a.by && A.user() && a.by.toLowerCase() === A.user().tk.toLowerCase() ? `<button class="btn ghost danger" type="button" data-action="tremove" data-id="${esc(a.id)}">Xoá lần giao này</button>` : ''}</div>
    <div class="twrap"><table class="ttable" id="tReport"><thead><tr><th>STT</th><th>Họ và tên</th>${show.map((i) => `<th>Phần ${PN[i]}<br><small>/${num10(f.max[i])}</small></th>`).join('')}<th>Điểm<br><small>/10</small></th><th>Trạng thái</th><th>Nộp lúc</th><th></th></tr></thead>
    <tbody>${rows.map((x) => `<tr class="${x.active ? '' : 'off'}" data-score="${x.score10 == null ? -1 : x.score10}" data-stt="${esc(x.stt)}"><td>${esc(x.stt)}</td><td class="tname">${esc(x.ten)}</td>
      ${show.map((i) => `<td>${x.parts ? num10(x.parts[i]) : '–'}</td>`).join('')}<td><b>${num10(x.score10)}</b></td>
      <td><span class="chip ${ST[x.status][1]}">${x.status === 'xong' ? 'Đã nộp' : x.status === 'dang' ? 'Đang làm' : ST[x.status][0]}</span>${x.passed ? ' <span class="chip st-ok">Đạt</span>' : ''}${x.attempts >= 2 ? ` <span class="chip">Lần 2 · lần 1: ${num10(x.prevScore)}</span>` : ''}</td><td>${x.status === 'xong' || x.status === 'muon' ? esc(dt(x.last)) : ''}</td>
      <td>${x.status === 'xong' || x.status === 'muon' ? `<a class="btn small ghost" href="#/teacher/paper/${encodeURIComponent(a.id)}/${encodeURIComponent(x.tk)}">Xem bài</a>` : ''}</td></tr>`).join('')}</tbody></table></div>
    <p class="muted small">Đề ${esc(f.name)}: Phần I ${num10(f.pts[0])} điểm/câu; Phần II mỗi câu ${num10(f.pts[1])} điểm (đúng 1 ý ${num10(0.1 * f.pts[1])} – 2 ý ${num10(0.25 * f.pts[1])} – 3 ý ${num10(0.5 * f.pts[1])} – 4 ý ${num10(f.pts[1])})${f.max[2] ? `; Phần III ${num10(f.pts[2])} điểm/câu` : ''}. Học sinh hết giờ mà chưa nộp: máy chấm phần đã lưu.</p>`;
  }
  function paperTeacher(x, aid) {
    return `<p class="back"><a href="#/teacher/a/${encodeURIComponent(aid)}">← Bảng điểm</a></p><h1>Bài làm: ${esc(x.tk)}</h1>
      <div class="card mint eres"><div class="eresbig">${num10(x.total)}<small>/10</small></div><div><p class="small">${partsLine(x, x.fmt)} · ${esc(x.status)}</p></div></div>
      ${paperHTML(x.items, 'result', null, x.fmt)}`;
  }

  /* ===== HỌC SINH: bài được giao ===== */
  function assignBox(compact) {
    if (!A.user() || A.isTeacher()) return '';
    const st = A.assignments(); if (!st || !st.list) return '';
    const open = st.list.filter((a) => !(a.mine && (a.mine.status === 'xong' || a.mine.status === 'muon')) && !(a.due && new Date(a.due) < Date.now() - 14 * 864e5));
    const list = compact ? open : st.list;
    if (!list.length) return compact ? '' : `<h2>Bài được giao</h2>${box('Chưa có bài nào được giao.')}`;
    return `<h2>Bài được giao${open.length ? ` <span class="badge">${open.length}</span>` : ''}</h2><div class="alist">${list.slice(0, compact ? 4 : 30).map((a) => {
      const m = a.mine || {}, s = ST[m.status] || ST.chua, over = a.due && new Date(a.due) < new Date();
      return `<div class="aitem${over && m.status !== 'xong' ? ' over' : ''}">
        <span class="chips"><span class="chip kind-${a.kind}">${esc(KIND[a.kind] || a.kindVi)}</span><span class="chip ${s[1]}">${s[0]}${m.score != null ? ' · ' + pct(m.score) : ''}</span>${m.passed ? '<span class="chip st-ok">Đạt</span>' : ''}</span>
        <div class="alessons">${a.lessons.map((id, i) => link(id) || esc(a.titles[i])).join('<br>')}</div>
        <small>${esc(dueText(a.due))}${a.kind === 'exam' ? ' · ' + (a.fmt ? a.fmt.name + ' · ' : '') + (a.limit ? a.limit + ' phút' : 'không giới hạn thời gian') + ' · làm 1 lần' : ''}${a.note ? ' · Lời dặn: ' + esc(a.note) : ''}</small>
        ${a.kind === 'exam' ? `<span class="row"><a class="btn small${m.status === 'xong' || m.status === 'muon' ? ' ghost' : ''}" href="#/exam/${encodeURIComponent(a.id)}">${m.status === 'xong' || m.status === 'muon' ? 'Xem kết quả' : m.status === 'dang' ? 'Làm tiếp' : 'Làm bài kiểm tra'}</a>${(m.status === 'xong' || m.status === 'muon') && m.passed === false && a.lessons[0] && byId(a.lessons[0]) && !(m.retake && m.retake.studied && m.retake.allowed) ? `<a class="btn small" href="#/lesson/${encodeURIComponent(a.lessons[0])}">📚 Học lại bài</a>` : ''}${m.retake && m.retake.allowed && m.retake.studied ? `<a class="btn small" href="#/exam/${encodeURIComponent(a.id)}">🔁 Làm lại bài kiểm tra</a>` : ''}</span>${m.retake && m.retake.allowed ? `<small class="rhint">${m.retake.studied ? 'Em đã học lại xong – được làm lại 1 lần, lấy điểm lần 2.' : 'Dưới 7 điểm: học lại bài, đạt Kiểm tra qua bài từ 70% để được làm lại 1 lần.'}</small>` : ''}${m.attempt >= 2 && m.prevScore != null ? `<small>Lần 2 · điểm lần 1: ${num10(m.prevScore)}</small>` : ''}` : ''}</div>`; }).join('')}</div>`;
  }
  function assignNoteFor(id) {
    if (!A.user() || A.isTeacher()) return '';
    const st = A.assignments(), rt = st && st.list && st.list.find((x) => x.kind === 'exam' && x.lessons[0] === id && x.mine && x.mine.retake && x.mine.retake.allowed);
    if (rt) return `<div class="anote">🔁 Em đang học lại để <b>làm lại đề kiểm tra</b>: ${rt.mine.retake.studied ? '<b>đã đạt</b> – <a href="#/exam/' + encodeURIComponent(rt.id) + '">làm lại bài kiểm tra ngay</a>.' : 'học bài rồi làm <a href="#" data-action="gotest">Kiểm tra qua bài</a> ở cuối bài, đạt từ 70% để mở lượt làm lại.'}</div>`;
    const a = st && st.list && st.list.find((x) => x.lessons.indexOf(id) >= 0 && !(x.mine && x.mine.status === 'xong'));
    return a ? `<div class="anote">📌 Bài được giao: <b>${esc(KIND[a.kind] || a.kindVi)}</b> · ${esc(dueText(a.due))}${a.kind === 'test' ? ' · làm bài <a href="#" data-action="gotest">Kiểm tra qua bài</a> ở cuối bài' : ''}</div>` : '';
  }

  function render() {
    const [path, qs] = (location.hash.slice(1) || '/').split('?');
    const params = new URLSearchParams(qs || ''), parts = path.split('/').filter(Boolean), route = parts[0] || 'home';
    const view = $('#view'); currentId = null; if (route !== 'exam') examStop();
    if (window.BotLab && window.BotLab.state().running && !(route === 'teacher' && parts[1] === 'bots')) window.BotLab.stop();   // rời trang kiểm thử thì dừng bot
    scopeGrades();
    document.body.classList.toggle('gated', !error && needGate());
    if (error) view.innerHTML = `<h1>Không tải được dữ liệu</h1>${box(esc(error))}`;
    else if (needGate()) { view.innerHTML = gateView(); closeMenu(); window.scrollTo(0, 0); return; }
    else if (route === 'home') view.innerHTML = home();
    else if (route === 'dashboard') view.innerHTML = dashboard();
    else if (route === 'courses') view.innerHTML = courses(params);
    else if (route === 'vocab') view.innerHTML = vocabView(params);
    else if (route === 'progress') view.innerHTML = progressView();
    else if (route === 'login') view.innerHTML = loginView();
    else if (route === 'teacher') { view.innerHTML = teacherView(parts, params); if (window.BotLab && $('#bLive')) window.BotLab.mount(); }
    else if (route === 'exam') view.innerHTML = examView(parts);
    else if (route === 'lesson') {
      const id = decodeURIComponent(parts[1] || ''), l = byId(id);
      view.innerHTML = lessonView(id);
      if (l) { P.recordView(id); afterLesson(l); }
    } else view.innerHTML = `<h1>Không tìm thấy trang</h1>${box('<a href="#/">Về trang chủ</a>')}`;
    guestBar();
    document.querySelectorAll('#side [data-nav]').forEach((a) => a.classList.toggle('on', a.dataset.nav === (route === 'lesson' ? 'courses' : route) && !(route === 'courses' && (params.get('stage') || params.get('grade')))));
    if (!error) quickMenu(route, params);
    const TT = { exam: 'Đề kiểm tra', teacher: 'Giáo viên', home: 'Trang chủ', dashboard: 'Tổng quan học tập', courses: 'Chương trình học', vocab: 'Từ vựng Toán học', progress: 'Tiến độ học tập', login: 'Tài khoản' };
    const lt = route === 'lesson' && currentId && byId(currentId) ? ttl(byId(currentId)) : '';
    document.title = (lt || TT[route] || 'Trang chủ') + ' – Toán và Tiếng Anh';
    closeMenu(); if (keepScroll != null) { window.scrollTo(0, keepScroll); keepScroll = null; } else window.scrollTo(0, 0);
    if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([view]).catch(() => {});
  }
  function closeMenu() { document.body.classList.remove('menu-open'); $('#menuBtn').setAttribute('aria-expanded', 'false'); }

  document.addEventListener('submit', (e) => {
    const f = e.target;
    if (f.id === 'aImportForm' || f.id === 'aStuForm' || f.id === 'aTeaForm') {
      e.preventDefault(); const d = new FormData(f), btn = f.querySelector('button[type=submit]');
      const out = $(f.id === 'aImportForm' ? '#aImportOut' : f.id === 'aStuForm' ? '#aStuOut' : '#aTeaOut');
      let call;
      if (f.id === 'aImportForm') {
        const rows = parseRows(d.get('rows'));
        if (!rows.length) { out.innerHTML = box('Chưa có dòng nào hợp lệ.'); return; }
        if (!confirm('Tạo ' + rows.length + ' tài khoản cho lớp ' + d.get('lop').toUpperCase() + '?')) return;
        call = A.api('a_import', { lop: d.get('lop'), rows }).then((r) => newAccTable(r.created, r.lop) + (r.skipped.length ? `<p class="muted">Bỏ qua ${r.skipped.length} em đã có tài khoản: ${r.skipped.map((x) => esc(x.ten) + (x.tk ? ' (' + esc(x.tk) + ')' : '')).join(', ')}.</p>` : ''));
      } else if (f.id === 'aStuForm') {
        call = A.api('a_student', { isNew: true, ten: d.get('ten'), lop: d.get('lop'), stt: d.get('stt'), ma: d.get('ma'), tk: d.get('tk').trim() }).then((r) => newAccTable([Object.assign({ ma: d.get('ma') }, r)], r.lop));
      } else {
        const lops = String(d.get('lops') || ''), all = /^t[aấ]t c[aả]$/i.test(lops.trim());
        call = A.api('a_teacher', { isNew: true, ten: d.get('ten'), tk: d.get('tk').trim(), lops: all ? '' : lops, all }).then((r) => newAccTable([r], ''));
      }
      btn.disabled = true; out.innerHTML = '<p class="muted">Đang tạo…</p>';
      call.then((html) => { out.innerHTML = html; f.reset(); }).catch((err) => { out.innerHTML = box(esc(err.message)); }).finally(() => { btn.disabled = false; });
      return;
    }
    if (f.id === 'loginForm') {
      e.preventDefault(); const d = new FormData(f), btn = f.querySelector('button[type=submit]'), msg = $('#loginMsg');
      btn.disabled = true; btn.textContent = 'Đang đăng nhập…'; msg.textContent = '';
      const fromGate = document.body.classList.contains('gated');
      A.login(d.get('user').trim(), d.get('pass').trim()).then(() => { acctUI(); offerGuestImport(); if (A.isTeacher()) { if (location.hash === '#/teacher') render(); else go('/teacher'); } else if (fromGate) render(); else go('/dashboard'); })
        .catch((err) => { msg.textContent = err.message; btn.disabled = false; btn.textContent = 'Đăng nhập'; });
      return;
    }
    if (f.id === 'examForm') { e.preventDefault(); examSubmit(false); return; }
    if (f.id === 'assignForm') {
      e.preventDefault(); const d = new FormData(f), btn = f.querySelector('button[type=submit]'), msg = $('#assignMsg');
      const lops = d.getAll('lop'), ids = [...picked].filter((id) => byId(id));
      if (!lops.length) { msg.textContent = 'Hãy chọn ít nhất một lớp.'; return; }
      if (!ids.length) { msg.textContent = 'Hãy chọn ít nhất một bài học.'; return; }
      const dueV = String(d.get('due') || ''), due = dueV ? new Date(dueV) : null;
      if (due && due < new Date()) { msg.textContent = 'Hạn nộp phải sau thời điểm hiện tại.'; return; }
      btn.disabled = true; btn.textContent = 'Đang giao…'; msg.textContent = '';
      if (d.get('kind') === 'exam' && ids.length !== 1) { msg.textContent = 'Đề kiểm tra: chọn đúng một bài.'; btn.disabled = false; btn.textContent = 'Giao bài'; return; }
      A.api('t_assign', { lops, kind: d.get('kind'), limit: d.get('kind') === 'exam' ? +(d.get('limit') || 0) : 0, fmt: +(d.get('fmt') || 1), lessons: ids.map((id) => ({ id, title: lessonName(id) })), due: due ? due.toISOString() : '', note: String(d.get('note') || '').trim() })
        .then(() => { picked.clear(); go('/teacher'); })
        .catch((err) => { msg.textContent = err.message; btn.disabled = false; btn.textContent = 'Giao bài'; });
      return;
    }
    if (f.id === 'passForm') {
      e.preventDefault(); const d = new FormData(f), btn = f.querySelector('button[type=submit]'), msg = $('#passMsg');
      const o = String(d.get('old')).trim(), n1 = String(d.get('new1')).trim(), n2 = String(d.get('new2')).trim();
      msg.className = 'err'; msg.textContent = '';
      if (n1.length < 6 || n1.length > 30) { msg.textContent = 'Mật khẩu mới phải dài từ 6 đến 30 kí tự.'; return; }
      if (/\s/.test(n1)) { msg.textContent = 'Mật khẩu mới không được có dấu cách.'; return; }
      if (n1 !== n2) { msg.textContent = 'Hai lần nhập mật khẩu mới không giống nhau.'; return; }
      if (n1 === o) { msg.textContent = 'Mật khẩu mới phải khác mật khẩu hiện tại.'; return; }
      btn.disabled = true; btn.textContent = 'Đang đổi…';
      A.changePass(o, n1).then(() => { f.reset(); msg.className = 'ok-msg'; msg.textContent = 'Đã đổi mật khẩu. Lần sau đăng nhập bằng mật khẩu mới.'; })
        .catch((err) => { msg.textContent = err.message; })
        .then(() => { btn.disabled = false; btn.textContent = 'Đổi mật khẩu'; });
      return;
    }
    if (f.id === 'searchForm') { e.preventDefault(); go('/courses', { q: $('#q').value.trim() }); }
    else if (f.id === 'filterForm') { e.preventDefault(); const d = new FormData(f); go('/courses', { q: d.get('q').trim(), stage: d.get('grade') ? '' : d.get('stage'), grade: d.get('grade'), category: d.get('category') }); }
    else if (f.id === 'vocabForm') { e.preventDefault(); const d = new FormData(f); go('/vocab', { g: d.get('g'), lid: d.get('lid') || '', q: d.get('q').trim() }); }
  });
  document.addEventListener('input', (e) => { if (e.target.closest && e.target.closest('#examForm') && e.target.type === 'text') examChanged(); });
  document.addEventListener('change', (e) => {
    if (e.target.id === 'gradeSel') { P.setGrade(+e.target.value); render(); }
    else if (e.target.id === 'tGrade') { $('#tLessons').innerHTML = lessonChecks(e.target.value); }
    else if (e.target.id === 'rankWeek') { location.hash = '#/teacher/rank/' + encodeURIComponent(e.target.dataset.lop) + '?w=' + e.target.value; }
    else if (e.target.name === 'lesson' && e.target.closest('#assignForm')) {
      if (e.target.checked) {
        if (curKind() === 'exam') { picked.clear(); picked.add(e.target.value); syncAssignForm(); }
        else if (picked.size >= 10) { e.target.checked = false; alert('Mỗi lần giao tối đa 10 bài.'); } else picked.add(e.target.value);
      } else { picked.delete(e.target.value); if (curKind() === 'exam') syncAssignForm(); }
    }
    else if (e.target.name === 'kind' && e.target.closest('#assignForm')) { $('#kindHint').textContent = KIND_HINT[e.target.value] || ''; syncAssignForm(); }
    else if (e.target.closest && e.target.closest('#examForm')) examChanged();
    else if (e.target.form && e.target.form.id === 'vocabForm' && e.target.tagName === 'SELECT') {   // đổi lớp/bài là lọc ngay
      const d = new FormData(e.target.form); go('/vocab', { g: d.get('g'), lid: e.target.name === 'g' ? '' : (d.get('lid') || ''), q: d.get('q').trim() });
    }
  });
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-action]'); if (!b) return;
    if (b.dataset.action === 'say') { say(b.dataset.say || ''); return; }
    if (b.dataset.action === 'tcsv') { tableCsv(); return; }
    if (b.dataset.action === 'exstart') {
      if (!confirm('Bắt đầu làm bài? Em chỉ được làm một lần' + '.')) return;
      b.disabled = true; b.textContent = 'Đang phát đề…';
      A.api('exam_start', { aid: b.dataset.aid }).then((r) => { $('#view').innerHTML = examScreen(r, b.dataset.aid); window.scrollTo(0, 0); })
        .catch((err) => { alert(err.message); b.disabled = false; b.textContent = 'Bắt đầu làm bài'; });
      return;
    }
    if (b.dataset.action === 'exretake') {
      if (!confirm('Làm lại bài kiểm tra? Đây là lượt làm lại duy nhất; điểm lần này sẽ thay điểm lần 1.')) return;
      b.disabled = true; b.textContent = 'Đang phát đề mới…';
      A.api('exam_retake', { aid: b.dataset.aid }).then((r) => { $('#view').innerHTML = examScreen(r, b.dataset.aid); window.scrollTo(0, 0); A.refresh(); })
        .catch((err) => { alert(err.message); b.disabled = false; b.textContent = 'Làm lại bài kiểm tra'; });
      return;
    }
    if (b.dataset.action === 'trefresh') { keepScroll = window.pageYOffset; render(); return; }
    if (b.dataset.action === 'tsort') {   // sắp theo điểm ↔ theo STT
      const tb = $('#tReport tbody'); if (!tb) return; const byScore = b.dataset.on !== '1'; b.dataset.on = byScore ? '1' : '';
      b.textContent = byScore ? 'Sắp theo STT' : 'Sắp theo điểm';
      [...tb.rows].sort((x, y) => (byScore ? (+y.dataset.score) - (+x.dataset.score) : (+x.dataset.stt) - (+y.dataset.stt))).forEach((r) => tb.appendChild(r));
      return;
    }
    if (b.dataset.action === 'tremove') {
      if (!confirm('Xoá lần giao bài này? Học sinh sẽ không thấy bài này nữa (kết quả làm bài vẫn giữ trong HoatDong).')) return;
      b.disabled = true; A.api('t_remove', { id: b.dataset.id }).then(() => go('/teacher')).catch((err) => { alert(err.message); b.disabled = false; });
      return;
    }
    if (b.dataset.action === 'aactive') {
      const on = b.dataset.on === '1';
      if (!on && !confirm('Khóa tài khoản ' + b.dataset.tk + '? Người dùng sẽ không đăng nhập được cho tới khi mở khóa.')) return;
      b.disabled = true; A.api('a_active', { who: b.dataset.who, tk: b.dataset.tk, active: on }).then(() => render()).catch((err) => { alert(err.message); b.disabled = false; });
      return;
    }
    if (b.dataset.action === 'areset') {
      if (!confirm('Cấp mật khẩu mới cho ' + b.dataset.ten + '? Mật khẩu cũ sẽ không dùng được nữa.')) return;
      b.disabled = true; A.api('a_reset', { who: b.dataset.who, tk: b.dataset.tk }).then((r) => { b.outerHTML = `<span class="newpass">Mật khẩu mới: <b>${esc(r.pass)}</b></span>`; })
        .catch((err) => { alert(err.message); b.disabled = false; });
      return;
    }
    if (b.dataset.action === 'aedit') {
      const ten = prompt('Họ và tên:', b.dataset.ten); if (ten == null) return;
      const lop = prompt('Lớp (đổi lớp nếu học sinh chuyển lớp):', b.dataset.lop); if (lop == null) return;
      const stt = prompt('STT:', b.dataset.stt); if (stt == null) return;
      b.disabled = true; A.api('a_student', { tk: b.dataset.tk, ten, lop, stt, ma: b.dataset.ma }).then(() => render()).catch((err) => { alert(err.message); b.disabled = false; });
      return;
    }
    if (b.dataset.action === 'ateaedit') {
      const lops = prompt('Các lớp của ' + b.dataset.ten + ' (cách nhau dấu phẩy; ghi "Tất cả" cho quản trị):', b.dataset.lops); if (lops == null) return;
      const all = /^t[aấ]t c[aả]$/i.test(lops.trim());
      b.disabled = true; A.api('a_teacher', { tk: b.dataset.tk, ten: b.dataset.ten, lops: all ? '' : lops, all }).then(() => render()).catch((err) => { alert(err.message); b.disabled = false; });
      return;
    }
    if (b.dataset.action === 'treset') {
      if (!confirm('Cấp mật khẩu mới cho ' + b.dataset.ten + '? Mật khẩu cũ sẽ không dùng được nữa.')) return;
      b.disabled = true; A.api('t_resetPass', { tk: b.dataset.tk }).then((r) => { b.outerHTML = `<span class="newpass">Mật khẩu mới: <b>${esc(r.pass)}</b></span>`; })
        .catch((err) => { alert(err.message); b.disabled = false; });
      return;
    }
    if (b.dataset.action === 'menu') {
      const open = document.body.classList.toggle('menu-open'); b.setAttribute('aria-expanded', String(open));
    } else if (b.dataset.action === 'closemenu') {
      closeMenu();
    } else if (b.dataset.action === 'complete') {
      if (!P.markComplete(b.dataset.id)) alert('Không lưu được tiến độ. Trình duyệt có thể đang chặn LocalStorage.');
      completeUI();
    } else if (b.dataset.action === 'guest') {
      setGuest(true); acctUI(); render();
    } else if (b.dataset.action === 'logout') {
      b.disabled = true; A.logout().then(() => { setGuest(false); acctUI(); go('/'); render(); });
    } else if (b.dataset.action === 'gotest') {
      e.preventDefault();
      try { const f = $('#lessonFrame'), t = f && f.contentDocument.getElementById('ktqb'); if (t) window.scrollTo({ top: window.pageYOffset + f.getBoundingClientRect().top + t.getBoundingClientRect().top - 140, behavior: 'smooth' }); } catch (err) { /* bỏ qua */ }
    } else if (b.dataset.action === 'reset') {
      if (confirm('Xóa toàn bộ tiến độ đã lưu trên trình duyệt này?')) { P.reset(); render(); }
    }
  });
  /* Nhận xác nhận hoàn thành từ bài học nhúng trong iframe (chỉ cùng origin, đúng iframe, đúng bài) */
  window.addEventListener('message', (e) => {
    if (e.origin !== location.origin) return;
    const f = $('#lessonFrame');
    if (!f || e.source !== f.contentWindow) return;
    const d = e.data;
    if (!d || d.type !== 'mathbridge:lesson-complete' || d.lessonId !== currentId) return;
    P.markComplete(d.lessonId, d.lang); completeUI();
  });
  let keepScroll = null;   // "Xem thêm" ở trang Từ vựng: giữ nguyên vị trí cuộn
  document.addEventListener('click', (e) => { const a = e.target.closest && e.target.closest('a[data-keep-scroll]'); if (a) keepScroll = window.pageYOffset; }, true);
  window.addEventListener('hashchange', render);
  window.addEventListener('storage', (e) => { if (e.key === P.KEY && !currentId) render(); });
  A.onChange(() => { acctUI(); const r = (location.hash.slice(1) || '/').split('?')[0].split('/')[1] || 'home';
    if (needGate() && !document.body.classList.contains('gated')) render(); else if (currentId) completeUI(); else if (['dashboard', 'progress'].indexOf(r) >= 0 || (r === 'login' && !document.getElementById('loginForm'))) render(); });

  const NC = { cache: 'no-cache' };   /* luôn hỏi lại máy chủ: bài mới đẩy lên GitHub hiện ngay, không bị bản cũ trong bộ nhớ đệm */
  async function init() {
    try {
      const [a, b, c] = await Promise.all([fetch('lessons.json', NC), fetch('data/vocab.json', NC), fetch('config/model.json', NC)]);
      if (c.ok) { try { const m = await c.json(); if (Array.isArray(m.stages) && m.stages.length) applyStages(m.stages); } catch (e) { /* dùng bản dự phòng */ } }
      if (!a.ok) throw new Error('lessons.json (mã ' + a.status + ')');
      lessons = await a.json();
      vocab = b.ok ? await b.json() : [];
      try { const r = await fetch('data/vocab-index.json', NC); if (r.ok) vidx = await r.json(); } catch (e) { /* không có chỉ mục: lọc "Tất cả" vẫn dùng được */ }
      try { const r = await fetch('data/exam/index.json', NC); if (r.ok) examIdx = await r.json(); } catch (e) { /* chưa có ngân hàng đề */ }
      if (!Array.isArray(lessons)) throw new Error('lessons.json phải là một mảng');
      const tmap = {}; lessons.forEach((l) => { tmap[l.id] = 'Lớp ' + l.grade + ' – ' + ttl(l); }); P.setTitles(tmap);
    } catch (e) {
      error = 'Hãy chạy website bằng máy chủ tĩnh (xem README.md), không mở trực tiếp file index.html. Chi tiết: ' + e.message;
    }
    acctUI(); render(); A.refresh(); if (window.CheckIn) setTimeout(window.CheckIn.maybe, 600);
  }
  /* Có bản web mới (đã đẩy lên GitHub) mà học sinh vẫn để trang cũ mở: khi quay lại tab thì tự tải lại trang.
     Không tải lại khi đang làm đề kiểm tra hoặc trang quản trị bot. */
  const myVer = (document.querySelector('script[src*="js/app.js"]') || {}).getAttribute ? document.querySelector('script[src*="js/app.js"]').getAttribute('src') : '';
  let verAt = Date.now();
  function checkVersion() {
    if (document.visibilityState !== 'visible' || Date.now() - verAt < 60000) return;
    verAt = Date.now();
    const route = (location.hash.slice(1) || '/').split('/')[1] || '';
    if (route === 'exam' || route === 'teacher') return;
    fetch('index.html', NC).then((r) => (r.ok ? r.text() : '')).then((t) => {
      const m = /src="(js\/app\.js[^"]*)"/.exec(t);
      if (m && myVer && m[1] !== myVer) location.reload();
    }).catch(() => {});
  }
  document.addEventListener('visibilitychange', checkVersion);
  init();
})();
