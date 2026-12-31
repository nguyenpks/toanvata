# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-05 = Toán 6 KNTT, Bài 5: Phép nhân và phép chia số tự nhiên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 5. Phép chia: Mức 1 “:”, Mức 2–3 “÷”."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6

LID = 'g6-natural-05'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-factor-mul', 'factor (of a product)', 'thừa số', CH, 'In 4 × 25 = 100, 4 and 25 are factors.', ''),
 ('g6-product', 'product', 'tích (của phép nhân)', CH, 'In 4 × 25 = 100, 100 is the product.', ''),
 ('g6-dividend', 'dividend', 'số bị chia', CH, 'In 4 847 ÷ 131 = 37, 4 847 is the dividend.', ''),
 ('g6-divisor', 'divisor', 'số chia', CH, 'In 4 847 ÷ 131 = 37, 131 is the divisor.', ''),
])
load_vocab()
assert 4847 == 131 * 37 and 5580 == 157 * 35 + 85 and 487 == 45 * 10 + 37 and 4 * 37 * 25 == 3700 and 24 * 25 == 600 and 87 * 36 + 87 * 64 == 8700

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Addition and subtraction (Lesson 4)', 'Phép cộng và phép trừ (Bài 4)'))
goals = [
 (r'name the terms of a multiplication and a division;', r'gọi tên các thành phần của phép nhân, phép chia ([[thừa số]], [[tích (của phép nhân)|tích]], [[số bị chia]], [[số chia]], [[thương]], [[số dư]]);'),
 (r'use the properties of multiplication (including the distributive property) to calculate quickly;', r'vận dụng các tính chất của phép nhân, [[tính chất phân phối]] để tính nhanh;'),
 (r'carry out a division with remainder and solve real-life problems.', r'thực hiện [[phép chia có dư]] và giải bài toán thực tế.')]
vocab = [
 (r'<b>factor · factor = product</b>: \(4\cdot 25=100\).', r'[[Thừa số]] · thừa số = [[tích|tích (của phép nhân)]]: \(4\cdot 25=100\).'),
 (r'<b>dividend ÷ divisor = quotient</b>, <b>remainder</b>.', r'[[Số bị chia]] : [[số chia]] = [[thương]]; [[số dư]].'),
 (r'<b>exact division</b>, <b>division with remainder</b>, <b>distributive property</b>.', r'[[Phép chia hết]], [[phép chia có dư]], [[tính chất phân phối]].')]
phrases = [
 (r'<b>\(5580\div 157=35\) remainder 85</b>, because \(5580=157\cdot 35+85\) and \(85\lt 157\).', r'\(5580\) chia cho \(157\) được thương 35, dư 85, vì \(5580=157\cdot 35+85\) và \(85\lt 157\).'),
 (r'<b>We multiply 4 by 25 first to get 100.</b>', r'Ta nhân 4 với 25 trước để được 100.'),
 (r'<b>At least 11 buses are needed.</b>', r'Cần ít nhất 11 xe.')]
review = T(r'<b>Lesson 4.</b> Commutative and associative properties of addition.', r'<b>Bài 4.</b> Tính chất giao hoán, kết hợp của phép cộng.')

theory = '<h3>5.1 %s</h3>' % TI('Multiplication', 'Phép nhân')
theory += BOX('blue', ('Properties of multiplication', 'Tính chất của phép nhân'),
  T(r'\(a\cdot b=c\): \(a, b\) are the <b>factors</b>, \(c\) is the <b>product</b>. We may write \(a\cdot b\) or \(a\times b\); between letters we omit the sign: \(ab\).', r'\(a\cdot b=c\): \(a, b\) là các <b>thừa số</b>, \(c\) là <b>tích</b>. Có thể viết \(a\cdot b\) hoặc \(a\times b\); giữa các chữ có thể bỏ dấu nhân: \(ab\).'),
  T(r'<b>Commutative:</b> \(ab=ba\). <b>Associative:</b> \((ab)c=a(bc)\). \(a\cdot 1=a\), \(a\cdot 0=0\).', r'<b>Giao hoán:</b> \(ab=ba\). <b>Kết hợp:</b> \((ab)c=a(bc)\). \(a\cdot 1=a\), \(a\cdot 0=0\).'),
  T(r'<b>Distributive property:</b> \(a(b+c)=ab+ac\), \(a(b-c)=ab-ac\).', r'<b>Tính chất phân phối của phép nhân đối với phép cộng, phép trừ:</b> \(a(b+c)=ab+ac\), \(a(b-c)=ab-ac\).'))
