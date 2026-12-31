# -*- coding: utf-8 -*-
"""Nội dung bài g7-real-02 = Toán 7 KNTT, Bài 6: Số vô tỉ. Căn bậc hai số học – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 2 – Lesson 6 (tr. 22–23); Part 2 – đoạn giáo án "Principal square roots" (tr. 137);
dự án Traffic Safety Investigators (tr. 163, S = √(150d)). Q5: kết quả máy tính cho sẵn, đã làm tròn."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fractions import Fraction as F

LID = 'g7-real-02'
CH = 'Số thực'
TOPIC = ('Real Numbers', CH)
ensure_vocab([
 ('g7-irrational', 'irrational number', 'số vô tỉ', CH, '√2 is an irrational number.', ''),
 ('g7-nonrep', 'non-terminating, non-repeating decimal', 'số thập phân vô hạn không tuần hoàn', CH, 'π = 3.14159… is non-terminating and non-repeating.', ''),
 ('g7-calculator', 'calculator', 'máy tính cầm tay', CH, 'Use a calculator to find √7 ≈ 2.65.', ''),
])
load_vocab()
assert 9 ** 2 == 81 and F('0.7') ** 2 == F('0.49') and 150 * 24 == 60 ** 2

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 5', 'Bài 5'))
goals = [
 (r'recognize irrational numbers;', r'nhận biết [[số vô tỉ]];'),
 (r'understand and calculate principal square roots;', r'hiểu và tính [[căn bậc hai số học]];'),
 (r'estimate and compare square roots; use them in real problems.', r'ước lượng, so sánh căn bậc hai; vận dụng trong thực tế.')]
vocab = [
 (r'<b>irrational number</b> – a <b>non-terminating, non-repeating decimal</b>, e.g. \(\sqrt{2}=1.41421\ldots\), \(\pi\).', r'[[Số vô tỉ]] – [[số thập phân vô hạn không tuần hoàn]], ví dụ \(\sqrt{2}=1{,}41421\ldots\), \(\pi\).'),
 (r'<b>principal square root</b> \(\sqrt{a}\) (\(a\ge 0\)) – the non-negative number whose square is \(a\).', r'[[Căn bậc hai số học]] \(\sqrt{a}\) (\(a\ge 0\)) – số không âm có bình phương bằng \(a\).'),
 (r'<b>perfect square</b> – \(1, 4, 9, 16, \ldots\); <b>calculator</b>.', r'[[Số chính phương]] – \(1, 4, 9, 16, \ldots\); [[máy tính cầm tay]].')]
phrases = [
 (r'<b>The principal square root of 81 is 9.</b>', r'Căn bậc hai số học của 81 là 9.'),
 (r'<b>\(\sqrt{2}\) is a non-terminating, non-repeating decimal.</b>', r'\(\sqrt{2}\) là số thập phân vô hạn không tuần hoàn.'),
 (r'<b>\(\sqrt{20}\) lies between 4 and 5.</b>', r'\(\sqrt{20}\) nằm giữa 4 và 5.')]
review = (T(r'<b>Lesson 5.</b> Every rational number is a terminating or repeating decimal.', r'<b>Bài 5.</b> Mọi số hữu tỉ đều là số thập phân hữu hạn hoặc vô hạn tuần hoàn.'))

theory = '<h3>6.1 %s</h3>' % TI('Irrational numbers', 'Số vô tỉ')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'An <b>irrational number</b> is a number written as a non-terminating, non-repeating decimal, e.g. \(\sqrt{2}=1.41421356\ldots\), \(\pi=3.14159\ldots\) Irrational numbers are not rational.', r'<b>Số vô tỉ</b> là số viết được dưới dạng số thập phân vô hạn không tuần hoàn, ví dụ \(\sqrt{2}=1{,}41421356\ldots\), \(\pi=3{,}14159\ldots\) Số vô tỉ không phải là số hữu tỉ.'))
theory += '<h3>6.2 %s</h3>' % TI('Principal square roots', 'Căn bậc hai số học')
theory += BOX('mint', ('Definition', 'Định nghĩa'),
  T(r'The principal square root of \(a\ge 0\) is the number \(x\ge 0\) with \(x^2=a\); we write \(x=\sqrt{a}\). So \(\sqrt{a}\ge 0\) and \((\sqrt{a})^2=a\). Examples: \(\sqrt{81}=9\), \(\sqrt{0.49}=0.7\), \(\sqrt{\dfrac{9}{16}}=\dfrac{3}{4}\), \(\sqrt{0}=0\).', r'Căn bậc hai số học của số \(a\ge 0\) là số \(x\ge 0\) sao cho \(x^2=a\); kí hiệu \(x=\sqrt{a}\). Vậy \(\sqrt{a}\ge 0\) và \((\sqrt{a})^2=a\). Ví dụ: \(\sqrt{81}=9\), \(\sqrt{0{,}49}=0{,}7\), \(\sqrt{\dfrac{9}{16}}=\dfrac{3}{4}\), \(\sqrt{0}=0\).'),
  T(r'If \(a\) is a natural number but not a perfect square, \(\sqrt{a}\) is irrational. A calculator gives approximate values: \(\sqrt{7}\approx 2.65\).', r'Nếu \(a\) là số tự nhiên không chính phương thì \(\sqrt{a}\) là số vô tỉ. Máy tính cầm tay cho giá trị gần đúng: \(\sqrt{7}\approx 2{,}65\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Principal square roots', 'Căn bậc hai số học'),
  T(r'Calculate \(\sqrt{144}\), \(\sqrt{0.09}\), \(\sqrt{\dfrac{25}{36}}\).', r'Tính \(\sqrt{144}\), \(\sqrt{0{,}09}\), \(\sqrt{\dfrac{25}{36}}\).'),
  ('Which non-negative number squared gives…?', 'Số không âm nào bình phương bằng…?'),
  [T(r'\(\sqrt{144}=12\), \(\sqrt{0.09}=0.3\), \(\sqrt{\dfrac{25}{36}}=\dfrac{5}{6}\).', r'\(\sqrt{144}=12\), \(\sqrt{0{,}09}=0{,}3\), \(\sqrt{\dfrac{25}{36}}=\dfrac{5}{6}\).')], T(r'\(12\); \(0.3\); \(\dfrac{5}{6}\).', r'\(12\); \(0{,}3\); \(\dfrac{5}{6}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Rational or irrational?', 'Hữu tỉ hay vô tỉ?'),
  T(r'Which numbers are irrational: \(\sqrt{25}\), \(\sqrt{11}\), \(0.(3)\), \(\pi\)?', r'Số nào là số vô tỉ: \(\sqrt{25}\), \(\sqrt{11}\), \(0{,}(3)\), \(\pi\)?'),
  ('Perfect squares give rational roots.', 'Căn của số chính phương là số hữu tỉ.'),
  [T(r'\(\sqrt{25}=5\) and \(0.(3)=\dfrac{1}{3}\) are rational; \(\sqrt{11}\) and \(\pi\) are irrational.', r'\(\sqrt{25}=5\) và \(0{,}(3)=\dfrac{1}{3}\) là số hữu tỉ; \(\sqrt{11}\) và \(\pi\) là số vô tỉ.')],
  T(r'\(\sqrt{11}\), \(\pi\).', r'\(\sqrt{11}\), \(\pi\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Estimating', 'Ước lượng'),
  T(r'Between which consecutive integers does \(\sqrt{20}\) lie? Compare \(\sqrt{20}\) with \(4.5\).', r'\(\sqrt{20}\) nằm giữa hai số nguyên liên tiếp nào? So sánh \(\sqrt{20}\) với \(4{,}5\).'),
  ('Square the numbers.', 'Bình phương các số.'),
  [T(r'\(16<20<25\Rightarrow 4<\sqrt{20}<5\). \(4.5^2=20.25>20\Rightarrow\sqrt{20}<4.5\).', r'\(16<20<25\Rightarrow 4<\sqrt{20}<5\). \(4{,}5^2=20{,}25>20\Rightarrow\sqrt{20}<4{,}5\).')],
  T(r'Between 4 and 5; \(\sqrt{20}<4.5\).', r'Giữa 4 và 5; \(\sqrt{20}<4{,}5\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Side of a square', 'Cạnh hình vuông'),
  T(r'A square garden has area 2.25 m². Find its side. A square tile has area 7 dm²; its side is \(\sqrt{7}\approx 2.65\) dm (calculator). Is \(\sqrt{7}\) rational?', r'Một mảnh vườn hình vuông có diện tích 2,25 m². Tính cạnh. Một viên gạch hình vuông có diện tích 7 dm², cạnh là \(\sqrt{7}\approx 2{,}65\) dm (máy tính). \(\sqrt{7}\) có là số hữu tỉ không?'),
  ('Side = √area.', 'Cạnh = √diện tích.'),
  [T(r'\(\sqrt{2.25}=1.5\) m. \(7\) is not a perfect square, so \(\sqrt{7}\) is irrational.', r'\(\sqrt{2{,}25}=1{,}5\) m. \(7\) không là số chính phương nên \(\sqrt{7}\) là số vô tỉ.')], T(r'1.5 m; no.', r'1,5 m; không.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Traffic safety investigators', 'Điều tra tai nạn giao thông'),
  T(r'Police estimate a car’s speed with \(S=\sqrt{150d}\) (km/h), where \(d\) is the length of the skid marks (m). Skid marks are 24 m long. The speed limit is 50 km/h. Was the car speeding?', r'Cảnh sát ước tính tốc độ xe theo công thức \(S=\sqrt{150d}\) (km/h), \(d\) là chiều dài vết phanh (m). Vết phanh dài 24 m. Tốc độ tối đa cho phép là 50 km/h. Xe có chạy quá tốc độ không?'),
  ('\\(150\\cdot 24=3600\\).', '\\(150\\cdot 24=3600\\).'),
  [T(r'\(S=\sqrt{3600}=60\) km/h \(>50\) km/h.', r'\(S=\sqrt{3600}=60\) km/h \(>50\) km/h.')], T(r'Yes, about 60 km/h.', r'Có, khoảng 60 km/h.'))

_SETS = sp_g7.BANK(sp_g7.L6_GROUPS, start=1, seeds=(7061, 7062, 7063))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>\(\sqrt{16}=\pm 4\)</b> is wrong: the principal square root is non-negative, \(\sqrt{16}=4\).', r'<b>\(\sqrt{16}=\pm 4\)</b> là sai: căn bậc hai số học không âm, \(\sqrt{16}=4\).'),
 (r'<b>\(\sqrt{a+b}\ne\sqrt{a}+\sqrt{b}\):</b> \(\sqrt{9+16}=5\ne 7\).', r'<b>\(\sqrt{a+b}\ne\sqrt{a}+\sqrt{b}\):</b> \(\sqrt{9+16}=5\ne 7\).'),
 (r'<b>Every infinite decimal is irrational?</b> No: \(0.(3)\) is rational.', r'<b>Mọi số thập phân vô hạn đều vô tỉ?</b> Sai: \(0{,}(3)\) là số hữu tỉ.'),
 (r'<b>\(\sqrt{0.9}\ne 0.3\):</b> \(0.3^2=0.09\).', r'<b>\(\sqrt{0{,}9}\ne 0{,}3\):</b> \(0{,}3^2=0{,}09\).')]
summary = [
 (r'Irrational = non-terminating, non-repeating decimal.', r'Số vô tỉ = số thập phân vô hạn không tuần hoàn.'),
 (r'\(\sqrt{a}\) (\(a\ge 0\)): \(\sqrt{a}\ge 0\), \((\sqrt{a})^2=a\).', r'\(\sqrt{a}\) (\(a\ge 0\)): \(\sqrt{a}\ge 0\), \((\sqrt{a})^2=a\).'),
 (r'\(n\in\mathbb{N}\) not a perfect square \(\Rightarrow\sqrt{n}\) irrational.', r'\(n\in\mathbb{N}\) không chính phương \(\Rightarrow\sqrt{n}\) là số vô tỉ.'),
 (r'Key English: irrational number, principal square root, perfect square, calculator.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số vô tỉ]], [[số thập phân vô hạn không tuần hoàn]], [[căn bậc hai số học]], [[số chính phương]], [[máy tính cầm tay]].')]
checks = [
 (r'I can recognize irrational numbers.', r'Em nhận biết được số vô tỉ.'),
 (r'I can calculate principal square roots of perfect squares.', r'Em tính được căn bậc hai số học của số chính phương.'),
 (r'I can estimate and compare square roots.', r'Em ước lượng, so sánh được căn bậc hai.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Irrational Numbers. Square Roots', title_vi='Số vô tỉ. Căn bậc hai số học', topic=TOPIC,
       folder='real-numbers', file='irrational-numbers', catalog_title_vi='Số vô tỉ. Căn bậc hai số học',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Irrational numbers; principal square roots; estimating square roots.', level='Basic', minutes=45,
       description_vi='Bài 6 – Số vô tỉ; căn bậc hai số học; ước lượng, so sánh căn bậc hai.',
       tags_vi=['số vô tỉ', 'căn bậc hai'],
       prerequisites=['g7-real-01'], tags=['irrational numbers', 'square roots'], order=60)
