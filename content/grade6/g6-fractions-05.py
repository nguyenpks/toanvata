# -*- coding: utf-8 -*-
"""Nội dung bài g6-fractions-05 = Toán 6 KNTT, Bài 27: Hai bài toán về phân số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 6 – Lesson 27 (đổi tiền $ sang VND)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6e

LID = 'g6-fractions-05'
CH = 'Phân số'
TOPIC = ('Fractions', CH)
ensure_vocab([
 ('g6-whole', 'whole', 'tổng thể, toàn bộ', CH, 'The whole class has 30 students.', ''),
 ('g6-amount', 'amount', 'số lượng', CH, 'Find a fraction of a given amount.', ''),
 ('g6-savings', 'savings', 'tiền tiết kiệm', CH, 'She spends her savings on a book.', ''),
 ('g6-profit', 'profit', 'tiền lãi, lợi nhuận', CH, 'His profit is 50 000 VND.', ''),
])
load_vocab()
assert 150 * 3 // 5 == 90 and 400000 * 5 // 4 == 500000 and 40000 * 3 // 8 == 15000 and 60 * 3 // 2 == 90

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Multiplying and dividing fractions (Lesson 26)', 'Nhân, chia phân số (Bài 26)'))
goals = [
 (r'find a fraction of a given amount;', r'tìm giá trị phân số của một số cho trước;'),
 (r'find the whole when the value of a fraction of it is known;', r'tìm một số biết giá trị một phân số của nó;'),
 (r'solve real-life problems: speeds, money, distances, spectators, pages of a book.', r'giải bài toán thực tế: vận tốc, tiền, quãng đường, khán giả, số trang sách.')]
vocab = [
 (r'<b>whole</b>, <b>amount</b>, <b>in total</b>.', r'[[Tổng thể|tổng thể, toàn bộ]], [[số lượng]], tổng cộng.'),
 (r'<b>speed</b>, <b>distance</b>, <b>savings</b>, <b>profit</b>.', r'[[Vận tốc]], quãng đường, [[tiền tiết kiệm]], [[tiền lãi|tiền lãi, lợi nhuận]].'),
 (r'“\(\dfrac{2}{5}\) of 20”: two fifths of twenty.', r'“\(\dfrac{2}{5}\) của 20”: hai phần năm của hai mươi.')]
phrases = [
 (r'<b>To find a fraction of an amount, multiply the amount by the fraction.</b>', r'Muốn tìm \(\dfrac{m}{n}\) của số \(a\), ta tính \(a\cdot\dfrac{m}{n}\).'),
 (r'<b>To find the whole, divide the known value by the fraction.</b>', r'Muốn tìm một số biết \(\dfrac{m}{n}\) của nó bằng \(b\), ta tính \(b:\dfrac{m}{n}\).'),
 (r'<b>If \(\dfrac{3}{4}\) of a number is 30, what is the number?</b>', r'Nếu \(\dfrac{3}{4}\) của một số bằng 30 thì số đó bằng bao nhiêu?')]
review = T(r'<b>Lesson 26.</b> \(\dfrac{a}{b}\div\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\).', r'<b>Bài 26.</b> \(\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\).')

theory = '<h3>27.1 %s</h3>' % TI('A fraction of an amount', 'Tìm giá trị phân số của một số')
theory += BOX('blue', ('Multiply', 'Nhân'),
  T(r'\(\dfrac{m}{n}\) of \(a\) is \(a\cdot\dfrac{m}{n}\). Example: \(\dfrac{3}{5}\) of 150 km/h is \(150\cdot\dfrac{3}{5}=90\) km/h.', r'\(\dfrac{m}{n}\) của số \(a\) là \(a\cdot\dfrac{m}{n}\). Ví dụ: \(\dfrac{3}{5}\) của 150 km/h là \(150\cdot\dfrac{3}{5}=90\) km/h.'))
theory += '<h3>27.2 %s</h3>' % TI('The whole from a part', 'Tìm một số biết giá trị một phân số của nó')
theory += BOX('mint', ('Divide', 'Chia'),
  T(r'If \(\dfrac{m}{n}\) of a number is \(b\), the number is \(b\div\dfrac{m}{n}\). Example: \(\dfrac{4}{5}\) of the savings is \(400\,000\) VND, so the savings are \(400\,000\div\dfrac{4}{5}=500\,000\) VND.', r'Nếu \(\dfrac{m}{n}\) của một số bằng \(b\) thì số đó bằng \(b:\dfrac{m}{n}\). Ví dụ: \(\dfrac{4}{5}\) số tiền tiết kiệm là \(400\,000\) đồng nên số tiền tiết kiệm là \(400\,000:\dfrac{4}{5}=500\,000\) đồng.'),
  T(r'Check: \(500\,000\cdot\dfrac{4}{5}=400\,000\). Ask yourself: do I know the whole (multiply) or a part (divide)?', r'Thử lại: \(500\,000\cdot\dfrac{4}{5}=400\,000\). Hãy tự hỏi: đã biết tổng thể (nhân) hay đã biết một phần (chia)?'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Fraction of an amount', 'Phân số của một số'),
  T(r'A train travels at 150 km/h. A car’s speed is \(\dfrac{3}{5}\) of the train’s speed. Find the car’s speed. Also find \(\dfrac{4}{15}\) of 210 km.', r'Một đoàn tàu chạy với vận tốc 150 km/h. Vận tốc ô tô bằng \(\dfrac{3}{5}\) vận tốc đoàn tàu. Tính vận tốc ô tô. Tìm thêm \(\dfrac{4}{15}\) của 210 km.'),
  ('Multiply the amount by the fraction.', 'Nhân số đó với phân số.'),
  [T(r'\(150\cdot\dfrac{3}{5}=90\) km/h.', r'\(150\cdot\dfrac{3}{5}=90\) km/h.'), T(r'\(210\cdot\dfrac{4}{15}=56\) km.', r'\(210\cdot\dfrac{4}{15}=56\) km.')],
  T(r'90 km/h; 56 km.', r'90 km/h; 56 km.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('The whole', 'Tìm tổng thể'),
  T(r'Linh spent \(400\,000\) VND on gifts, which is \(\dfrac{4}{5}\) of her savings. How much did she save? Also: \(\dfrac{1}{3}\) of a cable is 6 m long; how long is the cable?', r'Linh đã tiêu \(400\,000\) đồng mua quà, bằng \(\dfrac{4}{5}\) số tiền tiết kiệm. Linh đã tiết kiệm được bao nhiêu? Ngoài ra: \(\dfrac{1}{3}\) sợi cáp dài 6 m; cả sợi cáp dài bao nhiêu?'),
  ('Divide the known part by the fraction.', 'Lấy phần đã biết chia cho phân số.'),
  [T(r'\(400\,000\div\dfrac{4}{5}=400\,000\cdot\dfrac{5}{4}=500\,000\) VND.', r'\(400\,000:\dfrac{4}{5}=400\,000\cdot\dfrac{5}{4}=500\,000\) đồng.'),
   T(r'\(6\div\dfrac{1}{3}=18\) m.', r'\(6:\dfrac{1}{3}=18\) m.')],
  T(r'\(500\,000\) VND; 18 m.', r'\(500\,000\) đồng; 18 m.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Multiply or divide?', 'Nhân hay chia?'),
  T(r'Mr. Hung has driven 60 km, which is \(\dfrac{2}{3}\) of the trip to his hometown. a) How long is the trip? b) How many kilometers are left?', r'Bác Hùng đã lái xe được 60 km, bằng \(\dfrac{2}{3}\) quãng đường về quê. a) Quãng đường dài bao nhiêu? b) Còn lại bao nhiêu ki-lô-mét?'),
  ('A part is known: divide.', 'Đã biết một phần: chia.'),
  [T(r'a) \(60\div\dfrac{2}{3}=60\cdot\dfrac{3}{2}=90\) km.', r'a) \(60:\dfrac{2}{3}=60\cdot\dfrac{3}{2}=90\) km.'),
   T(r'b) \(90-60=30\) km.', r'b) \(90-60=30\) km.')],
  T(r'90 km; 30 km.', r'90 km; 30 km.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('At the stadium', 'Ở sân vận động'),
  T(r'At a football match at My Dinh National Stadium there were about \(40\,000\) fans; \(\dfrac{5}{8}\) of them supported Viet Nam and the rest supported Thailand. How many fans supported Thailand?', r'Một trận bóng đá ở Sân vận động Quốc gia Mỹ Đình có khoảng \(40\,000\) cổ động viên; \(\dfrac{5}{8}\) số đó cổ vũ đội Việt Nam, còn lại cổ vũ đội Thái Lan. Có bao nhiêu cổ động viên cổ vũ đội Thái Lan?'),
  ('The rest is \\(1-\\dfrac{5}{8}\\) of all fans.', 'Phần còn lại là \\(1-\\dfrac{5}{8}\\) số cổ động viên.'),
  [T(r'Fraction supporting Thailand: \(1-\dfrac{5}{8}=\dfrac{3}{8}\).', r'Phân số chỉ số cổ động viên đội Thái Lan: \(1-\dfrac{5}{8}=\dfrac{3}{8}\).'),
   T(r'\(40\,000\cdot\dfrac{3}{8}=15\,000\) fans.', r'\(40\,000\cdot\dfrac{3}{8}=15\,000\) người.')],
  T(r'About \(15\,000\) fans.', r'Khoảng \(15\,000\) người.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Selling apples', 'Bán táo'),
  T(r'Minh bought 20 apples for \(150\,000\) VND. \(\dfrac{1}{5}\) of the apples were bad and were thrown away. He sold the rest for \(12\,000\) VND each. What was his profit?', r'Bạn Minh mua 20 quả táo hết \(150\,000\) đồng. \(\dfrac{1}{5}\) số táo bị hỏng phải bỏ đi. Số táo còn lại bạn bán với giá \(12\,000\) đồng mỗi quả. Bạn Minh lãi bao nhiêu tiền?'),
  ('First find the number of good apples.', 'Trước hết tìm số táo còn tốt.'),
  [T(r'Bad apples: \(20\cdot\dfrac{1}{5}=4\); good apples: \(20-4=16\).', r'Số táo hỏng: \(20\cdot\dfrac{1}{5}=4\) quả; số táo tốt: \(20-4=16\) quả.'),
   T(r'Money from sales: \(16\cdot 12\,000=192\,000\) VND; profit \(192\,000-150\,000=42\,000\) VND.', r'Tiền bán táo: \(16\cdot 12\,000=192\,000\) đồng; tiền lãi \(192\,000-150\,000=42\,000\) đồng.')],
  T(r'\(42\,000\) VND.', r'\(42\,000\) đồng.'))
assert 16 * 12000 - 150000 == 42000

_SETS = sp_g6e.BANK(sp_g6e.L27_GROUPS, start=1, seeds=(6271, 6272, 6273))
practice = LEVEL_PRACTICE(sp_g6e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Multiplying instead of dividing:</b> if \(\dfrac{2}{3}\) of the trip is 60 km, the trip is \(60\div\dfrac{2}{3}=90\) km, not \(60\cdot\dfrac{2}{3}=40\) km.', r'<b>Nhân thay vì chia:</b> nếu \(\dfrac{2}{3}\) quãng đường là 60 km thì quãng đường là \(60:\dfrac{2}{3}=90\) km, không phải \(60\cdot\dfrac{2}{3}=40\) km.'),
 (r'<b>“The rest”:</b> first find \(1-\dfrac{m}{n}\), or subtract the part from the whole.', r'<b>“Phần còn lại”:</b> tìm \(1-\dfrac{m}{n}\) trước, hoặc lấy tổng trừ đi phần đã biết.'),
 (r'<b>“Of the remaining”:</b> in two-step problems, the second fraction applies to what is left, not to the whole.', r'<b>“Của số còn lại”:</b> trong bài toán hai bước, phân số thứ hai tính trên phần còn lại, không phải trên tổng.')]
summary = [
 (r'\(\dfrac{m}{n}\) of \(a\): \(a\cdot\dfrac{m}{n}\).', r'\(\dfrac{m}{n}\) của \(a\): \(a\cdot\dfrac{m}{n}\).'),
 (r'If \(\dfrac{m}{n}\) of a number is \(b\): the number is \(b\div\dfrac{m}{n}\).', r'Nếu \(\dfrac{m}{n}\) của một số bằng \(b\) thì số đó bằng \(b:\dfrac{m}{n}\).'),
 (r'Check your answer by going back the other way.', r'Thử lại bằng phép tính ngược.'),
 (r'Key English: whole, amount, savings, profit, speed, distance.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tổng thể|tổng thể, toàn bộ]], [[số lượng]], [[tiền tiết kiệm]], [[tiền lãi|tiền lãi, lợi nhuận]], [[vận tốc]].')]
checks = [
 (r'I can find a fraction of an amount.', r'Em tìm được giá trị phân số của một số.'),
 (r'I can find the whole from a part.', r'Em tìm được một số biết giá trị một phân số của nó.'),
 (r'I can solve real problems with fractions.', r'Em giải được bài toán thực tế về phân số.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Two Types of Fraction Problems', title_vi='Hai bài toán về phân số', topic=TOPIC,
       folder='fractions', file='fraction-problems', catalog_title_vi='Hai bài toán về phân số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Finding a fraction of an amount; finding the whole from a fraction of it; real problems.', level='Basic', minutes=90,
       description_vi='Bài 27 – Tìm giá trị phân số của một số; tìm một số biết giá trị một phân số của nó; bài toán thực tế.',
       tags_vi=['bài toán về phân số'], prerequisites=['g6-fractions-04'], tags=['fraction of an amount'], order=270)
