# -*- coding: utf-8 -*-
"""Nội dung bài g6-divisibility-05 = Toán 6 KNTT, Bài 12: Bội chung. Bội chung nhỏ nhất – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 2 – Lesson 12. Mức 1: BC, BCNN; Mức 2–3: CM, LCM."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6

LID = 'g6-divisibility-05'
CH = 'Tính chia hết trong tập hợp các số tự nhiên'
TOPIC = ('Divisibility in the Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-common-multiple', 'common multiple', 'bội chung', CH, '24 is a common multiple of 6 and 8.', ''),
 ('g6-lcm', 'least common multiple (LCM)', 'bội chung nhỏ nhất (BCNN)', CH, 'LCM(6, 8) = 24.', ''),
 ('g6-lcd', 'least common denominator', 'mẫu chung nhỏ nhất', CH, 'The least common denominator of 1/6 and 3/8 is 24.', ''),
])
load_vocab()
lcm = lambda a, b: a * b // math.gcd(a, b)
assert lcm(6, 8) == 24 and lcm(lcm(12, 18), 30) == 180 and lcm(10, 12) == 60 and lcm(lcm(12, 15), 18) == 180 and lcm(9, 12) == 36

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('GCF (Lesson 11)', 'Ước chung lớn nhất (Bài 11)'))
goals = [
 (r'find the common multiples and the least common multiple of two or three numbers;', r'tìm [[bội chung]] và [[bội chung nhỏ nhất|bội chung nhỏ nhất (BCNN)]] của hai hoặc ba số;'),
 (r'find the LCM using prime factorization;', r'tìm BCNN bằng cách phân tích ra thừa số nguyên tố;'),
 (r'find the least common denominator of fractions and solve “happen together again” problems.', r'tìm [[mẫu chung nhỏ nhất]] của các phân số; giải bài toán “lại cùng xảy ra”.')]
vocab = [
 (r'<b>common multiple</b>: \(CM(a, b)\); <b>least common multiple</b>: \(\text{LCM}(a, b)\) (the smallest non-zero common multiple).', r'[[Bội chung]]: \(\text{BC}(a, b)\); [[bội chung nhỏ nhất|bội chung nhỏ nhất (BCNN)]]: \(\text{BCNN}(a, b)\) (số nhỏ nhất khác 0 trong các bội chung).'),
 (r'<b>least common denominator</b>: the LCM of the denominators.', r'[[Mẫu chung nhỏ nhất]]: BCNN của các mẫu.'),
 (r'<b>at the same time again</b>, <b>at least</b>.', r'Lại cùng lúc; ít nhất.')]
phrases = [
 (r'<b>The least common multiple of 6 and 8 is 24.</b>', r'Bội chung nhỏ nhất của 6 và 8 là 24.'),
 (r'<b>Take all the prime factors, each with its largest exponent.</b>', r'Lấy tất cả các thừa số nguyên tố chung và riêng, mỗi thừa số với số mũ lớn nhất.'),
 (r'<b>The two buses next leave together after 60 minutes.</b>', r'Sau 60 phút hai xe buýt lại cùng xuất bến.')]
review = T(r'<b>Lessons 10–11.</b> Prime factorization; GCF uses the common primes with the smallest exponents.', r'<b>Bài 10–11.</b> Phân tích ra thừa số nguyên tố; ƯCLN lấy thừa số chung với số mũ nhỏ nhất.')

theory = '<h3>12.1 %s</h3>' % TI('Common multiples and the LCM', 'Bội chung và bội chung nhỏ nhất')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'A <b>common multiple</b> of two or more numbers is a multiple of all of them. The smallest non-zero one is the <b>least common multiple</b> (LCM).', r'<b>Bội chung</b> của hai hay nhiều số là bội của tất cả các số đó. <b>Bội chung nhỏ nhất</b> (BCNN) là số nhỏ nhất khác 0 trong tập hợp các bội chung.'),
  T(r'\(M(6)=\{0; 6; 12; 18; 24; 30; 36; 42; 48; \ldots\}\), \(M(8)=\{0; 8; 16; 24; 32; 40; 48; \ldots\}\): \(CM(6, 8)=\{0; 24; 48; \ldots\}\), \(\text{LCM}(6, 8)=24\).', r'\(\text{B}(6)=\{0; 6; 12; 18; 24; 30; 36; 42; 48; \ldots\}\), \(\text{B}(8)=\{0; 8; 16; 24; 32; 40; 48; \ldots\}\): \(\text{BC}(6, 8)=\{0; 24; 48; \ldots\}\), \(\text{BCNN}(6, 8)=24\).'),
  T(r'All common multiples are multiples of the LCM. If \(a\ \vdots\ b\) then \(\text{LCM}(a, b)=a\); if \(a, b\) are coprime then \(\text{LCM}(a, b)=a\cdot b\).', r'Tất cả các bội chung đều là bội của BCNN. Nếu \(a\ \vdots\ b\) thì \(\text{BCNN}(a, b)=a\); nếu \(a, b\) nguyên tố cùng nhau thì \(\text{BCNN}(a, b)=a\cdot b\).'))
theory += '<h3>12.2 %s</h3>' % TI('Finding the LCM by prime factorization', 'Tìm BCNN bằng cách phân tích ra thừa số nguyên tố')
theory += BOX('mint', ('Three steps', 'Ba bước'),
  T(r'1) Factorize each number. 2) Choose <b>all</b> the prime factors (common and not common). 3) Take each with its <b>largest</b> exponent and multiply.', r'1) Phân tích mỗi số ra thừa số nguyên tố. 2) Chọn <b>tất cả</b> các thừa số nguyên tố chung và riêng. 3) Lấy mỗi thừa số với số mũ <b>lớn nhất</b> rồi lập tích.'),
  T(r'To add fractions we use the <b>least common denominator</b> = LCM of the denominators: \(\dfrac{1}{6}+\dfrac{3}{8}=\dfrac{4}{24}+\dfrac{9}{24}=\dfrac{13}{24}\).', r'Khi cộng phân số, ta dùng <b>mẫu chung nhỏ nhất</b> = BCNN của các mẫu: \(\dfrac{1}{6}+\dfrac{3}{8}=\dfrac{4}{24}+\dfrac{9}{24}=\dfrac{13}{24}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Common multiples', 'Bội chung'),
  T(r'Write the common multiples of 6 and 8 that are less than 100. What is \(\text{LCM}(6, 8)\)?', r'Viết các bội chung của 6 và 8 nhỏ hơn 100. \(\text{BCNN}(6, 8)\) bằng bao nhiêu?'),
  ('List the multiples of the larger number and check which are multiples of the smaller.', 'Liệt kê bội của số lớn hơn rồi chọn các số chia hết cho số nhỏ hơn.'),
  [T(r'Multiples of 8: 0, 8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 96; divisible by 6: 0, 24, 48, 72, 96.', r'Bội của 8: 0; 8; 16; 24; 32; 40; 48; 56; 64; 72; 80; 88; 96; chia hết cho 6: 0; 24; 48; 72; 96.')],
  T(r'\(\{0; 24; 48; 72; 96\}\); \(\text{LCM}(6, 8)=24\).', r'\(\{0; 24; 48; 72; 96\}\); \(\text{BCNN}(6, 8)=24\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('LCM by factorization', 'BCNN bằng phân tích'),
  T(r'Find \(\text{LCM}(12, 18, 30)\).', r'Tìm \(\text{BCNN}(12, 18, 30)\).'),
  ('All primes, largest exponents.', 'Mọi thừa số, số mũ lớn nhất.'),
  [T(r'\(12=2^2\cdot 3\), \(18=2\cdot 3^2\), \(30=2\cdot 3\cdot 5\).', r'\(12=2^2\cdot 3\), \(18=2\cdot 3^2\), \(30=2\cdot 3\cdot 5\).'),
   T(r'Primes 2, 3, 5 with largest exponents 2, 2, 1: \(2^2\cdot 3^2\cdot 5=180\).', r'Các thừa số 2; 3; 5 với số mũ lớn nhất 2; 2; 1: \(2^2\cdot 3^2\cdot 5=180\).')],
  T(r'180.', r'180.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Least common denominator', 'Mẫu chung nhỏ nhất'),
  T(r'Find the least common denominator and calculate \(\dfrac{5}{12}+\dfrac{7}{18}\).', r'Tìm mẫu chung nhỏ nhất rồi tính \(\dfrac{5}{12}+\dfrac{7}{18}\).'),
  ('LCM of 12 and 18.', 'BCNN của 12 và 18.'),
  [T(r'\(\text{LCM}(12, 18)=2^2\cdot 3^2=36\).', r'\(\text{BCNN}(12, 18)=2^2\cdot 3^2=36\).'),
   T(r'\(\dfrac{5}{12}+\dfrac{7}{18}=\dfrac{15}{36}+\dfrac{14}{36}=\dfrac{29}{36}\).', r'\(\dfrac{5}{12}+\dfrac{7}{18}=\dfrac{15}{36}+\dfrac{14}{36}=\dfrac{29}{36}\).')],
  T(r'36; \(\dfrac{29}{36}\).', r'36; \(\dfrac{29}{36}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Buses', 'Xe buýt'),
  T(r'Bus line A leaves the station every 10 minutes and bus line B every 12 minutes. Both leave together at 6:00. When do they next leave together?', r'Xe buýt tuyến A cứ 10 phút xuất bến một lần, tuyến B cứ 12 phút một lần. Lúc 6 giờ hai xe cùng xuất bến. Lần tiếp theo hai xe cùng xuất bến là lúc mấy giờ?'),
  ('The waiting time is a common multiple of 10 and 12.', 'Thời gian chờ là bội chung của 10 và 12.'),
  [T(r'\(10=2\cdot 5\), \(12=2^2\cdot 3\): \(\text{LCM}(10, 12)=2^2\cdot 3\cdot 5=60\) minutes.', r'\(10=2\cdot 5\), \(12=2^2\cdot 3\): \(\text{BCNN}(10, 12)=2^2\cdot 3\cdot 5=60\) phút.'),
   T(r'60 minutes after 6:00 is 7:00.', r'60 phút sau 6 giờ là 7 giờ.')],
  T(r'At 7:00.', r'Lúc 7 giờ.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Lining up', 'Xếp hàng'),
  T(r'The number of students in a school is between 500 and 600. When they line up in rows of 12, of 15 or of 18 there is nobody left over. How many students are there?', r'Số học sinh của một trường trong khoảng từ 500 đến 600. Khi xếp hàng 12, hàng 15, hàng 18 đều vừa đủ, không thừa ai. Trường có bao nhiêu học sinh?'),
  ('The number is a common multiple of 12, 15, 18.', 'Số học sinh là bội chung của 12, 15, 18.'),
  [T(r'\(\text{LCM}(12, 15, 18)=2^2\cdot 3^2\cdot 5=180\); common multiples: 0, 180, 360, 540, 720, …', r'\(\text{BCNN}(12, 15, 18)=2^2\cdot 3^2\cdot 5=180\); các bội chung: 0; 180; 360; 540; 720; …'),
   T(r'Between 500 and 600: 540.', r'Trong khoảng từ 500 đến 600: 540.')],
  T(r'540 students.', r'540 học sinh.'))

_SETS = sp_g6.BANK(sp_g6.L12_GROUPS, start=1, seeds=(6121, 6122, 6123))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>LCM is not always the product:</b> \(\text{LCM}(4, 6)=12\), not 24.', r'<b>BCNN không phải lúc nào cũng là tích:</b> \(\text{BCNN}(4, 6)=12\), không phải 24.'),
 (r'<b>Mixing up GCF and LCM:</b> GCF – common primes, smallest exponents; LCM – all primes, largest exponents.', r'<b>Nhầm ƯCLN và BCNN:</b> ƯCLN – thừa số chung, số mũ nhỏ nhất; BCNN – thừa số chung và riêng, số mũ lớn nhất.'),
 (r'<b>Choosing 0 as the LCM:</b> the LCM is the smallest <b>non-zero</b> common multiple.', r'<b>Chọn 0 làm BCNN:</b> BCNN là số nhỏ nhất <b>khác 0</b> trong các bội chung.')]
summary = [
 (r'Common multiples of \(a, b\) = multiples of \(\text{LCM}(a, b)\).', r'Các bội chung của \(a, b\) là các bội của \(\text{BCNN}(a, b)\).'),
 (r'LCM: all prime factors, each with the largest exponent.', r'BCNN: tất cả thừa số nguyên tố chung và riêng, mỗi thừa số lấy số mũ lớn nhất.'),
 (r'Least common denominator = LCM of the denominators; “together again” problems use the LCM.', r'Mẫu chung nhỏ nhất = BCNN của các mẫu; bài toán “lại cùng xảy ra” dùng BCNN.'),
 (r'Key English: common multiple, least common multiple, least common denominator.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[bội chung]], [[bội chung nhỏ nhất|bội chung nhỏ nhất (BCNN)]], [[mẫu chung nhỏ nhất]].')]
checks = [
 (r'I can find common multiples and the LCM.', r'Em tìm được bội chung và BCNN.'),
 (r'I can find the least common denominator of fractions.', r'Em tìm được mẫu chung nhỏ nhất của các phân số.'),
 (r'I can solve “together again” problems.', r'Em giải được bài toán “lại cùng xảy ra”.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Common Multiples. Least Common Multiple', title_vi='Bội chung. Bội chung nhỏ nhất', topic=TOPIC,
       folder='divisibility', file='lcm', catalog_title_vi='Bội chung. Bội chung nhỏ nhất',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Common multiples; the least common multiple by listing and by prime factorization; least common denominator; real-life problems.', level='Basic', minutes=45,
       description_vi='Bài 12 – Bội chung, BCNN (liệt kê, phân tích ra thừa số nguyên tố); mẫu chung nhỏ nhất; bài toán thực tế.',
       tags_vi=['bội chung', 'BCNN'], prerequisites=['g6-divisibility-04'], tags=['LCM', 'common multiple'], order=120)
