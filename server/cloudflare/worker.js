/**
 * Toán và Tiếng Anh – máy chủ tài khoản trên Cloudflare Workers + D1 (thay cho Google Apps Script, 12/12/2026).
 * Giữ nguyên giao thức của server/apps-script/Code.gs: website gửi POST JSON { action, token, … } và nhận JSON.
 * Khác biệt chính so với bản Apps Script:
 *   - Dữ liệu nằm trong cơ sở dữ liệu D1 (bảng students, teachers, acts, assigns, exams, banks, bank_items, guard).
 *   - Mỗi yêu cầu chỉ đọc đúng những dòng cần (có chỉ mục), không quét cả bảng như Google Sheets → nhanh và chịu tải tốt.
 *   - Mật khẩu lưu dạng băm "sha256$muối$mã" (cùng định dạng bản cũ).
 *   - Ngân hàng đề kiểm tra (CÓ ĐÁP ÁN) lưu trong D1, mỗi câu một dòng; website không bao giờ nhận đáp án trước hạn.
 * Biến môi trường: DB (D1), SECRET (chuỗi bí mật ký phiên đăng nhập).
 */
const EXAM_PASS = 7;
const GRACE_MS = 90 * 1000;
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
const fmtOf = (k) => (EXAM_FMT[+k] ? +k : 1);
function fmtInfo(k) {
  const f = EXAM_FMT[fmtOf(k)], n = [0, 0, 0];
  f.pick.forEach((g) => { n[g[0][0] < 12 ? 0 : g[0][0] < 16 ? 1 : 2] += g[1]; });
  const r2 = (x) => Math.round(x * 100) / 100;
  return { id: fmtOf(k), name: f.name, desc: f.desc, pts: f.pts, counts: n, max: [r2(n[0] * f.pts[0]), r2(n[1] * f.pts[1]), r2(n[2] * f.pts[2])], total: n[0] + n[1] + n[2] };
}
const TYPES = { view: 1, complete: 1, quiz: 1 };
const KIND_VI = { exam: 'Đề kiểm tra', test: 'Kiểm tra qua bài', practice: 'Luyện tập', learn: 'Học bài' };
const PASS_TEST = 70;
const TOKEN_DAYS = 60;
/* 13/12/2026: Tiến độ = điểm học tập trong tuần (hoàn thành bài: Mức 1 = 5, Mức 2 = 8, Mức 3 = 10 điểm), tối đa 40 */
/* 13/12/2026 (theo GV): mỗi đề kiểm tra tối đa 50 điểm (điểm đề/10 × 50), tính vào tuần HẾT HẠN NỘP; đề không làm thì không có điểm;
   luyện tập chỉ để qua bài – qua bài tính Tiến độ theo mức 5/8/10 (tối đa 40/tuần); Chuyên cần 15. */
const RANK_W = { perExam: 50, lessons: 40, days: 15, maxDays: 5, lvPts: [0, 5, 8, 10], ciGoal: 14, ciMin: 10, ciMax: 20 };
const LV_PTS = RANK_W.lvPts;
const VN_MS = 7 * 3600 * 1000, DAY_MS = 864e5;

/* ============================== HTTP ============================== */
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST, GET, OPTIONS', 'Access-Control-Allow-Headers': '*', 'Access-Control-Max-Age': '86400' };
const json = (o, st) => new Response(JSON.stringify(o), { status: st || 200, headers: Object.assign({ 'Content-Type': 'application/json; charset=utf-8' }, CORS) });

export default {
  async fetch(request, env) {
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    if (request.method !== 'POST') return json({ ok: true, service: 'Toán và Tiếng Anh' });
    let req;
    try { req = JSON.parse(await request.text()); } catch (e) { return json({ ok: false, error: 'Yêu cầu không hợp lệ.' }); }
    if (env.MAINT === '1' && req && req.action !== 'hit') return json({ ok: false, maint: true, error: 'Hệ thống đang nâng cấp trong khoảng 2 phút. Bài làm của em vẫn được giữ trên máy, em thử lại sau ít phút nhé.' });
    if (isBotReq(req) && !botBucket()) return json({ ok: false, rate: true, error: 'Vượt giới hạn tốc độ của tài khoản thử nghiệm.' }, 429);
    const ctx = new Ctx(env);
    try { return json(await route(ctx, req || {})); }
    catch (err) { return json({ ok: false, error: String((err && err.message) || err), auth: !!(err && err.auth) || undefined }); }
  }
};

class Ctx {
  constructor(env) { this.db = env.DB; this.secret = env.SECRET; this.cache = {}; }
  all(sql, ...p) { return this.db.prepare(sql).bind(...p).all().then((r) => r.results || []); }
  first(sql, ...p) { return this.db.prepare(sql).bind(...p).first(); }
  run(sql, ...p) { return this.db.prepare(sql).bind(...p).run(); }
}

async function route(c, req) {
  switch (req.action) {
    case 'login': return login(c, req);
    case 'sync': return sync(c, req);
    case 'progress': return progressOf(c, await verify(c, req.token));
    case 'changePass': return changePass(c, req);
    case 't_overview': return tOverview(c, await teacher(c, req));
    case 't_class': return tClass(c, await teacher(c, req), req);
    case 't_assign': return tAssign(c, await teacher(c, req), req);
    case 't_report': return tReport(c, await teacher(c, req), req);
    case 't_remove': return tRemove(c, await teacher(c, req), req);
    case 't_resetPass': return tResetPass(c, await teacher(c, req), req);
    case 't_paper': return tPaper(c, await teacher(c, req), req);
    case 't_preview': return tPreview(c, await teacher(c, req), req);
    case 'rank': return rankFor(c, await verify(c, req.token), req);
    case 'ci_status': return ciStatus(c, await verify(c, req.token));
    case 'ci_check': return ciCheck(c, await verify(c, req.token));
    case 'exam_open': return examOpen(c, await verify(c, req.token), req);
    case 'exam_start': return examStart(c, await verify(c, req.token), req);
    case 'exam_save': return examSave(c, await verify(c, req.token), req);
    case 'exam_submit': return examSubmit(c, await verify(c, req.token), req);
    case 'exam_retake': return examRetake(c, await verify(c, req.token), req);
    case 'hit': return hit(c, req);
    case 'a_stats': return aStats(c, await admin(c, req));
    case 'a_list': return aList(c, await admin(c, req), req);
    case 'a_student': return aStudent(c, await admin(c, req), req);
    case 'a_import': return aImport(c, await admin(c, req), req);
    case 'a_teacher': return aTeacher(c, await admin(c, req), req);
    case 'a_active': return aActive(c, await admin(c, req), req);
    case 'a_reset': return aReset(c, await admin(c, req), req);
    case 'bot_status': return botStatus(c, await admin(c, req));
    case 'bot_setup': return botSetup(c, await admin(c, req), req);
    case 'bot_clear': return botClear(c, await admin(c, req), req);
    case 'bot_report': return botReport(c, await admin(c, req), req);
  }
  return { ok: false, error: 'Không rõ yêu cầu.' };
}
function fail(m, auth) { const e = new Error(m); if (auth) e.auth = true; throw e; }
const norm = (x) => String(x == null ? '' : x).trim();
const lopKey = (x) => norm(x).toUpperCase().replace(/\s+/g, '');
const low = (x) => norm(x).toLowerCase();
const iso = (ms) => (ms == null || ms === '' ? null : new Date(+ms).toISOString());
const mapOf = (a) => { const m = {}; a.forEach((k) => { m[k] = 1; }); return m; };
const groupBy = (acts) => { const m = {}; acts.forEach((a) => { (m[a.k] = m[a.k] || []).push(a); }); return m; };

/* ---------- Tài khoản ---------- */
function stu(r) { return r && { role: 'hs', k: r.k, tk: r.tk, ten: r.ten, lop: r.lop, mk: r.mk, stt: r.stt, ma: r.ma, active: !!r.active, test: !!r.is_test_account }; }
function tea(r) {
  return r && { role: 'gv', k: r.k, tk: r.tk, ten: r.ten, mk: r.mk, all: !!r.allc && !r.is_test_account, lops: r.allc && !r.is_test_account ? [] : norm(r.lops).split(',').filter(String), active: !!r.active, test: !!r.is_test_account };
}
async function findStudent(c, tk) { const k = low(tk); return k ? stu(await c.first('SELECT * FROM students WHERE k=?', k)) : null; }
async function findTeacher(c, tk) { const k = low(tk); return k ? tea(await c.first('SELECT * FROM teachers WHERE k=?', k)) : null; }

