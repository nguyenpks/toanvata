# -*- coding: utf-8 -*-
"""Nội dung bài g6-divisibility-02 = Toán 6 KNTT, Bài 9: Dấu hiệu chia hết – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 2 – Lesson 9."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import sp_g6

LID = 'g6-divisibility-02'
CH = 'Tính chia hết trong tập hợp các số tự nhiên'
TOPIC = ('Divisibility in the Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-div-rule', 'divisibility rule (test)', 'dấu hiệu chia hết', CH, 'The divisibility rule for 5: the last digit is 0 or 5.', ''),
 ('g6-last-digit', 'last digit', 'chữ số tận cùng', CH, 'The last digit of 4 365 is 5.', ''),
 ('g6-digit-sum', 'sum of the digits', 'tổng các chữ số', CH, 'The sum of the digits of 4 365 is 18.', ''),
 ('g6-even', 'even number', 'số chẵn', CH, '0, 2, 4, 6, 8 are even digits.', ''),
 ('g6-odd', 'odd number', 'số lẻ', CH, '1, 3, 5, 7, 9 are odd digits.', ''),
])
load_vocab()
assert 4365 % 5 == 0 and 4365 % 9 == 0 and 4365 % 2 == 1 and 2745 % 9 == 0 and 1458 % 9 == 0 and 1458 % 2 == 0

F_RULES = TBL([('Divisible by', 'Chia hết cho'), ('Rule', 'Dấu hiệu'), ('Example', 'Ví dụ')],
              [['2', ('last digit 0, 2, 4, 6, 8', 'chữ số tận cùng là 0; 2; 4; 6; 8'), '\\(1458\\)'],
               ['5', ('last digit 0 or 5', 'chữ số tận cùng là 0 hoặc 5'), '\\(4365\\)'],
               ['3', ('sum of the digits divisible by 3', 'tổng các chữ số chia hết cho 3'), '\\(372\\): \\(3+7+2=12\\)'],
               ['9', ('sum of the digits divisible by 9', 'tổng các chữ số chia hết cho 9'), '\\(4365\\): \\(4+3+6+5=18\\)']],
              ('Divisibility rules', 'Các dấu hiệu chia hết'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Divisibility (Lesson 8)', 'Quan hệ chia hết (Bài 8)'))
goals = [
 (r'recognize numbers divisible by 2, 5, 3, 9 using the divisibility rules;', r'nhận biết số chia hết cho 2, 5, 3, 9 nhờ các [[dấu hiệu chia hết]];'),
 (r'find missing digits so that a number is divisible by a given number;', r'tìm chữ số chưa biết để được số chia hết cho một số cho trước;'),
 (r'apply the rules in real-life problems.', r'vận dụng dấu hiệu chia hết vào bài toán thực tế.')]
vocab = [
 (r'<b>divisibility rule</b>, <b>last digit</b>, <b>sum of the digits</b>.', r'[[Dấu hiệu chia hết]], [[chữ số tận cùng]], [[tổng các chữ số]].'),
 (r'<b>even number</b>: last digit 0, 2, 4, 6, 8; <b>odd number</b>: last digit 1, 3, 5, 7, 9.', r'[[Số chẵn]]: tận cùng 0; 2; 4; 6; 8; [[số lẻ]]: tận cùng 1; 3; 5; 7; 9.'),
 (r'\(\overline{27*5}\): the four-digit number with digits 2, 7, \(*\), 5.', r'\(\overline{27*5}\): số có bốn chữ số 2; 7; \(*\); 5.')]
phrases = [
 (r'<b>4 365 is divisible by 5 because its last digit is 5.</b>', r'4 365 chia hết cho 5 vì có chữ số tận cùng là 5.'),
 (r'<b>The sum of the digits of 4 365 is 18, which is divisible by 9.</b>', r'Tổng các chữ số của 4 365 là 18, chia hết cho 9.'),
 (r'<b>Replace the star with a digit so that the number is divisible by 9.</b>', r'Thay dấu * bằng một chữ số để được số chia hết cho 9.')]
review = T(r'<b>Lesson 8.</b> \(a\ \vdots\ b\) means \(a=k\cdot b\); divisibility of a sum.', r'<b>Bài 8.</b> \(a\ \vdots\ b\) nghĩa là \(a=k\cdot b\); tính chất chia hết của một tổng.')

theory = '<h3>9.1 %s</h3>' % TI('Divisibility by 2 and by 5', 'Dấu hiệu chia hết cho 2, cho 5')
theory += BOX('blue', ('Look at the last digit', 'Xét chữ số tận cùng'),
  T(r'A number is divisible by <b>2</b> if and only if its last digit is even (0, 2, 4, 6, 8). It is divisible by <b>5</b> if and only if its last digit is 0 or 5.', r'Số chia hết cho <b>2</b> khi và chỉ khi có chữ số tận cùng là số chẵn (0; 2; 4; 6; 8). Số chia hết cho <b>5</b> khi và chỉ khi có chữ số tận cùng là 0 hoặc 5.'),
  T(r'A number is divisible by both 2 and 5 (that is, by 10) if and only if its last digit is 0.', r'Số chia hết cho cả 2 và 5 (tức là chia hết cho 10) khi và chỉ khi có chữ số tận cùng là 0.'))
theory += '<h3>9.2 %s</h3>' % TI('Divisibility by 3 and by 9', 'Dấu hiệu chia hết cho 3, cho 9')
theory += BOX('mint', ('Look at the sum of the digits', 'Xét tổng các chữ số'),
  T(r'A number is divisible by <b>9</b> if and only if the sum of its digits is divisible by 9; by <b>3</b> if and only if the sum of its digits is divisible by 3.', r'Số chia hết cho <b>9</b> khi và chỉ khi tổng các chữ số của nó chia hết cho 9; chia hết cho <b>3</b> khi và chỉ khi tổng các chữ số chia hết cho 3.'),
  T(r'Every number divisible by 9 is divisible by 3, but not conversely: \(12\ \vdots\ 3\) but \(12\ \not\vdots\ 9\).', r'Số chia hết cho 9 thì chia hết cho 3, nhưng điều ngược lại không đúng: \(12\ \vdots\ 3\) nhưng \(12\ \not\vdots\ 9\).'), F_RULES)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which rule?', 'Dấu hiệu nào?'),
  T(r'Is \(4365\) divisible by 2? by 5? by 3? by 9?', r'Số \(4365\) có chia hết cho 2 không? cho 5? cho 3? cho 9?'),
  ('Last digit for 2 and 5; sum of the digits for 3 and 9.', 'Chữ số tận cùng cho 2 và 5; tổng các chữ số cho 3 và 9.'),
  [T(r'Last digit 5: not divisible by 2, divisible by 5.', r'Chữ số tận cùng là 5: không chia hết cho 2, chia hết cho 5.'),
   T(r'\(4+3+6+5=18\), divisible by 9 and by 3.', r'\(4+3+6+5=18\) chia hết cho 9 và cho 3.')],
  T(r'Divisible by 5, 3 and 9; not by 2.', r'Chia hết cho 5, 3, 9; không chia hết cho 2.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Sorting numbers', 'Phân loại các số'),
  T(r'From the numbers \(1458\); \(2025\); \(370\); \(4011\), which are divisible by 2? by 5? by 9?', r'Trong các số \(1458\); \(2025\); \(370\); \(4011\), số nào chia hết cho 2? cho 5? cho 9?'),
  ('Make a small table.', 'Lập bảng nhỏ.'),
  [T(r'By 2: 1458, 370. By 5: 2025, 370.', r'Chia hết cho 2: 1458; 370. Chia hết cho 5: 2025; 370.'),
   T(r'Digit sums: 18, 9, 10, 6. By 9: 1458, 2025.', r'Tổng các chữ số: 18; 9; 10; 6. Chia hết cho 9: 1458; 2025.')],
  T(r'2: 1458, 370; 5: 2025, 370; 9: 1458, 2025.', r'Cho 2: 1458; 370; cho 5: 2025; 370; cho 9: 1458; 2025.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Missing digit', 'Tìm chữ số'),
  T(r'Replace \(*\) with a digit so that \(\overline{27*5}\) is divisible by 9.', r'Thay \(*\) bởi chữ số thích hợp để \(\overline{27*5}\) chia hết cho 9.'),
  ('\\(2+7+*+5=14+*\\).', '\\(2+7+*+5=14+*\\).'),
  [T(r'\(14+*\) must be divisible by 9; with \(0\le *\le 9\): \(14+*=18\), so \(*=4\).', r'\(14+*\) phải chia hết cho 9; vì \(0\le *\le 9\) nên \(14+*=18\), \(*=4\).'),
   T(r'Check: \(2745\), \(2+7+4+5=18\ \vdots\ 9\).', r'Thử lại: \(2745\), \(2+7+4+5=18\ \vdots\ 9\).')],
  T(r'\(*=4\).', r'\(*=4\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Two rules at once', 'Kết hợp hai dấu hiệu'),
  T(r'Find all digits \(x\) such that \(\overline{53x}\) is divisible by both 2 and 3.', r'Tìm tất cả các chữ số \(x\) để \(\overline{53x}\) chia hết cho cả 2 và 3.'),
  ('First the rule for 2, then the rule for 3.', 'Xét dấu hiệu chia hết cho 2 trước, rồi đến cho 3.'),
  [T(r'Divisible by 2: \(x\in\{0; 2; 4; 6; 8\}\).', r'Chia hết cho 2: \(x\in\{0; 2; 4; 6; 8\}\).'),
   T(r'\(5+3+x=8+x\) divisible by 3: \(x\in\{1; 4; 7\}\). Common: \(x=4\) → 534.', r'\(5+3+x=8+x\) chia hết cho 3: \(x\in\{1; 4; 7\}\). Chung: \(x=4\) → 534.')],
  T(r'\(x=4\).', r'\(x=4\).'))
assert 534 % 6 == 0 and [x for x in range(10) if (530 + x) % 6 == 0] == [4]
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Stickers', 'Nhãn dán'),
  T(r'A shop has 1458 stickers. Can it pack them into bags of 9 with none left over? Into bags of 2? Into bags of 5? Explain without dividing.', r'Một cửa hàng có 1458 nhãn dán. Có thể đóng gói thành các túi 9 nhãn mà không thừa không? Túi 2 nhãn? Túi 5 nhãn? Giải thích mà không thực hiện phép chia.'),
  ('Apply the three rules.', 'Áp dụng ba dấu hiệu.'),
  [T(r'\(1+4+5+8=18\ \vdots\ 9\): yes for 9. Last digit 8 is even: yes for 2.', r'\(1+4+5+8=18\ \vdots\ 9\): được túi 9 nhãn. Chữ số tận cùng 8 chẵn: được túi 2 nhãn.'),
   T(r'Last digit 8 is not 0 or 5: bags of 5 would leave some stickers over.', r'Chữ số tận cùng 8 không phải 0 hoặc 5: túi 5 nhãn sẽ thừa.')],
  T(r'Bags of 9 and of 2: yes; bags of 5: no.', r'Túi 9 nhãn và túi 2 nhãn: được; túi 5 nhãn: không.'))

_SETS = sp_g6.BANK(sp_g6.L9_GROUPS, start=1, seeds=(6091, 6092, 6093))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Using the digit sum for 2 or 5:</b> \(23\) has digit sum 5 but is not divisible by 5 – look at the last digit.', r'<b>Dùng tổng các chữ số cho 2 hoặc 5:</b> 23 có tổng các chữ số là 5 nhưng không chia hết cho 5 – phải xét chữ số tận cùng.'),
 (r'<b>Using the last digit for 3 or 9:</b> \(19\) ends in 9 but is not divisible by 9.', r'<b>Xét chữ số tận cùng cho 3 hoặc 9:</b> 19 tận cùng là 9 nhưng không chia hết cho 9.'),
 (r'<b>“Divisible by 3” is not “divisible by 9”:</b> \(33\ \vdots\ 3\) but \(33\ \not\vdots\ 9\).', r'<b>Chia hết cho 3 chưa chắc chia hết cho 9:</b> \(33\ \vdots\ 3\) nhưng \(33\ \not\vdots\ 9\).')]
summary = [
 (r'2: last digit even; 5: last digit 0 or 5; 10: last digit 0.', r'Cho 2: tận cùng là chữ số chẵn; cho 5: tận cùng là 0 hoặc 5; cho 10: tận cùng là 0.'),
 (r'3 (9): the sum of the digits is divisible by 3 (9).', r'Cho 3 (cho 9): tổng các chữ số chia hết cho 3 (cho 9).'),
 (r'Missing digit: write the condition, then try the digits 0–9.', r'Tìm chữ số: viết điều kiện rồi thử các chữ số từ 0 đến 9.'),
 (r'Key English: divisibility rule, last digit, sum of the digits, even, odd.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[dấu hiệu chia hết]], [[chữ số tận cùng]], [[tổng các chữ số]], [[số chẵn]], [[số lẻ]].')]
checks = [
 (r'I know the rules for 2, 5, 3 and 9.', r'Em nắm được dấu hiệu chia hết cho 2, 5, 3, 9.'),
 (r'I can find a missing digit.', r'Em tìm được chữ số chưa biết.'),
 (r'I can use the rules in real problems.', r'Em vận dụng được các dấu hiệu vào bài toán thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Divisibility Rules', title_vi='Dấu hiệu chia hết', topic=TOPIC,
       folder='divisibility', file='divisibility-rules', catalog_title_vi='Dấu hiệu chia hết',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Divisibility rules for 2, 5, 3 and 9; missing digits; applications.', level='Basic', minutes=45,
       description_vi='Bài 9 – Dấu hiệu chia hết cho 2, 5, 3, 9; tìm chữ số; bài toán thực tế.',
       tags_vi=['dấu hiệu chia hết'], prerequisites=['g6-divisibility-01'], tags=['divisibility rule'], order=90)
