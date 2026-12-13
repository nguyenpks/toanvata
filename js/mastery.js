/* Toán và Tiếng Anh – BÀI KIỂM TRA QUA BÀI (10/12/2026). Nạp tự động bởi js/lesson-kit-v2.js.
   - Đề 20 câu: 8 Nhận biết + 8 Thông hiểu + 4 Vận dụng, rút từ ngân hàng data/mastery/<mã bài>.json
     (mỗi "dạng" có nhiều biến thể cùng mức độ, khác số liệu – sinh bởi tools/mastery_pool.py).
   - Đạt từ 70% (14/20) → ghi hoàn thành bài. Chưa đạt → làm đề mới tương đương, tối đa 5 lượt mỗi ngày.
   - Mỗi lần làm ưu tiên câu chưa gặp; đề đang làm dở được giữ khi tải lại trang (lượt đã tính khi bắt đầu).
   - Ngôn ngữ của đề theo Mức 1/2/3 đang chọn (cùng cơ chế .en/.vi của bài học). */
(function () {
  'use strict';
  var body = document.body, LID = body.getAttribute('data-lesson-id');
  if (!LID || document.querySelector('.mbl-test')) return;
  var PLAN = [['NB', 8], ['TH', 8], ['VD', 4]], PASS = 0.7, PER_DAY = 5;
  var DIFF = { NB: ['Recognition', 'Nhận biết'], TH: ['Understanding', 'Thông hiểu'], VD: ['Application', 'Vận dụng'] };
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var txi = window.mbTxi || function (en, vi) { return '<span class="txi"><span class="en">' + en + '</span><span class="vi">' + vi + '</span></span>'; };
  var txb = window.mbTxb || function (en, vi) { return '<div class="tx"><p class="en">' + en + '</p><p class="vi">' + vi + '</p></div>'; };
  var fit = function () { if (window.mbFit) window.mbFit(); };
  var typeset = function (el) { if (window.mbTypeset) window.mbTypeset(el); };
  var base = (function () { var s = $('script[src*="mastery.js"]'); return s ? s.getAttribute('src').replace(/js\/mastery\.js.*$/, '') : '../../../'; })();

  /* ---------- Lưu trạng thái ---------- */
  var KEY = 'tvta_test:' + LID;
  function today() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function load() {
    var s; try { s = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { s = {}; }
    if (s.day !== today()) { s.day = today(); s.n = 0; }
    s.seen = s.seen || []; s.hist = s.hist || []; s.best = s.best || 0;
    return s;
  }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* bị chặn: vẫn làm được bài */ } }

  /* ---------- Khung giao diện: chèn ngay sau phần Luyện tập ---------- */
  var practiceH = (function () {
    var q = $('.mbl-quiz'); if (!q) return null;
    for (var n = q; n; n = n.previousElementSibling || n.parentElement) { if (n.tagName === 'H2' && n.id) return n; if (n === body) break; }
    var hs = $$('article h2[id]'); for (var i = hs.length - 1; i >= 0; i--) if (hs[i].compareDocumentPosition(q) & 4) return hs[i];
    return null;
  })();
  var nextH = (function () { var hs = $$('article h2[id]'), i = hs.indexOf(practiceH); return i >= 0 ? hs[i + 1] || null : null; })();
  var sec = document.createElement('section');
  sec.className = 'mbl-test';
  sec.innerHTML = '<h2 id="ktqb"><span class="mbl-no">★</span><span>' + txi('Lesson Mastery Test', 'Kiểm tra qua bài') + '</span></h2><div class="mbl-test-body"></div>';
  if (nextH) nextH.parentNode.insertBefore(sec, nextH); else ($('article') || body).appendChild(sec);
  var tocLi = (function () {
    var ul = $('.mbl-toc'); if (!ul) return null;
    var after = practiceH ? $$('a', ul).filter(function (a) { return a.getAttribute('href') === '#' + practiceH.id; })[0] : null;
    var li = document.createElement('li'); li.className = 'mbl-toc-test';
    li.innerHTML = '<a href="#ktqb">0. ' + txi('Mastery Test', 'Kiểm tra qua bài') + '</a>';
    if (after) after.parentNode.parentNode.insertBefore(li, after.parentNode.nextSibling); else ul.appendChild(li);
    return li;
  })();
  if (window.mbRenumber) window.mbRenumber();
  var box = $('.mbl-test-body', sec);

  /* ---------- Ngân hàng ---------- */
  var pool = null;
  function getPool() {
    if (pool) return Promise.resolve(pool);
    return fetch(base + 'data/mastery/' + LID + '.json', { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) { pool = d; return d; });
  }
  function shuffle(a, rnd) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  /* Chọn đề: mỗi mức độ đủ số câu; ưu tiên dạng khác nhau và biến thể chưa gặp */
  function pick(d, st) {
    var seen = {}; st.seen.forEach(function (id, i) { seen[id] = i + 1; });
    var out = [];
    PLAN.forEach(function (pl) {
      var slots = shuffle(d.slots.filter(function (s) { return s.diff === pl[0]; }), Math.random);
      var score = function (s) { return s.variants.some(function (v) { return !seen[v.id]; }) ? 0 : 1; };
      slots.sort(function (a, b) { return score(a) - score(b); });
      var used = {}, got = 0;
      for (var pass = 0; pass < 3 && got < pl[1]; pass++) {
        for (var i = 0; i < slots.length && got < pl[1]; i++) {
          var s = slots[i], vs = shuffle(s.variants.slice(), Math.random);
          vs.sort(function (a, b) { return (seen[a.id] || 0) - (seen[b.id] || 0); });
          var v = vs.filter(function (x) { return !used[x.id]; })[0];
          if (!v || (pass === 0 && used['slot:' + s.id])) continue;
          used[v.id] = 1; used['slot:' + s.id] = 1; out.push({ d: pl[0], v: v }); got++;
        }
      }
    });
    return out;
  }

  /* ---------- Dựng câu ---------- */
  var qn = 0;
  function itemHTML(x, i) {
    var v = x.v, name = 'kt' + (++qn) + '_' + i, h = '<div class="mbl-item" data-type="' + v.type + '" data-answer="' + v.answer + '"' + (v.kind ? ' data-kind="' + v.kind + '"' : '') + ' data-vid="' + v.id + '">';
    h += '<div class="mbl-qtext"><b>' + (i + 1) + '.</b> <span class="mbl-diff mbl-diff-' + x.d + '">' + txi(DIFF[x.d][0], DIFF[x.d][1]) + '</span></div>' + v.q;
    if (v.type === 'mcq') h += '<div class="mbl-opts">' + v.options.map(function (o, k) { return '<label><input type="radio" name="' + name + '" value="' + 'abcd'[k] + '"><span>' + o + '</span></label>'; }).join('') + '</div>';
    else if (v.type === 'tf') h += '<div class="mbl-opts tf"><label><input type="radio" name="' + name + '" value="true"><span>' + txi('True', 'Đúng') + '</span></label><label><input type="radio" name="' + name + '" value="false"><span>' + txi('False', 'Sai') + '</span></label></div>';
    else h += (v.hint || '') + '<p><input class="mbl-input" type="text" inputmode="text" autocomplete="off" aria-label="Answer"></p>';
    return h + '<div class="mbl-fb" role="status" hidden></div><div class="mbl-explain" hidden>' + v.explain + '</div></div>';
  }
  function byId(d) { var m = {}; d.slots.forEach(function (s) { s.variants.forEach(function (v) { m[v.id] = { v: v, d: s.diff }; }); }); return m; }

  /* ---------- Màn hình giới thiệu ---------- */
  function intro(msg) {
    var st = load(), left = PER_DAY - st.n;
    var last = st.hist[st.hist.length - 1];
    var status = st.passed
      ? '<p class="mbl-test-ok">✅ ' + txi('Passed. Best score: ' + st.best + '%.', 'Đã qua bài. Điểm cao nhất: ' + st.best + '%.') + '</p>'
      : (last ? '<p>' + txi('Last attempt: ' + last.r + ' / ' + last.t + ' (' + last.p + '%). Best: ' + st.best + '%.', 'Lần gần nhất: ' + last.r + ' / ' + last.t + ' (' + last.p + '%). Cao nhất: ' + st.best + '%.') + '</p>' : '');
    box.innerHTML = (msg || '') +
      txb('20 questions: 8 recognition, 8 understanding, 4 application. Score at least 70% (14/20) to pass the lesson. If you do not pass, take a new test of the same difficulty with different numbers – at most ' + PER_DAY + ' attempts per day.',
          '20 câu: 8 câu Nhận biết, 8 câu Thông hiểu, 4 câu Vận dụng. Đạt từ 70% (14/20) là qua bài. Chưa đạt thì làm đề mới cùng mức độ, khác số liệu – tối đa ' + PER_DAY + ' lượt mỗi ngày.') +
      status +
      '<p class="mbl-test-left">' + txi('Attempts left today: ' + Math.max(0, left) + ' / ' + PER_DAY, 'Lượt còn lại hôm nay: ' + Math.max(0, left) + ' / ' + PER_DAY) + '</p>' +
      (st.cur ? '<button type="button" class="mbl-btn" data-kt="resume">' + txi('Continue the test', 'Làm tiếp đề đang làm') + '</button>'
        : left > 0 ? '<button type="button" class="mbl-btn" data-kt="start">' + txi(st.hist.length ? 'Start a new test' : 'Start the test', st.hist.length ? 'Làm đề mới' : 'Bắt đầu làm bài') + '</button>'
        : '<p class="mbl-test-wait">' + txi('No attempts left today. Review the lesson and come back tomorrow.', 'Hôm nay đã hết lượt. Em xem lại bài và quay lại vào ngày mai.') + '</p>');
    typeset(box); fit();
  }

  /* ---------- Làm bài ---------- */
  function render(list, st) {
    var html = '<div class="mbl-test-head">' + txi('Answer all 20 questions, then press Submit.', 'Trả lời đủ 20 câu rồi bấm Nộp bài.') + ' <span class="mbl-test-count"></span></div>';
    html += list.map(itemHTML).join('');
    html += '<div class="mbl-actions"><button type="button" class="mbl-btn" data-kt="submit">' + txi('Submit', 'Nộp bài') + '</button></div><div class="mbl-test-res" hidden></div>';
    box.innerHTML = html;
    var cur = st.cur || {}, ans = cur.ans || {};
    $$('.mbl-item', box).forEach(function (it, i) {
      var a = ans[i]; if (a == null) return;
      if (it.getAttribute('data-type') === 'short') $('.mbl-input', it).value = a;
      else { var o = $$('input', it).filter(function (x) { return x.value === a; })[0]; if (o) { o.checked = true; o.closest('label').classList.add('is-picked'); } }
    });
    countDone(); typeset(box); fit();
  }
  function answers() {
    return $$('.mbl-item', box).map(function (it) {
      if (it.getAttribute('data-type') === 'short') { var v = $('.mbl-input', it).value.trim(); return v || null; }
      var c = $('input:checked', it); return c ? c.value : null;
    });
  }
  function countDone() {
    var a = answers(), n = a.filter(function (x) { return x != null; }).length, el = $('.mbl-test-count', box);
    if (el) el.innerHTML = txi('Answered ' + n + ' / ' + a.length, 'Đã làm ' + n + ' / ' + a.length);
    return { n: n, total: a.length, a: a };
  }
  function keep() {
    var st = load(); if (!st.cur) return;
    var c = countDone(), m = {}; c.a.forEach(function (v, i) { if (v != null) m[i] = v; }); st.cur.ans = m; save(st);
  }
  box.addEventListener('change', keep);
  box.addEventListener('input', function (e) { if (e.target.classList.contains('mbl-input')) keep(); });

  function start() {
    var st = load();
    if (st.n >= PER_DAY) { intro(); return; }
    box.innerHTML = '<p class="muted">' + txi('Preparing your test…', 'Đang chuẩn bị đề…') + '</p>';
    getPool().then(function (d) {
      var list = pick(d, st);
      if (list.length < 20) throw new Error('pool');
      st.n += 1; st.cur = { ids: list.map(function (x) { return x.v.id; }), at: Date.now(), ans: {} };
      save(st); render(list, st);
      try { var y = sec.getBoundingClientRect().top; if (y < 0 || y > innerHeight) sec.scrollIntoView({ block: 'start' }); } catch (e) { /* bỏ qua */ }
    }).catch(function () {
      box.innerHTML = txb('The test bank for this lesson could not be loaded. Check your connection and try again.', 'Chưa tải được ngân hàng đề của bài này. Hãy kiểm tra kết nối mạng rồi thử lại.') +
        '<button type="button" class="mbl-btn" data-kt="start">' + txi('Try again', 'Thử lại') + '</button>';
    });
  }
  function resume() {
    var st = load(); if (!st.cur) { intro(); return; }
    getPool().then(function (d) {
      var m = byId(d), list = st.cur.ids.map(function (id) { return m[id] ? { v: m[id].v, d: m[id].d } : null; }).filter(Boolean);
      if (list.length !== st.cur.ids.length) { st.cur = null; save(st); intro(); return; }
      render(list, st);
    }).catch(function () { intro(); });
  }

  /* ---------- Chấm ---------- */
  function submit() {
    var c = countDone();
    if (c.n < c.total && !confirm('Còn ' + (c.total - c.n) + ' câu chưa trả lời. Vẫn nộp bài?')) return;
    var right = 0, items = $$('.mbl-item', box);
    items.forEach(function (it, i) {
      var type = it.getAttribute('data-type'), key = it.getAttribute('data-answer'), v = c.a[i], ok = false, fb = $('.mbl-fb', it);
      if (v != null) {
        if (type === 'short') ok = (window.mbGrade ? window.mbGrade(v, key, it.getAttribute('data-kind') || 'text') : (v === key)) === 'ok';
        else ok = v === key;
      }
      if (type !== 'short') $$('label', it).forEach(function (l) {
        var inp = $('input', l); l.classList.remove('is-picked');
        if (inp.value === key) l.classList.add('is-right'); else if (inp.checked) l.classList.add('is-wrong');
      });
      $$('input', it).forEach(function (x) { x.disabled = true; });
      it.setAttribute('data-state', ok ? 'correct' : 'wrong');
      fb.className = 'mbl-fb ' + (ok ? 'ok' : 'bad'); fb.hidden = false;
      fb.innerHTML = ok ? txi('Correct', 'Đúng') : (v == null ? txi('Not answered', 'Chưa trả lời') : txi('Incorrect', 'Sai')) +
        (type === 'short' && !ok ? ' – ' + txi('Answer: ', 'Đáp án: ') + '<b>' + key.split('|')[0] + '</b>' : '');
      $('.mbl-explain', it).hidden = false;
      if (ok) right++;
    });
    var total = items.length, pct = Math.round(1000 * right / total) / 10, passed = right >= Math.ceil(PASS * total - 1e-9);
    var st = load();
    st.hist.push({ at: Date.now(), r: right, t: total, p: pct, ok: passed });
    if (st.hist.length > 30) st.hist = st.hist.slice(-30);
    st.best = Math.max(st.best || 0, pct);
    st.seen = st.seen.concat(st.cur ? st.cur.ids : []).slice(-400);
    st.cur = null;
    if (passed) st.passed = true;
    save(st);
    if (window.MathBridgeProgress && window.MathBridgeProgress.recordQuiz)
      try { window.MathBridgeProgress.recordQuiz(LID, { level: 'KT', right: right, total: total, done: c.n, title: 'Kiểm tra qua bài' }); } catch (e) { /* bỏ qua */ }
    if (passed) complete();
    else {   /* chưa qua: phần Luyện tập đổi sang bộ câu mới (xem lesson-kit-v2.js, relearn) */
      try { localStorage.setItem('tvta_relearn:' + LID, String(Date.now())); } catch (e) { /* bỏ qua */ }
      if (window.mbRelearn) window.mbRelearn(true);
    }
    var left = PER_DAY - st.n, res = $('.mbl-test-res', box);
    $('[data-kt="submit"]', box).hidden = true;
    res.hidden = false;
    res.className = 'mbl-test-res ' + (passed ? 'pass' : 'fail');
    res.innerHTML = '<p class="big">' + right + ' / ' + total + ' (' + pct + '%)</p>' + (passed
      ? '<p>🎉 ' + txi('You passed! This lesson is now complete.', 'Chúc mừng! Em đã qua bài, bài học được ghi hoàn thành.') + '</p>'
      : txb('You need at least ' + Math.ceil(PASS * total) + ' / ' + total + '. Read the explanations below, review the lesson, then try a new test.',
            'Cần đạt ít nhất ' + Math.ceil(PASS * total) + ' / ' + total + ' câu. Em đọc lời giải bên dưới, xem lại bài rồi làm đề mới.') +
         txb('The Practice section now has a new set of questions of the same types – practise again before the next test.',
             'Phần Luyện tập đã được đổi sang bộ câu mới cùng dạng, cùng mức độ – em luyện lại trước khi làm đề mới.')) +
      '<p>' + txi('Attempts left today: ' + Math.max(0, left), 'Lượt còn lại hôm nay: ' + Math.max(0, left)) + '</p>' +
      (left > 0 ? '<button type="button" class="mbl-btn' + (passed ? ' ghost' : '') + '" data-kt="start">' + txi('New test', 'Làm đề mới') + '</button>' : '');
    box.insertBefore(res, box.firstChild.nextSibling);
    typeset(box); fit();
    try { res.scrollIntoView({ block: 'center' }); } catch (e) { /* bỏ qua */ }
  }
  function complete() {
    // 13/12/2026: gửi kèm mức ngôn ngữ đang học (Mức 1/2/3 → 5/8/10 điểm học tập)
    var lang = 1; try { lang = (window.mbLevel && window.mbLevel()) || parseInt(document.body.getAttribute('data-level'), 10) || 1; } catch (e) { /* bỏ qua */ }
    try { if (window.parent !== window) { window.parent.postMessage({ type: 'mathbridge:lesson-complete', lessonId: LID, test: true, lang: lang }, window.location.origin); return; } } catch (e) { /* bỏ qua */ }
    if (window.MathBridgeProgress) try { window.MathBridgeProgress.markComplete(LID, lang); } catch (e) { /* bỏ qua */ }
  }

  box.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('[data-kt]') : null; if (!b) return;
    var k = b.getAttribute('data-kt');
    if (k === 'start') start(); else if (k === 'resume') resume(); else if (k === 'submit') submit();
  });
  intro();
})();