const enc = new TextEncoder();
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
async function hashPass(p, salt) {
  salt = salt || crypto.randomUUID().slice(0, 8);
  return 'sha256$' + salt + '$' + hex(await crypto.subtle.digest('SHA-256', enc.encode(salt + '|' + p)));
}
async function passOk(stored, p) {
  if (!stored || !p) return false;
  const m = /^sha256\$([^$]+)\$/.exec(stored);
  return m ? (await hashPass(p, m[1])) === stored : stored === p;
}
async function guard(c, user) {
  const k = 'fail_' + low(user), now = Date.now();
  const r = await c.first('SELECT n, exp FROM guard WHERE k=?', k);
  const fails = r && r.exp > now ? r.n : 0;
  return {
    blocked: fails >= 5,
    bad: () => c.run('INSERT INTO guard(k,n,exp) VALUES(?,?,?) ON CONFLICT(k) DO UPDATE SET n=excluded.n, exp=excluded.exp', k, fails + 1, now + 600000),
    ok: () => (r ? c.run('DELETE FROM guard WHERE k=?', k) : null)
  };
}
async function login(c, req) {
  const g = await guard(c, req.user);
  if (g.blocked) return { ok: false, error: 'Nhập sai quá 5 lần. Hãy thử lại sau 10 phút.' };
  const pass = norm(req.pass);
  let u = await findStudent(c, req.user);
  if (!u || !(await passOk(u.mk, pass))) u = await findTeacher(c, req.user);
  if (!u || !(await passOk(u.mk, pass))) { await g.bad(); return { ok: false, error: 'Sai tên đăng nhập hoặc mật khẩu.' }; }
  if (!u.active) return { ok: false, error: 'Tài khoản đang bị khóa. Hãy liên hệ giáo viên.' };
  await g.ok();
  if (!u.test) await bump(c, 'logins');          // đăng nhập của tài khoản thử nghiệm không cộng vào thống kê
  const res = await progressOf(c, u);
  res.token = await sign(c, (u.role === 'gv' ? 'gv:' : '') + u.tk);
  return res;
}
async function mac(c, payload) {
  const key = await crypto.subtle.importKey('raw', enc.encode(c.secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = new Uint8Array(await crypto.subtle.sign('HMAC', key, enc.encode(payload)));
  let s = ''; sig.forEach((b) => { s += String.fromCharCode(b); });
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
async function sign(c, id) { const payload = id + '|' + (Date.now() + TOKEN_DAYS * DAY_MS); return payload + '|' + (await mac(c, payload)); }
async function verify(c, token) {
  const p = norm(token).split('|');
  if (p.length !== 3 || (await mac(c, p[0] + '|' + p[1])) !== p[2]) fail('Phiên đăng nhập không hợp lệ. Hãy đăng nhập lại.', true);
  if (+p[1] < Date.now()) fail('Phiên đăng nhập đã hết hạn. Hãy đăng nhập lại.', true);
  const u = p[0].indexOf('gv:') === 0 ? await findTeacher(c, p[0].slice(3)) : await findStudent(c, p[0]);
  if (!u || !u.active) fail('Tài khoản không còn hoạt động.', true);
  return u;
}
async function teacher(c, req) { const u = await verify(c, req.token); if (u.role !== 'gv') fail('Chức năng này chỉ dành cho giáo viên.'); return u; }
const canSee = (t, lop) => t.all || t.lops.indexOf(lopKey(lop)) >= 0;

async function changePass(c, req) {
  const u = await verify(c, req.token), g = await guard(c, u.tk);
  if (g.blocked) return { ok: false, error: 'Nhập sai quá 5 lần. Hãy thử lại sau 10 phút.' };
  const oldP = norm(req.oldPass), newP = norm(req.newPass);
  if (!(await passOk(u.mk, oldP))) { await g.bad(); return { ok: false, error: 'Mật khẩu hiện tại không đúng.' }; }
  if (newP.length < 6 || newP.length > 30) return { ok: false, error: 'Mật khẩu mới phải dài từ 6 đến 30 kí tự.' };
  if (/\s/.test(newP)) return { ok: false, error: 'Mật khẩu mới không được có dấu cách.' };
  if (newP === oldP) return { ok: false, error: 'Mật khẩu mới phải khác mật khẩu hiện tại.' };
  await c.run(`UPDATE ${u.role === 'gv' ? 'teachers' : 'students'} SET mk=? WHERE k=?`, await hashPass(newP), u.k);
  await g.ok();
  return { ok: true };
}

/* ---------- Ghi hoạt động học sinh ----------
   Tiết kiệm hạn mức D1: mỗi học sinh có MỘT dòng tổng hợp (bảng prog: bài đã hoàn thành, lịch sử, luyện tập, thống kê theo tuần).
   Đăng nhập/đồng bộ chỉ đọc dòng này; bảng acts chỉ lưu sự kiện "hoàn thành bài" và "luyện tập" (để chấm bài được giao). */
const num = (x) => { const n = Number(x); return x !== '' && x != null && isFinite(n) ? n : null; };
const WEEKS_KEEP = 14;
const monOf = (day) => day - (day + 3) % 7;           // thứ Hai của tuần chứa ngày day (số ngày VN kể từ 1/1/1970)
function emptyProg() { return { completed: {}, history: [], lastLesson: null, quiz: {}, opened: {}, qn: 0, qsum: 0, kt: 0, last: null, weeks: {}, seen: [] }; }
function week(d, at) {
  const day = vnDay(new Date(at)), key = String(monOf(day));
  const w = d.weeks[key] || (d.weeks[key] = { days: {}, done: {}, q: [], ex: [] });
  w.days[day] = 1;
  const keys = Object.keys(d.weeks).map(Number).sort((a, b) => b - a);
  keys.slice(WEEKS_KEEP).forEach((k) => { delete d.weeks[k]; });
  return w;
}
/* Cộng một sự kiện vào dòng tổng hợp (cùng quy tắc với bản Apps Script). ev: { type, id, level, pct, at(ms) } */
function applyEvent(d, ev) {
  const at = new Date(ev.at).toISOString(), w = week(d, ev.at);
  d.last = Math.max(d.last || 0, ev.at);
  if (ev.type === 'complete') {
    const lv = Math.max(1, Math.min(3, +ev.lv || 1)), c = d.completed[ev.id];
    if (!c) {                                                     // hoàn thành lần đầu
      d.completed[ev.id] = { completedAt: at, lv }; d.history.unshift({ id: ev.id, type: 'complete', at });
      w.done[ev.id] = lv;
    } else if (lv > (c.lv || 1)) {                                // học lại ở mức cao hơn: tuần này được cộng phần chênh
      const sameWeek = c.upAt && monOf(vnDay(new Date(c.upAt))) === monOf(vnDay(new Date(ev.at)));
      if (!sameWeek) c.upFrom = c.lv || 1;
      c.lv = lv; c.upAt = at; w.done[ev.id] = lv;
    }
  }
  else if (ev.type === 'view') { d.history.unshift({ id: ev.id, type: 'view', at }); d.lastLesson = ev.id; d.opened[ev.id] = 1; }
  else if (ev.type === 'quiz') {
    const k = ev.id + '|' + ev.level, q = d.quiz[k] || (d.quiz[k] = { id: ev.id, level: ev.level, attempts: 0, best: 0, last: 0, lastAt: at });
    q.attempts++; q.last = ev.pct || 0; q.best = Math.max(q.best, q.last); q.lastAt = at;
    if (ev.level === 'KT') d.kt++; else { d.qn++; d.qsum += ev.pct || 0; }
    if (ev.pct != null) { w.q.push(Math.round(ev.pct) / 10); w.qb = w.qb || {}; w.qb[ev.id] = Math.max(w.qb[ev.id] || 0, Math.round(ev.pct) / 10); }   // mỗi bài học: lần cao nhất trong tuần
  }
  if (d.history.length > 100) { d.history.sort((a, b) => (a.at < b.at ? 1 : -1)); d.history = d.history.slice(0, 100); }
}
async function loadProg(c, k) {
  const r = await c.first('SELECT data, ver FROM prog WHERE k=?', k);
  let d = r ? safeJSON(r.data) : null; d = Object.assign(emptyProg(), d || {});
  return { d, ver: r ? r.ver : null };
}
/* Đọc – sửa – ghi dòng tổng hợp; nếu máy khác vừa ghi (ver đổi) thì đọc lại và làm lại (tối đa 4 lần) */
async function updateProg(c, s, fn) {
  for (let i = 0; i < 4; i++) {
    const { d, ver } = await loadProg(c, s.k);
    if (fn(d) === false) return d;
    const data = JSON.stringify(d);
    const r = ver == null
      ? await c.run('INSERT OR IGNORE INTO prog(k, lop, data, ver) VALUES(?,?,?,1)', s.k, lopKey(s.lop), data)
      : await c.run('UPDATE prog SET data=?, lop=?, ver=ver+1 WHERE k=? AND ver=?', data, lopKey(s.lop), s.k, ver);
    if (r.meta && r.meta.changes) return d;
  }
  fail('Máy chủ đang bận, em thử lại sau ít phút.');
}
async function sync(c, req) {
  const s = await verify(c, req.token);
  if (s.role === 'gv') return progressOf(c, s);
  const evs = (Array.isArray(req.events) ? req.events.slice(0, 200) : []).filter((e) => e && TYPES[e.type] && e.id);
  const now = Date.now();
  let saved = 0, newEvs = [];
  const d = await updateProg(c, s, (d) => {
    const seen = new Set(d.seen); newEvs = [];
    evs.forEach((e, i) => {
      const uid = norm(e.uid).slice(0, 40) || ('srv-' + now + '-' + i);
      if (seen.has(uid)) return; seen.add(uid);
      const q = e.type === 'quiz', right = num(e.right), total = num(e.total);
      const ev = { uid, type: e.type, id: norm(e.id).slice(0, 80), title: norm(e.title).slice(0, 200), level: e.type === 'complete' ? String(Math.max(1, Math.min(3, +e.lv || 1))) : norm(e.level).slice(0, 10), lv: +e.lv || 1,
        right: q ? right : null, total: q ? total : null, done: q ? num(e.done) : null, pct: q && total ? Math.round(1000 * right / total) / 10 : null,
        at: now + i, dev: e.at ? Date.parse(e.at) : NaN };
      applyEvent(d, ev); newEvs.push(ev);
    });
    if (!newEvs.length) return false;
    d.seen = [...seen].slice(-300);
  });
  saved = newEvs.length;
  const keep = newEvs.filter((e) => e.type !== 'view');       // "mở bài" chỉ cần trong dòng tổng hợp
  if (keep.length) {
    const ins = c.db.prepare('INSERT OR IGNORE INTO acts(uid,at,at_dev,k,tk,ten,lop,type,lid,title,level,rgt,tot,done,pct,src) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)');
    await c.db.batch(keep.map((e) => ins.bind(e.uid, e.at, isFinite(e.dev) ? e.dev : null, s.k, s.tk, s.ten, lopKey(s.lop), e.type, e.id, e.title, e.level, e.right, e.total, e.done, e.pct, s.test ? 'bot' : null)));
  }
  const res = await progressOf(c, s, d); res.saved = saved; return res;
}
function actRow(r) { return { k: r.k, at: r.at == null ? null : new Date(r.at), type: r.type, id: r.lid, level: norm(r.level), pct: r.pct == null ? null : +r.pct }; }
/* Sự kiện (hoàn thành, luyện tập) của các học sinh ks với các bài lids, từ thời điểm since */
async function actsFor(c, ks, lids, since) {
  if (!ks.length || !lids.length) return [];
  return (await c.all('SELECT k,at,type,lid,level,pct FROM acts WHERE k IN (SELECT value FROM json_each(?)) AND lid IN (SELECT value FROM json_each(?)) AND at>=? ORDER BY at',
    JSON.stringify(ks), JSON.stringify([...new Set(lids)]), since || 0)).map(actRow);
}

async function progressOf(c, s, d) {
  if (s.role === 'gv') {
    return { ok: true, user: { tk: s.tk, ten: s.ten, role: 'gv', lops: s.all ? ['Tất cả'] : s.lops }, progress: { completed: {}, history: [], lastLesson: null, quiz: {} } };
  }
  d = d || (await loadProg(c, s.k)).d;
  const history = d.history.slice().sort((a, b) => (a.at < b.at ? 1 : -1)).slice(0, 100);
  return { ok: true, user: { tk: s.tk, ten: s.ten, lop: s.lop, role: 'hs' },
    progress: { completed: d.completed, history, lastLesson: d.lastLesson, quiz: d.quiz },
    assignments: await assignmentsFor(c, s) };
}

/* ---------- Giao bài ---------- */
function asg(r) {
  return { id: r.id, created: r.created == null ? null : new Date(r.created), by: norm(r.by), lop: r.lop, kind: KIND_VI[r.kind] ? r.kind : 'practice', kindVi: KIND_VI[r.kind] || KIND_VI.practice,
    lessons: norm(r.lessons).split(',').map(norm).filter(String), titles: norm(r.titles).split(' | '), due: r.due == null ? null : new Date(r.due),
    note: norm(r.note), removed: !!r.removed, limit: +r.lim || 0, fmt: fmtOf(r.fmt) };
}
function pub(a) {
  return { id: a.id, lop: a.lop, kind: a.kind, kindVi: a.kindVi, lessons: a.lessons, titles: a.titles, by: a.by, limit: a.limit || 0,
    created: a.created && a.created.toISOString(), due: a.due && a.due.toISOString(), note: a.note, fmt: a.kind === 'exam' ? fmtInfo(a.fmt) : null };
}
function resultOf(a, acts) {
  const per = a.lessons.map((id) => {
    let best = null, bestLate = null, n = 0, last = null;
    acts.forEach((x) => {
      if (x.id !== id || !x.at || (a.created && x.at < a.created)) return;
      let pct = null;
      if (a.kind === 'test') { if (x.type === 'quiz' && x.level === 'KT') pct = x.pct; }
      else if (a.kind === 'practice') { if (x.type === 'quiz' && x.level !== 'KT') pct = x.pct; }
      else if (x.type === 'complete') pct = 100;
      if (pct == null) return;
      n++; if (!last || x.at > last) last = x.at;
      if (!a.due || x.at <= a.due) best = Math.max(best == null ? 0 : best, pct);
      else bestLate = Math.max(bestLate == null ? 0 : bestLate, pct);
    });
    return { id, best, late: best == null ? bestLate : null, n, last };
  });
  const got = per.filter((p) => p.best != null || p.late != null);
  const score = got.length ? Math.round(10 * per.reduce((s, p) => s + (p.best != null ? p.best : (p.late || 0)), 0) / per.length) / 10 : null;
  const anyLate = per.some((p) => p.best == null && p.late != null);
  let status = 'chua';
  if (got.length === per.length) status = anyLate ? 'muon' : 'xong';
  else if (got.length) status = 'dang';
  const passed = a.kind === 'test' ? per.every((p) => Math.max(p.best || 0, p.late || 0) >= PASS_TEST) : null;
  return { per: per.map((p) => ({ id: p.id, best: p.best, late: p.late, n: p.n })), score, status, passed,
    attempts: per.reduce((s, p) => s + p.n, 0), last: per.reduce((m, p) => (p.last && (!m || p.last > m) ? p.last : m), null) };
}
async function assignmentsFor(c, s) {
  const list = (await c.all('SELECT * FROM assigns WHERE lop=? AND removed=0 ORDER BY created DESC LIMIT 30', lopKey(s.lop))).map(asg);
  const nonEx = list.filter((a) => a.kind !== 'exam'), lids = [];
  nonEx.forEach((a) => a.lessons.forEach((l) => lids.push(l)));
  const acts = nonEx.length ? await actsFor(c, [s.k], lids, Math.min(...nonEx.map((a) => (a.created ? a.created.getTime() : 0)))) : [];
  const exIds = list.filter((a) => a.kind === 'exam').map((a) => a.id);
  const mineEx = {};
  if (exIds.length) (await c.all('SELECT * FROM exams WHERE k=? AND aid IN (SELECT value FROM json_each(?))', s.k, JSON.stringify(exIds))).forEach((r) => { mineEx[r.aid] = exRow(r); });
  const out = [];
  for (const a of list) {
    const o = pub(a);
    if (a.kind === 'exam') { o.mine = await examMine(c, a, mineEx[a.id]); if (o.mine.passed === false) o.mine.retake = await retakeInfo(c, a, mineEx[a.id]); }
    else { const r = resultOf(a, acts); o.mine = { score: r.score, status: r.status, passed: r.passed, per: r.per }; }
    out.push(o);
  }
  return out;
}

/* ---------- Chức năng giáo viên ---------- */
async function studentsOf(c, lop) {
  return (await c.all('SELECT * FROM students WHERE lopk=? ORDER BY CAST(stt AS INTEGER), stt', lopKey(lop))).map((r) => ({ stt: r.stt, ten: r.ten, ma: r.ma, tk: r.tk, k: r.k, active: !!r.active }));
}
async function classesOf(c, t) {
  const cnt = {};
  (await c.all('SELECT lopk, COUNT(*) n FROM students WHERE active=1 AND COALESCE(is_test_account,0)=? GROUP BY lopk', t.test ? 1 : 0)).forEach((r) => { if (r.lopk && canSee(t, r.lopk)) cnt[r.lopk] = r.n; });
  if (!t.all) t.lops.forEach((k) => { if (!(k in cnt)) cnt[k] = 0; });
  return Object.keys(cnt).sort().map((k) => ({ lop: k, n: cnt[k] }));
}
async function tOverview(c, t) {
  const classes = await classesOf(c, t), lops = classes.map((x) => x.lop);
  const list = lops.length ? (await c.all('SELECT * FROM assigns WHERE removed=0 AND lop IN (SELECT value FROM json_each(?)) ORDER BY created DESC LIMIT 100', JSON.stringify(lops))).map(asg) : [];
  const byLop = {};
  for (const a of list) if (!byLop[a.lop]) byLop[a.lop] = await studentsOf(c, a.lop);
  const ks = []; Object.keys(byLop).forEach((l) => byLop[l].forEach((s) => ks.push(s.k)));
  const nonExam = list.filter((a) => a.kind !== 'exam');
  let actsBy = {};
  if (nonExam.length) {
    const since = Math.min(...nonExam.map((a) => (a.created ? a.created.getTime() : 0)));
    const lids = []; nonExam.forEach((a) => a.lessons.forEach((l) => lids.push(l)));
    actsBy = groupBy(await actsFor(c, ks, lids, since));
  }
  const assignments = [];
  for (const a of list) {
    const st = byLop[a.lop].filter((s) => s.active); let done = 0, sum = 0, cntS = 0;
    const ex = a.kind === 'exam' ? await examRows(c, a.id) : null;
    for (const s of st) {
      const r = ex ? await examMine(c, a, ex[s.k]) : resultOf(a, actsBy[s.k] || []);
      if (r.status === 'xong' || r.status === 'muon') done++;
      if (r.score != null) { sum += r.score; cntS++; }
    }
    const o = pub(a); o.total = st.length; o.done = done; o.avg = cntS ? Math.round(10 * sum / cntS) / 10 : null; o.mineCreated = low(a.by) === t.k;
    assignments.push(o);
  }
  return { ok: true, user: { tk: t.tk, ten: t.ten, role: 'gv' }, classes, assignments };
}
/* Điểm học tập cộng dồn: mỗi bài hoàn thành Mức 1/2/3 = 5/8/10 điểm */
function learnPts(completed) { return Object.keys(completed || {}).reduce((a, k) => a + LV_PTS[Math.max(1, Math.min(3, +completed[k].lv || 1))], 0); }
async function progsOf(c, ks) {
  const m = {};
  if (ks.length) (await c.all('SELECT k, data FROM prog WHERE k IN (SELECT value FROM json_each(?))', JSON.stringify(ks))).forEach((r) => { m[r.k] = Object.assign(emptyProg(), safeJSON(r.data) || {}); });
  return m;
}
async function tClass(c, t, req) {
  if (!canSee(t, req.lop)) fail('Thầy/cô không được giao lớp này.');
  const st = await studentsOf(c, req.lop), P = await progsOf(c, st.map((s) => s.k));
  const students = st.map((s) => {
    const d = P[s.k] || emptyProg();
    return { ten: s.ten, tk: s.tk, stt: s.stt, active: s.active, done: Object.keys(d.completed).length, opened: Object.keys(d.opened).length, pts: learnPts(d.completed),
      quizzes: d.qn, avg: d.qn ? Math.round(10 * d.qsum / d.qn) / 10 : null, tests: d.kt, last: iso(d.last) };
  });
  return { ok: true, lop: lopKey(req.lop), students };
}

/* ---------- Xếp hạng tuần theo lớp ---------- */
const vnDay = (d) => Math.floor((d.getTime() + VN_MS) / DAY_MS);
function weekRange(w) {
  const today = vnDay(new Date()), mon = today - (today + 3) % 7 - 7 * w;
  return { start: new Date(mon * DAY_MS - VN_MS), end: new Date((mon + 7) * DAY_MS - VN_MS) };
}
function weekLabel(r) {
  const f = (d) => { const x = new Date(d.getTime() + VN_MS); return ('0' + x.getUTCDate()).slice(-2) + '/' + ('0' + (x.getUTCMonth() + 1)).slice(-2); };
  return f(r.start) + ' – ' + f(new Date(r.end.getTime() - 1));
}
async function rankClass(c, lop, w) {
  const rg = weekRange(w), st = (await studentsOf(c, lop)).filter((s) => s.active);
  const P = await progsOf(c, st.map((s) => s.k)), key = String(monOf(vnDay(rg.start)));
  /* Đề kiểm tra giao cho lớp trong tuần (theo ngày giao) và điểm (lần làm lại thay lần 1) */
  const exA = (await c.all("SELECT id FROM assigns WHERE lop=? AND kind='exam' AND removed=0 AND COALESCE(due, created)>=? AND COALESCE(due, created)<?", lopKey(lop), rg.start.getTime(), rg.end.getTime())).map((r) => r.id);
  const exS = {}, bon = {};
  (await c.all('SELECT k, pts FROM checkin_bonus WHERE day>=? AND day<?', vnDay(rg.start), vnDay(rg.start) + 7)).forEach((r) => { bon[r.k] = (bon[r.k] || 0) + (+r.pts || 0); });
  if (exA.length) (await c.all('SELECT aid, k, score FROM exams WHERE aid IN (SELECT value FROM json_each(?)) AND submitted IS NOT NULL AND score IS NOT NULL', JSON.stringify(exA))).forEach((r) => { (exS[r.k] = exS[r.k] || []).push(+r.score); });
  const by = {};
  st.forEach((s) => {
    const wk = (P[s.k] && P[s.k].weeks[key]) || { days: {}, done: {}, q: [], ex: [] };
    const cm = (P[s.k] && P[s.k].completed) || {}, inW = (t) => { const x = t ? Date.parse(t) : NaN; return x >= rg.start.getTime() && x < rg.end.getTime(); };
    let lp = 0, nL = 0;
    Object.keys(cm).forEach((id) => {          // điểm hoàn thành bài trong tuần: lần đầu = điểm theo mức; nâng mức = phần chênh
      const c0 = cm[id], lv = Math.max(1, Math.min(3, +c0.lv || 1));
      if (inW(c0.completedAt)) { lp += LV_PTS[lv]; nL++; }
      else if (inW(c0.upAt) && c0.upFrom) { lp += LV_PTS[lv] - LV_PTS[c0.upFrom]; nL++; }
    });
    by[s.k] = { ten: s.ten, tk: s.tk, ex: exS[s.k] || [], days: wk.days || {}, lp, nL, bonus: bon[s.k] || 0 };
  });
  const r1 = (x) => Math.round(x * 10) / 10;
  const list = Object.keys(by).map((k) => {
    const o = by[k], nE = o.ex.length, sE = o.ex.reduce((a, b) => a + b, 0);
    const work = sE / 10 * RANK_W.perExam;          // mỗi đề tối đa 50 điểm, tính vào tuần hết hạn nộp; không làm = không có điểm
    const nD = Object.keys(o.days).length, avg = nE ? sE / nE : null;
    const les = Math.min(o.lp, RANK_W.lessons), days = Math.min(nD, RANK_W.maxDays) / RANK_W.maxDays * RANK_W.days;
    return { ten: o.ten, tk: o.tk, total: r1(work + les + days + o.bonus), work: r1(work), lessonsPts: r1(les), daysPts: r1(days), bonusPts: o.bonus, avg: avg == null ? null : r1(avg), exams: nE, examsAssigned: exA.length, quizzes: 0, lessons: o.nL, days: nD };
  }).filter((x) => x.total > 0);
  list.sort((a, b) => b.total - a.total || (b.avg || 0) - (a.avg || 0) || b.lessons - a.lessons || String(a.ten).localeCompare(String(b.ten), 'vi'));
  let rank = 0, prev = null;
  list.forEach((x, i) => { if (x.total !== prev) { rank = i + 1; prev = x.total; } x.rank = rank; });
  return { lop: lopKey(lop), week: w, label: weekLabel(rg), from: rg.start.toISOString(), to: rg.end.toISOString(), size: st.length, examsAssigned: exA.length, list, weights: Object.assign({}, RANK_W, { work: RANK_W.perExam * exA.length, max: RANK_W.perExam * exA.length + RANK_W.lessons + RANK_W.days }) };
}
async function rankFor(c, s, req) {
  const w = Math.max(0, Math.min(12, Math.floor(+req.w || 0)));
  if (s.role === 'gv') {
    if (!canSee(s, req.lop)) fail('Thầy/cô không được giao lớp này.');
    const r = await rankClass(c, req.lop, w); r.ok = true; return r;
  }
  const last = await rankClass(c, s.lop, 1), now = await rankClass(c, s.lop, 0), me = now.list.filter((x) => low(x.tk) === s.k)[0] || null;
  const top = (r) => r.list.filter((x) => x.rank <= 3).map((x) => ({ ten: x.ten, rank: x.rank, total: x.total }));
  return { ok: true, lop: now.lop, lastWeek: { label: last.label, top: top(last) }, thisWeek: { label: now.label, top: top(now), n: now.list.length,
    me: me && { rank: me.rank, total: me.total, work: me.work, lessonsPts: me.lessonsPts, daysPts: me.daysPts, bonusPts: me.bonusPts } }, weights: RANK_W };
}

/* ---------- Điểm danh hằng ngày (18/12/2026) ----------
   Mỗi ngày (giờ Việt Nam) học sinh bấm điểm danh một lần. Trong một tháng, lần điểm danh thứ 14 được thưởng
   ngẫu nhiên 10–20 điểm (một lần/tháng); điểm thưởng cộng vào xếp hạng của tuần chứa ngày đạt mốc. */
const ymOf = (day) => new Date(day * DAY_MS).toISOString().slice(0, 7);
function monthDays(day) { const d = new Date(day * DAY_MS), first = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), 1) / DAY_MS, next = Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1) / DAY_MS; return [first, next]; }
async function ciState(c, s, today) {
  const [a, b] = monthDays(today), ym = ymOf(today);
  const days = (await c.all('SELECT day FROM checkin WHERE k=? AND day>=? AND day<? ORDER BY day', s.k, a, b)).map((r) => r.day - a + 1);
  const bo = await c.first('SELECT pts, day FROM checkin_bonus WHERE k=? AND ym=?', s.k, ym);
  let streak = 0; const set = mapOf(days.map((d) => d + a - 1));
  for (let d = set[today] ? today : today - 1; set[d]; d--) streak++;
  return { ok: true, ym, today: today - a + 1, len: b - a, firstDow: (new Date(a * DAY_MS).getUTCDay() + 6) % 7, days, count: days.length, done: !!set[today], streak,
    goal: RANK_W.ciGoal, min: RANK_W.ciMin, max: RANK_W.ciMax, bonus: bo ? { pts: bo.pts, day: bo.day - a + 1 } : null };
}
async function ciStatus(c, s) { if (s.role !== 'hs') fail('Chỉ học sinh mới điểm danh.'); return ciState(c, s, vnDay(new Date())); }
async function ciCheck(c, s) {
  if (s.role !== 'hs') fail('Chỉ học sinh mới điểm danh.');
  const today = vnDay(new Date()), [a, b] = monthDays(today), ym = ymOf(today);
  const ins = await c.db.prepare('INSERT OR IGNORE INTO checkin(k, day, at) VALUES(?,?,?)').bind(s.k, today, Date.now()).run();
  let gained = null;
  if (ins.meta && ins.meta.changes) {
    const n = (await c.first('SELECT COUNT(*) AS n FROM checkin WHERE k=? AND day>=? AND day<?', s.k, a, b)).n;
    if (n >= RANK_W.ciGoal) {
      const r = new Uint32Array(1); crypto.getRandomValues(r);
      const pts = RANK_W.ciMin + r[0] % (RANK_W.ciMax - RANK_W.ciMin + 1);
      const bi = await c.db.prepare('INSERT OR IGNORE INTO checkin_bonus(k, ym, pts, day, at) VALUES(?,?,?,?,?)').bind(s.k, ym, pts, today, Date.now()).run();
      if (bi.meta && bi.meta.changes) gained = pts;
    }
  }
  const st = await ciState(c, s, today); st.gained = gained; st.isNew = !!(ins.meta && ins.meta.changes); return st;
}

