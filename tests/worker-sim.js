/* Chạy server/cloudflare/worker.js trong Node với D1 giả lập bằng node:sqlite (chỉ để kiểm thử, dữ liệu giả).
   const { makeEnv } = require('./worker-sim.js'); const { call, db } = await makeEnv();  await call({ action: 'login', … })
   node tests/worker-sim.js [cổng]  → máy chủ HTTP nhận POST JSON giống Worker thật.
   Dữ liệu mẫu giống tests/apps-script-sim.js: 2 lớp 10A1, 11B1; giáo viên gv1 (10A1), gv2 (11B1), admin (Tất cả). */
'use strict';
const fs = require('fs'), path = require('path'), http = require('http');
process.removeAllListeners('warning');
const { DatabaseSync } = require('node:sqlite');
const ROOT = path.join(__dirname, '..');

class Stmt {
  constructor(db, sql) { this.db = db; this.sql = sql; this.p = []; }
  bind(...p) { const s = new Stmt(this.db, this.sql); s.p = p.map((x) => (x === undefined ? null : typeof x === 'boolean' ? +x : x)); return s; }
  _st() { return this.db.prepare(this.sql); }
  async all() { return { results: this._st().all(...this.p), success: true }; }
  async first() { const r = this._st().get(...this.p); return r === undefined ? null : r; }
  async run() { const r = this._st().run(...this.p); return { success: true, meta: { changes: Number(r.changes) } }; }
}
class D1 {
  constructor(file) { this.db = new DatabaseSync(file || ':memory:'); }
  prepare(sql) { return new Stmt(this.db, sql); }
  async batch(stmts) { this.db.exec('BEGIN'); try { const out = []; for (const s of stmts) out.push(await s.run()); this.db.exec('COMMIT'); return out; } catch (e) { this.db.exec('ROLLBACK'); throw e; } }
  async exec(sql) { this.db.exec(sql); }
}
function loadBanks(db, only) {
  const dir = path.join(ROOT, 'exam-bank'); if (!fs.existsSync(dir)) return 0;
  const insB = db.db.prepare('INSERT OR REPLACE INTO banks(lid,title,nslots,nitems,updated) VALUES(?,?,?,?,?)');
  const insI = db.db.prepare('INSERT OR REPLACE INTO bank_items(vid,lid,slot,body) VALUES(?,?,?,?)');
  let n = 0;
  fs.readdirSync(dir).filter((f) => /\.json$/.test(f) && (!only || only.includes(f.replace(/\.json$/, '')))).forEach((f) => {
    const b = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')), lid = b.id || f.replace(/\.json$/, '');
    let ni = 0; db.db.exec('BEGIN');
    b.slots.forEach((s, si) => s.variants.forEach((v) => { insI.run(v.id, lid, si, JSON.stringify(v)); ni++; }));
    insB.run(lid, b.title || lid, b.slots.length, ni, Date.now()); db.db.exec('COMMIT'); n++;
  });
  return n;
}
async function makeEnv(opts) {
  opts = opts || {};
  const db = new D1(opts.file);
  db.db.exec(fs.readFileSync(path.join(ROOT, 'server', 'cloudflare', 'schema.sql'), 'utf8'));
  const st = db.db.prepare('INSERT INTO students(k,tk,stt,lop,lopk,ten,ma,mk,active) VALUES(?,?,?,?,?,?,?,?,?)');
  const ho = ['Lê', 'Trần', 'Phạm', 'Võ'], ten = ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Khoa'];
  ['10A1', '11B1'].forEach((lop, k) => ten.forEach((t, i) => st.run(`hs${k}${i}`, `hs${k}${i}`, String(i + 1), lop, lop, `${ho[i % 4]} Văn ${t}`, `SIM-${k}${i}`, '111111', 1)));
  st.run('hsx', 'hsx', '7', '10A1', '10A1', 'Học Sinh Khoá', 'SIM-x', '111111', 0);
  const tv = db.db.prepare('INSERT INTO teachers(k,tk,stt,ten,mk,lops,allc,active) VALUES(?,?,?,?,?,?,?,?)');
  tv.run('gv1', 'gv1', '1', 'Cô Giáo Một', '222222', '10A1', 0, 1); tv.run('gv2', 'gv2', '2', 'Thầy Giáo Hai', '333333', '11B1', 0, 1); tv.run('admin', 'admin', '3', 'Quản Trị', '444444', '', 1, 1);
  if (opts.banks !== false) loadBanks(db, opts.banks);
  const mod = await import(path.join(ROOT, 'server', 'cloudflare', 'worker.js'));
  const env = { DB: db, SECRET: 'sim-secret' };
  const call = async (req) => { const r = await mod.default.fetch(new Request('https://sim/', { method: 'POST', body: JSON.stringify(req) }), env); return r.json(); };
  return { call, db, env, worker: mod.default };
}
module.exports = { makeEnv, D1, loadBanks };

if (require.main === module) {
  makeEnv().then(({ worker, env }) => {
    const port = +process.argv[2] || 8799;
    http.createServer((req, res) => {
      let b = ''; req.on('data', (x) => (b += x)); req.on('end', async () => {
        const r = await worker.fetch(new Request('https://sim/', { method: req.method, body: req.method === 'POST' ? b : undefined }), env);
        res.writeHead(r.status, Object.fromEntries(r.headers)); res.end(await r.text());
      });
    }).listen(port, () => console.log('worker sim on', port));
  });
}
