# -*- coding: utf-8 -*-
"""Nội dung bài g6-geometry-03 = Toán 6 KNTT, Bài 34: Đoạn thẳng. Độ dài đoạn thẳng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 8 – Lesson 34."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6g
import fig_g6 as F

LID = 'g6-geometry-03'
CH = 'Những hình hình học cơ bản'
TOPIC = ('Basic geometric figures', CH)
ensure_vocab([
 ('g6-segment', 'line segment', 'đoạn thẳng', CH, 'Segment AB has endpoints A and B.', ''),
 ('g6-seg-length', 'length of a segment', 'độ dài đoạn thẳng', CH, 'The length of segment AB is 5 cm.', 'AB'),
])
load_vocab()
assert 3 + 5 == 8 and 26 * 0.6 > 15.5

F_SEG = F.segment('3 cm', '5 cm', cap=('\\(M\\) lies between \\(A\\) and \\(B\\): \\(AM+MB=AB\\), so \\(AB=3+5=8\\) cm.', '\\(M\\) nằm giữa \\(A\\) và \\(B\\): \\(AM+MB=AB\\), nên \\(AB=3+5=8\\) cm.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Points, lines and rays (Lessons 32–33)', 'Điểm, đường thẳng, tia (Bài 32–33)'))
goals = [
 (r'recognise a segment and its endpoints; count segments;', r'nhận biết [[đoạn thẳng]], [[đầu mút]]; đếm số đoạn thẳng;'),
 (r'measure and compare segments; know the distance between two points;', r'đo và so sánh hai đoạn thẳng; biết [[khoảng cách]] giữa hai điểm;'),
 (r'use \(AM+MB=AB\) when \(M\) lies between \(A\) and \(B\).', r'vận dụng \(AM+MB=AB\) khi \(M\) nằm giữa \(A\) và \(B\).')]
vocab = [
 (r'<b>line segment</b>, <b>endpoint</b>.', r'[[Đoạn thẳng]], [[đầu mút]].'),
 (r'<b>length</b>, <b>distance</b>, <b>measure</b>, <b>ruler</b>.', r'[[Độ dài đoạn thẳng]], [[khoảng cách]], đo, thước thẳng.')]
phrases = [
 (r'<b>Segment \(AB\) has endpoints \(A\) and \(B\).</b>', r'Đoạn thẳng \(AB\) có hai đầu mút \(A\) và \(B\).'),
 (r'<b>The length of segment \(AB\) is 5 cm</b>; we write \(AB=5\) cm.', r'Độ dài đoạn thẳng \(AB\) là 5 cm; viết \(AB=5\) cm.'),
 (r'<b>Segment \(AB\) is longer than (shorter than, equal to) segment \(CD\).</b>', r'Đoạn thẳng \(AB\) dài hơn (ngắn hơn, bằng) đoạn thẳng \(CD\).')]
review = T(r'<b>Lesson 33.</b> \(M\) lies between \(A\) and \(B\) when \(A, M, B\) are collinear in this order.', r'<b>Bài 33.</b> \(M\) nằm giữa \(A\) và \(B\) khi \(A, M, B\) thẳng hàng theo thứ tự đó.')

theory = '<h3>34.1 %s</h3>' % TI('Line segments', 'Đoạn thẳng')
theory += BOX('blue', ('Segment', 'Đoạn thẳng'),
  T(r'The <b>segment \(AB\)</b> is formed by \(A\), \(B\) and all points between \(A\) and \(B\). \(A\) and \(B\) are its <b>endpoints</b>. Segment \(AB\) and segment \(BA\) are the same.', r'<b>Đoạn thẳng \(AB\)</b> là hình gồm hai điểm \(A\), \(B\) và tất cả các điểm nằm giữa \(A\) và \(B\). \(A\), \(B\) là hai <b>đầu mút</b>. Đoạn thẳng \(AB\) còn gọi là đoạn thẳng \(BA\).'),
  T(r'Among \(n\) points, the number of segments with two of them as endpoints is \(\dfrac{n(n-1)}{2}\).', r'Với \(n\) điểm, số đoạn thẳng có hai đầu mút là hai trong các điểm đó là \(\dfrac{n(n-1)}{2}\).'))
theory += '<h3>34.2 %s</h3>' % TI('Length of a segment', 'Độ dài đoạn thẳng')
theory += BOX('mint', ('Length, distance', 'Độ dài, khoảng cách'),
  T(r'Each segment has a <b>length</b>, a positive number. The length of \(AB\) is also the <b>distance</b> between \(A\) and \(B\). Segments are compared by their lengths.', r'Mỗi đoạn thẳng có một <b>độ dài</b>, là một số dương. Độ dài đoạn thẳng \(AB\) cũng là <b>khoảng cách</b> giữa hai điểm \(A\) và \(B\). So sánh hai đoạn thẳng bằng cách so sánh độ dài.'),
  T(r'If \(M\) lies between \(A\) and \(B\), then <b>\(AM+MB=AB\)</b>.', r'Nếu \(M\) nằm giữa \(A\) và \(B\) thì <b>\(AM+MB=AB\)</b>.'))
theory += F_SEG

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Naming segments', 'Gọi tên đoạn thẳng'),
  T(r'Four points \(A, B, C, D\) are given, no three collinear. Name all the segments with endpoints among these points.', r'Cho bốn điểm \(A, B, C, D\), không có ba điểm nào thẳng hàng. Kể tên các đoạn thẳng có hai đầu mút là hai trong bốn điểm đó.'),
  ('Each pair of points gives one segment.', 'Mỗi cặp điểm cho một đoạn thẳng.'),
  [T(r'\(AB, AC, AD, BC, BD, CD\): \(\dfrac{4\cdot 3}{2}=6\) segments.', r'\(AB, AC, AD, BC, BD, CD\): \(\dfrac{4\cdot 3}{2}=6\) đoạn thẳng.')],
  T(r'6 segments.', r'6 đoạn thẳng.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Comparing segments', 'So sánh đoạn thẳng'),
  T(r'\(AB=4.5\) cm, \(CD=3.8\) cm, \(EF=4.5\) cm. Compare \(AB\) with \(CD\) and with \(EF\).', r'Cho \(AB=4{,}5\) cm, \(CD=3{,}8\) cm, \(EF=4{,}5\) cm. So sánh \(AB\) với \(CD\) và với \(EF\).'),
  ('Compare the lengths.', 'So sánh độ dài.'),
  [T(r'\(4.5\gt 3.8\) so \(AB\gt CD\) (\(AB\) is longer). \(AB=EF\) (equal segments).', r'\(4{,}5\gt 3{,}8\) nên \(AB\gt CD\) (\(AB\) dài hơn \(CD\)). \(AB=EF\) (hai đoạn thẳng bằng nhau).')],
  T(r'\(AB\gt CD\); \(AB=EF\).', r'\(AB\gt CD\); \(AB=EF\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('A broken ruler', 'Thước bị gãy'),
  T(r'Nam measures segment \(AB\) with a ruler whose zero mark is broken off. \(A\) is at the 2 cm mark and \(B\) at the 9.5 cm mark. Find \(AB\).', r'Bạn Nam đo đoạn thẳng \(AB\) bằng một chiếc thước bị gãy mất vạch 0. Điểm \(A\) ở vạch 2 cm, điểm \(B\) ở vạch \(9{,}5\) cm. Tính \(AB\).'),
  ('Subtract the two readings.', 'Lấy hai số đo trừ cho nhau.'),
  [T(r'\(AB=9.5-2=7.5\) cm.', r'\(AB=9{,}5-2=7{,}5\) cm.')],
  T(r'\(AB=7.5\) cm.', r'\(AB=7{,}5\) cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Adding lengths', 'Cộng độ dài'),
  T(r'\(M\) lies between \(A\) and \(B\), \(AM=3\) cm, \(MB=5\) cm (figure in 34.2). Find \(AB\). If instead \(AB=10\) cm and \(AM=3.5\) cm, find \(MB\).', r'\(M\) nằm giữa \(A\) và \(B\), \(AM=3\) cm, \(MB=5\) cm (hình ở mục 34.2). Tính \(AB\). Nếu \(AB=10\) cm và \(AM=3{,}5\) cm thì \(MB\) bằng bao nhiêu?'),
  ('\\(AM+MB=AB\\).', '\\(AM+MB=AB\\).'),
  [T(r'\(AB=3+5=8\) cm.', r'\(AB=3+5=8\) cm.'), T(r'\(MB=AB-AM=10-3.5=6.5\) cm.', r'\(MB=AB-AM=10-3{,}5=6{,}5\) cm.')],
  T(r'8 cm; 6.5 cm.', r'8 cm; \(6{,}5\) cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Measuring with steps', 'Đo bằng bước chân'),
  T(r'Binh’s step is about 0.6 m long. He walks along his classroom in 15 steps. About how long is the classroom?', r'Mỗi bước chân của bạn Bình dài khoảng \(0{,}6\) m. Bạn đi dọc lớp học hết 15 bước. Lớp học dài khoảng bao nhiêu mét?'),
  ('Length = step length · number of steps.', 'Chiều dài = độ dài một bước · số bước.'),
  [T(r'\(0.6\cdot 15=9\) m.', r'\(0{,}6\cdot 15=9\) m.')],
  T(r'About 9 m.', r'Khoảng 9 m.'))

_SETS = sp_g6g.BANK(sp_g6g.L34_GROUPS, start=1, seeds=(6341, 6342, 6343))
practice = LEVEL_PRACTICE(sp_g6g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Reading a broken ruler:</b> if \(A\) is at 2 cm and \(B\) at 9.5 cm, \(AB\) is \(9.5-2\), not 9.5.', r'<b>Đọc thước bị gãy:</b> \(A\) ở vạch 2 cm, \(B\) ở vạch \(9{,}5\) cm thì \(AB=9{,}5-2\), không phải \(9{,}5\).'),
 (r'<b>Using \(AM+MB=AB\) when \(M\) is not between \(A\) and \(B\).</b>', r'<b>Dùng \(AM+MB=AB\) khi \(M\) không nằm giữa \(A\) và \(B\).</b>'),
 (r'<b>Counting \(AB\) and \(BA\) as two segments.</b>', r'<b>Đếm \(AB\) và \(BA\) thành hai đoạn thẳng.</b>')]
summary = [
 (r'Segment \(AB\): \(A\), \(B\) and all points between them; endpoints \(A\), \(B\).', r'Đoạn thẳng \(AB\): gồm \(A\), \(B\) và các điểm nằm giữa \(A\), \(B\); đầu mút \(A\), \(B\).'),
 (r'Length \(AB\) = distance between \(A\) and \(B\); compare segments by their lengths.', r'Độ dài \(AB\) = khoảng cách giữa \(A\) và \(B\); so sánh đoạn thẳng qua độ dài.'),
 (r'\(M\) between \(A\) and \(B\) ⇒ \(AM+MB=AB\).', r'\(M\) nằm giữa \(A\) và \(B\) ⇒ \(AM+MB=AB\).'),
 (r'Key English: line segment, endpoint, length, distance.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đoạn thẳng]], [[đầu mút]], [[độ dài đoạn thẳng]], [[khoảng cách]].')]
checks = [
 (r'I can name and count segments.', r'Em gọi tên và đếm được đoạn thẳng.'),
 (r'I can measure and compare segments.', r'Em đo và so sánh được hai đoạn thẳng.'),
 (r'I can use \(AM+MB=AB\).', r'Em vận dụng được \(AM+MB=AB\).'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Line Segments and Their Lengths', title_vi='Đoạn thẳng. Độ dài đoạn thẳng', topic=TOPIC,
       folder='basic-geometry', file='segments', catalog_title_vi='Đoạn thẳng. Độ dài đoạn thẳng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Line segments and endpoints; length and distance; comparing segments; AM + MB = AB.', level='Basic', minutes=90,
       description_vi='Bài 34 – Đoạn thẳng, đầu mút; độ dài, khoảng cách; so sánh đoạn thẳng; AM + MB = AB.',
       tags_vi=['đoạn thẳng', 'độ dài'], prerequisites=['g6-geometry-02'], tags=['segment', 'length'], order=340)
