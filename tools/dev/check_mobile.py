# -*- coding: utf-8 -*-
"""Kiểm tra tràn ngang trên điện thoại (rộng 375 px) và lỗi MathJax. Bật lần lượt Mức 1/2/3, mở mọi phần đang ẩn
(lời giải…), rồi đo độ rộng trang. Cần Internet (MathJax nạp từ CDN) và playwright.

    python tools/dev/check_mobile.py lessons/grade8/**/*.html      (không đối số: mọi bài lớp 6–9)"""
import sys, os, glob, subprocess, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
args = sys.argv[1:] or [os.path.join('lessons', 'grade%d' % g, '**', '*.html') for g in (6, 7, 8, 9)]
paths = sorted({os.path.relpath(q, ROOT) if os.path.isabs(q) else q
                for a in args for q in (glob.glob(os.path.join(ROOT, a), recursive=True) or [a])})
paths = [os.path.relpath(p, ROOT) if os.path.isabs(p) else p for p in paths]
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8783', '--directory', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
bad = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 375, 'height': 800})
        for path in paths:
            pg.goto('http://localhost:8783/' + path.replace('\\', '/'))
            try: pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise', timeout=30000)
            except Exception: sys.exit('Không nạp được MathJax từ CDN — kiểm tra kết nối Internet.')
            pg.evaluate('MathJax.startup.promise'); res = []
            for lv in ('1', '2', '3'):
                btn = pg.query_selector('button[data-level="%s"]' % lv)
                if btn: btn.click()
                pg.evaluate("document.querySelectorAll('[hidden]').forEach(e=>e.hidden=false);document.querySelectorAll('details').forEach(d=>d.open=true)")
                pg.wait_for_timeout(500)
                res.append(pg.evaluate("[document.documentElement.scrollWidth, document.querySelectorAll('mjx-merror').length]"))
            w = max(r[0] for r in res); err = max(r[1] for r in res)
            ok = w <= 375 and err == 0; bad += not ok
            print('OK ' if ok else 'LỖI', path.replace('\\', '/'), '| rộng nhất', w, 'px | lỗi MathJax', err)
            if w > 375:
                print('    phần tử rộng nhất:', pg.evaluate("""()=>{let m=null,mw=0;document.querySelectorAll('mjx-container,table,img,svg,pre').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>mw){mw=r.right;m=e}});
                  return m?(m.tagName+' '+(m.getAttribute('aria-label')||m.textContent||'').slice(0,100)):''}"""))
        b.close()
finally: srv.terminate()
print('Tổng: %d/%d trang có vấn đề' % (bad, len(paths)))
