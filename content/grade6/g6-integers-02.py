# -*- coding: utf-8 -*-
"""Nội dung bài g6-integers-02 = Toán 6 KNTT, Bài 14: Phép cộng và phép trừ số nguyên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 3 – Lesson 14."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import NUMLINE
import sp_g6b

LID = 'g6-integers-02'
CH = 'Số nguyên'
TOPIC = ('Integers', CH)
ensure_vocab([
 ('g6-same-sign', 'with the same sign', 'cùng dấu', CH, '−24 and −10 are integers with the same sign.', ''),
 ('g6-diff-sign', 'with different signs', 'khác dấu', CH, '−24 and 10 are integers with different signs.', ''),
])
load_vocab()
assert 25 + (-18) == 7 and (-7) - 8 == -15 and 137 + (-40) + 2020 + (-157) == 1960 and -120 + 35 == -85 and 120000 - 75000 - 30000 + 50000 == 65000

F_NL = NUMLINE(-6, 4, 1, pts=[(-4, 'M'), (3, 'N')], cap=('\\((-4)+7=3\\): start at \\(-4\\) and move 7 units to the right.', '\\((-4)+7=3\\): xuất phát từ \\(-4\\), di chuyển 7 đơn vị sang phải.'), px=520, u=1.0)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('The set of integers (Lesson 13)', 'Tập hợp các số nguyên (Bài 13)'))
goals = [
 (r'add two integers with the same sign or with different signs;', r'cộng hai số nguyên [[cùng dấu]], [[khác dấu]];'),
 (r'subtract integers by adding the opposite;', r'trừ hai số nguyên bằng cách cộng với [[số đối]];'),
 (r'use the properties of addition and solve real problems (temperature, depth, money).', r'vận dụng tính chất của phép cộng; giải bài toán thực tế (nhiệt độ, độ sâu, tiền).')]
vocab = [
 (r'<b>add integers</b>, <b>subtract integers</b>, <b>sum</b>, <b>difference</b>.', r'Cộng, trừ các số nguyên; [[tổng]], [[hiệu]].'),
 (r'<b>with the same sign</b>, <b>with different signs</b>, <b>opposite number</b>.', r'[[Cùng dấu]], [[khác dấu]], [[số đối]].'),
 (r'<b>commutative</b>, <b>associative</b> properties.', r'[[Tính chất giao hoán]], [[tính chất kết hợp]].')]
phrases = [
 (r'<b>For integers with the same sign, add the numbers without their signs and keep the common sign.</b>', r'Cộng hai số nguyên cùng dấu: cộng phần số tự nhiên của chúng rồi đặt dấu chung.'),
 (r'<b>Subtracting an integer is the same as adding its opposite.</b>', r'Trừ một số nguyên là cộng với số đối của nó.'),
 (r'<b>The temperature dropped by 8 °C.</b>', r'Nhiệt độ giảm 8 °C.')]
review = T(r'<b>Lesson 13.</b> Opposite numbers \(a\) and \(-a\); the number line.', r'<b>Bài 13.</b> Hai số đối \(a\) và \(-a\); trục số.')

theory = '<h3>14.1 %s</h3>' % TI('Adding integers', 'Cộng hai số nguyên')
theory += BOX('blue', ('Rules', 'Quy tắc'),
  T(r'<b>Same sign:</b> add the numbers without their signs and keep the common sign: \((-7)+(-8)=-(7+8)=-15\).', r'<b>Cùng dấu:</b> cộng phần số tự nhiên rồi đặt dấu chung trước kết quả: \((-7)+(-8)=-(7+8)=-15\).'),
  T(r'<b>Different signs:</b> subtract the smaller number (without sign) from the larger one and keep the sign of the number with the larger part: \(25+(-18)=7\), \((-25)+18=-7\). Opposite numbers add to 0: \(a+(-a)=0\).', r'<b>Khác dấu:</b> lấy phần số tự nhiên lớn trừ phần số tự nhiên nhỏ, đặt trước kết quả dấu của số có phần số tự nhiên lớn hơn: \(25+(-18)=7\), \((-25)+18=-7\). Hai số đối có tổng bằng 0: \(a+(-a)=0\).'), F_NL,
  T(r'Addition of integers is commutative and associative; \(a+0=a\). We can group terms to calculate quickly.', r'Phép cộng số nguyên có tính chất giao hoán, kết hợp; \(a+0=a\). Có thể nhóm các số hạng để tính nhanh.'))
theory += '<h3>14.2 %s</h3>' % TI('Subtracting integers', 'Phép trừ hai số nguyên')
theory += BOX('mint', ('Subtract = add the opposite', 'Trừ là cộng với số đối'),
  T(r'\(a-b=a+(-b)\). Examples: \((-7)-8=(-7)+(-8)=-15\); \(18-(-27)=18+27=45\). Subtraction is always possible in \(\mathbb{Z}\).', r'\(a-b=a+(-b)\). Ví dụ: \((-7)-8=(-7)+(-8)=-15\); \(18-(-27)=18+27=45\). Trong \(\mathbb{Z}\), phép trừ luôn thực hiện được.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Adding', 'Cộng hai số nguyên'),
  T(r'Calculate: a) \((-24)+(-37)\); b) \(25+(-18)\); c) \(46+(-59)\).', r'Tính: a) \((-24)+(-37)\); b) \(25+(-18)\); c) \(46+(-59)\).'),
  ('Same sign or different signs?', 'Cùng dấu hay khác dấu?'),
  [T(r'a) Same sign: \(-(24+37)=-61\).', r'a) Cùng dấu: \(-(24+37)=-61\).'),
   T(r'b) \(25\gt 18\): \(25-18=7\), positive: 7. c) \(59\gt 46\): \(59-46=13\), negative: \(-13\).', r'b) \(25\gt 18\): \(25-18=7\), mang dấu dương: 7. c) \(59\gt 46\): \(59-46=13\), mang dấu âm: \(-13\).')],
  T(r'\(-61\); \(7\); \(-13\).', r'\(-61\); \(7\); \(-13\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Subtracting', 'Phép trừ'),
  T(r'Calculate: a) \(18-(-27)\); b) \((-35)-16\); c) \((-12)-(-30)\).', r'Tính: a) \(18-(-27)\); b) \((-35)-16\); c) \((-12)-(-30)\).'),
  ('Change subtraction into adding the opposite.', 'Chuyển phép trừ thành cộng với số đối.'),
  [T(r'a) \(18+27=45\). b) \((-35)+(-16)=-51\).', r'a) \(18+27=45\). b) \((-35)+(-16)=-51\).'),
   T(r'c) \((-12)+30=18\).', r'c) \((-12)+30=18\).')],
  T(r'\(45\); \(-51\); \(18\).', r'\(45\); \(-51\); \(18\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Calculate quickly', 'Tính nhanh'),
  T(r'Calculate quickly: a) \(137+(-40)+2020+(-157)\); b) \((-18)+35-22+45\).', r'Tính nhanh: a) \(137+(-40)+2020+(-157)\); b) \((-18)+35-22+45\).'),
  ('Group numbers that make round results.', 'Nhóm các số có tổng tròn.'),
  [T(r'a) \([137+(-157)]+[(-40)+2020]=(-20)+1980=1960\).', r'a) \([137+(-157)]+[(-40)+2020]=(-20)+1980=1960\).'),
   T(r'b) \([(-18)+(-22)]+(35+45)=(-40)+80=40\).', r'b) \([(-18)+(-22)]+(35+45)=(-40)+80=40\).')],
  T(r'1960; 40.', r'1960; 40.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Temperature and depth', 'Nhiệt độ và độ sâu'),
  T(r'a) At noon the temperature was \(-7\) °C. By midnight it had dropped by 8 °C. What was the temperature at midnight? b) A submarine is at \(-120\) m and rises 35 m. Where is it now? Is it still below sea level?', r'a) Buổi trưa nhiệt độ là \(-7\) °C. Đến nửa đêm nhiệt độ giảm 8 °C. Nhiệt độ lúc nửa đêm là bao nhiêu? b) Một tàu ngầm ở độ cao \(-120\) m rồi nổi lên 35 m. Tàu ở độ cao nào? Tàu còn ở dưới mực nước biển không?'),
  ('Dropping: subtract; rising: add.', 'Giảm: trừ; tăng, nổi lên: cộng.'),
  [T(r'a) \((-7)-8=(-7)+(-8)=-15\) °C.', r'a) \((-7)-8=(-7)+(-8)=-15\) °C.'),
   T(r'b) \((-120)+35=-85\) m; \(-85\lt 0\), still below sea level.', r'b) \((-120)+35=-85\) m; \(-85\lt 0\) nên tàu vẫn ở dưới mực nước biển.')],
  T(r'\(-15\) °C; \(-85\) m, yes.', r'\(-15\) °C; \(-85\) m, có.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Lan’s account', 'Tài khoản của Lan'),
  T(r'During one day Lan’s account changes by \(+120\,000\), \(-75\,000\), \(-30\,000\), \(+50\,000\) VND. a) Write one expression for the total change and calculate it. b) Is it an increase or a decrease? c) “The sum of two integers with different signs is always negative” – true or false?', r'Trong một ngày, tài khoản của Lan thay đổi: \(+120\,000\); \(-75\,000\); \(-30\,000\); \(+50\,000\) đồng. a) Viết một biểu thức biểu diễn tổng thay đổi và tính. b) Đó là tăng hay giảm? c) “Tổng của hai số nguyên khác dấu luôn là số âm” – đúng hay sai?'),
  ('Add all the changes.', 'Cộng tất cả các thay đổi.'),
  [T(r'a) \(120\,000+(-75\,000)+(-30\,000)+50\,000=65\,000\) VND.', r'a) \(120\,000+(-75\,000)+(-30\,000)+50\,000=65\,000\) đồng.'),
   T(r'b) \(65\,000\gt 0\): an increase. c) False: \(7+(-3)=4\gt 0\).', r'b) \(65\,000\gt 0\): tăng. c) Sai: \(7+(-3)=4\gt 0\).')],
  T(r'\(65\,000\) VND, an increase; false.', r'\(65\,000\) đồng, tăng; sai.'))

_SETS = sp_g6b.BANK(sp_g6b.L14_GROUPS, start=1, seeds=(6141, 6142, 6143))
practice = LEVEL_PRACTICE(sp_g6b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>\((-5)+(-8)=13\)?</b> No: same sign negative, so \(-13\).', r'<b>\((-5)+(-8)=13\)?</b> Sai: hai số cùng dấu âm nên tổng là \(-13\).'),
 (r'<b>\((-4)-6=(-4)+6\)?</b> No: subtract 6 means add \(-6\): \((-4)+(-6)=-10\).', r'<b>\((-4)-6=(-4)+6\)?</b> Sai: trừ 6 là cộng với \(-6\): \((-4)+(-6)=-10\).'),
 (r'<b>Wrong sign with different signs:</b> \(46+(-59)\) takes the sign of \(-59\): \(-13\).', r'<b>Sai dấu khi khác dấu:</b> \(46+(-59)\) mang dấu của \(-59\): \(-13\).')]
summary = [
 (r'Same sign: add and keep the sign. Different signs: subtract and take the sign of the larger part.', r'Cùng dấu: cộng rồi giữ dấu chung. Khác dấu: trừ rồi lấy dấu của số có phần số tự nhiên lớn hơn.'),
 (r'\(a-b=a+(-b)\); \(a+(-a)=0\).', r'\(a-b=a+(-b)\); \(a+(-a)=0\).'),
 (r'Group opposite numbers and round sums to calculate quickly.', r'Nhóm các số đối, các số có tổng tròn để tính nhanh.'),
 (r'Key English: add, subtract, same sign, different signs, opposite number.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[cùng dấu]], [[khác dấu]], [[số đối]], [[tổng]], [[hiệu]].')]
checks = [
 (r'I can add integers with the same or different signs.', r'Em cộng được hai số nguyên cùng dấu, khác dấu.'),
 (r'I can subtract integers.', r'Em trừ được hai số nguyên.'),
 (r'I can solve real problems with integers.', r'Em giải được bài toán thực tế với số nguyên.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Addition and Subtraction of Integers', title_vi='Phép cộng và phép trừ số nguyên', topic=TOPIC,
       folder='integers', file='add-subtract-integers', catalog_title_vi='Phép cộng và phép trừ số nguyên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Adding integers with the same and different signs; subtraction as adding the opposite; properties; real problems.', level='Basic', minutes=90,
       description_vi='Bài 14 – Cộng hai số nguyên cùng dấu, khác dấu; trừ là cộng với số đối; tính chất; bài toán thực tế.',
       tags_vi=['cộng số nguyên', 'trừ số nguyên'], prerequisites=['g6-integers-01'], tags=['add integers', 'subtract integers'], order=140)
