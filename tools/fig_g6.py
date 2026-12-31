# -*- coding: utf-8 -*-
"""Hình tĩnh Toán 6 – Chương 4 (hình phẳng trong thực tiễn): tam giác đều, hình vuông, lục giác đều, tứ giác; dùng GEO (tkz-euclide)."""
import math
from mb_std import GEO
from fig_g7 import pt, seg, ang, txt

R3 = lambda v: round(v, 3)
def poly(ids, fill='86e0bd', op=0.22): return {'type': 'polygon', 'through': list(ids), 'style': {'fillColor': fill, 'fillOpacity': op}}

def hexagon(center=True, diags=True, cap=None, height=280):
    V = {n: (R3(2 * math.cos(math.radians(a))), R3(2 * math.sin(math.radians(a)))) for n, a in zip('ABCDEF', [180, 120, 60, 0, -60, -120])}
    off = {'A': [-12, 0], 'B': [-8, 10], 'C': [8, 10], 'D': [12, 0], 'E': [8, -12], 'F': [-8, -12]}
    st = [pt(n, *V[n], off=off[n]) for n in 'ABCDEF'] + [poly('ABCDEF')]
    if center: st.append(pt('O', 0, 0, off=[8, 8]))
    if diags: st += [seg('A', 'D', strokeColor='#c2410c'), seg('B', 'E', strokeColor='#c2410c'), seg('C', 'F', strokeColor='#c2410c')]
    st.append(ang('C', 'B', 'A', radius=0.45))
    return GEO({'view': [-2.8, 2.8, -2.4, 2.4], 'steps': st}, cap=cap, alt=('Regular hexagon ABCDEF', ''), height=height)

def eq_triangle(cap=None, height=250):
    A, B, C = (0, 0), (3, 0), (1.5, R3(1.5 * math.sqrt(3)))
    st = [pt('A', *A, off=[-10, -8]), pt('B', *B, off=[10, -8]), pt('C', *C, off=[0, 10]), poly('ABC'), ang('B', 'A', 'C', radius=0.5), ang('C', 'B', 'A', radius=0.5), ang('A', 'C', 'B', radius=0.5),
          txt(1.5, -0.35, '3\\text{ cm}')]
    return GEO({'view': [-0.8, 3.8, -0.7, 3.0], 'steps': st}, cap=cap, alt=('Equilateral triangle ABC', ''), height=height)

def square(cap=None, height=250):
    st = [pt('A', 0, 0, off=[-10, -8]), pt('B', 3, 0, off=[10, -8]), pt('C', 3, 3, off=[10, 8]), pt('D', 0, 3, off=[-10, 8]), poly('ABCD'), pt('O', 1.5, 1.5, off=[12, 0]),
          seg('A', 'C', strokeColor='#c2410c'), seg('B', 'D', strokeColor='#c2410c'), ang('B', 'A', 'D', radius=0.4), ang('A', 'O', 'B', radius=0.3)]
    return GEO({'view': [-0.8, 3.8, -0.7, 3.7], 'steps': st}, cap=cap, alt=('Square ABCD with diagonals', ''), height=height)

def eq_construct(cap=None, height=260):
    A, B, C = (0, 0), (3, 0), (1.5, R3(1.5 * math.sqrt(3)))
    pa = (R3(3 * math.cos(math.radians(45))), R3(3 * math.sin(math.radians(45)))); pb = (R3(3 - 3 * math.cos(math.radians(45))), R3(3 * math.sin(math.radians(45))))
    pa2 = (R3(3 * math.cos(math.radians(75))), R3(3 * math.sin(math.radians(75)))); pb2 = (R3(3 - 3 * math.cos(math.radians(75))), R3(3 * math.sin(math.radians(75))))
    st = [pt('A', *A, off=[-10, -8]), pt('B', *B, off=[10, -8]), pt('C', *C, off=[0, 12]),
          {'type': 'point', 'id': 'p1', 'at': list(pa), 'name': '', 'style': {'size': 0}}, {'type': 'point', 'id': 'p2', 'at': list(pa2), 'name': '', 'style': {'size': 0}},
          {'type': 'point', 'id': 'q1', 'at': list(pb2), 'name': '', 'style': {'size': 0}}, {'type': 'point', 'id': 'q2', 'at': list(pb), 'name': '', 'style': {'size': 0}},
          {'type': 'arc', 'points': ['A', 'p1', 'p2']}, {'type': 'arc', 'points': ['B', 'q1', 'q2']},
          seg('A', 'B'), seg('A', 'C', dash=2), seg('B', 'C', dash=2)]
    return GEO({'view': [-0.8, 3.8, -0.7, 3.4], 'steps': st}, cap=cap, alt=('Constructing an equilateral triangle with a compass', ''), height=height)

