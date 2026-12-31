# -*- coding: utf-8 -*-
"""Hình vẽ dùng chung cho lớp 7: trục số có điểm biểu diễn số hữu tỉ / số thực (TikZ → SVG)."""
from fractions import Fraction as F
from mb_pgf import texsvg, img, col
from mb_lib import TI


def numline_svg(lo, hi, sub=1, pts=(), u=1.4, labels_int=True):
    """Trục số từ lo đến hi (số nguyên); mỗi đơn vị chia sub phần; pts = [(giá trị, nhãn TeX trên trục)]."""
    o = ['\\begin{tikzpicture}[x=%scm, y=1cm]' % u,
         '\\draw[ink, line width=0.8pt, -{Stealth[length=2.6mm]}] (%s,0) -- (%s,0);' % (lo - 0.35, hi + 0.45)]
    for k in range((hi - lo) * sub + 1):
        x = lo + F(k, sub)
        big = x.denominator == 1
        o.append('\\draw[ink, line width=%spt] (%s,%s) -- (%s,%s);' % ('0.8' if big else '0.5', float(x), 0.13 if big else 0.08, float(x), -0.13 if big else -0.08))
        if big and labels_int: o.append('\\node[below=2pt, text=ink] at (%s,0) {$%d$};' % (float(x), int(x)))
    for v, lab in pts:
        o.append('\\fill[fill=%s] (%s,0) circle (2.6pt);' % (col('c2410c'), float(F(v))))
        o.append('\\node[above=4pt, text=ink] at (%s,0) {$%s$};' % (float(F(v)), lab))
    o.append('\\end{tikzpicture}')
    return texsvg('\n'.join(o))


def NUMLINE(lo, hi, sub=1, pts=(), cap=None, px=420, u=1.4):
    fn = numline_svg(lo, hi, sub, pts, u)
    return img(fn, 'Number line', px, TI(*cap) if cap else None)


# ---------------------------------------------------------------- hình học phẳng (GEO) viết gọn
def pt(i, x, y, name=None, off=None, dot=True):
    d = {'type': 'point', 'id': i, 'at': [x, y], 'name': i if name is None else name}
    if off: d['off'] = off
    if not dot: d['style'] = {'size': 0}
    return d

def hid(i, x, y):
    return {'type': 'point', 'id': i, 'at': [x, y], 'name': '', 'style': {'size': 0}}

def seg(a, b, **st): return {'type': 'segment', 'through': [a, b], 'style': st or None}
def line(a, b, **st): return {'type': 'line', 'through': [a, b], 'style': st or None}
def ang(a, v, b, label=True, radius=0.6): return {'type': 'angle', 'points': [a, v, b], 'label': label, 'radius': radius}
def txt(x, y, s): return {'type': 'text', 'at': [x, y], 'text': s}


def TBL(head, rows, cap=None):
    """Bảng song ngữ trong phần lí thuyết/ví dụ: head, rows gồm ô là chuỗi chung hoặc (en, vi)."""
    c = lambda x: TI(*x) if isinstance(x, tuple) else str(x)
    h = ''.join('<th>%s</th>' % c(x) for x in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c(x) for x in r) for r in rows)
    cp = '<caption>%s</caption>' % c(cap) if cap else ''
    return '<div class="mbl-tablewrap"><table class="mbl-table">%s<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cp, h, b)
