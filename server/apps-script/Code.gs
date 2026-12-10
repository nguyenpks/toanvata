/**
 * Toán và Tiếng Anh – máy chủ tài khoản (Google Apps Script + Google Sheets).
 * Bản 10/12/2026: thêm TÀI KHOẢN GIÁO VIÊN, GIAO BÀI và BẢNG ĐIỂM. Tương thích hoàn toàn với dữ liệu cũ
 * (trang HocSinh, HoatDong, ThongKe, ThongKeBai giữ nguyên cột; phiên đăng nhập cũ của học sinh vẫn dùng được).
 *
 * Bảng tính gồm:
 *   HocSinh   – STT | Lớp | Họ và tên | Mã học sinh | Tên đăng nhập | Mật khẩu | Trạng thái
 *   GiaoVien  – STT | Họ và tên | Tên đăng nhập | Mật khẩu | Các lớp (vd "10A1, 11B1" hoặc "Tất cả") | Trạng thái   (MỚI)
 *   GiaoBai   – mỗi lần giáo viên giao bài cho một lớp                                                     (MỚI, tự tạo)
 *   HoatDong  – mọi hoạt động gửi từ website (mở bài, hoàn thành bài, luyện tập, kiểm tra qua bài)
 *   ThongKe, ThongKeBai – thống kê bằng công thức
 *
 * Nâng cấp từ bản cũ: dán đè toàn bộ tệp Code.gs này → chạy hàm nangCap() một lần (tạo trang GiaoVien, GiaoBai)
 * → Triển khai > Quản lý triển khai > sửa bản triển khai hiện có > Phiên bản: Mới > Triển khai.
 * (Sửa bản triển khai hiện có thì địa chỉ …/exec giữ nguyên, website không phải đổi gì.)
 *
 * Bảo mật: giáo viên chỉ đọc/giao bài cho các lớp ghi ở cột "Các lớp" của mình; máy chủ kiểm tra ở MỌI yêu cầu.
 * Mật khẩu đổi qua website được lưu dạng băm (sha256$muối$mã); mật khẩu nhập tay trên Sheets vẫn dùng được.
 */
const SHEETS = { HS: 'HocSinh', HD: 'HoatDong', TK: 'ThongKe', TB: 'ThongKeBai', GV: 'GiaoVien', GB: 'GiaoBai' };
const HD_HEAD = ['Thời điểm', 'Thời điểm trên máy HS', 'Tên đăng nhập', 'Họ và tên', 'Lớp', 'Loại', 'Mã bài', 'Tên bài', 'Mức', 'Số câu đúng', 'Tổng số câu', 'Số câu đã làm', 'Tỉ lệ đúng (%)', 'Mã sự kiện'];
const GV_HEAD = ['STT', 'Họ và tên', 'Tên đăng nhập', 'Mật khẩu', 'Các lớp', 'Trạng thái'];
const GB_HEAD = ['Mã giao bài', 'Giao lúc', 'Giáo viên', 'Lớp', 'Loại', 'Mã bài', 'Tên bài', 'Hạn nộp', 'Ghi chú', 'Trạng thái'];
const TYPE_VI = { view: 'Mở bài', complete: 'Hoàn thành bài', quiz: 'Luyện tập' };
const KIND_VI = { test: 'Kiểm tra qua bài', practice: 'Luyện tập', learn: 'Học bài' };
const PASS_TEST = 90;          // % để đạt Kiểm tra qua bài
const TOKEN_DAYS = 60;

