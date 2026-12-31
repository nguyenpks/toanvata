# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-04 = Toán 6 KNTT, Bài 4: Phép cộng và phép trừ số tự nhiên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 4."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6

LID = 'g6-natural-04'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-addend', 'addend', 'số hạng (của tổng)', CH, 'In 5 + 3 = 8, 5 and 3 are addends.', ''),
 ('g6-sum', 'sum', 'tổng', CH, 'In 5 + 3 = 8, 8 is the sum.', ''),
 ('g6-minuend', 'minuend', 'số bị trừ', CH, 'In 9 − 4 = 5, 9 is the minuend.', ''),
 ('g6-subtrahend', 'subtrahend', 'số trừ', CH, 'In 9 − 4 = 5, 4 is the subtrahend.', ''),
 ('g6-mental', 'mental calculation', 'tính nhẩm', CH, 'Use mental calculation: 97 + 35 = 100 + 32.', ''),
])
load_vocab()
assert 285 + 15 + 115 == 415 and 46 + 17 + 54 == 117 and 97 + 158 == 255 and 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 == 55
assert 135000 - 45000 - 28000 == 62000 and 865 - (300 + 247) == 318

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Order of natural numbers (Lesson 3)', 'Thứ tự trong tập hợp các số tự nhiên (Bài 3)'))
goals = [
 (r'name the terms of an addition and a subtraction;', r'gọi tên các thành phần của phép cộng, phép trừ ([[số hạng (của tổng)|số hạng]], [[tổng]], [[số bị trừ]], [[số trừ]], [[hiệu]]);'),
 (r'use the commutative and associative properties to calculate quickly;', r'vận dụng [[tính chất giao hoán]], [[tính chất kết hợp]] để [[tính nhẩm]], tính nhanh;'),
 (r'find an unknown number and solve word problems with addition and subtraction.', r'tìm số chưa biết và giải bài toán thực tế có phép cộng, phép trừ.')]
vocab = [
 (r'<b>addend + addend = sum</b>: \(5+3=8\).', r'[[Số hạng|số hạng (của tổng)]] + số hạng = [[tổng]]: \(5+3=8\).'),
 (r'<b>minuend − subtrahend = difference</b>: \(9-4=5\).', r'[[Số bị trừ]] − [[số trừ]] = [[hiệu]]: \(9-4=5\).'),
 (r'<b>commutative property</b>, <b>associative property</b>, <b>mental calculation</b>.', r'[[Tính chất giao hoán]], [[tính chất kết hợp]], [[tính nhẩm]].')]
phrases = [
 (r'<b>Add 285 and 115 first, because they make a round number.</b>', r'Cộng 285 với 115 trước vì tổng của chúng là số tròn trăm.'),
 (r'<b>To find an unknown addend, subtract the known addend from the sum.</b>', r'Muốn tìm số hạng chưa biết, ta lấy tổng trừ đi số hạng đã biết.'),
 (r'<b>\(a-b\) is a natural number only when \(a\ge b\).</b>', r'Hiệu \(a-b\) là số tự nhiên khi \(a\ge b\).')]
review = T(r'<b>Lesson 3.</b> Comparing natural numbers; \(a\le b\) means \(a\lt b\) or \(a=b\).', r'<b>Bài 3.</b> So sánh hai số tự nhiên; \(a\le b\) nghĩa là \(a\lt b\) hoặc \(a=b\).')

theory = '<h3>4.1 %s</h3>' % TI('Addition', 'Phép cộng')
theory += BOX('blue', ('Properties of addition', 'Tính chất của phép cộng'),
  T(r'\(a+b=c\): \(a, b\) are the <b>addends</b>, \(c\) is the <b>sum</b>.', r'\(a+b=c\): \(a, b\) là các <b>số hạng</b>, \(c\) là <b>tổng</b>.'),
  T(r'<b>Commutative:</b> \(a+b=b+a\). <b>Associative:</b> \((a+b)+c=a+(b+c)\). <b>Adding zero:</b> \(a+0=0+a=a\).', r'<b>Giao hoán:</b> \(a+b=b+a\). <b>Kết hợp:</b> \((a+b)+c=a+(b+c)\). <b>Cộng với số 0:</b> \(a+0=0+a=a\).'),
  T(r'Thanks to these properties we can add several numbers in any order and group them to get round numbers: \(285+15+115=285+115+15=400+15=415\).', r'Nhờ các tính chất này, ta có thể cộng nhiều số theo thứ tự tùy ý và nhóm chúng để được số tròn: \(285+15+115=285+115+15=400+15=415\).'))