def quad(kind, cap=None, height=230, diags=True, height_seg=False):
    if kind == 'rect': P = {'A': (0, 0), 'B': (4, 0), 'C': (4, 2.4), 'D': (0, 2.4)}
    elif kind == 'rhom': P = {'A': (0, 1.4), 'B': (2.2, 0), 'C': (4.4, 1.4), 'D': (2.2, 2.8)}
    elif kind == 'para': P = {'A': (0, 0), 'B': (3.6, 0), 'C': (4.87, 2.2), 'D': (1.27, 2.2)}
    else: P = {'A': (0, 0), 'B': (4.6, 0), 'C': (3.33, 2.2), 'D': (1.27, 2.2)}
    off = {n: [-10 if P[n][0] < 2.2 else 10, -8 if P[n][1] < 1.2 else 8] for n in P}
    if kind == 'rhom': off = {'A': [-12, 0], 'B': [0, -12], 'C': [12, 0], 'D': [0, 12]}
    st = [pt(n, *P[n], off=off[n]) for n in 'ABCD'] + [poly('ABCD')]
    if diags: st += [seg('A', 'C', strokeColor='#c2410c', dash=2), seg('B', 'D', strokeColor='#c2410c', dash=2)]
    if kind == 'rect': st.append(ang('B', 'A', 'D', radius=0.35))
    if kind == 'rhom' and diags:
        st += [pt('O', 2.2, 1.4, off=[10, 8]), ang('C', 'O', 'D', radius=0.25)]
    if kind == 'trap': st += [ang('B', 'A', 'D', radius=0.5), ang('C', 'B', 'A', radius=0.5)]
    if kind == 'para' and not diags: st += [ang('B', 'A', 'D', radius=0.5), ang('D', 'C', 'B', radius=0.5)]
    if height_seg:
        st.append({'type': 'altitude', 'from': 'D', 'to': ['A', 'B'], 'foot': 'H', 'footName': 'H'})
    return GEO({'view': [-0.8, 5.6, -0.8, 3.4], 'steps': st}, cap=cap, alt=('Quadrilateral ABCD', ''), height=height)

# ======================= Chương 5: đối xứng (TikZ trực tiếp) =======================
from mb_pgf import texsvg, img
from mb_lib import TI
ACC = '\\definecolor{acc}{HTML}{c2410c}'
def _pic(body, alt, w, cap):
    return img(texsvg(ACC + '\n\\begin{tikzpicture}[x=1cm,y=1cm, every node/.style={text=ink}]\n' + body + '\n\\end{tikzpicture}'), alt, w, TI(*cap) if cap else None)
AX = '[acc, dashed, line width=0.8pt]'
SH_ = '[draw=ink, fill=mint, fill opacity=0.35, line width=0.9pt]'

