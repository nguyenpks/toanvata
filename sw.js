/* Service worker của ứng dụng "Toán và Tiếng Anh" (02/01/2027).
   Nguyên tắc: LUÔN LẤY BẢN MỚI TỪ MẠNG TRƯỚC; bản lưu trên máy chỉ dùng khi mất mạng hoặc mạng quá chậm.
   - Không đụng tới đăng nhập, nộp bài, đề kiểm tra, điểm danh (các yêu cầu POST tới máy chủ).
   - Chỉ hình công thức img/tex (tên tệp là mã băm, không bao giờ đổi nội dung) và MathJax 3.2.2 lấy từ bản lưu trước.
   Muốn gỡ hẳn: thay toàn bộ tệp này bằng
     self.addEventListener('install',()=>self.skipWaiting());
     self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.map(x=>caches.delete(x)))).then(()=>self.registration.unregister()))); */
const V = 'tvta-1', SHELL = V + '-khung', PAGES = V + '-bai', FIXED = V + '-codinh';
const MAX = { [PAGES]: 400, [FIXED]: 1500 }, SLOW = 8000;
const CORE = ['index.html', 'offline.html', 'manifest.webmanifest', 'css/style.css', 'js/mathjax-config.js', 'js/progress.js', 'js/art.js', 'js/bots.js', 'js/checkin.js', 'js/app.js', 'js/pwa.js',
  'lessons.json', 'data/vocab.json', 'data/vocab-index.json', 'config/model.json', 'data/exam/index.json', 'img/favicon.svg'];
const MATHJAX = 'https://cdn.jsdelivr.net/npm/mathjax@3.2.2/';
const ROOT = new URL('./', self.location.href).href;
/* Khoá lưu: bỏ ?v=… để bản mới thay đúng chỗ bản cũ */
const keyOf = (url) => { const u = new URL(url); u.search = ''; u.hash = ''; return u.href === ROOT ? ROOT + 'index.html' : u.href; };

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(SHELL).then((c) => Promise.all(CORE.map((f) =>
    fetch(ROOT + f, { cache: 'no-cache' }).then((r) => (r.ok ? c.put(ROOT + f, r) : null)).catch(() => null)))).then(() => self.skipWaiting()));
  fixed(MATHJAX + 'es5/tex-chtml.js').catch(() => {});
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith('tvta-') && !k.startsWith(V + '-')).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});

async function trim(name) {
  const c = await caches.open(name), ks = await c.keys();
  for (let i = 0; i < ks.length - MAX[name]; i++) await c.delete(ks[i]);
}
async function keep(key, res) {
  const core = CORE.indexOf(key.slice(ROOT.length)) >= 0, name = core ? SHELL : PAGES, c = await caches.open(name);
  if (!core) await c.delete(key);             // ghi lại ở cuối danh sách: bài mở gần đây bị xoá sau cùng
  await c.put(key, res); if (!core && Math.random() < 0.1) await trim(name);
}
async function fixed(url) {
  const c = await caches.open(FIXED), hit = await c.match(url); if (hit) return hit;
  const r = await fetch(url, url.startsWith(ROOT) ? {} : { mode: 'cors', credentials: 'omit' });
  if (r.ok) { c.put(url, r.clone()).then(() => (Math.random() < 0.05 ? trim(FIXED) : null)).catch(() => {}); }
  return r;
}
async function networkFirst(e, req) {
  const key = keyOf(req.url), cached = () => caches.match(key);
  const net = fetch(req).then((r) => { if (r.ok && r.status === 200 && !r.redirected) { const k = keep(key, r.clone()).catch(() => {}); try { e.waitUntil(k); } catch (x) { /* đã trả lời xong */ } } return r; });
  const slow = new Promise((ok) => setTimeout(() => cached().then((c) => c && ok(c)), SLOW));
  try { return await Promise.race([net, slow]); } catch (x) {
    const c = await cached(); if (c) return c;
    if (req.mode === 'navigate') { const o = await caches.match(ROOT + (req.destination === 'iframe' ? 'offline.html' : 'index.html')); if (o) return o; }
    throw x;
  }
}
self.addEventListener('fetch', (e) => {
  const q = e.request; if (q.method !== 'GET' || q.headers.has('range')) return;
  if (q.url.startsWith(MATHJAX)) { e.respondWith(fixed(q.url)); return; }
  if (!q.url.startsWith(ROOT)) return;
  if (q.url.startsWith(ROOT + 'img/tex/')) { e.respondWith(fixed(keyOf(q.url))); return; }
  e.respondWith(networkFirst(e, q));
});
