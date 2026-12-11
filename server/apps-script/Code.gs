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
const SHEETS = { HS: 'HocSinh', HD: 'HoatDong', TK: 'ThongKe', TB: 'ThongKeBai', GV: 'GiaoVien', GB: 'GiaoBai', BT: 'BaiThi' };
const HD_HEAD = ['Thời điểm', 'Thời điểm trên máy HS', 'Tên đăng nhập', 'Họ và tên', 'Lớp', 'Loại', 'Mã bài', 'Tên bài', 'Mức', 'Số câu đúng', 'Tổng số câu', 'Số câu đã làm', 'Tỉ lệ đúng (%)', 'Mã sự kiện'];
const GV_HEAD = ['STT', 'Họ và tên', 'Tên đăng nhập', 'Mật khẩu', 'Các lớp', 'Trạng thái'];
const GB_HEAD = ['Mã giao bài', 'Giao lúc', 'Giáo viên', 'Lớp', 'Loại', 'Mã bài', 'Tên bài', 'Hạn nộp', 'Ghi chú', 'Trạng thái', 'Thời gian làm (phút)', 'Phương án đề'];
const BT_HEAD = ['Mã giao bài', 'Tên đăng nhập', 'Họ và tên', 'Lớp', 'Mã bài', 'Bắt đầu', 'Hết giờ', 'Nộp lúc', 'Phần I', 'Phần II', 'Phần III', 'Điểm (thang 10)', 'Trạng thái', 'Đề (mã câu)', 'Bài làm'];
/* Ngân hàng đề kiểm tra theo bài (CÓ ĐÁP ÁN): thư mục Drive riêng của giáo viên, mỗi bài một tệp <mã bài>.json
   (sinh bằng tools/exam/build.py). Website không bao giờ nhận đáp án trước khi học sinh nộp bài. */
const EXAM_FOLDER_ID = '1VOE3wFJIrCqkMdbCuouC0IW1SB2noQsH';
const EXAM_PASS = 7;           // điểm (thang 10) để đạt
const GRACE_MS = 90 * 1000;    // cho phép nộp trễ 90 giây so với giờ kết thúc (mạng chậm)
/* Phương án đề (giáo viên chọn khi giao). Ô trong ngân hàng (22 ô): 0–7 Phần I NB, 8–11 Phần I TH, 12–15 Phần II, 16–19 Phần III TH, 20–21 Phần III VD.
   pick: [các ô, số câu lấy]; lấy nhiều hơn số ô thì lặp lại ô (khác số liệu). pts: điểm mỗi câu Phần I, II (tối đa), III. */
