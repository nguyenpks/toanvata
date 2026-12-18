/* Kiểm thử điểm danh hằng ngày (chạy: node tests/checkin-test.js). */
'use strict';
const { makeEnv } = require('./worker-sim.js');
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else fail++; console.log((c ? 'ĐẠT  ' : 'LỖI  ') + m); };
(async () => {
  const { call, db } = await makeEnv({ banks: false });
  const q = (sql, ...p) => db.db.prepare(sql).get(...p);
  const hs = (await call({ action: 'login', user: 'hs00', pass: '111111' })).token;
  const hs2 = (await call({ action: 'login', user: 'hs01', pass: '111111' })).token;
  const gv = (await call({ action: 'login', user: 'gv1', pass: '222222' })).token;
  const today = Math.floor((Date.now() + 7 * 3600e3) / 864e5), d = new Date(today * 864e5);
  const first = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), 1) / 864e5;

  let s = await call({ action: 'ci_status', token: hs });
  ok(s.ok && s.count === 0 && !s.done && s.goal === 14, 'trạng thái ban đầu: 0 ngày, chưa điểm danh, mốc 14');
  ok(s.today === d.getUTCDate() && s.len >= 28, 'ngày hôm nay và số ngày trong tháng đúng (giờ Việt Nam)');
  ok((await call({ action: 'ci_check', token: gv })).ok === false, 'giáo viên không điểm danh');
  ok((await call({ action: 'ci_check' })).ok === false, 'không đăng nhập thì bị từ chối');
  s = await call({ action: 'ci_check', token: hs });
  ok(s.ok && s.done && s.count === 1 && s.isNew && s.gained === null && s.streak === 1, 'điểm danh lần đầu: 1 ngày, chuỗi 1');
  s = await call({ action: 'ci_check', token: hs });
  ok(s.ok && s.count === 1 && !s.isNew, 'bấm lần hai trong ngày không cộng thêm');

  // Giả lập 13 ngày đã điểm danh trước đó cho hs01 (cùng tháng nếu đủ chỗ, nếu không thì vẫn tính đủ 13 ngày khác trong tháng)
  const others = []; for (let x = first; x < first + 31 && others.length < 13; x++) if (x !== today && new Date(x * 864e5).getUTCMonth() === d.getUTCMonth()) others.push(x);
  others.forEach((x) => db.db.prepare('INSERT INTO checkin(k,day,at) VALUES(?,?,?)').run('hs01', x, 0));
  s = await call({ action: 'ci_check', token: hs2 });
  ok(s.count === 14 && s.gained >= 10 && s.gained <= 20 && s.bonus && s.bonus.pts === s.gained, 'đủ 14 ngày: thưởng ngẫu nhiên ' + s.gained + ' điểm (10–20)');
  const g = s.gained;
  s = await call({ action: 'ci_status', token: hs2 });
  ok(s.bonus && s.bonus.pts === g && s.bonus.day === d.getUTCDate(), 'trạng thái ghi nhớ điểm thưởng của tháng');
  ok(q('SELECT COUNT(*) n FROM checkin_bonus WHERE k=?', 'hs01').n === 1, 'mỗi tháng chỉ thưởng một lần');

  const r = await call({ action: 'rank', token: gv, lop: '10A1' });
  const me = r.list.find((x) => x.tk === 'hs01');
  ok(me && me.bonusPts === g && me.total === g, 'điểm thưởng cộng vào xếp hạng tuần (' + (me && me.total) + ' điểm)');
  const r2 = await call({ action: 'rank', token: hs2 });
  ok(r2.thisWeek.me && r2.thisWeek.me.bonusPts === g, 'học sinh thấy điểm thưởng trong thứ hạng của mình');
  const rl = await call({ action: 'rank', token: gv, lop: '10A1', w: 1 });
  ok(!rl.list.some((x) => x.tk === 'hs01'), 'tuần trước không có điểm thưởng này');

  // Tỉ lệ phân bố 10–20: chạy 300 lần trên tài khoản giả
  const seen = {};
  for (let i = 0; i < 300; i++) {
    db.db.exec("DELETE FROM checkin_bonus WHERE k='hs02'; DELETE FROM checkin WHERE k='hs02' AND day=" + today);
    if (i === 0) others.forEach((x) => db.db.prepare('INSERT INTO checkin(k,day,at) VALUES(?,?,?)').run('hs02', x, 0));
    const t = i === 0 ? (await call({ action: 'login', user: 'hs02', pass: '111111' })).token : seen.t;
    seen.t = t; const x = await call({ action: 'ci_check', token: t }); seen[x.gained] = (seen[x.gained] || 0) + 1;
  }
  const ks = Object.keys(seen).filter((k) => k !== 't').map(Number);
  ok(Math.min(...ks) === 10 && Math.max(...ks) === 20 && ks.length === 11, 'điểm thưởng ra đủ các giá trị 10…20');
  console.log('\n' + pass + '/' + (pass + fail) + ' ĐẠT'); process.exit(fail ? 1 : 0);
})();
