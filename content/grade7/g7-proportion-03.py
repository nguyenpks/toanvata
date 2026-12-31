# -*- coding: utf-8 -*-
"""Nội dung bài g7-proportion-03 = Toán 7 KNTT, Bài 22: Đại lượng tỉ lệ thuận – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 6 – Lesson 22 (tr. 78–79), Part 2 (tr. 144)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c
from fig_g7 import TBL
from fractions import Fraction as F

LID = 'g7-proportion-03'
CH = 'Tỉ lệ thức và đại lượng tỉ lệ'
TOPIC = ('Proportions and Proportional Quantities', CH)
ensure_vocab([
 ('g7-quantity', 'quantity', 'đại lượng', CH, 'Time and distance are two quantities.', ''),
 ('g7-direct', 'directly proportional (direct proportion)', 'tỉ lệ thuận', CH, 'y = 3x: y is directly proportional to x.', '\\(y=kx\\)'),
 ('g7-k', 'constant of proportionality', 'hệ số tỉ lệ', CH, 'In y = 3x the constant of proportionality is 3.', '\\(k\\)'),
 ('g7-corr-val', 'corresponding values', 'giá trị tương ứng', CH, 'Find the corresponding values of y.', ''),
])
load_vocab()

XS = [1, 2, 4, 5]; YS = [3, 6, None, 15]
T_TAB = TBL(['\\(x\\)'] + XS, [['\\(y\\)'] + [('?', '?') if v is None else v for v in YS]])
S = [32, 28, 36]; T3 = 480
assert F(12, 4) == 3 and [3 * x for x in XS] == [3, 6, 12, 15] and T3 % sum(S) == 0 and [T3 // sum(S) * s for s in S] == [160, 140, 180]
assert F(300, 12) * 30 == 750

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 21', 'Bài 21'))
goals = [
 (r'recognize two directly proportional quantities and the formula \(y=kx\);', r'nhận biết hai [[đại lượng]] [[tỉ lệ thuận]] và công thức \(y=kx\);'),
 (r'find the constant of proportionality and corresponding values;', r'tìm được [[hệ số tỉ lệ]] và các [[giá trị tương ứng]];'),
 (r'solve problems about direct proportion and dividing a quantity in direct proportion.', r'giải được bài toán về đại lượng tỉ lệ thuận và chia một đại lượng thành các phần tỉ lệ thuận.')]
vocab = [
 (r'<b>quantity</b>; \(y\) is <b>directly proportional</b> to \(x\): \(y=kx\).', r'[[Đại lượng]]; \(y\) [[tỉ lệ thuận]] với \(x\): \(y=kx\).'),
 (r'<b>constant of proportionality</b> \(k=\dfrac{y}{x}\).', r'[[Hệ số tỉ lệ]] \(k=\dfrac{y}{x}\).'),
 (r'<b>corresponding values</b> of \(x\) and \(y\).', r'Các [[giá trị tương ứng]] của \(x\) và \(y\).')]
phrases = [
 (r'<b>\(y\) is directly proportional to \(x\) with constant 3.</b>', r'\(y\) tỉ lệ thuận với \(x\) theo hệ số tỉ lệ 3.'),
 (r'<b>If \(x\) doubles, \(y\) doubles.</b>', r'Nếu \(x\) tăng gấp đôi thì \(y\) cũng tăng gấp đôi.'),
 (r'<b>The ratio of corresponding values is constant.</b>', r'Tỉ số hai giá trị tương ứng luôn không đổi.')]
review = T(r'<b>Lesson 21.</b> \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}=\dfrac{x+y+z}{a+b+c}\).', r'<b>Bài 21.</b> \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}=\dfrac{x+y+z}{a+b+c}\).')

theory = '<h3>22.1 %s</h3>' % TI('Definition', 'Định nghĩa')
theory += BOX('blue', ('Direct proportion', 'Đại lượng tỉ lệ thuận'),
  T(r'If \(y=kx\) (\(k\) a constant, \(k\ne 0\)), we say \(y\) is <b>directly proportional</b> to \(x\) with <b>constant of proportionality</b> \(k\).', r'Nếu \(y=kx\) (\(k\) là hằng số khác 0) thì ta nói \(y\) <b>tỉ lệ thuận</b> với \(x\) theo <b>hệ số tỉ lệ</b> \(k\).'),
  T(r'Then \(x=\dfrac{1}{k}y\): \(x\) is directly proportional to \(y\) with constant \(\dfrac{1}{k}\). We say the two quantities are directly proportional.', r'Khi đó \(x=\dfrac{1}{k}y\): \(x\) tỉ lệ thuận với \(y\) theo hệ số tỉ lệ \(\dfrac{1}{k}\). Ta nói hai đại lượng tỉ lệ thuận với nhau.'),
  T(r'Examples: cost \(=\) price \(\cdot\) quantity; distance \(=\) speed \(\cdot\) time (constant speed). But \(y=x+3\) is <b>not</b> a direct proportion.', r'Ví dụ: số tiền \(=\) đơn giá \(\cdot\) số lượng; quãng đường \(=\) vận tốc \(\cdot\) thời gian (vận tốc không đổi). Nhưng \(y=x+3\) <b>không</b> phải tỉ lệ thuận.'))
theory += '<h3>22.2 %s</h3>' % TI('Properties', 'Tính chất')
theory += BOX('mint', ('If \\(y\\) is directly proportional to \\(x\\)', 'Nếu \\(y\\) tỉ lệ thuận với \\(x\\)'),
  T(r'(1) The ratio of corresponding values is constant: \(\dfrac{y_1}{x_1}=\dfrac{y_2}{x_2}=\ldots=k\).', r'(1) Tỉ số hai giá trị tương ứng luôn không đổi: \(\dfrac{y_1}{x_1}=\dfrac{y_2}{x_2}=\ldots=k\).'),
  T(r'(2) The ratio of two values of one quantity equals the ratio of the corresponding values of the other: \(\dfrac{x_1}{x_2}=\dfrac{y_1}{y_2}\).', r'(2) Tỉ số hai giá trị bất kì của đại lượng này bằng tỉ số hai giá trị tương ứng của đại lượng kia: \(\dfrac{x_1}{x_2}=\dfrac{y_1}{y_2}\).'),
  T(r'So when \(x\) doubles, \(y\) doubles; when \(x\) is multiplied by 3, \(y\) is multiplied by 3.', r'Vì thế khi \(x\) tăng gấp đôi thì \(y\) tăng gấp đôi; \(x\) gấp 3 lần thì \(y\) gấp 3 lần.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Find the constant', 'Tìm hệ số tỉ lệ'),
  T(r'\(y\) is directly proportional to \(x\), and \(y=12\) when \(x=4\). Find the constant of proportionality, write \(y\) in terms of \(x\) and find \(y\) when \(x=-5\).', r'Cho \(y\) tỉ lệ thuận với \(x\) và khi \(x=4\) thì \(y=12\). Tìm hệ số tỉ lệ, biểu diễn \(y\) theo \(x\) và tính \(y\) khi \(x=-5\).'),
  ('\\(k=y:x\\).', '\\(k=y:x\\).'),
  [T(r'\(k=\dfrac{12}{4}=3\), so \(y=3x\). When \(x=-5\): \(y=3\cdot(-5)=-15\).', r'\(k=\dfrac{12}{4}=3\), nên \(y=3x\). Khi \(x=-5\): \(y=3\cdot(-5)=-15\).')],
  T(r'\(k=3\); \(y=3x\); \(y=-15\).', r'\(k=3\); \(y=3x\); \(y=-15\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Complete the table', 'Hoàn thành bảng'),
  T(r'\(x\) and \(y\) are directly proportional. Find the constant and the missing value.', r'Hai đại lượng \(x\) và \(y\) tỉ lệ thuận. Tìm hệ số tỉ lệ và giá trị còn thiếu.') + T_TAB,
  ('Use a complete pair.', 'Dùng một cặp đã biết.'),
  [T(r'\(k=\dfrac{3}{1}=\dfrac{6}{2}=\dfrac{15}{5}=3\); for \(x=4\): \(y=3\cdot 4=12\).', r'\(k=\dfrac{3}{1}=\dfrac{6}{2}=\dfrac{15}{5}=3\); với \(x=4\): \(y=3\cdot 4=12\).')],
  T(r'\(k=3\); \(y=12\).', r'\(k=3\); \(y=12\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Electric wire', 'Dây điện'),
  T(r'12 m of electric wire weigh 300 g. How much do 30 m of the same wire weigh?', r'12 m dây điện nặng 300 g. Hỏi 30 m dây cùng loại nặng bao nhiêu gam?'),
  ('Mass is directly proportional to length.', 'Khối lượng tỉ lệ thuận với chiều dài.'),
  [T(r'\(\dfrac{12}{30}=\dfrac{300}{x}\Rightarrow x=\dfrac{30\cdot 300}{12}=750\).', r'\(\dfrac{12}{30}=\dfrac{300}{x}\Rightarrow x=\dfrac{30\cdot 300}{12}=750\).')],
  T(r'750 g.', r'750 g.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Dividing in direct proportion', 'Chia tỉ lệ thuận'),
  T(r'Classes 7A, 7B, 7C have 32, 28 and 36 students. They plant 480 trees; the number of trees of each class is directly proportional to its number of students. How many trees does each class plant?', r'Ba lớp 7A, 7B, 7C có 32, 28, 36 học sinh. Ba lớp trồng 480 cây, số cây mỗi lớp tỉ lệ thuận với số học sinh. Mỗi lớp trồng bao nhiêu cây?'),
  ('\\(\\dfrac{x}{32}=\\dfrac{y}{28}=\\dfrac{z}{36}\\).', '\\(\\dfrac{x}{32}=\\dfrac{y}{28}=\\dfrac{z}{36}\\).'),
  [T(r'\(\dfrac{x}{32}=\dfrac{y}{28}=\dfrac{z}{36}=\dfrac{x+y+z}{32+28+36}=\dfrac{480}{96}=5\).', r'\(\dfrac{x}{32}=\dfrac{y}{28}=\dfrac{z}{36}=\dfrac{x+y+z}{32+28+36}=\dfrac{480}{96}=5\).'),
   T(r'\(x=160\), \(y=140\), \(z=180\) trees.', r'\(x=160\), \(y=140\), \(z=180\) cây.')],
  T(r'160, 140, 180 trees.', r'160, 140, 180 cây.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Is it a direct proportion?', 'Có tỉ lệ thuận không?'),
  T(r'A taxi charges a 10 000 VND opening fee plus 15 000 VND per km. Is the fare directly proportional to the distance? What about a bus ticket of 7 000 VND per person and the number of passengers?', r'Một hãng taxi tính phí mở cửa 10 000 đồng cộng 15 000 đồng mỗi ki-lô-mét. Tiền cước có tỉ lệ thuận với quãng đường không? Còn tiền vé xe buýt 7 000 đồng mỗi người và số hành khách?'),
  ('Check whether fare/distance is constant.', 'Kiểm tra tỉ số tiền/quãng đường có không đổi.'),
  [T(r'Taxi: 1 km costs 25 000, 2 km cost 40 000; \(\dfrac{25\,000}{1}\ne\dfrac{40\,000}{2}\). Not a direct proportion (formula \(y=15\,000x+10\,000\)).', r'Taxi: 1 km giá 25 000, 2 km giá 40 000; \(\dfrac{25\,000}{1}\ne\dfrac{40\,000}{2}\). Không tỉ lệ thuận (công thức \(y=15\,000x+10\,000\)).'),
   T(r'Bus: \(y=7\,000x\), a direct proportion with constant 7 000.', r'Xe buýt: \(y=7\,000x\), tỉ lệ thuận theo hệ số 7 000.')],
  T(r'Taxi: no; bus: yes.', r'Taxi: không; xe buýt: có.'))

_SETS = sp_g7c.BANK(sp_g7c.L22_GROUPS, start=1, seeds=(7221, 7222, 7223))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>“Both increase” is not enough:</b> \(y=x+3\) increases with \(x\) but is not a direct proportion.', r'<b>“Cùng tăng” chưa đủ:</b> \(y=x+3\) tăng khi \(x\) tăng nhưng không tỉ lệ thuận.'),
 (r'<b>Adding instead of multiplying:</b> if \(x\) increases by 5, \(y=kx\) increases by \(5k\), not by 5.', r'<b>Nhầm cộng với nhân:</b> \(x\) tăng thêm 5 thì \(y=kx\) tăng thêm \(5k\), không phải 5.'),
 (r'<b>Wrong reverse constant:</b> if \(y=kx\) then \(x=\dfrac{1}{k}y\), not \(x=ky\).', r'<b>Sai hệ số ngược:</b> nếu \(y=kx\) thì \(x=\dfrac{1}{k}y\), không phải \(x=ky\).')]
summary = [
 (r'\(y=kx\) (\(k\ne 0\)): \(y\) directly proportional to \(x\) with constant \(k\); \(x\) to \(y\) with constant \(\dfrac{1}{k}\).', r'\(y=kx\) (\(k\ne 0\)): \(y\) tỉ lệ thuận với \(x\) theo hệ số \(k\); \(x\) tỉ lệ thuận với \(y\) theo hệ số \(\dfrac{1}{k}\).'),
 (r'\(\dfrac{y_1}{x_1}=\dfrac{y_2}{x_2}=k\); \(\dfrac{x_1}{x_2}=\dfrac{y_1}{y_2}\).', r'\(\dfrac{y_1}{x_1}=\dfrac{y_2}{x_2}=k\); \(\dfrac{x_1}{x_2}=\dfrac{y_1}{y_2}\).'),
 (r'Dividing in direct proportion: use a sequence of equivalent ratios.', r'Chia tỉ lệ thuận: dùng dãy tỉ số bằng nhau.'),
 (r'Key English: quantity, directly proportional, constant of proportionality, corresponding values.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đại lượng]], [[tỉ lệ thuận]], [[hệ số tỉ lệ]], [[giá trị tương ứng]].')]
checks = [
 (r'I can tell whether two quantities are directly proportional.', r'Em nhận biết được hai đại lượng tỉ lệ thuận.'),
 (r'I can find the constant and corresponding values.', r'Em tìm được hệ số tỉ lệ và các giá trị tương ứng.'),
 (r'I can solve direct proportion problems.', r'Em giải được bài toán về đại lượng tỉ lệ thuận.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Direct Proportion', title_vi='Đại lượng tỉ lệ thuận', topic=TOPIC,
       folder='proportions', file='direct-proportion', catalog_title_vi='Đại lượng tỉ lệ thuận',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Directly proportional quantities y = kx; the constant of proportionality; properties; word problems.', level='Basic', minutes=45,
       description_vi='Bài 22 – Đại lượng tỉ lệ thuận y = kx; hệ số tỉ lệ; tính chất; bài toán tỉ lệ thuận.',
       tags_vi=['tỉ lệ thuận', 'hệ số tỉ lệ'],
       prerequisites=['g7-proportion-02'], tags=['direct proportion', 'constant of proportionality'], order=220)
