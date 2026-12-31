# -*- coding: utf-8 -*-
"""Nội dung bài g7-rational-04 = Toán 7 KNTT, Bài 4: Thứ tự thực hiện các phép tính. Quy tắc chuyển vế – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 1 – Lesson 4 (tr. 15–17); Part 2 – đoạn giáo án "Moving a number to the other side and changing its sign" (tr. 135)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fractions import Fraction as F

LID = 'g7-rational-04'
CH = 'Số hữu tỉ'
TOPIC = ('Rational Numbers', CH)
ensure_vocab([
 ('g7-isolate', 'isolate (the unknown)', 'đưa ẩn về một vế', CH, 'To find x, isolate x on the left side.', ''),
 ('g7-unknown', 'unknown number', 'số chưa biết', CH, 'Find the unknown number x.', ''),
])
load_vocab()
assert F('4.5') + F('2.5') * (F('6.2') - F('4.2')) - 9 == F('0.5') and F(5, 6) - F(1, 3) == F(1, 2) and F(4, 5) - F(1, 10) == F(7, 10)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 2–3', 'Bài 2, 3'))
goals = [
 (r'apply the order of operations to expressions with brackets and powers;', r'thực hiện đúng [[thứ tự thực hiện các phép tính]] với biểu thức có ngoặc, lũy thừa;'),
 (r'use the transposition rule to find an unknown number;', r'dùng quy tắc [[chuyển vế]] để tìm [[số chưa biết]];'),
 (r'write and evaluate a single expression for a practical problem.', r'lập và tính một biểu thức cho bài toán thực tế.')]
vocab = [
 (r'<b>order of operations</b> – brackets → powers → \(\times, \div\) → \(+, -\).', r'[[Thứ tự thực hiện các phép tính]] – ngoặc → lũy thừa → nhân, chia → cộng, trừ.'),
 (r'<b>transpose</b> – move a term to the other side and change its sign.', r'[[Chuyển vế]] – chuyển một số hạng sang vế kia và đổi dấu.'),
 (r'<b>isolate</b> the unknown; <b>unknown number</b> \(x\).', r'[[Đưa ẩn về một vế|đưa ẩn về một vế]]; [[số chưa biết]] \(x\).')]
phrases = [
 (r'<b>First, calculate inside the brackets.</b>', r'Trước hết, tính trong ngoặc.'),
 (r'<b>Perform multiplication and division from left to right.</b>', r'Thực hiện nhân, chia từ trái sang phải.'),
 (r'<b>Move \(\dfrac{1}{3}\) to the right side and change its sign.</b>', r'Chuyển \(\dfrac{1}{3}\) sang vế phải và đổi dấu.')]
review = (T(r'<b>Lesson 2.</b> \(a-(b-c)=a-b+c\). <b>Lesson 3.</b> \(x^m\cdot x^n=x^{m+n}\).', r'<b>Bài 2.</b> \(a-(b-c)=a-b+c\). <b>Bài 3.</b> \(x^m\cdot x^n=x^{m+n}\).'))

theory = '<h3>4.1 %s</h3>' % TI('Order of operations', 'Thứ tự thực hiện các phép tính')
theory += BOX('blue', ('Order', 'Thứ tự'),
  T(r'Without brackets: powers → multiplication and division (left to right) → addition and subtraction (left to right). With brackets: \(( )\to[ ]\to\{ \}\).', r'Không có ngoặc: lũy thừa → nhân, chia (từ trái sang phải) → cộng, trừ (từ trái sang phải). Có ngoặc: \(( )\to[ ]\to\{ \}\).'))
theory += '<h3>4.2 %s</h3>' % TI('Transposition', 'Quy tắc chuyển vế')
theory += BOX('mint', ('Rule', 'Quy tắc'),
  T(r'When a term is moved from one side of an equality to the other, its sign changes: \(x+a=b\Rightarrow x=b-a\); \(x-a=b\Rightarrow x=b+a\).', r'Khi chuyển một số hạng từ vế này sang vế kia của một đẳng thức, ta phải đổi dấu số hạng đó: \(x+a=b\Rightarrow x=b-a\); \(x-a=b\Rightarrow x=b+a\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which step first?', 'Bước nào trước?'),
  T(r'In \(5+(3-1)^2\), which calculation is done first? Evaluate.', r'Trong \(5+(3-1)^2\), phép tính nào làm trước? Tính giá trị.'),
  ('Brackets first.', 'Ngoặc trước.'),
  [T(r'\(3-1=2\), \(2^2=4\), \(5+4=9\).', r'\(3-1=2\), \(2^2=4\), \(5+4=9\).')], T(r'\(9\).', r'\(9\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Order of operations', 'Thứ tự thực hiện'),
  T(r'Calculate \(4.5+2.5\cdot(6.2-4.2)-3^2\).', r'Tính \(4{,}5+2{,}5\cdot(6{,}2-4{,}2)-3^2\).'),
  ('Brackets, power, product, then sum.', 'Ngoặc, lũy thừa, nhân, rồi cộng trừ.'),
  [T(r'\(=4.5+2.5\cdot 2-9=4.5+5-9=0.5\).', r'\(=4{,}5+2{,}5\cdot 2-9=4{,}5+5-9=0{,}5\).')], T(r'\(0.5\).', r'\(0{,}5\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Transposing', 'Chuyển vế'),
  T(r'Find \(x\): \(x+\dfrac{1}{3}=\dfrac{5}{6}\).', r'Tìm \(x\): \(x+\dfrac{1}{3}=\dfrac{5}{6}\).'),
  ('Move \\(\\dfrac{1}{3}\\) to the right side.', 'Chuyển \\(\\dfrac{1}{3}\\) sang vế phải.'),
  [T(r'\(x=\dfrac{5}{6}-\dfrac{1}{3}=\dfrac{5}{6}-\dfrac{2}{6}=\dfrac{1}{2}\).', r'\(x=\dfrac{5}{6}-\dfrac{1}{3}=\dfrac{5}{6}-\dfrac{2}{6}=\dfrac{1}{2}\).')], T(r'\(x=\dfrac{1}{2}\).', r'\(x=\dfrac{1}{2}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('\\(a-x=b\\)', '\\(a-x=b\\)'),
  T(r'Find \(x\): \(\dfrac{4}{5}-x=\dfrac{1}{10}\).', r'Tìm \(x\): \(\dfrac{4}{5}-x=\dfrac{1}{10}\).'),
  ('Move \\(x\\) to the right and \\(\\dfrac{1}{10}\\) to the left.', 'Chuyển \\(x\\) sang phải, \\(\\dfrac{1}{10}\\) sang trái.'),
  [T(r'\(\dfrac{4}{5}-\dfrac{1}{10}=x\Rightarrow x=\dfrac{8}{10}-\dfrac{1}{10}=\dfrac{7}{10}\).', r'\(\dfrac{4}{5}-\dfrac{1}{10}=x\Rightarrow x=\dfrac{8}{10}-\dfrac{1}{10}=\dfrac{7}{10}\).')], T(r'\(x=\dfrac{7}{10}\).', r'\(x=\dfrac{7}{10}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Change at the shop', 'Tiền trả lại'),
  T(r'Minh buys 4 notebooks at 12 500 VND each and a pen at 8 000 VND. He pays with a 100 000 VND note. Write one expression for his change and evaluate it.', r'Minh mua 4 quyển vở, mỗi quyển 12 500 đồng, và một chiếc bút giá 8 000 đồng. Minh trả bằng tờ 100 000 đồng. Lập một biểu thức tính tiền trả lại rồi tính.'),
  ('Total cost first.', 'Tính tổng tiền trước.'),
  [T(r'\(100\,000-(4\cdot 12\,500+8\,000)=100\,000-58\,000=42\,000\) VND.', r'\(100\,000-(4\cdot 12\,500+8\,000)=100\,000-58\,000=42\,000\) đồng.')], T(r'42 000 VND.', r'42 000 đồng.'))

_SETS = sp_g7.BANK(sp_g7.L4_GROUPS, start=1, seeds=(7041, 7042, 7043))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Working strictly left to right</b> without respecting the order: \(2+3\cdot 4=14\), not \(20\).', r'<b>Tính lần lượt từ trái sang phải</b> mà bỏ qua thứ tự: \(2+3\cdot 4=14\), không phải \(20\).'),
 (r'<b>Transposing without changing the sign.</b>', r'<b>Chuyển vế mà không đổi dấu.</b>'),
 (r'<b>\(y-\dfrac{1}{2}=\dfrac{3}{4}\Rightarrow y=\dfrac{3}{4}-\dfrac{1}{2}\)</b> is wrong; \(y=\dfrac{3}{4}+\dfrac{1}{2}=\dfrac{5}{4}\).', r'<b>\(y-\dfrac{1}{2}=\dfrac{3}{4}\Rightarrow y=\dfrac{3}{4}-\dfrac{1}{2}\)</b> là sai; \(y=\dfrac{3}{4}+\dfrac{1}{2}=\dfrac{5}{4}\).'),
 (r'<b>Computing \((3-1)^2\) as \(3^2-1^2\).</b>', r'<b>Tính \((3-1)^2\) thành \(3^2-1^2\).</b>')]
summary = [
 (r'Brackets → powers → \(\times\div\) → \(+-\) (left to right).', r'Ngoặc → lũy thừa → nhân chia → cộng trừ (từ trái sang phải).'),
 (r'Transposition: move a term to the other side and change its sign.', r'Chuyển vế: chuyển số hạng sang vế kia và đổi dấu.'),
 (r'Key English: order of operations, transpose, isolate, unknown number.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[thứ tự thực hiện các phép tính]], [[chuyển vế]], [[đưa ẩn về một vế]], [[số chưa biết]].')]
checks = [
 (r'I can apply the order of operations.', r'Em thực hiện đúng thứ tự các phép tính.'),
 (r'I can find \(x\) by transposing.', r'Em tìm được \(x\) bằng quy tắc chuyển vế.'),
 (r'I can write one expression for a word problem.', r'Em lập được một biểu thức cho bài toán thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Order of Operations. Transposition', title_vi='Thứ tự thực hiện các phép tính. Quy tắc chuyển vế', topic=TOPIC,
       folder='rational-numbers', file='order-of-operations', catalog_title_vi='Thứ tự thực hiện các phép tính. Quy tắc chuyển vế',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Order of operations with rational numbers; transposition rule.', level='Basic', minutes=45,
       description_vi='Bài 4 – Thứ tự thực hiện các phép tính; quy tắc chuyển vế.',
       tags_vi=['thứ tự phép tính', 'chuyển vế'],
       prerequisites=['g7-rational-03'], tags=['order of operations', 'transposition'], order=40)
