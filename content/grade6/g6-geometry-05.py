# -*- coding: utf-8 -*-
"""Nội dung bài g6-geometry-05 = Toán 6 KNTT, Bài 36: Góc – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 8 – Lesson 36."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6g
import fig_g6 as F

LID = 'g6-geometry-05'
CH = 'Những hình hình học cơ bản'
TOPIC = ('Basic geometric figures', CH)
ensure_vocab([
 ('g6-straight-angle', 'straight angle', 'góc bẹt', CH, 'Angle xOy is a straight angle because Ox and Oy are opposite rays.', ''),
 ('g6-inside-angle', 'point inside an angle', 'điểm nằm trong góc', CH, 'Point M lies inside angle xOy.', ''),
])
load_vocab()

F_ANG = F.angle(cap=('Angle \\(xOy\\): vertex \\(O\\), sides \\(Ox\\), \\(Oy\\). \\(M\\) lies inside the angle; \\(N\\) does not.', 'Góc \\(xOy\\): đỉnh \\(O\\), hai cạnh \\(Ox\\), \\(Oy\\). Điểm \\(M\\) nằm trong góc; điểm \\(N\\) không nằm trong góc.'))
F_CLK = F.clock(2, cap=('At 2 o’clock the hands form an angle; number 1 lies inside it.', 'Lúc 2 giờ, hai kim đồng hồ tạo thành một góc; số 1 nằm trong góc đó.'), w=190)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes (1 period)', '45 phút (1 tiết)'), before=('Rays (Lesson 33)', 'Tia (Bài 33)'))
goals = [
 (r'recognise an angle, its vertex and sides; name angles;', r'nhận biết [[góc]], [[đỉnh]], [[cạnh]] của góc; gọi tên góc;'),
 (r'recognise a straight angle and points inside an angle;', r'nhận biết [[góc bẹt]], [[điểm nằm trong góc]];'),
 (r'count angles formed by rays with a common endpoint.', r'đếm số góc tạo bởi các tia chung gốc.')]
vocab = [
 (r'<b>angle</b>, <b>vertex</b>, <b>side</b> (of an angle).', r'[[Góc]], [[đỉnh]], [[cạnh]] (của góc).'),
 (r'<b>straight angle</b>, <b>inside an angle</b>.', r'[[Góc bẹt]], [[điểm nằm trong góc]].')]
phrases = [
 (r'<b>Angle \(xOy\)</b>, written \(\widehat{xOy}\); the vertex letter is in the middle.', r'Góc \(xOy\), kí hiệu \(\widehat{xOy}\); chữ chỉ đỉnh viết ở giữa.'),
 (r'<b>Point \(M\) lies inside angle \(xOy\).</b>', r'Điểm \(M\) nằm trong góc \(xOy\).')]
review = T(r'<b>Lesson 33.</b> Ray \(Ox\) has endpoint \(O\); opposite rays form a line.', r'<b>Bài 33.</b> Tia \(Ox\) có gốc \(O\); hai tia đối nhau tạo thành một đường thẳng.')

theory = '<h3>36.1 %s</h3>' % TI('Angles', 'Góc')
theory += BOX('blue', ('Angle', 'Góc'),
  T(r'An <b>angle</b> is formed by two rays with a common endpoint. The common endpoint is the <b>vertex</b>; the two rays are the <b>sides</b>.', r'<b>Góc</b> là hình gồm hai tia chung gốc. Gốc chung là <b>đỉnh</b>, hai tia là hai <b>cạnh</b> của góc.'),
  T(r'Angle \(xOy\) (or \(yOx\), or \(\widehat{O}\)) is written \(\widehat{xOy}\). If \(A\in Ox\), \(B\in Oy\), it can also be named \(\widehat{AOB}\).', r'Góc \(xOy\) (hay \(yOx\), hay góc \(O\)) kí hiệu \(\widehat{xOy}\). Nếu \(A\in Ox\), \(B\in Oy\) thì có thể gọi là \(\widehat{AOB}\).'),
  T(r'An angle whose sides are opposite rays is a <b>straight angle</b>.', r'Góc có hai cạnh là hai tia đối nhau là <b>góc bẹt</b>.'))
theory += F_ANG
theory += '<h3>36.2 %s</h3>' % TI('Points inside an angle', 'Điểm nằm trong một góc')
theory += BOX('mint', ('Inside an angle', 'Điểm nằm trong góc'),
  T(r'For \(\widehat{xOy}\) (not a straight angle), take \(A\in Ox\), \(B\in Oy\) (other than \(O\)). Every point between \(A\) and \(B\) lies <b>inside</b> \(\widehat{xOy}\). Points on the sides are not inside the angle.', r'Cho \(\widehat{xOy}\) (khác góc bẹt), lấy \(A\in Ox\), \(B\in Oy\) (khác \(O\)). Mọi điểm nằm giữa \(A\) và \(B\) đều <b>nằm trong</b> \(\widehat{xOy}\). Điểm nằm trên cạnh không phải điểm nằm trong góc.'),
  T(r'\(n\) rays with a common endpoint (no two opposite) form \(\dfrac{n(n-1)}{2}\) angles.', r'\(n\) tia chung gốc (không có hai tia nào đối nhau) tạo thành \(\dfrac{n(n-1)}{2}\) góc.'))
theory += F_CLK

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Vertex and sides', 'Đỉnh và cạnh'),
  T(r'Name the vertex and the sides of \(\widehat{mAn}\). Write two other names of this angle.', r'Nêu đỉnh và các cạnh của \(\widehat{mAn}\). Viết hai cách gọi tên khác của góc này.'),
  ('The middle letter is the vertex.', 'Chữ ở giữa là đỉnh.'),
  [T(r'Vertex \(A\); sides \(Am\), \(An\). Other names: \(\widehat{nAm}\), \(\widehat{A}\).', r'Đỉnh \(A\); cạnh \(Am\), \(An\). Tên khác: \(\widehat{nAm}\), \(\widehat{A}\).')],
  T(r'Vertex \(A\); sides \(Am, An\); \(\widehat{nAm}\), \(\widehat{A}\).', r'Đỉnh \(A\); cạnh \(Am, An\); \(\widehat{nAm}\), \(\widehat{A}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Counting angles', 'Đếm góc'),
  T(r'Three rays \(Ox, Oy, Oz\) have the same endpoint \(O\) (no two opposite). Name all the angles formed.', r'Ba tia \(Ox, Oy, Oz\) chung gốc \(O\) (không có hai tia nào đối nhau). Kể tên các góc được tạo thành.'),
  ('Each pair of rays forms an angle.', 'Mỗi cặp tia tạo thành một góc.'),
  [T(r'\(\widehat{xOy}\), \(\widehat{yOz}\), \(\widehat{xOz}\): \(\dfrac{3\cdot 2}{2}=3\) angles.', r'\(\widehat{xOy}\), \(\widehat{yOz}\), \(\widehat{xOz}\): \(\dfrac{3\cdot 2}{2}=3\) góc.')],
  T(r'3 angles.', r'3 góc.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Straight angle', 'Góc bẹt'),
  T(r'On line \(xy\) mark \(O\) between \(A\) and \(B\). Name the straight angles with vertex \(O\).', r'Trên đường thẳng \(xy\) lấy \(O\) nằm giữa \(A\) và \(B\). Kể tên các góc bẹt đỉnh \(O\).'),
  ('Sides are opposite rays.', 'Hai cạnh là hai tia đối nhau.'),
  [T(r'\(OA\) and \(OB\) are opposite rays, so \(\widehat{AOB}\) (that is \(\widehat{xOy}\)) is a straight angle.', r'\(OA\) và \(OB\) là hai tia đối nhau nên \(\widehat{AOB}\) (tức \(\widehat{xOy}\)) là góc bẹt.')],
  T(r'\(\widehat{AOB}\) (\(=\widehat{xOy}\)).', r'\(\widehat{AOB}\) (chính là \(\widehat{xOy}\)).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Clock', 'Đồng hồ'),
  T(r'A clock shows 10 o’clock. Which numbers on the clock face lie inside the (smaller) angle formed by the two hands?', r'Đồng hồ chỉ 10 giờ. Những số nào trên mặt đồng hồ nằm trong góc (nhỏ hơn) tạo bởi hai kim?'),
  ('The minute hand points to 12, the hour hand to 10.', 'Kim phút chỉ số 12, kim giờ chỉ số 10.'),
  [T(r'Going the short way from 10 to 12 we pass only 11.', r'Đi theo đường ngắn hơn từ số 10 đến số 12 chỉ qua số 11.')],
  T(r'Only 11.', r'Chỉ có số 11.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Many rays', 'Nhiều tia'),
  T(r'Four rays \(Ox, Oy, Oz, Ot\) have the same endpoint \(O\) (no two opposite). How many angles are formed? Name them.', r'Bốn tia \(Ox, Oy, Oz, Ot\) chung gốc \(O\) (không có hai tia nào đối nhau). Có bao nhiêu góc? Kể tên.'),
  ('\\(\\dfrac{n(n-1)}{2}\\).', '\\(\\dfrac{n(n-1)}{2}\\).'),
  [T(r'\(\widehat{xOy}, \widehat{xOz}, \widehat{xOt}, \widehat{yOz}, \widehat{yOt}, \widehat{zOt}\): \(\dfrac{4\cdot 3}{2}=6\).', r'\(\widehat{xOy}, \widehat{xOz}, \widehat{xOt}, \widehat{yOz}, \widehat{yOt}, \widehat{zOt}\): \(\dfrac{4\cdot 3}{2}=6\).')],
  T(r'6 angles.', r'6 góc.'))

_SETS = sp_g6g.BANK(sp_g6g.L36_GROUPS, start=1, seeds=(6361, 6362, 6363))
practice = LEVEL_PRACTICE(sp_g6g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Vertex not in the middle:</b> \(\widehat{Oxy}\) is wrong; write \(\widehat{xOy}\).', r'<b>Đỉnh không viết ở giữa:</b> viết \(\widehat{Oxy}\) là sai; phải viết \(\widehat{xOy}\).'),
 (r'<b>Points on a side are not inside the angle.</b>', r'<b>Điểm nằm trên cạnh không phải điểm nằm trong góc.</b>'),
 (r'<b>Counting \(\widehat{xOy}\) and \(\widehat{yOx}\) as two angles.</b>', r'<b>Đếm \(\widehat{xOy}\) và \(\widehat{yOx}\) thành hai góc.</b>')]
summary = [
 (r'Angle: two rays with a common endpoint (vertex); the rays are the sides.', r'Góc: hai tia chung gốc; gốc là đỉnh, hai tia là hai cạnh.'),
 (r'Straight angle: the sides are opposite rays.', r'Góc bẹt: hai cạnh là hai tia đối nhau.'),
 (r'\(n\) rays with a common endpoint (no two opposite): \(\dfrac{n(n-1)}{2}\) angles.', r'\(n\) tia chung gốc (không có hai tia đối nhau): \(\dfrac{n(n-1)}{2}\) góc.'),
 (r'Key English: angle, vertex, side, straight angle, inside.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[góc]], [[đỉnh]], [[cạnh]], [[góc bẹt]], [[điểm nằm trong góc]].')]
checks = [
 (r'I can name an angle, its vertex and sides.', r'Em gọi tên được góc, đỉnh, cạnh.'),
 (r'I can recognise a straight angle and points inside an angle.', r'Em nhận biết được góc bẹt, điểm nằm trong góc.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Angles', title_vi='Góc', topic=TOPIC,
       folder='basic-geometry', file='angles', catalog_title_vi='Góc',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Angles: vertex and sides; naming angles; straight angles; points inside an angle.', level='Basic', minutes=45,
       description_vi='Bài 36 – Góc: đỉnh, cạnh; gọi tên góc; góc bẹt; điểm nằm trong góc.',
       tags_vi=['góc'], prerequisites=['g6-geometry-04'], tags=['angle'], order=360)