function vnStamp(d) {
  const x = new Date(d.getTime() + VN_MS), p = (n) => String(n).padStart(2, '0');
  return String(x.getUTCFullYear()).slice(2) + p(x.getUTCMonth() + 1) + p(x.getUTCDate()) + p(x.getUTCHours()) + p(x.getUTCMinutes()) + p(x.getUTCSeconds());
}
async function tAssign(c, t, req) {
  const lops = (Array.isArray(req.lops) ? req.lops : [req.lop]).map(lopKey).filter(String);
  if (!lops.length) return { ok: false, error: 'Hãy chọn lớp.' };
  lops.forEach((l) => { if (!canSee(t, l)) fail('Thầy/cô không được giao lớp ' + l + '.'); });
  const kind = KIND_VI[req.kind] ? req.kind : 'practice';
  const lessons = (Array.isArray(req.lessons) ? req.lessons : []).slice(0, 10)
    .map((x) => ({ id: norm(x && x.id).slice(0, 80), title: norm(x && x.title).slice(0, 120) }))
    .filter((x) => /^[\w-]+$/.test(x.id));
  if (!lessons.length) return { ok: false, error: 'Hãy chọn ít nhất một bài học.' };
  if (kind === 'exam') {
    if (lessons.length !== 1) return { ok: false, error: 'Mỗi đề kiểm tra chỉ chọn một bài học.' };
    if (!(await c.first('SELECT lid FROM banks WHERE lid=?', lessons[0].id))) return { ok: false, error: 'Bài này chưa có ngân hàng đề kiểm tra.' };
  }
  const limit = Math.max(0, Math.min(180, Math.round(+req.limit || 0)));
  const due = req.due ? new Date(req.due) : null;
  if (due && isNaN(due)) return { ok: false, error: 'Hạn nộp không hợp lệ.' };
  if (due && due < new Date()) return { ok: false, error: 'Hạn nộp phải sau thời điểm hiện tại.' };
  const now = new Date(), ids = [], stamp = vnStamp(now);
  const ins = c.db.prepare('INSERT INTO assigns(id,created,by,lop,kind,lessons,titles,due,note,removed,lim,fmt) VALUES(?,?,?,?,?,?,?,?,?,0,?,?)');
  const stmts = [];
  for (const l of lops) {
    let id = 'GB' + stamp + '-' + l;
    if (await c.first('SELECT id FROM assigns WHERE id=?', id)) id += '-' + Math.random().toString(36).slice(2, 5);
    ids.push(id);
    stmts.push(ins.bind(id, now.getTime(), t.tk, l, kind, lessons.map((x) => x.id).join(', '), lessons.map((x) => x.title).join(' | '),
      due ? due.getTime() : null, norm(req.note).slice(0, 300), kind === 'exam' ? limit : 0, kind === 'exam' ? fmtOf(req.fmt) : null));
  }
  await c.db.batch(stmts);
  return { ok: true, ids };
}
async function getAssignment(c, t, id) {
  const r = await c.first('SELECT * FROM assigns WHERE id=?', norm(id)), a = r && asg(r);
  if (!a || a.removed) fail('Không tìm thấy lần giao bài này.');
  if (!canSee(t, a.lop)) fail('Thầy/cô không được xem lớp này.');
  return a;
}
async function tReport(c, t, req) {
  const a = await getAssignment(c, t, req.id), st = await studentsOf(c, a.lop);
  if (a.kind === 'exam') {
    const ex = await examRows(c, a.id), list = [];
    for (const s of st) {
      const e = ex[s.k], r = await examMine(c, a, e);
      list.push({ stt: s.stt, ten: s.ten, tk: s.tk, active: s.active, score: r.score10 != null ? r.score10 * 10 : null, score10: r.score10, status: r.status, passed: r.passed,
        parts: r.parts, attempts: e ? e.attempt : 0, prevScore: e && e.prev ? e.prev.score : null, last: e && (e.submitted || e.start) ? (e.submitted || e.start).toISOString() : null, started: e && e.start ? e.start.toISOString() : null, per: [] });
    }
    return { ok: true, assignment: pub(a), rows: list, passMark: PASS_TEST, exam: true };
  }
  const acts = groupBy(await actsFor(c, st.map((s) => s.k), a.lessons, a.created ? a.created.getTime() : 0));
  const list = st.map((s) => {
    const r = resultOf(a, acts[s.k] || []);
    return { stt: s.stt, ten: s.ten, tk: s.tk, active: s.active, score: r.score, status: r.status, passed: r.passed, attempts: r.attempts, last: r.last && r.last.toISOString(), per: r.per };
  });
  return { ok: true, assignment: pub(a), rows: list, passMark: PASS_TEST };
}
async function tRemove(c, t, req) {
  const a = await getAssignment(c, t, req.id);
  if (!t.all && low(a.by) !== t.k) fail('Chỉ người giao bài mới xoá được.');
  await c.run('UPDATE assigns SET removed=1 WHERE id=?', a.id);
  return { ok: true };
}
async function tResetPass(c, t, req) {
  const s = await findStudent(c, req.tk);
  if (!s || !canSee(t, s.lop)) fail('Không tìm thấy học sinh này trong lớp của thầy/cô.');
  const p = String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000));
  await c.run('UPDATE students SET mk=? WHERE k=?', await hashPass(p), s.k);
  await c.run('DELETE FROM guard WHERE k=?', 'fail_' + s.k);
  return { ok: true, tk: s.tk, pass: p };
}

