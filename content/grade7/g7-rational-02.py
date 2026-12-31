# -*- coding: utf-8 -*-
"""Nội dung bài g7-rational-02 = Toán 7 KNTT, Bài 2: Cộng, trừ, nhân, chia số hữu tỉ – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 1 – Lesson 2 (tr. 10–12)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fractions import Fraction as F

LID = 'g7-rational-02'
CH = 'Số hữu tỉ'
TOPIC = ('Rational Numbers', CH)
ensure_vocab([
 ('g7-operation', 'operation', 'phép toán', CH, 'Addition, subtraction, multiplication and division are operations.', ''),
 ('g7-reciprocal', 'reciprocal', 'số nghịch đảo', CH, 'The reciprocal of −2/5 is −5/2.', '\\(\\dfrac{1}{a}\\)'),
 ('g7-brackets', 'brackets', 'dấu ngoặc', CH, 'Remove the brackets and change the signs.', ''),
 ('g7-comm', 'commutative property', 'tính chất giao hoán', CH, 'a + b = b + a; a · b = b · a.', ''),
 ('g7-assoc', 'associative property', 'tính chất kết hợp', CH, '(a + b) + c = a + (b + c).', ''),
])
load_vocab()
assert F(-1, 4) + F(7, 8) + F(1, 4) == F(7, 8) and F(3, 5) * (F('-1.5') + F('-3.5')) == -3 and F(-5, 12) / F(2, 3) * F(12, -5) == F(3, 2)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 1; operations on fractions (grade 6)', 'Bài 1; các phép tính với phân số (lớp 6)'))
goals = [
 (r'add, subtract, multiply and divide rational numbers;', r'cộng, trừ, nhân, chia số hữu tỉ;'),
 (r'use the properties of operations and the rules for brackets to calculate quickly;', r'dùng [[tính chất giao hoán]], [[tính chất kết hợp]], [[tính chất phân phối]] và quy tắc [[dấu ngoặc]] để tính nhanh;'),
 (r'solve practical problems with rational numbers.', r'giải bài toán thực tế với số hữu tỉ.')]
vocab = [
 (r'<b>operation</b> – add, subtract, multiply, divide.', r'[[Phép toán]] – cộng, trừ, nhân, chia.'),
 (r'<b>reciprocal</b> – the reciprocal of \(\dfrac{a}{b}\) (\(a, b\ne 0\)) is \(\dfrac{b}{a}\).', r'[[Số nghịch đảo]] – số nghịch đảo của \(\dfrac{a}{b}\) (\(a, b\ne 0\)) là \(\dfrac{b}{a}\).'),
 (r'<b>commutative / associative / distributive property</b>.', r'[[Tính chất giao hoán]], [[tính chất kết hợp]], [[tính chất phân phối]].'),
 (r'<b>brackets</b> – a minus sign before brackets changes every sign inside.', r'[[Dấu ngoặc]] – dấu “−” trước ngoặc làm đổi dấu mọi số hạng trong ngoặc.')]
phrases = [
 (r'<b>Write the decimal as a fraction so that all numbers are fractions.</b>', r'Viết số thập phân dưới dạng phân số để mọi số đều là phân số.'),
 (r'<b>Subtracting a negative number is the same as adding a positive number.</b>', r'Trừ đi một số âm cũng là cộng với một số dương.'),
 (r'<b>Use the distributive property to factor out \(\dfrac{3}{5}\).</b>', r'Dùng tính chất phân phối để đặt \(\dfrac{3}{5}\) ra ngoài.'),
 (r'<b>To divide, multiply by the reciprocal.</b>', r'Để chia, ta nhân với số nghịch đảo.')]
review = (T(r'<b>Lesson 1.</b> Every rational number can be written as a fraction \(\dfrac{a}{b}\) (\(b\ne 0\)).', r'<b>Bài 1.</b> Mọi số hữu tỉ đều viết được dưới dạng phân số \(\dfrac{a}{b}\) (\(b\ne 0\)).'))

theory = '<h3>2.1 %s</h3>' % TI('Adding and subtracting', 'Cộng, trừ hai số hữu tỉ')
theory += BOX('blue', ('Rule', 'Quy tắc'),
  T(r'Write the numbers as fractions with the same positive denominator, then add or subtract the numerators: \(\dfrac{a}{m}\pm\dfrac{b}{m}=\dfrac{a\pm b}{m}\). With decimals, you may also calculate as with decimals.', r'Viết các số dưới dạng phân số cùng mẫu dương rồi cộng, trừ các tử: \(\dfrac{a}{m}\pm\dfrac{b}{m}=\dfrac{a\pm b}{m}\). Với số thập phân, có thể tính như với số thập phân.'),
  T(r'<b>Brackets:</b> \(a-(b-c)=a-b+c\); \(a+(b-c)=a+b-c\).', r'<b>Quy tắc dấu ngoặc:</b> \(a-(b-c)=a-b+c\); \(a+(b-c)=a+b-c\).'))
theory += '<h3>2.2 %s</h3>' % TI('Multiplying and dividing', 'Nhân, chia hai số hữu tỉ')
theory += BOX('mint', ('Rule', 'Quy tắc'),
  T(r'\(\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}\); \(\dfrac{a}{b}\div\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\) (\(c\ne 0\)).', r'\(\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}\); \(\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\) (\(c\ne 0\)).'),
  T(r'Properties: commutative, associative, distributive \(a\cdot b+a\cdot c=a\cdot(b+c)\); \(a\cdot 1=a\), \(a\cdot 0=0\).', r'Tính chất: giao hoán, kết hợp, phân phối \(a\cdot b+a\cdot c=a\cdot(b+c)\); \(a\cdot 1=a\), \(a\cdot 0=0\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Adding', 'Phép cộng'),
  T(r'Calculate \(-0.25+\dfrac{7}{8}-\left(-\dfrac{1}{4}\right)\).', r'Tính \(-0{,}25+\dfrac{7}{8}-\left(-\dfrac{1}{4}\right)\).'),
  ('\\(-0.25=-\\dfrac{1}{4}\\).', '\\(-0{,}25=-\\dfrac{1}{4}\\).'),
  [T(r'\(=-\dfrac{1}{4}+\dfrac{7}{8}+\dfrac{1}{4}=\left(-\dfrac{1}{4}+\dfrac{1}{4}\right)+\dfrac{7}{8}=\dfrac{7}{8}\).', r'\(=-\dfrac{1}{4}+\dfrac{7}{8}+\dfrac{1}{4}=\left(-\dfrac{1}{4}+\dfrac{1}{4}\right)+\dfrac{7}{8}=\dfrac{7}{8}\).')],
  T(r'\(\dfrac{7}{8}\).', r'\(\dfrac{7}{8}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Multiplying and dividing', 'Nhân và chia'),
  T(r'Calculate \(-\dfrac{5}{12}\div\dfrac{2}{3}\cdot\dfrac{12}{-5}\).', r'Tính \(-\dfrac{5}{12}:\dfrac{2}{3}\cdot\dfrac{12}{-5}\).'),
  ('Work from left to right.', 'Tính từ trái sang phải.'),
  [T(r'\(=-\dfrac{5}{12}\cdot\dfrac{3}{2}\cdot\left(-\dfrac{12}{5}\right)=\dfrac{5\cdot 3\cdot 12}{12\cdot 2\cdot 5}=\dfrac{3}{2}\).', r'\(=-\dfrac{5}{12}\cdot\dfrac{3}{2}\cdot\left(-\dfrac{12}{5}\right)=\dfrac{5\cdot 3\cdot 12}{12\cdot 2\cdot 5}=\dfrac{3}{2}\).')],
  T(r'\(\dfrac{3}{2}\).', r'\(\dfrac{3}{2}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Distributive property', 'Tính chất phân phối'),
  T(r'Calculate quickly \(\dfrac{3}{5}\cdot(-1.5)+\dfrac{3}{5}\cdot(-3.5)\).', r'Tính nhanh \(\dfrac{3}{5}\cdot(-1{,}5)+\dfrac{3}{5}\cdot(-3{,}5)\).'),
  ('Factor out \\(\\dfrac{3}{5}\\).', 'Đặt \\(\\dfrac{3}{5}\\) ra ngoài.'),
  [T(r'\(=\dfrac{3}{5}\cdot(-1.5-3.5)=\dfrac{3}{5}\cdot(-5)=-3\).', r'\(=\dfrac{3}{5}\cdot(-1{,}5-3{,}5)=\dfrac{3}{5}\cdot(-5)=-3\).')], T(r'\(-3\).', r'\(-3\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Remaining area', 'Diện tích phần còn lại'),
  T(r'A rectangular sheet of dough is 30 cm by 20.5 cm. A rectangle 15 cm by 10.2 cm is cut out. Find the remaining area.', r'Một tấm bột hình chữ nhật kích thước 30 cm × 20,5 cm. Người ta cắt đi một hình chữ nhật 15 cm × 10,2 cm. Tính diện tích phần còn lại.'),
  ('Big area minus small area.', 'Diện tích lớn trừ diện tích nhỏ.'),
  [T(r'\(30\cdot 20.5-15\cdot 10.2=615-153=462\) cm².', r'\(30\cdot 20{,}5-15\cdot 10{,}2=615-153=462\) cm².')], T(r'462 cm².', r'462 cm².'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A hot air balloon', 'Khinh khí cầu'),
  T(r'A hot air balloon is 150.5 m above the ground. It rises at 1.2 m per second for 40 s, then goes down 25.8 m. What is its final height?', r'Một khinh khí cầu ở độ cao 150,5 m. Nó bay lên với tốc độ 1,2 m/giây trong 40 giây, rồi hạ xuống 25,8 m. Hỏi độ cao cuối cùng?'),
  ('Rise \\(1.2\\cdot 40\\) m.', 'Bay lên \\(1{,}2\\cdot 40\\) m.'),
  [T(r'\(150.5+1.2\cdot 40-25.8=150.5+48-25.8=172.7\) m.', r'\(150{,}5+1{,}2\cdot 40-25{,}8=150{,}5+48-25{,}8=172{,}7\) m.')], T(r'172.7 m.', r'172,7 m.'))
assert F('150.5') + F('1.2') * 40 - F('25.8') == F('172.7') and 30 * F('20.5') - 15 * F('10.2') == 462

_SETS = sp_g7.BANK(sp_g7.L2_GROUPS, start=1, seeds=(7021, 7022, 7023))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting to change signs</b> when removing brackets after a minus sign.', r'<b>Quên đổi dấu</b> khi bỏ ngoặc có dấu “−” đằng trước.'),
 (r'<b>Dividing without the reciprocal:</b> \(\dfrac{a}{b}\div\dfrac{c}{d}\ne\dfrac{a\div c}{b\div d}\) in general; multiply by \(\dfrac{d}{c}\).', r'<b>Chia mà không nhân nghịch đảo:</b> phải nhân với \(\dfrac{d}{c}\).'),
 (r'<b>Sign of a product:</b> negative × negative = positive.', r'<b>Dấu của tích:</b> âm nhân âm được dương.'),
 (r'<b>Adding numerators and denominators:</b> \(\dfrac{1}{2}+\dfrac{1}{3}\ne\dfrac{2}{5}\).', r'<b>Cộng tử với tử, mẫu với mẫu:</b> \(\dfrac{1}{2}+\dfrac{1}{3}\ne\dfrac{2}{5}\).')]
summary = [
 (r'Add/subtract: common positive denominator. Multiply: numerators × numerators, denominators × denominators. Divide: multiply by the reciprocal.', r'Cộng, trừ: quy đồng mẫu dương. Nhân: tử nhân tử, mẫu nhân mẫu. Chia: nhân với số nghịch đảo.'),
 (r'\(a-(b-c)=a-b+c\); \(a\cdot b+a\cdot c=a\cdot(b+c)\).', r'\(a-(b-c)=a-b+c\); \(a\cdot b+a\cdot c=a\cdot(b+c)\).'),
 (r'Key English: operation, reciprocal, brackets, commutative, associative, distributive property.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[phép toán]], [[số nghịch đảo]], [[dấu ngoặc]], [[tính chất giao hoán]], [[tính chất kết hợp]], [[tính chất phân phối]].')]
checks = [
 (r'I can add, subtract, multiply and divide rational numbers.', r'Em cộng, trừ, nhân, chia được số hữu tỉ.'),
 (r'I can use properties and brackets to calculate quickly.', r'Em dùng được tính chất và quy tắc dấu ngoặc để tính nhanh.'),
 (r'I can solve practical problems.', r'Em giải được bài toán thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Operations on Rational Numbers', title_vi='Cộng, trừ, nhân, chia số hữu tỉ', topic=TOPIC,
       folder='rational-numbers', file='operations', catalog_title_vi='Cộng, trừ, nhân, chia số hữu tỉ',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Adding, subtracting, multiplying and dividing rational numbers; properties; brackets.', level='Basic', minutes=45,
       description_vi='Bài 2 – Cộng, trừ, nhân, chia số hữu tỉ; tính chất của phép toán; quy tắc dấu ngoặc.',
       tags_vi=['số hữu tỉ', 'phép tính'],
       prerequisites=['g7-rational-01'], tags=['rational numbers', 'operations'], order=20)