theory += '<h3>5.2 %s</h3>' % TI('Division', 'Phép chia')
theory += BOX('mint', ('Exact division and division with remainder', 'Phép chia hết và phép chia có dư'),
  T(r'For \(b\ne 0\) there are unique natural numbers \(q\) and \(r\) with \(a=b\cdot q+r\) and \(0\le r\lt b\). \(a\) is the <b>dividend</b>, \(b\) the <b>divisor</b>, \(q\) the <b>quotient</b>, \(r\) the <b>remainder</b>. We write \(a\div b=q\) remainder \(r\).', r'Với \(b\ne 0\), luôn tìm được đúng một cặp số tự nhiên \(q, r\) sao cho \(a=b\cdot q+r\), \(0\le r\lt b\). \(a\) là <b>số bị chia</b>, \(b\) là <b>số chia</b>, \(q\) là <b>thương</b>, \(r\) là <b>số dư</b>.'),
  T(r'If \(r=0\): <b>exact division</b>, \(a\div b=q\). If \(r\ne 0\): <b>division with remainder</b>. We cannot divide by 0.', r'Nếu \(r=0\) ta có <b>phép chia hết</b>: \(a:b=q\). Nếu \(r\ne 0\) ta có <b>phép chia có dư</b>. Không có phép chia cho số 0.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Names of the terms', 'Tên các thành phần'),
  T(r'Name the terms: a) \(131\cdot 37=4847\); b) \(4847\div 131=37\).', r'Gọi tên các thành phần: a) \(131\cdot 37=4847\); b) \(4847:131=37\).'),
  ('factor, product; dividend, divisor, quotient.', 'thừa số, tích; số bị chia, số chia, thương.'),
  [T(r'a) 131 and 37 are factors, 4847 is the product.', r'a) 131 và 37 là thừa số, 4847 là tích.'),
   T(r'b) 4847 is the dividend, 131 the divisor, 37 the quotient (exact division).', r'b) 4847 là số bị chia, 131 là số chia, 37 là thương (phép chia hết).')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Calculate quickly', 'Tính nhanh'),
  T(r'Calculate quickly: a) \(4\cdot 37\cdot 25\); b) \(24\cdot 25\); c) \(87\cdot 36+87\cdot 64\).', r'Tính nhanh: a) \(4\cdot 37\cdot 25\); b) \(24\cdot 25\); c) \(87\cdot 36+87\cdot 64\).'),
  ('Look for \\(4\\cdot 25=100\\) and the distributive property.', 'Tìm tích \\(4\\cdot 25=100\\) và dùng tính chất phân phối.'),
  [T(r'a) \((4\cdot 25)\cdot 37=100\cdot 37=3700\). b) \(24\cdot 25=6\cdot(4\cdot 25)=6\cdot 100=600\).', r'a) \((4\cdot 25)\cdot 37=100\cdot 37=3700\). b) \(24\cdot 25=6\cdot(4\cdot 25)=6\cdot 100=600\).'),
   T(r'c) \(87\cdot(36+64)=87\cdot 100=8700\).', r'c) \(87\cdot(36+64)=87\cdot 100=8700\).')],
  T(r'3700; 600; 8700.', r'3700; 600; 8700.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Division with remainder', 'Phép chia có dư'),
  T(r'Find the quotient and the remainder of \(5580\div 157\). Write the result as \(a=b\cdot q+r\).', r'Tìm thương và số dư của phép chia \(5580:157\). Viết kết quả dưới dạng \(a=b\cdot q+r\).'),
  ('Estimate: \\(157\\cdot 35\\) is close to 5580.', 'Ước lượng: \\(157\\cdot 35\\) gần bằng 5580.'),
  [T(r'\(157\cdot 35=5495\), \(5580-5495=85\lt 157\).', r'\(157\cdot 35=5495\), \(5580-5495=85\lt 157\).'),
   T(r'So \(5580\div 157=35\) remainder 85, i.e. \(5580=157\cdot 35+85\).', r'Vậy thương là 35, số dư là 85: \(5580=157\cdot 35+85\).')],
  T(r'Quotient 35, remainder 85.', r'Thương 35, số dư 85.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Buses for supporters', 'Xe chở cổ động viên'),
  T(r'487 supporters travel to a football match by 45-seat buses. At least how many buses are needed?', r'487 cổ động viên đi xem bóng đá bằng các xe 45 chỗ. Cần ít nhất bao nhiêu xe?'),
  ('Divide, then look at the remainder.', 'Chia rồi xét số dư.'),
  [T(r'\(487\div 45=10\) remainder 37: 10 buses carry 450 people.', r'\(487=45\cdot 10+37\): 10 xe chở được 450 người.'),
   T(r'37 people are still waiting, so one more bus is needed: \(10+1=11\).', r'Còn 37 người nên cần thêm một xe: \(10+1=11\).')],
  T(r'11 buses.', r'11 xe.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Shopping for the class', 'Mua đồ cho lớp'),
  T(r'Class 6B buys 35 notebooks at \(12\,000\) VND each and 35 pens at \(8000\) VND each. a) How much do they pay in total? b) The class fund has \(750\,000\) VND; how much is left?', r'Lớp 6B mua 35 quyển vở, mỗi quyển \(12\,000\) đồng và 35 cây bút, mỗi cây \(8000\) đồng. a) Lớp phải trả tất cả bao nhiêu tiền? b) Quỹ lớp có \(750\,000\) đồng; còn lại bao nhiêu tiền?'),
  ('Use the distributive property.', 'Dùng tính chất phân phối.'),
  [T(r'a) \(35\cdot 12\,000+35\cdot 8000=35\cdot(12\,000+8000)=35\cdot 20\,000=700\,000\) VND.', r'a) \(35\cdot 12\,000+35\cdot 8000=35\cdot(12\,000+8000)=35\cdot 20\,000=700\,000\) đồng.'),
   T(r'b) \(750\,000-700\,000=50\,000\) VND.', r'b) \(750\,000-700\,000=50\,000\) đồng.')],
  T(r'\(700\,000\) VND; \(50\,000\) VND.', r'\(700\,000\) đồng; \(50\,000\) đồng.'))
assert 35 * 12000 + 35 * 8000 == 700000

_SETS = sp_g6.BANK(sp_g6.L5_GROUPS, start=1, seeds=(6051, 6052, 6053))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Remainder too big:</b> \(17=5\cdot 2+7\) is not a division with remainder, because \(7\gt 5\); correct: \(17=5\cdot 3+2\).', r'<b>Số dư quá lớn:</b> \(17=5\cdot 2+7\) không phải phép chia có dư vì \(7\gt 5\); đúng là \(17=5\cdot 3+2\).'),
 (r'<b>Forgetting the extra bus:</b> with a remainder, people are still waiting – add one more bus.', r'<b>Quên thêm một xe:</b> khi còn dư, vẫn còn người chưa có chỗ – phải thêm một xe.'),
 (r'<b>Dividing by 0:</b> \(5\div 0\) has no meaning.', r'<b>Chia cho 0:</b> phép chia \(5:0\) không có nghĩa.')]
