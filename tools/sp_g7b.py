# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương III. Góc và đường thẳng song song (Bài 8–11), Chương IV. Tam giác bằng nhau (Bài 12–16).
Q3, Q4: Mức 1 dùng c.c.c, c.g.c, g.c.g và dấu “=”; Mức 2–3 dùng SSS, SAS, ASA và dấu ≅ (đặt trong chuỗi en/vi riêng)."""
from fractions import Fraction as F
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g8c import E, V
from sp_g8e import Q
from sp_g7 import Q4, NAMES, _en_dot

def D(a): return '%s^\\circ' % (vn(a) if not isinstance(a, int) else a)
def TXT(en, vi): return tx(en, vi)
def TT(lst): return [tx(*x) for x in lst]
ANG = '\\widehat{%s}'
def L3(r): return r.sample('abcdemnpqtxyz', 3)
PTS = ['O', 'I', 'M', 'K', 'H']

def lines4(r):
    """Tên bốn tia: hai đường thẳng xx', yy' cắt nhau tại O."""
    o = PICK(r, PTS); a, b = PICK(r, [('x', 'y'), ('m', 'n'), ('a', 'b'), ('t', 'z')])
    return o, a, b

def TFQ(lst):
    def f(r, lv):
        e, v, a = PICK(r, lst)[:3]
        return dict(en=e, vi=v, ans=a, ee='Recall the definitions and theorems of the lesson.', ev='Nhớ lại các định nghĩa, định lí của bài.')
    return f

# =====================================================================================================
# BÀI 8. GÓC Ở VỊ TRÍ ĐẶC BIỆT. TIA PHÂN GIÁC CỦA MỘT GÓC
# =====================================================================================================
def b8_kind(r, lv):
    o, a, b = lines4(r); k = PICK(r, ['lin', 'vert'])
    if k == 'lin':
        s_en = '\\(\\widehat{%s%s%s}\\) and \\(\\widehat{%s%s%s^{\\prime}}\\), where \\(%s%s\\) and \\(%s%s^{\\prime}\\) are opposite rays,' % (a, o, b, b, o, a, o, a, o, a)
        s_vi = '\\(\\widehat{%s%s%s}\\) và \\(\\widehat{%s%s%s^{\\prime}}\\), trong đó \\(%s%s\\) và \\(%s%s^{\\prime}\\) là hai tia đối nhau,' % (a, o, b, b, o, a, o, a, o, a)
        good = ('a linear pair (adjacent supplementary angles)', 'hai góc kề bù')
    else:
        s_en = '\\(\\widehat{%s%s%s}\\) and \\(\\widehat{%s^{\\prime}%s%s^{\\prime}}\\), where \\(%s%s, %s%s^{\\prime}\\) and \\(%s%s, %s%s^{\\prime}\\) are pairs of opposite rays,' % (a, o, b, a, o, b, o, a, o, a, o, b, o, b)
        s_vi = '\\(\\widehat{%s%s%s}\\) và \\(\\widehat{%s^{\\prime}%s%s^{\\prime}}\\), trong đó \\(%s%s, %s%s^{\\prime}\\) và \\(%s%s, %s%s^{\\prime}\\) là các cặp tia đối nhau,' % (a, o, b, a, o, b, o, a, o, a, o, b, o, b)
        good = ('vertical angles', 'hai góc đối đỉnh')
    pool = [('a linear pair (adjacent supplementary angles)', 'hai góc kề bù'), ('vertical angles', 'hai góc đối đỉnh'), ('complementary angles', 'hai góc phụ nhau'), ('two right angles', 'hai góc vuông'), ('two equal acute angles', 'hai góc nhọn bằng nhau')]
    return Q('The angles %s are' % s_en, 'Hai góc %s là' % s_vi, tx(*good), TT([p for p in pool if p != good][:3]),
             'Linear pair: a common side, the other two sides are opposite rays. Vertical angles: each side of one is the opposite ray of a side of the other.',
             'Hai góc kề bù: có chung một cạnh, hai cạnh còn lại là hai tia đối nhau. Hai góc đối đỉnh: mỗi cạnh góc này là tia đối của một cạnh góc kia.')

def b8_sup(r, lv):
    a = PICK(r, [x for x in range(25, 160, 5) if x != 90]); o, x, y = lines4(r)
    return Q4('\\(\\widehat{%s%s%s}\\) and \\(\\widehat{%s%s%s^{\\prime}}\\) form a linear pair and \\(\\widehat{%s%s%s}=%s\\). Find \\(\\widehat{%s%s%s^{\\prime}}\\).' % (x, o, y, y, o, x, x, o, y, D(a), y, o, x),
              'Hai góc \\(\\widehat{%s%s%s}\\) và \\(\\widehat{%s%s%s^{\\prime}}\\) kề bù, \\(\\widehat{%s%s%s}=%s\\). Tính \\(\\widehat{%s%s%s^{\\prime}}\\).' % (x, o, y, y, o, x, x, o, y, D(a), y, o, x),
              D(180 - a), [D(a), D(abs(90 - a)) if a != 90 else D(45), D(360 - a), D(180 - a + 10)],
              'A linear pair adds up to \\(180^\\circ\\): \\(180^\\circ-%s=%s\\).' % (D(a), D(180 - a)), 'Hai góc kề bù có tổng \\(180^\\circ\\): \\(180^\\circ-%s=%s\\).' % (D(a), D(180 - a)))

def b8_vert(r, lv):
    a = PICK(r, [x for x in range(20, 165, 5) if x != 90]); o, x, y = lines4(r); tgt = PICK(r, ['vert', 'adj'])
    if tgt == 'vert': nm = "%s^{\\prime}%s%s^{\\prime}" % (x, o, y); res = a
    else: nm = "%s^{\\prime}%s%s" % (x, o, y); res = 180 - a
    return Q4('Lines \\(%s%s^{\\prime}\\) and \\(%s%s^{\\prime}\\) intersect at \\(%s\\) and \\(\\widehat{%s%s%s}=%s\\). Find \\(\\widehat{%s}\\).' % (x, x, y, y, o, x, o, y, D(a), nm),
              'Hai đường thẳng \\(%s%s^{\\prime}\\) và \\(%s%s^{\\prime}\\) cắt nhau tại \\(%s\\), \\(\\widehat{%s%s%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (x, x, y, y, o, x, o, y, D(a), nm),
              D(res), [D(180 - res), D(90), D(360 - 2 * a) if 360 - 2 * a not in (res, 180 - res, 90) else D(res + 20), D(res + 10)],
              ('Vertical angles are equal: \\(%s\\).' % D(res)) if tgt == 'vert' else 'Linear pair: \\(180^\\circ-%s=%s\\).' % (D(a), D(res)),
              ('Hai góc đối đỉnh bằng nhau: \\(%s\\).' % D(res)) if tgt == 'vert' else 'Hai góc kề bù: \\(180^\\circ-%s=%s\\).' % (D(a), D(res)))

def b8_bis(r, lv):
    o = PICK(r, PTS); a = PICK(r, list(range(30, 171, 4))); k = PICK(r, ['half', 'whole'])
    if k == 'half':
        return Q4('\\(%st\\) is the bisector of \\(\\widehat{x%sy}=%s\\). Find \\(\\widehat{x%st}\\).' % (o, o, D(a), o), '\\(%st\\) là tia phân giác của \\(\\widehat{x%sy}=%s\\). Tính \\(\\widehat{x%st}\\).' % (o, o, D(a), o),
                  D(a // 2), [D(a), D(2 * a) if 2 * a < 360 else D(a + 10), D(180 - a // 2), D(90 - a // 2) if a < 180 else D(a // 2 + 10)],
                  'A bisector divides the angle into two equal parts: \\(%s:2=%s\\).' % (D(a), D(a // 2)), 'Tia phân giác chia góc thành hai góc bằng nhau: \\(%s:2=%s\\).' % (D(a), D(a // 2)))
    b = a // 2
    return Q4('\\(%st\\) is the bisector of \\(\\widehat{x%sy}\\) and \\(\\widehat{x%st}=%s\\). Find \\(\\widehat{x%sy}\\).' % (o, o, o, D(b), o), '\\(%st\\) là tia phân giác của \\(\\widehat{x%sy}\\), \\(\\widehat{x%st}=%s\\). Tính \\(\\widehat{x%sy}\\).' % (o, o, o, D(b), o),
              D(2 * b), [D(b), D(180 - b), D(b // 2) if b % 2 == 0 else D(b + 5), D(180 - 2 * b) if 180 - 2 * b > 0 else D(2 * b + 10)],
              '\\(\\widehat{x%sy}=2\\cdot %s=%s\\).' % (o, D(b), D(2 * b)), '\\(\\widehat{x%sy}=2\\cdot %s=%s\\).' % (o, D(b), D(2 * b)))

def b8_bis_lin(r, lv):
    o = PICK(r, PTS); a = PICK(r, list(range(40, 161, 4)))
    res = 180 - a + a // 2
    return Q4('\\(\\widehat{x%sy}=%s\\) and \\(\\widehat{y%sz}\\) form a linear pair. \\(%sm\\) is the bisector of \\(\\widehat{x%sy}\\). Find \\(\\widehat{m%sz}\\).' % (o, D(a), o, o, o, o),
              '\\(\\widehat{x%sy}=%s\\) và \\(\\widehat{y%sz}\\) là hai góc kề bù. \\(%sm\\) là tia phân giác của \\(\\widehat{x%sy}\\). Tính \\(\\widehat{m%sz}\\).' % (o, D(a), o, o, o, o),
              D(res), [D(180 - a), D(a // 2), D(180 - a // 2 - (180 - a)) if res != a // 2 + 180 - a else D(res + 10), D(res + 10)],
              '\\(\\widehat{y%sz}=180^\\circ-%s=%s\\), \\(\\widehat{m%sy}=%s\\), so \\(\\widehat{m%sz}=%s+%s=%s\\).' % (o, D(a), D(180 - a), o, D(a // 2), o, D(a // 2), D(180 - a), D(res)),
              '\\(\\widehat{y%sz}=180^\\circ-%s=%s\\), \\(\\widehat{m%sy}=%s\\) nên \\(\\widehat{m%sz}=%s+%s=%s\\).' % (o, D(a), D(180 - a), o, D(a // 2), o, D(a // 2), D(180 - a), D(res)))

def b8_ratio(r, lv):
    k = PICK(r, [2, 3, 4, 5, 8, F(3, 2), F(4, 5), F(2, 3)]); x = F(180) / (1 + k)
    if x.denominator != 1: raise AssertionError
    x = int(x); y = int(180 - x); o, a, b = lines4(r)
    ks_en = {2: 'twice', 3: 'three times', 4: 'four times', 5: 'five times', 8: 'eight times'}.get(k, '\\(%s\\) times' % ('\\dfrac{%d}{%d}' % (k.numerator, k.denominator) if isinstance(k, F) else k))
    ks_vi = {2: 'gấp đôi', 3: 'gấp 3 lần', 4: 'gấp 4 lần', 5: 'gấp 5 lần', 8: 'gấp 8 lần'}.get(k, 'bằng \\(%s\\)' % ('\\dfrac{%d}{%d}' % (k.numerator, k.denominator) if isinstance(k, F) else k))
    return Q4('Two angles form a linear pair; one angle is %s the other. The smaller angle measures' % ks_en if k > 1 else 'Two angles form a linear pair; one angle is %s the other. The larger angle measures' % ks_en,
              'Hai góc kề bù, góc này %s góc kia. Góc nhỏ hơn có số đo là' % ks_vi if k > 1 else 'Hai góc kề bù, góc này %s góc kia. Góc lớn hơn có số đo là' % ks_vi,
              D(min(x, y) if k > 1 else max(x, y)), [D(max(x, y) if k > 1 else min(x, y)), D(int(90 / k) if (90 / F(k)).denominator == 1 else 45), D(60), D(36)],
              'Let the angles be \\(x\\) and \\(%s\\cdot x\\): sum \\(180^\\circ\\), so the angles are \\(%s\\) and \\(%s\\).' % (num(k) if not isinstance(k, F) or k.denominator == 1 else '\\dfrac{%d}{%d}' % (k.numerator, k.denominator), D(x), D(y)),
              'Gọi hai góc là \\(x\\) và \\(%s\\cdot x\\): tổng \\(180^\\circ\\), nên hai góc là \\(%s\\) và \\(%s\\).' % (vn(k) if not isinstance(k, F) or k.denominator == 1 else '\\dfrac{%d}{%d}' % (k.numerator, k.denominator), D(x), D(y)))

def b8_diff(r, lv):
    d = PICK(r, list(range(10, 140, 10))); big = (180 + d) // 2; small = 180 - big
    return Q4('Two angles form a linear pair. One angle is \\(%s\\) larger than the other. Find the larger angle.' % D(d), 'Hai góc kề bù, góc này lớn hơn góc kia \\(%s\\). Tính góc lớn hơn.' % D(d),
              D(big), [D(small), D(180 - d), D(90 + d), D(d * 2) if d * 2 != big else D(big + 5)],
              '\\((180^\\circ+%s):2=%s\\).' % (D(d), D(big)), '\\((180^\\circ+%s):2=%s\\).' % (D(d), D(big)))

def b8_sum3(r, lv):
    a = PICK(r, [x for x in range(25, 160, 5) if x != 90]); s = a + 2 * (180 - a) if r.random() < .5 else 2 * a + (180 - a)
    big = 360 - s
    return Q4('Two lines intersect at a point, forming four angles. The sum of three of them is \\(%s\\). The fourth angle measures' % D(s), 'Hai đường thẳng cắt nhau tạo thành bốn góc. Tổng ba trong bốn góc đó bằng \\(%s\\). Góc còn lại có số đo là' % D(s),
              D(big), [D(180 - big), D(s - 180), D(s // 3) if s % 3 == 0 and s // 3 != big else D(big + 15), D(90)] if big != 90 else [D(45), D(135), D(big + 15)],
              'The four angles add up to \\(360^\\circ\\): \\(360^\\circ-%s=%s\\).' % (D(s), D(big)), 'Tổng bốn góc là \\(360^\\circ\\): \\(360^\\circ-%s=%s\\).' % (D(s), D(big)))

def b8_scissors(r, lv):
    a = PICK(r, list(range(20, 71, 2))); ob = PICK(r, [('scissors', 'chiếc kéo', 'blades', 'hai lưỡi kéo', 'handles', 'hai tay cầm'), ('pliers', 'chiếc kìm', 'jaws', 'hai má kìm', 'handles', 'hai tay cầm'),
                                                       ('crossed roads', 'hai con đường cắt nhau', 'roads on one side', 'hai con đường ở phía bắc', 'roads on the other side', 'hai con đường ở phía nam')])
    k = PICK(r, ['vert', 'lin'])
    if k == 'vert':
        q_en, q_vi, res = 'What is the angle between its %s?' % ob[4], 'Góc giữa %s bằng bao nhiêu?' % ob[5], a
    else:
        q_en, q_vi, res = 'What is the angle between a %s and the adjacent %s?' % (ob[2][:-1] if ob[2].endswith('s') else ob[2], ob[4][:-1]), 'Góc giữa một trong %s và một trong %s kề với nó bằng bao nhiêu?' % (ob[3], ob[5]), 180 - a
    return Q4('In a pair of %s, the angle between the %s is \\(%s\\). %s' % (ob[0], ob[2], D(a), q_en), 'Ở %s, góc giữa %s là \\(%s\\). %s' % (ob[1], ob[3], D(a), q_vi),
              D(res), [D(180 - res), D(90 - a), D(2 * a), D(res + 10)],
              ('The two angles are vertical angles, so they are equal: \\(%s\\).' % D(res)) if k == 'vert' else 'The two angles form a linear pair: \\(180^\\circ-%s=%s\\).' % (D(a), D(res)),
              ('Hai góc đối đỉnh nên bằng nhau: \\(%s\\).' % D(res)) if k == 'vert' else 'Hai góc kề bù: \\(180^\\circ-%s=%s\\).' % (D(a), D(res)))

TF8 = [('Two vertical angles are equal.', 'Hai góc đối đỉnh thì bằng nhau.', True), ('Two equal angles are vertical angles.', 'Hai góc bằng nhau thì đối đỉnh.', False),
       ('Two angles that form a linear pair add up to \\(180^\\circ\\).', 'Hai góc kề bù có tổng số đo bằng \\(180^\\circ\\).', True),
       ('Two supplementary angles always form a linear pair.', 'Hai góc bù nhau luôn là hai góc kề bù.', False),
       ('The bisector of a \\(70^\\circ\\) angle makes two angles of \\(35^\\circ\\).', 'Tia phân giác của góc \\(70^\\circ\\) tạo thành hai góc \\(35^\\circ\\).', True),
       ('Two intersecting lines form two pairs of vertical angles.', 'Hai đường thẳng cắt nhau tạo thành hai cặp góc đối đỉnh.', True),
       ('If two lines intersect and one angle is \\(90^\\circ\\), the other three angles may be different from \\(90^\\circ\\).', 'Nếu hai đường thẳng cắt nhau tạo thành một góc \\(90^\\circ\\) thì ba góc còn lại có thể khác \\(90^\\circ\\).', False)]

def b8_tf_calc(r, lv):
    a = PICK(r, [x for x in range(25, 160, 5) if x != 90]); ok = r.random() < .5; c = 180 - a if ok else a
    return dict(en='If \\(\\widehat{AOB}=%s\\) and \\(\\widehat{BOC}\\) form a linear pair, then \\(\\widehat{BOC}=%s\\).' % (D(a), D(c)), vi='Nếu \\(\\widehat{AOB}=%s\\) và \\(\\widehat{BOC}\\) là hai góc kề bù thì \\(\\widehat{BOC}=%s\\).' % (D(a), D(c)), ans=ok,
                ee='\\(180^\\circ-%s=%s\\).' % (D(a), D(180 - a)), ev='\\(180^\\circ-%s=%s\\).' % (D(a), D(180 - a)))

def sh(f, unit=('degrees', 'độ')):
    def g(r, lv):
        q = f(r, lv); k = q['opts'][0].split('^')[0].replace('{,}', '.')
        return dict(en=q['en'] + ' (in %s)' % unit[0], vi=q['vi'] + ' (theo %s)' % unit[1], key=k, ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))
    g.__name__ = f.__name__ + '_sh'; return g

L8_GROUPS = [[('mcq', b8_kind), ('mcq', b8_sup), ('mcq', b8_vert)], [('tf', TFQ(TF8)), ('tf', b8_tf_calc)], [('short', sh(b8_vert)), ('short', sh(b8_bis))],
             [('mcq', b8_kind), ('mcq', b8_bis), ('mcq', b8_sup)], [('mcq', b8_vert), ('mcq', b8_bis), ('mcq', b8_sum3)],
             [('mcq', b8_bis_lin), ('mcq', b8_ratio), ('mcq', b8_diff)], [('mcq', b8_scissors), ('mcq', b8_sum3), ('mcq', b8_scissors)]]

# =====================================================================================================
# BÀI 9. HAI ĐƯỜNG THẲNG SONG SONG VÀ DẤU HIỆU NHẬN BIẾT
# =====================================================================================================
PAIRS = [('alternate interior angles', 'hai góc so le trong', 'eq'), ('corresponding angles', 'hai góc đồng vị', 'eq'), ('same-side interior angles', 'hai góc trong cùng phía', 'sup')]

def b9_type(r, lv):
    desc = PICK(r, [('lie between the two lines, on opposite sides of the transversal', 'nằm giữa hai đường thẳng và ở hai phía của cát tuyến', 0),
                    ('lie in the same position at the two intersections', 'có vị trí giống nhau ở hai giao điểm', 1),
                    ('lie between the two lines, on the same side of the transversal', 'nằm giữa hai đường thẳng và cùng một phía của cát tuyến', 2)])
    c, a, b = PICK(r, [('c', 'a', 'b'), ('t', 'm', 'n'), ('d', 'p', 'q')])
    good = PAIRS[desc[2]]; pool = [p for p in PAIRS if p != good] + [('vertical angles', 'hai góc đối đỉnh', '')]
    return Q('Line \\(%s\\) cuts lines \\(%s\\) and \\(%s\\). Two angles, one at each intersection, that %s are called' % (c, a, b, desc[0]),
             'Đường thẳng \\(%s\\) cắt hai đường thẳng \\(%s\\) và \\(%s\\). Hai góc, mỗi góc ở một giao điểm, %s được gọi là' % (c, a, b, desc[1]),
             tx(good[0], good[1]), [tx(p[0], p[1]) for p in pool], 'See the figure in the theory: alternate interior, corresponding, same-side interior angles.', 'Xem hình ở phần lý thuyết: so le trong, đồng vị, trong cùng phía.')

def b9_test(r, lv):
    p = PICK(r, PAIRS); a = PICK(r, [x for x in range(35, 150, 5) if x != 90]); par = r.random() < .5
    if p[2] == 'eq': b = a if par else a + PICK(r, [5, 10, -5, -10])
    else: b = 180 - a if par else 180 - a + PICK(r, [5, 10, -10])
    c, x, y = PICK(r, [('c', 'a', 'b'), ('t', 'm', 'n'), ('d', 'p', 'q')])
    good = tx('\\(%s\\parallel %s\\)' % (x, y), '\\(%s\\parallel %s\\)' % (x, y)) if par else tx('\\(%s\\) and \\(%s\\) are not parallel' % (x, y), '\\(%s\\) và \\(%s\\) không song song' % (x, y))
    bad = [tx('\\(%s\\) and \\(%s\\) are not parallel' % (x, y), '\\(%s\\) và \\(%s\\) không song song' % (x, y)) if par else tx('\\(%s\\parallel %s\\)' % (x, y), '\\(%s\\parallel %s\\)' % (x, y)),
           tx('\\(%s\\perp %s\\)' % (x, y), '\\(%s\\perp %s\\)' % (x, y)), tx('\\(%s\\) is parallel to \\(%s\\)' % (c, x), '\\(%s\\) song song với \\(%s\\)' % (c, x))]
    return Q('Line \\(%s\\) cuts lines \\(%s\\) and \\(%s\\), making a pair of %s of \\(%s\\) and \\(%s\\). Then' % (c, x, y, p[0], D(a), D(b)),
             'Đường thẳng \\(%s\\) cắt hai đường thẳng \\(%s\\), \\(%s\\) tạo thành một cặp %s có số đo \\(%s\\) và \\(%s\\). Khi đó' % (c, x, y, p[1], D(a), D(b)), good, bad,
             ('Equal %s ⇒ parallel lines.' % p[0] if p[2] == 'eq' else 'Same-side interior angles adding up to \\(180^\\circ\\) ⇒ parallel lines.') + (' Here the condition holds.' if par else ' Here the condition fails.'),
             ('Có một cặp %s bằng nhau ⇒ hai đường thẳng song song.' % p[1] if p[2] == 'eq' else 'Cặp góc trong cùng phía có tổng \\(180^\\circ\\) ⇒ hai đường thẳng song song.') + (' Ở đây điều kiện được thỏa mãn.' if par else ' Ở đây điều kiện không thỏa mãn.'))

def b9_findx(r, lv):
    p = PICK(r, PAIRS); k = PICK(r, [2, 3, 4, 5, 6]); x = PICK(r, [v for v in range(5, 80) if 35 <= k * v <= 145 and k * v != 90])
    tgt = k * x; a = tgt if p[2] == 'eq' else 180 - tgt
    return Q4('Line \\(c\\) cuts lines \\(a\\) and \\(b\\), making a pair of %s: \\(%s\\) and \\((%dx)^\\circ\\). For which \\(x\\) is \\(a\\parallel b\\)?' % (p[0], D(a), k),
              'Đường thẳng \\(c\\) cắt hai đường thẳng \\(a\\), \\(b\\) tạo thành một cặp %s: \\(%s\\) và \\((%dx)^\\circ\\). Với \\(x\\) bằng bao nhiêu thì \\(a\\parallel b\\)?' % (p[1], D(a), k),
              'x=%d' % x, ['x=%d' % ((180 - tgt) // k) if (180 - tgt) % k == 0 else 'x=%d' % (x + 10), 'x=%d' % (x + 5), 'x=%d' % (tgt), 'x=%d' % (x - 2)],
              ('Need \\(%dx=%d\\)' % (k, tgt)) + ', so \\(x=%d\\).' % x, ('Cần \\(%dx=%d\\)' % (k, tgt)) + ' nên \\(x=%d\\).' % x)

def b9_perp(r, lv):
    a, b, c = L3(r)
    k = PICK(r, ['two_perp', 'perp_par'])
    good = tx('\\(%s\\parallel %s\\)' % (a, b), '\\(%s\\parallel %s\\)' % (a, b))
    bads = [tx('\\(%s\\perp %s\\)' % (a, b), '\\(%s\\perp %s\\)' % (a, b)), tx('\\(%s\\parallel %s\\)' % (a, c), '\\(%s\\parallel %s\\)' % (a, c)), tx('\\(%s\\) and \\(%s\\) intersect' % (a, b), '\\(%s\\) và \\(%s\\) cắt nhau' % (a, b))]
    ph = PICK(r, [('Distinct lines \\(%s\\) and \\(%s\\) are both perpendicular to line \\(%s\\). Which conclusion is correct?', 'Hai đường thẳng phân biệt \\(%s\\) và \\(%s\\) cùng vuông góc với đường thẳng \\(%s\\). Kết luận nào đúng?'),
                  ('Given \\(%s\\perp %s\\)', 'Cho \\(%s\\perp %s\\)'), ('Two distinct lines \\(%s\\), \\(%s\\) are drawn perpendicular to \\(%s\\). What can we say about \\(%s\\) and \\(%s\\)?', 'Vẽ hai đường thẳng phân biệt \\(%s\\), \\(%s\\) cùng vuông góc với \\(%s\\). Có thể kết luận gì về \\(%s\\) và \\(%s\\)?')])
    if ph[0].startswith('Given'): en, vi = 'Given \\(%s\\perp %s\\) and \\(%s\\perp %s\\) (\\(%s\\ne %s\\)). Then' % (a, c, b, c, a, b), 'Cho \\(%s\\perp %s\\) và \\(%s\\perp %s\\) (\\(%s\\ne %s\\)). Khi đó' % (a, c, b, c, a, b)
    elif ph[0].count('%s') == 5: en, vi = ph[0] % (a, b, c, a, b), ph[1] % (a, b, c, a, b)
    else: en, vi = ph[0] % (a, b, c), ph[1] % (a, b, c)
    return Q(en, vi, good, bads,
             'The corresponding angles are both \\(90^\\circ\\), so the lines are parallel.', 'Cặp góc đồng vị cùng bằng \\(90^\\circ\\) nên hai đường thẳng song song.')

def b9_shelf(r, lv):
    a = PICK(r, [x for x in range(50, 131, 2) if x != 90]); d = PICK(r, [0, 0, 2, 3, -2]); b = 180 - a + d
    ob = PICK(r, [('two shelves and a slanted support', 'hai giá sách và một thanh đỡ xiên'), ('two railway tracks and a crossing road', 'hai đường ray và một con đường cắt ngang'), ('two lines painted on a court and a diagonal line', 'hai vạch sơn trên sân và một vạch chéo')])
    par = d == 0
    good = tx('Yes, they are parallel', 'Có, chúng song song') if par else tx('No, they are not parallel', 'Không, chúng không song song')
    bad = [tx('No, they are not parallel', 'Không, chúng không song song') if par else tx('Yes, they are parallel', 'Có, chúng song song'), tx('Cannot be decided from angles', 'Không thể kết luận từ số đo góc'), tx('They are perpendicular', 'Chúng vuông góc với nhau')]
    return Q('Parallel-line certification: for %s, an inspector measures two same-side interior angles: \\(%s\\) and \\(%s\\). Are the two lines parallel?' % (ob[0], D(a), D(b)),
             'Kiểm tra song song: với %s, người kiểm tra đo được hai góc trong cùng phía là \\(%s\\) và \\(%s\\). Hai đường thẳng đó có song song không?' % (ob[1], D(a), D(b)), good, bad,
             'Sum \\(=%s\\); parallel only if the sum is \\(180^\\circ\\).' % D(a + b), 'Tổng \\(=%s\\); chỉ song song khi tổng bằng \\(180^\\circ\\).' % D(a + b))

TF9 = [('Two lines are parallel if they have no common point.', 'Hai đường thẳng song song là hai đường thẳng không có điểm chung.', True),
       ('If two alternate interior angles are supplementary but not equal, the lines are parallel.', 'Nếu hai góc so le trong bù nhau nhưng không bằng nhau thì hai đường thẳng song song.', False),
       ('If a line cuts two lines and makes a pair of equal alternate interior angles, then the two lines are parallel.', 'Nếu một đường thẳng cắt hai đường thẳng và trong các góc tạo thành có một cặp góc so le trong bằng nhau thì hai đường thẳng đó song song.', True),
       ('If two same-side interior angles are equal, the two lines are always parallel.', 'Nếu hai góc trong cùng phía bằng nhau thì hai đường thẳng luôn song song.', False),
       ('Two distinct lines perpendicular to the same line are parallel.', 'Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thì song song.', True),
       ('Two lines that do not intersect in a figure are always parallel.', 'Hai đường thẳng không cắt nhau trên hình vẽ thì luôn song song.', False),
       ('Corresponding angles lie in the same position at the two intersections.', 'Hai góc đồng vị có vị trí giống nhau ở hai giao điểm.', True)]

def b9_tf_calc(r, lv):
    a = PICK(r, [x for x in range(40, 141, 5) if x != 90]); ok = r.random() < .5; b = 180 - a if ok else a + 10
    return dict(en='If two same-side interior angles measure \\(%s\\) and \\(%s\\), then the two lines are parallel.' % (D(a), D(b)), vi='Nếu hai góc trong cùng phía có số đo \\(%s\\) và \\(%s\\) thì hai đường thẳng song song.' % (D(a), D(b)), ans=ok,
                ee='Sum \\(=%s\\).' % D(a + b), ev='Tổng \\(=%s\\).' % D(a + b))

def b9_short(r, lv):
    q = b9_findx(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0][2:], ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

L9_GROUPS = [[('mcq', b9_type), ('mcq', b9_perp), ('mcq', b9_test)], [('tf', TFQ(TF9)), ('tf', b9_tf_calc)], [('short', b9_short), ('short', b9_short)],
             [('mcq', b9_type), ('mcq', b9_test), ('mcq', b9_perp)], [('mcq', b9_test), ('mcq', b9_findx), ('mcq', b9_test)],
             [('mcq', b9_findx), ('mcq', b9_test), ('mcq', b9_findx)], [('mcq', b9_shelf), ('mcq', b9_findx), ('mcq', b9_shelf)]]

# =====================================================================================================
# BÀI 10. TIÊN ĐỀ EUCLID. TÍNH CHẤT CỦA HAI ĐƯỜNG THẲNG SONG SONG
# =====================================================================================================
def b10_euclid(r, lv):
    P_, d = PICK(r, list('AMPKHEN')), PICK(r, list('abdmnxy'))
    return Q('Point \\(%s\\) does not lie on line \\(%s\\). How many lines through \\(%s\\) are parallel to \\(%s\\)?' % (P_, d, P_, d), 'Điểm \\(%s\\) không thuộc đường thẳng \\(%s\\). Có bao nhiêu đường thẳng đi qua \\(%s\\) và song song với \\(%s\\)?' % (P_, d, P_, d),
             tx('Exactly one', 'Đúng một'), TT([('None', 'Không có'), ('Two', 'Hai'), ('Infinitely many', 'Vô số')]),
             'Euclid’s parallel postulate.', 'Tiên đề Euclid.')

def b10_find(r, lv):
    a = PICK(r, [x for x in range(35, 150, 5) if x != 90]); p = PICK(r, PAIRS + [('vertical angle of the alternate interior angle', 'góc đối đỉnh với góc so le trong', 'eq')])
    res = a if p[2] == 'eq' else 180 - a; x, y, c = PICK(r, [('a', 'b', 'c'), ('m', 'n', 't'), ('d', 'e', 'f')])
    return Q4('\\(%s\\parallel %s\\) and line \\(%s\\) cuts them. One angle at the intersection with \\(%s\\) is \\(%s\\). Find the angle that forms with it a pair of %s.' % (x, y, c, x, D(a), p[0]) if 'vertical' not in p[0] else
              '\\(%s\\parallel %s\\) and line \\(%s\\) cuts them. One angle at the intersection with \\(%s\\) is \\(%s\\). Find its alternate interior angle.' % (x, y, c, x, D(a)),
              '\\(%s\\parallel %s\\), đường thẳng \\(%s\\) cắt chúng. Một góc tại giao điểm với \\(%s\\) bằng \\(%s\\). Tính góc tạo với nó thành cặp %s.' % (x, y, c, x, D(a), p[1]) if 'vertical' not in p[0] else
              '\\(%s\\parallel %s\\), đường thẳng \\(%s\\) cắt chúng. Một góc tại giao điểm với \\(%s\\) bằng \\(%s\\). Tính góc so le trong với nó.' % (x, y, c, x, D(a)),
              D(res), [D(180 - res), D(90), D(res + 10), D(abs(90 - res)) if res != 90 and abs(90 - res) not in (res, 180 - res) else D(res + 20)],
              'Parallel lines: alternate interior and corresponding angles are equal; same-side interior angles add up to \\(180^\\circ\\).', 'Hai đường thẳng song song: các góc so le trong, đồng vị bằng nhau; hai góc trong cùng phía bù nhau.')

def b10_perp(r, lv):
    a, b, c = L3(r)
    return Q('\\(%s\\parallel %s\\) and \\(%s\\perp %s\\). Which conclusion is correct?' % (a, b, c, a), '\\(%s\\parallel %s\\) và \\(%s\\perp %s\\). Kết luận nào đúng?' % (a, b, c, a),
             tx('\\(%s\\perp %s\\)' % (c, b), '\\(%s\\perp %s\\)' % (c, b)), [tx('\\(%s\\parallel %s\\)' % (c, b), '\\(%s\\parallel %s\\)' % (c, b)), tx('\\(%s\\perp %s\\)' % (a, b), '\\(%s\\perp %s\\)' % (a, b)), tx('\\(%s\\parallel %s\\)' % (c, a), '\\(%s\\parallel %s\\)' % (c, a))],
             'A line perpendicular to one of two parallel lines is perpendicular to the other.', 'Một đường thẳng vuông góc với một trong hai đường thẳng song song thì vuông góc với đường thẳng kia.')

def b10_zig(r, lv):
    a = PICK(r, range(25, 80, 5)); b = PICK(r, range(25, 80, 5))
    return Q4('\\(Ax\\parallel By\\) (the two rays point in the same direction). Point \\(O\\) lies between the two parallel lines; \\(\\widehat{xAO}=%s\\), \\(\\widehat{yBO}=%s\\). Find \\(\\widehat{AOB}\\).' % (D(a), D(b)),
              '\\(Ax\\parallel By\\) (hai tia cùng hướng). Điểm \\(O\\) nằm giữa hai đường thẳng song song; \\(\\widehat{xAO}=%s\\), \\(\\widehat{yBO}=%s\\). Tính \\(\\widehat{AOB}\\).' % (D(a), D(b)),
              D(a + b), [D(abs(a - b)) if a != b else D(a + b + 10), D(180 - a - b), D(360 - a - b), D(a + b + 10)],
              'Draw \\(Oz\\parallel Ax\\) through \\(O\\): \\(\\widehat{AOz}=%s\\), \\(\\widehat{zOB}=%s\\) (alternate interior angles), so \\(\\widehat{AOB}=%s\\).' % (D(a), D(b), D(a + b)),
              'Kẻ \\(Oz\\parallel Ax\\) qua \\(O\\): \\(\\widehat{AOz}=%s\\), \\(\\widehat{zOB}=%s\\) (so le trong) nên \\(\\widehat{AOB}=%s\\).' % (D(a), D(b), D(a + b)))

def b10_real(r, lv):
    a = PICK(r, [x for x in range(30, 80, 2)]); ob = PICK(r, [('a staircase handrail', 'tay vịn cầu thang', 'the floor', 'mặt sàn', 'the ceiling', 'trần nhà'),
                                                             ('a sloping road', 'con dốc', 'the river bank', 'bờ sông', 'the bridge deck', 'mặt cầu'),
                                                             ('a slanted roof beam', 'thanh xà mái nghiêng', 'the lower beam', 'thanh xà dưới', 'the upper beam', 'thanh xà trên')])
    k = PICK(r, ['alt', 'same'])
    res = a if k == 'alt' else 180 - a
    return Q4('%s makes an angle of \\(%s\\) with %s. %s is parallel to %s. Find the %s angle that %s makes with %s.' % (ob[0][0].upper() + ob[0][1:], D(a), ob[2], ob[4][0].upper() + ob[4][1:], ob[2], 'alternate interior' if k == 'alt' else 'same-side interior', ob[0], ob[4]),
              '%s tạo với %s một góc \\(%s\\). %s song song với %s. Tính góc %s mà %s tạo với %s.' % (ob[1][0].upper() + ob[1][1:], ob[3], D(a), ob[5][0].upper() + ob[5][1:], ob[3], 'so le trong' if k == 'alt' else 'trong cùng phía', ob[1], ob[5]),
              D(res), [D(180 - res), D(90 - a), D(2 * a), D(res + 10)],
              ('Alternate interior angles are equal: \\(%s\\).' % D(res)) if k == 'alt' else 'Same-side interior angles are supplementary: \\(180^\\circ-%s=%s\\).' % (D(a), D(res)),
              ('Hai góc so le trong bằng nhau: \\(%s\\).' % D(res)) if k == 'alt' else 'Hai góc trong cùng phía bù nhau: \\(180^\\circ-%s=%s\\).' % (D(a), D(res)))

TF10 = [('Through a point outside a line there is exactly one line parallel to it.', 'Qua một điểm ở ngoài một đường thẳng chỉ có một đường thẳng song song với đường thẳng đó.', True),
        ('If \\(a\\parallel b\\), any line cutting them makes equal corresponding angles.', 'Nếu \\(a\\parallel b\\) thì mọi đường thẳng cắt chúng tạo ra các cặp góc đồng vị bằng nhau.', True),
        ('If \\(a\\parallel b\\), two same-side interior angles are equal.', 'Nếu \\(a\\parallel b\\) thì hai góc trong cùng phía bằng nhau.', False),
        ('Two lines parallel to a third line are parallel to each other (or coincide).', 'Hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba thì song song với nhau.', True),
        ('Through a point outside a line there are two lines parallel to it.', 'Qua một điểm nằm ngoài một đường thẳng có hai đường thẳng song song với nó.', False)]

def b10_tf_calc(r, lv):
    a = PICK(r, [x for x in range(40, 141, 5) if x != 90]); ok = r.random() < .5; c = a if ok else 180 - a
    return dict(en='If \\(a\\parallel b\\) and one alternate interior angle is \\(%s\\), the other is \\(%s\\).' % (D(a), D(c)), vi='Nếu \\(a\\parallel b\\) và một góc so le trong bằng \\(%s\\) thì góc so le trong còn lại bằng \\(%s\\).' % (D(a), D(c)), ans=ok,
                ee='Alternate interior angles are equal: \\(%s\\).' % D(a), ev='Hai góc so le trong bằng nhau: \\(%s\\).' % D(a))

L10_GROUPS = [[('mcq', b10_euclid), ('mcq', b10_find), ('mcq', b10_perp)], [('tf', TFQ(TF10)), ('tf', b10_tf_calc)], [('short', sh(b10_find)), ('short', sh(b10_zig))],
              [('mcq', b10_find), ('mcq', b10_perp), ('mcq', b10_find)], [('mcq', b10_find), ('mcq', b10_zig), ('mcq', b10_find)],
              [('mcq', b10_zig), ('mcq', b10_find), ('mcq', b10_zig)], [('mcq', b10_real), ('mcq', b10_zig), ('mcq', b10_real)]]

# =====================================================================================================
# BÀI 11. ĐỊNH LÍ VÀ CHỨNG MINH ĐỊNH LÍ
# =====================================================================================================
THMS = [('two angles are vertical angles', 'hai góc đối đỉnh', 'they are equal', 'chúng bằng nhau'),
        ('two distinct lines are perpendicular to the same line', 'hai đường thẳng phân biệt cùng vuông góc với một đường thẳng', 'they are parallel', 'chúng song song với nhau'),
        ('a line cuts two parallel lines', 'một đường thẳng cắt hai đường thẳng song song', 'the alternate interior angles are equal', 'hai góc so le trong bằng nhau'),
        ('two angles form a linear pair', 'hai góc kề bù', 'their sum is \\(180^\\circ\\)', 'tổng của chúng bằng \\(180^\\circ\\)'),
        ('\\(Ot\\) is the bisector of \\(\\widehat{xOy}\\)', '\\(Ot\\) là tia phân giác của \\(\\widehat{xOy}\\)', '\\(\\widehat{xOt}=\\widehat{tOy}\\)', '\\(\\widehat{xOt}=\\widehat{tOy}\\)'),
        ('a natural number ends in 0', 'một số tự nhiên có chữ số tận cùng là 0', 'it is divisible by 5', 'số đó chia hết cho 5'),
        ('two lines are parallel to a third line', 'hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba', 'they are parallel to each other', 'chúng song song với nhau')]

def b11_part(r, lv):
    t = PICK(r, THMS); k = PICK(r, ['hyp', 'con'])
    good = (t[0], t[1]) if k == 'hyp' else (t[2], t[3])
    others = [x for x in THMS if x != t]; r.shuffle(others)
    bads = [(t[2], t[3]) if k == 'hyp' else (t[0], t[1]), (others[0][0], others[0][1]) if k == 'hyp' else (others[0][2], others[0][3]), (others[1][0], others[1][1]) if k == 'hyp' else (others[1][2], others[1][3])]
    return Q('Theorem: “If %s, then %s.” The %s of the theorem is' % (t[0], t[2], 'hypothesis' if k == 'hyp' else 'conclusion'), 'Định lí: “Nếu %s thì %s.” %s của định lí là' % (t[1], t[3], 'Giả thiết' if k == 'hyp' else 'Kết luận'),
             tx(*good), [tx(*b) for b in bads], 'In “If A then B”, A is the hypothesis and B is the conclusion.', 'Trong “Nếu A thì B”, A là giả thiết, B là kết luận.')

COUNTER = [('If \\(x^2>0\\) then \\(x>0\\).', 'Nếu \\(x^2>0\\) thì \\(x>0\\).', '\\(x=-2\\)', ['\\(x=2\\)', '\\(x=5\\)', '\\(x=0{,}5\\)'.replace('{,}', '.')]),
           ('If two angles are equal, then they are vertical angles.', 'Nếu hai góc bằng nhau thì chúng đối đỉnh.', 'two \\(30^\\circ\\) angles drawn far apart', ['two vertical angles', 'a linear pair', 'two right angles that are vertical']),
           ('If a number is divisible by 3, then it is divisible by 9.', 'Nếu một số chia hết cho 3 thì số đó chia hết cho 9.', '\\(12\\)', ['\\(18\\)', '\\(27\\)', '\\(36\\)']),
           ('If \\(|a|=|b|\\) then \\(a=b\\).', 'Nếu \\(|a|=|b|\\) thì \\(a=b\\).', '\\(a=3, b=-3\\)', ['\\(a=3, b=3\\)', '\\(a=0, b=0\\)', '\\(a=-2, b=-2\\)']),
           ('If two angles add up to \\(180^\\circ\\), then they form a linear pair.', 'Nếu hai góc có tổng \\(180^\\circ\\) thì chúng kề bù.', 'two angles of \\(100^\\circ\\) and \\(80^\\circ\\) that are not adjacent', ['a linear pair', 'two adjacent angles of \\(90^\\circ\\)', 'the four angles at an intersection'])]

COUNTER += [('If \\(a>b\\) then \\(a^2>b^2\\).', 'Nếu \\(a>b\\) thì \\(a^2>b^2\\).', '\\(a=1, b=-3\\)', ['\\(a=3, b=1\\)', '\\(a=5, b=2\\)', '\\(a=2, b=0\\)']),
            ('If a triangle has an acute angle, then it is an acute triangle.', 'Nếu một tam giác có một góc nhọn thì đó là tam giác nhọn.', 'a triangle with angles \\(30^\\circ, 50^\\circ, 100^\\circ\\)', ['a triangle with angles \\(60^\\circ, 60^\\circ, 60^\\circ\\)', 'a triangle with angles \\(50^\\circ, 60^\\circ, 70^\\circ\\)', 'a triangle with angles \\(40^\\circ, 70^\\circ, 70^\\circ\\)']),
            ('If the sum of two numbers is even, then both numbers are even.', 'Nếu tổng hai số là số chẵn thì cả hai số đều chẵn.', '\\(3+5=8\\)', ['\\(2+4=6\\)', '\\(10+12=22\\)', '\\(6+8=14\\)'])]

def b11_counter(r, lv):
    s, sv, g, bads = PICK(r, COUNTER)
    tv = {'two \\(30^\\circ\\) angles drawn far apart': 'hai góc \\(30^\\circ\\) vẽ ở hai nơi khác nhau', 'two vertical angles': 'hai góc đối đỉnh', 'a linear pair': 'hai góc kề bù', 'two right angles that are vertical': 'hai góc vuông đối đỉnh',
          'two angles of \\(100^\\circ\\) and \\(80^\\circ\\) that are not adjacent': 'hai góc \\(100^\\circ\\) và \\(80^\\circ\\) không kề nhau',
          'a triangle with angles \\(30^\\circ, 50^\\circ, 100^\\circ\\)': 'tam giác có các góc \\(30^\\circ, 50^\\circ, 100^\\circ\\)', 'a triangle with angles \\(60^\\circ, 60^\\circ, 60^\\circ\\)': 'tam giác có các góc \\(60^\\circ, 60^\\circ, 60^\\circ\\)',
          'a triangle with angles \\(50^\\circ, 60^\\circ, 70^\\circ\\)': 'tam giác có các góc \\(50^\\circ, 60^\\circ, 70^\\circ\\)', 'a triangle with angles \\(40^\\circ, 70^\\circ, 70^\\circ\\)': 'tam giác có các góc \\(40^\\circ, 70^\\circ, 70^\\circ\\)', 'two adjacent angles of \\(90^\\circ\\)': 'hai góc vuông kề nhau', 'the four angles at an intersection': 'bốn góc tại giao điểm'}
    return Q('Which example is a counterexample showing that the statement “%s” is false?' % s.rstrip('.'), 'Ví dụ nào là phản ví dụ cho thấy mệnh đề “%s” sai?' % sv.rstrip('.'),
             tx(g, tv.get(g, g)), [tx(b, tv.get(b, b)) for b in bads], 'A counterexample satisfies the hypothesis but not the conclusion.', 'Phản ví dụ thỏa mãn giả thiết nhưng không thỏa mãn kết luận.')

def b11_ifthen(r, lv):
    t = PICK(r, THMS[:5])
    good = ('If %s, then %s.' % (t[0], t[2]), 'Nếu %s thì %s.' % (t[1], t[3]))
    bads = [('If %s, then %s.' % (t[2], t[0]), 'Nếu %s thì %s.' % (t[3], t[1])), ('%s only when %s.' % (t[2][0].upper() + t[2][1:], t[0]), '%s chỉ khi %s.' % (t[3][0].upper() + t[3][1:], t[1])), ('If not %s, then %s.' % (t[0], t[2]), 'Nếu không phải %s thì %s.' % (t[1], t[3]))]
    return Q('Which is the correct “If … then …” form of the theorem whose hypothesis is “%s” and whose conclusion is “%s”?' % (t[0], t[2]), 'Cách phát biểu dạng “Nếu … thì …” nào đúng cho định lí có giả thiết “%s” và kết luận “%s”?' % (t[1], t[3]),
             tx(*good), [tx(*b) for b in bads], 'Hypothesis after “If”, conclusion after “then”.', 'Giả thiết đứng sau “Nếu”, kết luận đứng sau “thì”.')

PROOF = [('Prove: two vertical angles \\(\\widehat{O_1}\\), \\(\\widehat{O_3}\\) are equal.', 'Chứng minh: hai góc đối đỉnh \\(\\widehat{O_1}\\), \\(\\widehat{O_3}\\) bằng nhau.',
          [('\\(\\widehat{O_1}+\\widehat{O_2}=180^\\circ\\) (linear pair)', '\\(\\widehat{O_1}+\\widehat{O_2}=180^\\circ\\) (kề bù)'), ('\\(\\widehat{O_3}+\\widehat{O_2}=180^\\circ\\) (linear pair)', '\\(\\widehat{O_3}+\\widehat{O_2}=180^\\circ\\) (kề bù)'),
           ('so \\(\\widehat{O_1}+\\widehat{O_2}=\\widehat{O_3}+\\widehat{O_2}\\)', 'nên \\(\\widehat{O_1}+\\widehat{O_2}=\\widehat{O_3}+\\widehat{O_2}\\)'), ('hence \\(\\widehat{O_1}=\\widehat{O_3}\\)', 'do đó \\(\\widehat{O_1}=\\widehat{O_3}\\)')]),
         ('Prove: if \\(a\\perp c\\) and \\(b\\perp c\\) then \\(a\\parallel b\\).', 'Chứng minh: nếu \\(a\\perp c\\) và \\(b\\perp c\\) thì \\(a\\parallel b\\).',
          [('\\(c\\) cuts \\(a\\) and \\(b\\)', '\\(c\\) cắt \\(a\\) và \\(b\\)'), ('the corresponding angles are both \\(90^\\circ\\)', 'hai góc đồng vị cùng bằng \\(90^\\circ\\)'), ('they are equal corresponding angles', 'chúng là cặp góc đồng vị bằng nhau'), ('so \\(a\\parallel b\\)', 'nên \\(a\\parallel b\\)')])]

def b11_order(r, lv):
    t, tv, steps = PICK(r, PROOF); idx = list(range(4)); lab = 'ABCD'; perm = idx[:]; r.shuffle(perm)
    shown_en = '; '.join('(%s) %s' % (lab[i], steps[perm[i]][0]) for i in range(4)); shown_vi = '; '.join('(%s) %s' % (lab[i], steps[perm[i]][1]) for i in range(4))
    order = ''.join(lab[perm.index(k)] for k in range(4))
    cand = set()
    while len(cand) < 3:
        p = list(order); r.shuffle(p); p = ''.join(p)
        if p != order: cand.add(p)
    fm = lambda s: '\\(%s\\)' % '\\to '.join(s)
    return Q('%s Arrange the steps in the correct order: %s.' % (t, shown_en), '%s Sắp xếp các bước theo thứ tự đúng: %s.' % (tv, shown_vi), tx(fm(order), fm(order)), [tx(fm(c), fm(c)) for c in sorted(cand)],
             'Start from the hypothesis, end with the conclusion.', 'Bắt đầu từ giả thiết, kết thúc ở kết luận.')

TF11 = [('A theorem is a true statement that has been proved.', 'Định lí là một khẳng định đúng được suy ra từ những khẳng định đúng đã biết.', True),
        ('In “If A then B”, B is the hypothesis.', 'Trong “Nếu A thì B”, B là giả thiết.', False),
        ('One counterexample is enough to show that a statement is false.', 'Chỉ cần một phản ví dụ là đủ để chứng tỏ một mệnh đề sai.', True),
        ('Checking a statement for three examples proves that it is always true.', 'Kiểm tra đúng với ba ví dụ là đã chứng minh được mệnh đề luôn đúng.', False),
        ('“Two vertical angles are equal” is a theorem.', '“Hai góc đối đỉnh thì bằng nhau” là một định lí.', True),
        ('“Two equal angles are vertical angles” is a theorem.', '“Hai góc bằng nhau thì đối đỉnh” là một định lí.', False)]

def b11_short(r, lv):
    k = r.randint(3, 9) * 3
    while k % 9 == 0: k = r.randint(3, 9) * 3
    return dict(en='The statement “Every number divisible by 3 is divisible by 9” is false. Give the smallest two-digit counterexample.', vi='Mệnh đề “Mọi số chia hết cho 3 đều chia hết cho 9” là sai. Hãy cho phản ví dụ là số có hai chữ số nhỏ nhất.',
                key='12', ee='\\(12\\) is divisible by 3 but not by 9 (10 and 11 are not divisible by 3).', ev='\\(12\\) chia hết cho 3 nhưng không chia hết cho 9 (10, 11 không chia hết cho 3).') if r.random() < .3 else \
        dict(en='The four angles at the intersection of two lines are \\(\\widehat{O_1}, \\widehat{O_2}, \\widehat{O_3}, \\widehat{O_4}\\) (in order). Given \\(\\widehat{O_1}=%s\\), find \\(\\widehat{O_2}+\\widehat{O_3}\\) (in degrees).' % D(k * 2),
             vi='Bốn góc tại giao điểm của hai đường thẳng là \\(\\widehat{O_1}, \\widehat{O_2}, \\widehat{O_3}, \\widehat{O_4}\\) (theo thứ tự). Biết \\(\\widehat{O_1}=%s\\), tính \\(\\widehat{O_2}+\\widehat{O_3}\\) (theo độ).' % D(k * 2),
             key=str(180), ee='\\(\\widehat{O_3}=\\widehat{O_1}\\) and \\(\\widehat{O_1}+\\widehat{O_2}=180^\\circ\\), so the sum is \\(180^\\circ\\).', ev='\\(\\widehat{O_3}=\\widehat{O_1}\\) và \\(\\widehat{O_1}+\\widehat{O_2}=180^\\circ\\) nên tổng bằng \\(180^\\circ\\).')

def b11_short2(r, lv):
    a = r.randint(20, 80) * 2 - 1
    return dict(en='Two lines intersect and one of the angles is \\(%s\\). Using the theorems, find the largest of the four angles (in degrees).' % D(a), vi='Hai đường thẳng cắt nhau, một trong các góc tạo thành bằng \\(%s\\). Dùng các định lí đã học, tìm góc lớn nhất trong bốn góc (theo độ).' % D(a),
                key=str(max(a, 180 - a)), ee='The angles are \\(%s\\) and \\(%s\\) (twice each).' % (D(a), D(180 - a)), ev='Các góc là \\(%s\\) và \\(%s\\) (mỗi số đo hai lần).' % (D(a), D(180 - a)))

def b11_apply(r, lv):
    o = PICK(r, PTS); a = PICK(r, [x for x in range(25, 160, 5) if x != 90]); k = PICK(r, ['vert', 'lin', 'par'])
    if k == 'vert':
        en = 'Using the theorem “vertical angles are equal”: lines \\(AB\\) and \\(CD\\) cut at \\(%s\\), \\(\\widehat{A%sC}=%s\\). Then \\(\\widehat{B%sD}\\) equals' % (o, o, D(a), o)
        vi = 'Dùng định lí “hai góc đối đỉnh thì bằng nhau”: hai đường thẳng \\(AB\\) và \\(CD\\) cắt nhau tại \\(%s\\), \\(\\widehat{A%sC}=%s\\). Khi đó \\(\\widehat{B%sD}\\) bằng' % (o, o, D(a), o); res = a
    elif k == 'lin':
        en = 'Using the theorem about a linear pair: lines \\(AB\\) and \\(CD\\) cut at \\(%s\\), \\(\\widehat{A%sC}=%s\\). Then \\(\\widehat{C%sB}\\) equals' % (o, o, D(a), o)
        vi = 'Dùng định lí về hai góc kề bù: hai đường thẳng \\(AB\\) và \\(CD\\) cắt nhau tại \\(%s\\), \\(\\widehat{A%sC}=%s\\). Khi đó \\(\\widehat{C%sB}\\) bằng' % (o, o, D(a), o); res = 180 - a
    else:
        en = 'Using the properties of parallel lines: \\(a\\parallel b\\), a transversal makes an angle of \\(%s\\) with \\(a\\). The corresponding angle at \\(b\\) equals' % D(a)
        vi = 'Dùng tính chất hai đường thẳng song song: \\(a\\parallel b\\), một cát tuyến tạo với \\(a\\) một góc \\(%s\\). Góc đồng vị với nó tại \\(b\\) bằng' % D(a); res = a
    return Q4(en, vi, D(res), [D(180 - res), D(90), D(res + 10), D(360 - res)], 'Apply the theorem directly: \\(%s\\).' % D(res), 'Áp dụng trực tiếp định lí: \\(%s\\).' % D(res))

def b11_tf_calc(r, lv):
    a = PICK(r, [x for x in range(25, 160, 5) if x != 90]); ok = r.random() < .5; c = a if ok else 180 - a
    return dict(en='Two lines cut at \\(O\\) and one angle is \\(%s\\). By the theorem on vertical angles, its vertical angle is \\(%s\\).' % (D(a), D(c)),
                vi='Hai đường thẳng cắt nhau tại \\(O\\), một góc bằng \\(%s\\). Theo định lí về hai góc đối đỉnh, góc đối đỉnh với nó bằng \\(%s\\).' % (D(a), D(c)), ans=ok,
                ee='Vertical angles are equal: \\(%s\\).' % D(a), ev='Hai góc đối đỉnh bằng nhau: \\(%s\\).' % D(a))

L11_GROUPS = [[('mcq', b11_part), ('mcq', b11_ifthen), ('mcq', b11_order)], [('tf', TFQ(TF11)), ('tf', b11_tf_calc)], [('short', b11_short), ('short', b11_short2)],
              [('mcq', b11_part), ('mcq', b11_apply), ('mcq', b11_order)], [('mcq', b11_counter), ('mcq', b11_part), ('mcq', b11_order)],
              [('mcq', b11_order), ('mcq', b11_apply), ('mcq', b11_part)], [('mcq', b11_counter), ('mcq', b11_apply), ('mcq', b11_apply)]]

# =====================================================================================================
# BÀI 12. TỔNG CÁC GÓC TRONG MỘT TAM GIÁC
# =====================================================================================================
TRI = ['ABC', 'MNP', 'DEF', 'HIK', 'PQR', 'XYZ']

def tri(r):
    t = PICK(r, TRI); return t, t[0], t[1], t[2]

def b12_third(r, lv):
    t, A, B, C = tri(r); a = r.randint(25, 100); b = r.randint(20, 150 - a)
    return Q4('In \\(\\triangle %s\\), \\(\\widehat{%s}=%s\\) and \\(\\widehat{%s}=%s\\). Find \\(\\widehat{%s}\\).' % (t, A, D(a), B, D(b), C), 'Tam giác \\(%s\\) có \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (t, A, D(a), B, D(b), C),
              D(180 - a - b), [D(a + b), D(360 - a - b), D(90 - abs(a - b)) if 90 - abs(a - b) != 180 - a - b else D(185 - a - b), D(190 - a - b)],
              '\\(180^\\circ-%s-%s=%s\\).' % (D(a), D(b), D(180 - a - b)), '\\(180^\\circ-%s-%s=%s\\).' % (D(a), D(b), D(180 - a - b)))

def b12_right(r, lv):
    t, A, B, C = tri(r); b = r.randint(15, 75)
    return Q4('\\(\\triangle %s\\) is right-angled at \\(%s\\) and \\(\\widehat{%s}=%s\\). Find \\(\\widehat{%s}\\).' % (t, A, B, D(b), C), 'Tam giác \\(%s\\) vuông tại \\(%s\\), \\(\\widehat{%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (t, A, B, D(b), C),
              D(90 - b), [D(180 - b), D(b), D(90 + b), D(100 - b) if 100 - b != b else D(95 - b)] if b != 45 else [D(135), D(90), D(55)],
              'The two acute angles of a right triangle are complementary: \\(90^\\circ-%s=%s\\).' % (D(b), D(90 - b)), 'Hai góc nhọn của tam giác vuông phụ nhau: \\(90^\\circ-%s=%s\\).' % (D(b), D(90 - b)))

def b12_classify(r, lv):
    t, A, B, C = tri(r); kind = PICK(r, ['acute', 'right', 'obtuse'])
    if kind == 'right': a = 90; b = r.randint(20, 70)
    elif kind == 'obtuse': a = r.randint(95, 140); b = r.randint(10, 175 - a - 5)
    else: a = r.randint(50, 85); b = r.randint(181 - a - 89, 85) if 181 - a - 89 <= 85 else 60
    c = 180 - a - b
    if kind == 'acute' and max(a, b, c) >= 90: raise AssertionError
    lst = [(A, a), (B, b)]
    lab = {'acute': ('an acute triangle', 'tam giác nhọn'), 'right': ('a right triangle', 'tam giác vuông'), 'obtuse': ('an obtuse triangle', 'tam giác tù')}
    return Q('\\(\\triangle %s\\) has \\(\\widehat{%s}=%s\\) and \\(\\widehat{%s}=%s\\). It is' % (t, A, D(a), B, D(b)), 'Tam giác \\(%s\\) có \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Tam giác đó là' % (t, A, D(a), B, D(b)),
             tx(*lab[kind]), [tx(*lab[k]) for k in lab if k != kind] + [tx('an equilateral triangle', 'tam giác đều')],
             'The third angle is \\(%s\\); look at the largest angle.' % D(c), 'Góc còn lại bằng \\(%s\\); xét góc lớn nhất.' % D(c))

def b12_ratio(r, lv):
    k = PICK(r, [(1, 2, 3), (2, 3, 4), (1, 1, 2), (1, 2, 2), (3, 4, 5), (1, 3, 5), (2, 3, 7), (1, 4, 7), (1, 1, 4), (4, 5, 9)]); s = sum(k)
    if 180 % s: raise AssertionError
    u = 180 // s; t, A, B, C = tri(r); which = PICK(r, [('largest', 'lớn nhất', max(k) * u), ('smallest', 'nhỏ nhất', min(k) * u)])
    return Q4('The angles of \\(\\triangle %s\\) are in the ratio \\(%d:%d:%d\\). The %s angle measures' % (t, k[0], k[1], k[2], which[0]), 'Ba góc của tam giác \\(%s\\) tỉ lệ với \\(%d:%d:%d\\). Góc %s có số đo là' % (t, k[0], k[1], k[2], which[1]),
              D(which[2]), [D(u * x) for x in set(k) if u * x != which[2]] + [D(which[2] + 10), D(which[2] * 2) if which[2] * 2 < 180 else D(which[2] - 10), D(u)],
              'One part \\(=180^\\circ:%d=%s\\).' % (s, D(u)), 'Mỗi phần \\(=180^\\circ:%d=%s\\).' % (s, D(u)))

def b12_ext(r, lv):
    t, A, B, C = tri(r); a = r.randint(30, 80); b = r.randint(30, 80)
    return Q4('In \\(\\triangle %s\\), \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Find the exterior angle at vertex \\(%s\\).' % (t, A, D(a), B, D(b), C), 'Tam giác \\(%s\\) có \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Tính góc ngoài tại đỉnh \\(%s\\).' % (t, A, D(a), B, D(b), C),
              D(a + b), [D(180 - a - b), D(360 - a - b), D(abs(a - b) + 90), D(a + b + 10)],
              'An exterior angle equals the sum of the two remote interior angles: \\(%s+%s=%s\\).' % (D(a), D(b), D(a + b)), 'Góc ngoài bằng tổng hai góc trong không kề với nó: \\(%s+%s=%s\\).' % (D(a), D(b), D(a + b)))

def b12_ext2(r, lv):
    t, A, B, C = tri(r); a = r.randint(30, 80); e = a + r.randint(25, 80)
    return Q4('In \\(\\triangle %s\\), the exterior angle at \\(%s\\) is \\(%s\\) and \\(\\widehat{%s}=%s\\). Find \\(\\widehat{%s}\\).' % (t, C, D(e), A, D(a), B), 'Tam giác \\(%s\\) có góc ngoài tại đỉnh \\(%s\\) bằng \\(%s\\), \\(\\widehat{%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (t, C, D(e), A, D(a), B),
              D(e - a), [D(180 - e), D(e + a) if e + a < 180 else D(e - a + 20), D(180 - e + a) if 180 - e + a != e - a else D(e - a + 10), D(e - a - 10) if e - a > 20 else D(e - a + 30)],
              '\\(%s=\\widehat{%s}+\\widehat{%s}\\Rightarrow\\widehat{%s}=%s-%s=%s\\).' % (D(e), A, B, B, D(e), D(a), D(e - a)), '\\(%s=\\widehat{%s}+\\widehat{%s}\\Rightarrow\\widehat{%s}=%s-%s=%s\\).' % (D(e), A, B, B, D(e), D(a), D(e - a)))

def b12_roof(r, lv):
    a = PICK(r, range(20, 46, 1)); b = PICK(r, range(20, 46, 1))
    ob = PICK(r, [('A roof truss', 'Một vì kèo mái nhà', 'the top angle', 'góc ở đỉnh'), ('A triangular road sign', 'Một biển báo hình tam giác', 'the third angle', 'góc thứ ba'), ('A triangular garden', 'Một mảnh vườn hình tam giác', 'the third angle', 'góc thứ ba')])
    return Q4('%s is a triangle whose two bottom angles are \\(%s\\) and \\(%s\\). Find %s.' % (ob[0], D(a), D(b), ob[2]), '%s có dạng tam giác với hai góc ở đáy là \\(%s\\) và \\(%s\\). Tính %s.' % (ob[1], D(a), D(b), ob[3]),
              D(180 - a - b), [D(a + b), D(90 - a + b) if 90 - a + b != 180 - a - b else D(185 - a - b), D(360 - a - b), D(190 - a - b)],
              '\\(180^\\circ-%s-%s=%s\\).' % (D(a), D(b), D(180 - a - b)), '\\(180^\\circ-%s-%s=%s\\).' % (D(a), D(b), D(180 - a - b)))

TF12 = [('The sum of the three angles of a triangle is \\(180^\\circ\\).', 'Tổng ba góc của một tam giác bằng \\(180^\\circ\\).', True), ('A triangle can have two obtuse angles.', 'Một tam giác có thể có hai góc tù.', False),
        ('In a right triangle, the two acute angles are complementary.', 'Trong tam giác vuông, hai góc nhọn phụ nhau.', True), ('An exterior angle of a triangle is smaller than each remote interior angle.', 'Góc ngoài của tam giác nhỏ hơn mỗi góc trong không kề với nó.', False),
        ('Every triangle has at least two acute angles.', 'Mọi tam giác đều có ít nhất hai góc nhọn.', True), ('A triangle with angles \\(50^\\circ, 60^\\circ, 80^\\circ\\) exists.', 'Có tam giác với ba góc \\(50^\\circ, 60^\\circ, 80^\\circ\\).', False)]

def b12_tf_calc(r, lv):
    a, b = r.randint(30, 80), r.randint(30, 80); ok = r.random() < .5; c = 180 - a - b if ok else 180 - a - b + PICK(r, [10, -10, 5])
    return dict(en='A triangle with angles \\(%s, %s, %s\\) exists.' % (D(a), D(b), D(c)), vi='Có tam giác với ba góc \\(%s, %s, %s\\).' % (D(a), D(b), D(c)), ans=ok,
                ee='Sum \\(=%s\\).' % D(a + b + c), ev='Tổng \\(=%s\\).' % D(a + b + c))

L12_GROUPS = [[('mcq', b12_third), ('mcq', b12_right), ('mcq', b12_classify)], [('tf', TFQ(TF12)), ('tf', b12_tf_calc)], [('short', sh(b12_third)), ('short', sh(b12_ext))],
              [('mcq', b12_third), ('mcq', b12_classify), ('mcq', b12_right)], [('mcq', b12_ext), ('mcq', b12_right), ('mcq', b12_ext2)],
              [('mcq', b12_ratio), ('mcq', b12_ext2), ('mcq', b12_ratio)], [('mcq', b12_roof), ('mcq', b12_ratio), ('mcq', b12_roof)]]

# =====================================================================================================
# Kí hiệu bằng nhau: Mức 1 “=”, Mức 2–3 “≅” (Q4)
# =====================================================================================================
def CG(lv): return '\\cong' if lv >= 2 else '='

def b13_corr(r, lv):
    t1, t2 = r.sample(TRI, 2); c = CG(lv)
    pairs = list(zip(t1, t2)); i, j = r.sample(range(3), 2)
    good = PICK(r, ['%s%s=%s%s' % (t1[i], t1[j], t2[i], t2[j]), '\\widehat{%s}=\\widehat{%s}' % (t1[i], t2[i])])
    bads = ['%s%s=%s%s' % (t1[i], t1[j], t2[j], t2[3 - i - j]), '\\widehat{%s}=\\widehat{%s}' % (t1[i], t2[j]), '%s%s=%s%s' % (t1[i], t1[3 - i - j], t2[i], t2[j]), '\\widehat{%s}=\\widehat{%s}' % (t1[j], t2[3 - i - j])]
    bads = [b for b in bads if b != good]
    return Q4('Given \\(\\triangle %s%s\\triangle %s\\). Which equality is correct?' % (t1, c, t2), 'Cho \\(\\triangle %s%s\\triangle %s\\). Khẳng định nào đúng?' % (t1, c, t2), good, bads,
              'Corresponding vertices are written in the same order: %s.' % ', '.join('\\(%s\\leftrightarrow %s\\)'.replace('\\leftrightarrow', '\\to') % p for p in pairs),
              'Các đỉnh tương ứng viết theo cùng thứ tự: %s.' % ', '.join('\\(%s\\leftrightarrow %s\\)'.replace('\\leftrightarrow', '\\to') % p for p in pairs))

def b13_find(r, lv):
    t1, t2 = r.sample(TRI, 2); c = CG(lv); sides = [r.randint(4, 12) for _ in range(2)]; ang = r.randint(35, 85)
    k = PICK(r, ['side', 'angle'])
    if k == 'side':
        return Q4('\\(\\triangle %s%s\\triangle %s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Find \\(%s%s\\).' % (t1, c, t2, t1[0], t1[1], sides[0], t1[1], t1[2], sides[1], t2[1], t2[2]),
                  '\\(\\triangle %s%s\\triangle %s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Tính \\(%s%s\\).' % (t1, c, t2, t1[0], t1[1], sides[0], t1[1], t1[2], sides[1], t2[1], t2[2]),
                  '%d\\text{ cm}' % sides[1], ['%d\\text{ cm}' % x for x in [sides[0], sides[0] + sides[1], abs(sides[0] - sides[1]) or 1, sides[1] + 1]],
                  '\\(%s%s=%s%s\\) (corresponding sides).' % (t2[1], t2[2], t1[1], t1[2]), '\\(%s%s=%s%s\\) (hai cạnh tương ứng).' % (t2[1], t2[2], t1[1], t1[2]))
    b = r.randint(30, 140 - ang)
    return Q4('\\(\\triangle %s%s\\triangle %s\\), \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Find \\(\\widehat{%s}\\).' % (t1, c, t2, t1[0], D(ang), t2[1], D(b), t2[2]),
              '\\(\\triangle %s%s\\triangle %s\\), \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (t1, c, t2, t1[0], D(ang), t2[1], D(b), t2[2]),
              D(180 - ang - b), [D(ang), D(b), D(ang + b), D(190 - ang - b)],
              '\\(\\widehat{%s}=\\widehat{%s}=%s\\), so \\(\\widehat{%s}=180^\\circ-%s-%s=%s\\).' % (t2[0], t1[0], D(ang), t2[2], D(ang), D(b), D(180 - ang - b)),
              '\\(\\widehat{%s}=\\widehat{%s}=%s\\) nên \\(\\widehat{%s}=180^\\circ-%s-%s=%s\\).' % (t2[0], t1[0], D(ang), t2[2], D(ang), D(b), D(180 - ang - b)))

def b13_sss(r, lv):
    t1, t2 = r.sample(TRI, 2); c = CG(lv); s = r.sample(range(3, 13), 3); s.sort()
    if s[0] + s[1] <= s[2]: raise AssertionError
    A, B, C = t1; perm = [0, 1, 2]; r.shuffle(perm); D_, E_, F_ = [t2[p] for p in perm]
    # AB=s0, BC=s1, CA=s2 ; D E F đặt sao cho DE=s0, EF=s1, FD=s2
    good = '\\triangle %s%s%s%s\\triangle %s%s%s' % (A, B, C, c, D_, E_, F_)
    bads = ['\\triangle %s%s%s%s\\triangle %s%s%s' % (A, B, C, c, x, y, z) for (x, y, z) in [(E_, D_, F_), (F_, E_, D_), (D_, F_, E_), (E_, F_, D_)]]
    return Q4('\\(%s%s=%s%s=%d\\) cm, \\(%s%s=%s%s=%d\\) cm, \\(%s%s=%s%s=%d\\) cm. Which statement is correct?' % (A, B, D_, E_, s[0], B, C, E_, F_, s[1], C, A, F_, D_, s[2]),
              '\\(%s%s=%s%s=%d\\) cm, \\(%s%s=%s%s=%d\\) cm, \\(%s%s=%s%s=%d\\) cm. Khẳng định nào đúng?' % (A, B, D_, E_, s[0], B, C, E_, F_, s[1], C, A, F_, D_, s[2]),
              good, bads, 'SSS: match the vertices so that equal sides correspond: \\(%s\\to %s, %s\\to %s, %s\\to %s\\).' % (A, D_, B, E_, C, F_),
              'c.c.c: ghép các đỉnh sao cho các cạnh bằng nhau tương ứng: \\(%s\\to %s, %s\\to %s, %s\\to %s\\).' % (A, D_, B, E_, C, F_))

def b13_kite(r, lv):
    A, B, C, Dd = PICK(r, ['ABCD', 'MNPQ', 'EFGH']); c = CG(lv); a = r.randint(25, 70)
    return Q4('Quadrilateral \\(%s%s%s%s\\) has \\(%s%s=%s%s\\) and \\(%s%s=%s%s\\). If \\(\\widehat{%s%s%s}=%s\\), then \\(\\widehat{%s%s%s}\\) equals' % (A, B, C, Dd, A, B, A, Dd, C, B, C, Dd, B, A, C, D(a), Dd, A, C),
              'Tứ giác \\(%s%s%s%s\\) có \\(%s%s=%s%s\\), \\(%s%s=%s%s\\). Nếu \\(\\widehat{%s%s%s}=%s\\) thì \\(\\widehat{%s%s%s}\\) bằng' % (A, B, C, Dd, A, B, A, Dd, C, B, C, Dd, B, A, C, D(a), Dd, A, C),
              D(a), [D(2 * a), D(180 - a), D(90 - a), D(a + 10)],
              '\\(\\triangle %s%s%s%s\\triangle %s%s%s\\) (SSS, common side \\(%s%s\\)), so the corresponding angles are equal.' % (A, B, C, '\\cong', A, Dd, C, A, C),
              '\\(\\triangle %s%s%s%s\\triangle %s%s%s\\) (c.c.c, cạnh chung \\(%s%s\\)) nên hai góc tương ứng bằng nhau.' % (A, B, C, c, A, Dd, C, A, C))

def b13_perim(r, lv):
    t1, t2 = r.sample(TRI, 2); c = CG(lv); s = [r.randint(4, 15) for _ in range(3)]
    if max(s) * 2 >= sum(s): raise AssertionError
    return Q4('\\(\\triangle %s%s\\triangle %s\\) and \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. The perimeter of \\(\\triangle %s\\) is' % (t1, c, t2, t2[0], t2[1], s[0], t2[1], t2[2], s[1], t2[2], t2[0], s[2], t1),
              '\\(\\triangle %s%s\\triangle %s\\) và \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Chu vi tam giác \\(%s\\) là' % (t1, c, t2, t2[0], t2[1], s[0], t2[1], t2[2], s[1], t2[2], t2[0], s[2], t1),
              '%d\\text{ cm}' % sum(s), ['%d\\text{ cm}' % x for x in [2 * sum(s), s[0] + s[1], sum(s) + 2, max(s) * 3]],
              'Congruent triangles have equal corresponding sides, so equal perimeters: \\(%d+%d+%d=%d\\) cm.' % (s[0], s[1], s[2], sum(s)), 'Hai tam giác bằng nhau có các cạnh tương ứng bằng nhau nên chu vi bằng nhau: \\(%d+%d+%d=%d\\) cm.' % (s[0], s[1], s[2], sum(s)))

def b13_bridge(r, lv):
    n = r.randint(3, 8) * 2
    ob = PICK(r, [('a bridge truss', 'giàn cầu'), ('a roof frame', 'khung mái'), ('a bicycle frame', 'khung xe đạp'), ('a crane arm', 'cần cẩu'), ('an electricity tower', 'cột điện cao thế')])
    return Q('Engineers build %s from many triangles instead of rectangles. Why?' % ob[0], 'Người ta làm %s từ nhiều hình tam giác thay vì hình chữ nhật. Vì sao?' % ob[1],
             tx('A triangle with fixed side lengths cannot change its shape (SSS).', 'Tam giác có ba cạnh cố định thì không thay đổi hình dạng (c.c.c).'),
             TT([('Triangles use more material.', 'Tam giác tốn nhiều vật liệu hơn.'), ('A rectangle with fixed sides cannot change its shape.', 'Hình chữ nhật có các cạnh cố định thì không thay đổi hình dạng.'), ('Triangles always have a right angle.', 'Tam giác luôn có một góc vuông.')]),
             'By SSS, three fixed sides determine exactly one triangle, so a triangular frame is rigid; a four-sided frame can be pushed into another shape.', 'Theo c.c.c, ba cạnh cố định xác định đúng một tam giác nên khung tam giác cứng; khung bốn cạnh có thể bị xô lệch.')

TF13 = [('Two congruent triangles have equal corresponding sides and equal corresponding angles.', 'Hai tam giác bằng nhau có các cạnh tương ứng bằng nhau và các góc tương ứng bằng nhau.', True),
        ('Two triangles with equal perimeters are congruent.', 'Hai tam giác có chu vi bằng nhau thì bằng nhau.', False),
        ('If three sides of one triangle equal three sides of another, the triangles are congruent.', 'Nếu ba cạnh của tam giác này bằng ba cạnh của tam giác kia thì hai tam giác đó bằng nhau.', True),
        ('Two triangles with three pairs of equal angles are always congruent.', 'Hai tam giác có ba cặp góc bằng nhau thì luôn bằng nhau.', False)]

def b13_tf_calc(r, lv):
    t1, t2 = r.sample(TRI, 2); c = CG(lv); ok = r.random() < .5
    st = '%s%s=%s%s' % (t1[0], t1[1], t2[0], t2[1]) if ok else '%s%s=%s%s' % (t1[0], t1[1], t2[1], t2[2])
    return dict(en='If \\(\\triangle %s%s\\triangle %s\\) then \\(%s\\).' % (t1, c, t2, st), vi='Nếu \\(\\triangle %s%s\\triangle %s\\) thì \\(%s\\).' % (t1, c, t2, st), ans=ok,
                ee='\\(%s%s=%s%s\\) (same positions).' % (t1[0], t1[1], t2[0], t2[1]), ev='\\(%s%s=%s%s\\) (cùng vị trí).' % (t1[0], t1[1], t2[0], t2[1]))

def b13_short(r, lv):
    q = b13_perim(r, lv); return dict(en=q['en'].replace('The perimeter of', 'Find the perimeter of').rstrip(' is') + ' (in cm).', vi=q['vi'].replace('Chu vi tam giác', 'Tính chu vi tam giác').replace(' là', '') + ' (theo cm).',
                                      key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

L13_GROUPS = [[('mcq', b13_corr), ('mcq', b13_find), ('mcq', b13_corr)], [('tf', TFQ(TF13)), ('tf', b13_tf_calc)], [('short', b13_short), ('short', sh(b13_kite))],
              [('mcq', b13_corr), ('mcq', b13_find), ('mcq', b13_perim)], [('mcq', b13_sss), ('mcq', b13_find), ('mcq', b13_sss)],
              [('mcq', b13_kite), ('mcq', b13_sss), ('mcq', b13_kite)], [('mcq', b13_bridge), ('mcq', b13_kite), ('mcq', b13_perim)]]

# =====================================================================================================
# BÀI 14. TRƯỜNG HỢP BẰNG NHAU THỨ HAI, THỨ BA
# =====================================================================================================
def case_name(k, lv):
    return {'SSS': ('SSS', 'c.c.c'), 'SAS': ('SAS', 'c.g.c'), 'ASA': ('ASA', 'g.c.g'), 'none': ('not enough to conclude', 'chưa đủ để kết luận')}[k]

def b14_which(r, lv):
    t1, t2 = r.sample(TRI, 2); A, B, C = t1; Dd, Ee, Ff = t2; k = PICK(r, ['SAS', 'ASA', 'SSS', 'none'])
    if k == 'SAS': info = '%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s},\\ %s%s=%s%s' % (A, B, Dd, Ee, B, Ee, B, C, Ee, Ff)
    elif k == 'ASA': info = '\\widehat{%s}=\\widehat{%s},\\ %s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s}' % (B, Ee, B, C, Ee, Ff, C, Ff)
    elif k == 'SSS': info = '%s%s=%s%s,\\ %s%s=%s%s,\\ %s%s=%s%s' % (A, B, Dd, Ee, B, C, Ee, Ff, C, A, Ff, Dd)
    else: info = '%s%s=%s%s,\\ %s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s}' % (A, B, Dd, Ee, A, C, Dd, Ff, C, Ff)
    opts = ['SSS', 'SAS', 'ASA', 'none']
    return Q('\\(\\triangle %s\\) and \\(\\triangle %s\\) have \\(%s\\). Which case shows they are congruent?' % (t1, t2, info), 'Hai tam giác \\(%s\\) và \\(%s\\) có \\(%s\\). Chúng bằng nhau theo trường hợp nào?' % (t1, t2, info),
             tx(*case_name(k, lv)), [tx(*case_name(o, lv)) for o in opts if o != k],
             'SAS needs the angle between the two sides; ASA needs the side between the two angles.', 'c.g.c cần góc xen giữa hai cạnh; g.c.g cần cạnh xen giữa hai góc.')

def b14_missing(r, lv):
    t1, t2 = r.sample(TRI, 2); A, B, C = t1; Dd, Ee, Ff = t2; k = PICK(r, ['SAS', 'ASA'])
    if k == 'SAS':
        info = '%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s}' % (A, B, Dd, Ee, B, Ee); good = '%s%s=%s%s' % (B, C, Ee, Ff); bads = ['%s%s=%s%s' % (A, C, Dd, Ff), '\\widehat{%s}=\\widehat{%s}' % (A, Dd), '\\widehat{%s}=\\widehat{%s}' % (C, Ff)]
    else:
        info = '\\widehat{%s}=\\widehat{%s},\\ %s%s=%s%s' % (B, Ee, B, C, Ee, Ff); good = '\\widehat{%s}=\\widehat{%s}' % (C, Ff); bads = ['\\widehat{%s}=\\widehat{%s}' % (A, Dd), '%s%s=%s%s' % (A, B, Dd, Ee), '%s%s=%s%s' % (A, C, Dd, Ff)]
    return Q4('\\(\\triangle %s\\) and \\(\\triangle %s\\) have \\(%s\\). Which extra condition proves \\(\\triangle %s%s\\triangle %s\\) by %s?' % (t1, t2, info, t1, CG(lv), t2, case_name(k, lv)[0]),
              'Hai tam giác \\(%s\\) và \\(%s\\) có \\(%s\\). Cần thêm điều kiện nào để \\(\\triangle %s%s\\triangle %s\\) theo trường hợp %s?' % (t1, t2, info, t1, CG(lv), t2, case_name(k, lv)[1]),
              good, bads, 'SAS: the angle must be between the two sides. ASA: the side must be between the two angles.', 'c.g.c: góc phải xen giữa hai cạnh. g.c.g: cạnh phải xen giữa hai góc.')

def b14_mid(r, lv):
    d = r.randint(3, 15); O = PICK(r, ['O', 'I', 'M'])
    return Q4('Segments \\(AB\\) and \\(CD\\) cut each other at their common midpoint \\(%s\\). If \\(AC=%d\\) cm, then \\(BD\\) equals' % (O, d), 'Hai đoạn thẳng \\(AB\\) và \\(CD\\) cắt nhau tại trung điểm \\(%s\\) của mỗi đoạn. Nếu \\(AC=%d\\) cm thì \\(BD\\) bằng' % (O, d),
              '%d\\text{ cm}' % d, ['%d\\text{ cm}' % x for x in [2 * d, d + 2, max(1, d - 2), d * 3]],
              '\\(\\triangle %sAC%s\\triangle %sBD\\) (SAS: \\(%sA=%sB\\), vertical angles, \\(%sC=%sD\\)), so \\(BD=AC\\).' % (O, '\\cong', O, O, O, O, O),
              '\\(\\triangle %sAC%s\\triangle %sBD\\) (c.g.c: \\(%sA=%sB\\), hai góc đối đỉnh, \\(%sC=%sD\\)) nên \\(BD=AC\\).' % (O, CG(lv), O, O, O, O, O))

def b14_pond(r, lv):
    d = r.randint(25, 90)
    return Q4('To measure the width \\(AB\\) of a pond, Nam marks \\(O\\) outside the pond, extends \\(AO\\) to \\(C\\) with \\(OC=OA\\) and \\(BO\\) to \\(D\\) with \\(OD=OB\\). He measures \\(CD=%d\\) m. Then \\(AB\\) equals' % d,
              'Để đo khoảng cách \\(AB\\) qua một cái ao, bạn Nam chọn điểm \\(O\\) bên ngoài ao, kéo dài \\(AO\\) đến \\(C\\) sao cho \\(OC=OA\\), kéo dài \\(BO\\) đến \\(D\\) sao cho \\(OD=OB\\). Bạn đo được \\(CD=%d\\) m. Khi đó \\(AB\\) bằng' % d,
              '%d\\text{ m}' % d, ['%d\\text{ m}' % x for x in [2 * d, d // 2, d + 10]],
              '\\(\\triangle OAB\\cong\\triangle OCD\\) (SAS, vertical angles at \\(O\\)), so \\(AB=CD\\).', '\\(\\triangle OAB=\\triangle OCD\\) (c.g.c, hai góc đối đỉnh tại \\(O\\)) nên \\(AB=CD\\).')

def b14_bis(r, lv):
    a = r.randint(15, 40); d = r.randint(3, 12)
    return Q4('\\(Ot\\) is the bisector of \\(\\widehat{xOy}\\). \\(A\\in Ox\\), \\(B\\in Oy\\) with \\(OA=OB\\); \\(M\\in Ot\\) and \\(MA=%d\\) cm. Find \\(MB\\).' % d,
              '\\(Ot\\) là tia phân giác của \\(\\widehat{xOy}\\). Lấy \\(A\\in Ox\\), \\(B\\in Oy\\) sao cho \\(OA=OB\\); \\(M\\in Ot\\) và \\(MA=%d\\) cm. Tính \\(MB\\).' % d,
              '%d\\text{ cm}' % d, ['%d\\text{ cm}' % x for x in [2 * d, d + 1, max(1, d - 1)]],
              '\\(\\triangle OAM\\cong\\triangle OBM\\) (SAS: \\(OA=OB\\), \\(\\widehat{AOM}=\\widehat{BOM}\\), common side \\(OM\\)), so \\(MB=MA\\).', '\\(\\triangle OAM=\\triangle OBM\\) (c.g.c: \\(OA=OB\\), \\(\\widehat{AOM}=\\widehat{BOM}\\), cạnh chung \\(OM\\)) nên \\(MB=MA\\).')

TF14 = [('Two triangles with two pairs of equal sides and equal included angles are congruent.', 'Hai tam giác có hai cạnh và góc xen giữa tương ứng bằng nhau thì bằng nhau.', True),
        ('Two triangles with two pairs of equal sides and one pair of equal angles are always congruent.', 'Hai tam giác có hai cặp cạnh và một cặp góc bằng nhau thì luôn bằng nhau.', False),
        ('In the ASA case, the side must lie between the two angles.', 'Trong trường hợp g.c.g, cạnh phải xen giữa hai góc.', True),
        ('Two triangles with three pairs of equal angles are congruent.', 'Hai tam giác có ba cặp góc bằng nhau thì bằng nhau.', False)]

def b14_short(r, lv):
    q = b14_pond(r, lv); return dict(en=q['en'].replace('Then \\(AB\\) equals', 'Find \\(AB\\) (in m).'), vi=q['vi'].replace('Khi đó \\(AB\\) bằng', 'Tính \\(AB\\) (theo m).'), key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

def b14_short2(r, lv):
    q = b14_mid(r, lv); return dict(en=q['en'].replace('then \\(BD\\) equals', 'find \\(BD\\) (in cm).'), vi=q['vi'].replace('thì \\(BD\\) bằng', 'tính \\(BD\\) (theo cm).'), key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

def b14_tf_calc(r, lv):
    t1, t2 = r.sample(TRI, 2); A, B, C = t1; Dd, Ee, Ff = t2; ok = r.random() < .5
    info = ('%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s},\\ %s%s=%s%s' % (A, B, Dd, Ee, B, Ee, B, C, Ee, Ff)) if ok else ('%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s},\\ %s%s=%s%s' % (A, B, Dd, Ee, A, Dd, B, C, Ee, Ff))
    return dict(en='If \\(%s\\) then \\(\\triangle %s%s\\triangle %s\\) (SAS).' % (info, t1, CG(lv), t2), vi='Nếu \\(%s\\) thì \\(\\triangle %s%s\\triangle %s\\) (c.g.c).' % (info, t1, CG(lv), t2), ans=ok,
                ee='SAS needs the angle between the two given sides.', ev='c.g.c cần góc xen giữa hai cạnh đã cho.')

L14_GROUPS = [[('mcq', b14_which), ('mcq', b14_missing), ('mcq', b14_which)], [('tf', TFQ(TF14)), ('tf', b14_tf_calc)], [('short', b14_short), ('short', b14_short2)],
              [('mcq', b14_which), ('mcq', b14_missing), ('mcq', b14_which)], [('mcq', b14_missing), ('mcq', b14_mid), ('mcq', b14_which)],
              [('mcq', b14_bis), ('mcq', b14_mid), ('mcq', b14_bis)], [('mcq', b14_pond), ('mcq', b14_bis), ('mcq', b14_pond)]]

# =====================================================================================================
# BÀI 15. CÁC TRƯỜNG HỢP BẰNG NHAU CỦA TAM GIÁC VUÔNG
# =====================================================================================================
RC = {'LL': ('two legs (LL)', 'hai cạnh góc vuông'), 'LA': ('a leg and an adjacent acute angle (LA)', 'cạnh góc vuông – góc nhọn kề'),
      'HA': ('the hypotenuse and an acute angle (HA)', 'cạnh huyền – góc nhọn'), 'HL': ('the hypotenuse and a leg (HL)', 'cạnh huyền – cạnh góc vuông')}

def b15_case(r, lv):
    t1, t2 = r.sample(TRI, 2); A, B, C = t1; Dd, Ee, Ff = t2; k = PICK(r, list(RC))
    info = {'LL': '%s%s=%s%s,\\ %s%s=%s%s' % (A, B, Dd, Ee, A, C, Dd, Ff), 'LA': '%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s}' % (A, B, Dd, Ee, B, Ee),
            'HA': '%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s}' % (B, C, Ee, Ff, B, Ee), 'HL': '%s%s=%s%s,\\ %s%s=%s%s' % (B, C, Ee, Ff, A, B, Dd, Ee)}[k]
    return Q('\\(\\triangle %s\\) is right-angled at \\(%s\\), \\(\\triangle %s\\) is right-angled at \\(%s\\), and \\(%s\\). They are congruent by' % (t1, A, t2, Dd, info),
             'Tam giác \\(%s\\) vuông tại \\(%s\\), tam giác \\(%s\\) vuông tại \\(%s\\), có \\(%s\\). Hai tam giác bằng nhau theo trường hợp' % (t1, A, t2, Dd, info),
             tx(*RC[k]), [tx(*RC[o]) for o in RC if o != k], 'The hypotenuse is opposite the right angle (here \\(%s%s\\) and \\(%s%s\\)).' % (B, C, Ee, Ff), 'Cạnh huyền là cạnh đối diện góc vuông (ở đây là \\(%s%s\\) và \\(%s%s\\)).' % (B, C, Ee, Ff))

def b15_missing(r, lv):
    t1, t2 = r.sample(TRI, 2); A, B, C = t1; Dd, Ee, Ff = t2
    good = '%s%s=%s%s' % (A, B, Dd, Ee)
    return Q4('\\(\\triangle %s\\) is right-angled at \\(%s\\), \\(\\triangle %s\\) at \\(%s\\), and \\(%s%s=%s%s\\). Which extra condition gives congruence by the hypotenuse–leg case?' % (t1, A, t2, Dd, B, C, Ee, Ff),
              'Tam giác \\(%s\\) vuông tại \\(%s\\), tam giác \\(%s\\) vuông tại \\(%s\\), \\(%s%s=%s%s\\). Cần thêm điều kiện nào để hai tam giác bằng nhau theo trường hợp cạnh huyền – cạnh góc vuông?' % (t1, A, t2, Dd, B, C, Ee, Ff),
              good, ['\\widehat{%s}=\\widehat{%s}' % (A, Dd), '%s%s=%s%s' % (B, C, Dd, Ff), '%s%s=%s%s' % (A, B, Ee, Ff)],
              'HL: equal hypotenuses \\(%s%s=%s%s\\) and a pair of equal legs.' % (B, C, Ee, Ff), 'Cạnh huyền \\(%s%s=%s%s\\) và một cặp cạnh góc vuông bằng nhau.' % (B, C, Ee, Ff))

def b15_iso(r, lv):
    t, A, B, C = tri(r); BC = r.randint(3, 13) * 2; H = PICK(r, ['H', 'K', 'I'])
    if H in t: raise AssertionError
    return Q4('\\(\\triangle %s\\) has \\(%s%s=%s%s\\); \\(%s%s\\perp %s%s\\) at \\(%s\\), and \\(%s%s=%d\\) cm. Find \\(%s%s\\).' % (t, A, B, A, C, A, H, B, C, H, B, C, BC, H, B),
              'Tam giác \\(%s\\) có \\(%s%s=%s%s\\); kẻ \\(%s%s\\perp %s%s\\) tại \\(%s\\), \\(%s%s=%d\\) cm. Tính \\(%s%s\\).' % (t, A, B, A, C, A, H, B, C, H, B, C, BC, H, B),
              '%d\\text{ cm}' % (BC // 2), ['%d\\text{ cm}' % x for x in [BC, BC // 2 + 1, BC * 2, BC // 4 if BC % 4 == 0 else BC // 2 + 2]],
              '\\(\\triangle %s%s%s\\cong\\triangle %s%s%s\\) (HL: common leg \\(%s%s\\), \\(%s%s=%s%s\\)), so \\(%s%s=%s%s=%d\\) cm.' % (A, H, B, A, H, C, A, H, A, B, A, C, H, B, H, C, BC // 2),
              '\\(\\triangle %s%s%s=\\triangle %s%s%s\\) (cạnh huyền – cạnh góc vuông: \\(%s%s\\) chung, \\(%s%s=%s%s\\)) nên \\(%s%s=%s%s=%d\\) cm.' % (A, H, B, A, H, C, A, H, A, B, A, C, H, B, H, C, BC // 2))

def b15_ladder(r, lv):
    d = F(r.randint(10, 25), 10); h = F(r.randint(30, 60), 10); L = r.randint(4, 7)
    if h >= L: raise AssertionError
    return Q4(E('Two ladders of the same length lean against a vertical wall. Their feet are both %(d)s m from the wall. The top of the first ladder is %(h)s m high. How high is the top of the second ladder?', d=d, h=h),
              V('Hai chiếc thang dài bằng nhau cùng dựa vào một bức tường thẳng đứng. Chân hai thang đều cách tường %(d)s m. Đầu thang thứ nhất cao %(h)s m. Đầu thang thứ hai cao bao nhiêu?', d=d, h=h),
              vn(h) + '\\text{ m}', [vn(x) + '\\text{ m}' for x in [d, h + d, h - d, h * 2]],
              'The two right triangles are congruent (HL: equal hypotenuses, equal legs on the ground), so the heights are equal.', 'Hai tam giác vuông bằng nhau (cạnh huyền – cạnh góc vuông) nên hai chiều cao bằng nhau.')

def b15_bisdist(r, lv):
    d = r.randint(2, 9); O = PICK(r, ['O', 'I'])
    return Q4('\\(M\\) lies on the bisector \\(%st\\) of \\(\\widehat{x%sy}\\). \\(MA\\perp %sx\\), \\(MB\\perp %sy\\) (\\(A\\in %sx\\), \\(B\\in %sy\\)), \\(MA=%d\\) cm. Find \\(MB\\).' % (O, O, O, O, O, O, d),
              '\\(M\\) nằm trên tia phân giác \\(%st\\) của \\(\\widehat{x%sy}\\). Kẻ \\(MA\\perp %sx\\), \\(MB\\perp %sy\\) (\\(A\\in %sx\\), \\(B\\in %sy\\)), \\(MA=%d\\) cm. Tính \\(MB\\).' % (O, O, O, O, O, O, d),
              '%d\\text{ cm}' % d, ['%d\\text{ cm}' % x for x in [2 * d, d + 1, d + 2]],
              '\\(\\triangle %sAM\\cong\\triangle %sBM\\) (HA: common hypotenuse \\(%sM\\), equal acute angles), so \\(MB=MA\\).' % (O, O, O), '\\(\\triangle %sAM=\\triangle %sBM\\) (cạnh huyền – góc nhọn) nên \\(MB=MA\\).' % (O, O))

TF15 = [('Two right triangles with equal hypotenuses and a pair of equal legs are congruent.', 'Hai tam giác vuông có cạnh huyền và một cạnh góc vuông tương ứng bằng nhau thì bằng nhau.', True),
        ('Two right triangles with a pair of equal acute angles are always congruent.', 'Hai tam giác vuông có một cặp góc nhọn bằng nhau thì luôn bằng nhau.', False),
        ('The hypotenuse is the side opposite the right angle.', 'Cạnh huyền là cạnh đối diện với góc vuông.', True),
        ('Two right triangles with two pairs of equal legs are congruent.', 'Hai tam giác vuông có hai cạnh góc vuông tương ứng bằng nhau thì bằng nhau.', True),
        ('Two right triangles with equal hypotenuses are congruent.', 'Hai tam giác vuông có cạnh huyền bằng nhau thì bằng nhau.', False)]

def b15_short(r, lv):
    q = b15_iso(r, lv); return dict(en=q['en'].replace('cm. Find', 'cm. Find').rstrip('.') + ' (in cm).', vi=q['vi'].rstrip('.') + ' (theo cm).', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

def b15_short2(r, lv):
    q = b15_bisdist(r, lv); return dict(en=q['en'].rstrip('.') + ' (in cm).', vi=q['vi'].rstrip('.') + ' (theo cm).', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

def b15_tf_calc(r, lv):
    t1, t2 = r.sample(TRI, 2); A, B, C = t1; Dd, Ee, Ff = t2; ok = r.random() < .5
    info = '%s%s=%s%s,\\ %s%s=%s%s' % (B, C, Ee, Ff, A, B, Dd, Ee) if ok else '%s%s=%s%s,\\ \\widehat{%s}=\\widehat{%s}' % (A, B, Dd, Ee, A, Dd)
    return dict(en='Right triangles \\(%s\\) (right angle at \\(%s\\)) and \\(%s\\) (right angle at \\(%s\\)) with \\(%s\\) are congruent.' % (t1, A, t2, Dd, info),
                vi='Hai tam giác \\(%s\\) vuông tại \\(%s\\) và \\(%s\\) vuông tại \\(%s\\) có \\(%s\\) thì bằng nhau.' % (t1, A, t2, Dd, info), ans=ok,
                ee='HL works; one leg and the right angle are not enough.', ev='Cạnh huyền – cạnh góc vuông thì đủ; một cạnh và góc vuông thì chưa đủ.')

L15_GROUPS = [[('mcq', b15_case), ('mcq', b15_missing), ('mcq', b15_case)], [('tf', TFQ(TF15)), ('tf', b15_tf_calc)], [('short', b15_short), ('short', b15_short2)],
              [('mcq', b15_case), ('mcq', b15_missing), ('mcq', b15_case)], [('mcq', b15_iso), ('mcq', b15_case), ('mcq', b15_iso)],
              [('mcq', b15_bisdist), ('mcq', b15_iso), ('mcq', b15_missing)], [('mcq', b15_ladder), ('mcq', b15_bisdist), ('mcq', b15_ladder)]]

# =====================================================================================================
# BÀI 16. TAM GIÁC CÂN. ĐƯỜNG TRUNG TRỰC CỦA ĐOẠN THẲNG
# =====================================================================================================
def b16_base(r, lv):
    t, A, B, C = tri(r); a = PICK(r, [x for x in range(20, 161, 2) if x != 60])
    return Q4('\\(\\triangle %s\\) is isosceles at \\(%s\\) and \\(\\widehat{%s}=%s\\). Find \\(\\widehat{%s}\\).' % (t, A, A, D(a), B), 'Tam giác \\(%s\\) cân tại \\(%s\\), \\(\\widehat{%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (t, A, A, D(a), B),
              D((180 - a) // 2), [D(a), D(180 - a), D((180 - a) // 2 + 10), D(180 - 2 * a) if 0 < 180 - 2 * a != (180 - a) // 2 else D((180 - a) // 2 - 5)],
              'Base angles are equal: \\((180^\\circ-%s):2=%s\\).' % (D(a), D((180 - a) // 2)), 'Hai góc ở đáy bằng nhau: \\((180^\\circ-%s):2=%s\\).' % (D(a), D((180 - a) // 2)))

def b16_apex(r, lv):
    t, A, B, C = tri(r); b = PICK(r, [x for x in range(20, 89) if x != 60])
    return Q4('\\(\\triangle %s\\) is isosceles at \\(%s\\) and \\(\\widehat{%s}=%s\\). Find \\(\\widehat{%s}\\).' % (t, A, C, D(b), A), 'Tam giác \\(%s\\) cân tại \\(%s\\), \\(\\widehat{%s}=%s\\). Tính \\(\\widehat{%s}\\).' % (t, A, C, D(b), A),
              D(180 - 2 * b), [D(b), D(180 - b), D(90 - b) if 90 - b != 180 - 2 * b else D(185 - 2 * b), D(190 - 2 * b)],
              '\\(\\widehat{%s}=\\widehat{%s}=%s\\), so \\(\\widehat{%s}=180^\\circ-2\\cdot %s=%s\\).' % (B, C, D(b), A, D(b), D(180 - 2 * b)), '\\(\\widehat{%s}=\\widehat{%s}=%s\\) nên \\(\\widehat{%s}=180^\\circ-2\\cdot %s=%s\\).' % (B, C, D(b), A, D(b), D(180 - 2 * b)))

def b16_kind(r, lv):
    t, A, B, C = tri(r); k = PICK(r, ['iso', 'eq', 'scal', 'right_iso'])
    if k == 'iso': a = PICK(r, [x for x in range(30, 80) if x != 60 and x != 45]); b = a
    elif k == 'eq': a = b = 60
    elif k == 'right_iso': a, b = 45, 45
    else:
        a, b = r.sample([x for x in range(30, 80)], 2)
        if 180 - a - b in (a, b) or 90 in (a, b, 180 - a - b): raise AssertionError
    lab = {'iso': ('an isosceles triangle (not equilateral)', 'tam giác cân (không đều)'), 'eq': ('an equilateral triangle', 'tam giác đều'), 'scal': ('a scalene triangle', 'tam giác không cân'), 'right_iso': ('a right isosceles triangle', 'tam giác vuông cân')}
    return Q('\\(\\triangle %s\\) has \\(\\widehat{%s}=%s\\) and \\(\\widehat{%s}=%s\\). It is' % (t, B, D(a), C, D(b)), 'Tam giác \\(%s\\) có \\(\\widehat{%s}=%s\\), \\(\\widehat{%s}=%s\\). Tam giác đó là' % (t, B, D(a), C, D(b)),
             tx(*lab[k]), [tx(*lab[o]) for o in lab if o != k], 'A triangle with two equal angles is isosceles; three \\(60^\\circ\\) angles: equilateral. Third angle \\(%s\\).' % D(180 - a - b),
             'Tam giác có hai góc bằng nhau là tam giác cân; ba góc \\(60^\\circ\\): tam giác đều. Góc thứ ba \\(%s\\).' % D(180 - a - b))

def b16_bis(r, lv):
    d = r.randint(3, 15); P_ = PICK(r, ['M', 'N', 'K'])
    return Q4('Point \\(%s\\) lies on the perpendicular bisector of segment \\(AB\\) and \\(%sA=%d\\) cm. Then \\(%sB\\) equals' % (P_, P_, d, P_), 'Điểm \\(%s\\) nằm trên đường trung trực của đoạn thẳng \\(AB\\), \\(%sA=%d\\) cm. Khi đó \\(%sB\\) bằng' % (P_, P_, d, P_),
              '%d\\text{ cm}' % d, ['%d\\text{ cm}' % x for x in [2 * d, d + 1, max(1, d // 2) if d // 2 != d else d + 2]],
              'Points on the perpendicular bisector are equidistant from \\(A\\) and \\(B\\).', 'Điểm nằm trên đường trung trực của đoạn thẳng thì cách đều hai đầu mút.')

def b16_mid(r, lv):
    AB = r.randint(3, 12) * 2; I = PICK(r, ['I', 'H', 'O'])
    return Q4('Line \\(d\\) is the perpendicular bisector of \\(AB\\) and cuts \\(AB\\) at \\(%s\\). If \\(AB=%d\\) cm, then \\(%sA\\) equals' % (I, AB, I), 'Đường thẳng \\(d\\) là đường trung trực của đoạn \\(AB\\), cắt \\(AB\\) tại \\(%s\\). Nếu \\(AB=%d\\) cm thì \\(%sA\\) bằng' % (I, AB, I),
              '%d\\text{ cm}' % (AB // 2), ['%d\\text{ cm}' % x for x in [AB, AB * 2, AB // 2 + 1]],
              'The perpendicular bisector passes through the midpoint \\(%s\\): \\(%sA=AB:2\\).' % (I, I), 'Đường trung trực đi qua trung điểm \\(%s\\): \\(%sA=AB:2\\).' % (I, I))

def b16_perim(r, lv):
    t, A, B, C = tri(r); leg = r.randint(5, 15); base = r.randint(3, 2 * leg - 1)
    return Q4('\\(\\triangle %s\\) is isosceles at \\(%s\\) with \\(%s%s=%d\\) cm and \\(%s%s=%d\\) cm. Its perimeter is' % (t, A, A, B, leg, B, C, base), 'Tam giác \\(%s\\) cân tại \\(%s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Chu vi tam giác là' % (t, A, A, B, leg, B, C, base),
              '%d\\text{ cm}' % (2 * leg + base), ['%d\\text{ cm}' % x for x in [leg + base, leg + 2 * base, 3 * leg, 2 * leg + base + 2] if x != 2 * leg + base],
              '\\(%s%s=%s%s=%d\\) cm, perimeter \\(=2\\cdot %d+%d=%d\\) cm.' % (A, C, A, B, leg, leg, base, 2 * leg + base), '\\(%s%s=%s%s=%d\\) cm, chu vi \\(=2\\cdot %d+%d=%d\\) cm.' % (A, C, A, B, leg, leg, base, 2 * leg + base))

def b16_well(r, lv):
    ob = PICK(r, [('a water tank equidistant from two houses \\(A\\) and \\(B\\)', 'một bể nước cách đều hai nhà \\(A\\) và \\(B\\)'), ('a lamp post equidistant from two gates \\(A\\) and \\(B\\)', 'một cột đèn cách đều hai cổng \\(A\\) và \\(B\\)'),
                  ('a bus stop equidistant from two schools \\(A\\) and \\(B\\)', 'một trạm xe buýt cách đều hai trường \\(A\\) và \\(B\\)'), ('a tree equidistant from two benches \\(A\\) and \\(B\\)', 'một cây xanh cách đều hai ghế đá \\(A\\) và \\(B\\)')])
    road = PICK(r, [('', ''), (' on a straight road', ' trên một con đường thẳng')])
    return Q(('On a straight road, where' if road[0] else 'Where') + ' should we place %s?' % ob[0], ('Trên một con đường thẳng, cần' if road[0] else 'Cần') + ' đặt %s ở đâu?' % ob[1],
             tx('On the perpendicular bisector of \\(AB\\)' + (' (where it meets the road)' if road[0] else ''), 'Trên đường trung trực của \\(AB\\)' + (' (giao với con đường)' if road[0] else '')),
             TT([('At \\(A\\)', 'Tại \\(A\\)'), ('On the line \\(AB\\), outside the segment', 'Trên đường thẳng \\(AB\\), ngoài đoạn \\(AB\\)'), ('On the bisector of an angle at \\(A\\)', 'Trên tia phân giác của một góc tại \\(A\\)')]),
             'The points equidistant from \\(A\\) and \\(B\\) are exactly the points of the perpendicular bisector of \\(AB\\).', 'Tập hợp các điểm cách đều \\(A\\) và \\(B\\) là đường trung trực của \\(AB\\).')

TF16 = [('In an isosceles triangle, the two base angles are equal.', 'Trong tam giác cân, hai góc ở đáy bằng nhau.', True), ('A triangle with two equal angles is isosceles.', 'Tam giác có hai góc bằng nhau là tam giác cân.', True),
        ('Each angle of an equilateral triangle is \\(60^\\circ\\).', 'Mỗi góc của tam giác đều bằng \\(60^\\circ\\).', True), ('The vertex angle of an isosceles triangle is always acute.', 'Góc ở đỉnh của tam giác cân luôn là góc nhọn.', False),
        ('A point equidistant from \\(A\\) and \\(B\\) lies on the perpendicular bisector of \\(AB\\).', 'Điểm cách đều hai đầu đoạn thẳng \\(AB\\) thì nằm trên đường trung trực của \\(AB\\).', True),
        ('The perpendicular bisector of a segment passes through one of its endpoints.', 'Đường trung trực của đoạn thẳng đi qua một đầu mút của đoạn thẳng đó.', False)]

def b16_tf_calc(r, lv):
    a = PICK(r, [x for x in range(20, 161, 4)]); ok = r.random() < .5; c = (180 - a) // 2 if ok else 180 - a
    if c == (180 - a) // 2 and not ok: raise AssertionError
    return dict(en='If an isosceles triangle has vertex angle \\(%s\\), each base angle is \\(%s\\).' % (D(a), D(c)), vi='Nếu tam giác cân có góc ở đỉnh bằng \\(%s\\) thì mỗi góc ở đáy bằng \\(%s\\).' % (D(a), D(c)), ans=ok,
                ee='\\((180^\\circ-%s):2=%s\\).' % (D(a), D((180 - a) // 2)), ev='\\((180^\\circ-%s):2=%s\\).' % (D(a), D((180 - a) // 2)))

L16_GROUPS = [[('mcq', b16_base), ('mcq', b16_bis), ('mcq', b16_kind)], [('tf', TFQ(TF16)), ('tf', b16_tf_calc)], [('short', sh(b16_base)), ('short', sh(b16_apex))],
              [('mcq', b16_base), ('mcq', b16_mid), ('mcq', b16_kind)], [('mcq', b16_apex), ('mcq', b16_perim), ('mcq', b16_base)],
              [('mcq', b16_kind), ('mcq', b16_apex), ('mcq', b16_perim)], [('mcq', b16_well), ('mcq', b16_bis), ('mcq', b16_well)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