/* ============================== ĐỀ KIỂM TRA THEO BÀI ============================== */
async function examAssign(c, s, aid) {
  if (s.role !== 'hs') fail('Chỉ học sinh mới làm bài kiểm tra. Giáo viên xem đề mẫu ở trang Giáo viên.');
  const r = await c.first('SELECT * FROM assigns WHERE id=?', norm(aid)), a = r && asg(r);
  if (!a || a.removed || a.kind !== 'exam' || lopKey(a.lop) !== lopKey(s.lop)) fail('Không tìm thấy bài kiểm tra này.');
  return a;
}
function exRow(r) {
  return { aid: r.aid, k: r.k, tk: r.tk, lop: r.lop, lesson: r.lesson, start: r.start == null ? null : new Date(r.start), end: r.ends == null ? null : new Date(r.ends),
    submitted: r.submitted == null ? null : new Date(r.submitted), p1: r.p1, p2: r.p2, p3: r.p3, score: r.score == null ? null : +r.score, status: norm(r.status),
    ids: norm(r.ids) ? norm(r.ids).split(',') : [], answers: safeJSON(r.answers) || {}, attempt: +r.attempt || 1, prev: safeJSON(r.prev) };
}
async function examRows(c, aid) { const res = {}; (await c.all('SELECT * FROM exams WHERE aid=?', aid)).forEach((r) => { res[r.k] = exRow(r); }); return res; }
async function examOne(c, aid, k) { const r = await c.first('SELECT * FROM exams WHERE aid=? AND k=?', aid, k); return r ? exRow(r) : null; }
function safeJSON(x) { try { return JSON.parse(String(x || '')); } catch (e) { return null; } }
async function examMine(c, a, e) {
  if (!e) return { status: 'chua', score: null, score10: null, passed: null, parts: null };
  if (!e.submitted && e.end && Date.now() > e.end.getTime() + GRACE_MS) e = await gradeAndStore(c, a, e, 'Hết giờ (tự nộp)');
  if (!e.submitted) return { status: 'dang', score: null, score10: null, passed: null, parts: null, attempt: e.attempt, prevScore: e.prev ? e.prev.score : null };
  const late = a.due && e.submitted > new Date(a.due.getTime() + GRACE_MS);
  return { status: late ? 'muon' : 'xong', score: e.score * 10, score10: e.score, passed: e.score >= EXAM_PASS, parts: [e.p1, e.p2, e.p3], max: fmtInfo(a.fmt).max,
    attempt: e.attempt, prevScore: e.prev ? e.prev.score : null };
}
function publicItem(it) {
  if (it.part === 1) return { id: it.id, part: 1, q: it.q, opts: it.opts };
  if (it.part === 2) return { id: it.id, part: 2, q: it.q, items: it.items.map((x) => ({ s: x.s })) };
  return { id: it.id, part: 3, q: it.q };
}
async function itemsById(c, lid, ids) {
  if (!ids.length) return [];
  const m = {};
  (await c.all('SELECT vid, body FROM bank_items WHERE lid=? AND vid IN (SELECT value FROM json_each(?))', lid, JSON.stringify(ids))).forEach((r) => { m[r.vid] = JSON.parse(r.body); });
  return ids.map((id) => m[id]).filter(Boolean);
}
async function examOpen(c, s, req) {
  const a = await examAssign(c, s, req.aid), e = await examOne(c, a.id, s.k);
  const fi = fmtInfo(a.fmt), info = { ok: true, assignment: pub(a), questions: fi.total, parts: fi.desc };
  if (!e) { info.state = a.due && Date.now() > a.due.getTime() ? 'closed' : 'ready'; return info; }
  const mine = await examMine(c, a, e);
  if (mine.status === 'xong' || mine.status === 'muon') { const e2 = await examOne(c, a.id, s.k); info.state = 'done'; info.result = await examResult(c, a, e2); info.result.retake = await retakeInfo(c, a, e2); return info; }
  info.state = 'doing'; info.attempt = e.attempt; info.prevScore = e.prev ? e.prev.score : null; Object.assign(info, await examPaper(c, e)); return info;
}
async function examPaper(c, e) {
  return { items: (await itemsById(c, e.lesson, e.ids)).map(publicItem), answers: e.answers, endsAt: e.end ? e.end.toISOString() : null, now: new Date().toISOString() };
}
async function examStart(c, s, req) {
  const a = await examAssign(c, s, req.aid);
  if (await examOne(c, a.id, s.k)) return examOpen(c, s, req);
  if (a.due && Date.now() > a.due.getTime()) return { ok: false, error: 'Đã hết hạn làm bài.' };
  const ids = (await pickExam(c, a.lessons[0], a.fmt)).map((v) => v.vid);
  const now = new Date();
  let end = a.limit ? new Date(now.getTime() + a.limit * 60000) : null;
  if (a.due && end && end > a.due) end = a.due;
  // INSERT OR IGNORE: bấm hai lần / hai máy cùng lúc thì chỉ lần đầu được ghi, lần sau nhận lại đúng đề đó
  await c.run("INSERT OR IGNORE INTO exams(aid,k,tk,ten,lop,lesson,start,ends,status,ids,answers,src) VALUES(?,?,?,?,?,?,?,?,'Đang làm',?,'{}',?)",
    a.id, s.k, s.tk, s.ten, lopKey(s.lop), a.lessons[0], now.getTime(), end ? end.getTime() : null, ids.join(','), s.test ? 'bot' : null);
  const e = await examOne(c, a.id, s.k);
  const out = { ok: true, assignment: pub(a), state: 'doing' }; Object.assign(out, await examPaper(c, e));
  return out;
}
function cleanAnswers(x) {
  const out = {}; if (!x || typeof x !== 'object') return out;
  Object.keys(x).slice(0, 40).forEach((k) => { if (/^[\w]{6,16}$/.test(k)) out[k] = String(x[k]).slice(0, 20); });
  return out;
}
async function examSave(c, s, req) {
  const a = await examAssign(c, s, req.aid), e = await examOne(c, a.id, s.k);
  if (!e || e.submitted) return { ok: false, error: 'Bài đã nộp hoặc chưa bắt đầu.' };
  if (e.end && Date.now() > e.end.getTime() + GRACE_MS) return { ok: false, error: 'Đã hết giờ.' };
  await c.run('UPDATE exams SET answers=? WHERE aid=? AND k=? AND submitted IS NULL', JSON.stringify(cleanAnswers(req.answers)), a.id, s.k);
  return { ok: true, savedAt: new Date().toISOString() };
}
async function examSubmit(c, s, req) {
  const a = await examAssign(c, s, req.aid);
  let e = await examOne(c, a.id, s.k);
  if (!e) return { ok: false, error: 'Chưa bắt đầu làm bài.' };
  if (!e.submitted) {
    const late = e.end && Date.now() > e.end.getTime() + GRACE_MS;
    e.answers = late ? e.answers : cleanAnswers(req.answers);
    e = await gradeAndStore(c, a, e, late ? 'Hết giờ (tự nộp)' : 'Đã nộp');
  }
  const result = await examResult(c, a, e); result.retake = await retakeInfo(c, a, e);
  return { ok: true, state: 'done', result };
}
/* Rút đề theo phương án: giữ thứ tự ô, mỗi câu một biến thể khác nhau */
async function pickExam(c, lid, fmt) {
  const slots = [];
  (await c.all('SELECT vid, slot FROM bank_items WHERE lid=? ORDER BY slot, vid', lid)).forEach((r) => { (slots[r.slot] = slots[r.slot] || []).push({ vid: r.vid }); });
  if (!slots.length) fail('Bài này chưa có ngân hàng đề kiểm tra.');
  const f = EXAM_FMT[fmtOf(fmt)], used = {}, out = [];
  const rnd = (n) => Math.floor(Math.random() * n);
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
  const take = (si) => {
    const sl = slots[si]; if (!sl) return null;
    const free = sl.filter((v) => !used[v.vid]); if (!free.length) return null;
    const v = free[rnd(free.length)]; used[v.vid] = 1; return { si, v };
  };
  f.pick.forEach((g) => {
    const pool = g[0], want = g[1], got = [];
    shuffle(pool).slice(0, Math.min(want, pool.length)).forEach((si) => { const x = take(si); if (x) got.push(x); });
    for (let gd = 0; got.length < want && gd < 50; gd++) { const x = take(pool[rnd(pool.length)]); if (x) got.push(x); }
    const same = pool[0] < 12 ? [0, 12] : pool[0] < 16 ? [12, 16] : [16, 22];
    for (let si = same[0]; got.length < want && si < same[1]; si++) { let x; while (got.length < want && (x = take(si))) got.push(x); }
    got.sort((p, q) => p.si - q.si).forEach((x) => out.push(x.v));
  });
  return out;
}
function grade(items, ans, fmt) {
  const pts = EXAM_FMT[fmtOf(fmt)].pts, P2 = [0, 0.1, 0.25, 0.5, 1].map((x) => x * pts[1]);
  let p1 = 0, p2 = 0, p3 = 0; const detail = {};
  items.forEach((it) => {
    const a = ans[it.id];
    if (it.part === 1) { const ok = a !== undefined && a !== '' && +a === it.ans; if (ok) p1 += pts[0]; detail[it.id] = ok; }
    else if (it.part === 2) {
      const s = String(a || ''); let k = 0; const each = [];
      it.items.forEach((x, i) => { const ch = s.charAt(i), ok = (ch === 'D' && x.ans) || (ch === 'S' && !x.ans); if (ok) k++; each.push(ok); });
      p2 += P2[k]; detail[it.id] = each;
    } else { const ok = sameNum(a, it.ans); if (ok) p3 += pts[2]; detail[it.id] = ok; }
  });
  const r2 = (x) => Math.round(x * 100) / 100;
  return { p1: r2(p1), p2: r2(p2), p3: r2(p3), total: r2(p1 + p2 + p3), detail };
}
function sameNum(a, b) {
  const n = (x) => String(x == null ? '' : x).trim().replace(/\s+/g, '').replace(',', '.').replace(/^\+/, '');
  const x = n(a), y = n(b); if (!x) return false;
  const fx = Number(x), fy = Number(y);
  return isFinite(fx) && isFinite(fy) ? Math.abs(fx - fy) < 1e-9 : x.toLowerCase() === y.toLowerCase();
}
async function gradeAndStore(c, a, e, status) {
  const items = await itemsById(c, e.lesson, e.ids), g = grade(items, e.answers, a.fmt), now = Date.now();
  const r = await c.run('UPDATE exams SET submitted=?, p1=?, p2=?, p3=?, score=?, status=?, answers=? WHERE aid=? AND k=? AND submitted IS NULL',
    now, g.p1, g.p2, g.p3, g.total, status, JSON.stringify(e.answers), e.aid, e.k);
  if (!(r.meta && r.meta.changes)) return (await examOne(c, e.aid, e.k)) || e;     // máy khác vừa nộp trước: dùng bản đã lưu
  await updateProg(c, { k: e.k, lop: e.lop || a.lop }, (d) => {
    if (e.prev && e.prev.submitted && e.prev.score != null) {        // làm lại: điểm lần 2 thay điểm lần 1 trong thống kê tuần
      const old = d.weeks[String(monOf(vnDay(new Date(e.prev.submitted))))];
      if (old) { const i = old.ex.indexOf(e.prev.score); if (i >= 0) old.ex.splice(i, 1); }
    }
    const wk = week(d, now); wk.ex.push(g.total); d.last = Math.max(d.last || 0, now);
  });
  return Object.assign(e, { submitted: new Date(now), p1: g.p1, p2: g.p2, p3: g.p3, score: g.total, status });
}
async function examResult(c, a, e) {
  const items = await itemsById(c, e.lesson, e.ids), g = grade(items, e.answers, a.fmt);
  const pending = e.attempt < 2 && e.score != null && e.score < EXAM_PASS && (!a.due || Date.now() <= a.due.getTime());   // còn lượt làm lại: chưa hiện đáp án
  const reveal = (!a.due || Date.now() > a.due.getTime()) && !pending;
  return { p1: g.p1, p2: g.p2, p3: g.p3, total: g.total, fmt: fmtInfo(a.fmt), passed: g.total >= EXAM_PASS, status: e.status, submitted: e.submitted && e.submitted.toISOString(),
    reveal, due: a.due && a.due.toISOString(), attempt: e.attempt, prevScore: e.prev ? e.prev.score : null,
    items: items.map((it) => {
      const o = publicItem(it); o.mine = e.answers[it.id]; o.ok = g.detail[it.id];
      if (reveal) { o.key = it.part === 2 ? it.items.map((x) => (x.ans ? 'D' : 'S')).join('') : it.ans; o.sol = it.sol; }
      return o;
    }) };
}
const keyOf = (it) => (it.part === 2 ? it.items.map((x) => (x.ans ? 'D' : 'S')).join('') : it.ans);
const lvOf = (it) => (it.part === 2 ? it.items.map((x) => x.lv).join(',') : it.lv);
async function tPaper(c, t, req) {
  const a = await getAssignment(c, t, req.id); if (a.kind !== 'exam') fail('Lần giao này không phải đề kiểm tra.');
  const e = await examOne(c, a.id, low(req.tk)); if (!e) fail('Học sinh chưa làm bài.');
  const items = await itemsById(c, e.lesson, e.ids), g = grade(items, e.answers, a.fmt);
  return { ok: true, tk: e.tk, status: e.status, fmt: fmtInfo(a.fmt), p1: g.p1, p2: g.p2, p3: g.p3, total: g.total,
    items: items.map((it) => { const o = publicItem(it); o.mine = e.answers[it.id]; o.ok = g.detail[it.id]; o.key = keyOf(it); o.sol = it.sol; o.lv = lvOf(it); return o; }) };
}
async function tPreview(c, t, req) {
  const lid = norm(req.lesson), b = await c.first('SELECT title FROM banks WHERE lid=?', lid);
  if (!b) fail('Bài này chưa có ngân hàng đề kiểm tra.');
  const fmt = fmtOf(req.fmt), items = await itemsById(c, lid, (await pickExam(c, lid, fmt)).map((v) => v.vid));
  return { ok: true, title: b.title, fmt: fmtInfo(fmt), items: items.map((it) => { const o = publicItem(it); o.key = keyOf(it); o.sol = it.sol; o.lv = lvOf(it); return o; }) };
}

