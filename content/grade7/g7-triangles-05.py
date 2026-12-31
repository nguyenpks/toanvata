# -*- coding: utf-8 -*-
"""Nội dung bài g7-triangles-05 = Toán 7 KNTT, Bài 35: Sự đồng quy của ba đường trung trực, ba đường cao trong một tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 9 – Lesson 35 (tr. 123–126)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7f
from fig_g7 import pt, hid, seg, line

LID = 'g7-triangles-05'
CH = 'Quan hệ giữa các yếu tố trong một tam giác'
TOPIC = ('Relationships in a Triangle', CH)
ensure_vocab([
 ('g7-altitude', 'altitude (of a triangle)', 'đường cao của tam giác', CH, 'AD is an altitude: AD is perpendicular to BC.', ''),
 ('g7-orthocenter', 'orthocenter', 'trực tâm (của tam giác)', CH, 'The three altitudes meet at the orthocenter H.', ''),
 ('g7-circumcenter', 'circumcenter', 'giao điểm ba đường trung trực', CH, 'The circumcenter O is equidistant from the three vertices.', ''),
])
load_vocab()

A, B, C = (1.5, 3.2), (0.0, 0.0), (4.4, 0.0)
ax, ay = A; bx, by = B; cx, cy = C
Dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
O = (((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / Dd,
     ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / Dd)
H = (ax + bx + cx - 2 * O[0], ay + by + cy - 2 * O[1])
assert abs(math.dist(O, A) - math.dist(O, B)) < 1e-9 and abs(math.dist(O, A) - math.dist(O, C)) < 1e-9
r3 = lambda v: round(v, 3)
mid = lambda p, q: (r3((p[0] + q[0]) / 2), r3((p[1] + q[1]) / 2))
FIG1 = GEO({'view': [-0.8, 5.2, -1.6, 3.6], 'steps': [
  pt('A', *A, off=[0, 10]), pt('B', *B, off=[-10, -8]), pt('C', *C, off=[8, -8]), pt('O', r3(O[0]), r3(O[1]), off=[10, -4]),
  hid('m1', *mid(B, C)), hid('m2', *mid(C, A)), hid('m3', *mid(A, B)),
  {'type': 'circle', 'center': 'O', 'through': 'A'}, seg('A', 'B'), seg('B', 'C'), seg('C', 'A'),
  line('m1', 'O', strokeColor='#c2410c', dash=2), line('m2', 'O', strokeColor='#c2410c', dash=2), line('m3', 'O', strokeColor='#c2410c', dash=2)]},
  cap=('The perpendicular bisectors meet at \\(O\\): \\(OA=OB=OC\\); the circle with centre \\(O\\) passes through \\(A, B, C\\).', 'Ba đường trung trực cắt nhau tại \\(O\\): \\(OA=OB=OC\\); đường tròn tâm \\(O\\) đi qua \\(A, B, C\\).'),
  alt=('Perpendicular bisectors and the circle through A, B, C', ''), height=300)
FIG2 = GEO({'view': [-0.6, 5.0, -0.7, 3.6], 'steps': [
  pt('A', *A, off=[0, 10]), pt('B', *B, off=[-10, -8]), pt('C', *C, off=[8, -8]), seg('A', 'B'), seg('B', 'C'), seg('C', 'A'),
  {'type': 'altitude', 'from': 'A', 'to': ['B', 'C'], 'foot': 'D', 'footName': 'D'}, {'type': 'altitude', 'from': 'B', 'to': ['C', 'A'], 'foot': 'E', 'footName': 'E'},
  {'type': 'altitude', 'from': 'C', 'to': ['A', 'B'], 'foot': 'F', 'footName': 'F'}, pt('H', r3(H[0]), r3(H[1]), off=[10, 4])]},
  cap=('The altitudes \\(AD, BE, CF\\) meet at the orthocenter \\(H\\).', 'Ba đường cao \\(AD, BE, CF\\) cắt nhau tại trực tâm \\(H\\).'),
  alt=('Three altitudes meeting at the orthocenter H', ''), height=280)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 16, 34', 'Bài 16, 34'))
goals = [
 (r'know that the three perpendicular bisectors meet at a point equidistant from the three vertices;', r'biết ba [[đường trung trực|đường trung trực của đoạn thẳng]] của tam giác cùng đi qua một điểm cách đều ba đỉnh;'),
 (r'recognize altitudes and the orthocenter;', r'nhận biết [[đường cao|đường cao của tam giác]] và [[trực tâm|trực tâm (của tam giác)]];'),
 (r'locate these points in acute, right and obtuse triangles; solve equal-distance problems.', r'xác định vị trí các điểm này trong tam giác nhọn, vuông, tù; giải bài toán tìm điểm cách đều.')]
vocab = [
 (r'<b>perpendicular bisector</b>; <b>circumcenter</b> \(O\); <b>circumcircle</b>.', r'[[Đường trung trực|đường trung trực của đoạn thẳng]]; [[giao điểm ba đường trung trực]] \(O\); [[đường tròn ngoại tiếp|đường tròn ngoại tiếp (tam giác, đa giác)]].'),
 (r'<b>altitude</b>; <b>orthocenter</b> \(H\).', r'[[Đường cao|đường cao của tam giác]]; [[trực tâm|trực tâm (của tam giác)]] \(H\).')]
phrases = [
 (r'<b>O lies on the perpendicular bisector of AB, so OA = OB.</b>', r'\(O\) thuộc đường trung trực của \(AB\) nên \(OA=OB\).'),
 (r'<b>The orthocenter of an obtuse triangle lies outside the triangle.</b>', r'Trực tâm của tam giác tù nằm ngoài tam giác.'),
 (r'<b>In a right triangle the circumcenter is the midpoint of the hypotenuse.</b>', r'Trong tam giác vuông, giao điểm ba đường trung trực là trung điểm cạnh huyền.')]
review = T(r'<b>Lesson 16.</b> A point on the perpendicular bisector of a segment is equidistant from its endpoints.', r'<b>Bài 16.</b> Điểm thuộc đường trung trực của một đoạn thẳng thì cách đều hai đầu mút.')

theory = '<h3>35.1 %s</h3>' % TI('Perpendicular bisectors', 'Ba đường trung trực')
theory += BOX('blue', ('Theorem', 'Định lí'),
  T(r'The three perpendicular bisectors of the sides of a triangle meet at one point \(O\), which is equidistant from the three vertices: \(OA=OB=OC\). \(O\) is the centre of the circle through \(A, B, C\) (the <b>circumcircle</b>).', r'Ba đường trung trực của tam giác cùng đi qua một điểm \(O\), điểm này cách đều ba đỉnh: \(OA=OB=OC\). \(O\) là tâm của đường tròn đi qua \(A, B, C\) (<b>đường tròn ngoại tiếp</b> tam giác).'),
  T(r'Why? \(O\) on the bisectors of \(AB\) and \(AC\) gives \(OA=OB\), \(OA=OC\); hence \(OB=OC\), so \(O\) is also on the bisector of \(BC\).', r'Vì sao? \(O\) thuộc trung trực của \(AB\), \(AC\) nên \(OA=OB\), \(OA=OC\); do đó \(OB=OC\), nên \(O\) cũng thuộc trung trực của \(BC\).'))
theory += FIG1
theory += '<h3>35.2 %s</h3>' % TI('Altitudes', 'Ba đường cao')
theory += BOX('mint', ('Theorem', 'Định lí'),
  T(r'An <b>altitude</b> of a triangle is the perpendicular segment from a vertex to the line containing the opposite side. The three altitudes (or their lines) meet at one point \(H\), the <b>orthocenter</b>.', r'<b>Đường cao</b> của tam giác là đoạn vuông góc kẻ từ một đỉnh đến đường thẳng chứa cạnh đối diện. Ba đường cao (hoặc các đường thẳng chứa chúng) cùng đi qua một điểm \(H\) gọi là <b>trực tâm</b>.'))
theory += FIG2
theory += BOX('yellow', ('Positions', 'Vị trí'),
  T(r'Acute triangle: \(O\) and \(H\) inside. Right triangle: \(H\) at the right-angle vertex, \(O\) at the midpoint of the hypotenuse. Obtuse triangle: \(O\) and \(H\) outside.', r'Tam giác nhọn: \(O\), \(H\) nằm trong tam giác. Tam giác vuông: \(H\) trùng đỉnh góc vuông, \(O\) là trung điểm cạnh huyền. Tam giác tù: \(O\), \(H\) nằm ngoài tam giác.'),
  T(r'Isosceles triangle at \(A\): the median from \(A\) is also an altitude, an angle bisector and the perpendicular bisector of \(BC\). Equilateral triangle: \(G, I, O, H\) coincide.', r'Tam giác cân tại \(A\): đường trung tuyến xuất phát từ \(A\) đồng thời là đường cao, đường phân giác và đường trung trực của \(BC\). Tam giác đều: \(G, I, O, H\) trùng nhau.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Equal distances to the vertices', 'Cách đều ba đỉnh'),
  T(r'The perpendicular bisectors of triangle \(PQR\) meet at \(O\) and \(OP=6.5\) cm. Find \(OQ\), \(OR\). If a point \(X\) satisfies \(XP=XQ\), on which line does \(X\) lie?', r'Ba đường trung trực của tam giác \(PQR\) cắt nhau tại \(O\), \(OP=6{,}5\) cm. Tính \(OQ\), \(OR\). Nếu điểm \(X\) thỏa mãn \(XP=XQ\) thì \(X\) nằm trên đường nào?'),
  ('\\(O\\) is equidistant from the vertices.', '\\(O\\) cách đều ba đỉnh.'),
  [T(r'\(OQ=OR=OP=6.5\) cm. \(X\) lies on the perpendicular bisector of \(PQ\).', r'\(OQ=OR=OP=6{,}5\) cm. \(X\) nằm trên đường trung trực của \(PQ\).')],
  T(r'6.5 cm; the perpendicular bisector of \(PQ\).', r'6,5 cm; đường trung trực của \(PQ\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Right triangle', 'Tam giác vuông'),
  T(r'Triangle \(ABC\) is right-angled at \(A\), \(BC=14\) cm, \(M\) is the midpoint of \(BC\). Locate the orthocenter; explain why \(M\) is the common point of the perpendicular bisectors and find \(MA\).', r'Tam giác \(ABC\) vuông tại \(A\), \(BC=14\) cm, \(M\) là trung điểm \(BC\). Xác định trực tâm; giải thích vì sao \(M\) là giao điểm ba đường trung trực và tính \(MA\).'),
  ('\\(AB\\perp AC\\).', '\\(AB\\perp AC\\).'),
  [T(r'\(AB\) and \(AC\) are altitudes, so the orthocenter is \(A\).', r'\(AB\) và \(AC\) là hai đường cao nên trực tâm là \(A\).'),
   T(r'The common point of the perpendicular bisectors of a right triangle is the midpoint of the hypotenuse, so it is \(M\) and \(MA=MB=MC=7\) cm.', r'Giao điểm ba đường trung trực của tam giác vuông là trung điểm cạnh huyền, tức là \(M\), và \(MA=MB=MC=7\) cm.')],
  T(r'\(H=A\); \(MA=7\) cm.', r'\(H\equiv A\); \(MA=7\) cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Where is the orthocenter?', 'Trực tâm ở đâu?'),
  T(r'Say whether the orthocenter lies inside, on or outside the triangle: a) an acute triangle; b) a right triangle; c) an obtuse triangle.', r'Trực tâm nằm trong, trên cạnh hay ngoài tam giác: a) tam giác nhọn; b) tam giác vuông; c) tam giác tù.'),
  ('Sketch each case.', 'Vẽ phác từng trường hợp.'),
  [T(r'a) inside; b) at the vertex of the right angle; c) outside (the altitudes from the acute vertices fall on the extensions of the sides).', r'a) bên trong; b) tại đỉnh góc vuông; c) bên ngoài (đường cao kẻ từ các đỉnh góc nhọn rơi trên phần kéo dài của cạnh).')],
  T(r'Inside; at a vertex; outside.', r'Trong; tại một đỉnh; ngoài.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Isosceles triangle', 'Tam giác cân'),
  T(r'Triangle \(ABC\) is isosceles at \(A\); the altitude from \(A\) meets \(BC\) at \(M\). Show that \(BM=CM\) and that \(O\) and \(H\) lie on \(AM\).', r'Tam giác \(ABC\) cân tại \(A\); đường cao kẻ từ \(A\) cắt \(BC\) tại \(M\). Chứng minh \(BM=CM\) và \(O\), \(H\) nằm trên \(AM\).'),
  ('Right triangles \\(ABM\\), \\(ACM\\).', 'Hai tam giác vuông \\(ABM\\), \\(ACM\\).'),
  [T(r'Right triangles \(ABM\) and \(ACM\) have \(AB=AC\) (hypotenuses) and \(AM\) common, so they are congruent (HL): \(BM=CM\).', r'Hai tam giác vuông \(ABM\), \(ACM\) có \(AB=AC\) (cạnh huyền), \(AM\) chung nên bằng nhau (cạnh huyền – cạnh góc vuông): \(BM=CM\).'),
   T(r'So \(AM\) is the perpendicular bisector of \(BC\) (contains \(O\)) and an altitude (contains \(H\)).', r'Vậy \(AM\) là đường trung trực của \(BC\) (chứa \(O\)) và là đường cao (chứa \(H\)).')],
  T(r'\(O, H\in AM\).', r'\(O, H\in AM\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A well for three houses', 'Đào giếng cho ba nhà'),
  T(r'Three houses are at points \(A, B, C\) not on one line. Where should a well be dug so that it is the same distance from the three houses? How can you find the point with a ruler and set square?', r'Ba ngôi nhà ở ba điểm \(A, B, C\) không thẳng hàng. Đào giếng ở đâu để giếng cách đều ba nhà? Tìm điểm đó bằng thước và ê ke như thế nào?'),
  ('Equal distances to the vertices.', 'Cách đều ba đỉnh.'),
  [T(r'The well must be at \(O\), the common point of the perpendicular bisectors of triangle \(ABC\).', r'Giếng phải ở \(O\), giao điểm ba đường trung trực của tam giác \(ABC\).'),
   T(r'Draw the perpendicular bisectors of two sides (midpoint + perpendicular line); they meet at \(O\). The third one automatically passes through \(O\).', r'Vẽ đường trung trực của hai cạnh (trung điểm + đường vuông góc); giao điểm là \(O\). Đường trung trực thứ ba tự động đi qua \(O\).')],
  T(r'At \(O\).', r'Tại \(O\).'))

_SETS = sp_g7f.BANK(sp_g7f.L35_GROUPS, start=1, seeds=(7351, 7352, 7353))
practice = LEVEL_PRACTICE(sp_g7f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Equidistant from the sides vs. from the vertices:</b> \(I\) (bisectors) – sides; \(O\) (perpendicular bisectors) – vertices.', r'<b>Cách đều ba cạnh và cách đều ba đỉnh:</b> \(I\) (phân giác) – ba cạnh; \(O\) (trung trực) – ba đỉnh.'),
 (r'<b>Median vs. altitude:</b> a median goes to the midpoint, an altitude is perpendicular to the opposite side.', r'<b>Trung tuyến và đường cao:</b> trung tuyến đi đến trung điểm, đường cao vuông góc với cạnh đối diện.'),
 (r'<b>Obtuse triangles:</b> extend the sides – some altitudes fall outside.', r'<b>Tam giác tù:</b> phải kéo dài cạnh – một số đường cao nằm ngoài tam giác.')]
summary = [
 (r'Perpendicular bisectors meet at \(O\): \(OA=OB=OC\).', r'Ba đường trung trực cắt nhau tại \(O\): \(OA=OB=OC\).'),
 (r'Altitudes meet at the orthocenter \(H\).', r'Ba đường cao cắt nhau tại trực tâm \(H\).'),
 (r'Acute: inside; right: \(H\) at the right-angle vertex, \(O\) at the midpoint of the hypotenuse; obtuse: outside.', r'Nhọn: bên trong; vuông: \(H\) ở đỉnh góc vuông, \(O\) ở trung điểm cạnh huyền; tù: bên ngoài.'),
 (r'Key English: perpendicular bisector, circumcenter, circumcircle, altitude, orthocenter.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đường trung trực|đường trung trực của đoạn thẳng]], [[giao điểm ba đường trung trực]], [[đường cao|đường cao của tam giác]], [[trực tâm|trực tâm (của tam giác)]].')]
checks = [
 (r'I can use the point equidistant from the three vertices.', r'Em vận dụng được điểm cách đều ba đỉnh.'),
 (r'I can recognize altitudes and the orthocenter.', r'Em nhận biết được đường cao và trực tâm.'),
 (r'I can locate the special points in different triangles.', r'Em xác định được vị trí các điểm đặc biệt trong các loại tam giác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Perpendicular Bisectors and Altitudes', title_vi='Sự đồng quy của ba đường trung trực, ba đường cao trong một tam giác', topic=TOPIC,
       folder='triangles', file='perpendicular-bisectors-altitudes', catalog_title_vi='Ba đường trung trực, ba đường cao',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Perpendicular bisectors meet at a point equidistant from the vertices; altitudes and the orthocenter; positions in acute, right, obtuse triangles.', level='Basic', minutes=45,
       description_vi='Bài 35 – Ba đường trung trực đồng quy tại điểm cách đều ba đỉnh; đường cao, trực tâm; vị trí trong tam giác nhọn, vuông, tù.',
       tags_vi=['đường trung trực', 'trực tâm'], prerequisites=['g7-triangles-04'], tags=['perpendicular bisector', 'orthocenter'], order=350)