def sym_lines(cap=None, w=560):
    """Bốn hình cùng các trục đối xứng: tam giác đều (3), hình chữ nhật (2), hình vuông (4), lục giác đều (6)."""
    o = []
    # tam giác đều tâm (0,0)
    import math as m
    T = [(m.cos(m.radians(90 + 120 * i)) * 1.15, m.sin(m.radians(90 + 120 * i)) * 1.15) for i in range(3)]
    o.append('\\draw%s %s -- cycle;' % (SH_, ' -- '.join('(%.3f,%.3f)' % p for p in T)))
    for p in T: o.append('\\draw%s (%.3f,%.3f) -- (%.3f,%.3f);' % (AX, p[0] * 1.25, p[1] * 1.25, -p[0] * 0.75, -p[1] * 0.75))
    o.append('\\node at (0,-1.55) {\\small 3};')
    # hình chữ nhật tâm (3.4,0)
    o.append('\\draw%s (2.4,-0.65) rectangle (4.4,0.65);' % SH_)
    o.append('\\draw%s (2.15,0) -- (4.65,0); \\draw%s (3.4,-0.95) -- (3.4,0.95);' % (AX, AX)); o.append('\\node at (3.4,-1.55) {\\small 2};')
    # hình vuông tâm (6.4,0)
    o.append('\\draw%s (5.6,-0.8) rectangle (7.2,0.8);' % SH_)
    o.append('\\draw%s (5.35,0) -- (7.45,0); \\draw%s (6.4,-1.05) -- (6.4,1.05); \\draw%s (5.4,-1) -- (7.4,1); \\draw%s (5.4,1) -- (7.4,-1);' % (AX, AX, AX, AX)); o.append('\\node at (6.4,-1.55) {\\small 4};')
    # lục giác đều tâm (9.5,0)
    H = [(9.5 + m.cos(m.radians(60 * i)) * 1.0, m.sin(m.radians(60 * i)) * 1.0) for i in range(6)]
    o.append('\\draw%s %s -- cycle;' % (SH_, ' -- '.join('(%.3f,%.3f)' % p for p in H)))
    for i in range(6):
        a = m.radians(30 * i); o.append('\\draw%s (%.3f,%.3f) -- (%.3f,%.3f);' % (AX, 9.5 + 1.25 * m.cos(a), 1.25 * m.sin(a), 9.5 - 1.25 * m.cos(a), -1.25 * m.sin(a)))
    o.append('\\node at (9.5,-1.55) {\\small 6};')
    return _pic('\n'.join(o), 'Lines of symmetry of four shapes', w, cap)

def sym_letters(cap=None, w=480):
    o = []
    for i, (c, v, h) in enumerate([('A', 1, 0), ('B', 0, 1), ('H', 1, 1), ('N', 0, 0), ('S', 0, 0)]):
        x = 2.0 * i
        o.append('\\node[font=\\sffamily\\bfseries, scale=3.2] at (%s,0) {%s};' % (x, c))
        if v: o.append('\\draw%s (%s,-0.9) -- (%s,0.9);' % (AX, x, x))
        if h: o.append('\\draw%s (%s,0) -- (%s,0);' % (AX, x - 0.8, x + 0.8))
    return _pic('\n'.join(o), 'Letters A, B, H, N, S and their lines of symmetry', w, cap)

def sym_flower(cap=None, w=230, center=False):
    o = []
    n = 4 if center else 5
    for i in range(n):
        a = 90 + i * 360 / n
        o.append('\\draw%s[rotate=%s] (0.75,0) ellipse (0.75cm and 0.32cm);' % (SH_, a))
    o.append('\\fill[acc] (0,0) circle (2.2pt);' if center else '\\fill[ink] (0,0) circle (1.6pt);')
    if center: o.append('\\node[below right] at (0,0) {$O$};')
    else: o.append('\\draw%s (0,-1.75) -- (0,1.75);' % AX)
    return _pic('\n'.join(o), 'Flower', w, cap)

def center_para(cap=None, w=300):
    o = ['\\coordinate (A) at (0,0); \\coordinate (B) at (3.6,0); \\coordinate (C) at (4.8,2); \\coordinate (D) at (1.2,2); \\coordinate (O) at (2.4,1);',
         '\\draw%s (A) -- (B) -- (C) -- (D) -- cycle;' % SH_, '\\draw[acc, dashed] (A) -- (C); \\draw[acc, dashed] (B) -- (D);',
         '\\coordinate (M) at (1.3,0.5); \\coordinate (N) at (3.5,1.5); \\draw[ink, densely dotted] (M) -- (N);',
         '\\fill[ink] (M) circle (1.5pt) node[below] {$M$}; \\fill[ink] (N) circle (1.5pt) node[above] {$M\'$}; \\fill[acc] (O) circle (2pt) node[below=2pt] {$O$};',
         '\\node[below left] at (A) {$A$}; \\node[below right] at (B) {$B$}; \\node[above right] at (C) {$C$}; \\node[above left] at (D) {$D$};']
    return _pic('\n'.join(o), 'Parallelogram with center of symmetry O', w, cap)

