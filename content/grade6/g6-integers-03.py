# -*- coding: utf-8 -*-
"""Nội dung bài g6-integers-03 = Toán 6 KNTT, Bài 15: Quy tắc dấu ngoặc – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 3 – Lesson 15."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6b

LID = 'g6-integers-03'
CH = 'Số nguyên'
TOPIC = ('Integers', CH)
ensure_vocab([
 ('g6-bracket-rule', 'bracket rule', 'quy tắc dấu ngoặc', CH, 'Use the bracket rule to remove the brackets.', ''),
 ('g6-remove-br', 'remove the brackets', 'bỏ dấu ngoặc', CH, 'Remove the brackets: 20 − (7 + 5) = 20 − 7 − 5.', ''),
])
load_vocab()
assert 232 - (581 + 132 - 331) == -150 and 125 - (115 - 99) == 109 and (12 + (-57)) - (-57 - (-12)) == 0 and -5 + 8 - 3 + 4 - 7 == -3 and 35 - (47 - 12) == 0

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Adding and subtracting integers (Lesson 14)', 'Cộng, trừ số nguyên (Bài 14)'))
goals = [
 (r'remove brackets correctly, keeping or changing the signs;', r'[[bỏ dấu ngoặc]] đúng [[quy tắc dấu ngoặc]] (giữ nguyên hoặc đổi dấu);'),
 (r'regroup terms to calculate sums of integers quickly;', r'nhóm lại các số hạng để tính nhanh tổng các số nguyên;'),
 (r'use brackets to write expressions for real situations and to find unknowns.', r'dùng dấu ngoặc để viết biểu thức cho tình huống thực tế, tìm số chưa biết.')]
vocab = [
 (r'<b>bracket rule</b>, <b>remove the brackets</b>, <b>keep the signs</b>, <b>change the signs</b>.', r'[[Quy tắc dấu ngoặc]], [[bỏ dấu ngoặc]], giữ nguyên dấu, đổi dấu.'),
 (r'<b>term</b>, <b>expression</b>, <b>value of an expression</b>.', r'Số hạng, [[biểu thức]], [[giá trị của biểu thức|tính giá trị]].'),
 (r'<b>brackets</b>: \(( )\), \([\ ]\), \(\{\ \}\).', r'[[Dấu ngoặc]]: \(( )\), \([\ ]\), \(\{\ \}\).')]
phrases = [
 (r'<b>If there is a “+” sign before the brackets, keep the signs of all the terms inside.</b>', r'Khi bỏ dấu ngoặc có dấu “+” đằng trước, giữ nguyên dấu các số hạng trong ngoặc.'),
 (r'<b>If there is a “−” sign before the brackets, change the signs of all the terms inside.</b>', r'Khi bỏ dấu ngoặc có dấu “−” đằng trước, đổi dấu tất cả các số hạng trong ngoặc.'),
 (r'<b>Which terms can we group together?</b>', r'Những số hạng nào có thể nhóm với nhau?')]
review = T(r'<b>Lesson 14.</b> \(a-b=a+(-b)\); the opposite of \(-a\) is \(a\).', r'<b>Bài 14.</b> \(a-b=a+(-b)\); số đối của \(-a\) là \(a\).')

theory = '<h3>15.1 %s</h3>' % TI('Bracket rules', 'Quy tắc dấu ngoặc')
theory += BOX('blue', ('Removing brackets', 'Bỏ dấu ngoặc'),
  T(r'“+” before the brackets: <b>keep</b> all the signs inside: \(a+(b-c)=a+b-c\).', r'Dấu “+” đằng trước: <b>giữ nguyên</b> dấu các số hạng trong ngoặc: \(a+(b-c)=a+b-c\).'),
  T(r'“−” before the brackets: <b>change</b> the sign of every term inside (\(+\) becomes \(-\), \(-\) becomes \(+\)): \(a-(b-c+d)=a-b+c-d\).', r'Dấu “−” đằng trước: <b>đổi dấu</b> tất cả các số hạng trong ngoặc (dấu \(+\) thành \(-\), dấu \(-\) thành \(+\)): \(a-(b-c+d)=a-b+c-d\).'),
  T(r'Conversely, we may put terms into brackets: after a “−” sign, change the signs of the terms put inside.', r'Ngược lại, khi đưa các số hạng vào trong ngoặc có dấu “−” đằng trước thì phải đổi dấu các số hạng đó.'))
theory += '<h3>15.2 %s</h3>' % TI('Sums of integers', 'Tổng đại số')
theory += BOX('mint', ('Regrouping', 'Nhóm số hạng'),
  T(r'A sequence of additions and subtractions of integers is a sum of integers: \(5-8+3=5+(-8)+3\). We may change the order of the terms (moving each with its sign) and group them as we like.', r'Một dãy các phép cộng, trừ số nguyên gọi là một tổng đại số: \(5-8+3=5+(-8)+3\). Ta có thể đổi chỗ các số hạng (kèm theo dấu của chúng) và nhóm chúng tùy ý.'),
  T(r'Example: \(232-(581+132-331)=232-581-132+331=(232-132)+(331-581)=100-250=-150\).', r'Ví dụ: \(232-(581+132-331)=232-581-132+331=(232-132)+(331-581)=100-250=-150\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Correct or not?', 'Đúng hay sai?'),
  T(r'Decide whether each step is correct; correct the wrong ones: a) \(15+(8-12)=15+8-12\); b) \(20-(7+5)=20-7+5\); c) \(-6-(-4+9)=-6+4-9\).', r'Mỗi cách bỏ ngoặc sau đúng hay sai? Sửa lại cho đúng: a) \(15+(8-12)=15+8-12\); b) \(20-(7+5)=20-7+5\); c) \(-6-(-4+9)=-6+4-9\).'),
  ('Look at the sign before the brackets.', 'Xem dấu trước dấu ngoặc.'),
  [T(r'a) Correct (keep the signs). b) Wrong: \(20-7-5\).', r'a) Đúng (giữ nguyên dấu). b) Sai: phải là \(20-7-5\).'),
   T(r'c) Correct: \(-4\to +4\), \(+9\to -9\).', r'c) Đúng: \(-4\to +4\), \(+9\to -9\).')],
  T(r'a) correct; b) wrong; c) correct.', r'a) đúng; b) sai; c) đúng.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Calculate quickly', 'Tính nhanh'),
  T(r'Calculate quickly: a) \(232-(581+132-331)\); b) \(125-(115-99)\).', r'Tính nhanh: a) \(232-(581+132-331)\); b) \(125-(115-99)\).'),
  ('Remove the brackets, then regroup.', 'Bỏ ngoặc rồi nhóm số hạng.'),
  [T(r'a) \(232-581-132+331=(232-132)+(331-581)=100+(-250)=-150\).', r'a) \(232-581-132+331=(232-132)+(331-581)=100+(-250)=-150\).'),
   T(r'b) \(125-115+99=10+99=109\).', r'b) \(125-115+99=10+99=109\).')],
  T(r'\(-150\); \(109\).', r'\(-150\); \(109\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Square brackets', 'Ngoặc vuông'),
  T(r'Calculate \([12+(-57)]-[-57-(-12)]\).', r'Tính \([12+(-57)]-[-57-(-12)]\).'),
  ('Remove the inner signs first.', 'Bỏ các dấu ngoặc tròn trước.'),
  [T(r'\(=[12-57]-[-57+12]=12-57+57-12\).', r'\(=[12-57]-[-57+12]=12-57+57-12\).'),
   T(r'\(=(12-12)+(-57+57)=0\).', r'\(=(12-12)+(-57+57)=0\).')],
  T(r'0.', r'0.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Find x', 'Tìm x'),
  T(r'Find the integer \(x\): a) \(35-(x-12)=20\); b) \(-(x+7)=-30\).', r'Tìm số nguyên \(x\), biết: a) \(35-(x-12)=20\); b) \(-(x+7)=-30\).'),
  ('Remove the brackets first.', 'Bỏ dấu ngoặc trước.'),
  [T(r'a) \(35-x+12=20\Rightarrow 47-x=20\Rightarrow x=27\).', r'a) \(35-x+12=20\Rightarrow 47-x=20\Rightarrow x=27\).'),
   T(r'b) \(-x-7=-30\Rightarrow -x=-23\Rightarrow x=23\).', r'b) \(-x-7=-30\Rightarrow -x=-23\Rightarrow x=23\).')],
  T(r'\(x=27\); \(x=23\).', r'\(x=27\); \(x=23\).'))
assert 35 - (27 - 12) == 20 and -(23 + 7) == -30
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A day of weather', 'Nhiệt độ trong ngày'),
  T(r'At 6 a.m. the temperature was \(-5\) °C. In the morning it rose by 8 °C, then dropped by 3 °C. In the afternoon and evening it rose by 4 °C, then dropped by 7 °C. a) Write one expression with brackets for the final temperature. b) Calculate it. c) Compare it with the temperature at 6 a.m.', r'Lúc 6 giờ sáng nhiệt độ là \(-5\) °C. Buổi sáng nhiệt độ tăng 8 °C rồi giảm 3 °C. Buổi chiều và tối nhiệt độ tăng 4 °C rồi giảm 7 °C. a) Viết một biểu thức có dấu ngoặc biểu diễn nhiệt độ cuối ngày. b) Tính nhiệt độ đó. c) So sánh với nhiệt độ lúc 6 giờ sáng.'),
  ('Rise: +, drop: −.', 'Tăng: +, giảm: −.'),
  [T(r'a) \(-5+(8-3)+(4-7)\).', r'a) \(-5+(8-3)+(4-7)\).'),
   T(r'b) \(-5+8-3+4-7=-3\) °C. c) \(-3-(-5)=2\): 2 °C higher than at 6 a.m.', r'b) \(-5+8-3+4-7=-3\) °C. c) \(-3-(-5)=2\): cao hơn lúc 6 giờ sáng 2 °C.')],
  T(r'\(-3\) °C, 2 °C higher.', r'\(-3\) °C, cao hơn 2 °C.'))

_SETS = sp_g6b.BANK(sp_g6b.L15_GROUPS, start=1, seeds=(6151, 6152, 6153))
practice = LEVEL_PRACTICE(sp_g6b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Changing only the first sign:</b> \(20-(7+5)\ne 20-7+5\); every sign inside changes: \(20-7-5\).', r'<b>Chỉ đổi dấu số hạng đầu:</b> \(20-(7+5)\ne 20-7+5\); phải đổi dấu mọi số hạng: \(20-7-5\).'),
 (r'<b>Changing signs after “+”:</b> \(15+(8-12)=15+8-12\), nothing changes.', r'<b>Đổi dấu khi trước ngoặc là “+”:</b> \(15+(8-12)=15+8-12\), không đổi dấu.'),
 (r'<b>Moving a term without its sign:</b> in \(5-8+3\), the term is \(-8\), not 8.', r'<b>Đổi chỗ số hạng mà bỏ dấu:</b> trong \(5-8+3\), số hạng là \(-8\), không phải 8.')]
summary = [
 (r'\(a+(b-c)=a+b-c\); \(a-(b-c)=a-b+c\).', r'\(a+(b-c)=a+b-c\); \(a-(b-c)=a-b+c\).'),
 (r'In a sum of integers, terms may be moved (with their signs) and grouped.', r'Trong tổng đại số, có thể đổi chỗ (kèm dấu) và nhóm các số hạng tùy ý.'),
 (r'Use brackets to write one expression for several changes.', r'Dùng dấu ngoặc để viết một biểu thức cho nhiều lần thay đổi.'),
 (r'Key English: bracket rule, remove the brackets, keep / change the signs.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[quy tắc dấu ngoặc]], [[bỏ dấu ngoặc]], [[dấu ngoặc]].')]
checks = [
 (r'I can remove brackets correctly.', r'Em bỏ dấu ngoặc đúng quy tắc.'),
 (r'I can regroup terms to calculate quickly.', r'Em nhóm được các số hạng để tính nhanh.'),
 (r'I can find an unknown in an expression with brackets.', r'Em tìm được số chưa biết trong biểu thức có dấu ngoặc.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Bracket Rules', title_vi='Quy tắc dấu ngoặc', topic=TOPIC,
       folder='integers', file='bracket-rules', catalog_title_vi='Quy tắc dấu ngoặc',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Removing brackets with “+” or “−” in front; regrouping terms; quick calculation; finding unknowns.', level='Basic', minutes=45,
       description_vi='Bài 15 – Quy tắc dấu ngoặc; tổng đại số, nhóm số hạng; tính nhanh; tìm x.',
       tags_vi=['quy tắc dấu ngoặc'], prerequisites=['g6-integers-02'], tags=['bracket rule'], order=150)
