# -*- coding: utf-8 -*-
"""Kiểm thử bài Tiểu học:  python tests/test-kid.py [lớp] [mã bài,...]   (SHOT=<thư mục> để lưu ảnh từng màn hình)
(1) Tính lại đáp án MỌI biến thể câu hỏi bằng cách khác với lúc sinh: đọc câu hỏi, đếm vật trong hình, tính phép tính.
(2) Máy chơi hết từng bài ở Mức 1 và Mức 2 trên màn hình 375 px: bấm sai trước, đúng sau; không kẹt, không lỗi, không tràn ngang.
(3) Hình: mọi ảnh tải được; vật đếm trong cùng khay không chồng lên nhau, không bị cắt; nút chạm cao từ 44 px.
(4) Mức 1 không lẫn tiếng Anh; hai mức không trùng câu."""
import sys, os, json, re, subprocess, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = int(sys.argv[1]) if len(sys.argv) > 1 else 1; ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None; SHOT = os.environ.get('SHOT')
fails = []
def ok(c, m):
    if not c: fails.append(m); print('   ✗', m)

# ---------------------------------------------------------------- (1) tính lại đáp án
def objs(p):
    """Đếm vật theo loại trong một hình (bỏ vật bị gạch)."""
    c = {}
    def add(k, n): c[k] = c.get(k, 0) + n
    def go(p):
        if not isinstance(p, dict): return
        t = p['t']
        if t in ('set', 'mat'): add(p['k'], p['n'] - p.get('x', 0))
        elif t == 'two': add(p['k'], p['a']); add(p.get('k2', p['k']), p['b'])
        elif t in ('row', 'col'): [go(x) for x in p['o']]
        elif t == 'who': go(p['p'])
    go(p); return c
def find(p, t):
    if not isinstance(p, dict): return None
    if p['t'] == t: return p
    for x in p.get('o', []) + [p.get('p')]:
        f = find(x, t) if isinstance(x, dict) else None
        if f: return f
def solve_ex(s):
    s = s.replace('−', '-').replace('[', '').replace(']', '')
    for v in range(0, 101):
        l, rr = s.replace('?', str(v)).split('=')
        if eval(l) == eval(rr): return v
