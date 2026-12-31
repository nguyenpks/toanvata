# -*- coding: utf-8 -*-
"""Biểu đồ tĩnh bổ sung cho Toán 8 – Chương V: biểu đồ cột kép, biểu đồ tranh (cùng kiểu với chart_g9)."""
from chart_g9 import _n, _t, _ax, _ymax, bar_svg, line_svg, pie_svg, _img, BI, BAR, LINE, PIE
from mb_pgf import texsvg, col
from mb_lib import TI

BAR2 = 'e08a1e'


def dbar_svg(cats, v1, v2, names, xlab, ylab, title, vi=False, w=10.5, h=6.4, step=None, ymin=0):
    xs = ['c%d' % i for i in range(len(cats))]
    ymax, step = _ymax(list(v1) + list(v2), step)
    o = ['\\begin{tikzpicture}']
    _ax(o, xs, ymax, step, xlab, ylab, title, w, h)
    if ymin: o[-1] = o[-1].replace('ymin=0,', 'ymin=%s,' % ymin)
    o[-1] += ', xticklabels={%s}, legend style={font=\\small, text=ink, draw=none, at={(0.5,-0.3)}, anchor=north, legend columns=2}, ' % ','.join('{%s}' % _t(_n(c, vi)) for c in cats)
    o[-1] += ']'
    bw = min(0.42, 2.8 / len(cats))
    for vals, c, sh in ((v1, BAR, -1), (v2, BAR2, 1)):
        coords = ' '.join('(%s,%s)' % (x, v) for x, v in zip(xs, vals))
        o.append('\\addplot[ybar, area legend, bar width=%scm, bar shift=%scm, fill=%s, draw=%s] coordinates {%s};' % (bw, sh * bw / 2, col(c), col(c), coords))
        for x, v in zip(xs, vals):
            o.append('\\node[font=\\scriptsize, text=ink, above] at ([xshift=%scm]axis cs:%s,%s) {%s};' % (sh * bw / 2, x, v, _n(v, vi)))
    o.append('\\legend{%s}' % ','.join('{%s}' % _t(n) for n in names))
    o.append('\\end{axis}\\end{tikzpicture}')
    return texsvg('\n'.join(o))


def pict_svg(cats, vals, unit, key, title, vi=False):
    """Biểu đồ tranh: mỗi biểu tượng (hình tròn có ngôi sao) = unit; cho phép nửa biểu tượng. key: chú thích 'mỗi biểu tượng = … '."""
    o = ['\\begin{tikzpicture}[x=1cm, y=1cm]']
    n = len(cats); lw = max(len(str(c)) for c in cats) * 0.2 + 0.4
    o.append('\\node[font=\\bfseries\\small, text=ink, anchor=west] at (0,%s) {%s};' % (n * 0.8 + 0.3, _t(title)))
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = (n - 1 - i) * 0.8
        o.append('\\node[font=\\small, text=ink, anchor=east] at (%s,%s) {%s};' % (lw, y, _t(c)))
        o.append('\\draw[ink!40] (%s,%s) -- (%s,%s);' % (lw + 0.15, y - 0.38, lw + 0.15, y + 0.38))
        full, half = int(v // unit), (v % unit) * 2 >= unit
        for k in range(full):
            o.append('\\fill[fill=%s] (%s,%s) circle (0.26);' % (col(BAR), lw + 0.55 + 0.62 * k, y))
        if half:
            x = lw + 0.55 + 0.62 * full
            o.append('\\fill[fill=%s] (%s,%s) arc[start angle=270, end angle=90, radius=0.26] -- cycle;' % (col(BAR), x, y - 0.26))
    o.append('\\fill[fill=%s] (0.3,%s) circle (0.2);' % (col(BAR), -0.9))
    o.append('\\node[font=\\small, text=ink, anchor=west] at (0.6,%s) {%s};' % (-0.9, _t(key)))
    o.append('\\end{tikzpicture}')
    return texsvg('\n'.join(o))


F = {'bar': bar_svg, 'line': line_svg, 'pie': pie_svg, 'dbar': dbar_svg, 'pict': pict_svg}


def CHART8(kind, en, vi, cap=None, px=520):
    fe = F[kind](**en); fv = F[kind](vi=True, **vi)
    c = '<figcaption>%s</figcaption>' % TI(*cap) if cap else ''
    return '<figure class="mbl-fig mbl-figtex">%s%s</figure>' % (BI(fe, fv, en.get('title', 'Chart'), vi.get('title', 'Biểu đồ'), px), c)


def CHART8_Q(kind, en, vi, px=440):
    fe = F[kind](**en); fv = F[kind](vi=True, **vi)
    return (_img(fe, en.get('title', 'Chart'), px), _img(fv, vi.get('title', 'Biểu đồ'), px))


def TABLE_Q(head, rows):
    """Bảng trong đề câu hỏi: head = [(en, vi), ...]; rows = [[ô, ...]] (ô: chuỗi chung hoặc (en, vi)). Trả về (html_en, html_vi)."""
    def mk(i):
        c = lambda v: v[i] if isinstance(v, tuple) else str(v)
        h = ''.join('<th>%s</th>' % c(x) for x in head)
        b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c(x) for x in r) for r in rows)
        return '<div class="mbl-tablewrap"><table class="mbl-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (h, b)
    return mk(0), mk(1)


def bary_svg(cats, vals, xlab, ylab, title, vi=False, ymin=0, ymax=None, step=None, w=7, h=6):
    """Biểu đồ cột với trục đứng bắt đầu từ ymin (minh họa biểu đồ gây hiểu nhầm)."""
    xs = ['c%d' % i for i in range(len(cats))]
    if ymax is None: ymax, step = _ymax(vals, step)
    o = ['\\begin{tikzpicture}']
    _ax(o, xs, ymax, step, xlab, ylab, title, w, h)
    o[-1] = o[-1].replace('ymin=0,', 'ymin=%s,' % ymin)
    o[-1] += ', xticklabels={%s}]' % ','.join('{%s}' % _t(_n(c, vi)) for c in cats)
    o.append('\\addplot[ybar, bar width=0.9cm, fill=%s, draw=%s] coordinates {%s};' % (col(BAR), col(BAR), ' '.join('(%s,%s)' % (x, v) for x, v in zip(xs, vals))))
    for x, v in zip(xs, vals):
        o.append('\\node[font=\\footnotesize, text=ink, above] at (axis cs:%s,%s) {%s};' % (x, v, _n(v, vi)))
    o.append('\\end{axis}\\end{tikzpicture}')
    return texsvg('\n'.join(o))


F['bary'] = bary_svg
