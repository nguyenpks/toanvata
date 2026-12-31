# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-06 = Toán 6 KNTT, Bài 6: Lũy thừa với số mũ tự nhiên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 6."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import sp_g6

LID = 'g6-natural-06'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-squared', 'squared (second power)', 'bình phương', CH, '5² is read “five squared”.', ''),
 ('g6-cubed', 'cubed (third power)', 'lập phương', CH, '2³ is read “two cubed”.', ''),
])
load_vocab()
assert 3 ** 5 == 243 and 2 ** 8 == 256 and 2 ** 5 * 2 ** 5 == 2 ** 10 and 5 ** 7 // 5 ** 4 == 125 and 2 ** 10 == 1024

F_POW = TBL([('\\(n\\)', '\\(n\\)'), '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'],
            [['\\(2^n\\)', '2', '4', '8', '16', '32', '64', '128', '256', '512', '1024'], ['\\(n^2\\)', '1', '4', '9', '16', '25', '36', '49', '64', '81', '100']],
            ('Some powers to remember', 'Một số lũy thừa nên nhớ'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Multiplication (Lesson 5)', 'Phép nhân (Bài 5)'))
goals = [
 (r'write a product of equal factors as a power; name the base and the exponent;', r'viết gọn tích các thừa số bằng nhau dưới dạng [[lũy thừa]]; chỉ ra [[cơ số]], [[số mũ]];'),
 (r'multiply and divide two powers with the same base;', r'nhân, chia hai lũy thừa cùng cơ số;'),
 (r'compare powers and use powers of 10 and powers of 2 in real situations.', r'so sánh lũy thừa; dùng lũy thừa của 10, của 2 trong tình huống thực tế.')]
vocab = [
 (r'<b>power</b> \(a^n\): <b>base</b> \(a\), <b>exponent</b> \(n\).', r'[[Lũy thừa]] \(a^n\): [[cơ số]] \(a\), [[số mũ]] \(n\).'),
 (r'<b>squared</b>: \(a^2\); <b>cubed</b>: \(a^3\).', r'\(a^2\): \(a\) [[bình phương]]; \(a^3\): \(a\) [[lập phương]].'),
 (r'\(a^n\) is read “\(a\) to the power of \(n\)” or “\(a\) to the \(n\)-th power”.', r'\(a^n\) đọc là “\(a\) mũ \(n\)” hoặc “lũy thừa bậc \(n\) của \(a\)”.')]
phrases = [
 (r'<b>\(3^5\) is read “three to the power of five”.</b>', r'\(3^5\) đọc là “ba mũ năm”.'),
 (r'<b>To multiply two powers with the same base, keep the base and add the exponents.</b>', r'Khi nhân hai lũy thừa cùng cơ số, ta giữ nguyên cơ số và cộng các số mũ.'),
 (r'<b>The number of bacteria doubles every hour.</b>', r'Số vi khuẩn tăng gấp đôi sau mỗi giờ.')]
review = T(r'<b>Lesson 5.</b> Product, factors; \(4\cdot 25=100\), \(8\cdot 125=1000\).', r'<b>Bài 5.</b> Tích, thừa số; \(4\cdot 25=100\), \(8\cdot 125=1000\).')

theory = '<h3>6.1 %s</h3>' % TI('Powers with natural exponents', 'Lũy thừa với số mũ tự nhiên')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'\(a^n=\underbrace{a\cdot a\cdot\ldots\cdot a}_{n\ \text{factors}}\) (\(n\in\mathbb{N}^*\)): \(a\) is the <b>base</b>, \(n\) the <b>exponent</b>. By convention \(a^1=a\) and \(a^0=1\) (\(a\ne 0\)).', r'\(a^n=\underbrace{a\cdot a\cdot\ldots\cdot a}_{n\ \text{thừa số}}\) (\(n\in\mathbb{N}^*\)): \(a\) là <b>cơ số</b>, \(n\) là <b>số mũ</b>. Quy ước \(a^1=a\) và \(a^0=1\) (\(a\ne 0\)).'),
  T(r'\(a^2\) is “\(a\) squared”, \(a^3\) is “\(a\) cubed”. \(10^n\) is 1 followed by \(n\) zeros: \(10^6=1\,000\,000\).', r'\(a^2\) đọc là “\(a\) bình phương”, \(a^3\) đọc là “\(a\) lập phương”. \(10^n\) là số 1 và theo sau là \(n\) chữ số 0: \(10^6=1\,000\,000\).'), F_POW)