theory += '<h3>4.2 %s</h3>' % TI('Subtraction', 'Phép trừ')
theory += BOX('mint', ('Subtraction', 'Phép trừ'),
  T(r'For \(a\ge b\): \(a-b=c\) if \(b+c=a\); \(a\) is the <b>minuend</b>, \(b\) the <b>subtrahend</b>, \(c\) the <b>difference</b>.', r'Với \(a\ge b\): \(a-b=c\) nếu \(b+c=a\); \(a\) là <b>số bị trừ</b>, \(b\) là <b>số trừ</b>, \(c\) là <b>hiệu</b>.'),
  T(r'Finding unknowns: addend \(=\) sum \(-\) other addend; minuend \(=\) difference \(+\) subtrahend; subtrahend \(=\) minuend \(-\) difference.', r'Tìm thành phần chưa biết: số hạng \(=\) tổng \(-\) số hạng kia; số bị trừ \(=\) hiệu \(+\) số trừ; số trừ \(=\) số bị trừ \(-\) hiệu.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Names of the terms', 'Tên các thành phần'),
  T(r'In \(1250+375=1625\) and \(1625-375=1250\), name each number.', r'Trong các phép tính \(1250+375=1625\) và \(1625-375=1250\), hãy gọi tên mỗi số.'),
  ('addend, sum; minuend, subtrahend, difference.', 'số hạng, tổng; số bị trừ, số trừ, hiệu.'),
  [T(r'Addition: 1250 and 375 are addends, 1625 is the sum.', r'Phép cộng: 1250 và 375 là các số hạng, 1625 là tổng.'),
   T(r'Subtraction: 1625 is the minuend, 375 the subtrahend, 1250 the difference.', r'Phép trừ: 1625 là số bị trừ, 375 là số trừ, 1250 là hiệu.')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Calculate quickly', 'Tính nhanh'),
  T(r'Calculate quickly: a) \(46+17+54\); b) \(97+158\); c) \(1+2+3+\ldots+10\).', r'Tính nhanh: a) \(46+17+54\); b) \(97+158\); c) \(1+2+3+\ldots+10\).'),
  ('Look for pairs that make 100 or 10.', 'Tìm các cặp có tổng tròn chục, tròn trăm.'),
  [T(r'a) \((46+54)+17=100+17=117\). b) \(97+158=(97+3)+155=100+155=255\).', r'a) \((46+54)+17=100+17=117\). b) \(97+158=(97+3)+155=100+155=255\).'),
   T(r'c) \((1+10)+(2+9)+(3+8)+(4+7)+(5+6)=5\cdot 11=55\).', r'c) \((1+10)+(2+9)+(3+8)+(4+7)+(5+6)=5\cdot 11=55\).')],
  T(r'117; 255; 55.', r'117; 255; 55.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Find the unknown', 'Tìm số chưa biết'),
  T(r'Find the natural number \(x\): a) \(x+127=450\); b) \(x-85=215\); c) \(865-x=318\).', r'Tìm số tự nhiên \(x\), biết: a) \(x+127=450\); b) \(x-85=215\); c) \(865-x=318\).'),
  ('Which term is unknown?', 'Thành phần nào chưa biết?'),
  [T(r'a) \(x\) is an addend: \(x=450-127=323\). b) \(x\) is the minuend: \(x=215+85=300\).', r'a) \(x\) là số hạng: \(x=450-127=323\). b) \(x\) là số bị trừ: \(x=215+85=300\).'),
   T(r'c) \(x\) is the subtrahend: \(x=865-318=547\). Check: \(865-547=318\).', r'c) \(x\) là số trừ: \(x=865-318=547\). Thử lại: \(865-547=318\).')],
  T(r'\(x=323\); \(x=300\); \(x=547\).', r'\(x=323\); \(x=300\); \(x=547\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Pocket money', 'Tiền tiêu vặt'),
  T(r'Mai has \(135\,000\) VND. She buys a book for \(45\,000\) VND and a pen for \(28\,000\) VND. How much money does she have left?', r'Mai có \(135\,000\) đồng. Bạn mua một quyển sách giá \(45\,000\) đồng và một cây bút giá \(28\,000\) đồng. Mai còn lại bao nhiêu tiền?'),
  ('Subtract both prices.', 'Trừ đi cả hai khoản tiền.'),
  [T(r'Money spent: \(45\,000+28\,000=73\,000\) VND.', r'Số tiền đã tiêu: \(45\,000+28\,000=73\,000\) đồng.'),
   T(r'Money left: \(135\,000-73\,000=62\,000\) VND.', r'Số tiền còn lại: \(135\,000-73\,000=62\,000\) đồng.')],
  T(r'\(62\,000\) VND.', r'\(62\,000\) đồng.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A road trip', 'Chuyến đi'),
  T(r'The road from Ha Noi to Hue is 658 km, from Hue to Da Nang 99 km, and from Ha Noi to Quang Ngai 889 km along the same road. a) How far is it from Ha Noi to Da Nang? b) How far is it from Da Nang to Quang Ngai?', r'Quãng đường từ Hà Nội đến Huế dài 658 km, từ Huế đến Đà Nẵng dài 99 km, từ Hà Nội đến Quảng Ngãi dài 889 km (trên cùng một tuyến đường). a) Quãng đường Hà Nội – Đà Nẵng dài bao nhiêu ki-lô-mét? b) Quãng đường Đà Nẵng – Quảng Ngãi dài bao nhiêu ki-lô-mét?'),
  ('Ha Noi → Hue → Da Nang → Quang Ngai.', 'Hà Nội → Huế → Đà Nẵng → Quảng Ngãi.'),
  [T(r'a) \(658+99=757\) km.', r'a) \(658+99=757\) km.'),
   T(r'b) \(889-757=132\) km.', r'b) \(889-757=132\) km.')],
  T(r'757 km; 132 km.', r'757 km; 132 km.'))

_SETS = sp_g6.BANK(sp_g6.L4_GROUPS, start=1, seeds=(6041, 6042, 6043))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Subtracting a bigger number:</b> in \(\mathbb{N}\), \(5-8\) is not defined.', r'<b>Trừ cho số lớn hơn:</b> trong \(\mathbb{N}\), phép trừ \(5-8\) không thực hiện được.'),
 (r'<b>Wrong rule for an unknown subtrahend:</b> from \(865-x=318\), \(x=865-318\), not \(865+318\).', r'<b>Nhầm cách tìm số trừ:</b> từ \(865-x=318\) suy ra \(x=865-318\), không phải \(865+318\).'),
 (r'<b>Subtraction is not commutative:</b> \(10-4\ne 4-10\).', r'<b>Phép trừ không có tính chất giao hoán:</b> \(10-4\ne 4-10\).')]