/* ============================== CÀI ĐẶT ============================== */
/* Bảng tính mới (chưa có gì): chạy caiDat(). Đã có bảng tính từ bản cũ: chạy nangCap(). */
function caiDat() {
  const props = PropertiesService.getScriptProperties();
  if (props.getProperty('SS_ID')) { nangCap(); return; }
  const ss = SpreadsheetApp.create('Toán và Tiếng Anh – Tài khoản và tiến độ học sinh');
  const hs = ss.getSheets()[0].setName(SHEETS.HS);
  hs.getRange(1, 1, 1, 7).setValues([['STT', 'Lớp', 'Họ và tên', 'Mã học sinh (trường)', 'Tên đăng nhập', 'Mật khẩu', 'Trạng thái']]);
  hs.getRange('A:G').setNumberFormat('@');
  styleHead(hs, 7, [6, 8, 28, 22, 20, 12, 12]);
  const hd = ss.insertSheet(SHEETS.HD);
  hd.getRange(1, 1, 1, HD_HEAD.length).setValues([HD_HEAD]);
  hd.getRange('A:B').setNumberFormat('dd/MM/yyyy HH:mm:ss');
  styleHead(hd, HD_HEAD.length, [140, 140, 120, 160, 50, 110, 120, 260, 45, 70, 70, 70, 80, 10]);
  const tk = ss.insertSheet(SHEETS.TK);
  tk.getRange(1, 1, 1, 9).setValues([['STT', 'Lớp', 'Họ và tên', 'Tên đăng nhập', 'Số bài đã hoàn thành', 'Số lần nộp luyện tập', 'Tỉ lệ đúng TB (%)', 'Số bài đã mở', 'Lần học gần nhất']]);
  styleHead(tk, 9, [6, 8, 28, 20, 14, 14, 14, 12, 18]);
  props.setProperty('SS_ID', ss.getId());
  props.setProperty('SECRET', Utilities.getUuid() + Utilities.getUuid());
  nangCap();
  Logger.log('Đã tạo bảng tính: ' + ss.getUrl());
}

/* Thêm trang GiaoVien và GiaoBai vào bảng tính cũ. Chạy nhiều lần không sao. */
function nangCap() {
  const ss = getSS();
  if (!ss.getSheetByName(SHEETS.GV)) {
    const gv = ss.insertSheet(SHEETS.GV);
    gv.getRange(1, 1, 1, GV_HEAD.length).setValues([GV_HEAD]);
    gv.getRange('A:F').setNumberFormat('@');
    styleHead(gv, GV_HEAD.length, [6, 26, 18, 16, 30, 12]);
  }
  if (!ss.getSheetByName(SHEETS.GB)) {
    const gb = ss.insertSheet(SHEETS.GB);
    gb.getRange(1, 1, 1, GB_HEAD.length).setValues([GB_HEAD]);
    gb.getRange('B:B').setNumberFormat('dd/MM/yyyy HH:mm');
    gb.getRange('H:H').setNumberFormat('dd/MM/yyyy HH:mm');
    styleHead(gb, GB_HEAD.length, [14, 16, 16, 8, 16, 30, 40, 16, 30, 10]);
  }
  Logger.log('Đã nâng cấp: có trang ' + SHEETS.GV + ' và ' + SHEETS.GB + '. Hãy nhập giáo viên vào trang ' + SHEETS.GV + '.');
}

/* Gắn công thức thống kê cho mỗi dòng học sinh. Chạy lại sau khi thêm học sinh mới. */
function ganCongThucThongKe(ssIn) {
  const ss = ssIn || getSS(), hs = ss.getSheetByName(SHEETS.HS), tk = ss.getSheetByName(SHEETS.TK);
  const n = Math.max(hs.getLastRow() - 1, 0);
  if (tk.getLastRow() > 1) tk.getRange(2, 1, tk.getLastRow() - 1, 9).clearContent();
  if (!n) return;
  const f = [];
  for (let i = 2; i <= n + 1; i++) {
    const t = 'HocSinh!E' + i, w = 'HoatDong!C:C,' + t;
    f.push(['=HocSinh!A' + i, '=HocSinh!B' + i, '=HocSinh!C' + i, '=' + t,
      '=IFERROR(COUNTUNIQUEIFS(HoatDong!G:G,' + w + ',HoatDong!F:F,"Hoàn thành bài"),0)',
      '=COUNTIFS(' + w + ',HoatDong!F:F,"Luyện tập")',
      '=IFERROR(ROUND(AVERAGEIFS(HoatDong!M:M,' + w + ',HoatDong!F:F,"Luyện tập"),1),"")',
      '=IFERROR(COUNTUNIQUEIFS(HoatDong!G:G,' + w + ',HoatDong!F:F,"Mở bài"),0)',
      '=IF(COUNTIF(' + w + ')=0,"",MAXIFS(HoatDong!A:A,' + w + '))']);
  }
  tk.getRange(2, 1, n, 9).setFormulas(f);
  tk.getRange(2, 9, n, 1).setNumberFormat('dd/MM/yyyy HH:mm');
}

