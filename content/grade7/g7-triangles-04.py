# -*- coding: utf-8 -*-
"""Nội dung bài g7-triangles-04 = Toán 7 KNTT, Bài 34: Sự đồng quy của ba đường trung tuyến, ba đường phân giác trong một tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 9 – Lesson 34 (tr. 120–122)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7f
from fig_g7 import pt, hid, seg, ang

LID = 'g7-triangles-04'
CH = 'Quan hệ giữa các yếu tố trong một tam giác'
TOPIC = ('Relationships in a Triangle', CH)
ensure_vocab([
 ('g7-median', 'median (of a triangle)', 'đường trung tuyến của tam giác', CH, 'AM is a median because M is the midpoint of BC.', ''),
 ('g7-centroid', 'centroid', 'trọng tâm (của tam giác)', CH, 'The three medians meet at the centroid G.', ''),
 ('g7-concurrent', 'concurrent (lines)', 'đồng quy', CH, 'The three medians of a triangle are concurrent.', ''),
])
load_vocab()

A, B, C = (1.2, 3.0), (0.0, 0.0), (4.6, 0.0)
mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
a_, b_, c_ = math.dist(B, C), math.dist(C, A), math.dist(A, B)
I = ((a_ * A[0] + b_ * B[0] + c_ * C[0]) / (a_ + b_ + c_), (a_ * A[1] + b_ * B[1] + c_ * C[1]) / (a_ + b_ + c_))
r3 = lambda v: round(v, 3)
M, N, P = mid(B, C), mid(C, A), mid(A, B)
assert abs(math.dist(A, G) - 2 / 3 * math.dist(A, M)) < 1e-9
FIG1 = GEO({'view': [-0.6, 5.2, -0.7, 3.5], 'steps': [
  pt('A', *A, off=[0, 10]), pt('B', *B, off=[-10, -8]), pt('C', *C, off=[8, -8]), pt('M', *M, off=[0, -12]), pt('N', r3(N[0]), r3(N[1]), off=[10, 4]), pt('P', *P, off=[-12, 2]), pt('G', r3(G[0]), r3(G[1]), off=[10, -6]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), seg('A', 'M', strokeColor='#c2410c'), seg('B', 'N', strokeColor='#c2410c'), seg('C', 'P', strokeColor='#c2410c')]},
  cap=('Medians \\(AM, BN, CP\\) meet at the centroid \\(G\\): \\(AG=\\dfrac{2}{3}AM\\).', 'Ba đường trung tuyến \\(AM, BN, CP\\) cùng đi qua trọng tâm \\(G\\): \\(AG=\\dfrac{2}{3}AM\\).'),
  alt=('Three medians meeting at the centroid G', ''), height=270)
FIG2 = GEO({'view': [-0.6, 5.2, -0.7, 3.5], 'steps': [
  pt('A', *A, off=[0, 10]), pt('B', *B, off=[-10, -8]), pt('C', *C, off=[8, -8]), pt('I', r3(I[0]), r3(I[1]), off=[10, 6]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), seg('A', 'I', strokeColor='#046b4d', dash=2), seg('B', 'I', strokeColor='#046b4d', dash=2), seg('C', 'I', strokeColor='#046b4d', dash=2),
  {'type': 'altitude', 'from': 'I', 'to': ['B', 'C'], 'foot': 'D', 'footName': 'D'}, {'type': 'altitude', 'from': 'I', 'to': ['C', 'A'], 'foot': 'E', 'footName': 'E'},
  {'type': 'altitude', 'from': 'I', 'to': ['A', 'B'], 'foot': 'F', 'footName': 'F'}]},
  cap=('The angle bisectors meet at \\(I\\): \\(ID=IE=IF\\).', 'Ba đường phân giác cắt nhau tại \\(I\\): \\(ID=IE=IF\\).'),
  alt=('Three angle bisectors meeting at I', ''), height=270)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 8, 31–33', 'Bài 8, 31–33'))
goals = [
 (r'recognize medians and the centroid; use \(AG=\dfrac{2}{3}AM\);', r'nhận biết [[đường trung tuyến|đường trung tuyến của tam giác]], [[trọng tâm|trọng tâm (của tam giác)]]; dùng \(AG=\dfrac{2}{3}AM\);'),
 (r'know that the three angle bisectors are concurrent at a point equidistant from the three sides;', r'biết ba [[đường phân giác|đường phân giác của tam giác]] [[đồng quy]] tại một điểm [[cách đều]] ba cạnh;'),
 (r'compute lengths on medians and angles with bisectors.', r'tính độ dài trên đường trung tuyến và tính góc với đường phân giác.')]
vocab = [
 (r'<b>median</b> – joins a vertex to the midpoint of the opposite side; <b>centroid</b>.', r'[[Đường trung tuyến|đường trung tuyến của tam giác]] – nối một đỉnh với trung điểm cạnh đối diện; [[trọng tâm|trọng tâm (của tam giác)]].'),
 (r'<b>angle bisector</b> of a triangle; <b>concurrent</b>; <b>equidistant</b>.', r'[[Đường phân giác|đường phân giác của tam giác]]; [[đồng quy]]; [[cách đều]].')]
phrases = [
 (r'<b>AM is a median because M is the midpoint of BC.</b>', r'\(AM\) là đường trung tuyến vì \(M\) là trung điểm của \(BC\).'),
 (r'<b>The centroid divides each median in the ratio 2 : 1 from the vertex.</b>', r'Trọng tâm chia mỗi đường trung tuyến theo tỉ số 2 : 1 tính từ đỉnh.'),
 (r'<b>The point I is equidistant from the three sides.</b>', r'Điểm \(I\) cách đều ba cạnh của tam giác.')]
review = T(r'<b>Lesson 8.</b> A bisector divides an angle into two equal angles; a point on the bisector is equidistant from the two sides of the angle.', r'<b>Bài 8.</b> Tia phân giác chia góc thành hai góc bằng nhau; điểm nằm trên tia phân giác cách đều hai cạnh của góc.')

theory = '<h3>34.1 %s</h3>' % TI('Medians and the centroid', 'Đường trung tuyến và trọng tâm')
theory += BOX('blue', ('Theorem', 'Định lí'),
  T(r'A <b>median</b> of a triangle joins a vertex to the midpoint of the opposite side. Each triangle has three medians.', r'<b>Đường trung tuyến</b> của tam giác là đoạn nối một đỉnh với trung điểm cạnh đối diện. Mỗi tam giác có ba đường trung tuyến.'),
  T(r'The three medians are <b>concurrent</b> at a point \(G\), the <b>centroid</b>, and \(\dfrac{AG}{AM}=\dfrac{BG}{BN}=\dfrac{CG}{CP}=\dfrac{2}{3}\); so \(AG=2GM\).', r'Ba đường trung tuyến <b>cùng đi qua</b> một điểm \(G\) gọi là <b>trọng tâm</b>, và \(\dfrac{AG}{AM}=\dfrac{BG}{BN}=\dfrac{CG}{CP}=\dfrac{2}{3}\); do đó \(AG=2GM\).'))
theory += FIG1
theory += '<h3>34.2 %s</h3>' % TI('Angle bisectors', 'Đường phân giác')
theory += BOX('mint', ('Theorem', 'Định lí'),
  T(r'The <b>angle bisector</b> of a triangle from \(A\) is the part of the bisector of \(\widehat{A}\) from \(A\) to side \(BC\). The three angle bisectors meet at one point \(I\), which is <b>equidistant</b> from the three sides: \(ID=IE=IF\).', r'<b>Đường phân giác</b> của tam giác xuất phát từ \(A\) là đoạn của tia phân giác góc \(A\) từ \(A\) đến cạnh \(BC\). Ba đường phân giác cùng đi qua một điểm \(I\), điểm này <b>cách đều</b> ba cạnh: \(ID=IE=IF\).'),
  T(r'\(I\) always lies inside the triangle. Do not confuse \(I\) with the centroid \(G\).', r'\(I\) luôn nằm bên trong tam giác. Không nhầm \(I\) với trọng tâm \(G\).'))
theory += FIG2

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Using the centroid', 'Dùng trọng tâm'),
  T(r'In triangle \(PQR\), \(M\) is the midpoint of \(QR\) and \(G\) is the centroid. a) If \(PM=15\) cm, find \(PG\) and \(GM\). b) If \(PG=10\) cm, find \(PM\).', r'Tam giác \(PQR\) có \(M\) là trung điểm \(QR\), \(G\) là trọng tâm. a) Nếu \(PM=15\) cm, tính \(PG\), \(GM\). b) Nếu \(PG=10\) cm, tính \(PM\).'),
  ('\\(PG=\\dfrac{2}{3}PM\\).', '\\(PG=\\dfrac{2}{3}PM\\).'),
  [T(r'a) \(PG=\dfrac{2}{3}\cdot 15=10\) cm, \(GM=15-10=5\) cm.', r'a) \(PG=\dfrac{2}{3}\cdot 15=10\) cm, \(GM=15-10=5\) cm.'),
   T(r'b) \(PM=\dfrac{3}{2}\cdot 10=15\) cm.', r'b) \(PM=\dfrac{3}{2}\cdot 10=15\) cm.')],
  T(r'10 cm, 5 cm; 15 cm.', r'10 cm, 5 cm; 15 cm.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Two medians', 'Hai đường trung tuyến'),
  T(r'Medians \(AM\) and \(BN\) of triangle \(ABC\) meet at \(G\). Given \(AG=8\) cm and \(GN=3\) cm, find \(GM\), \(AM\), \(BG\), \(BN\).', r'Hai đường trung tuyến \(AM\), \(BN\) của tam giác \(ABC\) cắt nhau tại \(G\). Biết \(AG=8\) cm, \(GN=3\) cm. Tính \(GM\), \(AM\), \(BG\), \(BN\).'),
  ('\\(AG=2GM\\), \\(BG=2GN\\).', '\\(AG=2GM\\), \\(BG=2GN\\).'),
  [T(r'\(GM=4\) cm, \(AM=12\) cm; \(BG=6\) cm, \(BN=9\) cm.', r'\(GM=4\) cm, \(AM=12\) cm; \(BG=6\) cm, \(BN=9\) cm.')],
  T(r'4; 12; 6; 9 (cm).', r'4; 12; 6; 9 (cm).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Equal distances', 'Khoảng cách bằng nhau'),
  T(r'The angle bisectors of triangle \(ABC\) meet at \(I\); \(ID\perp BC\), \(IE\perp CA\), \(IF\perp AB\). If \(ID=4.5\) cm and \(\widehat{A}=70^\circ\), find \(IE\), \(IF\) and \(\widehat{BAI}\).', r'Ba đường phân giác của tam giác \(ABC\) cắt nhau tại \(I\); \(ID\perp BC\), \(IE\perp CA\), \(IF\perp AB\). Biết \(ID=4{,}5\) cm, \(\widehat{A}=70^\circ\). Tính \(IE\), \(IF\), \(\widehat{BAI}\).'),
  ('\\(I\\) is equidistant from the sides.', '\\(I\\) cách đều ba cạnh.'),
  [T(r'\(IE=IF=ID=4.5\) cm; \(AI\) bisects \(\widehat{A}\): \(\widehat{BAI}=35^\circ\).', r'\(IE=IF=ID=4{,}5\) cm; \(AI\) là tia phân giác góc \(A\): \(\widehat{BAI}=35^\circ\).')],
  T(r'4.5 cm; 4.5 cm; \(35^\circ\).', r'4,5 cm; 4,5 cm; \(35^\circ\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Angle BIC', 'Góc BIC'),
  T(r'Triangle \(ABC\) has \(\widehat{B}=60^\circ\), \(\widehat{C}=40^\circ\). The bisectors of \(\widehat{B}\) and \(\widehat{C}\) meet at \(I\). Find \(\widehat{BIC}\).', r'Tam giác \(ABC\) có \(\widehat{B}=60^\circ\), \(\widehat{C}=40^\circ\). Tia phân giác của \(\widehat{B}\) và \(\widehat{C}\) cắt nhau tại \(I\). Tính \(\widehat{BIC}\).'),
  ('Work in triangle \\(BIC\\).', 'Xét tam giác \\(BIC\\).'),
  [T(r'\(\widehat{IBC}=30^\circ\), \(\widehat{ICB}=20^\circ\), so \(\widehat{BIC}=180^\circ-30^\circ-20^\circ=130^\circ\).', r'\(\widehat{IBC}=30^\circ\), \(\widehat{ICB}=20^\circ\) nên \(\widehat{BIC}=180^\circ-30^\circ-20^\circ=130^\circ\).')],
  T(r'\(130^\circ\).', r'\(130^\circ\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Balancing a triangle', 'Giữ thăng bằng tấm bìa'),
  T(r'A triangular piece of cardboard balances on a pencil tip at one special point. Which point is it, and how can you find it with a ruler? Which point would you choose for a lamp at equal distances from three straight roads forming a triangle?', r'Một tấm bìa hình tam giác đặt thăng bằng trên đầu bút chì tại một điểm đặc biệt. Đó là điểm nào, tìm bằng thước thế nào? Muốn đặt một ngọn đèn cách đều ba con đường thẳng tạo thành tam giác thì chọn điểm nào?'),
  ('Balance point = centroid.', 'Điểm cân bằng = trọng tâm.'),
  [T(r'The balance point is the centroid: draw two medians (join two vertices to the midpoints of the opposite sides); they meet at \(G\).', r'Điểm cân bằng là trọng tâm: vẽ hai đường trung tuyến (nối hai đỉnh với trung điểm cạnh đối diện); giao điểm là \(G\).'),
   T(r'Equal distances from three lines (the sides): the common point of the angle bisectors \(I\).', r'Cách đều ba đường thẳng (ba cạnh): giao điểm ba đường phân giác \(I\).')],
  T(r'Centroid \(G\); point \(I\).', r'Trọng tâm \(G\); điểm \(I\).'))

_SETS = sp_g7f.BANK(sp_g7f.L34_GROUPS, start=1, seeds=(7341, 7342, 7343))
practice = LEVEL_PRACTICE(sp_g7f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Reversing the ratio:</b> the longer part \(AG\) is next to the vertex: \(AG:GM=2:1\).', r'<b>Đảo ngược tỉ số:</b> đoạn dài hơn \(AG\) nằm phía đỉnh: \(AG:GM=2:1\).'),
 (r'<b>Mixing up \(G\) and \(I\):</b> only \(I\) is equidistant from the three sides.', r'<b>Nhầm \(G\) với \(I\):</b> chỉ \(I\) cách đều ba cạnh.'),
 (r'<b>Distance to a side</b> is measured along the perpendicular (Lesson 32).', r'<b>Khoảng cách đến một cạnh</b> đo theo đường vuông góc (Bài 32).')]
summary = [
 (r'Three medians meet at the centroid \(G\); \(AG=\dfrac{2}{3}AM\), \(GM=\dfrac{1}{3}AM\).', r'Ba đường trung tuyến đi qua trọng tâm \(G\); \(AG=\dfrac{2}{3}AM\), \(GM=\dfrac{1}{3}AM\).'),
 (r'Three angle bisectors meet at \(I\), equidistant from the three sides.', r'Ba đường phân giác đi qua điểm \(I\) cách đều ba cạnh.'),
 (r'Key English: median, centroid, concurrent, angle bisector, equidistant.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đường trung tuyến|đường trung tuyến của tam giác]], [[trọng tâm|trọng tâm (của tam giác)]], [[đồng quy]], [[đường phân giác|đường phân giác của tam giác]], [[cách đều]].')]
checks = [
 (r'I can use the centroid ratio 2 : 1.', r'Em dùng được tỉ số 2 : 1 của trọng tâm.'),
 (r'I know the property of the common point of the angle bisectors.', r'Em biết tính chất giao điểm ba đường phân giác.'),
 (r'I can compute angles using bisectors.', r'Em tính được góc nhờ đường phân giác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Medians and Angle Bisectors', title_vi='Sự đồng quy của ba đường trung tuyến, ba đường phân giác trong một tam giác', topic=TOPIC,
       folder='triangles', file='medians-bisectors', catalog_title_vi='Ba đường trung tuyến, ba đường phân giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Medians and the centroid (ratio 2 : 1); angle bisectors and their common point equidistant from the sides.', level='Basic', minutes=45,
       description_vi='Bài 34 – Đường trung tuyến, trọng tâm (tỉ số 2 : 1); đường phân giác và giao điểm cách đều ba cạnh.',
       tags_vi=['trọng tâm', 'đường phân giác'], prerequisites=['g7-triangles-03'], tags=['median', 'centroid'], order=340)