def shape_kind(o): return {'tri2': 'triangle'}.get(o.get('s'), o.get('s')) if o['t'] == 'shape' else {'two-oclock': 'circle', 'cookie': 'circle', 'framed-picture': 'square', 'window': 'square', 'warning': 'triangle', 'door': 'rect'}.get(o.get('k')) if o['t'] == 'obj' else ('cube' if o.get('s') == 'cube' else 'cuboid') if o['t'] == 'solid' else None
KIND = [('hình vuông', 'square'), ('hình tròn', 'circle'), ('hình tam giác', 'triangle'), ('hình chữ nhật', 'rect'), ('khối lập phương', 'cube'), ('khối hộp chữ nhật', 'cuboid')]
NAMES = {}
def answer(q):
    v, p, o = q['q'][0], q.get('p'), q.get('o'); e = find(p, 'ex'); kind = next((k for w, k in KIND if w in v), None)
    val = lambda x: eval(str(x).replace('−', '-').split('=')[0])
    if q['k'] == 'order': return None
    if q['k'] == 'multi': return [i for i, x in enumerate(o) if shape_kind(x) == kind]
    if v.startswith('Số nào còn thiếu'):
        t = [None if x == '?' else int(x) for x in e['s'].split()]; i = t.index(None); return t[i - 1] + (1 if t[-1] > t[0] else -1)
    if v.startswith('Số nào ở ô trống') and p['t'] == 'bond': return p['a'] + p['b'] if p['n'] == '?' else p['n'] - (p['a'] if p['b'] == '?' else p['b'])
    if v.startswith('Chọn dấu'): a, b = [int(x) for x in e['s'].split(' ? ')]; return o.index('<' if a < b else '>' if a > b else '=')
    m = re.match(r'Số nào (lớn|bé) nhất', v)
    if m: n = [int(x) for x in o]; return n.index(max(n) if m[1] == 'lớn' else min(n))
    if v.startswith('Bên nào'): c = objs(p); w = (max if 'nhiều' in v else min)(c, key=c.get); return [x['k'] for x in o].index(w)
    if v.startswith('Khay nào có số lượng bằng'): return [x['n'] for x in o].index(p['n'])
    m = re.match(r'Khay nào có (\d+)', v)
    if m: return [x['n'] for x in o].index(int(m[1]))
    if v.startswith('Số nào đúng với hình'): return o.index(str(p['n']))
    m = re.match(r'Phép tính nào có kết quả bằng (\d+)', v)
    if m: r = [val(x) for x in o]; assert r.count(int(m[1])) == 1, o; return r.index(int(m[1]))
    if v.startswith('Phép tính nào đúng với hình'):
        t = '%d + %d' % (p['a'], p['b']) if p['t'] == 'two' else '%d − %d' % (p['n'], p['x']); r = [i for i, x in enumerate(o) if x.split(' = ')[0] == t]; assert len(r) == 1; return r[0]
    if v.startswith('Có %') or 'Khay cam có mấy' in v: a, b = re.findall(r'\d+', v)[:2]; assert p['a'] == int(b) and p['a'] + p['b'] == int(a); return int(a) - int(b)
    m = re.match(r'(\d+) (cộng|trừ) (\d+)', v)
    if m: r = int(m[1]) + (1 if m[2] == 'cộng' else -1) * int(m[3]); assert solve_ex(e['s']) == r; return r
    if 'cho thêm' in v: a, b = [int(x) for x in re.findall(r'\d+', v)[:2]]; assert sum(objs(p).values()) == a + b; return a + b
    if 'Còn lại mấy' in v and re.search(r'\d', v): a, b = [int(x) for x in re.findall(r'\d+', v)[:2]]; assert sum(objs(p).values()) == a; return a - b
    if kind and q['k'] == 'pad':
        if p['t'] == 'puz':
            def pk(d):
                if d[0] == 'c': return 'circle'
                s = d[1]
                if s.count('l') + s.count('L') + s.count('H') + s.count('v') + s.count('h') + s.count('V') <= 2: return 'triangle'
                m = re.match(r'M[\d ]+h(\d+)v(\d+)', s); return 'square' if m and m[1] == m[2] else 'rect'
            return [pk(d) for d in p['d']].count(kind)
        return [shape_kind(x) for x in p['o']].count(kind)
    if kind: r = [i for i, x in enumerate(o) if shape_kind(x) == kind]; assert len(r) == 1, o; return r[0]
    if e and '?' in e['s'] and q['k'] == 'pad':
        r = solve_ex(e['s']); c = objs(p); assert not c or sum(c.values()) == r, (v, c, r); return r
    if v.startswith('Có mấy'): return sum(objs(p).values())
    if 'bàn có gì' in v: return [x['k'] for x in o].index(p['top'] if 'trên' in v else p['under'])
    if 'ở giữa' in v: return [x['k'] for x in o].index(p['o'][1])
    if 'bên trái' in v: return [x['k'] for x in o].index(p['o'][0])
    if 'bên phải' in v: return [x['k'] for x in o].index(p['o'][2])
    if 'Ai đi' in v: return [x['k'] for x in o].index(find(p, 'line')['o'][0 if 'Ai đi trước' in v else 2])
    raise ValueError('chưa biết cách giải: ' + v)

lessons = [x for x in json.load(open(os.path.join(ROOT, 'lessons.json'), encoding='utf-8')) if x['grade'] == G and (not ONLY or x['id'] in ONLY)]
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8791', '--directory', ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
EN = re.compile(r'\b(the|and|with|is|are|of|how|many|which|tap|number|equals|plus|minus)\b', re.I)
LAY = """() => { const bad = []; const R = (e) => e.getBoundingClientRect();
  document.querySelectorAll('.set,.cmp').forEach((s) => { const o = [...s.querySelectorAll('img')].map(R); for (let i = 0; i < o.length; i++) for (let j = i + 1; j < o.length; j++) if (o[i].left < o[j].right - 1 && o[j].left < o[i].right - 1 && o[i].top < o[j].bottom - 1 && o[j].top < o[i].bottom - 1) bad.push('vật chồng nhau'); });
  document.querySelectorAll('#card img,#card svg').forEach((e) => { const r = R(e), c = R(document.querySelector('#card')); if (r.width && (r.left < c.left - 1 || r.right > c.right + 1)) bad.push('hình tràn khung ' + Math.round(r.right - c.right)); if (e.tagName === 'IMG' && e.complete && !e.naturalWidth) bad.push('ảnh hỏng ' + e.src); });
  document.querySelectorAll('#card button').forEach((b) => { const r = R(b); if (r.height && r.height < 43) bad.push('nút thấp ' + b.textContent.slice(0, 20)); });
  document.querySelectorAll('.opt').forEach((b) => { if (b.scrollWidth > b.clientWidth + 1) bad.push('phương án tràn: ' + b.textContent.slice(0, 30)); });
  if (document.documentElement.scrollWidth > innerWidth) bad.push('trang tràn ngang'); return [...new Set(bad)]; }"""
