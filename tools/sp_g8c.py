# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương IV. Định lí Thalès (Bài 15–17).
Khung BANK / ABCD_TITLES của sp_g9; hình tĩnh vẽ bằng tfig (như sp_g8b).
Quy ước số: trong đề tiếng Anh dùng num() (dấu chấm), tiếng Việt vn() (dấu phẩy); phương án dùng vn() – MCQ tự tách hai ngôn ngữ."""
import math
from math import gcd
from fractions import Fraction as F
from sp_g9 import tx, pick_opts, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn, hat, D, dopt, QF, FIGT

TRI = ['ABC', 'MNP', 'DEF', 'PQR', 'HIK', 'XYZ', 'RST', 'EFG']
POOL = 'DEMNKHPQIFUVST'

def two(n, k=2):
    return [c for c in POOL if c not in n][:k]

def fmt(t, k, f): return t % {a: (f(v) if isinstance(v, (int, F)) and not isinstance(v, bool) else v) for a, v in k.items()}
def E(_t, **k): return fmt(_t, k, num)
def V(_t, **k): return fmt(_t, k, vn)

def fr(v):
    v = F(v)
    return str(v.numerator) if v.denominator == 1 else '\\dfrac{%d}{%d}' % (v.numerator, v.denominator)
def df(a, b): return '\\dfrac{%s}{%s}' % (a, b)
def L(v, u='cm'): return '%s\\text{ %s}' % (vn(v), u)

def fin(v):
    v = F(v); d = v.denominator
    for f in (2, 5):
        while d % f == 0: d //= f
    return d == 1 and v.denominator <= 4        # chỉ nhận số thập phân gọn (…,5 / …,25 / …,75)

def _nb_(good, step, t):
    v = good + step * ((t + 1) // 2) * (1 if t % 2 else -1)
    return v if v > 0 else good + step * (t + 1)

def lopt(r, good, bads, u='cm', step=1):
    good = F(good); bs = []
    for b in bads:
        b = F(b)
        if b > 0 and b != good and b not in bs and fin(b): bs.append(b)
    return pick_opts(r, L(good, u), [L(b, u) for b in bs], fill=lambda t: L(_nb_(good, step, t), u))

def fopt(r, good, bads):
    good = F(good); bs = []
    for b in bads:
        b = F(b)
        if b > 0 and b != good and b not in bs: bs.append(b)
    return pick_opts(r, fr(good), [fr(b) for b in bs], fill=lambda t: fr(good + t))

def nopt(r, good, bads):
    return pick_opts(r, vn(good), [vn(b) for b in dict.fromkeys(F(x) for x in bads) if b > 0 and b != F(good) and fin(b)], fill=lambda t: vn(F(good) + t))

def coprime(r, lo=1, hi=5):
    while True:
        p, q = r.randint(lo, hi), r.randint(lo, hi)
        if p != q and gcd(p, q) == 1: return p, q

# ------------------------------------------------------------------ hình
def lerp(P, Q, t): return (P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t)

def tri(r):
    return (r.uniform(1.3, 2.7), r.uniform(2.7, 3.2)), (0.0, 0.0), (r.uniform(4.3, 4.9), 0.0)

def thfig(r, n, d, e, t):
    """Tam giác n, D trên n0n1, E trên n0n2 với n0D/n0n1 = t (DE ∥ BC)."""
    A, B, C = tri(r); P = {n[0]: A, n[1]: B, n[2]: C, d: lerp(A, B, t), e: lerp(A, C, t)}
    return QF(P, segs=[(n[0], n[1]), (n[1], n[2]), (n[2], n[0]), (d, e)])

def bisfig(r, n, d, c, b, a=None):
    """Phân giác n0D của tam giác n (c = n0n1, b = n0n2, a = n1n2): vẽ đúng tỉ lệ ba cạnh; D tính từ tọa độ thật."""
    if a is None or not (abs(b - c) < a < b + c): a = (b + c) * 0.75
    W = 4.6; k = W / a; c2, b2 = c * k, b * k
    x = (c2 * c2 - b2 * b2 + W * W) / (2 * W); y = math.sqrt(max(c2 * c2 - x * x, 0.36))
    A = (x, y); B = (0.0, 0.0); C = (W, 0.0)
    cb = math.hypot(A[0] - B[0], A[1] - B[1]); cc = math.hypot(A[0] - C[0], A[1] - C[1])
    Dp = (W * cb / (cb + cc), 0.0)
    return QF({n[0]: A, n[1]: B, n[2]: C, d: Dp}, segs=[(n[0], n[1]), (n[1], n[2]), (n[2], n[0]), (n[0], d)])

# =====================================================================================================
# BÀI 15. ĐỊNH LÍ THALÈS TRONG TAM GIÁC     (tam giác n; D ∈ n0n1, E ∈ n0n2, DE ∥ n1n2)
# =====================================================================================================
def _th(r, hi=20):
    """AD = k p, DB = k q, AE = m p, EC = m q (số nguyên)."""
    while True:
        p, q = coprime(r)
        k, m = r.randint(1, 6), r.randint(1, 6)
        if k != m and max(k, m) * max(p, q) <= hi and min(k, m) * min(p, q) >= 2: return p, q, k, m

def _names(r):
    n = PICK(r, TRI); d, e = two(n); return n, d, e

def _par(d, e, n): return '%s%s\\parallel %s%s' % (d, e, n[1], n[2])

def b15_ratio(r, lv):
    p, q = coprime(r); s = PICK(r, [5, 10, 15, 20, 25, 30])
    AB, CDcm = p * s, q * s; CDdm = F(CDcm, 10)
    good = F(p, q)
    bads = [F(q, p), F(AB) / CDdm, good * 10, good / 10]
    en = E('Write the ratio of \\(AB=%(a)s\\) cm to \\(CD=%(c)s\\) dm in simplest form.', a=AB, c=CDdm)
    vi = V('Viết tỉ số của hai đoạn thẳng \\(AB=%(a)s\\) cm và \\(CD=%(c)s\\) dm dưới dạng tối giản.', a=AB, c=CDdm)
    return dict(en=en, vi=vi, opts=fopt(r, good, bads), ans=0,
                ee=E('Same unit first: \\(CD=%(c)s\\) dm \\(=%(cc)s\\) cm, so \\(\\dfrac{AB}{CD}=\\dfrac{%(a)s}{%(cc)s}=%(g)s\\).', c=CDdm, cc=CDcm, a=AB, g=fr(good)),
                ev=V('Đổi cùng đơn vị: \\(CD=%(c)s\\) dm \\(=%(cc)s\\) cm, nên \\(\\dfrac{AB}{CD}=\\dfrac{%(a)s}{%(cc)s}=%(g)s\\).', c=CDdm, cc=CDcm, a=AB, g=fr(good)))

def b15_find(r, lv):
    n, d, e = _names(r); p, q, k, m = _th(r)
    AD, DB, AE, EC = k * p, k * q, m * p, m * q
    k_ = dict(n=n, A=n[0], d=d, e=e, par=_par(d, e, n), AD=AD, DB=DB, AE=AE, EC=EC)
    t = 'In triangle \\(%(n)s\\), \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\) and \\(%(par)s\\). Given \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm, \\(%(A)s%(e)s=%(AE)s\\) cm, find \\(%(e)s%(C)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\) và \\(%(par)s\\). Biết \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm, \\(%(A)s%(e)s=%(AE)s\\) cm. Tính \\(%(e)s%(C)s\\).'
    k_.update(B=n[1], C=n[2])
    ex = 'By Thales’ theorem, \\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}\\), so \\(%(e)s%(C)s=\\dfrac{%(DB)s\\cdot %(AE)s}{%(AD)s}=%(EC)s\\) cm.'
    exv = 'Theo định lí Thalès, \\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}\\), nên \\(%(e)s%(C)s=\\dfrac{%(DB)s\\cdot %(AE)s}{%(AD)s}=%(EC)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, EC, [F(AD * AE, DB), AE + DB - AD, EC + m, AE * DB]), ans=0, fig=thfig(r, n, d, e, F(p, p + q)),
                ee=E(ex, **k_), ev=V(exv, **k_))

def _rat(n, d, e, form):
    A, B, C = n
    S = dict(AD=A + d, DB=d + B, AB=A + B, AE=A + e, EC=e + C, AC=A + C)
    a, b, c, dd = form
    return '%s=%s' % (df(S[a], S[b]), df(S[c], S[dd]))

GOOD15 = [('AD', 'DB', 'AE', 'EC'), ('AD', 'AB', 'AE', 'AC'), ('DB', 'AB', 'EC', 'AC'), ('DB', 'AD', 'EC', 'AE'), ('AB', 'AD', 'AC', 'AE')]
BAD15 = [('AD', 'DB', 'EC', 'AE'), ('AD', 'AB', 'AE', 'EC'), ('DB', 'AB', 'AE', 'AC'), ('AB', 'DB', 'AE', 'EC'), ('AD', 'AB', 'EC', 'AC'), ('AD', 'EC', 'AE', 'DB')]

def b15_prop(r, lv):
    n, d, e = _names(r); g = PICK(r, GOOD15); bs = r.sample(BAD15, 3)
    return dict(en='In triangle \\(%s\\), \\(%s\\in %s%s\\), \\(%s\\in %s%s\\) and \\(%s\\). Which proportion is correct?' % (n, d, n[0], n[1], e, n[0], n[2], _par(d, e, n)),
                vi='Tam giác \\(%s\\) có \\(%s\\in %s%s\\), \\(%s\\in %s%s\\) và \\(%s\\). Tỉ lệ thức nào đúng?' % (n, d, n[0], n[1], e, n[0], n[2], _par(d, e, n)),
                opts=[_rat(n, d, e, g)] + [_rat(n, d, e, b) for b in bs], ans=0, fig=thfig(r, n, d, e, r.uniform(.35, .6)),
                ee='A line parallel to one side divides the other two sides into proportional segments, taken in the same order from the vertex.',
                ev='Đường thẳng song song với một cạnh định ra trên hai cạnh kia những đoạn thẳng tương ứng tỉ lệ (lấy cùng thứ tự tính từ đỉnh).')

def b15_tf_stmt(r, lv):
    n, d, e = _names(r); ok = r.random() < .5
    f = PICK(r, GOOD15 if ok else BAD15)
    return dict(en='In triangle \\(%s\\), \\(%s\\in %s%s\\), \\(%s\\in %s%s\\) and \\(%s\\). Then \\(%s\\).' % (n, d, n[0], n[1], e, n[0], n[2], _par(d, e, n), _rat(n, d, e, f)),
                vi='Tam giác \\(%s\\) có \\(%s\\in %s%s\\), \\(%s\\in %s%s\\) và \\(%s\\). Khi đó \\(%s\\).' % (n, d, n[0], n[1], e, n[0], n[2], _par(d, e, n), _rat(n, d, e, f)), ans=ok,
                ee='Thales’ theorem: the corresponding segments on the two sides are proportional, in the same order from the vertex.',
                ev='Định lí Thalès: các đoạn thẳng tương ứng trên hai cạnh tỉ lệ, theo cùng thứ tự tính từ đỉnh.')

def b15_tf_conv(r, lv):
    n, d, e = _names(r); p, q, k, m = _th(r)
    AD, DB, AE, EC = k * p, k * q, m * p, m * q; ok = r.random() < .5
    if not ok: EC = EC + PICK(r, [1, 2, -1]) if EC > 3 else EC + 1
    ok = AD * EC == DB * AE
    A, B, C = n
    k_ = dict(A=A, B=B, C=C, n=n, d=d, e=e, AD=AD, DB=DB, AE=AE, EC=EC, r1=fr(F(AD, DB)), r2=fr(F(AE, EC)))
    t = 'In triangle \\(%(n)s\\), \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\), \\(%(A)s%(d)s=%(AD)s\\), \\(%(d)s%(B)s=%(DB)s\\), \\(%(A)s%(e)s=%(AE)s\\), \\(%(e)s%(C)s=%(EC)s\\) (cm). Then \\(%(d)s%(e)s\\parallel %(B)s%(C)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\), \\(%(A)s%(d)s=%(AD)s\\), \\(%(d)s%(B)s=%(DB)s\\), \\(%(A)s%(e)s=%(AE)s\\), \\(%(e)s%(C)s=%(EC)s\\) (cm). Khi đó \\(%(d)s%(e)s\\parallel %(B)s%(C)s\\).'
    if ok:
        ee, ev = '\\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=%(r1)s=\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}\\); by the converse of Thales’ theorem, the lines are parallel.', '\\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=%(r1)s=\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}\\); theo định lí Thalès đảo, hai đường thẳng song song.'
    else:
        ee, ev = '\\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=%(r1)s\\) but \\(\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}=%(r2)s\\): the segments are not proportional, so the lines are not parallel.', '\\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=%(r1)s\\) nhưng \\(\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}=%(r2)s\\): các đoạn không tỉ lệ nên hai đường thẳng không song song.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), ans=ok, ee=E(ee, **k_), ev=V(ev, **k_))

def b15_short_x(r, lv):
    n, d, e = _names(r); p, q, k, m = _th(r)
    AD, DB, AE, EC = k * p, k * q, m * p, m * q; A, B, C = n
    k_ = dict(A=A, B=B, C=C, n=n, d=d, e=e, AD=AD, DB=DB, AE=AE, EC=EC, par=_par(d, e, n))
    t = 'In triangle \\(%(n)s\\), \\(%(par)s\\) with \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Given \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm and \\(%(e)s%(C)s=%(EC)s\\) cm, find \\(%(A)s%(e)s\\) in centimeters.'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(par)s\\), \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Biết \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm, \\(%(e)s%(C)s=%(EC)s\\) cm. Tính \\(%(A)s%(e)s\\) (theo cm).'
    ex = '\\(\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}=\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}\\Rightarrow %(A)s%(e)s=\\dfrac{%(AD)s\\cdot %(EC)s}{%(DB)s}=%(AE)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), key=str(AE), ee=E(ex, **k_), ev=V(ex, **k_))

def b15_short_ac(r, lv):
    n, d, e = _names(r); p, q, k, m = _th(r)
    AD, DB, AE, EC = k * p, k * q, m * p, m * q; A, B, C = n
    k_ = dict(A=A, B=B, C=C, n=n, d=d, e=e, AD=AD, DB=DB, AE=AE, EC=EC, AC=AE + EC, par=_par(d, e, n))
    t = 'In triangle \\(%(n)s\\), \\(%(par)s\\) with \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Given \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm and \\(%(A)s%(e)s=%(AE)s\\) cm, find the length of side \\(%(A)s%(C)s\\) in centimeters.'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(par)s\\), \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Biết \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm, \\(%(A)s%(e)s=%(AE)s\\) cm. Tính độ dài cạnh \\(%(A)s%(C)s\\) (theo cm).'
    ex = '\\(%(e)s%(C)s=\\dfrac{%(DB)s\\cdot %(AE)s}{%(AD)s}=%(EC)s\\), so \\(%(A)s%(C)s=%(AE)s+%(EC)s=%(AC)s\\).'
    exv = '\\(%(e)s%(C)s=\\dfrac{%(DB)s\\cdot %(AE)s}{%(AD)s}=%(EC)s\\), nên \\(%(A)s%(C)s=%(AE)s+%(EC)s=%(AC)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), key=str(AE + EC), ee=E(ex, **k_), ev=V(exv, **k_))

SEG4 = [('AB', 'CD', 'EF', 'GH'), ('MN', 'PQ', 'RS', 'UV'), ('AB', 'CD', 'A\'B\'', 'C\'D\''), ('KL', 'MN', 'PQ', 'RS')]

def b15_d1_def(r, lv):
    a, b, c, d = PICK(r, SEG4)
    return dict(en='Segments \\(%s\\) and \\(%s\\) are proportional to segments \\(%s\\) and \\(%s\\) if…' % (a, b, c, d),
                vi='Hai đoạn thẳng \\(%s\\) và \\(%s\\) tỉ lệ với hai đoạn thẳng \\(%s\\) và \\(%s\\) nếu' % (a, b, c, d),
                opts=['%s=%s' % (df(a, b), df(c, d)), '%s\\cdot %s=%s\\cdot %s' % (a, b, c, d), '%s+%s=%s+%s' % (a, b, c, d), '%s=%s' % (df(a, b), df(d, c))], ans=0,
                ee='Definition: \\(%s=%s\\).' % (df(a, b), df(c, d)), ev='Định nghĩa: \\(%s=%s\\).' % (df(a, b), df(c, d)))

TH_STMT = [('divides those two sides into proportional segments', 'thì nó định ra trên hai cạnh đó những đoạn thẳng tương ứng tỉ lệ'),
           ('divides each of those two sides into two equal segments', 'thì nó chia mỗi cạnh đó thành hai đoạn bằng nhau'),
           ('is perpendicular to the third side', 'thì nó vuông góc với cạnh còn lại'),
           ('passes through the midpoint of the third side', 'thì nó đi qua trung điểm của cạnh còn lại')]

def b15_d1_stmt(r, lv):
    Q = PICK(r, [('Complete Thales’ theorem: if a line is parallel to one side of a triangle and intersects the other two sides, it…', 'Hoàn thành định lí Thalès: Nếu một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại'),
                 ('Which statement is Thales’ theorem? A line parallel to one side of a triangle that meets the other two sides…', 'Phát biểu nào là định lí Thalès? Một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại'),
                 ('In triangle \\(ABC\\), a line parallel to \\(BC\\) cuts \\(AB\\) and \\(AC\\). By Thales’ theorem, the line…', 'Trong tam giác \\(ABC\\), một đường thẳng song song với \\(BC\\) cắt \\(AB\\) và \\(AC\\). Theo định lí Thalès, nếu một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại')])
    return dict(en=Q[0], vi=Q[1], opts=[tx(a, b) for a, b in TH_STMT], ans=0,
                ee='Thales’ theorem (Triangle Proportionality Theorem).', ev='Định lí Thalès trong tam giác.')

def b15_d1_ratio(r, lv):
    p, q = coprime(r, 1, 7); s = r.randint(2, 6); a, b = PICK(r, [('AB', 'CD'), ('MN', 'PQ'), ('EF', 'GH')])
    return dict(en='Given \\(%s=%d\\) cm and \\(%s=%d\\) cm, the ratio \\(%s\\) in simplest form is' % (a, p * s, b, q * s, df(a, b)),
                vi='Cho \\(%s=%d\\) cm, \\(%s=%d\\) cm. Tỉ số \\(%s\\) viết dưới dạng tối giản là' % (a, p * s, b, q * s, df(a, b)),
                opts=fopt(r, F(p, q), [F(q, p), F(p * s, q * s + s), F(p + 1, q)]), ans=0,
                ee='\\(%s=\\dfrac{%d}{%d}=%s\\).' % (df(a, b), p * s, q * s, fr(F(p, q))), ev='\\(%s=\\dfrac{%d}{%d}=%s\\).' % (df(a, b), p * s, q * s, fr(F(p, q))))

def b15_d2_write(r, lv):
    n, d, e = _names(r); A, B, C = n
    first = PICK(r, [('AD', 'AB', [('AE', 'AC'), ('AE', 'EC'), ('EC', 'AC'), ('AC', 'AE')]), ('AD', 'DB', [('AE', 'EC'), ('AE', 'AC'), ('EC', 'AE'), ('EC', 'AC')]),
                     ('DB', 'AB', [('EC', 'AC'), ('AE', 'AC'), ('EC', 'AE'), ('AC', 'EC')])])
    S = dict(AD=A + d, DB=d + B, AB=A + B, AE=A + e, EC=e + C, AC=A + C)
    lhs = df(S[first[0]], S[first[1]])
    return dict(en='In the figure, \\(%s\\). Complete: \\(%s=\\ldots\\)' % (_par(d, e, n), lhs), vi='Trong hình, \\(%s\\). Điền vào chỗ trống: \\(%s=\\ldots\\)' % (_par(d, e, n), lhs),
                opts=[df(S[x], S[y]) for x, y in first[2]], ans=0, fig=thfig(r, n, d, e, r.uniform(.35, .62)),
                ee='Same order on both sides: \\(%s=%s\\).' % (lhs, df(S[first[2][0][0]], S[first[2][0][1]])), ev='Cùng thứ tự trên hai cạnh: \\(%s=%s\\).' % (lhs, df(S[first[2][0][0]], S[first[2][0][1]])))

def b15_d2_conv(r, lv):
    n, d, e = _names(r); A, B, C = n; p, q, k, m = _th(r, hi=15)
    good = (k * p, k * q, m * p, m * q); bads = []
    while len(bads) < 3:
        a, b, c, dd = r.randint(2, 12), r.randint(2, 12), r.randint(2, 12), r.randint(2, 12)
        if a * dd != b * c and (a, b, c, dd) not in bads: bads.append((a, b, c, dd))
    f = lambda v: '%s%s=%d,\\ %s%s=%d,\\ %s%s=%d,\\ %s%s=%d' % (A, d, v[0], d, B, v[1], A, e, v[2], e, C, v[3])
    return dict(en='Points \\(%s\\in %s%s\\), \\(%s\\in %s%s\\) of triangle \\(%s\\). Which data (in cm) guarantee \\(%s%s\\parallel %s%s\\)?' % (d, A, B, e, A, C, n, d, e, B, C),
                vi='Cho \\(%s\\in %s%s\\), \\(%s\\in %s%s\\) của tam giác \\(%s\\). Số liệu nào (đơn vị cm) bảo đảm \\(%s%s\\parallel %s%s\\)?' % (d, A, B, e, A, C, n, d, e, B, C),
                opts=[f(good)] + [f(b) for b in bads], ans=0,
                ee='Converse of Thales’ theorem: we need \\(\\dfrac{%s%s}{%s%s}=\\dfrac{%s%s}{%s%s}\\); only \\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\) works.' % ((A, d, d, B, A, e, e, C) + good),
                ev='Định lí Thalès đảo: cần \\(\\dfrac{%s%s}{%s%s}=\\dfrac{%s%s}{%s%s}\\); chỉ có \\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\).' % ((A, d, d, B, A, e, e, C) + good))

def b15_d2_fourth(r, lv):
    a, b, c, d = PICK(r, SEG4); p, q = coprime(r); s, t = r.sample(range(2, 7), 2)
    AB, CD, EF, GH = p * s, q * s, p * t, q * t
    return dict(en='Segments \\(%s=%d\\) cm and \\(%s=%d\\) cm are proportional to \\(%s=%d\\) cm and \\(%s\\). Find \\(%s\\).' % (a, AB, b, CD, c, EF, d, d),
                vi='Hai đoạn thẳng \\(%s=%d\\) cm, \\(%s=%d\\) cm tỉ lệ với hai đoạn \\(%s=%d\\) cm và \\(%s\\). Tính \\(%s\\).' % (a, AB, b, CD, c, EF, d, d),
                opts=lopt(r, GH, [F(AB * EF, CD), EF + CD - AB, GH + 2, AB * EF]), ans=0,
                ee='\\(%s=%s\\Rightarrow %s=\\dfrac{%d\\cdot %d}{%d}=%d\\) cm.' % (df(a, b), df(c, d), d, CD, EF, AB, GH), ev='\\(%s=%s\\Rightarrow %s=\\dfrac{%d\\cdot %d}{%d}=%d\\) cm.' % (df(a, b), df(c, d), d, CD, EF, AB, GH))

def b15_d3_len(r, lv):
    n, d, e = _names(r); p, q, k, m = _th(r); A, B, C = n
    AD, DB, AE, EC = k * p, k * q, m * p, m * q
    k_ = dict(A=A, B=B, C=C, n=n, d=d, e=e, AD=AD, DB=DB, AE=AE, EC=EC, AC=AE + EC, par=_par(d, e, n))
    t = 'In triangle \\(%(n)s\\), \\(%(par)s\\) with \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Given \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(A)s%(e)s=%(AE)s\\) cm and \\(%(A)s%(C)s=%(AC)s\\) cm, find \\(%(d)s%(B)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(par)s\\), \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Biết \\(%(A)s%(d)s=%(AD)s\\) cm, \\(%(A)s%(e)s=%(AE)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm. Tính \\(%(d)s%(B)s\\).'
    ex = '\\(%(e)s%(C)s=%(AC)s-%(AE)s=%(EC)s\\) cm; \\(%(d)s%(B)s=\\dfrac{%(AD)s\\cdot %(EC)s}{%(AE)s}=%(DB)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, DB, [F(AD * (AE + EC), AE), F(AD * AE, EC), AE + EC - AD, DB + k]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

def b15_d3_x(r, lv):
    n, d, e = _names(r); A, B, C = n
    x, dd, s = r.randint(2, 8), r.randint(1, 4), r.randint(1, 3)
    p, q = x * s, (x + dd) * s
    k_ = dict(A=A, B=B, C=C, n=n, d=d, e=e, dd=dd, p=p, q=q, x=x, par=_par(d, e, n), qp=q - p, pd=p * dd)
    t = 'In triangle \\(%(n)s\\), \\(%(par)s\\) with \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Given \\(%(A)s%(d)s=x\\), \\(%(d)s%(B)s=x+%(dd)s\\), \\(%(A)s%(e)s=%(p)s\\), \\(%(e)s%(C)s=%(q)s\\) (cm). Find \\(x\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(par)s\\), \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\). Biết \\(%(A)s%(d)s=x\\), \\(%(d)s%(B)s=x+%(dd)s\\), \\(%(A)s%(e)s=%(p)s\\), \\(%(e)s%(C)s=%(q)s\\) (cm). Tìm \\(x\\).'
    ex = '\\(\\dfrac{x}{x+%(dd)s}=\\dfrac{%(p)s}{%(q)s}\\Rightarrow %(q)sx=%(p)sx+%(pd)s\\Rightarrow %(qp)sx=%(pd)s\\Rightarrow x=%(x)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=nopt(r, x, [F(p * dd, q + p), dd, q - p, x + 1]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

def b15_d3_par(r, lv):
    n, d, e = _names(r); A, B, C = n; p, q, k, m = _th(r, hi=15)
    AD, DB, AE, EC = k * p, k * q, m * p, m * q
    if r.random() < .5: EC += PICK(r, [1, 2])
    assert AD + DB != AE + EC
    ok = AD * EC == DB * AE
    o = [tx('\\(%s%s\\parallel %s%s\\) because \\(\\dfrac{%s%s}{%s%s}=\\dfrac{%s%s}{%s%s}\\)' % (d, e, B, C, A, d, d, B, A, e, e, C), '\\(%s%s\\parallel %s%s\\) vì \\(\\dfrac{%s%s}{%s%s}=\\dfrac{%s%s}{%s%s}\\)' % (d, e, B, C, A, d, d, B, A, e, e, C)),
         tx('\\(%s%s\\) is not parallel to \\(%s%s\\) because \\(\\dfrac{%s%s}{%s%s}\\ne\\dfrac{%s%s}{%s%s}\\)' % (d, e, B, C, A, d, d, B, A, e, e, C), '\\(%s%s\\) không song song với \\(%s%s\\) vì \\(\\dfrac{%s%s}{%s%s}\\ne\\dfrac{%s%s}{%s%s}\\)' % (d, e, B, C, A, d, d, B, A, e, e, C)),
         tx('\\(%s%s\\parallel %s%s\\) because \\(%s%s+%s%s=%s%s+%s%s\\)' % (d, e, B, C, A, d, d, B, A, e, e, C), '\\(%s%s\\parallel %s%s\\) vì \\(%s%s+%s%s=%s%s+%s%s\\)' % (d, e, B, C, A, d, d, B, A, e, e, C)),
         tx('There is not enough information to decide', 'Không đủ dữ kiện để kết luận')]
    if not ok: o[0], o[1] = o[1], o[0]
    k_ = dict(A=A, B=B, d=d, e=e, C=C, AD=AD, DB=DB, AE=AE, EC=EC, r1=fr(F(AD, DB)), r2=fr(F(AE, EC)), rel='=' if ok else '\\ne')
    t = 'Triangle \\(%(A)s%(B)s%(C)s\\) has \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\), \\(%(A)s%(d)s=%(AD)s\\), \\(%(d)s%(B)s=%(DB)s\\), \\(%(A)s%(e)s=%(AE)s\\), \\(%(e)s%(C)s=%(EC)s\\) (cm). Which conclusion is correct?'
    tv = 'Tam giác \\(%(A)s%(B)s%(C)s\\) có \\(%(d)s\\in %(A)s%(B)s\\), \\(%(e)s\\in %(A)s%(C)s\\), \\(%(A)s%(d)s=%(AD)s\\), \\(%(d)s%(B)s=%(DB)s\\), \\(%(A)s%(e)s=%(AE)s\\), \\(%(e)s%(C)s=%(EC)s\\) (cm). Kết luận nào đúng?'
    ex = '\\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=%(r1)s\\), \\(\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}=%(r2)s\\), so \\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}%(rel)s\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}\\).'
    exv = '\\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}=%(r1)s\\), \\(\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}=%(r2)s\\), nên \\(\\dfrac{%(A)s%(d)s}{%(d)s%(B)s}%(rel)s\\dfrac{%(A)s%(e)s}{%(e)s%(C)s}\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=o, ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b15_d4_river(r, lv):
    p, q, k, m = _th(r, hi=30)
    OD, DB, OE, EC = k * p * 2, k * q * 2, m * p * 2, m * q * 2
    k_ = dict(OD=OD, DB=DB, OE=OE, EC=EC)
    t = ('To measure the width \\(DB\\) of a river (\\(B\\) on the far bank, \\(D\\) on the near bank), a group marks points \\(O, D, B\\) on one line and points \\(O, E, C\\) on the near bank so that \\(DE\\parallel BC\\). '
         'They measure \\(OD=%(OD)s\\) m, \\(OE=%(OE)s\\) m, \\(EC=%(EC)s\\) m. How wide is the river?')
    tv = ('Để đo bề rộng \\(DB\\) của một con sông (\\(B\\) ở bờ bên kia, \\(D\\) ở bờ bên này), một nhóm cắm các điểm \\(O, D, B\\) thẳng hàng và các điểm \\(O, E, C\\) trên bờ bên này sao cho \\(DE\\parallel BC\\). '
          'Đo được \\(OD=%(OD)s\\) m, \\(OE=%(OE)s\\) m, \\(EC=%(EC)s\\) m. Con sông rộng bao nhiêu mét?')
    ex = 'In triangle \\(OBC\\), \\(DE\\parallel BC\\), so \\(\\dfrac{OD}{DB}=\\dfrac{OE}{EC}\\Rightarrow DB=\\dfrac{%(OD)s\\cdot %(EC)s}{%(OE)s}=%(DB)s\\) m.'
    exv = 'Trong tam giác \\(OBC\\), \\(DE\\parallel BC\\) nên \\(\\dfrac{OD}{DB}=\\dfrac{OE}{EC}\\Rightarrow DB=\\dfrac{%(OD)s\\cdot %(EC)s}{%(OE)s}=%(DB)s\\) m.'
    P = {'O': (0, 0), 'D': (1.6, 1.3), 'B': (1.6 * (p + q) / p, 1.3 * (p + q) / p), 'E': (1.9, 0), 'C': (1.9 * (p + q) / p, 0)}
    s = 4.6 / max(P['B'][0], P['C'][0]); P = {a: (x * s, y * s) for a, (x, y) in P.items()}
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, DB, [F(OE * EC, OD), EC, OD + EC - OE, DB + 4], u='m', step=2), ans=0,
                fig=QF(P, segs=[('O', 'B'), ('O', 'C'), ('D', 'E'), ('B', 'C')]), ee=E(ex, **k_), ev=V(exv, **k_))

def b15_d4_trap(r, lv):
    p, q, k, m = _th(r)
    AE, ED, BF, FC = k * p, k * q, m * p, m * q
    k_ = dict(AE=AE, ED=ED, BF=BF, FC=FC)
    t = 'Trapezoid \\(ABCD\\) has \\(AB\\parallel CD\\). A line parallel to the bases meets \\(AD\\) at \\(E\\), diagonal \\(AC\\) at \\(O\\) and \\(BC\\) at \\(F\\). Given \\(AE=%(AE)s\\) cm, \\(ED=%(ED)s\\) cm, \\(BF=%(BF)s\\) cm, find \\(FC\\).'
    tv = 'Hình thang \\(ABCD\\) có \\(AB\\parallel CD\\). Một đường thẳng song song với hai đáy cắt \\(AD\\) tại \\(E\\), đường chéo \\(AC\\) tại \\(O\\), \\(BC\\) tại \\(F\\). Biết \\(AE=%(AE)s\\) cm, \\(ED=%(ED)s\\) cm, \\(BF=%(BF)s\\) cm. Tính \\(FC\\).'
    ex = 'Triangle \\(ACD\\): \\(EO\\parallel DC\\Rightarrow \\dfrac{AE}{ED}=\\dfrac{AO}{OC}\\). Triangle \\(CAB\\): \\(OF\\parallel AB\\Rightarrow \\dfrac{AO}{OC}=\\dfrac{BF}{FC}\\). So \\(\\dfrac{AE}{ED}=\\dfrac{BF}{FC}\\), \\(FC=\\dfrac{%(ED)s\\cdot %(BF)s}{%(AE)s}=%(FC)s\\) cm.'
    exv = 'Tam giác \\(ACD\\): \\(EO\\parallel DC\\Rightarrow \\dfrac{AE}{ED}=\\dfrac{AO}{OC}\\). Tam giác \\(CAB\\): \\(OF\\parallel AB\\Rightarrow \\dfrac{AO}{OC}=\\dfrac{BF}{FC}\\). Vậy \\(\\dfrac{AE}{ED}=\\dfrac{BF}{FC}\\), \\(FC=\\dfrac{%(ED)s\\cdot %(BF)s}{%(AE)s}=%(FC)s\\) cm.'
    t_ = F(p, p + q); Dp, Cp, Bp, Ap = (0, 0), (4.8, 0), (3.6, 2.4), (1.0, 2.4)
    P = {'A': Ap, 'B': Bp, 'C': Cp, 'D': Dp, 'E': lerp(Ap, Dp, t_), 'F': lerp(Bp, Cp, t_), 'O': lerp(Ap, Cp, t_)}
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, FC, [F(AE * BF, ED), BF + ED - AE, ED, FC + m]), ans=0,
                fig=QF(P, segs=[('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A'), ('E', 'F')], dash=[('A', 'C')]), ee=E(ex, **k_), ev=V(exv, **k_))

def b15_d4_roof(r, lv):
    p, q, k, m = _th(r, hi=14)
    AD, DB, AE, EC = F(k * p, 2), F(k * q, 2), F(m * p, 2), F(m * q, 2)
    k_ = dict(AD=AD, DB=DB, AE=AE, EC=EC, AC=AE + EC)
    t = 'The frame of a roof is triangle \\(ABC\\) (apex \\(A\\)) with a crossbeam \\(DE\\parallel BC\\), \\(D\\in AB\\), \\(E\\in AC\\). Given \\(AD=%(AD)s\\) m, \\(DB=%(DB)s\\) m, \\(AE=%(AE)s\\) m, how long is the rafter \\(AC\\)?'
    tv = 'Khung một mái nhà là tam giác \\(ABC\\) (đỉnh \\(A\\)) có thanh giằng ngang \\(DE\\parallel BC\\), \\(D\\in AB\\), \\(E\\in AC\\). Biết \\(AD=%(AD)s\\) m, \\(DB=%(DB)s\\) m, \\(AE=%(AE)s\\) m. Thanh kèo \\(AC\\) dài bao nhiêu mét?'
    ex = '\\(EC=\\dfrac{DB\\cdot AE}{AD}=%(EC)s\\) m, so \\(AC=%(AE)s+%(EC)s=%(AC)s\\) m.'
    exv = '\\(EC=\\dfrac{DB\\cdot AE}{AD}=%(EC)s\\) m, nên \\(AC=%(AE)s+%(EC)s=%(AC)s\\) m.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, AE + EC, [AE + F(AD * AE, DB), AD + DB, AE + DB, AE + EC + 1], u='m', step=F(1, 2)), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

L15_GROUPS = [[('mcq', b15_ratio), ('mcq', b15_find), ('mcq', b15_prop)], [('tf', b15_tf_stmt), ('tf', b15_tf_conv)], [('short', b15_short_x), ('short', b15_short_ac)],
              [('mcq', b15_d1_def), ('mcq', b15_d1_stmt), ('mcq', b15_d1_ratio)], [('mcq', b15_d2_write), ('mcq', b15_d2_conv), ('mcq', b15_d2_fourth)],
              [('mcq', b15_d3_len), ('mcq', b15_d3_x), ('mcq', b15_d3_par)], [('mcq', b15_d4_river), ('mcq', b15_d4_trap), ('mcq', b15_d4_roof)]]

# =====================================================================================================
# BÀI 16. ĐƯỜNG TRUNG BÌNH CỦA TAM GIÁC   (tam giác n; M trung điểm n0n1, N trung điểm n0n2)
# =====================================================================================================
def midfig(r, n, m1, m2, m3=None):
    A, B, C = tri(r); P = {n[0]: A, n[1]: B, n[2]: C, m1: lerp(A, B, .5), m2: lerp(A, C, .5)}
    segs = [(n[0], n[1]), (n[1], n[2]), (n[2], n[0]), (m1, m2)]
    if m3: P[m3] = lerp(B, C, .5); segs += [(m1, m3), (m2, m3)]
    return QF(P, segs=segs)

def b16_len(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; a = r.randint(5, 30)
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, a=a, h=F(a, 2))
    t = 'In triangle \\(%(n)s\\), \\(%(m1)s\\) and \\(%(m2)s\\) are the midpoints of \\(%(A)s%(B)s\\) and \\(%(A)s%(C)s\\). Given \\(%(B)s%(C)s=%(a)s\\) cm, find \\(%(m1)s%(m2)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(m1)s\\), \\(%(m2)s\\) lần lượt là trung điểm của \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\). Biết \\(%(B)s%(C)s=%(a)s\\) cm. Tính \\(%(m1)s%(m2)s\\).'
    ex = '\\(%(m1)s%(m2)s\\) is a midsegment: \\(%(m1)s%(m2)s=\\dfrac{1}{2}%(B)s%(C)s=%(h)s\\) cm.'
    exv = '\\(%(m1)s%(m2)s\\) là đường trung bình: \\(%(m1)s%(m2)s=\\dfrac{1}{2}%(B)s%(C)s=%(h)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, F(a, 2), [2 * a, a, F(a, 4), F(a, 3)]), ans=0, fig=midfig(r, n, m1, m2), ee=E(ex, **k_), ev=V(exv, **k_))

def b16_rev(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; m = F(r.randint(5, 36), 2)
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, m=m, a=2 * m)
    t = 'In triangle \\(%(n)s\\), the midsegment \\(%(m1)s%(m2)s\\) joins the midpoints of \\(%(A)s%(B)s\\) and \\(%(A)s%(C)s\\), and \\(%(m1)s%(m2)s=%(m)s\\) cm. Find \\(%(B)s%(C)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có đường trung bình \\(%(m1)s%(m2)s\\) nối trung điểm của \\(%(A)s%(B)s\\) và \\(%(A)s%(C)s\\), \\(%(m1)s%(m2)s=%(m)s\\) cm. Tính \\(%(B)s%(C)s\\).'
    ex = '\\(%(B)s%(C)s=2\\cdot %(m1)s%(m2)s=%(a)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, 2 * m, [m, m / 2, 4 * m, m + 2]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

def b16_par(r, lv):
    n, m1, m2 = _names(r); A, B, C = n
    good = '%s%s\\parallel %s%s' % (m1, m2, B, C)
    bads = ['%s%s\\parallel %s%s' % (m1, m2, A, B), '%s%s=%s%s' % (m1, m2, B, C), '%s%s=2%s%s' % (m1, m2, B, C), '%s%s\\perp %s%s' % (m1, m2, B, C)]
    return dict(en='In triangle \\(%s\\), \\(%s\\) and \\(%s\\) are the midpoints of \\(%s%s\\) and \\(%s%s\\). Which statement is correct?' % (n, m1, m2, A, B, A, C),
                vi='Tam giác \\(%s\\) có \\(%s\\), \\(%s\\) lần lượt là trung điểm của \\(%s%s\\), \\(%s%s\\). Khẳng định nào đúng?' % (n, m1, m2, A, B, A, C),
                opts=[good] + r.sample(bads, 3), ans=0, fig=midfig(r, n, m1, m2),
                ee='A midsegment is parallel to the third side and half as long: \\(%s\\), \\(%s%s=\\dfrac{1}{2}%s%s\\).' % (good, m1, m2, B, C),
                ev='Đường trung bình song song với cạnh thứ ba và bằng nửa cạnh ấy: \\(%s\\), \\(%s%s=\\dfrac{1}{2}%s%s\\).' % (good, m1, m2, B, C))

MID_TF = [('The midsegment of a triangle is parallel to the third side and half as long as it.', 'Đường trung bình của tam giác thì song song với cạnh thứ ba và bằng nửa cạnh ấy.', True),
          ('Every triangle has exactly three midsegments.', 'Mỗi tam giác có đúng ba đường trung bình.', True),
          ('The line through the midpoint of one side of a triangle, parallel to a second side, passes through the midpoint of the third side.', 'Đường thẳng đi qua trung điểm một cạnh của tam giác và song song với cạnh thứ hai thì đi qua trung điểm của cạnh thứ ba.', True),
          ('A segment joining a vertex of a triangle to the midpoint of the opposite side is a midsegment.', 'Đoạn thẳng nối một đỉnh của tam giác với trung điểm cạnh đối diện là đường trung bình.', False),
          ('A midsegment of a triangle is twice as long as the side parallel to it.', 'Đường trung bình của tam giác dài gấp đôi cạnh song song với nó.', False),
          ('A midsegment of a triangle is always perpendicular to the third side.', 'Đường trung bình của tam giác luôn vuông góc với cạnh thứ ba.', False)]

def b16_tf_prop(r, lv):
    g = PICK(r, MID_TF)
    return dict(en=g[0], vi=g[1], ans=g[2], ee='A midsegment joins the midpoints of two sides; it is parallel to the third side and half as long.',
                ev='Đường trung bình nối trung điểm hai cạnh; nó song song với cạnh thứ ba và bằng nửa cạnh ấy.')

def b16_tf_num(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; a = r.randint(6, 30); ok = r.random() < .5
    claim = F(a, 2) if ok else PICK(r, [F(2 * a), F(a), F(a, 4)])
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, a=a, c=claim, h=F(a, 2))
    t = 'In triangle \\(%(n)s\\), \\(%(m1)s\\), \\(%(m2)s\\) are the midpoints of \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\) and \\(%(B)s%(C)s=%(a)s\\) cm. Then \\(%(m1)s%(m2)s=%(c)s\\) cm.'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(m1)s\\), \\(%(m2)s\\) lần lượt là trung điểm của \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\) và \\(%(B)s%(C)s=%(a)s\\) cm. Khi đó \\(%(m1)s%(m2)s=%(c)s\\) cm.'
    ex = '\\(%(m1)s%(m2)s=\\dfrac{1}{2}%(B)s%(C)s=%(h)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), ans=ok, ee=E(ex, **k_), ev=V(ex, **k_))

def lin(p, q):
    """p x + q (q có thể âm)."""
    s = ('%dx' % p) if p != 1 else 'x'
    return s if q == 0 else s + ('+%d' % q if q > 0 else '-%d' % -q)

def _x16(r):
    while True:
        x, u, v = r.randint(2, 9), r.randint(1, 3), r.randint(1, 8)
        p = 2 * u + r.choice([1, 2, 3, -1]); q = 2 * (u * x + v) - p * x
        if p > 0 and p != 2 * u and abs(q) <= 30 and q != 0: return x, u, v, p, q

def b16_short_x(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; x, u, v, p, q = _x16(r)
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, x=x, MN=lin(u, v), BC=lin(p, q), lhs=lin(2 * u, 2 * v))
    t = 'In triangle \\(%(n)s\\), \\(%(m1)s\\) and \\(%(m2)s\\) are the midpoints of \\(%(A)s%(B)s\\) and \\(%(A)s%(C)s\\). Given \\(%(m1)s%(m2)s=%(MN)s\\) and \\(%(B)s%(C)s=%(BC)s\\) (cm), find \\(x\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(m1)s\\), \\(%(m2)s\\) lần lượt là trung điểm của \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\). Biết \\(%(m1)s%(m2)s=%(MN)s\\), \\(%(B)s%(C)s=%(BC)s\\) (cm). Tìm \\(x\\).'
    ex = '\\(%(B)s%(C)s=2\\cdot %(m1)s%(m2)s\\Rightarrow %(BC)s=%(lhs)s\\Rightarrow x=%(x)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), key=str(x), ee=E(ex, **k_), ev=V(ex, **k_))

def _sides(r, lo=4, hi=20):
    while True:
        a, b, c = r.randint(lo, hi), r.randint(lo, hi), r.randint(lo, hi)
        if a < b + c and b < a + c and c < a + b and len({a, b, c}) == 3: return a, b, c

def b16_short_per(r, lv):
    n = PICK(r, TRI); A, B, C = n; a, b, c = _sides(r)
    k_ = dict(n=n, A=A, B=B, C=C, a=a, b=b, c=c, s=a + b + c, h=F(a + b + c, 2))
    t = 'Triangle \\(%(n)s\\) has sides \\(%(A)s%(B)s=%(c)s\\) cm, \\(%(B)s%(C)s=%(a)s\\) cm, \\(%(C)s%(A)s=%(b)s\\) cm. Find the perimeter (in cm) of the triangle whose vertices are the midpoints of the three sides.'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(c)s\\) cm, \\(%(B)s%(C)s=%(a)s\\) cm, \\(%(C)s%(A)s=%(b)s\\) cm. Tính chu vi (theo cm) của tam giác có ba đỉnh là trung điểm của ba cạnh.'
    ex = 'Each side of the new triangle is a midsegment, half of a side: perimeter \\(=\\dfrac{%(s)s}{2}=%(h)s\\).'
    exv = 'Mỗi cạnh của tam giác mới là một đường trung bình, bằng nửa một cạnh: chu vi \\(=\\dfrac{%(s)s}{2}=%(h)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), key=num(F(a + b + c, 2)), ee=E(ex, **k_), ev=V(exv, **k_))

MID_DEF = [('the midpoints of two sides', 'trung điểm của hai cạnh'), ('a vertex and the midpoint of the opposite side', 'một đỉnh với trung điểm của cạnh đối diện'),
           ('two vertices of the triangle', 'hai đỉnh của tam giác'), ('the midpoint of a side and the foot of an altitude', 'trung điểm một cạnh với chân một đường cao')]

def b16_d1_def(r, lv):
    Q = PICK(r, [('A midsegment of a triangle is a segment joining…', 'Đường trung bình của tam giác là đoạn thẳng nối'),
                 ('Complete the definition: a midsegment (midline) of a triangle connects…', 'Hoàn thành định nghĩa: đường trung bình của tam giác là đoạn thẳng nối'),
                 ('Segment \\(MN\\) is a midsegment of triangle \\(ABC\\). This means \\(MN\\) joins…', 'Đoạn thẳng \\(MN\\) là đường trung bình của tam giác \\(ABC\\), nghĩa là \\(MN\\) nối')])
    return dict(en=Q[0], vi=Q[1], opts=[tx(a, b) for a, b in MID_DEF], ans=0, ee='Definition of a midsegment.', ev='Định nghĩa đường trung bình của tam giác.')

def b16_d1_which(r, lv):
    n = PICK(r, TRI); A, B, C = n; m, nn, p = two(n, 3)
    k = r.randrange(3)
    good = ['%s%s' % (m, nn), '%s%s' % (nn, p), '%s%s' % (p, m)][k]; side = ['%s%s' % (A, B), '%s%s' % (B, C), '%s%s' % (C, A)][k]
    opts = ['%s%s' % (m, nn), '%s%s' % (nn, p), '%s%s' % (p, m)]; opts.remove(good); opts = [good] + opts + ['%s%s' % ([C, A, B][k], [p, m, nn][k])]
    P = {}; Aa, Bb, Cc = tri(r); P = {A: Aa, B: Bb, C: Cc, m: lerp(Bb, Cc, .5), nn: lerp(Cc, Aa, .5), p: lerp(Aa, Bb, .5)}
    fig = QF(P, segs=[(A, B), (B, C), (C, A), (m, nn), (nn, p), (p, m)])
    return dict(en='In triangle \\(%s\\), \\(%s\\), \\(%s\\), \\(%s\\) are the midpoints of \\(%s%s\\), \\(%s%s\\), \\(%s%s\\). Which segment is parallel to \\(%s\\)?' % (n, m, nn, p, B, C, C, A, A, B, side),
                vi='Tam giác \\(%s\\) có \\(%s\\), \\(%s\\), \\(%s\\) lần lượt là trung điểm của \\(%s%s\\), \\(%s%s\\), \\(%s%s\\). Đoạn thẳng nào song song với \\(%s\\)?' % (n, m, nn, p, B, C, C, A, A, B, side),
                opts=opts, ans=0, fig=fig,
                ee='The midsegment parallel to \\(%s\\) joins the midpoints of the other two sides: \\(%s\\).' % (side, good), ev='Đường trung bình song song với \\(%s\\) nối trung điểm hai cạnh còn lại: \\(%s\\).' % (side, good))

def b16_d1_thm(r, lv):
    n, m1, m2 = _names(r); A, B, C = n
    g = '%s%s\\parallel %s%s,\\ %s%s=\\dfrac{1}{2}%s%s' % (m1, m2, B, C, m1, m2, B, C)
    bads = ['%s%s\\parallel %s%s,\\ %s%s=%s%s' % (m1, m2, B, C, m1, m2, B, C), '%s%s\\perp %s%s,\\ %s%s=\\dfrac{1}{2}%s%s' % (m1, m2, B, C, m1, m2, B, C), '%s%s\\parallel %s%s,\\ %s%s=2%s%s' % (m1, m2, B, C, m1, m2, B, C)]
    return dict(en='By the Triangle Midsegment Theorem, if \\(%s\\), \\(%s\\) are the midpoints of \\(%s%s\\), \\(%s%s\\), then' % (m1, m2, A, B, A, C),
                vi='Theo định lí đường trung bình, nếu \\(%s\\), \\(%s\\) là trung điểm của \\(%s%s\\), \\(%s%s\\) thì' % (m1, m2, A, B, A, C),
                opts=[g] + bads, ans=0, ee='\\(%s\\).' % g, ev='\\(%s\\).' % g)

def b16_d2_side(r, lv):
    n = PICK(r, TRI); A, B, C = n; m, nn, p = two(n, 3); a, b, c = _sides(r, 6, 24)
    k = r.randrange(3)
    seg = ['%s%s' % (m, nn), '%s%s' % (nn, p), '%s%s' % (p, m)][k]; par_ = ['%s%s' % (A, B), '%s%s' % (B, C), '%s%s' % (C, A)][k]; val = [c, a, b][k]
    k_ = dict(n=n, A=A, B=B, C=C, m=m, nn=nn, p=p, a=a, b=b, c=c, seg=seg, par=par_, v=val, h=F(val, 2))
    t = 'Triangle \\(%(n)s\\) has \\(%(A)s%(B)s=%(c)s\\) cm, \\(%(B)s%(C)s=%(a)s\\) cm, \\(%(C)s%(A)s=%(b)s\\) cm; \\(%(m)s\\), \\(%(nn)s\\), \\(%(p)s\\) are the midpoints of \\(%(B)s%(C)s\\), \\(%(C)s%(A)s\\), \\(%(A)s%(B)s\\). Find \\(%(seg)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(c)s\\) cm, \\(%(B)s%(C)s=%(a)s\\) cm, \\(%(C)s%(A)s=%(b)s\\) cm; \\(%(m)s\\), \\(%(nn)s\\), \\(%(p)s\\) lần lượt là trung điểm của \\(%(B)s%(C)s\\), \\(%(C)s%(A)s\\), \\(%(A)s%(B)s\\). Tính \\(%(seg)s\\).'
    ex = '\\(%(seg)s\\) is the midsegment parallel to \\(%(par)s\\): \\(%(seg)s=\\dfrac{%(v)s}{2}=%(h)s\\) cm.'
    exv = '\\(%(seg)s\\) là đường trung bình song song với \\(%(par)s\\): \\(%(seg)s=\\dfrac{%(v)s}{2}=%(h)s\\) cm.'
    others = [x for x in (a, b, c) if x != val]
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, F(val, 2), [F(others[0], 2), F(others[1], 2), val]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b16_d2_mid(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; c = r.randint(6, 30)
    q = r.choice(['AN', 'NC'])
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, c=c, h=F(c, 2), s=(A + m2) if q == 'AN' else (m2 + C))
    t = 'In triangle \\(%(n)s\\), \\(%(m1)s\\) is the midpoint of \\(%(A)s%(B)s\\). The line through \\(%(m1)s\\) parallel to \\(%(B)s%(C)s\\) meets \\(%(A)s%(C)s\\) at \\(%(m2)s\\). Given \\(%(A)s%(C)s=%(c)s\\) cm, find \\(%(s)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(m1)s\\) là trung điểm của \\(%(A)s%(B)s\\). Đường thẳng qua \\(%(m1)s\\) song song với \\(%(B)s%(C)s\\) cắt \\(%(A)s%(C)s\\) tại \\(%(m2)s\\). Biết \\(%(A)s%(C)s=%(c)s\\) cm. Tính \\(%(s)s\\).'
    ex = '\\(%(m2)s\\) is the midpoint of \\(%(A)s%(C)s\\), so \\(%(s)s=\\dfrac{%(c)s}{2}=%(h)s\\) cm.'
    exv = '\\(%(m2)s\\) là trung điểm của \\(%(A)s%(C)s\\), nên \\(%(s)s=\\dfrac{%(c)s}{2}=%(h)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, F(c, 2), [c, F(c, 3), 2 * c, F(c, 4)]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b16_d2_ang(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; b = r.randrange(40, 86, 1)
    q = r.choice(['same', 'supp'])
    ang = hat(A + m1 + m2) if q == 'same' else hat(B + m1 + m2); good = b if q == 'same' else 180 - b
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, b=b, ang=ang, g=good)
    t = 'In triangle \\(%(n)s\\), \\(%(m1)s\\), \\(%(m2)s\\) are the midpoints of \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\) and \\(\\widehat{%(A)s%(B)s%(C)s}=%(b)s^\\circ\\). Find \\(%(ang)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(m1)s\\), \\(%(m2)s\\) lần lượt là trung điểm của \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\) và \\(\\widehat{%(A)s%(B)s%(C)s}=%(b)s^\\circ\\). Tính \\(%(ang)s\\).'
    if q == 'same':
        ex, exv = '\\(%(m1)s%(m2)s\\parallel %(B)s%(C)s\\), so \\(%(ang)s=\\widehat{%(A)s%(B)s%(C)s}=%(g)s^\\circ\\) (corresponding angles).', '\\(%(m1)s%(m2)s\\parallel %(B)s%(C)s\\) nên \\(%(ang)s=\\widehat{%(A)s%(B)s%(C)s}=%(g)s^\\circ\\) (hai góc đồng vị).'
    else:
        ex, exv = '\\(%(m1)s%(m2)s\\parallel %(B)s%(C)s\\), so \\(%(ang)s=180^\\circ-%(b)s^\\circ=%(g)s^\\circ\\) (co-interior angles).', '\\(%(m1)s%(m2)s\\parallel %(B)s%(C)s\\) nên \\(%(ang)s=180^\\circ-%(b)s^\\circ=%(g)s^\\circ\\) (hai góc trong cùng phía).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=dopt(r, good, [180 - good, 90 - b // 2 if b < 90 else b - 30, 2 * b if 2 * b < 180 else b - 20]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b16_d3_x(r, lv):
    n, m1, m2 = _names(r); A, B, C = n; x, u, v, p, q = _x16(r); MN = u * x + v
    k_ = dict(n=n, A=A, B=B, C=C, m1=m1, m2=m2, x=x, MNe=lin(u, v), BCe=lin(p, q), MN=MN, BC=2 * MN, lhs=lin(2 * u, 2 * v))
    t = 'In triangle \\(%(n)s\\), \\(%(m1)s\\), \\(%(m2)s\\) are the midpoints of \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\); \\(%(m1)s%(m2)s=%(MNe)s\\) and \\(%(B)s%(C)s=%(BCe)s\\) (cm). Find \\(%(B)s%(C)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(m1)s\\), \\(%(m2)s\\) lần lượt là trung điểm của \\(%(A)s%(B)s\\), \\(%(A)s%(C)s\\); \\(%(m1)s%(m2)s=%(MNe)s\\), \\(%(B)s%(C)s=%(BCe)s\\) (cm). Tính \\(%(B)s%(C)s\\).'
    ex = '\\(%(BCe)s=2(%(MNe)s)\\Rightarrow x=%(x)s\\), so \\(%(B)s%(C)s=%(BC)s\\) cm.'
    exv = '\\(%(BCe)s=2(%(MNe)s)\\Rightarrow x=%(x)s\\), nên \\(%(B)s%(C)s=%(BC)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, 2 * MN, [MN, x, p * x, 2 * MN + 2]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

QT = dict(para=('a parallelogram', 'hình bình hành'), rect=('a rectangle', 'hình chữ nhật'), rhom=('a rhombus', 'hình thoi'), sq=('a square', 'hình vuông'), itrap=('an isosceles trapezoid', 'hình thang cân'))

def b16_d3_quad(r, lv):
    k = r.choice(['para', 'rect', 'rhom'])
    if k == 'para': cond_e, cond_v = 'a triangle', 'một tam giác'
    elif k == 'rect': cond_e, cond_v = 'a triangle with \\(\\widehat{B}=90^\\circ\\) and \\(AB\\ne BC\\)', 'một tam giác có \\(\\widehat{B}=90^\\circ\\) và \\(AB\\ne BC\\)'
    else: cond_e, cond_v = 'a triangle with \\(AB=BC\\) and \\(\\widehat{B}\\ne 90^\\circ\\)', 'một tam giác có \\(AB=BC\\) và \\(\\widehat{B}\\ne 90^\\circ\\)'
    others = {'para': ['rect', 'rhom', 'itrap'], 'rect': ['rhom', 'sq', 'itrap'], 'rhom': ['rect', 'sq', 'itrap']}[k]
    why = {'para': ('\\(MN\\parallel BP\\) and \\(NP\\parallel BM\\) (midsegments), so \\(BMNP\\) is a parallelogram.', '\\(MN\\parallel BP\\), \\(NP\\parallel BM\\) (đường trung bình) nên \\(BMNP\\) là hình bình hành.'),
           'rect': ('\\(BMNP\\) is a parallelogram (midsegments) with a right angle at \\(B\\), so it is a rectangle; \\(BM\\ne BP\\), so not a square.', '\\(BMNP\\) là hình bình hành (đường trung bình) có góc vuông tại \\(B\\) nên là hình chữ nhật; \\(BM\\ne BP\\) nên không là hình vuông.'),
           'rhom': ('\\(BMNP\\) is a parallelogram (midsegments) with \\(BM=\\dfrac{AB}{2}=\\dfrac{BC}{2}=BP\\), so it is a rhombus; \\(\\widehat{B}\\ne 90^\\circ\\), so not a square.', '\\(BMNP\\) là hình bình hành (đường trung bình) có \\(BM=\\dfrac{AB}{2}=\\dfrac{BC}{2}=BP\\) nên là hình thoi; \\(\\widehat{B}\\ne 90^\\circ\\) nên không là hình vuông.')}[k]
    return dict(en='\\(ABC\\) is %s. \\(M\\), \\(N\\), \\(P\\) are the midpoints of \\(AB\\), \\(AC\\), \\(BC\\). Quadrilateral \\(BMNP\\) is most precisely…' % cond_e,
                vi='Cho \\(ABC\\) là %s; \\(M\\), \\(N\\), \\(P\\) lần lượt là trung điểm của \\(AB\\), \\(AC\\), \\(BC\\). Tứ giác \\(BMNP\\) là' % cond_v,
                opts=[tx(*QT[k])] + [tx(*QT[o]) for o in others], ans=0, ee=why[0], ev=why[1])

def b16_d3_per(r, lv):
    a, b, c = _sides(r, 6, 24)       # BC = a, CA = b, AB = c
    k_ = dict(a=a, b=b, c=c, s=a + c)
    t = 'Triangle \\(ABC\\) has \\(AB=%(c)s\\) cm, \\(BC=%(a)s\\) cm, \\(CA=%(b)s\\) cm. \\(M\\), \\(N\\), \\(P\\) are the midpoints of \\(AB\\), \\(AC\\), \\(BC\\). Find the perimeter of \\(BMNP\\).'
    tv = 'Tam giác \\(ABC\\) có \\(AB=%(c)s\\) cm, \\(BC=%(a)s\\) cm, \\(CA=%(b)s\\) cm; \\(M\\), \\(N\\), \\(P\\) lần lượt là trung điểm của \\(AB\\), \\(AC\\), \\(BC\\). Tính chu vi tứ giác \\(BMNP\\).'
    ex = '\\(BM=NP=\\dfrac{AB}{2}\\), \\(BP=MN=\\dfrac{BC}{2}\\), so the perimeter is \\(AB+BC=%(c)s+%(a)s=%(s)s\\) cm.'
    exv = '\\(BM=NP=\\dfrac{AB}{2}\\), \\(BP=MN=\\dfrac{BC}{2}\\), nên chu vi bằng \\(AB+BC=%(c)s+%(a)s=%(s)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, a + c, [F(a + c, 2), F(a + b + c, 2), a + b + c, 2 * (a + c)]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b16_d4_lake(r, lv):
    m = r.randint(18, 95); obj = PICK(r, [('a lake', 'một hồ nước'), ('a pond', 'một cái ao'), ('a hill', 'một quả đồi'), ('a building', 'một tòa nhà')])
    k_ = dict(m=m, d=2 * m, o=obj[0], ov=obj[1])
    t = 'Points \\(P\\) and \\(Q\\) are on opposite sides of %(o)s, so \\(PQ\\) cannot be measured directly. From a point \\(O\\), a surveyor marks the midpoints \\(M\\) of \\(OP\\) and \\(N\\) of \\(OQ\\), and measures \\(MN=%(m)s\\) m. Find \\(PQ\\).'
    tv = 'Hai điểm \\(P\\), \\(Q\\) ở hai phía của %(ov)s nên không đo trực tiếp được \\(PQ\\). Từ một điểm \\(O\\), người ta xác định trung điểm \\(M\\) của \\(OP\\), \\(N\\) của \\(OQ\\) và đo được \\(MN=%(m)s\\) m. Tính \\(PQ\\).'
    ex = '\\(MN\\) is a midsegment of triangle \\(OPQ\\): \\(PQ=2MN=%(d)s\\) m.'
    exv = '\\(MN\\) là đường trung bình của tam giác \\(OPQ\\): \\(PQ=2MN=%(d)s\\) m.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, 2 * m, [m, F(m, 2), 3 * m, 4 * m], u='m'), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b16_d4_varignon(r, lv):
    d1, d2 = r.sample(range(6, 31), 2)
    k_ = dict(d1=d1, d2=d2, s=d1 + d2)
    t = 'Quadrilateral \\(ABCD\\) has diagonals \\(AC=%(d1)s\\) cm and \\(BD=%(d2)s\\) cm. \\(E\\), \\(F\\), \\(G\\), \\(H\\) are the midpoints of \\(AB\\), \\(BC\\), \\(CD\\), \\(DA\\). Find the perimeter of \\(EFGH\\).'
    tv = 'Tứ giác \\(ABCD\\) có hai đường chéo \\(AC=%(d1)s\\) cm, \\(BD=%(d2)s\\) cm; \\(E\\), \\(F\\), \\(G\\), \\(H\\) lần lượt là trung điểm của \\(AB\\), \\(BC\\), \\(CD\\), \\(DA\\). Tính chu vi tứ giác \\(EFGH\\).'
    ex = '\\(EF=GH=\\dfrac{AC}{2}\\) (triangles \\(ABC\\), \\(ADC\\)), \\(FG=EH=\\dfrac{BD}{2}\\) (triangles \\(BCD\\), \\(BAD\\)); perimeter \\(=AC+BD=%(s)s\\) cm.'
    exv = '\\(EF=GH=\\dfrac{AC}{2}\\) (tam giác \\(ABC\\), \\(ADC\\)), \\(FG=EH=\\dfrac{BD}{2}\\) (tam giác \\(BCD\\), \\(BAD\\)); chu vi \\(=AC+BD=%(s)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, d1 + d2, [F(d1 + d2, 2), 2 * (d1 + d2), d1 * 2, d2 * 2]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b16_d4_quarter(r, lv):
    a = 4 * r.randint(2, 9) + r.choice([0, 2])
    k_ = dict(a=a, h=F(a, 2), q=F(a, 4))
    t = 'In triangle \\(ABC\\), \\(BC=%(a)s\\) cm. \\(M\\), \\(N\\) are the midpoints of \\(AB\\), \\(AC\\); then \\(P\\), \\(Q\\) are the midpoints of \\(AM\\), \\(AN\\). Find \\(PQ\\).'
    tv = 'Tam giác \\(ABC\\) có \\(BC=%(a)s\\) cm; \\(M\\), \\(N\\) là trung điểm của \\(AB\\), \\(AC\\); \\(P\\), \\(Q\\) là trung điểm của \\(AM\\), \\(AN\\). Tính \\(PQ\\).'
    ex = '\\(MN=\\dfrac{BC}{2}=%(h)s\\) cm (triangle \\(ABC\\)); \\(PQ=\\dfrac{MN}{2}=%(q)s\\) cm (triangle \\(AMN\\)).'
    exv = '\\(MN=\\dfrac{BC}{2}=%(h)s\\) cm (tam giác \\(ABC\\)); \\(PQ=\\dfrac{MN}{2}=%(q)s\\) cm (tam giác \\(AMN\\)).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, F(a, 4), [F(a, 2), F(a, 8), F(a, 3), a]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

L16_GROUPS = [[('mcq', b16_len), ('mcq', b16_rev), ('mcq', b16_par)], [('tf', b16_tf_prop), ('tf', b16_tf_num)], [('short', b16_short_x), ('short', b16_short_per)],
              [('mcq', b16_d1_def), ('mcq', b16_d1_which), ('mcq', b16_d1_thm)], [('mcq', b16_d2_side), ('mcq', b16_d2_mid), ('mcq', b16_d2_ang)],
              [('mcq', b16_d3_x), ('mcq', b16_d3_quad), ('mcq', b16_d3_per)], [('mcq', b16_d4_lake), ('mcq', b16_d4_varignon), ('mcq', b16_d4_quarter)]]

# =====================================================================================================
# BÀI 17. TÍNH CHẤT ĐƯỜNG PHÂN GIÁC CỦA TAM GIÁC   (tam giác n, phân giác n0D, D ∈ n1n2; c = n0n1, b = n0n2)
# =====================================================================================================
def _bis(r, hi=24):
    """AB = p k, AC = q k, DB = p s, DC = q s; tam giác tồn tại: s < k và |p − q| k < (p + q) s."""
    while True:
        p, q = coprime(r, 1, 5); k = r.randint(2, 8); s = r.randint(1, k - 1)
        if max(p, q) * k <= hi and abs(p - q) * k < (p + q) * s and min(p, q) * s >= 2: return p, q, k, s

def _nb(r):
    n = PICK(r, TRI); d = two(n, 1)[0]; return n, d

def b17_prop(r, lv):
    n, d = _nb(r); A, B, C = n
    good = df(A + B, A + C); bads = [df(A + C, A + B), df(A + d, A + C), df(A + B, B + C)]
    p, q, k, s = _bis(r)
    return dict(en='In triangle \\(%s\\), \\(%s%s\\) is the bisector of \\(\\widehat{%s%s%s}\\) (\\(%s\\in %s%s\\)). Then \\(%s=\\ldots\\)' % (n, A, d, B, A, C, d, B, C, df(d + B, d + C)),
                vi='Tam giác \\(%s\\) có \\(%s%s\\) là đường phân giác của \\(\\widehat{%s%s%s}\\) (\\(%s\\in %s%s\\)). Khi đó \\(%s=\\ldots\\)' % (n, A, d, B, A, C, d, B, C, df(d + B, d + C)),
                opts=[good] + bads, ans=0, fig=bisfig(r, n, d, p * k, q * k, (p + q) * s),
                ee='The bisector divides the opposite side in the ratio of the adjacent sides: \\(%s=%s\\).' % (df(d + B, d + C), good),
                ev='Đường phân giác chia cạnh đối diện thành hai đoạn tỉ lệ với hai cạnh kề: \\(%s=%s\\).' % (df(d + B, d + C), good))

def b17_ratio(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=p * k, AC=q * k, g=fr(F(p, q)))
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm and \\(%(A)s%(d)s\\) is the bisector of angle \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)). Find \\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(A)s%(d)s\\) là đường phân giác của góc \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)). Tính \\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}\\).'
    ex = '\\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}=\\dfrac{%(AB)s}{%(AC)s}=%(g)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=fopt(r, F(p, q), [F(q, p), F(p, p + q), F(q, p + q)]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

def b17_len(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    AB, AC, DB, DC = p * k, q * k, p * s, q * s
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, DB=DB, DC=DC)
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(d)s\\) bisects \\(\\widehat{%(B)s%(A)s%(C)s}\\), \\(%(d)s\\in %(B)s%(C)s\\). Given \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm, find \\(%(d)s%(C)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(d)s\\) là đường phân giác của \\(\\widehat{%(B)s%(A)s%(C)s}\\), \\(%(d)s\\in %(B)s%(C)s\\). Biết \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm. Tính \\(%(d)s%(C)s\\).'
    ex = '\\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}\\Rightarrow %(d)s%(C)s=\\dfrac{%(DB)s\\cdot %(AC)s}{%(AB)s}=%(DC)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, DC, [F(DB * AB, AC), DB, AC - AB + DB, DC + s]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

BIS_TF = [('\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}', True), ('\\dfrac{%(d)s%(B)s}{%(A)s%(B)s}=\\dfrac{%(d)s%(C)s}{%(A)s%(C)s}', True),
          ('%(d)s%(B)s\\cdot %(A)s%(C)s=%(d)s%(C)s\\cdot %(A)s%(B)s', True), ('\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(C)s}{%(A)s%(B)s}', False),
          ('%(d)s%(B)s\\cdot %(A)s%(B)s=%(d)s%(C)s\\cdot %(A)s%(C)s', False), ('\\dfrac{%(d)s%(B)s}{%(B)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}', False)]

def b17_tf_stmt(r, lv):
    n, d = _nb(r); A, B, C = n; f, ok = PICK(r, BIS_TF)
    k_ = dict(n=n, A=A, B=B, C=C, d=d); s = f % k_
    return dict(en='In triangle \\(%s\\), \\(%s%s\\) is the bisector of angle \\(%s\\) (\\(%s\\in %s%s\\)). Then \\(%s\\).' % (n, A, d, A, d, B, C, s),
                vi='Tam giác \\(%s\\) có \\(%s%s\\) là đường phân giác của góc \\(%s\\) (\\(%s\\in %s%s\\)). Khi đó \\(%s\\).' % (n, A, d, A, d, B, C, s), ans=ok,
                ee=('Property: \\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}\\), equivalently \\(%(d)s%(B)s\\cdot %(A)s%(C)s=%(d)s%(C)s\\cdot %(A)s%(B)s\\).') % k_,
                ev=('Tính chất: \\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}\\), tương đương \\(%(d)s%(B)s\\cdot %(A)s%(C)s=%(d)s%(C)s\\cdot %(A)s%(B)s\\).') % k_)

def b17_tf_num(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r); ok = r.random() < .5
    AB, AC, DB, DC = p * k, q * k, p * s, q * s
    claim = DC if ok else PICK(r, [F(DB * AB, AC), DC + 1, DB])
    if claim == DC: ok = True
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, DB=DB, DC=DC, c=claim)
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(d)s\\) bisects angle \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm. Then \\(%(d)s%(C)s=%(c)s\\) cm.'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(d)s\\) là đường phân giác của góc \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm. Khi đó \\(%(d)s%(C)s=%(c)s\\) cm.'
    ex = '\\(%(d)s%(C)s=\\dfrac{%(d)s%(B)s\\cdot %(A)s%(C)s}{%(A)s%(B)s}=\\dfrac{%(DB)s\\cdot %(AC)s}{%(AB)s}=%(DC)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), ans=ok, ee=E(ex, **k_), ev=V(ex, **k_))

def b17_short_db(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    AB, AC, DB, DC = p * k, q * k, p * s, q * s
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, DB=DB, DC=DC, BC=DB + DC, pq=AB + AC)
    t = 'Triangle \\(%(n)s\\) has \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(B)s%(C)s=%(BC)s\\) cm. The bisector of angle \\(%(A)s\\) meets \\(%(B)s%(C)s\\) at \\(%(d)s\\). Find \\(%(d)s%(B)s\\) in centimeters.'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(B)s%(C)s=%(BC)s\\) cm. Đường phân giác của góc \\(%(A)s\\) cắt \\(%(B)s%(C)s\\) tại \\(%(d)s\\). Tính \\(%(d)s%(B)s\\) (theo cm).'
    ex = '\\(\\dfrac{%(d)s%(B)s}{%(AB)s}=\\dfrac{%(d)s%(C)s}{%(AC)s}=\\dfrac{%(d)s%(B)s+%(d)s%(C)s}{%(AB)s+%(AC)s}=\\dfrac{%(BC)s}{%(pq)s}\\Rightarrow %(d)s%(B)s=%(DB)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), key=str(DB), ee=E(ex, **k_), ev=V(ex, **k_))

def b17_short_ab(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    AB, AC, DB, DC = p * k, q * k, p * s, q * s
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, DB=DB, DC=DC)
    t = 'In triangle \\(%(n)s\\), the bisector \\(%(A)s%(d)s\\) of angle \\(%(A)s\\) divides \\(%(B)s%(C)s\\) into \\(%(d)s%(B)s=%(DB)s\\) cm and \\(%(d)s%(C)s=%(DC)s\\) cm. Given \\(%(A)s%(C)s=%(AC)s\\) cm, find \\(%(A)s%(B)s\\) in centimeters.'
    tv = 'Tam giác \\(%(n)s\\) có đường phân giác \\(%(A)s%(d)s\\) của góc \\(%(A)s\\) chia \\(%(B)s%(C)s\\) thành \\(%(d)s%(B)s=%(DB)s\\) cm, \\(%(d)s%(C)s=%(DC)s\\) cm. Biết \\(%(A)s%(C)s=%(AC)s\\) cm. Tính \\(%(A)s%(B)s\\) (theo cm).'
    ex = '\\(%(A)s%(B)s=\\dfrac{%(d)s%(B)s\\cdot %(A)s%(C)s}{%(d)s%(C)s}=\\dfrac{%(DB)s\\cdot %(AC)s}{%(DC)s}=%(AB)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), key=str(AB), ee=E(ex, **k_), ev=V(ex, **k_))

BIS_STMT = [('into two segments proportional to the two adjacent sides', 'thành hai đoạn thẳng tỉ lệ với hai cạnh kề hai đoạn ấy'),
            ('into two equal segments', 'thành hai đoạn thẳng bằng nhau'),
            ('into two segments inversely proportional to the two adjacent sides', 'thành hai đoạn thẳng tỉ lệ nghịch với hai cạnh kề hai đoạn ấy'),
            ('at the foot of the altitude', 'tại chân đường cao')]

def b17_d1_stmt(r, lv):
    Q = PICK(r, [('In a triangle, the bisector of an angle divides the opposite side…', 'Trong tam giác, đường phân giác của một góc chia cạnh đối diện'),
                 ('Complete the Triangle-Angle-Bisector Theorem: the bisector of an angle of a triangle divides the opposite side…', 'Hoàn thành tính chất đường phân giác: đường phân giác của một góc trong tam giác chia cạnh đối diện'),
                 ('In triangle \\(ABC\\), \\(AD\\) is the bisector of angle \\(A\\). The point \\(D\\) divides side \\(BC\\)…', 'Trong tam giác \\(ABC\\), \\(AD\\) là đường phân giác của góc \\(A\\). Điểm \\(D\\) chia cạnh \\(BC\\)')])
    return dict(en=Q[0], vi=Q[1], opts=[tx(a, b) for a, b in BIS_STMT], ans=0, ee='The Triangle-Angle-Bisector Theorem.', ev='Tính chất đường phân giác của tam giác.')

def b17_d1_cross(r, lv):
    n, d = _nb(r); A, B, C = n; k_ = dict(A=A, B=B, C=C, d=d)
    good = '%(d)s%(B)s\\cdot %(A)s%(C)s=%(d)s%(C)s\\cdot %(A)s%(B)s' % k_
    bads = ['%(d)s%(B)s\\cdot %(A)s%(B)s=%(d)s%(C)s\\cdot %(A)s%(C)s' % k_, '%(d)s%(B)s\\cdot %(d)s%(C)s=%(A)s%(B)s\\cdot %(A)s%(C)s' % k_, '%(d)s%(B)s+%(d)s%(C)s=%(A)s%(B)s+%(A)s%(C)s' % k_]
    return dict(en='In triangle \\(%s\\), \\(%s%s\\) bisects angle \\(%s\\) (\\(%s\\in %s%s\\)). Using cross products, which equality is correct?' % (n, A, d, A, d, B, C),
                vi='Tam giác \\(%s\\) có \\(%s%s\\) là đường phân giác của góc \\(%s\\) (\\(%s\\in %s%s\\)). Đẳng thức nào đúng?' % (n, A, d, A, d, B, C),
                opts=[good] + bads, ans=0, ee='From \\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}\\): \\(%(d)s%(B)s\\cdot %(A)s%(C)s=%(d)s%(C)s\\cdot %(A)s%(B)s\\).' % k_,
                ev='Từ \\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}\\) suy ra \\(%(d)s%(B)s\\cdot %(A)s%(C)s=%(d)s%(C)s\\cdot %(A)s%(B)s\\).' % k_)

def b17_d1_side(r, lv):
    n = PICK(r, TRI); A, B, C = n; i = r.randrange(3); v = n[i]; o = n[(i + 1) % 3] + n[(i + 2) % 3]
    good = o; bads = [n[i] + n[(i + 1) % 3], n[i] + n[(i + 2) % 3], tx('the midpoint of \\(%s\\)' % o, 'trung điểm của \\(%s\\)' % o)]
    return dict(en='In triangle \\(%s\\), the bisector of angle \\(%s\\) meets which side?' % (n, v), vi='Trong tam giác \\(%s\\), đường phân giác của góc \\(%s\\) cắt cạnh nào?' % (n, v),
                opts=[good] + bads, ans=0, ee='It meets the side opposite \\(%s\\), namely \\(%s\\).' % (v, o), ev='Nó cắt cạnh đối diện với đỉnh \\(%s\\), tức là \\(%s\\).' % (v, o))

def b17_d2_bc(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    AB, AC, DB, DC = p * k, q * k, p * s, q * s
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, DB=DB, DC=DC, BC=DB + DC)
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(d)s\\) bisects angle \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm. Find \\(%(B)s%(C)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(d)s\\) là đường phân giác của góc \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(d)s%(B)s=%(DB)s\\) cm. Tính \\(%(B)s%(C)s\\).'
    ex = '\\(%(d)s%(C)s=\\dfrac{%(DB)s\\cdot %(AC)s}{%(AB)s}=%(DC)s\\) cm, so \\(%(B)s%(C)s=%(DB)s+%(DC)s=%(BC)s\\) cm.'
    exv = '\\(%(d)s%(C)s=\\dfrac{%(DB)s\\cdot %(AC)s}{%(AB)s}=%(DC)s\\) cm, nên \\(%(B)s%(C)s=%(DB)s+%(DC)s=%(BC)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, DB + DC, [DC, DB + F(DB * AB, AC), 2 * DB, DB + DC + p]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b17_d2_vb(r, lv):
    n = PICK(r, TRI); A, B, C = n; e = two(n, 1)[0]; p, q, k, s = _bis(r)
    AB, BC = p * k, q * k
    k_ = dict(n=n, A=A, B=B, C=C, e=e, AB=AB, BC=BC, g=fr(F(p, q)))
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(B)s%(C)s=%(BC)s\\) cm. The bisector of angle \\(%(B)s\\) meets \\(%(A)s%(C)s\\) at \\(%(e)s\\). Find \\(\\dfrac{%(e)s%(A)s}{%(e)s%(C)s}\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(B)s%(C)s=%(BC)s\\) cm. Đường phân giác của góc \\(%(B)s\\) cắt \\(%(A)s%(C)s\\) tại \\(%(e)s\\). Tính \\(\\dfrac{%(e)s%(A)s}{%(e)s%(C)s}\\).'
    ex = 'The bisector from \\(%(B)s\\): \\(\\dfrac{%(e)s%(A)s}{%(e)s%(C)s}=\\dfrac{%(B)s%(A)s}{%(B)s%(C)s}=\\dfrac{%(AB)s}{%(BC)s}=%(g)s\\).'
    exv = 'Phân giác xuất phát từ \\(%(B)s\\): \\(\\dfrac{%(e)s%(A)s}{%(e)s%(C)s}=\\dfrac{%(B)s%(A)s}{%(B)s%(C)s}=\\dfrac{%(AB)s}{%(BC)s}=%(g)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=fopt(r, F(p, q), [F(q, p), F(p, p + q), F(q, p + q)]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b17_d2_iso(r, lv):
    n, d = _nb(r); A, B, C = n; a = r.randint(6, 28); b = r.randint(a // 2 + 2, a + 10)
    assert a != b
    k_ = dict(n=n, A=A, B=B, C=C, d=d, a=a, b=b, h=F(a, 2))
    t = 'Triangle \\(%(n)s\\) has \\(%(A)s%(B)s=%(A)s%(C)s=%(b)s\\) cm and \\(%(B)s%(C)s=%(a)s\\) cm. The bisector of angle \\(%(A)s\\) meets \\(%(B)s%(C)s\\) at \\(%(d)s\\). Find \\(%(d)s%(B)s\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(A)s%(C)s=%(b)s\\) cm, \\(%(B)s%(C)s=%(a)s\\) cm. Đường phân giác của góc \\(%(A)s\\) cắt \\(%(B)s%(C)s\\) tại \\(%(d)s\\). Tính \\(%(d)s%(B)s\\).'
    ex = '\\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}=1\\), so \\(%(d)s\\) is the midpoint of \\(%(B)s%(C)s\\): \\(%(d)s%(B)s=%(h)s\\) cm.'
    exv = '\\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(A)s%(B)s}{%(A)s%(C)s}=1\\) nên \\(%(d)s\\) là trung điểm của \\(%(B)s%(C)s\\): \\(%(d)s%(B)s=%(h)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, F(a, 2), [a, F(b, 2), F(a, 3), b]), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b17_d3_split(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    AB, AC, DB, DC = p * k, q * k, p * s, q * s; BC = DB + DC
    f = lambda x, y: '%s%s=%s,\\ %s%s=%s' % (d, B, vn(x), d, C, vn(y))
    o = pick_opts(r, f(DB, DC), [f(DC, DB), f(F(BC, 2), F(BC, 2)), f(DB + 1, DC - 1) if DC > 2 else f(DB + 2, DC + 1)], fill=lambda t: f(DB + t + 1, DC + t))
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, DB=DB, DC=DC, BC=BC, S=AB + AC)
    t = 'Triangle \\(%(n)s\\) has \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(B)s%(C)s=%(BC)s\\) cm. The bisector of angle \\(%(A)s\\) meets \\(%(B)s%(C)s\\) at \\(%(d)s\\). Find \\(%(d)s%(B)s\\) and \\(%(d)s%(C)s\\) (cm).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(B)s%(C)s=%(BC)s\\) cm. Đường phân giác của góc \\(%(A)s\\) cắt \\(%(B)s%(C)s\\) tại \\(%(d)s\\). Tính \\(%(d)s%(B)s\\), \\(%(d)s%(C)s\\) (cm).'
    ex = '\\(\\dfrac{%(d)s%(B)s}{%(AB)s}=\\dfrac{%(d)s%(C)s}{%(AC)s}=\\dfrac{%(BC)s}{%(S)s}\\), so \\(%(d)s%(B)s=%(DB)s\\), \\(%(d)s%(C)s=%(DC)s\\).'
    exv = '\\(\\dfrac{%(d)s%(B)s}{%(AB)s}=\\dfrac{%(d)s%(C)s}{%(AC)s}=\\dfrac{%(BC)s}{%(S)s}\\), nên \\(%(d)s%(B)s=%(DB)s\\), \\(%(d)s%(C)s=%(DC)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=o, ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b17_d3_x(r, lv):
    n, d = _nb(r); A, B, C = n
    while True:
        x, dd = r.randint(2, 9), r.randint(1, 4); g = gcd(x, x + dd); p, q = x // g, (x + dd) // g
        k = r.randint(1, 4); AB, AC = p * k * 2, q * k * 2
        if (AB + AC) > 2 * x + dd and abs(AB - AC) < 2 * x + dd and AB <= 40 and AC <= 40: break
    k_ = dict(n=n, A=A, B=B, C=C, d=d, x=x, dd=dd, AB=AB, AC=AC, P=AB * dd, Q=AC - AB)
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(d)s\\) bisects angle \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)), \\(%(A)s%(B)s=%(AB)s\\), \\(%(A)s%(C)s=%(AC)s\\), \\(%(d)s%(B)s=x\\), \\(%(d)s%(C)s=x+%(dd)s\\) (cm). Find \\(x\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(d)s\\) là đường phân giác của góc \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)), \\(%(A)s%(B)s=%(AB)s\\), \\(%(A)s%(C)s=%(AC)s\\), \\(%(d)s%(B)s=x\\), \\(%(d)s%(C)s=x+%(dd)s\\) (cm). Tìm \\(x\\).'
    ex = '\\(\\dfrac{x}{x+%(dd)s}=\\dfrac{%(AB)s}{%(AC)s}\\Rightarrow %(AC)sx=%(AB)sx+%(P)s\\Rightarrow %(Q)sx=%(P)s\\Rightarrow x=%(x)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=nopt(r, x, [x + dd, dd, F(AB * dd, AC + AB), x + 1]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

def b17_d3_part(r, lv):
    n, d = _nb(r); A, B, C = n; p, q, k, s = _bis(r)
    AB, AC = p * k, q * k
    k_ = dict(n=n, A=A, B=B, C=C, d=d, AB=AB, AC=AC, S=AB + AC, g=fr(F(p, p + q)))
    t = 'In triangle \\(%(n)s\\), \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm and \\(%(A)s%(d)s\\) is the bisector of angle \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)). Find \\(\\dfrac{%(d)s%(B)s}{%(B)s%(C)s}\\).'
    tv = 'Tam giác \\(%(n)s\\) có \\(%(A)s%(B)s=%(AB)s\\) cm, \\(%(A)s%(C)s=%(AC)s\\) cm, \\(%(A)s%(d)s\\) là đường phân giác của góc \\(%(A)s\\) (\\(%(d)s\\in %(B)s%(C)s\\)). Tính \\(\\dfrac{%(d)s%(B)s}{%(B)s%(C)s}\\).'
    ex = '\\(\\dfrac{%(d)s%(B)s}{%(d)s%(C)s}=\\dfrac{%(AB)s}{%(AC)s}\\Rightarrow \\dfrac{%(d)s%(B)s}{%(d)s%(B)s+%(d)s%(C)s}=\\dfrac{%(AB)s}{%(AB)s+%(AC)s}=%(g)s\\).'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=fopt(r, F(p, p + q), [F(p, q), F(q, p + q), F(q, p)]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

def b17_d4_lot(r, lv):
    while True:
        p, q = coprime(r, 2, 5); s, k = r.randint(2, 6), r.randint(3, 9)
        if s < k and abs(p - q) * k < (p + q) * s: break
    m, nn, AB, AC = p * s, q * s, p * k, q * k; P = AB + AC + m + nn
    q_ = r.choice(['AB', 'AC'])
    k_ = dict(P=P, m=m, nn=nn, AB=AB, AC=AC, R=AB + AC, pq=p + q, ask=q_, ans=AB if q_ == 'AB' else AC, g=fr(F(p, q)), mn=m + nn)
    t = 'A triangular lot \\(ABC\\) has perimeter \\(%(P)s\\) m. A tape stretched from \\(A\\) along the bisector of angle \\(A\\) divides \\(BC\\) into \\(BD=%(m)s\\) m and \\(DC=%(nn)s\\) m. Find \\(%(ask)s\\).'
    tv = 'Một mảnh đất hình tam giác \\(ABC\\) có chu vi \\(%(P)s\\) m. Căng thước dây từ \\(A\\) theo đường phân giác của góc \\(A\\), dây chia \\(BC\\) thành \\(BD=%(m)s\\) m và \\(DC=%(nn)s\\) m. Tính \\(%(ask)s\\).'
    ex = '\\(AB+AC=%(P)s-%(mn)s=%(R)s\\) and \\(\\dfrac{AB}{AC}=\\dfrac{%(m)s}{%(nn)s}=%(g)s\\), so \\(AB=%(AB)s\\) m, \\(AC=%(AC)s\\) m.'
    exv = '\\(AB+AC=%(P)s-%(mn)s=%(R)s\\) và \\(\\dfrac{AB}{AC}=\\dfrac{%(m)s}{%(nn)s}=%(g)s\\), nên \\(AB=%(AB)s\\) m, \\(AC=%(AC)s\\) m.'
    good = AB if q_ == 'AB' else AC; other = AC if q_ == 'AB' else AB
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, good, [other, F(P - m - nn, 2), m if q_ == 'AB' else nn, good + p], u='m'), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b17_d4_area(r, lv):
    p, q, k, s = _bis(r); AB, AC = p * k, q * k; S = (p + q) * r.randint(2, max(2, int(AB * AC * 0.45 / (p + q))))
    assert 2 * S < AB * AC * 0.9          # diện tích phải nhỏ hơn diện tích lớn nhất ½·AB·AC
    small = S * min(p, q) // (p + q)
    k_ = dict(AB=AB, AC=AC, S=S, sm=small, g=fr(F(p, q)), mn=min(p, q), pq=p + q)
    t = 'A triangular garden \\(ABC\\) with \\(AB=%(AB)s\\) m and \\(AC=%(AC)s\\) m has area \\(%(S)s\\ \\text{m}^2\\). A path \\(AD\\) along the bisector of angle \\(A\\) splits it into two plots. Find the area of the smaller plot.'
    tv = 'Một mảnh vườn hình tam giác \\(ABC\\) có \\(AB=%(AB)s\\) m, \\(AC=%(AC)s\\) m, diện tích \\(%(S)s\\ \\text{m}^2\\). Lối đi \\(AD\\) theo đường phân giác của góc \\(A\\) chia vườn thành hai phần. Tính diện tích phần nhỏ hơn.'
    ex = 'Triangles \\(ABD\\), \\(ACD\\) have the same height from \\(A\\), so their areas are in the ratio \\(\\dfrac{BD}{DC}=\\dfrac{AB}{AC}=%(g)s\\). Smaller plot: \\(%(S)s\\cdot\\dfrac{%(mn)s}{%(pq)s}=%(sm)s\\ \\text{m}^2\\).'
    exv = 'Hai tam giác \\(ABD\\), \\(ACD\\) có chung đường cao kẻ từ \\(A\\) nên tỉ số diện tích bằng \\(\\dfrac{BD}{DC}=\\dfrac{AB}{AC}=%(g)s\\). Phần nhỏ: \\(%(S)s\\cdot\\dfrac{%(mn)s}{%(pq)s}=%(sm)s\\ \\text{m}^2\\).'
    f = lambda v: '%s\\ \\text{m}^2' % vn(v)
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=pick_opts(r, f(small), [f(F(S, 2)), f(S - small), f(F(S * min(p, q), max(p, q)))], fill=lambda t: f(small + t)), ans=0, ee=E(ex, **k_), ev=V(exv, **k_))

def b17_d4_iso(r, lv):
    cand = [(a, b) for b in range(3, 21) for a in range(2, 2 * b) if a != b and (b * b) % (a + b) == 0]
    a, b = PICK(r, cand); AD = F(b * b, a + b); DC = b - AD
    k_ = dict(a=a, b=b, AD=AD, DC=DC, s=a + b, g=fr(F(b, a)))
    t = 'Isosceles triangle \\(ABC\\) has \\(AB=AC=%(b)s\\) cm and \\(BC=%(a)s\\) cm. The bisector of angle \\(B\\) meets \\(AC\\) at \\(D\\). Find \\(AD\\).'
    tv = 'Tam giác cân \\(ABC\\) có \\(AB=AC=%(b)s\\) cm, \\(BC=%(a)s\\) cm. Đường phân giác của góc \\(B\\) cắt \\(AC\\) tại \\(D\\). Tính \\(AD\\).'
    ex = '\\(\\dfrac{AD}{DC}=\\dfrac{BA}{BC}=\\dfrac{%(b)s}{%(a)s}\\Rightarrow \\dfrac{AD}{AC}=\\dfrac{%(b)s}{%(s)s}\\Rightarrow AD=\\dfrac{%(b)s\\cdot %(b)s}{%(s)s}=%(AD)s\\) cm.'
    return dict(en=E(t, **k_), vi=V(tv, **k_), opts=lopt(r, AD, [DC, F(b, 2), F(a * b, a + b), AD + 1]), ans=0, ee=E(ex, **k_), ev=V(ex, **k_))

L17_GROUPS = [[('mcq', b17_prop), ('mcq', b17_ratio), ('mcq', b17_len)], [('tf', b17_tf_stmt), ('tf', b17_tf_num)], [('short', b17_short_db), ('short', b17_short_ab)],
              [('mcq', b17_d1_stmt), ('mcq', b17_d1_cross), ('mcq', b17_d1_side)], [('mcq', b17_d2_bc), ('mcq', b17_d2_vb), ('mcq', b17_d2_iso)],
              [('mcq', b17_d3_split), ('mcq', b17_d3_x), ('mcq', b17_d3_part)], [('mcq', b17_d4_lot), ('mcq', b17_d4_area), ('mcq', b17_d4_iso)]]
