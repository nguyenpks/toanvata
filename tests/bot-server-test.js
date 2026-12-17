/* Kiểm thử máy chủ cho module bot (chạy: node tests/bot-server-test.js). Dùng worker-sim (D1 giả lập, dữ liệu giả). */
'use strict';
const { makeEnv } = require('./worker-sim.js');
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else fail++; console.log((c ? 'ĐẠT  ' : 'LỖI  ') + m); };

(async () => {
  const { call, db } = await makeEnv({ banks: ['g10-stats-03'] });
  const q = (sql, ...p) => db.db.prepare(sql).get(...p);
  const adm = (await call({ action: 'login', user: 'admin', pass: '444444' })).token;
  const gv1 = (await call({ action: 'login', user: 'gv1', pass: '222222' })).token;
  const hs = (await call({ action: 'login', user: 'hs00', pass: '111111' })).token;
  const before = (await call({ action: 'a_stats', token: adm }));
  const realStu = q('SELECT COUNT(*) n FROM students').n;

  // 1. Phân quyền: chỉ quản trị
  ok((await call({ action: 'bot_setup', token: gv1, students: 3 })).ok === false, 'giáo viên thường không chạy được bot_setup');
  ok((await call({ action: 'bot_setup', token: hs, students: 3 })).ok === false, 'học sinh không chạy được bot_setup');
  ok((await call({ action: 'bot_setup', students: 3 })).ok === false, 'không có mã phiên thì bị từ chối');

  // 2. Tạo tài khoản thử nghiệm
  const s = await call({ action: 'bot_setup', token: adm, students: 12, teachers: 2, grade: 10 });
  ok(s.ok && s.accounts.length === 14 && s.lop === '10BOT', 'tạo 12 học sinh + 2 giáo viên thử nghiệm, lớp 10BOT');
  ok(s.exam && s.exam.lesson === 'g10-stats-03', 'tạo đề kiểm tra thử nghiệm từ ngân hàng khối 10');
  ok(q("SELECT COUNT(*) n FROM students WHERE is_test_account=1").n === 12 && q("SELECT COUNT(*) n FROM teachers WHERE is_test_account=1").n === 2, 'trường is_test_account = 1');
  const mk = q("SELECT mk FROM students WHERE k='bot_hs_001'").mk;
  ok(/^sha256\$/.test(mk) && mk.indexOf(s.accounts[0].pass) < 0, 'mật khẩu bot chỉ lưu dạng băm');
  ok((await call({ action: 'bot_setup', token: adm, students: 999 })).accounts.length === 200, 'giới hạn tối đa 200 tài khoản học sinh');
  await call({ action: 'bot_setup', token: adm, students: 12, teachers: 2, grade: 10 }).then((x) => { s.accounts = x.accounts; });
  ok(q("SELECT COUNT(*) n FROM students WHERE is_test_account=1").n === 200, 'chạy lại không tạo trùng (dùng lại tài khoản cũ)');

  // 3. Kịch bản học sinh bot
  const b = s.accounts.find((a) => a.role === 'hs');
  const L = await call({ action: 'login', user: b.tk, pass: b.pass });
  ok(L.ok && L.user.lop === '10BOT', 'bot học sinh đăng nhập được');
  ok((await call({ action: 'login', user: b.tk, pass: 'sai' })).ok === false, 'đăng nhập sai mật khẩu bị từ chối');
  const sy = await call({ action: 'sync', token: L.token, events: [{ type: 'quiz', id: 'g10-stats-03', level: '1', right: 7, total: 10, done: 10, uid: 'bt-1' }] });
  ok(sy.ok && sy.saved === 1, 'bot làm bài tập mẫu (ghi luyện tập)');
  ok(q("SELECT src FROM acts WHERE uid='bt-1'").src === 'bot', 'hoạt động bot đánh dấu src = bot');
  const ex = s.exam.id;
  const st = await call({ action: 'exam_start', token: L.token, aid: ex });
  ok(st.ok && st.items.length === 11, 'bot bắt đầu đề kiểm tra thử nghiệm (11 câu)');
  const sb = await call({ action: 'exam_submit', token: L.token, aid: ex, answers: {} });
  ok(sb.ok && q('SELECT src FROM exams WHERE aid=? AND k=?', ex, b.tk).src === 'bot', 'bot nộp bài, bài làm đánh dấu src = bot');

  // 4. Kịch bản giáo viên bot: chỉ thấy lớp thử nghiệm
  const g = s.accounts.find((a) => a.role === 'gv');
  const T = await call({ action: 'login', user: g.tk, pass: g.pass });
  const ov = await call({ action: 't_overview', token: T.token });
  ok(ov.ok && ov.classes.length === 1 && ov.classes[0].lop === '10BOT', 'giáo viên bot chỉ thấy lớp 10BOT');
  ok((await call({ action: 't_class', token: T.token, lop: '10A1' })).ok === false, 'giáo viên bot không xem được lớp thật');
  ok((await call({ action: 't_report', token: T.token, id: ex })).ok, 'giáo viên bot xem bảng điểm đề thử nghiệm');
  ok((await call({ action: 'a_list', token: T.token })).ok === false, 'giáo viên bot không có quyền quản trị');

  // 5. Không lẫn vào dữ liệu thật
  const after = await call({ action: 'a_stats', token: adm });
  ok(after.logins === before.logins, 'lượt đăng nhập của bot không cộng vào thống kê (' + before.logins + ' → ' + after.logins + ')');
  ok(after.students.total === before.students.total && after.exams === before.exams && after.assigns === before.assigns && after.students.used === before.students.used, 'thống kê quản trị không đổi sau khi bot hoạt động');
  const al = await call({ action: 'a_list', token: adm });
  ok(!al.classes.some((x) => /BOT$/.test(x.lop)) && !al.teachers.some((x) => /^bot_/.test(x.tk)), 'trang quản lý tài khoản không hiện tài khoản thử nghiệm');
  const ovA = await call({ action: 't_overview', token: adm });
  ok(!ovA.classes.some((x) => /BOT$/.test(x.lop)) && !ovA.assignments.some((x) => /BOT$/.test(x.lop)), 'trang giáo viên của quản trị không hiện lớp / đề thử nghiệm');
  const rk = await call({ action: 'rank', token: gv1, lop: '10A1' });
  ok(rk.ok && !rk.list.some((x) => /^bot_/.test(x.tk)), 'xếp hạng lớp thật không có bot');
  ok((await call({ action: 'a_student', token: adm, ten: 'X', lop: '10BOT', isNew: 1 })).ok === false, 'không tạo được học sinh thật vào lớp …BOT');
  ok((await call({ action: 'a_student', token: adm, ten: 'X', lop: '10A1', tk: 'bot_x', isNew: 1 })).ok === false, 'không tạo được tài khoản thật tên bot_…');

  // 6. Giới hạn tốc độ (30 yêu cầu/giây cho tài khoản bot)
  const burst = await Promise.all(Array.from({ length: 45 }, () => call({ action: 'progress', token: L.token })));
  const limited = burst.filter((r) => r.rate).length;
  ok(limited > 0 && burst.filter((r) => r.ok).length <= 30, 'gửi dồn 45 yêu cầu: ' + limited + ' yêu cầu bị chặn vì vượt tốc độ');
  ok((await call({ action: 'progress', token: hs })).ok, 'học sinh thật không bị ảnh hưởng bởi giới hạn của bot');
  await new Promise((r) => setTimeout(r, 1100));

  // 7. Báo cáo lần chạy, xoá dữ liệu thử nghiệm
  ok((await call({ action: 'bot_report', token: adm, target: 'sim', cfg: { n: 12 }, summary: { logins: 1 } })).ok, 'lưu báo cáo lần chạy');
  const stt = await call({ action: 'bot_status', token: adm });
  ok(stt.ok && stt.runs.length === 1 && stt.counts.students === 200, 'xem trạng thái: số bot, lịch sử chạy');
  const hsProgBefore = q("SELECT data FROM prog WHERE k='hs00'");
  const cl = await call({ action: 'bot_clear', token: adm });
  ok(cl.ok && Object.values(cl.counts).every((n) => n === 0), 'xoá sạch dữ liệu thử nghiệm');
  ok(q('SELECT COUNT(*) n FROM students').n === realStu, 'tài khoản học sinh thật giữ nguyên (' + realStu + ')');
  ok(JSON.stringify(q("SELECT data FROM prog WHERE k='hs00'")) === JSON.stringify(hsProgBefore), 'tiến độ học sinh thật không bị chạm');
  ok((await call({ action: 'login', user: b.tk, pass: b.pass })).ok === false, 'bot đã xoá không đăng nhập được nữa');

  console.log(`\nKết quả: ${pass} đạt, ${fail} lỗi`);
  process.exitCode = fail ? 1 : 0;
})();
