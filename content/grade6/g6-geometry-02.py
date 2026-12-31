# -*- coding: utf-8 -*-
"""Nội dung bài g6-geometry-02 = Toán 6 KNTT, Bài 33: Điểm nằm giữa hai điểm. Tia – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 8 – Lesson 33."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6g
import fig_g6 as F

LID = 'g6-geometry-02'
CH = 'Những hình hình học cơ bản'
TOPIC = ('Basic geometric figures', CH)
ensure_vocab([
 ('g6-between', 'between', 'nằm giữa', CH, 'Point B lies between point A and point C.', ''),
 ('g6-ray', 'ray', 'tia', CH, 'Ray AB starts at A and passes through B.', ''),
 ('g6-ray-endpoint', 'endpoint (of a ray)', 'gốc (của tia)', CH, 'Point A is the endpoint of ray AB.', ''),
])
load_vocab()

F_RAY = F.rays(cap=('\\(O\\) lies between \\(A\\) and \\(B\\); \\(Ox\\) and \\(Oy\\) are opposite rays.', '\\(O\\) nằm giữa \\(A\\) và \\(B\\); \\(Ox\\) và \\(Oy\\) là hai tia đối nhau.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Points and lines (Lesson 32)', 'Điểm và đường thẳng (Bài 32)'))
goals = [
 (r'recognise a point between two points; points on the same side and on opposite sides;', r'nhận biết điểm [[nằm giữa]] hai điểm; hai điểm nằm cùng phía, khác phía;'),
 (r'recognise and name rays; recognise opposite rays;', r'nhận biết và gọi tên [[tia]]; nhận biết [[hai tia đối nhau]];'),
 (r'count rays in simple situations.', r'đếm số tia trong các trường hợp đơn giản.')]
vocab = [
 (r'<b>between</b>, <b>same side</b>, <b>opposite sides</b>.', r'[[Nằm giữa]], cùng phía, khác phía.'),
 (r'<b>ray</b>, <b>endpoint</b> (of a ray), <b>opposite rays</b>.', r'[[Tia]], [[gốc (của tia)]], [[hai tia đối nhau]].')]
phrases = [
 (r'<b>\(B\) lies between \(A\) and \(C\).</b>', r'\(B\) nằm giữa \(A\) và \(C\).'),
 (r'<b>Ray \(Ox\) starts at \(O\).</b> Ray \(AB\): endpoint \(A\), passes through \(B\).', r'Tia \(Ox\) có gốc \(O\). Tia \(AB\): gốc \(A\), đi qua \(B\).'),
 (r'<b>\(Ox\) and \(Oy\) are opposite rays.</b>', r'\(Ox\) và \(Oy\) là hai tia đối nhau.')]
review = T(r'<b>Lesson 32.</b> Three collinear points lie on one line; a line has no end.', r'<b>Bài 32.</b> Ba điểm thẳng hàng cùng thuộc một đường thẳng; đường thẳng không bị giới hạn về hai phía.')

theory = '<h3>33.1 %s</h3>' % TI('A point between two points', 'Điểm nằm giữa hai điểm')
theory += BOX('blue', ('Between', 'Nằm giữa'),
  T(r'If \(A, O, B\) are collinear in this order, then \(O\) <b>lies between</b> \(A\) and \(B\). Then \(A\) and \(B\) lie on <b>opposite sides</b> of \(O\); \(O\) and \(B\) lie on the <b>same side</b> of \(A\).', r'Nếu \(A, O, B\) thẳng hàng theo thứ tự đó thì \(O\) <b>nằm giữa</b> \(A\) và \(B\). Khi đó \(A\) và \(B\) nằm <b>khác phía</b> đối với \(O\); \(O\) và \(B\) nằm <b>cùng phía</b> đối với \(A\).'),
  T(r'Of three collinear points, exactly one lies between the other two.', r'Trong ba điểm thẳng hàng, có một và chỉ một điểm nằm giữa hai điểm còn lại.'))
theory += '<h3>33.2 %s</h3>' % TI('Rays', 'Tia')
theory += BOX('mint', ('Ray', 'Tia'),
  T(r'A point \(O\) on line \(xy\) divides it into two parts. Each part together with \(O\) is a <b>ray</b> with <b>endpoint</b> \(O\): ray \(Ox\) and ray \(Oy\). The name always starts with the endpoint.', r'Điểm \(O\) trên đường thẳng \(xy\) chia đường thẳng thành hai phần. Mỗi phần cùng với điểm \(O\) là một <b>tia gốc \(O\)</b>: tia \(Ox\), tia \(Oy\). Khi đọc, viết tên tia phải đọc, viết gốc trước.'),
  T(r'Two rays \(Ox, Oy\) with the same endpoint forming a line are <b>opposite rays</b>. Ray \(AB\) (endpoint \(A\), through \(B\)) differs from ray \(BA\).', r'Hai tia chung gốc \(Ox, Oy\) tạo thành đường thẳng \(xy\) là <b>hai tia đối nhau</b>. Tia \(AB\) (gốc \(A\), đi qua \(B\)) khác tia \(BA\).'),
  T(r'If \(n\) distinct points lie on a line, there are \(2n\) rays on that line with endpoint at one of them.', r'Nếu trên một đường thẳng có \(n\) điểm phân biệt thì có \(2n\) tia nằm trên đường thẳng đó có gốc là một trong các điểm đó.'))
theory += F_RAY

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Between', 'Điểm nằm giữa'),
  T(r'In the figure in 33.2, which point lies between \(A\) and \(B\)? Name two points on the same side of \(A\).', r'Trong hình ở mục 33.2, điểm nào nằm giữa hai điểm \(A\) và \(B\)? Kể tên hai điểm nằm cùng phía đối với \(A\).'),
  ('Order on the line: \\(A, O, B\\).', 'Thứ tự trên đường thẳng: \\(A, O, B\\).'),
  [T(r'The order is \(A, O, B\), so \(O\) is between \(A\) and \(B\); \(O\) and \(B\) are on the same side of \(A\).', r'Thứ tự là \(A, O, B\) nên \(O\) nằm giữa \(A\) và \(B\); \(O\) và \(B\) nằm cùng phía đối với \(A\).')],
  T(r'\(O\); \(O\) and \(B\).', r'Điểm \(O\); \(O\) và \(B\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Opposite rays', 'Hai tia đối nhau'),
  T(r'On line \(xy\), \(O\) lies between \(A\) and \(B\) (figure in 33.2). Name the ray opposite to ray \(OA\). Do rays \(OA\) and \(Ox\) coincide?', r'Trên đường thẳng \(xy\), \(O\) nằm giữa \(A\) và \(B\) (hình ở mục 33.2). Tia nào đối với tia \(OA\)? Tia \(OA\) và tia \(Ox\) có trùng nhau không?'),
  ('Same endpoint and same direction ⇒ coincide.', 'Chung gốc, cùng hướng thì trùng nhau.'),
  [T(r'\(A\) is on ray \(Ox\), so ray \(OA\) coincides with \(Ox\). The ray opposite to \(OA\) is \(OB\) (that is, \(Oy\)).', r'\(A\) thuộc tia \(Ox\) nên tia \(OA\) trùng với tia \(Ox\). Tia đối của tia \(OA\) là tia \(OB\) (tức tia \(Oy\)).')],
  T(r'\(OB\) (or \(Oy\)); yes.', r'Tia \(OB\) (hay \(Oy\)); có.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Points on rays', 'Điểm trên tia'),
  T(r'Point \(B\) lies on ray \(Ax\), point \(C\) lies on ray \(Bx\) (\(C\ne B\)). Which of \(A, B, C\) lies between the other two?', r'Điểm \(B\) thuộc tia \(Ax\), điểm \(C\) thuộc tia \(Bx\) (\(C\ne B\)). Trong ba điểm \(A, B, C\), điểm nào nằm giữa hai điểm còn lại?'),
  ('Draw it: the order on \\(Ax\\) is \\(A, B, C\\).', 'Vẽ hình: thứ tự trên tia \\(Ax\\) là \\(A, B, C\\).'),
  [T(r'Going from \(A\) in direction \(x\) we meet \(B\) first, then \(C\). So \(B\) lies between \(A\) and \(C\).', r'Đi từ \(A\) theo hướng \(x\) ta gặp \(B\) trước rồi đến \(C\). Vậy \(B\) nằm giữa \(A\) và \(C\).')],
  T(r'\(B\).', r'Điểm \(B\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Counting rays on a line', 'Đếm tia trên đường thẳng'),
  T(r'Draw a line and mark three points \(P, Q, R\) on it in this order. How many rays on the line have their endpoint at one of these points? Name the rays with endpoint \(Q\).', r'Vẽ một đường thẳng, lấy ba điểm \(P, Q, R\) theo thứ tự đó. Có bao nhiêu tia trên đường thẳng có gốc là một trong ba điểm đó? Kể tên các tia gốc \(Q\).'),
  ('Each point gives two opposite rays.', 'Mỗi điểm là gốc của hai tia đối nhau.'),
  [T(r'\(2\cdot 3=6\) rays. The rays with endpoint \(Q\) are \(QP\) and \(QR\) (opposite rays).', r'\(2\cdot 3=6\) tia. Các tia gốc \(Q\): tia \(QP\) và tia \(QR\) (hai tia đối nhau).')],
  T(r'6 rays; \(QP\), \(QR\).', r'6 tia; \(QP\), \(QR\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Noncollinear points', 'Ba điểm không thẳng hàng'),
  T(r'Points \(A, B, C\) are noncollinear. Name all the rays whose endpoint is one of the points and which pass through another of them.', r'Cho ba điểm \(A, B, C\) không thẳng hàng. Kể tên các tia có gốc là một trong ba điểm và đi qua một điểm khác trong ba điểm đó.'),
  ('Each point is the endpoint of 2 rays.', 'Mỗi điểm là gốc của 2 tia.'),
  [T(r'Endpoint \(A\): \(AB, AC\); endpoint \(B\): \(BA, BC\); endpoint \(C\): \(CA, CB\).', r'Gốc \(A\): \(AB, AC\); gốc \(B\): \(BA, BC\); gốc \(C\): \(CA, CB\).')],
  T(r'6 rays: \(AB, AC, BA, BC, CA, CB\).', r'6 tia: \(AB, AC, BA, BC, CA, CB\).'))

_SETS = sp_g6g.BANK(sp_g6g.L33_GROUPS, start=1, seeds=(6331, 6332, 6333))
practice = LEVEL_PRACTICE(sp_g6g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong order of letters:</b> ray \(AB\) has endpoint \(A\); ray \(BA\) is a different ray.', r'<b>Viết sai thứ tự:</b> tia \(AB\) có gốc \(A\); tia \(BA\) là tia khác.'),
 (r'<b>Opposite rays need a common endpoint:</b> rays \(AO\) and \(BO\) are not opposite rays.', r'<b>Hai tia đối nhau phải chung gốc:</b> tia \(AO\) và tia \(BO\) không phải hai tia đối nhau.'),
 (r'<b>“A ray has two ends”:</b> a ray has only one endpoint and extends forever on one side.', r'<b>“Tia có hai đầu”:</b> tia chỉ có một gốc và không bị giới hạn về một phía.')]
summary = [
 (r'If \(A, O, B\) are collinear in this order, \(O\) lies between \(A\) and \(B\).', r'\(A, O, B\) thẳng hàng theo thứ tự đó thì \(O\) nằm giữa \(A\) và \(B\).'),
 (r'Ray \(Ox\): endpoint \(O\); write the endpoint first.', r'Tia \(Ox\): gốc \(O\); viết gốc trước.'),
 (r'Two rays with the same endpoint forming a line are opposite rays.', r'Hai tia chung gốc tạo thành một đường thẳng là hai tia đối nhau.'),
 (r'Key English: between, ray, endpoint, opposite rays.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[nằm giữa]], [[tia]], [[gốc (của tia)]], [[hai tia đối nhau]].')]
checks = [
 (r'I can say which point lies between two others.', r'Em xác định được điểm nằm giữa hai điểm.'),
 (r'I can name rays and recognise opposite rays.', r'Em gọi tên được tia, nhận biết hai tia đối nhau.'),
 (r'I can count rays in simple cases.', r'Em đếm được số tia trong trường hợp đơn giản.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Points between Two Points. Rays', title_vi='Điểm nằm giữa hai điểm. Tia', topic=TOPIC,
       folder='basic-geometry', file='between-rays', catalog_title_vi='Điểm nằm giữa hai điểm. Tia',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='A point between two points; same side and opposite sides; rays and opposite rays.', level='Basic', minutes=90,
       description_vi='Bài 33 – Điểm nằm giữa hai điểm; cùng phía, khác phía; tia, hai tia đối nhau.',
       tags_vi=['tia', 'nằm giữa'], prerequisites=['g6-geometry-01'], tags=['ray', 'between'], order=330)
