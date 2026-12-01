# -*- coding: utf-8 -*-
"""Kiểm tra lẫn ngôn ngữ: Mức 1 không được còn chữ tiếng Anh, Mức 3 không được còn chữ tiếng Việt (ngoài công thức).

    python tools/dev/check_purity.py lessons/grade8/quadrilaterals/quadrilaterals.html [...]
Cần: pip install playwright && python -m playwright install chromium"""
import sys, os, subprocess, time, re
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VI = re.compile(r'[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệịỉĩọỏốồổỗộớờởỡợụủứừửữựỳỷỹýàáèéìíòóùú]', re.I)
EN = re.compile(r'\b(the|and|with|Find|Compute|is|of|angle|root|side|Solve|which)\b')
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8782', '--directory', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.route('**/mathjax*/**', lambda r: r.fulfill(body='', content_type='application/javascript'))
        for path in sys.argv[1:]:
            pg.goto('http://localhost:8782/' + path.replace('\\', '/')); pg.wait_for_timeout(600)
            for lv, bad in (('1', EN), ('3', VI)):
                pg.click('button[data-level="%s"]' % lv); pg.wait_for_timeout(300)
                txt = pg.evaluate("""()=>{const out=[];const w=document.createTreeWalker(document.querySelector('main')||document.body,NodeFilter.SHOW_TEXT);
                  let n;while(n=w.nextNode()){const e=n.parentElement;if(!e||e.closest('script,style,mjx-container,.mbl-levels,nav,header,.mbl-tts'))continue;
                  if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')continue;const t=n.textContent.trim();if(t)out.push(t)}return out}""")
                txt = [re.sub(r'\\\(.*?\\\)', '', t) for t in txt]
                hits = [t for t in txt if bad.search(t.replace('Viète', ''))]
                print(path.split('/')[-1], 'Mức', lv, 'lẫn ngôn ngữ:', len(hits)); [print('   ', h[:120]) for h in hits[:8]]
        b.close()
finally: srv.terminate()