const EXAM_FMT = {
  1: { name: '22 câu', desc: '12 câu trắc nghiệm · 4 câu đúng/sai · 6 câu trả lời ngắn', pts: [0.25, 1, 0.5],
    pick: [[[0, 1, 2, 3, 4, 5, 6, 7], 8], [[8, 9, 10, 11], 4], [[12, 13, 14, 15], 4], [[16, 17, 18, 19], 4], [[20, 21], 2]] },
  2: { name: '11 câu', desc: '6 câu trắc nghiệm · 2 câu đúng/sai · 3 câu trả lời ngắn', pts: [0.5, 2, 1],
    pick: [[[0, 1, 2, 3, 4, 5, 6, 7], 4], [[8, 9, 10, 11], 2], [[12, 13, 14, 15], 2], [[16, 17, 18, 19], 2], [[20, 21], 1]] },
  3: { name: '19 câu', desc: '12 câu trắc nghiệm · 4 câu đúng/sai · 3 câu trả lời ngắn', pts: [0.25, 1, 1],
    pick: [[[0, 1, 2, 3, 4, 5, 6, 7], 8], [[8, 9, 10, 11], 4], [[12, 13, 14, 15], 4], [[16, 17, 18, 19], 2], [[20, 21], 1]] },
  4: { name: '17 câu', desc: '14 câu trắc nghiệm · 3 câu đúng/sai', pts: [0.5, 1, 0],
    pick: [[[0, 1, 2, 3, 4, 5, 6, 7], 8], [[8, 9, 10, 11], 6], [[12, 13, 14, 15], 3]] }
};
function fmtOf(k) { return EXAM_FMT[+k] ? +k : 1; }
/* Thông tin phương án gửi cho trang web: số câu, điểm mỗi câu và điểm tối đa từng phần */
function fmtInfo(k) {
  const f = EXAM_FMT[fmtOf(k)], n = [0, 0, 0];
  f.pick.forEach(function (g) { n[g[0][0] < 12 ? 0 : g[0][0] < 16 ? 1 : 2] += g[1]; });
  const r2 = function (x) { return Math.round(x * 100) / 100; };
  return { id: fmtOf(k), name: f.name, desc: f.desc, pts: f.pts, counts: n, max: [r2(n[0] * f.pts[0]), r2(n[1] * f.pts[1]), r2(n[2] * f.pts[2])], total: n[0] + n[1] + n[2] };
}
const TYPE_VI = { view: 'Mở bài', complete: 'Hoàn thành bài', quiz: 'Luyện tập' };
const KIND_VI = { exam: 'Đề kiểm tra', test: 'Kiểm tra qua bài', practice: 'Luyện tập', learn: 'Học bài' };
const PASS_TEST = 70;          // % để đạt Kiểm tra qua bài (và Đề kiểm tra: 7/10)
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
  if (!ss.getSheetByName(SHEETS.BT)) {
    const bt = ss.insertSheet(SHEETS.BT);
    bt.getRange(1, 1, 1, BT_HEAD.length).setValues([BT_HEAD]);
    bt.getRange('F:H').setNumberFormat('dd/MM/yyyy HH:mm:ss');
    styleHead(bt, BT_HEAD.length, [16, 16, 24, 8, 16, 18, 18, 18, 8, 8, 8, 10, 12, 40, 40]);
  }
  const gbs = ss.getSheetByName(SHEETS.GB);
  if (gbs.getRange(1, 11).getValue() === '') gbs.getRange(1, 11).setValue(GB_HEAD[10]).setFontWeight('bold').setBackground('#e2efda');
  if (gbs.getRange(1, 12).getValue() === '') gbs.getRange(1, 12).setValue(GB_HEAD[11]).setFontWeight('bold').setBackground('#e2efda');
  Logger.log('Đã nâng cấp: có trang ' + SHEETS.GV + ', ' + SHEETS.BT + ' và ' + SHEETS.GB + '. Hãy nhập giáo viên vào trang ' + SHEETS.GV + '.');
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
    case 't_paper': return tPaper(teacher(req), req);
    case 't_preview': return tPreview(teacher(req), req);
    case 'rank': return rankFor(verify(req.token), req);
    case 'exam_open': return examOpen(verify(req.token), req);
    case 'exam_start': return examStart(verify(req.token), req);
    case 'exam_save': return examSave(verify(req.token), req);
    case 'exam_submit': return examSubmit(verify(req.token), req);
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
      due: asDate(r[7]), note: norm(r[8]), removed: /xoá|xóa/i.test(norm(r[9])), limit: +r[10] || 0, fmt: fmtOf(r[11]) });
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
  return { id: a.id, lop: a.lop, kind: a.kind, kindVi: a.kindVi, lessons: a.lessons, titles: a.titles, by: a.by, limit: a.limit || 0,
    created: a.created && a.created.toISOString(), due: a.due && a.due.toISOString(), note: a.note, fmt: a.kind === 'exam' ? fmtInfo(a.fmt) : null };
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
    .map(function (a) {
      const o = pub(a);
      if (a.kind === 'exam') { const e = examRows(a.id)[s.tk.toLowerCase()]; o.mine = examMine(a, e); return o; }
      const r = resultOf(a, acts); o.mine = { score: r.score, status: r.status, passed: r.passed, per: r.per }; return o;
    });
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
    const ex = a.kind === 'exam' ? examRows(a.id) : null;
    st.forEach(function (s) {
      const r = ex ? examMine(a, ex[s.tk.toLowerCase()]) : resultOf(a, actsBy[s.tk.toLowerCase()] || []);
      if (r.status === 'xong' || r.status === 'muon') done++; if (r.score != null) { sum += r.score; cntS++; }
    });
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

