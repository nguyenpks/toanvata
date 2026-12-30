# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK2, Chương VII: Quan hệ vuông góc trong không gian (Bài 22–27).
Câu khái niệm sinh từ kho mệnh đề (đúng/sai); câu tính toán có số liệu do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz
from g12 import lesson
from g11d import tv, sa
from g11e import pool_mcq, pool_tf

TF = lambda r: r.random() < .5
DEG = lambda d: '%d^\\circ' % d
ANG = [30, 45, 60, 90]


def sym(c, s=1, p=1, v='a'):
    """c·v^p·√s dạng TeX (c là Fraction)."""
    c = F(c)
    if c == 0:
        return '0'
    sg = '-' if c < 0 else ''
    c = abs(c)
    var = '' if p == 0 else (v if p == 1 else '%s^{%d}' % (v, p))
    if s != 1:
        k0, s = simp_sqrt(s)
        c = c * k0
    rt = '' if s == 1 else '\\sqrt{%d}' % s
    body = var + rt
    if not body:
        return sg + num(c)
    nu = c.numerator
    top = ('' if nu == 1 else str(nu)) + body
    return sg + (top if c.denominator == 1 else '\\dfrac{%s}{%d}' % (top, c.denominator))


def simp_sqrt(n):
    """√n = k√s"""
    k, s = 1, n
    for d in range(int(n ** .5) + 1, 1, -1):
        if n % (d * d) == 0:
            k, s = d, n // (d * d)
            break
    return k, s


def rt(n):
    k, t = simp_sqrt(n)
    return sym(k, t, 0)


def ang_mcq(r, q, d, sol, lv):
    return mcq(r, q, m(DEG(d)), [m(DEG(x)) for x in ANG + [120] if x != d][:3] if d != 90 else [m(DEG(x)) for x in (30, 45, 60)], sol, lv)


# ---------------------------------------------------------------- hình lập phương: góc giữa hai đường thẳng
CUBE = 'Cho hình lập phương \\(ABCD.A\'B\'C\'D\'\\).'
CUBE_ANG = [
    ("AB", "CC'", 90, "\\(CC'\\parallel BB'\\perp AB\\)."),
    ("AB", "A'D'", 90, "\\(A'D'\\parallel AD\\perp AB\\)."),
    ("AB", "B'D'", 45, "\\(B'D'\\parallel BD\\), góc \\(\\widehat{ABD}=45^\\circ\\)."),
    ("AC", "B'D'", 90, "\\(B'D'\\parallel BD\\perp AC\\)."),
    ("AC", "A'B", 60, "\\(AC\\parallel A'C'\\), tam giác \\(A'BC'\\) đều."),
    ("AB'", "BC'", 60, "\\(AB'\\parallel DC'\\), tam giác \\(BDC'\\) đều."),
    ("AD", "B'C", 45, "\\(B'C\\parallel A'D\\), góc \\(\\widehat{A'DA}=45^\\circ\\)."),
    ("A'C", "BD", 90, "Gọi \\(O\\) là tâm hình vuông \\(ABCD\\), \\(I\\) là trung điểm \\(AA'\\): \\(OI\\parallel A'C\\), \\(IB=ID\\) nên \\(OI\\perp BD\\)."),
    ("AB'", "CD'", 90, "\\(AB'\\parallel DC'\\perp CD'\\) (hai đường chéo của hình vuông \\(CDD'C'\\))."),
    ("AC", "DA'", 60, "\\(AC\\parallel A'C'\\), tam giác \\(A'C'D\\) đều."),
    ("AA'", "BD", 90, "\\(AA'\\parallel BB'\\), tứ giác \\(BDD'B'\\) là hình chữ nhật nên \\(BB'\\perp BD\\)."),
    ("BC'", "AD", 45, "\\(AD\\parallel BC\\), góc \\(\\widehat{C'BC}=45^\\circ\\)."),
    ("A'C'", "BD", 90, "\\(A'C'\\parallel AC\\perp BD\\)."),
    ("AB", "C'D'", 0, "\\(AB\\parallel C'D'\\)."),
    ("AD'", "BC'", 0, "\\(AD'\\parallel BC'\\)."),
]


def cube_q(r, lv):
    a, b, d, sol = pick(r, CUBE_ANG)
    return mcq(r, CUBE + ' Góc giữa hai đường thẳng \\(%s\\) và \\(%s\\) bằng' % (a, b), m(DEG(d)), [m(DEG(x)) for x in (0, 30, 45, 60, 90) if x != d][:3], sol, lv)


# ---------------------------------------------------------------- hình chóp S.ABCD đáy vuông, SA ⊥ đáy
PYR = 'Cho hình chóp \\(S.ABCD\\) có đáy \\(ABCD\\) là hình vuông tâm \\(O\\) và \\(SA\\perp(ABCD)\\).'
PYR_F = [
    ('NB', '\\(SA\\perp BD\\)', '\\(SA\\perp SB\\)'),
    ('NB', '\\(BC\\perp AB\\)', '\\(BC\\perp AC\\)'),
    ('NB', '\\(AC\\perp BD\\)', '\\(AC\\perp SC\\)'),
    ('NB', 'Hình chiếu vuông góc của \\(SC\\) trên \\((ABCD)\\) là \\(AC\\)', 'Hình chiếu vuông góc của \\(SC\\) trên \\((ABCD)\\) là \\(BC\\)'),
    ('TH', '\\(BC\\perp(SAB)\\)', '\\(BC\\perp(SAC)\\)'),
    ('TH', '\\(CD\\perp(SAD)\\)', '\\(CD\\perp(SAB)\\)'),
    ('TH', '\\(BD\\perp(SAC)\\)', '\\(BD\\perp(SAB)\\)'),
    ('TH', '\\(BC\\perp SB\\)', '\\(BC\\perp SC\\)'),
    ('TH', 'Tam giác \\(SCD\\) vuông tại \\(D\\)', 'Tam giác \\(SCD\\) vuông tại \\(C\\)'),
    ('TH', '\\((SAB)\\perp(ABCD)\\)', '\\((SBC)\\perp(ABCD)\\)'),
    ('VD', '\\((SBC)\\perp(SAB)\\)', '\\((SBC)\\perp(SCD)\\)'),
    ('VD', '\\((SBD)\\perp(SAC)\\)', '\\((SBD)\\perp(SAB)\\)'),
    ('VD', 'Góc giữa \\(SC\\) và \\((ABCD)\\) là góc \\(\\widehat{SCA}\\)', 'Góc giữa \\(SC\\) và \\((ABCD)\\) là góc \\(\\widehat{SCB}\\)'),
    ('VD', 'Góc giữa hai mặt phẳng \\((SBC)\\) và \\((ABCD)\\) là góc \\(\\widehat{SBA}\\)', 'Góc giữa hai mặt phẳng \\((SBC)\\) và \\((ABCD)\\) là góc \\(\\widehat{SCA}\\)'),
    ('VD', 'Kẻ \\(AH\\perp SB\\) tại \\(H\\); khi đó \\(AH\\perp(SBC)\\)', 'Kẻ \\(AH\\perp SB\\) tại \\(H\\); khi đó \\(AH\\perp(SCD)\\)'),
    ('VD', 'Kẻ \\(AK\\perp SD\\) tại \\(K\\); khi đó \\(AK\\perp SC\\)', 'Kẻ \\(AK\\perp SD\\) tại \\(K\\); khi đó \\(AK\\perp SB\\)'),
]


def need(t):
    """bài đầu tiên (22–25) mà học sinh đủ kiến thức để xét mệnh đề t"""
    if 'hai mặt phẳng' in t or t.startswith('\\((S'):
        return 25
    return 24 if 'Góc giữa' in t or 'Hình chiếu' in t else 23


def at(b, pool):
    return [x for x in pool if max(need(x[1]), need(x[2])) <= b]


# Bài 22: chỉ dùng góc giữa hai đường thẳng (chưa học đường thẳng vuông góc với mặt phẳng)
P22 = 'Cho hình chóp \\(S.ABCD\\) có đáy \\(ABCD\\) là hình vuông tâm \\(O\\), \\(SA\\perp AB\\), \\(SA\\perp AD\\) và \\(SA=AB\\).'
P22_F = [
    ('NB', '\\(BC\\perp AB\\)', '\\(BC\\perp AC\\)'),
    ('NB', '\\(AC\\perp BD\\)', '\\(AC\\perp AD\\)'),
    ('NB', '\\(SA\\perp CD\\)', '\\(SA\\perp SB\\)'),
    ('NB', '\\(SA\\perp BC\\)', '\\(SA\\perp SD\\)'),
    ('TH', 'Góc giữa hai đường thẳng \\(SB\\) và \\(CD\\) bằng \\(45^\\circ\\)', 'Góc giữa hai đường thẳng \\(SB\\) và \\(CD\\) bằng \\(60^\\circ\\)'),
    ('TH', 'Góc giữa hai đường thẳng \\(SD\\) và \\(BC\\) bằng \\(45^\\circ\\)', 'Góc giữa hai đường thẳng \\(SD\\) và \\(BC\\) bằng \\(90^\\circ\\)'),
    ('TH', 'Góc giữa hai đường thẳng \\(AC\\) và \\(CD\\) bằng \\(45^\\circ\\)', 'Góc giữa hai đường thẳng \\(AC\\) và \\(CD\\) bằng \\(90^\\circ\\)'),
    ('VD', 'Góc giữa hai đường thẳng \\(SB\\) và \\(BD\\) bằng \\(60^\\circ\\)', 'Góc giữa hai đường thẳng \\(SB\\) và \\(BD\\) bằng \\(45^\\circ\\)'),
    ('VD', 'Gọi \\(M, N\\) lần lượt là trung điểm của \\(SB, SD\\); khi đó \\(MN\\perp AC\\)', 'Gọi \\(M, N\\) lần lượt là trung điểm của \\(SB, SD\\); khi đó \\(MN\\perp BD\\)'),
]
L22 = 'Cho hình lăng trụ \\(ABC.A\'B\'C\'\\) có đáy là tam giác đều và các mặt bên là hình vuông.'
L22_F = [
    ('NB', '\\(AA\'\\perp BC\\)', '\\(AA\'\\parallel BC\\)'),
    ('NB', 'Góc giữa \\(AB\\) và \\(B\'C\'\\) bằng \\(60^\\circ\\)', 'Góc giữa \\(AB\\) và \\(B\'C\'\\) bằng \\(120^\\circ\\)'),
    ('TH', 'Góc giữa \\(AA\'\\) và \\(BC\'\\) bằng \\(45^\\circ\\)', 'Góc giữa \\(AA\'\\) và \\(BC\'\\) bằng \\(60^\\circ\\)'),
    ('TH', 'Góc giữa \\(AB\'\\) và \\(CC\'\\) bằng \\(45^\\circ\\)', 'Góc giữa \\(AB\'\\) và \\(CC\'\\) bằng \\(90^\\circ\\)'),
    ('TH', '\\(CC\'\\perp A\'B\'\\)', '\\(CC\'\\) và \\(A\'B\'\\) song song với nhau'),
    ('TH', 'Góc giữa \\(A\'B\\) và \\(AB\'\\) bằng \\(90^\\circ\\)', 'Góc giữa \\(A\'B\\) và \\(AB\'\\) bằng \\(45^\\circ\\)'),
]
OH_T = [(1, 1, 2), (1, 2, 3), (1, 2, 8), (1, 3, 4), (1, 4, 5), (1, 5, 6), (2, 2, 4), (2, 3, 5), (2, 3, 9), (2, 4, 6), (2, 5, 7), (2, 6, 8), (3, 3, 6), (3, 4, 7), (3, 5, 8), (3, 6, 9), (4, 4, 8), (4, 5, 9), (4, 6, 10), (4, 7, 7), (5, 5, 10), (6, 7, 7), (6, 7, 9), (6, 8, 9)]


def oh_triple(r):
    t = list(pick(r, OH_T)); r.shuffle(t); return t


