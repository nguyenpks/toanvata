# -*- coding: utf-8 -*-
"""Nội dung bài g6-geometry-04 = Toán 6 KNTT, Bài 35: Trung điểm của đoạn thẳng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 8 – Lesson 35."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6g
import fig_g6 as F

LID = 'g6-geometry-04'
CH = 'Những hình hình học cơ bản'
TOPIC = ('Basic geometric figures', CH)
load_vocab()
assert (60 + 4) // 2 == 32 and 20 // 2 // 2 + 10 == 15

F_MID = F.midpoint(cap=('\\(M\\) is the midpoint of \\(AB\\): \\(M\\) lies between \\(A\\), \\(B\\) and \\(MA=MB=\\dfrac{AB}{2}\\).', '\\(M\\) là trung điểm của \\(AB\\): \\(M\\) nằm giữa \\(A\\), \\(B\\) và \\(MA=MB=\\dfrac{AB}{2}\\).'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes (1 period)', '45 phút (1 tiết)'), before=('Segments and lengths (Lesson 34)', 'Đoạn thẳng, độ dài đoạn thẳng (Bài 34)'))
goals = [
 (r'recognise the midpoint of a segment;', r'nhận biết [[trung điểm]] của đoạn thẳng;'),
 (r'use \(MA=MB=\dfrac{AB}{2}\) to calculate lengths;', r'dùng \(MA=MB=\dfrac{AB}{2}\) để tính độ dài;'),
 (r'find the midpoint in practical situations.', r'tìm trung điểm trong tình huống thực tế.')]
vocab = [
 (r'<b>midpoint</b>, <b>equidistant</b> (equally distant), <b>half</b>.', r'[[Trung điểm]], cách đều, một nửa.')]
phrases = [
 (r'<b>\(M\) is the midpoint of segment \(AB\).</b>', r'\(M\) là trung điểm của đoạn thẳng \(AB\).'),
 (r'<b>\(M\) is equidistant from \(A\) and \(B\).</b>', r'\(M\) cách đều \(A\) và \(B\).')]
review = T(r'<b>Lesson 34.</b> If \(M\) lies between \(A\) and \(B\) then \(AM+MB=AB\).', r'<b>Bài 34.</b> Nếu \(M\) nằm giữa \(A\) và \(B\) thì \(AM+MB=AB\).')

theory = '<h3>35.1 %s</h3>' % TI('Midpoint of a segment', 'Trung điểm của đoạn thẳng')
theory += BOX('blue', ('Midpoint', 'Trung điểm'),
  T(r'The <b>midpoint</b> \(M\) of segment \(AB\) is the point that lies between \(A\) and \(B\) and is equidistant from them: \(MA=MB\).', r'<b>Trung điểm</b> \(M\) của đoạn thẳng \(AB\) là điểm nằm giữa \(A\), \(B\) và cách đều \(A\), \(B\) (\(MA=MB\)).'),
  T(r'Then \(MA=MB=\dfrac{AB}{2}\) and \(AB=2MA\). Each segment has exactly one midpoint.', r'Khi đó \(MA=MB=\dfrac{AB}{2}\) và \(AB=2MA\). Mỗi đoạn thẳng có đúng một trung điểm.'),
  T(r'Both conditions are needed: \(MA=MB\) alone is not enough if \(M\) is not on segment \(AB\).', r'Cần đủ hai điều kiện: chỉ có \(MA=MB\) thì chưa đủ nếu \(M\) không nằm trên đoạn thẳng \(AB\).'))
theory += F_MID
theory += '<h3>35.2 %s</h3>' % TI('Finding the midpoint in practice', 'Tìm trung điểm trong thực tế')
theory += BOX('mint', ('Folding, measuring', 'Gấp, đo'),
  T(r'Measure \(AB\), then mark \(M\) on \(AB\) with \(AM=\dfrac{AB}{2}\). Or fold a strip of paper so that \(A\) meets \(B\): the fold gives the midpoint.', r'Đo \(AB\) rồi lấy \(M\) trên \(AB\) sao cho \(AM=\dfrac{AB}{2}\). Hoặc gấp băng giấy cho \(A\) trùng \(B\): nếp gấp cho ta trung điểm.'),
  T(r'To find the midpoint of a stick, use a string as long as the stick, fold the string in half and lay it along the stick.', r'Tìm trung điểm của một thanh gỗ: dùng sợi dây dài bằng thanh gỗ, gập đôi sợi dây rồi đặt dọc theo thanh gỗ.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Half of a segment', 'Một nửa đoạn thẳng'),
  T(r'Segment \(AB\) is 8 cm long and \(M\) is the midpoint of \(AB\). Find \(AM\) and \(MB\).', r'Đoạn thẳng \(AB\) dài 8 cm, \(M\) là trung điểm của \(AB\). Tính \(AM\), \(MB\).'),
  ('\\(AM=MB=\\dfrac{AB}{2}\\).', '\\(AM=MB=\\dfrac{AB}{2}\\).'),
  [T(r'\(AM=MB=\dfrac{8}{2}=4\) cm.', r'\(AM=MB=\dfrac{8}{2}=4\) cm.')],
  T(r'\(AM=MB=4\) cm.', r'\(AM=MB=4\) cm.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Is it the midpoint?', 'Có phải trung điểm?'),
  T(r'a) \(M\) lies between \(A\) and \(B\), \(AM=3\) cm, \(MB=3\) cm. b) \(N\) lies between \(A\) and \(B\), \(AN=2\) cm, \(NB=4\) cm. c) \(PA=PB=3\) cm but \(A, P, B\) are noncollinear. Which point is the midpoint of \(AB\)?', r'a) \(M\) nằm giữa \(A\) và \(B\), \(AM=3\) cm, \(MB=3\) cm. b) \(N\) nằm giữa \(A\) và \(B\), \(AN=2\) cm, \(NB=4\) cm. c) \(PA=PB=3\) cm nhưng \(A, P, B\) không thẳng hàng. Điểm nào là trung điểm của \(AB\)?'),
  ('Check both conditions.', 'Kiểm tra đủ hai điều kiện.'),
  [T(r'a) Between and equal: yes. b) \(AN\ne NB\): no. c) \(P\) is not on \(AB\): no.', r'a) Nằm giữa và cách đều: có. b) \(AN\ne NB\): không. c) \(P\) không nằm trên \(AB\): không.')],
  T(r'Only \(M\).', r'Chỉ có điểm \(M\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Points on a ray', 'Điểm trên tia'),
  T(r'On ray \(Ox\), \(OA=2\) cm and \(OB=6\) cm. \(M\) is the midpoint of \(AB\). Find \(OM\).', r'Trên tia \(Ox\) lấy \(A\), \(B\) sao cho \(OA=2\) cm, \(OB=6\) cm. Gọi \(M\) là trung điểm của \(AB\). Tính \(OM\).'),
  ('\\(A\\) lies between \\(O\\) and \\(B\\).', '\\(A\\) nằm giữa \\(O\\) và \\(B\\).'),
  [T(r'\(OA\lt OB\), so \(A\) lies between \(O\) and \(B\): \(AB=6-2=4\) cm.', r'\(OA\lt OB\) nên \(A\) nằm giữa \(O\) và \(B\): \(AB=6-2=4\) cm.'),
   T(r'\(AM=\dfrac{4}{2}=2\) cm; \(OM=OA+AM=2+2=4\) cm.', r'\(AM=\dfrac{4}{2}=2\) cm; \(OM=OA+AM=2+2=4\) cm.')],
  T(r'\(OM=4\) cm.', r'\(OM=4\) cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Ferris wheel', 'Vòng quay'),
  T(r'A Ferris wheel has its highest point 60 m and its lowest point 4 m above the ground. How high above the ground is the center of the wheel?', r'Một vòng quay có điểm cao nhất cách mặt đất 60 m và điểm thấp nhất cách mặt đất 4 m. Tâm vòng quay cách mặt đất bao nhiêu mét?'),
  ('The center is the midpoint of the vertical diameter.', 'Tâm là trung điểm của đường kính thẳng đứng.'),
  [T(r'Diameter: \(60-4=56\) m; half of it: 28 m.', r'Đường kính: \(60-4=56\) m; một nửa: 28 m.'), T(r'Height of the center: \(4+28=32\) m.', r'Tâm cách mặt đất: \(4+28=32\) m.')],
  T(r'32 m.', r'32 m.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Midpoint of a midpoint', 'Trung điểm của trung điểm'),
  T(r'Segment \(PQ\) is 20 units long. \(E\) is the midpoint of \(PQ\) and \(F\) is the midpoint of \(PE\). Find \(FQ\).', r'Đoạn thẳng \(PQ\) dài 20 đơn vị. \(E\) là trung điểm của \(PQ\), \(F\) là trung điểm của \(PE\). Tính \(FQ\).'),
  ('Find \\(PE\\), then \\(FE\\).', 'Tính \\(PE\\), rồi \\(FE\\).'),
  [T(r'\(PE=EQ=10\); \(FE=\dfrac{10}{2}=5\).', r'\(PE=EQ=10\); \(FE=\dfrac{10}{2}=5\).'), T(r'\(FQ=FE+EQ=5+10=15\).', r'\(FQ=FE+EQ=5+10=15\).')],
  T(r'15 units.', r'15 đơn vị.'))

_SETS = sp_g6g.BANK(sp_g6g.L35_GROUPS, start=1, seeds=(6351, 6352, 6353))
practice = LEVEL_PRACTICE(sp_g6g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Only checking \(MA=MB\):</b> \(M\) must also lie between \(A\) and \(B\).', r'<b>Chỉ kiểm tra \(MA=MB\):</b> \(M\) còn phải nằm giữa \(A\) và \(B\).'),
 (r'<b>Halving the wrong segment:</b> in the Ferris wheel problem, halve the diameter \(60-4\), not 60.', r'<b>Chia đôi nhầm đoạn:</b> ở bài vòng quay, chia đôi đường kính \(60-4\), không phải 60.')]
summary = [
 (r'\(M\) is the midpoint of \(AB\) ⇔ \(M\) lies between \(A\), \(B\) and \(MA=MB\).', r'\(M\) là trung điểm của \(AB\) ⇔ \(M\) nằm giữa \(A\), \(B\) và \(MA=MB\).'),
 (r'\(MA=MB=\dfrac{AB}{2}\); \(AB=2MA\).', r'\(MA=MB=\dfrac{AB}{2}\); \(AB=2MA\).'),
 (r'Key English: midpoint, equidistant.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[trung điểm]], [[khoảng cách]].')]
checks = [
 (r'I can recognise the midpoint of a segment.', r'Em nhận biết được trung điểm của đoạn thẳng.'),
 (r'I can calculate lengths using the midpoint.', r'Em tính được độ dài nhờ trung điểm.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Midpoint of a Line Segment', title_vi='Trung điểm của đoạn thẳng', topic=TOPIC,
       folder='basic-geometry', file='midpoint', catalog_title_vi='Trung điểm của đoạn thẳng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The midpoint of a segment; MA = MB = AB/2; finding midpoints in practice.', level='Basic', minutes=45,
       description_vi='Bài 35 – Trung điểm của đoạn thẳng; MA = MB = AB/2; tìm trung điểm trong thực tế.',
       tags_vi=['trung điểm'], prerequisites=['g6-geometry-03'], tags=['midpoint'], order=350)