/* ---------- Xếp hạng tuần theo lớp (11/12/2026) ----------
   Điểm tuần (thang 100) = Điểm làm bài (60) + Tiến độ (25) + Chuyên cần (15):
   - Làm bài: trung bình điểm (thang 10) các bài làm trong tuần, đề kiểm tra tính hệ số 2, luyện tập/kiểm tra qua bài hệ số 1; nhân 6.
   - Tiến độ: số bài học hoàn thành trong tuần, tối đa 3 bài được 25 điểm.
   - Chuyên cần: số ngày có học trong tuần, tối đa 5 ngày được 15 điểm.
   Bằng điểm thì xét điểm làm bài, rồi số bài hoàn thành. Tuần tính từ 0 giờ thứ Hai (giờ Việt Nam). */
const RANK_W = { work: 60, lessons: 25, days: 15, maxLessons: 3, maxDays: 5 };
const VN_MS = 7 * 3600 * 1000, DAY_MS = 864e5;
function vnDay(d) { return Math.floor((d.getTime() + VN_MS) / DAY_MS); }
function weekRange(w) {
  const today = vnDay(new Date()), mon = today - (today + 3) % 7 - 7 * w;      // 01/01/1970 là thứ Năm
  return { start: new Date(mon * DAY_MS - VN_MS), end: new Date((mon + 7) * DAY_MS - VN_MS) };
}
function weekLabel(r) {
  const f = function (d) { const x = new Date(d.getTime() + VN_MS); return ('0' + x.getUTCDate()).slice(-2) + '/' + ('0' + (x.getUTCMonth() + 1)).slice(-2); };
  return f(r.start) + ' – ' + f(new Date(r.end.getTime() - 1));
}
function rankClass(lop, w) {
  const rg = weekRange(w), st = studentsOf(lop).filter(function (s) { return s.active; });
  const tks = mapOf(st.map(function (s) { return s.tk.toLowerCase(); }));
  const by = {}; st.forEach(function (s) { by[s.tk.toLowerCase()] = { ten: s.ten, tk: s.tk, ex: [], q: [], done: {}, days: {} }; });
  const inW = function (d) { return d && d >= rg.start && d < rg.end; };
  activities(tks).forEach(function (a) {
    const o = by[a.tk]; if (!o || !inW(a.at)) return;
    o.days[vnDay(a.at)] = 1;
    if (a.type === TYPE_VI.complete) o.done[a.id] = 1;
    else if (a.type === TYPE_VI.quiz && a.pct != null) o.q.push(a.pct / 10);
  });
  const sh = getSS().getSheetByName(SHEETS.BT);
  if (sh && sh.getLastRow() > 1) sh.getRange(2, 1, sh.getLastRow() - 1, 13).getValues().forEach(function (r) {
    const o = by[String(r[1]).toLowerCase()]; if (!o || !(r[7] instanceof Date) || !inW(r[7]) || r[11] === '') return;
    o.ex.push(+r[11]); o.days[vnDay(r[7])] = 1;
  });
  const r1 = function (x) { return Math.round(x * 10) / 10; };
  const list = Object.keys(by).map(function (k) {
    const o = by[k], nE = o.ex.length, nQ = o.q.length;
    const sum = 2 * o.ex.reduce(function (a, b) { return a + b; }, 0) + o.q.reduce(function (a, b) { return a + b; }, 0);
    const avg = nE + nQ ? sum / (2 * nE + nQ) : null;
    const nL = Object.keys(o.done).length, nD = Object.keys(o.days).length;
    const work = avg == null ? 0 : avg * RANK_W.work / 10;
    const les = Math.min(nL, RANK_W.maxLessons) / RANK_W.maxLessons * RANK_W.lessons, days = Math.min(nD, RANK_W.maxDays) / RANK_W.maxDays * RANK_W.days;
    return { ten: o.ten, tk: o.tk, total: r1(work + les + days), work: r1(work), lessonsPts: r1(les), daysPts: r1(days), avg: avg == null ? null : r1(avg), exams: nE, quizzes: nQ, lessons: nL, days: nD };
  }).filter(function (x) { return x.total > 0; });
  list.sort(function (a, b) { return b.total - a.total || (b.avg || 0) - (a.avg || 0) || b.lessons - a.lessons || String(a.ten).localeCompare(String(b.ten), 'vi'); });
  let rank = 0, prev = null;
  list.forEach(function (x, i) { if (x.total !== prev) { rank = i + 1; prev = x.total; } x.rank = rank; });
  return { lop: lopKey(lop), week: w, label: weekLabel(rg), from: rg.start.toISOString(), to: rg.end.toISOString(), size: st.length, list: list, weights: RANK_W };
}
/* Giáo viên: cả bảng xếp hạng một lớp được giao. Học sinh: ba bạn đứng đầu tuần trước và thứ hạng của em tuần này. */
function rankFor(s, req) {
  const w = Math.max(0, Math.min(12, Math.floor(+req.w || 0)));
  if (s.role === 'gv') {
    const t = teacher(req);
    if (!canSee(t, req.lop)) fail('Thầy/cô không được giao lớp này.');
    const r = rankClass(req.lop, w); r.ok = true; return r;
  }
  const last = rankClass(s.lop, 1), now = rankClass(s.lop, 0), me = now.list.filter(function (x) { return x.tk.toLowerCase() === s.tk.toLowerCase(); })[0] || null;
  const top = function (r) { return r.list.filter(function (x) { return x.rank <= 3; }).map(function (x) { return { ten: x.ten, rank: x.rank, total: x.total }; }); };
  return { ok: true, lop: now.lop, lastWeek: { label: last.label, top: top(last) }, thisWeek: { label: now.label, top: top(now), n: now.list.length,
    me: me && { rank: me.rank, total: me.total, work: me.work, lessonsPts: me.lessonsPts, daysPts: me.daysPts } }, weights: RANK_W };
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
  if (kind === 'exam') {
    if (lessons.length !== 1) return { ok: false, error: 'Mỗi đề kiểm tra chỉ chọn một bài học.' };
    if (!bankFile(lessons[0].id)) return { ok: false, error: 'Bài này chưa có ngân hàng đề kiểm tra.' };
  }
  const limit = Math.max(0, Math.min(180, Math.round(+req.limit || 0)));
  const due = req.due ? new Date(req.due) : null;
  if (due && isNaN(due)) return { ok: false, error: 'Hạn nộp không hợp lệ.' };
  if (due && due < new Date()) return { ok: false, error: 'Hạn nộp phải sau thời điểm hiện tại.' };
  const now = new Date(), ids = [];
  const rowsOut = lops.map(function (l) {
    const id = 'GB' + Utilities.formatDate(now, 'Asia/Ho_Chi_Minh', 'yyMMddHHmmss') + '-' + l;
    ids.push(id);
    return [id, now, t.tk, l, KIND_VI[kind], lessons.map(function (x) { return x.id; }).join(', '),
      lessons.map(function (x) { return x.title; }).join(' | '), due || '', norm(req.note).slice(0, 300), 'Đang giao', kind === 'exam' ? limit : '', kind === 'exam' ? fmtOf(req.fmt) : ''];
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
  if (a.kind === 'exam') {
    const ex = examRows(a.id);
    const list = st.map(function (s) {
      const e = ex[s.tk.toLowerCase()], r = examMine(a, e);
      return { stt: s.stt, ten: s.ten, tk: s.tk, active: s.active, score: r.score10 != null ? r.score10 * 10 : null, score10: r.score10, status: r.status, passed: r.passed,
        parts: r.parts, attempts: e ? 1 : 0, last: e && (e.submitted || e.start) ? (e.submitted || e.start).toISOString() : null, started: e && e.start ? e.start.toISOString() : null, per: [] };
    });
    return { ok: true, assignment: pub(a), rows: list, passMark: PASS_TEST, exam: true };
  }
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

/* ============================== ĐỀ KIỂM TRA THEO BÀI ============================== */
function bankFile(lid) {
  if (!/^[\w-]+$/.test(lid) || EXAM_FOLDER_ID.indexOf('__') === 0) return null;
  const it = DriveApp.getFolderById(EXAM_FOLDER_ID).getFilesByName(lid + '.json');
  return it.hasNext() ? it.next() : null;
}
function loadBank(lid) {
  const f = bankFile(lid); if (!f) fail('Bài này chưa có ngân hàng đề kiểm tra.');
  return JSON.parse(f.getBlob().getDataAsString('UTF-8'));
}
/* Kiểm tra quyền học sinh với một lần giao "Đề kiểm tra" */
function examAssign(s, aid) {
  if (s.role !== 'hs') fail('Chỉ học sinh mới làm bài kiểm tra. Giáo viên xem đề mẫu ở trang Giáo viên.');
  const a = readAssignments().filter(function (x) { return x.id === norm(aid); })[0];
  if (!a || a.removed || a.kind !== 'exam' || lopKey(a.lop) !== lopKey(s.lop)) fail('Không tìm thấy bài kiểm tra này.');
  return a;
}
function examRows(aid) {
  const sh = getSS().getSheetByName(SHEETS.BT), res = {};
  if (!sh || sh.getLastRow() < 2) return res;
  const v = sh.getRange(2, 1, sh.getLastRow() - 1, BT_HEAD.length).getValues();
  for (let i = 0; i < v.length; i++) {
    const r = v[i]; if (norm(r[0]) !== norm(aid)) continue;
    res[String(r[1]).toLowerCase()] = { row: i + 2, tk: norm(r[1]), lesson: norm(r[4]), start: r[5] instanceof Date ? r[5] : null, end: r[6] instanceof Date ? r[6] : null,
      submitted: r[7] instanceof Date ? r[7] : null, p1: r[8], p2: r[9], p3: r[10], score: r[11] === '' ? null : +r[11], status: norm(r[12]),
      ids: norm(r[13]) ? norm(r[13]).split(',') : [], answers: safeJSON(r[14]) || {} };
  }
  return res;
}
function safeJSON(x) { try { return JSON.parse(String(x || '')); } catch (e) { return null; } }
function examMine(a, e) {
  if (!e) return { status: 'chua', score: null, score10: null, passed: null, parts: null };
  if (!e.submitted && e.end && Date.now() > e.end.getTime() + GRACE_MS) e = autoSubmit(a, e);   // hết giờ chưa nộp: chấm bài đã lưu
  if (!e.submitted) return { status: 'dang', score: null, score10: null, passed: null, parts: null };
  const late = a.due && e.submitted > new Date(a.due.getTime() + GRACE_MS);
  return { status: late ? 'muon' : 'xong', score: e.score * 10, score10: e.score, passed: e.score >= EXAM_PASS, parts: [e.p1, e.p2, e.p3], max: fmtInfo(a.fmt).max };
}
/* Bỏ đáp án trước khi gửi đề cho học sinh */
function publicItem(it) {
  if (it.part === 1) return { id: it.id, part: 1, q: it.q, opts: it.opts };
  if (it.part === 2) return { id: it.id, part: 2, q: it.q, items: it.items.map(function (x) { return { s: x.s }; }) };
  return { id: it.id, part: 3, q: it.q };
}
function itemsById(bank, ids) {
  const m = {}; bank.slots.forEach(function (sl) { sl.variants.forEach(function (v) { m[v.id] = v; }); });
  return ids.map(function (id) { return m[id]; }).filter(Boolean);
}
function examOpen(s, req) {
  const a = examAssign(s, req.aid), e = examRows(a.id)[s.tk.toLowerCase()];
  const fi = fmtInfo(a.fmt), info = { ok: true, assignment: pub(a), questions: fi.total, parts: fi.desc };
  if (!e) {
    if (a.due && Date.now() > a.due.getTime()) { info.state = 'closed'; return info; }
    info.state = 'ready'; return info;
  }
  const mine = examMine(a, e);
  if (mine.status === 'xong' || mine.status === 'muon') { info.state = 'done'; info.result = examResult(a, examRows(a.id)[s.tk.toLowerCase()]); return info; }
  info.state = 'doing'; Object.assign(info, examPaper(a, e)); return info;
}
function examPaper(a, e) {
  const bank = loadBank(e.lesson);
  return { items: itemsById(bank, e.ids).map(publicItem), answers: e.answers, endsAt: e.end ? e.end.toISOString() : null, now: new Date().toISOString() };
}
function examStart(s, req) {
  const a = examAssign(s, req.aid);
  if (examRows(a.id)[s.tk.toLowerCase()]) return examOpen(s, req);     // đã bắt đầu (bấm hai lần, máy khác…): trả lại đề cũ
  const res = withLock(function () {
    if (examRows(a.id)[s.tk.toLowerCase()]) return null;
    if (a.due && Date.now() > a.due.getTime()) return { ok: false, error: 'Đã hết hạn làm bài.' };
    const ids = pickExam(loadBank(a.lessons[0]), a.fmt).map(function (v) { return v.id; });
    const now = new Date();
    let end = a.limit ? new Date(now.getTime() + a.limit * 60000) : null;
    if (a.due && (!end || end > a.due)) end = a.limit ? (end > a.due ? a.due : end) : null;    // không vượt hạn nộp
    const sh = getSS().getSheetByName(SHEETS.BT);
    sh.getRange(sh.getLastRow() + 1, 1, 1, BT_HEAD.length).setValues([[a.id, s.tk, s.ten, s.lop, a.lessons[0], now, end || '', '', '', '', '', '', 'Đang làm', ids.join(','), '{}']]);
    const e = examRows(a.id)[s.tk.toLowerCase()];
    const out = { ok: true, assignment: pub(a), state: 'doing' }; Object.assign(out, examPaper(a, e));
    return out;
  });
  return res || examOpen(s, req);
}
function cleanAnswers(x) {
  const out = {}; if (!x || typeof x !== 'object') return out;
  Object.keys(x).slice(0, 40).forEach(function (k) { if (/^[\w]{6,16}$/.test(k)) out[k] = String(x[k]).slice(0, 20); });
  return out;
}
function examSave(s, req) {
  const a = examAssign(s, req.aid);
  return withLock(function () {
    const e = examRows(a.id)[s.tk.toLowerCase()];
    if (!e || e.submitted) return { ok: false, error: 'Bài đã nộp hoặc chưa bắt đầu.' };
    if (e.end && Date.now() > e.end.getTime() + GRACE_MS) return { ok: false, error: 'Đã hết giờ.' };
    getSS().getSheetByName(SHEETS.BT).getRange(e.row, 15).setValue(JSON.stringify(cleanAnswers(req.answers)));
    return { ok: true, savedAt: new Date().toISOString() };
  });
}
function examSubmit(s, req) {
  const a = examAssign(s, req.aid);
  return withLock(function () {
    let e = examRows(a.id)[s.tk.toLowerCase()];
    if (!e) return { ok: false, error: 'Chưa bắt đầu làm bài.' };
    if (!e.submitted) {
      const late = e.end && Date.now() > e.end.getTime() + GRACE_MS;
      e.answers = late ? e.answers : cleanAnswers(req.answers);       // quá giờ: chỉ chấm phần đã lưu trước khi hết giờ
      e = gradeAndStore(a, e, late ? 'Hết giờ (tự nộp)' : 'Đã nộp');
    }
    return { ok: true, state: 'done', result: examResult(a, e) };
  });
}
function autoSubmit(a, e) { return withLock(function () { return gradeAndStore(a, e, 'Hết giờ (tự nộp)'); }); }
/* Rút đề theo phương án: giữ thứ tự ô, mỗi câu một biến thể khác nhau (mã câu không trùng) */
function pickExam(bank, fmt) {
  const f = EXAM_FMT[fmtOf(fmt)], used = {}, out = [];
  const rnd = function (n) { return Math.floor(Math.random() * n); };
  const shuffle = function (a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
  const take = function (si) {            // một biến thể chưa dùng của ô si (null nếu hết)
    const sl = bank.slots[si]; if (!sl) return null;
    const free = sl.variants.filter(function (v) { return !used[v.id]; }); if (!free.length) return null;
    const v = free[rnd(free.length)]; used[v.id] = 1; return { si: si, v: v };
  };
  f.pick.forEach(function (g) {
    const pool = g[0], want = g[1], got = [];
    shuffle(pool).slice(0, Math.min(want, pool.length)).forEach(function (si) { const x = take(si); if (x) got.push(x); });
    for (let guard = 0; got.length < want && guard < 50; guard++) {     // lặp lại ô (cùng dạng, khác số liệu)
      const x = take(pool[rnd(pool.length)]); if (x) got.push(x);
    }
    const same = pool[0] < 12 ? [0, 12] : pool[0] < 16 ? [12, 16] : [16, 22];    // ngân hàng ít biến thể: lấy ô khác cùng phần
    for (let si = same[0]; got.length < want && si < same[1]; si++) { let x; while (got.length < want && (x = take(si))) got.push(x); }
    got.sort(function (p, q) { return p.si - q.si; }).forEach(function (x) { out.push(x.v); });
  });
  return out;
}
/* Chấm theo phương án đề. Phương án 1: Phần I 0,25/câu; Phần II theo số ý đúng 0,1 – 0,25 – 0,5 – 1; Phần III 0,5/câu.
   Các phương án khác: nhân theo điểm mỗi câu (Phần II: 0,1 – 0,25 – 0,5 – 1 lần điểm tối đa của câu). */
function grade(items, ans, fmt) {
  const pts = EXAM_FMT[fmtOf(fmt)].pts, P2 = [0, 0.1, 0.25, 0.5, 1].map(function (x) { return x * pts[1]; });
  let p1 = 0, p2 = 0, p3 = 0; const detail = {};
  items.forEach(function (it) {
    const a = ans[it.id];
    if (it.part === 1) { const ok = a !== undefined && +a === it.ans; if (ok) p1 += pts[0]; detail[it.id] = ok; }
    else if (it.part === 2) {
      const s = String(a || ''); let k = 0; const each = [];
      it.items.forEach(function (x, i) { const c = s.charAt(i), ok = (c === 'D' && x.ans) || (c === 'S' && !x.ans); if (ok) k++; each.push(ok); });
      p2 += P2[k]; detail[it.id] = each;
    } else { const ok = sameNum(a, it.ans); if (ok) p3 += pts[2]; detail[it.id] = ok; }
  });
  const r2 = function (x) { return Math.round(x * 100) / 100; };
  return { p1: r2(p1), p2: r2(p2), p3: r2(p3), total: r2(p1 + p2 + p3), detail: detail };
}
function sameNum(a, b) {
  const n = function (x) { return String(x == null ? '' : x).trim().replace(/\s+/g, '').replace(',', '.').replace(/^\+/, ''); };
  const x = n(a), y = n(b); if (!x) return false;
  const fx = Number(x), fy = Number(y);
  return isFinite(fx) && isFinite(fy) ? Math.abs(fx - fy) < 1e-9 : x.toLowerCase() === y.toLowerCase();
}
function gradeAndStore(a, e, status) {
  const items = itemsById(loadBank(e.lesson), e.ids), g = grade(items, e.answers, a.fmt), now = new Date();
  getSS().getSheetByName(SHEETS.BT).getRange(e.row, 8, 1, 8).setValues([[now, g.p1, g.p2, g.p3, g.total, status, e.ids.join(','), JSON.stringify(e.answers)]]);
  e.submitted = now; e.p1 = g.p1; e.p2 = g.p2; e.p3 = g.p3; e.score = g.total; e.status = status;
  return e;
}
/* Kết quả cho học sinh: điểm từng phần, câu đúng/sai; đáp án và lời giải chỉ hiện khi đã qua hạn nộp (hoặc không có hạn). */
function examResult(a, e) {
  const items = itemsById(loadBank(e.lesson), e.ids), g = grade(items, e.answers, a.fmt);
  const reveal = !a.due || Date.now() > a.due.getTime();
  return { p1: g.p1, p2: g.p2, p3: g.p3, total: g.total, fmt: fmtInfo(a.fmt), passed: g.total >= EXAM_PASS, status: e.status, submitted: e.submitted && e.submitted.toISOString(),
    reveal: reveal, due: a.due && a.due.toISOString(),
    items: items.map(function (it) {
      const o = publicItem(it); o.mine = e.answers[it.id]; o.ok = g.detail[it.id];
      if (reveal) { o.key = it.part === 2 ? it.items.map(function (x) { return x.ans ? 'D' : 'S'; }).join('') : it.ans; o.sol = it.sol; }
      return o;
    }) };
}
/* Giáo viên xem bài làm của một học sinh (lớp mình) – luôn kèm đáp án */
function tPaper(t, req) {
  const a = getAssignment(t, req.id); if (a.kind !== 'exam') fail('Lần giao này không phải đề kiểm tra.');
  const e = examRows(a.id)[norm(req.tk).toLowerCase()]; if (!e) fail('Học sinh chưa làm bài.');
  const items = itemsById(loadBank(e.lesson), e.ids), g = grade(items, e.answers, a.fmt);
  return { ok: true, tk: e.tk, status: e.status, fmt: fmtInfo(a.fmt), p1: g.p1, p2: g.p2, p3: g.p3, total: g.total,
    items: items.map(function (it) { const o = publicItem(it); o.mine = e.answers[it.id]; o.ok = g.detail[it.id]; o.key = it.part === 2 ? it.items.map(function (x) { return x.ans ? 'D' : 'S'; }).join('') : it.ans; o.sol = it.sol; o.lv = it.part === 2 ? it.items.map(function (x) { return x.lv; }).join(',') : it.lv; return o; }) };
}
/* Giáo viên xem thử một đề ngẫu nhiên của bài (kèm đáp án) */
function tPreview(t, req) {
  const bank = loadBank(norm(req.lesson)), fmt = fmtOf(req.fmt);
  const items = pickExam(bank, fmt);
  return { ok: true, title: bank.title, fmt: fmtInfo(fmt), items: items.map(function (it) { const o = publicItem(it); o.key = it.part === 2 ? it.items.map(function (x) { return x.ans ? 'D' : 'S'; }).join('') : it.ans; o.sol = it.sol; o.lv = it.part === 2 ? it.items.map(function (x) { return x.lv; }).join(',') : it.lv; return o; }) };
}
/* Chạy một lần trong trình soạn Apps Script để cấp quyền đọc Drive và kiểm tra ngân hàng đề */
function kiemTraNganHang() {
  const it = DriveApp.getFolderById(EXAM_FOLDER_ID).getFiles(); let n = 0;
  while (it.hasNext()) { const f = it.next(); if (/\.json$/.test(f.getName())) { n++; Logger.log(f.getName()); } }
  Logger.log('Có ' + n + ' tệp ngân hàng đề.');
}
