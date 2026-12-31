# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-03 = Toán 6 KNTT, Bài 3: Thứ tự trong tập hợp các số tự nhiên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 3."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import NUMLINE
import sp_g6

LID = 'g6-natural-03'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-number-ray', 'number line (number ray)', 'tia số', CH, 'Natural numbers are shown on a number line.', ''),
 ('g6-predecessor', 'predecessor', 'số liền trước', CH, 'The predecessor of 3 532 is 3 531.', ''),
 ('g6-successor', 'successor', 'số liền sau', CH, 'The successor of 3 532 is 3 533.', ''),
 ('g6-consecutive', 'consecutive natural numbers', 'số tự nhiên liên tiếp', CH, '7, 8, 9 are three consecutive natural numbers.', ''),
 ('g6-transitive', 'transitive property', 'tính chất bắc cầu', CH, 'If a < b and b < c then a < c.', ''),
 ('g6-ascending', 'ascending order', 'thứ tự tăng dần', CH, '2, 5, 9 are in ascending order.', ''),
 ('g6-descending', 'descending order', 'thứ tự giảm dần', CH, '9, 5, 2 are in descending order.', ''),
])
load_vocab()
assert 12045 > 12036

F_NL = NUMLINE(0, 6, 1, pts=[(2, 'a'), (5, 'b')], cap=('On the number line, \\(a=2\\) lies to the left of \\(b=5\\): \\(2\\lt 5\\).', 'Trên tia số, điểm \\(a=2\\) nằm bên trái điểm \\(b=5\\): \\(2\\lt 5\\).'), px=420, u=1.1)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Writing natural numbers (Lesson 2)', 'Cách ghi số tự nhiên (Bài 2)'))
goals = [
 (r'compare two natural numbers and use the symbols \(\lt, \gt, \le, \ge\);', r'so sánh hai số tự nhiên, sử dụng các kí hiệu \(\lt, \gt, \le, \ge\);'),
 (r'find the predecessor and the successor of a natural number; recognize consecutive natural numbers;', r'tìm [[số liền trước]], [[số liền sau]] của một số tự nhiên; nhận biết các [[số tự nhiên liên tiếp]];'),
 (r'arrange numbers in order and use the transitive property.', r'sắp xếp các số theo thứ tự; vận dụng [[tính chất bắc cầu]].')]
vocab = [
 (r'<b>number line</b>: on a horizontal number line the smaller number lies to the left.', r'[[Tia số]]: trên tia số nằm ngang, số nhỏ hơn nằm bên trái.'),
 (r'<b>predecessor</b>, <b>successor</b>, <b>consecutive natural numbers</b>.', r'[[Số liền trước]], [[số liền sau]], [[số tự nhiên liên tiếp]].'),
 (r'<b>ascending order</b>, <b>descending order</b>, <b>transitive property</b>.', r'[[Thứ tự tăng dần]], [[thứ tự giảm dần]], [[tính chất bắc cầu]].')]
phrases = [
 (r'<b>“\(a\le b\)” is read “\(a\) is less than or equal to \(b\)”.</b>', r'“\(a\le b\)” đọc là “\(a\) nhỏ hơn hoặc bằng \(b\)”.'),
 (r'<b>The successor of 3 532 is 3 533; its predecessor is 3 531.</b>', r'Số liền sau của 3 532 là 3 533; số liền trước của nó là 3 531.'),
 (r'<b>Arrange the numbers in ascending order.</b>', r'Sắp xếp các số theo thứ tự tăng dần.')]
review = T(r'<b>Lesson 2.</b> Places of the digits: ones, tens, hundreds, thousands, …', r'<b>Bài 2.</b> Các hàng: đơn vị, chục, trăm, nghìn, …')

theory = '<h3>3.1 %s</h3>' % TI('Comparing natural numbers', 'So sánh hai số tự nhiên')
theory += BOX('blue', ('Order', 'Thứ tự'),
  T(r'For any two different natural numbers \(a, b\): either \(a\lt b\) or \(a\gt b\). On a horizontal number line, if \(a\lt b\) then \(a\) lies to the left of \(b\).', r'Với hai số tự nhiên khác nhau \(a, b\) thì hoặc \(a\lt b\) hoặc \(a\gt b\). Trên tia số nằm ngang, nếu \(a\lt b\) thì điểm \(a\) nằm bên trái điểm \(b\).'), F_NL,
  T(r'To compare: the number with more digits is larger; with the same number of digits, compare digit by digit from the left. Example: \(12\,045\gt 12\,036\) (tens: \(4\gt 3\)).', r'Cách so sánh: số nào có nhiều chữ số hơn thì lớn hơn; nếu cùng số chữ số thì so sánh từng cặp chữ số cùng hàng từ trái sang phải. Ví dụ: \(12\,045\gt 12\,036\) (hàng chục: \(4\gt 3\)).'),
  T(r'\(a\le b\) means \(a\lt b\) or \(a=b\). <b>Transitive property:</b> if \(a\lt b\) and \(b\lt c\) then \(a\lt c\).', r'\(a\le b\) nghĩa là \(a\lt b\) hoặc \(a=b\). <b>Tính chất bắc cầu:</b> nếu \(a\lt b\) và \(b\lt c\) thì \(a\lt c\).'))
