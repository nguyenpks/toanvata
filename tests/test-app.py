# -*- coding: utf-8 -*-
"""Kiểm thử phần ứng dụng cài trên máy (manifest, sw.js, js/pwa.js): mở có mạng → tắt máy chủ → mở lại.
    python tests/test-app.py [thư mục lưu ảnh chụp]"""
import functools, http.server, json, os, re, shutil, socketserver, sys, tempfile, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1] if len(sys.argv) > 1 else None
bad = 0
def ck(name, ok, info=''):
    global bad; bad += not ok; print(('ĐẠT ' if ok else 'HỎNG'), name, '' if ok else info)
tmp = tempfile.mkdtemp(); os.symlink(ROOT, os.path.join(tmp, 'toanvata')); down = {'v': False, 'slow': 0}; EXTRA = {}
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=tmp, **k)
    def log_message(s, *a): pass
    def do_GET(s):
        if down['v']: s.connection.close(); return
        p = s.path.split('?')[0]
        if p in EXTRA:
            b = EXTRA[p].encode(); s.send_response(200); s.send_header('Content-Type', 'text/html; charset=utf-8'); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b); return
        super().do_GET()
H.extensions_map = {**H.extensions_map, '.webmanifest': 'application/manifest+json'}
class S(socketserver.ThreadingTCPServer): allow_reuse_address = True; daemon_threads = True; handle_error = lambda *a: None
srv = S(('127.0.0.1', 8791), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
U = 'http://127.0.0.1:8791/toanvata/'
posts = []
def ext(route):
    u = route.request.url
    if route.request.method == 'POST': posts.append(u)
    m = re.search(r'/es5/([^?]+)', u); f = os.path.join(ROOT, 'tests/node_modules/mathjax/es5', m[1]) if m else ''
    if f and os.path.exists(f) and not down['v']: route.fulfill(path=f, headers={'Access-Control-Allow-Origin': '*', 'Content-Type': 'font/woff' if f.endswith('woff') else 'text/javascript'})
    else: route.abort()
def shot(g, n):
    if OUT: g.screenshot(path=os.path.join(OUT, n + '.png'))
with sync_playwright() as p:
    b = p.chromium.launch()
    def ctx(**k):
        c = b.new_context(viewport={'width': 390, 'height': 800}, **k); c.route(lambda u: '127.0.0.1' not in u, ext); return c
    AND = 'Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36'
    c = ctx(user_agent=AND); g = c.new_page(); errs = []; g.on('pageerror', lambda e: errs.append(str(e)))
    m = json.load(open(os.path.join(ROOT, 'manifest.webmanifest'), encoding='utf-8'))
    ck('manifest đủ tên, biểu tượng', m['name'] and all(os.path.exists(os.path.join(ROOT, i['src'])) for i in m['icons']))
    g.goto(U); g.wait_for_selector('.gate-box'); ck('màn hình đăng nhập: cuối trang có Android và iOS', g.locator('.gate-app button').count() == 2); shot(g, 'a-gate')
    ck('không tràn ngang ở màn hình đăng nhập', g.evaluate('document.documentElement.scrollWidth') <= 390)
    g.evaluate("navigator.serviceWorker.ready"); g.wait_for_timeout(1500)
    d = c.new_cdp_session(g); er = d.send('Page.getInstallabilityErrors')['installabilityErrors']; er = [x['errorId'] for x in er if x['errorId'] != 'in-incognito']
    ck('trình duyệt cho phép cài', not er, er)
    g.click('.gate [data-action="guest"]'); g.wait_for_timeout(900); ck('Trang chủ: mục cài ở cuối, tách Android và iOS', g.evaluate("(()=>{const h=document.querySelector('.home');return h.lastElementChild.className==='app-box'&&h.querySelectorAll('.app-grid .card').length===2})()"))
    ck('không có thanh mời nổi', not g.query_selector('#pwaBar'))
    g.evaluate("document.querySelector('.app-box').scrollIntoView()"); g.wait_for_timeout(900); shot(g, 'b-home')
    ck('không tràn ngang 390px', g.evaluate('document.documentElement.scrollWidth') <= 390)
    g.reload(); g.wait_for_timeout(1200)
    ids = [x for x in json.load(open(os.path.join(ROOT, 'lessons.json'), encoding='utf-8')) if x['id'] in ('g12-prob-01', 'g12-optim-01')]; L1, L2 = ids[0], ids[1]
    g.goto(U + '#/lesson/' + L1['id']); f = g.frame_locator('#lessonFrame'); f.locator('mjx-container').first.wait_for(state='attached', timeout=40000); g.wait_for_timeout(4000)
    ck('trong bài học không nhắc cài', not g.query_selector('.app-box'))
    n = len(posts); down['v'] = True; c.set_offline(True); g.wait_for_timeout(300); ck('mất mạng: có thông báo', g.is_visible('#netBar')); shot(g, 'c-off')
    c.set_offline(False); c.set_offline(True)
    g2 = c.new_page(); g2.on('pageerror', lambda e: errs.append(str(e))); g2.goto(U); g2.click('.gate [data-action="guest"]'); g2.wait_for_timeout(900); ck('mất mạng: mở lại ứng dụng vẫn vào được', 'Toán' in g2.inner_text('#view') and not g2.query_selector('.err'), g2.inner_text('#view')[:200])
    g2.goto(U + '#/lesson/' + L1['id']); f = g2.frame_locator('#lessonFrame')
    try: f.locator('mjx-container').first.wait_for(state='attached', timeout=20000); ok = True
    except Exception: ok = False
    ck('mất mạng: bài đã mở xem lại được, có công thức', ok); shot(g2, 'd-lesson')
    g2.goto(U + '#/lesson/' + L2['id']); g2.wait_for_timeout(1500); ck('mất mạng: bài chưa mở báo rõ', 'chưa lưu trên máy' in g2.frame_locator('#lessonFrame').locator('body').inner_text()); shot(g2, 'e-none')
    down['v'] = False; c.set_offline(False); g2.wait_for_timeout(300); ck('có mạng lại: tắt thông báo', not g2.is_visible('#netBar'))
    EXTRA['/toanvata/' + L1['path']] = '<!DOCTYPE html><meta charset=utf-8><h1>BẢN MỚI</h1>'
    g2.goto('about:blank'); g2.goto(U + '#/lesson/' + L1['id']); g2.wait_for_timeout(1500); ck('có mạng: luôn nhận bản mới của bài, không dùng bản cũ', 'BẢN MỚI' in g2.frame_locator('#lessonFrame').locator('body').inner_text()); EXTRA.clear()
    ck('bộ lưu không chứa địa chỉ máy chủ tài khoản', not [k for k in g2.evaluate("caches.keys().then(async ks=>{let o=[];for(const k of ks){o=o.concat((await (await caches.open(k)).keys()).map(r=>r.url))}return o})") if 'workers.dev' in k])
    ck('không lỗi JavaScript', not errs, errs[:3])
    for nm, ua, btn, want in (('android', AND, 'android', 'Cài đặt ứng dụng'), ('iphone', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1', 'ios', 'Thêm vào MH chính'), ('zalo', AND + ' Zalo android/12', 'android', 'Mở bằng trình duyệt')):
        c2 = ctx(user_agent=ua); q = c2.new_page(); q.goto(U); q.click('.gate-app [data-pwa="%s"]' % btn); q.wait_for_timeout(500)
        ck('hướng dẫn cài đúng cho ' + nm, want in (q.inner_text('.pwa-dlg') if q.query_selector('.pwa-dlg') else '')); shot(q, 'f-' + nm); q.click('.pwa-dlg button'); c2.close()
    c3 = ctx(user_agent=AND); q = c3.new_page(); q.add_init_script("const m=window.matchMedia.bind(window);window.matchMedia=(s)=>/standalone/.test(s)?{matches:true,addEventListener(){}}:m(s)"); q.goto(U); q.wait_for_selector('.gate-box'); ck('đã cài rồi thì không hiện mục cài', not q.query_selector('.gate-app')); c3.close()
shutil.rmtree(tmp, ignore_errors=True)
print('TẤT CẢ ĐẠT' if not bad else '%d mục hỏng' % bad); sys.exit(bool(bad))