/* ============================== QUẢN TRỊ TÀI KHOẢN (chỉ giáo viên "Tất cả") ============================== */
async function admin(c, req) { const t = await teacher(c, req); if (!t.all) fail('Chức năng quản trị chỉ dành cho tài khoản giáo viên "Tất cả".'); return t; }
const newPass = () => String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000));
const plain = (x) => norm(x).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D');
const validTk = (tk) => /^[A-Za-z0-9._-]{3,30}$/.test(tk);
/* Tên đăng nhập theo quy ước của trường: chữ đầu họ + đệm, tên đầy đủ, lớp. "Nguyễn Phan Anh Thư", 10V2 → NPAThu10v2 */
function makeTk(ten, lop) {
  const w = plain(ten).split(/\s+/).filter(Boolean); if (!w.length) return '';
  const last = w.pop(), cap = (x) => x.charAt(0).toUpperCase() + x.slice(1).toLowerCase();
  return w.map((x) => x.charAt(0).toUpperCase()).join('') + cap(last) + lopKey(lop).toLowerCase();
}
async function taken(c, k) { return !!((await c.first('SELECT k FROM students WHERE k=?', k)) || (await c.first('SELECT k FROM teachers WHERE k=?', k))); }
async function aList(c, t, req) {
  const classes = (await c.all('SELECT lopk lop, COUNT(*) n, SUM(active) act FROM students WHERE COALESCE(is_test_account,0)=0 GROUP BY lopk ORDER BY lopk')).filter((x) => x.lop);
  const teachers = (await c.all('SELECT * FROM teachers WHERE COALESCE(is_test_account,0)=0 ORDER BY CAST(stt AS INTEGER), stt')).map((r) => ({ tk: r.tk, ten: r.ten, stt: r.stt, all: !!r.allc, lops: r.allc ? [] : norm(r.lops).split(',').filter(String), active: !!r.active }));
  const out = { ok: true, classes, teachers };
  if (req.lop) out.students = (await studentsOf(c, req.lop)).map((s) => ({ stt: s.stt, ten: s.ten, ma: s.ma, tk: s.tk, active: s.active }));
  if (req.lop) out.lop = lopKey(req.lop);
  return out;
}
/* Thêm hoặc sửa một học sinh. Thêm mới: trả mật khẩu (chỉ hiện một lần). Không đổi tên đăng nhập (tiến độ gắn với tên này). */
async function aStudent(c, t, req) {
  const ten = norm(req.ten).slice(0, 80), lop = lopKey(req.lop), stt = norm(req.stt).slice(0, 6), ma = norm(req.ma).slice(0, 30);
  if (!ten) return { ok: false, error: 'Hãy nhập họ và tên.' };
  if (!/^[0-9]{1,2}[A-Z0-9]{1,6}$/.test(lop) || isBotLop(lop)) return { ok: false, error: 'Lớp không hợp lệ (ví dụ 10A1).' };
  if (isBotTk(req.tk)) return { ok: false, error: 'Tên đăng nhập bắt đầu bằng "bot_" dành cho tài khoản thử nghiệm.' };
  const cur = req.tk ? await findStudent(c, req.tk) : null;
  if (req.tk && !req.isNew) {
    if (!cur) return { ok: false, error: 'Không tìm thấy học sinh này.' };
    await c.run('UPDATE students SET ten=?, lop=?, lopk=?, stt=?, ma=? WHERE k=?', ten, lop, lop, stt, ma, cur.k);
    await c.run('UPDATE prog SET lop=? WHERE k=?', lop, cur.k);
    return { ok: true, tk: cur.tk };
  }
  let tk = norm(req.tk) || makeTk(ten, lop);
  if (!validTk(tk)) return { ok: false, error: 'Tên đăng nhập chỉ gồm chữ không dấu, số, dấu chấm hoặc gạch (3–30 kí tự).' };
  if (await taken(c, tk.toLowerCase())) {
    if (norm(req.tk)) return { ok: false, error: 'Tên đăng nhập ' + tk + ' đã có người dùng.' };
    let i = 2; while (await taken(c, (tk + i).toLowerCase())) i++; tk = tk + i;
  }
  const pass = newPass();
  await c.run('INSERT INTO students(k,tk,stt,lop,lopk,ten,ma,mk,active) VALUES(?,?,?,?,?,?,?,?,1)', tk.toLowerCase(), tk, stt, lop, lop, ten, ma, await hashPass(pass));
  return { ok: true, tk, pass, ten, lop, stt };
}
/* Thêm cả danh sách lớp (dán từ Excel): rows = [{ stt, ten, ma }] */
async function aImport(c, t, req) {
  const lop = lopKey(req.lop), rows = (Array.isArray(req.rows) ? req.rows : []).slice(0, 80);
  if (!/^[0-9]{1,2}[A-Z0-9]{1,6}$/.test(lop) || isBotLop(lop)) return { ok: false, error: 'Lớp không hợp lệ (ví dụ 10A1).' };
  if (!rows.length) return { ok: false, error: 'Danh sách trống.' };
  const have = {}; (await studentsOf(c, lop)).forEach((s) => { have[low(s.ten) + '|' + low(s.ma)] = s; });
  const used = {}, created = [], skipped = [], stmts = [];
  const ins = c.db.prepare('INSERT INTO students(k,tk,stt,lop,lopk,ten,ma,mk,active) VALUES(?,?,?,?,?,?,?,?,1)');
  for (const r of rows) {
    const ten = norm(r.ten).slice(0, 80), ma = norm(r.ma).slice(0, 30), stt = norm(r.stt).slice(0, 6);
    if (!ten) continue;
    if (have[low(ten) + '|' + low(ma)]) { skipped.push({ ten, tk: have[low(ten) + '|' + low(ma)].tk }); continue; }
    let tk = makeTk(ten, lop), i = 2;
    if (!validTk(tk)) { skipped.push({ ten, tk: '', why: 'tên không hợp lệ' }); continue; }
    const base = tk; while (used[tk.toLowerCase()] || (await taken(c, tk.toLowerCase()))) tk = base + (i++);
    used[tk.toLowerCase()] = 1;
    const pass = newPass();
    stmts.push(ins.bind(tk.toLowerCase(), tk, stt, lop, lop, ten, ma, await hashPass(pass)));
    created.push({ stt, ten, ma, tk, pass });
  }
  if (stmts.length) await c.db.batch(stmts);
  return { ok: true, lop, created, skipped };
}
async function aTeacher(c, t, req) {
  const ten = norm(req.ten).slice(0, 80), all = !!req.all;
  const lops = all ? '' : [...new Set((Array.isArray(req.lops) ? req.lops : norm(req.lops).split(/[,;\s]+/)).map(lopKey).filter(String))].join(',');
  if (!ten) return { ok: false, error: 'Hãy nhập họ và tên.' };
  if (isBotTk(req.tk) || lops.split(',').some(isBotLop)) return { ok: false, error: 'Tên đăng nhập "bot_…" và lớp "…BOT" dành cho kiểm thử.' };
  const cur = req.tk && !req.isNew ? await findTeacher(c, req.tk) : null;
  if (req.tk && !req.isNew) {
    if (!cur) return { ok: false, error: 'Không tìm thấy giáo viên này.' };
    if (cur.k === t.k && !all) return { ok: false, error: 'Không tự bỏ quyền "Tất cả" của chính mình.' };
    await c.run('UPDATE teachers SET ten=?, lops=?, allc=? WHERE k=?', ten, lops, all ? 1 : 0, cur.k);
    return { ok: true, tk: cur.tk };
  }
  const tk = norm(req.tk) || plain(ten).split(/\s+/).filter(Boolean).map((x, i, a) => (i < a.length - 1 ? x.charAt(0).toUpperCase() : x.charAt(0).toUpperCase() + x.slice(1).toLowerCase())).join('');
  if (!validTk(tk)) return { ok: false, error: 'Tên đăng nhập chỉ gồm chữ không dấu, số, dấu chấm hoặc gạch (3–30 kí tự).' };
  if (await taken(c, tk.toLowerCase())) return { ok: false, error: 'Tên đăng nhập ' + tk + ' đã có người dùng. Hãy nhập tên khác.' };
  const n = await c.first('SELECT COUNT(*) n FROM teachers'), pass = newPass();
  await c.run('INSERT INTO teachers(k,tk,stt,ten,mk,lops,allc,active) VALUES(?,?,?,?,?,?,?,1)', tk.toLowerCase(), tk, String((n ? n.n : 0) + 1), ten, await hashPass(pass), lops, all ? 1 : 0);
  return { ok: true, tk, pass, ten };
}
async function aActive(c, t, req) {
  const gv = req.who === 'gv', u = gv ? await findTeacher(c, req.tk) : await findStudent(c, req.tk);
  if (!u) return { ok: false, error: 'Không tìm thấy tài khoản.' };
  if (gv && u.k === t.k) return { ok: false, error: 'Không tự khóa tài khoản của chính mình.' };
  await c.run(`UPDATE ${gv ? 'teachers' : 'students'} SET active=? WHERE k=?`, req.active ? 1 : 0, u.k);
  return { ok: true, tk: u.tk, active: !!req.active };
}
async function aReset(c, t, req) {
  const gv = req.who === 'gv', u = gv ? await findTeacher(c, req.tk) : await findStudent(c, req.tk);
  if (!u) return { ok: false, error: 'Không tìm thấy tài khoản.' };
  const pass = newPass();
  await c.run(`UPDATE ${gv ? 'teachers' : 'students'} SET mk=? WHERE k=?`, await hashPass(pass), u.k);
  await c.run('DELETE FROM guard WHERE k=?', 'fail_' + u.k);
  return { ok: true, tk: u.tk, pass };
}