function styleHead(sh, n, widths) {
  sh.getRange(1, 1, 1, n).setFontWeight('bold').setBackground('#e2efda').setWrap(true).setVerticalAlignment('middle');
  sh.setFrozenRows(1);
  widths.forEach(function (w, i) { sh.setColumnWidth(i + 1, w < 40 ? w * 7 : w); });
}
function getSS() { return SpreadsheetApp.openById(PropertiesService.getScriptProperties().getProperty('SS_ID')); }

/* ============================== API ============================== */
function doGet() { return out({ ok: true, service: 'Toán và Tiếng Anh' }); }
function doPost(e) {
  let req;
  try { req = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false, error: 'Yêu cầu không hợp lệ.' }); }
  try { return out(route(req)); }
  catch (err) { return out({ ok: false, error: String(err && err.message || err), auth: err && err.auth }); }
}
function route(req) {
  switch (req.action) {
    case 'login': return login(req);
    case 'sync': return sync(req);
    case 'progress': return progressOf(verify(req.token));
    case 'changePass': return changePass(req);
    case 't_overview': return tOverview(teacher(req));
    case 't_class': return tClass(teacher(req), req);
    case 't_assign': return tAssign(teacher(req), req);
    case 't_report': return tReport(teacher(req), req);
    case 't_remove': return tRemove(teacher(req), req);
    case 't_resetPass': return tResetPass(teacher(req), req);
  }
  return { ok: false, error: 'Không rõ yêu cầu.' };
}
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function fail(m, auth) { const e = new Error(m); if (auth) e.auth = true; throw e; }
function norm(x) { return String(x == null ? '' : x).trim(); }
function lopKey(x) { return norm(x).toUpperCase().replace(/\s+/g, ''); }
function isLocked(st) { return /^kh/i.test(norm(st)); }      // "Khóa" / "Khoá"

/* ---------- Tài khoản ---------- */
function rows(name) {
  const sh = getSS().getSheetByName(name);
  return sh ? sh.getDataRange().getDisplayValues() : [[]];
}
function findStudent(tk) {
  const key = norm(tk).toLowerCase(); if (!key) return null;
  const v = rows(SHEETS.HS);
  for (let i = 1; i < v.length; i++) {
    if (norm(v[i][4]).toLowerCase() === key)
      return { role: 'hs', row: i + 1, tk: norm(v[i][4]), ten: v[i][2], lop: norm(v[i][1]), mk: norm(v[i][5]), active: !isLocked(v[i][6]) };
  }
  return null;
}
function findTeacher(tk) {
  const key = norm(tk).toLowerCase(); if (!key) return null;
  const v = rows(SHEETS.GV);
  for (let i = 1; i < v.length; i++) {
    if (norm(v[i][2]).toLowerCase() === key) {
      const raw = norm(v[i][4]), all = /^t[aấ]t c[aả]$/i.test(raw) || raw === '*';
      return { role: 'gv', row: i + 1, tk: norm(v[i][2]), ten: v[i][1], mk: norm(v[i][3]), all: all,
        lops: all ? [] : raw.split(/[,;\s]+/).map(lopKey).filter(String), active: !isLocked(v[i][5]) };
    }
  }
  return null;
}
/* Mật khẩu: "sha256$muối$mã" (đổi qua website) hoặc chữ thường (nhập tay trên Sheets). */
function hashPass(p, salt) {
  salt = salt || Utilities.getUuid().slice(0, 8);
  const d = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, salt + '|' + p, Utilities.Charset.UTF_8);
  return 'sha256$' + salt + '$' + d.map(function (b) { return ('0' + (b & 255).toString(16)).slice(-2); }).join('');
}
function passOk(stored, p) {
  if (!stored || !p) return false;
  const m = /^sha256\$([^$]+)\$/.exec(stored);
  return m ? hashPass(p, m[1]) === stored : stored === p;
}
function guard(user) {
  const cache = CacheService.getScriptCache(), ck = 'fail_' + norm(user).toLowerCase();
  const fails = +(cache.get(ck) || 0);
  return { blocked: fails >= 5, bad: function () { cache.put(ck, String(fails + 1), 600); }, ok: function () { cache.remove(ck); } };
}

