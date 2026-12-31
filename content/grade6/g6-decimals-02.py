# -*- coding: utf-8 -*-
"""Nội dung bài g6-decimals-02 = Toán 6 KNTT, Bài 29: Tính toán với số thập phân – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 7 – Lesson 29."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6f

LID = 'g6-decimals-02'
CH = 'Số thập phân'
TOPIC = ('Decimals', CH)
ensure_vocab([
 ('g6-operation', 'operation', 'phép tính', CH, 'There are four common operations: +, −, ×, ÷.', ''),
 ('g6-dec-places', 'decimal places', 'chữ số ở phần thập phân', CH, '4.1 and 2.5 have two decimal places in total.', ''),
])
load_vocab()
from decimal import Decimal as Dc
assert Dc('3.45') - Dc('5.7') + Dc('8.55') == Dc('6.3') and Dc('4.1') * Dc('2.5') == Dc('10.25') and Dc('-5.25') / Dc('1.5') == Dc('-3.5')
assert Dc('-1.5') - Dc('0.8') + Dc('0.45') == Dc('-1.85') and (Dc('2.5') + Dc('1.4') + Dc('3.2')) * 25000 == 177500

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Decimals (Lesson 28); integers (Chapter 3)', 'Số thập phân (Bài 28); số nguyên (Chương 3)'))
goals = [
 (r'add, subtract, multiply and divide decimals, including negative decimals;', r'cộng, trừ, nhân, chia số thập phân, kể cả số thập phân âm;'),
 (r'use properties of operations and the order of operations to calculate quickly;', r'vận dụng tính chất các [[phép tính]] và thứ tự thực hiện phép tính để tính nhanh;'),
 (r'solve real problems with decimals (heights, masses, money).', r'giải bài toán thực tế với số thập phân (độ cao, khối lượng, tiền).')]
vocab = [
 (r'<b>operation</b>, <b>sum</b>, <b>difference</b>, <b>product</b>, <b>quotient</b>.', r'[[Phép tính]], [[tổng]], [[hiệu]], [[tích|tích (của phép nhân)]], [[thương]].'),
 (r'<b>same sign</b>, <b>different signs</b>, <b>opposite number</b>.', r'[[Cùng dấu]], [[khác dấu]], [[số đối]].'),
 (r'<b>decimal places</b>, <b>line up the decimal points</b>.', r'[[Chữ số ở phần thập phân]], đặt thẳng cột dấu phẩy.')]
phrases = [
 (r'<b>Line up the decimal points.</b>', r'Đặt các dấu phẩy thẳng cột.'),
 (r'<b>How many decimal places are there in the two factors altogether?</b>', r'Hai thừa số có tất cả bao nhiêu chữ số ở phần thập phân?'),
 (r'<b>Move the decimal point one place to the right in both numbers.</b>', r'Dời dấu phẩy ở cả hai số sang phải một chữ số.')]
review = T(r'<b>Chapter 3.</b> Sign rules for integers. <b>Lesson 28.</b> Places of decimals.', r'<b>Chương 3.</b> Quy tắc dấu với số nguyên. <b>Bài 28.</b> Các hàng của số thập phân.')

theory = '<h3>29.1 %s</h3>' % TI('Adding and subtracting', 'Cộng, trừ số thập phân')
theory += BOX('blue', ('Rules', 'Quy tắc'),
  T(r'Add and subtract like positive decimals (line up the points), using the same sign rules as for integers: \((-2.5)+(-1.2)=-3.7\); \(-1.2+3.4=2.2\). To subtract, add the opposite: \(a-b=a+(-b)\).', r'Cộng, trừ như với số thập phân dương (đặt thẳng cột dấu phẩy) và dùng quy tắc dấu như với số nguyên: \((-2{,}5)+(-1{,}2)=-3{,}7\); \(-1{,}2+3{,}4=2{,}2\). Trừ là cộng với số đối: \(a-b=a+(-b)\).'),
  T(r'Commutative and associative properties help to calculate quickly: \(3.45-5.7+8.55=(3.45+8.55)-5.7=12-5.7=6.3\).', r'Các tính chất giao hoán, kết hợp giúp tính nhanh: \(3{,}45-5{,}7+8{,}55=(3{,}45+8{,}55)-5{,}7=12-5{,}7=6{,}3\).'))
theory += '<h3>29.2 %s</h3>' % TI('Multiplying and dividing', 'Nhân, chia số thập phân')
theory += BOX('mint', ('Rules', 'Quy tắc'),
  T(r'<b>Multiply:</b> multiply as natural numbers, then give the product as many decimal places as the two factors have altogether: \(4.1\cdot 2.5\): \(41\cdot 25=1025\), two decimal places, \(10.25\).', r'<b>Nhân:</b> nhân như số tự nhiên, rồi đặt dấu phẩy sao cho phần thập phân của tích có số chữ số bằng tổng số chữ số ở phần thập phân của hai thừa số: \(4{,}1\cdot 2{,}5\): \(41\cdot 25=1025\), hai chữ số thập phân, \(10{,}25\).'),
  T(r'<b>Divide by a decimal:</b> move the decimal point of the divisor and of the dividend the same number of places to the right so that the divisor is a natural number: \(-5.25\div 1.5=-52.5\div 15=-3.5\).', r'<b>Chia cho số thập phân:</b> dời dấu phẩy ở số chia và số bị chia sang phải cùng một số chữ số để số chia là số tự nhiên: \(-5{,}25:1{,}5=-52{,}5:15=-3{,}5\).'),
  T(r'Signs: same signs → positive; different signs → negative.', r'Dấu: cùng dấu → dương; khác dấu → âm.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Adding', 'Cộng, trừ'),
  T(r'Calculate: a) \((-2.5)+(-1.25)\); b) \(-1.2+3.4\); c) \(4.6-7.15\).', r'Tính: a) \((-2{,}5)+(-1{,}25)\); b) \(-1{,}2+3{,}4\); c) \(4{,}6-7{,}15\).'),
  ('Sign rules as for integers.', 'Quy tắc dấu như với số nguyên.'),
  [T(r'a) \(-(2.5+1.25)=-3.75\). b) \(3.4-1.2=2.2\).', r'a) \(-(2{,}5+1{,}25)=-3{,}75\). b) \(3{,}4-1{,}2=2{,}2\).'),
   T(r'c) \(4.6+(-7.15)=-(7.15-4.6)=-2.55\).', r'c) \(4{,}6+(-7{,}15)=-(7{,}15-4{,}6)=-2{,}55\).')],
  T(r'\(-3.75\); \(2.2\); \(-2.55\).', r'\(-3{,}75\); \(2{,}2\); \(-2{,}55\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Multiplying and dividing', 'Nhân, chia'),
  T(r'Calculate: a) \((-4.1)\cdot(-2.5)\); b) \(-5.25\div 1.5\); c) \(0.36\div(-0.04)\).', r'Tính: a) \((-4{,}1)\cdot(-2{,}5)\); b) \(-5{,}25:1{,}5\); c) \(0{,}36:(-0{,}04)\).'),
  ('Count decimal places; make the divisor a natural number.', 'Đếm chữ số thập phân; làm cho số chia thành số tự nhiên.'),
  [T(r'a) \(41\cdot 25=1025\) → \(10.25\); same signs: \(10.25\). b) \(-52.5\div 15=-3.5\).', r'a) \(41\cdot 25=1025\) → \(10{,}25\); cùng dấu: \(10{,}25\). b) \(-52{,}5:15=-3{,}5\).'),
   T(r'c) \(36\div(-4)=-9\).', r'c) \(36:(-4)=-9\).')],
  T(r'\(10.25\); \(-3.5\); \(-9\).', r'\(10{,}25\); \(-3{,}5\); \(-9\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Quickly and in order', 'Tính nhanh, đúng thứ tự'),
  T(r'Calculate: a) \(3.45-5.7+8.55\); b) \(-3.6\div(-1.2)+2.5\cdot(-2)\).', r'Tính: a) \(3{,}45-5{,}7+8{,}55\); b) \(-3{,}6:(-1{,}2)+2{,}5\cdot(-2)\).'),
  ('Group terms; multiplication and division first.', 'Nhóm số hạng; nhân chia trước.'),
  [T(r'a) \((3.45+8.55)-5.7=12-5.7=6.3\).', r'a) \((3{,}45+8{,}55)-5{,}7=12-5{,}7=6{,}3\).'),
   T(r'b) \(3+(-5)=-2\). (Mistake to avoid: adding \(3+2.5\) before multiplying.)', r'b) \(3+(-5)=-2\). (Tránh lỗi: cộng \(3+2{,}5\) trước khi nhân.)')],
  T(r'\(6.3\); \(-2\).', r'\(6{,}3\); \(-2\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A submarine', 'Tàu ngầm'),
  T(r'A submarine is at \(-1.5\) km relative to sea level. It dives another \(0.8\) km, then rises \(0.45\) km. Where is it now?', r'Một tàu ngầm ở độ cao \(-1{,}5\) km so với mực nước biển. Tàu lặn xuống thêm \(0{,}8\) km rồi nổi lên \(0{,}45\) km. Bây giờ tàu ở độ cao nào?'),
  ('Diving: subtract; rising: add.', 'Lặn xuống: trừ; nổi lên: cộng.'),
  [T(r'\(-1.5-0.8+0.45=-2.3+0.45=-1.85\) km.', r'\(-1{,}5-0{,}8+0{,}45=-2{,}3+0{,}45=-1{,}85\) km.')],
  T(r'\(-1.85\) km.', r'\(-1{,}85\) km.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Fruit shopping', 'Mua hoa quả'),
  T(r'Mai buys \(2.5\) kg of apples, \(1.4\) kg of oranges and \(3.2\) kg of bananas, all at \(25\,000\) VND per kilogram. a) How many kilograms does she buy? b) How much does she pay?', r'Bạn Mai mua \(2{,}5\) kg táo, \(1{,}4\) kg cam và \(3{,}2\) kg chuối, cùng giá \(25\,000\) đồng mỗi ki-lô-gam. a) Bạn mua tất cả bao nhiêu ki-lô-gam? b) Bạn phải trả bao nhiêu tiền?'),
  ('Add the masses, then multiply by the price.', 'Cộng khối lượng rồi nhân với giá tiền.'),
  [T(r'a) \(2.5+1.4+3.2=7.1\) kg.', r'a) \(2{,}5+1{,}4+3{,}2=7{,}1\) kg.'),
   T(r'b) \(7.1\cdot 25\,000=177\,500\) VND.', r'b) \(7{,}1\cdot 25\,000=177\,500\) đồng.')],
  T(r'\(7.1\) kg; \(177\,500\) VND.', r'\(7{,}1\) kg; \(177\,500\) đồng.'))

_SETS = sp_g6f.BANK(sp_g6f.L29_GROUPS, start=1, seeds=(6291, 6292, 6293))
practice = LEVEL_PRACTICE(sp_g6f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong number of decimal places:</b> \(0.2\cdot 0.3=0.06\), not \(0.6\).', r'<b>Sai số chữ số thập phân:</b> \(0{,}2\cdot 0{,}3=0{,}06\), không phải \(0{,}6\).'),
 (r'<b>Lining up the last digits instead of the points:</b> \(4.6-7.15\): write \(4.60\) under \(7.15\).', r'<b>Đặt thẳng cột chữ số cuối thay vì dấu phẩy:</b> \(4{,}6-7{,}15\): viết \(4{,}60\) thẳng cột với \(7{,}15\).'),
 (r'<b>Order of operations:</b> in \(3+2.5\cdot(-2)\), multiply first: \(3+(-5)=-2\).', r'<b>Thứ tự thực hiện:</b> trong \(3+2{,}5\cdot(-2)\), nhân trước: \(3+(-5)=-2\).')]
summary = [
 (r'Add/subtract: line up the points; use the sign rules of integers.', r'Cộng, trừ: đặt thẳng cột dấu phẩy; dùng quy tắc dấu của số nguyên.'),
 (r'Multiply: decimal places of the product = total decimal places of the factors.', r'Nhân: số chữ số thập phân của tích bằng tổng số chữ số thập phân của hai thừa số.'),
 (r'Divide by a decimal: move both points to the right until the divisor is a natural number.', r'Chia cho số thập phân: dời dấu phẩy ở cả hai số sang phải đến khi số chia là số tự nhiên.'),
 (r'Key English: operation, decimal places, line up, same sign, different signs.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[phép tính]], [[chữ số ở phần thập phân]], [[cùng dấu]], [[khác dấu]].')]
checks = [
 (r'I can add and subtract decimals.', r'Em cộng, trừ được số thập phân.'),
 (r'I can multiply and divide decimals.', r'Em nhân, chia được số thập phân.'),
 (r'I can solve real problems with decimals.', r'Em giải được bài toán thực tế với số thập phân.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Operations on Decimals', title_vi='Tính toán với số thập phân', topic=TOPIC,
       folder='decimals', file='operations-decimals', catalog_title_vi='Tính toán với số thập phân',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Adding, subtracting, multiplying and dividing decimals (including negative decimals); order of operations; real problems.', level='Basic', minutes=90,
       description_vi='Bài 29 – Cộng, trừ, nhân, chia số thập phân (kể cả số âm); thứ tự thực hiện phép tính; bài toán thực tế.',
       tags_vi=['tính toán số thập phân'], prerequisites=['g6-decimals-01'], tags=['decimal operations'], order=290)
