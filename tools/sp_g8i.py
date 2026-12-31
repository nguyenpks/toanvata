# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương X. Một số hình khối trong thực tiễn (Bài 38–39).
S_xq = p·d (p: nửa chu vi đáy, d: trung đoạn); V = (1/3)·S·h. Không rút gọn căn (Q7): đáy tam giác đều cho sẵn diện tích."""
from fractions import Fraction as F
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, vn
from sp_g8c import E, V, fr

def fin(v): v = F(v); return 10 % v.denominator == 0 or v.denominator == 4
from sp_g8e import Q

def U(v, u='cm', p=''): return '%s\\text{ %s}%s' % (vn(v), u, ('^%s' % p) if p else '')
def opts(good, bads, u='cm', p=''):
    out = []
    for b in bads:
        if b != good and b > 0 and fin(b) and b not in out: out.append(b)
    return U(good, u, p), [U(b, u, p) for b in out[:3]]

TRI = ['S.ABC', 'S.MNP', 'S.DEF', 'O.ABC', 'S.HIK', 'A.BCD']
SQ = ['S.ABCD', 'S.MNPQ', 'S.EFGH', 'O.ABCD', 'S.KLMN', 'T.ABCD', 'O.MNPQ', 'T.EFGH']
OBJ3 = [('a decorative lamp', 'một chiếc đèn trang trí'), ('a paper box', 'một hộp giấy'), ('a souvenir', 'một món quà lưu niệm'), ('a wooden block', 'một khối gỗ'), ('a glass paperweight', 'một cái chặn giấy bằng thủy tinh')]
OBJ3 += [('a candle', 'một cây nến'), ('a chocolate', 'một viên sô-cô-la')]
OBJ4 = [('a gift box', 'một hộp quà'), ('a model roof', 'một mô hình mái nhà'), ('a lamp shade', 'một chao đèn'), ('a candle', 'một cây nến'), ('a crystal paperweight', 'một cái chặn giấy pha lê'), ('a toy tent', 'một chiếc lều đồ chơi')]

def _nm(r, lst):
    s = PICK(r, lst); ap, base = s.split('.'); return s, ap, base

# =====================================================================================================
# BÀI 38. HÌNH CHÓP TAM GIÁC ĐỀU
# =====================================================================================================
def b38_parts(r, lv):
    s, S, b = _nm(r, TRI); A, B, C = b; H = 'H' if 'H' not in s else 'G'; M = 'M' if 'M' not in s else 'I' if 'I' not in s else 'J'
    kinds = [('%s%s' % (S, M), ('the slant height', 'trung đoạn')), ('%s%s' % (S, H), ('the height', 'đường cao')), ('%s%s' % (S, A), ('a lateral edge', 'một cạnh bên')),
             ('%s%s' % (B, C), ('a base edge', 'một cạnh đáy'))]
    seg, good = PICK(r, kinds); bad = [k[1] for k in kinds if k[0] != seg]
    return Q('In the regular triangular pyramid \\(%s\\), \\(%s\\) is the centroid of \\(%s\\) and \\(%s\\) is the midpoint of \\(%s%s\\). The segment \\(%s\\) is' % (s, H, b, M, B, C, seg),
             'Trong hình chóp tam giác đều \\(%s\\), \\(%s\\) là trọng tâm tam giác \\(%s\\), \\(%s\\) là trung điểm \\(%s%s\\). Đoạn \\(%s\\) là' % (s, H, b, M, B, C, seg),
             tx(*good), [tx(*x) for x in bad],
             'Height: from the apex to the centroid of the base; slant height: from the apex to the midpoint of a base edge.', 'Đường cao: từ đỉnh đến trọng tâm đáy; trung đoạn: từ đỉnh đến trung điểm một cạnh đáy.')

def b38_count(r, lv):
    s, S, b = _nm(r, TRI)
    what = PICK(r, [('faces', 'mặt', 4), ('edges', 'cạnh', 6), ('vertices', 'đỉnh', 4), ('lateral faces', 'mặt bên', 3), ('lateral edges', 'cạnh bên', 3)])
    good = what[2]; bads = [x for x in [3, 4, 5, 6, 8] if x != good]
    r.shuffle(bads)
    return Q('How many %s does the regular triangular pyramid \\(%s\\) have?' % (what[0], s), 'Hình chóp tam giác đều \\(%s\\) có bao nhiêu %s?' % (s, what[1]),
             str(good), [str(x) for x in bads[:3]], '4 vertices, 6 edges (3 base edges, 3 lateral edges), 4 faces (1 base, 3 lateral faces).', '4 đỉnh, 6 cạnh (3 cạnh đáy, 3 cạnh bên), 4 mặt (1 đáy, 3 mặt bên).')

def b38_fact(r, lv):
    s, S, b = _nm(r, TRI)
    good = PICK(r, [('the lateral faces are congruent isosceles triangles', 'các mặt bên là những tam giác cân bằng nhau'), ('the base is an equilateral triangle', 'đáy là tam giác đều'),
                    ('the lateral edges are equal', 'các cạnh bên bằng nhau')])
    bads = [('the base is a square', 'đáy là hình vuông'), ('the lateral faces are rectangles', 'các mặt bên là hình chữ nhật'), ('the height is equal to a lateral edge', 'đường cao bằng cạnh bên'),
            ('the slant height is equal to a base edge', 'trung đoạn bằng cạnh đáy')]
    r.shuffle(bads)
    return Q('Which statement about the regular triangular pyramid \\(%s\\) is correct?' % s, 'Khẳng định nào về hình chóp tam giác đều \\(%s\\) là đúng?' % s,
             tx(*good), [tx(*x) for x in bads[:3]], 'A regular triangular pyramid: equilateral base, equal lateral edges, congruent isosceles lateral faces.', 'Hình chóp tam giác đều: đáy là tam giác đều, các cạnh bên bằng nhau, các mặt bên là tam giác cân bằng nhau.')

def b38_sxq(r, lv):
    a = PICK(r, [4, 6, 8, 10, 12, 14, 16, 20]); d = PICK(r, [5, 6, 7, 9, 10, 12, 15]); p = F(3 * a, 2); S = p * d
    if 12 * d * d <= a * a: raise AssertionError        # trung đoạn phải lớn hơn bán kính đường tròn nội tiếp đáy
    ob = PICK(r, OBJ3)
    g, b = opts(S, [3 * a * d, a * d, S + a * a, F(a * d, 2)], 'cm', '2')
    return Q(E('%(ob)s has the shape of a regular triangular pyramid with base edge %(a)s cm and slant height %(d)s cm. Find its lateral area.', ob=ob[0][0].upper() + ob[0][1:], a=a, d=d),
             V('%(ob)s có dạng hình chóp tam giác đều, cạnh đáy %(a)s cm, trung đoạn %(d)s cm. Tính diện tích xung quanh.', ob=ob[1][0].upper() + ob[1][1:], a=a, d=d), g, b,
             E('\\(p=\\dfrac{3\\cdot %(a)s}{2}=%(p)s\\); \\(S_{xq}=p\\cdot d=%(p)s\\cdot %(d)s=%(S)s\\) cm².', a=a, p=p, d=d, S=S),
             V('\\(p=\\dfrac{3\\cdot %(a)s}{2}=%(p)s\\); \\(S_{xq}=p\\cdot d=%(p)s\\cdot %(d)s=%(S)s\\) cm².', a=a, p=p, d=d, S=S))

def b38_vol(r, lv):
    S = PICK(r, [12, 15, 18, 21, 24, 27, 36, 43.3, 48, 60]); h = PICK(r, [5, 6, 8, 9, 10, 12, 15]); S = F(str(S)); Vv = S * h / 3
    if Vv.denominator > 10: raise AssertionError
    ob = PICK(r, OBJ3)
    g, b = opts(Vv, [S * h, S * h / 2, Vv + S, S * h * 3], 'cm', '3')
    return Q(E('%(ob)s has the shape of a regular triangular pyramid. Its base has area %(S)s cm² and its height is %(h)s cm. Find its volume.', ob=ob[0][0].upper() + ob[0][1:], S=S, h=h),
             V('%(ob)s có dạng hình chóp tam giác đều, diện tích đáy %(S)s cm², chiều cao %(h)s cm. Tính thể tích.', ob=ob[1][0].upper() + ob[1][1:], S=S, h=h), g, b,
             E('\\(V=\\dfrac{1}{3}S\\cdot h=\\dfrac{1}{3}\\cdot %(S)s\\cdot %(h)s=%(V)s\\) cm³.', S=S, h=h, V=Vv), V('\\(V=\\dfrac{1}{3}S\\cdot h=\\dfrac{1}{3}\\cdot %(S)s\\cdot %(h)s=%(V)s\\) cm³.', S=S, h=h, V=Vv))

def b38_dfind(r, lv):
    a = PICK(r, [4, 6, 8, 10, 12]); d = PICK(r, [5, 7, 8, 9, 11, 13]); p = F(3 * a, 2); S = p * d; s, _, _ = _nm(r, TRI)
    if 12 * d * d <= a * a: raise AssertionError        # trung đoạn phải lớn hơn bán kính đường tròn nội tiếp đáy
    g, b = opts(F(d), [S / (3 * a), S / a, F(d) + 1, S / (3 * a) * 4], 'cm')
    return Q(E('The regular triangular pyramid \\(%(s)s\\) has lateral area %(S)s cm² and base edge %(a)s cm. Find its slant height.', s=s, S=S, a=a),
             V('Hình chóp tam giác đều \\(%(s)s\\) có diện tích xung quanh %(S)s cm², cạnh đáy %(a)s cm. Tính trung đoạn.', s=s, S=S, a=a), g, b,
             E('\\(p=%(p)s\\); \\(d=S_{xq}:p=%(S)s:%(p)s=%(d)s\\) cm.', p=p, S=S, d=d), V('\\(p=%(p)s\\); \\(d=S_{xq}:p=%(S)s:%(p)s=%(d)s\\) cm.', p=p, S=S, d=d))

def b38_hfind(r, lv):
    S = PICK(r, [12, 15, 18, 24, 27, 30, 36]); h = PICK(r, [4, 5, 6, 8, 10, 12]); Vv = F(S * h, 3); s, _, _ = _nm(r, TRI)
    g, b = opts(F(h), [Vv / S, F(h) * 3, F(h) + 3, F(h) * 2], 'cm')
    return Q(E('The regular triangular pyramid \\(%(s)s\\) has volume %(V)s cm³ and base area %(S)s cm². Find its height.', s=s, V=Vv, S=S),
             V('Hình chóp tam giác đều \\(%(s)s\\) có thể tích %(V)s cm³, diện tích đáy %(S)s cm². Tính chiều cao.', s=s, V=Vv, S=S), g, b,
             E('\\(h=\\dfrac{3V}{S}=\\dfrac{3\\cdot %(V)s}{%(S)s}=%(h)s\\) cm.', V=Vv, S=S, h=h), V('\\(h=\\dfrac{3V}{S}=\\dfrac{3\\cdot %(V)s}{%(S)s}=%(h)s\\) cm.', V=Vv, S=S, h=h))

TRIP = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25), (4, 3, 5), (12, 5, 13), (8, 6, 10)]

def b38_slant(r, lv):
    # cần b > a/√3 và d > a/(2√3) để hình chóp tồn tại
    hb, d, b = PICK(r, [t for t in TRIP if t != (12, 5, 13)]); a = 2 * hb; s, S, base = _nm(r, TRI)
    g, b2 = opts(F(d), [F(b - hb), F(b + hb), F(d * d), F(d + 1)], 'cm')
    return Q(E('The regular triangular pyramid \\(%(s)s\\) has base edge %(a)s cm and lateral edge %(b)s cm. Find its slant height.', s=s, a=a, b=b),
             V('Hình chóp tam giác đều \\(%(s)s\\) có cạnh đáy %(a)s cm, cạnh bên %(b)s cm. Tính trung đoạn.', s=s, a=a, b=b), g, b2,
             E('A lateral face is isosceles; its altitude from the apex halves the base edge: \\(d^2=%(b)s^2-%(hb)s^2=%(d2)s\\Rightarrow d=%(d)s\\) cm.', b=b, hb=hb, d2=d * d, d=d),
             V('Mặt bên là tam giác cân; đường cao từ đỉnh chia đôi cạnh đáy: \\(d^2=%(b)s^2-%(hb)s^2=%(d2)s\\Rightarrow d=%(d)s\\) cm.', b=b, hb=hb, d2=d * d, d=d))

def b38_fold(r, lv):
    L = PICK(r, [12, 16, 20, 24, 30, 36, 40]); a = L // 2; what = PICK(r, [('the length of each edge', 'độ dài mỗi cạnh', a), ('the perimeter of the base', 'chu vi đáy', 3 * a)])
    g, b = opts(F(what[2]), [F(L), F(what[2] * 2), F(what[2]) / 2 if what[2] % 2 == 0 else F(what[2] + 3), F(what[2] + 2)], 'cm')
    return Q(E('An equilateral paper triangle with side %(L)s cm is folded along its three midlines to make a regular triangular pyramid. Find %(w)s of the pyramid.', L=L, w=what[0]),
             V('Một tờ giấy hình tam giác đều cạnh %(L)s cm được gấp theo ba đường trung bình thành một hình chóp tam giác đều. Tính %(w)s của hình chóp.', L=L, w=what[1]), g, b,
             E('Each midline is half a side: every edge is \\(%(L)s:2=%(a)s\\) cm.', L=L, a=a), V('Mỗi đường trung bình bằng nửa cạnh: mọi cạnh dài \\(%(L)s:2=%(a)s\\) cm.', L=L, a=a))

def b38_total(r, lv):
    a = PICK(r, [4, 6, 8, 10]); d = PICK(r, [5, 6, 8, 9, 10]); Sb = {4: F('6.9'), 6: F('15.6'), 8: F('27.7'), 10: F('43.3')}[a]; Sx = F(3 * a, 2) * d; T = Sx + Sb
    if 12 * d * d <= a * a: raise AssertionError        # trung đoạn phải lớn hơn bán kính đường tròn nội tiếp đáy
    g, b = opts(T, [Sx, 3 * a * d + Sb, Sx + 3 * Sb, a * d + Sb], 'cm', '2')
    return Q(E('A regular triangular pyramid has base edge %(a)s cm, slant height %(d)s cm and base area about %(Sb)s cm². Find its total surface area.', a=a, d=d, Sb=Sb),
             V('Hình chóp tam giác đều có cạnh đáy %(a)s cm, trung đoạn %(d)s cm, diện tích đáy khoảng %(Sb)s cm². Tính diện tích toàn phần.', a=a, d=d, Sb=Sb), g, b,
             E('\\(S_{xq}=%(p)s\\cdot %(d)s=%(Sx)s\\); \\(S_{tp}=%(Sx)s+%(Sb)s=%(T)s\\) cm².', p=F(3 * a, 2), d=d, Sx=Sx, Sb=Sb, T=T),
             V('\\(S_{xq}=%(p)s\\cdot %(d)s=%(Sx)s\\); \\(S_{tp}=%(Sx)s+%(Sb)s=%(T)s\\) cm².', p=F(3 * a, 2), d=d, Sx=Sx, Sb=Sb, T=T))

TF38 = [('The base of a regular triangular pyramid is an equilateral triangle.', 'Đáy của hình chóp tam giác đều là tam giác đều.', True),
        ('The lateral faces of a regular triangular pyramid are equilateral triangles.', 'Các mặt bên của hình chóp tam giác đều luôn là tam giác đều.', False),
        ('The lateral area of a regular pyramid equals the semiperimeter of the base times the slant height.', 'Diện tích xung quanh của hình chóp đều bằng nửa chu vi đáy nhân với trung đoạn.', True),
        ('The volume of a pyramid equals the base area times the height.', 'Thể tích hình chóp bằng diện tích đáy nhân chiều cao.', False),
        ('The slant height is always longer than the height of a regular pyramid.', 'Trung đoạn của hình chóp đều luôn dài hơn đường cao.', True),
        ('A regular triangular pyramid has 6 edges.', 'Hình chóp tam giác đều có 6 cạnh.', True),
        ('The foot of the height of a regular triangular pyramid is a vertex of the base.', 'Chân đường cao của hình chóp tam giác đều là một đỉnh của đáy.', False)]

def b38_tf(r, lv):
    e, v, a = PICK(r, TF38)
    return dict(en=e, vi=v, ans=a, ee='\\(S_{xq}=p\\cdot d\\); \\(V=\\dfrac{1}{3}S\\cdot h\\); the height meets the base at its centroid.', ev='\\(S_{xq}=p\\cdot d\\); \\(V=\\dfrac{1}{3}S\\cdot h\\); chân đường cao là trọng tâm đáy.')

def b38_tf_calc(r, lv):
    a = PICK(r, [4, 6, 8, 10]); d = PICK(r, [5, 7, 9]); S = F(3 * a, 2) * d; ok = r.random() < .5; c = S if ok else 3 * a * d
    if 12 * d * d <= a * a: raise AssertionError        # trung đoạn phải lớn hơn bán kính đường tròn nội tiếp đáy
    return dict(en=E('A regular triangular pyramid with base edge %(a)s cm and slant height %(d)s cm has lateral area %(c)s cm².', a=a, d=d, c=c),
                vi=V('Hình chóp tam giác đều có cạnh đáy %(a)s cm, trung đoạn %(d)s cm thì có diện tích xung quanh %(c)s cm².', a=a, d=d, c=c), ans=ok,
                ee=E('\\(S_{xq}=%(p)s\\cdot %(d)s=%(S)s\\) cm².', p=F(3 * a, 2), d=d, S=S), ev=V('\\(S_{xq}=%(p)s\\cdot %(d)s=%(S)s\\) cm².', p=F(3 * a, 2), d=d, S=S))

def _short(q, u_en, u_vi):
    return dict(en=q['en'] + ' (in %s)' % u_en, vi=q['vi'] + ' (theo %s)' % u_vi, key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'])

def b38_short(r, lv): return _short(b38_sxq(r, lv), 'cm²', 'cm²')
def b38_short_v(r, lv): return _short(b38_vol(r, lv), 'cm³', 'cm³')

L38_GROUPS = [[('mcq', b38_parts), ('mcq', b38_count), ('mcq', b38_fact)], [('tf', b38_tf), ('tf', b38_tf_calc)], [('short', b38_short), ('short', b38_short_v)],
              [('mcq', b38_parts), ('mcq', b38_count), ('mcq', b38_parts)], [('mcq', b38_sxq), ('mcq', b38_vol), ('mcq', b38_sxq)],
              [('mcq', b38_dfind), ('mcq', b38_hfind), ('mcq', b38_slant)], [('mcq', b38_fold), ('mcq', b38_total), ('mcq', b38_vol)]]

# =====================================================================================================
# BÀI 39. HÌNH CHÓP TỨ GIÁC ĐỀU
# =====================================================================================================
def b39_parts(r, lv):
    s, S, b = _nm(r, SQ); A, B, C, D = b; O = 'O' if 'O' not in s else 'I'; M = 'M' if 'M' not in s else 'J'
    kinds = [('%s%s' % (S, M), ('the slant height', 'trung đoạn')), ('%s%s' % (S, O), ('the height', 'đường cao')), ('%s%s' % (S, C), ('a lateral edge', 'một cạnh bên')),
             ('%s%s' % (A, B), ('a base edge', 'một cạnh đáy')), ('%s%s' % (A, C), ('a diagonal of the base', 'một đường chéo của đáy'))]
    seg, good = PICK(r, kinds); bad = [k[1] for k in kinds if k[0] != seg]; r.shuffle(bad)
    return Q('In the regular quadrilateral pyramid \\(%s\\), \\(%s\\) is the intersection of the diagonals of the base and \\(%s\\) is the midpoint of \\(%s%s\\). The segment \\(%s\\) is' % (s, O, M, C, D, seg),
             'Trong hình chóp tứ giác đều \\(%s\\), \\(%s\\) là giao điểm hai đường chéo của đáy, \\(%s\\) là trung điểm \\(%s%s\\). Đoạn \\(%s\\) là' % (s, O, M, C, D, seg),
             tx(*good), [tx(*x) for x in bad[:3]],
             'Height: apex to the center of the base; slant height: apex to the midpoint of a base edge.', 'Đường cao: từ đỉnh đến tâm đáy; trung đoạn: từ đỉnh đến trung điểm một cạnh đáy.')

def b39_count(r, lv):
    s, S, b = _nm(r, SQ)
    what = PICK(r, [('faces', 'mặt', 5), ('edges', 'cạnh', 8), ('vertices', 'đỉnh', 5), ('lateral faces', 'mặt bên', 4), ('lateral edges', 'cạnh bên', 4)])
    good = what[2]; bads = [x for x in [4, 5, 6, 8, 9, 12] if x != good]; r.shuffle(bads)
    return Q('How many %s does the regular quadrilateral pyramid \\(%s\\) have?' % (what[0], s), 'Hình chóp tứ giác đều \\(%s\\) có bao nhiêu %s?' % (s, what[1]),
             str(good), [str(x) for x in bads[:3]], '5 vertices, 8 edges (4 base edges, 4 lateral edges), 5 faces (1 square base, 4 lateral faces).', '5 đỉnh, 8 cạnh (4 cạnh đáy, 4 cạnh bên), 5 mặt (1 đáy hình vuông, 4 mặt bên).')

def b39_fact(r, lv):
    s, S, b = _nm(r, SQ)
    good = PICK(r, [('the base is a square', 'đáy là hình vuông'), ('the four lateral faces are congruent isosceles triangles', 'bốn mặt bên là những tam giác cân bằng nhau'),
                    ('the foot of the height is the intersection of the diagonals of the base', 'chân đường cao là giao điểm hai đường chéo của đáy')])
    bads = [('the base is a rectangle that is not a square', 'đáy là hình chữ nhật không vuông'), ('the lateral faces are equilateral triangles in every case', 'các mặt bên luôn là tam giác đều'),
            ('the lateral edges are perpendicular to the base', 'các cạnh bên vuông góc với đáy'), ('the slant height equals the lateral edge', 'trung đoạn bằng cạnh bên')]
    r.shuffle(bads)
    ph = PICK(r, [('Which statement about the regular quadrilateral pyramid \\(%s\\) is correct?', 'Khẳng định nào về hình chóp tứ giác đều \\(%s\\) là đúng?'),
                  ('Choose the correct statement for the regular quadrilateral pyramid \\(%s\\).', 'Chọn khẳng định đúng về hình chóp tứ giác đều \\(%s\\).')])
    return Q(ph[0] % s, ph[1] % s,
             tx(*good), [tx(*x) for x in bads[:3]], 'Square base, equal lateral edges, congruent isosceles lateral faces; the height meets the base at its center.', 'Đáy hình vuông, các cạnh bên bằng nhau, các mặt bên là tam giác cân bằng nhau; chân đường cao là tâm đáy.')

def b39_sxq(r, lv):
    a = PICK(r, [4, 5, 6, 8, 10, 12, 15, 20]); d = PICK(r, [5, 6, 7, 9, 10, 12, 13]); S = 2 * a * d
    if 2 * d <= a: raise AssertionError                  # trung đoạn phải lớn hơn nửa cạnh đáy
    ob = PICK(r, OBJ4)
    g, b = opts(F(S), [F(4 * a * d), F(a * d), F(S + a * a), F(2 * a * d + 4 * a)], 'cm', '2')
    return Q(E('%(ob)s has the shape of a regular quadrilateral pyramid with base edge %(a)s cm and slant height %(d)s cm. Find its lateral area.', ob=ob[0][0].upper() + ob[0][1:], a=a, d=d),
             V('%(ob)s có dạng hình chóp tứ giác đều, cạnh đáy %(a)s cm, trung đoạn %(d)s cm. Tính diện tích xung quanh.', ob=ob[1][0].upper() + ob[1][1:], a=a, d=d), g, b,
             E('\\(p=\\dfrac{4\\cdot %(a)s}{2}=%(p)s\\); \\(S_{xq}=%(p)s\\cdot %(d)s=%(S)s\\) cm².', a=a, p=2 * a, d=d, S=S), V('\\(p=\\dfrac{4\\cdot %(a)s}{2}=%(p)s\\); \\(S_{xq}=%(p)s\\cdot %(d)s=%(S)s\\) cm².', a=a, p=2 * a, d=d, S=S))

def b39_stp(r, lv):
    a = PICK(r, [4, 6, 8, 10, 12]); d = PICK(r, [5, 7, 9, 10, 13]); Sx = 2 * a * d; T = Sx + a * a; s, _, _ = _nm(r, SQ)
    if 2 * d <= a: raise AssertionError                  # trung đoạn phải lớn hơn nửa cạnh đáy
    g, b = opts(F(T), [F(Sx), F(4 * a * d + a * a), F(Sx + 4 * a), F(a * d + a * a)], 'cm', '2')
    return Q(E('The regular quadrilateral pyramid \\(%(s)s\\) has base edge %(a)s cm and slant height %(d)s cm. Find its total surface area.', s=s, a=a, d=d),
             V('Hình chóp tứ giác đều \\(%(s)s\\) có cạnh đáy %(a)s cm, trung đoạn %(d)s cm. Tính diện tích toàn phần.', s=s, a=a, d=d), g, b,
             E('\\(S_{xq}=%(p)s\\cdot %(d)s=%(Sx)s\\); \\(S_{tp}=%(Sx)s+%(a)s^2=%(T)s\\) cm².', p=2 * a, d=d, Sx=Sx, a=a, T=T), V('\\(S_{xq}=%(p)s\\cdot %(d)s=%(Sx)s\\); \\(S_{tp}=%(Sx)s+%(a)s^2=%(T)s\\) cm².', p=2 * a, d=d, Sx=Sx, a=a, T=T))

def b39_vol(r, lv):
    a = PICK(r, [3, 4, 5, 6, 8, 9, 10, 12]); h = PICK(r, [3, 4, 5, 6, 7, 9, 10, 12]); Vv = F(a * a * h, 3)
    if Vv.denominator != 1: raise AssertionError
    ob = PICK(r, OBJ4)
    g, b = opts(Vv, [F(a * a * h), F(a * h, 3) if (a * h) % 3 == 0 else F(a * h), Vv * 2, F(a * a * h, 2)], 'cm', '3')
    return Q(E('%(ob)s has the shape of a regular quadrilateral pyramid with base edge %(a)s cm and height %(h)s cm. Find its volume.', ob=ob[0][0].upper() + ob[0][1:], a=a, h=h),
             V('%(ob)s có dạng hình chóp tứ giác đều, cạnh đáy %(a)s cm, chiều cao %(h)s cm. Tính thể tích.', ob=ob[1][0].upper() + ob[1][1:], a=a, h=h), g, b,
             E('\\(V=\\dfrac{1}{3}\\cdot %(a)s^2\\cdot %(h)s=%(V)s\\) cm³.', a=a, h=h, V=Vv), V('\\(V=\\dfrac{1}{3}\\cdot %(a)s^2\\cdot %(h)s=%(V)s\\) cm³.', a=a, h=h, V=Vv))

def b39_dfind(r, lv):
    a = PICK(r, [4, 5, 6, 8, 10, 12]); d = PICK(r, [5, 6, 7, 9, 11]); S = 2 * a * d; s, _, _ = _nm(r, SQ)
    if 2 * d <= a: raise AssertionError                  # trung đoạn phải lớn hơn nửa cạnh đáy
    g, b = opts(F(d), [F(S, 4 * a), F(S, a), F(S - a * a, 2 * a) if S > a * a else F(d + 2), F(d + 1)], 'cm')
    return Q(E('The regular quadrilateral pyramid \\(%(s)s\\) has lateral area %(S)s cm² and base edge %(a)s cm. Find its slant height.', s=s, S=S, a=a),
             V('Hình chóp tứ giác đều \\(%(s)s\\) có diện tích xung quanh %(S)s cm², cạnh đáy %(a)s cm. Tính trung đoạn.', s=s, S=S, a=a), g, b,
             E('\\(p=%(p)s\\); \\(d=%(S)s:%(p)s=%(d)s\\) cm.', p=2 * a, S=S, d=d), V('\\(p=%(p)s\\); \\(d=%(S)s:%(p)s=%(d)s\\) cm.', p=2 * a, S=S, d=d))

def b39_slant(r, lv):
    hb, h, d = PICK(r, TRIP); a = 2 * hb; s, S, base = _nm(r, SQ)
    g, b = opts(F(d), [F(h + hb), F(d + 1), F(a + h), F(abs(h - hb)) if h != hb else F(d + 2)], 'cm')
    return Q(E('The regular quadrilateral pyramid \\(%(s)s\\) has base edge %(a)s cm and height %(h)s cm. Find its slant height.', s=s, a=a, h=h),
             V('Hình chóp tứ giác đều \\(%(s)s\\) có cạnh đáy %(a)s cm, chiều cao %(h)s cm. Tính trung đoạn.', s=s, a=a, h=h), g, b,
             E('The height, half a base edge and the slant height form a right triangle: \\(d^2=%(h)s^2+%(hb)s^2=%(d2)s\\Rightarrow d=%(d)s\\) cm.', h=h, hb=hb, d2=d * d, d=d),
             V('Đường cao, nửa cạnh đáy và trung đoạn tạo thành tam giác vuông: \\(d^2=%(h)s^2+%(hb)s^2=%(d2)s\\Rightarrow d=%(d)s\\) cm.', h=h, hb=hb, d2=d * d, d=d))

def b39_big(r, lv):
    a, h = PICK(r, [(30, 20), (36, 20), (24, 15), (21, 10), (15, 8), (18, 12), (27, 10), (33, 20)]); Vv = F(a * a * h, 3)
    ob = PICK(r, [('A glass pyramid', 'Một kim tự tháp bằng kính'), ('A stone pyramid', 'Một kim tự tháp bằng đá'), ('A pyramid-shaped monument', 'Một công trình hình chóp')])
    g, b = opts(Vv, [F(a * a * h), Vv * 2, F(a * h), F(a * a * h, 2)], 'm', '3')
    return Q(E('%(ob)s is a regular quadrilateral pyramid with base edge %(a)s m and height %(h)s m. Find its volume.', ob=ob[0], a=a, h=h),
             V('%(ob)s có dạng hình chóp tứ giác đều, cạnh đáy %(a)s m, chiều cao %(h)s m. Tính thể tích.', ob=ob[1], a=a, h=h), g, b,
             E('\\(V=\\dfrac{1}{3}\\cdot %(a)s^2\\cdot %(h)s=%(V)s\\) m³.', a=a, h=h, V=Vv), V('\\(V=\\dfrac{1}{3}\\cdot %(a)s^2\\cdot %(h)s=%(V)s\\) m³.', a=a, h=h, V=Vv))

def b39_cost(r, lv):
    a = PICK(r, [2, 3, 4, 5, 6]); d = PICK(r, [2, 3, 4, 5]); c = PICK(r, [50, 60, 80, 100, 120]); S = 2 * a * d; T = S * c
    if 2 * d <= a: raise AssertionError                  # trung đoạn phải lớn hơn nửa cạnh đáy
    ob = PICK(r, [('the four lateral faces of a pyramid-shaped roof', 'bốn mặt bên của một mái nhà hình chóp tứ giác đều'), ('the outside of a tent (without the floor)', 'mặt ngoài một chiếc lều (không có đáy)'),
                  ('the four lateral faces of a pyramid-shaped kiosk roof', 'bốn mặt bên của mái ki-ốt hình chóp tứ giác đều')])
    g = '%s\\text{ thousand VND}' % T
    return Q(E('To cover %(ob)s – a regular quadrilateral pyramid with base edge %(a)s m and slant height %(d)s m – material costs %(c)s thousand VND per m². What is the total cost?', ob=ob[0], a=a, d=d, c=c),
             V('Để phủ %(ob)s – có cạnh đáy %(a)s m, trung đoạn %(d)s m – vật liệu giá %(c)s nghìn đồng mỗi m². Tổng chi phí là bao nhiêu?', ob=ob[1], a=a, d=d, c=c),
             tx('%d thousand VND' % T, '%d nghìn đồng' % T),
             [tx('%d thousand VND' % x, '%d nghìn đồng' % x) for x in dict.fromkeys([4 * a * d * c, a * d * c, (S + a * a) * c]) if x != T][:3],
             E('\\(S_{xq}=2\\cdot %(a)s\\cdot %(d)s=%(S)s\\) m²; cost \\(%(S)s\\cdot %(c)s=%(T)s\\) thousand VND.', a=a, d=d, S=S, c=c, T=T),
             V('\\(S_{xq}=2\\cdot %(a)s\\cdot %(d)s=%(S)s\\) m²; chi phí \\(%(S)s\\cdot %(c)s=%(T)s\\) nghìn đồng.', a=a, d=d, S=S, c=c, T=T))

def b39_design(r, lv):
    while True:
        a1, h1 = PICK(r, [(6, 8), (6, 9), (9, 4), (12, 3), (6, 4), (8, 6), (10, 3), (4, 9), (12, 4)]); a2, h2 = PICK(r, [(6, 8), (6, 9), (9, 4), (12, 3), (6, 4), (8, 6), (10, 3), (4, 9), (12, 4)])
        if (a1, h1) != (a2, h2): break
    v1, v2 = F(a1 * a1 * h1, 3), F(a2 * a2 * h2, 3)
    if v1 == v2: good = tx('They hold the same amount (%s cm³ each)' % vn(v1), 'Hai hộp chứa được như nhau (cùng %s cm³)' % vn(v1)); bads = [tx('Design A', 'Phương án A'), tx('Design B', 'Phương án B'), tx('Cannot be determined', 'Không xác định được')]
    else:
        w = 'A' if v1 > v2 else 'B'; o = 'B' if w == 'A' else 'A'
        good = tx('Design %s (%s cm³ compared with %s cm³)' % (w, vn(max(v1, v2)), vn(min(v1, v2))), 'Phương án %s (%s cm³ so với %s cm³)' % (w, vn(max(v1, v2)), vn(min(v1, v2))))
        bads = [tx('Design %s (%s cm³ compared with %s cm³)' % (o, vn(max(v1, v2)), vn(min(v1, v2))), 'Phương án %s (%s cm³ so với %s cm³)' % (o, vn(max(v1, v2)), vn(min(v1, v2)))),
                tx('They hold the same amount', 'Hai hộp chứa được như nhau'), tx('Cannot be determined', 'Không xác định được')]
    return Q(E('Pyramid Design Challenge: gift box A is a regular square pyramid with base edge %(a1)s cm and height %(h1)s cm; box B has base edge %(a2)s cm and height %(h2)s cm. Which box holds more?', a1=a1, h1=h1, a2=a2, h2=h2),
             V('Thiết kế hộp quà hình chóp tứ giác đều: phương án A cạnh đáy %(a1)s cm, chiều cao %(h1)s cm; phương án B cạnh đáy %(a2)s cm, chiều cao %(h2)s cm. Hộp nào chứa được nhiều hơn?', a1=a1, h1=h1, a2=a2, h2=h2),
             good, bads, E('\\(V_A=\\dfrac{1}{3}\\cdot %(a1)s^2\\cdot %(h1)s=%(v1)s\\), \\(V_B=\\dfrac{1}{3}\\cdot %(a2)s^2\\cdot %(h2)s=%(v2)s\\) (cm³).', a1=a1, h1=h1, v1=v1, a2=a2, h2=h2, v2=v2),
             V('\\(V_A=\\dfrac{1}{3}\\cdot %(a1)s^2\\cdot %(h1)s=%(v1)s\\), \\(V_B=\\dfrac{1}{3}\\cdot %(a2)s^2\\cdot %(h2)s=%(v2)s\\) (cm³).', a1=a1, h1=h1, v1=v1, a2=a2, h2=h2, v2=v2))

TF39 = [('The base of a regular quadrilateral pyramid is a square.', 'Đáy của hình chóp tứ giác đều là hình vuông.', True),
        ('A regular quadrilateral pyramid has 8 edges and 5 faces.', 'Hình chóp tứ giác đều có 8 cạnh và 5 mặt.', True),
        ('The total surface area of a pyramid equals its lateral area.', 'Diện tích toàn phần của hình chóp bằng diện tích xung quanh.', False),
        ('A regular quadrilateral pyramid has 4 vertices.', 'Hình chóp tứ giác đều có 4 đỉnh.', False),
        ('If the base edge and the height are both doubled, the volume of the pyramid is doubled.', 'Nếu cạnh đáy và chiều cao cùng tăng gấp đôi thì thể tích hình chóp tăng gấp đôi.', False),
        ('A pyramid and a prism with the same base and the same height: the volume of the pyramid is one third of the volume of the prism.', 'Hình chóp và hình lăng trụ có cùng đáy và cùng chiều cao thì thể tích hình chóp bằng một phần ba thể tích hình lăng trụ.', True)]

def b39_tf(r, lv):
    e, v, a = PICK(r, TF39)
    return dict(en=e, vi=v, ans=a, ee='\\(S_{xq}=p\\cdot d\\), \\(S_{tp}=S_{xq}+S_{\\text{base}}\\), \\(V=\\dfrac{1}{3}S\\cdot h\\).', ev='\\(S_{xq}=p\\cdot d\\), \\(S_{tp}=S_{xq}+S_{\\text{đáy}}\\), \\(V=\\dfrac{1}{3}S\\cdot h\\).')

def b39_tf_calc(r, lv):
    a = PICK(r, [3, 6, 9]); h = PICK(r, [4, 5, 8, 10]); Vv = F(a * a * h, 3); ok = r.random() < .5; c = Vv if ok else a * a * h
    return dict(en=E('A regular quadrilateral pyramid with base edge %(a)s cm and height %(h)s cm has volume %(c)s cm³.', a=a, h=h, c=c),
                vi=V('Hình chóp tứ giác đều có cạnh đáy %(a)s cm, chiều cao %(h)s cm thì có thể tích %(c)s cm³.', a=a, h=h, c=c), ans=ok,
                ee=E('\\(V=\\dfrac{1}{3}\\cdot %(a)s^2\\cdot %(h)s=%(V)s\\) cm³.', a=a, h=h, V=Vv), ev=V('\\(V=\\dfrac{1}{3}\\cdot %(a)s^2\\cdot %(h)s=%(V)s\\) cm³.', a=a, h=h, V=Vv))

def b39_short(r, lv): return _short(b39_stp(r, lv), 'cm²', 'cm²')
def b39_short_v(r, lv): return _short(b39_vol(r, lv), 'cm³', 'cm³')

L39_GROUPS = [[('mcq', b39_parts), ('mcq', b39_count), ('mcq', b39_fact)], [('tf', b39_tf), ('tf', b39_tf_calc)], [('short', b39_short), ('short', b39_short_v)],
              [('mcq', b39_parts), ('mcq', b39_count), ('mcq', b39_fact)], [('mcq', b39_sxq), ('mcq', b39_stp), ('mcq', b39_vol)],
              [('mcq', b39_dfind), ('mcq', b39_slant), ('mcq', b39_vol)], [('mcq', b39_big), ('mcq', b39_cost), ('mcq', b39_design)]]
