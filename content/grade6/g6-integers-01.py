# -*- coding: utf-8 -*-
"""Nội dung bài g6-integers-01 = Toán 6 KNTT, Bài 13: Tập hợp các số nguyên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 3 – Lesson 13."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import NUMLINE, TBL
import sp_g6b

LID = 'g6-integers-01'
CH = 'Số nguyên'
TOPIC = ('Integers', CH)
ensure_vocab([
 ('g6-pos-int', 'positive integer', 'số nguyên dương', CH, '12 is a positive integer.', ''),
 ('g6-neg-int', 'negative integer', 'số nguyên âm', CH, '−7 is a negative integer.', ''),
 ('g6-set-z', 'the set of integers (ℤ)', 'tập hợp các số nguyên', CH, 'The set of integers is denoted by ℤ.', 'ℤ'),
 ('g6-pos-dir', 'positive direction', 'chiều dương', CH, 'The positive direction is from left to right.', ''),
 ('g6-neg-dir', 'negative direction', 'chiều âm', CH, 'The negative direction is from right to left.', ''),
 ('g6-sea-level', 'sea level', 'mực nước biển', CH, 'A diver is 12 m below sea level.', ''),
])
load_vocab()

F_NL = NUMLINE(-5, 5, 1, pts=[(-3, 'A'), (2, 'B')], cap=('The number line: negative integers to the left of 0, positive integers to the right; \\(-3\\lt 2\\).', 'Trục số: số nguyên âm nằm bên trái điểm 0, số nguyên dương nằm bên phải; \\(-3\\lt 2\\).'), px=520, u=1.0)
F_T = TBL([('City', 'Thành phố'), 'A', 'B', 'C', 'D'], [[('Temperature (°C)', 'Nhiệt độ (°C)'), '\\(-6\\)', '\\(3\\)', '\\(-2\\)', '\\(0\\)']], ('Temperatures at 7 a.m.', 'Nhiệt độ lúc 7 giờ sáng'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Natural numbers (Chapter 1)', 'Số tự nhiên (Chương 1)'))
goals = [
 (r'recognize positive integers, negative integers and the set \(\mathbb{Z}\);', r'nhận biết [[số nguyên dương]], [[số nguyên âm]], [[tập hợp các số nguyên]] \(\mathbb{Z}\);'),
 (r'represent integers on a number line; find opposite numbers;', r'biểu diễn số nguyên trên [[trục số]]; tìm [[số đối]];'),
 (r'compare and order integers; use them for temperature, height and money.', r'so sánh, sắp xếp số nguyên; dùng số nguyên để biểu diễn nhiệt độ, độ cao, tiền.')]
vocab = [
 (r'<b>integer</b>, <b>positive integer</b>, <b>negative integer</b>, <b>the set of integers</b> \(\mathbb{Z}\).', r'[[Số nguyên]], [[số nguyên dương]], [[số nguyên âm]], [[tập hợp các số nguyên]] \(\mathbb{Z}\).'),
 (r'<b>number line</b>, <b>positive direction</b>, <b>negative direction</b>, <b>opposite number</b>.', r'[[Trục số]], [[chiều dương]], [[chiều âm]], [[số đối]].'),
 (r'\(-2\) is read “negative two”; <b>above/below sea level</b>.', r'\(-2\) đọc là “âm hai”; trên/dưới [[mực nước biển]].')]
phrases = [
 (r'<b>\(-2\gt -5\): negative two is greater than negative five.</b>', r'\(-2\gt -5\): âm hai lớn hơn âm năm.'),
 (r'<b>\(-3\) is to the left of 0 on the number line.</b>', r'Trên trục số, điểm \(-3\) nằm bên trái điểm 0.'),
 (r'<b>The diver is 12 m below sea level: \(-12\) m.</b>', r'Thợ lặn ở độ sâu 12 m dưới mực nước biển: \(-12\) m.')]
review = T(r'<b>Lesson 3.</b> On a number ray, the smaller number lies to the left.', r'<b>Bài 3.</b> Trên tia số, số nhỏ hơn nằm bên trái.')

theory = '<h3>13.1 %s</h3>' % TI('Integers', 'Số nguyên')
theory += BOX('blue', ('The set of integers', 'Tập hợp các số nguyên'),
  T(r'The numbers \(-1, -2, -3, \ldots\) are <b>negative integers</b>; \(1, 2, 3, \ldots\) are <b>positive integers</b>. Together with 0 they form the <b>set of integers</b> \(\mathbb{Z}=\{\ldots; -3; -2; -1; 0; 1; 2; 3; \ldots\}\). 0 is neither positive nor negative.', r'Các số \(-1, -2, -3, \ldots\) là các <b>số nguyên âm</b>; \(1, 2, 3, \ldots\) là các <b>số nguyên dương</b>. Chúng cùng với số 0 tạo thành <b>tập hợp các số nguyên</b> \(\mathbb{Z}=\{\ldots; -3; -2; -1; 0; 1; 2; 3; \ldots\}\). Số 0 không là số nguyên dương, cũng không là số nguyên âm.'),
  T(r'Negative integers describe quantities below a reference level: temperatures below 0 °C, heights below sea level, money spent, basement floors, years BC.', r'Số nguyên âm dùng để biểu thị các đại lượng dưới mức mốc: nhiệt độ dưới 0 °C, độ cao dưới mực nước biển, số tiền tiêu đi, tầng hầm, năm trước Công nguyên.'))
theory += '<h3>13.2 %s</h3>' % TI('The number line and comparison', 'Trục số và so sánh')
theory += BOX('mint', ('Number line', 'Trục số'), F_NL,
  T(r'Two points at the same distance from 0 on opposite sides represent <b>opposite numbers</b>: \(3\) and \(-3\). The opposite of 0 is 0.', r'Hai điểm cách đều điểm 0 và nằm về hai phía của 0 biểu diễn hai <b>số đối</b> nhau: \(3\) và \(-3\). Số đối của 0 là 0.'),
  T(r'On a horizontal number line, if \(a\lt b\) then \(a\) lies to the left of \(b\). Every negative integer is less than 0 and less than every positive integer. For two negative integers, the one farther from 0 is smaller: \(-8\lt -3\).', r'Trên trục số nằm ngang, nếu \(a\lt b\) thì điểm \(a\) nằm bên trái điểm \(b\). Mọi số nguyên âm đều nhỏ hơn 0 và nhỏ hơn mọi số nguyên dương. Với hai số nguyên âm, số nào xa 0 hơn thì nhỏ hơn: \(-8\lt -3\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Positive or negative?', 'Dương hay âm?'),
  T(r'Which of the numbers \(-8; 5; 0; -15; 12\) are positive integers, which are negative integers? Is \(-8\in\mathbb{N}\)? Is \(-8\in\mathbb{Z}\)?', r'Trong các số \(-8; 5; 0; -15; 12\), số nào là số nguyên dương, số nào là số nguyên âm? \(-8\) có thuộc \(\mathbb{N}\) không? có thuộc \(\mathbb{Z}\) không?'),
  ('Look at the sign.', 'Xem dấu của số.'),
  [T(r'Positive: 5, 12. Negative: \(-8\), \(-15\). 0 is neither.', r'Số nguyên dương: 5; 12. Số nguyên âm: \(-8\); \(-15\). Số 0 không là số nguyên dương, cũng không là số nguyên âm.'),
   T(r'\(-8\notin\mathbb{N}\), \(-8\in\mathbb{Z}\).', r'\(-8\notin\mathbb{N}\), \(-8\in\mathbb{Z}\).')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Integers around us', 'Số nguyên quanh ta'),
  T(r'A diver is 12 m below sea level, while a helicopter is 35 m above sea level. a) Represent their positions by integers (sea level is 0). b) Which position is represented by the greater integer?', r'Một thợ lặn ở độ sâu 12 m dưới mực nước biển, còn một chiếc trực thăng bay ở độ cao 35 m trên mực nước biển. a) Biểu diễn vị trí của chúng bằng số nguyên (mực nước biển là 0). b) Vị trí nào ứng với số nguyên lớn hơn?'),
  ('Below: negative; above: positive.', 'Dưới mực nước biển: âm; trên: dương.'),
  [T(r'a) Diver: \(-12\); helicopter: \(35\).', r'a) Thợ lặn: \(-12\); trực thăng: \(35\).'),
   T(r'b) Every positive integer is greater than every negative integer: \(35\gt -12\).', r'b) Mọi số nguyên dương đều lớn hơn mọi số nguyên âm: \(35\gt -12\).')],
  T(r'\(-12\) and \(35\); the helicopter.', r'\(-12\) và \(35\); vị trí của trực thăng.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Opposite numbers', 'Số đối'),
  T(r'Find the opposite numbers of \(7\), \(-4\), \(0\), \(-125\). Which integers are at distance 4 from 0 on the number line?', r'Tìm số đối của \(7\), \(-4\), \(0\), \(-125\). Những số nguyên nào cách điểm 0 đúng 4 đơn vị trên trục số?'),
  ('Opposite numbers are symmetric about 0.', 'Hai số đối nhau đối xứng qua điểm 0.'),
  [T(r'Opposites: \(-7\); \(4\); \(0\); \(125\).', r'Các số đối: \(-7\); \(4\); \(0\); \(125\).'),
   T(r'Distance 4 from 0: \(4\) and \(-4\).', r'Cách 0 bốn đơn vị: \(4\) và \(-4\).')],
  T(r'\(-7; 4; 0; 125\); \(\pm 4\).', r'\(-7; 4; 0; 125\); \(4\) và \(-4\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Temperatures', 'Nhiệt độ'),
  T(r'The table shows temperatures at 7 a.m. a) Which city is the coldest? the warmest? b) Arrange the temperatures in increasing order.', r'Bảng cho biết nhiệt độ lúc 7 giờ sáng. a) Thành phố nào lạnh nhất? ấm nhất? b) Sắp xếp các nhiệt độ theo thứ tự tăng dần.') + F_T,
  ('Negative < 0 < positive.', 'Số âm < 0 < số dương.'),
  [T(r'\(-6\lt -2\lt 0\lt 3\).', r'\(-6\lt -2\lt 0\lt 3\).'),
   T(r'a) Coldest: A (\(-6\) °C); warmest: B (\(3\) °C).', r'a) Lạnh nhất: A (\(-6\) °C); ấm nhất: B (\(3\) °C).')],
  T(r'\(-6; -2; 0; 3\).', r'\(-6; -2; 0; 3\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Who is right?', 'Ai đúng?'),
  T(r'Huy says: “Because \(8\gt 5\), we also have \(-8\gt -5\).” A lift stops at floors \(-3; 5; -1; 2; 0\). a) Is Huy right? b) Arrange the floors in decreasing order. c) Which floors are below the ground floor?', r'Huy nói: “Vì \(8\gt 5\) nên \(-8\gt -5\).” Một thang máy dừng ở các tầng \(-3; 5; -1; 2; 0\). a) Huy nói đúng không? b) Sắp xếp các tầng theo thứ tự giảm dần. c) Những tầng nào ở dưới tầng trệt?'),
  ('Look at the number line.', 'Quan sát trục số.'),
  [T(r'a) No: \(-8\) lies to the left of \(-5\), so \(-8\lt -5\).', r'a) Không đúng: điểm \(-8\) nằm bên trái điểm \(-5\) nên \(-8\lt -5\).'),
   T(r'b) \(5; 2; 0; -1; -3\). c) Floors \(-1\) and \(-3\).', r'b) \(5; 2; 0; -1; -3\). c) Tầng \(-1\) và tầng \(-3\).')],
  T(r'Huy is wrong; \(5; 2; 0; -1; -3\).', r'Huy sai; \(5; 2; 0; -1; -3\).'))

_SETS = sp_g6b.BANK(sp_g6b.L13_GROUPS, start=1, seeds=(6131, 6132, 6133))
practice = LEVEL_PRACTICE(sp_g6b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Comparing negatives like naturals:</b> \(8\gt 5\) but \(-8\lt -5\).', r'<b>So sánh số âm như số tự nhiên:</b> \(8\gt 5\) nhưng \(-8\lt -5\).'),
 (r'<b>Calling 0 positive:</b> 0 is neither positive nor negative.', r'<b>Coi 0 là số dương:</b> số 0 không dương cũng không âm.'),
 (r'<b>Reading \(-2\) as “minus two” in English:</b> say “negative two”.', r'<b>Đọc nhầm:</b> \(-2\) đọc là “âm hai”; tiếng Anh đọc là “negative two”.')]
summary = [
 (r'\(\mathbb{Z}=\{\ldots; -2; -1; 0; 1; 2; \ldots\}\); \(\mathbb{N}\subset\mathbb{Z}\).', r'\(\mathbb{Z}=\{\ldots; -2; -1; 0; 1; 2; \ldots\}\); mọi số tự nhiên đều là số nguyên.'),
 (r'Opposite numbers: \(a\) and \(-a\), at the same distance from 0.', r'Hai số đối nhau: \(a\) và \(-a\), cách đều điểm 0.'),
 (r'Negative \(\lt\) 0 \(\lt\) positive; for negatives, farther from 0 means smaller.', r'Số âm \(\lt\) 0 \(\lt\) số dương; với số âm, càng xa 0 càng nhỏ.'),
 (r'Key English: integer, positive, negative, number line, opposite number, sea level.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số nguyên]], [[số nguyên dương]], [[số nguyên âm]], [[trục số]], [[số đối]], [[mực nước biển]].')]
checks = [
 (r'I can recognize positive and negative integers.', r'Em nhận biết được số nguyên dương, số nguyên âm.'),
 (r'I can compare and order integers.', r'Em so sánh, sắp xếp được các số nguyên.'),
 (r'I can use integers for real situations.', r'Em dùng được số nguyên trong tình huống thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Set of Integers', title_vi='Tập hợp các số nguyên', topic=TOPIC,
       folder='integers', file='set-of-integers', catalog_title_vi='Tập hợp các số nguyên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Positive and negative integers; the set ℤ; the number line; opposite numbers; comparing and ordering integers.', level='Basic', minutes=45,
       description_vi='Bài 13 – Số nguyên dương, số nguyên âm, tập hợp ℤ; trục số; số đối; so sánh, sắp xếp số nguyên.',
       tags_vi=['số nguyên', 'trục số'], prerequisites=['g6-divisibility-05'], tags=['integer', 'number line'], order=130)
