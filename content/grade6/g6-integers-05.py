# -*- coding: utf-8 -*-
"""Nội dung bài g6-integers-05 = Toán 6 KNTT, Bài 17: Phép chia hết. Ước và bội của một số nguyên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 3 – Lesson 17. Q11: ước – divisor (positive / negative divisor)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6b

LID = 'g6-integers-05'
CH = 'Số nguyên'
TOPIC = ('Integers', CH)
ensure_vocab([
 ('g6-divisor-int', 'divisor (= factor)', 'ước (của số nguyên)', CH, '−3 is a divisor of 12.', ''),
 ('g6-pos-divisor', 'positive divisor', 'ước dương', CH, '3 is a positive divisor of 12.', ''),
 ('g6-neg-divisor', 'negative divisor', 'ước âm', CH, '−3 is a negative divisor of 12.', ''),
])
load_vocab()
assert (-84) // (-7) == 12 and 144 // (-12) == -12 and (-225) // 15 == -15 and (-288) // (-24) == 12

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Multiplication of integers (Lesson 16)', 'Phép nhân số nguyên (Bài 16)'))
goals = [
 (r'carry out exact division of integers and decide the sign of the quotient;', r'thực hiện phép chia hết hai số nguyên, xác định dấu của [[thương]];'),
 (r'find the divisors and the multiples of an integer;', r'tìm các [[ước|ước (của số nguyên)]] và [[bội]] của một số nguyên;'),
 (r'apply division of integers in real situations.', r'vận dụng phép chia số nguyên vào tình huống thực tế.')]
vocab = [
 (r'<b>divisible by</b>, <b>quotient</b>.', r'[[Chia hết cho]], [[thương]].'),
 (r'<b>divisor</b> (= factor), <b>positive divisor</b>, <b>negative divisor</b>, <b>multiple</b>.', r'[[Ước|ước (của số nguyên)]], [[ước dương]], [[ước âm]], [[bội]].'),
 (r'\(a\div b=q\): “\(a\) divided by \(b\) equals \(q\)”.', r'\(a:b=q\): “\(a\) chia cho \(b\) bằng \(q\)”.')]
phrases = [
 (r'<b>\(-3\) is a divisor of 12 because \(12=(-3)\cdot(-4)\).</b>', r'\(-3\) là ước của 12 vì \(12=(-3)\cdot(-4)\).'),
 (r'<b>Find all the divisors of \(-18\).</b>', r'Tìm tất cả các ước của \(-18\).'),
 (r'<b>List the multiples of 6 between \(-20\) and 20.</b>', r'Liệt kê các bội của 6 lớn hơn \(-20\) và nhỏ hơn 20.')]
review = T(r'<b>Lesson 8.</b> Factors and multiples of natural numbers. <b>Lesson 16.</b> Sign rules for products.', r'<b>Bài 8.</b> Ước và bội của số tự nhiên. <b>Bài 16.</b> Quy tắc dấu của tích.')

theory = '<h3>17.1 %s</h3>' % TI('Exact division of integers', 'Phép chia hết hai số nguyên')
theory += BOX('blue', ('Division', 'Phép chia hết'),
  T(r'For integers \(a, b\) (\(b\ne 0\)), if \(a=b\cdot q\) for an integer \(q\), then \(a\) is divisible by \(b\) and \(a\div b=q\).', r'Với hai số nguyên \(a, b\) (\(b\ne 0\)), nếu có số nguyên \(q\) sao cho \(a=b\cdot q\) thì \(a\) chia hết cho \(b\) và \(a:b=q\).'),
  T(r'Divide the numbers without signs; the quotient is positive if \(a, b\) have the same sign, negative if they have different signs: \((-84)\div(-7)=12\), \(144\div(-12)=-12\); \(0\div b=0\).', r'Chia hai phần số tự nhiên; thương mang dấu “+” nếu \(a, b\) cùng dấu, mang dấu “−” nếu \(a, b\) khác dấu: \((-84):(-7)=12\), \(144:(-12)=-12\); \(0:b=0\).'))
theory += '<h3>17.2 %s</h3>' % TI('Divisors and multiples of an integer', 'Ước và bội của một số nguyên')
theory += BOX('mint', ('Divisors and multiples', 'Ước và bội'),
  T(r'If \(a\) is divisible by \(b\), then \(b\) is a <b>divisor</b> of \(a\) and \(a\) is a <b>multiple</b> of \(b\).', r'Nếu \(a\) chia hết cho \(b\) thì \(b\) là <b>ước</b> của \(a\), \(a\) là <b>bội</b> của \(b\).'),
  T(r'To find the divisors of \(a\): find the positive divisors of the number without its sign, then add their opposites. \(F(-18)=\{\pm 1; \pm 2; \pm 3; \pm 6; \pm 9; \pm 18\}\).', r'Muốn tìm các ước của \(a\): tìm các ước dương của phần số tự nhiên của \(a\), rồi thêm các số đối của chúng. \(\text{Ư}(-18)=\{\pm 1; \pm 2; \pm 3; \pm 6; \pm 9; \pm 18\}\).'),
  T(r'The multiples of \(b\) are \(0; \pm b; \pm 2b; \ldots\); the multiples of \(b\) and of \(-b\) are the same. 0 is a multiple of every non-zero integer; 0 is not a divisor of any integer.', r'Các bội của \(b\) là \(0; \pm b; \pm 2b; \ldots\); bội của \(b\) và bội của \(-b\) là như nhau. Số 0 là bội của mọi số nguyên khác 0; số 0 không là ước của số nguyên nào.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Quotients', 'Tính thương'),
  T(r'Calculate: a) \((-84)\div(-7)\); b) \(144\div(-12)\); c) \((-225)\div 15\); d) \(0\div(-15)\).', r'Tính: a) \((-84):(-7)\); b) \(144:(-12)\); c) \((-225):15\); d) \(0:(-15)\).'),
  ('Same signs: positive; different signs: negative.', 'Cùng dấu: dương; khác dấu: âm.'),
  [T(r'a) \(84\div 7=12\), same signs: 12. b) \(-12\). c) \(-15\).', r'a) \(84:7=12\), cùng dấu: 12. b) \(-12\). c) \(-15\).'),
   T(r'd) \(0\).', r'd) \(0\).')],
  T(r'\(12\); \(-12\); \(-15\); \(0\).', r'\(12\); \(-12\); \(-15\); \(0\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('All divisors', 'Tìm tất cả các ước'),
  T(r'Find all the divisors of \(-18\) and of 20. Which are the common divisors of \(-12\) and 20?', r'Tìm tất cả các ước của \(-18\) và của 20. Tìm các ước chung của \(-12\) và 20.'),
  ('Positive divisors, then their opposites.', 'Tìm ước dương rồi thêm các số đối.'),
  [T(r'Positive divisors of 18: 1, 2, 3, 6, 9, 18 → divisors of \(-18\): \(\pm 1; \pm 2; \pm 3; \pm 6; \pm 9; \pm 18\). Divisors of 20: \(\pm 1; \pm 2; \pm 4; \pm 5; \pm 10; \pm 20\).', r'Ước dương của 18: 1; 2; 3; 6; 9; 18 → các ước của \(-18\): \(\pm 1; \pm 2; \pm 3; \pm 6; \pm 9; \pm 18\). Các ước của 20: \(\pm 1; \pm 2; \pm 4; \pm 5; \pm 10; \pm 20\).'),
   T(r'Divisors of \(-12\): \(\pm 1; \pm 2; \pm 3; \pm 4; \pm 6; \pm 12\); common divisors with 20: \(\pm 1; \pm 2; \pm 4\).', r'Các ước của \(-12\): \(\pm 1; \pm 2; \pm 3; \pm 4; \pm 6; \pm 12\); ước chung với 20: \(\pm 1; \pm 2; \pm 4\).')],
  T(r'Common divisors: \(-4; -2; -1; 1; 2; 4\).', r'Ước chung: \(-4; -2; -1; 1; 2; 4\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Multiples', 'Tìm bội'),
  T(r'List the multiples of 6 greater than \(-20\) and less than 20. Do the same for \(-6\).', r'Liệt kê các bội của 6 lớn hơn \(-20\) và nhỏ hơn 20. Làm tương tự với \(-6\).'),
  ('Multiply 6 by \\(0; \\pm 1; \\pm 2; \\pm 3\\).', 'Nhân 6 với \\(0; \\pm 1; \\pm 2; \\pm 3\\).'),
  [T(r'\(-18; -12; -6; 0; 6; 12; 18\) (\(6\cdot 4=24\) is too big).', r'\(-18; -12; -6; 0; 6; 12; 18\) (\(6\cdot 4=24\) đã quá lớn).'),
   T(r'The multiples of \(-6\) are the same numbers.', r'Các bội của \(-6\) cũng chính là các số đó.')],
  T(r'\(-18; -12; -6; 0; 6; 12; 18\).', r'\(-18; -12; -6; 0; 6; 12; 18\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Pairs of divisors', 'Cặp ước'),
  T(r'Find all pairs of divisors \(x, y\) of 18 such that \(x\cdot y=18\) and \(x+y=-9\).', r'Tìm các cặp ước \(x, y\) của 18 sao cho \(x\cdot y=18\) và \(x+y=-9\).'),
  ('Product positive and sum negative: both are negative.', 'Tích dương, tổng âm: cả hai số đều âm.'),
  [T(r'Negative pairs with product 18: \((-1, -18)\), \((-2, -9)\), \((-3, -6)\).', r'Các cặp số âm có tích 18: \((-1; -18)\), \((-2; -9)\), \((-3; -6)\).'),
   T(r'Sums: \(-19\), \(-11\), \(-9\). Only \((-3, -6)\) works.', r'Tổng lần lượt: \(-19\), \(-11\), \(-9\). Chỉ có cặp \((-3; -6)\) thỏa mãn.')],
  T(r'\(x=-3, y=-6\) or \(x=-6, y=-3\).', r'\(x=-3, y=-6\) hoặc \(x=-6, y=-3\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Average temperature', 'Nhiệt độ trung bình'),
  T(r'The lowest temperatures in Sa Pa during one week were \(-2; 1; -4; -3; 0; 2; -1\) °C. a) Find the average lowest temperature. b) A number is a multiple of both \(-6\) and 8, greater than \(-50\) and less than 0. What can it be?', r'Nhiệt độ thấp nhất ở Sa Pa trong một tuần lần lượt là \(-2; 1; -4; -3; 0; 2; -1\) °C. a) Tính nhiệt độ thấp nhất trung bình. b) Một số là bội của cả \(-6\) và 8, lớn hơn \(-50\) và nhỏ hơn 0. Số đó có thể là số nào?'),
  ('Average = sum ÷ number of days.', 'Trung bình = tổng : số ngày.'),
  [T(r'a) Sum: \(-2+1-4-3+0+2-1=-7\); average: \((-7)\div 7=-1\) °C.', r'a) Tổng: \(-2+1-4-3+0+2-1=-7\); trung bình: \((-7):7=-1\) °C.'),
   T(r'b) Common multiples of 6 and 8 are multiples of 24: between \(-50\) and 0 they are \(-24\) and \(-48\).', r'b) Bội chung của 6 và 8 là bội của 24: trong khoảng từ \(-50\) đến 0 có \(-24\) và \(-48\).')],
  T(r'\(-1\) °C; \(-24\) or \(-48\).', r'\(-1\) °C; \(-24\) hoặc \(-48\).'))
assert sum([-2, 1, -4, -3, 0, 2, -1]) == -7

_SETS = sp_g6b.BANK(sp_g6b.L17_GROUPS, start=1, seeds=(6171, 6172, 6173))
practice = LEVEL_PRACTICE(sp_g6b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting negative divisors:</b> the divisors of 12 include \(-1, -2, -3, -4, -6, -12\).', r'<b>Quên các ước âm:</b> các ước của 12 gồm cả \(-1; -2; -3; -4; -6; -12\).'),
 (r'<b>Sign of the quotient:</b> \((-36)\div 9=-4\), \((-36)\div(-9)=4\).', r'<b>Dấu của thương:</b> \((-36):9=-4\), \((-36):(-9)=4\).'),
 (r'<b>0 as a divisor:</b> we never divide by 0.', r'<b>Coi 0 là ước:</b> không có phép chia cho 0.')]
summary = [
 (r'\(a\div b=q\) when \(a=bq\); same signs → positive quotient, different signs → negative.', r'\(a:b=q\) khi \(a=bq\); cùng dấu → thương dương, khác dấu → thương âm.'),
 (r'Divisors of \(a\): positive divisors and their opposites; multiples of \(b\): \(0; \pm b; \pm 2b; \ldots\)', r'Ước của \(a\): các ước dương và số đối của chúng; bội của \(b\): \(0; \pm b; \pm 2b; \ldots\)'),
 (r'Common divisors / multiples are found as for natural numbers, with their opposites.', r'Ước chung, bội chung tìm như với số tự nhiên, thêm các số đối.'),
 (r'Key English: divisible by, quotient, divisor, positive / negative divisor, multiple.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[chia hết cho]], [[thương]], [[ước dương]], [[ước âm]], [[bội]].')]
checks = [
 (r'I can divide integers exactly.', r'Em thực hiện được phép chia hết hai số nguyên.'),
 (r'I can find all the divisors of an integer.', r'Em tìm được tất cả các ước của một số nguyên.'),
 (r'I can list multiples in a given range.', r'Em liệt kê được các bội trong một khoảng cho trước.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Divisibility. Divisors and Multiples of an Integer', title_vi='Phép chia hết. Ước và bội của một số nguyên', topic=TOPIC,
       folder='integers', file='divisors-multiples', catalog_title_vi='Phép chia hết. Ước và bội của một số nguyên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Exact division of integers; sign of the quotient; divisors and multiples of an integer.', level='Basic', minutes=45,
       description_vi='Bài 17 – Phép chia hết hai số nguyên, dấu của thương; ước và bội của một số nguyên.',
       tags_vi=['ước', 'bội', 'số nguyên'], prerequisites=['g6-integers-04'], tags=['divisor', 'multiple'], order=170)