function login(req) {
  const g = guard(req.user);
  if (g.blocked) return { ok: false, error: 'Nhập sai quá 5 lần. Hãy thử lại sau 10 phút.' };
  const pass = norm(req.pass);
  let u = findStudent(req.user);
  if (!u || !passOk(u.mk, pass)) u = findTeacher(req.user);   // không thấy/sai ở HocSinh thì thử GiaoVien
  if (!u || !passOk(u.mk, pass)) { g.bad(); return { ok: false, error: 'Sai tên đăng nhập hoặc mật khẩu.' }; }
  if (!u.active) return { ok: false, error: 'Tài khoản đang bị khóa. Hãy liên hệ giáo viên.' };
  g.ok();
  const res = progressOf(u);
  res.token = sign((u.role === 'gv' ? 'gv:' : '') + u.tk);
  return res;
}

function sign(id) {
  const payload = id + '|' + (Date.now() + TOKEN_DAYS * 864e5);
  return payload + '|' + mac(payload);
}
function mac(payload) {
  const secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  return Utilities.base64EncodeWebSafe(Utilities.computeHmacSha256Signature(payload, secret)).replace(/=+$/, '');
}
/* Kiểm tra phiên; trả về học sinh hoặc giáo viên (role: 'hs' | 'gv'). */
function verify(token) {
  const p = norm(token).split('|');
  if (p.length !== 3 || mac(p[0] + '|' + p[1]) !== p[2]) fail('Phiên đăng nhập không hợp lệ. Hãy đăng nhập lại.', true);
  if (+p[1] < Date.now()) fail('Phiên đăng nhập đã hết hạn. Hãy đăng nhập lại.', true);
  const u = p[0].indexOf('gv:') === 0 ? findTeacher(p[0].slice(3)) : findStudent(p[0]);
  if (!u || !u.active) fail('Tài khoản không còn hoạt động.', true);
  return u;
}
function teacher(req) {
  const u = verify(req.token);
  if (u.role !== 'gv') fail('Chức năng này chỉ dành cho giáo viên.');
  return u;
}
function canSee(t, lop) { return t.all || t.lops.indexOf(lopKey(lop)) >= 0; }

function changePass(req) {
  const u = verify(req.token), g = guard(u.tk);
  if (g.blocked) return { ok: false, error: 'Nhập sai quá 5 lần. Hãy thử lại sau 10 phút.' };
  const oldP = norm(req.oldPass), newP = norm(req.newPass);
  if (!passOk(u.mk, oldP)) { g.bad(); return { ok: false, error: 'Mật khẩu hiện tại không đúng.' }; }
  if (newP.length < 6 || newP.length > 30) return { ok: false, error: 'Mật khẩu mới phải dài từ 6 đến 30 kí tự.' };
  if (/\s/.test(newP)) return { ok: false, error: 'Mật khẩu mới không được có dấu cách.' };
  if (newP === oldP) return { ok: false, error: 'Mật khẩu mới phải khác mật khẩu hiện tại.' };
  withLock(function () {
    getSS().getSheetByName(u.role === 'gv' ? SHEETS.GV : SHEETS.HS).getRange(u.row, u.role === 'gv' ? 4 : 6).setNumberFormat('@').setValue(hashPass(newP));
  });
  g.ok();
  return { ok: true };
}
function withLock(f) {
  const lock = LockService.getScriptLock(); lock.waitLock(20000);
  try { return f(); } finally { lock.releaseLock(); }
}

