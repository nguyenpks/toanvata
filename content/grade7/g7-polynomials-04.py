# -*- coding: utf-8 -*-
"""Nội dung bài g7-polynomials-04 = Toán 7 KNTT, Bài 27: Phép nhân đa thức một biến – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 7 – Lesson 27 (tr. 96–99)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7d
from sp_g7d import mul, sub, add, pd, val
from fractions import Fraction as F

LID = 'g7-polynomials-04'
CH = 'Biểu thức đại số và đa thức một biến'
TOPIC = ('Algebraic Expressions and Polynomials in One Variable', CH)
ensure_vocab([
 ('g7-product-poly', 'product of polynomials', 'tích hai đa thức', CH, 'The product of x + 3 and 2x² − 3x − 5 has degree 3.', ''),
 ('g7-add-exponents', 'add the exponents', 'cộng các số mũ', CH, 'When we multiply powers of x, we add the exponents.', ''),
])
load_vocab()
assert pd(mul({2: F(6)}, {3: F(2), 2: F(-3), 1: F(5), 0: F(-4)})) == '12x^{5}-18x^{4}+30x^{3}-24x^{2}'
assert pd(mul({1: F(1), 0: F(3)}, {2: F(2), 1: F(-3), 0: F(-5)})) == '2x^{3}+3x^{2}-14x-15'
assert pd(mul({2: F(1), 1: F(-2), 0: F(5)}, {1: F(1), 0: F(-2)})) == 'x^{3}-4x^{2}+9x-10'
PP = sub(mul({2: F(7)}, {2: F(1), 1: F(-5), 0: F(2)}), mul({1: F(5)}, {3: F(1), 2: F(-7), 1: F(3)}))
assert pd(PP) == '2x^{4}-x^{2}' and val(PP, F(-1, 2)) == F(-1, 8)
assert pd(mul(mul({1: F(1)}, {1: F(1), 0: F(1)}), {1: F(1), 0: F(-1)})) == 'x^{3}-x'

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 26', 'Bài 26'))
goals = [
 (r'multiply a monomial by a polynomial;', r'nhân đơn thức với đa thức;'),
 (r'multiply two polynomials and collect like terms;', r'nhân hai đa thức rồi thu gọn ([[tích hai đa thức]]);'),
 (r'simplify expressions, evaluate them, and write polynomials for areas and volumes.', r'rút gọn, tính giá trị biểu thức; viết đa thức biểu thị diện tích, thể tích.')]
vocab = [
 (r'<b>product</b>, <b>multiply</b>, <b>expand</b>.', r'[[Tích|tích]], nhân, [[khai triển]].'),
 (r'<b>distributive property</b>: \(a(b+c)=ab+ac\).', r'[[Tính chất phân phối]]: \(a(b+c)=ab+ac\).'),
 (r'<b>add the exponents</b>: \(x^m\cdot x^n=x^{m+n}\).', r'[[Cộng các số mũ]]: \(x^m\cdot x^n=x^{m+n}\).')]
phrases = [
 (r'<b>Multiply each term of the first polynomial by each term of the second.</b>', r'Nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia.'),
 (r'<b>The product of a degree-1 and a degree-2 polynomial has degree 3.</b>', r'Tích của đa thức bậc 1 và đa thức bậc 2 có bậc 3.'),
 (r'<b>Expand and simplify.</b>', r'Khai triển rồi thu gọn.')]
review = T(r'<b>Lesson 25.</b> \(ax^m\cdot bx^n=abx^{m+n}\). <b>Lesson 26.</b> Collecting like terms.', r'<b>Bài 25.</b> \(ax^m\cdot bx^n=abx^{m+n}\). <b>Bài 26.</b> Thu gọn các hạng tử cùng bậc.')

theory = '<h3>27.1 %s</h3>' % TI('Monomial times polynomial', 'Nhân đơn thức với đa thức')
theory += BOX('blue', ('Rule', 'Quy tắc'),
  T(r'To multiply a monomial by a polynomial, multiply the monomial by <b>each</b> term of the polynomial and add the products.', r'Muốn nhân một đơn thức với một đa thức, ta nhân đơn thức với <b>từng</b> hạng tử của đa thức rồi cộng các tích với nhau.'),
  T(r'\(6x^2(2x^3-3x^2+5x-4)=12x^5-18x^4+30x^3-24x^2\).', r'\(6x^2(2x^3-3x^2+5x-4)=12x^5-18x^4+30x^3-24x^2\).'))
theory += '<h3>27.2 %s</h3>' % TI('Polynomial times polynomial', 'Nhân đa thức với đa thức')
theory += BOX('mint', ('Rule', 'Quy tắc'),
  T(r'To multiply two polynomials, multiply each term of the first by each term of the second, add all the products, then collect like terms.', r'Muốn nhân hai đa thức, ta nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia, cộng các tích rồi thu gọn.'),
  T(r'The degree of the product is the sum of the degrees. Multiplication of polynomials is commutative and associative, and distributive over addition.', r'Bậc của tích bằng tổng các bậc. Phép nhân đa thức có tính chất giao hoán, kết hợp, phân phối đối với phép cộng.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Monomial times polynomial', 'Nhân đơn thức với đa thức'),
  T(r'Find \(-2x(3x^2-x+4)\).', r'Tính \(-2x(3x^2-x+4)\).'),
  ('Watch the signs.', 'Chú ý dấu.'),
  [T(r'\(-2x\cdot 3x^2+(-2x)\cdot(-x)+(-2x)\cdot 4=-6x^3+2x^2-8x\).', r'\(-2x\cdot 3x^2+(-2x)\cdot(-x)+(-2x)\cdot 4=-6x^3+2x^2-8x\).')],
  T(r'\(-6x^3+2x^2-8x\).', r'\(-6x^3+2x^2-8x\).'))
assert pd(mul({1: F(-2)}, {2: F(3), 1: F(-1), 0: F(4)})) == '-6x^{3}+2x^{2}-8x'
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Polynomial times polynomial', 'Nhân hai đa thức'),
  T(r'Find \((x+3)(2x^2-3x-5)\).', r'Tính \((x+3)(2x^2-3x-5)\).'),
  ('Multiply by \\(x\\), then by 3.', 'Nhân với \\(x\\), rồi nhân với 3.'),
  [T(r'\(x(2x^2-3x-5)=2x^3-3x^2-5x\); \(3(2x^2-3x-5)=6x^2-9x-15\).', r'\(x(2x^2-3x-5)=2x^3-3x^2-5x\); \(3(2x^2-3x-5)=6x^2-9x-15\).'),
   T(r'Sum: \(2x^3+3x^2-14x-15\). Degree \(1+2=3\) ✓.', r'Cộng lại: \(2x^3+3x^2-14x-15\). Bậc \(1+2=3\) ✓.')],
  T(r'\(2x^3+3x^2-14x-15\).', r'\(2x^3+3x^2-14x-15\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Using a result', 'Dùng kết quả có sẵn'),
  T(r'a) Expand \((x^2-2x+5)(x-2)\). b) Deduce \((x^2-2x+5)(2-x)\).', r'a) Khai triển \((x^2-2x+5)(x-2)\). b) Suy ra \((x^2-2x+5)(2-x)\).'),
  ('\\(2-x=-(x-2)\\).', '\\(2-x=-(x-2)\\).'),
  [T(r'a) \(x^3-2x^2-2x^2+4x+5x-10=x^3-4x^2+9x-10\).', r'a) \(x^3-2x^2-2x^2+4x+5x-10=x^3-4x^2+9x-10\).'),
   T(r'b) Since \(2-x=-(x-2)\), the product is \(-x^3+4x^2-9x+10\).', r'b) Vì \(2-x=-(x-2)\) nên tích bằng \(-x^3+4x^2-9x+10\).')],
  T(r'\(x^3-4x^2+9x-10\); \(-x^3+4x^2-9x+10\).', r'\(x^3-4x^2+9x-10\); \(-x^3+4x^2-9x+10\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Simplify and evaluate', 'Rút gọn và tính giá trị'),
  T(r'Simplify \(P(x)=7x^2(x^2-5x+2)-5x(x^3-7x^2+3x)\), then find \(P\left(-\dfrac{1}{2}\right)\).', r'Rút gọn \(P(x)=7x^2(x^2-5x+2)-5x(x^3-7x^2+3x)\) rồi tính \(P\left(-\dfrac{1}{2}\right)\).'),
  ('Expand both products first.', 'Khai triển hai tích trước.'),
  [T(r'\(7x^4-35x^3+14x^2-5x^4+35x^3-15x^2=2x^4-x^2\).', r'\(7x^4-35x^3+14x^2-5x^4+35x^3-15x^2=2x^4-x^2\).'),
   T(r'\(P\left(-\dfrac{1}{2}\right)=2\cdot\dfrac{1}{16}-\dfrac{1}{4}=-\dfrac{1}{8}\).', r'\(P\left(-\dfrac{1}{2}\right)=2\cdot\dfrac{1}{16}-\dfrac{1}{4}=-\dfrac{1}{8}\).')],
  T(r'\(2x^4-x^2\); \(-\dfrac{1}{8}\).', r'\(2x^4-x^2\); \(-\dfrac{1}{8}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Volume of a box', 'Thể tích hộp'),
  T(r'A box (cuboid) has width \(x\) cm, length \(x+1\) cm and height \(x-1\) cm (\(x\gt 1\)). Write a polynomial for its volume and find the volume when \(x=5\).', r'Một hộp hình hộp chữ nhật có chiều rộng \(x\) cm, chiều dài \(x+1\) cm, chiều cao \(x-1\) cm (\(x\gt 1\)). Viết đa thức biểu thị thể tích và tính thể tích khi \(x=5\).'),
  ('\\(V=\\) length · width · height.', '\\(V=\\) dài · rộng · cao.'),
  [T(r'\(V=x(x+1)(x-1)=x(x^2-1)=x^3-x\) (cm³).', r'\(V=x(x+1)(x-1)=x(x^2-1)=x^3-x\) (cm³).'),
   T(r'At \(x=5\): \(125-5=120\) cm³ (check: \(5\cdot 6\cdot 4=120\)).', r'Khi \(x=5\): \(125-5=120\) cm³ (thử lại: \(5\cdot 6\cdot 4=120\)).')],
  T(r'\(x^3-x\); 120 cm³.', r'\(x^3-x\); 120 cm³.'))

_SETS = sp_g7d.BANK(sp_g7d.L27_GROUPS, start=1, seeds=(7271, 7272, 7273))
practice = LEVEL_PRACTICE(sp_g7d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Multiplying the exponents:</b> \(x^2\cdot x^3=x^5\), not \(x^6\).', r'<b>Nhân các số mũ:</b> \(x^2\cdot x^3=x^5\), không phải \(x^6\).'),
 (r'<b>Forgetting cross terms:</b> \((x+2)(x+3)=x^2+5x+6\), not \(x^2+6\).', r'<b>Bỏ sót tích chéo:</b> \((x+2)(x+3)=x^2+5x+6\), không phải \(x^2+6\).'),
 (r'<b>Sign errors</b> when multiplying by a negative term: \(-2x\cdot(-x)=+2x^2\).', r'<b>Sai dấu</b> khi nhân với hạng tử âm: \(-2x\cdot(-x)=+2x^2\).')]
summary = [
 (r'Monomial × polynomial: multiply by each term.', r'Đơn thức × đa thức: nhân với từng hạng tử.'),
 (r'Polynomial × polynomial: each term by each term, then collect like terms.', r'Đa thức × đa thức: mỗi hạng tử với từng hạng tử, rồi thu gọn.'),
 (r'Degree of a product = sum of the degrees.', r'Bậc của tích = tổng các bậc.'),
 (r'Key English: product, multiply, expand, distributive property, add the exponents.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tích hai đa thức]], [[khai triển]], [[tính chất phân phối]], [[cộng các số mũ]].')]
checks = [
 (r'I can multiply a monomial by a polynomial.', r'Em nhân được đơn thức với đa thức.'),
 (r'I can multiply two polynomials.', r'Em nhân được hai đa thức.'),
 (r'I can simplify and evaluate expressions with products.', r'Em rút gọn và tính giá trị được biểu thức có chứa tích.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Multiplying Polynomials', title_vi='Phép nhân đa thức một biến', topic=TOPIC,
       folder='polynomials', file='multiplication', catalog_title_vi='Phép nhân đa thức một biến',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Multiplying a monomial by a polynomial and two polynomials; simplifying; areas and volumes.', level='Basic', minutes=45,
       description_vi='Bài 27 – Nhân đơn thức với đa thức, nhân hai đa thức; rút gọn; diện tích, thể tích theo x.',
       tags_vi=['nhân đa thức'], prerequisites=['g7-polynomials-03'], tags=['multiply polynomials'], order=270)
