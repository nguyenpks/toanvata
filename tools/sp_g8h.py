# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương IX. Tam giác đồng dạng (Bài 33–37).
Kí hiệu đồng dạng: \\backsim. Không rút gọn căn (Q7): mọi độ dài đều chọn số đẹp."""
import math
from fractions import Fraction as F
from sp_g9 import tx, pick_opts, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn, QF
from sp_g8c import E, V, fr, lopt, nopt, coprime
from sp_g8e import Q

SIM = '\\backsim'
PAIRS = [('ABC', 'DEF'), ('MNP', 'HIK'), ('ABC', 'MNP'), ('DEF', 'PQR'), ('HIK', 'XYZ'), ('RST', 'UVW')]

def tri_pair_fig(r, n1, n2, k):
    """Hai tam giác đồng dạng cùng hướng, tỉ số k (= cạnh tam giác 2 / cạnh tam giác 1)."""
    A = (r.uniform(0.8, 1.6), r.uniform(1.6, 2.2)); B = (0.0, 0.0); C = (2.4, 0.0)
    s = float(k) if float(k) <= 1.8 else 1.8; dx = 3.2
    P = {n1[0]: A, n1[1]: B, n1[2]: C, n2[0]: (dx + A[0] * s, A[1] * s), n2[1]: (dx, 0.0), n2[2]: (dx + C[0] * s, 0.0)}
    return QF(P, segs=[(n1[0], n1[1]), (n1[1], n1[2]), (n1[2], n1[0]), (n2[0], n2[1]), (n2[1], n2[2]), (n2[2], n2[0])])

def _sides(r, lo=3, hi=12):
    while True:
        a, b, c = r.randint(lo, hi), r.randint(lo, hi), r.randint(lo, hi)
        if a < b + c and b < a + c and c < a + b and len({a, b, c}) == 3: return a, b, c

# =====================================================================================================
# BÀI 33. HAI TAM GIÁC ĐỒNG DẠNG
# =====================================================================================================
def b33_corr(r, lv):
    n1, n2 = PICK(r, PAIRS); i, j = r.sample(range(3), 2); k = r.choice(['side', 'angle'])
    if k == 'side':
        s1 = n1[i] + n1[j]; good = n2[i] + n2[j]; bads = [n2[j] + n2[3 - i - j], n2[i] + n2[3 - i - j], n1[i] + n1[3 - i - j]]
        return Q('Given \\(\\triangle %s%s\\triangle %s\\). Which side corresponds to \\(%s\\)?' % (n1, SIM, n2, s1), 'Cho \\(\\triangle %s%s\\triangle %s\\). Cạnh tương ứng với cạnh \\(%s\\) là' % (n1, SIM, n2, s1),
                 good, bads, 'Corresponding vertices are in the same order: \\(%s\\longleftrightarrow %s\\), \\(%s\\longleftrightarrow %s\\).' % (n1[i], n2[i], n1[j], n2[j]),
                 'Các đỉnh tương ứng viết theo cùng thứ tự: \\(%s\\longleftrightarrow %s\\), \\(%s\\longleftrightarrow %s\\).' % (n1[i], n2[i], n1[j], n2[j]))
    good = '\\widehat{%s}' % n2[i]; bads = ['\\widehat{%s}' % n2[j], '\\widehat{%s}' % n2[3 - i - j], '\\widehat{%s}' % n1[j]]
    return Q('Given \\(\\triangle %s%s\\triangle %s\\). Which angle is equal to \\(\\widehat{%s}\\)?' % (n1, SIM, n2, n1[i]), 'Cho \\(\\triangle %s%s\\triangle %s\\). Góc bằng \\(\\widehat{%s}\\) là' % (n1, SIM, n2, n1[i]),
             good, bads, 'Corresponding angles are equal: \\(\\widehat{%s}=\\widehat{%s}\\).' % (n1[i], n2[i]), 'Các góc tương ứng bằng nhau: \\(\\widehat{%s}=\\widehat{%s}\\).' % (n1[i], n2[i]))

def b33_ratio(r, lv):
    n1, n2 = PICK(r, PAIRS); a, b, c = _sides(r); k = PICK(r, [F(1, 2), F(2), F(3), F(3, 2), F(2, 3), F(1, 3)])
    a2 = a * k
    if a2.denominator != 1: raise AssertionError
    return Q('Given \\(\\triangle %s%s\\triangle %s\\) with \\(%s=%d\\) cm and \\(%s=%s\\) cm. The scale factor of \\(\\triangle %s\\) to \\(\\triangle %s\\) is' % (n1, SIM, n2, n2[:2], a2, n1[:2], a, n2, n1),
             'Cho \\(\\triangle %s%s\\triangle %s\\), \\(%s=%d\\) cm, \\(%s=%s\\) cm. Tỉ số đồng dạng của \\(\\triangle %s\\) với \\(\\triangle %s\\) là' % (n1, SIM, n2, n2[:2], a2, n1[:2], a, n2, n1),
             fr(k), [fr(x) for x in dict.fromkeys([1 / k, k + 1, k * 2]) if x != k][:3],
             '\\(k=\\dfrac{%s}{%s}=\\dfrac{%d}{%d}=%s\\).' % (n2[:2], n1[:2], a2, a, fr(k)), '\\(k=\\dfrac{%s}{%s}=\\dfrac{%d}{%d}=%s\\).' % (n2[:2], n1[:2], a2, a, fr(k)))

def b33_side(r, lv):
    n1, n2 = PICK(r, PAIRS); a, b, c = _sides(r); k = PICK(r, [F(1, 2), F(2), F(3), F(3, 2), F(5, 2)])
    if (a * k).denominator != 1 or (b * k).denominator != 1: raise AssertionError
    A2, B2 = a * k, b * k
    return Q('Given \\(\\triangle %s%s\\triangle %s\\), \\(%s=%d\\), \\(%s=%d\\), \\(%s=%s\\) (cm). Find \\(%s\\).' % (n1, SIM, n2, n1[:2], a, n1[1:], b, n2[:2], vn(A2), n2[1:]),
             'Cho \\(\\triangle %s%s\\triangle %s\\), \\(%s=%d\\), \\(%s=%d\\), \\(%s=%s\\) (cm). Tính \\(%s\\).' % (n1, SIM, n2, n1[:2], a, n1[1:], b, n2[:2], vn(A2), n2[1:]),
             '%s\\text{ cm}' % vn(B2), ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([F(b) / k, A2 * b / (a + 1), b + A2 - a, B2 + 1]) if x != B2 and x > 0][:3],
             '\\(\\dfrac{%s}{%s}=\\dfrac{%s}{%s}\\Rightarrow %s=\\dfrac{%d\\cdot %s}{%d}=%s\\).' % (n2[:2], n1[:2], n2[1:], n1[1:], n2[1:], b, vn(A2), a, vn(B2)),
             '\\(\\dfrac{%s}{%s}=\\dfrac{%s}{%s}\\Rightarrow %s=\\dfrac{%d\\cdot %s}{%d}=%s\\).' % (n2[:2], n1[:2], n2[1:], n1[1:], n2[1:], b, vn(A2), a, vn(B2)))

def b33_par(r, lv):
    p, q = coprime(r, 1, 4); s = r.randint(1, 4); AM, MB = p * s, q * s; BC = (p + q) * r.randint(1, 3); MN = F(BC * p, p + q)
    if MN.denominator > 2: raise AssertionError
    A = (1.2, 2.6); B = (0, 0); C = (3.6, 0); t = p / (p + q)
    fig = QF({'A': A, 'B': B, 'C': C, 'M': (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t), 'N': (A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t)},
             segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('M', 'N')])
    return Q('In triangle \\(ABC\\), \\(M\\in AB\\), \\(N\\in AC\\), \\(MN\\parallel BC\\), \\(AM=%d\\), \\(MB=%d\\), \\(BC=%d\\) (cm). Find \\(MN\\).' % (AM, MB, BC),
             'Tam giác \\(ABC\\) có \\(M\\in AB\\), \\(N\\in AC\\), \\(MN\\parallel BC\\), \\(AM=%d\\), \\(MB=%d\\), \\(BC=%d\\) (cm). Tính \\(MN\\).' % (AM, MB, BC),
             '%s\\text{ cm}' % vn(MN), ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([F(BC * p, q), F(BC * q, p + q), F(BC, 2), MN + 1]) if x != MN and x.denominator <= 4][:3],
             '\\(\\triangle AMN%s\\triangle ABC\\Rightarrow \\dfrac{MN}{BC}=\\dfrac{AM}{AB}=\\dfrac{%d}{%d}\\Rightarrow MN=%s\\).' % (SIM, AM, AM + MB, vn(MN)),
             '\\(\\triangle AMN%s\\triangle ABC\\Rightarrow \\dfrac{MN}{BC}=\\dfrac{AM}{AB}=\\dfrac{%d}{%d}\\Rightarrow MN=%s\\).' % (SIM, AM, AM + MB, vn(MN)), fig)

def b33_perim(r, lv):
    n1, n2 = PICK(r, PAIRS); k = PICK(r, [F(1, 2), F(2), F(3), F(3, 2), F(2, 3), F(4, 3)]); P1 = PICK(r, [12, 18, 24, 30, 36, 42])
    P2 = P1 * k
    if P2.denominator != 1: raise AssertionError
    return Q('\\(\\triangle %s%s\\triangle %s\\) with scale factor \\(%s\\) (of \\(\\triangle %s\\) to \\(\\triangle %s\\)). The perimeter of \\(\\triangle %s\\) is %d cm. Find the perimeter of \\(\\triangle %s\\).' % (n2, SIM, n1, fr(k), n2, n1, n1, P1, n2),
             '\\(\\triangle %s%s\\triangle %s\\) theo tỉ số \\(%s\\). Chu vi \\(\\triangle %s\\) là %d cm. Tính chu vi \\(\\triangle %s\\).' % (n2, SIM, n1, fr(k), n1, P1, n2),
             '%d\\text{ cm}' % P2, ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([P1 / k, P1 * k * k, P1 + k]) if x != P2 and x.denominator <= 4][:3],
             'The ratio of the perimeters equals the scale factor: \\(%d\\cdot %s=%d\\).' % (P1, fr(k), P2), 'Tỉ số chu vi bằng tỉ số đồng dạng: \\(%d\\cdot %s=%d\\).' % (P1, fr(k), P2))

def b33_tf(r, lv):
    n1, n2 = PICK(r, PAIRS); i, j = r.sample(range(3), 2); ok = r.random() < .5
    c = n2[i] + n2[j] if ok else n2[j] + n2[i] if r.random() < .5 else n2[i] + n2[3 - i - j]
    ok = c in (n2[i] + n2[j], n2[j] + n2[i])
    lhs = n1[i] + n1[j]; m = n1[3 - i - j] + n1[i]; mm = n2[3 - i - j] + n2[i]
    return dict(en='If \\(\\triangle %s%s\\triangle %s\\), then \\(\\dfrac{%s}{%s}=\\dfrac{%s}{%s}\\).' % (n1, SIM, n2, lhs, c, m, mm),
                vi='Nếu \\(\\triangle %s%s\\triangle %s\\) thì \\(\\dfrac{%s}{%s}=\\dfrac{%s}{%s}\\).' % (n1, SIM, n2, lhs, c, m, mm), ans=ok,
                ee='Corresponding sides: \\(%s\\longleftrightarrow %s\\).' % (lhs, n2[i] + n2[j]), ev='Cạnh tương ứng: \\(%s\\longleftrightarrow %s\\).' % (lhs, n2[i] + n2[j]))

TF33 = [('Two congruent triangles are similar with scale factor 1.', 'Hai tam giác bằng nhau thì đồng dạng với tỉ số 1.', True),
        ('If \\(\\triangle ABC\\backsim\\triangle DEF\\) with scale factor \\(k\\), then \\(\\triangle DEF\\backsim\\triangle ABC\\) with scale factor \\(\\dfrac{1}{k}\\).', 'Nếu \\(\\triangle ABC\\backsim\\triangle DEF\\) theo tỉ số \\(k\\) thì \\(\\triangle DEF\\backsim\\triangle ABC\\) theo tỉ số \\(\\dfrac{1}{k}\\).', True),
        ('Two similar triangles always have equal sides.', 'Hai tam giác đồng dạng thì luôn có các cạnh bằng nhau.', False),
        ('A line parallel to one side of a triangle cuts off a triangle similar to the given triangle.', 'Đường thẳng song song với một cạnh của tam giác cắt hai cạnh còn lại tạo thành một tam giác đồng dạng với tam giác đã cho.', True),
        ('The ratio of the perimeters of two similar triangles equals the square of the scale factor.', 'Tỉ số chu vi của hai tam giác đồng dạng bằng bình phương tỉ số đồng dạng.', False)]

def b33_tf_rule(r, lv):
    e, v, a = PICK(r, TF33)
    return dict(en=e, vi=v, ans=a, ee='Similar triangles: corresponding angles equal, corresponding sides proportional; perimeters are in the ratio \\(k\\).', ev='Tam giác đồng dạng: góc tương ứng bằng nhau, cạnh tương ứng tỉ lệ; tỉ số chu vi bằng \\(k\\).')

def b33_short(r, lv):
    q = b33_side(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (theo cm)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

def b33_short_perim(r, lv):
    q = b33_perim(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (theo cm)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L33_GROUPS = [[('mcq', b33_corr), ('mcq', b33_ratio), ('mcq', b33_side)], [('tf', b33_tf), ('tf', b33_tf_rule)], [('short', b33_short), ('short', b33_short_perim)],
              [('mcq', b33_corr), ('mcq', b33_corr), ('mcq', b33_ratio)], [('mcq', b33_ratio), ('mcq', b33_side), ('mcq', b33_corr)],
              [('mcq', b33_par), ('mcq', b33_side), ('mcq', b33_par)], [('mcq', b33_perim), ('mcq', b33_par), ('mcq', b33_perim)]]

# =====================================================================================================
# BÀI 34. BA TRƯỜNG HỢP ĐỒNG DẠNG
# =====================================================================================================
CR = dict(sss=('side–side–side (SSS)', 'cạnh – cạnh – cạnh (c.c.c)'), sas=('side–angle–side (SAS)', 'cạnh – góc – cạnh (c.g.c)'), aa=('angle–angle (AA)', 'góc – góc (g.g)'),
          none=('they are not similar', 'không đồng dạng'))

def b34_which(r, lv):
    n1, n2 = PICK(r, PAIRS); k = r.choice(['sss', 'sas', 'aa']); a, b, c = _sides(r); m = PICK(r, [2, 3, F(3, 2)])
    if k == 'sss':
        info_e = '\\(%s=%d, %s=%d, %s=%d\\) and \\(%s=%s, %s=%s, %s=%s\\) (cm)' % (n1[:2], a, n1[1:], b, n1[2] + n1[0], c, n2[:2], vn(a * m), n2[1:], vn(b * m), n2[2] + n2[0], vn(c * m))
    elif k == 'sas':
        g = r.randint(35, 110); info_e = '\\(%s=%d, %s=%d, \\widehat{%s}=%d^\\circ\\) and \\(%s=%s, %s=%s, \\widehat{%s}=%d^\\circ\\) (cm)' % (n1[:2], a, n1[1:], b, n1[1], g, n2[:2], vn(a * m), n2[1:], vn(b * m), n2[1], g)
    else:
        x, y = r.randint(30, 80), r.randint(30, 80); info_e = '\\(\\widehat{%s}=%d^\\circ, \\widehat{%s}=%d^\\circ\\) and \\(\\widehat{%s}=%d^\\circ, \\widehat{%s}=%d^\\circ\\)' % (n1[0], x, n1[1], y, n2[0], x, n2[1], y)
    o = [k] + [z for z in CR if z != k]
    return Q('Triangles \\(%s\\) and \\(%s\\) have %s. Which case shows that \\(\\triangle %s%s\\triangle %s\\)?' % (n1, n2, info_e, n1, SIM, n2),
             'Hai tam giác \\(%s\\) và \\(%s\\) có %s. Trường hợp nào cho biết \\(\\triangle %s%s\\triangle %s\\)?' % (n1, n2, info_e.replace(' and ', ' và '), n1, SIM, n2),
             tx(*CR[o[0]]), [tx(*CR[z]) for z in o[1:]], 'Case %s.' % CR[k][0], 'Trường hợp %s.' % CR[k][1])

def b34_sss(r, lv):
    a, b, c = _sides(r, 2, 9); m = PICK(r, [2, 3]); ok = r.random() < .5
    d, e, f = a * m, b * m, c * m + (0 if ok else 1)
    return Q('Triangle \\(ABC\\) has sides %d, %d, %d cm and triangle \\(DEF\\) has sides %d, %d, %d cm (\\(AB, BC, CA\\) and \\(DE, EF, FD\\) in that order). Which statement is correct?' % (a, b, c, d, e, f),
             'Tam giác \\(ABC\\) có các cạnh %d, %d, %d cm; tam giác \\(DEF\\) có các cạnh %d, %d, %d cm (lần lượt \\(AB, BC, CA\\) và \\(DE, EF, FD\\)). Khẳng định nào đúng?' % (a, b, c, d, e, f),
             tx('\\(\\triangle ABC\\backsim\\triangle DEF\\) (SSS)', '\\(\\triangle ABC\\backsim\\triangle DEF\\) (c.c.c)') if ok else tx('The triangles are not similar', 'Hai tam giác không đồng dạng'),
             [tx('The triangles are not similar', 'Hai tam giác không đồng dạng') if ok else tx('\\(\\triangle ABC\\backsim\\triangle DEF\\) (SSS)', '\\(\\triangle ABC\\backsim\\triangle DEF\\) (c.c.c)'),
              tx('\\(\\triangle ABC\\backsim\\triangle EFD\\)', '\\(\\triangle ABC\\backsim\\triangle EFD\\)'), tx('\\(\\triangle ABC=\\triangle DEF\\)', '\\(\\triangle ABC=\\triangle DEF\\)')],
             'Ratios: \\(\\dfrac{%d}{%d}, \\dfrac{%d}{%d}, \\dfrac{%d}{%d}\\) – %s.' % (d, a, e, b, f, c, 'all equal' if ok else 'not all equal'),
             'Các tỉ số: \\(\\dfrac{%d}{%d}, \\dfrac{%d}{%d}, \\dfrac{%d}{%d}\\) – %s.' % (d, a, e, b, f, c, 'bằng nhau' if ok else 'không bằng nhau'))

def b34_calc(r, lv):
    p, q = coprime(r, 2, 5); s, t = r.randint(2, 4), r.randint(2, 4)
    if s == t: raise AssertionError
    HJ, HK, LM, LN = p * s, q * s, p * t, q * t; JK = r.randint(abs(HJ - HK) + 1, HJ + HK - 1); MN = F(JK * t, s)
    if MN.denominator > 2: raise AssertionError
    return Q('Triangles \\(HJK\\) and \\(LMN\\) have \\(\\widehat{H}=\\widehat{L}\\), \\(HJ=%d\\), \\(HK=%d\\), \\(LM=%d\\), \\(LN=%d\\), \\(JK=%d\\) (cm). Find \\(MN\\).' % (HJ, HK, LM, LN, JK),
             'Hai tam giác \\(HJK\\) và \\(LMN\\) có \\(\\widehat{H}=\\widehat{L}\\), \\(HJ=%d\\), \\(HK=%d\\), \\(LM=%d\\), \\(LN=%d\\), \\(JK=%d\\) (cm). Tính \\(MN\\).' % (HJ, HK, LM, LN, JK),
             '%s\\text{ cm}' % vn(MN), ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([F(JK * s, t), MN + 1, F(JK * q, p), F(JK * p, q)]) if x != MN and x.denominator <= 4][:3],
             '\\(\\dfrac{LM}{HJ}=\\dfrac{LN}{HK}=%s\\) and \\(\\widehat{L}=\\widehat{H}\\) ⇒ SAS similarity; \\(MN=%s\\cdot %d=%s\\).' % (fr(F(t, s)), fr(F(t, s)), JK, vn(MN)),
             '\\(\\dfrac{LM}{HJ}=\\dfrac{LN}{HK}=%s\\), \\(\\widehat{L}=\\widehat{H}\\) ⇒ đồng dạng (c.g.c); \\(MN=%s\\cdot %d=%s\\).' % (fr(F(t, s)), fr(F(t, s)), JK, vn(MN)))

def b34_angle(r, lv):
    x, y = r.randint(30, 80), r.randint(30, 80); z = 180 - x - y
    if z <= 10: raise AssertionError
    n1, n2 = PICK(r, PAIRS)
    return Q('\\(\\triangle %s\\) has \\(\\widehat{%s}=%d^\\circ\\), \\(\\widehat{%s}=%d^\\circ\\); \\(\\triangle %s\\) has \\(\\widehat{%s}=%d^\\circ\\), \\(\\widehat{%s}=%d^\\circ\\). Which statement is correct?' % (n1, n1[0], x, n1[1], y, n2, n2[0], x, n2[2], z),
             '\\(\\triangle %s\\) có \\(\\widehat{%s}=%d^\\circ\\), \\(\\widehat{%s}=%d^\\circ\\); \\(\\triangle %s\\) có \\(\\widehat{%s}=%d^\\circ\\), \\(\\widehat{%s}=%d^\\circ\\). Khẳng định nào đúng?' % (n1, n1[0], x, n1[1], y, n2, n2[0], x, n2[2], z),
             '\\triangle %s%s\\triangle %s' % (n1, SIM, n2), ['\\triangle %s%s\\triangle %s' % (n1, SIM, n2[0] + n2[2] + n2[1]), '\\triangle %s%s\\triangle %s' % (n1, SIM, n2[1] + n2[0] + n2[2]), '\\triangle %s=\\triangle %s' % (n1, n2)],
             '\\(\\widehat{%s}=180^\\circ-%d^\\circ-%d^\\circ=%d^\\circ=\\widehat{%s}\\); with \\(\\widehat{%s}=\\widehat{%s}\\) ⇒ AA.' % (n1[2], x, y, z, n2[2], n1[0], n2[0]),
             '\\(\\widehat{%s}=180^\\circ-%d^\\circ-%d^\\circ=%d^\\circ=\\widehat{%s}\\); cùng với \\(\\widehat{%s}=\\widehat{%s}\\) ⇒ g.g.' % (n1[2], x, y, z, n2[2], n1[0], n2[0]))

def b34_mirror(r, lv):
    h = PICK(r, [F(3, 2), F(8, 5), F(17, 10)]); d1 = PICK(r, [F(1), F(3, 2), F(2)]); d2 = PICK(r, [12, 15, 18, 20, 24, 30])
    H = h * d2 / d1
    if H.denominator > 2: raise AssertionError
    return Q(E('A student puts a mirror on the ground %(d2)s m from the foot of a cliff, then walks back %(d1)s m until she sees the top of the cliff in the mirror. Her eyes are %(h)s m above the ground. How high is the cliff?', d2=d2, d1=d1, h=h),
             V('Một bạn đặt gương trên mặt đất cách chân vách đá %(d2)s m, rồi lùi lại %(d1)s m thì nhìn thấy đỉnh vách đá trong gương. Mắt bạn cách mặt đất %(h)s m. Vách đá cao bao nhiêu mét?', d2=d2, d1=d1, h=h),
             '%s\\text{ m}' % vn(H), ['%s\\text{ m}' % vn(x) for x in dict.fromkeys([h * d1 / d2 * 100, d2 / h, H + 2, h * d2]) if x != H and x.denominator <= 10][:3],
             E('Equal angles at the mirror ⇒ the two right triangles are similar (AA): \\(\\dfrac{H}{%(h)s}=\\dfrac{%(d2)s}{%(d1)s}\\Rightarrow H=%(H)s\\) m.', h=h, d2=d2, d1=d1, H=H),
             V('Góc tới bằng góc phản xạ ⇒ hai tam giác vuông đồng dạng (g.g): \\(\\dfrac{H}{%(h)s}=\\dfrac{%(d2)s}{%(d1)s}\\Rightarrow H=%(H)s\\) m.', h=h, d2=d2, d1=d1, H=H))

TF34 = [('If two angles of one triangle are equal to two angles of another, the triangles are similar.', 'Nếu hai góc của tam giác này lần lượt bằng hai góc của tam giác kia thì hai tam giác đó đồng dạng.', True),
        ('If two sides of one triangle are proportional to two sides of another, the triangles are similar.', 'Nếu hai cạnh của tam giác này tỉ lệ với hai cạnh của tam giác kia thì hai tam giác đó đồng dạng.', False),
        ('In the SAS case, the equal angles must be the angles included between the proportional sides.', 'Trong trường hợp c.g.c, hai góc bằng nhau phải là góc xen giữa các cặp cạnh tỉ lệ.', True),
        ('Two equilateral triangles are always similar.', 'Hai tam giác đều luôn đồng dạng với nhau.', True),
        ('Two isosceles triangles are always similar.', 'Hai tam giác cân luôn đồng dạng với nhau.', False)]

def b34_tf(r, lv):
    e, v, a = PICK(r, TF34)
    return dict(en=e, vi=v, ans=a, ee='Three cases: SSS, SAS (included angle), AA.', ev='Ba trường hợp: c.c.c, c.g.c (góc xen giữa), g.g.')

def b34_tf_sss(r, lv):
    q = b34_sss(r, lv); ok = 'not similar' not in q['opts'][0]
    a, b, c = map(int, __import__('re').findall(r'sides (\d+), (\d+), (\d+)', q['en'])[0])
    d, e, f = map(int, __import__('re').findall(r'sides (\d+), (\d+), (\d+)', q['en'])[1])
    return dict(en='Triangles with sides %d, %d, %d cm and %d, %d, %d cm are similar.' % (a, b, c, d, e, f), vi='Hai tam giác có các cạnh %d, %d, %d cm và %d, %d, %d cm thì đồng dạng.' % (a, b, c, d, e, f),
                ans=ok, ee=q['ee'], ev=q['ev'])

def b34_short(r, lv):
    q = b34_calc(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (theo cm)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

def b34_short_mirror(r, lv):
    q = b34_mirror(r, lv); return dict(en=q['en'] + ' (in m)', vi=q['vi'], key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

L34_GROUPS = [[('mcq', b34_which), ('mcq', b34_angle), ('mcq', b34_sss)], [('tf', b34_tf), ('tf', b34_tf_sss)], [('short', b34_short), ('short', b34_short_mirror)],
              [('mcq', b34_which), ('mcq', b34_which), ('mcq', b34_angle)], [('mcq', b34_sss), ('mcq', b34_angle), ('mcq', b34_which)],
              [('mcq', b34_calc), ('mcq', b34_sss), ('mcq', b34_calc)], [('mcq', b34_mirror), ('mcq', b34_calc), ('mcq', b34_mirror)]]

# =====================================================================================================
# BÀI 35. ĐỊNH LÍ PYTHAGORE
# =====================================================================================================
TRIP = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20), (15, 20, 25), (20, 21, 29), (9, 40, 41), (10, 24, 26), (12, 35, 37)]

def b35_hyp(r, lv):
    a, b, c = PICK(r, TRIP); n1 = PICK(r, ['ABC', 'MNP', 'DEF', 'HIK']); k = r.choice(['hyp', 'leg'])
    if k == 'hyp':
        return Q('Triangle \\(%s\\) is right-angled at \\(%s\\), \\(%s=%d\\) cm, \\(%s=%d\\) cm. Find \\(%s\\).' % (n1, n1[0], n1[:2], a, n1[0] + n1[2], b, n1[1:]),
                 'Tam giác \\(%s\\) vuông tại \\(%s\\), \\(%s=%d\\) cm, \\(%s=%d\\) cm. Tính \\(%s\\).' % (n1, n1[0], n1[:2], a, n1[0] + n1[2], b, n1[1:]),
                 '%d\\text{ cm}' % c, ['%d\\text{ cm}' % x for x in dict.fromkeys([a + b, b - a if b > a else a - b + 1, c + 1, (a + b) // 2]) if x != c and x > 0][:3],
                 '\\(%s^2=%d^2+%d^2=%d\\Rightarrow %s=%d\\).' % (n1[1:], a, b, c * c, n1[1:], c), '\\(%s^2=%d^2+%d^2=%d\\Rightarrow %s=%d\\).' % (n1[1:], a, b, c * c, n1[1:], c))
    return Q('Triangle \\(%s\\) is right-angled at \\(%s\\), \\(%s=%d\\) cm, \\(%s=%d\\) cm. Find \\(%s\\).' % (n1, n1[0], n1[1:], c, n1[:2], a, n1[0] + n1[2]),
             'Tam giác \\(%s\\) vuông tại \\(%s\\), \\(%s=%d\\) cm, \\(%s=%d\\) cm. Tính \\(%s\\).' % (n1, n1[0], n1[1:], c, n1[:2], a, n1[0] + n1[2]),
             '%d\\text{ cm}' % b, ['%d\\text{ cm}' % x for x in dict.fromkeys([c - a, c + a, b + 1, b - 1]) if x != b and x > 0][:3],
             '\\(%s^2=%d^2-%d^2=%d\\Rightarrow %s=%d\\).' % (n1[0] + n1[2], c, a, b * b, n1[0] + n1[2], b), '\\(%s^2=%d^2-%d^2=%d\\Rightarrow %s=%d\\).' % (n1[0] + n1[2], c, a, b * b, n1[0] + n1[2], b))

def b35_conv(r, lv):
    good = PICK(r, TRIP); bad = [(a, b, c + 1) for a, b, c in r.sample(TRIP, 3)]
    if any(x == good for x in bad): raise AssertionError
    f = lambda t: '%d,\\ %d,\\ %d' % t
    nm = PICK(r, ['An', 'Mai', 'Nam', 'Lan', 'Khoa', 'Linh', 'Minh', 'Chi']); obj = PICK(r, [('sticks', 'que tính'), ('straws', 'ống hút'), ('wooden bars', 'thanh gỗ')])
    return Q('%s has four sets of three %s (lengths in cm). Which set can form a right triangle?' % (nm, obj[0]), 'Bạn %s có bốn bộ ba %s (độ dài tính theo cm). Bộ nào ghép được thành một tam giác vuông?' % (nm, obj[1]), f(good), [f(x) for x in bad],
             '\\(%d^2+%d^2=%d=%d^2\\): by the converse of the Pythagorean theorem the triangle is right.' % (good[0], good[1], good[2] ** 2, good[2]),
             '\\(%d^2+%d^2=%d=%d^2\\): theo định lí Pythagore đảo, tam giác vuông.' % (good[0], good[1], good[2] ** 2, good[2]))

def b35_shapes(r, lv):
    a, b, c = PICK(r, [t for t in TRIP if t[0] % 1 == 0]); k = r.choice(['rhombus', 'rect', 'iso'])
    if k == 'rhombus':
        return Q('A rhombus has diagonals %d cm and %d cm. Find its side.' % (2 * a, 2 * b), 'Hình thoi có hai đường chéo %d cm và %d cm. Tính cạnh hình thoi.' % (2 * a, 2 * b),
                 '%d\\text{ cm}' % c, ['%d\\text{ cm}' % x for x in dict.fromkeys([2 * c, a + b, c + 1]) if x != c][:3],
                 'The diagonals bisect each other at right angles: side \\(=\\sqrt{%d^2+%d^2}=%d\\).' % (a, b, c), 'Hai đường chéo vuông góc tại trung điểm mỗi đường: cạnh \\(=\\sqrt{%d^2+%d^2}=%d\\).' % (a, b, c))
    if k == 'rect':
        return Q('A rectangle is %d cm long and %d cm wide. Find the length of its diagonal.' % (b, a), 'Hình chữ nhật dài %d cm, rộng %d cm. Tính độ dài đường chéo.' % (b, a),
                 '%d\\text{ cm}' % c, ['%d\\text{ cm}' % x for x in dict.fromkeys([a + b, c + 2, 2 * c]) if x != c][:3], '\\(\\sqrt{%d^2+%d^2}=%d\\).' % (b, a, c), '\\(\\sqrt{%d^2+%d^2}=%d\\).' % (b, a, c))
    return Q('An isosceles triangle has base %d cm and legs %d cm. Find the height to the base.' % (2 * a, c), 'Tam giác cân có đáy %d cm, cạnh bên %d cm. Tính đường cao ứng với cạnh đáy.' % (2 * a, c),
             '%d\\text{ cm}' % b, ['%d\\text{ cm}' % x for x in dict.fromkeys([c - a, b + 1, 2 * b, c]) if x != b][:3],
             'The height bisects the base: \\(\\sqrt{%d^2-%d^2}=%d\\).' % (c, a, b), 'Đường cao chia đôi cạnh đáy: \\(\\sqrt{%d^2-%d^2}=%d\\).' % (c, a, b))

def b35_square(r, lv):
    a, b, c = PICK(r, [(30, 40, 50), (60, 80, 100), (90, 120, 150), (45, 60, 75), (120, 160, 200)])
    pl = PICK(r, [('plaza', 'quảng trường'), ('park', 'công viên'), ('schoolyard', 'sân trường'), ('field', 'cánh đồng')])
    return Q('A rectangular %s is %d m by %d m. How many meters shorter is the diagonal path than walking along two sides?' % (pl[0], b, a),
             'Một %s hình chữ nhật kích thước %d m × %d m. Đi theo đường chéo ngắn hơn đi theo hai cạnh bao nhiêu mét?' % (pl[1], b, a),
             '%d\\text{ m}' % (a + b - c), ['%d\\text{ m}' % x for x in dict.fromkeys([c, a + b, b - a, a + b - c + 10]) if x != a + b - c][:3],
             'Diagonal \\(=\\sqrt{%d^2+%d^2}=%d\\); \\(%d+%d-%d=%d\\).' % (b, a, c, a, b, c, a + b - c), 'Đường chéo \\(=\\sqrt{%d^2+%d^2}=%d\\); \\(%d+%d-%d=%d\\).' % (b, a, c, a, b, c, a + b - c))

def b35_ladder(r, lv):
    a, b, c = PICK(r, [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15)]); s = PICK(r, [F(1, 2), F(1), F(1, 1)])
    L, foot, h = c * s, a * s, b * s
    return Q(E('A %(L)s m ladder leans against a wall; its foot is %(f)s m from the wall. How high up the wall does it reach?', L=L, f=foot), V('Một chiếc thang dài %(L)s m dựa vào tường, chân thang cách tường %(f)s m. Đầu thang chạm tường ở độ cao bao nhiêu mét?', L=L, f=foot),
             '%s\\text{ m}' % vn(h), ['%s\\text{ m}' % vn(x) for x in dict.fromkeys([L - foot, L + foot, h + 1]) if x != h][:3],
             E('\\(\\sqrt{%(L)s^2-%(f)s^2}=%(h)s\\) m.', L=L, f=foot, h=h), V('\\(\\sqrt{%(L)s^2-%(f)s^2}=%(h)s\\) m.', L=L, f=foot, h=h))

def b35_tf(r, lv):
    t = PICK(r, TRIP); ok = r.random() < .5; c = t if ok else (t[0], t[1], t[2] + PICK(r, [1, -1]))
    return dict(en='A triangle with sides %d cm, %d cm and %d cm is a right triangle.' % c, vi='Tam giác có ba cạnh %d cm, %d cm, %d cm là tam giác vuông.' % c, ans=ok,
                ee='\\(%d^2+%d^2=%d\\), \\(%d^2=%d\\).' % (c[0], c[1], c[0] ** 2 + c[1] ** 2, c[2], c[2] ** 2), ev='\\(%d^2+%d^2=%d\\), \\(%d^2=%d\\).' % (c[0], c[1], c[0] ** 2 + c[1] ** 2, c[2], c[2] ** 2))

TF35 = [('In a right triangle, the square of the hypotenuse equals the sum of the squares of the legs.', 'Trong tam giác vuông, bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông.', True),
        ('The hypotenuse is the longest side of a right triangle.', 'Cạnh huyền là cạnh dài nhất của tam giác vuông.', True),
        ('If \\(AB^2+AC^2=BC^2\\), then triangle \\(ABC\\) is right-angled at \\(B\\).', 'Nếu \\(AB^2+AC^2=BC^2\\) thì tam giác \\(ABC\\) vuông tại \\(B\\).', False),
        ('A triangle with sides 2, 3, 4 is a right triangle.', 'Tam giác có ba cạnh 2, 3, 4 là tam giác vuông.', False)]

def b35_tf_rule(r, lv):
    e, v, a = PICK(r, TF35)
    return dict(en=e, vi=v, ans=a, ee='\\(BC^2=AB^2+AC^2\\Leftrightarrow\\) the triangle is right-angled at \\(A\\) (the vertex opposite the longest side).', ev='\\(BC^2=AB^2+AC^2\\Leftrightarrow\\) tam giác vuông tại \\(A\\) (đỉnh đối diện cạnh lớn nhất).')

def b35_short(r, lv):
    q = b35_hyp(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (theo cm)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

def b35_short_sq(r, lv):
    q = b35_square(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L35_GROUPS = [[('mcq', b35_hyp), ('mcq', b35_conv), ('mcq', b35_shapes)], [('tf', b35_tf), ('tf', b35_tf_rule)], [('short', b35_short), ('short', b35_short_sq)],
              [('mcq', b35_hyp), ('mcq', b35_conv), ('mcq', b35_hyp)], [('mcq', b35_hyp), ('mcq', b35_conv), ('mcq', b35_shapes)],
              [('mcq', b35_shapes), ('mcq', b35_ladder), ('mcq', b35_shapes)], [('mcq', b35_square), ('mcq', b35_ladder), ('mcq', b35_square)]]

# =====================================================================================================
# BÀI 36. ĐỒNG DẠNG CỦA TAM GIÁC VUÔNG
# =====================================================================================================
CR2 = dict(acute=('an acute angle', 'một góc nhọn bằng nhau'), legs=('two legs proportional', 'hai cạnh góc vuông tỉ lệ'), hl=('hypotenuse and a leg proportional', 'cạnh huyền và cạnh góc vuông tỉ lệ'), none=('they are not similar', 'không đồng dạng'))

def b36_which(r, lv):
    k = r.choice(['acute', 'legs', 'hl']); m = PICK(r, [2, 3]); a, b, c = PICK(r, TRIP[:6])
    if k == 'acute':
        g = r.randint(25, 65); info = '\\(\\widehat{B}=%d^\\circ\\) and \\(\\widehat{E}=%d^\\circ\\)' % (g, g); infov = '\\(\\widehat{B}=%d^\\circ\\) và \\(\\widehat{E}=%d^\\circ\\)' % (g, g)
    elif k == 'legs':
        info = '\\(AB=%d, AC=%d, DE=%d, DF=%d\\) (cm)' % (a, b, a * m, b * m); infov = info
    else:
        info = '\\(BC=%d, AB=%d, EF=%d, DE=%d\\) (cm)' % (c, a, c * m, a * m); infov = info
    o = [k] + [z for z in CR2 if z != k]
    return Q('Triangles \\(ABC\\) and \\(DEF\\) are right-angled at \\(A\\) and \\(D\\), with %s. Why is \\(\\triangle ABC\\backsim\\triangle DEF\\)?' % info,
             'Hai tam giác \\(ABC\\), \\(DEF\\) vuông tại \\(A\\), \\(D\\) có %s. Vì sao \\(\\triangle ABC\\backsim\\triangle DEF\\)?' % infov,
             tx(*CR2[o[0]]), [tx(*CR2[z]) for z in o[1:]], 'Criterion: %s.' % CR2[k][0], 'Trường hợp: %s.' % CR2[k][1])

def b36_alt(r, lv):
    BH, CH = PICK(r, [(4, 9), (1, 4), (9, 16), (2, 8), (3, 12), (4, 16), (1, 9), (9, 25), (16, 9)])
    AH = int(math.isqrt(BH * CH)); BC = BH + CH; k = r.choice(['AH', 'AB2'])
    if k == 'AH':
        return Q('Triangle \\(ABC\\) is right-angled at \\(A\\) with altitude \\(AH\\); \\(BH=%d\\) cm, \\(CH=%d\\) cm. Find \\(AH\\).' % (BH, CH), 'Tam giác \\(ABC\\) vuông tại \\(A\\), đường cao \\(AH\\); \\(BH=%d\\) cm, \\(CH=%d\\) cm. Tính \\(AH\\).' % (BH, CH),
                 '%d\\text{ cm}' % AH, ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([F(BH + CH, 2), F(BH * CH), AH + 1, abs(CH - BH)]) if x != AH][:3],
                 '\\(\\triangle HBA\\backsim\\triangle HAC\\Rightarrow AH^2=BH\\cdot CH=%d\\Rightarrow AH=%d\\).' % (BH * CH, AH), '\\(\\triangle HBA\\backsim\\triangle HAC\\Rightarrow AH^2=BH\\cdot CH=%d\\Rightarrow AH=%d\\).' % (BH * CH, AH))
    AB2 = BH * BC
    return Q('Triangle \\(ABC\\) is right-angled at \\(A\\) with altitude \\(AH\\); \\(BH=%d\\) cm, \\(BC=%d\\) cm. Find \\(AB^2\\).' % (BH, BC), 'Tam giác \\(ABC\\) vuông tại \\(A\\), đường cao \\(AH\\); \\(BH=%d\\) cm, \\(BC=%d\\) cm. Tính \\(AB^2\\).' % (BH, BC),
             str(AB2), [str(x) for x in dict.fromkeys([BH * CH, CH * BC, BC * BC - BH * BH, AB2 + BH]) if x != AB2][:3],
             '\\(\\triangle HBA\\backsim\\triangle ABC\\Rightarrow AB^2=BH\\cdot BC=%d\\cdot %d=%d\\).' % (BH, BC, AB2), '\\(\\triangle HBA\\backsim\\triangle ABC\\Rightarrow AB^2=BH\\cdot BC=%d\\cdot %d=%d\\).' % (BH, BC, AB2))

def b36_shadow(r, lv):
    s1 = PICK(r, [F(1, 2), F(3, 2), F(2), F(6, 5)]); h1 = PICK(r, [F(1), F(3, 2), F(2)]); S = PICK(r, [4, 6, 8, 9, 10, 12])
    H = h1 * S / s1
    if H.denominator > 2 or H > 20: raise AssertionError
    return Q(E('At the same moment, a %(h1)s m stick casts a %(s1)s m shadow and a flagpole casts a %(S)s m shadow. How tall is the flagpole?', h1=h1, s1=s1, S=S),
             V('Cùng một thời điểm, một cây cọc cao %(h1)s m có bóng dài %(s1)s m, còn cột cờ có bóng dài %(S)s m. Cột cờ cao bao nhiêu mét?', h1=h1, s1=s1, S=S),
             '%s\\text{ m}' % vn(H), ['%s\\text{ m}' % vn(x) for x in dict.fromkeys([s1 * S / h1, H + 1, S + h1 - s1, H * 2]) if x != H and x.denominator <= 10][:3],
             E('The two right triangles are similar (equal angles of the sun’s rays): \\(\\dfrac{H}{%(h1)s}=\\dfrac{%(S)s}{%(s1)s}\\Rightarrow H=%(H)s\\) m.', h1=h1, S=S, s1=s1, H=H),
             V('Hai tam giác vuông đồng dạng (tia nắng tạo góc bằng nhau): \\(\\dfrac{H}{%(h1)s}=\\dfrac{%(S)s}{%(s1)s}\\Rightarrow H=%(H)s\\) m.', h1=h1, S=S, s1=s1, H=H))

def b36_legs(r, lv):
    a, b, c = PICK(r, TRIP[:8]); m = PICK(r, [2, 3, 4, F(1, 2), F(3, 2)])
    if (a * m).denominator > 1 or (b * m).denominator > 1: raise AssertionError
    return Q('Right triangles \\(ABC\\) (\\(\\widehat{A}=90^\\circ\\)) and \\(DEF\\) (\\(\\widehat{D}=90^\\circ\\)) have \\(AB=%d, AC=%d, DE=%s, DF=%s\\) (cm), and \\(BC=%d\\) cm. Find \\(EF\\).' % (a, b, vn(a * m), vn(b * m), c),
             'Hai tam giác \\(ABC\\) vuông tại \\(A\\), \\(DEF\\) vuông tại \\(D\\) có \\(AB=%d, AC=%d, DE=%s, DF=%s\\) (cm), \\(BC=%d\\) cm. Tính \\(EF\\).' % (a, b, vn(a * m), vn(b * m), c),
             '%s\\text{ cm}' % vn(c * m), ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([F(c) / m, c * m + 1, a * m + b * m, c + m, c * m + 2]) if x != c * m and x > 0][:3],
             'Legs proportional (ratio \\(%s\\)) ⇒ similar; \\(EF=%s\\cdot %d=%s\\).' % (fr(F(m)), fr(F(m)), c, vn(c * m)), 'Hai cạnh góc vuông tỉ lệ (tỉ số \\(%s\\)) ⇒ đồng dạng; \\(EF=%s\\cdot %d=%s\\).' % (fr(F(m)), fr(F(m)), c, vn(c * m)))

TF36 = [('Two right triangles with an equal acute angle are similar.', 'Hai tam giác vuông có một góc nhọn bằng nhau thì đồng dạng.', True),
        ('Two right triangles are always similar.', 'Hai tam giác vuông bất kì luôn đồng dạng.', False),
        ('In a right triangle with altitude \\(AH\\) to the hypotenuse, \\(AH^2=BH\\cdot CH\\).', 'Trong tam giác \\(ABC\\) vuông tại \\(A\\), đường cao \\(AH\\) thì \\(AH^2=BH\\cdot CH\\).', True),
        ('If the hypotenuse and a leg of one right triangle are proportional to the hypotenuse and a leg of another, the triangles are similar.', 'Nếu cạnh huyền và một cạnh góc vuông của tam giác vuông này tỉ lệ với cạnh huyền và một cạnh góc vuông của tam giác vuông kia thì hai tam giác đồng dạng.', True)]

def b36_tf(r, lv):
    e, v, a = PICK(r, TF36)
    return dict(en=e, vi=v, ans=a, ee='Right triangles are similar if: an acute angle is equal; or the legs are proportional; or the hypotenuse and a leg are proportional.', ev='Hai tam giác vuông đồng dạng nếu: có một góc nhọn bằng nhau; hoặc hai cạnh góc vuông tỉ lệ; hoặc cạnh huyền và cạnh góc vuông tỉ lệ.')

def b36_tf_alt(r, lv):
    BH, CH = PICK(r, [(4, 9), (1, 4), (9, 16), (2, 8), (3, 12)]); AH = int(math.isqrt(BH * CH)); ok = r.random() < .5; c = AH if ok else AH + 1
    return dict(en='Right triangle \\(ABC\\) (\\(\\widehat{A}=90^\\circ\\)) has altitude \\(AH\\), \\(BH=%d\\) cm, \\(CH=%d\\) cm. Then \\(AH=%d\\) cm.' % (BH, CH, c),
                vi='Tam giác \\(ABC\\) vuông tại \\(A\\), đường cao \\(AH\\), \\(BH=%d\\) cm, \\(CH=%d\\) cm. Khi đó \\(AH=%d\\) cm.' % (BH, CH, c), ans=ok,
                ee='\\(AH^2=%d\\cdot %d=%d\\Rightarrow AH=%d\\).' % (BH, CH, BH * CH, AH), ev='\\(AH^2=%d\\cdot %d=%d\\Rightarrow AH=%d\\).' % (BH, CH, BH * CH, AH))

def b36_short(r, lv):
    q = b36_shadow(r, lv); return dict(en=q['en'] + ' (in m)', vi=q['vi'], key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

def b36_short_alt(r, lv):
    BH, CH = PICK(r, [(4, 9), (1, 4), (9, 16), (2, 8), (3, 12), (4, 16), (1, 9), (9, 25)]); AH = int(math.isqrt(BH * CH))
    return dict(en='Right triangle \\(ABC\\) (\\(\\widehat{A}=90^\\circ\\)), altitude \\(AH\\), \\(BH=%d\\) cm, \\(CH=%d\\) cm. Find \\(AH\\) (cm).' % (BH, CH),
                vi='Tam giác \\(ABC\\) vuông tại \\(A\\), đường cao \\(AH\\), \\(BH=%d\\) cm, \\(CH=%d\\) cm. Tính \\(AH\\) (cm).' % (BH, CH), key=str(AH),
                ee='\\(AH^2=BH\\cdot CH=%d\\).' % (BH * CH), ev='\\(AH^2=BH\\cdot CH=%d\\).' % (BH * CH))

L36_GROUPS = [[('mcq', b36_which), ('mcq', b36_alt), ('mcq', b36_legs)], [('tf', b36_tf), ('tf', b36_tf_alt)], [('short', b36_short), ('short', b36_short_alt)],
              [('mcq', b36_which), ('mcq', b36_which), ('mcq', b36_which)], [('mcq', b36_legs), ('mcq', b36_alt), ('mcq', b36_which)],
              [('mcq', b36_alt), ('mcq', b36_legs), ('mcq', b36_alt)], [('mcq', b36_shadow), ('mcq', b34_mirror), ('mcq', b36_shadow)]]

# =====================================================================================================
# BÀI 37. HÌNH ĐỒNG DẠNG
# =====================================================================================================
def b37_center(r, lv):
    k = PICK(r, [F(3, 2), F(2), F(3), F(1, 2), F(2, 3), F(5, 2)]); OA = PICK(r, [2, 3, 4, 6, 8, 10])
    if (OA * k).denominator > 2: raise AssertionError
    P = PICK(r, ['A', 'B', 'C', 'M'])
    return Q('\\(%s^{\\prime}\\) is the image of \\(%s\\) in a dilation with center \\(O\\) and scale factor \\(%s\\) (\\(%s^{\\prime}\\) on ray \\(O%s\\)). Given \\(O%s=%d\\) cm, find \\(O%s^{\\prime}\\).' % (P, P, fr(k), P, P, P, OA, P),
             'Điểm \\(%s^{\\prime}\\) là ảnh của \\(%s\\) qua phép vị tự tâm \\(O\\), tỉ số \\(%s\\) (\\(%s^{\\prime}\\) thuộc tia \\(O%s\\)). Biết \\(O%s=%d\\) cm. Tính \\(O%s^{\\prime}\\).' % (P, P, fr(k), P, P, P, OA, P),
             '%s\\text{ cm}' % vn(OA * k), ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([OA / k, OA * k + OA, OA + k, OA * k - 1]) if x != OA * k and x > 0 and x.denominator <= 4][:3],
             '\\(O%s^{\\prime}=%s\\cdot %d=%s\\).' % (P, fr(k), OA, vn(OA * k)), '\\(O%s^{\\prime}=%s\\cdot %d=%s\\).' % (P, fr(k), OA, vn(OA * k)))

def b37_kind(r, lv):
    k = PICK(r, [F(3, 2), F(2), F(3), F(1, 2), F(2, 3), F(1, 3), F(5, 4)])
    good = tx('an enlargement', 'phóng to') if k > 1 else tx('a reduction', 'thu nhỏ'); bad = tx('a reduction', 'thu nhỏ') if k > 1 else tx('an enlargement', 'phóng to')
    ob = PICK(r, [('A photo', 'Một bức ảnh'), ('A logo', 'Một biểu trưng (logo)'), ('A triangle', 'Một tam giác'), ('A floor plan', 'Một bản vẽ mặt bằng'), ('A poster', 'Một tấm áp phích')])
    return Q('%s is transformed into a similar figure with scale factor \\(%s\\). This is' % (ob[0], fr(k)), '%s được biến thành hình đồng dạng với nó theo tỉ số \\(%s\\). Đó là phép' % (ob[1], fr(k)), good,
             [bad, tx('a congruence (scale factor 1)', 'biến hình bằng nhau (tỉ số 1)'), tx('impossible to tell', 'không xác định được')],
             'Scale factor %s 1.' % ('>' if k > 1 else '<'), 'Tỉ số %s 1.' % ('>' if k > 1 else '<'))

def b37_label(r, lv):
    W, H = PICK(r, [(12, 8), (10, 6), (15, 10), (16, 12), (20, 15)]); k = PICK(r, [F(3, 2), F(7, 4), F(2), F(5, 4), F(5, 2)]); W2 = W * k; H2 = H * k
    if W2.denominator > 2 or H2.denominator > 2: raise AssertionError
    return Q(E('A label %(W)s cm × %(H)s cm is enlarged so that its length becomes %(W2)s cm. What is its new width?', W=W, H=H, W2=W2), V('Một nhãn trang trí %(W)s cm × %(H)s cm được phóng to sao cho chiều dài thành %(W2)s cm. Chiều rộng mới là bao nhiêu?', W=W, H=H, W2=W2),
             '%s\\text{ cm}' % vn(H2), ['%s\\text{ cm}' % vn(x) for x in dict.fromkeys([H + W2 - W, H * W2 / W * 2, H2 + 1]) if x != H2][:3],
             E('Scale factor \\(\\dfrac{%(W2)s}{%(W)s}=%(k)s\\); width \\(%(H)s\\cdot %(k)s=%(H2)s\\) cm.', W2=W2, W=W, k=fr(k), H=H, H2=H2), V('Tỉ số \\(\\dfrac{%(W2)s}{%(W)s}=%(k)s\\); chiều rộng \\(%(H)s\\cdot %(k)s=%(H2)s\\) cm.', W2=W2, W=W, k=fr(k), H=H, H2=H2))

def b37_area(r, lv):
    k = PICK(r, [2, 3, 4, F(1, 2), F(3, 2)]); S = PICK(r, [12, 16, 20, 24, 36])
    S2 = S * k * k
    if S2.denominator > 4: raise AssertionError
    return Q('Two similar figures have scale factor \\(%s\\) (new to old). The old figure has area %d cm². What is the area of the new figure?' % (fr(F(k)), S),
             'Hai hình đồng dạng với tỉ số \\(%s\\) (hình mới so với hình cũ). Hình cũ có diện tích %d cm². Diện tích hình mới là' % (fr(F(k)), S),
             '%s\\text{ cm}^2' % vn(S2), ['%s\\text{ cm}^2' % vn(x) for x in dict.fromkeys([S * F(k), S * F(k) * 2, S / F(k)]) if x != S2][:3],
             'Areas are in the ratio \\(k^2\\): \\(%d\\cdot %s=%s\\).' % (S, fr(F(k) ** 2), vn(S2)), 'Tỉ số diện tích bằng \\(k^2\\): \\(%d\\cdot %s=%s\\).' % (S, fr(F(k) ** 2), vn(S2)))

def b37_map(r, lv):
    sc = PICK(r, [10000, 20000, 25000, 50000, 100000]); d = PICK(r, [2, 3, 4, 5, 6, 8, 12]); real = F(d * sc, 100000)
    return Q('On a map with scale 1 : %d, two schools are %d cm apart. What is the real distance?' % (sc, d), 'Trên bản đồ tỉ lệ 1 : %d, khoảng cách giữa hai trường là %d cm. Khoảng cách thực tế là' % (sc, d),
             '%s\\text{ km}' % vn(real), ['%s\\text{ km}' % vn(x) for x in dict.fromkeys([real * 10, real / 10, F(d * sc, 1000)]) if x != real][:3],
             E('\\(%(d)s\\cdot %(sc)s=%(cm)s\\) cm \\(=%(km)s\\) km.', d=d, sc=sc, cm=d * sc, km=real), V('\\(%(d)s\\cdot %(sc)s=%(cm)s\\) cm \\(=%(km)s\\) km.', d=d, sc=sc, cm=d * sc, km=real))

TF37 = [('Two figures that are homothetic are similar.', 'Hai hình đồng dạng phối cảnh (vị tự) thì đồng dạng.', True),
        ('A dilation with scale factor 2 doubles all lengths and all areas.', 'Phép vị tự tỉ số 2 làm mọi độ dài và mọi diện tích tăng gấp đôi.', False),
        ('Any two circles are similar.', 'Hai đường tròn bất kì luôn đồng dạng.', True),
        ('Any two rectangles are similar.', 'Hai hình chữ nhật bất kì luôn đồng dạng.', False),
        ('A map is a figure similar to the real region it shows.', 'Bản đồ là một hình đồng dạng với vùng đất thật mà nó biểu diễn.', True)]

def b37_tf(r, lv):
    e, v, a = PICK(r, TF37)
    return dict(en=e, vi=v, ans=a, ee='Similar figures: same shape; lengths in ratio \\(k\\), areas in ratio \\(k^2\\).', ev='Hình đồng dạng: cùng hình dạng; độ dài tỉ lệ \\(k\\), diện tích tỉ lệ \\(k^2\\).')

def b37_tf_calc(r, lv):
    k = PICK(r, [F(3, 2), F(2), F(3)]); OA = PICK(r, [2, 4, 6]); ok = r.random() < .5; c = OA * k if ok else OA * k + OA
    return dict(en='In a dilation with center \\(O\\) and scale factor \\(%s\\), \\(OA=%d\\) cm, so \\(OA^{\\prime}=%s\\) cm.' % (fr(k), OA, vn(c)),
                vi='Qua phép vị tự tâm \\(O\\) tỉ số \\(%s\\), \\(OA=%d\\) cm nên \\(OA^{\\prime}=%s\\) cm.' % (fr(k), OA, vn(c)), ans=ok,
                ee='\\(OA^{\\prime}=%s\\cdot %d=%s\\).' % (fr(k), OA, vn(OA * k)), ev='\\(OA^{\\prime}=%s\\cdot %d=%s\\).' % (fr(k), OA, vn(OA * k)))

def b37_short(r, lv):
    q = b37_label(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (theo cm)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

def b37_short_map(r, lv):
    q = b37_map(r, lv); return dict(en=q['en'] + ' (in km)', vi=q['vi'] + ' (theo km)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

L37_GROUPS = [[('mcq', b37_kind), ('mcq', b37_center), ('mcq', b37_area)], [('tf', b37_tf), ('tf', b37_tf_calc)], [('short', b37_short), ('short', b37_short_map)],
              [('mcq', b37_kind), ('mcq', b37_center), ('mcq', b37_kind)], [('mcq', b37_center), ('mcq', b37_area), ('mcq', b37_center)],
              [('mcq', b37_label), ('mcq', b37_area), ('mcq', b37_label)], [('mcq', b37_map), ('mcq', b37_label), ('mcq', b37_map)]]
