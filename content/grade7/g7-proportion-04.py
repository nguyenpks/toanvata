# -*- coding: utf-8 -*-
"""Nội dung bài g7-proportion-04 = Toán 7 KNTT, Bài 23: Đại lượng tỉ lệ nghịch – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 6 – Lesson 23 (tr. 80–81)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c
from fig_g7 import TBL

LID = 'g7-proportion-04'
CH = 'Tỉ lệ thức và đại lượng tỉ lệ'
TOPIC = ('Proportions and Proportional Quantities', CH)
ensure_vocab([
 ('g7-inverse', 'inversely proportional (inverse proportion)', 'tỉ lệ nghịch', CH, 'y = 120/x: y is inversely proportional to x.', '\\(y=\\dfrac{a}{x}\\)'),
 ('g7-double', 'double', 'gấp đôi', CH, 'If x doubles, y is halved.', ''),
 ('g7-halve', 'halve (be halved)', 'giảm một nửa', CH, 'The time is halved when the speed doubles.', ''),
])
load_vocab()

XS = [2, 3, 5, 6]; A = 30
T_TAB = TBL(['\\(x\\)'] + XS, [['\\(y\\)'] + [15, 10, ('?', '?'), 5]])
assert [A // x for x in XS] == [15, 10, 6, 5] and 12 * 5 == 20 * 3 and 40 * 18 == 36 * 20 and 108 // 4 == 27 and 108 // 6 == 18
D = [3, 4, 6]; W = [4, 3, 2]; assert [3 * 4, 4 * 3, 6 * 2] == [12, 12, 12] and 36 // sum(W) == 4 and [w * 4 for w in W] == [16, 12, 8]

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 22', 'Bài 22'))
goals = [
 (r'recognize two inversely proportional quantities and the formula \(y=\dfrac{a}{x}\) (\(xy=a\));', r'nhận biết hai đại lượng [[tỉ lệ nghịch]] và công thức \(y=\dfrac{a}{x}\) (\(xy=a\));'),
 (r'find the constant of proportionality and corresponding values;', r'tìm được [[hệ số tỉ lệ]] và các [[giá trị tương ứng]];'),
 (r'solve problems about inverse proportion (workers – time, speed – time).', r'giải được bài toán về đại lượng tỉ lệ nghịch (số người – thời gian, vận tốc – thời gian).')]
vocab = [
 (r'\(y\) is <b>inversely proportional</b> to \(x\): \(y=\dfrac{a}{x}\), i.e. \(xy=a\).', r'\(y\) [[tỉ lệ nghịch]] với \(x\): \(y=\dfrac{a}{x}\), tức là \(xy=a\).'),
 (r'<b>constant of proportionality</b> \(a=xy\).', r'[[Hệ số tỉ lệ]] \(a=xy\).'),
 (r'<b>double</b>, <b>halve</b>.', r'[[Gấp đôi]], [[giảm một nửa]].')]
phrases = [
 (r'<b>\(y\) is inversely proportional to \(x\) with constant 120.</b>', r'\(y\) tỉ lệ nghịch với \(x\) theo hệ số tỉ lệ 120.'),
 (r'<b>If the speed doubles, the time is halved.</b>', r'Nếu vận tốc tăng gấp đôi thì thời gian giảm một nửa.'),
 (r'<b>The product of corresponding values is constant.</b>', r'Tích hai giá trị tương ứng luôn không đổi.')]
review = T(r'<b>Lesson 22.</b> Direct proportion: \(y=kx\), \(\dfrac{y}{x}=k\) is constant.', r'<b>Bài 22.</b> Tỉ lệ thuận: \(y=kx\), tỉ số \(\dfrac{y}{x}=k\) không đổi.')

theory = '<h3>23.1 %s</h3>' % TI('Definition', 'Định nghĩa')
theory += BOX('blue', ('Inverse proportion', 'Đại lượng tỉ lệ nghịch'),
  T(r'If \(y=\dfrac{a}{x}\), i.e. \(xy=a\) (\(a\) a constant, \(a\ne 0\)), we say \(y\) is <b>inversely proportional</b> to \(x\) with constant of proportionality \(a\).', r'Nếu \(y=\dfrac{a}{x}\) hay \(xy=a\) (\(a\) là hằng số khác 0) thì ta nói \(y\) <b>tỉ lệ nghịch</b> với \(x\) theo hệ số tỉ lệ \(a\).'),
  T(r'Then \(x=\dfrac{a}{y}\): \(x\) is also inversely proportional to \(y\) with the <b>same</b> constant \(a\).', r'Khi đó \(x=\dfrac{a}{y}\): \(x\) cũng tỉ lệ nghịch với \(y\) theo <b>cùng</b> hệ số tỉ lệ \(a\).'),
  T(r'Examples: for a fixed distance, speed \(\cdot\) time \(=\) distance; for a fixed job, number of workers \(\cdot\) time \(=\) constant.', r'Ví dụ: trên cùng quãng đường, vận tốc \(\cdot\) thời gian \(=\) quãng đường; cùng một công việc, số người \(\cdot\) thời gian \(=\) hằng số.'))
theory += '<h3>23.2 %s</h3>' % TI('Properties', 'Tính chất')
theory += BOX('mint', ('If \\(y\\) is inversely proportional to \\(x\\)', 'Nếu \\(y\\) tỉ lệ nghịch với \\(x\\)'),
  T(r'(1) The product of corresponding values is constant: \(x_1y_1=x_2y_2=\ldots=a\).', r'(1) Tích hai giá trị tương ứng luôn không đổi: \(x_1y_1=x_2y_2=\ldots=a\).'),
  T(r'(2) The ratio of two values of one quantity equals the <b>inverse</b> of the ratio of the corresponding values of the other: \(\dfrac{x_1}{x_2}=\dfrac{y_2}{y_1}\).', r'(2) Tỉ số hai giá trị bất kì của đại lượng này bằng <b>nghịch đảo</b> tỉ số hai giá trị tương ứng của đại lượng kia: \(\dfrac{x_1}{x_2}=\dfrac{y_2}{y_1}\).'),
  T(r'So when \(x\) doubles, \(y\) is halved; when \(x\) is multiplied by 3, \(y\) is divided by 3.', r'Vì thế khi \(x\) tăng gấp đôi thì \(y\) giảm một nửa; \(x\) gấp 3 lần thì \(y\) giảm 3 lần.'))
theory += BOX('yellow', ('Dividing in inverse proportion', 'Chia tỉ lệ nghịch'),
  T(r'\(x, y, z\) inversely proportional to \(a, b, c\) means \(ax=by=cz\), i.e. \(\dfrac{x}{1/a}=\dfrac{y}{1/b}=\dfrac{z}{1/c}\): \(x, y, z\) are directly proportional to \(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\).', r'\(x, y, z\) tỉ lệ nghịch với \(a, b, c\) nghĩa là \(ax=by=cz\), hay \(\dfrac{x}{1/a}=\dfrac{y}{1/b}=\dfrac{z}{1/c}\): \(x, y, z\) tỉ lệ thuận với \(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Find the constant', 'Tìm hệ số tỉ lệ'),
  T(r'\(y\) is inversely proportional to \(x\), and \(y=30\) when \(x=4\). Find the constant, write \(y\) in terms of \(x\) and find \(y\) when \(x=6\).', r'Cho \(y\) tỉ lệ nghịch với \(x\) và khi \(x=4\) thì \(y=30\). Tìm hệ số tỉ lệ, biểu diễn \(y\) theo \(x\) và tính \(y\) khi \(x=6\).'),
  ('\\(a=xy\\).', '\\(a=xy\\).'),
  [T(r'\(a=4\cdot 30=120\), so \(y=\dfrac{120}{x}\). When \(x=6\): \(y=\dfrac{120}{6}=20\).', r'\(a=4\cdot 30=120\), nên \(y=\dfrac{120}{x}\). Khi \(x=6\): \(y=\dfrac{120}{6}=20\).')],
  T(r'\(a=120\); \(y=\dfrac{120}{x}\); \(y=20\).', r'\(a=120\); \(y=\dfrac{120}{x}\); \(y=20\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Complete the table', 'Hoàn thành bảng'),
  T(r'\(x\) and \(y\) are inversely proportional. Find the constant and the missing value.', r'Hai đại lượng \(x\) và \(y\) tỉ lệ nghịch. Tìm hệ số tỉ lệ và giá trị còn thiếu.') + T_TAB,
  ('Products of corresponding values.', 'Tích các giá trị tương ứng.'),
  [T(r'\(a=2\cdot 15=3\cdot 10=6\cdot 5=30\); for \(x=5\): \(y=\dfrac{30}{5}=6\).', r'\(a=2\cdot 15=3\cdot 10=6\cdot 5=30\); với \(x=5\): \(y=\dfrac{30}{5}=6\).')],
  T(r'\(a=30\); \(y=6\).', r'\(a=30\); \(y=6\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Volunteers', 'Tình nguyện viên'),
  T(r'12 volunteers clean a park in 5 hours. How many volunteers (working at the same rate) are needed to clean it in 3 hours?', r'12 tình nguyện viên dọn sạch một công viên trong 5 giờ. Cần bao nhiêu tình nguyện viên (cùng năng suất) để dọn xong trong 3 giờ?'),
  ('Number of people and time are inversely proportional.', 'Số người và thời gian tỉ lệ nghịch.'),
  [T(r'\(x\cdot 3=12\cdot 5=60\Rightarrow x=20\).', r'\(x\cdot 3=12\cdot 5=60\Rightarrow x=20\).')],
  T(r'20 volunteers.', r'20 tình nguyện viên.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Camp food', 'Lương thực trại hè'),
  T(r'A summer camp has enough food for 40 students for 18 days. If only 36 students come, how many days will the food last? (each student eats the same amount per day)', r'Một trại hè có đủ lương thực cho 40 học sinh trong 18 ngày. Nếu chỉ có 36 học sinh tham gia thì số lương thực đó đủ dùng trong bao nhiêu ngày? (mỗi bạn ăn như nhau mỗi ngày)'),
  ('Fewer students → more days.', 'Ít người hơn → dùng được nhiều ngày hơn.'),
  [T(r'Number of students and number of days are inversely proportional: \(36x=40\cdot 18=720\Rightarrow x=20\).', r'Số học sinh và số ngày tỉ lệ nghịch: \(36x=40\cdot 18=720\Rightarrow x=20\).')],
  T(r'20 days.', r'20 ngày.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Three teams', 'Ba đội máy'),
  T(r'Three teams of machines do equal jobs in 3, 4 and 6 days respectively (all machines have the same capacity). The three teams have 36 machines altogether. How many machines does each team have?', r'Ba đội máy làm ba khối lượng công việc như nhau lần lượt trong 3, 4, 6 ngày (năng suất các máy như nhau). Ba đội có tổng cộng 36 máy. Mỗi đội có bao nhiêu máy?'),
  ('Machines and days are inversely proportional: \\(3x=4y=6z\\).', 'Số máy và số ngày tỉ lệ nghịch: \\(3x=4y=6z\\).'),
  [T(r'\(3x=4y=6z\Rightarrow\dfrac{x}{4}=\dfrac{y}{3}=\dfrac{z}{2}\) (divide by 12).', r'\(3x=4y=6z\Rightarrow\dfrac{x}{4}=\dfrac{y}{3}=\dfrac{z}{2}\) (chia cho 12).'),
   T(r'\(\dfrac{x}{4}=\dfrac{y}{3}=\dfrac{z}{2}=\dfrac{36}{9}=4\), so \(x=16\), \(y=12\), \(z=8\).', r'\(\dfrac{x}{4}=\dfrac{y}{3}=\dfrac{z}{2}=\dfrac{36}{9}=4\) nên \(x=16\), \(y=12\), \(z=8\).')],
  T(r'16, 12 and 8 machines.', r'16, 12, 8 máy.'))

_SETS = sp_g7c.BANK(sp_g7c.L23_GROUPS, start=1, seeds=(7231, 7232, 7233))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>“One increases, the other decreases” is not enough:</b> \(y=10-x\) is not an inverse proportion (the product is not constant).', r'<b>“Đại lượng này tăng, đại lượng kia giảm” chưa đủ:</b> \(y=10-x\) không tỉ lệ nghịch (tích không đổi mới đúng).'),
 (r'<b>Using a direct proportion by mistake:</b> more workers need <i>less</i> time, so do not write \(\dfrac{12}{20}=\dfrac{5}{x}\).', r'<b>Nhầm sang tỉ lệ thuận:</b> nhiều người hơn thì <i>ít</i> thời gian hơn, không được viết \(\dfrac{12}{20}=\dfrac{5}{x}\).'),
 (r'<b>Constant of inverse proportion</b> is \(a=xy\), not \(\dfrac{y}{x}\).', r'<b>Hệ số tỉ lệ nghịch</b> là \(a=xy\), không phải \(\dfrac{y}{x}\).')]
summary = [
 (r'\(y=\dfrac{a}{x}\) (\(xy=a\), \(a\ne 0\)): \(y\) inversely proportional to \(x\); \(x\) inversely proportional to \(y\) with the same \(a\).', r'\(y=\dfrac{a}{x}\) (\(xy=a\), \(a\ne 0\)): \(y\) tỉ lệ nghịch với \(x\); \(x\) tỉ lệ nghịch với \(y\) cùng hệ số \(a\).'),
 (r'\(x_1y_1=x_2y_2=a\); \(\dfrac{x_1}{x_2}=\dfrac{y_2}{y_1}\).', r'\(x_1y_1=x_2y_2=a\); \(\dfrac{x_1}{x_2}=\dfrac{y_2}{y_1}\).'),
 (r'Inverse to \(a, b, c\) = direct to \(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\).', r'Tỉ lệ nghịch với \(a, b, c\) = tỉ lệ thuận với \(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\).'),
 (r'Key English: inversely proportional, constant of proportionality, double, halve.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tỉ lệ nghịch]], [[hệ số tỉ lệ]], [[gấp đôi]], [[giảm một nửa]].')]
checks = [
 (r'I can tell whether two quantities are inversely proportional.', r'Em nhận biết được hai đại lượng tỉ lệ nghịch.'),
 (r'I can find the constant and corresponding values.', r'Em tìm được hệ số tỉ lệ và các giá trị tương ứng.'),
 (r'I can solve inverse proportion problems.', r'Em giải được bài toán về đại lượng tỉ lệ nghịch.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Inverse Proportion', title_vi='Đại lượng tỉ lệ nghịch', topic=TOPIC,
       folder='proportions', file='inverse-proportion', catalog_title_vi='Đại lượng tỉ lệ nghịch',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Inversely proportional quantities y = a/x; the constant of proportionality; properties; workers–time and speed–time problems.', level='Basic', minutes=45,
       description_vi='Bài 23 – Đại lượng tỉ lệ nghịch y = a/x; hệ số tỉ lệ; tính chất; bài toán số người – thời gian, vận tốc – thời gian.',
       tags_vi=['tỉ lệ nghịch', 'hệ số tỉ lệ'],
       prerequisites=['g7-proportion-03'], tags=['inverse proportion', 'constant of proportionality'], order=230)