TRI = 'Cho hình chóp \\(S.ABC\\) có \\(SA\\perp(ABC)\\) và tam giác \\(ABC\\) vuông tại \\(B\\).'
TRI_F = [
    ('NB', '\\(SA\\perp BC\\)', '\\(SA\\perp SB\\)'),
    ('NB', '\\(AB\\perp BC\\)', '\\(AC\\perp BC\\)'),
    ('TH', '\\(BC\\perp(SAB)\\)', '\\(BC\\perp(SAC)\\)'),
    ('TH', 'Tam giác \\(SBC\\) vuông tại \\(B\\)', 'Tam giác \\(SBC\\) vuông tại \\(C\\)'),
    ('TH', '\\((SAB)\\perp(ABC)\\)', '\\((SBC)\\perp(ABC)\\)'),
    ('VD', '\\((SBC)\\perp(SAB)\\)', '\\((SBC)\\perp(SAC)\\)'),
    ('VD', 'Góc giữa \\(SC\\) và \\((ABC)\\) là \\(\\widehat{SCA}\\)', 'Góc giữa \\(SC\\) và \\((ABC)\\) là \\(\\widehat{SCB}\\)'),
    ('VD', 'Góc giữa hai mặt phẳng \\((SBC)\\) và \\((ABC)\\) là \\(\\widehat{SBA}\\)', 'Góc giữa hai mặt phẳng \\((SBC)\\) và \\((ABC)\\) là \\(\\widehat{SCA}\\)'),
    ('VD', 'Kẻ \\(AH\\perp SB\\) tại \\(H\\); khi đó \\(AH\\perp(SBC)\\)', 'Kẻ \\(AH\\perp SB\\) tại \\(H\\); khi đó \\(AH\\perp(SAC)\\)'),
    ('VD', 'Kẻ \\(AH\\perp SB\\) tại \\(H\\); khi đó \\(AH\\perp SC\\)', 'Kẻ \\(AH\\perp SB\\) tại \\(H\\); khi đó \\(AH\\perp AC\\)'),
]


def fact_mcq(r, intro, pool, lv):
    c = [x for x in pool if x[0] == lv] or pool
    key = pick(r, c)
    others = r.sample([x for x in pool if x is not key], 3)
    if TF(r):
        return mcq(r, intro + ' Khẳng định nào sau đây đúng?', key[1] + '.', [o[2] + '.' for o in others], key[1] + '.', lv)
    return mcq(r, intro + ' Khẳng định nào sau đây sai?', key[2] + '.', [o[1] + '.' for o in others], 'Khẳng định đúng phải là: ' + key[1] + '.', lv)


def fact_tf(r, intro, pool):
    ch = []
    for lv in ('NB', 'NB', 'TH', 'VD'):
        c = [x for x in pool if x[0] == lv and x not in ch] or [x for x in pool if x not in ch]
        ch.append(pick(r, c))
    return pool_tf(r, intro, [(t, f, lv) for (lv0, t, f), lv in zip(ch, ('NB', 'NB', 'TH', 'VD'))], 'Các khẳng định đúng: ' + '; '.join(x[1] for x in ch) + '.')


# Bộ số "đẹp": cạnh đáy a, chiều cao h = k·a; góc SB–đáy (tan = k), góc SC–đáy (tan = k/√2), góc (SBD)–đáy (tan = k√2)
H_SB = [(1, 1, 45), (1, 3, 60), (F(1, 3), 3, 30)]          # h = c·a·√s → tan(SBA) = c√s
H_SC = [(1, 2, 45), (1, 6, 60), (F(1, 3), 6, 30)]          # tan(SCA) = h/(a√2)
H_SO = [(F(1, 2), 2, 45), (F(1, 2), 6, 60), (F(1, 6), 6, 30)]   # tan(SOA) = h/(a√2/2)


# =====================================================================
# Bài 22. Hai đường thẳng vuông góc
# =====================================================================
# (MN, MP, NP) và góc giữa hai đường thẳng MN, MP
T3 = [(3, 5, 7, 60), (5, 3, 7, 60), (3, 8, 7, 60), (8, 3, 7, 60), (5, 8, 7, 60), (8, 5, 7, 60), (7, 8, 13, 60), (8, 7, 13, 60), (5, 7, 8, None), (3, 4, 5, 90), (4, 3, 5, 90), (6, 8, 10, 90), (5, 12, 13, 90), (12, 5, 13, 90), (8, 6, 10, 90), (4, 4, 4, 60), (6, 6, 6, 60), (5, 16, 19, 60)]
T3 = [t for t in T3 if t[3]]


