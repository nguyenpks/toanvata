# -*- coding: utf-8 -*-
"""Nội dung bài g8-algfrac-01 = Toán 8 KNTT, Bài 21: Phân thức đại số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 6 – Lesson 21 (tr. 85–87)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8e

LID = 'g8-algfrac-01'
CH = 'Phân thức đại số'
TOPIC = ('Algebraic Fractions', CH)
ensure_vocab([
 ('g8-algfrac', 'algebraic fraction', 'phân thức đại số', CH, '(x + 1)/(x − 2) is an algebraic fraction.', '\\(\\dfrac{A}{B}\\)'),
 ('g8-numerator-alg', 'numerator (of an algebraic fraction)', 'tử thức', CH, 'In (x + 1)/(x − 2), the numerator is x + 1.', ''),
 ('g8-defined', 'defined (fraction)', 'xác định (phân thức)', CH, 'The fraction is defined when its denominator is not 0.', ''),
 ('g8-condition-def', 'condition for the fraction to be defined', 'điều kiện xác định', CH, 'The condition for 1/(x − 2) to be defined is x ≠ 2.', '\\(x\\ne 2\\)'),
 ('g8-equal-fracs', 'equal algebraic fractions', 'hai phân thức bằng nhau', CH, 'A/B = C/D if A·D = B·C.', '\\(AD=BC\\)'),
 ('g8-substitute', 'substitute', 'thay (giá trị) vào', CH, 'Substitute x = 3 into the fraction.', ''),
])
load_vocab()

from fractions import Fraction as F
assert F(2 * 3 + 1, 3 - 1) == F(7, 2) and 36 / 12 == 3

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('polynomials (Lessons 1–5); fractions (grade 6–7)', 'đa thức (Bài 1–5); phân số (lớp 6, 7)'))
goals = [
 (r'recognize an algebraic fraction, its numerator and denominator;', r'nhận biết [[phân thức đại số]], [[tử thức]] và [[mẫu thức]];'),
 (r'write the condition for a fraction to be defined and find its value;', r'viết được [[điều kiện xác định]] và tính được giá trị của phân thức;'),
 (r'check whether two algebraic fractions are equal; use fractions to describe real situations.', r'kiểm tra được [[hai phân thức bằng nhau]]; dùng phân thức mô tả tình huống thực tế.')]
vocab = [
 (r'<b>algebraic fraction</b> – an expression \(\dfrac{A}{B}\) where \(A, B\) are polynomials and \(B\) is not the zero polynomial.', r'[[Phân thức đại số]] – biểu thức \(\dfrac{A}{B}\), \(A, B\) là đa thức, \(B\) khác đa thức 0.'),
 (r'<b>numerator</b> \(A\), <b>denominator</b> \(B\).', r'[[Tử thức]] \(A\), [[mẫu thức]] \(B\).'),
 (r'<b>defined</b> – the fraction has a value when \(B\ne 0\).', r'[[Xác định|xác định (phân thức)]] – phân thức có giá trị khi \(B\ne 0\).'),
 (r'<b>equal fractions</b> – \(\dfrac{A}{B}=\dfrac{C}{D}\) if \(A\cdot D=B\cdot C\).', r'[[Hai phân thức bằng nhau]] – \(\dfrac{A}{B}=\dfrac{C}{D}\) nếu \(A\cdot D=B\cdot C\).'),
 (r'<b>substitute</b> – replace the variable by a number.', r'[[Thay (giá trị) vào|thay (giá trị) vào]] – thay biến bởi một số.')]
phrases = [
 (r'<b>Identify the numerator and the denominator.</b>', r'Chỉ ra tử thức và mẫu thức.'),
 (r'<b>Find the condition for the fraction to be defined.</b>', r'Tìm điều kiện xác định của phân thức.'),
 (r'<b>Substitute \(x=3\) into the fraction.</b>', r'Thay \(x=3\) vào phân thức.'),
 (r'<b>The two fractions are equal because their cross products are equal.</b>', r'Hai phân thức bằng nhau vì các tích chéo bằng nhau.'),
 (r'<b>\(\dfrac{x+1}{x-2}\)</b> is read “\(x\) plus one over \(x\) minus two”.', r'Cách đọc: \(\dfrac{x+1}{x-2}\) – “\(x\) cộng một trên \(x\) trừ hai”.')]
review = (T(r'<b>Fractions.</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) when \(ad=bc\) (\(b, d\ne 0\)).', r'<b>Phân số.</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) khi \(ad=bc\) (\(b, d\ne 0\)).'))

theory = '<h3>21.1 %s</h3>' % TI('Algebraic fractions', 'Phân thức đại số')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'An <b>algebraic fraction</b> is an expression \(\dfrac{A}{B}\), where \(A\) and \(B\) are polynomials and \(B\) is not the zero polynomial. \(A\) is the numerator, \(B\) the denominator.', r'<b>Phân thức đại số</b> là biểu thức dạng \(\dfrac{A}{B}\), trong đó \(A, B\) là những đa thức và \(B\) khác đa thức 0. \(A\) là tử thức, \(B\) là mẫu thức.'),
  T(r'Every polynomial is an algebraic fraction with denominator 1: \(2x+1=\dfrac{2x+1}{1}\).', r'Mỗi đa thức cũng là một phân thức có mẫu bằng 1: \(2x+1=\dfrac{2x+1}{1}\).'))
theory += BOX('mint', ('Condition and value', 'Điều kiện xác định và giá trị'),
  T(r'The fraction \(\dfrac{A}{B}\) is <b>defined</b> when \(B\ne 0\). To find its value, substitute the value of the variable (it must satisfy the condition).', r'Phân thức \(\dfrac{A}{B}\) <b>xác định</b> khi \(B\ne 0\). Muốn tính giá trị, thay giá trị của biến (thỏa mãn điều kiện xác định) vào phân thức.'),
  T(r'Example: \(\dfrac{2x+1}{x-1}\) is defined when \(x\ne 1\); at \(x=3\) its value is \(\dfrac{7}{2}\).', r'Ví dụ: \(\dfrac{2x+1}{x-1}\) xác định khi \(x\ne 1\); tại \(x=3\) giá trị là \(\dfrac{7}{2}\).'))
theory += BOX('blue', ('Equal fractions', 'Hai phân thức bằng nhau'),
  T(r'\(\dfrac{A}{B}=\dfrac{C}{D}\) if \(A\cdot D=B\cdot C\).', r'\(\dfrac{A}{B}=\dfrac{C}{D}\) nếu \(A\cdot D=B\cdot C\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Numerator and denominator', 'Tử thức và mẫu thức'),
  T(r'Which expressions are algebraic fractions? Name their numerators and denominators: \(\dfrac{x+1}{x-2}\), \(\dfrac{3}{x}\), \(2x+5\).', r'Biểu thức nào là phân thức? Chỉ ra tử thức, mẫu thức: \(\dfrac{x+1}{x-2}\), \(\dfrac{3}{x}\), \(2x+5\).'),
  ('A polynomial is also a fraction.', 'Đa thức cũng là phân thức.'),
  [T(r'All three are algebraic fractions.', r'Cả ba đều là phân thức.'),
   T(r'Numerators: \(x+1\), \(3\), \(2x+5\); denominators: \(x-2\), \(x\), \(1\).', r'Tử thức: \(x+1\), \(3\), \(2x+5\); mẫu thức: \(x-2\), \(x\), \(1\).')],
  T(r'All are fractions.', r'Cả ba đều là phân thức.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Condition and value', 'Điều kiện và giá trị'),
  T(r'Find the condition for \(\dfrac{2x+1}{x-1}\) to be defined and its value at \(x=3\) and at \(x=-2\).', r'Tìm điều kiện xác định của \(\dfrac{2x+1}{x-1}\) và tính giá trị tại \(x=3\), \(x=-2\).'),
  (r'The denominator must not be 0.', r'Mẫu thức phải khác 0.'),
  [T(r'\(x-1\ne 0\Leftrightarrow x\ne 1\).', r'\(x-1\ne 0\Leftrightarrow x\ne 1\).'),
   T(r'At \(x=3\): \(\dfrac{7}{2}\); at \(x=-2\): \(\dfrac{-3}{-3}=1\).', r'Tại \(x=3\): \(\dfrac{7}{2}\); tại \(x=-2\): \(\dfrac{-3}{-3}=1\).')],
  T(r'\(x\ne 1\); \(\dfrac{7}{2}\) and \(1\).', r'\(x\ne 1\); \(\dfrac{7}{2}\) và \(1\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Two denominators', 'Mẫu là tích'),
  T(r'Find the condition for \(\dfrac{5}{x(x+4)}\) to be defined.', r'Tìm điều kiện xác định của phân thức \(\dfrac{5}{x(x+4)}\).'),
  ('A product is 0 when a factor is 0.', 'Tích bằng 0 khi một thừa số bằng 0.'),
  [T(r'\(x(x+4)\ne 0\Leftrightarrow x\ne 0\) and \(x+4\ne 0\).', r'\(x(x+4)\ne 0\Leftrightarrow x\ne 0\) và \(x+4\ne 0\).')],
  T(r'\(x\ne 0\) and \(x\ne -4\).', r'\(x\ne 0\) và \(x\ne -4\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Equal fractions', 'Hai phân thức bằng nhau'),
  T(r'Show that \(\dfrac{x-3}{x^2-9}=\dfrac{1}{x+3}\) (for \(x\ne\pm 3\)).', r'Chứng tỏ \(\dfrac{x-3}{x^2-9}=\dfrac{1}{x+3}\) (với \(x\ne\pm 3\)).'),
  ('Compare cross products.', 'So sánh các tích chéo.'),
  [T(r'\((x-3)(x+3)=x^2-9\) and \((x^2-9)\cdot 1=x^2-9\).', r'\((x-3)(x+3)=x^2-9\) và \((x^2-9)\cdot 1=x^2-9\).'),
   T(r'The cross products are equal, so the fractions are equal.', r'Các tích chéo bằng nhau nên hai phân thức bằng nhau.')],
  T(r'The fractions are equal.', r'Hai phân thức bằng nhau.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Travel time', 'Thời gian đi đường'),
  T(r'A cyclist travels 36 km at \(x\) km/h. Write the time as an algebraic fraction. How long does the trip take at 12 km/h?', r'Một người đi xe đạp quãng đường 36 km với vận tốc \(x\) km/h. Viết thời gian đi dưới dạng phân thức. Nếu đi với vận tốc 12 km/h thì mất bao lâu?'),
  ('time = distance ÷ speed', 'thời gian = quãng đường : vận tốc'),
  [T(r'Time: \(\dfrac{36}{x}\) hours (\(x>0\)).', r'Thời gian: \(\dfrac{36}{x}\) giờ (\(x>0\)).'),
   T(r'At \(x=12\): \(\dfrac{36}{12}=3\) hours.', r'Khi \(x=12\): \(\dfrac{36}{12}=3\) giờ.')],
  T(r'\(\dfrac{36}{x}\) h; 3 hours.', r'\(\dfrac{36}{x}\) giờ; 3 giờ.'))

_SETS = sp_g8e.BANK(sp_g8e.L21_GROUPS, start=1, seeds=(8211, 8212, 8213))
practice = LEVEL_PRACTICE(sp_g8e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting a factor.</b> \(\dfrac{5}{x(x+4)}\) needs \(x\ne 0\) <i>and</i> \(x\ne -4\).', r'<b>Bỏ sót thừa số.</b> \(\dfrac{5}{x(x+4)}\) cần \(x\ne 0\) <i>và</i> \(x\ne -4\).'),
 (r'<b>Wrong sign.</b> \(2x+6\ne 0\Leftrightarrow x\ne -3\), not \(x\ne 3\).', r'<b>Sai dấu.</b> \(2x+6\ne 0\Leftrightarrow x\ne -3\), không phải \(x\ne 3\).'),
 (r'<b>Substituting a forbidden value.</b> The fraction has no value where the denominator is 0.', r'<b>Thay giá trị không thỏa mãn điều kiện.</b> Phân thức không có giá trị khi mẫu bằng 0.'),
 (r'<b>Adding the same number to both parts.</b> \(\dfrac{x+1}{x+2}\ne\dfrac{x}{x+1}\); only multiplying by the same polynomial keeps the fraction equal.', r'<b>Cộng cùng một số vào tử và mẫu.</b> \(\dfrac{x+1}{x+2}\ne\dfrac{x}{x+1}\); chỉ nhân với cùng một đa thức mới được phân thức bằng nó.')]
summary = [
 (r'\(\dfrac{A}{B}\): \(A, B\) polynomials, \(B\) not the zero polynomial.', r'\(\dfrac{A}{B}\): \(A, B\) là đa thức, \(B\) khác đa thức 0.'),
 (r'Defined when \(B\ne 0\); substitute allowed values to find the value.', r'Xác định khi \(B\ne 0\); thay giá trị thỏa mãn điều kiện để tính giá trị.'),
 (r'\(\dfrac{A}{B}=\dfrac{C}{D}\Leftrightarrow AD=BC\).', r'\(\dfrac{A}{B}=\dfrac{C}{D}\Leftrightarrow AD=BC\).'),
 (r'Key English: algebraic fraction, numerator, denominator, defined, condition, equal fractions, substitute.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[phân thức đại số]], [[tử thức]], [[mẫu thức]], [[điều kiện xác định]], [[hai phân thức bằng nhau]], [[thay (giá trị) vào]].')]
checks = [
 (r'I can name the numerator and denominator of a fraction.', r'Em chỉ ra được tử thức, mẫu thức của phân thức.'),
 (r'I can find the condition and the value of a fraction.', r'Em tìm được điều kiện xác định và giá trị của phân thức.'),
 (r'I can check whether two fractions are equal.', r'Em kiểm tra được hai phân thức có bằng nhau không.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Algebraic Fractions', title_vi='Phân thức đại số', topic=TOPIC,
       folder='algebraic-fractions', file='algebraic-fractions', catalog_title_vi='Phân thức đại số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Algebraic fractions, conditions, values and equal fractions.', level='Basic', minutes=45,
       description_vi='Bài 21 – Phân thức đại số: tử thức, mẫu thức, điều kiện xác định, giá trị, hai phân thức bằng nhau.',
       tags_vi=['phân thức đại số', 'điều kiện xác định'],
       prerequisites=['g8-polynomials-05'], tags=['algebraic fraction', 'numerator', 'denominator'], order=210)
