/* Cài trang web thành ứng dụng trên máy (02/01/2027): đăng ký sw.js, nút "Cài ứng dụng", báo khi mất mạng. */
(function () {
  'use strict';
  const $ = (s) => document.querySelector(s), ua = navigator.userAgent;
  const store = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { /* trình duyệt chặn lưu trữ */ } return null; };
  const installed = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const iOS = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  const inApp = /Zalo|FBAN|FBAV|FB_IAB|Messenger|Instagram|Line\//i.test(ua);
  const android = /Android|HarmonyOS|OpenHarmony/i.test(ua);
  let ask = null;

  if ('serviceWorker' in navigator && window.isSecureContext) window.addEventListener('load', () => { navigator.serviceWorker.register('sw.js').catch(() => {}); });

  const bar = document.createElement('div'); bar.id = 'pwaBar'; bar.hidden = true;
  const off = document.createElement('div'); off.id = 'netBar'; off.setAttribute('role', 'status'); off.hidden = true;
  off.textContent = 'Không có mạng. Em vẫn xem lại được bài đã mở; làm đề, nộp bài và điểm danh cần có mạng.';
  const top = $('.layout'); top.before(off, bar);
  bar.innerHTML = '<img src="img/app/icon-192.png" alt="" width="40" height="40"><p><b>Cài ứng dụng lên máy</b><small>Mở nhanh từ màn hình chính, xem lại bài khi mất mạng.</small></p><button class="btn small" type="button" data-pwa="install">Cài đặt</button><button class="pwa-x" type="button" data-pwa="later" aria-label="Để sau">✕</button>';
  const link = document.createElement('a'); link.href = '#'; link.id = 'pwaLink'; link.dataset.pwa = 'install'; link.textContent = '📲 Cài ứng dụng'; link.hidden = installed();
  $('#side').insertBefore(link, $('#side .side-sep'));

  /* Thanh mời cài chỉ hiện ở Trang chủ, không hiện khi đang học hoặc làm đề; bấm ✕ thì 14 ngày sau mới hiện lại */
  function ui() {
    const r = (location.hash.slice(1) || '/').split('?')[0].split('/')[1] || 'home', t = +store('tvta_pwa_later') || 0;
    bar.hidden = !(r === 'home' && !installed() && (ask || iOS || android) && Date.now() - t > 14 * 864e5);
    link.hidden = installed(); off.hidden = navigator.onLine !== false;
  }
  function steps() {
    if (inApp) return ['Em đang mở trang trong Zalo, Messenger hoặc Facebook nên chưa cài được.', ['Bấm nút <b>⋯</b> hoặc <b>⋮</b> ở góc màn hình.', `Chọn <b>Mở bằng trình duyệt</b> (${iOS ? 'Safari' : 'Chrome'}).`, 'Ở trình duyệt, bấm lại <b>Cài ứng dụng</b>.']];
    if (iOS) return ['Trên iPhone, iPad:', ['Bấm nút <b>Chia sẻ</b> (hình vuông có mũi tên lên) của trình duyệt.', 'Kéo xuống, chọn <b>Thêm vào MH chính</b>.', 'Bấm <b>Thêm</b>, rồi mở ứng dụng từ màn hình chính và đăng nhập một lần.']];
    if (android) return ['Trên điện thoại, máy tính bảng Android:', ['Bấm nút <b>⋮</b> (hoặc <b>≡</b>) của trình duyệt.', 'Chọn <b>Cài đặt ứng dụng</b> hoặc <b>Thêm vào màn hình chính</b>.', 'Bấm <b>Cài đặt</b> hoặc <b>Thêm</b>. Nếu không thấy mục này, em mở trang bằng Chrome.']];
    return ['Trên máy tính (Chrome hoặc Edge):', ['Bấm biểu tượng <b>cài đặt</b> ở cuối thanh địa chỉ.', 'Hoặc mở menu <b>⋮</b> / <b>⋯</b>, chọn <b>Cài đặt trang dưới dạng ứng dụng</b>.']];
  }
  function guide() {
    const s = steps(), d = document.createElement('dialog'); d.className = 'pwa-dlg'; d.setAttribute('aria-labelledby', 'pwaT');
    d.innerHTML = `<h2 id="pwaT">Cài ứng dụng</h2><p>${s[0]}</p><ol>${s[1].map((x) => '<li>' + x + '</li>').join('')}</ol><button class="btn" type="button">Đã hiểu</button>`;
    d.querySelector('button').onclick = () => d.close(); d.onclose = () => d.remove();
    document.body.appendChild(d); if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-pwa]'); if (!b) return; e.preventDefault();
    if (b.dataset.pwa === 'later') { store('tvta_pwa_later', String(Date.now())); ui(); return; }
    if (b === link) { const m = $('#scrim'); if (m && document.querySelector('#menuBtn[aria-expanded="true"]')) m.click(); }
    if (!ask) { guide(); return; }
    const a = ask; ask = null; a.prompt(); a.userChoice.then((c) => { if (c.outcome !== 'accepted') store('tvta_pwa_later', String(Date.now())); ui(); }, ui);
  });
  window.addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); ask = e; ui(); });
  window.addEventListener('appinstalled', () => { ask = null; store('tvta_pwa_later', String(Date.now() + 3650 * 864e5)); ui(); });
  ['hashchange', 'online', 'offline'].forEach((n) => window.addEventListener(n, ui));
  ui();
})();