theory += '<h3>3.2 %s</h3>' % TI('Predecessor and successor', 'Số liền trước, số liền sau')
theory += BOX('mint', ('Consecutive numbers', 'Số tự nhiên liên tiếp'),
  T(r'Each natural number \(a\) has exactly one <b>successor</b> \(a+1\). Each \(a\ne 0\) has exactly one <b>predecessor</b> \(a-1\); 0 has no predecessor. 0 is the smallest natural number; there is no largest one.', r'Mỗi số tự nhiên \(a\) có đúng một <b>số liền sau</b> là \(a+1\). Mỗi số \(a\ne 0\) có đúng một <b>số liền trước</b> là \(a-1\); số 0 không có số liền trước. Số 0 là số tự nhiên nhỏ nhất; không có số tự nhiên lớn nhất.'),
  T(r'Two <b>consecutive</b> natural numbers differ by 1: \(a\), \(a+1\), \(a+2\), …', r'Hai số tự nhiên <b>liên tiếp</b> hơn kém nhau 1 đơn vị: \(a\), \(a+1\), \(a+2\), …'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Compare', 'So sánh'),
  T(r'Let \(m=12\,045\), \(n=12\,036\). Compare \(m\) and \(n\); which point lies further to the left on the number line?', r'Cho \(m=12\,045\), \(n=12\,036\). So sánh \(m\) và \(n\); trên tia số, điểm nào nằm bên trái?'),
  ('Same number of digits: compare from the left.', 'Cùng số chữ số: so sánh từ trái sang.'),
  [T(r'Ten thousands, thousands and hundreds are equal; tens: \(4\gt 3\). So \(m\gt n\).', r'Hàng chục nghìn, nghìn, trăm bằng nhau; hàng chục: \(4\gt 3\). Vậy \(m\gt n\).')],
  T(r'\(m\gt n\); the point \(n\) lies to the left of \(m\).', r'\(m\gt n\); điểm \(n\) nằm bên trái điểm \(m\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Predecessor and successor', 'Liền trước, liền sau'),
  T(r'a) Write the predecessor and the successor of \(3532\). b) Write the three consecutive natural numbers whose middle number is \(1000\).', r'a) Viết số liền trước và số liền sau của \(3532\). b) Viết ba số tự nhiên liên tiếp có số ở giữa là \(1000\).'),
  ('Subtract 1, add 1.', 'Bớt 1, thêm 1.'),
  [T(r'a) Predecessor \(3531\), successor \(3533\).', r'a) Số liền trước là \(3531\), số liền sau là \(3533\).'),
   T(r'b) \(999\); \(1000\); \(1001\).', r'b) \(999\); \(1000\); \(1001\).')],
  T(r'\(3531\), \(3533\); \(999, 1000, 1001\).', r'\(3531\), \(3533\); \(999; 1000; 1001\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Listing with inequalities', 'Liệt kê từ bất đẳng thức'),
  T(r'List the set \(A=\{x\in\mathbb{N}\mid 28\le x\le 33\}\) and \(B=\{x\in\mathbb{N}\mid 28\lt x\lt 33\}\). How many elements does each set have?', r'Liệt kê các phần tử của \(A=\{x\in\mathbb{N}\mid 28\le x\le 33\}\) và \(B=\{x\in\mathbb{N}\mid 28\lt x\lt 33\}\). Mỗi tập hợp có bao nhiêu phần tử?'),
  ('“\\(\\le\\)” includes the end, “\\(\\lt\\)” does not.', '“\\(\\le\\)” lấy đầu mút, “\\(\\lt\\)” không lấy.'),
  [T(r'\(A=\{28; 29; 30; 31; 32; 33\}\): 6 elements.', r'\(A=\{28; 29; 30; 31; 32; 33\}\): 6 phần tử.'),
   T(r'\(B=\{29; 30; 31; 32\}\): 4 elements.', r'\(B=\{29; 30; 31; 32\}\): 4 phần tử.')],
  T(r'6 and 4 elements.', r'6 và 4 phần tử.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Arranging', 'Sắp xếp'),
  T(r'Arrange in ascending order: \(9998\); \(10\,002\); \(9989\); \(10\,020\).', r'Sắp xếp theo thứ tự tăng dần: \(9998\); \(10\,002\); \(9989\); \(10\,020\).'),
  ('Four-digit numbers are smaller than five-digit numbers.', 'Số có bốn chữ số nhỏ hơn số có năm chữ số.'),
  [T(r'Four-digit: \(9989\lt 9998\). Five-digit: \(10\,002\lt 10\,020\).', r'Số có bốn chữ số: \(9989\lt 9998\). Số có năm chữ số: \(10\,002\lt 10\,020\).')],
  T(r'\(9989\); \(9998\); \(10\,002\); \(10\,020\).', r'\(9989\); \(9998\); \(10\,002\); \(10\,020\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Who is the tallest?', 'Ai cao nhất?'),
  T(r'An is taller than Binh, Binh is taller than Chi, and Dung is taller than An. Who is the tallest and who is the shortest? Which property do you use?', r'An cao hơn Bình, Bình cao hơn Chi, Dũng cao hơn An. Bạn nào cao nhất, bạn nào thấp nhất? Em đã dùng tính chất nào?'),
  ('Put the heights in a chain.', 'Xếp chiều cao thành một chuỗi.'),
  [T(r'Chi \(\lt\) Binh \(\lt\) An \(\lt\) Dung.', r'Chi \(\lt\) Bình \(\lt\) An \(\lt\) Dũng.'),
   T(r'By the transitive property Dung is taller than everyone and Chi is shorter than everyone.', r'Theo tính chất bắc cầu, Dũng cao hơn tất cả, Chi thấp hơn tất cả.')],
  T(r'Dung is the tallest, Chi is the shortest (transitive property).', r'Dũng cao nhất, Chi thấp nhất (tính chất bắc cầu).'))

_SETS = sp_g6.BANK(sp_g6.L3_GROUPS, start=1, seeds=(6031, 6032, 6033))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Comparing from the right:</b> compare digits from the <b>left</b>: \(10\,002\gt 9998\).', r'<b>So sánh từ phải sang:</b> phải so sánh từ <b>trái</b> sang: \(10\,002\gt 9998\).'),
 (r'<b>The predecessor of 0:</b> 0 has no predecessor in \(\mathbb{N}\).', r'<b>Số liền trước của 0:</b> trong \(\mathbb{N}\), số 0 không có số liền trước.'),
 (r'<b>Predecessor of 10 000:</b> it is 9999, not 9000.', r'<b>Số liền trước của 10 000:</b> là 9999, không phải 9000.')]