nq = 0
try:
    with sync_playwright() as pw:
        exe = os.environ.get('CHROME'); b = pw.chromium.launch(**({'executable_path': exe, 'args': ['--no-sandbox']} if exe else {}))
        for L in lessons:
            html = open(os.path.join(ROOT, L['path']), encoding='utf-8').read(); D = json.loads(re.search(r'id="kid-data">(.*?)</script>', html, re.S)[1].replace('<\\/', '</')); n0 = len(fails); cnt = 0
            for s in D['steps']:
                for a in s['a']:
                    if a['t'] != 'quiz': continue
                    sig = {}
                    for l, slots in a['s'].items():
                        for sl in slots:
                            for q in sl:
                                cnt += 1
                                try: w = answer(q)
                                except Exception as e: ok(False, '%s: %r %s' % (L['id'], e, json.dumps(q, ensure_ascii=False)[:200])); continue
                                ok(w is None or w == q['a'], '%s: đáp án %s, tính lại %s: %s' % (L['id'], q.get('a'), w, json.dumps(q, ensure_ascii=False)[:260]))
                                ok(EN.search(q['q'][0]) is None, L['id'] + ': lẫn tiếng Anh: ' + q['q'][0])
                                sig.setdefault(l, set()).add(json.dumps([q['q'][0], q.get('p'), q.get('o')], sort_keys=True))
                    ok(not (sig['1'] & sig['2']), L['id'] + ': trùng câu giữa hai mức')
            nq += cnt; scr = 0
            for level in (1, 2):
                cx = b.new_context(viewport={'width': 375, 'height': 780}, reduced_motion='reduce'); pg = cx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
                pg.route('**/fonts.g*/**', lambda r: r.abort()) if not SHOT else None
                pg.goto('http://localhost:8791/' + L['path']); pg.click('#lv [data-level="%d"]' % level); pg.wait_for_timeout(150); seen = set(); stuck = 0; wronged = set()
                for it in range(700):
                    key = pg.evaluate("() => document.querySelector('#card').innerHTML.replace(/style=\"[^\"]*\"/g,'').length + '|' + (document.querySelector('.ask')||{}).textContent + '|' + (document.querySelector('.say')||{}).textContent + document.querySelectorAll('.dots .did').length")
                    if key not in seen:
                        seen.add(key); pg.wait_for_timeout(30 if not SHOT else 330)
                        for x in pg.evaluate(LAY): ok(False, '%s mức %d: %s | %s' % (L['id'], level, x, pg.inner_text('#card')[:80].replace('\n', ' / ')))
                        if level == 1:
                            t = pg.inner_text('#card'); ok(EN.search(t) is None, '%s: Mức 1 lẫn tiếng Anh: %s' % (L['id'], t[:80]))
                        if SHOT: scr += 1; pg.locator('.kk').screenshot(path='%s/%s-%d-%03d.png' % (SHOT, L['id'], level, scr))
                    if pg.query_selector('.end'): break
                    done = pg.evaluate("""(lv) => { const $ = (s) => document.querySelector('#card ' + s), $$ = (s) => [...document.querySelectorAll('#card ' + s)], K = window.KID, a = K.act, q = K.q, T = (re) => $$('.acts button').find((b) => re.test(b.textContent));
                      let b = T(/^(Tiếp tục|Câu tiếp theo|Xong|Em sẽ làm|Em viết xong rồi)$/); if (b) { b.click(); return 1; }
                      if (a.t === 'count') { const o = $$('.ob').find((x) => !x.querySelector('.tag').textContent); o.click(); return 1; }
                      if (a.t === 'add') { const o = $$('#mb .ob').find((x) => x.style.visibility !== 'hidden'); o.click(); return 1; }
                      if (a.t === 'sub') { $$('.ob').find((x) => !x.classList.contains('cut')).click(); return 1; }
                      if (a.t === 'pair') { b = T(/^Nối/); if (b) { b.click(); return 1; } const bs = $$('.acts button'), r = a.r[$$('.dots .did').length]; const w = bs.find((x, i) => i !== r.x && x.style.opacity !== '0.4'); if (!window.__w) { window.__w = 1; w.click(); return 1; } window.__w = 0; bs[r.x].click(); return 1; }
                      if (a.t === 'split') { b = T(/^Ghi/); const L = $$('.mat')[0].querySelectorAll('.ob'); if (!window.__s) { window.__s = 1; L[0].click(); return 1; } window.__s = 0; b.click(); return 1; }
                      if (a.t === 'take') { const n = a.r[$$('.dots .did').length].n, s = $$('.ob[aria-pressed=true]').length; if (s < n) $$('.ob[aria-pressed=false]')[0].click(); else T(/chọn xong/).click(); return 1; }
                      if (a.t === 'make') { const o = $$('.opt'), v = o.map((x) => x.querySelectorAll('img').length), n = +$('.ask').textContent.match(/đủ (\\d+)/)[1]; if (!window.__m) { window.__m = 1; const s = v.findIndex((x, i) => v.some((y, j) => j !== i && x + y !== n)); const j = v.findIndex((y, k) => k !== s && v[s] + y !== n); o[s].click(); $$('.opt')[j].click(); return 1; }
                        for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (v[i] + v[j] === n) { $$('.opt[aria-pressed=true]').forEach(() => $('.opt[aria-pressed=true]') && $('.opt[aria-pressed=true]').click()); $$('.opt')[i].click(); $$('.opt')[j].click(); if (T(/^Tiếp tục$/)) { window.__m = 0; return 1; } } return 0; }
                      if (a.t === 'match') { const l = $$('[data-l]').find((x) => !x.classList.contains('good')); l.click(); const w = $$('[data-r]').find((x) => !x.classList.contains('good') && x.dataset.r !== l.dataset.l); if (w) w.click(); $(`[data-r="${l.dataset.l}"]`).click(); return 1; }
                      if (a.t === 'flash') { b = $('.flip'); if (!b.classList.contains('back')) { b.click(); return 1; } window.__f = window.__f || 0; T(window.__f++ === 0 ? /Chưa nhớ/ : /nhớ rồi/).click(); return 1; }
                      if (a.t === 'words') { const o = $$('.opt'); if (!o.length) return 0; const x = o.find((y) => !y.classList.contains('bad') && !y.classList.contains('good')); x.click(); return 1; }
                      if (a.t === 'quiz') { const bad = window.__q !== q && Math.random() < .5; const first = window.__q !== q; window.__q = q;
                        if (q.k === 'pick') { $$('.opt')[bad ? (q.a + 1) % q.o.length : q.a].click(); return 1; }
                        if (q.k === 'pad') { $(`.pad [data-n="${bad ? (q.a + 1) % 11 : q.a}"]`).click(); return 1; }
                        if (q.k === 'multi') { if (first) { q.a.slice(bad ? 1 : 0).forEach((i) => $$('.opt')[i].click()); if (bad) window.__l = q.a[0]; } else $$('.opt')[window.__l].click(); T(/chọn xong/).click(); return 1; }
                        if (q.k === 'order') { const s = [...q.o].sort((x, y) => q.dn ? y - x : x - y); if (bad) $(`[data-n="${s[1]}"]`).click(); s.forEach((n) => $(`[data-n="${n}"]`).click()); return 1; } }
                      return 0; }""", level)
                    if not done: ok(False, '%s mức %d: kẹt ở %s' % (L['id'], level, pg.inner_text('#card')[:100])); break
                else: ok(False, L['id'] + ': chơi quá lâu, chưa xong bài')
                ok(pg.evaluate("() => document.querySelectorAll('#steps .did').length") == len(D['steps']), '%s mức %d: chưa đủ các bước' % (L['id'], level))
                ok(not errs, '%s: lỗi JavaScript %s' % (L['id'], errs)); cx.close()
            print('%-16s Bài %-3s %3d biến thể câu hỏi | chơi hết 2 mức | %s' % (L['id'], D['no'], cnt, 'OK' if len(fails) == n0 else 'LỖI'))
        b.close()
finally: srv.terminate()
print('\n%d bài, %d biến thể câu hỏi. %s' % (len(lessons), nq, 'TẤT CẢ ĐẠT' if not fails else 'CÓ %d LỖI' % len(fails))); sys.exit(1 if fails else 0)
