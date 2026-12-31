# -*- coding: utf-8 -*-
"""Mặt phẳng tọa độ TĨNH (lưới ô vuông) cho Toán 8 – Chương VII: điểm có tên, đồ thị y = ax + b.
Nhãn đặt bằng Canvas.label của fig2d để không bị nét vẽ đè."""
from fractions import Fraction as F
from fig2d import Canvas, lw, GREEN, ORANGE, BLUE, AROUND
from mb_pgf import col

COLS = [GREEN, ORANGE, BLUE, 'b8456b']


def plane_svg(xr=(-5, 5), yr=(-5, 5), lines=(), pts=(), u=0.5, step=1, tick_every=1, grid=True, segs=()):
    """lines: [(a, b, nhãn TeX hoặc None)] – đồ thị y = ax + b; pts: [(x, y, tên)] – điểm có tên; segs: [((x1,y1),(x2,y2))] nét đứt."""
    (x0, x1), (y0, y1) = xr, yr
    X = lambda x: (x - x0) * u; Y = lambda y: (y - y0) * u
    c = Canvas()
    if grid:
        for k in range(x0, x1 + 1, step): c.o.append('\\draw[ink!12] (%.3f,%.3f) -- (%.3f,%.3f);' % (X(k), Y(y0), X(k), Y(y1)))
        for k in range(y0, y1 + 1, step): c.o.append('\\draw[ink!12] (%.3f,%.3f) -- (%.3f,%.3f);' % (X(x0), Y(k), X(x1), Y(k)))
    c.poly([(X(x0), Y(0)), (X(x1) + 0.35, Y(0))], 'ink!85, line width=0.7pt, -{Stealth[length=2.4mm]}')
    c.poly([(X(0), Y(y0)), (X(0), Y(y1) + 0.35)], 'ink!85, line width=0.7pt, -{Stealth[length=2.4mm]}')
    for (p, q) in segs:
        c.poly([(X(p[0]), Y(p[1])), (X(q[0]), Y(q[1]))], 'asy, line width=0.8pt, dash pattern=on 4pt off 3pt')
    for i, (a, b, lab) in enumerate(lines):
        a, b = F(a), F(b); xs = []
        # đoạn của đường thẳng nằm trong khung
        cand = [F(x0), F(x1)] + ([(F(y0) - b) / a, (F(y1) - b) / a] if a else [])
        for x in sorted(set(cand)):
            if x0 <= x <= x1 and y0 - 1e-9 <= a * x + b <= y1 + 1e-9: xs.append(x)
        if len(xs) < 2: continue
        xa, xb = xs[0], xs[-1]
        P1, P2 = (X(float(xa)), Y(float(a * xa + b))), (X(float(xb)), Y(float(a * xb + b)))
        c.poly([P1, P2], 'color=%s, line width=1.3pt' % col(COLS[i % len(COLS)]))
        if lab:
            w, h = lw(lab); E_ = P2 if P2[1] >= P1[1] else P1
            c.label(E_[0], E_[1], '$%s$' % lab, w, h, [(w / 2 + 0.15, -0.25), (-w / 2 - 0.15, -0.25), (w / 2 + 0.15, 0.25), (-w / 2 - 0.15, 0.25), (0, 0.35)], white=True)
    for (x, y, name) in pts:
        c.dot(X(x), Y(y))
    for k in range(x0, x1 + 1, tick_every):
        if k == 0: continue
        c.o.append('\\draw[ink!70] (%.3f,%.3f) -- (%.3f,%.3f);' % (X(k), Y(0) - 0.06, X(k), Y(0) + 0.06))
        w, h = lw(str(k)); c.o.append('\\node[font=\\scriptsize, text=ink, fill=white, inner sep=0.3pt] at (%.3f,%.3f) {$%d$};' % (X(k), Y(0) - 0.24, k))
    for k in range(y0, y1 + 1, tick_every):
        if k == 0: continue
        c.o.append('\\draw[ink!70] (%.3f,%.3f) -- (%.3f,%.3f);' % (X(0) - 0.06, Y(k), X(0) + 0.06, Y(k)))
        w, h = lw(str(k)); c.o.append('\\node[font=\\scriptsize, text=ink, fill=white, inner sep=0.3pt, anchor=east] at (%.3f,%.3f) {$%d$};' % (X(0) - 0.08, Y(k), k))
    c.o.append('\\node[font=\\small, text=ink] at (%.3f,%.3f) {$x$};' % (X(x1) + 0.3, Y(0) - 0.28)); c.boxes.append((X(x1) + 0.05, Y(0) - 0.5, X(x1) + 0.55, Y(0) - 0.06))
    c.o.append('\\node[font=\\small, text=ink] at (%.3f,%.3f) {$y$};' % (X(0) - 0.3, Y(y1) + 0.3)); c.boxes.append((X(0) - 0.55, Y(y1) + 0.08, X(0) - 0.05, Y(y1) + 0.5))
    c.label(X(0), Y(0), '$O$', 0.3, 0.36, [(-0.2, -0.24), (0.2, -0.24), (-0.2, 0.24)])
    for (x, y, name) in pts:
        if name:
            w, h = lw(name); c.label(X(x), Y(y), '$%s$' % name, w, h, [(dx * 1.1, dy * 1.1) for dx, dy in AROUND], white=True)
    return c.svg()


def PLANE(fig_kw, px=340, cap=None):
    """Hình dùng chung cho cả hai ngôn ngữ (chỉ có kí hiệu toán)."""
    from fig2d import img
    from mb_lib import TI
    fn = plane_svg(**fig_kw)
    c = '<figcaption>%s</figcaption>' % TI(*cap) if cap else ''
    return '<figure class="mbl-fig mbl-figtex">%s%s</figure>' % (img(fn, 'Coordinate plane', px), c)


def PLANE_Q(fig_kw, px=300):
    from fig2d import img
    fn = plane_svg(**fig_kw)
    return (img(fn, 'Coordinate plane', px), img(fn, 'Mặt phẳng tọa độ', px))