/* ---------- Ghi hoạt động học sinh ---------- */
function sync(req) {
  const s = verify(req.token);
  if (s.role === 'gv') return progressOf(s);                 // giáo viên xem thử bài: không ghi điểm
  const evs = Array.isArray(req.events) ? req.events.slice(0, 200) : [];
  const cache = CacheService.getScriptCache(), now = new Date(), out = [];
  evs.forEach(function (e) {
    if (!e || !TYPE_VI[e.type] || !e.id) return;
    const uid = norm(e.uid);
    if (uid && cache.get('ev_' + uid)) return;
    if (uid) cache.put('ev_' + uid, '1', 21600);
    const right = num(e.right), total = num(e.total), q = e.type === 'quiz';
    out.push([now, e.at ? new Date(e.at) : '', s.tk, s.ten, s.lop, TYPE_VI[e.type], norm(e.id).slice(0, 80), norm(e.title).slice(0, 200),
      norm(e.level).slice(0, 10), q ? right : '', q ? total : '', q ? num(e.done) : '', q && total ? Math.round(1000 * right / total) / 10 : '', uid]);
  });
  if (out.length) withLock(function () {
    const sh = getSS().getSheetByName(SHEETS.HD);
    sh.getRange(sh.getLastRow() + 1, 1, out.length, HD_HEAD.length).setValues(out);
  });
  const res = progressOf(s); res.saved = out.length; return res;
}
function num(x) { const n = Number(x); return isFinite(n) ? n : ''; }

/* Đọc HoatDong một lần; lọc theo tập tên đăng nhập (chữ thường). */
function activities(tks) {
  const sh = getSS().getSheetByName(SHEETS.HD), last = sh.getLastRow(), res = [];
  if (last < 2) return res;
  const v = sh.getRange(2, 1, last - 1, 13).getValues();
  for (let i = 0; i < v.length; i++) {
    const r = v[i], tk = String(r[2]).toLowerCase();
    if (tks && !tks[tk]) continue;
    const at = r[0] instanceof Date ? r[0] : (r[1] instanceof Date ? r[1] : null);
    res.push({ tk: tk, at: at, type: r[5], id: String(r[6]), level: String(r[8]), pct: r[12] === '' ? null : +r[12], right: r[9], total: r[10] });
  }
  return res;
}

/* Tiến độ của một học sinh (+ bài được giao). Giáo viên: thông tin tài khoản và các lớp. */
function progressOf(s) {
  if (s.role === 'gv') {
    return { ok: true, user: { tk: s.tk, ten: s.ten, role: 'gv', lops: s.all ? ['Tất cả'] : s.lops }, progress: { completed: {}, history: [], lastLesson: null, quiz: {} } };
  }
  const acts = activities(mapOf([s.tk.toLowerCase()]));
  const completed = {}, history = [], quiz = {};
  let lastLesson = null;
  acts.forEach(function (a) {
    const at = (a.at || new Date()).toISOString();
    if (a.type === TYPE_VI.complete) { if (!completed[a.id]) completed[a.id] = { completedAt: at }; history.push({ id: a.id, type: 'complete', at: at }); }
    else if (a.type === TYPE_VI.view) { history.push({ id: a.id, type: 'view', at: at }); lastLesson = a.id; }
    else if (a.type === TYPE_VI.quiz) {
      const k = a.id + '|' + a.level, q = quiz[k] || (quiz[k] = { id: a.id, level: a.level, attempts: 0, best: 0, last: 0, lastAt: at });
      q.attempts++; q.last = a.pct || 0; q.best = Math.max(q.best, q.last); q.lastAt = at;
    }
  });
  history.sort(function (a, b) { return a.at < b.at ? 1 : -1; });
  return { ok: true, user: { tk: s.tk, ten: s.ten, lop: s.lop, role: 'hs' },
    progress: { completed: completed, history: history.slice(0, 100), lastLesson: lastLesson, quiz: quiz },
    assignments: assignmentsFor(s, acts) };
}
function mapOf(a) { const m = {}; a.forEach(function (k) { m[k] = 1; }); return m; }