/* ============================== LƯỢT TRUY CẬP ============================== */
async function bump(c, ...cols) {
  const day = vnDay(new Date()), set = cols.map((x) => `${x}=${x}+1`).join(',');
  await c.run(`INSERT INTO hits(day, ${cols.join(',')}) VALUES(?, ${cols.map(() => 1).join(',')}) ON CONFLICT(day) DO UPDATE SET ${set}`, day);
}
/* Trình duyệt gửi một lần mỗi phiên: role = guest | hs | gv; first = máy lần đầu vào website */
async function hit(c, req) {
  const role = { guest: 'guest', hs: 'hs', gv: 'gv' }[req.role] || 'guest';
  const cols = ['total', role]; if (req.first) cols.push('newdev');
  await bump(c, ...cols);
  return { ok: true };
}
async function aStats(c, t) {
  const today = vnDay(new Date());
  const rows = await c.all('SELECT * FROM hits WHERE day>? ORDER BY day', today - 30);
  const all = await c.first('SELECT SUM(total) total, SUM(guest) guest, SUM(hs) hs, SUM(gv) gv, SUM(newdev) newdev, SUM(logins) logins, MIN(day) since FROM hits');
  const now = Date.now();
  const act = await c.first(`SELECT COUNT(*) n, SUM(CASE WHEN json_extract(data,'$.last')>? THEN 1 ELSE 0 END) d1,
      SUM(CASE WHEN json_extract(data,'$.last')>? THEN 1 ELSE 0 END) d7 FROM prog WHERE lop NOT LIKE '%BOT'`, now - DAY_MS, now - 7 * DAY_MS);
  const st = await c.first('SELECT COUNT(*) n, SUM(active) act FROM students WHERE COALESCE(is_test_account,0)=0');
  const ex = await c.first("SELECT COUNT(*) n FROM exams WHERE submitted IS NOT NULL AND COALESCE(src,'')<>'bot' AND lop NOT LIKE '%BOT'");
  const as = await c.first("SELECT COUNT(*) n FROM assigns WHERE removed=0 AND lop NOT LIKE '%BOT'");
  const label = (d) => { const x = new Date(d * DAY_MS); return ('0' + x.getUTCDate()).slice(-2) + '/' + ('0' + (x.getUTCMonth() + 1)).slice(-2); };
  const byDay = {}; rows.forEach((r) => { byDay[r.day] = r; });
  const days = []; for (let d = today - 13; d <= today; d++) { const r = byDay[d] || {}; days.push({ label: label(d), total: r.total || 0, guest: r.guest || 0, hs: r.hs || 0, gv: r.gv || 0, logins: r.logins || 0 }); }
  const sum = (k, n) => days.slice(-n).reduce((a, x) => a + x[k], 0);
  return { ok: true, since: all && all.since != null ? label(all.since) + '/' + new Date(all.since * DAY_MS).getUTCFullYear() : null,
    total: (all && all.total) || 0, guest: (all && all.guest) || 0, hs: (all && all.hs) || 0, gv: (all && all.gv) || 0, newdev: (all && all.newdev) || 0, logins: (all && all.logins) || 0,
    today: days[days.length - 1].total, week: sum('total', 7), days,
    students: { total: st.n, active: st.act || 0, used: act.n || 0, d1: act.d1 || 0, d7: act.d7 || 0 }, exams: ex.n, assigns: as.n };
}

