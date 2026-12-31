# -*- coding: utf-8 -*-
"""Nội dung bài g7-polynomials-02 = Toán 7 KNTT, Bài 25: Đa thức một biến – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 7 – Lesson 25 (tr. 88–91)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7d
from fractions import Fraction as F

LID = 'g7-polynomials-02'
CH = 'Biểu thức đại số và đa thức một biến'
TOPIC = ('Algebraic Expressions and Polynomials in One Variable', CH)
ensure_vocab([
 ('g7-monomial', 'monomial (in one variable)', 'đơn thức một biến', CH, '4x³ is a monomial in the variable x.', '\\(ax^n\\)'),
 ('g7-poly1', 'polynomial in one variable', 'đa thức một biến', CH, '2x³ − 5x² + 7 is a polynomial in one variable.', ''),
 ('g7-zero-poly', 'the zero polynomial', 'đa thức không', CH, 'The zero polynomial has no degree.', ''),
 ('g7-const-term', 'constant term', 'hệ số tự do', CH, 'The constant term of −2x² + 4x + 5 is 5.', ''),
 ('g7-root', 'root of a polynomial', 'nghiệm của đa thức', CH, 'x = 1 is a root of P(x) because P(1) = 0.', ''),
 ('g7-simplify-poly', 'simplify a polynomial (collect like terms)', 'thu gọn đa thức', CH, 'Simplify the polynomial by collecting the like terms.', ''),
 ('g7-descending', 'in descending powers of x', 'theo lũy thừa giảm của biến', CH, 'Arrange the terms in descending powers of x.', ''),
])
load_vocab()
P = {3: F(2), 2: F(-5), 1: F(2), 0: F(1)}
assert sp_g7d.val(P, 1) == 0 and sp_g7d.val(P, 0) == 1 and sp_g7d.pd(P) == '2x^{3}-5x^{2}+2x+1'

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 24', 'Bài 24'))
goals = [
 (r'recognize monomials and polynomials in one variable; find coefficients and degrees;', r'nhận biết [[đơn thức một biến]], [[đa thức một biến]]; tìm [[hệ số]] và [[bậc]];'),
 (r'simplify a polynomial and arrange it in descending powers; find its degree, leading coefficient and constant term;', r'[[thu gọn đa thức]], sắp xếp [[theo lũy thừa giảm của biến]]; tìm bậc, [[hệ số cao nhất]], [[hệ số tự do]];'),
 (r'evaluate a polynomial and check whether a number is a root.', r'tính giá trị của đa thức và kiểm tra một số có là [[nghiệm của đa thức]] không.')]
vocab = [
 (r'<b>monomial</b> \(ax^n\): <b>coefficient</b> \(a\), <b>degree</b> \(n\).', r'[[Đơn thức một biến]] \(ax^n\): [[hệ số]] \(a\), [[bậc]] \(n\).'),
 (r'<b>polynomial</b> – a sum of monomials (its <b>terms</b>); <b>like terms</b> have the same degree.', r'[[Đa thức một biến]] – tổng các đơn thức ([[hạng tử]]); [[các hạng tử đồng dạng]] có cùng bậc.'),
 (r'<b>leading coefficient</b>, <b>constant term</b>, <b>zero polynomial</b>.', r'[[Hệ số cao nhất]], [[hệ số tự do]], [[đa thức không]].'),
 (r'<b>root</b>: \(a\) is a root of \(P(x)\) if \(P(a)=0\).', r'[[Nghiệm của đa thức]]: \(a\) là nghiệm của \(P(x)\) nếu \(P(a)=0\).')]
phrases = [
 (r'<b>The degree of \(P(x)\) is 3 and its leading coefficient is 2.</b>', r'Bậc của \(P(x)\) là 3, hệ số cao nhất là 2.'),
 (r'<b>Arrange the terms in descending powers of \(x\).</b>', r'Sắp xếp các hạng tử theo lũy thừa giảm của biến.'),
 (r'<b>Since \(P(1)=0\), the number 1 is a root of \(P(x)\).</b>', r'Vì \(P(1)=0\) nên 1 là một nghiệm của \(P(x)\).')]
review = T(r'<b>Lesson 24.</b> Evaluating algebraic expressions; <b>Lesson 3.</b> \(x^m\cdot x^n=x^{m+n}\).', r'<b>Bài 24.</b> Tính giá trị biểu thức đại số; <b>Bài 3.</b> \(x^m\cdot x^n=x^{m+n}\).')

theory = '<h3>25.1 %s</h3>' % TI('Monomials in one variable', 'Đơn thức một biến')
theory += BOX('blue', ('Monomial', 'Đơn thức'),
  T(r'A <b>monomial</b> in the variable \(x\) is a number, or a product of a number and a power of \(x\) with a natural exponent: \(ax^n\) (\(a\ne 0\)). \(a\) is the <b>coefficient</b>, \(n\) the <b>degree</b>.', r'<b>Đơn thức</b> một biến \(x\) là một số, hoặc tích của một số với một lũy thừa của \(x\) có số mũ tự nhiên: \(ax^n\) (\(a\ne 0\)). \(a\) là <b>hệ số</b>, \(n\) là <b>bậc</b>.'),
  T(r'A non-zero number is a monomial of degree 0. Not monomials: \(x+1\), \(\dfrac{2}{x}\), \(\sqrt{x}\).', r'Một số khác 0 là đơn thức bậc 0. Không phải đơn thức: \(x+1\), \(\dfrac{2}{x}\), \(\sqrt{x}\).'),
  T(r'Like monomials (same degree) can be added: \(5x^3+x^3=6x^3\); monomials are multiplied by multiplying the coefficients and adding the exponents: \((-0.25x^2)\cdot(8x^3)=-2x^5\).', r'Các đơn thức cùng bậc cộng được với nhau: \(5x^3+x^3=6x^3\); nhân hai đơn thức: nhân các hệ số, cộng các số mũ: \((-0{,}25x^2)\cdot(8x^3)=-2x^5\).'))
theory += '<h3>25.2 %s</h3>' % TI('Polynomials in one variable', 'Đa thức một biến')
theory += BOX('mint', ('Polynomial', 'Đa thức'),
  T(r'A <b>polynomial in one variable</b> is a sum of monomials in the same variable; each monomial is a <b>term</b>. A number is also a polynomial; the number 0 is the <b>zero polynomial</b> (it has no degree).', r'<b>Đa thức một biến</b> là tổng của những đơn thức cùng một biến; mỗi đơn thức là một <b>hạng tử</b>. Mỗi số cũng là một đa thức; số 0 là <b>đa thức không</b> (không có bậc).'),
  T(r'To <b>simplify</b>, collect the like terms; then arrange in <b>descending powers</b> of \(x\).', r'Muốn <b>thu gọn</b>, ta cộng các hạng tử cùng bậc; rồi sắp xếp <b>theo lũy thừa giảm</b> của biến.'),
  T(r'For a simplified non-zero polynomial: the <b>degree</b> is the highest degree of its terms; the coefficient of that term is the <b>leading coefficient</b>; the term of degree 0 is the <b>constant term</b>.', r'Với đa thức thu gọn khác 0: <b>bậc</b> là bậc cao nhất của các hạng tử; hệ số của hạng tử đó là <b>hệ số cao nhất</b>; hạng tử bậc 0 là <b>hệ số tự do</b>.'))
theory += BOX('yellow', ('Value and root', 'Giá trị và nghiệm'),
  T(r'\(P(a)\) is the value of \(P(x)\) at \(x=a\). If \(P(a)=0\), then \(a\) is a <b>root</b> of \(P(x)\). A polynomial may have one, several or no roots.', r'\(P(a)\) là giá trị của \(P(x)\) tại \(x=a\). Nếu \(P(a)=0\) thì \(a\) là một <b>nghiệm</b> của \(P(x)\). Một đa thức có thể có một, nhiều hoặc không có nghiệm.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Coefficient and degree', 'Hệ số và bậc'),
  T(r'Give the coefficient and the degree of a) \(2x^5\); b) \(-\dfrac{1}{5}x^2\); c) \(-8\); d) \(3^2x\).', r'Tìm hệ số và bậc của a) \(2x^5\); b) \(-\dfrac{1}{5}x^2\); c) \(-8\); d) \(3^2x\).'),
  ('\\(3^2\\) is a number.', '\\(3^2\\) là một số.'),
  [T(r'a) 2 and 5; b) \(-\dfrac{1}{5}\) and 2; c) \(-8\) and 0; d) \(3^2x=9x\): 9 and 1.', r'a) 2 và 5; b) \(-\dfrac{1}{5}\) và 2; c) \(-8\) và 0; d) \(3^2x=9x\): 9 và 1.')],
  T(r'See above.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Simplify and describe', 'Thu gọn và mô tả'),
  T(r'Given \(P(x)=6x^3-5x^2-4x^3+1+2x\). a) Simplify \(P(x)\) and arrange it in descending powers. b) Find its degree, leading coefficient and constant term.', r'Cho \(P(x)=6x^3-5x^2-4x^3+1+2x\). a) Thu gọn và sắp xếp \(P(x)\) theo lũy thừa giảm của biến. b) Tìm bậc, hệ số cao nhất, hệ số tự do.'),
  ('\\(6x^3\\) and \\(-4x^3\\) are like terms.', '\\(6x^3\\) và \\(-4x^3\\) cùng bậc.'),
  [T(r'a) \(6x^3-4x^3=2x^3\), so \(P(x)=2x^3-5x^2+2x+1\).', r'a) \(6x^3-4x^3=2x^3\) nên \(P(x)=2x^3-5x^2+2x+1\).'),
   T(r'b) Degree 3, leading coefficient 2, constant term 1.', r'b) Bậc 3, hệ số cao nhất 2, hệ số tự do 1.')],
  T(r'\(P(x)=2x^3-5x^2+2x+1\); 3; 2; 1.', r'\(P(x)=2x^3-5x^2+2x+1\); 3; 2; 1.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Values and roots', 'Giá trị và nghiệm'),
  T(r'For \(P(x)=2x^3-5x^2+2x+1\), find \(P(1)\) and \(P(0)\). Is 1 a root? Is 0 a root?', r'Với \(P(x)=2x^3-5x^2+2x+1\), tính \(P(1)\), \(P(0)\). Số 1 có là nghiệm không? Số 0 có là nghiệm không?'),
  ('Substitute.', 'Thay số.'),
  [T(r'\(P(1)=2-5+2+1=0\), so 1 is a root.', r'\(P(1)=2-5+2+1=0\) nên 1 là một nghiệm.'),
   T(r'\(P(0)=1\ne 0\) (the constant term), so 0 is not a root.', r'\(P(0)=1\ne 0\) (bằng hệ số tự do) nên 0 không là nghiệm.')],
  T(r'\(P(1)=0\), \(P(0)=1\); 1 is a root, 0 is not.', r'\(P(1)=0\), \(P(0)=1\); 1 là nghiệm, 0 không là nghiệm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Finding roots', 'Tìm nghiệm'),
  T(r'a) Is \(x=-\dfrac{1}{8}\) a root of \(4x+\dfrac{1}{2}\)? b) Which of the numbers 1, \(-1\), 2 is a root of \(Q(x)=x^2+x-2\)? c) Find the root of \(3x-6\).', r'a) \(x=-\dfrac{1}{8}\) có là nghiệm của \(4x+\dfrac{1}{2}\) không? b) Số nào trong các số 1; \(-1\); 2 là nghiệm của \(Q(x)=x^2+x-2\)? c) Tìm nghiệm của \(3x-6\).'),
  ('A root makes the value 0.', 'Nghiệm làm giá trị bằng 0.'),
  [T(r'a) \(4\cdot\left(-\dfrac{1}{8}\right)+\dfrac{1}{2}=0\): yes.', r'a) \(4\cdot\left(-\dfrac{1}{8}\right)+\dfrac{1}{2}=0\): có.'),
   T(r'b) \(Q(1)=0\), \(Q(-1)=-2\), \(Q(2)=4\): only 1 is a root.', r'b) \(Q(1)=0\), \(Q(-1)=-2\), \(Q(2)=4\): chỉ có 1 là nghiệm.'),
   T(r'c) \(3x-6=0\Rightarrow x=2\).', r'c) \(3x-6=0\Rightarrow x=2\).')],
  T(r'Yes; 1; \(x=2\).', r'Có; 1; \(x=2\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Filling a tank', 'Bơm nước vào bể'),
  T(r'Two pumps fill a tank: 22 m³ and 16 m³ per hour. Both run for \(x\) hours; then the second runs 0.5 hour more. The tank already had 1.5 m³. Write a polynomial for the capacity of the tank; give its leading coefficient and constant term.', r'Hai máy bơm bơm nước vào bể: 22 m³ và 16 m³ mỗi giờ. Cả hai chạy \(x\) giờ; sau đó máy thứ hai chạy thêm 0,5 giờ. Trong bể có sẵn 1,5 m³. Viết đa thức biểu thị dung tích bể; tìm hệ số cao nhất và hệ số tự do.'),
  ('The second pump runs \\(x+0.5\\) hours.', 'Máy thứ hai chạy \\(x+0{,}5\\) giờ.'),
  [T(r'\(22x+16(x+0.5)+1.5=22x+16x+8+1.5=38x+9.5\).', r'\(22x+16(x+0{,}5)+1{,}5=22x+16x+8+1{,}5=38x+9{,}5\).'),
   T(r'Leading coefficient 38; constant term 9.5.', r'Hệ số cao nhất 38; hệ số tự do 9,5.')],
  T(r'\(38x+9.5\); 38; 9.5.', r'\(38x+9{,}5\); 38; 9,5.'))

_SETS = sp_g7d.BANK(sp_g7d.L25_GROUPS, start=1, seeds=(7251, 7252, 7253))
practice = LEVEL_PRACTICE(sp_g7d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Finding the degree before simplifying:</b> in \(3x^4+x^2-3x^4\) the \(x^4\) terms cancel; the degree is 2.', r'<b>Tìm bậc khi chưa thu gọn:</b> trong \(3x^4+x^2-3x^4\) các hạng tử \(x^4\) triệt tiêu; bậc là 2.'),
 (r'<b>The zero polynomial has no degree</b>; a non-zero number has degree 0.', r'<b>Đa thức không không có bậc</b>; một số khác 0 có bậc 0.'),
 (r'<b>The leading coefficient keeps its sign:</b> for \(-2x^2+4x+5\) it is \(-2\).', r'<b>Hệ số cao nhất giữ nguyên dấu:</b> với \(-2x^2+4x+5\) là \(-2\).')]
summary = [
 (r'Monomial \(ax^n\): coefficient \(a\), degree \(n\). Polynomial: a sum of monomials.', r'Đơn thức \(ax^n\): hệ số \(a\), bậc \(n\). Đa thức: tổng các đơn thức.'),
 (r'Simplify (collect like terms), arrange in descending powers; then read degree, leading coefficient, constant term.', r'Thu gọn, sắp xếp theo lũy thừa giảm; rồi đọc bậc, hệ số cao nhất, hệ số tự do.'),
 (r'\(a\) is a root of \(P(x)\) when \(P(a)=0\).', r'\(a\) là nghiệm của \(P(x)\) khi \(P(a)=0\).'),
 (r'Key English: monomial, polynomial, term, like terms, coefficient, degree, leading coefficient, constant term, root.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đơn thức một biến]], [[đa thức một biến]], [[hạng tử]], [[hệ số]], [[bậc]], [[hệ số cao nhất]], [[hệ số tự do]], [[nghiệm của đa thức]].')]
checks = [
 (r'I can find the coefficient and degree of a monomial.', r'Em tìm được hệ số và bậc của đơn thức.'),
 (r'I can simplify a polynomial and find its degree, leading coefficient and constant term.', r'Em thu gọn được đa thức và tìm được bậc, hệ số cao nhất, hệ số tự do.'),
 (r'I can evaluate a polynomial and check a root.', r'Em tính được giá trị của đa thức và kiểm tra được nghiệm.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Polynomials in One Variable', title_vi='Đa thức một biến', topic=TOPIC,
       folder='polynomials', file='polynomials-one-variable', catalog_title_vi='Đa thức một biến',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Monomials and polynomials in one variable; simplifying and arranging; degree, leading coefficient, constant term; values and roots.', level='Basic', minutes=45,
       description_vi='Bài 25 – Đơn thức, đa thức một biến; thu gọn, sắp xếp; bậc, hệ số cao nhất, hệ số tự do; giá trị và nghiệm của đa thức.',
       tags_vi=['đa thức một biến', 'nghiệm của đa thức'],
       prerequisites=['g7-polynomials-01'], tags=['polynomial', 'root'], order=250)
