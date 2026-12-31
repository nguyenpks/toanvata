# -*- coding: utf-8 -*-
"""Nội dung bài g6-geometry-01 = Toán 6 KNTT, Bài 32: Điểm và đường thẳng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 8 – Lesson 32."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6g
import fig_g6 as F

LID = 'g6-geometry-01'
CH = 'Những hình hình học cơ bản'
TOPIC = ('Basic geometric figures', CH)
ensure_vocab([
 ('g6-point', 'point', 'điểm', CH, 'Point A lies on line d.', ''),
])
load_vocab()

F_PT = F.pt_line(cap=('\\(A\\in d,\\ C\\in d,\\ B\\notin d\\).', '\\(A\\in d,\\ C\\in d,\\ B\\notin d\\).'))
F_COL = F.collinear(cap=('\\(A, B, C\\) are collinear; \\(A, D, C\\) are noncollinear.', 'Ba điểm \\(A, B, C\\) thẳng hàng; ba điểm \\(A, D, C\\) không thẳng hàng.'))
F_REL = F.lines_rel(cap=('(1) \\(a\\parallel b\\): parallel; (2) \\(m, n\\) intersect at \\(O\\); (3) \\(c, d\\) coincide.', '(1) \\(a\\parallel b\\): song song; (2) \\(m, n\\) cắt nhau tại \\(O\\); (3) \\(c, d\\) trùng nhau.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Plane figures (Chapter 4)', 'Hình phẳng trong thực tiễn (Chương 4)'))
goals = [
 (r'recognise points and lines; use the symbols \(\in\), \(\notin\);', r'nhận biết [[điểm]], [[đường thẳng]]; dùng kí hiệu \(\in\), \(\notin\);'),
 (r'recognise collinear and noncollinear points;', r'nhận biết [[ba điểm thẳng hàng]], ba điểm không thẳng hàng;'),
 (r'recognise parallel, intersecting and coincident lines; count lines through given points.', r'nhận biết hai đường thẳng [[song song]], [[cắt nhau]], [[trùng nhau]]; đếm số đường thẳng đi qua các điểm cho trước.')]
vocab = [
 (r'<b>point</b>, <b>line</b>, <b>lie on</b>, <b>pass through</b>.', r'[[Điểm]], [[đường thẳng]], [[thuộc]] (nằm trên), [[đi qua]].'),
 (r'<b>collinear</b>, <b>noncollinear</b>.', r'[[Thẳng hàng]], không thẳng hàng.'),
 (r'<b>parallel</b>, <b>intersect</b>, <b>(point of) intersection</b>, <b>coincide</b>.', r'[[Song song]], [[cắt nhau]], [[giao điểm]], [[trùng nhau]].')]
phrases = [
 (r'<b>\(A\in d\)</b> is read “point \(A\) lies on line \(d\)”; <b>\(B\notin d\)</b>: “\(B\) does not lie on \(d\)”.', r'\(A\in d\) đọc là “điểm \(A\) thuộc đường thẳng \(d\)”; \(B\notin d\): “\(B\) không thuộc \(d\)”.'),
 (r'<b>Lines \(a\) and \(b\) intersect at \(P\).</b>', r'Hai đường thẳng \(a\) và \(b\) cắt nhau tại \(P\).'),
 (r'<b>How many sets of three collinear points are there?</b>', r'Có bao nhiêu bộ ba điểm thẳng hàng?')]
review = T(r'<b>Chapter 4.</b> Squares, rectangles and triangles have sides that are parts of lines.', r'<b>Chương 4.</b> Cạnh của hình vuông, hình chữ nhật, tam giác là một phần của đường thẳng.')

theory = '<h3>32.1 %s</h3>' % TI('Points and lines', 'Điểm và đường thẳng')
theory += BOX('blue', ('Points, lines', 'Điểm, đường thẳng'),
  T(r'A dot made by a pencil tip is a model of a <b>point</b>; points are named by capital letters \(A, B, C,\dots\). A tight string is a model of a <b>line</b>; lines are named by lower-case letters \(a, b, d,\dots\). A line has no end.', r'Dấu chấm nhỏ bằng đầu bút chì là hình ảnh của <b>điểm</b>; dùng chữ in hoa \(A, B, C,\dots\) để đặt tên điểm. Sợi chỉ căng thẳng là hình ảnh của <b>đường thẳng</b>; dùng chữ thường \(a, b, d,\dots\) để đặt tên. Đường thẳng không bị giới hạn về hai phía.'),
  T(r'\(A\in d\): \(A\) lies on \(d\) (line \(d\) passes through \(A\)). \(B\notin d\): \(B\) does not lie on \(d\).', r'\(A\in d\): điểm \(A\) thuộc đường thẳng \(d\) (\(d\) đi qua \(A\)). \(B\notin d\): \(B\) không thuộc \(d\).'),
  T(r'<b>Through two distinct points \(A, B\) there is exactly one line</b>, called line \(AB\) (or \(BA\)).', r'<b>Có một và chỉ một đường thẳng đi qua hai điểm phân biệt \(A, B\)</b>, gọi là đường thẳng \(AB\) (hay \(BA\)).'))
theory += F_PT
theory += '<h3>32.2 %s</h3>' % TI('Collinear points', 'Ba điểm thẳng hàng')
theory += BOX('mint', ('Collinear', 'Thẳng hàng'),
  T(r'Three points lying on the same line are <b>collinear</b>; otherwise they are <b>noncollinear</b>.', r'Ba điểm cùng thuộc một đường thẳng là <b>ba điểm thẳng hàng</b>; ngược lại là ba điểm không thẳng hàng.'),
  T(r'Among \(n\) points with no three collinear, the number of lines through two of them is \(\dfrac{n(n-1)}{2}\).', r'Với \(n\) điểm, không có ba điểm nào thẳng hàng, số đường thẳng đi qua hai trong các điểm đó là \(\dfrac{n(n-1)}{2}\).'))
theory += F_COL
theory += '<h3>32.3 %s</h3>' % TI('Two lines', 'Hai đường thẳng')
theory += BOX('yellow', ('Parallel, intersecting, coincident', 'Song song, cắt nhau, trùng nhau'),
  T(r'Two lines with <b>no</b> common point are <b>parallel</b>; with <b>exactly one</b> common point they <b>intersect</b> (that point is the <b>intersection</b>); with two common points they <b>coincide</b>.', r'Hai đường thẳng <b>không có</b> điểm chung: <b>song song</b>; có <b>đúng một</b> điểm chung: <b>cắt nhau</b> (điểm chung là <b>giao điểm</b>); có hai điểm chung: <b>trùng nhau</b>.'),
  T(r'Two lines that do not coincide are called <b>distinct</b>: they are either parallel or intersecting.', r'Hai đường thẳng không trùng nhau gọi là hai đường thẳng <b>phân biệt</b>: chúng hoặc song song, hoặc cắt nhau.'))
theory += F_REL

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Symbols', 'Kí hiệu'),
  T(r'Look at the figure in 32.1. Use \(\in\), \(\notin\) to complete: \(A\ \square\ d\), \(B\ \square\ d\), \(C\ \square\ d\).', r'Quan sát hình ở mục 32.1. Điền kí hiệu \(\in\), \(\notin\): \(A\ \square\ d\), \(B\ \square\ d\), \(C\ \square\ d\).'),
  ('Is the point on line \\(d\\)?', 'Điểm có nằm trên \\(d\\) không?'),
  [T(r'\(A\) and \(C\) are on \(d\); \(B\) is not.', r'\(A\) và \(C\) nằm trên \(d\); \(B\) không nằm trên \(d\).')],
  T(r'\(A\in d\), \(B\notin d\), \(C\in d\).', r'\(A\in d\), \(B\notin d\), \(C\in d\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Collinear points', 'Ba điểm thẳng hàng'),
  T(r'In the figure in 32.2, name a set of three collinear points and a set of three noncollinear points.', r'Trong hình ở mục 32.2, kể tên một bộ ba điểm thẳng hàng và một bộ ba điểm không thẳng hàng.'),
  ('Collinear: on one line.', 'Thẳng hàng: cùng nằm trên một đường thẳng.'),
  [T(r'\(A, B, C\) lie on one line. \(D\) is not on line \(AC\), so \(A, D, C\) (also \(A, B, D\) and \(B, C, D\)) are noncollinear.', r'\(A, B, C\) cùng nằm trên một đường thẳng. \(D\) không thuộc đường thẳng \(AC\) nên \(A, D, C\) (cũng như \(A, B, D\); \(B, C, D\)) không thẳng hàng.')],
  T(r'Collinear: \(A, B, C\); noncollinear: e.g. \(A, D, C\).', r'Thẳng hàng: \(A, B, C\); không thẳng hàng: chẳng hạn \(A, D, C\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Two lines', 'Vị trí hai đường thẳng'),
  T(r'Give an example of two parallel lines and two intersecting lines in your classroom.', r'Tìm trong lớp học một ví dụ về hai đường thẳng song song và hai đường thẳng cắt nhau.'),
  ('Look at edges of the board, the door, the desk.', 'Quan sát mép bảng, cửa, mặt bàn.'),
  [T(r'The top and bottom edges of the board do not meet: parallel. The top edge and the left edge meet at a corner: intersecting.', r'Mép trên và mép dưới của bảng không gặp nhau: song song. Mép trên và mép trái gặp nhau tại một góc bảng: cắt nhau.')],
  T(r'For example, opposite edges of the board (parallel); adjacent edges (intersecting).', r'Chẳng hạn, hai mép đối diện của bảng (song song); hai mép kề nhau (cắt nhau).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Counting lines', 'Đếm đường thẳng'),
  T(r'Mark three noncollinear points \(A, B, C\). Draw the lines through each pair of points. How many lines are there? Name them.', r'Vẽ ba điểm \(A, B, C\) không thẳng hàng. Vẽ các đường thẳng đi qua từng cặp điểm. Có bao nhiêu đường thẳng? Kể tên.'),
  ('One line for each pair.', 'Mỗi cặp điểm cho một đường thẳng.'),
  [T(r'The pairs are \(A, B\); \(B, C\); \(C, A\). Since the points are noncollinear, the three lines are distinct.', r'Các cặp điểm: \(A, B\); \(B, C\); \(C, A\). Vì ba điểm không thẳng hàng nên ba đường thẳng phân biệt.')],
  T(r'3 lines: \(AB, BC, CA\).', r'3 đường thẳng: \(AB, BC, CA\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Many points', 'Nhiều điểm'),
  T(r'There are 6 points, no three of them collinear. How many lines pass through two of these points?', r'Cho 6 điểm, không có ba điểm nào thẳng hàng. Có bao nhiêu đường thẳng đi qua hai trong 6 điểm đó?'),
  ('Each point joins 5 others; each line is counted twice.', 'Mỗi điểm nối với 5 điểm còn lại; mỗi đường thẳng được đếm hai lần.'),
  [T(r'\(6\cdot 5=30\) pairs counted in order; each line is counted twice: \(30\div 2=15\).', r'\(6\cdot 5=30\) (mỗi đường thẳng được tính hai lần); \(30:2=15\).')],
  T(r'15 lines.', r'15 đường thẳng.'))

_SETS = sp_g6g.BANK(sp_g6g.L32_GROUPS, start=1, seeds=(6321, 6322, 6323))
practice = LEVEL_PRACTICE(sp_g6g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong symbol:</b> \(d\in A\) is wrong; write the point first: \(A\in d\).', r'<b>Viết sai kí hiệu:</b> viết \(d\in A\) là sai; điểm viết trước: \(A\in d\).'),
 (r'<b>“Two lines can meet at two points”:</b> two distinct lines have at most one common point.', r'<b>“Hai đường thẳng có thể có hai điểm chung”:</b> hai đường thẳng phân biệt có nhiều nhất một điểm chung.'),
 (r'<b>Counting lines twice:</b> line \(AB\) and line \(BA\) are the same line.', r'<b>Đếm trùng:</b> đường thẳng \(AB\) và \(BA\) là một.')]
summary = [
 (r'\(A\in d\), \(B\notin d\); through two distinct points there is exactly one line.', r'\(A\in d\), \(B\notin d\); có một và chỉ một đường thẳng đi qua hai điểm phân biệt.'),
 (r'Collinear points lie on the same line.', r'Ba điểm thẳng hàng cùng thuộc một đường thẳng.'),
 (r'Two lines: parallel (no common point), intersecting (one), coincident (two or more).', r'Hai đường thẳng: song song (không có điểm chung), cắt nhau (một điểm chung), trùng nhau (hai điểm chung trở lên).'),
 (r'Key English: point, line, lie on, collinear, parallel, intersect, coincide.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[điểm]], [[đường thẳng]], [[thẳng hàng]], [[song song]], [[cắt nhau]], [[trùng nhau]].')]
checks = [
 (r'I can use \(\in\), \(\notin\).', r'Em dùng được kí hiệu \(\in\), \(\notin\).'),
 (r'I can recognise collinear points.', r'Em nhận biết được ba điểm thẳng hàng.'),
 (r'I can tell whether two lines are parallel, intersecting or coincident.', r'Em nhận biết được hai đường thẳng song song, cắt nhau, trùng nhau.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Points and Lines', title_vi='Điểm và đường thẳng', topic=TOPIC,
       folder='basic-geometry', file='points-lines', catalog_title_vi='Điểm và đường thẳng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Points and lines; collinear points; parallel, intersecting and coincident lines.', level='Basic', minutes=90,
       description_vi='Bài 32 – Điểm, đường thẳng; ba điểm thẳng hàng; hai đường thẳng song song, cắt nhau, trùng nhau.',
       tags_vi=['điểm', 'đường thẳng'], prerequisites=['g6-decimals-04'], tags=['point', 'line'], order=320)
