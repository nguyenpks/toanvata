# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương IX. Quan hệ giữa các yếu tố trong một tam giác (Bài 31–35).
Bám theo TLTA Toán 7 (2026), Lesson 31–35 và SGK KNTT 7. Không dùng định lí Pythagore (học ở lớp 8)."""
from fractions import Fraction as F
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g7 import NAMES, Q4, _en_dot, FR
from sp_g7b import D, TFQ

TRI = ['ABC', 'MNP', 'DEF', 'PQR', 'HIK', 'XYZ', 'EFG', 'IJK']
TRI2 = ['ABC', 'PQR', 'XYZ', 'UVW', 'DEF', 'BCD']   # bài 34–35: tránh trùng tên G, I, O, H, M, N
def W(v): return '\\widehat{%s}' % v
def opp(t, v):
    """Cạnh đối diện đỉnh v của tam giác t."""
    a = [c for c in t if c != v]; return a[0] + a[1]
def L(x): return vn(x) if not isinstance(x, int) else str(x)
def tri_ok(a, b, c): return a + b > c and a + c > b and b + c > a

# =====================================================================================================
# BÀI 31. QUAN HỆ GIỮA GÓC VÀ CẠNH ĐỐI DIỆN TRONG MỘT TAM GIÁC
# =====================================================================================================
def b31_opp(r, lv):
    t = PICK(r, TRI); v = PICK(r, list(t)); k = PICK(r, ['side', 'angle'])
    if k == 'side':
        good = opp(t, v); bads = [x + y for x, y in [(t[0], t[1]), (t[1], t[2]), (t[0], t[2])] if x + y != good] + [tx('It cannot be decided', 'Không xác định được')]
        return Q4('In triangle \\(%s\\), which side is opposite the angle \\(%s\\)?' % (t, W(v)), 'Trong tam giác \\(%s\\), cạnh nào đối diện với góc \\(%s\\)?' % (t, W(v)), good, bads[:3],
                  'The opposite side does not contain the vertex \\(%s\\): it is \\(%s\\).' % (v, good), 'Cạnh đối diện không chứa đỉnh \\(%s\\): đó là \\(%s\\).' % (v, good))
    s = opp(t, v)
    return Q4('In triangle \\(%s\\), which angle is opposite the side \\(%s\\)?' % (t, s), 'Trong tam giác \\(%s\\), góc nào đối diện với cạnh \\(%s\\)?' % (t, s), W(v), [W(x) for x in t if x != v] + [tx('No angle is opposite \\(%s\\)' % s, 'Không có góc nào đối diện \\(%s\\)' % s)],
              'The angle at the vertex not on \\(%s\\): \\(%s\\).' % (s, W(v)), 'Góc ở đỉnh không thuộc cạnh \\(%s\\): \\(%s\\).' % (s, W(v)))

def _sides(r):
    while True:
        a, b, c = r.sample(range(3, 15), 3)
        if tri_ok(a, b, c): return [a, b, c]

def b31_order_angles(r, lv):
    t = PICK(r, TRI); s = _sides(r); sides = {opp(t, v): x for v, x in zip(t, s)}
    order = sorted(t, key=lambda v: sides[opp(t, v)]); k = PICK(r, ['asc', 'desc'])
    if k == 'desc': order = order[::-1]
    sym = '\\lt ' if k == 'asc' else '\\gt '
    f = lambda o: sym.join(W(v) for v in o)
    wrong = [order[::-1], [order[1], order[0], order[2]], [order[0], order[2], order[1]]]
    return Q4('Triangle \\(%s\\) has %s. Which ordering of the angles is correct?' % (t, ', '.join('\\(%s=%d\\) cm' % (o, x) for o, x in sides.items())),
              'Tam giác \\(%s\\) có %s. Thứ tự nào của các góc là đúng?' % (t, ', '.join('\\(%s=%d\\) cm' % (o, x) for o, x in sides.items())),
              f(order), [f(w) for w in wrong], 'The larger side is opposite the larger angle.', 'Đối diện với cạnh lớn hơn là góc lớn hơn.')

def b31_order_sides(r, lv):
    t = PICK(r, TRI)
    while True:
        a, b = r.randint(25, 95), r.randint(25, 95); c = 180 - a - b
        if c > 10 and len({a, b, c}) == 3: break
    A = dict(zip(t, [a, b, c])); order = sorted(t, key=lambda v: A[v])
    f = lambda o: '\\lt '.join(opp(t, v) for v in o)
    wrong = [order[::-1], [order[1], order[0], order[2]], [order[0], order[2], order[1]]]
    return Q4('In triangle \\(%s\\), \\(%s=%s\\) and \\(%s=%s\\). Order the sides from shortest to longest.' % (t, W(t[0]), D(a), W(t[1]), D(b)),
              'Tam giác \\(%s\\) có \\(%s=%s\\), \\(%s=%s\\). Sắp xếp các cạnh theo thứ tự từ nhỏ đến lớn.' % (t, W(t[0]), D(a), W(t[1]), D(b)),
              f(order), [f(w) for w in wrong], '\\(%s=180^\\circ-%s-%s=%s\\); the larger angle is opposite the larger side.' % (W(t[2]), D(a), D(b), D(c)),
              '\\(%s=180^\\circ-%s-%s=%s\\); đối diện với góc lớn hơn là cạnh lớn hơn.' % (W(t[2]), D(a), D(b), D(c)))

def b31_largest(r, lv):
    t = PICK(r, TRI); v = PICK(r, list(t)); k = PICK(r, ['right', 'obtuse']); a = 90 if k == 'right' else r.randint(95, 150)
    good = opp(t, v)
    return Q4('Triangle \\(%s\\) has \\(%s=%s\\). Which side is the longest?' % (t, W(v), D(a)), 'Tam giác \\(%s\\) có \\(%s=%s\\). Cạnh nào lớn nhất?' % (t, W(v), D(a)),
              good, [x + y for x, y in [(t[0], t[1]), (t[1], t[2]), (t[0], t[2])] if x + y != good] + [tx('It cannot be decided', 'Không xác định được')],
              '%s angle is the largest angle of the triangle, so the opposite side \\(%s\\) is the longest.' % ('A right' if k == 'right' else 'An obtuse', good),
              'Góc %s là góc lớn nhất của tam giác nên cạnh đối diện \\(%s\\) lớn nhất.' % ('vuông' if k == 'right' else 'tù', good))

def b31_compare(r, lv):
    t = PICK(r, TRI); x, y, z = t; k = PICK(r, ['lt', 'gt'])
    # cho x y < x z  => góc đối diện xy là z, đối diện xz là y
    s1, s2 = x + y, x + z
    good = '%s%s%s' % (W(z), '\\lt ' if k == 'lt' else '\\gt ', W(y))
    bads = ['%s%s%s' % (W(z), '\\gt ' if k == 'lt' else '\\lt ', W(y)), '%s=%s' % (W(z), W(y)), '%s%s%s' % (W(x), '\\lt ' if k == 'lt' else '\\gt ', W(y))]
    return Q4('Triangle \\(%s\\) satisfies \\(%s%s%s\\). Compare \\(%s\\) and \\(%s\\).' % (t, s1, '\\lt ' if k == 'lt' else '\\gt ', s2, W(z), W(y)),
              'Tam giác \\(%s\\) có \\(%s%s%s\\). So sánh \\(%s\\) và \\(%s\\).' % (t, s1, '\\lt ' if k == 'lt' else '\\gt ', s2, W(z), W(y)), good, bads,
              '\\(%s\\) is opposite \\(%s\\) and \\(%s\\) is opposite \\(%s\\).' % (s1, W(z), s2, W(y)), '\\(%s\\) đối diện \\(%s\\), \\(%s\\) đối diện \\(%s\\).' % (s1, W(z), s2, W(y)))

def b31_iso(r, lv):
    t = PICK(r, TRI); a, b, c = t; ap = PICK(r, [x for x in range(30, 151, 5) if x != 60])
    base = (180 - ap) / 2
    good = ('\\(%s%s%s\\)' % (b + c, '\\gt ' if ap > 60 else '\\lt ', a + b)); bads = ['\\(%s%s%s\\)' % (b + c, '\\lt ' if ap > 60 else '\\gt ', a + b), '\\(%s=%s\\)' % (b + c, a + b), '\\(%s%s%s\\)' % (a + b, '\\gt ', a + c)]
    return Q4('Triangle \\(%s\\) is isosceles at \\(%s\\) with \\(%s=%s\\). Compare the base \\(%s\\) and the leg \\(%s\\).' % (t, a, W(a), D(ap), b + c, a + b),
              'Tam giác \\(%s\\) cân tại \\(%s\\) có \\(%s=%s\\). So sánh cạnh đáy \\(%s\\) và cạnh bên \\(%s\\).' % (t, a, W(a), D(ap), b + c, a + b),
              tx(good, good), [tx(x, x) for x in bads], 'Base angles \\(%s\\); \\(%s\\) is opposite \\(%s\\), \\(%s\\) is opposite \\(%s\\).' % (D(F(base) if base != int(base) else int(base)), b + c, W(a), a + b, W(c)),
              'Góc ở đáy bằng \\(%s\\); \\(%s\\) đối diện \\(%s\\), \\(%s\\) đối diện \\(%s\\).' % (D(F(base) if base != int(base) else int(base)), b + c, W(a), a + b, W(c)))

TF31 = [('In a triangle, the larger angle is opposite the longer side.', 'Trong một tam giác, đối diện với cạnh lớn hơn là góc lớn hơn.', True),
        ('In a right triangle, the hypotenuse is the longest side.', 'Trong tam giác vuông, cạnh huyền là cạnh lớn nhất.', True),
        ('In an obtuse triangle, the side opposite the obtuse angle is the shortest side.', 'Trong tam giác tù, cạnh đối diện góc tù là cạnh nhỏ nhất.', False),
        ('In triangle \\(ABC\\), if \\(AB=AC\\) then \\(\\widehat{B}=\\widehat{C}\\).', 'Trong tam giác \\(ABC\\), nếu \\(AB=AC\\) thì \\(\\widehat{B}=\\widehat{C}\\).', True),
        ('In triangle \\(ABC\\), the side opposite \\(\\widehat{A}\\) is \\(AB\\).', 'Trong tam giác \\(ABC\\), cạnh đối diện với \\(\\widehat{A}\\) là \\(AB\\).', False),
        ('We may compare an angle of one triangle with a side of another triangle using this theorem.', 'Có thể dùng định lí này để so sánh góc của tam giác này với cạnh của tam giác khác.', False)]

def b31_tf_calc(r, lv):
    t = PICK(r, TRI); s = _sides(r); sides = {opp(t, v): x for v, x in zip(t, s)}; big = max(t, key=lambda v: sides[opp(t, v)]); ok = r.random() < .5
    c = big if ok else PICK(r, [v for v in t if v != big])
    return dict(en='Triangle \\(%s\\) has %s. Its largest angle is \\(%s\\).' % (t, ', '.join('\\(%s=%d\\) cm' % (o, x) for o, x in sides.items()), W(c)),
                vi='Tam giác \\(%s\\) có %s. Góc lớn nhất là \\(%s\\).' % (t, ', '.join('\\(%s=%d\\) cm' % (o, x) for o, x in sides.items()), W(c)), ans=ok,
                ee='The longest side is \\(%s\\), opposite \\(%s\\).' % (opp(t, big), W(big)), ev='Cạnh lớn nhất là \\(%s\\), đối diện \\(%s\\).' % (opp(t, big), W(big)))

def b31_short(r, lv):
    t = PICK(r, TRI); a, b = r.randint(30, 80), r.randint(30, 80); c = 180 - a - b
    big = max(zip([a, b, c], t))
    return dict(en='In triangle \\(%s\\), \\(%s=%s\\), \\(%s=%s\\). Find the angle opposite the longest side (in degrees).' % (t, W(t[0]), D(a), W(t[1]), D(b)),
                vi='Tam giác \\(%s\\) có \\(%s=%s\\), \\(%s=%s\\). Tính số đo (độ) của góc đối diện với cạnh lớn nhất.' % (t, W(t[0]), D(a), W(t[1]), D(b)),
                key=str(big[0]), ee='\\(%s=%s\\); the largest angle is \\(%s\\).' % (W(t[2]), D(c), D(big[0])), ev='\\(%s=%s\\); góc lớn nhất là \\(%s\\).' % (W(t[2]), D(c), D(big[0])))

L31_GROUPS = [[('mcq', b31_opp), ('mcq', b31_order_angles), ('mcq', b31_opp)], [('tf', TFQ(TF31)), ('tf', b31_tf_calc)], [('short', b31_short), ('short', b31_short)],
              [('mcq', b31_opp), ('mcq', b31_largest), ('mcq', b31_opp)], [('mcq', b31_order_angles), ('mcq', b31_compare), ('mcq', b31_order_sides)],
              [('mcq', b31_order_sides), ('mcq', b31_largest), ('mcq', b31_compare)], [('mcq', b31_iso), ('mcq', b31_order_sides), ('mcq', b31_iso)]]

# =====================================================================================================
# BÀI 32. QUAN HỆ GIỮA ĐƯỜNG VUÔNG GÓC VÀ ĐƯỜNG XIÊN
# =====================================================================================================
def _pts(r):
    A = PICK(r, ['A', 'M', 'P', 'S']); H = PICK(r, ['H', 'K']); B, C = r.sample([x for x in 'BCDEN' if x not in (A,)], 2); d = PICK(r, ['d', 'a', 'm'])
    return A, H, B, C, d

def b32_names(r, lv):
    A, H, B, C, d = _pts(r); k = PICK(r, ['perp', 'obl', 'foot', 'dist'])
    base = ('Point \\(%s\\) does not lie on line \\(%s\\); \\(%s%s\\perp %s\\) at \\(%s\\), and \\(%s, %s\\) are other points of \\(%s\\).' % (A, d, A, H, d, H, B, C, d),
            'Điểm \\(%s\\) không thuộc đường thẳng \\(%s\\); \\(%s%s\\perp %s\\) tại \\(%s\\), \\(%s, %s\\) là hai điểm khác của \\(%s\\).' % (A, d, A, H, d, H, B, C, d))
    if k == 'perp': q = ('Which segment is the perpendicular segment from \\(%s\\) to \\(%s\\)?' % (A, d), 'Đoạn nào là đường vuông góc kẻ từ \\(%s\\) đến \\(%s\\)?' % (A, d)); g = A + H; b = [A + B, A + C, B + C]
    elif k == 'obl': q = ('Which segment is an oblique segment from \\(%s\\) to \\(%s\\)?' % (A, d), 'Đoạn nào là một đường xiên kẻ từ \\(%s\\) đến \\(%s\\)?' % (A, d)); g = A + B; b = [A + H, H + B, B + C]
    elif k == 'foot': q = ('What is the foot of the perpendicular from \\(%s\\) to \\(%s\\)?' % (A, d), 'Chân đường vuông góc kẻ từ \\(%s\\) đến \\(%s\\) là điểm nào?' % (A, d)); g = H; b = [A, B, C]
    else: q = ('The distance from \\(%s\\) to line \\(%s\\) is the length of' % (A, d), 'Khoảng cách từ \\(%s\\) đến đường thẳng \\(%s\\) là độ dài đoạn' % (A, d)); g = A + H; b = [A + B, A + C, H + B]
    return Q4(base[0] + ' ' + q[0], base[1] + ' ' + q[1], g, b, 'Perpendicular segment \\(%s%s\\), foot \\(%s\\); \\(%s%s, %s%s\\) are oblique segments.' % (A, H, H, A, B, A, C),
              'Đường vuông góc \\(%s%s\\), chân \\(%s\\); \\(%s%s, %s%s\\) là các đường xiên.' % (A, H, H, A, B, A, C))

def b32_shortest(r, lv):
    A, H, B, C, d = _pts(r); h = r.randint(3, 12)
    return Q4('From a point \\(%s\\) outside line \\(%s\\), the perpendicular \\(%s%s\\) and the oblique segments \\(%s%s\\), \\(%s%s\\) are drawn to \\(%s\\); \\(%s%s=%d\\) cm. Which statement is correct?' % (A, d, A, H, A, B, A, C, d, A, H, h),
              'Từ điểm \\(%s\\) nằm ngoài đường thẳng \\(%s\\), kẻ đường vuông góc \\(%s%s\\) và các đường xiên \\(%s%s\\), \\(%s%s\\) đến \\(%s\\); \\(%s%s=%d\\) cm. Khẳng định nào đúng?' % (A, d, A, H, A, B, A, C, d, A, H, h),
              tx('\\(%s%s\\gt %d\\) cm and \\(%s%s\\gt %d\\) cm' % (A, B, h, A, C, h), '\\(%s%s\\gt %d\\) cm và \\(%s%s\\gt %d\\) cm' % (A, B, h, A, C, h)),
              [tx('\\(%s%s\\lt %d\\) cm' % (A, B, h), '\\(%s%s\\lt %d\\) cm' % (A, B, h)), tx('\\(%s%s=%d\\) cm' % (A, C, h), '\\(%s%s=%d\\) cm' % (A, C, h)), tx('\\(%s%s\\lt %s%s\\)' % (A, B, A, H), '\\(%s%s\\lt %s%s\\)' % (A, B, A, H))],
              'The perpendicular segment is shorter than every oblique segment.', 'Đường vuông góc ngắn hơn mọi đường xiên.')

def b32_oblique(r, lv):
    A, H, B, C, d = _pts(r); p, q = r.sample(range(2, 15), 2); k = PICK(r, ['same', 'opp'])
    where = ('on the same side of \\(%s\\)' % H, 'nằm cùng phía đối với \\(%s\\)' % H) if k == 'same' else ('on opposite sides of \\(%s\\)' % H, 'nằm khác phía đối với \\(%s\\)' % H)
    good = '%s%s%s%s%s' % (A, B, '\\lt ' if p < q else '\\gt ', A, C)
    bads = ['%s%s%s%s%s' % (A, B, '\\gt ' if p < q else '\\lt ', A, C), '%s%s=%s%s' % (A, B, A, C), '%s%s\\lt %s%s' % (A, B, A, H)]
    return Q4('\\(%s%s\\perp %s\\) at \\(%s\\). Points \\(%s, %s\\) lie on \\(%s\\) %s with \\(%s%s=%d\\) cm and \\(%s%s=%d\\) cm. Compare \\(%s%s\\) and \\(%s%s\\).' % (A, H, d, H, B, C, d, where[0], H, B, p, H, C, q, A, B, A, C),
              '\\(%s%s\\perp %s\\) tại \\(%s\\). Hai điểm \\(%s, %s\\) thuộc \\(%s\\), %s, với \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. So sánh \\(%s%s\\) và \\(%s%s\\).' % (A, H, d, H, B, C, d, where[1], H, B, p, H, C, q, A, B, A, C),
              good, bads, 'Of two oblique segments, the one whose foot is farther from \\(%s\\) is longer.' % H, 'Trong hai đường xiên, đường xiên nào có chân xa \\(%s\\) hơn thì dài hơn.' % H)

def b32_possible(r, lv):
    A, H, B, C, d = _pts(r); h = r.randint(4, 15); x = PICK(r, [h - r.randint(1, 3), h, h + r.randint(1, 5)])
    ok = x > h
    good = tx('Yes, any length greater than %d cm is possible' % h, 'Có, mọi độ dài lớn hơn %d cm đều có thể' % h) if ok else tx('No, every oblique segment is longer than %d cm' % h, 'Không, mọi đường xiên đều dài hơn %d cm' % h)
    bads = [tx('Yes, any length greater than %d cm is possible' % h, 'Có, mọi độ dài lớn hơn %d cm đều có thể' % h), tx('No, every oblique segment is longer than %d cm' % h, 'Không, mọi đường xiên đều dài hơn %d cm' % h),
            tx('Yes, because %s%s can be any length' % (A, B), 'Có, vì %s%s có thể có độ dài tùy ý' % (A, B)), tx('No, oblique segments are always equal to %s%s' % (A, H), 'Không, các đường xiên luôn bằng %s%s' % (A, H))]
    return Q4('The distance from \\(%s\\) to line \\(%s\\) is %d cm. Can a point \\(%s\\) on \\(%s\\) satisfy \\(%s%s=%d\\) cm?' % (A, d, h, B, d, A, B, x),
              'Khoảng cách từ \\(%s\\) đến đường thẳng \\(%s\\) là %d cm. Có điểm \\(%s\\) nào thuộc \\(%s\\) mà \\(%s%s=%d\\) cm không?' % (A, d, h, B, d, A, B, x),
              good, [b for b in bads if b != good], 'Every segment from \\(%s\\) to \\(%s\\) is at least %d cm, equal only for the perpendicular.' % (A, d, h), 'Mọi đoạn từ \\(%s\\) đến \\(%s\\) đều dài ít nhất %d cm, bằng khi là đường vuông góc.' % (A, d, h))

def b32_route(r, lv):
    nm = PICK(r, NAMES); h = r.randint(80, 300); place = PICK(r, [('a straight road', 'một con đường thẳng'), ('a straight river bank', 'bờ sông thẳng'), ('a straight railway', 'đường ray thẳng')])
    return Q4("%s's house \\(A\\) is %d m from %s \\(d\\) (\\(AH\\perp d\\), \\(H\\in d\\)). To reach \\(d\\) by the shortest path, %s should walk to" % (nm, h, place[0], nm),
              'Nhà bạn %s ở vị trí \\(A\\), cách %s \\(d\\) là %d m (\\(AH\\perp d\\), \\(H\\in d\\)). Để đến \\(d\\) theo đường ngắn nhất, bạn %s nên đi đến' % (nm, place[1], h, nm),
              tx('the point \\(H\\), walking %d m' % h, 'điểm \\(H\\), đi %d m' % h),
              [tx('any point of \\(d\\): all paths are %d m' % h, 'điểm bất kì trên \\(d\\): mọi đường đều dài %d m' % h), tx('a point far from \\(H\\)', 'một điểm ở xa \\(H\\)'), tx('the point \\(H\\), walking more than %d m' % h, 'điểm \\(H\\), đi hơn %d m' % h)],
              'The perpendicular segment \\(AH\\) is the shortest path.', 'Đường vuông góc \\(AH\\) là đường ngắn nhất.')

def b32_right(r, lv):
    t = PICK(r, TRI); a, b, c = t
    return Q4('Triangle \\(%s\\) is right-angled at \\(%s\\). Which statement is correct?' % (t, a), 'Tam giác \\(%s\\) vuông tại \\(%s\\). Khẳng định nào đúng?' % (t, a),
              tx('\\(%s\\gt %s\\) and \\(%s\\gt %s\\)' % (b + c, a + b, b + c, a + c), '\\(%s\\gt %s\\) và \\(%s\\gt %s\\)' % (b + c, a + b, b + c, a + c)),
              [tx('\\(%s\\lt %s\\)' % (b + c, a + b), '\\(%s\\lt %s\\)' % (b + c, a + b)), tx('\\(%s=%s\\)' % (b + c, a + c), '\\(%s=%s\\)' % (b + c, a + c)), tx('\\(%s\\gt %s\\)' % (a + b, b + c), '\\(%s\\gt %s\\)' % (a + b, b + c))],
              '\\(%s%s\\) is perpendicular to \\(%s%s\\), so the oblique \\(%s\\) is longer; similarly for \\(%s\\).' % (b, a, a, c, b + c, a + c),
              '\\(%s%s\\perp %s%s\\) nên đường xiên \\(%s\\) dài hơn đường vuông góc; tương tự với \\(%s\\).' % (b, a, a, c, b + c, a + c))

TF32 = [('The perpendicular segment from a point to a line is shorter than every oblique segment.', 'Đường vuông góc kẻ từ một điểm đến một đường thẳng ngắn hơn mọi đường xiên.', True),
        ('The distance from a point to a line is the length of an oblique segment.', 'Khoảng cách từ một điểm đến một đường thẳng là độ dài một đường xiên.', False),
        ('From a point outside a line there is exactly one perpendicular to that line.', 'Từ một điểm nằm ngoài một đường thẳng có đúng một đường vuông góc với đường thẳng đó.', True),
        ('If a point lies on line \\(d\\), its distance to \\(d\\) is 0.', 'Nếu một điểm thuộc đường thẳng \\(d\\) thì khoảng cách từ điểm đó đến \\(d\\) bằng 0.', True),
        ('Of two oblique segments from the same point, the one whose foot is closer to the foot of the perpendicular is longer.', 'Trong hai đường xiên kẻ từ cùng một điểm, đường xiên có chân gần chân đường vuông góc hơn thì dài hơn.', False)]

def b32_tf_calc(r, lv):
    A, H, B, C, d = _pts(r); p, q = r.sample(range(2, 12), 2); ok = r.random() < .5; claim = (p < q) == ok
    return dict(en='\\(%s%s\\perp %s\\) at \\(%s\\); \\(%s, %s\\in %s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Then \\(%s%s\\lt %s%s\\).' % (A, H, d, H, B, C, d, H, B, p, H, C, q, A, B, A, C) if claim else
                '\\(%s%s\\perp %s\\) at \\(%s\\); \\(%s, %s\\in %s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Then \\(%s%s\\gt %s%s\\).' % (A, H, d, H, B, C, d, H, B, p, H, C, q, A, B, A, C),
                vi=('\\(%s%s\\perp %s\\) tại \\(%s\\); \\(%s, %s\\in %s\\), \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Khi đó \\(%s%s%s%s%s\\).' % (A, H, d, H, B, C, d, H, B, p, H, C, q, A, B, '\\lt ' if claim else '\\gt ', A, C)), ans=ok,
                ee='The oblique segment with the farther foot is longer.', ev='Đường xiên có chân xa hơn thì dài hơn.')

def b32_short(r, lv):
    A, H, B, C, d = _pts(r); hs = sorted(r.sample(range(3, 20), 3)); names = [A + H, A + B, A + C]; r.shuffle(names)
    vals = dict(zip(names, hs))
    if vals[A + H] != hs[0]: raise AssertionError
    return dict(en='From \\(%s\\) to line \\(%s\\): %s, where \\(%s%s\\perp %s\\). What is the distance from \\(%s\\) to \\(%s\\) (cm)?' % (A, d, ', '.join('\\(%s=%d\\) cm' % (n, vals[n]) for n in sorted(vals)), A, H, d, A, d),
                vi='Từ \\(%s\\) đến đường thẳng \\(%s\\): %s, trong đó \\(%s%s\\perp %s\\). Khoảng cách từ \\(%s\\) đến \\(%s\\) là bao nhiêu xăng-ti-mét?' % (A, d, ', '.join('\\(%s=%d\\) cm' % (n, vals[n]) for n in sorted(vals)), A, H, d, A, d),
                key=str(hs[0]), ee='The distance is the perpendicular \\(%s%s=%d\\) cm.' % (A, H, hs[0]), ev='Khoảng cách là độ dài đường vuông góc \\(%s%s=%d\\) cm.' % (A, H, hs[0]))

L32_GROUPS = [[('mcq', b32_names), ('mcq', b32_shortest), ('mcq', b32_names)], [('tf', TFQ(TF32)), ('tf', b32_tf_calc)], [('short', b32_short), ('short', b32_short)],
              [('mcq', b32_names), ('mcq', b32_right), ('mcq', b32_names)], [('mcq', b32_oblique), ('mcq', b32_shortest), ('mcq', b32_oblique)],
              [('mcq', b32_possible), ('mcq', b32_oblique), ('mcq', b32_right)], [('mcq', b32_route), ('mcq', b32_possible), ('mcq', b32_route)]]

# =====================================================================================================
# BÀI 33. QUAN HỆ GIỮA BA CẠNH CỦA MỘT TAM GIÁC
# =====================================================================================================
def _trip(r, ok):
    while True:
        a, b = r.randint(2, 15), r.randint(2, 15); c = r.randint(2, 25) if r.random() < .7 else a + b
        if tri_ok(a, b, c) == ok and len({a, b, c}) >= 2: return sorted([a, b, c])

def b33_check(r, lv):
    k = PICK(r, ['yes', 'no']); good = _trip(r, k == 'yes'); bads = [_trip(r, k != 'yes') for _ in range(3)]
    f = lambda t: '%d\\text{ cm}, %d\\text{ cm}, %d\\text{ cm}' % tuple(t)
    nm = PICK(r, NAMES); ob = PICK(r, [('sticks', 'que tính'), ('straws', 'ống hút'), ('wooden bars', 'thanh gỗ'), ('pieces of wire', 'đoạn dây thép')])
    return Q4('%s has four sets of three %s. Which set %s form a triangle?' % (nm, ob[0], 'can' if k == 'yes' else 'can NOT'), 'Bạn %s có bốn bộ, mỗi bộ ba %s. Bộ nào %s ghép thành một tam giác?' % (nm, ob[1], 'có thể' if k == 'yes' else 'KHÔNG thể'),
              f(good), [f(b) for b in bads], 'Check: the longest side must be less than the sum of the other two: \\(%d\\) vs \\(%d+%d\\).' % (good[2], good[0], good[1]),
              'Kiểm tra: cạnh lớn nhất phải nhỏ hơn tổng hai cạnh kia: \\(%d\\) và \\(%d+%d\\).' % (good[2], good[0], good[1]))

def b33_range(r, lv):
    a, b = r.sample(range(3, 20), 2); lo, hi = abs(a - b), a + b
    return Q4('Two sides of a triangle are %d cm and %d cm. The third side \\(x\\) (cm) satisfies' % (a, b), 'Hai cạnh của một tam giác dài %d cm và %d cm. Cạnh thứ ba \\(x\\) (cm) thỏa mãn' % (a, b),
              '%d\\lt x\\lt %d' % (lo, hi), ['%d\\le x\\le %d' % (lo, hi), '0\\lt x\\lt %d' % hi, '%d\\lt x\\lt %d' % (min(a, b), max(a, b))],
              'Difference < third side < sum: \\(%d-%d\\lt x\\lt %d+%d\\).' % (max(a, b), min(a, b), a, b), 'Hiệu < cạnh thứ ba < tổng: \\(%d-%d\\lt x\\lt %d+%d\\).' % (max(a, b), min(a, b), a, b))

def b33_iso(r, lv):
    a, b = r.sample(range(2, 16), 2)
    if a * 2 <= b: s, t = a, b       # chỉ b có thể là cạnh bên
    elif b * 2 <= a: s, t = b, a
    else: raise AssertionError
    P = 2 * t + s
    return Q4('An isosceles triangle has two sides of %d cm and %d cm. What is its perimeter?' % (a, b), 'Một tam giác cân có hai cạnh dài %d cm và %d cm. Chu vi của tam giác đó là bao nhiêu?' % (a, b),
              '%d\\text{ cm}' % P, ['%d\\text{ cm}' % x for x in [2 * s + t, a + b, 2 * s + t + 1 if 2 * s + t + 1 != P else P + 2]],
              'If the legs were %d cm: \\(%d+%d\\le %d\\), impossible. So the legs are %d cm: \\(P=%d+%d+%d=%d\\).' % (s, s, s, t, t, t, t, s, P),
              'Nếu cạnh bên là %d cm thì \\(%d+%d\\le %d\\), vô lí. Vậy cạnh bên là %d cm: \\(P=%d+%d+%d=%d\\).' % (s, s, s, t, t, t, t, s, P))

def b33_frame(r, lv):
    a, b = r.sample([20, 25, 30, 35, 40, 45, 50, 60, 65, 70], 2); lo, hi = abs(a - b), a + b; k = PICK(r, ['short', 'ok', 'long'])
    x = lo - PICK(r, [0, 5]) if k == 'short' else r.randint(lo + 1, hi - 1) if k == 'ok' else hi + PICK(r, [0, 5])
    if x <= 0: raise AssertionError
    ok = lo < x < hi
    good = tx('Yes', 'Có') if ok else tx('No', 'Không')
    return Q4('Two rigid bars of %d cm and %d cm are joined at one end. Can a third bar of %d cm close them into a triangular frame?' % (a, b, x),
              'Hai thanh cứng dài %d cm và %d cm được nối ở một đầu. Có thể dùng thanh thứ ba dài %d cm để tạo thành khung tam giác không?' % (a, b, x),
              tx('Yes, because %d \\(\\lt\\) %d \\(\\lt\\) %d' % (lo, x, hi), 'Có, vì %d \\(\\lt\\) %d \\(\\lt\\) %d' % (lo, x, hi)) if ok else tx('No, because %d is not between %d and %d' % (x, lo, hi), 'Không, vì %d không nằm giữa %d và %d' % (x, lo, hi)),
              [tx('Yes, any bar can be used', 'Có, thanh nào cũng dùng được'), tx('No, because %d \\(\\lt\\) %d \\(\\lt\\) %d' % (lo, x, hi), 'Không, vì %d \\(\\lt\\) %d \\(\\lt\\) %d' % (lo, x, hi)) if ok else tx('Yes, because %d is not between %d and %d' % (x, lo, hi), 'Có, vì %d không nằm giữa %d và %d' % (x, lo, hi)),
               tx('Only if the bar is longer than %d cm' % hi, 'Chỉ khi thanh dài hơn %d cm' % hi)],
              'The third bar must satisfy \\(%d\\lt x\\lt %d\\).' % (lo, hi), 'Thanh thứ ba phải thỏa mãn \\(%d\\lt x\\lt %d\\).' % (lo, hi))

def b33_maxper(r, lv):
    a, b = r.sample(range(3, 15), 2); hi = a + b - 1; lo = abs(a - b) + 1; k = PICK(r, ['max', 'min'])
    x = hi if k == 'max' else lo; P = a + b + x
    return Q4('A triangle has sides %d cm, %d cm and \\(x\\) cm, where \\(x\\) is a whole number. What is the %s possible perimeter?' % (a, b, 'greatest' if k == 'max' else 'smallest'),
              'Một tam giác có ba cạnh %d cm, %d cm và \\(x\\) cm, với \\(x\\) là số tự nhiên. Chu vi %s có thể là bao nhiêu?' % (a, b, 'lớn nhất' if k == 'max' else 'nhỏ nhất'),
              '%d\\text{ cm}' % P, ['%d\\text{ cm}' % v for v in [2 * (a + b), a + b + abs(a - b), P + 1 if k == 'max' else P - 1, a + b + (lo if k == 'max' else hi)]],
              '\\(%d\\lt x\\lt %d\\), so \\(x=%d\\) and \\(P=%d\\).' % (abs(a - b), a + b, x, P), '\\(%d\\lt x\\lt %d\\) nên \\(x=%d\\), \\(P=%d\\).' % (abs(a - b), a + b, x, P))

TF33 = [('In any triangle, each side is less than the sum of the other two sides.', 'Trong một tam giác, mỗi cạnh nhỏ hơn tổng hai cạnh còn lại.', True),
        ('In any triangle, each side is greater than the difference of the other two sides.', 'Trong một tam giác, mỗi cạnh lớn hơn hiệu hai cạnh còn lại.', True),
        ('The lengths 3 cm, 4 cm, 7 cm are the sides of a triangle.', 'Ba độ dài 3 cm, 4 cm, 7 cm là độ dài ba cạnh của một tam giác.', False),
        ('To check three lengths, it is enough to compare the longest one with the sum of the other two.', 'Để kiểm tra ba độ dài, chỉ cần so sánh độ dài lớn nhất với tổng hai độ dài còn lại.', True),
        ('The lengths 8 cm, 8 cm, 16 cm are the sides of an isosceles triangle.', 'Ba độ dài 8 cm, 8 cm, 16 cm là độ dài ba cạnh của một tam giác cân.', False)]

def b33_tf_calc(r, lv):
    ok = r.random() < .5; t = _trip(r, ok)
    return dict(en='The lengths %d cm, %d cm, %d cm are the sides of a triangle.' % tuple(t), vi='Ba độ dài %d cm, %d cm, %d cm là độ dài ba cạnh của một tam giác.' % tuple(t), ans=ok,
                ee='\\(%d+%d=%d\\) %s \\(%d\\).' % (t[0], t[1], t[0] + t[1], '\\(\\gt\\)' if ok else '\\(\\le\\)', t[2]), ev='\\(%d+%d=%d\\) %s \\(%d\\).' % (t[0], t[1], t[0] + t[1], '\\(\\gt\\)' if ok else '\\(\\le\\)', t[2]))

def b33_short(r, lv):
    a, b = r.sample(range(3, 20), 2); n = a + b - abs(a - b) - 1
    return dict(en='Two sides of a triangle are %d cm and %d cm. How many whole-number values (cm) can the third side take?' % (a, b), vi='Hai cạnh của một tam giác dài %d cm và %d cm. Cạnh thứ ba có thể nhận bao nhiêu giá trị là số tự nhiên (cm)?' % (a, b),
                key=str(n), ee='\\(%d\\lt x\\lt %d\\): from %d to %d, that is %d values.' % (abs(a - b), a + b, abs(a - b) + 1, a + b - 1, n), ev='\\(%d\\lt x\\lt %d\\): từ %d đến %d, có %d giá trị.' % (abs(a - b), a + b, abs(a - b) + 1, a + b - 1, n))

def b33_short2(r, lv):
    q = b33_iso(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (đơn vị cm)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L33_GROUPS = [[('mcq', b33_check), ('mcq', b33_range), ('mcq', b33_check)], [('tf', TFQ(TF33)), ('tf', b33_tf_calc)], [('short', b33_short), ('short', b33_short2)],
              [('mcq', b33_check), ('mcq', b33_range), ('mcq', b33_check)], [('mcq', b33_range), ('mcq', b33_iso), ('mcq', b33_frame)],
              [('mcq', b33_iso), ('mcq', b33_maxper), ('mcq', b33_frame)], [('mcq', b33_frame), ('mcq', b33_maxper), ('mcq', b33_iso)]]

# =====================================================================================================
# BÀI 34. SỰ ĐỒNG QUY CỦA BA ĐƯỜNG TRUNG TUYẾN, BA ĐƯỜNG PHÂN GIÁC
# =====================================================================================================
def b34_centroid(r, lv):
    t = PICK(r, TRI2); a, b, c = t; M = PICK(r, [x for x in 'MNK' if x not in t]); G = 'G'; m = 3 * r.randint(2, 8) * PICK(r, [1, F(1, 2)]); k = PICK(r, ['AG', 'GM', 'AM', 'ratio'])
    m = F(m); ag, gm = m * 2 / 3, m / 3
    pre = ('In triangle \\(%s\\), \\(%s\\) is the midpoint of \\(%s\\) and \\(%s\\) is the centroid.' % (t, M, b + c, G), 'Tam giác \\(%s\\) có \\(%s\\) là trung điểm của \\(%s\\), \\(%s\\) là trọng tâm.' % (t, M, b + c, G))
    if k == 'AG': q = ('If \\(%s%s=%s\\) cm, find \\(%s%s\\).' % (a, M, vn(m), a, G), 'Nếu \\(%s%s=%s\\) cm, tính \\(%s%s\\).' % (a, M, vn(m), a, G)); g = ag; bads = [gm, m / 2, m * 3 / 2]
    elif k == 'GM': q = ('If \\(%s%s=%s\\) cm, find \\(%s%s\\).' % (a, M, vn(m), G, M), 'Nếu \\(%s%s=%s\\) cm, tính \\(%s%s\\).' % (a, M, vn(m), G, M)); g = gm; bads = [ag, m / 2, m * 2]
    elif k == 'AM': q = ('If \\(%s%s=%s\\) cm, find \\(%s%s\\).' % (a, G, vn(ag), a, M), 'Nếu \\(%s%s=%s\\) cm, tính \\(%s%s\\).' % (a, G, vn(ag), a, M)); g = m; bads = [ag * 2, ag * 4 / 3, ag + 1]
    else:
        return Q4(pre[0] + ' What is the ratio \\(%s%s:%s%s\\)?' % (a, G, G, M), pre[1] + ' Tỉ số \\(%s%s:%s%s\\) bằng bao nhiêu?' % (a, G, G, M), '2:1', ['1:2', '3:2', '2:3'],
                  'The centroid divides each median in the ratio \\(2:1\\) from the vertex.', 'Trọng tâm chia mỗi đường trung tuyến theo tỉ số \\(2:1\\) tính từ đỉnh.')
    if any(x.denominator not in (1, 2, 4, 5) for x in [g] + bads): raise AssertionError
    return Q4(pre[0] + ' ' + q[0], pre[1] + ' ' + q[1], '%s\\text{ cm}' % vn(g), ['%s\\text{ cm}' % vn(x) for x in bads],
              '\\(%s%s=\\dfrac{2}{3}%s%s\\), \\(%s%s=\\dfrac{1}{3}%s%s\\).' % (a, G, a, M, G, M, a, M), '\\(%s%s=\\dfrac{2}{3}%s%s\\), \\(%s%s=\\dfrac{1}{3}%s%s\\).' % (a, G, a, M, G, M, a, M))

def b34_incenter(r, lv):
    t = PICK(r, TRI2); a, b, c = t; d = PICK(r, [F(3), F(4), F('2.5'), F('4.5'), F(5), F(6)])
    return Q4('The angle bisectors of triangle \\(%s\\) meet at \\(I\\). The distance from \\(I\\) to \\(%s\\) is %s cm. What is the distance from \\(I\\) to \\(%s\\)?' % (t, a + b, vn(d), a + c),
              'Ba đường phân giác của tam giác \\(%s\\) cắt nhau tại \\(I\\). Khoảng cách từ \\(I\\) đến \\(%s\\) là %s cm. Khoảng cách từ \\(I\\) đến \\(%s\\) là bao nhiêu?' % (t, a + b, vn(d), a + c),
              '%s\\text{ cm}' % vn(d), ['%s\\text{ cm}' % vn(x) for x in [d * 2, d / 2, d + 1]],
              'The intersection of the angle bisectors is equidistant from the three sides.', 'Giao điểm ba đường phân giác cách đều ba cạnh của tam giác.')

def b34_angle(r, lv):
    t = PICK(r, TRI2); a, b, c = t; k = PICK(r, ['half', 'BIC'])
    if k == 'half':
        A = PICK(r, range(40, 121, 2))
        return Q4('In triangle \\(%s\\), \\(%s=%s\\) and \\(I\\) is the intersection of the angle bisectors. Find \\(\\widehat{%sI}\\)%s.' % (t, W(a), D(A), b + a, ''),
                  'Tam giác \\(%s\\) có \\(%s=%s\\), \\(I\\) là giao điểm ba đường phân giác. Tính \\(\\widehat{%sI}\\).' % (t, W(a), D(A), b + a),
                  D(A // 2), [D(x) for x in [A, 90 - A // 2, 180 - A]], '\\(%sI\\) bisects \\(%s\\): \\(%s:2=%s\\).' % (a, W(a), D(A), D(A // 2)), '\\(%sI\\) là tia phân giác của \\(%s\\): \\(%s:2=%s\\).' % (a, W(a), D(A), D(A // 2)))
    B, C = PICK(r, range(40, 91, 2)), PICK(r, range(30, 81, 2)); x = 180 - (B + C) // 2
    if B + C >= 170: raise AssertionError
    return Q4('In triangle \\(%s\\), \\(%s=%s\\), \\(%s=%s\\); the bisectors of \\(%s\\) and \\(%s\\) meet at \\(I\\). Find \\(\\widehat{%sI%s}\\).' % (t, W(b), D(B), W(c), D(C), W(b), W(c), b, c),
              'Tam giác \\(%s\\) có \\(%s=%s\\), \\(%s=%s\\); các tia phân giác của \\(%s\\) và \\(%s\\) cắt nhau tại \\(I\\). Tính \\(\\widehat{%sI%s}\\).' % (t, W(b), D(B), W(c), D(C), W(b), W(c), b, c),
              D(x), [D(v) for v in [180 - B - C, (B + C) // 2, 90 + (180 - B - C)]],
              'In triangle \\(%sI%s\\): \\(180^\\circ-\\dfrac{%d^\\circ}{2}-\\dfrac{%d^\\circ}{2}=%s\\).' % (b, c, B, C, D(x)), 'Trong tam giác \\(%sI%s\\): \\(180^\\circ-\\dfrac{%d^\\circ}{2}-\\dfrac{%d^\\circ}{2}=%s\\).' % (b, c, B, C, D(x)))

PTS4 = dict(G=(('centroid (common point of the medians)', 'trọng tâm (giao điểm ba đường trung tuyến)')), I=(('common point of the angle bisectors', 'giao điểm ba đường phân giác')),
            O=(('common point of the perpendicular bisectors', 'giao điểm ba đường trung trực')), H=(('orthocenter (common point of the altitudes)', 'trực tâm (giao điểm ba đường cao)')))
PROP = dict(G=('divides each median in the ratio 2 : 1 from the vertex', 'chia mỗi đường trung tuyến theo tỉ số 2 : 1 tính từ đỉnh'), I=('is equidistant from the three sides', 'cách đều ba cạnh'),
            O=('is equidistant from the three vertices', 'cách đều ba đỉnh'))

def b34_which(r, lv):
    k = PICK(r, ['G', 'I', 'O']); t = PICK(r, TRI2)
    return Q4('In triangle \\(%s\\), which point %s?' % (t, PROP[k][0]), 'Trong tam giác \\(%s\\), điểm nào %s?' % (t, PROP[k][1]), tx(*PTS4[k]), [tx(*PTS4[x]) for x in PTS4 if x != k],
              'Centroid: ratio 2 : 1; angle bisectors: equal distances to the sides; perpendicular bisectors: equal distances to the vertices.', 'Trọng tâm: tỉ số 2 : 1; giao điểm ba đường phân giác: cách đều ba cạnh; giao điểm ba đường trung trực: cách đều ba đỉnh.')

def b34_median(r, lv):
    t = PICK(r, TRI2); a, b, c = t; M = PICK(r, [x for x in 'MNK' if x not in t])
    return Q4('In triangle \\(%s\\), the segment \\(%s%s\\) is a median when' % (t, a, M), 'Trong tam giác \\(%s\\), đoạn \\(%s%s\\) là đường trung tuyến khi' % (t, a, M),
              tx('\\(%s\\) is the midpoint of \\(%s\\)' % (M, b + c), '\\(%s\\) là trung điểm của \\(%s\\)' % (M, b + c)),
              [tx('\\(%s%s\\perp %s\\)' % (a, M, b + c), '\\(%s%s\\perp %s\\)' % (a, M, b + c)), tx('\\(%s%s\\) bisects \\(%s\\)' % (a, M, W(a)), '\\(%s%s\\) là tia phân giác của \\(%s\\)' % (a, M, W(a))), tx('\\(%s\\) lies on \\(%s\\)' % (M, b + c), '\\(%s\\) thuộc \\(%s\\)' % (M, b + c))],
              'A median joins a vertex to the midpoint of the opposite side.', 'Đường trung tuyến nối một đỉnh với trung điểm cạnh đối diện.')

TF34 = [('The three medians of a triangle meet at one point.', 'Ba đường trung tuyến của một tam giác cùng đi qua một điểm.', True),
        ('The centroid divides each median so that the part from the vertex is \\(\\dfrac{2}{3}\\) of the median.', 'Trọng tâm chia mỗi đường trung tuyến sao cho đoạn từ đỉnh bằng \\(\\dfrac{2}{3}\\) đường trung tuyến.', True),
        ('The centroid is equidistant from the three sides of the triangle.', 'Trọng tâm cách đều ba cạnh của tam giác.', False),
        ('The common point of the three angle bisectors is equidistant from the three sides.', 'Giao điểm ba đường phân giác cách đều ba cạnh của tam giác.', True),
        ('The common point of the angle bisectors always lies inside the triangle.', 'Giao điểm ba đường phân giác luôn nằm bên trong tam giác.', True),
        ('\\(AG:GM=1:2\\) where \\(G\\) is the centroid and \\(AM\\) a median.', '\\(AG:GM=1:2\\) với \\(G\\) là trọng tâm, \\(AM\\) là đường trung tuyến.', False)]

def b34_tf_calc(r, lv):
    m = 3 * r.randint(2, 9); ok = r.random() < .5; c = 2 * m // 3 if ok else PICK(r, [m // 3, m // 2 if m % 2 == 0 else m // 3, m])
    if (c == 2 * m // 3) != ok: raise AssertionError
    return dict(en='\\(G\\) is the centroid of triangle \\(ABC\\) and \\(AM\\) is a median with \\(AM=%d\\) cm. Then \\(AG=%d\\) cm.' % (m, c), vi='\\(G\\) là trọng tâm tam giác \\(ABC\\), \\(AM\\) là đường trung tuyến, \\(AM=%d\\) cm. Khi đó \\(AG=%d\\) cm.' % (m, c), ans=ok,
                ee='\\(AG=\\dfrac{2}{3}\\cdot %d=%d\\) cm.' % (m, 2 * m // 3), ev='\\(AG=\\dfrac{2}{3}\\cdot %d=%d\\) cm.' % (m, 2 * m // 3))

def b34_short(r, lv):
    m = 3 * r.randint(2, 12); k = PICK(r, ['AG', 'GM'])
    return dict(en='\\(G\\) is the centroid of triangle \\(ABC\\); \\(AM\\) is a median, \\(AM=%d\\) cm. Find \\(%s\\) (cm).' % (m, k), vi='\\(G\\) là trọng tâm tam giác \\(ABC\\); \\(AM\\) là đường trung tuyến, \\(AM=%d\\) cm. Tính \\(%s\\) (cm).' % (m, k),
                key=str(2 * m // 3 if k == 'AG' else m // 3), ee='\\(AG=%d\\), \\(GM=%d\\).' % (2 * m // 3, m // 3), ev='\\(AG=%d\\), \\(GM=%d\\).' % (2 * m // 3, m // 3))

L34_GROUPS = [[('mcq', b34_median), ('mcq', b34_which), ('mcq', b34_centroid)], [('tf', TFQ(TF34)), ('tf', b34_tf_calc)], [('short', b34_short), ('short', b34_short)],
              [('mcq', b34_median), ('mcq', b34_centroid), ('mcq', b34_which)], [('mcq', b34_centroid), ('mcq', b34_incenter), ('mcq', b34_centroid)],
              [('mcq', b34_angle), ('mcq', b34_incenter), ('mcq', b34_centroid)], [('mcq', b34_angle), ('mcq', b34_centroid), ('mcq', b34_angle)]]

# =====================================================================================================
# BÀI 35. SỰ ĐỒNG QUY CỦA BA ĐƯỜNG TRUNG TRỰC, BA ĐƯỜNG CAO
# =====================================================================================================
def b35_circ(r, lv):
    t = PICK(r, TRI2); a, b, c = t; d = PICK(r, [F(5), F('6.5'), F(7), F('4.5'), F(8), F(10)])
    return Q4('The perpendicular bisectors of triangle \\(%s\\) meet at \\(O\\), and \\(O%s=%s\\) cm. Find \\(O%s\\).' % (t, a, vn(d), c), 'Ba đường trung trực của tam giác \\(%s\\) cắt nhau tại \\(O\\), \\(O%s=%s\\) cm. Tính \\(O%s\\).' % (t, a, vn(d), c),
              '%s\\text{ cm}' % vn(d), ['%s\\text{ cm}' % vn(x) for x in [d * 2, d / 2, d + 1]],
              'The common point of the perpendicular bisectors is equidistant from the three vertices.', 'Giao điểm ba đường trung trực cách đều ba đỉnh của tam giác.')

def b35_right(r, lv):
    t = PICK(r, TRI2); a, b, c = t; h = 2 * r.randint(4, 15); k = PICK(r, ['O', 'H'])
    if k == 'O':
        return Q4('Triangle \\(%s\\) is right-angled at \\(%s\\) with \\(%s=%d\\) cm. The perpendicular bisectors meet at the midpoint \\(M\\) of the hypotenuse. Find \\(M%s\\).' % (t, a, b + c, h, a),
                  'Tam giác \\(%s\\) vuông tại \\(%s\\), \\(%s=%d\\) cm. Giao điểm ba đường trung trực là trung điểm \\(M\\) của cạnh huyền. Tính \\(M%s\\).' % (t, a, b + c, h, a),
                  '%d\\text{ cm}' % (h // 2), ['%d\\text{ cm}' % x for x in [h, h // 4 if h % 4 == 0 else h // 2 + 1, h * 2]],
                  '\\(M\\) is equidistant from the three vertices: \\(M%s=M%s=M%s=%d\\) cm.' % (a, b, c, h // 2), '\\(M\\) cách đều ba đỉnh: \\(M%s=M%s=M%s=%d\\) cm.' % (a, b, c, h // 2))
    return Q4('Triangle \\(%s\\) is right-angled at \\(%s\\). Where is its orthocenter (the common point of the altitudes)?' % (t, a), 'Tam giác \\(%s\\) vuông tại \\(%s\\). Trực tâm (giao điểm ba đường cao) của tam giác nằm ở đâu?' % (t, a),
              tx('At the vertex \\(%s\\)' % a, 'Tại đỉnh \\(%s\\)' % a), [tx('At the midpoint of \\(%s\\)' % (b + c), 'Tại trung điểm của \\(%s\\)' % (b + c)), tx('Outside the triangle', 'Bên ngoài tam giác'), tx('At the vertex \\(%s\\)' % b, 'Tại đỉnh \\(%s\\)' % b)],
              '\\(%s%s\\) and \\(%s%s\\) are altitudes and meet at \\(%s\\).' % (a, b, a, c, a), '\\(%s%s\\) và \\(%s%s\\) là hai đường cao, cắt nhau tại \\(%s\\).' % (a, b, a, c, a))

def b35_position(r, lv):
    k = PICK(r, ['acute', 'right', 'obtuse']); p = PICK(r, ['H', 'O']); t = PICK(r, TRI2)
    nm = {'acute': ('an acute', 'nhọn'), 'right': ('a right', 'vuông'), 'obtuse': ('an obtuse', 'tù')}[k]
    if p == 'H': ans = {'acute': ('inside the triangle', 'bên trong tam giác'), 'right': ('at the vertex of the right angle', 'tại đỉnh góc vuông'), 'obtuse': ('outside the triangle', 'bên ngoài tam giác')}[k]
    else: ans = {'acute': ('inside the triangle', 'bên trong tam giác'), 'right': ('at the midpoint of the hypotenuse', 'tại trung điểm cạnh huyền'), 'obtuse': ('outside the triangle', 'bên ngoài tam giác')}[k]
    pool = [('inside the triangle', 'bên trong tam giác'), ('outside the triangle', 'bên ngoài tam giác'), ('at the vertex of the right angle', 'tại đỉnh góc vuông'), ('at the midpoint of the hypotenuse', 'tại trung điểm cạnh huyền'), ('on a side, but not at a vertex', 'trên một cạnh nhưng không trùng đỉnh')]
    if k != 'right': pool = [x for x in pool if 'right' not in x[0] and 'hypotenuse' not in x[0]] + [('at a vertex', 'tại một đỉnh')]
    what = ('the orthocenter (common point of the altitudes)', 'trực tâm (giao điểm ba đường cao)') if p == 'H' else ('the common point of the perpendicular bisectors', 'giao điểm ba đường trung trực')
    return Q4('\\(%s\\) is %s triangle. Where is %s?' % (t, nm[0], what[0]), 'Tam giác \\(%s\\) là tam giác %s. %s nằm ở đâu?' % (t, nm[1], what[1][0].upper() + what[1][1:]),
              tx(*ans), [tx(*x) for x in pool if x != ans], 'Acute: inside; right: %s; obtuse: outside.' % ('at the right-angle vertex' if p == 'H' else 'midpoint of the hypotenuse'),
              'Tam giác nhọn: bên trong; vuông: %s; tù: bên ngoài.' % ('tại đỉnh góc vuông' if p == 'H' else 'trung điểm cạnh huyền'))

def b35_well(r, lv):
    nm = r.sample(NAMES, 3)
    return Q4('The houses of %s, %s and %s are at three points \\(A, B, C\\) not on one line. A well must be dug at the same distance from the three houses. Where should it be?' % tuple(nm),
              'Nhà ba bạn %s, %s, %s ở ba điểm \\(A, B, C\\) không thẳng hàng. Cần đào một cái giếng cách đều ba nhà. Đào giếng ở đâu?' % tuple(nm),
              tx('At the common point of the perpendicular bisectors of triangle \\(ABC\\)', 'Tại giao điểm ba đường trung trực của tam giác \\(ABC\\)'),
              [tx('At the centroid of triangle \\(ABC\\)', 'Tại trọng tâm tam giác \\(ABC\\)'), tx('At the common point of the angle bisectors', 'Tại giao điểm ba đường phân giác'), tx('At the orthocenter of triangle \\(ABC\\)', 'Tại trực tâm tam giác \\(ABC\\)')],
              'A point equidistant from \\(A, B, C\\) lies on the three perpendicular bisectors.', 'Điểm cách đều \\(A, B, C\\) thuộc cả ba đường trung trực.')

def b35_altitude(r, lv):
    t = PICK(r, TRI2); a, b, c = t; H = PICK(r, [x for x in 'HKS' if x not in t])
    return Q4('In triangle \\(%s\\), the segment \\(%s%s\\) (\\(%s\\) on line \\(%s\\)) is an altitude when' % (t, a, H, H, b + c), 'Trong tam giác \\(%s\\), đoạn \\(%s%s\\) (\\(%s\\) thuộc đường thẳng \\(%s\\)) là đường cao khi' % (t, a, H, H, b + c),
              tx('\\(%s%s\\perp %s\\)' % (a, H, b + c), '\\(%s%s\\perp %s\\)' % (a, H, b + c)), [tx('\\(%s\\) is the midpoint of \\(%s\\)' % (H, b + c), '\\(%s\\) là trung điểm của \\(%s\\)' % (H, b + c)),
              tx('\\(%s%s\\) bisects \\(%s\\)' % (a, H, W(a)), '\\(%s%s\\) là tia phân giác của \\(%s\\)' % (a, H, W(a))), tx('\\(%s%s=%s%s\\)' % (H, b, H, c), '\\(%s%s=%s%s\\)' % (H, b, H, c))],
              'An altitude is the perpendicular segment from a vertex to the line containing the opposite side.', 'Đường cao là đoạn vuông góc kẻ từ một đỉnh đến đường thẳng chứa cạnh đối diện.')

def b35_iso(r, lv):
    t = PICK(r, TRI2); a, b, c = t; k = PICK(r, ['iso', 'equi'])
    if k == 'iso':
        return Q4('Triangle \\(%s\\) is isosceles at \\(%s\\) and \\(M\\) is the midpoint of \\(%s\\). Which statement is correct?' % (t, a, b + c), 'Tam giác \\(%s\\) cân tại \\(%s\\), \\(M\\) là trung điểm của \\(%s\\). Khẳng định nào đúng?' % (t, a, b + c),
                  tx('\\(%sM\\) is a median, an altitude, an angle bisector and the perpendicular bisector of \\(%s\\)' % (a, b + c), '\\(%sM\\) vừa là đường trung tuyến, đường cao, đường phân giác, vừa là đường trung trực của \\(%s\\)' % (a, b + c)),
                  [tx('\\(%sM\\) is a median but not an altitude' % a, '\\(%sM\\) là đường trung tuyến nhưng không là đường cao' % a), tx('\\(%sM\\) is an altitude but not an angle bisector' % a, '\\(%sM\\) là đường cao nhưng không là đường phân giác' % a),
                   tx('\\(%sM\\) is only a median' % a, '\\(%sM\\) chỉ là đường trung tuyến' % a)],
                  'Triangles \\(%sM%s\\) and \\(%sM%s\\) are congruent (SSS), so \\(%sM\\perp %s\\) and \\(%sM\\) bisects \\(%s\\).' % (a, b, a, c, a, b + c, a, W(a)),
                  'Hai tam giác \\(%sM%s\\) và \\(%sM%s\\) bằng nhau (c.c.c) nên \\(%sM\\perp %s\\), \\(%sM\\) là tia phân giác của \\(%s\\).' % (a, b, a, c, a, b + c, a, W(a)))
    return Q4('In an equilateral triangle \\(%s\\), the centroid, the orthocenter and the common points of the angle bisectors and of the perpendicular bisectors' % t,
              'Trong tam giác đều \\(%s\\), trọng tâm, trực tâm, giao điểm ba đường phân giác và giao điểm ba đường trung trực' % t,
              tx('coincide (are the same point)', 'trùng nhau'), [tx('are four different points', 'là bốn điểm khác nhau'), tx('lie outside the triangle', 'nằm ngoài tam giác'), tx('are the three vertices and the centroid', 'là ba đỉnh và trọng tâm')],
              'In an equilateral triangle each median is also an altitude, an angle bisector and a perpendicular bisector.', 'Trong tam giác đều, mỗi đường trung tuyến đồng thời là đường cao, đường phân giác, đường trung trực.')

TF35 = [('The three perpendicular bisectors of a triangle meet at one point.', 'Ba đường trung trực của một tam giác cùng đi qua một điểm.', True),
        ('The common point of the perpendicular bisectors is equidistant from the three sides.', 'Giao điểm ba đường trung trực cách đều ba cạnh của tam giác.', False),
        ('The orthocenter of an obtuse triangle lies outside the triangle.', 'Trực tâm của tam giác tù nằm ngoài tam giác.', True),
        ('The three altitudes of a triangle meet at the centroid.', 'Ba đường cao của một tam giác cắt nhau tại trọng tâm.', False),
        ('In a right triangle, the common point of the perpendicular bisectors is the midpoint of the hypotenuse.', 'Trong tam giác vuông, giao điểm ba đường trung trực là trung điểm cạnh huyền.', True),
        ('The common point of the perpendicular bisectors is the center of the circle through the three vertices.', 'Giao điểm ba đường trung trực là tâm đường tròn đi qua ba đỉnh của tam giác.', True)]

def b35_tf_calc(r, lv):
    h = 2 * r.randint(4, 15); ok = r.random() < .5; c = h // 2 if ok else PICK(r, [h, h // 2 + 1, h * 2])
    return dict(en='Triangle \\(ABC\\) is right-angled at \\(A\\) with \\(BC=%d\\) cm; \\(M\\) is the midpoint of \\(BC\\). Then \\(MA=%d\\) cm.' % (h, c), vi='Tam giác \\(ABC\\) vuông tại \\(A\\), \\(BC=%d\\) cm, \\(M\\) là trung điểm \\(BC\\). Khi đó \\(MA=%d\\) cm.' % (h, c), ans=ok,
                ee='\\(M\\) is equidistant from \\(A, B, C\\): \\(MA=MB=%d\\) cm.' % (h // 2), ev='\\(M\\) cách đều \\(A, B, C\\): \\(MA=MB=%d\\) cm.' % (h // 2))

def b35_short(r, lv):
    q = b35_circ(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (đơn vị cm)', key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

def b35_short2(r, lv):
    t = PICK(r, TRI2); a, b, c = t; h = 2 * r.randint(4, 20)
    return dict(en='Triangle \\(%s\\) is right-angled at \\(%s\\) and \\(%s=%d\\) cm. Find the distance from the common point of its perpendicular bisectors to \\(%s\\) (cm).' % (t, a, b + c, h, a),
                vi='Tam giác \\(%s\\) vuông tại \\(%s\\), \\(%s=%d\\) cm. Tính khoảng cách từ giao điểm ba đường trung trực đến \\(%s\\) (cm).' % (t, a, b + c, h, a), key=str(h // 2),
                ee='It is the midpoint of \\(%s\\): distance \\(%d\\) cm.' % (b + c, h // 2), ev='Đó là trung điểm của \\(%s\\): khoảng cách \\(%d\\) cm.' % (b + c, h // 2))

L35_GROUPS = [[('mcq', b35_altitude), ('mcq', b35_circ), ('mcq', b35_position)], [('tf', TFQ(TF35)), ('tf', b35_tf_calc)], [('short', b35_short), ('short', b35_short2)],
              [('mcq', b35_altitude), ('mcq', b35_circ), ('mcq', b35_altitude)], [('mcq', b35_position), ('mcq', b35_right), ('mcq', b35_circ)],
              [('mcq', b35_right), ('mcq', b35_position), ('mcq', b35_iso)], [('mcq', b35_well), ('mcq', b35_iso), ('mcq', b35_position)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