def halfturn(cap=None, w=420):
    o = ['\\node[font=\\sffamily\\bfseries, scale=3.4] at (0,0) {N};', '\\draw[->, acc, line width=1pt] (1.0,0.3) arc (150:30:0.9);', '\\node[acc] at (1.8,1.05) {$180^{\\circ}$};',
         '\\node[font=\\sffamily\\bfseries, scale=3.4, rotate=180] at (3.6,0) {N};', '\\fill[acc] (0,0) circle (1.6pt); \\fill[acc] (3.6,0) circle (1.6pt);']
    return _pic('\n'.join(o), 'Half-turn of the letter N', w, cap)

def grid_half(kind='line', cap=None, w=300):
    """Lưới ô vuông 8×6: nửa hình đã tô; kind='line' trục thẳng đứng x=4; kind='point' tâm O(4,3)."""
    o = ['\\draw[step=0.5, asy!45, line width=0.3pt] (0,0) grid (4,3);']
    if kind == 'line':
        o.append('\\fill[mint, fill opacity=0.8, draw=ink] (2,0.5) -- (1,0.5) -- (1,1.5) -- (0.5,2) -- (1.5,2.5) -- (2,2.5) -- cycle;')
        o.append('\\draw%s (2,-0.2) -- (2,3.2); \\node[acc] at (2.2,3.2) {$d$};' % AX)
    else:
        o.append('\\fill[mint, fill opacity=0.8, draw=ink] (2,1.5) -- (0.5,1.5) -- (0.5,2.5) -- (1.5,2.5) -- (1.5,2) -- (2,2) -- cycle;')
        o.append('\\fill[acc] (2,1.5) circle (2pt) node[below right] {$O$};')
    return _pic('\n'.join(o), 'Half of a design on squared paper', w, cap)

# ======================= Chương 6: thanh phân số =======================
def frac_bars(rows, cap=None, w=360):
    """rows: [(n, k, nhãn TeX)] – thanh dài 6 đơn vị chia n phần bằng nhau, tô k phần."""
    o = []
    for i, (n, k, lab) in enumerate(rows):
        y = -0.9 * i; step = 6.0 / n
        for j in range(n):
            fill = 'mint, fill opacity=0.85' if j < k else 'white'
            o.append('\\filldraw[fill=%s, draw=ink, line width=0.7pt] (%.3f,%.3f) rectangle (%.3f,%.3f);' % (fill, j * step, y, (j + 1) * step, y + 0.6))
        o.append('\\node[right] at (6.15,%.3f) {$%s$};' % (y + 0.3, lab))
    return _pic('\n'.join(o), 'Fraction bars', w, cap)

# ---------------------------------------------------------------- Chương 8. Những hình hình học cơ bản
DOT = '\\fill[ink] (%.2f,%.2f) circle (1.6pt);'
def _dot(x, y, lab, pos='above'): return DOT % (x, y) + ' \\node[%s] at (%.2f,%.2f) {$%s$};' % (pos, x, y, lab)

def pt_line(cap=None, w=360):
    """Điểm thuộc / không thuộc đường thẳng d."""
    o = ['\\draw[line width=0.9pt] (-0.3,0) -- (5.3,0) node[right] {$d$};', _dot(1.2, 0, 'A', 'below'), _dot(3.6, 0, 'C', 'below'), _dot(2.6, 1.1, 'B')]
    return _pic('\n'.join(o), 'Point A and C on line d, point B not on d', w, cap)

def lines_rel(cap=None, w=560):
    o = ['\\draw[line width=0.9pt] (0,0.9) -- (3,0.9) node[right] {$a$};', '\\draw[line width=0.9pt] (0,0) -- (3,0) node[right] {$b$};',
         '\\draw[line width=0.9pt] (4.3,-0.1) -- (6.9,1.1) node[right] {$m$};', '\\draw[line width=0.9pt] (4.3,1.1) -- (6.9,-0.1) node[right] {$n$};', _dot(5.6, 0.5, 'O', 'below=2pt'),
         '\\draw[line width=0.9pt] (8.2,0.1) -- (11,0.9);', _dot(8.9, 0.3, 'A', 'below'), _dot(10.2, 0.67, 'B', 'below'), '\\node[right] at (11,0.9) {$c\\equiv d$};',
         '\\node at (1.5,-0.7) {\\small (1)};', '\\node at (5.6,-0.7) {\\small (2)};', '\\node at (9.6,-0.7) {\\small (3)};']
    return _pic('\n'.join(o), 'Parallel, intersecting and coincident lines', w, cap)