/* ---------- Giao bài ---------- */
function readAssignments() {
  const sh = getSS().getSheetByName(SHEETS.GB), res = [];
  if (!sh) return res;
  const v = sh.getDataRange().getValues();
  const asDate = function (x) { return x instanceof Date ? x : (norm(x) ? parseVN(x) : null); };
  for (let i = 1; i < v.length; i++) {
    const r = v[i]; if (!norm(r[0])) continue;
    res.push({ id: norm(r[0]), row: i + 1, created: asDate(r[1]), by: norm(r[2]), lop: norm(r[3]), kindVi: norm(r[4]),
      kind: kindOf(r[4]), lessons: norm(r[5]).split(',').map(norm).filter(String), titles: norm(r[6]).split(' | '),
      due: asDate(r[7]), note: norm(r[8]), removed: /xoá|xóa/i.test(norm(r[9])) });
  }
  return res;
}
function kindOf(vi) { for (const k in KIND_VI) if (KIND_VI[k] === norm(vi)) return k; return 'practice'; }
/* Ngày dạng hiển thị dd/MM/yyyy HH:mm của Sheets → Date */
function parseVN(s) {
  const m = /(\d{1,2})\/(\d{1,2})\/(\d{4})(?:\s+(\d{1,2}):(\d{2}))?/.exec(norm(s));
  return m ? new Date(+m[3], +m[2] - 1, +m[1], +(m[4] || 23), +(m[5] || (m[4] ? 0 : 59))) : null;
}
function pub(a) {
  return { id: a.id, lop: a.lop, kind: a.kind, kindVi: a.kindVi, lessons: a.lessons, titles: a.titles, by: a.by,
    created: a.created && a.created.toISOString(), due: a.due && a.due.toISOString(), note: a.note };
}
/* Kết quả của một học sinh cho một lần giao: điểm tốt nhất mỗi bài (trong hạn, nếu không có thì sau hạn) */
function resultOf(a, acts) {
  const per = a.lessons.map(function (id) {
    let best = null, bestLate = null, n = 0, last = null;
    acts.forEach(function (x) {
      if (x.id !== id || !x.at || (a.created && x.at < a.created)) return;
      let pct = null;
      if (a.kind === 'test') { if (x.type === TYPE_VI.quiz && x.level === 'KT') pct = x.pct; }
      else if (a.kind === 'practice') { if (x.type === TYPE_VI.quiz && x.level !== 'KT') pct = x.pct; }
      else if (x.type === TYPE_VI.complete) pct = 100;
      if (pct == null) return;
      n++; if (!last || x.at > last) last = x.at;
      if (!a.due || x.at <= a.due) best = Math.max(best == null ? 0 : best, pct);
      else bestLate = Math.max(bestLate == null ? 0 : bestLate, pct);
    });
    return { id: id, best: best, late: best == null ? bestLate : null, n: n, last: last };
  });
  const got = per.filter(function (p) { return p.best != null || p.late != null; });
  const score = got.length ? Math.round(10 * per.reduce(function (s, p) { return s + (p.best != null ? p.best : (p.late || 0)); }, 0) / per.length) / 10 : null;
  const anyLate = per.some(function (p) { return p.best == null && p.late != null; });
  let status = 'chua';
  if (got.length === per.length) status = anyLate ? 'muon' : 'xong';
  else if (got.length) status = 'dang';
  const passed = a.kind === 'test' ? per.every(function (p) { return Math.max(p.best || 0, p.late || 0) >= PASS_TEST; }) : null;
  return { per: per.map(function (p) { return { id: p.id, best: p.best, late: p.late, n: p.n }; }),
    score: score, status: status, passed: passed, attempts: per.reduce(function (s, p) { return s + p.n; }, 0),
    last: per.reduce(function (m, p) { return p.last && (!m || p.last > m) ? p.last : m; }, null) };
}
function assignmentsFor(s, acts) {
  return readAssignments().filter(function (a) { return !a.removed && lopKey(a.lop) === lopKey(s.lop); })
    .sort(function (a, b) { return (b.created || 0) - (a.created || 0); }).slice(0, 30)
    .map(function (a) { const r = resultOf(a, acts), o = pub(a); o.mine = { score: r.score, status: r.status, passed: r.passed, per: r.per }; return o; });
}

