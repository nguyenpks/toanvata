# -*- coding: utf-8 -*-
"""Nội dung bài g8-algfrac-03 = Toán 8 KNTT, Bài 23: Phép cộng và phép trừ phân thức đại số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 6 – Lesson 23 (tr. 91–92)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8e

LID = 'g8-algfrac-03'
CH = 'Phân thức đại số'
TOPIC = ('Algebraic Fractions', CH)
ensure_vocab([
 ('g8-add-fracs', 'add / subtract algebraic fractions', 'cộng, trừ phân thức', CH, 'To add fractions with like denominators, add the numerators.', ''),
 ('g8-like-denoms', 'like denominators', 'cùng mẫu', CH, '2/x and 5/x have like denominators.', ''),
 ('g8-unlike-denoms', 'unlike denominators', 'khác mẫu', CH, '1/x and 1/(x + 1) have unlike denominators.', ''),
 ('g8-opposite-frac', 'opposite algebraic fraction', 'phân thức đối', CH, 'The opposite of A/B is −A/B.', '\\(-\\dfrac{A}{B}\\)'),
 ('g8-simplify-expr', 'simplify an expression', 'rút gọn biểu thức', CH, 'Simplify the expression before substituting.', ''),
])
load_vocab()

from fractions import Fraction as F
assert F(15, 10 + 2) + F(15, 10 - 2) == F(300, 100 - 4)

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 22 (common denominators)', 'Bài 22 (quy đồng mẫu thức)'))
goals = [
 (r'add and subtract fractions with like denominators;', r'cộng, trừ phân thức [[cùng mẫu]];'),
 (r'add and subtract fractions with unlike denominators; use opposite fractions;', r'cộng, trừ phân thức [[khác mẫu]]; dùng [[phân thức đối]];'),
 (r'simplify expressions and solve practical problems (boat upstream and downstream).', r'[[rút gọn biểu thức]] và giải bài toán thực tế (ca nô xuôi, ngược dòng).')]
vocab = [
 (r'<b>add / subtract algebraic fractions</b>.', r'[[Cộng, trừ phân thức]].'),
 (r'<b>like denominators</b> – the same denominator; <b>unlike denominators</b> – different denominators.', r'[[Cùng mẫu]] – có cùng mẫu thức; [[khác mẫu]] – mẫu thức khác nhau.'),
 (r'<b>opposite fraction</b> of \(\dfrac{A}{B}\): \(-\dfrac{A}{B}=\dfrac{-A}{B}=\dfrac{A}{-B}\).', r'[[Phân thức đối]] của \(\dfrac{A}{B}\): \(-\dfrac{A}{B}=\dfrac{-A}{B}=\dfrac{A}{-B}\).'),
 (r'<b>simplify an expression</b> – write it as one simplest fraction.', r'[[Rút gọn biểu thức]] – viết thành một phân thức tối giản.')]
phrases = [
 (r'<b>Add the numerators and keep the common denominator.</b>', r'Cộng các tử thức và giữ nguyên mẫu thức chung.'),
 (r'<b>First bring the fractions to a common denominator.</b>', r'Trước hết quy đồng mẫu thức các phân thức.'),
 (r'<b>Put the second numerator in brackets when subtracting.</b>', r'Khi trừ, đặt tử thức thứ hai trong ngoặc.'),
 (r'<b>Subtracting a fraction is the same as adding its opposite.</b>', r'Trừ một phân thức là cộng với phân thức đối của nó.')]
review = (T(r'<b>Lesson 22.</b> Common denominator of \(\dfrac{1}{x-2}\) and \(\dfrac{1}{x+2}\): \((x-2)(x+2)=x^2-4\).', r'<b>Bài 22.</b> Mẫu thức chung của \(\dfrac{1}{x-2}\) và \(\dfrac{1}{x+2}\): \((x-2)(x+2)=x^2-4\).'))

theory = '<h3>23.1 %s</h3>' % TI('Adding fractions', 'Phép cộng')
theory += BOX('mint', ('Rules', 'Quy tắc'),
  T(r'<b>Like denominators:</b> \(\dfrac{A}{M}+\dfrac{B}{M}=\dfrac{A+B}{M}\).', r'<b>Cùng mẫu:</b> \(\dfrac{A}{M}+\dfrac{B}{M}=\dfrac{A+B}{M}\).'),
  T(r'<b>Unlike denominators:</b> bring them to a common denominator, then add the numerators. Example: \(\dfrac{1}{x}+\dfrac{1}{x+2}=\dfrac{x+2+x}{x(x+2)}=\dfrac{2x+2}{x(x+2)}\).', r'<b>Khác mẫu:</b> quy đồng mẫu thức rồi cộng các tử. Ví dụ: \(\dfrac{1}{x}+\dfrac{1}{x+2}=\dfrac{x+2+x}{x(x+2)}=\dfrac{2x+2}{x(x+2)}\).'),
  T(r'Addition is commutative and associative, as for numbers.', r'Phép cộng có tính chất giao hoán, kết hợp như phép cộng phân số.'))
theory += '<h3>23.2 %s</h3>' % TI('Subtracting fractions', 'Phép trừ')
theory += BOX('blue', ('Opposite fraction', 'Phân thức đối'),
  T(r'\(\dfrac{A}{B}+\dfrac{-A}{B}=0\); the opposite of \(\dfrac{A}{B}\) is \(-\dfrac{A}{B}=\dfrac{-A}{B}\).', r'\(\dfrac{A}{B}+\dfrac{-A}{B}=0\); phân thức đối của \(\dfrac{A}{B}\) là \(-\dfrac{A}{B}=\dfrac{-A}{B}\).'),
  T(r'\(\dfrac{A}{B}-\dfrac{C}{D}=\dfrac{A}{B}+\left(-\dfrac{C}{D}\right)\).', r'\(\dfrac{A}{B}-\dfrac{C}{D}=\dfrac{A}{B}+\left(-\dfrac{C}{D}\right)\).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'When subtracting, put the whole second numerator in brackets: \(\dfrac{x+3}{x}-\dfrac{x-3}{x}=\dfrac{(x+3)-(x-3)}{x}=\dfrac{6}{x}\).', r'Khi trừ, đặt cả tử thức thứ hai trong ngoặc: \(\dfrac{x+3}{x}-\dfrac{x-3}{x}=\dfrac{(x+3)-(x-3)}{x}=\dfrac{6}{x}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Like denominators', 'Cùng mẫu'),
  T(r'Calculate \(\dfrac{2x+1}{x+3}+\dfrac{x+8}{x+3}\).', r'Tính \(\dfrac{2x+1}{x+3}+\dfrac{x+8}{x+3}\).'),
  ('Add the numerators.', 'Cộng các tử.'),
  [T(r'\(=\dfrac{3x+9}{x+3}=\dfrac{3(x+3)}{x+3}=3\).', r'\(=\dfrac{3x+9}{x+3}=\dfrac{3(x+3)}{x+3}=3\).')],
  T(r'\(3\).', r'\(3\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Unlike denominators', 'Khác mẫu'),
  T(r'Calculate \(\dfrac{1}{x-2}-\dfrac{1}{x+2}\).', r'Tính \(\dfrac{1}{x-2}-\dfrac{1}{x+2}\).'),
  (r'Common denominator \(x^2-4\).', 'Mẫu thức chung x² − 4.'),
  [T(r'\(=\dfrac{(x+2)-(x-2)}{(x-2)(x+2)}=\dfrac{4}{x^2-4}\).', r'\(=\dfrac{(x+2)-(x-2)}{(x-2)(x+2)}=\dfrac{4}{x^2-4}\).')],
  T(r'\(\dfrac{4}{x^2-4}\).', r'\(\dfrac{4}{x^2-4}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Using the sign rule', 'Dùng quy tắc đổi dấu'),
  T(r'Calculate \(\dfrac{x}{x-5}+\dfrac{5}{5-x}\).', r'Tính \(\dfrac{x}{x-5}+\dfrac{5}{5-x}\).'),
  (r'\(5-x=-(x-5)\).', '5 − x = −(x − 5).'),
  [T(r'\(\dfrac{5}{5-x}=-\dfrac{5}{x-5}\), so the sum is \(\dfrac{x-5}{x-5}=1\).', r'\(\dfrac{5}{5-x}=-\dfrac{5}{x-5}\) nên tổng bằng \(\dfrac{x-5}{x-5}=1\).')],
  T(r'\(1\).', r'\(1\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Simplify an expression', 'Rút gọn biểu thức'),
  T(r'Simplify \(A=\dfrac{2}{x}+\dfrac{3}{x+1}-\dfrac{3}{x(x+1)}\) and find \(A\) at \(x=4\).', r'Rút gọn \(A=\dfrac{2}{x}+\dfrac{3}{x+1}-\dfrac{3}{x(x+1)}\) rồi tính \(A\) tại \(x=4\).'),
  (r'Common denominator \(x(x+1)\).', 'Mẫu thức chung x(x + 1).'),
  [T(r'\(A=\dfrac{2(x+1)+3x-3}{x(x+1)}=\dfrac{5x-1}{x(x+1)}\).', r'\(A=\dfrac{2(x+1)+3x-3}{x(x+1)}=\dfrac{5x-1}{x(x+1)}\).'),
   T(r'At \(x=4\): \(A=\dfrac{19}{20}\).', r'Tại \(x=4\): \(A=\dfrac{19}{20}\).')],
  T(r'\(A=\dfrac{5x-1}{x(x+1)}\); \(\dfrac{19}{20}\).', r'\(A=\dfrac{5x-1}{x(x+1)}\); \(\dfrac{19}{20}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Boat trip', 'Ca nô xuôi, ngược dòng'),
  T(r'A boat goes 15 km downstream and 15 km back. In still water it goes 10 km/h; the current is \(x\) km/h (\(0<x<10\)). Write the total time as one fraction and find it when \(x=2\).', r'Một ca nô đi xuôi dòng 15 km rồi ngược dòng 15 km. Vận tốc ca nô khi nước yên lặng là 10 km/h, vận tốc dòng nước là \(x\) km/h (\(0<x<10\)). Viết tổng thời gian thành một phân thức và tính khi \(x=2\).'),
  (r'Downstream speed \(10+x\), upstream \(10-x\).', 'Xuôi dòng 10 + x, ngược dòng 10 − x.'),
  [T(r'\(\dfrac{15}{10+x}+\dfrac{15}{10-x}=\dfrac{15(10-x)+15(10+x)}{100-x^2}=\dfrac{300}{100-x^2}\).', r'\(\dfrac{15}{10+x}+\dfrac{15}{10-x}=\dfrac{15(10-x)+15(10+x)}{100-x^2}=\dfrac{300}{100-x^2}\).'),
   T(r'At \(x=2\): \(\dfrac{300}{96}=3.125\) h.', r'Khi \(x=2\): \(\dfrac{300}{96}=3{,}125\) giờ.')],
  T(r'\(\dfrac{300}{100-x^2}\) h; 3.125 h.', r'\(\dfrac{300}{100-x^2}\) giờ; 3,125 giờ.'))

_SETS = sp_g8e.BANK(sp_g8e.L23_GROUPS, start=1, seeds=(8231, 8232, 8233))
practice = LEVEL_PRACTICE(sp_g8e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Adding denominators.</b> \(\dfrac{1}{x}+\dfrac{1}{y}\ne\dfrac{2}{x+y}\).', r'<b>Cộng cả mẫu.</b> \(\dfrac{1}{x}+\dfrac{1}{y}\ne\dfrac{2}{x+y}\).'),
 (r'<b>Missing brackets.</b> \(\dfrac{A}{M}-\dfrac{B+C}{M}=\dfrac{A-B-C}{M}\).', r'<b>Quên ngoặc.</b> \(\dfrac{A}{M}-\dfrac{B+C}{M}=\dfrac{A-B-C}{M}\).'),
 (r'<b>Not simplifying the result.</b> \(\dfrac{3x+9}{x+3}=3\).', r'<b>Không rút gọn kết quả.</b> \(\dfrac{3x+9}{x+3}=3\).'),
 (r'<b>Forgetting the additional factor in the numerator.</b> Multiply the numerator too.', r'<b>Quên nhân tử phụ ở tử.</b> Phải nhân cả tử thức.')]
summary = [
 (r'\(\dfrac{A}{M}\pm\dfrac{B}{M}=\dfrac{A\pm B}{M}\).', r'\(\dfrac{A}{M}\pm\dfrac{B}{M}=\dfrac{A\pm B}{M}\).'),
 (r'Unlike denominators: common denominator first.', r'Khác mẫu: quy đồng trước.'),
 (r'\(\dfrac{A}{B}-\dfrac{C}{D}=\dfrac{A}{B}+\left(-\dfrac{C}{D}\right)\); simplify the answer.', r'\(\dfrac{A}{B}-\dfrac{C}{D}=\dfrac{A}{B}+\left(-\dfrac{C}{D}\right)\); rút gọn kết quả.'),
 (r'Key English: add, subtract, like / unlike denominators, opposite fraction, simplify an expression.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[cộng, trừ phân thức]], [[cùng mẫu]], [[khác mẫu]], [[phân thức đối]], [[rút gọn biểu thức]].')]
checks = [
 (r'I can add and subtract fractions with like denominators.', r'Em cộng, trừ được phân thức cùng mẫu.'),
 (r'I can add and subtract fractions with unlike denominators.', r'Em cộng, trừ được phân thức khác mẫu.'),
 (r'I can simplify expressions and use them in word problems.', r'Em rút gọn được biểu thức và dùng trong bài toán thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Addition and Subtraction of Algebraic Fractions', title_vi='Phép cộng và phép trừ phân thức đại số', topic=TOPIC,
       folder='algebraic-fractions', file='adding-subtracting', catalog_title_vi='Phép cộng và phép trừ phân thức đại số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Adding and subtracting algebraic fractions; opposite fractions.', level='Intermediate', minutes=45,
       description_vi='Bài 23 – Cộng, trừ phân thức cùng mẫu, khác mẫu; phân thức đối; rút gọn biểu thức.',
       tags_vi=['cộng phân thức', 'trừ phân thức'],
       prerequisites=['g8-algfrac-02'], tags=['add fractions', 'subtract fractions'], order=230)
