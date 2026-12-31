# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 8. Những hình hình học cơ bản (Bài 32–37).
Bám theo TLTA Toán 6 (2026), Lesson 32–37. Kí hiệu: \\(A\\in d\\), tia \\(Ox\\), đoạn thẳng \\(AB\\), \\(\\widehat{xOy}\\);
độ dài Mức 1 dấu phẩy thập phân (viết {,})."""
import math
from fractions import Fraction as Fr
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ

def C2(n): return n * (n - 1) // 2
def L(r, n, ex=''):
    """n chữ cái in hoa khác nhau, theo thứ tự bảng chữ cái."""
    pool = [c for c in 'ABCDEFGHIKMNPQ' if c not in ex]; s = r.randint(0, len(pool) - n); return pool[s:s + n]
def bad3(g, c):
    out = []
    for x in list(c) + [g + 1, g + 2, g - 1, g + 3, g + 4]:
        if x != g and x not in out and x > 0: out.append(x)
    return [str(x) for x in out[:3]]
def num(x):
    x = Fr(x); return str(x.numerator) if x.denominator == 1 else ('%g' % float(x)).replace('.', '{,}')

# =====================================================================================================
# BÀI 32. ĐIỂM VÀ ĐƯỜNG THẲNG
# =====================================================================================================
def b32_symbol(r, lv):
    A, B = L(r, 2); d = PICK(r, 'abdmn'); k = PICK(r, ['in', 'out'])
    if k == 'in':
        return Q4('Point \\(%s\\) lies on line \\(%s\\) and point \\(%s\\) does not. Which is correct?' % (A, d, B), 'Điểm \\(%s\\) nằm trên đường thẳng \\(%s\\), điểm \\(%s\\) không nằm trên \\(%s\\). Cách viết nào đúng?' % (A, d, B, d),
                  '%s\\in %s,\\ %s\\notin %s' % (A, d, B, d), ['%s\\notin %s,\\ %s\\in %s' % (A, d, B, d), '%s\\in %s,\\ %s\\in %s' % (A, d, B, d), '%s\\in %s,\\ %s\\in %s' % (d, A, d, B)],
                  '\\(\\in\\): lies on (belongs to); \\(\\notin\\): does not lie on.', '\\(\\in\\): thuộc (nằm trên); \\(\\notin\\): không thuộc.')
    return Q4('How many lines pass through two distinct points \\(%s\\) and \\(%s\\)?' % (A, B), 'Có bao nhiêu đường thẳng đi qua hai điểm phân biệt \\(%s\\) và \\(%s\\)?' % (A, B), tx('exactly one', 'đúng một'),
              [tx('two', 'hai'), tx('none', 'không có'), tx('infinitely many', 'vô số')], 'There is exactly one line through two distinct points.', 'Có một và chỉ một đường thẳng đi qua hai điểm phân biệt.')

def b32_lines(r, lv):
    n = r.randint(3, 9); P = L(r, n)
    return Q4('There are %d points %s, no three of them collinear. How many lines pass through two of these points?' % (n, ', '.join(P)), 'Cho %d điểm %s, trong đó không có ba điểm nào thẳng hàng. Có bao nhiêu đường thẳng đi qua hai trong các điểm đó?' % (n, ', '.join(P)),
              str(C2(n)), bad3(C2(n), [n * (n - 1), n, C2(n) + 1]), 'Each point joins \\(%d\\) others; each line is counted twice: \\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n - 1, n, n - 1, C2(n)),
              'Mỗi điểm nối với \\(%d\\) điểm còn lại, mỗi đường thẳng được tính hai lần: \\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n - 1, n, n - 1, C2(n)))

def b32_relation(r, lv):
    k = PICK(r, ['par', 'cut', 'same'])
    q = {'par': ('have no common point', 'không có điểm chung nào', ('parallel', 'song song')), 'cut': ('have exactly one common point', 'có đúng một điểm chung', ('intersecting', 'cắt nhau')),
         'same': ('have two (or more) common points', 'có hai (hoặc nhiều hơn) điểm chung', ('coincident', 'trùng nhau'))}[k]
    a, b = r.sample('abcdmn', 2)
    return Q4('Lines \\(%s\\) and \\(%s\\) %s. They are…' % (a, b, q[0]), 'Hai đường thẳng \\(%s\\) và \\(%s\\) %s. Hai đường thẳng đó' % (a, b, q[1]), tx(q[2][0], q[2][1]),
              [tx(x[0], x[1]) for x in [('parallel', 'song song'), ('intersecting', 'cắt nhau'), ('coincident', 'trùng nhau')] if x != q[2]] + [tx('perpendicular only', 'chỉ có thể vuông góc')],
              'No common point: parallel; one common point: intersecting; two common points: coincident.', 'Không có điểm chung: song song; một điểm chung: cắt nhau; hai điểm chung: trùng nhau.')

def b32_collinear(r, lv):
    m = r.randint(3, 5); P = L(r, m + 1); on, off = P[:m], P[m]; d = PICK(r, 'abd')
    k = C2(m) * (m - 2) // 3 if m >= 3 else 0
    return Q4('Points %s lie on line \\(%s\\); point \\(%s\\) does not. How many sets of three collinear points are there?' % (', '.join('\\(%s\\)' % p for p in on), d, off),
              'Các điểm %s nằm trên đường thẳng \\(%s\\); điểm \\(%s\\) không nằm trên \\(%s\\). Có bao nhiêu bộ ba điểm thẳng hàng?' % (', '.join('\\(%s\\)' % p for p in on), d, off, d),
              str(k), bad3(k, [C2(m), m, k + 1]), 'Choose any 3 of the %d points on \\(%s\\): %d sets.' % (m, d, k), 'Chọn 3 điểm bất kì trong %d điểm trên \\(%s\\): %d bộ.' % (m, d, k))

def b32_real(r, lv):
    k = PICK(r, [('the two rails of a straight railway', 'hai thanh ray của một đoạn đường sắt thẳng', 'par'), ('two opposite edges of a desk top', 'hai mép đối diện của mặt bàn', 'par'),
                 ('the two hands of a clock at 3 o’clock (as lines)', 'hai kim đồng hồ lúc 3 giờ (coi là đường thẳng)', 'cut'), ('two crossing roads', 'hai con đường giao nhau', 'cut'), ('the two lines of a pedestrian crossing stripe', 'hai mép của một vạch kẻ đường', 'par')])
    m = {'par': ('parallel', 'song song'), 'cut': ('intersecting', 'cắt nhau')}
    return Q4('Which model best describes %s?' % k[0], 'Hình ảnh %s gợi nên hai đường thẳng như thế nào?' % k[1], tx(*m[k[2]]), [tx(*m['cut' if k[2] == 'par' else 'par']), tx('coincident', 'trùng nhau'), tx('collinear points', 'ba điểm thẳng hàng')],
              'Parallel lines never meet; intersecting lines meet at one point.', 'Hai đường thẳng song song không có điểm chung; cắt nhau có một điểm chung.')

TF32 = [('Through two distinct points there is exactly one line.', 'Có một và chỉ một đường thẳng đi qua hai điểm phân biệt.', True), ('Two distinct lines can have two common points.', 'Hai đường thẳng phân biệt có thể có hai điểm chung.', False),
        ('Three points on the same line are collinear.', 'Ba điểm cùng nằm trên một đường thẳng là ba điểm thẳng hàng.', True), ('Two parallel lines have one common point.', 'Hai đường thẳng song song có một điểm chung.', False),
        ('A line can be named by two of its points, e.g. line \\(AB\\).', 'Có thể đặt tên đường thẳng bằng hai điểm thuộc nó, chẳng hạn đường thẳng \\(AB\\).', True), ('A line has two endpoints.', 'Đường thẳng có hai đầu mút.', False)]

def b32_tf_calc(r, lv):
    n = r.randint(3, 8); ok = r.random() < .5; c = C2(n) if ok else n * (n - 1)
    return dict(en='Through %d points, no three collinear, we can draw %d lines (each through two points).' % (n, c), vi='Qua %d điểm, không có ba điểm nào thẳng hàng, vẽ được %d đường thẳng (mỗi đường đi qua hai điểm).' % (n, c), ans=ok,
                ee='\\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)), ev='\\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)))

def b32_short(r, lv):
    q = b32_lines(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])
def b32_short2(r, lv):
    q = b32_collinear(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L32_GROUPS = [[('mcq', b32_symbol), ('mcq', b32_relation), ('mcq', b32_symbol)], [('tf', TFQ(TF32)), ('tf', b32_tf_calc)], [('short', b32_short), ('short', b32_short2)],
              [('mcq', b32_relation), ('mcq', b32_symbol), ('mcq', b32_collinear)], [('mcq', b32_collinear), ('mcq', b32_lines), ('mcq', b32_relation)],
              [('mcq', b32_lines), ('mcq', b32_real), ('mcq', b32_collinear)], [('mcq', b32_real), ('mcq', b32_lines), ('mcq', b32_collinear)]]

# =====================================================================================================
# BÀI 33. ĐIỂM NẰM GIỮA HAI ĐIỂM. TIA
# =====================================================================================================
def b33_between(r, lv):
    P = L(r, 3); order = P[:]; r.shuffle(order); k = PICK(r, ['mid', 'opp', 'same'])
    s = '\\(%s, %s, %s\\)' % tuple(order)
    if k == 'mid':
        return Q4('Points %s lie on a line in this order. Which point lies between the other two?' % s, 'Ba điểm %s nằm trên một đường thẳng theo thứ tự đó. Điểm nào nằm giữa hai điểm còn lại?' % s,
                  tx('\\(%s\\)' % order[1], '\\(%s\\)' % order[1]), [tx('\\(%s\\)' % order[0], '\\(%s\\)' % order[0]), tx('\\(%s\\)' % order[2], '\\(%s\\)' % order[2]), tx('none of them', 'không có điểm nào')],
                  'The middle point in the order.', 'Điểm đứng giữa theo thứ tự.')
    if k == 'opp':
        return Q4('Points %s lie on a line in this order. Which two points lie on opposite sides of \\(%s\\)?' % (s, order[1]), 'Ba điểm %s nằm trên một đường thẳng theo thứ tự đó. Hai điểm nào nằm khác phía đối với điểm \\(%s\\)?' % (s, order[1]),
                  tx('\\(%s\\) and \\(%s\\)' % (order[0], order[2]), '\\(%s\\) và \\(%s\\)' % (order[0], order[2])), [tx('\\(%s\\) and \\(%s\\)' % (order[0], order[1]), '\\(%s\\) và \\(%s\\)' % (order[0], order[1])), tx('\\(%s\\) and \\(%s\\)' % (order[1], order[2]), '\\(%s\\) và \\(%s\\)' % (order[1], order[2])), tx('no two points', 'không có hai điểm nào')],
                  '\\(%s\\) lies between \\(%s\\) and \\(%s\\).' % (order[1], order[0], order[2]), '\\(%s\\) nằm giữa \\(%s\\) và \\(%s\\).' % (order[1], order[0], order[2]))
    return Q4('Points %s lie on a line in this order. Which two points lie on the same side of \\(%s\\)?' % (s, order[0]), 'Ba điểm %s nằm trên một đường thẳng theo thứ tự đó. Hai điểm nào nằm cùng phía đối với điểm \\(%s\\)?' % (s, order[0]),
              tx('\\(%s\\) and \\(%s\\)' % (order[1], order[2]), '\\(%s\\) và \\(%s\\)' % (order[1], order[2])), [tx('\\(%s\\) and \\(%s\\)' % (order[0], order[1]), '\\(%s\\) và \\(%s\\)' % (order[0], order[1])), tx('\\(%s\\) and \\(%s\\)' % (order[0], order[2]), '\\(%s\\) và \\(%s\\)' % (order[0], order[2])), tx('no two points', 'không có hai điểm nào')],
              '\\(%s\\) is at one end; the other two are on the same side of it.' % order[0], '\\(%s\\) ở một đầu; hai điểm kia nằm cùng phía đối với nó.' % order[0])

def b33_rays(r, lv):
    n = r.randint(2, 7); P = L(r, n)
    return Q4('On a line \\(xy\\) there are %d distinct points %s. How many rays are there whose endpoint is one of these points and which lie on \\(xy\\)?' % (n, ', '.join(P)),
              'Trên đường thẳng \\(xy\\) có %d điểm phân biệt %s. Có bao nhiêu tia nằm trên \\(xy\\) có gốc là một trong các điểm đó?' % (n, ', '.join(P)),
              str(2 * n), bad3(2 * n, [n, C2(n), 2 * n + 2]), 'Each point is the endpoint of exactly 2 opposite rays: \\(2\\cdot %d=%d\\).' % (n, 2 * n), 'Mỗi điểm là gốc của đúng 2 tia đối nhau: \\(2\\cdot %d=%d\\).' % (n, 2 * n))

def b33_opp(r, lv):
    O = PICK(r, 'OIMK'); A, B = L(r, 2, O); k = PICK(r, ['opp', 'same'])
    if k == 'opp':
        return Q4('Point \\(%s\\) lies between \\(%s\\) and \\(%s\\) on a line. Which pair of rays are opposite rays?' % (O, A, B), 'Điểm \\(%s\\) nằm giữa hai điểm \\(%s\\) và \\(%s\\) trên một đường thẳng. Hai tia nào đối nhau?' % (O, A, B),
                  tx('\\(%s%s\\) and \\(%s%s\\)' % (O, A, O, B), '\\(%s%s\\) và \\(%s%s\\)' % (O, A, O, B)), [tx('\\(%s%s\\) and \\(%s%s\\)' % (A, O, B, O), '\\(%s%s\\) và \\(%s%s\\)' % (A, O, B, O)), tx('\\(%s%s\\) and \\(%s%s\\)' % (A, O, A, B), '\\(%s%s\\) và \\(%s%s\\)' % (A, O, A, B)), tx('\\(%s%s\\) and \\(%s%s\\)' % (O, A, A, B), '\\(%s%s\\) và \\(%s%s\\)' % (O, A, A, B))],
                  'Opposite rays have the same endpoint and form a line.', 'Hai tia đối nhau chung gốc và tạo thành một đường thẳng.')
    return Q4('Points \\(%s, %s, %s\\) lie on a line in this order. Which two rays coincide?' % (O, A, B), 'Ba điểm \\(%s, %s, %s\\) nằm trên một đường thẳng theo thứ tự đó. Hai tia nào trùng nhau?' % (O, A, B),
              tx('\\(%s%s\\) and \\(%s%s\\)' % (O, A, O, B), '\\(%s%s\\) và \\(%s%s\\)' % (O, A, O, B)), [tx('\\(%s%s\\) and \\(%s%s\\)' % (A, O, A, B), '\\(%s%s\\) và \\(%s%s\\)' % (A, O, A, B)), tx('\\(%s%s\\) and \\(%s%s\\)' % (B, O, O, B), '\\(%s%s\\) và \\(%s%s\\)' % (B, O, O, B)), tx('\\(%s%s\\) and \\(%s%s\\)' % (A, B, B, A), '\\(%s%s\\) và \\(%s%s\\)' % (A, B, B, A))],
              'Same endpoint \\(%s\\), same direction.' % O, 'Chung gốc \\(%s\\), cùng hướng.' % O)

def b33_noncol(r, lv):
    n = r.randint(3, 6); P = L(r, n)
    return Q4('Points %s are given, no three collinear. How many rays have their endpoint at one of these points and pass through another of them?' % ', '.join(P), 'Cho các điểm %s, không có ba điểm nào thẳng hàng. Có bao nhiêu tia có gốc là một điểm và đi qua một điểm khác trong các điểm đó?' % ', '.join(P),
              str(n * (n - 1)), bad3(n * (n - 1), [C2(n), 2 * n, n * n]), 'Each point is the endpoint of %d rays: \\(%d\\cdot %d=%d\\).' % (n - 1, n, n - 1, n * (n - 1)), 'Mỗi điểm là gốc của %d tia: \\(%d\\cdot %d=%d\\).' % (n - 1, n, n - 1, n * (n - 1)))

def b33_name(r, lv):
    O = PICK(r, 'OAM'); x = PICK(r, ['x', 'y', 'z', 't']); k = PICK(r, ['root', 'name'])
    if k == 'root':
        return Q4('What is the endpoint of ray \\(%s%s\\)?' % (O, x), 'Gốc của tia \\(%s%s\\) là', tx('point \\(%s\\)' % O, 'điểm \\(%s\\)' % O), [tx('\\(%s\\)' % x, '\\(%s\\)' % x), tx('it has no endpoint', 'tia không có gốc'), tx('it has two endpoints', 'tia có hai gốc')],
                  'A ray is named by its endpoint first.', 'Tên tia viết gốc trước.')
    A, B = L(r, 2, O)
    return Q4('Ray \\(%s%s\\) starts at \\(%s\\) and passes through \\(%s\\). Which statement is correct?' % (A, B, A, B), 'Tia \\(%s%s\\) có gốc \\(%s\\) và đi qua \\(%s\\). Khẳng định nào đúng?' % (A, B, A, B),
              tx('rays \\(%s%s\\) and \\(%s%s\\) are different' % (A, B, B, A), 'tia \\(%s%s\\) và tia \\(%s%s\\) khác nhau' % (A, B, B, A)), [tx('rays \\(%s%s\\) and \\(%s%s\\) are the same' % (A, B, B, A), 'tia \\(%s%s\\) và tia \\(%s%s\\) là một' % (A, B, B, A)), tx('the endpoint of ray \\(%s%s\\) is \\(%s\\)' % (A, B, B), 'gốc của tia \\(%s%s\\) là \\(%s\\)' % (A, B, B)), tx('ray \\(%s%s\\) has length \\(%s%s\\)' % (A, B, A, B), 'tia \\(%s%s\\) có độ dài \\(%s%s\\)' % (A, B, A, B))],
              'Rays \\(%s%s\\) and \\(%s%s\\) have different endpoints.' % (A, B, B, A), 'Hai tia \\(%s%s\\) và \\(%s%s\\) có gốc khác nhau.' % (A, B, B, A))

TF33 = [('Two opposite rays form a line.', 'Hai tia đối nhau tạo thành một đường thẳng.', True), ('A ray has two endpoints.', 'Tia có hai gốc.', False),
        ('Rays \\(AB\\) and \\(BA\\) are the same ray.', 'Tia \\(AB\\) và tia \\(BA\\) là một tia.', False), ('If \\(M\\) lies between \\(A\\) and \\(B\\), then \\(A\\) and \\(B\\) lie on opposite sides of \\(M\\).', 'Nếu \\(M\\) nằm giữa \\(A\\) và \\(B\\) thì \\(A\\) và \\(B\\) nằm khác phía đối với \\(M\\).', True),
        ('Each point on a line is the endpoint of two opposite rays.', 'Mỗi điểm trên một đường thẳng là gốc chung của hai tia đối nhau.', True)]

def b33_tf_calc(r, lv):
    n = r.randint(2, 6); ok = r.random() < .5; c = 2 * n if ok else n
    return dict(en='On a line there are %d points; there are %d rays on the line with endpoint at one of these points.' % (n, c), vi='Trên một đường thẳng có %d điểm; có %d tia nằm trên đường thẳng đó có gốc là một trong các điểm đó.' % (n, c), ans=ok,
                ee='\\(2\\cdot %d=%d\\).' % (n, 2 * n), ev='\\(2\\cdot %d=%d\\).' % (n, 2 * n))

def b33_short(r, lv):
    q = b33_rays(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])
def b33_short2(r, lv):
    q = b33_noncol(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L33_GROUPS = [[('mcq', b33_between), ('mcq', b33_name), ('mcq', b33_between)], [('tf', TFQ(TF33)), ('tf', b33_tf_calc)], [('short', b33_short), ('short', b33_short2)],
              [('mcq', b33_between), ('mcq', b33_opp), ('mcq', b33_name)], [('mcq', b33_opp), ('mcq', b33_rays), ('mcq', b33_between)],
              [('mcq', b33_rays), ('mcq', b33_noncol), ('mcq', b33_opp)], [('mcq', b33_noncol), ('mcq', b33_rays), ('mcq', b33_opp)]]

# =====================================================================================================
# BÀI 34. ĐOẠN THẲNG. ĐỘ DÀI ĐOẠN THẲNG
# =====================================================================================================
def b34_count(r, lv):
    n = r.randint(3, 8); P = L(r, n); k = PICK(r, ['line', 'free'])
    return Q4('%s points %s %s. How many segments have two of these points as endpoints?' % (n, ', '.join(P), 'lie on a line' if k == 'line' else 'are given, no three collinear'),
              'Cho %d điểm %s %s. Có bao nhiêu đoạn thẳng có hai đầu mút là hai trong các điểm đó?' % (n, ', '.join(P), 'cùng nằm trên một đường thẳng' if k == 'line' else 'trong đó không có ba điểm nào thẳng hàng'),
              str(C2(n)), bad3(C2(n), [n * (n - 1), n - 1, n]), 'Each pair of points gives one segment: \\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)), 'Mỗi cặp điểm cho một đoạn thẳng: \\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)))

def b34_add(r, lv):
    A, M, B = L(r, 3); a, b = Fr(r.randint(5, 60), PICK(r, [1, 1, 10])), Fr(r.randint(5, 60), PICK(r, [1, 1, 10])); k = PICK(r, ['sum', 'part'])
    if k == 'sum':
        return Q4('Point \\(%s\\) lies between \\(%s\\) and \\(%s\\), \\(%s%s=%s\\) cm, \\(%s%s=%s\\) cm. Find \\(%s%s\\).' % (M, A, B, A, M, num(a), M, B, num(b), A, B), 'Điểm \\(%s\\) nằm giữa \\(%s\\) và \\(%s\\), \\(%s%s=%s\\) cm, \\(%s%s=%s\\) cm. Tính \\(%s%s\\).' % (M, A, B, A, M, num(a), M, B, num(b), A, B),
                  '%s\\text{ cm}' % num(a + b), ['%s\\text{ cm}' % num(x) for x in [abs(a - b) if a != b else a * 2, a + b + 1, (a + b) / 2 if (a + b) / 2 != a + b else a + b + 2]],
                  '\\(%s%s+%s%s=%s%s\\).' % (A, M, M, B, A, B), '\\(%s%s+%s%s=%s%s\\).' % (A, M, M, B, A, B))
    T = a + b
    return Q4('Point \\(%s\\) lies between \\(%s\\) and \\(%s\\), \\(%s%s=%s\\) cm, \\(%s%s=%s\\) cm. Find \\(%s%s\\).' % (M, A, B, A, B, num(T), A, M, num(a), M, B), 'Điểm \\(%s\\) nằm giữa \\(%s\\) và \\(%s\\), \\(%s%s=%s\\) cm, \\(%s%s=%s\\) cm. Tính \\(%s%s\\).' % (M, A, B, A, B, num(T), A, M, num(a), M, B),
              '%s\\text{ cm}' % num(b), ['%s\\text{ cm}' % num(x) for x in [T + a, T / 2 if T / 2 != b else T + 1, a if a != b else a + 1]], '\\(%s%s=%s%s-%s%s=%s\\).' % (M, B, A, B, A, M, num(b)), '\\(%s%s=%s%s-%s%s=%s\\).' % (M, B, A, B, A, M, num(b)))

def b34_ruler(r, lv):
    s = Fr(r.randint(5, 60), 10); e = s + Fr(r.randint(15, 80), 10); nm = PICK(r, NAMES)
    return Q4('%s measures segment \\(AB\\) with a broken ruler: \\(A\\) is at the \\(%s\\) cm mark and \\(B\\) at the \\(%s\\) cm mark. How long is \\(AB\\)?' % (nm, num(s), num(e)),
              'Bạn %s đo đoạn thẳng \\(AB\\) bằng một chiếc thước bị gãy: điểm \\(A\\) ở vạch \\(%s\\) cm, điểm \\(B\\) ở vạch \\(%s\\) cm. Độ dài \\(AB\\) là' % (nm, num(s), num(e)),
              '%s\\text{ cm}' % num(e - s), ['%s\\text{ cm}' % num(x) for x in [e, e + s, e - s + 1]], '\\(%s-%s=%s\\) cm.' % (num(e), num(s), num(e - s)), '\\(%s-%s=%s\\) cm.' % (num(e), num(s), num(e - s)))

def b34_steps(r, lv):
    st = Fr(r.randint(5, 8), 10); n = r.randint(12, 30); nm = PICK(r, NAMES)
    return Q4('%s’s step is about \\(%s\\) m long. %s walks the length of the classroom in %d steps. About how long is the classroom?' % (nm, num(st), nm, n), 'Mỗi bước chân của bạn %s dài khoảng \\(%s\\) m. Bạn đi hết chiều dài lớp học trong %d bước. Lớp học dài khoảng bao nhiêu mét?' % (nm, num(st), n),
              '%s\\text{ m}' % num(st * n), ['%s\\text{ m}' % num(x) for x in [st + n, Fr(n) / st if (Fr(n) / st).denominator <= 10 and Fr(n) / st != st * n else st * n + 1, st * n * 10]], '\\(%s\\cdot %d=%s\\) m.' % (num(st), n, num(st * n)), '\\(%s\\cdot %d=%s\\) m.' % (num(st), n, num(st * n)))

def b34_compare(r, lv):
    segs = r.sample(['AB', 'CD', 'EF', 'MN', 'PQ'], 3); ls = r.sample(range(20, 90), 3); k = PICK(r, ['long', 'short'])
    i = ls.index(max(ls) if k == 'long' else min(ls))
    en = ', '.join('\\(%s=%s\\) cm' % (s, num(Fr(l, 10))) for s, l in zip(segs, ls)); vi = '; '.join('\\(%s=%s\\) cm' % (s, num(Fr(l, 10))) for s, l in zip(segs, ls))
    return Q4('Given %s. Which segment is the %s?' % (en, 'longest' if k == 'long' else 'shortest'), 'Cho %s. Đoạn thẳng nào %s?' % (vi, 'dài nhất' if k == 'long' else 'ngắn nhất'),
              tx('\\(%s\\)' % segs[i], '\\(%s\\)' % segs[i]), [tx('\\(%s\\)' % s, '\\(%s\\)' % s) for j, s in enumerate(segs) if j != i] + [tx('they are equal', 'chúng bằng nhau')], 'Compare the lengths.', 'So sánh độ dài các đoạn thẳng.')

TF34 = [('A segment has two endpoints.', 'Đoạn thẳng có hai đầu mút.', True), ('Each segment has a length, which is a positive number.', 'Mỗi đoạn thẳng có một độ dài, độ dài đó là một số dương.', True),
        ('The distance between \\(A\\) and \\(B\\) is the length of segment \\(AB\\).', 'Khoảng cách giữa hai điểm \\(A\\) và \\(B\\) là độ dài đoạn thẳng \\(AB\\).', True), ('If \\(M\\) lies between \\(A\\) and \\(B\\) then \\(AM+MB\\gt AB\\).', 'Nếu \\(M\\) nằm giữa \\(A\\) và \\(B\\) thì \\(AM+MB\\gt AB\\).', False),
        ('Segment \\(AB\\) and segment \\(BA\\) are different segments.', 'Đoạn thẳng \\(AB\\) và đoạn thẳng \\(BA\\) là hai đoạn thẳng khác nhau.', False)]

def b34_tf_calc(r, lv):
    a, b = r.randint(2, 15), r.randint(2, 15); ok = r.random() < .5; c = a + b if ok else abs(a - b) + (0 if a != b else 1)
    return dict(en='\\(M\\) lies between \\(A\\) and \\(B\\), \\(AM=%d\\) cm, \\(MB=%d\\) cm, so \\(AB=%d\\) cm.' % (a, b, c), vi='\\(M\\) nằm giữa \\(A\\) và \\(B\\), \\(AM=%d\\) cm, \\(MB=%d\\) cm nên \\(AB=%d\\) cm.' % (a, b, c), ans=(c == a + b),
                ee='\\(AB=AM+MB=%d\\).' % (a + b), ev='\\(AB=AM+MB=%d\\).' % (a + b))

def b34_short(r, lv):
    q = b34_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])
def b34_short2(r, lv):
    q = b34_add(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (đơn vị cm)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('A decimal point or comma is accepted.', 'Có thể gõ dấu phẩy hoặc dấu chấm.'))

L34_GROUPS = [[('mcq', b34_count), ('mcq', b34_add), ('mcq', b34_compare)], [('tf', TFQ(TF34)), ('tf', b34_tf_calc)], [('short', b34_short), ('short', b34_short2)],
              [('mcq', b34_compare), ('mcq', b34_add), ('mcq', b34_count)], [('mcq', b34_add), ('mcq', b34_ruler), ('mcq', b34_count)],
              [('mcq', b34_ruler), ('mcq', b34_steps), ('mcq', b34_add)], [('mcq', b34_steps), ('mcq', b34_ruler), ('mcq', b34_add)]]

# =====================================================================================================
# BÀI 35. TRUNG ĐIỂM CỦA ĐOẠN THẲNG
# =====================================================================================================
def b35_half(r, lv):
    A, B, M = L(r, 3); a = Fr(r.randint(4, 40), PICK(r, [1, 1, 2, 10])); k = PICK(r, ['half', 'double'])
    if k == 'half':
        return Q4('\\(%s\\) is the midpoint of segment \\(%s%s\\), \\(%s%s=%s\\) cm. Find \\(%s%s\\).' % (M, A, B, A, B, num(2 * a), A, M), '\\(%s\\) là trung điểm của đoạn thẳng \\(%s%s\\), \\(%s%s=%s\\) cm. Tính \\(%s%s\\).' % (M, A, B, A, B, num(2 * a), A, M),
                  '%s\\text{ cm}' % num(a), ['%s\\text{ cm}' % num(x) for x in [2 * a, 4 * a, a + 1]], '\\(%s%s=\\dfrac{%s%s}{2}=%s\\).' % (A, M, A, B, num(a)), '\\(%s%s=\\dfrac{%s%s}{2}=%s\\).' % (A, M, A, B, num(a)))
    return Q4('\\(%s\\) is the midpoint of segment \\(%s%s\\), \\(%s%s=%s\\) cm. Find \\(%s%s\\).' % (M, A, B, M, B, num(a), A, B), '\\(%s\\) là trung điểm của đoạn thẳng \\(%s%s\\), \\(%s%s=%s\\) cm. Tính \\(%s%s\\).' % (M, A, B, M, B, num(a), A, B),
              '%s\\text{ cm}' % num(2 * a), ['%s\\text{ cm}' % num(x) for x in [a, a / 2, 3 * a]], '\\(%s%s=2\\cdot %s%s=%s\\).' % (A, B, M, B, num(2 * a)), '\\(%s%s=2\\cdot %s%s=%s\\).' % (A, B, M, B, num(2 * a)))

def b35_ray(r, lv):
    a, b = sorted(r.sample(range(1, 20), 2)); O, A, B, M = 'O', 'A', 'B', 'M'; m = Fr(a + b, 2)
    return Q4('On ray \\(Ox\\), \\(OA=%d\\) cm and \\(OB=%d\\) cm. \\(M\\) is the midpoint of \\(AB\\). Find \\(OM\\).' % (a, b), 'Trên tia \\(Ox\\) lấy hai điểm \\(A, B\\) sao cho \\(OA=%d\\) cm, \\(OB=%d\\) cm. Gọi \\(M\\) là trung điểm của \\(AB\\). Tính \\(OM\\).' % (a, b),
              '%s\\text{ cm}' % num(m), ['%s\\text{ cm}' % num(x) for x in [Fr(b - a, 2), b - a, a + b] if x != m], '\\(AB=%d\\), \\(AM=%s\\), \\(OM=OA+AM=%s\\).' % (b - a, num(Fr(b - a, 2)), num(m)), '\\(AB=%d\\), \\(AM=%s\\), \\(OM=OA+AM=%s\\).' % (b - a, num(Fr(b - a, 2)), num(m)))

def b35_wheel(r, lv):
    lo = r.randint(2, 8); hi = r.randint(15, 60) * 2 + lo % 2; c = Fr(lo + hi, 2)
    if c.denominator != 1: raise AssertionError
    return Q4('A Ferris wheel has its highest point %d m and its lowest point %d m above the ground. How high above the ground is its center?' % (hi, lo), 'Một vòng quay (đu quay) có điểm cao nhất cách mặt đất %d m và điểm thấp nhất cách mặt đất %d m. Tâm vòng quay cách mặt đất bao nhiêu mét?' % (hi, lo),
              '%s\\text{ m}' % num(c), ['%s\\text{ m}' % num(x) for x in [Fr(hi - lo, 2), hi - lo, Fr(hi, 2)] if x != c], 'The center is the midpoint: \\(\\dfrac{%d+%d}{2}=%s\\).' % (hi, lo, num(c)), 'Tâm là trung điểm: \\(\\dfrac{%d+%d}{2}=%s\\).' % (hi, lo, num(c)))

def b35_check(r, lv):
    A, B, M = L(r, 3); a, b = r.randint(2, 12), r.randint(2, 12); k = PICK(r, ['yes', 'noeq', 'nobet'])
    if k == 'yes': s = ('\\(%s\\) lies between \\(%s\\) and \\(%s\\), \\(%s%s=%s%s=%d\\) cm' % (M, A, B, A, M, M, B, a), '\\(%s\\) nằm giữa \\(%s\\) và \\(%s\\), \\(%s%s=%s%s=%d\\) cm' % (M, A, B, A, M, M, B, a)); ans = True
    elif k == 'noeq':
        if a == b: raise AssertionError
        s = ('\\(%s\\) lies between \\(%s\\) and \\(%s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm' % (M, A, B, A, M, a, M, B, b), '\\(%s\\) nằm giữa \\(%s\\) và \\(%s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm' % (M, A, B, A, M, a, M, B, b)); ans = False
    else: s = ('\\(%s%s=%s%s=%d\\) cm but \\(%s, %s, %s\\) are not collinear' % (M, A, M, B, a, A, M, B), '\\(%s%s=%s%s=%d\\) cm nhưng ba điểm \\(%s, %s, %s\\) không thẳng hàng' % (M, A, M, B, a, A, M, B)); ans = False
    return Q4('Is \\(%s\\) the midpoint of \\(%s%s\\) if %s?' % (M, A, B, s[0]), '\\(%s\\) có phải là trung điểm của \\(%s%s\\) không, nếu %s?' % (M, A, B, s[1]),
              tx('Yes', 'Có') if ans else tx('No', 'Không'), [tx('No', 'Không') if ans else tx('Yes', 'Có'), tx('Only if \\(%s%s=%d\\) cm' % (A, B, 3 * a), 'Chỉ khi \\(%s%s=%d\\) cm' % (A, B, 3 * a)), tx('It cannot be decided', 'Không xác định được')],
              'The midpoint lies between the endpoints and is equally distant from them.', 'Trung điểm phải nằm giữa hai đầu mút và cách đều hai đầu mút.')

def b35_quarter(r, lv):
    a = 4 * r.randint(2, 15)
    return Q4('Segment \\(PQ\\) is %d units long. \\(E\\) is the midpoint of \\(PQ\\) and \\(F\\) is the midpoint of \\(PE\\). Find \\(FQ\\).' % a, 'Đoạn thẳng \\(PQ\\) dài %d đơn vị. \\(E\\) là trung điểm của \\(PQ\\), \\(F\\) là trung điểm của \\(PE\\). Tính \\(FQ\\).' % a,
              str(3 * a // 4), [str(x) for x in [a // 4, a // 2, a]], '\\(PE=%d\\), \\(FE=%d\\), \\(FQ=FE+EQ=%d+%d=%d\\).' % (a // 2, a // 4, a // 4, a // 2, 3 * a // 4), '\\(PE=%d\\), \\(FE=%d\\), \\(FQ=FE+EQ=%d+%d=%d\\).' % (a // 2, a // 4, a // 4, a // 2, 3 * a // 4))

TF35 = [('The midpoint of a segment divides it into two equal parts.', 'Trung điểm của đoạn thẳng chia đoạn thẳng thành hai phần bằng nhau.', True), ('If \\(MA=MB\\) then \\(M\\) is always the midpoint of \\(AB\\).', 'Nếu \\(MA=MB\\) thì \\(M\\) luôn là trung điểm của \\(AB\\).', False),
        ('Each segment has exactly one midpoint.', 'Mỗi đoạn thẳng có đúng một trung điểm.', True), ('If \\(M\\) is the midpoint of \\(AB\\) then \\(AB=2AM\\).', 'Nếu \\(M\\) là trung điểm của \\(AB\\) thì \\(AB=2AM\\).', True),
        ('The midpoint of \\(AB\\) can lie outside segment \\(AB\\).', 'Trung điểm của \\(AB\\) có thể nằm ngoài đoạn thẳng \\(AB\\).', False)]

def b35_tf_calc(r, lv):
    a = r.randint(3, 20); ok = r.random() < .5; c = Fr(a, 2) if ok else 2 * a
    return dict(en='\\(M\\) is the midpoint of \\(AB\\), \\(AB=%d\\) cm, so \\(AM=%s\\) cm.' % (a, num(c)), vi='\\(M\\) là trung điểm của \\(AB\\), \\(AB=%d\\) cm nên \\(AM=%s\\) cm.' % (a, num(c)), ans=ok,
                ee='\\(AM=\\dfrac{AB}{2}=%s\\).' % num(Fr(a, 2)), ev='\\(AM=\\dfrac{AB}{2}=%s\\).' % num(Fr(a, 2)))

def b35_short(r, lv):
    q = b35_half(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (đơn vị cm)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('A decimal point or comma is accepted.', 'Có thể gõ dấu phẩy hoặc dấu chấm.'))
def b35_short2(r, lv):
    q = b35_quarter(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L35_GROUPS = [[('mcq', b35_half), ('mcq', b35_check), ('mcq', b35_half)], [('tf', TFQ(TF35)), ('tf', b35_tf_calc)], [('short', b35_short), ('short', b35_short2)],
              [('mcq', b35_half), ('mcq', b35_check), ('mcq', b35_half)], [('mcq', b35_check), ('mcq', b35_ray), ('mcq', b35_half)],
              [('mcq', b35_ray), ('mcq', b35_wheel), ('mcq', b35_quarter)], [('mcq', b35_wheel), ('mcq', b35_quarter), ('mcq', b35_ray)]]

# =====================================================================================================
# BÀI 36. GÓC
# =====================================================================================================
def b36_parts(r, lv):
    O = PICK(r, 'OAM'); x, y = r.sample(['x', 'y', 'z', 't', 'm', 'n'], 2); k = PICK(r, ['vertex', 'sides', 'name'])
    if k == 'vertex': return Q4('What is the vertex of \\(\\widehat{%s%s%s}\\)?' % (x, O, y), 'Đỉnh của góc \\(\\widehat{%s%s%s}\\) là' % (x, O, y), tx('point \\(%s\\)' % O, 'điểm \\(%s\\)' % O), [tx('\\(%s\\)' % x, '\\(%s\\)' % x), tx('\\(%s\\)' % y, '\\(%s\\)' % y), tx('it has no vertex', 'không có đỉnh')], 'The middle letter is the vertex.', 'Chữ cái ở giữa là đỉnh.')
    if k == 'sides': return Q4('What are the sides of \\(\\widehat{%s%s%s}\\)?' % (x, O, y), 'Các cạnh của góc \\(\\widehat{%s%s%s}\\) là' % (x, O, y), tx('rays \\(%s%s\\) and \\(%s%s\\)' % (O, x, O, y), 'tia \\(%s%s\\) và tia \\(%s%s\\)' % (O, x, O, y)),
                               [tx('segments \\(%s%s\\) and \\(%s%s\\)' % (O, x, O, y), 'đoạn thẳng \\(%s%s\\) và \\(%s%s\\)' % (O, x, O, y)), tx('rays \\(%s%s\\) and \\(%s%s\\)' % (x, O, y, O), 'tia \\(%s%s\\) và tia \\(%s%s\\)' % (x, O, y, O)), tx('point \\(%s\\)' % O, 'điểm \\(%s\\)' % O)], 'The sides are the two rays from the vertex.', 'Hai cạnh là hai tia chung gốc tại đỉnh.')
    A, B = L(r, 2, O)
    return Q4('Rays \\(%s%s\\) and \\(%s%s\\) form an angle. Which name is correct?' % (O, A, O, B), 'Hai tia \\(%s%s\\) và \\(%s%s\\) tạo thành một góc. Cách gọi tên nào đúng?' % (O, A, O, B), '\\widehat{%s%s%s}' % (A, O, B), ['\\widehat{%s%s%s}' % (O, A, B), '\\widehat{%s%s%s}' % (A, B, O), '\\widehat{%s%s%s}' % (O, B, A)],
              'The vertex is written in the middle.', 'Đỉnh viết ở giữa.')

def b36_count(r, lv):
    n = r.randint(3, 8); O = PICK(r, 'OAIM'); rays = [O + c for c in sorted(r.sample(['x', 'y', 'z', 't', 'm', 'n', 'u', 'v'], n), key='xyztmnuv'.index)]
    return Q4('%d distinct rays %s have the same endpoint \\(%s\\) (no two of them form a line). How many angles do they form?' % (n, ', '.join('\\(%s\\)' % s for s in rays), O), 'Cho %d tia phân biệt %s chung gốc \\(%s\\) (không có hai tia nào đối nhau). Có bao nhiêu góc được tạo thành?' % (n, ', '.join('\\(%s\\)' % s for s in rays), O),
              str(C2(n)), bad3(C2(n), [n, n * (n - 1), C2(n) + 1]), 'Each pair of rays forms one angle: \\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)), 'Mỗi cặp tia tạo thành một góc: \\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)))

def b36_straight(r, lv):
    O = PICK(r, 'OIK'); A, B = L(r, 2, O)
    return Q4('\\(%s\\) lies between \\(%s\\) and \\(%s\\) on a line. What kind of angle is \\(\\widehat{%s%s%s}\\)?' % (O, A, B, A, O, B), 'Điểm \\(%s\\) nằm giữa hai điểm \\(%s\\) và \\(%s\\) trên một đường thẳng. Góc \\(\\widehat{%s%s%s}\\) là góc gì?' % (O, A, B, A, O, B),
              tx('a straight angle', 'góc bẹt'), [tx('a right angle', 'góc vuông'), tx('an acute angle', 'góc nhọn'), tx('it is not an angle', 'không phải là góc')], 'Its sides are opposite rays.', 'Hai cạnh của góc là hai tia đối nhau.')

def b36_clock(r, lv):
    h = r.randint(1, 11); a, b = 12, h
    inside = [x for x in range(1, 12) if 0 < x < h] if h <= 6 else [x for x in range(h + 1, 12)]
    if not inside or h == 6: raise AssertionError
    g = PICK(r, inside); outside = [x for x in range(1, 13) if x not in inside and x not in (12, h)]
    return Q4('At %d o’clock, the hands of a clock form an angle (the smaller one). Which number on the clock face lies inside this angle?' % h, 'Lúc %d giờ, hai kim đồng hồ tạo thành một góc (góc nhỏ hơn). Số nào trên mặt đồng hồ nằm trong góc đó?' % h,
              str(g), [str(x) for x in r.sample(outside, 3)], 'The angle goes from 12 to %d the short way round: numbers %s.' % (h, ', '.join(map(str, inside))), 'Góc đi từ số 12 đến số %d theo đường ngắn hơn: các số %s.' % (h, '; '.join(map(str, inside))))

def b36_inside(r, lv):
    k = PICK(r, [('the midpoint of a segment joining a point on \\(Ox\\) and a point on \\(Oy\\) (other than \\(O\\))', 'trung điểm của đoạn thẳng nối một điểm trên tia \\(Ox\\) và một điểm trên tia \\(Oy\\) (khác \\(O\\))', True),
                 ('point \\(O\\) itself', 'chính điểm \\(O\\)', False), ('a point on ray \\(Ox\\)', 'một điểm trên tia \\(Ox\\)', False)])
    return Q4('Which point lies inside \\(\\widehat{xOy}\\) (not a straight angle)?', 'Điểm nào nằm trong góc \\(\\widehat{xOy}\\) (không phải góc bẹt)?', tx(k[0], k[1]) if k[2] else tx('the midpoint of a segment joining a point on \\(Ox\\) and a point on \\(Oy\\) (other than \\(O\\))', 'trung điểm của đoạn thẳng nối một điểm trên tia \\(Ox\\) và một điểm trên tia \\(Oy\\) (khác \\(O\\))'),
              [tx('point \\(O\\) itself', 'chính điểm \\(O\\)'), tx('a point on ray \\(Ox\\)', 'một điểm trên tia \\(Ox\\)'), tx('a point on the ray opposite to \\(Ox\\)', 'một điểm trên tia đối của tia \\(Ox\\)')],
              'Points on the sides are not inside the angle.', 'Các điểm nằm trên cạnh của góc không nằm trong góc.')

TF36 = [('An angle is formed by two rays with a common endpoint.', 'Góc là hình gồm hai tia chung gốc.', True), ('In \\(\\widehat{xOy}\\), the vertex is \\(x\\).', 'Trong góc \\(\\widehat{xOy}\\), đỉnh là \\(x\\).', False),
        ('A straight angle is formed by two opposite rays.', 'Góc bẹt là góc có hai cạnh là hai tia đối nhau.', True), ('\\(\\widehat{xOy}\\) and \\(\\widehat{yOx}\\) are the same angle.', 'Góc \\(\\widehat{xOy}\\) và góc \\(\\widehat{yOx}\\) là một góc.', True),
        ('A point on a side of an angle lies inside the angle.', 'Điểm nằm trên cạnh của góc là điểm nằm trong góc.', False)]

def b36_tf_calc(r, lv):
    n = r.randint(4, 7); ok = r.random() < .5; c = C2(n) if ok else n
    if c == C2(n) and not ok: raise AssertionError
    return dict(en='%d rays with a common endpoint (no two opposite) form %d angles.' % (n, c), vi='%d tia chung gốc (không có hai tia đối nhau) tạo thành %d góc.' % (n, c), ans=(c == C2(n)), ee='\\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)), ev='\\(\\dfrac{%d\\cdot %d}{2}=%d\\).' % (n, n - 1, C2(n)))

def b36_short(r, lv):
    q = b36_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])
def b36_short2(r, lv):
    h = PICK(r, [2, 3, 4, 5, 7, 8, 9, 10]); k = h - 1 if h < 6 else 11 - h
    return dict(en='At %d o’clock, how many numbers of the clock face lie strictly inside the smaller angle formed by the hands?' % h, vi='Lúc %d giờ, có bao nhiêu số trên mặt đồng hồ nằm trong góc nhỏ hơn tạo bởi hai kim?' % h, key=str(k),
                ee='%d numbers lie strictly between 12 and %d.' % (k, h), ev='Có %d số nằm giữa số 12 và số %d.' % (k, h))

L36_GROUPS = [[('mcq', b36_parts), ('mcq', b36_straight), ('mcq', b36_parts)], [('tf', TFQ(TF36)), ('tf', b36_tf_calc)], [('short', b36_short), ('short', b36_short2)],
              [('mcq', b36_parts), ('mcq', b36_count), ('mcq', b36_straight)], [('mcq', b36_count), ('mcq', b36_inside), ('mcq', b36_parts)],
              [('mcq', b36_clock), ('mcq', b36_count), ('mcq', b36_inside)], [('mcq', b36_clock), ('mcq', b36_count), ('mcq', b36_clock)]]

# =====================================================================================================
# BÀI 37. SỐ ĐO GÓC
# =====================================================================================================
KIND = [('acute', 'góc nhọn'), ('right', 'góc vuông'), ('obtuse', 'góc tù'), ('straight', 'góc bẹt')]
def kind(d): return 0 if d < 90 else (1 if d == 90 else (2 if d < 180 else 3))
def b37_classify(r, lv):
    d = PICK(r, [r.randint(1, 89), 90, r.randint(91, 179), 180, r.randint(1, 89), r.randint(91, 179)]); k = kind(d)
    return Q4('An angle measures \\(%d^{\\circ}\\). What kind of angle is it?' % d, 'Một góc có số đo \\(%d^{\\circ}\\). Đó là góc gì?' % d, tx('an %s angle' % KIND[k][0] if KIND[k][0][0] in 'ao' else 'a %s angle' % KIND[k][0], KIND[k][1]),
              [tx('an %s angle' % e if e[0] in 'ao' else 'a %s angle' % e, v) for j, (e, v) in enumerate(KIND) if j != k], 'Acute \\(\\lt 90^{\\circ}\\); right \\(=90^{\\circ}\\); obtuse between \\(90^{\\circ}\\) and \\(180^{\\circ}\\); straight \\(=180^{\\circ}\\).',
              'Góc nhọn \\(\\lt 90^{\\circ}\\); góc vuông \\(=90^{\\circ}\\); góc tù lớn hơn \\(90^{\\circ}\\) và nhỏ hơn \\(180^{\\circ}\\); góc bẹt \\(=180^{\\circ}\\).')

def clock(h): a = 30 * (h % 12); return min(a, 360 - a)
def b37_clock(r, lv):
    h = r.randint(1, 11); a = clock(h)
    return Q4('What is the measure of the (smaller) angle between the hands of a clock at %d o’clock?' % h, 'Lúc %d giờ, góc (nhỏ hơn) tạo bởi hai kim đồng hồ có số đo bao nhiêu?' % h, '%d^{\\circ}' % a,
              ['%d^{\\circ}' % x for x in [360 - a if 360 - a != a else 90, 30 * h + 30 if 30 * h + 30 <= 180 and 30 * h + 30 != a else (a - 30 if a > 30 else 60), h * 10 if h * 10 != a else 15]],
              'Between two consecutive numbers: \\(360^{\\circ}\\div 12=30^{\\circ}\\); \\(%d\\cdot 30^{\\circ}=%d^{\\circ}\\).' % (min(h, 12 - h), a), 'Giữa hai số liên tiếp: \\(360^{\\circ}:12=30^{\\circ}\\); \\(%d\\cdot 30^{\\circ}=%d^{\\circ}\\).' % (min(h, 12 - h), a))

def b37_clockkind(r, lv):
    k = PICK(r, ['acute', 'right', 'obtuse', 'straight'])
    hs = {'acute': [1, 2, 10, 11], 'right': [3, 9], 'obtuse': [4, 5, 7, 8], 'straight': [6]}[k]
    g = PICK(r, hs); bads = [h for h in range(1, 12) if kind(clock(h)) != ['acute', 'right', 'obtuse', 'straight'].index(k)]
    kv = dict(KIND)[k]
    return Q4('At which whole-hour time do the clock hands form %s?' % ('an %s angle' % k if k[0] in 'ao' else 'a %s angle' % k), 'Vào lúc mấy giờ đúng thì hai kim đồng hồ tạo thành %s?' % kv,
              tx('%d o’clock' % g, '%d giờ' % g), [tx('%d o’clock' % h, '%d giờ' % h) for h in r.sample(bads, 3)], 'At %d o’clock the angle is \\(%d^{\\circ}\\).' % (g, clock(g)), 'Lúc %d giờ góc bằng \\(%d^{\\circ}\\).' % (g, clock(g)))

def b37_compare(r, lv):
    ns = r.sample(['xOy', 'mAn', 'uBv', 'pCq'], 3); ds = r.sample(range(15, 175), 3); k = PICK(r, ['big', 'small'])
    i = ds.index(max(ds) if k == 'big' else min(ds))
    en = ', '.join('\\(\\widehat{%s}=%d^{\\circ}\\)' % (n, d) for n, d in zip(ns, ds)); vi = '; '.join('\\(\\widehat{%s}=%d^{\\circ}\\)' % (n, d) for n, d in zip(ns, ds))
    return Q4('Given %s. Which angle is the %s?' % (en, 'greatest' if k == 'big' else 'smallest'), 'Cho %s. Góc nào %s?' % (vi, 'lớn nhất' if k == 'big' else 'nhỏ nhất'),
              '\\widehat{%s}' % ns[i], ['\\widehat{%s}' % n for j, n in enumerate(ns) if j != i] + ['\\widehat{%s}=\\widehat{%s}' % (ns[0], ns[1])], 'Compare the measures.', 'So sánh số đo các góc.')

def b37_protractor(r, lv):
    d = r.randint(10, 170); out = 180 - d; nm = PICK(r, NAMES)
    return Q4('%s places a protractor on \\(\\widehat{xOy}\\) with the center on \\(O\\) and \\(Ox\\) through the 0 mark of the inner scale. \\(Oy\\) passes through the mark \\(%d\\) of the inner scale and \\(%d\\) of the outer scale. What is \\(\\widehat{xOy}\\)?' % (nm, d, out),
              'Bạn %s đặt thước đo góc sao cho tâm thước trùng đỉnh \\(O\\), tia \\(Ox\\) đi qua vạch 0 của thang đo phía trong. Tia \\(Oy\\) đi qua vạch \\(%d\\) của thang đo phía trong và vạch \\(%d\\) của thang đo phía ngoài. Số đo \\(\\widehat{xOy}\\) là' % (nm, d, out),
              '%d^{\\circ}' % d, ['%d^{\\circ}' % x for x in [out, 180, d + 10 if d + 10 != out else d + 20]], 'Read the scale that starts from 0 on \\(Ox\\): the inner scale.', 'Đọc trên thang đo có vạch 0 nằm trên tia \\(Ox\\): thang đo phía trong.')

TF37 = [('A right angle measures \\(90^{\\circ}\\).', 'Góc vuông có số đo \\(90^{\\circ}\\).', True), ('An obtuse angle measures less than \\(90^{\\circ}\\).', 'Góc tù có số đo nhỏ hơn \\(90^{\\circ}\\).', False),
        ('A straight angle measures \\(180^{\\circ}\\).', 'Góc bẹt có số đo \\(180^{\\circ}\\).', True), ('An angle of \\(1^{\\circ}\\) is an acute angle.', 'Góc có số đo \\(1^{\\circ}\\) là góc nhọn.', True),
        ('At 3 o’clock the clock hands form an obtuse angle.', 'Lúc 3 giờ hai kim đồng hồ tạo thành góc tù.', False), ('Each angle has a measure; a straight angle measures \\(180^{\\circ}\\) and other angles measure less than \\(180^{\\circ}\\).', 'Mỗi góc có một số đo; góc bẹt có số đo \\(180^{\\circ}\\), các góc khác có số đo nhỏ hơn \\(180^{\\circ}\\).', True)]

def b37_tf_calc(r, lv):
    d = r.randint(1, 179); k = kind(d); ok = r.random() < .5; c = k if ok else (k + 1) % 3
    if (c == k) != ok: raise AssertionError
    return dict(en='An angle of \\(%d^{\\circ}\\) is %s.' % (d, ('an %s angle' if KIND[c][0][0] in 'ao' else 'a %s angle') % KIND[c][0]), vi='Góc có số đo \\(%d^{\\circ}\\) là %s.' % (d, KIND[c][1]), ans=ok,
                ee='It is %s.' % (('an %s angle' if KIND[k][0][0] in 'ao' else 'a %s angle') % KIND[k][0]), ev='Đó là %s.' % KIND[k][1])

def b37_short(r, lv):
    h = r.randint(1, 11); a = clock(h)
    return dict(en='At %d o’clock, how many degrees is the smaller angle between the hands?' % h, vi='Lúc %d giờ, góc nhỏ hơn tạo bởi hai kim đồng hồ bằng bao nhiêu độ?' % h, key=str(a), ee='\\(%d^{\\circ}\\).' % a, ev='\\(%d^{\\circ}\\).' % a)
def b37_short2(r, lv):
    ds = r.sample(range(5, 179), 6) + [90, 180]; r.shuffle(ds); ds = ds[:6]; n = sum(1 for d in ds if 90 < d < 180)
    return dict(en='How many of these angles are obtuse: %s?' % ', '.join('\\(%d^{\\circ}\\)' % d for d in ds), vi='Trong các góc có số đo %s, có bao nhiêu góc tù?' % '; '.join('\\(%d^{\\circ}\\)' % d for d in ds), key=str(n),
                ee='Obtuse: %s.' % (', '.join('\\(%d^{\\circ}\\)' % d for d in ds if 90 < d < 180) or 'none'), ev='Góc tù: %s.' % ('; '.join('\\(%d^{\\circ}\\)' % d for d in ds if 90 < d < 180) or 'không có'))

L37_GROUPS = [[('mcq', b37_classify), ('mcq', b37_compare), ('mcq', b37_classify)], [('tf', TFQ(TF37)), ('tf', b37_tf_calc)], [('short', b37_short), ('short', b37_short2)],
              [('mcq', b37_classify), ('mcq', b37_compare), ('mcq', b37_clock)], [('mcq', b37_clock), ('mcq', b37_protractor), ('mcq', b37_classify)],
              [('mcq', b37_protractor), ('mcq', b37_clockkind), ('mcq', b37_clock)], [('mcq', b37_clockkind), ('mcq', b37_protractor), ('mcq', b37_clock)]]

_FEW = ('b32_symbol', 'b32_relation', 'b32_real', 'b33_between', 'b33_name', 'b33_opp', 'b36_parts', 'b36_straight', 'b36_inside', 'b37_clockkind', 'b37_clock', 'b36_clock', 'b35_check', 'b35_wheel', 'b37_classify', 'b36_count', 'b33_rays', 'b33_noncol', 'b32_lines', 'b32_collinear', 'b34_count')
def _ctx(f):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); c = '6' + PICK(r, 'ABCDEGH'); n = r.randint(1, 12)
        q['en'] = 'Card %d, %s (class %s): ' % (n, nm, c) + q['en']; q['vi'] = 'Thẻ số %d, bạn %s (lớp %s): ' % (n, nm, c) + q['vi']; return q
    g.__name__ = f.__name__; return g
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g):
            if _b.__name__ in _FEW + ('b36_short', 'b36_short2', 'b37_short', 'b33_short', 'b33_short2', 'b32_short2'): _g[_i] = (_k, _ctx(_b))
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