def collinear(cap=None, w=380):
    o = ['\\draw[line width=0.9pt] (-0.3,0) -- (5.3,0);', _dot(0.6, 0, 'A', 'below'), _dot(2.3, 0, 'B', 'below'), _dot(4.4, 0, 'C', 'below'), _dot(2.8, 1.3, 'D'),
         '\\draw[dashed, acc] (0.6,0) -- (2.8,1.3) -- (4.4,0);']
    return _pic('\n'.join(o), 'A, B, C collinear; D not on line AC', w, cap)

def rays(cap=None, w=380):
    o = ['\\draw[line width=0.9pt, ->] (2.5,0) -- (5.6,0) node[right] {$y$};', '\\draw[line width=0.9pt, acc, ->] (2.5,0) -- (-0.6,0) node[left] {$x$};',
         _dot(2.5, 0, 'O', 'below'), _dot(1.0, 0, 'A', 'below'), _dot(4.2, 0, 'B', 'below')]
    return _pic('\n'.join(o), 'Opposite rays Ox and Oy; O lies between A and B', w, cap)

def segment(a=None, b=None, cap=None, w=380):
    o = ['\\draw[line width=1pt] (0,0) -- (5,0);', _dot(0, 0, 'A', 'below'), _dot(2, 0, 'M', 'below'), _dot(5, 0, 'B', 'below')]
    if a: o.append('\\draw[acc, <->] (0,0.35) -- node[above] {\\small %s} (2,0.35);' % a)
    if b: o.append('\\draw[acc, <->] (2,0.35) -- node[above] {\\small %s} (5,0.35);' % b)
    return _pic('\n'.join(o), 'Segment AB with point M between A and B', w, cap)

def midpoint(cap=None, w=360):
    o = ['\\draw[line width=1pt] (0,0) -- (5,0);', _dot(0, 0, 'A', 'below'), _dot(2.5, 0, 'M', 'below'), _dot(5, 0, 'B', 'below'),
         '\\draw[acc, line width=1pt] (1.2,-0.12) -- (1.2,0.12) (1.3,-0.12) -- (1.3,0.12) (3.7,-0.12) -- (3.7,0.12) (3.8,-0.12) -- (3.8,0.12);']
    return _pic('\n'.join(o), 'M is the midpoint of AB: MA = MB', w, cap)

def angle(cap=None, w=300):
    o = ['\\draw[line width=0.9pt, ->] (0,0) -- (4,0) node[right] {$x$};', '\\draw[line width=0.9pt, ->] (0,0) -- (2.4,2.6) node[above] {$y$};', _dot(0, 0, 'O', 'left'),
         '\\draw[acc, line width=0.8pt] (0.6,0) arc (0:47.3:0.6);', _dot(2.6, 1.0, 'M', 'right'), _dot(1.2, 2.4, 'N', 'left')]
    return _pic('\n'.join(o), 'Angle xOy; M inside the angle, N outside', w, cap)

def angle_kinds(cap=None, w=600):
    o = []
    for i, (d, en) in enumerate([(55, 'acute'), (90, 'right'), (130, 'obtuse'), (180, 'straight')]):
        x0 = [0.2, 3.3, 7.4, 11.6][i]
        a = math.radians(d); ex, ey = x0 + 1.9 * math.cos(a), 1.9 * math.sin(a)
        o.append('\\draw[line width=0.9pt] (%.2f,0) -- (%.2f,0);' % (x0, x0 + 2.0))
        o.append('\\draw[line width=0.9pt] (%.2f,0) -- (%.2f,%.2f);' % (x0, ex, ey))
        o.append(DOT % (x0, 0))
        if d == 90: o.append('\\draw[acc, line width=0.8pt] (%.2f,0) -- (%.2f,0.3) -- (%.2f,0.3);' % (x0 + 0.3, x0 + 0.3, x0))
        else: o.append('\\draw[acc, line width=0.8pt] (%.2f,0) arc (0:%d:0.45);' % (x0 + 0.45, d))
        o.append('\\node at (%.2f,-0.55) {$%d^{\\circ}$};' % (x0 + (0 if d == 180 else 0.9), d))
    return _pic('\n'.join(o), 'Acute, right, obtuse and straight angles', w, cap)

