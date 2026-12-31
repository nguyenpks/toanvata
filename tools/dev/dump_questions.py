# -*- coding: utf-8 -*-
"""In gọn mọi câu luyện tập của trang bài: đề (EN) => đáp án đúng  x[các phương án sai]. Dùng để rà đáp án bằng mắt.

    python tools/dev/dump_questions.py lessons/grade8/quadrilaterals/*.html"""
import sys, re, html, glob

def items(path):
    h = open(path, encoding='utf-8').read(); out = []
    for m in re.finditer(r'<div class="mbl-item" data-type="(\w+)"(?: data-kind="\w+")? data-answer="([^"]*)">(.*?)(?=<div class="mbl-item"|<p class="mbl-group"|<div class="mbl-actions")', h, re.S):
        typ, ans, body = m.groups()
        m_ = re.search(r'<p class="en"[^>]*>(.*?)</p>', body, re.S) or re.search(r'class="en"[^>]*>(.*?)</(?:p|div|span)>', body, re.S)
        en = html.unescape(m_.group(1)) if m_ else '?'
        opts = []
        for v, o in re.findall(r'<label><input type="radio" name="[^"]*" value="(\w)"><span>(.*?)</span></label>', body, re.S):
            mm = re.search(r'<span class="en">(.*?)</span>', o, re.S)
            opts.append((v, html.unescape(mm.group(1) if mm else re.sub(r'<[^>]+>', '', o))))
        out.append((typ, ans, re.sub(r'<[^>]+>', '', en), opts))
    return out

def c(s): return re.sub(r'\\\(|\\\)|\\widehat|\^\\circ|\\ |\\,', '', s).replace('\\dfrac', 'frac').strip()
paths = [q for a in sys.argv[1:] for q in (glob.glob(a) or [a])]
for p in paths:
    print('##', p.replace('\\', '/').split('/')[-1])
    for typ, ans, en, opts in items(p):
        if opts:
            good = [o for v, o in opts if v == ans][0]; bad = [c(o) for v, o in opts if v != ans]
            print(c(en)[:300], ' => ', c(good), '  x[', ' ; '.join(bad)[:120], ']')
        else: print(c(en)[:300], ' => ', ans)