summary = [
 (r'Addend + addend = sum; minuend − subtrahend = difference.', r'Số hạng + số hạng = tổng; số bị trừ − số trừ = hiệu.'),
 (r'\(a+b=b+a\); \((a+b)+c=a+(b+c)\); \(a+0=a\).', r'\(a+b=b+a\); \((a+b)+c=a+(b+c)\); \(a+0=a\).'),
 (r'Group numbers into round tens or hundreds to calculate quickly.', r'Nhóm các số thành số tròn chục, tròn trăm để tính nhanh.'),
 (r'Key English: addend, sum, minuend, subtrahend, difference, commutative, associative.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số hạng|số hạng (của tổng)]], [[tổng]], [[số bị trừ]], [[số trừ]], [[hiệu]], [[tính chất giao hoán]], [[tính chất kết hợp]].')]
checks = [
 (r'I can name the terms of an addition and a subtraction.', r'Em gọi tên được các thành phần của phép cộng, phép trừ.'),
 (r'I can calculate quickly using the properties of addition.', r'Em tính nhanh được nhờ các tính chất của phép cộng.'),
 (r'I can find an unknown term.', r'Em tìm được thành phần chưa biết.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Addition and Subtraction of Natural Numbers', title_vi='Phép cộng và phép trừ số tự nhiên', topic=TOPIC,
       folder='natural-numbers', file='add-subtract', catalog_title_vi='Phép cộng và phép trừ số tự nhiên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Terms of addition and subtraction; commutative and associative properties; quick calculation; finding an unknown; word problems.', level='Basic', minutes=45,
       description_vi='Bài 4 – Số hạng, tổng, số bị trừ, số trừ, hiệu; tính chất giao hoán, kết hợp; tính nhanh; tìm x; bài toán thực tế.',
       tags_vi=['phép cộng', 'phép trừ'], prerequisites=['g6-natural-03'], tags=['addition', 'subtraction'], order=40)
