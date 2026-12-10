/* Chạy server/apps-script/Code.gs trong Node với Google Sheets giả lập (chỉ để kiểm thử, dữ liệu giả).
   node tests/apps-script-sim.js [cổng]   → máy chủ HTTP nhận POST JSON như Web app Apps Script.
   Dữ liệu mẫu: 2 lớp 10A1, 11B1 (tên học sinh giả), giáo viên gv1 (10A1), gv2 (11B1), admin (Tất cả). */
'use strict';
const fs = require('fs'), vm = require('vm'), http = require('http'), crypto = require('crypto'), path = require('path');

function fmt(v) {
  if (v instanceof Date) { const p = (n) => String(n).padStart(2, '0'); return `${p(v.getDate())}/${p(v.getMonth() + 1)}/${v.getFullYear()} ${p(v.getHours())}:${p(v.getMinutes())}:${p(v.getSeconds())}`; }
  return v == null ? '' : String(v);
}
class Sheet {
  constructor(name, data) { this.name = name; this.d = data || []; }
  getLastRow() { let n = this.d.length; while (n && this.d[n - 1].every((x) => x === '' || x == null)) n--; return n; }
  getLastColumn() { return Math.max(0, ...this.d.map((r) => r.length)); }
  getRange(r, c, nr, nc) {
    if (typeof r === 'string') { return new Range(this, 1, 1, 1, 1); }   // định dạng cột: bỏ qua
    return new Range(this, r, c, nr || 1, nc || 1);
  }
  getDataRange() { return new Range(this, 1, 1, Math.max(this.getLastRow(), 1), Math.max(this.getLastColumn(), 1)); }
  setName(n) { this.name = n; return this; }
  setFrozenRows() { return this; } setColumnWidth() { return this; }
}
class Range {
  constructor(sh, r, c, nr, nc) { Object.assign(this, { sh, r, c, nr, nc }); }
  cell(i, j) { const row = this.sh.d[this.r - 1 + i] || []; const v = row[this.c - 1 + j]; return v == null ? '' : v; }
  getValues() { return Array.from({ length: this.nr }, (_, i) => Array.from({ length: this.nc }, (_, j) => this.cell(i, j))); }
  getDisplayValues() { return this.getValues().map((r) => r.map(fmt)); }
  getValue() { return this.cell(0, 0); }
  setValues(v) { v.forEach((row, i) => row.forEach((x, j) => { const R = this.r - 1 + i; while (this.sh.d.length <= R) this.sh.d.push([]); this.sh.d[R][this.c - 1 + j] = x; })); return this; }
  setValue(x) { return this.setValues([[x]]); }
  setFormulas() { return this; } clearContent() { return this; }
  setNumberFormat() { return this; } setFontWeight() { return this; } setBackground() { return this; } setWrap() { return this; } setVerticalAlignment() { return this; }
}
class Book {
  constructor() { this.sheets = []; }
  getSheetByName(n) { return this.sheets.find((s) => s.name === n) || null; }
  insertSheet(n) { const s = new Sheet(n); this.sheets.push(s); return s; }
  getSheets() { return this.sheets; } getId() { return 'SIM'; } getUrl() { return 'sim://book'; }
}
function seed(book) {
  const hs = book.insertSheet('HocSinh');
  hs.d = [['STT', 'Lớp', 'Họ và tên', 'Mã học sinh (trường)', 'Tên đăng nhập', 'Mật khẩu', 'Trạng thái']];
  const ho = ['Lê', 'Trần', 'Phạm', 'Võ'], ten = ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Khoa'];
  ['10A1', '11B1'].forEach((lop, k) => ten.forEach((t, i) => hs.d.push([String(i + 1), lop, `${ho[i % 4]} Văn ${t}`, `SIM-${k}${i}`, `hs${k}${i}`, '111111', 'Hoạt động'])));
  hs.d.push(['7', '10A1', 'Học Sinh Khoá', 'SIM-x', 'hsx', '111111', 'Khóa']);
  const hd = book.insertSheet('HoatDong');
  hd.d = [['Thời điểm', 'Thời điểm trên máy HS', 'Tên đăng nhập', 'Họ và tên', 'Lớp', 'Loại', 'Mã bài', 'Tên bài', 'Mức', 'Số câu đúng', 'Tổng số câu', 'Số câu đã làm', 'Tỉ lệ đúng (%)', 'Mã sự kiện']];
  book.insertSheet('ThongKe'); book.insertSheet('ThongKeBai');
}
function makeEnv() {
  const book = new Book(); seed(book);
  const props = { SS_ID: 'SIM', SECRET: 'sim-secret' }, cache = new Map();
  const env = {
    SpreadsheetApp: { openById: () => book, create: () => book },
    PropertiesService: { getScriptProperties: () => ({ getProperty: (k) => props[k] || null, setProperty: (k, v) => { props[k] = v; } }) },
    CacheService: { getScriptCache: () => ({ get: (k) => (cache.has(k) ? cache.get(k) : null), put: (k, v) => cache.set(k, v), remove: (k) => cache.delete(k) }) },
    LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
    Utilities: {
      getUuid: () => crypto.randomUUID(),
      computeHmacSha256Signature: (v, k) => [...crypto.createHmac('sha256', k).update(v, 'utf8').digest()].map((b) => (b > 127 ? b - 256 : b)),
      base64EncodeWebSafe: (bytes) => Buffer.from(bytes.map((b) => b & 255)).toString('base64').replace(/\+/g, '-').replace(/\//g, '_'),
      computeDigest: (alg, s) => [...crypto.createHash('sha256').update(s, 'utf8').digest()].map((b) => (b > 127 ? b - 256 : b)),
      DigestAlgorithm: { SHA_256: 'SHA_256' }, Charset: { UTF_8: 'UTF_8' },
      formatDate: (d) => { const p = (n) => String(n).padStart(2, '0'); return `${String(d.getFullYear()).slice(2)}${p(d.getMonth() + 1)}${p(d.getDate())}${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}${p(Math.floor(Math.random() * 100))}`; },
    },
    DriveApp: { getFolderById: () => {
      const dir = path.join(__dirname, '..', 'exam-bank'), files = fs.existsSync(dir) ? fs.readdirSync(dir) : [];
      const mk = (names) => { let i = 0; return { hasNext: () => i < names.length, next: () => { const n = names[i++]; return { getName: () => n, getBlob: () => ({ getDataAsString: () => fs.readFileSync(path.join(dir, n), 'utf8') }) }; } }; };
      return { getFilesByName: (n) => mk(files.filter((f) => f === n)), getFiles: () => mk(files) };
    } },
    ContentService: { MimeType: { JSON: 'json' }, createTextOutput: (s) => ({ s, setMimeType() { return this; } }) },
    Logger: { log: (m) => console.log('[gs]', m) },
    console, Date, JSON, Math, Object, Array, String, Number, RegExp, Error, isNaN, isFinite,
  };
  vm.createContext(env);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'server', 'apps-script', 'Code.gs'), 'utf8').replace(/const EXAM_FOLDER_ID = '[^']*'/, "const EXAM_FOLDER_ID = 'SIMFOLDER'"), env);
  env.nangCap();
  book.getSheetByName('GiaoVien').d.push(['1', 'Cô Giáo Một', 'gv1', '222222', '10A1', 'Hoạt động'], ['2', 'Thầy Giáo Hai', 'gv2', '333333', '11B1', 'Hoạt động'], ['3', 'Quản Trị', 'admin', '444444', 'Tất cả', 'Hoạt động']);
  return { env, book, call: (req) => JSON.parse(env.doPost({ postData: { contents: JSON.stringify(req) } }).s) };
}
module.exports = { makeEnv };

if (require.main === module) {
  const { call, book } = makeEnv(), port = +process.argv[2] || 8799;
  http.createServer((req, res) => {
    const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*', 'Content-Type': 'application/json' };
    if (req.method === 'OPTIONS') { res.writeHead(204, cors); return res.end(); }
    if (req.url === '/__dump') { res.writeHead(200, cors); return res.end(JSON.stringify(book.sheets.map((s) => ({ name: s.name, rows: s.d.length })))); }
    let b = ''; req.on('data', (c) => (b += c)); req.on('end', () => {
      let out; try { out = call(JSON.parse(b || '{}')); } catch (e) { out = { ok: false, error: String(e) }; }
      res.writeHead(200, cors); res.end(JSON.stringify(out));
    });
  }).listen(port, () => console.log('sim on', port));
}
