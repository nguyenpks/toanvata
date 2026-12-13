/* Lưu tiến độ học.
   - Chưa đăng nhập: lưu trên trình duyệt (LocalStorage, khóa "mathbridge_progress"), như trước.
   - Đã đăng nhập: lưu theo từng tài khoản (khóa "mathbridge_progress:<tên đăng nhập>") và gửi về
     máy chủ (Cloudflare Workers + D1; trước 12/12/2026 là Google Apps Script + Google Sheets). Đăng nhập ở máy khác sẽ tải lại tiến độ.
   Cấu trúc: { version:1, grade:10, lastLesson:"id", completed:{ "id":{completedAt:"ISO"} },
               history:[{id,type:"view"|"complete",at:"ISO"}], quiz:{ "id|mức":{attempts,best,last,lastAt} } }
   MathBridgeProgress.markComplete(id) chỉ gọi khi học sinh chủ động bấm xác nhận. */
(function (w) {
  'use strict';
  /* Địa chỉ máy chủ tài khoản. Từ 12/12/2026: Cloudflare Workers + D1 (server/cloudflare/), thay cho Apps Script.
     Để trống thì website chạy như cũ, không có đăng nhập. */
  var API = w.MATHBRIDGE_API || 'https://toanvata.toanvata.workers.dev/';
  var BASE = 'mathbridge_progress', SESSION = 'mathbridge_session', OUTBOX = 'mathbridge_outbox';
  var listeners = [];

  function ls(k, v) {
    try {
      if (v === undefined) return localStorage.getItem(k);
      if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v);
    } catch (e) { return null; }
    return true;
  }
  function session() { try { var s = JSON.parse(ls(SESSION)); return s && s.token && s.user ? s : null; } catch (e) { return null; } }
  function key() { var s = session(); return s ? BASE + ':' + s.user.tk.toLowerCase() : BASE; }
  function empty() { return { version: 1, grade: 10, completed: {}, history: [], quiz: {} }; }
  function load() {
    try {
      var d = JSON.parse(ls(key()));
      if (d && d.version === 1 && d.completed && d.history) { d.quiz = d.quiz || {}; return d; }
    } catch (e) { /* dữ liệu hỏng hoặc bị chặn: dùng dữ liệu rỗng */ }
    return empty();
  }
  function save(d) { return ls(key(), JSON.stringify(d)) === true; }
  function log(d, id, type) {
    d.history.unshift({ id: id, type: type, at: new Date().toISOString() });
    d.history = d.history.slice(0, 100);
  }
  function uid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 8); }
  function notify() { listeners.forEach(function (f) { try { f(); } catch (e) { /* bỏ qua */ } }); }

  /* ---------- Hàng đợi gửi lên máy chủ ---------- */
  function outbox() { var s = session(); if (!s) return null; try { return JSON.parse(ls(OUTBOX + ':' + s.user.tk.toLowerCase())) || []; } catch (e) { return []; } }
  function setOutbox(a) { var s = session(); if (s) ls(OUTBOX + ':' + s.user.tk.toLowerCase(), JSON.stringify(a.slice(-500))); }
  function queue(ev) {
    var a = outbox(); if (!a) return;
    ev.uid = uid(); ev.at = new Date().toISOString(); a.push(ev); setOutbox(a); flushSoon();
  }
  var timer = null, busy = false;
  function flushSoon() { if (!timer) timer = setTimeout(function () { timer = null; flush(); }, 800); }
  /* Đếm lượt truy cập: mỗi phiên trình duyệt gửi một lần (chỉ khi dùng máy chủ Cloudflare) */
  function hitOnce() {
    try {
      if (!/workers\.dev/.test(API) || w.sessionStorage.getItem('mb_hit')) return;
      w.sessionStorage.setItem('mb_hit', '1');
      var first = !w.localStorage.getItem('mb_dev'); if (first) w.localStorage.setItem('mb_dev', '1');
      var s = session(), role = s && s.user ? (s.user.role === 'gv' ? 'gv' : 'hs') : 'guest';
      setTimeout(function () { post({ action: 'hit', role: role, first: first }).catch(function () {}); }, 1500);
    } catch (e) {}
  }
  function post(body) {
    return fetch(API, { method: 'POST', body: JSON.stringify(body) }).then(function (r) { return r.json(); });
  }
  /* Ghép tiến độ trên máy chủ vào bản trên máy (lấy hợp các bài đã hoàn thành) */
  function merge(remote) {
    if (!remote) return;
    var d = load();
    Object.keys(remote.completed || {}).forEach(function (id) { var r = remote.completed[id], c = d.completed[id];
      if (!c) d.completed[id] = r; else if ((r.lv || 1) > (c.lv || 1)) c.lv = r.lv; });
    var seen = {}; d.history = (remote.history || []).concat(d.history).filter(function (h) {
      var k = h.id + h.type + h.at; if (seen[k]) return false; seen[k] = 1; return true;
    }).sort(function (a, b) { return a.at < b.at ? 1 : -1; }).slice(0, 100);
    if (remote.lastLesson && !d.lastLesson) d.lastLesson = remote.lastLesson;
    d.quiz = remote.quiz || d.quiz || {};
    save(d);
  }
  /* Bài giáo viên giao cho lớp (máy chủ gửi kèm mỗi lần đăng nhập/đồng bộ) – lưu theo tài khoản */
  function keepAssign(res) {
    var s = session(); if (!s || !res || !Array.isArray(res.assignments)) return;
    ls('tvta_assign:' + s.user.tk.toLowerCase(), JSON.stringify({ at: new Date().toISOString(), list: res.assignments }));
  }
  function handleAuth(res) {
    if (res && res.auth) { ls(SESSION, null); Account.status = 'Phiên đăng nhập hết hạn, hãy đăng nhập lại.'; notify(); return true; }
    return false;
  }
  function flush() {
    var s = session(); if (!API || !s || busy) return Promise.resolve();
    var a = outbox(); if (!a.length) return Promise.resolve();
    busy = true; var sending = a.slice(0, 100);
    return post({ action: 'sync', token: s.token, events: sending }).then(function (res) {
      busy = false;
      if (handleAuth(res)) return;
      if (!res.ok) throw new Error(res.error || 'Lỗi máy chủ');
      var rest = outbox().filter(function (e) { return !sending.some(function (x) { return x.uid === e.uid; }); });
      setOutbox(rest); merge(res.progress); keepAssign(res);
      Account.status = 'Đã lưu lên tài khoản lúc ' + new Date().toLocaleTimeString('vi-VN'); notify();
      if (rest.length) flushSoon();
    }).catch(function () {
      busy = false; Account.status = 'Chưa gửi được (mất mạng?). Tiến độ vẫn lưu trên máy và sẽ gửi lại sau.'; notify();
    });
  }

  var P = w.MathBridgeProgress = {
    get KEY() { return key(); },
    get: load,
    isComplete: function (id) { return !!load().completed[id]; },
    /* lang = mức ngôn ngữ lúc hoàn thành (1, 2, 3 → 5, 8, 10 điểm học tập); học lại ở mức cao hơn thì nâng mức */
    markComplete: function (id, lang) {
      lang = Math.max(1, Math.min(3, parseInt(lang, 10) || 1));
      var d = load(), c = d.completed[id], isNew = !c, up = !!c && lang > (c.lv || 1);
      if (isNew) { d.completed[id] = { completedAt: new Date().toISOString(), lv: lang }; log(d, id, 'complete'); }
      else if (up) { c.lv = lang; c.upAt = new Date().toISOString(); }
      var ok = save(d);
      if (isNew || up) queue({ type: 'complete', id: id, title: titleOf(id), lv: lang });
      return ok;
    },
    recordView: function (id) {
      var d = load(); log(d, id, 'view'); d.lastLesson = id; var ok = save(d);
      queue({ type: 'view', id: id, title: titleOf(id) });
      return ok;
    },
    /* Kết quả khi học sinh bấm "Nộp bài / Xem kết quả" ở phần luyện tập */
    recordQuiz: function (id, r) {
      /* bấm "Nộp bài" nhiều lần liên tiếp với cùng kết quả: chỉ ghi một lần (13/12/2026) */
      var sig = id + '|' + r.level + '|' + r.right + '|' + r.total + '|' + r.done, now = Date.now();
      if (P._lastQ && P._lastQ.sig === sig && now - P._lastQ.at < 15000) return;
      P._lastQ = { sig: sig, at: now };
      var d = load(), k = id + '|' + r.level, q = d.quiz[k] || (d.quiz[k] = { id: id, level: r.level, attempts: 0, best: 0, last: 0 });
      var pct = r.total ? Math.round(1000 * r.right / r.total) / 10 : 0;
      q.attempts++; q.last = pct; q.best = Math.max(q.best, pct); q.lastAt = new Date().toISOString();
      save(d);
      queue({ type: 'quiz', id: id, title: titleOf(id) || r.title, level: r.level, right: r.right, total: r.total, done: r.done });
    },
    setGrade: function (g) { var d = load(); d.grade = g; return save(d); },
    reset: function () { return save(empty()); }
  };
  var titles = {};
  function titleOf(id) {
    if (titles[id]) return titles[id];
    try { if (w.parent !== w && w.parent.MathBridgeProgress) return w.parent.MathBridgeProgress.titleOf(id); } catch (e) { /* khác origin */ }
    return '';
  }
  P.titleOf = titleOf;
  P.setTitles = function (map) { titles = map || {}; };

  /* ---------- Tài khoản ---------- */
  var Account = w.MathBridgeAccount = {
    enabled: !!API,
    server: API,
    status: '',
    user: function () { var s = session(); return s ? s.user : null; },
    login: function (user, pass) {
      if (!API) return Promise.reject(new Error('Website chưa bật đăng nhập.'));
      return post({ action: 'login', user: user, pass: pass }).then(function (res) {
        if (!res.ok) throw new Error(res.error || 'Đăng nhập không thành công.');
        ls(SESSION, JSON.stringify({ token: res.token, user: res.user }));
        merge(res.progress); keepAssign(res); Account.status = 'Đã tải tiến độ từ tài khoản.'; notify(); flush();
        return res.user;
      }, function () { throw new Error('Không kết nối được máy chủ. Kiểm tra mạng Internet.'); });
    },
    /* Kết quả học lúc chưa đăng nhập (chế độ Khách) trên máy này */
    guestSummary: function () {
      try { var d = JSON.parse(ls(BASE)); if (!d || !d.completed) return null;
        var nq = Object.keys(d.quiz || {}).length, nc = Object.keys(d.completed).length;
        return nq || nc ? { quizzes: nq, completed: nc } : null; } catch (e) { return null; }
    },
    /* Chuyển kết quả Khách vào tài khoản vừa đăng nhập rồi xoá bản Khách (học sinh đồng ý trước) */
    importGuest: function () {
      var d; try { d = JSON.parse(ls(BASE)); } catch (e) { d = null; }
      if (!d || !session()) return 0;
      var n = 0, seen = {};
      (d.history || []).slice(0, 30).reverse().forEach(function (h) { if (h.type === 'view' && !seen[h.id]) { seen[h.id] = 1; queue({ type: 'view', id: h.id, title: titleOf(h.id), guest: 1 }); n++; } });
      Object.keys(d.quiz || {}).forEach(function (k) { var q = d.quiz[k]; queue({ type: 'quiz', id: q.id, title: titleOf(q.id), level: q.level, right: q.best, total: 100, done: 100, guest: 1 }); n++; });
      Object.keys(d.completed || {}).forEach(function (id) { queue({ type: 'complete', id: id, title: titleOf(id), guest: 1 }); n++; });
      var mine = load();                                            // gộp vào bản trên máy của tài khoản
      Object.keys(d.completed || {}).forEach(function (id) { if (!mine.completed[id]) mine.completed[id] = d.completed[id]; });
      Object.keys(d.quiz || {}).forEach(function (k) { if (!mine.quiz[k]) mine.quiz[k] = d.quiz[k]; });
      save(mine); ls(BASE, null); notify(); flush();
      return n;
    },
    dropGuest: function () { ls(BASE, null); },
    logout: function () { var go = function () { ls(SESSION, null); Account.status = ''; notify(); }; return flush().then(go, go); },
    refresh: function () {
      var s = session(); if (!API || !s) return Promise.resolve();
      return post({ action: 'progress', token: s.token }).then(function (res) {
        if (handleAuth(res) || !res.ok) return;
        if (res.user) { var cur = session(); if (cur) { cur.user = res.user; ls(SESSION, JSON.stringify(cur)); } }
        merge(res.progress); keepAssign(res); notify(); flush();
      }, function () { /* mất mạng: dùng bản trên máy */ });
    },
    /* Đổi mật khẩu: cần mật khẩu hiện tại; máy chủ ghi mật khẩu mới vào trang HocSinh */
    changePass: function (oldPass, newPass) {
      var s = session(); if (!API || !s) return Promise.reject(new Error('Hãy đăng nhập trước.'));
      return post({ action: 'changePass', token: s.token, oldPass: oldPass, newPass: newPass }).then(function (res) {
        if (handleAuth(res)) throw new Error('Phiên đăng nhập hết hạn, hãy đăng nhập lại.');
        if (!res.ok) throw new Error(res.error || 'Không đổi được mật khẩu.');
        return true;
      }, function () { throw new Error('Không kết nối được máy chủ. Kiểm tra mạng Internet.'); });
    },
    pending: function () { var a = outbox(); return a ? a.length : 0; },
    /* 10/12/2026: tài khoản giáo viên và giao bài */
    isTeacher: function () { var u = Account.user(); return !!(u && u.role === 'gv'); },
    assignments: function () {
      var s = session(); if (!s) return null;
      try { return JSON.parse(ls('tvta_assign:' + s.user.tk.toLowerCase())) || null; } catch (e) { return null; }
    },
    /* Gọi chức năng giáo viên trên máy chủ (t_overview, t_class, t_assign, t_report, t_remove, t_resetPass) */
    api: function (action, data) {
      var s = session(); if (!API || !s) return Promise.reject(new Error('Hãy đăng nhập trước.'));
      var body = { action: action, token: s.token }; Object.keys(data || {}).forEach(function (k) { body[k] = data[k]; });
      return post(body).then(function (res) {
        if (handleAuth(res)) throw new Error('Phiên đăng nhập hết hạn, hãy đăng nhập lại.');
        if (!res.ok) throw new Error(res.error || 'Máy chủ báo lỗi.');
        return res;
      }, function () { throw new Error('Không kết nối được máy chủ. Kiểm tra mạng Internet.'); });
    },
    onChange: function (f) { listeners.push(f); }
  };
  if (API) {
    w.addEventListener('online', function () { flush(); });
    if (session()) flushSoon();
    hitOnce();
  }
})(window);