@lesson('g11-perp-01')
def _b22():
    def i1(r):
        return cube_q(r, 'NB')

    def i2(r):
        return cube_q(r, 'NB')

    def i3(r):
        return pool_mcq(r, [
            ('Hai đường thẳng vuông góc nếu góc giữa chúng bằng \\(90^\\circ\\)', 'Hai đường thẳng vuông góc thì luôn cắt nhau'),
            ('Góc giữa hai đường thẳng có số đo từ \\(0^\\circ\\) đến \\(90^\\circ\\)', 'Góc giữa hai đường thẳng có số đo từ \\(0^\\circ\\) đến \\(180^\\circ\\)'),
            ('Nếu \\(a\\parallel b\\) và \\(c\\perp a\\) thì \\(c\\perp b\\)', 'Nếu \\(a\\perp c\\) và \\(b\\perp c\\) thì \\(a\\parallel b\\)'),
            ('Góc giữa hai đường thẳng song song bằng \\(0^\\circ\\)', 'Góc giữa hai đường thẳng song song bằng \\(180^\\circ\\)'),
            ('Hai đường thẳng chéo nhau có thể vuông góc với nhau', 'Hai đường thẳng chéo nhau không thể vuông góc với nhau'),
        ], 'NB', 'Định nghĩa và tính chất góc giữa hai đường thẳng trong không gian.')

    def i4(r):     # tứ diện đều
        k = pick(r, [('AB', 'CD', 90), ('AC', 'BD', 90), ('AD', 'BC', 90), ('AB', 'BC', 60), ('AC', 'CD', 60), ('BD', 'AD', 60)])
        return ang_mcq(r, 'Cho tứ diện đều \\(ABCD\\). Góc giữa hai đường thẳng \\(%s\\) và \\(%s\\) bằng' % (k[0], k[1]), k[2],
                       'Hai cạnh đối của tứ diện đều vuông góc; hai cạnh chung đỉnh tạo góc \\(60^\\circ\\) (các mặt là tam giác đều).', 'NB')

    def i5(r):     # hình chóp đáy vuông, SA vuông góc với AB, AD
        k = pick(r, [('SA', 'BC', 90), ('SA', 'CD', 90), ('SA', 'AB', 90), ('AC', 'BD', 90), ('BC', 'CD', 90), ('SB', 'CD', 45), ('SD', 'BC', 45), ('SB', 'AB', 45), ('AC', 'CD', 45), ('SD', 'AD', 45)])
        return ang_mcq(r, P22 + ' Góc giữa hai đường thẳng \\(%s\\) và \\(%s\\) bằng' % (k[0], k[1]), k[2],
                       '\\(AB\\parallel CD\\), \\(AD\\parallel BC\\); các tam giác \\(SAB, SAD\\) vuông cân tại \\(A\\).', 'NB')

    def i6(r):
        return cube_q(r, 'NB')

    def i7(r):     # hình hộp chữ nhật: góc giữa đường chéo mặt đáy và cạnh
        a = r.randint(1, 6)
        c, s, d = pick(r, [(1, 1, 45), (1, 3, 60), (F(1, 3), 3, 30)])
        e, g = pick(r, [("A'C'", 'AB'), ("A'C'", 'CD'), ("B'D'", 'AB'), ("B'D'", 'CD')])
        ang = '\\widehat{CAB}' if e == "A'C'" else '\\widehat{DBA}'
        return ang_mcq(r, 'Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%s\\), \\(AD=%s\\). Góc giữa hai đường thẳng \\(%s\\) và \\(%s\\) bằng' % (sym(a), sym(F(c) * a, s), e, g), d,
                       'Đưa về góc \\(%s\\) trong mặt đáy \\(ABCD\\): \\(\\tan%s=\\dfrac{AD}{AB}=%s\\).' % (ang, ang, sym(c, s, 0)), 'NB')

    def i8(r):
        return fact_mcq(r, P22, P22_F, 'NB')

    def i9(r):     # tứ diện, trung điểm
        a = pick(r, ['a', '2a', '3a']); n_ = {'a': 1, '2a': 2, '3a': 3}[a]
        mn, d = pick(r, [(1, 60), (2, 90), (3, 60)])
        # AB = CD = 2·(n_ a); P trung điểm AC: MP = NP = n_ a; MN = n_ a √mn
        return ang_mcq(r, 'Cho tứ diện \\(ABCD\\) có \\(AB=CD=%s\\). Gọi \\(M, N\\) lần lượt là trung điểm của \\(BC, AD\\); biết \\(MN=%s\\). Góc giữa hai đường thẳng \\(AB\\) và \\(CD\\) bằng' % (sym(2 * n_), sym(n_, mn)), d,
                       'Gọi \\(P\\) là trung điểm \\(AC\\): \\(PM=PN=%s\\), \\(\\cos\\widehat{MPN}=\\dfrac{PM^2+PN^2-MN^2}{2PM\\cdot PN}=%s\\); góc giữa \\(AB, CD\\) là góc giữa \\(PM, PN\\), bằng \\(%d^\\circ\\).' % (sym(n_), num(F(2 - mn, 2)), d), 'TH')

    def i10(r):
        return cube_q(r, 'TH')

    def i11(r):    # hình hộp chữ nhật / lăng trụ đứng: góc qua tan
        a = r.randint(1, 5)
        k, d = pick(r, [(1, 45), (3, 60)])
        h = sym(a, k, 1)
        return ang_mcq(r, 'Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%s\\), \\(AA\'=%s\\). Góc giữa hai đường thẳng \\(AB\'\\) và \\(CD\\) bằng' % (sym(a), h), d,
                       '\\(CD\\parallel AB\\) nên góc cần tìm là \\(\\widehat{B\'AB}\\) với \\(\\tan\\widehat{B\'AB}=\\dfrac{BB\'}{AB}=%s\\).' % ('1' if k == 1 else '\\sqrt3'), 'TH')

    def i12(r):
        return fact_mcq(r, L22, L22_F, 'TH')

    def ii1(r):
        ps = r.sample(CUBE_ANG, 4)
        items = []
        for (a, b, d, sol), lv in zip(ps, ('NB', 'NB', 'TH', 'VD')):
            w = pick(r, [x for x in (0, 45, 60, 90) if x != d])
            items.append(('Góc giữa \\(%s\\) và \\(%s\\) bằng \\(%d^\\circ\\)' % (a, b, d), 'Góc giữa \\(%s\\) và \\(%s\\) bằng \\(%d^\\circ\\)' % (a, b, w), lv))
        return pool_tf(r, CUBE, items, ' '.join('(%s, %s): %s' % (a, b, s) for a, b, d, s in ps))

    def ii2(r):
        return fact_tf(r, P22, P22_F)

    def ii3(r):    # tứ diện đều
        return pool_tf(r, 'Cho tứ diện đều \\(ABCD\\) cạnh \\(a\\); \\(M\\) là trung điểm của \\(CD\\).', [
            ('\\(AM\\perp CD\\)', '\\(AM\\parallel CD\\)', 'NB'),
            ('Góc giữa \\(AB\\) và \\(BC\\) bằng \\(60^\\circ\\)', 'Góc giữa \\(AB\\) và \\(BC\\) bằng \\(90^\\circ\\)', 'NB'),
            ('\\(BM\\perp CD\\)', '\\(BM\\perp AB\\)', 'TH'),
            ('Góc giữa hai đường thẳng \\(AB\\) và \\(CD\\) bằng \\(90^\\circ\\)', 'Góc giữa hai đường thẳng \\(AB\\) và \\(CD\\) bằng \\(60^\\circ\\)', 'VD')],
            'Các tam giác \\(ACD, BCD\\) đều nên \\(AM\\perp CD\\), \\(BM\\perp CD\\). Gọi \\(E, F, G\\) lần lượt là trung điểm của \\(AC, BC, AD\\): \\(EF\\parallel AB\\), \\(EG\\parallel CD\\), \\(EF=EG=\\dfrac a2\\), \\(FG=\\dfrac{a\\sqrt2}{2}\\) nên \\(\\widehat{FEG}=90^\\circ\\), tức là \\(AB\\perp CD\\).')

    def ii4(r):    # góc giữa hai cạnh đối của tứ diện
        x, y, z, d = pick(r, T3)
        cosv = F(x * x + y * y - z * z, 2 * x * y)
        A, B, Cc, D = TF(r), tv(r, y, 2 * y), TF(r), TF(r)
        return tf('Cho tứ diện \\(ABCD\\) có \\(AB=%d\\), \\(CD=%d\\). Gọi \\(M, N, P\\) lần lượt là trung điểm của \\(AC, BC, AD\\); biết \\(NP=%d\\).' % (2 * x, 2 * y, z),
                  [('\\(MN\\parallel AB\\) và \\(MN=%d\\).' % x if A else '\\(MN\\parallel CD\\) và \\(MN=%d\\).' % x, A, 'NB'), ('\\(MP=%d\\).' % B[0], B[1], 'NB'),
                   ('Góc giữa hai đường thẳng \\(AB\\) và \\(CD\\) bằng góc giữa hai đường thẳng \\(%s\\).' % ('MN' + '\\) và \\(' + 'MP' if Cc else 'MN' + '\\) và \\(' + 'NP'), Cc, 'TH'),
                   ('Góc giữa hai đường thẳng \\(AB\\) và \\(CD\\) bằng \\(%d^\\circ\\).' % (d if D else (60 if d == 90 else 90)), D, 'VD')],
                  '\\(MN\\parallel AB\\), \\(MN=%d\\); \\(MP\\parallel CD\\), \\(MP=%d\\); \\(\\cos\\widehat{NMP}=\\dfrac{MN^2+MP^2-NP^2}{2MN\\cdot MP}=%s\\) nên góc giữa \\(AB\\) và \\(CD\\) bằng \\(%d^\\circ\\).' % (x, y, num(cosv), d))

    def iii1(r):
        a, b, d, sol = pick(r, CUBE_ANG)
        return short(CUBE + ' Tính số đo (độ) góc giữa hai đường thẳng \\(%s\\) và \\(%s\\).' % (a, b), d, sol, 'TH')

    def iii2(r):   # hình hộp chữ nhật: đường chéo mặt bên và cạnh đáy
        a, c = r.randint(1, 9), r.randint(1, 9)
        e, g, h = pick(r, [("AB'", 'CD', '\\widehat{B\'AB}'), ("A'B", 'CD', '\\widehat{A\'BA}'), ("DC'", 'AB', '\\widehat{C\'DC}')])
        return sa('Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%d\\), \\(AA\'=%d\\). Tính số đo (độ) góc giữa hai đường thẳng \\(%s\\) và \\(%s\\).' % (a, c, e, g), math.degrees(math.atan(c / a)),
                  '\\(AB\\parallel CD\\) nên góc cần tìm là \\(%s\\) với \\(\\tan%s=\\dfrac{AA\'}{AB}=%s\\).' % (h, h, num(F(c, a))), 'TH')

    def iii3(r):
        k = pick(r, [('AB', 'CD', 90), ('AB', 'BC', 60), ('AC', 'BD', 90), ('AD', 'DC', 60), ('AD', 'BC', 90), ('BD', 'BC', 60), ('AC', 'AB', 60)])
        return short('Cho tứ diện đều \\(ABCD\\) cạnh \\(%d\\). Tính' % r.randint(1, 9) + ' số đo (độ) góc giữa \\(%s\\) và \\(%s\\).' % (k[0], k[1]), k[2], 'Cạnh đối vuông góc; cạnh chung đỉnh tạo góc \\(60^\\circ\\).', 'TH')

    def iii4(r):   # góc giữa hai cạnh đối của tứ diện qua ba trung điểm
        x, y, z, d = pick(r, T3); k = r.randint(1, 3)
        x, y, z = x * k, y * k, z * k
        return short('Cho tứ diện \\(ABCD\\) có \\(AB=%d\\), \\(CD=%d\\). Gọi \\(M, N, P\\) lần lượt là trung điểm của \\(AC, BC, AD\\); biết \\(NP=%d\\). Tính số đo (độ) góc giữa hai đường thẳng \\(AB\\) và \\(CD\\).' % (2 * x, 2 * y, z), d,
                     '\\(MN\\parallel AB\\), \\(MP\\parallel CD\\), \\(MN=%d\\), \\(MP=%d\\); \\(\\cos\\widehat{NMP}=%s\\).' % (x, y, num(F(x * x + y * y - z * z, 2 * x * y))), 'TH')

    def iii5(r):   # tứ diện MN
        n_ = r.randint(1, 6)
        mn, d = pick(r, [(1, 60), (2, 90), (3, 60)])
        return short('Tứ diện \\(ABCD\\) có \\(AB=CD=%d\\). Gọi \\(M, N\\) lần lượt là trung điểm \\(BC, AD\\), biết \\(MN=%s\\). Tính số đo (độ) góc giữa \\(AB\\) và \\(CD\\).' % (2 * n_, sym(n_, mn, 0)), d,
                     'Với \\(P\\) là trung điểm \\(AC\\): \\(PM=PN=%d\\), \\(\\cos\\widehat{MPN}=%s\\).' % (n_, num(F(2 - mn, 2))), 'VD')

    def iii6(r):   # hình hộp chữ nhật: cos góc
        a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
        # góc giữa AC' và AB: cos = a / sqrt(a²+b²+c²)
        v = math.degrees(math.acos(a / math.sqrt(a * a + b * b + c * c)))
        return sa('Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%d\\), \\(AD=%d\\), \\(AA\'=%d\\). Tính số đo (độ) góc giữa hai đường thẳng \\(AC\'\\) và \\(CD\\).' % (a, b, c), v,
                  '\\(CD\\parallel AB\\); tam giác \\(ABC\'\\) có \\(AC\'^2=AB^2+BC\'^2\\) nên vuông tại \\(B\\): \\(\\cos\\widehat{BAC\'}=\\dfrac{AB}{AC\'}=\\dfrac{%d}{\\sqrt{%d}}\\).' % (a, a * a + b * b + c * c), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 23. Đường thẳng vuông góc với mặt phẳng
# =====================================================================
LP = [
    ('Nếu đường thẳng \\(d\\) vuông góc với hai đường thẳng cắt nhau nằm trong \\((P)\\) thì \\(d\\perp(P)\\)', 'Nếu đường thẳng \\(d\\) vuông góc với hai đường thẳng nằm trong \\((P)\\) thì \\(d\\perp(P)\\)'),
    ('Nếu \\(d\\perp(P)\\) thì \\(d\\) vuông góc với mọi đường thẳng nằm trong \\((P)\\)', 'Nếu \\(d\\perp(P)\\) thì \\(d\\) song song với mọi đường thẳng nằm trong \\((P)\\)'),
    ('Có duy nhất một mặt phẳng đi qua một điểm cho trước và vuông góc với một đường thẳng cho trước', 'Có vô số mặt phẳng đi qua một điểm cho trước và vuông góc với một đường thẳng cho trước'),
    ('Hai đường thẳng phân biệt cùng vuông góc với một mặt phẳng thì song song với nhau', 'Hai đường thẳng phân biệt cùng vuông góc với một mặt phẳng thì vuông góc với nhau'),
    ('Hai mặt phẳng phân biệt cùng vuông góc với một đường thẳng thì song song với nhau', 'Hai mặt phẳng phân biệt cùng vuông góc với một đường thẳng thì cắt nhau'),
    ('Nếu \\(a\\parallel(P)\\) và \\(d\\perp(P)\\) thì \\(d\\perp a\\)', 'Nếu \\(a\\parallel(P)\\) và \\(d\\perp(P)\\) thì \\(d\\parallel a\\)'),
]
OABC = 'Cho tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc; đường thẳng đi qua \\(O\\) và vuông góc với \\((ABC)\\) cắt \\((ABC)\\) tại \\(H\\).'
OABC_F = [
    ('NB', '\\(OA\\perp(OBC)\\)', '\\(OA\\perp(ABC)\\)'),
    ('NB', '\\(OA\\perp BC\\)', '\\(OA\\perp AB\\)'),
    ('TH', '\\(BC\\perp(OAH)\\)', '\\(BC\\perp(OAB)\\)'),
    ('TH', '\\(H\\) là trực tâm tam giác \\(ABC\\)', '\\(H\\) là trọng tâm tam giác \\(ABC\\)'),
    ('VD', '\\(\\dfrac{1}{OH^2}=\\dfrac{1}{OA^2}+\\dfrac{1}{OB^2}+\\dfrac{1}{OC^2}\\)', '\\(OH^2=OA^2+OB^2+OC^2\\)'),
    ('VD', '\\(AH\\perp BC\\)', '\\(AH\\perp OA\\)'),
]


@lesson('g11-perp-02')
def _b23():
    def i1(r):
        return pool_mcq(r, LP, 'NB', 'Điều kiện và tính chất của đường thẳng vuông góc với mặt phẳng.')

    def i2(r):     # BC vuông góc mp nào
        k = pick(r, [('BC', '(SAB)'), ('CD', '(SAD)'), ('BD', '(SAC)'), ('AB', '(SAD)'), ('AD', '(SAB)')])
        bad = [x for x in ['(SAB)', '(SAD)', '(SAC)', '(SBC)', '(SCD)', '(SBD)'] if x != k[1]]
        return mcq(r, PYR + ' Đường thẳng \\(%s\\) vuông góc với mặt phẳng nào sau đây?' % k[0], m(k[1]), [m(x) for x in r.sample(bad, 3)],
                   '\\(%s\\) vuông góc với \\(SA\\) và với một đường thẳng cắt \\(SA\\) trong mặt phẳng \\(%s\\).' % k, 'NB')

    def i3(r):
        return fact_mcq(r, PYR, at(23, PYR_F), 'NB')

    def i4(r):
        return fact_mcq(r, OABC, OABC_F, 'NB')

    def i5(r):     # SB theo Pythagore
        a, h = r.randint(1, 9), r.randint(1, 9)
        k, s = simp_sqrt(a * a + h * h)
        good = sym(k, s, 0) if s != 1 else str(k)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\) và \\(SA=%d\\). Độ dài \\(SB\\) bằng' % (a, h), m(good),
                   [m(x) for x in (str(a + h), rt(a * a + 2 * h * h), rt(abs(h * h - a * a)) if h != a else str(2 * a), rt(2 * a * a + h * h))],
                   'Tam giác \\(SAB\\) vuông tại \\(A\\): \\(SB=\\sqrt{%d+%d}\\).' % (h * h, a * a), 'NB')

    def i6(r):
        return pool_mcq(r, LP, 'NB', 'Tính chất của đường thẳng vuông góc với mặt phẳng.')

    def i7(r):     # tam giác vuông tại đâu
        k = pick(r, [('SBC', 'B'), ('SCD', 'D'), ('SAB', 'A'), ('SAC', 'A'), ('SAD', 'A')])
        return mcq(r, PYR + ' Tam giác \\(%s\\) vuông tại' % k[0], m(k[1]), [m(x) for x in ('S', 'C', 'B', 'D', 'A') if x != k[1] and x in k[0] + 'SBCD'][:3] if len([x for x in ('S', 'C', 'B', 'D', 'A') if x != k[1] and x in k[0]]) >= 3 else [m(x) for x in ('S', 'C', 'O', 'B', 'D', 'A') if x != k[1]][:3],
                   'Dùng \\(SA\\perp(ABCD)\\), \\(BC\\perp(SAB)\\), \\(CD\\perp(SAD)\\).', 'NB')

    def i8(r):
        return fact_mcq(r, TRI, at(23, TRI_F), 'NB')

    def i9(r):     # SC
        a, h = r.randint(1, 9), r.randint(1, 9)
        k, s = simp_sqrt(2 * a * a + h * h)
        good = sym(k, s, 0)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Độ dài \\(SC\\) bằng' % (a, h), m(good),
                   [m(x) for x in (rt(a * a + h * h), rt(2 * a * a), str(a + h), rt(3 * a * a + h * h))],
                   '\\(AC=%d\\sqrt2\\), tam giác \\(SAC\\) vuông tại \\(A\\): \\(SC=\\sqrt{%d+%d}\\).' % (a, h * h, 2 * a * a), 'TH')

    def i10(r):
        return fact_mcq(r, OABC, OABC_F, 'TH')

    def i11(r):    # OH
        a, b, c = oh_triple(r)
        inv = F(1, a * a) + F(1, b * b) + F(1, c * c)
        oh2 = 1 / inv
        oh = F(math.isqrt(oh2.numerator), math.isqrt(oh2.denominator))
        return mcq(r, 'Cho tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Đường thẳng đi qua \\(O\\) và vuông góc với \\((ABC)\\) cắt \\((ABC)\\) tại \\(H\\). Độ dài \\(OH\\) bằng' % (a, b, c),
                   m(num(oh)), [m(num(x)) for x in (F(a * b * c, a + b + c), F(a + b + c, 3), oh2, oh * 2)], '\\(\\dfrac{1}{OH^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}+\\dfrac{1}{%d}=%s\\).' % (a * a, b * b, c * c, num(inv)), 'TH')

    def i12(r):
        return fact_mcq(r, PYR, at(23, PYR_F), 'TH')

    def ii1(r):
        return fact_tf(r, PYR, at(23, PYR_F))

    def ii2(r):
        return fact_tf(r, OABC, OABC_F)

    def ii3(r):
        return fact_tf(r, TRI, at(23, TRI_F))

    def ii4(r):    # độ dài
        a, h = r.randint(1, 6), r.randint(1, 6)
        A = tv(r, a * a + h * h, a + h)
        B = TF(r)
        Cc = tv(r, 2 * a * a + h * h, a * a + h * h)
        D = TF(r)
        return tf('Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\) và \\(SA=%d\\).' % (a, h),
                  [('\\(SB^2=%d\\).' % A[0], A[1], 'NB'), ('\\(BC\\perp SB\\).' if B else '\\(BC\\perp SC\\).', B, 'NB'),
                   ('\\(SC^2=%d\\).' % Cc[0], Cc[1], 'TH'),
                   ('Tam giác \\(SBC\\) có diện tích bằng \\(%s\\).' % sym(F(a, 2), a * a + h * h, 0) if D else 'Tam giác \\(SBC\\) có diện tích bằng \\(%s\\).' % sym(F(a, 2), 2 * a * a + h * h, 0), D, 'VD')],
                  '\\(SB^2=%d\\), \\(SC^2=%d\\); \\(BC\\perp(SAB)\\) nên tam giác \\(SBC\\) vuông tại \\(B\\), diện tích \\(\\dfrac12 SB\\cdot BC\\).' % (a * a + h * h, 2 * a * a + h * h))

    def iii1(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính \\(SB\\).' % (a, h), math.sqrt(a * a + h * h), '\\(SB=\\sqrt{%d}\\).' % (a * a + h * h), 'TH')

    def iii2(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính \\(SC\\).' % (a, h), math.sqrt(2 * a * a + h * h), '\\(SC=\\sqrt{%d}\\).' % (2 * a * a + h * h), 'TH')

    def iii3(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        return sa('Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Tính độ dài \\(AB\\).' % (a, b, c), math.sqrt(a * a + b * b), '\\(AB=\\sqrt{OA^2+OB^2}\\).', 'TH')

    def iii4(r):   # diện tích tam giác SBC
        a, h = r.randint(1, 8), r.randint(1, 8)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính diện tích tam giác \\(SBC\\).' % (a, h), a * math.sqrt(a * a + h * h) / 2,
                  'Tam giác \\(SBC\\) vuông tại \\(B\\): \\(S=\\dfrac12\\cdot %d\\cdot\\sqrt{%d}\\).' % (a, a * a + h * h), 'TH')

    def iii5(r):   # OH
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        v = 1 / math.sqrt(1 / a ** 2 + 1 / b ** 2 + 1 / c ** 2)
        return sa('Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Đường thẳng đi qua \\(O\\) và vuông góc với \\((ABC)\\) cắt \\((ABC)\\) tại \\(H\\). Tính độ dài \\(OH\\).' % (a, b, c), v,
                  '\\(\\dfrac{1}{OH^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}+\\dfrac{1}{%d}\\).' % (a * a, b * b, c * c), 'VD')

    def iii6(r):   # đường cao tam giác ABC trong OABC: diện tích ABC
        a, b, c = r.randint(1, 8), r.randint(1, 8), r.randint(1, 8)
        S = 0.5 * math.sqrt((a * b) ** 2 + (b * c) ** 2 + (c * a) ** 2)
        return sa('Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Tính diện tích tam giác \\(ABC\\).' % (a, b, c), S,
                  'Kẻ \\(OK\\perp BC\\) tại \\(K\\): \\(BC\\perp(OAK)\\) nên \\(AK\\perp BC\\); \\(OK=\\dfrac{OB\\cdot OC}{BC}\\), \\(AK=\\sqrt{OA^2+OK^2}\\), \\(S_{ABC}=\\dfrac12 AK\\cdot BC\\).', 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 24. Phép chiếu vuông góc. Góc giữa đường thẳng và mặt phẳng
# =====================================================================
PROJ = [
    ('Hình chiếu vuông góc của một đường thẳng không vuông góc với \\((P)\\) lên \\((P)\\) là một đường thẳng', 'Hình chiếu vuông góc của mọi đường thẳng lên \\((P)\\) đều là một đường thẳng'),
    ('Nếu \\(d\\perp(P)\\) thì góc giữa \\(d\\) và \\((P)\\) bằng \\(90^\\circ\\)', 'Nếu \\(d\\perp(P)\\) thì góc giữa \\(d\\) và \\((P)\\) bằng \\(0^\\circ\\)'),
    ('Nếu \\(d\\parallel(P)\\) thì góc giữa \\(d\\) và \\((P)\\) bằng \\(0^\\circ\\)', 'Nếu \\(d\\parallel(P)\\) thì góc giữa \\(d\\) và \\((P)\\) bằng \\(90^\\circ\\)'),
    ('Góc giữa đường thẳng và mặt phẳng có số đo từ \\(0^\\circ\\) đến \\(90^\\circ\\)', 'Góc giữa đường thẳng và mặt phẳng có số đo từ \\(0^\\circ\\) đến \\(180^\\circ\\)'),
    ('Góc giữa \\(d\\) (cắt, không vuông góc với \\((P)\\)) và \\((P)\\) là góc giữa \\(d\\) và hình chiếu của nó trên \\((P)\\)', 'Góc giữa \\(d\\) và \\((P)\\) là góc giữa \\(d\\) và một đường thẳng bất kì trong \\((P)\\)'),
    ('Định lí ba đường vuông góc: \\(a\\subset(P)\\) vuông góc với \\(b\\) khi và chỉ khi \\(a\\) vuông góc với hình chiếu \\(b\'\\) của \\(b\\) trên \\((P)\\)', 'Định lí ba đường vuông góc: \\(a\\subset(P)\\) vuông góc với \\(b\\) khi và chỉ khi \\(a\\parallel b\'\\) (hình chiếu của \\(b\\) trên \\((P)\\))'),
]


def h_angle(r, table):
    c, s, d = pick(r, table)
    return sym(c, s), d


@lesson('g11-perp-03')
def _b24():
    def i1(r):
        return pool_mcq(r, PROJ, 'NB', 'Phép chiếu vuông góc và góc giữa đường thẳng, mặt phẳng.')

    def i2(r):     # góc là góc nào
        k = pick(r, [('SB', '\\widehat{SBA}', ['\\widehat{SBC}', '\\widehat{BSA}', '\\widehat{SBD}']), ('SC', '\\widehat{SCA}', ['\\widehat{SCB}', '\\widehat{SCD}', '\\widehat{CSA}']),
                     ('SD', '\\widehat{SDA}', ['\\widehat{SDC}', '\\widehat{DSA}', '\\widehat{SDB}']), ('SO', '\\widehat{SOA}', ['\\widehat{SOB}', '\\widehat{OSA}', '\\widehat{SBA}'])])
        return mcq(r, PYR + ' Góc giữa đường thẳng \\(%s\\) và mặt phẳng \\((ABCD)\\) là' % k[0], m(k[1]), [m(x) for x in k[2]],
                   'Hình chiếu của \\(S\\) trên \\((ABCD)\\) là \\(A\\); góc cần tìm là góc giữa \\(%s\\) và hình chiếu của nó.' % k[0], 'NB')

    def i3(r):     # hình chiếu
        k = pick(r, [('SB', 'AB'), ('SC', 'AC'), ('SD', 'AD'), ('SO', 'AO')])
        bad = [x for x in ['AB', 'AC', 'AD', 'AO', 'BC', 'SA'] if x != k[1]]
        return mcq(r, PYR + ' Hình chiếu vuông góc của đường thẳng \\(%s\\) trên \\((ABCD)\\) là' % k[0], m(k[1]), [m(x) for x in r.sample(bad, 3)], 'Hình chiếu của \\(S\\) là \\(A\\).', 'NB')

    def i4(r):     # góc SB, đáy
        h, d = h_angle(r, H_SB)
        return ang_mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\) và \\(SA=%s\\). Góc giữa \\(SB\\) và \\((ABCD)\\) bằng' % h, d,
                       '\\(\\tan\\widehat{SBA}=\\dfrac{SA}{AB}\\).', 'NB')

    def i5(r):
        return pool_mcq(r, PROJ, 'NB', 'Góc giữa đường thẳng và mặt phẳng.')

    def i6(r):     # lập phương: góc với mặt
        k = pick(r, [("AA'", '(ABCD)', 90), ("AB'", '(ABCD)', 45), ("BC'", "(ABCD)", 45), ("A'B", "(BCC'B')", 0), ("AB", "(A'B'C'D')", 0), ("AD'", "(ADD'A')", 0), ("CD'", "(ABCD)", 45)])
        return mcq(r, CUBE + ' Góc giữa đường thẳng \\(%s\\) và mặt phẳng \\(%s\\) bằng' % (k[0], k[1]) if k[2] != 0 else CUBE + ' Góc giữa đường thẳng \\(%s\\) và mặt phẳng \\(%s\\) bằng' % (k[0], k[1]),
                   m(DEG(k[2])), [m(DEG(x)) for x in (0, 30, 45, 60, 90) if x != k[2]][:3], 'Xác định hình chiếu của đường thẳng trên mặt phẳng (hoặc đường thẳng song song/nằm trong mặt phẳng).', 'NB')

    def i7(r):     # góc SC, đáy
        h, d = h_angle(r, H_SC)
        return ang_mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\) và \\(SA=%s\\). Góc giữa \\(SC\\) và \\((ABCD)\\) bằng' % h, d,
                       '\\(AC=a\\sqrt2\\), \\(\\tan\\widehat{SCA}=\\dfrac{SA}{AC}\\).', 'NB')

    def i8(r):
        return fact_mcq(r, PYR, [x for x in PYR_F if 'chiếu' in x[1] or 'Góc' in x[1]] + PYR_F[:3], 'NB')

    def i9(r):     # tam giác đáy đều, SA ⊥, góc SB
        h, d = h_angle(r, H_SB)
        return ang_mcq(r, 'Cho hình chóp \\(S.ABC\\) có đáy là tam giác đều cạnh \\(a\\), \\(SA\\perp(ABC)\\) và \\(SA=%s\\). Góc giữa \\(SC\\) và \\((ABC)\\) bằng' % h, d,
                       '\\(AC=a\\), \\(\\tan\\widehat{SCA}=\\dfrac{SA}{AC}\\).', 'TH')

    def i10(r):    # góc SC với (SAB)
        c, s, d = pick(r, [(1, 2, 30), (F(1, 3), 3, None), (1, 1, None)])
        if d is None:   # SA = a: tan = 1/√2 → không đẹp; dùng góc SD với đáy
            return ang_mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\) và \\(SA=%s\\). Góc giữa \\(SD\\) và \\((ABCD)\\) bằng' % sym(c, s), 45 if s == 1 else 30,
                           '\\(\\tan\\widehat{SDA}=\\dfrac{SA}{AD}\\).', 'TH')
        return ang_mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\) và \\(SA=a\\sqrt2\\). Góc giữa \\(SC\\) và mặt phẳng \\((SAB)\\) bằng', 30,
                       '\\(BC\\perp(SAB)\\) nên góc cần tìm là \\(\\widehat{CSB}\\); \\(SB=a\\sqrt3\\), \\(\\tan\\widehat{CSB}=\\dfrac{BC}{SB}=\\dfrac{1}{\\sqrt3}\\).', 'TH')

    def i11(r):    # lăng trụ đứng: góc A'B với đáy
        h, d = h_angle(r, H_SB)
        return ang_mcq(r, 'Cho hình lăng trụ \\(ABC.A\'B\'C\'\\) có đáy là tam giác đều cạnh \\(a\\), \\(AA\'\\perp(ABC)\\) và \\(AA\'=%s\\). Góc giữa \\(A\'B\\) và mặt phẳng \\((ABC)\\) bằng' % h, d,
                       '\\(AA\'\\perp(ABC)\\), góc cần tìm là \\(\\widehat{A\'BA}\\), \\(\\tan\\widehat{A\'BA}=\\dfrac{AA\'}{AB}\\).', 'TH')

    def i12(r):
        return fact_mcq(r, TRI, at(24, TRI_F), 'TH')

    def ii1(r):
        c, s, dSB = pick(r, H_SB)
        h = sym(c, s)
        return pool_tf(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\) và \\(SA=%s\\).' % h, [
            ('Hình chiếu vuông góc của \\(SB\\) trên \\((ABCD)\\) là \\(AB\\)', 'Hình chiếu vuông góc của \\(SB\\) trên \\((ABCD)\\) là \\(BC\\)', 'NB'),
            ('Góc giữa \\(SB\\) và \\((ABCD)\\) là \\(\\widehat{SBA}\\)', 'Góc giữa \\(SB\\) và \\((ABCD)\\) là \\(\\widehat{SBC}\\)', 'NB'),
            ('Góc giữa \\(SB\\) và \\((ABCD)\\) bằng \\(%d^\\circ\\)' % dSB, 'Góc giữa \\(SB\\) và \\((ABCD)\\) bằng \\(%d^\\circ\\)' % pick(r, [x for x in ANG if x != dSB]), 'TH'),
            ('\\(\\tan\\) của góc giữa \\(SC\\) và \\((ABCD)\\) bằng \\(%s\\)' % tan_sc(c, s),
             '\\(\\tan\\) của góc giữa \\(SC\\) và \\((ABCD)\\) bằng \\(%s\\)' % sym(c, s, 0), 'VD')],
            '\\(\\tan\\widehat{SBA}=\\dfrac{SA}{a}=%s\\); \\(\\tan\\widehat{SCA}=\\dfrac{SA}{a\\sqrt2}=%s\\).' % (sym(c, s, 0), tan_sc(c, s)))

    def ii2(r):
        return pool_tf(r, CUBE, [
            ('Góc giữa \\(AA\'\\) và \\((ABCD)\\) bằng \\(90^\\circ\\)', 'Góc giữa \\(AA\'\\) và \\((ABCD)\\) bằng \\(0^\\circ\\)', 'NB'),
            ('Hình chiếu vuông góc của \\(A\'C\\) trên \\((ABCD)\\) là \\(AC\\)', 'Hình chiếu vuông góc của \\(A\'C\\) trên \\((ABCD)\\) là \\(BC\\)', 'NB'),
            ('Góc giữa \\(AB\'\\) và \\((ABCD)\\) bằng \\(45^\\circ\\)', 'Góc giữa \\(AB\'\\) và \\((ABCD)\\) bằng \\(60^\\circ\\)', 'TH'),
            ('\\(\\tan\\) của góc giữa \\(A\'C\\) và \\((ABCD)\\) bằng \\(\\dfrac{\\sqrt2}{2}\\)', '\\(\\tan\\) của góc giữa \\(A\'C\\) và \\((ABCD)\\) bằng \\(\\sqrt2\\)', 'VD')],
            'Với cạnh \\(a\\): \\(AC=a\\sqrt2\\), \\(\\tan\\widehat{A\'CA}=\\dfrac{a}{a\\sqrt2}=\\dfrac{\\sqrt2}{2}\\).')

    def ii3(r):
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [PROJ[1] + ('NB',), PROJ[3] + ('NB',), PROJ[4] + ('TH',), PROJ[5] + ('VD',)],
                       'Định nghĩa góc giữa đường thẳng và mặt phẳng; định lí ba đường vuông góc.')

    def ii4(r):
        return fact_tf(r, TRI, at(24, TRI_F))

    def iii1(r):
        n_ = r.randint(1, 9); c, s_, d = pick(r, H_SB); h = sym(F(c) * n_, s_, 0)
        return short('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Tính số đo (độ) góc giữa \\(SB\\) và \\((ABCD)\\).' % (n_, h), d, '\\(\\tan\\widehat{SBA}=\\dfrac{SA}{AB}\\).', 'TH')

    def iii2(r):
        n_ = r.randint(1, 9); c, s_, d = pick(r, H_SC); h = sym(F(c) * n_, s_, 0)
        return short('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Tính số đo (độ) góc giữa \\(SC\\) và \\((ABCD)\\).' % (n_, h), d, '\\(\\tan\\widehat{SCA}=\\dfrac{SA}{a\\sqrt2}\\).', 'TH')

    def iii3(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        v = math.degrees(math.atan(h / a))
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính số đo (độ) góc giữa \\(SB\\) và \\((ABCD)\\).' % (a, h), v,
                  '\\(\\tan\\widehat{SBA}=\\dfrac{%d}{%d}\\).' % (h, a), 'TH')

    def iii4(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        v = math.degrees(math.atan(c / math.sqrt(a * a + b * b)))
        return sa('Hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%d\\), \\(AD=%d\\), \\(AA\'=%d\\). Tính số đo (độ) góc giữa \\(A\'C\\) và \\((ABCD)\\).' % (a, b, c), v,
                  '\\(\\tan\\widehat{A\'CA}=\\dfrac{%d}{\\sqrt{%d}}\\).' % (c, a * a + b * b), 'TH')

    def iii5(r):   # SC và (SAB)
        a, h = r.randint(1, 9), r.randint(1, 9)
        v = math.degrees(math.atan(a / math.sqrt(a * a + h * h)))
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính số đo (độ) góc giữa \\(SC\\) và mặt phẳng \\((SAB)\\).' % (a, h), v,
                  '\\(BC\\perp(SAB)\\): góc cần tìm là \\(\\widehat{CSB}\\), \\(\\tan\\widehat{CSB}=\\dfrac{%d}{\\sqrt{%d}}\\).' % (a, a * a + h * h), 'VD')

    def iii6(r):   # chóp đều: góc cạnh bên và đáy
        a, l = r.randint(2, 8), r.randint(2, 12)
        if l * l <= a * a / 2:
            raise ValueError
        v = math.degrees(math.acos((a / math.sqrt(2)) / l))
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), các cạnh bên cùng bằng \\(%d\\). Tính số đo (độ) góc giữa cạnh bên và mặt đáy.' % (a, l), v,
                  'Gọi \\(O\\) là tâm đáy: \\(SO\\perp AC\\), \\(SO\\perp BD\\) nên \\(SO\\perp(ABCD)\\); \\(OA=\\dfrac{%d\\sqrt2}{2}\\), \\(\\cos\\widehat{SAO}=\\dfrac{OA}{SA}\\).' % a, 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def tan_sc(c, s):
    """SA = c·a·√s → tan(SCA) = c√s/√2 = c√(2s)/2"""
    k, t = simp_sqrt(2 * s)
    return sym(F(c) * k / 2, t, 0)


