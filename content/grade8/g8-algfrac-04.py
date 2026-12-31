# -*- coding: utf-8 -*-
"""Nội dung bài g8-algfrac-04 = Toán 8 KNTT, Bài 24: Phép nhân và phép chia phân thức đại số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 6 – Lesson 24 (tr. 93–96). Dấu chia (Q10): Mức 1 ":", Mức 2–3 "÷"."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8e

LID = 'g8-algfrac-04'
CH = 'Phân thức đại số'
TOPIC = ('Algebraic Fractions', CH)
ensure_vocab([
 ('g8-product-frac', 'product (of fractions)', 'tích (phân thức)', CH, 'The product of A/B and C/D is AC/(BD).', ''),
 ('g8-quotient-frac', 'quotient (of fractions)', 'thương (phân thức)', CH, 'The quotient of A/B by C/D is (A/B)·(D/C).', ''),
 ('g8-reciprocal', 'reciprocal (fraction)', 'phân thức nghịch đảo', CH, 'The reciprocal of (x + 1)/x is x/(x + 1).', ''),
 ('g8-cancel', 'cancel common factors', 'rút gọn nhân tử chung', CH, 'Cancel common factors before multiplying.', ''),
])
load_vocab()

from fractions import Fraction as F
assert F(2 * 12 * 18, 12 + 18) == F(72, 5)

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lessons 22–23', 'Bài 22, 23'))
goals = [
 (r'multiply algebraic fractions and simplify;', r'nhân các phân thức và rút gọn;'),
 (r'find the reciprocal of a fraction and divide fractions;', r'tìm [[phân thức nghịch đảo]] và chia phân thức;'),
 (r'simplify expressions with several operations and solve practical problems.', r'biến đổi biểu thức nhiều phép tính và giải bài toán thực tế.')]
vocab = [
 (r'<b>product</b> – \(\dfrac{A}{B}\cdot\dfrac{C}{D}=\dfrac{A\cdot C}{B\cdot D}\).', r'[[Tích|tích (phân thức)]] – \(\dfrac{A}{B}\cdot\dfrac{C}{D}=\dfrac{A\cdot C}{B\cdot D}\).'),
 (r'<b>reciprocal</b> of \(\dfrac{A}{B}\) (\(A\ne 0\)) is \(\dfrac{B}{A}\).', r'[[Phân thức nghịch đảo]] của \(\dfrac{A}{B}\) (\(A\ne 0\)) là \(\dfrac{B}{A}\).'),
 (r'<b>quotient</b> – \(\dfrac{A}{B}\div\dfrac{C}{D}=\dfrac{A}{B}\cdot\dfrac{D}{C}\).', r'[[Thương|thương (phân thức)]] – \(\dfrac{A}{B}:\dfrac{C}{D}=\dfrac{A}{B}\cdot\dfrac{D}{C}\).'),
 (r'<b>cancel common factors</b> – divide a numerator and a denominator by the same factor.', r'[[Rút gọn nhân tử chung]] – chia một tử và một mẫu cho cùng nhân tử.')]
phrases = [
 (r'<b>Multiply the numerators and multiply the denominators.</b>', r'Nhân các tử với nhau, nhân các mẫu với nhau.'),
 (r'<b>Cancel the common factors before multiplying.</b>', r'Rút gọn các nhân tử chung trước khi nhân.'),
 (r'<b>To divide, multiply by the reciprocal.</b>', r'Muốn chia, ta nhân với phân thức nghịch đảo.'),
 (r'<b>The reciprocal of \(\dfrac{x+1}{x}\) is \(\dfrac{x}{x+1}\).</b>', r'Phân thức nghịch đảo của \(\dfrac{x+1}{x}\) là \(\dfrac{x}{x+1}\).')]
review = (T(r'<b>Fractions.</b> \(\dfrac{2}{3}\cdot\dfrac{9}{4}=\dfrac{3}{2}\); \(\dfrac{2}{3}:\dfrac{4}{9}=\dfrac{2}{3}\cdot\dfrac{9}{4}=\dfrac{3}{2}\).', r'<b>Phân số.</b> \(\dfrac{2}{3}\cdot\dfrac{9}{4}=\dfrac{3}{2}\); \(\dfrac{2}{3}:\dfrac{4}{9}=\dfrac{2}{3}\cdot\dfrac{9}{4}=\dfrac{3}{2}\).'))

theory = '<h3>24.1 %s</h3>' % TI('Multiplication', 'Phép nhân')
theory += BOX('mint', ('Rule', 'Quy tắc'),
  T(r'\(\dfrac{A}{B}\cdot\dfrac{C}{D}=\dfrac{A\cdot C}{B\cdot D}\). Factorize and cancel common factors to get the simplest result.', r'\(\dfrac{A}{B}\cdot\dfrac{C}{D}=\dfrac{A\cdot C}{B\cdot D}\). Phân tích thành nhân tử và rút gọn để được kết quả gọn nhất.'),
  T(r'Example: \(\dfrac{x^2-9}{2x}\cdot\dfrac{4x^2}{x+3}=\dfrac{(x-3)(x+3)\cdot 4x^2}{2x(x+3)}=2x(x-3)\).', r'Ví dụ: \(\dfrac{x^2-9}{2x}\cdot\dfrac{4x^2}{x+3}=\dfrac{(x-3)(x+3)\cdot 4x^2}{2x(x+3)}=2x(x-3)\).'),
  T(r'Multiplication is commutative, associative and distributive over addition.', r'Phép nhân có tính chất giao hoán, kết hợp, phân phối đối với phép cộng.'))
theory += '<h3>24.2 %s</h3>' % TI('Division', 'Phép chia')
theory += BOX('blue', ('Reciprocal and division', 'Nghịch đảo và phép chia'),
  T(r'Two fractions are reciprocals if their product is 1. The reciprocal of \(\dfrac{A}{B}\) (\(A\ne 0\)) is \(\dfrac{B}{A}\).', r'Hai phân thức nghịch đảo nhau nếu tích của chúng bằng 1. Nghịch đảo của \(\dfrac{A}{B}\) (\(A\ne 0\)) là \(\dfrac{B}{A}\).'),
  T(r'\(\dfrac{A}{B}\div\dfrac{C}{D}=\dfrac{A}{B}\cdot\dfrac{D}{C}\) (\(\dfrac{C}{D}\ne 0\)).', r'\(\dfrac{A}{B}:\dfrac{C}{D}=\dfrac{A}{B}\cdot\dfrac{D}{C}\) (\(\dfrac{C}{D}\ne 0\)).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'Only the second fraction is turned upside down. The zero polynomial has no reciprocal.', r'Chỉ lật ngược phân thức thứ hai (số chia). Đa thức 0 không có nghịch đảo.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reciprocals', 'Phân thức nghịch đảo'),
  T(r'Find the reciprocals of \(\dfrac{x+2}{x-1}\), \(3x\) and \(-\dfrac{1}{x}\).', r'Tìm phân thức nghịch đảo của \(\dfrac{x+2}{x-1}\), \(3x\) và \(-\dfrac{1}{x}\).'),
  ('Swap numerator and denominator.', 'Đổi chỗ tử và mẫu.'),
  [T(r'\(\dfrac{x-1}{x+2}\); \(\dfrac{1}{3x}\); \(-x\).', r'\(\dfrac{x-1}{x+2}\); \(\dfrac{1}{3x}\); \(-x\).')],
  T(r'\(\dfrac{x-1}{x+2}\), \(\dfrac{1}{3x}\), \(-x\).', r'\(\dfrac{x-1}{x+2}\), \(\dfrac{1}{3x}\), \(-x\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Multiplying monomial fractions', 'Nhân phân thức một hạng tử'),
  T(r'Calculate \(\dfrac{4x^2}{5y}\cdot\dfrac{15y^2}{8x}\).', r'Tính \(\dfrac{4x^2}{5y}\cdot\dfrac{15y^2}{8x}\).'),
  ('Multiply, then simplify.', 'Nhân rồi rút gọn.'),
  [T(r'\(=\dfrac{60x^2y^2}{40xy}=\dfrac{3xy}{2}\).', r'\(=\dfrac{60x^2y^2}{40xy}=\dfrac{3xy}{2}\).')],
  T(r'\(\dfrac{3xy}{2}\).', r'\(\dfrac{3xy}{2}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Dividing', 'Phép chia'),
  T(r'Calculate \(\dfrac{x+3}{2x}\div\dfrac{x^2-9}{4x^2}\).', r'Tính \(\dfrac{x+3}{2x}:\dfrac{x^2-9}{4x^2}\).'),
  ('Multiply by the reciprocal.', 'Nhân với phân thức nghịch đảo.'),
  [T(r'\(=\dfrac{x+3}{2x}\cdot\dfrac{4x^2}{(x-3)(x+3)}=\dfrac{2x}{x-3}\).', r'\(=\dfrac{x+3}{2x}\cdot\dfrac{4x^2}{(x-3)(x+3)}=\dfrac{2x}{x-3}\).')],
  T(r'\(\dfrac{2x}{x-3}\).', r'\(\dfrac{2x}{x-3}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Several operations', 'Nhiều phép tính'),
  T(r'Simplify \(\left(\dfrac{1}{x-1}+\dfrac{1}{x+1}\right)\div\dfrac{2x}{x^2-1}\).', r'Rút gọn \(\left(\dfrac{1}{x-1}+\dfrac{1}{x+1}\right):\dfrac{2x}{x^2-1}\).'),
  ('Brackets first.', 'Trong ngoặc trước.'),
  [T(r'\(\dfrac{1}{x-1}+\dfrac{1}{x+1}=\dfrac{2x}{x^2-1}\).', r'\(\dfrac{1}{x-1}+\dfrac{1}{x+1}=\dfrac{2x}{x^2-1}\).'),
   T(r'\(\dfrac{2x}{x^2-1}\cdot\dfrac{x^2-1}{2x}=1\).', r'\(\dfrac{2x}{x^2-1}\cdot\dfrac{x^2-1}{2x}=1\).')],
  T(r'\(1\).', r'\(1\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Average speed', 'Vận tốc trung bình'),
  T(r'A cyclist rides \(s\) km at \(x\) km/h and returns along the same road at \(y\) km/h. Show that the average speed is \(\dfrac{2xy}{x+y}\) km/h and find it for \(x=12\), \(y=18\).', r'Một người đi xe đạp \(s\) km với vận tốc \(x\) km/h rồi về theo đường cũ với vận tốc \(y\) km/h. Chứng tỏ vận tốc trung bình là \(\dfrac{2xy}{x+y}\) km/h và tính khi \(x=12\), \(y=18\).'),
  ('Average speed = total distance ÷ total time.', 'Vận tốc trung bình = tổng quãng đường : tổng thời gian.'),
  [T(r'Total time: \(\dfrac{s}{x}+\dfrac{s}{y}=\dfrac{s(x+y)}{xy}\).', r'Tổng thời gian: \(\dfrac{s}{x}+\dfrac{s}{y}=\dfrac{s(x+y)}{xy}\).'),
   T(r'Average speed: \(2s\div\dfrac{s(x+y)}{xy}=\dfrac{2xy}{x+y}\); with \(x=12\), \(y=18\): \(\dfrac{432}{30}=14.4\) km/h.', r'Vận tốc trung bình: \(2s:\dfrac{s(x+y)}{xy}=\dfrac{2xy}{x+y}\); với \(x=12\), \(y=18\): \(\dfrac{432}{30}=14{,}4\) km/h.')],
  T(r'14.4 km/h (not 15 km/h).', r'14,4 km/h (không phải 15 km/h).'))

_SETS = sp_g8e.BANK(sp_g8e.L24_GROUPS, start=1, seeds=(8241, 8242, 8243))
practice = LEVEL_PRACTICE(sp_g8e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Inverting the wrong fraction.</b> In \(\dfrac{A}{B}\div\dfrac{C}{D}\), invert \(\dfrac{C}{D}\) only.', r'<b>Lật nhầm phân thức.</b> Trong \(\dfrac{A}{B}:\dfrac{C}{D}\), chỉ lật \(\dfrac{C}{D}\).'),
 (r'<b>Cancelling terms.</b> Cancel factors only, after factorizing.', r'<b>Gạch hạng tử.</b> Chỉ rút gọn nhân tử, sau khi đã phân tích.'),
 (r'<b>Reciprocal of a sum.</b> The reciprocal of \(x+1\) is \(\dfrac{1}{x+1}\), not \(\dfrac{1}{x}+1\).', r'<b>Nghịch đảo của một tổng.</b> Nghịch đảo của \(x+1\) là \(\dfrac{1}{x+1}\), không phải \(\dfrac{1}{x}+1\).'),
 (r'<b>Averaging speeds.</b> The average speed of a round trip is not \(\dfrac{x+y}{2}\).', r'<b>Lấy trung bình cộng vận tốc.</b> Vận tốc trung bình cả đi và về không phải \(\dfrac{x+y}{2}\).')]
summary = [
 (r'\(\dfrac{A}{B}\cdot\dfrac{C}{D}=\dfrac{AC}{BD}\); cancel common factors.', r'\(\dfrac{A}{B}\cdot\dfrac{C}{D}=\dfrac{AC}{BD}\); rút gọn nhân tử chung.'),
 (r'Reciprocal of \(\dfrac{A}{B}\): \(\dfrac{B}{A}\); \(\dfrac{A}{B}\div\dfrac{C}{D}=\dfrac{A}{B}\cdot\dfrac{D}{C}\).', r'Nghịch đảo của \(\dfrac{A}{B}\): \(\dfrac{B}{A}\); \(\dfrac{A}{B}:\dfrac{C}{D}=\dfrac{A}{B}\cdot\dfrac{D}{C}\).'),
 (r'Order of operations: brackets, then multiplication and division, then addition and subtraction.', r'Thứ tự thực hiện: trong ngoặc, rồi nhân chia, rồi cộng trừ.'),
 (r'Key English: product, quotient, reciprocal, cancel common factors.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tích|tích (phân thức)]], [[thương|thương (phân thức)]], [[phân thức nghịch đảo]], [[rút gọn nhân tử chung]].')]
checks = [
 (r'I can multiply fractions and simplify.', r'Em nhân được các phân thức và rút gọn.'),
 (r'I can find reciprocals and divide fractions.', r'Em tìm được phân thức nghịch đảo và chia phân thức.'),
 (r'I can simplify expressions with several operations.', r'Em biến đổi được biểu thức nhiều phép tính.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Multiplication and Division of Algebraic Fractions', title_vi='Phép nhân và phép chia phân thức đại số', topic=TOPIC,
       folder='algebraic-fractions', file='multiplying-dividing', catalog_title_vi='Phép nhân và phép chia phân thức đại số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Multiplying and dividing algebraic fractions; reciprocals.', level='Intermediate', minutes=45,
       description_vi='Bài 24 – Nhân, chia phân thức; phân thức nghịch đảo; biểu thức nhiều phép tính.',
       tags_vi=['nhân phân thức', 'chia phân thức'],
       prerequisites=['g8-algfrac-03'], tags=['multiply fractions', 'divide fractions', 'reciprocal'], order=240)