theory += '<h3>6.2 %s</h3>' % TI('Multiplying and dividing powers with the same base', 'Nhân, chia hai lũy thừa cùng cơ số')
theory += BOX('mint', ('Rules', 'Quy tắc'),
  T(r'\(a^m\cdot a^n=a^{m+n}\) — keep the base, add the exponents.', r'\(a^m\cdot a^n=a^{m+n}\) — giữ nguyên cơ số, cộng các số mũ.'),
  T(r'\(a^m\div a^n=a^{m-n}\) (\(a\ne 0\), \(m\ge n\)) — keep the base, subtract the exponents.', r'\(a^m:a^n=a^{m-n}\) (\(a\ne 0\), \(m\ge n\)) — giữ nguyên cơ số, trừ các số mũ.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Base and exponent', 'Cơ số và số mũ'),
  T(r'a) Write \(3\cdot 3\cdot 3\cdot 3\cdot 3\) as a power, name the base and the exponent and read it. b) Calculate \(2^5\) and \(5^2\).', r'a) Viết tích \(3\cdot 3\cdot 3\cdot 3\cdot 3\) dưới dạng lũy thừa, chỉ ra cơ số, số mũ và đọc lũy thừa đó. b) Tính \(2^5\) và \(5^2\).'),
  ('Count the equal factors.', 'Đếm số thừa số bằng nhau.'),
  [T(r'a) \(3^5\): base 3, exponent 5; “three to the power of five”.', r'a) \(3^5\): cơ số 3, số mũ 5; đọc là “ba mũ năm”.'),
   T(r'b) \(2^5=2\cdot 2\cdot 2\cdot 2\cdot 2=32\); \(5^2=5\cdot 5=25\). So \(2^5\ne 5^2\).', r'b) \(2^5=2\cdot 2\cdot 2\cdot 2\cdot 2=32\); \(5^2=5\cdot 5=25\). Vậy \(2^5\ne 5^2\).')],
  T(r'\(3^5\); 32 and 25.', r'\(3^5\); 32 và 25.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Same base', 'Cùng cơ số'),
  T(r'Write as a single power: a) \(2^5\cdot 2^5\); b) \(5^7\div 5^4\); c) \(3^4\cdot 27\).', r'Viết kết quả dưới dạng một lũy thừa: a) \(2^5\cdot 2^5\); b) \(5^7:5^4\); c) \(3^4\cdot 27\).'),
  ('In c) write 27 as a power of 3.', 'Ở câu c) viết 27 dưới dạng lũy thừa của 3.'),
  [T(r'a) \(2^{5+5}=2^{10}\). b) \(5^{7-4}=5^3\).', r'a) \(2^{5+5}=2^{10}\). b) \(5^{7-4}=5^3\).'),
   T(r'c) \(27=3^3\), so \(3^4\cdot 3^3=3^7\).', r'c) \(27=3^3\) nên \(3^4\cdot 3^3=3^7\).')],
  T(r'\(2^{10}\); \(5^3\); \(3^7\).', r'\(2^{10}\); \(5^3\); \(3^7\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Powers of 10', 'Lũy thừa của 10'),
  T(r'a) Write \(1\,000\,000\) and \(10\,000\) as powers of 10. b) Write \(4\,500\,000\) as a product of a number and a power of 10.', r'a) Viết \(1\,000\,000\) và \(10\,000\) dưới dạng lũy thừa của 10. b) Viết \(4\,500\,000\) dưới dạng tích của một số với một lũy thừa của 10.'),
  ('Count the zeros.', 'Đếm số chữ số 0.'),
  [T(r'a) \(1\,000\,000=10^6\); \(10\,000=10^4\).', r'a) \(1\,000\,000=10^6\); \(10\,000=10^4\).'),
   T(r'b) \(4\,500\,000=45\cdot 100\,000=45\cdot 10^5\).', r'b) \(4\,500\,000=45\cdot 100\,000=45\cdot 10^5\).')],
  T(r'\(10^6\); \(10^4\); \(45\cdot 10^5\).', r'\(10^6\); \(10^4\); \(45\cdot 10^5\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Compare powers', 'So sánh lũy thừa'),
  T(r'Compare: a) \(2^3\) and \(3^2\); b) \(2^{10}\) and \(10^3\); c) find \(n\) if \(2^n=64\).', r'So sánh: a) \(2^3\) và \(3^2\); b) \(2^{10}\) và \(10^3\); c) tìm \(n\), biết \(2^n=64\).'),
  ('Calculate each power.', 'Tính giá trị từng lũy thừa.'),
  [T(r'a) \(8\lt 9\), so \(2^3\lt 3^2\). b) \(2^{10}=1024\gt 1000=10^3\).', r'a) \(8\lt 9\) nên \(2^3\lt 3^2\). b) \(2^{10}=1024\gt 1000=10^3\).'),
   T(r'c) \(64=2^6\), so \(n=6\).', r'c) \(64=2^6\) nên \(n=6\).')],
  T(r'\(2^3\lt 3^2\); \(2^{10}\gt 10^3\); \(n=6\).', r'\(2^3\lt 3^2\); \(2^{10}\gt 10^3\); \(n=6\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Bacteria', 'Vi khuẩn'),
  T(r'A bacterium divides into two every hour. Starting from 1 bacterium, how many bacteria are there after 8 hours? After how many hours are there more than 1000 bacteria?', r'Một con vi khuẩn cứ sau mỗi giờ lại tách đôi thành hai con. Bắt đầu từ 1 con, sau 8 giờ có bao nhiêu con vi khuẩn? Sau ít nhất bao nhiêu giờ thì có hơn 1000 con?'),
  ('After \\(n\\) hours there are \\(2^n\\) bacteria.', 'Sau \\(n\\) giờ có \\(2^n\\) con.'),
  [T(r'After 8 hours: \(2^8=256\) bacteria.', r'Sau 8 giờ: \(2^8=256\) con.'),
   T(r'\(2^9=512\lt 1000\lt 1024=2^{10}\): after 10 hours.', r'\(2^9=512\lt 1000\lt 1024=2^{10}\): sau 10 giờ.')],
  T(r'256 bacteria; 10 hours.', r'256 con; 10 giờ.'))

