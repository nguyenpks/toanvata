# -*- coding: utf-8 -*-
"""Nội dung bài g6-decimals-03 = Toán 6 KNTT, Bài 30: Làm tròn và ước lượng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 7 – Lesson 30."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import sp_g6f

LID = 'g6-decimals-03'
CH = 'Số thập phân'
TOPIC = ('Decimals', CH)
ensure_vocab([
 ('g6-round', 'round', 'làm tròn', CH, 'Round 4.8 to the nearest whole number.', ''),
 ('g6-round-place', 'rounding place', 'hàng làm tròn', CH, 'First, identify the rounding place.', ''),
 ('g6-nearest-tenth', 'to the nearest tenth', 'làm tròn đến hàng phần mười', CH, '15.68 rounded to the nearest tenth is 15.7.', ''),
 ('g6-exact', 'exact (answer)', 'số đúng', CH, 'Is this an exact answer or an estimate?', ''),
])
load_vocab()

F_TAB = TBL([('Number', 'Số'), ('nearest whole number', 'hàng đơn vị'), ('nearest tenth', 'hàng phần mười'), ('nearest hundredth', 'hàng phần trăm')],
            [['\\(15{,}684\\)', '\\(16\\)', '\\(15{,}7\\)', '\\(15{,}68\\)'], ['\\(24{,}037\\)', '\\(24\\)', '\\(24{,}0\\)', '\\(24{,}04\\)']], ('Rounding to different places', 'Làm tròn đến các hàng khác nhau'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Decimals (Lessons 28–29)', 'Số thập phân (Bài 28–29)'))
goals = [
 (r'round whole numbers and decimals to a given place;', r'[[làm tròn]] số nguyên và số thập phân đến một hàng cho trước;'),
 (r'estimate the result of a calculation by rounding;', r'[[ước lượng]] kết quả phép tính bằng cách làm tròn;'),
 (r'decide whether a number is exact or an estimate, and use estimation in real life.', r'phân biệt [[số đúng]] và [[số gần đúng]]; vận dụng ước lượng trong thực tế.')]
vocab = [
 (r'<b>round</b>, <b>rounding place</b>, <b>to the nearest tenth / hundredth / whole number / ten / hundred</b>.', r'[[Làm tròn]], [[hàng làm tròn]], [[làm tròn đến hàng phần mười]], phần trăm, hàng đơn vị, hàng chục, hàng trăm.'),
 (r'<b>estimate</b>, <b>exact</b>, <b>approximately</b> (\(\approx\)).', r'[[Ước lượng]], [[số đúng]], [[số gần đúng]] (\(\approx\): xấp xỉ).'),
 (r'<b>1 d.p.</b> = one decimal place; <b>2 d.p.</b> = two decimal places.', r'Làm tròn với độ chính xác 0,1 (1 chữ số thập phân); 0,01 (2 chữ số thập phân).')]
phrases = [
 (r'<b>Look at the digit immediately to the right of the rounding place.</b>', r'Xét chữ số ngay bên phải hàng làm tròn.'),
 (r'<b>Since the digit is 5 or greater, we increase the rounding digit by 1.</b>', r'Vì chữ số đó lớn hơn hoặc bằng 5 nên ta cộng thêm 1 vào chữ số ở hàng làm tròn.'),
 (r'<b>Is this an exact answer or an estimate?</b>', r'Đây là số đúng hay số gần đúng?')]
review = T(r'<b>Lesson 28.</b> Places of a decimal: tenths, hundredths, thousandths.', r'<b>Bài 28.</b> Các hàng của số thập phân: phần mười, phần trăm, phần nghìn.')

theory = '<h3>30.1 %s</h3>' % TI('Rounding', 'Làm tròn số')
theory += BOX('blue', ('Rule', 'Quy tắc'),
  T(r'1) Find the rounding place. 2) Look at the digit just to its right: if it is 5 or more, add 1 to the rounding digit; if less than 5, keep it. 3) Drop the digits after the rounding place in the decimal part (in the whole-number part, replace them with zeros).', r'1) Xác định hàng làm tròn. 2) Xét chữ số ngay bên phải: nếu lớn hơn hoặc bằng 5 thì cộng thêm 1 vào chữ số ở hàng làm tròn; nếu nhỏ hơn 5 thì giữ nguyên. 3) Bỏ các chữ số sau hàng làm tròn ở phần thập phân (ở phần số nguyên thì thay bằng chữ số 0).'),
  T(r'Examples: \(24.037\approx 24.0\) (nearest tenth); \(885.5\approx 890\) (nearest ten); \(479\,633\approx 479\,600\) (nearest hundred).', r'Ví dụ: \(24{,}037\approx 24{,}0\) (đến hàng phần mười); \(885{,}5\approx 890\) (đến hàng chục); \(479\,633\approx 479\,600\) (đến hàng trăm).'), F_TAB)
theory += '<h3>30.2 %s</h3>' % TI('Estimating', 'Ước lượng')
theory += BOX('mint', ('Estimate before calculating', 'Ước lượng trước khi tính'),
  T(r'Round the numbers to simple values, then calculate: \(2.8\cdot 495\approx 3\cdot 500=1500\) (exact value \(1386\)). An estimate helps to check whether an exact answer is reasonable.', r'Làm tròn các số thành số đơn giản rồi tính: \(2{,}8\cdot 495\approx 3\cdot 500=1500\) (giá trị đúng là \(1386\)). Ước lượng giúp kiểm tra kết quả tính đúng có hợp lí không.'))
from decimal import Decimal as Dc
assert Dc('2.8') * 495 == 1386

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Rounding', 'Làm tròn'),
  T(r'Round: a) \(24.037\) to the nearest tenth; b) \(7.093\) to the nearest hundredth; c) \(885.5\) to the nearest ten; d) \(479\,633\) to the nearest hundred.', r'Làm tròn: a) \(24{,}037\) đến hàng phần mười; b) \(7{,}093\) đến hàng phần trăm; c) \(885{,}5\) đến hàng chục; d) \(479\,633\) đến hàng trăm.'),
  ('Look at the next digit.', 'Xét chữ số ngay bên phải.'),
  [T(r'a) next digit 3 \(\lt 5\): \(24.0\). b) next digit 3: \(7.09\).', r'a) chữ số tiếp theo là 3 \(\lt 5\): \(24{,}0\). b) chữ số tiếp theo là 3: \(7{,}09\).'),
   T(r'c) next digit 5: \(890\). d) next digit 3: \(479\,600\).', r'c) chữ số tiếp theo là 5: \(890\). d) chữ số tiếp theo là 3: \(479\,600\).')],
  T(r'\(24.0\); \(7.09\); \(890\); \(479\,600\).', r'\(24{,}0\); \(7{,}09\); \(890\); \(479\,600\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Decimal places', 'Độ chính xác'),
  T(r'Round \(4.745\) to 1 d.p., \(124.389\) to 2 d.p. and \(5.1246\) to 3 d.p.', r'Làm tròn \(4{,}745\) với độ chính xác 0,1; \(124{,}389\) với độ chính xác 0,01; \(5{,}1246\) với độ chính xác 0,001.'),
  ('Keep that many digits after the point.', 'Giữ lại số chữ số tương ứng sau dấu phẩy.'),
  [T(r'\(4.745\approx 4.7\) (next digit 4); \(124.389\approx 124.39\) (next digit 9).', r'\(4{,}745\approx 4{,}7\) (chữ số tiếp theo là 4); \(124{,}389\approx 124{,}39\) (chữ số tiếp theo là 9).'),
   T(r'\(5.1246\approx 5.125\) (next digit 6).', r'\(5{,}1246\approx 5{,}125\) (chữ số tiếp theo là 6).')],
  T(r'\(4.7\); \(124.39\); \(5.125\).', r'\(4{,}7\); \(124{,}39\); \(5{,}125\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Estimating', 'Ước lượng'),
  T(r'Estimate without a calculator: a) \(2.8\cdot 495\); b) \(61.7-19.8\); c) \(398\div 4.1\).', r'Ước lượng, không dùng máy tính: a) \(2{,}8\cdot 495\); b) \(61{,}7-19{,}8\); c) \(398:4{,}1\).'),
  ('Round to numbers that are easy to calculate with.', 'Làm tròn thành các số dễ tính.'),
  [T(r'a) \(\approx 3\cdot 500=1500\). b) \(\approx 62-20=42\).', r'a) \(\approx 3\cdot 500=1500\). b) \(\approx 62-20=42\).'),
   T(r'c) \(\approx 400\div 4=100\).', r'c) \(\approx 400:4=100\).')],
  T(r'About 1500; 42; 100.', r'Khoảng 1500; 42; 100.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Shopping estimate', 'Ước lượng khi mua sắm'),
  T(r'A class orders 32 cakes; decorations cost \(18\,900\) VND per cake. Estimate the total cost of the decorations by rounding the price to the nearest thousand. Is the estimate more or less than the exact cost?', r'Một lớp đặt 32 chiếc bánh; phần trang trí giá \(18\,900\) đồng mỗi chiếc. Ước lượng tổng tiền trang trí bằng cách làm tròn giá đến hàng nghìn. Số ước lượng lớn hơn hay nhỏ hơn số tiền đúng?'),
  ('\\(18\\,900\\approx 19\\,000\\).', '\\(18\\,900\\approx 19\\,000\\).'),
  [T(r'\(32\cdot 19\,000=608\,000\) VND.', r'\(32\cdot 19\,000=608\,000\) đồng.'),
   T(r'The price was rounded up, so the estimate is a little more than the exact cost \(32\cdot 18\,900=604\,800\) VND.', r'Giá đã được làm tròn lên nên số ước lượng lớn hơn một chút so với số tiền đúng \(32\cdot 18\,900=604\,800\) đồng.')],
  T(r'About \(608\,000\) VND.', r'Khoảng \(608\,000\) đồng.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Who rounds correctly?', 'Ai làm tròn đúng?'),
  T(r'To estimate \(10\,034\cdot 2487\), each number should be rounded to the nearest hundred. Mai: \(10\,000\) and \(2400\); Nam: \(10\,000\) and \(2500\); Lan: \(10\,100\) and \(2500\). a) Who is right? b) Give the estimate.', r'Để ước lượng \(10\,034\cdot 2487\), cần làm tròn mỗi số đến hàng trăm. Mai: \(10\,000\) và \(2400\); Nam: \(10\,000\) và \(2500\); Lan: \(10\,100\) và \(2500\). a) Bạn nào đúng? b) Nêu giá trị ước lượng.'),
  ('Look at the tens digit.', 'Xét chữ số hàng chục.'),
  [T(r'a) \(10\,034\approx 10\,000\) (tens digit 3); \(2487\approx 2500\) (tens digit 8). Nam is right.', r'a) \(10\,034\approx 10\,000\) (chữ số hàng chục là 3); \(2487\approx 2500\) (chữ số hàng chục là 8). Nam đúng.'),
   T(r'b) \(10\,000\cdot 2500=25\,000\,000\).', r'b) \(10\,000\cdot 2500=25\,000\,000\).')],
  T(r'Nam; about \(25\,000\,000\).', r'Nam; khoảng \(25\,000\,000\).'))

_SETS = sp_g6f.BANK(sp_g6f.L30_GROUPS, start=1, seeds=(6301, 6302, 6303))
practice = LEVEL_PRACTICE(sp_g6f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Looking at the wrong digit:</b> to round to the nearest tenth, look at the hundredths digit only.', r'<b>Xét nhầm chữ số:</b> làm tròn đến hàng phần mười thì chỉ xét chữ số hàng phần trăm.'),
 (r'<b>Dropping the trailing zero:</b> \(24.037\approx 24.0\) to the nearest tenth (not 24).', r'<b>Bỏ chữ số 0 ở cuối:</b> làm tròn \(24{,}037\) đến hàng phần mười được \(24{,}0\) (không viết 24).'),
 (r'<b>Rounding whole numbers:</b> \(479\,633\approx 479\,600\), not \(4796\).', r'<b>Làm tròn số nguyên:</b> \(479\,633\approx 479\,600\), không phải \(4796\).')]
summary = [
 (r'Rounding: look at the next digit; 5 or more – round up; less than 5 – keep.', r'Làm tròn: xét chữ số ngay bên phải; từ 5 trở lên thì cộng 1, nhỏ hơn 5 thì giữ nguyên.'),
 (r'Estimating: round the numbers first, then calculate.', r'Ước lượng: làm tròn các số trước rồi tính.'),
 (r'Use “\(\approx\)” for approximate values.', r'Dùng kí hiệu “\(\approx\)” cho giá trị gần đúng.'),
 (r'Key English: round, rounding place, nearest tenth, estimate, exact.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[làm tròn]], [[hàng làm tròn]], [[làm tròn đến hàng phần mười]], [[ước lượng]], [[số đúng]].')]
checks = [
 (r'I can round numbers to a given place.', r'Em làm tròn được số đến hàng cho trước.'),
 (r'I can estimate the result of a calculation.', r'Em ước lượng được kết quả phép tính.'),
 (r'I can tell an exact value from an estimate.', r'Em phân biệt được số đúng và số gần đúng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Rounding and Estimating', title_vi='Làm tròn và ước lượng', topic=TOPIC,
       folder='decimals', file='rounding-estimating', catalog_title_vi='Làm tròn và ước lượng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Rounding whole numbers and decimals; estimating results; exact values and estimates.', level='Basic', minutes=45,
       description_vi='Bài 30 – Làm tròn số nguyên, số thập phân; ước lượng kết quả phép tính; số đúng và số gần đúng.',
       tags_vi=['làm tròn', 'ước lượng'], prerequisites=['g6-decimals-02'], tags=['rounding', 'estimating'], order=300)
