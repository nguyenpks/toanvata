# -*- coding: utf-8 -*-
"""Nội dung bài g7-triangles-01 = Toán 7 KNTT, Bài 31: Quan hệ giữa góc và cạnh đối diện trong một tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 9 – Lesson 31 (tr. 111–113)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7f
from fig_g7 import pt, seg, ang, txt

LID = 'g7-triangles-01'
CH = 'Quan hệ giữa các yếu tố trong một tam giác'
TOPIC = ('Relationships in a Triangle', CH)
ensure_vocab([
 ('g7-opp-side', 'opposite side', 'cạnh đối diện', CH, 'BC is the side opposite angle A.', ''),
 ('g7-opp-angle', 'opposite angle', 'góc đối diện', CH, 'Angle A is the angle opposite side BC.', ''),
])
load_vocab()
assert 180 - 75 - 60 == 45 and 180 - 48 - 57 == 75

FIG = GEO({'view': [-0.6, 5.0, -0.7, 2.9], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 4.4, 0, off=[8, -8]), pt('A', 1.1, 2.3, off=[0, 10]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), ang('C', 'B', 'A', label=False, radius=0.45), ang('A', 'C', 'B', label=False, radius=0.7), ang('B', 'A', 'C', label=False, radius=0.35)]},
  cap=('\\(AB\\lt AC\\lt BC\\) so \\(\\widehat{C}\\lt\\widehat{B}\\lt\\widehat{A}\\).', '\\(AB\\lt AC\\lt BC\\) nên \\(\\widehat{C}\\lt\\widehat{B}\\lt\\widehat{A}\\).'),
  alt=('Triangle ABC with AB < AC < BC', ''), height=250)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 12–16', 'Bài 12–16'))
goals = [
 (r'identify the side opposite an angle and the angle opposite a side;', r'xác định [[cạnh đối diện]] một góc và [[góc đối diện]] một cạnh;'),
 (r'compare angles when the sides are known, and sides when the angles are known;', r'so sánh các góc khi biết các cạnh, so sánh các cạnh khi biết các góc;'),
 (r'find the longest side of a right or obtuse triangle.', r'tìm cạnh lớn nhất của tam giác vuông, tam giác tù.')]
vocab = [
 (r'<b>opposite side</b>, <b>opposite angle</b>.', r'[[Cạnh đối diện]], [[góc đối diện]].'),
 (r'<b>greater angle</b>, <b>longer side</b>; compare, order.', r'Góc lớn hơn, cạnh lớn hơn; so sánh, sắp xếp.')]
phrases = [
 (r'<b>BC is the side opposite angle A.</b>', r'\(BC\) là cạnh đối diện với góc \(A\).'),
 (r'<b>Since \(AB\lt AC\), we have \(\widehat{C}\lt\widehat{B}\).</b>', r'Vì \(AB\lt AC\) nên \(\widehat{C}\lt\widehat{B}\).'),
 (r'<b>Pair each angle with its opposite side before comparing.</b>', r'Ghép mỗi góc với cạnh đối diện trước khi so sánh.')]
review = T(r'<b>Lessons 12, 16.</b> The angle sum is \(180^\circ\); in an isosceles triangle the base angles are equal.', r'<b>Bài 12, 16.</b> Tổng ba góc bằng \(180^\circ\); tam giác cân có hai góc ở đáy bằng nhau.')

theory = '<h3>31.1 %s</h3>' % TI('Two theorems', 'Hai định lí')
theory += BOX('blue', ('Angle – opposite side', 'Góc và cạnh đối diện'),
  T(r'In triangle \(ABC\): \(BC\) is opposite \(\widehat{A}\), \(CA\) is opposite \(\widehat{B}\), \(AB\) is opposite \(\widehat{C}\).', r'Trong tam giác \(ABC\): \(BC\) đối diện \(\widehat{A}\), \(CA\) đối diện \(\widehat{B}\), \(AB\) đối diện \(\widehat{C}\).'),
  T(r'<b>Theorem 1.</b> In a triangle, the angle opposite the longer side is greater.', r'<b>Định lí 1.</b> Trong một tam giác, góc đối diện với cạnh lớn hơn là góc lớn hơn.'),
  T(r'<b>Theorem 2.</b> In a triangle, the side opposite the greater angle is longer.', r'<b>Định lí 2.</b> Trong một tam giác, cạnh đối diện với góc lớn hơn là cạnh lớn hơn.'),
  T(r'Equal sides ⇔ equal opposite angles (isosceles triangle).', r'Hai cạnh bằng nhau ⇔ hai góc đối diện bằng nhau (tam giác cân).'))
theory += FIG
theory += BOX('mint', ('Consequence', 'Hệ quả'),
  T(r'In a right triangle the hypotenuse is the longest side; in an obtuse triangle the side opposite the obtuse angle is the longest side.', r'Trong tam giác vuông, cạnh huyền là cạnh lớn nhất; trong tam giác tù, cạnh đối diện với góc tù là cạnh lớn nhất.'),
  T(r'Comparisons are only valid <b>within the same triangle</b>.', r'Chỉ so sánh <b>trong cùng một tam giác</b>.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Opposite sides', 'Cạnh đối diện'),
  T(r'In triangle \(PQR\), \(PQ=4\) cm, \(QR=7\) cm, \(PR=6\) cm. Name the angle opposite each side and order \(\widehat{P}, \widehat{Q}, \widehat{R}\) from smallest to largest.', r'Tam giác \(PQR\) có \(PQ=4\) cm, \(QR=7\) cm, \(PR=6\) cm. Gọi tên góc đối diện mỗi cạnh và sắp xếp \(\widehat{P}, \widehat{Q}, \widehat{R}\) theo thứ tự tăng dần.'),
  ('The angle opposite a side is at the third vertex.', 'Góc đối diện một cạnh nằm ở đỉnh còn lại.'),
  [T(r'\(PQ\) is opposite \(\widehat{R}\), \(QR\) opposite \(\widehat{P}\), \(PR\) opposite \(\widehat{Q}\).', r'\(PQ\) đối diện \(\widehat{R}\), \(QR\) đối diện \(\widehat{P}\), \(PR\) đối diện \(\widehat{Q}\).'),
   T(r'\(PQ\lt PR\lt QR\) so \(\widehat{R}\lt\widehat{Q}\lt\widehat{P}\).', r'\(PQ\lt PR\lt QR\) nên \(\widehat{R}\lt\widehat{Q}\lt\widehat{P}\).')],
  T(r'\(\widehat{R}\lt\widehat{Q}\lt\widehat{P}\).', r'\(\widehat{R}\lt\widehat{Q}\lt\widehat{P}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('From angles to sides', 'Từ góc suy ra cạnh'),
  T(r'In triangle \(ABC\), \(\widehat{A}=75^\circ\), \(\widehat{B}=60^\circ\). Find \(\widehat{C}\) and order the sides.', r'Tam giác \(ABC\) có \(\widehat{A}=75^\circ\), \(\widehat{B}=60^\circ\). Tính \(\widehat{C}\) và sắp xếp các cạnh.'),
  ('Angle sum \\(180^\\circ\\).', 'Tổng ba góc \\(180^\\circ\\).'),
  [T(r'\(\widehat{C}=180^\circ-75^\circ-60^\circ=45^\circ\).', r'\(\widehat{C}=180^\circ-75^\circ-60^\circ=45^\circ\).'),
   T(r'\(\widehat{C}\lt\widehat{B}\lt\widehat{A}\), so \(AB\lt AC\lt BC\).', r'\(\widehat{C}\lt\widehat{B}\lt\widehat{A}\) nên \(AB\lt AC\lt BC\).')],
  T(r'\(45^\circ\); \(AB\lt AC\lt BC\).', r'\(45^\circ\); \(AB\lt AC\lt BC\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Longest side', 'Cạnh lớn nhất'),
  T(r'Triangle \(DEF\) has \(\widehat{E}=110^\circ\). Which side is the longest? Why?', r'Tam giác \(DEF\) có \(\widehat{E}=110^\circ\). Cạnh nào lớn nhất? Vì sao?'),
  ('A triangle has at most one obtuse angle.', 'Tam giác có nhiều nhất một góc tù.'),
  [T(r'\(\widehat{D}+\widehat{F}=70^\circ\), so both are smaller than \(\widehat{E}\). The side opposite \(\widehat{E}\), namely \(DF\), is the longest.', r'\(\widehat{D}+\widehat{F}=70^\circ\) nên cả hai đều nhỏ hơn \(\widehat{E}\). Cạnh đối diện \(\widehat{E}\) là \(DF\) lớn nhất.')],
  T(r'\(DF\).', r'\(DF\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Isosceles triangle', 'Tam giác cân'),
  T(r'Triangle \(ABC\) is isosceles at \(A\) with \(\widehat{A}=100^\circ\). Compare \(BC\) and \(AB\).', r'Tam giác \(ABC\) cân tại \(A\) có \(\widehat{A}=100^\circ\). So sánh \(BC\) và \(AB\).'),
  ('Find a base angle.', 'Tính góc ở đáy.'),
  [T(r'\(\widehat{B}=\widehat{C}=(180^\circ-100^\circ):2=40^\circ\).', r'\(\widehat{B}=\widehat{C}=(180^\circ-100^\circ):2=40^\circ\).'),
   T(r'\(BC\) is opposite \(\widehat{A}=100^\circ\), \(AB\) is opposite \(\widehat{C}=40^\circ\); hence \(BC\gt AB\).', r'\(BC\) đối diện \(\widehat{A}=100^\circ\), \(AB\) đối diện \(\widehat{C}=40^\circ\); vậy \(BC\gt AB\).')],
  T(r'\(BC\gt AB\).', r'\(BC\gt AB\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Largest angle', 'Góc lớn nhất'),
  T(r'In triangle \(ABC\), \(BC\) is the longest side. Explain why \(\widehat{A}\ge 60^\circ\).', r'Tam giác \(ABC\) có \(BC\) là cạnh lớn nhất. Giải thích vì sao \(\widehat{A}\ge 60^\circ\).'),
  ('Suppose the opposite.', 'Giả sử điều ngược lại.'),
  [T(r'\(BC\) longest ⇒ \(\widehat{A}\) is the largest angle: \(\widehat{A}\ge\widehat{B}\), \(\widehat{A}\ge\widehat{C}\).', r'\(BC\) lớn nhất ⇒ \(\widehat{A}\) là góc lớn nhất: \(\widehat{A}\ge\widehat{B}\), \(\widehat{A}\ge\widehat{C}\).'),
   T(r'So \(3\widehat{A}\ge\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\), i.e. \(\widehat{A}\ge 60^\circ\) (equality for an equilateral triangle).', r'Do đó \(3\widehat{A}\ge\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\), tức là \(\widehat{A}\ge 60^\circ\) (dấu bằng khi tam giác đều).')],
  T(r'\(\widehat{A}\ge 60^\circ\).', r'\(\widehat{A}\ge 60^\circ\).'))

_SETS = sp_g7f.BANK(sp_g7f.L31_GROUPS, start=1, seeds=(7311, 7312, 7313))
practice = LEVEL_PRACTICE(sp_g7f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Pairing an angle with an adjacent side:</b> the side opposite \(\widehat{A}\) is \(BC\), not \(AB\).', r'<b>Ghép góc với cạnh kề:</b> cạnh đối diện \(\widehat{A}\) là \(BC\), không phải \(AB\).'),
 (r'<b>Comparing across two triangles</b> – the theorems hold only inside one triangle.', r'<b>So sánh giữa hai tam giác khác nhau</b> – định lí chỉ đúng trong cùng một tam giác.'),
 (r'<b>Forgetting the third angle:</b> find it with the angle sum before ordering the sides.', r'<b>Quên góc thứ ba:</b> tính bằng tổng ba góc trước khi sắp xếp các cạnh.')]
summary = [
 (r'Longer side ⇔ greater opposite angle (within one triangle).', r'Cạnh lớn hơn ⇔ góc đối diện lớn hơn (trong cùng một tam giác).'),
 (r'Right triangle: hypotenuse longest; obtuse triangle: side opposite the obtuse angle longest.', r'Tam giác vuông: cạnh huyền lớn nhất; tam giác tù: cạnh đối diện góc tù lớn nhất.'),
 (r'Key English: opposite side, opposite angle, compare, order.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[cạnh đối diện]], [[góc đối diện]].')]
checks = [
 (r'I can name the side opposite an angle.', r'Em gọi tên được cạnh đối diện một góc.'),
 (r'I can compare angles from sides and sides from angles.', r'Em so sánh được góc từ cạnh và cạnh từ góc.'),
 (r'I can find the longest side of a triangle.', r'Em tìm được cạnh lớn nhất của tam giác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Angles and Opposite Sides in a Triangle', title_vi='Quan hệ giữa góc và cạnh đối diện trong một tam giác', topic=TOPIC,
       folder='triangles', file='angles-opposite-sides', catalog_title_vi='Quan hệ giữa góc và cạnh đối diện trong một tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='In a triangle the longer side is opposite the greater angle and conversely; ordering sides and angles.', level='Basic', minutes=45,
       description_vi='Bài 31 – Trong tam giác, cạnh lớn hơn đối diện góc lớn hơn và ngược lại; sắp xếp cạnh, góc.',
       tags_vi=['góc và cạnh đối diện'], prerequisites=['g7-congruent-05'], tags=['opposite side', 'triangle'], order=310)
