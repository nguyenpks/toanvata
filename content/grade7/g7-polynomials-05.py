# -*- coding: utf-8 -*-
"""Nội dung bài g7-polynomials-05 = Toán 7 KNTT, Bài 28: Phép chia đa thức một biến – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 7 – Lesson 28 (tr. 100–103)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7d
from sp_g7d import mul, add, pd, divmod_p
from fractions import Fraction as F

LID = 'g7-polynomials-05'
CH = 'Biểu thức đại số và đa thức một biến'
TOPIC = ('Algebraic Expressions and Polynomials in One Variable', CH)
ensure_vocab([
 ('g7-divisor', 'divisor (polynomial)', 'đa thức chia', CH, 'In (x² + 3x + 5) ÷ (x + 1), the divisor is x + 1.', ''),
 ('g7-long-div', 'long division', 'đặt tính chia (đa thức)', CH, 'Use long division to divide 2x³ − 7x² + 7x − 2 by x − 2.', ''),
 ('g7-div-rem', 'division with remainder', 'phép chia có dư', CH, 'x² + 3x + 5 = (x + 1)(x + 2) + 3 is a division with remainder.', ''),
])
load_vocab()
A = {3: F(2), 2: F(-7), 1: F(7), 0: F(-2)}; q, rr = divmod_p(A, {1: F(1), 0: F(-2)})
assert pd(q) == '2x^{2}-3x+1' and not rr
q2, r2 = divmod_p({2: F(1), 1: F(3), 0: F(5)}, {1: F(1), 0: F(1)}); assert pd(q2) == 'x+2' and r2 == {0: F(3)}
q3, r3 = divmod_p({2: F(2), 1: F(7), 0: F(6)}, {1: F(1), 0: F(2)}); assert pd(q3) == '2x+3' and not r3

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 27', 'Bài 27'))
goals = [
 (r'divide a monomial by a monomial and a polynomial by a monomial;', r'chia đơn thức cho đơn thức, chia đa thức cho đơn thức;'),
 (r'divide a polynomial by a polynomial using long division (exact division or with remainder);', r'chia đa thức cho đa thức bằng cách [[đặt tính chia|đặt tính chia (đa thức)]] ([[phép chia hết]] hoặc [[phép chia có dư]]);'),
 (r'find a side or a speed from an area or a distance written as a polynomial.', r'tìm cạnh, vận tốc khi biết diện tích, quãng đường dạng đa thức.')]
vocab = [
 (r'<b>dividend</b>, <b>divisor</b>, <b>quotient</b>, <b>remainder</b>.', r'[[Đa thức bị chia]], [[đa thức chia]], [[thương]], [[số dư]].'),
 (r'<b>exact division</b>; <b>divisible by</b>.', r'[[Phép chia hết]]; [[chia hết cho|chia hết cho (lớp 8)]].'),
 (r'<b>long division</b>; <b>division with remainder</b>.', r'[[Đặt tính chia|đặt tính chia (đa thức)]]; [[phép chia có dư]].')]
phrases = [
 (r'<b>Divide the coefficients and subtract the exponents.</b>', r'Chia hệ số cho hệ số, trừ các số mũ.'),
 (r'<b>The remainder is 3, so the division is not exact.</b>', r'Số dư là 3 nên phép chia không phải phép chia hết.'),
 (r'<b>Dividend = divisor · quotient + remainder.</b>', r'Đa thức bị chia = đa thức chia · thương + dư.')]
review = T(r'<b>Lesson 3.</b> \(x^m:x^n=x^{m-n}\) (\(m\ge n\)). <b>Lesson 27.</b> Multiplying polynomials.', r'<b>Bài 3.</b> \(x^m:x^n=x^{m-n}\) (\(m\ge n\)). <b>Bài 27.</b> Nhân đa thức.')

theory = '<h3>28.1 %s</h3>' % TI('Dividing by a monomial', 'Chia cho đơn thức')
theory += BOX('blue', ('Monomial by monomial', 'Đơn thức cho đơn thức'),
  T(r'\(ax^m\) is divisible by \(bx^n\) (\(b\ne 0\)) when \(m\ge n\); then \(ax^m\div bx^n=\dfrac{a}{b}x^{m-n}\).', r'\(ax^m\) chia hết cho \(bx^n\) (\(b\ne 0\)) khi \(m\ge n\); khi đó \(ax^m:bx^n=\dfrac{a}{b}x^{m-n}\).'),
  T(r'Example: \(15x^5\div(-3x^2)=-5x^3\).', r'Ví dụ: \(15x^5:(-3x^2)=-5x^3\).'))
theory += BOX('mint', ('Polynomial by monomial', 'Đa thức cho đơn thức'),
  T(r'Divide <b>each</b> term of the polynomial by the monomial (each term must be divisible), then add the results: \((6x^4-9x^3+12x^2)\div 3x^2=2x^2-3x+4\).', r'Chia <b>từng</b> hạng tử của đa thức cho đơn thức (mỗi hạng tử đều chia hết) rồi cộng các kết quả: \((6x^4-9x^3+12x^2):3x^2=2x^2-3x+4\).'))
theory += '<h3>28.2 %s</h3>' % TI('Dividing by a polynomial', 'Chia đa thức cho đa thức')
theory += BOX('yellow', ('Long division', 'Đặt tính chia'),
  T(r'Arrange both polynomials in descending powers. Repeat: divide the leading term of the current dividend by the leading term of the divisor; multiply the divisor by this result; subtract. Stop when the remainder is 0 or has a smaller degree than the divisor.', r'Sắp xếp hai đa thức theo lũy thừa giảm. Lặp lại: chia hạng tử cao nhất của đa thức bị chia (hiện tại) cho hạng tử cao nhất của đa thức chia; nhân kết quả với đa thức chia; trừ đi. Dừng khi dư bằng 0 hoặc có bậc nhỏ hơn bậc của đa thức chia.'),
  T(r'Always: dividend \(=\) divisor \(\cdot\) quotient \(+\) remainder. If the remainder is 0, the division is <b>exact</b>.', r'Luôn có: đa thức bị chia \(=\) đa thức chia \(\cdot\) thương \(+\) dư. Nếu dư bằng 0 thì đó là <b>phép chia hết</b>.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Monomial by monomial', 'Chia đơn thức'),
  T(r'Find a) \(15x^5\div(-3x^2)\); b) \(-0.5x^4\div 2x^4\). c) Is \(4x^2\) divisible by \(x^3\)?', r'Tính a) \(15x^5:(-3x^2)\); b) \(-0{,}5x^4:2x^4\). c) \(4x^2\) có chia hết cho \(x^3\) không?'),
  ('Divide coefficients, subtract exponents.', 'Chia hệ số, trừ số mũ.'),
  [T(r'a) \(-5x^3\); b) \(-0.25x^0=-0.25\).', r'a) \(-5x^3\); b) \(-0{,}25x^0=-0{,}25\).'),
   T(r'c) No, since \(2\lt 3\).', r'c) Không, vì \(2\lt 3\).')],
  T(r'\(-5x^3\); \(-0.25\); no.', r'\(-5x^3\); \(-0{,}25\); không.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Polynomial by monomial', 'Chia đa thức cho đơn thức'),
  T(r'Find \((6x^4-9x^3+12x^2)\div 3x^2\).', r'Tính \((6x^4-9x^3+12x^2):3x^2\).'),
  ('Divide each term.', 'Chia từng hạng tử.'),
  [T(r'\(6x^4\div 3x^2=2x^2\), \(-9x^3\div 3x^2=-3x\), \(12x^2\div 3x^2=4\).', r'\(6x^4:3x^2=2x^2\), \(-9x^3:3x^2=-3x\), \(12x^2:3x^2=4\).')],
  T(r'\(2x^2-3x+4\).', r'\(2x^2-3x+4\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Long division (exact)', 'Đặt tính chia (chia hết)'),
  T(r'Divide \(2x^3-7x^2+7x-2\) by \(x-2\).', r'Chia \(2x^3-7x^2+7x-2\) cho \(x-2\).'),
  ('Divide the leading terms each time.', 'Mỗi bước chia hạng tử cao nhất.'),
  [T(r'Step 1: \(2x^3\div x=2x^2\); \(2x^2(x-2)=2x^3-4x^2\); subtract: \(-3x^2+7x-2\).', r'Bước 1: \(2x^3:x=2x^2\); \(2x^2(x-2)=2x^3-4x^2\); trừ: \(-3x^2+7x-2\).'),
   T(r'Step 2: \(-3x^2\div x=-3x\); \(-3x(x-2)=-3x^2+6x\); subtract: \(x-2\).', r'Bước 2: \(-3x^2:x=-3x\); \(-3x(x-2)=-3x^2+6x\); trừ: \(x-2\).'),
   T(r'Step 3: \(x\div x=1\); \(1\cdot(x-2)=x-2\); subtract: \(0\).', r'Bước 3: \(x:x=1\); \(1\cdot(x-2)=x-2\); trừ: \(0\).')],
  T(r'Quotient \(2x^2-3x+1\), remainder 0.', r'Thương \(2x^2-3x+1\), dư 0.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Division with remainder', 'Phép chia có dư'),
  T(r'Divide \(x^2+3x+5\) by \(x+1\). Write the result as dividend = divisor · quotient + remainder.', r'Chia \(x^2+3x+5\) cho \(x+1\). Viết kết quả dưới dạng đa thức bị chia = đa thức chia · thương + dư.'),
  ('Stop when the degree of the remainder is less than 1.', 'Dừng khi bậc của dư nhỏ hơn 1.'),
  [T(r'\(x^2\div x=x\); \(x(x+1)=x^2+x\); subtract: \(2x+5\).', r'\(x^2:x=x\); \(x(x+1)=x^2+x\); trừ: \(2x+5\).'),
   T(r'\(2x\div x=2\); \(2(x+1)=2x+2\); subtract: \(3\).', r'\(2x:x=2\); \(2(x+1)=2x+2\); trừ: \(3\).')],
  T(r'\(x^2+3x+5=(x+1)(x+2)+3\).', r'\(x^2+3x+5=(x+1)(x+2)+3\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Find the length', 'Tìm chiều dài'),
  T(r'A rectangle has area \(2x^2+7x+6\) (m²) and width \(x+2\) (m). Find its length.', r'Một hình chữ nhật có diện tích \(2x^2+7x+6\) (m²) và chiều rộng \(x+2\) (m). Tìm chiều dài.'),
  ('Length = area : width.', 'Chiều dài = diện tích : chiều rộng.'),
  [T(r'\(2x^2\div x=2x\); \(2x(x+2)=2x^2+4x\); subtract: \(3x+6\); \(3x\div x=3\); \(3(x+2)=3x+6\); remainder 0.', r'\(2x^2:x=2x\); \(2x(x+2)=2x^2+4x\); trừ: \(3x+6\); \(3x:x=3\); \(3(x+2)=3x+6\); dư 0.')],
  T(r'Length \(2x+3\) m.', r'Chiều dài \(2x+3\) m.'))

_SETS = sp_g7d.BANK(sp_g7d.L28_GROUPS, start=1, seeds=(7281, 7282, 7283))
practice = LEVEL_PRACTICE(sp_g7d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Dividing the exponents:</b> \(x^6\div x^2=x^4\), not \(x^3\).', r'<b>Chia các số mũ:</b> \(x^6:x^2=x^4\), không phải \(x^3\).'),
 (r'<b>Subtracting with wrong signs</b> in long division: subtract the whole product, e.g. \(-(2x^3-4x^2)\).', r'<b>Trừ sai dấu</b> khi đặt tính chia: phải trừ cả tích, ví dụ \(-(2x^3-4x^2)\).'),
 (r'<b>Stopping too early:</b> continue until the remainder is 0 or has a smaller degree than the divisor.', r'<b>Dừng quá sớm:</b> chia tiếp đến khi dư bằng 0 hoặc có bậc nhỏ hơn bậc đa thức chia.')]
summary = [
 (r'\(ax^m\div bx^n=\dfrac{a}{b}x^{m-n}\) (\(m\ge n\)).', r'\(ax^m:bx^n=\dfrac{a}{b}x^{m-n}\) (\(m\ge n\)).'),
 (r'Polynomial ÷ monomial: divide each term.', r'Đa thức : đơn thức: chia từng hạng tử.'),
 (r'Long division: dividend = divisor · quotient + remainder; exact when the remainder is 0.', r'Đặt tính chia: đa thức bị chia = đa thức chia · thương + dư; chia hết khi dư bằng 0.'),
 (r'Key English: dividend, divisor, quotient, remainder, exact division, long division.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đa thức bị chia]], [[đa thức chia]], [[thương]], [[số dư]], [[phép chia hết]], [[đặt tính chia|đặt tính chia (đa thức)]].')]
checks = [
 (r'I can divide monomials and a polynomial by a monomial.', r'Em chia được đơn thức cho đơn thức, đa thức cho đơn thức.'),
 (r'I can do long division of polynomials.', r'Em đặt tính chia được đa thức cho đa thức.'),
 (r'I can find the quotient and the remainder.', r'Em tìm được thương và số dư.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Dividing Polynomials', title_vi='Phép chia đa thức một biến', topic=TOPIC,
       folder='polynomials', file='division', catalog_title_vi='Phép chia đa thức một biến',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Dividing monomials and polynomials by monomials; long division of polynomials; exact division and division with remainder.', level='Basic', minutes=45,
       description_vi='Bài 28 – Chia đơn thức, chia đa thức cho đơn thức; đặt tính chia đa thức cho đa thức; chia hết và chia có dư.',
       tags_vi=['chia đa thức'], prerequisites=['g7-polynomials-04'], tags=['divide polynomials', 'long division'], order=280)