summary = [
 (r'Factor · factor = product; \(ab=ba\), \((ab)c=a(bc)\), \(a(b+c)=ab+ac\).', r'Thừa số · thừa số = tích; \(ab=ba\), \((ab)c=a(bc)\), \(a(b+c)=ab+ac\).'),
 (r'\(a=b\cdot q+r\) with \(0\le r\lt b\); \(r=0\): exact division.', r'\(a=b\cdot q+r\) với \(0\le r\lt b\); \(r=0\): phép chia hết.'),
 (r'Real problems: read the remainder carefully (one more bus, items left over).', r'Bài toán thực tế: chú ý ý nghĩa của số dư (thêm một xe, số đồ còn thừa).'),
 (r'Key English: factor, product, dividend, divisor, quotient, remainder, distributive property.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[thừa số]], [[tích|tích (của phép nhân)]], [[số bị chia]], [[số chia]], [[thương]], [[số dư]], [[tính chất phân phối]].')]
checks = [
 (r'I can name the terms of a multiplication and a division.', r'Em gọi tên được các thành phần của phép nhân, phép chia.'),
 (r'I can use the distributive property to calculate quickly.', r'Em dùng được tính chất phân phối để tính nhanh.'),
 (r'I can find the quotient and the remainder.', r'Em tìm được thương và số dư.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Multiplication and Division of Natural Numbers', title_vi='Phép nhân và phép chia số tự nhiên', topic=TOPIC,
       folder='natural-numbers', file='multiply-divide', catalog_title_vi='Phép nhân và phép chia số tự nhiên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Terms of multiplication and division; properties of multiplication; the distributive property; division with remainder; word problems.', level='Basic', minutes=45,
       description_vi='Bài 5 – Thừa số, tích, số bị chia, số chia, thương, số dư; tính chất của phép nhân; phép chia có dư; bài toán thực tế.',
       tags_vi=['phép nhân', 'phép chia'], prerequisites=['g6-natural-04'], tags=['multiplication', 'division'], order=50)
