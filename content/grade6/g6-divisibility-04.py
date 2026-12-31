# -*- coding: utf-8 -*-
"""Nội dung bài g6-divisibility-04 = Toán 6 KNTT, Bài 11: Ước chung. Ước chung lớn nhất – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 2 – Lesson 11. Mức 1: ƯC, ƯCLN; Mức 2–3: CF, GCF."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6

LID = 'g6-divisibility-04'
CH = 'Tính chia hết trong tập hợp các số tự nhiên'
TOPIC = ('Divisibility in the Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-common-factor', 'common factor', 'ước chung', CH, '6 is a common factor of 24 and 36.', ''),
 ('g6-gcf', 'greatest common factor (GCF)', 'ước chung lớn nhất (ƯCLN)', CH, 'GCF(24, 36) = 12.', ''),
 ('g6-coprime', 'coprime (relatively prime)', 'nguyên tố cùng nhau', CH, '8 and 15 are coprime.', ''),
 ('g6-simplest-form', 'simplest form (of a fraction)', 'phân số tối giản', CH, '2/3 is in simplest form.', ''),
])
load_vocab()
assert math.gcd(24, 36) == 12 and math.gcd(math.gcd(36, 84), 120) == 12 and math.gcd(90, 126) == 18 and math.gcd(140, 84) == 28 and math.gcd(60, 96) == 12

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Prime factorization (Lesson 10)', 'Phân tích ra thừa số nguyên tố (Bài 10)'))
goals = [
 (r'find the common factors and the greatest common factor of two or three numbers;', r'tìm [[ước chung]] và [[ước chung lớn nhất|ước chung lớn nhất (ƯCLN)]] của hai hoặc ba số;'),
 (r'find the GCF using prime factorization;', r'tìm ƯCLN bằng cách phân tích ra thừa số nguyên tố;'),
 (r'simplify fractions, recognize coprime numbers and solve sharing problems.', r'rút gọn về [[phân số tối giản]], nhận biết hai số [[nguyên tố cùng nhau]], giải bài toán chia đều.')]
vocab = [
 (r'<b>common factor</b>: \(CF(a, b)\); <b>greatest common factor</b>: \(\text{GCF}(a, b)\).', r'[[Ước chung]]: \(\text{ƯC}(a, b)\); [[ước chung lớn nhất|ước chung lớn nhất (ƯCLN)]]: \(\text{ƯCLN}(a, b)\).'),
 (r'<b>coprime</b>: \(\text{GCF}(a, b)=1\).', r'Hai số [[nguyên tố cùng nhau]]: \(\text{ƯCLN}(a, b)=1\).'),
 (r'<b>simplest form</b>: a fraction whose numerator and denominator are coprime.', r'[[Phân số tối giản]]: phân số có tử và mẫu nguyên tố cùng nhau.')]
phrases = [
 (r'<b>The greatest common factor of 24 and 36 is 12.</b>', r'Ước chung lớn nhất của 24 và 36 là 12.'),
 (r'<b>Take the common prime factors, each with its smallest exponent.</b>', r'Lấy các thừa số nguyên tố chung, mỗi thừa số với số mũ nhỏ nhất.'),
 (r'<b>Divide the numerator and the denominator by their GCF.</b>', r'Chia cả tử và mẫu cho ƯCLN của chúng.')]
review = T(r'<b>Lesson 10.</b> \(24=2^3\cdot 3\), \(36=2^2\cdot 3^2\).', r'<b>Bài 10.</b> \(24=2^3\cdot 3\), \(36=2^2\cdot 3^2\).')

theory = '<h3>11.1 %s</h3>' % TI('Common factors and the GCF', 'Ước chung và ước chung lớn nhất')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'A <b>common factor</b> of two or more numbers is a factor of all of them. The largest one is the <b>greatest common factor</b> (GCF).', r'<b>Ước chung</b> của hai hay nhiều số là ước của tất cả các số đó. <b>Ước chung lớn nhất</b> (ƯCLN) là số lớn nhất trong tập hợp các ước chung.'),
  T(r'\(F(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\), \(F(36)=\{1; 2; 3; 4; 6; 9; 12; 18; 36\}\); \(CF(24, 36)=\{1; 2; 3; 4; 6; 12\}\), \(\text{GCF}(24, 36)=12\).', r'\(\text{Ư}(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\), \(\text{Ư}(36)=\{1; 2; 3; 4; 6; 9; 12; 18; 36\}\); \(\text{ƯC}(24, 36)=\{1; 2; 3; 4; 6; 12\}\), \(\text{ƯCLN}(24, 36)=12\).'),
  T(r'All common factors are the factors of the GCF. If \(a\ \vdots\ b\) then \(\text{GCF}(a, b)=b\).', r'Tất cả các ước chung đều là ước của ƯCLN. Nếu \(a\ \vdots\ b\) thì \(\text{ƯCLN}(a, b)=b\).'))
theory += '<h3>11.2 %s</h3>' % TI('Finding the GCF by prime factorization', 'Tìm ƯCLN bằng cách phân tích ra thừa số nguyên tố')
theory += BOX('mint', ('Three steps', 'Ba bước'),
  T(r'1) Factorize each number. 2) Choose the <b>common</b> prime factors. 3) Take each with its <b>smallest</b> exponent and multiply.', r'1) Phân tích mỗi số ra thừa số nguyên tố. 2) Chọn các thừa số nguyên tố <b>chung</b>. 3) Lấy mỗi thừa số với số mũ <b>nhỏ nhất</b> rồi lập tích.'),
  T(r'If \(\text{GCF}(a, b)=1\), \(a\) and \(b\) are <b>coprime</b>. A fraction \(\dfrac{a}{b}\) is in <b>simplest form</b> when \(a\) and \(b\) are coprime; to simplify, divide both by their GCF.', r'Nếu \(\text{ƯCLN}(a, b)=1\) thì \(a\) và \(b\) là hai số <b>nguyên tố cùng nhau</b>. Phân số \(\dfrac{a}{b}\) là <b>tối giản</b> khi \(a\) và \(b\) nguyên tố cùng nhau; muốn rút gọn, chia cả tử và mẫu cho ƯCLN của chúng.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Common factors', 'Ước chung'),
  T(r'Find \(CF(24, 36)\) and \(\text{GCF}(24, 36)\) by listing factors.', r'Tìm \(\text{ƯC}(24, 36)\) và \(\text{ƯCLN}(24, 36)\) bằng cách liệt kê các ước.'),
  ('Write both sets of factors and keep the numbers in both.', 'Viết hai tập ước rồi giữ lại các số có mặt trong cả hai.'),
  [T(r'\(F(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\); \(F(36)=\{1; 2; 3; 4; 6; 9; 12; 18; 36\}\).', r'\(\text{Ư}(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\); \(\text{Ư}(36)=\{1; 2; 3; 4; 6; 9; 12; 18; 36\}\).'),
   T(r'\(CF(24, 36)=\{1; 2; 3; 4; 6; 12\}\); the greatest is 12.', r'\(\text{ƯC}(24, 36)=\{1; 2; 3; 4; 6; 12\}\); lớn nhất là 12.')],
  T(r'\(\text{GCF}(24, 36)=12\).', r'\(\text{ƯCLN}(24, 36)=12\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('GCF by factorization', 'ƯCLN bằng phân tích'),
  T(r'Find \(\text{GCF}(36, 84, 120)\).', r'Tìm \(\text{ƯCLN}(36, 84, 120)\).'),
  ('Common primes, smallest exponents.', 'Thừa số chung, số mũ nhỏ nhất.'),
  [T(r'\(36=2^2\cdot 3^2\), \(84=2^2\cdot 3\cdot 7\), \(120=2^3\cdot 3\cdot 5\).', r'\(36=2^2\cdot 3^2\), \(84=2^2\cdot 3\cdot 7\), \(120=2^3\cdot 3\cdot 5\).'),
   T(r'Common primes 2 and 3; smallest exponents 2 and 1: \(2^2\cdot 3=12\).', r'Thừa số chung là 2 và 3; số mũ nhỏ nhất là 2 và 1: \(2^2\cdot 3=12\).')],
  T(r'12.', r'12.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Simplest form', 'Phân số tối giản'),
  T(r'a) Simplify \(\dfrac{90}{126}\) to its simplest form. b) Are 8 and 15 coprime? Are 21 and 35?', r'a) Rút gọn \(\dfrac{90}{126}\) về phân số tối giản. b) 8 và 15 có nguyên tố cùng nhau không? 21 và 35 thì sao?'),
  ('Divide by the GCF.', 'Chia cho ƯCLN.'),
  [T(r'a) \(90=2\cdot 3^2\cdot 5\), \(126=2\cdot 3^2\cdot 7\), \(\text{GCF}=18\): \(\dfrac{90}{126}=\dfrac{90\div 18}{126\div 18}=\dfrac{5}{7}\).', r'a) \(90=2\cdot 3^2\cdot 5\), \(126=2\cdot 3^2\cdot 7\), \(\text{ƯCLN}=18\): \(\dfrac{90}{126}=\dfrac{90:18}{126:18}=\dfrac{5}{7}\).'),
   T(r'b) \(8=2^3\), \(15=3\cdot 5\): no common prime, so coprime. \(21=3\cdot 7\), \(35=5\cdot 7\): GCF is 7, not coprime.', r'b) \(8=2^3\), \(15=3\cdot 5\): không có thừa số chung nên nguyên tố cùng nhau. \(21=3\cdot 7\), \(35=5\cdot 7\): ƯCLN là 7, không nguyên tố cùng nhau.')],
  T(r'\(\dfrac{5}{7}\); yes; no.', r'\(\dfrac{5}{7}\); có; không.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Gift bags', 'Túi quà'),
  T(r'The class has 60 notebooks and 96 pens to share equally into gift bags, with nothing left over. What is the greatest number of bags? How many notebooks and pens are in each bag?', r'Lớp có 60 quyển vở và 96 cây bút, muốn chia đều vào các túi quà sao cho không thừa. Có thể chia được nhiều nhất bao nhiêu túi? Mỗi túi có bao nhiêu vở, bao nhiêu bút?'),
  ('The number of bags is a common factor of 60 and 96.', 'Số túi là ước chung của 60 và 96.'),
  [T(r'\(60=2^2\cdot 3\cdot 5\), \(96=2^5\cdot 3\): \(\text{GCF}(60, 96)=2^2\cdot 3=12\).', r'\(60=2^2\cdot 3\cdot 5\), \(96=2^5\cdot 3\): \(\text{ƯCLN}(60, 96)=2^2\cdot 3=12\).'),
   T(r'12 bags, each with \(60\div 12=5\) notebooks and \(96\div 12=8\) pens.', r'12 túi, mỗi túi có \(60:12=5\) quyển vở và \(96:12=8\) cây bút.')],
  T(r'12 bags; 5 notebooks and 8 pens each.', r'12 túi; mỗi túi 5 vở, 8 bút.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Square tiles', 'Lát gạch vuông'),
  T(r'A rectangular floor is 140 dm long and 84 dm wide. It is covered with identical square tiles, without cutting any tile. What is the largest possible side of a tile, and how many tiles are needed?', r'Một nền phòng hình chữ nhật dài 140 dm, rộng 84 dm được lát kín bằng các viên gạch hình vuông như nhau, không phải cắt viên nào. Cạnh viên gạch lớn nhất có thể là bao nhiêu và cần bao nhiêu viên?'),
  ('The side divides both 140 and 84.', 'Cạnh viên gạch là ước chung của 140 và 84.'),
  [T(r'\(140=2^2\cdot 5\cdot 7\), \(84=2^2\cdot 3\cdot 7\): \(\text{GCF}=2^2\cdot 7=28\) dm.', r'\(140=2^2\cdot 5\cdot 7\), \(84=2^2\cdot 3\cdot 7\): \(\text{ƯCLN}=2^2\cdot 7=28\) dm.'),
   T(r'Tiles: \((140\div 28)\cdot(84\div 28)=5\cdot 3=15\).', r'Số viên: \((140:28)\cdot(84:28)=5\cdot 3=15\).')],
  T(r'28 dm; 15 tiles.', r'28 dm; 15 viên.'))

_SETS = sp_g6.BANK(sp_g6.L11_GROUPS, start=1, seeds=(6111, 6112, 6113))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Largest exponents instead of smallest:</b> \(\text{GCF}(2^3\cdot 3, 2^2\cdot 3^2)=2^2\cdot 3=12\), not \(2^3\cdot 3^2\).', r'<b>Lấy số mũ lớn nhất thay vì nhỏ nhất:</b> \(\text{ƯCLN}(2^3\cdot 3, 2^2\cdot 3^2)=2^2\cdot 3=12\), không phải \(2^3\cdot 3^2\).'),
 (r'<b>Taking primes that are not common:</b> 5 divides 60 but not 96, so 5 is not used.', r'<b>Lấy cả thừa số không chung:</b> 5 là ước của 60 nhưng không là ước của 96 nên không lấy.'),
 (r'<b>Coprime numbers need not be prime:</b> 8 and 15 are coprime, yet both are composite.', r'<b>Hai số nguyên tố cùng nhau chưa chắc là số nguyên tố:</b> 8 và 15 nguyên tố cùng nhau nhưng đều là hợp số.')]
summary = [
 (r'Common factors of \(a, b\) = factors of \(\text{GCF}(a, b)\).', r'Các ước chung của \(a, b\) là các ước của \(\text{ƯCLN}(a, b)\).'),
 (r'GCF: common prime factors, each with the smallest exponent.', r'ƯCLN: các thừa số nguyên tố chung, mỗi thừa số lấy số mũ nhỏ nhất.'),
 (r'Coprime: GCF = 1. Simplest form: divide numerator and denominator by their GCF.', r'Nguyên tố cùng nhau: ƯCLN = 1. Rút gọn phân số: chia tử và mẫu cho ƯCLN.'),
 (r'Key English: common factor, greatest common factor, coprime, simplest form.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[ước chung]], [[ước chung lớn nhất|ước chung lớn nhất (ƯCLN)]], [[nguyên tố cùng nhau]], [[phân số tối giản]].')]
checks = [
 (r'I can find common factors and the GCF.', r'Em tìm được ước chung và ƯCLN.'),
 (r'I can simplify a fraction to its simplest form.', r'Em rút gọn được phân số về phân số tối giản.'),
 (r'I can solve sharing problems with the GCF.', r'Em giải được bài toán chia đều nhờ ƯCLN.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Common Factors. Greatest Common Factor', title_vi='Ước chung. Ước chung lớn nhất', topic=TOPIC,
       folder='divisibility', file='gcf', catalog_title_vi='Ước chung. Ước chung lớn nhất',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Common factors; the greatest common factor by listing and by prime factorization; coprime numbers; simplest form; sharing problems.', level='Basic', minutes=45,
       description_vi='Bài 11 – Ước chung, ƯCLN (liệt kê, phân tích ra thừa số nguyên tố); hai số nguyên tố cùng nhau; phân số tối giản; bài toán chia đều.',
       tags_vi=['ước chung', 'ƯCLN'], prerequisites=['g6-divisibility-03'], tags=['GCF', 'common factor'], order=110)
