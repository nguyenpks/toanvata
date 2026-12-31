# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương X. Một số hình khối trong thực tiễn (Bài 36–37).
Bám theo TLTA Toán 7 (2026), Lesson 36–37 (đáp án tr. 133) và SGK KNTT 7. Không dùng định lí Pythagore."""
from fractions import Fraction as F
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ

def U(v, u): return '%s\\text{ %s}' % (vn(F(v)), u)
def cm2(v): return '%s\\text{ cm}^2' % vn(F(v))
def cm3(v): return '%s\\text{ cm}^3' % vn(F(v))
def m2(v): return '%s\\text{ m}^2' % vn(F(v))
def m3(v): return '%s\\text{ m}^3' % vn(F(v))
def opts(f, good, bads): return f(good), [f(b) for b in bads if b != good and b > 0]

# =====================================================================================================
# BÀI 36. HÌNH HỘP CHỮ NHẬT VÀ HÌNH LẬP PHƯƠNG
# =====================================================================================================
def b36_count(r, lv):
    k = PICK(r, [('vertices', 'đỉnh', 8), ('edges', 'cạnh', 12), ('faces', 'mặt', 6), ('diagonals', 'đường chéo', 4)]); s = PICK(r, [('cuboid', 'hình hộp chữ nhật'), ('cube', 'hình lập phương')])
    nm = PICK(r, NAMES); ob = PICK(r, [('a shoe box', 'một hộp giày'), ('a brick', 'một viên gạch'), ('a dice-shaped box', 'một hộp hình xúc xắc'), ('a fish tank', 'một bể cá'), ('a matchbox', 'một bao diêm')])
    return Q4('%s looks at %s, which has the shape of a %s. How many %s does a %s have?' % (nm, ob[0], s[0], k[0], s[0]), 'Bạn %s quan sát %s có dạng %s. %s có bao nhiêu %s?' % (nm, ob[1], s[1], s[1][0].upper() + s[1][1:], k[1]),
              str(k[2]), [str(x) for x in [8, 12, 6, 4, 3] if x != k[2]][:3], 'A %s has 8 vertices, 12 edges, 6 faces and 4 diagonals.' % s[0], '%s có 8 đỉnh, 12 cạnh, 6 mặt, 4 đường chéo.' % (s[1][0].upper() + s[1][1:]))

def b36_name(r, lv):
    k = PICK(r, ['diag', 'edge', 'face'])
    if k == 'diag':
        g = PICK(r, ["AC'", "BD'", "CA'", "DB'"]); bads = ["AC", "AB'", "A'C'", "BC'", "AD'"]
        return Q4("In the cuboid \\(ABCD.A'B'C'D'\\), which segment is a diagonal of the cuboid?", "Trong hình hộp chữ nhật \\(ABCD.A'B'C'D'\\), đoạn nào là một đường chéo của hình hộp?",
                  g, r.sample(bads, 3), "A diagonal joins two opposite vertices, e.g. \\(AC'\\), \\(BD'\\), \\(CA'\\), \\(DB'\\).", "Đường chéo nối hai đỉnh đối nhau, ví dụ \\(AC'\\), \\(BD'\\), \\(CA'\\), \\(DB'\\).")
    if k == 'edge':
        e = PICK(r, [("AA'", ["BB'", "CC'", "DD'"]), ("AB", ["DC", "A'B'", "D'C'"]), ("AD", ["BC", "A'D'", "B'C'"])]); g = PICK(r, e[1])
        bads = [x for x in ["AC", "AB'", "BD", "A'C'", "AD'", "BC'"] if x != g]
        return Q4("In the cuboid \\(ABCD.A'B'C'D'\\), which edge is equal to \\(%s\\)?" % e[0], "Trong hình hộp chữ nhật \\(ABCD.A'B'C'D'\\), cạnh nào bằng cạnh \\(%s\\)?" % e[0], g, r.sample(bads, 3),
                  'The four parallel edges of a cuboid are equal.', 'Bốn cạnh song song của hình hộp chữ nhật bằng nhau.')
    f = PICK(r, [("ABCD", "A'B'C'D'"), ("ABB'A'", "DCC'D'"), ("ADD'A'", "BCC'B'")])
    bads = [x for x in ["ABCD", "A'B'C'D'", "ABB'A'", "DCC'D'", "ADD'A'", "BCC'B'"] if x not in f]
    return Q4("In the cuboid \\(ABCD.A'B'C'D'\\), which face is opposite (and equal to) the face \\(%s\\)?" % f[0], "Trong hình hộp chữ nhật \\(ABCD.A'B'C'D'\\), mặt nào đối diện (và bằng) mặt \\(%s\\)?" % f[0], f[1], r.sample(bads, 3),
              'Opposite faces of a cuboid are equal rectangles.', 'Hai mặt đối diện của hình hộp chữ nhật là hai hình chữ nhật bằng nhau.')

def _dims(r): return r.randint(3, 15), r.randint(2, 10), r.randint(2, 12)

def b36_lat(r, lv):
    a, b, h = _dims(r); k = PICK(r, ['cuboid', 'cube'])
    if k == 'cube':
        S = 4 * a * a; g, bb = opts(cm2, S, [6 * a * a, a ** 3, 4 * a, 2 * a * a])
        return Q4('Find the lateral area of a cube with edge %d cm.' % a, 'Tính diện tích xung quanh của hình lập phương có cạnh %d cm.' % a, g, bb,
                  '\\(S_{xq}=4a^2=4\\cdot %d^2=%d\\) cm².' % (a, S), '\\(S_{xq}=4a^2=4\\cdot %d^2=%d\\) cm².' % (a, S))
    S = 2 * (a + b) * h; g, bb = opts(cm2, S, [a * b * h, 2 * (a * b + b * h + a * h), (a + b) * h, 2 * a * b])
    return Q4('A cuboid has length %d cm, width %d cm and height %d cm. Find its lateral area.' % (a, b, h), 'Hình hộp chữ nhật có chiều dài %d cm, chiều rộng %d cm, chiều cao %d cm. Tính diện tích xung quanh.' % (a, b, h), g, bb,
              '\\(S_{xq}=2(a+b)h=2(%d+%d)\\cdot %d=%d\\) cm².' % (a, b, h, S), '\\(S_{xq}=2(a+b)h=2(%d+%d)\\cdot %d=%d\\) cm².' % (a, b, h, S))

def b36_vol(r, lv):
    a, b, h = _dims(r); k = PICK(r, ['cuboid', 'cube'])
    if k == 'cube':
        V = a ** 3; g, bb = opts(cm3, V, [3 * a, a * a, 6 * a * a, 4 * a * a])
        return Q4('Find the volume of a cube with edge %d cm.' % a, 'Tính thể tích hình lập phương có cạnh %d cm.' % a, g, bb, '\\(V=a^3=%d^3=%d\\) cm³.' % (a, V), '\\(V=a^3=%d^3=%d\\) cm³.' % (a, V))
    V = a * b * h; g, bb = opts(cm3, V, [2 * (a + b) * h, a + b + h, a * b, (a * b + b * h + a * h)])
    return Q4('Find the volume of a cuboid with dimensions %d cm, %d cm and %d cm.' % (a, b, h), 'Tính thể tích hình hộp chữ nhật có ba kích thước %d cm, %d cm, %d cm.' % (a, b, h), g, bb,
              '\\(V=abc=%d\\cdot %d\\cdot %d=%d\\) cm³.' % (a, b, h, V), '\\(V=abc=%d\\cdot %d\\cdot %d=%d\\) cm³.' % (a, b, h, V))

def b36_total(r, lv):
    a, b, h = _dims(r); T = 2 * (a + b) * h + 2 * a * b
    g, bb = opts(cm2, T, [2 * (a + b) * h, 2 * (a + b) * h + a * b, a * b * h, T + 2 * b * h])
    return Q4('A closed box (cuboid) is %d cm long, %d cm wide and %d cm high. How much cardboard is needed to make it (total area of the six faces)?' % (a, b, h),
              'Một hộp có nắp dạng hình hộp chữ nhật dài %d cm, rộng %d cm, cao %d cm. Cần bao nhiêu bìa để làm hộp (tổng diện tích sáu mặt)?' % (a, b, h), g, bb,
              '\\(2(%d+%d)\\cdot %d+2\\cdot %d\\cdot %d=%d\\) cm².' % (a, b, h, a, b, T), '\\(2(%d+%d)\\cdot %d+2\\cdot %d\\cdot %d=%d\\) cm².' % (a, b, h, a, b, T))

def b36_find(r, lv):
    a, b, h = _dims(r); k = PICK(r, ['h', 'cube', 'cubeS'])
    if k == 'h':
        V = a * b * h
        return Q4('A cuboid has volume %d cm³, length %d cm and width %d cm. Find its height.' % (V, a, b), 'Hình hộp chữ nhật có thể tích %d cm³, chiều dài %d cm, chiều rộng %d cm. Tính chiều cao.' % (V, a, b),
                  '%d\\text{ cm}' % h, ['%s\\text{ cm}' % vn(x) for x in [F(V, a + b), F(V, 2 * (a + b)), F(h * 2), F(h + 1)] if x != h],
                  '\\(h=\\dfrac{V}{ab}=\\dfrac{%d}{%d\\cdot %d}=%d\\) cm.' % (V, a, b, h), '\\(h=\\dfrac{V}{ab}=\\dfrac{%d}{%d\\cdot %d}=%d\\) cm.' % (V, a, b, h))
    a = r.randint(2, 10)
    if k == 'cube':
        V = a ** 3
        return Q4('A cube has volume %d cm³. Find its edge.' % V, 'Hình lập phương có thể tích %d cm³. Tính độ dài cạnh.' % V, '%d\\text{ cm}' % a, ['%s\\text{ cm}' % vn(x) for x in [F(V, 3), F(V, 6), F(a + 1), F(a * a)] if x != a],
                  '\\(%d^3=%d\\), so the edge is %d cm.' % (a, V, a), '\\(%d^3=%d\\) nên cạnh dài %d cm.' % (a, V, a))
    S = 4 * a * a
    return Q4('A cube has lateral area %d cm². Find its edge.' % S, 'Hình lập phương có diện tích xung quanh %d cm². Tính độ dài cạnh.' % S, '%d\\text{ cm}' % a, ['%s\\text{ cm}' % vn(x) for x in [F(S, 4), F(S, 6), F(a + 1), F(2 * a)] if x != a],
              '\\(4a^2=%d\\Rightarrow a^2=%d\\Rightarrow a=%d\\) cm.' % (S, a * a, a), '\\(4a^2=%d\\Rightarrow a^2=%d\\Rightarrow a=%d\\) cm.' % (S, a * a, a))

def b36_paint(r, lv):
    a, b = r.randint(4, 7), r.randint(3, 6); h = PICK(r, [F(3), F('3.2'), F('3.5')]); dw = PICK(r, [F(4), F(5), F('5.5'), F(6)]); p = PICK(r, [20, 25, 30])
    S = 2 * (a + b) * h - dw; k = PICK(r, ['area', 'cost'])
    if k == 'area':
        g, bb = opts(m2, S, [2 * (a + b) * h, 2 * (a + b) * h + a * b - dw, (a + b) * h - dw, a * b * h])
        return Q4('A room is %d m long, %d m wide and %s m high. The doors and windows cover %s m². What area of the four walls must be painted?' % (a, b, vn(h), vn(dw)),
                  'Một căn phòng dài %d m, rộng %d m, cao %s m. Cửa ra vào và cửa sổ chiếm %s m². Diện tích bốn bức tường cần sơn là bao nhiêu?' % (a, b, vn(h), vn(dw)), g, bb,
                  '\\(2(%d+%d)\\cdot %s-%s=%s\\) m².' % (a, b, vn(h), vn(dw), vn(S)), '\\(2(%d+%d)\\cdot %s-%s=%s\\) m².' % (a, b, vn(h), vn(dw), vn(S)))
    C = S * p
    if C.denominator != 1: raise AssertionError
    return Q4('A room is %d m long, %d m wide and %s m high; doors and windows cover %s m². Painting costs %d thousand VND per m². How much does it cost to paint the four walls?' % (a, b, vn(h), vn(dw), p),
              'Một căn phòng dài %d m, rộng %d m, cao %s m; cửa chiếm %s m². Tiền sơn là %d nghìn đồng mỗi mét vuông. Sơn bốn bức tường hết bao nhiêu tiền?' % (a, b, vn(h), vn(dw), p),
              tx('%s thousand VND' % vn(C), '%s nghìn đồng' % vn(C)), [tx('%s thousand VND' % vn(x), '%s nghìn đồng' % vn(x)) for x in [2 * (a + b) * h * p, (S + dw) * p + a * b * p, S * p / 2]],
              'Area \\(%s\\) m²; cost \\(%s\\cdot %d=%s\\) thousand VND.' % (vn(S), vn(S), p, vn(C)), 'Diện tích \\(%s\\) m²; tiền \\(%s\\cdot %d=%s\\) nghìn đồng.' % (vn(S), vn(S), p, vn(C)))

def b36_tank(r, lv):
    a, b = PICK(r, [F(2), F('1.5'), F('2.5'), F(3)]), PICK(r, [F(1), F('1.2'), F('1.5'), F(2)]); h = PICK(r, [F(1), F('0.8'), F('1.2'), F('1.5')])
    V = a * b * h; L = V * 1000
    if L.denominator != 1: raise AssertionError
    return Q4('A water tank (cuboid) is %s m long, %s m wide and %s m deep. How many liters of water does it hold when full? (1 m³ = 1 000 L)' % (vn(a), vn(b), vn(h)),
              'Một bể nước dạng hình hộp chữ nhật dài %s m, rộng %s m, sâu %s m. Bể chứa đầy được bao nhiêu lít nước? (1 m³ = 1 000 lít)' % (vn(a), vn(b), vn(h)),
              tx('%s L' % vn(L), '%s lít' % vn(L)), [tx('%s L' % vn(x), '%s lít' % vn(x)) for x in [V * 100, V, 2 * (a + b) * h * 1000]],
              '\\(V=%s\\cdot %s\\cdot %s=%s\\) m³ \\(=%s\\) L.' % (vn(a), vn(b), vn(h), vn(V), vn(L)), '\\(V=%s\\cdot %s\\cdot %s=%s\\) m³ \\(=%s\\) lít.' % (vn(a), vn(b), vn(h), vn(V), vn(L)))

def b36_scale(r, lv):
    k = PICK(r, [2, 3, 4]); what = PICK(r, ['V', 'S'])
    f = k ** 3 if what == 'V' else k ** 2
    a = r.randint(1, 9)
    return Q4('A cube has edge %d cm. If every edge is multiplied by %d, its %s is multiplied by' % (a, k, 'volume' if what == 'V' else 'lateral area'), 'Hình lập phương có cạnh %d cm. Nếu tăng mỗi cạnh lên %d lần thì %s tăng lên bao nhiêu lần?' % (a, k, 'thể tích' if what == 'V' else 'diện tích xung quanh'),
              str(f), [str(x) for x in [k, k ** 2 if what == 'V' else k ** 3, 4 * k, 2 * k + 1] if x != f],
              '\\(%s\\) has %s: factor \\(%d^%d=%d\\).' % ('V=a^3' if what == 'V' else 'S_{xq}=4a^2', 'power 3' if what == 'V' else 'power 2', k, 3 if what == 'V' else 2, f),
              '\\(%s\\) chứa lũy thừa bậc %d: gấp \\(%d^%d=%d\\) lần.' % ('V=a^3' if what == 'V' else 'S_{xq}=4a^2', 3 if what == 'V' else 2, k, 3 if what == 'V' else 2, f))

OBJ = [('a shoe box', 'một hộp giày'), ('a brick', 'một viên gạch'), ('a fish tank', 'một bể cá'), ('a cupboard', 'một tủ đựng đồ'), ('a matchbox', 'một bao diêm'), ('a classroom', 'một phòng học')]
OBJP = [('a tent', 'một chiếc lều'), ('a chocolate box', 'một hộp sô-cô-la'), ('a roof frame', 'một khung mái nhà'), ('a piece of cheese', 'một miếng phô mai'), ('a ramp', 'một con dốc'), ('a road sign post', 'một trụ biển báo')]
def ctx(f, objs, kind):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); o = PICK(r, objs)
        q['en'] = '%s uses a %s to model %s. ' % (nm, kind[0], o[0]) + q['en']; q['vi'] = 'Bạn %s dùng %s để mô tả %s. ' % (nm, kind[1], o[1]) + q['vi']
        return q
    g.__name__ = f.__name__; return g

TF36 = [('A cuboid has 8 vertices, 12 edges and 6 faces.', 'Hình hộp chữ nhật có 8 đỉnh, 12 cạnh, 6 mặt.', True), ('All the faces of a cube are squares.', 'Tất cả các mặt của hình lập phương đều là hình vuông.', True),
        ('The lateral area of a cuboid is \\(2(a+b)h\\).', 'Diện tích xung quanh của hình hộp chữ nhật là \\(2(a+b)h\\).', True), ('The volume of a cube with edge \\(a\\) is \\(6a^2\\).', 'Thể tích hình lập phương cạnh \\(a\\) là \\(6a^2\\).', False),
        ('A cuboid has 6 diagonals.', 'Hình hộp chữ nhật có 6 đường chéo.', False), ('The four diagonals of a cuboid meet at one point.', 'Bốn đường chéo của hình hộp chữ nhật cắt nhau tại một điểm.', True)]

def b36_tf_calc(r, lv):
    a, b, h = _dims(r); V = a * b * h; ok = r.random() < .5; c = V if ok else PICK(r, [2 * (a + b) * h, V + a, a + b + h])
    return dict(en='A cuboid %d cm × %d cm × %d cm has volume %d cm³.' % (a, b, h, c), vi='Hình hộp chữ nhật kích thước %d cm, %d cm, %d cm có thể tích %d cm³.' % (a, b, h, c), ans=c == V,
                ee='\\(V=%d\\cdot %d\\cdot %d=%d\\).' % (a, b, h, V), ev='\\(V=%d\\cdot %d\\cdot %d=%d\\).' % (a, b, h, V))

def b36_short(r, lv):
    a, b, h = _dims(r); k = PICK(r, ['V', 'S'])
    v = a * b * h if k == 'V' else 2 * (a + b) * h
    return dict(en='A cuboid has length %d cm, width %d cm and height %d cm. Find its %s.' % (a, b, h, 'volume (cm³)' if k == 'V' else 'lateral area (cm²)'),
                vi='Hình hộp chữ nhật dài %d cm, rộng %d cm, cao %d cm. Tính %s.' % (a, b, h, 'thể tích (cm³)' if k == 'V' else 'diện tích xung quanh (cm²)'), key=str(v),
                ee='\\(%s=%d\\).' % ('V=abc' if k == 'V' else 'S_{xq}=2(a+b)h', v), ev='\\(%s=%d\\).' % ('V=abc' if k == 'V' else 'S_{xq}=2(a+b)h', v))

b36_name = ctx(b36_name, OBJ, ('cuboid', 'hình hộp chữ nhật'))
L36_GROUPS = [[('mcq', b36_count), ('mcq', b36_name), ('mcq', b36_vol)], [('tf', TFQ(TF36)), ('tf', b36_tf_calc)], [('short', b36_short), ('short', b36_short)],
              [('mcq', b36_name), ('mcq', b36_count), ('mcq', b36_name)], [('mcq', b36_lat), ('mcq', b36_vol), ('mcq', b36_lat)],
              [('mcq', b36_total), ('mcq', b36_find), ('mcq', b36_scale)], [('mcq', b36_paint), ('mcq', b36_tank), ('mcq', b36_find)]]

# =====================================================================================================
# BÀI 37. HÌNH LĂNG TRỤ ĐỨNG TAM GIÁC, HÌNH LĂNG TRỤ ĐỨNG TỨ GIÁC
# =====================================================================================================
def b37_count(r, lv):
    s = PICK(r, [('triangular', 'tam giác', 6, 9, 5, 3), ('quadrilateral', 'tứ giác', 8, 12, 6, 4)]); k = PICK(r, [('vertices', 'đỉnh', 2), ('edges', 'cạnh', 3), ('faces', 'mặt', 4), ('lateral faces', 'mặt bên', 5)])
    v = s[k[2]]; nm = PICK(r, NAMES); ob = PICK(r, [('a chocolate box', 'một hộp sô-cô-la'), ('a tent', 'một chiếc lều'), ('a piece of cheese', 'một miếng phô mai'), ('a roof frame', 'một khung mái nhà'), ('a pencil case', 'một hộp bút')])
    return Q4('%s draws %s as a right %s prism. How many %s does a right %s prism have?' % (nm, ob[0], s[0], k[0], s[0]), 'Bạn %s vẽ %s dạng hình lăng trụ đứng %s. Hình lăng trụ đứng %s có bao nhiêu %s?' % (nm, ob[1], s[1], s[1], k[1]),
              str(v), [str(x) for x in r.sample([x for x in [3, 4, 5, 6, 8, 9, 12] if x != v], 3)],
              'Right %s prism: %d vertices, %d edges, %d faces (%d lateral faces).' % (s[0], s[2], s[3], s[4], s[5]), 'Lăng trụ đứng %s: %d đỉnh, %d cạnh, %d mặt (%d mặt bên).' % (s[1], s[2], s[3], s[4], s[5]))

def b37_parts(r, lv):
    k = PICK(r, ['base', 'lat', 'edge', 'shape'])
    if k == 'base': return Q4("In the right triangular prism \\(ABC.A'B'C'\\), which faces are the two bases?", "Trong hình lăng trụ đứng tam giác \\(ABC.A'B'C'\\), hai mặt đáy là", tx("\\(ABC\\) and \\(A'B'C'\\)", "\\(ABC\\) và \\(A'B'C'\\)"),
                              [tx("\\(ABB'A'\\) and \\(ACC'A'\\)", "\\(ABB'A'\\) và \\(ACC'A'\\)"), tx("\\(ABC\\) and \\(ABB'A'\\)", "\\(ABC\\) và \\(ABB'A'\\)"), tx("\\(BCC'B'\\) and \\(A'B'C'\\)", "\\(BCC'B'\\) và \\(A'B'C'\\)")],
                              'The bases are the two parallel triangles.', 'Hai đáy là hai tam giác song song với nhau.')
    if k == 'lat': return Q4("What shape are the lateral faces of a right prism?", "Các mặt bên của hình lăng trụ đứng là hình gì?", tx('Rectangles', 'Hình chữ nhật'), [tx('Triangles', 'Hình tam giác'), tx('Trapezoids', 'Hình thang'), tx('Any quadrilaterals', 'Tứ giác bất kì')],
                             'The lateral edges are perpendicular to the bases, so the lateral faces are rectangles.', 'Các cạnh bên vuông góc với đáy nên các mặt bên là hình chữ nhật.')
    if k == 'edge': return Q4("In the right triangular prism \\(ABC.A'B'C'\\), which segments are the lateral edges?", "Trong hình lăng trụ đứng tam giác \\(ABC.A'B'C'\\), các cạnh bên là", tx("\\(AA', BB', CC'\\)", "\\(AA', BB', CC'\\)"),
                              [tx("\\(AB, BC, CA\\)", "\\(AB, BC, CA\\)"), tx("\\(A'B', B'C', C'A'\\)", "\\(A'B', B'C', C'A'\\)"), tx("\\(AB', BC', CA'\\)", "\\(AB', BC', CA'\\)")],
                              'The lateral edges join corresponding vertices of the two bases; they are equal and parallel.', 'Các cạnh bên nối các đỉnh tương ứng của hai đáy; chúng bằng nhau và song song.')
    return Q4('The height of a right prism is equal to', 'Chiều cao của hình lăng trụ đứng bằng', tx('the length of a lateral edge', 'độ dài một cạnh bên'), [tx('the perimeter of the base', 'chu vi đáy'), tx('a side of the base', 'một cạnh đáy'), tx('a diagonal of a lateral face', 'đường chéo một mặt bên')],
              'In a right prism the lateral edges are perpendicular to the bases, so each lateral edge is a height.', 'Trong lăng trụ đứng, cạnh bên vuông góc với đáy nên mỗi cạnh bên là một đường cao.')

def b37_lat(r, lv):
    k = PICK(r, ['tri', 'quad']); h = r.randint(4, 20)
    if k == 'tri':
        while True:
            s = sorted(r.sample(range(3, 15), 3))
            if s[0] + s[1] > s[2]: break
        C = sum(s); S = C * h
        return Q4('A right triangular prism has base sides %d cm, %d cm, %d cm and height %d cm. Find its lateral area.' % (s[0], s[1], s[2], h), 'Hình lăng trụ đứng tam giác có các cạnh đáy %d cm, %d cm, %d cm và chiều cao %d cm. Tính diện tích xung quanh.' % (s[0], s[1], s[2], h),
                  '%d\\text{ cm}^2' % S, ['%d\\text{ cm}^2' % x for x in [s[0] * s[1] * h // 2 if s[0] * s[1] * h % 2 == 0 else S + h, C + h, S // 2 if S % 2 == 0 else S + 2 * h, s[0] * s[1] * s[2]] if x != S],
                  '\\(S_{xq}=C\\cdot h=(%d+%d+%d)\\cdot %d=%d\\) cm².' % (s[0], s[1], s[2], h, S), '\\(S_{xq}=C\\cdot h=(%d+%d+%d)\\cdot %d=%d\\) cm².' % (s[0], s[1], s[2], h, S))
    s = [r.randint(3, 12) for _ in range(4)]; C = sum(s); S = C * h
    return Q4('A right quadrilateral prism has base sides %d cm, %d cm, %d cm, %d cm and height %d cm. Find its lateral area.' % (s[0], s[1], s[2], s[3], h), 'Hình lăng trụ đứng tứ giác có các cạnh đáy %d cm, %d cm, %d cm, %d cm và chiều cao %d cm. Tính diện tích xung quanh.' % (s[0], s[1], s[2], s[3], h),
              '%d\\text{ cm}^2' % S, ['%d\\text{ cm}^2' % x for x in [C + h, S * 2, s[0] * s[1] * h, S - h] if x != S],
              '\\(S_{xq}=C\\cdot h=%d\\cdot %d=%d\\) cm².' % (C, h, S), '\\(S_{xq}=C\\cdot h=%d\\cdot %d=%d\\) cm².' % (C, h, S))

def b37_vol(r, lv):
    k = PICK(r, ['right', 'tri', 'trap']); h = r.randint(4, 20)
    if k == 'right':
        a, b = r.randint(3, 12), r.randint(3, 12); S = F(a * b, 2); desc = ('a right triangle with legs %d cm and %d cm' % (a, b), 'tam giác vuông có hai cạnh góc vuông %d cm và %d cm' % (a, b)); wrong = F(a * b)
    elif k == 'tri':
        a, ha = r.randint(4, 14), r.randint(3, 10); S = F(a * ha, 2); desc = ('a triangle with a side of %d cm and the corresponding height %d cm' % (a, ha), 'tam giác có một cạnh %d cm và đường cao tương ứng %d cm' % (a, ha)); wrong = F(a * ha)
    else:
        a, b, ht = r.randint(6, 14), r.randint(2, 6), r.randint(2, 8); S = F((a + b) * ht, 2); desc = ('a trapezoid with bases %d cm, %d cm and height %d cm' % (a, b, ht), 'hình thang có hai đáy %d cm, %d cm và chiều cao %d cm' % (a, b, ht)); wrong = F((a + b) * ht)
    V = S * h
    return Q4('A right prism has a base that is %s. The height of the prism is %d cm. Find its volume.' % (desc[0], h), 'Hình lăng trụ đứng có đáy là %s. Chiều cao lăng trụ là %d cm. Tính thể tích.' % (desc[1], h),
              cm3(V), [cm3(x) for x in [wrong * h, S + h, V / 3, S * h * 2 if S * h * 2 != wrong * h else V + h] if x != V],
              '\\(S_{base}=%s\\) cm², \\(V=S_{base}\\cdot h=%s\\cdot %d=%s\\) cm³.' % (vn(S), vn(S), h, vn(V)), '\\(S_{đáy}=%s\\) cm², \\(V=S_{đáy}\\cdot h=%s\\cdot %d=%s\\) cm³.' % (vn(S), vn(S), h, vn(V)))

def b37_tent(r, lv):
    w, hh, L = PICK(r, [F(2), F('2.4'), F(3), F('3.2')]), PICK(r, [F('1.5'), F('1.8'), F(2), F('1.2')]), PICK(r, [F(3), F(4), F(5), F('2.5')])
    S = w * hh / 2; V = S * L
    return Q4('A camping tent has the shape of a right triangular prism. Its triangular end is %s m wide and %s m high, and the tent is %s m long. Find the space inside the tent.' % (vn(w), vn(hh), vn(L)),
              'Một chiếc lều có dạng hình lăng trụ đứng tam giác. Mặt trước hình tam giác rộng %s m, cao %s m; lều dài %s m. Tính thể tích khoảng không bên trong lều.' % (vn(w), vn(hh), vn(L)),
              m3(V), [m3(x) for x in [w * hh * L, S + L, V / 2, w + hh + L] if x != V],
              '\\(V=\\dfrac{%s\\cdot %s}{2}\\cdot %s=%s\\) m³.' % (vn(w), vn(hh), vn(L), vn(V)), '\\(V=\\dfrac{%s\\cdot %s}{2}\\cdot %s=%s\\) m³.' % (vn(w), vn(hh), vn(L), vn(V)))

def b37_trough(r, lv):
    a, b, ht, L = PICK(r, [F(60), F(80), F(50)]), PICK(r, [F(30), F(40), F(20)]), PICK(r, [F(30), F(40), F(25)]), PICK(r, [F(2), F(3), F('1.5')])
    S = (a + b) * ht / 2 / 10000; V = S * L; Lt = V * 1000
    if Lt.denominator != 1: raise AssertionError
    return Q4('A water trough is a right prism whose cross-section is a trapezoid with bases %s cm and %s cm and height %s cm; the trough is %s m long. How many liters does it hold?' % (vn(a), vn(b), vn(ht), vn(L)),
              'Một máng nước có dạng hình lăng trụ đứng, đáy là hình thang có hai đáy %s cm, %s cm, chiều cao %s cm; máng dài %s m. Máng chứa được bao nhiêu lít nước?' % (vn(a), vn(b), vn(ht), vn(L)),
              tx('%s L' % vn(Lt), '%s lít' % vn(Lt)), [tx('%s L' % vn(x), '%s lít' % vn(x)) for x in [Lt * 2, Lt / 10, Lt * 10] if x != Lt],
              'Base area \\(=\\dfrac{(%s+%s)\\cdot %s}{2}=%s\\) cm² \\(=%s\\) m²; \\(V=%s\\) m³ \\(=%s\\) L.' % (vn(a), vn(b), vn(ht), vn(S * 10000), vn(S), vn(V), vn(Lt)),
              'Diện tích đáy \\(=\\dfrac{(%s+%s)\\cdot %s}{2}=%s\\) cm² \\(=%s\\) m²; \\(V=%s\\) m³ \\(=%s\\) lít.' % (vn(a), vn(b), vn(ht), vn(S * 10000), vn(S), vn(V), vn(Lt)))

def b37_findh(r, lv):
    a, b = r.randint(3, 12), r.randint(3, 12); h = r.randint(3, 15); S = F(a * b, 2); V = S * h
    if V.denominator != 1: raise AssertionError
    return Q4('A right triangular prism has volume %s cm³; its base is a right triangle with legs %d cm and %d cm. Find the height of the prism.' % (vn(V), a, b),
              'Hình lăng trụ đứng tam giác có thể tích %s cm³, đáy là tam giác vuông có hai cạnh góc vuông %d cm và %d cm. Tính chiều cao lăng trụ.' % (vn(V), a, b),
              '%d\\text{ cm}' % h, ['%s\\text{ cm}' % vn(x) for x in [V / (a * b), V / (a + b), F(2 * h), F(h + 2)] if x != h],
              '\\(S_{base}=\\dfrac{%d\\cdot %d}{2}=%s\\); \\(h=\\dfrac{V}{S_{base}}=%d\\) cm.' % (a, b, vn(S), h), '\\(S_{đáy}=\\dfrac{%d\\cdot %d}{2}=%s\\); \\(h=\\dfrac{V}{S_{đáy}}=%d\\) cm.' % (a, b, vn(S), h))

TF37 = [('A right triangular prism has 6 vertices, 9 edges and 5 faces.', 'Hình lăng trụ đứng tam giác có 6 đỉnh, 9 cạnh, 5 mặt.', True), ('The lateral faces of a right prism are rectangles.', 'Các mặt bên của hình lăng trụ đứng là hình chữ nhật.', True),
        ('The lateral area of a right prism equals the perimeter of the base times the height.', 'Diện tích xung quanh của hình lăng trụ đứng bằng chu vi đáy nhân chiều cao.', True),
        ('The volume of a right prism equals the perimeter of the base times the height.', 'Thể tích hình lăng trụ đứng bằng chu vi đáy nhân chiều cao.', False),
        ('A cuboid is a right quadrilateral prism.', 'Hình hộp chữ nhật là một hình lăng trụ đứng tứ giác.', True), ('The two bases of a right prism may be different triangles.', 'Hai đáy của hình lăng trụ đứng có thể là hai tam giác khác nhau.', False)]

def b37_tf_calc(r, lv):
    a, b = r.randint(3, 10), r.randint(3, 10); h = r.randint(3, 12); V = F(a * b * h, 2); ok = r.random() < .5; c = V if ok else F(a * b * h)
    return dict(en='A right prism whose base is a right triangle with legs %d cm, %d cm and whose height is %d cm has volume %s cm³.' % (a, b, h, vn(c)),
                vi='Hình lăng trụ đứng có đáy là tam giác vuông với hai cạnh góc vuông %d cm, %d cm và chiều cao %d cm có thể tích %s cm³.' % (a, b, h, vn(c)), ans=ok,
                ee='\\(V=\\dfrac{%d\\cdot %d}{2}\\cdot %d=%s\\).' % (a, b, h, vn(V)), ev='\\(V=\\dfrac{%d\\cdot %d}{2}\\cdot %d=%s\\).' % (a, b, h, vn(V)))

def b37_short(r, lv):
    q = b37_lat(r, lv); return dict(en=q['en'] + ' (cm²)', vi=q['vi'] + ' (cm²)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

def b37_short2(r, lv):
    a, b, h = r.randint(3, 12), r.randint(2, 12), r.randint(3, 12)
    if a * b % 2: raise AssertionError
    return dict(en='A right prism has a right-triangle base with legs %d cm and %d cm and height %d cm. Find its volume (cm³).' % (a, b, h), vi='Hình lăng trụ đứng có đáy là tam giác vuông với hai cạnh góc vuông %d cm, %d cm, chiều cao %d cm. Tính thể tích (cm³).' % (a, b, h),
                key=str(a * b * h // 2), ee='\\(V=\\dfrac{%d\\cdot %d}{2}\\cdot %d=%d\\).' % (a, b, h, a * b * h // 2), ev='\\(V=\\dfrac{%d\\cdot %d}{2}\\cdot %d=%d\\).' % (a, b, h, a * b * h // 2))

b37_parts = ctx(b37_parts, OBJP, ('right prism', 'hình lăng trụ đứng'))
L37_GROUPS = [[('mcq', b37_count), ('mcq', b37_parts), ('mcq', b37_count)], [('tf', TFQ(TF37)), ('tf', b37_tf_calc)], [('short', b37_short), ('short', b37_short2)],
              [('mcq', b37_parts), ('mcq', b37_count), ('mcq', b37_parts)], [('mcq', b37_lat), ('mcq', b37_vol), ('mcq', b37_lat)],
              [('mcq', b37_vol), ('mcq', b37_findh), ('mcq', b37_tent)], [('mcq', b37_trough), ('mcq', b37_tent), ('mcq', b37_vol)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
