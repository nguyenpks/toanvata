/* Module "Kiểm thử đăng nhập và hoạt động người dùng" (bot) – 17/12/2026.
   Chạy trong trình duyệt của tài khoản quản trị (trang #/teacher/bots). Bot là tài khoản thử nghiệm "bot_…"
   (is_test_account = 1) do máy chủ tạo; mật khẩu sinh mới mỗi lần chuẩn bị, chỉ nằm trong bộ nhớ trang này.
   Kịch bản học sinh: đăng nhập → xem danh mục bài → xem lý thuyết → làm bài tập mẫu → nộp bài → đăng xuất.
   Kịch bản giáo viên: đăng nhập → tổng quan → danh sách lớp → bảng điểm đề thử nghiệm → đăng xuất.
   An toàn: giới hạn số bot đồng thời và số yêu cầu/giây; tự dừng khi tỉ lệ lỗi hoặc thời gian phản hồi vượt ngưỡng,
   hoặc khi máy chủ báo bảo trì / vượt tốc độ; không vượt qua cơ chế bảo mật nào (đăng nhập đúng quy trình). */
(function (w) {
  'use strict';
  const A = w.MathBridgeAccount;
  const $ = (s, r) => (r || document).querySelector(s);
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const MAIN = (A && A.server) || '';
  const CAP = { main: { students: 200, teachers: 5, logins: 1000, conc: 20, rps: 10 }, test: { students: 200, teachers: 5, logins: 5000, conc: 100, rps: 20 } };
  const STEPS = [['login', 'Đăng nhập'], ['catalog', 'Xem danh mục bài học'], ['theory', 'Xem nội dung lý thuyết'], ['practice', 'Làm bài tập mẫu'], ['submit', 'Nộp bài'], ['logout', 'Đăng xuất']];
  const TSTEPS = [['t_overview', 'GV: tổng quan'], ['t_class', 'GV: danh sách lớp'], ['t_report', 'GV: bảng điểm']];
  const ORDER = ['login_bad', 'login', 'catalog', 'theory', 'practice', 'submit', 't_overview', 't_class', 't_report', 'logout'];
  const LABEL = {}; STEPS.concat(TSTEPS).concat([['login_bad', 'Đăng nhập sai (cố ý)']]).forEach(([k, v]) => { LABEL[k] = v; });

  /* ---------------- trạng thái ---------------- */
  let S = fresh();
  function fresh() {
    return { target: 'main', url: MAIN, adminTok: null, prepared: null, running: false, paused: false, stopped: false, stopReason: '',
      cfg: null, t0: 0, t1: 0, done: 0, active: 0, logins: { ok: 0, fail: 0, bad: 0 }, req: [], steps: {}, secs: {}, win: [], log: [],
      lessons: null, ctrls: new Set(), tick: null, status: null, examDone: {} };
  }
  const now = () => performance.now();
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const caps = () => CAP[S.target === 'main' ? 'main' : 'test'];
  const apiUrl = () => (S.target === 'main' ? MAIN : S.url);

  /* ---------------- gọi máy chủ (có đo thời gian, giới hạn tốc độ) ---------------- */
  let starts = [];                       // thời điểm bắt đầu các yêu cầu trong 1 giây gần nhất (cửa sổ trượt)
  async function throttle() {
    for (;;) {
      if (S.stopped) throw new Error('stopped');
      const t = Date.now();
      while (starts.length && t - starts[0] >= 1000) starts.shift();
      if (starts.length < S.cfg.rps) { starts.push(t); return t; }
      await sleep(1000 - (t - starts[0]) + 2);
    }
  }
  async function timed(step, fn) {
    const t0 = await throttle();
    const ctl = new AbortController(); S.ctrls.add(ctl);
    const to = setTimeout(() => ctl.abort(), 15000), t = now();
    let ok = false, err = '', res = null, code = 0;
    try { const r = await fn(ctl.signal); code = r.code; res = r.data; ok = r.ok; err = r.err || ''; }
    catch (e) { err = S.stopped ? 'Dừng khẩn cấp' : (e.name === 'AbortError' ? 'Hết thời gian chờ (15 giây)' : 'Lỗi mạng'); }
    clearTimeout(to); S.ctrls.delete(ctl);
    record(step, ok, now() - t, err, code, t0);
    if (res && (res.maint || res.rate)) stop(res.maint ? 'Máy chủ đang bảo trì' : 'Máy chủ báo vượt giới hạn tốc độ');
    return { ok, res };
  }
  function post(step, body) {
    return timed(step, async (signal) => {
      const r = await fetch(apiUrl(), { method: 'POST', body: JSON.stringify(body), signal });
      let data = null; try { data = await r.json(); } catch (e) { /* trả về không phải JSON */ }
      const ok = r.ok && !!(data && data.ok);
      return { code: r.status, data, ok, err: ok ? '' : ((data && data.error) || ('HTTP ' + r.status)) };
    });
  }
  function get(step, path) {
    return timed(step, async (signal) => {
      const r = await fetch(new URL(path, location.href).href, { signal, cache: 'no-store' });
      const text = await r.text();
      return { code: r.status, data: { len: text.length, text: step === 'catalog' ? text : '' }, ok: r.ok, err: r.ok ? '' : 'HTTP ' + r.status };
    });
  }
  function record(step, ok, ms, err, code, at) {
    at = at || Date.now();
    if (step === 'login_bad') {            // đăng nhập sai cố ý: máy chủ TỪ CHỐI mới là đúng
      const rejected = !ok && code === 200; err = rejected ? '' : (ok ? 'Mật khẩu sai nhưng vẫn đăng nhập được!' : err); ok = rejected; S.logins.bad++;
    } else if (step === 'login') { if (ok) S.logins.ok++; else S.logins.fail++; }
    const st = S.steps[step] || (S.steps[step] = { n: 0, ok: 0, fail: 0, ms: [] });
    st.n++; ok ? st.ok++ : st.fail++; st.ms.push(ms);
    const sec = Math.max(0, Math.floor((at - S.t0) / 1000)), b = S.secs[sec] || (S.secs[sec] = { n: 0, err: 0, ms: 0 });
    b.n++; b.ms += ms; if (!ok) b.err++;
    if (S.req.length < 20000) S.req.push({ t: new Date(at).toISOString(), step, ok, ms: Math.round(ms), code, err });
    S.win.push({ ok, ms }); if (S.win.length > 40) S.win.shift();
    if (!ok) logLine('❌ ' + (LABEL[step] || step) + ': ' + err);
    watchdog();
  }
  function watchdog() {
    if (S.win.length < 20 || S.stopped) return;
    const e = S.win.filter((x) => !x.ok).length / S.win.length * 100;
    const avg = S.win.slice(-20).reduce((a, x) => a + x.ms, 0) / 20;
    if (e > S.cfg.maxErr) stop(`Tự dừng: tỉ lệ lỗi ${e.toFixed(0)}% > ${S.cfg.maxErr}% (máy chủ có thể quá tải)`);
    else if (avg > S.cfg.maxMs) stop(`Tự dừng: thời gian phản hồi trung bình ${Math.round(avg)} ms > ${S.cfg.maxMs} ms (máy chủ có thể quá tải)`);
  }
  function logLine(t) { S.log.unshift(new Date().toLocaleTimeString('vi-VN') + ' · ' + t); if (S.log.length > 60) S.log.pop(); }

  /* ---------------- quản trị trên máy chủ đích ---------------- */
  const OLD = (e) => { throw (/Không rõ yêu cầu/.test(e.message) ? new Error('Máy chủ này chưa được nâng cấp cho module bot (cần đưa bản máy chủ mới lên).') : e); };
  function adminCall(action, data) { return adminCall0(action, data).catch(OLD); }
  function adminCall0(action, data) {
    if (S.target === 'main') return A.api(action, data);
    if (!S.adminTok) return Promise.reject(new Error('Hãy đăng nhập quản trị cho máy chủ thử nghiệm.'));
    return fetch(S.url, { method: 'POST', body: JSON.stringify(Object.assign({ action, token: S.adminTok }, data || {})) })
      .then((r) => r.json()).then((r) => { if (!r.ok) throw new Error(r.error || 'Máy chủ báo lỗi.'); return r; });
  }
  async function prepare() {
    readCfg();
    const r = await adminCall('bot_setup', { students: S.cfg.students, teachers: S.cfg.teachers, grade: S.cfg.grade });
    S.prepared = { lop: r.lop, grade: r.grade, exam: r.exam, hs: r.accounts.filter((a) => a.role === 'hs'), gv: r.accounts.filter((a) => a.role === 'gv') };
    S.examDone = {};
    logLine(`Đã chuẩn bị ${S.prepared.hs.length} học sinh + ${S.prepared.gv.length} giáo viên thử nghiệm (lớp ${r.lop})${r.exam ? ', đề thử nghiệm: ' + r.exam.title : ''}.`);
    S.status = { counts: r.counts, limits: r.limits, runs: (S.status && S.status.runs) || [] };
    paint();
  }

  /* ---------------- kịch bản ---------------- */
  const think = () => sleep(S.cfg.think * (0.5 + Math.random()));
  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  async function lessonsOfGrade() {
    if (!S.lessons) {
      const r = await get('catalog', 'lessons.json');
      try { S.lessons = JSON.parse(r.res.text); } catch (e) { S.lessons = []; }
      return S.lessons.filter((l) => l.grade === S.prepared.grade && l.path);
    }
    if (S.cfg.on.catalog) await get('catalog', 'lessons.json');
    return S.lessons.filter((l) => l.grade === S.prepared.grade && l.path);
  }
  function randomAnswers(items) {
    const a = {};
    (items || []).forEach((it) => {
      if (it.part === 1) a[it.id] = String(Math.floor(Math.random() * ((it.opts || []).length || 4)));
      else if (it.part === 2) a[it.id] = (it.items || []).map(() => (Math.random() < 0.5 ? 'D' : 'S')).join('');
      else a[it.id] = String(Math.floor(Math.random() * 20));
    });
    return a;
  }
  async function studentSession(acc, i) {
    const on = S.cfg.on;
    if (Math.random() * 100 < S.cfg.badPct) { await post('login_bad', { action: 'login', user: acc.tk, pass: acc.pass + 'x' }); await think(); }
    const L = await post('login', { action: 'login', user: acc.tk, pass: acc.pass });
    if (!L.ok) return;
    const tok = L.res.token; await think();
    const ls = await lessonsOfGrade(); await think();
    const les = ls.length ? pick(ls) : null;
    if (on.theory && les) { await get('theory', les.path); await think(); }
    if (on.practice) {
      const total = 10, right = Math.floor(Math.random() * 11);
      await post('practice', { action: 'sync', token: tok, events: [{ type: 'quiz', id: les ? les.id : 'bot-lesson', title: 'Bài tập mẫu (bot)', level: String(1 + (i % 3)), right, total, done: total, uid: 'bot-' + Date.now().toString(36) + '-' + i + '-' + Math.random().toString(36).slice(2, 7), at: new Date().toISOString() }] });
      await think();
    }
    if (on.submit && S.prepared.exam && !S.examDone[acc.tk]) {
      const st = await post('submit', { action: 'exam_start', token: tok, aid: S.prepared.exam.id });
      if (st.ok && st.res.state === 'doing') {
        await think();
        const sb = await post('submit', { action: 'exam_submit', token: tok, aid: S.prepared.exam.id, answers: randomAnswers(st.res.items) });
        if (sb.ok) S.examDone[acc.tk] = 1;
      } else if (st.ok) S.examDone[acc.tk] = 1;
    } else if (on.submit) {   // đã nộp đề: nộp bài Kiểm tra qua bài (20 câu) như học sinh làm lại
      const right = 10 + Math.floor(Math.random() * 11);
      await post('submit', { action: 'sync', token: tok, events: [{ type: 'quiz', id: les ? les.id : 'bot-lesson', title: 'Kiểm tra qua bài (bot)', level: 'KT', right, total: 20, done: 20, uid: 'botkt-' + Date.now().toString(36) + '-' + i + '-' + Math.random().toString(36).slice(2, 7) }] });
    }
    if (on.logout) record('logout', true, 0, '', 200);      // đăng xuất trên website chỉ xoá phiên ở máy (không gọi máy chủ)
  }
  async function teacherSession(acc) {
    const L = await post('login', { action: 'login', user: acc.tk, pass: acc.pass });
    if (!L.ok) return;
    const tok = L.res.token; await think();
    await post('t_overview', { action: 't_overview', token: tok }); await think();
    await post('t_class', { action: 't_class', token: tok, lop: S.prepared.lop }); await think();
    if (S.prepared.exam) { await post('t_report', { action: 't_report', token: tok, id: S.prepared.exam.id }); await think(); }
    if (S.cfg.on.logout) record('logout', true, 0, '', 200);
  }

  /* ---------------- điều khiển ---------------- */
  async function start() {
    if (S.running) return;
    readCfg();
    if (S.target !== 'main' && !S.adminTok) return say('Hãy đăng nhập quản trị cho máy chủ thử nghiệm trước.');
    if (S.target === 'main' && !$('#bConfirm').checked) return say('Hãy đánh dấu ô xác nhận chạy trên máy chủ chính (trong giới hạn an toàn).');
    Object.assign(S, { running: true, paused: false, stopped: false, stopReason: '', done: 0, active: 0, logins: { ok: 0, fail: 0, bad: 0 }, req: [], steps: {}, secs: {}, win: [], t0: Date.now(), t1: 0 });
    starts = [];
    paint();
    try { if (!S.prepared || S.prepared.hs.length !== S.cfg.students || S.prepared.gv.length !== S.cfg.teachers || S.prepared.grade !== S.cfg.grade) await prepare(); }
    catch (e) { S.running = false; say('Không chuẩn bị được tài khoản: ' + e.message); paint(); return; }
    S.t0 = Date.now();
    logLine(`Bắt đầu: ${S.cfg.logins} lượt đăng nhập, ${S.cfg.conc} bot đồng thời, tối đa ${S.cfg.rps} yêu cầu/giây.`);
    const pool = S.prepared.hs.map((a) => ({ a, gv: false })).concat(S.prepared.gv.map((a) => ({ a, gv: true })));
    for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
    let next = 0;
    const conc = Math.min(S.cfg.conc, pool.length);
    const worker = async () => {
      while (!S.stopped) {
        while (S.paused && !S.stopped) await sleep(200);
        if (S.stopped || next >= S.cfg.logins) return;
        const i = next++, slot = pool.shift(); if (!slot) { next--; await sleep(50); continue; }
        S.active++;
        try { slot.gv ? await teacherSession(slot.a) : await studentSession(slot.a, i); } catch (e) { if (e.message !== 'stopped') logLine('⚠️ ' + e.message); }
        S.active--; S.done++; pool.push(slot);
      }
    };
    S.tick = setInterval(paintLive, 500);
    await Promise.all(Array.from({ length: conc }, worker));
    finish();
  }
  function stop(reason) {
    if (S.stopped) return;
    S.stopped = true; S.stopReason = reason || 'Đã dừng khẩn cấp';
    S.ctrls.forEach((c) => c.abort()); logLine('⛔ ' + S.stopReason);
  }
  async function finish() {
    clearInterval(S.tick); S.running = false; S.t1 = Date.now();
    logLine(S.stopReason ? 'Kết thúc sớm: ' + S.stopReason : '✅ Hoàn thành kiểm thử.');
    paint();
    try { await adminCall('bot_report', { target: apiUrl(), cfg: S.cfg, summary: summary() }); loadStatus(); } catch (e) { /* lưu báo cáo không bắt buộc */ }
  }
  async function clearData() {
    if (S.running) return say('Hãy dừng kiểm thử trước khi xoá dữ liệu.');
    if (!w.confirm('Xoá toàn bộ tài khoản và dữ liệu THỬ NGHIỆM (bot) trên máy chủ? Tài khoản và kết quả học sinh thật không bị ảnh hưởng.')) return;
    try {
      const r = await adminCall('bot_clear', { runs: $('#bClearRuns') && $('#bClearRuns').checked });
      const d = r.deleted; S.prepared = null;
      say(`Đã xoá: ${d.students} học sinh bot, ${d.teachers} giáo viên bot, ${d.acts} hoạt động, ${d.exams} bài làm, ${d.assigns} đề thử nghiệm.`);
      loadStatus();
    } catch (e) { say('Không xoá được: ' + e.message); }
  }
  function loadStatus() {
    adminCall('bot_status', {}).then((r) => { S.status = r; paintStatus(); }).catch((e) => { const el = $('#bStatus'); if (el) el.innerHTML = '<p class="muted">Chưa đọc được trạng thái máy chủ: ' + esc(e.message) + '</p>'; });
  }

  /* ---------------- số liệu ---------------- */
  const pct = (a, p) => { if (!a.length) return 0; const s = a.slice().sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.floor(p / 100 * s.length))]; };
  function allMs() { const out = []; Object.keys(S.steps).forEach((k) => { if (k !== 'logout') out.push(...S.steps[k].ms); }); return out; }
  function summary() {
    const ms = allMs(), dur = ((S.t1 || Date.now()) - S.t0) / 1000;
    const n = Object.keys(S.steps).filter((k) => k !== 'logout').reduce((a, k) => a + S.steps[k].n, 0);
    const errs = Object.keys(S.steps).filter((k) => k !== 'logout').reduce((a, k) => a + S.steps[k].fail, 0);
    return { bots: S.prepared ? S.prepared.hs.length + S.prepared.gv.length : 0, sessions: S.done, logins: S.logins.ok + S.logins.fail + S.logins.bad, loginOk: S.logins.ok, loginFail: S.logins.fail + S.logins.bad, loginUnexpected: S.logins.fail, loginBad: S.logins.bad,
      requests: n, errors: errs, avgMs: ms.length ? Math.round(ms.reduce((a, x) => a + x, 0) / ms.length) : 0, p95Ms: Math.round(pct(ms, 95)), maxMs: Math.round(ms.length ? Math.max(...ms) : 0),
      seconds: Math.round(dur), rps: dur ? +(n / dur).toFixed(1) : 0, stopReason: S.stopReason || '',
      steps: Object.keys(S.steps).sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map((k) => ({ step: LABEL[k] || k, n: S.steps[k].n, ok: S.steps[k].ok, fail: S.steps[k].fail, avgMs: Math.round(S.steps[k].ms.reduce((a, x) => a + x, 0) / S.steps[k].ms.length), p95Ms: Math.round(pct(S.steps[k].ms, 95)) })) };
  }

  /* ---------------- xuất báo cáo ---------------- */
  function rows() {
    const s = summary(), c = S.cfg || {};
    const head = [['BÁO CÁO KIỂM THỬ ĐĂNG NHẬP VÀ HOẠT ĐỘNG (BOT)'], ['Máy chủ', apiUrl()], ['Bắt đầu', S.t0 ? new Date(S.t0).toLocaleString('vi-VN') : ''], ['Thời gian chạy (giây)', s.seconds],
      ['Cấu hình', `${c.students} HS bot, ${c.teachers} GV bot, khối ${c.grade}, ${c.logins} lượt, ${c.conc} đồng thời, ${c.rps} yêu cầu/giây`], ['Dừng sớm', s.stopReason || 'Không'],
      [], ['Chỉ số', 'Giá trị'], ['Tổng số bot', s.bots], ['Phiên đã chạy', s.sessions], ['Lượt đăng nhập', s.logins], ['Đăng nhập thành công', s.loginOk], ['Đăng nhập thất bại', s.loginFail], ['  – trong đó sai cố ý (bị từ chối đúng)', s.loginBad], ['  – thất bại ngoài dự kiến', s.loginUnexpected], ['Tổng yêu cầu', s.requests], ['Yêu cầu lỗi', s.errors], ['Thời gian phản hồi TB (ms)', s.avgMs], ['P95 (ms)', s.p95Ms], ['Lớn nhất (ms)', s.maxMs], ['Yêu cầu/giây TB', s.rps],
      [], ['Bước', 'Số lần', 'Thành công', 'Lỗi', 'TB (ms)', 'P95 (ms)']].concat(s.steps.map((x) => [x.step, x.n, x.ok, x.fail, x.avgMs, x.p95Ms]));
    const log = [['Thời điểm', 'Bước', 'Kết quả', 'Thời gian (ms)', 'Mã HTTP', 'Lỗi']].concat(S.req.map((r) => [r.t, LABEL[r.step] || r.step, r.ok ? 'Đạt' : 'Lỗi', r.ms, r.code, r.err]));
    const sec = [['Giây', 'Yêu cầu', 'Lỗi', 'TB (ms)']].concat(Object.keys(S.secs).map(Number).sort((a, b) => a - b).map((k) => [k, S.secs[k].n, S.secs[k].err, Math.round(S.secs[k].ms / S.secs[k].n)]));
    return { head, log, sec };
  }
  function download(name, blob) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); }
  const stamp = () => new Date().toISOString().slice(0, 16).replace(/[-:T]/g, '');
  function exportCSV() {
    if (!S.t0) return say('Chưa có dữ liệu kiểm thử.');
    const r = rows(), cell = (v) => { const s = String(v == null ? '' : v); return /[",\n;]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
    const txt = r.head.concat([[], ['THEO GIÂY']], r.sec, [[], ['NHẬT KÝ YÊU CẦU']], r.log).map((row) => row.map(cell).join(',')).join('\r\n');
    download('bao-cao-kiem-thu-bot-' + stamp() + '.csv', new Blob(['\ufeff' + txt], { type: 'text/csv;charset=utf-8' }));
  }
  function exportXLS() {
    if (!S.t0) return say('Chưa có dữ liệu kiểm thử.');
    const r = rows(), x = (s) => esc(s);
    const sheet = (name, data) => `<Worksheet ss:Name="${x(name)}"><Table>${data.map((row) => `<Row>${row.map((v) => `<Cell><Data ss:Type="${typeof v === 'number' ? 'Number' : 'String'}">${x(v)}</Data></Cell>`).join('')}</Row>`).join('')}</Table></Worksheet>`;
    const xml = `<?xml version="1.0" encoding="UTF-8"?><?mso-application progid="Excel.Sheet"?><Workbook xmlns="urn:schemas-microsoft-com:office:spreadsheet" xmlns:ss="urn:schemas-microsoft-com:office:spreadsheet">${sheet('Tổng hợp', r.head)}${sheet('Theo giây', r.sec)}${sheet('Nhật ký', r.log)}</Workbook>`;
    download('bao-cao-kiem-thu-bot-' + stamp() + '.xls', new Blob([xml], { type: 'application/vnd.ms-excel' }));
  }

  /* ---------------- giao diện ---------------- */
  function readCfg() {
    const v = (id, d) => { const el = $('#' + id); return el ? +el.value || 0 : d; }, cp = caps(), cl = (x, a, b) => Math.max(a, Math.min(b, Math.round(x)));
    const on = {}; STEPS.forEach(([k]) => { const el = $('#bs_' + k); on[k] = k === 'login' ? true : (el ? el.checked : true); });
    S.cfg = { students: cl(v('bStu', 10), 1, cp.students), teachers: cl(v('bTea', 1), 0, cp.teachers), grade: [10, 11, 12].indexOf(v('bGrade', 10)) >= 0 ? v('bGrade', 10) : 10,
      logins: cl(v('bLogins', 50), 1, cp.logins), conc: cl(v('bConc', 5), 1, cp.conc), rps: cl(v('bRps', 5), 1, cp.rps), badPct: cl(v('bBad', 0), 0, 20),
      think: cl(v('bThink', 300), 0, 5000), maxErr: cl(v('bMaxErr', 20), 1, 100), maxMs: cl(v('bMaxMs', 4000), 200, 30000), on };
    ['bStu', 'bTea', 'bLogins', 'bConc', 'bRps', 'bBad', 'bThink', 'bMaxErr', 'bMaxMs'].forEach((id) => { const el = $('#' + id); const map = { bStu: 'students', bTea: 'teachers', bLogins: 'logins', bConc: 'conc', bRps: 'rps', bBad: 'badPct', bThink: 'think', bMaxErr: 'maxErr', bMaxMs: 'maxMs' }; if (el) el.value = S.cfg[map[id]]; });
    return S.cfg;
  }
  function say(t) { const el = $('#bMsg'); if (el) { el.textContent = t; el.hidden = !t; } }
  function html() {
    const cp = caps(), c = S.cfg || {};
    const num = (id, label, val, max, hint) => `<label class="field">${label}<input id="${id}" type="number" inputmode="numeric" min="0" max="${max}" value="${val}">${hint ? `<small class="muted">${hint}</small>` : ''}</label>`;
    return `<p class="back"><a href="#/teacher/admin">← Quản lý tài khoản</a></p>
    <h1>🤖 Kiểm thử đăng nhập và hoạt động (bot)</h1>
    <p class="muted">Bot là tài khoản <b>thử nghiệm</b> (tên <code>bot_…</code>, lớp <code>…BOT</code>) do máy chủ tạo riêng. Dữ liệu của bot được đánh dấu và <b>không</b> cộng vào thống kê, xếp hạng hay kết quả của học sinh thật. Chỉ tài khoản quản trị dùng được trang này.</p>
    <div class="card bcard"><h2>1. Máy chủ kiểm thử</h2>
      <label class="bradio"><input type="radio" name="bTarget" value="main" ${S.target === 'main' ? 'checked' : ''}> Máy chủ chính (giới hạn an toàn: tối đa ${CAP.main.conc} bot đồng thời, ${CAP.main.rps} yêu cầu/giây, ${CAP.main.logins} lượt)</label>
      <label class="bradio"><input type="radio" name="bTarget" value="test" ${S.target === 'test' ? 'checked' : ''}> Máy chủ thử nghiệm riêng (bản sao, ví dụ máy chủ mô phỏng của nhóm)</label>
      <div id="bTestBox" ${S.target === 'test' ? '' : 'hidden'}>
        <label class="field">Địa chỉ máy chủ thử nghiệm<input id="bUrl" value="${esc(S.url === MAIN ? '' : S.url)}" placeholder="http://localhost:8799/"></label>
        <div class="brow"><label class="field">Tài khoản quản trị<input id="bAU" autocapitalize="off"></label><label class="field">Mật khẩu<input id="bAP" type="password"></label>
        <button class="btn ghost" type="button" data-bot="alogin">Đăng nhập quản trị</button></div><p class="small muted" id="bAOk">${S.adminTok ? '✅ Đã đăng nhập quản trị máy chủ thử nghiệm.' : ''}</p>
      </div>
      <label class="bradio" id="bConfirmBox" ${S.target === 'main' ? '' : 'hidden'}><input type="checkbox" id="bConfirm"> Tôi xác nhận chạy bot trên máy chủ chính trong giới hạn an toàn, nên chạy ngoài giờ học sinh làm bài.</label>
    </div>
    <div class="card bcard"><h2>2. Cấu hình</h2>
      <div class="bgrid">
        ${num('bStu', 'Số tài khoản học sinh thử nghiệm', c.students || 10, cp.students, 'tối đa ' + cp.students)}
        ${num('bTea', 'Số tài khoản giáo viên thử nghiệm', c.teachers == null ? 1 : c.teachers, cp.teachers, 'tối đa ' + cp.teachers)}
        <label class="field">Khối lớp<select id="bGrade">${[10, 11, 12].map((g) => `<option value="${g}" ${(c.grade || 10) === g ? 'selected' : ''}>Lớp ${g}</option>`).join('')}</select></label>
        ${num('bLogins', 'Số lượt đăng nhập cần kiểm thử', c.logins || 50, cp.logins, 'mỗi lượt = một phiên đủ kịch bản')}
        ${num('bConc', 'Số người dùng đồng thời', c.conc || 5, cp.conc, 'không vượt số tài khoản; tối đa ' + cp.conc)}
        ${num('bRps', 'Giới hạn yêu cầu/giây', c.rps || 5, cp.rps, 'tối đa ' + cp.rps)}
        ${num('bThink', 'Thời gian nghỉ giữa các bước (ms)', c.think == null ? 300 : c.think, 5000, 'mô phỏng người dùng đọc bài')}
        ${num('bBad', 'Tỉ lệ đăng nhập sai cố ý (%)', c.badPct || 0, 20, 'kiểm tra nhánh báo lỗi; tối đa 20%')}
        ${num('bMaxErr', 'Tự dừng khi tỉ lệ lỗi vượt (%)', c.maxErr || 20, 100, 'tính trên 40 yêu cầu gần nhất')}
        ${num('bMaxMs', 'Tự dừng khi phản hồi TB vượt (ms)', c.maxMs || 4000, 30000, 'tính trên 20 yêu cầu gần nhất')}
      </div>
      <p class="small"><b>Kịch bản học sinh:</b> ${STEPS.map(([k, v]) => `<label class="bchk"><input type="checkbox" id="bs_${k}" ${k === 'login' ? 'checked disabled' : (!S.cfg || S.cfg.on[k] ? 'checked' : '')}> ${v}</label>`).join('')}</p>
      <p class="small muted">Kịch bản giáo viên: đăng nhập → tổng quan → danh sách lớp thử nghiệm → bảng điểm đề thử nghiệm → đăng xuất.</p>
    </div>
    <div class="bbar">
      <button class="btn" type="button" data-bot="start">▶ Bắt đầu</button>
      <button class="btn ghost" type="button" data-bot="pause">⏸ Tạm dừng</button>
      <button class="btn bdanger" type="button" data-bot="stop">⛔ Dừng khẩn cấp</button>
      <button class="btn ghost" type="button" data-bot="prepare">Chuẩn bị tài khoản</button>
      <button class="btn ghost" type="button" data-bot="csv">⬇ CSV</button>
      <button class="btn ghost" type="button" data-bot="xls">⬇ Excel</button>
      <button class="btn ghost bdanger2" type="button" data-bot="clear">🗑 Xoá dữ liệu thử nghiệm</button>
    </div>
    <p class="anote" id="bMsg" hidden></p>
    <div id="bLive"></div>
    <div class="card bcard"><h2>Hoạt động theo thời gian</h2><canvas id="bChart" height="220"></canvas>
      <div class="rlegend"><span><i class="bl-req"></i>Yêu cầu/giây</span><span><i class="bl-err"></i>Lỗi</span><span><i class="bl-ms"></i>Thời gian phản hồi TB (ms, trục phải)</span></div></div>
    <div id="bSteps"></div>
    <div class="card bcard"><h2>Nhật ký</h2><div id="bLog" class="blog"></div></div>
    <div class="card bcard" id="bStatus"><p class="muted">Đang đọc trạng thái máy chủ…</p></div>`;
  }
  function paintLive() {
    const el = $('#bLive'); if (!el) return;
    const s = summary(), total = S.cfg ? S.cfg.logins : 0, p = total ? Math.min(100, 100 * S.done / total) : 0;
    const last = Object.keys(S.secs).map(Number).sort((a, b) => b - a)[1];
    const nowRps = last != null && S.secs[last] ? S.secs[last].n : 0;
    const state = S.running ? (S.paused ? '⏸ Đang tạm dừng' : '▶ Đang chạy') : (S.t0 ? (S.stopReason ? '⛔ ' + S.stopReason : '✅ Đã hoàn thành') : 'Chưa chạy');
    el.innerHTML = `<div class="grid bstats">
      <div class="card mint"><small>Tổng số bot</small><div class="stat">${s.bots || (S.cfg ? S.cfg.students + S.cfg.teachers : 0)}</div></div>
      <div class="card yellow"><small>Bot đang hoạt động</small><div class="stat">${S.active}</div></div>
      <div class="card"><small>Tổng lượt đăng nhập thử nghiệm</small><div class="stat">${s.logins}</div></div>
      <div class="card"><small>Thành công · Thất bại</small><div class="stat"><span class="bok">${s.loginOk}</span> · <span class="bfail">${s.loginFail}</span></div>${s.loginBad ? `<p class="small muted">gồm ${s.loginBad} lượt sai mật khẩu cố ý (bị từ chối đúng)</p>` : ''}</div>
      <div class="card"><small>Phản hồi trung bình</small><div class="stat">${s.avgMs}<small> ms</small></div><p class="small muted">P95 ${s.p95Ms} ms · ${nowRps} yêu cầu/giây</p></div>
      <div class="card"><small>Yêu cầu · lỗi</small><div class="stat">${s.requests} <small>· ${s.errors}</small></div></div>
    </div>
    <p class="small"><b>${esc(state)}</b> · ${S.done}/${total} phiên · ${s.seconds} giây</p>
    <div class="bprog"><i style="width:${p.toFixed(1)}%"></i><span>${p.toFixed(0)}%</span></div>`;
    const sl = $('#bSteps');
    if (sl) sl.innerHTML = s.steps.length ? `<div class="card bcard"><h2>Kết quả theo bước</h2><div class="twrap"><table class="ttable"><thead><tr><th>Bước</th><th>Số lần</th><th>Thành công</th><th>Lỗi</th><th>TB (ms)</th><th>P95 (ms)</th></tr></thead><tbody>
      ${s.steps.map((x) => `<tr><td class="tname">${esc(x.step)}</td><td>${x.n}</td><td>${x.ok}</td><td>${x.fail ? `<b class="bfail">${x.fail}</b>` : 0}</td><td>${x.avgMs}</td><td>${x.p95Ms}</td></tr>`).join('')}</tbody></table></div></div>` : '';
    const lg = $('#bLog'); if (lg) lg.innerHTML = S.log.length ? S.log.map((t) => `<div>${esc(t)}</div>`).join('') : '<span class="muted">Chưa có.</span>';
    const pb = $('[data-bot="pause"]'); if (pb) pb.textContent = S.paused ? '▶ Tiếp tục' : '⏸ Tạm dừng';
    drawChart();
  }
  function drawChart() {
    const cv = $('#bChart'); if (!cv) return;
    const dpr = w.devicePixelRatio || 1, W = cv.clientWidth || 600, H = 220;
    cv.width = W * dpr; cv.height = H * dpr; const g = cv.getContext('2d'); g.scale(dpr, dpr); g.clearRect(0, 0, W, H);
    const keys = Object.keys(S.secs).map(Number); if (!keys.length) { g.fillStyle = '#7b8b84'; g.font = '13px sans-serif'; g.fillText('Biểu đồ hiện khi bắt đầu kiểm thử.', 12, 24); return; }
    const end = Math.max(...keys), beg = Math.max(0, end - 119), xs = []; for (let k = beg; k <= end; k++) xs.push(k);
    const L = 36, R = 44, T = 10, B = 24, pw = W - L - R, ph = H - T - B;
    const maxN = Math.max(1, ...xs.map((k) => (S.secs[k] || { n: 0 }).n)), avgOf = (k) => (S.secs[k] && S.secs[k].n ? S.secs[k].ms / S.secs[k].n : null);
    const maxMs = Math.max(100, ...xs.map((k) => avgOf(k) || 0));
    g.strokeStyle = '#e3ece8'; g.fillStyle = '#7b8b84'; g.font = '11px sans-serif'; g.lineWidth = 1;
    for (let i = 0; i <= 4; i++) { const y = T + ph * i / 4; g.beginPath(); g.moveTo(L, y); g.lineTo(L + pw, y); g.stroke(); g.fillText(String(Math.round(maxN * (1 - i / 4))), 4, y + 4); g.fillText(String(Math.round(maxMs * (1 - i / 4))), L + pw + 4, y + 4); }
    const bw = pw / xs.length;
    xs.forEach((k, i) => { const b = S.secs[k]; if (!b) return; const h = ph * b.n / maxN, he = ph * b.err / maxN, x = L + i * bw;
      g.fillStyle = '#7fcfae'; g.fillRect(x + 0.5, T + ph - h, Math.max(1, bw - 1), h);
      if (b.err) { g.fillStyle = '#e0565b'; g.fillRect(x + 0.5, T + ph - he, Math.max(1, bw - 1), he); } });
    g.strokeStyle = '#2f5fbf'; g.lineWidth = 2; g.beginPath(); let st = false;
    xs.forEach((k, i) => { const a = avgOf(k); if (a == null) return; const x = L + i * bw + bw / 2, y = T + ph - ph * a / maxMs; if (!st) { g.moveTo(x, y); st = true; } else g.lineTo(x, y); });
    g.stroke(); g.fillStyle = '#7b8b84'; g.fillText('giây ' + beg, L, H - 6); g.fillText('giây ' + end, L + pw - 50, H - 6);
  }
  function paintStatus() {
    const el = $('#bStatus'), r = S.status; if (!el || !r) return;
    const c = r.counts || {};
    el.innerHTML = `<h2>Dữ liệu thử nghiệm trên máy chủ</h2>
    <p class="small">Học sinh bot: <b>${c.students || 0}</b> · Giáo viên bot: <b>${c.teachers || 0}</b> · Hoạt động mô phỏng: <b>${c.acts || 0}</b> · Bài làm: <b>${c.exams || 0}</b> · Đề thử nghiệm: <b>${c.assigns || 0}</b></p>
    <label class="bchk small"><input type="checkbox" id="bClearRuns"> Khi xoá, xoá cả lịch sử các lần chạy</label>
    ${(r.runs || []).length ? `<h3>Các lần chạy gần đây</h3><div class="twrap"><table class="ttable"><thead><tr><th>Thời điểm</th><th>Người chạy</th><th>Lượt đăng nhập (đạt/lỗi)</th><th>TB / P95 (ms)</th><th>Yêu cầu/giây</th><th>Ghi chú</th></tr></thead><tbody>
      ${r.runs.map((x) => { const s = x.summary || {}; return `<tr><td>${esc(new Date(x.at).toLocaleString('vi-VN'))}</td><td>${esc(x.by)}</td><td>${s.logins || 0} (${s.loginOk || 0}/${s.loginFail || 0})</td><td>${s.avgMs || 0} / ${s.p95Ms || 0}</td><td>${s.rps || 0}</td><td>${esc(s.stopReason || 'Hoàn thành')}</td></tr>`; }).join('')}</tbody></table></div>` : ''}`;
  }
  function paint() { paintLive(); paintStatus(); }
  function mount() {
    if (!$('#bLive')) return;
    paint(); loadStatus();
    w.removeEventListener('resize', drawChart); w.addEventListener('resize', drawChart);
  }
  document.addEventListener('change', (e) => {
    if (e.target.name === 'bTarget') {
      if (S.running) { e.preventDefault(); say('Đang chạy – hãy dừng trước khi đổi máy chủ.'); return; }
      readCfg(); S.target = e.target.value; S.prepared = null; S.adminTok = null; S.lessons = null; S.status = null;
      if (S.target === 'main') S.url = MAIN;
      $('#view').innerHTML = html(); paint();             // vẽ lại để cập nhật giới hạn an toàn của máy chủ đã chọn
      if (S.target === 'main') loadStatus(); else { const st = $('#bStatus'); if (st) st.innerHTML = '<p class="muted">Đăng nhập quản trị máy chủ thử nghiệm để xem trạng thái.</p>'; }
    }
  });
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-bot]'); if (!b) return;
    const act = b.dataset.bot; say('');
    if (act === 'start') start();
    else if (act === 'pause') { if (S.running) { S.paused = !S.paused; logLine(S.paused ? '⏸ Tạm dừng (các yêu cầu đang chạy được hoàn tất).' : '▶ Tiếp tục.'); paintLive(); } }
    else if (act === 'stop') { if (S.running) stop('Dừng khẩn cấp (quản trị viên bấm)'); }
    else if (act === 'prepare') { if (S.running) return; prepare().catch((x) => say('Không chuẩn bị được: ' + x.message)); }
    else if (act === 'csv') exportCSV();
    else if (act === 'xls') exportXLS();
    else if (act === 'clear') clearData();
    else if (act === 'alogin') {
      S.url = ($('#bUrl').value || '').trim();
      if (!/^https?:\/\//.test(S.url)) return say('Địa chỉ máy chủ thử nghiệm phải bắt đầu bằng http:// hoặc https://');
      if (S.url.replace(/\/+$/, '') === MAIN.replace(/\/+$/, '')) return say('Đây là máy chủ chính – hãy chọn mục "Máy chủ chính".');
      fetch(S.url, { method: 'POST', body: JSON.stringify({ action: 'login', user: $('#bAU').value, pass: $('#bAP').value }) }).then((r) => r.json()).then((r) => {
        if (!r.ok) throw new Error(r.error || 'Đăng nhập không thành công.');
        if (!(r.user && r.user.role === 'gv' && (r.user.lops || []).indexOf('Tất cả') >= 0)) throw new Error('Tài khoản này không phải quản trị.');
        S.adminTok = r.token; $('#bAP').value = ''; $('#bAOk').textContent = '✅ Đã đăng nhập quản trị máy chủ thử nghiệm.'; loadStatus();
      }).catch((x) => say(x.message === 'Failed to fetch' ? 'Không kết nối được máy chủ thử nghiệm.' : x.message));
    }
  });
  w.addEventListener('beforeunload', (e) => { if (S.running) { e.preventDefault(); e.returnValue = ''; } });
  w.BotLab = { html, mount, stop: () => stop('Rời trang'), state: () => S, summary };
})(window);
