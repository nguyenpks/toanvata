/* Cài trang web thành ứng dụng trên máy (02/01/2027): đăng ký sw.js, hướng dẫn cài cho Android, iOS, báo khi mất mạng. */
(function () {
  'use strict';
  const $ = (s) => document.querySelector(s), ua = navigator.userAgent;
  const installed = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const inApp = /Zalo|FBAN|FBAV|FB_IAB|Messenger|Instagram|Line\//i.test(ua);
  let ask = null;

  if ('serviceWorker' in navigator && window.isSecureContext) window.addEventListener('load', () => { navigator.serviceWorker.register('sw.js').catch(() => {}); });

  const off = document.createElement('div'); off.id = 'netBar'; off.setAttribute('role', 'status'); off.hidden = true;
  off.textContent = 'Không có mạng. Em vẫn xem lại được bài đã mở; làm đề, nộp bài và điểm danh cần có mạng.';
  $('.layout').before(off);

  /* 02/01/2027 (theo góp ý của thầy): không mời cài bằng thanh nổi; chỉ để cuối màn hình đăng nhập và cuối Trang chủ, tách Android và iPhone */
  const STEPS = {
    android: ['Android', 'Điện thoại, máy tính bảng', ['Mở trang bằng <b>Chrome</b>.', 'Bấm nút <b>⋮</b> ở góc trên bên phải.', 'Chọn <b>Cài đặt ứng dụng</b> hoặc <b>Thêm vào màn hình chính</b>.']],
    ios: ['iOS', 'iPhone, iPad', ['Mở trang bằng <b>Safari</b>.', 'Bấm nút <b>Chia sẻ</b> (hình vuông có mũi tên lên).', 'Chọn <b>Thêm vào MH chính</b>, rồi bấm <b>Thêm</b>.']]
  };
  const NOTE = 'Không bắt buộc: em vẫn học bình thường trên trang web.';
  const zalo = () => (inApp ? '<p class="app-zalo">Em đang mở trang trong Zalo, Messenger hoặc Facebook. Bấm <b>⋯</b> hoặc <b>⋮</b>, chọn <b>Mở bằng trình duyệt</b> rồi mới cài được.</p>' : '');
  const list = (k) => '<ol>' + STEPS[k][2].map((x) => '<li>' + x + '</li>').join('') + '</ol>';
  window.AppInstall = {
    gate: () => (installed() ? '' : `<div class="gate-app"><p>Cài ứng dụng (không bắt buộc)</p><div><button type="button" data-pwa="android">Android</button><button type="button" data-pwa="ios">iOS <small>(iPhone, iPad)</small></button></div></div>`),
    home: () => (installed() ? '' : `<section class="app-box" aria-labelledby="appT"><h2 id="appT">Cài ứng dụng lên máy</h2><p class="muted">${NOTE}</p>${zalo()}<div class="grid app-grid">${Object.keys(STEPS).map((k) =>
      `<div class="card"><h3>${STEPS[k][0]}</h3><small>${STEPS[k][1]}</small>${list(k)}${k === 'android' ? `<button class="btn small" type="button" data-pwa="now"${ask ? '' : ' hidden'}>Cài ngay</button>` : ''}</div>`).join('')}</div></section>`)
  };
  function ui() {
    off.hidden = navigator.onLine !== false;
    document.querySelectorAll('[data-pwa="now"]').forEach((b) => { b.hidden = !ask; });
    if (installed()) document.querySelectorAll('.gate-app,.app-box').forEach((x) => x.remove());
  }
  function guide(k) {
    const d = document.createElement('dialog'); d.className = 'pwa-dlg'; d.setAttribute('aria-labelledby', 'pwaT');
    d.innerHTML = `<h2 id="pwaT">Cài trên ${STEPS[k][0]}</h2>${zalo()}${list(k)}<p class="muted">${NOTE}</p><button class="btn" type="button">Đóng</button>`;
    d.querySelector('button').onclick = () => d.close(); d.onclose = () => d.remove();
    document.body.appendChild(d); if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-pwa]'); if (!b) return; e.preventDefault();
    const k = b.dataset.pwa; if (k === 'ios' || !ask) { guide(k === 'ios' ? 'ios' : 'android'); return; }
    const a = ask; ask = null; a.prompt(); a.userChoice.then(ui, ui);
  });
  window.addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); ask = e; ui(); });
  window.addEventListener('appinstalled', () => { ask = null; document.querySelectorAll('.gate-app,.app-box').forEach((x) => x.remove()); });
  ['hashchange', 'online', 'offline'].forEach((n) => window.addEventListener(n, ui));
  ui();
})();