# =====================================================================
# Bài 25. Hai mặt phẳng vuông góc
# =====================================================================
PP = [
    ('Hai mặt phẳng vuông góc nếu góc giữa chúng bằng \\(90^\\circ\\)', 'Hai mặt phẳng vuông góc nếu chúng không có điểm chung'),
    ('Nếu mặt phẳng \\((P)\\) chứa một đường thẳng vuông góc với \\((Q)\\) thì \\((P)\\perp(Q)\\)', 'Nếu mặt phẳng \\((P)\\) chứa một đường thẳng song song với \\((Q)\\) thì \\((P)\\perp(Q)\\)'),
    ('Hai mặt phẳng cắt nhau cùng vuông góc với mặt phẳng thứ ba thì giao tuyến của chúng vuông góc với mặt phẳng thứ ba', 'Hai mặt phẳng cùng vuông góc với mặt phẳng thứ ba thì song song với nhau'),
    ('Hình lăng trụ đứng có các mặt bên vuông góc với mặt đáy', 'Hình lăng trụ đứng có các mặt bên là hình vuông'),
    ('Hình hộp chữ nhật có các mặt là hình chữ nhật', 'Hình hộp chữ nhật có các mặt là hình vuông'),
    ('Hình chóp đều có đáy là đa giác đều và chân đường cao trùng với tâm của đáy', 'Hình chóp đều có tất cả các cạnh bằng nhau'),
    ('Nếu \\((P)\\perp(Q)\\) thì đường thẳng nằm trong \\((P)\\) và vuông góc với giao tuyến sẽ vuông góc với \\((Q)\\)', 'Nếu \\((P)\\perp(Q)\\) thì mọi đường thẳng nằm trong \\((P)\\) đều vuông góc với \\((Q)\\)'),
]


