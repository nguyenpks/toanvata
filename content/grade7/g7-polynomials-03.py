# -*- coding: utf-8 -*-
"""Nội dung bài g7-polynomials-03 = Toán 7 KNTT, Bài 26: Phép cộng và phép trừ đa thức một biến – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 7 – Lesson 26 (tr. 92–95)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7d
from sp_g7d import add, sub, pd
from fractions import Fraction as F

LID = 'g7-polynomials-03'
CH = 'Biểu thức đại số và đa thức một biến'
TOPIC = ('Algebraic Expressions and Polynomials in One Variable', CH)
ensure_vocab([
 ('g7-remove-brackets', 'remove the brackets', 'bỏ dấu ngoặc', CH, 'Remove the brackets, then group the like terms.', ''),
 ('g7-columns', 'set out in columns', 'đặt tính theo cột', CH, 'Set out the subtraction in columns, lining up like terms.', ''),
 ('g7-missing-term', 'missing term', 'hạng tử khuyết', CH, 'Leave a gap for the missing term.', ''),
])
load_vocab()
P = {4: F(1), 3: F(3), 2: F(-5), 1: F(7)}; Q = {3: F(-1), 2: F(4), 1: F(-2), 0: F(1)}
assert pd(add(P, Q)) == 'x^{4}+2x^{3}-x^{2}+5x+1' and pd(sub(P, Q)) == 'x^{4}+4x^{3}-9x^{2}+9x-1'
A = {2: F(1), 1: F(-3), 0: F(2)}; B = {3: F(4), 2: F(-1), 1: F(1), 0: F(-1)}
assert pd(add(A, B)) == '4x^{3}-2x+1' and pd(sub({3: F(-1), 1: F(-5), 0: F(2)}, {1: F(3), 0: F(8)})) == '-x^{3}-8x-6'
assert pd(sub(sub({2: F(5), 1: F(2), 0: F(9)}, {2: F(2), 1: F(-1), 0: F(3)}), {2: F(1), 1: F(2)})) == '2x^{2}+x+6'
COL = (r'\[\begin{array}{rrrrrr}P= & x^4 & +3x^3 & -5x^2 & +7x & \\ Q= & & -x^3 & +4x^2 & -2x & +1\\ \hline P-Q= & x^4 & +4x^3 & -9x^2 & +9x & -1\end{array}\]')

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 25', 'Bài 25'))
goals = [
 (r'add and subtract polynomials in one variable by removing brackets and grouping like terms;', r'cộng, trừ đa thức một biến bằng cách [[bỏ dấu ngoặc]] và nhóm [[các hạng tử đồng dạng]];'),
 (r'set out an addition or subtraction in columns;', r'[[đặt tính theo cột]] để cộng, trừ đa thức;'),
 (r'find an unknown polynomial and solve real problems (cost, perimeter).', r'tìm đa thức chưa biết và giải bài toán thực tế (tiền hàng, chu vi).')]
vocab = [
 (r'<b>sum</b> \(P+Q\), <b>difference</b> \(P-Q\).', r'Tổng \(P+Q\), [[hiệu]] \(P-Q\).'),
 (r'<b>remove the brackets</b>; <b>group the like terms</b>.', r'[[Bỏ dấu ngoặc]]; nhóm [[các hạng tử đồng dạng]].'),
 (r'<b>set out in columns</b>; leave a gap for a <b>missing term</b>.', r'[[Đặt tính theo cột]]; để trống chỗ [[hạng tử khuyết]].')]
phrases = [
 (r'<b>The brackets follow a minus sign, so every sign changes.</b>', r'Trước ngoặc là dấu trừ nên mọi hạng tử trong ngoặc đổi dấu.'),
 (r'<b>We line up the like terms in the same column.</b>', r'Ta đặt các hạng tử cùng bậc thẳng cột.'),
 (r'<b>Check: adding the answer to \(Q\) gives back \(P\).</b>', r'Thử lại: cộng kết quả với \(Q\) được lại \(P\).')]
review = T(r'<b>Lesson 25.</b> Like terms, simplifying and arranging polynomials.', r'<b>Bài 25.</b> Hạng tử cùng bậc, thu gọn và sắp xếp đa thức.')

theory = '<h3>26.1 %s</h3>' % TI('Adding polynomials', 'Cộng hai đa thức')
theory += BOX('blue', ('Method 1: remove the brackets', 'Cách 1: bỏ dấu ngoặc'),
  T(r'Write \(P+Q\) with brackets, remove the brackets (no sign changes after a plus sign), group the like terms and collect them.', r'Viết \(P+Q\) có dấu ngoặc, bỏ dấu ngoặc (trước ngoặc là dấu cộng thì giữ nguyên dấu), nhóm các hạng tử cùng bậc rồi thu gọn.'),
  T(r'\(P=x^4+3x^3-5x^2+7x\), \(Q=-x^3+4x^2-2x+1\): \(P+Q=x^4+(3x^3-x^3)+(-5x^2+4x^2)+(7x-2x)+1=x^4+2x^3-x^2+5x+1\).', r'\(P=x^4+3x^3-5x^2+7x\), \(Q=-x^3+4x^2-2x+1\): \(P+Q=x^4+(3x^3-x^3)+(-5x^2+4x^2)+(7x-2x)+1=x^4+2x^3-x^2+5x+1\).'))
theory += '<h3>26.2 %s</h3>' % TI('Subtracting polynomials', 'Trừ hai đa thức')
theory += BOX('mint', ('Method 2: in columns', 'Cách 2: đặt tính theo cột'),
  T(r'A minus sign before brackets changes the sign of <b>every</b> term inside: \(P-Q=P+(-Q)\).', r'Dấu trừ trước ngoặc làm đổi dấu <b>mọi</b> hạng tử trong ngoặc: \(P-Q=P+(-Q)\).'),
  T(r'Arrange both polynomials in descending powers, write \(Q\) under \(P\) with like terms in the same column (leave a gap for a missing term), then subtract column by column:', r'Sắp xếp hai đa thức theo lũy thừa giảm, viết \(Q\) dưới \(P\) sao cho các hạng tử cùng bậc thẳng cột (để trống chỗ hạng tử khuyết), rồi trừ theo từng cột:') + COL,
  T(r'Check: \((P-Q)+Q=P\).', r'Thử lại: \((P-Q)+Q=P\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('A sum', 'Tính tổng'),
  T(r'Find the sum of \(x^2-3x+2\) and \(4x^3-x^2+x-1\).', r'Tính tổng của \(x^2-3x+2\) và \(4x^3-x^2+x-1\).'),
  ('Group like terms.', 'Nhóm các hạng tử cùng bậc.'),
  [T(r'\(4x^3+(x^2-x^2)+(-3x+x)+(2-1)=4x^3-2x+1\).', r'\(4x^3+(x^2-x^2)+(-3x+x)+(2-1)=4x^3-2x+1\).')],
  T(r'\(4x^3-2x+1\).', r'\(4x^3-2x+1\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('A difference', 'Tính hiệu'),
  T(r'Find \((-x^3-5x+2)-(3x+8)\).', r'Tính \((-x^3-5x+2)-(3x+8)\).'),
  ('Change the signs of \\(3x+8\\).', 'Đổi dấu các hạng tử của \\(3x+8\\).'),
  [T(r'\(-x^3-5x+2-3x-8=-x^3-8x-6\).', r'\(-x^3-5x+2-3x-8=-x^3-8x-6\).')],
  T(r'\(-x^3-8x-6\).', r'\(-x^3-8x-6\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('In columns', 'Đặt tính theo cột'),
  T(r'Let \(P=x^4+3x^3-5x^2+7x\) and \(Q=-x^3+4x^2-2x+1\). Find \(P-Q\) in columns.', r'Cho \(P=x^4+3x^3-5x^2+7x\) và \(Q=-x^3+4x^2-2x+1\). Tính \(P-Q\) bằng cách đặt tính theo cột.'),
  ('\\(P\\) has no constant term: leave a gap.', '\\(P\\) khuyết hạng tử tự do: để trống.'),
  [COL, T(r'Check: \((x^4+4x^3-9x^2+9x-1)+Q=P\).', r'Thử lại: \((x^4+4x^3-9x^2+9x-1)+Q=P\).')],
  T(r'\(x^4+4x^3-9x^2+9x-1\).', r'\(x^4+4x^3-9x^2+9x-1\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Find the polynomial', 'Tìm đa thức'),
  T(r'Find \(Q(x)\) such that \(Q(x)+(2x^2-x+3)=5x^2+2x+9\).', r'Tìm đa thức \(Q(x)\) biết \(Q(x)+(2x^2-x+3)=5x^2+2x+9\).'),
  ('\\(Q\\) = sum − the known term.', '\\(Q\\) = tổng − số hạng đã biết.'),
  [T(r'\(Q(x)=(5x^2+2x+9)-(2x^2-x+3)=3x^2+3x+6\).', r'\(Q(x)=(5x^2+2x+9)-(2x^2-x+3)=3x^2+3x+6\).')],
  T(r'\(Q(x)=3x^2+3x+6\).', r'\(Q(x)=3x^2+3x+6\).'))
assert pd(sub({2: F(5), 1: F(2), 0: F(9)}, {2: F(2), 1: F(-1), 0: F(3)})) == '3x^{2}+3x+6'
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Buying books', 'Mua sách'),
  T(r'Nam buys \(x\) science books (21.5 thousand VND each), \(x+8\) reference books (12.5 thousand VND each) and \(x+5\) comic books (15 thousand VND each). Write a polynomial for the total cost and give its degree.', r'Nam mua \(x\) quyển sách khoa học (21,5 nghìn đồng/quyển), \(x+8\) quyển sách tham khảo (12,5 nghìn đồng/quyển) và \(x+5\) quyển truyện tranh (15 nghìn đồng/quyển). Viết đa thức biểu thị tổng số tiền và cho biết bậc của nó.'),
  ('Add the three costs.', 'Cộng ba khoản tiền.'),
  [T(r'\(21.5x+12.5(x+8)+15(x+5)=21.5x+12.5x+100+15x+75=49x+175\).', r'\(21{,}5x+12{,}5(x+8)+15(x+5)=21{,}5x+12{,}5x+100+15x+75=49x+175\).'),
   T(r'Degree 1.', r'Bậc 1.')],
  T(r'\(49x+175\) (thousand VND); degree 1.', r'\(49x+175\) (nghìn đồng); bậc 1.'))
assert 21.5 + 12.5 + 15 == 49 and 12.5 * 8 + 15 * 5 == 175

_SETS = sp_g7d.BANK(sp_g7d.L26_GROUPS, start=1, seeds=(7261, 7262, 7263))
practice = LEVEL_PRACTICE(sp_g7d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Changing only the first sign</b> after a minus: \(-(3x+8)=-3x-8\), not \(-3x+8\).', r'<b>Chỉ đổi dấu hạng tử đầu</b> sau dấu trừ: \(-(3x+8)=-3x-8\), không phải \(-3x+8\).'),
 (r'<b>Adding unlike terms:</b> \(3x^2+2x\) cannot be written \(5x^3\).', r'<b>Cộng các hạng tử khác bậc:</b> \(3x^2+2x\) không thể viết thành \(5x^3\).'),
 (r'<b>Misaligned columns</b> when a term is missing – always leave a gap.', r'<b>Đặt lệch cột</b> khi có hạng tử khuyết – luôn để trống chỗ đó.')]
summary = [
 (r'\(P+Q\): remove brackets, group and collect like terms.', r'\(P+Q\): bỏ ngoặc, nhóm và thu gọn các hạng tử cùng bậc.'),
 (r'\(P-Q\): change the sign of every term of \(Q\), then add.', r'\(P-Q\): đổi dấu mọi hạng tử của \(Q\) rồi cộng.'),
 (r'In columns: like terms in the same column, gaps for missing terms. Check with \((P-Q)+Q=P\).', r'Đặt tính theo cột: hạng tử cùng bậc thẳng cột, để trống hạng tử khuyết. Thử lại \((P-Q)+Q=P\).'),
 (r'Key English: sum, difference, remove the brackets, like terms, set out in columns, missing term.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hiệu]], [[bỏ dấu ngoặc]], [[các hạng tử đồng dạng]], [[đặt tính theo cột]], [[hạng tử khuyết]].')]
checks = [
 (r'I can add two polynomials.', r'Em cộng được hai đa thức.'),
 (r'I can subtract polynomials, also in columns.', r'Em trừ được hai đa thức, kể cả đặt tính theo cột.'),
 (r'I can find an unknown polynomial.', r'Em tìm được đa thức chưa biết.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Adding and Subtracting Polynomials', title_vi='Phép cộng và phép trừ đa thức một biến', topic=TOPIC,
       folder='polynomials', file='add-subtract', catalog_title_vi='Phép cộng và phép trừ đa thức một biến',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Adding and subtracting polynomials in one variable: removing brackets, setting out in columns, finding an unknown polynomial.', level='Basic', minutes=45,
       description_vi='Bài 26 – Cộng, trừ đa thức một biến: bỏ ngoặc, đặt tính theo cột; tìm đa thức chưa biết.',
       tags_vi=['cộng đa thức', 'trừ đa thức'],
       prerequisites=['g7-polynomials-02'], tags=['add polynomials', 'subtract polynomials'], order=260)