_SETS = sp_g6.BANK(sp_g6.L6_GROUPS, start=1, seeds=(6061, 6062, 6063))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>\(a^n\) is not \(a\cdot n\):</b> \(2^3=8\), not 6.', r'<b>\(a^n\) không phải \(a\cdot n\):</b> \(2^3=8\), không phải 6.'),
 (r'<b>Multiplying the exponents:</b> \(5^3\cdot 5^2=5^5\), not \(5^6\).', r'<b>Nhân các số mũ:</b> \(5^3\cdot 5^2=5^5\), không phải \(5^6\).'),
 (r'<b>Multiplying the bases:</b> \(3^2\cdot 3^4=3^6\), not \(9^6\).', r'<b>Nhân các cơ số:</b> \(3^2\cdot 3^4=3^6\), không phải \(9^6\).')]
summary = [
 (r'\(a^n\) = product of \(n\) factors equal to \(a\); \(a^1=a\), \(a^0=1\).', r'\(a^n\) là tích của \(n\) thừa số bằng \(a\); \(a^1=a\), \(a^0=1\).'),
 (r'\(a^m\cdot a^n=a^{m+n}\); \(a^m\div a^n=a^{m-n}\) (\(a\ne 0\), \(m\ge n\)).', r'\(a^m\cdot a^n=a^{m+n}\); \(a^m:a^n=a^{m-n}\) (\(a\ne 0\), \(m\ge n\)).'),
 (r'\(10^n\): 1 followed by \(n\) zeros.', r'\(10^n\): số 1 và theo sau là \(n\) chữ số 0.'),
 (r'Key English: power, base, exponent, squared, cubed.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[lũy thừa]], [[cơ số]], [[số mũ]], [[bình phương]], [[lập phương]].')]
checks = [
 (r'I can write a product of equal factors as a power.', r'Em viết gọn được tích các thừa số bằng nhau dưới dạng lũy thừa.'),
 (r'I can multiply and divide powers with the same base.', r'Em nhân, chia được hai lũy thừa cùng cơ số.'),
 (r'I can compare powers.', r'Em so sánh được các lũy thừa.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Powers with Natural Exponents', title_vi='Lũy thừa với số mũ tự nhiên', topic=TOPIC,
       folder='natural-numbers', file='powers', catalog_title_vi='Lũy thừa với số mũ tự nhiên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Powers, base and exponent; squares and cubes; multiplying and dividing powers with the same base; powers of 10.', level='Basic', minutes=45,
       description_vi='Bài 6 – Lũy thừa, cơ số, số mũ; bình phương, lập phương; nhân, chia hai lũy thừa cùng cơ số; lũy thừa của 10.',
       tags_vi=['lũy thừa', 'số mũ'], prerequisites=['g6-natural-05'], tags=['power', 'exponent'], order=60)