@lesson('g11-perp-04')
def _b25():
    def i1(r):
        return pool_mcq(r, PP, 'NB', 'Điều kiện, tính chất của hai mặt phẳng vuông góc; hình lăng trụ đứng, hình chóp đều.')

    def i2(r):
        k = pick(r, [('(SAB)', ['(SBC)', '(SAD)', '(ABCD)']), ('(SBC)', ['(SAB)']), ('(SCD)', ['(SAD)']), ('(SAC)', ['(SBD)', '(ABCD)'])])
        good = pick(r, k[1])
        allp = ['(SAB)', '(SBC)', '(SCD)', '(SAD)', '(SAC)', '(SBD)', '(ABCD)']
        perp = {('(SAB)', '(SBC)'), ('(SAB)', '(SAD)'), ('(SAB)', '(ABCD)'), ('(SAD)', '(SCD)'), ('(SAD)', '(ABCD)'), ('(SAC)', '(SBD)'), ('(SAC)', '(ABCD)')}
        isp = lambda x, y: (x, y) in perp or (y, x) in perp
        bad = [x for x in allp if x != k[0] and not isp(k[0], x)]
        if len(bad) < 3:
            raise ValueError
        return mcq(r, PYR + ' Mặt phẳng \\(%s\\) vuông góc với mặt phẳng nào sau đây?' % k[0], m(good), [m(x) for x in r.sample(bad, 3)],
                   'Một mặt phẳng chứa đường thẳng vuông góc với mặt phẳng kia (\\(SA\\), \\(BC\\), \\(CD\\) hoặc \\(BD\\)).', 'NB')

    def i3(r):
        return pool_mcq(r, PP, 'NB', 'Hai mặt phẳng vuông góc.')

    def i4(r):     # góc nhị diện SBC đáy
        h, d = h_angle(r, H_SB)
        return ang_mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Góc giữa hai mặt phẳng \\((SBC)\\) và \\((ABCD)\\) bằng' % h, d,
                       '\\(BC\\perp(SAB)\\) nên góc cần tìm là \\(\\widehat{SBA}\\), \\(\\tan\\widehat{SBA}=\\dfrac{SA}{AB}\\).', 'NB')

    def i5(r):
        k = pick(r, [('(SBC)', '(ABCD)', '\\widehat{SBA}', ['\\widehat{SCA}', '\\widehat{SCB}', '\\widehat{BSA}']), ('(SCD)', '(ABCD)', '\\widehat{SDA}', ['\\widehat{SCA}', '\\widehat{SDC}', '\\widehat{SCD}']),
                     ('(SBD)', '(ABCD)', '\\widehat{SOA}', ['\\widehat{SBA}', '\\widehat{SDA}', '\\widehat{SBO}'])])
        return mcq(r, PYR + ' Góc giữa hai mặt phẳng \\(%s\\) và \\(%s\\) là' % (k[0], k[1]), m(k[2]), [m(x) for x in k[3]],
                   'Tìm giao tuyến, rồi hai đường thẳng nằm trong hai mặt phẳng cùng vuông góc với giao tuyến tại một điểm.', 'NB')

    def i6(r):
        return fact_mcq(r, PYR, [x for x in PYR_F if 'perp(' in x[1] or 'Góc giữa hai' in x[1]], 'NB')

    def i7(r):     # lập phương: góc nhị diện
        k = pick(r, [("(ABCD)", "(A'B'C'D')", 0), ("(ABCD)", "(ADD'A')", 90), ("(ACC'A')", "(BDD'B')", 90), ("(ABC'D')", "(ABCD)", 45), ("(A'BCD')", "(ABCD)", 45)])
        return mcq(r, CUBE + ' Góc giữa hai mặt phẳng \\(%s\\) và \\(%s\\) bằng' % (k[0], k[1]), m(DEG(k[2])), [m(DEG(x)) for x in (0, 30, 45, 60, 90) if x != k[2]][:3],
                   'Xét giao tuyến và hai đường thẳng vuông góc với giao tuyến nằm trong hai mặt phẳng.', 'NB')

    def i8(r):     # đường chéo hình hộp chữ nhật
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        k, s = simp_sqrt(a * a + b * b + c * c)
        return mcq(r, 'Hình hộp chữ nhật có ba kích thước \\(%d, %d, %d\\). Độ dài đường chéo của hình hộp bằng' % (a, b, c), m(sym(k, s, 0)),
                   [m(x) for x in (str(a + b + c), rt(a * a + b * b), rt(a * a + b * b + c * c + 2), rt(a * a + b * b + c * c + 1))],
                   'Đường chéo \\(=\\sqrt{%d+%d+%d}\\).' % (a * a, b * b, c * c), 'NB')

    def i9(r):     # góc (SBD), đáy
        h, d = h_angle(r, H_SO)
        return ang_mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\) tâm \\(O\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Góc giữa hai mặt phẳng \\((SBD)\\) và \\((ABCD)\\) bằng' % h, d,
                       '\\(BD\\perp(SAC)\\) nên góc cần tìm là \\(\\widehat{SOA}\\); \\(AO=\\dfrac{a\\sqrt2}{2}\\).', 'TH')

    def i10(r):    # chóp đều: góc mặt bên và đáy
        c, s, d = pick(r, [(F(1, 2), 1, 45), (F(1, 2), 3, 60), (F(1, 6), 3, 30)])
        return ang_mcq(r, 'Cho hình chóp tứ giác đều \\(S.ABCD\\) có cạnh đáy \\(a\\) và chiều cao \\(%s\\). Góc giữa mặt bên và mặt đáy bằng' % sym(c, s), d,
                       'Gọi \\(M\\) là trung điểm \\(CD\\): góc cần tìm là \\(\\widehat{SMO}\\), \\(OM=\\dfrac a2\\), \\(\\tan\\widehat{SMO}=\\dfrac{SO}{OM}\\).', 'TH')

    def i11(r):
        return fact_mcq(r, TRI, [x for x in TRI_F if 'perp(' in x[1] or 'hai mặt' in x[1]], 'TH')

    def i12(r):    # lăng trụ đứng tam giác đều: góc (A'BC),(ABC)
        c, s, d = pick(r, [(F(1, 2), 3, 45), (F(3, 2), 1, 60), (F(1, 2), 1, 30)])
        return ang_mcq(r, 'Cho lăng trụ đứng \\(ABC.A\'B\'C\'\\) có đáy là tam giác đều cạnh \\(a\\), \\(AA\'=%s\\). Góc giữa hai mặt phẳng \\((A\'BC)\\) và \\((ABC)\\) bằng' % sym(c, s), d,
                       'Gọi \\(M\\) là trung điểm \\(BC\\): góc cần tìm là \\(\\widehat{A\'MA}\\), \\(AM=\\dfrac{a\\sqrt3}{2}\\), \\(\\tan\\widehat{A\'MA}=\\dfrac{AA\'}{AM}\\).', 'TH')

    def ii1(r):
        return fact_tf(r, PYR, [x for x in PYR_F if x[0] != 'NB' or 'perp' in x[1]])

    def ii2(r):
        a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
        A = tv(r, a * a + b * b, a + b)
        B = TF(r)
        Cc = tv(r, a * a + b * b + c * c, a * a + b * b)
        D = tv(r, 2 * (a * b + b * c + c * a), a * b + b * c + c * a)
        return tf('Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%d\\), \\(AD=%d\\), \\(AA\'=%d\\).' % (a, b, c),
                  [('\\(AC^2=%d\\).' % A[0], A[1], 'NB'), ('\\((ABB\'A\')\\perp(ABCD)\\).' if B else '\\((ABB\'A\')\\parallel(ABCD)\\).', B, 'NB'),
                   ('\\(AC\'^2=%d\\).' % Cc[0], Cc[1], 'TH'), ('Tổng diện tích các mặt của hình hộp bằng \\(%d\\).' % D[0], D[1], 'VD')],
                  '\\(AC^2=%d\\), \\(AC\'^2=%d\\); diện tích toàn phần \\(2(ab+bc+ca)=%d\\).' % (a * a + b * b, a * a + b * b + c * c, 2 * (a * b + b * c + c * a)))

    def ii3(r):
        c, s, dSB = pick(r, H_SB)
        h = sym(c, s)
        k, t = simp_sqrt(2 * s)
        tso = sym(F(c) * k, t, 0)   # tan SOA = SA/(a√2/2) = c√s·√2
        return pool_tf(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\) tâm \\(O\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\).' % h, [
            ('\\((SAB)\\perp(ABCD)\\)', '\\((SBC)\\perp(ABCD)\\)', 'NB'),
            ('Góc giữa \\((SBC)\\) và \\((ABCD)\\) là \\(\\widehat{SBA}\\)', 'Góc giữa \\((SBC)\\) và \\((ABCD)\\) là \\(\\widehat{SCA}\\)', 'NB'),
            ('Góc giữa \\((SBC)\\) và \\((ABCD)\\) bằng \\(%d^\\circ\\)' % dSB, 'Góc giữa \\((SBC)\\) và \\((ABCD)\\) bằng \\(%d^\\circ\\)' % pick(r, [x for x in ANG if x != dSB]), 'TH'),
            ('\\(\\tan\\) góc giữa \\((SBD)\\) và \\((ABCD)\\) bằng \\(%s\\)' % tso, '\\(\\tan\\) góc giữa \\((SBD)\\) và \\((ABCD)\\) bằng \\(%s\\)' % sym(c, s, 0), 'VD')],
            '\\(\\tan\\widehat{SBA}=%s\\); \\(\\tan\\widehat{SOA}=\\dfrac{SA}{AO}=%s\\).' % (sym(c, s, 0), tso))

    def ii4(r):
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [PP[1] + ('NB',), PP[3] + ('NB',), PP[2] + ('TH',), PP[6] + ('VD',)],
                       'Điều kiện và tính chất của hai mặt phẳng vuông góc.')

    def iii1(r):
        n_ = r.randint(1, 9); c, s_, d = pick(r, H_SB); h = sym(F(c) * n_, s_, 0)
        return short('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Tính số đo (độ) góc giữa \\((SCD)\\) và \\((ABCD)\\).' % (n_, h), d,
                     '\\(CD\\perp(SAD)\\): góc cần tìm là \\(\\widehat{SDA}\\).', 'TH')

    def iii2(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        return sa('Tính độ dài đường chéo của hình hộp chữ nhật có ba kích thước \\(%d, %d, %d\\).' % (a, b, c), math.sqrt(a * a + b * b + c * c), '\\(\\sqrt{%d}\\).' % (a * a + b * b + c * c), 'TH')

    def iii3(r):
        n_ = r.randint(1, 9) * 2; c, s_, d = pick(r, H_SO); h = sym(F(c) * n_, s_, 0)
        return short('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\) tâm \\(O\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Tính số đo (độ) góc giữa \\((SBD)\\) và \\((ABCD)\\).' % (n_, h), d,
                     'Góc \\(\\widehat{SOA}\\), \\(\\tan\\widehat{SOA}=\\dfrac{SA}{AO}\\).', 'TH')

    def iii4(r):
        a, h = r.randint(2, 10), r.randint(1, 10)
        v = math.degrees(math.atan(h / (a / 2)))
        return sa('Hình chóp tứ giác đều \\(S.ABCD\\) có cạnh đáy \\(%d\\) và chiều cao \\(%d\\). Tính số đo (độ) góc giữa mặt bên và mặt đáy.' % (a, h), v,
                  '\\(\\tan\\widehat{SMO}=\\dfrac{%d}{%s}\\) với \\(M\\) là trung điểm cạnh đáy.' % (h, num(F(a, 2))), 'TH')

    def iii5(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        v = math.degrees(math.atan(h / (a * math.sqrt(2) / 2)))
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính số đo (độ) góc giữa \\((SBD)\\) và \\((ABCD)\\).' % (a, h), v,
                  '\\(\\tan\\widehat{SOA}=\\dfrac{%d}{%d\\sqrt2/2}\\).' % (h, a), 'VD')

    def iii6(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        v = math.degrees(math.atan(h / (a * math.sqrt(3) / 2)))
        return sa('Lăng trụ đứng \\(ABC.A\'B\'C\'\\) có đáy là tam giác đều cạnh \\(%d\\), \\(AA\'=%d\\). Tính số đo (độ) góc giữa hai mặt phẳng \\((A\'BC)\\) và \\((ABC)\\).' % (a, h), v,
                  '\\(\\tan\\widehat{A\'MA}=\\dfrac{%d}{%d\\sqrt3/2}\\), \\(M\\) là trung điểm \\(BC\\).' % (h, a), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 26. Khoảng cách trong không gian
# =====================================================================
CUBE_D = [  # (mô tả, giá trị dạng sym, giải thích)
    ("từ \\(A\\) đến mặt phẳng \\((BCC'B')\\)", (1, 1), "\\(AB\\perp(BCC'B')\\), khoảng cách bằng \\(AB\\)."),
    ("giữa hai mặt phẳng \\((ABCD)\\) và \\((A'B'C'D')\\)", (1, 1), "Bằng độ dài cạnh bên \\(AA'\\)."),
    ("giữa hai đường thẳng \\(AA'\\) và \\(BD\\)", (F(1, 2), 2), "\\(AO\\perp AA'\\), \\(AO\\perp BD\\) (\\(O\\) là tâm đáy): \\(AO=\\dfrac{a\\sqrt2}{2}\\)."),
    ("từ \\(A\\) đến mặt phẳng \\((BDD'B')\\)", (F(1, 2), 2), "\\(AO\\perp(BDD'B')\\), \\(AO=\\dfrac{a\\sqrt2}{2}\\)."),
    ("giữa hai đường thẳng \\(AB\\) và \\(C'D'\\)", (1, 2), "Bằng \\(AD'=a\\sqrt2\\)."),
    ("giữa hai đường thẳng \\(BD\\) và \\(B'D'\\)", (1, 1), "Bằng \\(BB'=a\\)."),
    ("từ \\(A\\) đến đường thẳng \\(CC'\\)", (1, 2), "Bằng \\(AC=a\\sqrt2\\)."),
    ("từ \\(A\\) đến mặt phẳng \\((A'BD)\\)", (F(1, 3), 3), "Tứ diện \\(A.A'BD\\) có ba cạnh đôi một vuông góc bằng \\(a\\): \\(\\dfrac{1}{d^2}=\\dfrac{3}{a^2}\\)."),
    ("giữa hai đường thẳng \\(AB\\) và \\(CC'\\)", (1, 1), "Bằng \\(BC=a\\)."),
]
CUBE_DVALS = [(1, 1), (F(1, 2), 2), (1, 2), (F(1, 3), 3), (1, 3), (F(1, 2), 1)]


@lesson('g11-perp-05')
def _b26():
    def cube_d(r, lv):
        d, (c, s), sol = pick(r, CUBE_D)
        return mcq(r, 'Cho hình lập phương \\(ABCD.A\'B\'C\'D\'\\) cạnh \\(a\\). Khoảng cách %s bằng' % d, m(sym(c, s)), [m(sym(x, y)) for x, y in CUBE_DVALS if (x, y) != (c, s)][:4], sol, lv)

    def i1(r):
        return cube_d(r, 'NB')

    def i2(r):     # d(S, đáy) / d(C,(SAB)) / d(B,(SAC))
        k = pick(r, [('từ \\(S\\) đến \\((ABCD)\\)', 'SA', ['SB', 'SC', 'SO']), ('từ \\(C\\) đến \\((SAB)\\)', 'CB', ['CA', 'CS', 'CD']), ('từ \\(B\\) đến \\((SAC)\\)', 'BO', ['BA', 'BS', 'BC']),
                     ('từ \\(D\\) đến \\((SAB)\\)', 'DA', ['DB', 'DS', 'DC'])])
        return mcq(r, PYR + ' Khoảng cách %s bằng độ dài đoạn' % k[0], m(k[1]), [m(x) for x in k[2]],
                   '\\(%s\\) vuông góc với mặt phẳng tương ứng.' % k[1], 'NB')

    def i3(r):
        return pool_mcq(r, [
            ('Khoảng cách giữa hai mặt phẳng song song bằng khoảng cách từ một điểm bất kì của mặt phẳng này đến mặt phẳng kia', 'Khoảng cách giữa hai mặt phẳng song song bằng khoảng cách giữa hai điểm bất kì thuộc hai mặt phẳng'),
            ('Khoảng cách giữa đường thẳng và mặt phẳng song song bằng khoảng cách từ một điểm bất kì của đường thẳng đến mặt phẳng', 'Khoảng cách giữa đường thẳng và mặt phẳng song song luôn bằng 0'),
            ('Đường vuông góc chung của hai đường thẳng chéo nhau vuông góc và cắt cả hai đường thẳng đó', 'Đường vuông góc chung của hai đường thẳng chéo nhau song song với một trong hai đường thẳng đó'),
            ('Khoảng cách từ \\(M\\) đến \\((P)\\) bằng \\(MH\\) với \\(H\\) là hình chiếu vuông góc của \\(M\\) trên \\((P)\\)', 'Khoảng cách từ \\(M\\) đến \\((P)\\) bằng \\(MN\\) với \\(N\\) là điểm bất kì thuộc \\((P)\\)'),
            ('Khoảng cách giữa hai đường thẳng chéo nhau bằng độ dài đoạn vuông góc chung', 'Khoảng cách giữa hai đường thẳng chéo nhau bằng 0'),
        ], 'NB', 'Các khái niệm khoảng cách trong không gian.')

    def i4(r):
        return cube_d(r, 'NB')

    def i5(r):     # d(S,(ABCD)) số
        a, h = r.randint(1, 9), r.randint(1, 9)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Khoảng cách từ \\(C\\) đến mặt phẳng \\((SAB)\\) bằng' % (a, h),
                   m(str(a)), [m(x) for x in (str(h), sym(a, 2, 0), sym(1, a * a + h * h, 0) if a * a + h * h != a * a else str(a + 1))] if h != a else [m(x) for x in (sym(a, 2, 0), str(2 * a), sym(a, 3, 0))],
                   '\\(CB\\perp(SAB)\\), khoảng cách bằng \\(CB=%d\\).' % a, 'NB')

    def i6(r):     # d(B,(SAC)) = a√2/2
        a = r.randint(1, 9)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\). Khoảng cách từ \\(B\\) đến mặt phẳng \\((SAC)\\) bằng' % a, m(sym(F(a, 2), 2, 0)),
                   [m(x) for x in (sym(a, 2, 0), str(a), sym(F(a, 2), 3, 0))], '\\(BO\\perp(SAC)\\), \\(BO=\\dfrac{BD}{2}=\\dfrac{%d\\sqrt2}{2}\\).' % a, 'NB')

    def i7(r):     # OH tứ diện vuông
        return fact_mcq(r, OABC, OABC_F, 'NB')

    def i8(r):
        return cube_d(r, 'NB')

    def i9(r):     # d(A,(SBC)) = ha/√(h²+a²)
        c, s = pick(r, [(1, 1), (1, 3), (F(1, 3), 3), (1, 2)])
        # h = c a √s, d = h a / √(h² + a²) = c√s a / √(c² s + 1)
        h2 = F(c) ** 2 * s
        den = h2 + 1   # (·a²)
        d2 = h2 / den   # (·a²)
        k1, s1 = simp_sqrt(d2.numerator * d2.denominator)
        val = sym(F(k1, d2.denominator), s1)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Khoảng cách từ \\(A\\) đến mặt phẳng \\((SBC)\\) bằng' % sym(c, s), m(val),
                   [m(sym(x, y)) for x, y in [(1, 1), (F(1, 2), 2), (F(1, 2), 3), (F(1, 2), 1), (F(1, 3), 3), (1, 2)] if sym(x, y) != val][:3],
                   'Kẻ \\(AH\\perp SB\\): \\(AH\\perp(SBC)\\) và \\(\\dfrac{1}{AH^2}=\\dfrac{1}{SA^2}+\\dfrac{1}{AB^2}\\).', 'TH')

    def i10(r):
        return cube_d(r, 'TH')

    def i11(r):    # tứ diện vuông
        a, b, c = oh_triple(r)
        inv = F(1, a * a) + F(1, b * b) + F(1, c * c)
        oh2 = 1 / inv
        if math.isqrt(oh2.numerator) ** 2 != oh2.numerator or math.isqrt(oh2.denominator) ** 2 != oh2.denominator:
            raise ValueError
        oh = F(math.isqrt(oh2.numerator), math.isqrt(oh2.denominator))
        return mcq(r, 'Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Khoảng cách từ \\(O\\) đến \\((ABC)\\) bằng' % (a, b, c), m(num(oh)),
                   [m(num(x)) for x in (oh * 2, F(a + b + c, 3), oh2, oh + 1)], '\\(\\dfrac{1}{OH^2}=%s\\).' % num(inv), 'TH')

    def i12(r):    # khoảng cách giữa AB và SD (= d(A,(SCD)))? → d(AB,(SCD)) = d(A,(SCD))
        c, s = pick(r, [(1, 1), (1, 3), (F(1, 3), 3)])
        h2 = F(c) ** 2 * s
        d2 = h2 / (h2 + 1)
        k1, s1 = simp_sqrt(d2.numerator * d2.denominator)
        val = sym(F(k1, d2.denominator), s1)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\), \\(SA=%s\\). Khoảng cách giữa hai đường thẳng \\(AB\\) và \\(SD\\) bằng' % sym(c, s), m(val),
                   [m(sym(x, y)) for x, y in [(1, 1), (F(1, 2), 2), (F(1, 2), 3), (F(1, 2), 1), (1, 2)] if sym(x, y) != val][:3],
                   '\\(AB\\perp(SAD)\\); kẻ \\(AH\\perp SD\\) thì \\(AH\\) là đoạn vuông góc chung, \\(\\dfrac{1}{AH^2}=\\dfrac{1}{SA^2}+\\dfrac{1}{AD^2}\\).', 'TH')

    def ii1(r):
        ps = r.sample(CUBE_D, 4)
        items = []
        for (d, (c, s), sol), lv in zip(ps, ('NB', 'NB', 'TH', 'VD')):
            w = pick(r, [(x, y) for x, y in CUBE_DVALS if (x, y) != (c, s)])
            items.append(('Khoảng cách %s bằng \\(%s\\)' % (d, sym(c, s)), 'Khoảng cách %s bằng \\(%s\\)' % (d, sym(*w)), lv))
        return pool_tf(r, 'Cho hình lập phương \\(ABCD.A\'B\'C\'D\'\\) cạnh \\(a\\).', items, ' '.join(x[2] for x in ps))

    def ii2(r):
        a, h = r.randint(1, 6), r.randint(1, 6)
        A = tv(r, h, a)
        B = tv(r, a, h) if a != h else (a, True)
        Cc = TF(r)
        d2 = F(a * a * h * h, a * a + h * h)
        D = tv(r, d2, F(a * h, 2))
        return tf('Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\).' % (a, h),
                  [('\\(d(S,(ABCD))=%d\\).' % A[0], A[1] or a == h, 'NB'), ('\\(d(C,(SAB))=%d\\).' % B[0], B[1], 'NB'),
                   ('\\(d(B,(SAC))=%s\\).' % (sym(F(a, 2), 2, 0) if Cc else sym(a, 2, 0)), Cc, 'TH'),
                   ('Bình phương khoảng cách từ \\(A\\) đến \\((SBC)\\) bằng \\(%s\\).' % num(D[0]), D[1], 'VD')],
                  '\\(SA\\perp(ABCD)\\), \\(CB\\perp(SAB)\\), \\(BO\\perp(SAC)\\); \\(\\dfrac{1}{d^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}\\) nên \\(d^2=%s\\).' % (h * h, a * a, num(d2)))

    def ii3(r):
        return fact_tf(r, OABC, OABC_F)

    def ii4(r):    # hình hộp chữ nhật
        return _ii4b(r, r.randint(1, 6), r.randint(1, 6), r.randint(1, 6))

    def iii1(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính khoảng cách từ \\(A\\) đến \\((SBC)\\).' % (a, h), a * h / math.sqrt(a * a + h * h),
                  '\\(\\dfrac{1}{d^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}\\).' % (h * h, a * a), 'TH')

    def iii2(r):
        a = r.randint(1, 12)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\). Tính khoảng cách từ \\(B\\) đến \\((SAC)\\).' % a, a * math.sqrt(2) / 2, '\\(BO=\\dfrac{%d\\sqrt2}{2}\\).' % a, 'TH')

    def iii3(r):
        a = r.randint(1, 12)
        return sa('Hình lập phương \\(ABCD.A\'B\'C\'D\'\\) có cạnh bằng \\(%d\\). Tính khoảng cách giữa hai đường thẳng \\(AB\\) và \\(C\'D\'\\).' % a, a * math.sqrt(2), '\\(AD\'=%d\\sqrt2\\).' % a, 'TH')

    def iii4(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        return sa('Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Tính khoảng cách từ \\(O\\) đến \\((ABC)\\).' % (a, b, c), 1 / math.sqrt(1 / a ** 2 + 1 / b ** 2 + 1 / c ** 2),
                  '\\(\\dfrac{1}{d^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}+\\dfrac{1}{%d}\\).' % (a * a, b * b, c * c), 'TH')

    def iii5(r):
        a = r.randint(1, 12)
        return sa('Hình lập phương \\(ABCD.A\'B\'C\'D\'\\) có cạnh bằng \\(%d\\). Tính khoảng cách từ \\(A\\) đến mặt phẳng \\((A\'BD)\\).' % a, a / math.sqrt(3), '\\(d=\\dfrac{%d}{\\sqrt3}\\).' % a, 'VD')

    def iii6(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính khoảng cách giữa hai đường thẳng \\(AB\\) và \\(SD\\).' % (a, h), a * h / math.sqrt(a * a + h * h),
                  '\\(AB\\perp(SAD)\\); kẻ \\(AH\\perp SD\\), \\(AH\\) là đoạn vuông góc chung: \\(\\dfrac{1}{AH^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}\\).' % (h * h, a * a), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def _ii4b(r, a, b, c):
    d2 = F(a * a * b * b, a * a + b * b)
    A = tv(r, c, c + 1)
    B = tv(r, a, a + 1)
    Cc = tv(r, d2, F(a * b, 2) if F(a * b, 2) != d2 else d2 + 1)
    D = tv(r, b, b + 1)
    return tf('Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\) có \\(AB=%d\\), \\(AD=%d\\), \\(AA\'=%d\\).' % (a, b, c),
              [('Khoảng cách giữa \\((ABCD)\\) và \\((A\'B\'C\'D\')\\) bằng \\(%d\\).' % A[0], A[1], 'NB'),
               ('Khoảng cách từ \\(B\\) đến \\((ADD\'A\')\\) bằng \\(%d\\).' % B[0], B[1], 'NB'),
               ('Bình phương khoảng cách từ \\(A\\) đến đường thẳng \\(BD\\) bằng \\(%s\\).' % num(Cc[0]), Cc[1], 'TH'),
               ('Khoảng cách giữa hai đường thẳng \\(AA\'\\) và \\(CD\\) bằng \\(%d\\).' % D[0], D[1], 'VD')],
              '\\(d=AA\'=%d\\); \\(BA\\perp(ADD\'A\')\\) nên \\(d=%d\\); trong tam giác vuông \\(ABD\\): \\(\\dfrac{1}{d^2}=\\dfrac{1}{%d}+\\dfrac{1}{%d}\\); \\(AD\\) là đoạn vuông góc chung của \\(AA\'\\) và \\(CD\\).' % (c, a, a * a, b * b))


# =====================================================================
# Bài 27. Thể tích
# =====================================================================
VOL = [
    ('Thể tích khối chóp có diện tích đáy \\(B\\), chiều cao \\(h\\) là \\(V=\\dfrac13 Bh\\)', 'Thể tích khối chóp có diện tích đáy \\(B\\), chiều cao \\(h\\) là \\(V=Bh\\)'),
    ('Thể tích khối lăng trụ có diện tích đáy \\(B\\), chiều cao \\(h\\) là \\(V=Bh\\)', 'Thể tích khối lăng trụ có diện tích đáy \\(B\\), chiều cao \\(h\\) là \\(V=\\dfrac13 Bh\\)'),
    ('Thể tích khối hộp chữ nhật có ba kích thước \\(a, b, c\\) là \\(V=abc\\)', 'Thể tích khối hộp chữ nhật có ba kích thước \\(a, b, c\\) là \\(V=\\dfrac13 abc\\)'),
    ('Thể tích khối lập phương cạnh \\(a\\) là \\(V=a^3\\)', 'Thể tích khối lập phương cạnh \\(a\\) là \\(V=3a^2\\)'),
    ('Thể tích khối chóp cụt đều có diện tích hai đáy \\(S, S\'\\), chiều cao \\(h\\) là \\(V=\\dfrac h3\\left(S+\\sqrt{SS\'}+S\'\\right)\\)', 'Thể tích khối chóp cụt đều có diện tích hai đáy \\(S, S\'\\), chiều cao \\(h\\) là \\(V=h\\left(S+S\'\\right)\\)'),
]


@lesson('g11-perp-06')
def _b27():
    def i1(r):
        return pool_mcq(r, VOL, 'NB', 'Công thức thể tích khối chóp, khối lăng trụ, khối hộp.')

    def i2(r):     # chóp có B, h số
        B, h = r.randint(2, 30), r.randint(2, 15)
        v = F(B * h, 3)
        return mcq(r, 'Khối chóp có diện tích đáy bằng \\(%d\\) và chiều cao bằng \\(%d\\) có thể tích bằng' % (B, h), m(num(v)), [m(num(x)) for x in (B * h, F(B * h, 2), 3 * B * h, v + 1)],
                   '\\(V=\\dfrac13 Bh\\).', 'NB')

    def i3(r):     # lăng trụ
        B, h = r.randint(2, 30), r.randint(2, 15)
        return mcq(r, 'Khối lăng trụ có diện tích đáy bằng \\(%d\\) và chiều cao bằng \\(%d\\) có thể tích bằng' % (B, h), m(str(B * h)), [m(num(x)) for x in (F(B * h, 3), F(B * h, 2), B + h, B * h + B)],
                   '\\(V=Bh\\).', 'NB')

    def i4(r):     # lập phương
        a = r.randint(2, 9)
        return mcq(r, 'Thể tích khối lập phương cạnh \\(%d\\) bằng' % a, m(str(a ** 3)), [m(str(x)) for x in (3 * a, a * a, 6 * a * a, a ** 3 // 3 if a % 3 == 0 else a ** 3 + 1)], '\\(V=a^3\\).', 'NB')

    def i5(r):     # hộp chữ nhật
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        v = a * b * c
        return mcq(r, 'Thể tích khối hộp chữ nhật có ba kích thước \\(%d, %d, %d\\) bằng' % (a, b, c), m(str(v)), [m(num(x)) for x in (F(v, 3), a + b + c, 2 * (a * b + b * c + c * a), v + 1)], '\\(V=abc\\).', 'NB')

    def i6(r):     # chóp đáy vuông cạnh a, h = k a
        k = pick(r, [1, 2, 3, F(1, 2), 6])
        v = F(k, 3)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\) và \\(SA=%s\\). Thể tích khối chóp \\(S.ABCD\\) bằng' % sym(k), m(sym(v, 1, 3)),
                   [m(sym(x, 1, 3)) for x in (F(k), F(k, 2), F(k, 6), v * 2) if x != v][:3], '\\(V=\\dfrac13 a^2\\cdot %s\\).' % sym(k), 'NB')

    def i7(r):     # lăng trụ tam giác đều cạnh a, cạnh bên h
        k = pick(r, [1, 2, 3, 4])
        v = F(k, 4)
        return mcq(r, 'Thể tích khối lăng trụ tam giác đều có cạnh đáy \\(a\\) và cạnh bên \\(%s\\) bằng' % sym(k), m(sym(v, 3, 3)),
                   [m(sym(x, 3, 3)) for x in (F(k, 12), F(k, 2), v * 3)] + [m(sym(v, 1, 3))], '\\(V=\\dfrac{a^2\\sqrt3}{4}\\cdot %s\\).' % sym(k), 'NB')

    def i8(r):
        return pool_mcq(r, VOL, 'NB', 'Công thức thể tích.')

    def i9(r):     # tứ diện vuông
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        v = F(a * b * c, 6)
        return mcq(r, 'Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc và \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Thể tích khối tứ diện bằng' % (a, b, c), m(num(v)),
                   [m(num(x)) for x in (F(a * b * c, 3), F(a * b * c, 2), a * b * c, v + 1) if x != v][:3], '\\(V=\\dfrac13\\cdot\\dfrac12 OA\\cdot OB\\cdot OC\\).', 'TH')

    def i10(r):    # chóp tứ giác đều cạnh a, cạnh bên l (theo a)
        c, s, hc, hs = pick(r, [(1, 1, F(1, 2), 2), (1, 2, F(1, 2), 6), (1, 3, 1, 2), (F(1, 2), 6, F(1, 1), 1)])
        # cạnh bên l = c a √s; h² = l² − a²/2
        h2 = F(c) ** 2 * s - F(1, 2)
        if h2 <= 0:
            raise ValueError
        k, t = simp_sqrt(h2.numerator * h2.denominator)
        hcoef = F(k, h2.denominator)
        v = hcoef / 3
        return mcq(r, 'Cho hình chóp tứ giác đều \\(S.ABCD\\) có cạnh đáy \\(a\\), cạnh bên \\(%s\\). Thể tích khối chóp bằng' % sym(c, s), m(sym(v, t, 3)),
                   [m(sym(x, t, 3)) for x in (hcoef, v / 2, v * 2)] + [m(sym(v, 1 if t != 1 else 2, 3))], '\\(SO=\\sqrt{SA^2-OA^2}=%s\\), \\(V=\\dfrac13 a^2\\cdot SO\\).' % sym(hcoef, t), 'TH')

    def i11(r):    # lập phương theo đường chéo
        k = r.randint(1, 6)
        # đường chéo d = k√3 → cạnh k
        return mcq(r, 'Khối lập phương có độ dài đường chéo bằng \\(%s\\) có thể tích bằng' % sym(k, 3, 0), m(str(k ** 3)), [m(x) for x in (sym(3 * k ** 3, 3, 0), str(3 * k ** 3), sym(k ** 3, 2, 0))],
                   'Cạnh \\(=\\dfrac{d}{\\sqrt3}=%d\\), \\(V=%d^3\\).' % (k, k), 'TH')

    def i12(r):    # chóp có góc SB-đáy
        c, s, d = pick(r, H_SB)
        v = F(c, 3)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(a\\), \\(SA\\perp(ABCD)\\), góc giữa \\(SB\\) và \\((ABCD)\\) bằng \\(%d^\\circ\\). Thể tích khối chóp bằng' % d, m(sym(v, s, 3)),
                   [m(sym(x, s, 3)) for x in (F(c), v / 2, v * 2)] + [m(sym(v, 1 if s != 1 else 2, 3))], '\\(SA=AB\\tan %d^\\circ=%s\\), \\(V=\\dfrac13 a^2\\cdot SA\\).' % (d, sym(c, s)), 'TH')

    def ii1(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        A = tv(r, a * a, 4 * a)
        B = TF(r)
        Cc = tv(r, F(a * a * h, 3), a * a * h)
        D = tv(r, F(a * a * h, 6), F(a * a * h, 3))
        return tf('Cho hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\).' % (a, h),
                  [('Diện tích đáy bằng \\(%d\\).' % A[0], A[1], 'NB'), ('Chiều cao của khối chóp là \\(SA\\).' if B else 'Chiều cao của khối chóp là \\(SC\\).', B, 'NB'),
                   ('Thể tích khối chóp \\(S.ABCD\\) bằng \\(%s\\).' % num(Cc[0]), Cc[1], 'TH'), ('Thể tích khối chóp \\(S.ABC\\) bằng \\(%s\\).' % num(D[0]), D[1], 'VD')],
                  '\\(V_{S.ABCD}=\\dfrac13\\cdot %d\\cdot %d=%s\\); \\(V_{S.ABC}=\\dfrac12 V_{S.ABCD}=%s\\).' % (a * a, h, num(F(a * a * h, 3)), num(F(a * a * h, 6))))

    def ii2(r):    # lăng trụ đứng tam giác vuông
        a, b, h = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        A = tv(r, F(a * b, 2), a * b)
        B = tv(r, F(a * b * h, 2), F(a * b * h, 6))
        Cc = tv(r, F(a * b * h, 6), F(a * b * h, 3))
        D = tv(r, F(a * b * h, 3), F(a * b * h, 2))
        return tf('Cho lăng trụ đứng \\(ABC.A\'B\'C\'\\) có đáy là tam giác \\(ABC\\) vuông tại \\(A\\), \\(AB=%d\\), \\(AC=%d\\), \\(AA\'=%d\\).' % (a, b, h),
                  [('Diện tích đáy bằng \\(%s\\).' % num(A[0]), A[1], 'NB'), ('Thể tích khối lăng trụ bằng \\(%s\\).' % num(B[0]), B[1], 'NB'),
                   ('Thể tích khối chóp \\(A\'.ABC\\) bằng \\(%s\\).' % num(Cc[0]), Cc[1], 'TH'), ('Thể tích khối chóp \\(A\'.BCC\'B\'\\) bằng \\(%s\\).' % num(D[0]), D[1], 'VD')],
                  '\\(V=%s\\); \\(V_{A\'.ABC}=\\dfrac13 V\\), \\(V_{A\'.BCC\'B\'}=V-\\dfrac13V=\\dfrac23V\\).' % num(F(a * b * h, 2)))

    def ii3(r):
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [VOL[0] + ('NB',), VOL[1] + ('NB',), VOL[2] + ('TH',), VOL[4] + ('VD',)], 'Các công thức thể tích.')

    def ii4(r):    # chóp đều
        a, l = r.randint(2, 6), r.randint(3, 9)
        h2 = l * l - F(a * a, 2)
        if h2 <= 0:
            raise ValueError
        A = tv(r, F(a * a, 2), F(a * a, 4))
        B = tv(r, h2, l * l)
        V2 = F(a ** 4, 9) * h2
        Cc = tv(r, V2, F(a ** 4, 3) * h2)
        D = TF(r)
        return tf('Cho hình chóp tứ giác đều \\(S.ABCD\\) có cạnh đáy \\(%d\\), cạnh bên \\(%d\\); \\(O\\) là tâm đáy.' % (a, l),
                  [('\\(OA^2=%s\\).' % num(A[0]), A[1], 'NB'), ('\\(SO^2=%s\\).' % num(B[0]), B[1], 'NB'), ('Bình phương thể tích khối chóp bằng \\(%s\\).' % num(Cc[0]), Cc[1], 'TH'),
                   ('\\(SO\\perp(ABCD)\\).' if D else '\\(SA\\perp(ABCD)\\).', D, 'VD')],
                  '\\(OA=\\dfrac{%d\\sqrt2}{2}\\), \\(SO^2=SA^2-OA^2=%s\\), \\(V=\\dfrac13\\cdot %d\\cdot SO\\) nên \\(V^2=%s\\).' % (a, num(h2), a * a, num(V2)))

    def iii1(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        return sa('Hình chóp \\(S.ABCD\\) có đáy là hình vuông cạnh \\(%d\\), \\(SA\\perp(ABCD)\\), \\(SA=%d\\). Tính thể tích khối chóp.' % (a, h), F(a * a * h, 3), '\\(V=\\dfrac13\\cdot %d\\cdot %d\\).' % (a * a, h), 'TH')

    def iii2(r):
        a, h = r.randint(1, 9), r.randint(1, 9)
        return sa('Tính thể tích khối lăng trụ tam giác đều có cạnh đáy \\(%d\\) và cạnh bên \\(%d\\).' % (a, h), a * a * math.sqrt(3) / 4 * h, '\\(V=\\dfrac{%d\\sqrt3}{4}\\cdot %d\\).' % (a * a, h), 'TH')

    def iii3(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        return sa('Tứ diện \\(OABC\\) có \\(OA, OB, OC\\) đôi một vuông góc, \\(OA=%d\\), \\(OB=%d\\), \\(OC=%d\\). Tính thể tích khối tứ diện.' % (a, b, c), F(a * b * c, 6), '\\(V=\\dfrac16\\cdot %d\\).' % (a * b * c), 'TH')

    def iii4(r):
        a, l = r.randint(2, 8), r.randint(3, 12)
        h2 = l * l - a * a / 2
        if h2 <= 0:
            raise ValueError
        return sa('Hình chóp tứ giác đều có cạnh đáy \\(%d\\), cạnh bên \\(%d\\). Tính thể tích khối chóp.' % (a, l), a * a * math.sqrt(h2) / 3, '\\(SO=\\sqrt{%d-%s}\\), \\(V=\\dfrac13\\cdot %d\\cdot SO\\).' % (l * l, num(F(a * a, 2)), a * a), 'TH')

    def iii5(r):   # chóp tam giác đều
        a, l = r.randint(2, 9), r.randint(2, 12)
        h2 = l * l - a * a / 3
        if h2 <= 0:
            raise ValueError
        return sa('Hình chóp tam giác đều có cạnh đáy \\(%d\\), cạnh bên \\(%d\\). Tính thể tích khối chóp.' % (a, l), a * a * math.sqrt(3) / 4 * math.sqrt(h2) / 3,
                  'Bán kính đường tròn ngoại tiếp đáy \\(R=\\dfrac{%d}{\\sqrt3}\\), \\(h=\\sqrt{%d-R^2}\\), \\(V=\\dfrac13\\cdot\\dfrac{%d\\sqrt3}{4}\\cdot h\\).' % (a, l * l, a * a), 'VD')

    def iii6(r):   # bể nước / hộp thực tế
        a, b, c = r.randint(5, 30) / 10, r.randint(5, 30) / 10, r.randint(5, 20) / 10
        v = a * b * c * 1000
        f = lambda x: ('%.1f' % x).replace('.', '{,}')
        return sa('Một bể nước hình hộp chữ nhật có kích thước trong lòng là \\(%s\\) m, \\(%s\\) m, \\(%s\\) m. Bể chứa được tối đa bao nhiêu lít nước?' % (f(a), f(b), f(c)), v,
                  '\\(V=%s\\cdot %s\\cdot %s\\) m\\(^3\\), \\(1\\) m\\(^3=1000\\) lít.' % (f(a), f(b), f(c)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