/* ---------- Chức năng giáo viên ---------- */
function studentsOf(lop) {
  const v = rows(SHEETS.HS), k = lopKey(lop), res = [];
  for (let i = 1; i < v.length; i++) if (lopKey(v[i][1]) === k && norm(v[i][4]))
    res.push({ stt: norm(v[i][0]), ten: v[i][2], ma: norm(v[i][3]), tk: norm(v[i][4]), active: !isLocked(v[i][6]) });
  return res;
}
function classesOf(t) {
  const v = rows(SHEETS.HS), cnt = {};
  for (let i = 1; i < v.length; i++) {
    const k = lopKey(v[i][1]); if (!k || !norm(v[i][4]) || isLocked(v[i][6])) continue;
    if (canSee(t, k)) cnt[k] = (cnt[k] || 0) + 1;
  }
  if (!t.all) t.lops.forEach(function (k) { if (!(k in cnt)) cnt[k] = 0; });
  return Object.keys(cnt).sort().map(function (k) { return { lop: k, n: cnt[k] }; });
}
function tOverview(t) {
  const classes = classesOf(t), ok = mapOf(classes.map(function (c) { return c.lop; }));
  const list = readAssignments().filter(function (a) { return !a.removed && ok[lopKey(a.lop)]; });
  // đếm số em đã làm xong mỗi lần giao (đọc HoatDong một lần cho tất cả lớp liên quan)
  const byLop = {}; list.forEach(function (a) { byLop[lopKey(a.lop)] = studentsOf(a.lop); });
  const tks = {}; Object.keys(byLop).forEach(function (k) { byLop[k].forEach(function (s) { tks[s.tk.toLowerCase()] = 1; }); });
  const acts = list.length ? activities(tks) : [], actsBy = groupBy(acts);
  const assignments = list.sort(function (a, b) { return (b.created || 0) - (a.created || 0); }).slice(0, 100).map(function (a) {
    const st = byLop[lopKey(a.lop)].filter(function (s) { return s.active; }); let done = 0, sum = 0, cntS = 0;
    st.forEach(function (s) { const r = resultOf(a, actsBy[s.tk.toLowerCase()] || []); if (r.status === 'xong' || r.status === 'muon') done++; if (r.score != null) { sum += r.score; cntS++; } });
    const o = pub(a); o.total = st.length; o.done = done; o.avg = cntS ? Math.round(10 * sum / cntS) / 10 : null; o.mineCreated = a.by.toLowerCase() === t.tk.toLowerCase();
    return o;
  });
  return { ok: true, user: { tk: t.tk, ten: t.ten, role: 'gv' }, classes: classes, assignments: assignments };
}
function groupBy(acts) { const m = {}; acts.forEach(function (a) { (m[a.tk] = m[a.tk] || []).push(a); }); return m; }

function tClass(t, req) {
  if (!canSee(t, req.lop)) fail('Thầy/cô không được giao lớp này.');
  const st = studentsOf(req.lop), acts = groupBy(activities(mapOf(st.map(function (s) { return s.tk.toLowerCase(); }))));
  const students = st.map(function (s) {
    const a = acts[s.tk.toLowerCase()] || [], done = {}, opened = {}; let q = 0, sum = 0, kt = 0, last = null;
    a.forEach(function (x) {
      if (x.at && (!last || x.at > last)) last = x.at;
      if (x.type === TYPE_VI.complete) done[x.id] = 1;
      else if (x.type === TYPE_VI.view) opened[x.id] = 1;
      else if (x.type === TYPE_VI.quiz) { if (x.level === 'KT') kt++; else { q++; sum += x.pct || 0; } }
    });
    return { ten: s.ten, tk: s.tk, stt: s.stt, active: s.active, done: Object.keys(done).length, opened: Object.keys(opened).length,
      quizzes: q, avg: q ? Math.round(10 * sum / q) / 10 : null, tests: kt, last: last && last.toISOString() };
  });
  return { ok: true, lop: lopKey(req.lop), students: students };
}

