# -*- coding: utf-8 -*-
"""Nội dung bài g8-lineq-01 = Toán 8 KNTT, Bài 25: Phương trình bậc nhất một ẩn – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 7 – Lesson 25 (tr. 98–99); Part 3 "Linear Equations in One Variable" (tr. 172)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8f

LID = 'g8-lineq-01'
CH = 'Phương trình bậc nhất và hàm số bậc nhất'
TOPIC = ('Linear Equations and Linear Functions', CH)
ensure_vocab([
 ('g8-equation', 'equation', 'phương trình (lớp 8)', CH, '2x + 3 = 7 is an equation in x.', ''),
 ('g8-lin-eq', 'linear equation in one variable', 'phương trình bậc nhất một ẩn', CH, '3x − 6 = 0 is a linear equation in one variable.', '\\(ax+b=0\\ (a\\ne 0)\\)'),
 ('g8-solution-eq', 'solution (of an equation)', 'nghiệm (của phương trình)', CH, 'x = 2 is a solution of 3x − 6 = 0.', ''),
 ('g8-solve', 'solve (an equation)', 'giải (phương trình)', CH, 'Solve the equation 2x + 5 = 11.', ''),
 ('g8-transpose', 'transpose (move a term to the other side)', 'chuyển vế', CH, 'Transpose 5 to the right side and change its sign.', ''),
 ('g8-mult-rule', 'multiplication rule (for equations)', 'quy tắc nhân (với một số)', CH, 'Multiply both sides by the same nonzero number.', ''),
])
load_vocab()

x = 6; assert (x + 3) / 3 - (x - 2) / 4 == 2      # Ví dụ 4
assert 3 * 27 + 3 == 84                             # Ví dụ 5

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('expressions (grade 7); polynomials (Chapter I)', 'biểu thức (lớp 7); đa thức (Chương I)'))
goals = [
 (r'recognize a linear equation in one variable \(ax+b=0\) (\(a\ne 0\)) and its solution \(x=-\dfrac{b}{a}\);', r'nhận biết [[phương trình bậc nhất một ẩn]] \(ax+b=0\) (\(a\ne 0\)) và [[nghiệm|nghiệm (của phương trình)]] \(x=-\dfrac{b}{a}\);'),
 (r'use the rules for transposing and multiplying;', r'dùng [[quy tắc chuyển vế|chuyển vế]] và [[quy tắc nhân|quy tắc nhân (với một số)]];'),
 (r'solve equations that reduce to \(ax+b=0\) and use them in real situations.', r'giải phương trình đưa được về dạng \(ax+b=0\) và vận dụng vào thực tế.')]
vocab = [
 (r'<b>equation</b> – an equality \(A(x)=B(x)\) with an unknown \(x\).', r'[[Phương trình|phương trình (lớp 8)]] – đẳng thức \(A(x)=B(x)\) chứa ẩn \(x\).'),
 (r'<b>linear equation in one variable</b> – \(ax+b=0\), \(a\ne 0\).', r'[[Phương trình bậc nhất một ẩn]] – \(ax+b=0\), \(a\ne 0\).'),
 (r'<b>solution</b> – a value of \(x\) that makes both sides equal; <b>solve</b> – find all solutions.', r'[[Nghiệm|nghiệm (của phương trình)]] – giá trị của ẩn làm hai vế bằng nhau; [[giải|giải (phương trình)]] – tìm tất cả các nghiệm.'),
 (r'<b>transpose</b> – move a term to the other side and change its sign.', r'[[Chuyển vế]] – chuyển một hạng tử sang vế kia và đổi dấu.'),
 (r'<b>multiplication rule</b> – multiply (divide) both sides by the same nonzero number.', r'[[Quy tắc nhân|quy tắc nhân (với một số)]] – nhân (chia) hai vế với cùng một số khác 0.')]
phrases = [
 (r'<b>Is \(x=2\) a solution of the equation?</b>', r'\(x=2\) có là nghiệm của phương trình không?'),
 (r'<b>Move \(5\) to the right-hand side and change its sign.</b>', r'Chuyển \(5\) sang vế phải và đổi dấu.'),
 (r'<b>Divide both sides by \(3\).</b>', r'Chia hai vế cho \(3\).'),
 (r'<b>The equation has the unique solution \(x=4\).</b>', r'Phương trình có nghiệm duy nhất \(x=4\).'),
 (r'<b>Expand the brackets and collect like terms.</b>', r'Bỏ ngoặc và thu gọn các hạng tử đồng dạng.')]
review = (T(r'<b>Grade 7.</b> If \(x+5=12\) then \(x=12-5=7\); if \(3x=12\) then \(x=4\).', r'<b>Lớp 7.</b> Nếu \(x+5=12\) thì \(x=12-5=7\); nếu \(3x=12\) thì \(x=4\).'))

theory = '<h3>25.1 %s</h3>' % TI('Linear equations in one variable', 'Phương trình bậc nhất một ẩn')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'An equation \(ax+b=0\), where \(a, b\) are given numbers and \(a\ne 0\), is a <b>linear equation in one variable</b> \(x\).', r'Phương trình dạng \(ax+b=0\), với \(a, b\) là hai số đã cho và \(a\ne 0\), gọi là <b>phương trình bậc nhất một ẩn</b> \(x\).'),
  T(r'A number \(x_0\) is a <b>solution</b> if both sides are equal when \(x=x_0\).', r'Số \(x_0\) là <b>nghiệm</b> nếu hai vế có giá trị bằng nhau khi \(x=x_0\).'))
theory += BOX('mint', ('Two rules', 'Hai quy tắc biến đổi'),
  T(r'<b>Transposing:</b> a term may be moved to the other side if its sign is changed.', r'<b>Quy tắc chuyển vế:</b> chuyển một hạng tử từ vế này sang vế kia thì đổi dấu hạng tử đó.'),
  T(r'<b>Multiplying:</b> both sides may be multiplied (or divided) by the same nonzero number.', r'<b>Quy tắc nhân:</b> có thể nhân (hoặc chia) cả hai vế với cùng một số khác 0.'),
  T(r'So \(ax+b=0\Leftrightarrow ax=-b\Leftrightarrow x=-\dfrac{b}{a}\): a linear equation has exactly one solution.', r'Do đó \(ax+b=0\Leftrightarrow ax=-b\Leftrightarrow x=-\dfrac{b}{a}\): phương trình bậc nhất luôn có nghiệm duy nhất.'))
theory += BOX('yellow', ('Equations that reduce to \\(ax+b=0\\)', 'Phương trình đưa được về dạng \\(ax+b=0\\)'),
  T(r'Expand brackets, clear denominators (multiply by a common denominator), move the terms with \(x\) to one side, collect like terms, then solve.', r'Bỏ ngoặc, quy đồng rồi khử mẫu, chuyển các hạng tử chứa ẩn sang một vế, thu gọn rồi giải.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Recognizing', 'Nhận biết phương trình bậc nhất'),
  T(r'Which are linear equations in one variable? \(2x-3=0\); \(x^2+1=0\); \(0x+5=0\); \(3-\dfrac{1}{2}t=0\).', r'Phương trình nào là phương trình bậc nhất một ẩn? \(2x-3=0\); \(x^2+1=0\); \(0x+5=0\); \(3-\dfrac{1}{2}t=0\).'),
  (r'Check the form \(ax+b=0\), \(a\ne 0\).', 'Kiểm tra dạng ax + b = 0, a ≠ 0.'),
  [T(r'\(2x-3=0\) (\(a=2\)) and \(3-\dfrac{1}{2}t=0\) (\(a=-\dfrac{1}{2}\)) are linear.', r'\(2x-3=0\) (\(a=2\)) và \(3-\dfrac{1}{2}t=0\) (\(a=-\dfrac{1}{2}\)) là phương trình bậc nhất.'),
   T(r'\(x^2+1=0\) has \(x^2\); \(0x+5=0\) has \(a=0\).', r'\(x^2+1=0\) có \(x^2\); \(0x+5=0\) có \(a=0\).')],
  T(r'\(2x-3=0\) and \(3-\dfrac{1}{2}t=0\).', r'\(2x-3=0\) và \(3-\dfrac{1}{2}t=0\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Checking a solution', 'Kiểm tra nghiệm'),
  T(r'Is \(x=-3\) a solution of \(3x+5=x-1\)?', r'\(x=-3\) có là nghiệm của phương trình \(3x+5=x-1\) không?'),
  ('Compute both sides.', 'Tính hai vế.'),
  [T(r'Left side: \(3\cdot(-3)+5=-4\); right side: \(-3-1=-4\).', r'Vế trái: \(3\cdot(-3)+5=-4\); vế phải: \(-3-1=-4\).')],
  T(r'Yes, both sides equal \(-4\).', r'Có, hai vế cùng bằng \(-4\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Solving', 'Giải phương trình'),
  T(r'Solve \(5x-7=3x+9\).', r'Giải phương trình \(5x-7=3x+9\).'),
  ('Transpose, then divide.', 'Chuyển vế rồi chia.'),
  [T(r'\(5x-3x=9+7\Leftrightarrow 2x=16\Leftrightarrow x=8\).', r'\(5x-3x=9+7\Leftrightarrow 2x=16\Leftrightarrow x=8\).')],
  T(r'\(x=8\).', r'\(x=8\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Equations with denominators', 'Phương trình có mẫu'),
  T(r'Solve \(\dfrac{x+3}{3}-\dfrac{x-2}{4}=2\).', r'Giải phương trình \(\dfrac{x+3}{3}-\dfrac{x-2}{4}=2\).'),
  ('Multiply both sides by 12.', 'Nhân hai vế với 12.'),
  [T(r'\(4(x+3)-3(x-2)=24\Leftrightarrow 4x+12-3x+6=24\).', r'\(4(x+3)-3(x-2)=24\Leftrightarrow 4x+12-3x+6=24\).'),
   T(r'\(x+18=24\Leftrightarrow x=6\).', r'\(x+18=24\Leftrightarrow x=6\).')],
  T(r'\(x=6\).', r'\(x=6\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Consecutive integers', 'Ba số nguyên liên tiếp'),
  T(r'The sum of three consecutive integers is 84. Find them.', r'Tổng của ba số nguyên liên tiếp bằng 84. Tìm ba số đó.'),
  (r'Call the smallest \(x\).', 'Gọi số nhỏ nhất là x.'),
  [T(r'\(x+(x+1)+(x+2)=84\Leftrightarrow 3x+3=84\Leftrightarrow x=27\).', r'\(x+(x+1)+(x+2)=84\Leftrightarrow 3x+3=84\Leftrightarrow x=27\).')],
  T(r'27, 28, 29.', r'27, 28, 29.'))

_SETS = sp_g8f.BANK(sp_g8f.L25_GROUPS, start=1, seeds=(8251, 8252, 8253))
practice = LEVEL_PRACTICE(sp_g8f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting to change the sign</b> when transposing: \(2x+5=11\Rightarrow 2x=11-5\), not \(11+5\).', r'<b>Quên đổi dấu</b> khi chuyển vế: \(2x+5=11\Rightarrow 2x=11-5\), không phải \(11+5\).'),
 (r'<b>Multiplying only one term</b> when clearing denominators: every term, including the right side, is multiplied.', r'<b>Chỉ nhân một hạng tử</b> khi khử mẫu: phải nhân mọi hạng tử, kể cả vế phải.'),
 (r'<b>Sign errors with brackets:</b> \(-3(x-2)=-3x+6\).', r'<b>Sai dấu khi bỏ ngoặc:</b> \(-3(x-2)=-3x+6\).'),
 (r'<b>Dividing by the wrong number:</b> \(2x=16\Rightarrow x=8\), not \(x=14\).', r'<b>Chia nhầm:</b> \(2x=16\Rightarrow x=8\), không phải \(x=14\).')]
summary = [
 (r'Linear equation: \(ax+b=0\) (\(a\ne 0\)); unique solution \(x=-\dfrac{b}{a}\).', r'Phương trình bậc nhất: \(ax+b=0\) (\(a\ne 0\)); nghiệm duy nhất \(x=-\dfrac{b}{a}\).'),
 (r'Transpose with a sign change; multiply or divide both sides by a nonzero number.', r'Chuyển vế đổi dấu; nhân, chia hai vế với cùng một số khác 0.'),
 (r'Reduce to \(ax+b=0\): expand, clear denominators, collect like terms.', r'Đưa về \(ax+b=0\): bỏ ngoặc, khử mẫu, thu gọn.'),
 (r'Key English: equation, linear equation in one variable, solution, solve, transpose.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[phương trình|phương trình (lớp 8)]], [[phương trình bậc nhất một ẩn]], [[nghiệm|nghiệm (của phương trình)]], [[giải|giải (phương trình)]], [[chuyển vế]].')]
checks = [
 (r'I can recognize a linear equation and check a solution.', r'Em nhận biết được phương trình bậc nhất và kiểm tra được nghiệm.'),
 (r'I can solve equations by transposing and multiplying.', r'Em giải được phương trình nhờ chuyển vế và quy tắc nhân.'),
 (r'I can solve equations with brackets and denominators.', r'Em giải được phương trình có ngoặc, có mẫu.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Linear Equations in One Variable', title_vi='Phương trình bậc nhất một ẩn', topic=TOPIC,
       folder='linear-equations', file='linear-equations', catalog_title_vi='Phương trình bậc nhất một ẩn',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Linear equations in one variable; transposing and multiplying; equations that reduce to ax + b = 0.', level='Basic', minutes=45,
       description_vi='Bài 25 – Phương trình bậc nhất một ẩn; quy tắc chuyển vế, quy tắc nhân; phương trình đưa về dạng ax + b = 0.',
       tags_vi=['phương trình bậc nhất', 'chuyển vế'],
       prerequisites=[], tags=['linear equation', 'solve'], order=250)