/* ============================== LÀM LẠI ĐỀ KIỂM TRA (13/12/2026) ==============================
   Điểm dưới 7 → học sinh học lại bài; khi đạt "Kiểm tra qua bài" từ 70% (sau lúc nộp đề) thì được làm lại 1 lần
   (đề mới), điểm lần 2 thay điểm lần 1. Phải làm trước hạn nộp (nếu giáo viên đặt hạn). */
async function retakeInfo(c, a, e) {
  if (!e || !e.submitted) return null;
  const overdue = !!(a.due && Date.now() > a.due.getTime());
  const allowed = e.attempt < 2 && e.score < EXAM_PASS && !overdue;
  let studied = false;
  if (allowed) studied = !!(await c.first("SELECT 1 x FROM acts WHERE k=? AND lid=? AND type='quiz' AND level='KT' AND pct>=? AND at>? LIMIT 1",
    e.k, a.lessons[0], PASS_TEST, e.submitted.getTime()));
  return { allowed, studied, used: e.attempt >= 2, overdue, lesson: a.lessons[0], passMark: PASS_TEST };
}
async function examRetake(c, s, req) {
  const a = await examAssign(c, s, req.aid), e = await examOne(c, a.id, s.k);
  if (e && !e.submitted && e.attempt >= 2) return examOpen(c, s, req);   // đang làm lần 2 (bấm hai lần)
  const info = await retakeInfo(c, a, e);
  if (!info) return { ok: false, error: 'Em chưa nộp bài lần 1.' };
  if (info.used) return { ok: false, error: 'Em đã dùng lượt làm lại của đề này.' };
  if (info.overdue) return { ok: false, error: 'Đã hết hạn nộp nên không làm lại được.' };
  if (!info.allowed) return { ok: false, error: 'Em đã đạt từ 7 điểm, không cần làm lại.' };
  if (!info.studied) return { ok: false, error: 'Em cần học lại bài và đạt Kiểm tra qua bài từ ' + PASS_TEST + '% trước khi làm lại.' };
  const old = new Set(e.ids), pick = await pickExam(c, a.lessons[0], a.fmt);
  const ids = pick.map((v) => v.vid);
  const now = new Date();
  let end = a.limit ? new Date(now.getTime() + a.limit * 60000) : null;
  if (a.due && end && end > a.due) end = a.due;
  const prev = JSON.stringify({ score: e.score, p1: e.p1, p2: e.p2, p3: e.p3, submitted: e.submitted.getTime(), start: e.start && e.start.getTime(), ids: e.ids, answers: e.answers, status: e.status,
    same: ids.filter((x) => old.has(x)).length });
  const r = await c.run("UPDATE exams SET prev=?, attempt=2, start=?, ends=?, submitted=NULL, p1=NULL, p2=NULL, p3=NULL, score=NULL, status='Làm lại', ids=?, answers='{}' WHERE aid=? AND k=? AND COALESCE(attempt,1)=1 AND submitted IS NOT NULL",
    prev, now.getTime(), end ? end.getTime() : null, ids.join(','), a.id, s.k);
  if (!(r.meta && r.meta.changes)) return examOpen(c, s, req);           // bấm hai lần: trả về đề đang làm
  const e2 = await examOne(c, a.id, s.k);
  const out = { ok: true, assignment: pub(a), state: 'doing', attempt: 2, prevScore: e.score }; Object.assign(out, await examPaper(c, e2));
  return out;
}