def protractor(d=60, cap=None, w=380):
    o = ['\\draw[line width=0.9pt, fill=mint, fill opacity=0.25] (-3,0) -- (3,0) arc (0:180:3) -- cycle;']
    for t in range(0, 181, 10):
        a = math.radians(t); r1 = 2.7 if t % 30 else 2.55
        o.append('\\draw[ink] (%.3f,%.3f) -- (%.3f,%.3f);' % (3 * math.cos(a), 3 * math.sin(a), r1 * math.cos(a), r1 * math.sin(a)))
        if t % 30 == 0:
            b = math.radians(min(max(t, 7), 173)); o.append('\\node[font=\\tiny] at (%.3f,%.3f) {%d};' % (2.25 * math.cos(b), 2.25 * math.sin(b), t))
            if 0 < t < 180: o.append('\\node[font=\\tiny, acc] at (%.3f,%.3f) {%d};' % (3.3 * math.cos(a), 3.3 * math.sin(a), 180 - t))
    a = math.radians(d)
    o += ['\\draw[line width=1.1pt, ->] (0,0) -- (3.8,0) node[right] {$x$};', '\\draw[line width=1.1pt, ->] (0,0) -- (%.3f,%.3f) node[above] {$y$};' % (3.8 * math.cos(a), 3.8 * math.sin(a)), _dot(0, 0, 'O', 'below')]
    return _pic('\n'.join(o), 'Measuring angle xOy with a protractor', w, cap)

def clock(h, cap=None, w=200):
    o = ['\\draw[line width=1pt, fill=white] (0,0) circle (1.6);']
    for k in range(1, 13):
        a = math.radians(90 - 30 * k); o.append('\\node[font=\\footnotesize] at (%.3f,%.3f) {%d};' % (1.3 * math.cos(a), 1.3 * math.sin(a), k))
    a = math.radians(90 - 30 * h)
    o += ['\\draw[line width=1.6pt, acc] (0,0) -- (%.3f,%.3f);' % (0.8 * math.cos(a), 0.8 * math.sin(a)), '\\draw[line width=1.1pt] (0,0) -- (0,1.1);', '\\fill (0,0) circle (2pt);']
    return _pic('\n'.join(o), 'Clock at %d o’clock' % h, w, cap)

# ---------------------------------------------------------------- Chương 9. Xác suất thực nghiệm
SPC = ['F28B82', '8AB4F8', '81C995', 'FDD663', 'C58AF9', 'FCAD70']
def spinner(labels, cap=None, w=220, arrow=40):
    """Vòng quay chia đều len(labels) phần, mỗi phần tô một màu nhạt và ghi nhãn; mũi tên ở tâm."""
    n = len(labels); o = []
    for i, lab in enumerate(labels):
        a0, a1 = 90 - 360 * i / n, 90 - 360 * (i + 1) / n; m = math.radians((a0 + a1) / 2)
        o.append('\\definecolor{sp%d}{HTML}{%s}' % (i, SPC[i % len(SPC)]))
        o.append('\\filldraw[fill=sp%d, draw=ink, line width=0.8pt] (0,0) -- (%.3f,%.3f) arc (%.2f:%.2f:1.6) -- cycle;' % (i, 1.6 * math.cos(math.radians(a0)), 1.6 * math.sin(math.radians(a0)), a0, a1))
        o.append('\\node[font=\\small] at (%.3f,%.3f) {%s};' % (1.05 * math.cos(m), 1.05 * math.sin(m), lab))
    a = math.radians(arrow)
    o += ['\\draw[line width=1.6pt, ink, -{Stealth[length=7pt]}] (0,0) -- (%.3f,%.3f);' % (0.72 * math.cos(a), 0.72 * math.sin(a)), '\\fill[ink] (0,0) circle (2.5pt);']
    return _pic('\n'.join(o), 'Spinner with %d equal sections' % n, w, cap)