summary = [
 (r'Smaller numbers lie to the left on a horizontal number line.', r'Trên tia số nằm ngang, số nhỏ hơn nằm bên trái.'),
 (r'Compare by the number of digits, then digit by digit from the left.', r'So sánh theo số chữ số, rồi từng chữ số từ trái sang phải.'),
 (r'Successor \(a+1\), predecessor \(a-1\) (\(a\ne 0\)); if \(a\lt b\) and \(b\lt c\) then \(a\lt c\).', r'Số liền sau \(a+1\), số liền trước \(a-1\) (\(a\ne 0\)); nếu \(a\lt b\) và \(b\lt c\) thì \(a\lt c\).'),
 (r'Key English: number line, predecessor, successor, consecutive, ascending, descending, transitive property.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tia số]], [[số liền trước]], [[số liền sau]], [[số tự nhiên liên tiếp]], [[thứ tự tăng dần]], [[tính chất bắc cầu]].')]
checks = [
 (r'I can compare natural numbers.', r'Em so sánh được hai số tự nhiên.'),
 (r'I can find the predecessor and successor of a number.', r'Em tìm được số liền trước, số liền sau của một số.'),
 (r'I can arrange numbers in order.', r'Em sắp xếp được các số theo thứ tự.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Order in the Set of Natural Numbers', title_vi='Thứ tự trong tập hợp các số tự nhiên', topic=TOPIC,
       folder='natural-numbers', file='ordering', catalog_title_vi='Thứ tự trong tập hợp các số tự nhiên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Comparing natural numbers; the number line; predecessor and successor; consecutive numbers; ordering; the transitive property.', level='Basic', minutes=45,
       description_vi='Bài 3 – So sánh số tự nhiên, tia số, số liền trước, số liền sau, số tự nhiên liên tiếp, sắp xếp, tính chất bắc cầu.',
       tags_vi=['so sánh', 'tia số'], prerequisites=['g6-natural-02'], tags=['compare', 'number line'], order=30)