/* ============================== KIỂM THỬ ĐĂNG NHẬP VÀ HOẠT ĐỘNG (bot) – 17/12/2026 ==============================
   Tài khoản thử nghiệm: is_test_account = 1, tên đăng nhập "bot_…", lớp "<khối>BOT" (ví dụ 10BOT) – tách hẳn khỏi lớp thật.
   Hoạt động của bot: acts.src = exams.src = 'bot'. Không cộng vào lượt truy cập, lượt đăng nhập, thống kê quản trị, xếp hạng lớp thật.
   Mật khẩu bot: sinh ngẫu nhiên mỗi lần chuẩn bị, chỉ trả về một lần cho trình duyệt của quản trị viên; máy chủ chỉ lưu dạng băm. */
const BOT_MAX = { students: 200, teachers: 5, rps: 30 };
const isBotLop = (l) => /BOT$/.test(lopKey(l));
const isBotTk = (tk) => /^bot_/i.test(norm(tk));
function isBotReq(req) {
  if (!req) return false;
  if (req.action === 'login') return isBotTk(req.user);
  const id = norm(req.token).split('|')[0];
  return isBotTk(id) || isBotTk(id.replace(/^gv:/, ''));
}
let bucket = { t: 0, n: 0 };
function botBucket() {                                    // giới hạn tốc độ bot trên mỗi phiên bản máy chủ (cửa sổ 1 giây)
  const now = Date.now();
  if (now - bucket.t >= 1000) bucket = { t: now, n: 0 };
  return ++bucket.n <= BOT_MAX.rps;
}
const randPass = () => { const a = crypto.getRandomValues(new Uint8Array(9)); return 'Bt' + [...a].map((b) => 'abcdefghjkmnpqrstuvwxyz23456789'[b % 31]).join(''); };
async function botCounts(c) {
  const one = async (sql) => ((await c.first(sql)) || {}).n || 0;
  return {
    students: await one('SELECT COUNT(*) n FROM students WHERE is_test_account=1'),
    teachers: await one('SELECT COUNT(*) n FROM teachers WHERE is_test_account=1'),
    acts: await one("SELECT COUNT(*) n FROM acts WHERE src='bot'"),
    exams: await one("SELECT COUNT(*) n FROM exams WHERE src='bot' OR lop LIKE '%BOT'"),
    assigns: await one("SELECT COUNT(*) n FROM assigns WHERE lop LIKE '%BOT'"),
    progs: await one("SELECT COUNT(*) n FROM prog WHERE lop LIKE '%BOT'")
  };
}
async function botStatus(c, t) {
  const runs = (await c.all('SELECT id, at, by, target, summary FROM bot_runs ORDER BY at DESC LIMIT 10')).map((r) => ({ id: r.id, at: iso(r.at), by: r.by, target: r.target, summary: safeJSON(r.summary) }));
  return { ok: true, counts: await botCounts(c), limits: BOT_MAX, runs };
}
/* Tạo (hoặc dùng lại) n tài khoản học sinh, m giáo viên thử nghiệm của khối g, cấp mật khẩu mới; bảo đảm có 1 đề kiểm tra thử nghiệm */
async function botSetup(c, t, req) {
  const n = Math.max(1, Math.min(BOT_MAX.students, Math.floor(+req.students || 10)));
  const m = Math.max(0, Math.min(BOT_MAX.teachers, Math.floor(+req.teachers || 0)));
  const g = [10, 11, 12].indexOf(+req.grade) >= 0 ? +req.grade : 10, lop = g + 'BOT';
  const p3 = (i) => String(i).padStart(3, '0'), accounts = [], stmts = [];
  const insS = c.db.prepare(`INSERT INTO students(k,tk,stt,lop,lopk,ten,ma,mk,active,is_test_account) VALUES(?,?,?,?,?,?,'BOT',?,1,1)
    ON CONFLICT(k) DO UPDATE SET mk=excluded.mk, lop=excluded.lop, lopk=excluded.lopk, active=1, is_test_account=1`);
  const insT = c.db.prepare(`INSERT INTO teachers(k,tk,stt,ten,mk,lops,allc,active,is_test_account) VALUES(?,?,?,?,?,?,0,1,1)
    ON CONFLICT(k) DO UPDATE SET mk=excluded.mk, lops=excluded.lops, allc=0, active=1, is_test_account=1`);
  for (let i = 1; i <= n; i++) {
    const tk = 'bot_hs_' + p3(i), pass = randPass();
    stmts.push(insS.bind(tk, tk, String(i), lop, lop, 'Bot học sinh ' + p3(i), await hashPass(pass)));
    accounts.push({ role: 'hs', tk, pass });
  }
  for (let i = 1; i <= m; i++) {
    const tk = 'bot_gv_' + p3(i), pass = randPass();
    stmts.push(insT.bind(tk, tk, 'B' + i, 'Bot giáo viên ' + p3(i), await hashPass(pass), lop));
    accounts.push({ role: 'gv', tk, pass });
  }
  // tài khoản thật không bao giờ trùng: mọi tên "bot_…" chỉ được tạo ở đây
  const clash = await c.first("SELECT k FROM students WHERE k LIKE 'bot\\_%' ESCAPE '\\' AND COALESCE(is_test_account,0)=0 UNION SELECT k FROM teachers WHERE k LIKE 'bot\\_%' ESCAPE '\\' AND COALESCE(is_test_account,0)=0 LIMIT 1");
  if (clash) return { ok: false, error: 'Có tài khoản thật tên ' + clash.k + ' – không tạo bot để tránh ghi đè.' };
  stmts.push(c.db.prepare("DELETE FROM guard WHERE k LIKE 'fail_bot\\_%' ESCAPE '\\'").bind());
  for (let i = 0; i < stmts.length; i += 50) await c.db.batch(stmts.slice(i, i + 50));
  // đề kiểm tra thử nghiệm cho lớp bot (một đề đang mở là đủ)
  let a = (await c.all("SELECT * FROM assigns WHERE lop=? AND kind='exam' AND removed=0 ORDER BY created DESC LIMIT 1", lop)).map(asg)[0];
  if (!a || (a.due && a.due.getTime() < Date.now() + 3600e3)) {
    const b = await c.first('SELECT lid, title FROM banks WHERE lid LIKE ? ORDER BY lid LIMIT 1', 'g' + g + '-%') || await c.first('SELECT lid, title FROM banks ORDER BY lid LIMIT 1');
    if (b) {
      const now = new Date(), id = 'BOT' + vnStamp(now) + '-' + lop;
      await c.run("INSERT OR REPLACE INTO assigns(id,created,by,lop,kind,lessons,titles,due,note,removed,lim,fmt) VALUES(?,?,?,?,'exam',?,?,?,?,0,0,2)",
        id, now.getTime(), t.tk, lop, b.lid, b.title, now.getTime() + 7 * DAY_MS, 'Đề thử nghiệm của bot');
      a = asg(await c.first('SELECT * FROM assigns WHERE id=?', id));
    }
  }
  return { ok: true, lop, grade: g, accounts, exam: a ? { id: a.id, lesson: a.lessons[0], title: a.titles[0] } : null, counts: await botCounts(c), limits: BOT_MAX };
}
async function botClear(c, t, req) {
  const before = await botCounts(c);
  const ks = "SELECT k FROM students WHERE is_test_account=1";
  await c.db.batch([
    c.db.prepare(`DELETE FROM acts WHERE src='bot' OR k IN (${ks})`).bind(),
    c.db.prepare(`DELETE FROM prog WHERE lop LIKE '%BOT' OR k IN (${ks})`).bind(),
    c.db.prepare(`DELETE FROM checkin WHERE k IN (${ks})`).bind(),
    c.db.prepare(`DELETE FROM checkin_bonus WHERE k IN (${ks})`).bind(),
    c.db.prepare("DELETE FROM exams WHERE src='bot' OR lop LIKE '%BOT'").bind(),
    c.db.prepare("DELETE FROM assigns WHERE lop LIKE '%BOT'").bind(),
    c.db.prepare("DELETE FROM guard WHERE k LIKE 'fail_bot\\_%' ESCAPE '\\'").bind(),
    c.db.prepare('DELETE FROM students WHERE is_test_account=1').bind(),
    c.db.prepare('DELETE FROM teachers WHERE is_test_account=1').bind()
  ].concat(req.runs ? [c.db.prepare('DELETE FROM bot_runs').bind()] : []));
  return { ok: true, deleted: before, counts: await botCounts(c) };
}
async function botReport(c, t, req) {
  const sum = JSON.stringify(req.summary || {}).slice(0, 20000), cfg = JSON.stringify(req.cfg || {}).slice(0, 4000);
  const id = 'RUN' + vnStamp(new Date()) + '-' + Math.random().toString(36).slice(2, 6);
  await c.run('INSERT INTO bot_runs(id, at, by, target, cfg, summary) VALUES(?,?,?,?,?,?)', id, Date.now(), t.tk, norm(req.target).slice(0, 200), cfg, sum);
  return { ok: true, id };
}