function tAssign(t, req) {
  const lops = (Array.isArray(req.lops) ? req.lops : [req.lop]).map(lopKey).filter(String);
  if (!lops.length) return { ok: false, error: 'Hãy chọn lớp.' };
  lops.forEach(function (l) { if (!canSee(t, l)) fail('Thầy/cô không được giao lớp ' + l + '.'); });
  const kind = KIND_VI[req.kind] ? req.kind : 'practice';
  const lessons = (Array.isArray(req.lessons) ? req.lessons : []).slice(0, 10)
    .map(function (x) { return { id: norm(x.id).slice(0, 80), title: norm(x.title).slice(0, 120) }; })
    .filter(function (x) { return /^[\w-]+$/.test(x.id); });
  if (!lessons.length) return { ok: false, error: 'Hãy chọn ít nhất một bài học.' };
  const due = req.due ? new Date(req.due) : null;
  if (due && isNaN(due)) return { ok: false, error: 'Hạn nộp không hợp lệ.' };
  if (due && due < new Date()) return { ok: false, error: 'Hạn nộp phải sau thời điểm hiện tại.' };
  const now = new Date(), ids = [];
  const rowsOut = lops.map(function (l) {
    const id = 'GB' + Utilities.formatDate(now, 'Asia/Ho_Chi_Minh', 'yyMMddHHmmss') + '-' + l;
    ids.push(id);
    return [id, now, t.tk, l, KIND_VI[kind], lessons.map(function (x) { return x.id; }).join(', '),
      lessons.map(function (x) { return x.title; }).join(' | '), due || '', norm(req.note).slice(0, 300), 'Đang giao'];
  });
  withLock(function () {
    const sh = getSS().getSheetByName(SHEETS.GB);
    sh.getRange(sh.getLastRow() + 1, 1, rowsOut.length, GB_HEAD.length).setValues(rowsOut);
  });
  return { ok: true, ids: ids };
}

function getAssignment(t, id) {
  const a = readAssignments().filter(function (x) { return x.id === norm(id); })[0];
  if (!a || a.removed) fail('Không tìm thấy lần giao bài này.');
  if (!canSee(t, a.lop)) fail('Thầy/cô không được xem lớp này.');
  return a;
}
function tReport(t, req) {
  const a = getAssignment(t, req.id), st = studentsOf(a.lop);
  const acts = groupBy(activities(mapOf(st.map(function (s) { return s.tk.toLowerCase(); }))));
  const list = st.map(function (s) {
    const r = resultOf(a, acts[s.tk.toLowerCase()] || []);
    return { stt: s.stt, ten: s.ten, tk: s.tk, active: s.active, score: r.score, status: r.status, passed: r.passed,
      attempts: r.attempts, last: r.last && r.last.toISOString(), per: r.per };
  });
  return { ok: true, assignment: pub(a), rows: list, passMark: PASS_TEST };
}
function tRemove(t, req) {
  const a = getAssignment(t, req.id);
  if (!t.all && a.by.toLowerCase() !== t.tk.toLowerCase()) fail('Chỉ người giao bài mới xoá được.');
  withLock(function () { getSS().getSheetByName(SHEETS.GB).getRange(a.row, 10).setValue('Đã xoá'); });
  return { ok: true };
}
/* Cấp lại mật khẩu 6 số cho học sinh lớp mình (khi em quên). Mật khẩu mới chỉ hiện một lần cho giáo viên. */
function tResetPass(t, req) {
  const s = findStudent(req.tk);
  if (!s || !canSee(t, s.lop)) fail('Không tìm thấy học sinh này trong lớp của thầy/cô.');
  const p = String(Math.floor(100000 + Math.random() * 900000));
  withLock(function () { getSS().getSheetByName(SHEETS.HS).getRange(s.row, 6).setNumberFormat('@').setValue(p); });
  return { ok: true, tk: s.tk, pass: p };
}
