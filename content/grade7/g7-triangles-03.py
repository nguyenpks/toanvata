# -*- coding: utf-8 -*-
"""Nội dung bài g7-triangles-03 = Toán 7 KNTT, Bài 33: Quan hệ giữa ba cạnh của một tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 9 – Lesson 33 (tr. 117–119)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7f
from fig_g7 import pt, seg, txt

LID = 'g7-triangles-03'
CH = 'Quan hệ giữa các yếu tố trong một tam giác'
TOPIC = ('Relationships in a Triangle', CH)
ensure_vocab([
 ('g7-tri-ineq', 'triangle inequality', 'bất đẳng thức tam giác', CH, 'By the triangle inequality, AB is less than AC + BC.', ''),
])
load_vocab()
assert 11 - 7 == 4 and 7 + 11 == 18 and len(range(5, 18)) == 13 and len(range(6, 21)) == 15

FIG = GEO({'view': [-0.6, 5.0, -0.7, 2.9], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 4.4, 0, off=[8, -8]), pt('A', 1.5, 2.4, off=[0, 10]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), txt(0.45, 1.35, '$c$'), txt(3.2, 1.35, '$b$'), txt(2.2, -0.35, '$a$')]},
  cap=('\\(b-c\\lt a\\lt b+c\\) (similarly for each side).', '\\(b-c\\lt a\\lt b+c\\) (tương tự với mỗi cạnh).'),
  alt=('Triangle ABC with sides a, b, c', ''), height=240)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 31–32', 'Bài 31–32'))
goals = [
 (r'state the triangle inequality;', r'phát biểu [[bất đẳng thức tam giác]];'),
 (r'check whether three lengths are the sides of a triangle;', r'kiểm tra ba độ dài có là ba cạnh của một tam giác không;'),
 (r'find the possible values of the third side; solve problems with isosceles triangles and frames.', r'tìm khoảng giá trị của cạnh thứ ba; giải bài toán về tam giác cân, khung tam giác.')]
vocab = [
 (r'<b>triangle inequality</b>; <b>difference &lt; third side &lt; sum</b>.', r'[[Bất đẳng thức tam giác]]; hiệu &lt; cạnh thứ ba &lt; tổng.'),
 (r'<b>possible triangle</b>, <b>longest side</b>, <b>range of values</b>.', r'Tam giác có thể dựng được, cạnh lớn nhất, khoảng giá trị.')]
phrases = [
 (r'<b>The third side must be shorter than the sum of the other two sides.</b>', r'Cạnh thứ ba phải nhỏ hơn tổng hai cạnh kia.'),
 (r'<b>Since \(3+4=7\), the lengths 3, 4, 7 cannot form a triangle.</b>', r'Vì \(3+4=7\) nên ba độ dài 3, 4, 7 không tạo thành tam giác.'),
 (r'<b>Think “difference &lt; \(x\) &lt; sum”.</b>', r'Ghi nhớ “hiệu &lt; \(x\) &lt; tổng”.')]
review = T(r'<b>Lesson 32.</b> The perpendicular segment is the shortest path from a point to a line.', r'<b>Bài 32.</b> Đường vuông góc là đường ngắn nhất từ một điểm đến một đường thẳng.')

theory = '<h3>33.1 %s</h3>' % TI('The triangle inequality', 'Bất đẳng thức tam giác')
theory += BOX('blue', ('Theorem', 'Định lí'),
  T(r'In any triangle, each side is <b>less than the sum</b> and <b>greater than the difference</b> of the other two sides: \(|b-c|\lt a\lt b+c\).', r'Trong một tam giác, mỗi cạnh <b>nhỏ hơn tổng</b> và <b>lớn hơn hiệu</b> hai cạnh còn lại: \(|b-c|\lt a\lt b+c\).'),
  T(r'Why? The straight segment \(BC\) is the shortest path from \(B\) to \(C\); the broken path \(B\to A\to C\) is longer.', r'Vì sao? Đoạn thẳng \(BC\) là đường ngắn nhất nối \(B\) và \(C\); đường gấp khúc \(B\to A\to C\) dài hơn.'))
theory += FIG
theory += BOX('mint', ('Checking three lengths', 'Kiểm tra ba độ dài'),
  T(r'Three lengths form a triangle exactly when the <b>longest</b> one is less than the sum of the other two. If it is equal or greater, the segments lie flat or do not meet.', r'Ba độ dài là ba cạnh của một tam giác khi và chỉ khi độ dài <b>lớn nhất</b> nhỏ hơn tổng hai độ dài còn lại. Nếu bằng hoặc lớn hơn thì các đoạn nằm thẳng hàng hoặc không khép kín được.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Can they form a triangle?', 'Có tạo thành tam giác không?'),
  T(r'Which sets can be the sides of a triangle? a) 5, 7, 9 cm; b) 3, 6, 10 cm; c) 4.5, 6, 10 cm; d) 8, 8, 16 cm.', r'Bộ ba độ dài nào là ba cạnh của một tam giác? a) 5, 7, 9 cm; b) 3, 6, 10 cm; c) 4,5; 6; 10 cm; d) 8, 8, 16 cm.'),
  ('Compare the longest with the sum of the others.', 'So sánh độ dài lớn nhất với tổng hai độ dài kia.'),
  [T(r'a) \(9\lt 5+7=12\): yes. b) \(10\gt 3+6=9\): no. c) \(10\lt 4.5+6=10.5\): yes. d) \(16=8+8\): no.', r'a) \(9\lt 5+7=12\): có. b) \(10\gt 3+6=9\): không. c) \(10\lt 4{,}5+6=10{,}5\): có. d) \(16=8+8\): không.')],
  T(r'a) and c).', r'a) và c).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Range of the third side', 'Khoảng giá trị cạnh thứ ba'),
  T(r'Two sides of a triangle are 7 cm and 11 cm. The third side \(x\) cm is a whole number. Find all possible values of \(x\).', r'Hai cạnh của một tam giác là 7 cm và 11 cm. Cạnh thứ ba \(x\) cm là số tự nhiên. Tìm mọi giá trị có thể của \(x\).'),
  ('Difference \\(\\lt x\\lt\\) sum.', 'Hiệu \\(\\lt x\\lt\\) tổng.'),
  [T(r'\(11-7\lt x\lt 11+7\), i.e. \(4\lt x\lt 18\).', r'\(11-7\lt x\lt 11+7\), tức là \(4\lt x\lt 18\).'),
   T(r'\(x\in\{5, 6, \ldots, 17\}\): 13 values. (\(x=4\) or \(x=18\) gives flat segments.)', r'\(x\in\{5; 6; \ldots; 17\}\): 13 giá trị. (\(x=4\) hoặc \(x=18\) thì ba đoạn nằm thẳng hàng.)')],
  T(r'\(5\le x\le 17\).', r'\(5\le x\le 17\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Isosceles triangle', 'Tam giác cân'),
  T(r'An isosceles triangle has two sides of 4 cm and 9 cm. Find its perimeter.', r'Một tam giác cân có hai cạnh dài 4 cm và 9 cm. Tính chu vi tam giác đó.'),
  ('Try both cases for the legs.', 'Xét hai trường hợp cạnh bên.'),
  [T(r'Legs 4 cm: \(4+4=8\lt 9\), impossible. Legs 9 cm: \(9+4\gt 9\), possible.', r'Cạnh bên 4 cm: \(4+4=8\lt 9\), không được. Cạnh bên 9 cm: \(9+4\gt 9\), được.'),
   T(r'Perimeter \(9+9+4=22\) cm.', r'Chu vi \(9+9+4=22\) cm.')],
  T(r'22 cm.', r'22 cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A hinged frame', 'Khung bản lề'),
  T(r'Two bars of 40 cm and 65 cm are joined at one end. Can a third bar of 25 cm close a triangular frame? A bar of 60 cm?', r'Hai thanh dài 40 cm và 65 cm được nối ở một đầu. Thanh thứ ba dài 25 cm có khép được khung tam giác không? Thanh 60 cm thì sao?'),
  ('\\(65-40\\lt x\\lt 65+40\\).', '\\(65-40\\lt x\\lt 65+40\\).'),
  [T(r'\(25\lt x\lt 105\). A 25 cm bar gives \(25+40=65\): the bars lie flat – no. A 60 cm bar: \(25\lt 60\lt 105\) – yes.', r'\(25\lt x\lt 105\). Thanh 25 cm: \(25+40=65\), ba thanh nằm thẳng – không được. Thanh 60 cm: \(25\lt 60\lt 105\) – được.')],
  T(r'No; yes.', r'Không; có.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Integer sides', 'Cạnh nguyên'),
  T(r'A triangle has sides 5 cm, 9 cm and \(n\) cm (\(n\) a whole number). Find the possible \(n\); for which \(n\) is the triangle isosceles; which \(n\) gives the greatest perimeter?', r'Một tam giác có các cạnh 5 cm, 9 cm và \(n\) cm (\(n\) là số tự nhiên). Tìm các giá trị có thể của \(n\); \(n\) bằng bao nhiêu thì tam giác cân; \(n\) nào cho chu vi lớn nhất?'),
  ('\\(4\\lt n\\lt 14\\).', '\\(4\\lt n\\lt 14\\).'),
  [T(r'\(9-5\lt n\lt 9+5\): \(n\in\{5, \ldots, 13\}\).', r'\(9-5\lt n\lt 9+5\): \(n\in\{5; \ldots; 13\}\).'),
   T(r'Isosceles for \(n=5\) or \(n=9\); greatest perimeter for \(n=13\): \(5+9+13=27\) cm.', r'Tam giác cân khi \(n=5\) hoặc \(n=9\); chu vi lớn nhất khi \(n=13\): \(5+9+13=27\) cm.')],
  T(r'\(5\le n\le 13\); 5 or 9; 13.', r'\(5\le n\le 13\); 5 hoặc 9; 13.'))

_SETS = sp_g7f.BANK(sp_g7f.L33_GROUPS, start=1, seeds=(7331, 7332, 7333))
practice = LEVEL_PRACTICE(sp_g7f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Checking only one pair:</b> always compare the <i>longest</i> length with the sum of the other two.', r'<b>Chỉ kiểm tra một cặp bất kì:</b> phải so độ dài <i>lớn nhất</i> với tổng hai độ dài kia.'),
 (r'<b>Allowing equality:</b> \(3, 4, 7\) is not a triangle because \(3+4=7\).', r'<b>Chấp nhận dấu bằng:</b> \(3, 4, 7\) không là tam giác vì \(3+4=7\).'),
 (r'<b>Isosceles case:</b> test both possibilities for the legs.', r'<b>Tam giác cân:</b> phải xét cả hai khả năng cạnh bên.')]
summary = [
 (r'\(|b-c|\lt a\lt b+c\) for every side \(a\).', r'\(|b-c|\lt a\lt b+c\) với mỗi cạnh \(a\).'),
 (r'Three lengths form a triangle ⇔ the longest is less than the sum of the other two.', r'Ba độ dài là ba cạnh của tam giác ⇔ độ dài lớn nhất nhỏ hơn tổng hai độ dài kia.'),
 (r'Key English: triangle inequality, sum, difference, longest side.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[bất đẳng thức tam giác]].')]
checks = [
 (r'I can check whether three lengths form a triangle.', r'Em kiểm tra được ba độ dài có tạo thành tam giác không.'),
 (r'I can find the range of the third side.', r'Em tìm được khoảng giá trị của cạnh thứ ba.'),
 (r'I can solve isosceles-triangle problems with the triangle inequality.', r'Em giải được bài toán tam giác cân bằng bất đẳng thức tam giác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Three Sides of a Triangle', title_vi='Quan hệ giữa ba cạnh của một tam giác', topic=TOPIC,
       folder='triangles', file='triangle-inequality', catalog_title_vi='Quan hệ giữa ba cạnh của một tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The triangle inequality; checking three lengths; range of the third side; isosceles triangles.', level='Basic', minutes=45,
       description_vi='Bài 33 – Bất đẳng thức tam giác; kiểm tra ba độ dài; khoảng giá trị cạnh thứ ba; tam giác cân.',
       tags_vi=['bất đẳng thức tam giác'], prerequisites=['g7-triangles-02'], tags=['triangle inequality'], order=330)
