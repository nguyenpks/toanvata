# -*- coding: utf-8 -*-
"""Nội dung bài g7-rational-03 = Toán 7 KNTT, Bài 3: Lũy thừa với số mũ tự nhiên của một số hữu tỉ – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 1 – Lesson 3 (tr. 13–14)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fractions import Fraction as F

LID = 'g7-rational-03'
CH = 'Số hữu tỉ'
TOPIC = ('Rational Numbers', CH)
ensure_vocab([
 ('g7-sci-notation', 'scientific notation', 'kí hiệu khoa học', CH, '347 000 000 000 = 3.47 × 10¹¹ in scientific notation.', '\\(a\\cdot 10^n\\)'),
 ('g7-power-of-power', 'power of a power', 'lũy thừa của lũy thừa', CH, 'For a power of a power, multiply the exponents.', '\\((x^m)^n\\)'),
 ('g7-evaluate', 'evaluate', 'tính giá trị', CH, 'Evaluate (2/3)⁴.', ''),
])
load_vocab()
assert (F(2, 3) ** 2) ** 2 == F(16, 81) and F(-3, 5) ** 3 == F(-27, 125) and F(5, 2) ** 2 == F(25, 4)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 2; powers of natural numbers (grade 6)', 'Bài 2; lũy thừa của số tự nhiên (lớp 6)'))
goals = [
 (r'identify the base and the exponent; evaluate powers of rational numbers;', r'nhận biết [[cơ số]], [[số mũ]]; tính [[lũy thừa]] của số hữu tỉ;'),
 (r'multiply and divide powers with the same base; find a power of a power;', r'nhân, chia hai lũy thừa cùng cơ số; tính [[lũy thừa của lũy thừa]];'),
 (r'write large numbers in scientific notation.', r'viết số lớn dưới dạng [[kí hiệu khoa học]].')]
vocab = [
 (r'<b>power</b> \(x^n\) – <b>base</b> \(x\), <b>exponent</b> \(n\).', r'[[Lũy thừa]] \(x^n\) – [[cơ số]] \(x\), [[số mũ]] \(n\).'),
 (r'<b>power of a power</b> – \((x^m)^n=x^{m\cdot n}\).', r'[[Lũy thừa của lũy thừa]] – \((x^m)^n=x^{m\cdot n}\).'),
 (r'<b>evaluate</b> – find the value.', r'[[Tính giá trị]].'),
 (r'<b>scientific notation</b> – \(a\cdot 10^n\) with \(1\le a<10\).', r'[[Kí hiệu khoa học]] – \(a\cdot 10^n\) với \(1\le a<10\).')]
phrases = [
 (r'<b>\(\left(\dfrac{2}{3}\right)^4\) is read “two thirds to the fourth power”.</b>', r'\(\left(\dfrac{2}{3}\right)^4\) đọc là “hai phần ba mũ bốn”.'),
 (r'<b>Keep the base and add the exponents.</b>', r'Giữ nguyên cơ số và cộng các số mũ.'),
 (r'<b>Write the expression as a single power.</b>', r'Viết biểu thức dưới dạng một lũy thừa.')]
review = (T(r'<b>Grade 6.</b> \(a^n=a\cdot a\cdots a\) (\(n\) factors); \(a^m\cdot a^n=a^{m+n}\).', r'<b>Lớp 6.</b> \(a^n=a\cdot a\cdots a\) (\(n\) thừa số); \(a^m\cdot a^n=a^{m+n}\).'))

theory = '<h3>3.1 %s</h3>' % TI('Powers of a rational number', 'Lũy thừa với số mũ tự nhiên')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'\(x^n=\underbrace{x\cdot x\cdots x}_{n\text{ factors}}\) (\(n\in\mathbb{N}, n>1\)); \(x^1=x\); \(x^0=1\) (\(x\ne 0\)). \(\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}\).', r'\(x^n=\underbrace{x\cdot x\cdots x}_{n\text{ thừa số}}\) (\(n\in\mathbb{N}, n>1\)); \(x^1=x\); \(x^0=1\) (\(x\ne 0\)). \(\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}\).'),
  T(r'An even power of a negative number is positive; an odd power is negative.', r'Lũy thừa bậc chẵn của số âm là số dương; bậc lẻ là số âm.'))
theory += '<h3>3.2 %s</h3>' % TI('Rules', 'Các quy tắc')
theory += BOX('mint', ('Same base', 'Cùng cơ số'),
  T(r'\(x^m\cdot x^n=x^{m+n}\); \(x^m\div x^n=x^{m-n}\) (\(x\ne 0, m\ge n\)); \((x^m)^n=x^{m\cdot n}\).', r'\(x^m\cdot x^n=x^{m+n}\); \(x^m:x^n=x^{m-n}\) (\(x\ne 0, m\ge n\)); \((x^m)^n=x^{m\cdot n}\).'),
  T(r'<b>Scientific notation:</b> \(347\,000\,000\,000=3.47\cdot 10^{11}\).', r'<b>Kí hiệu khoa học:</b> \(347\,000\,000\,000=3{,}47\cdot 10^{11}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Base and exponent', 'Cơ số và số mũ'),
  T(r'In \(\left(-\dfrac{3}{5}\right)^{3}\), name the base and the exponent, then evaluate.', r'Trong \(\left(-\dfrac{3}{5}\right)^{3}\), chỉ ra cơ số, số mũ rồi tính.'),
  ('Odd exponent: negative result.', 'Số mũ lẻ: kết quả âm.'),
  [T(r'Base \(-\dfrac{3}{5}\), exponent \(3\); \(\left(-\dfrac{3}{5}\right)^{3}=-\dfrac{27}{125}\).', r'Cơ số \(-\dfrac{3}{5}\), số mũ \(3\); \(\left(-\dfrac{3}{5}\right)^{3}=-\dfrac{27}{125}\).')],
  T(r'\(-\dfrac{27}{125}\).', r'\(-\dfrac{27}{125}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('A single power', 'Viết thành một lũy thừa'),
  T(r'Write \(\left(-\dfrac{3}{5}\right)^{2}\cdot\left(-\dfrac{3}{5}\right)^{5}\div\left(-\dfrac{3}{5}\right)^{4}\) as a single power.', r'Viết \(\left(-\dfrac{3}{5}\right)^{2}\cdot\left(-\dfrac{3}{5}\right)^{5}:\left(-\dfrac{3}{5}\right)^{4}\) dưới dạng một lũy thừa.'),
  ('Add, then subtract the exponents.', 'Cộng rồi trừ các số mũ.'),
  [T(r'\(\left(-\dfrac{3}{5}\right)^{2+5-4}=\left(-\dfrac{3}{5}\right)^{3}\).', r'\(\left(-\dfrac{3}{5}\right)^{2+5-4}=\left(-\dfrac{3}{5}\right)^{3}\).')],
  T(r'\(\left(-\dfrac{3}{5}\right)^{3}\).', r'\(\left(-\dfrac{3}{5}\right)^{3}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Power of a power', 'Lũy thừa của lũy thừa'),
  T(r'Evaluate \(\left[\left(\dfrac{2}{3}\right)^{2}\right]^{2}\).', r'Tính \(\left[\left(\dfrac{2}{3}\right)^{2}\right]^{2}\).'),
  ('Multiply the exponents.', 'Nhân các số mũ.'),
  [T(r'\(\left(\dfrac{2}{3}\right)^{4}=\dfrac{2^4}{3^4}=\dfrac{16}{81}\).', r'\(\left(\dfrac{2}{3}\right)^{4}=\dfrac{2^4}{3^4}=\dfrac{16}{81}\).')], T(r'\(\dfrac{16}{81}\).', r'\(\dfrac{16}{81}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Find the exponent', 'Tìm số mũ'),
  T(r'Find \(x\): \(\dfrac{0.7^{9}}{0.7^{x}}=0.7^{3}\).', r'Tìm \(x\): \(\dfrac{0{,}7^{9}}{0{,}7^{x}}=0{,}7^{3}\).'),
  ('\\(9-x=3\\).', '\\(9-x=3\\).'),
  [T(r'\(0.7^{9-x}=0.7^{3}\Rightarrow 9-x=3\Rightarrow x=6\).', r'\(0{,}7^{9-x}=0{,}7^{3}\Rightarrow 9-x=3\Rightarrow x=6\).')], T(r'\(x=6\).', r'\(x=6\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Scientific notation', 'Kí hiệu khoa học'),
  T(r'About 347 000 000 000 emails are sent every day. Write this number in scientific notation. A square garden has side \(\dfrac{5}{2}\) m; find its area using a power.', r'Mỗi ngày có khoảng 347 000 000 000 thư điện tử được gửi đi. Viết số này dưới dạng kí hiệu khoa học. Một mảnh vườn hình vuông cạnh \(\dfrac{5}{2}\) m; dùng lũy thừa để tính diện tích.'),
  ('\\(1\\le a<10\\).', '\\(1\\le a<10\\).'),
  [T(r'\(347\,000\,000\,000=3.47\cdot 10^{11}\); area \(\left(\dfrac{5}{2}\right)^2=\dfrac{25}{4}=6.25\) m².', r'\(347\,000\,000\,000=3{,}47\cdot 10^{11}\); diện tích \(\left(\dfrac{5}{2}\right)^2=\dfrac{25}{4}=6{,}25\) m².')],
  T(r'\(3.47\cdot 10^{11}\); 6.25 m².', r'\(3{,}47\cdot 10^{11}\); 6,25 m².'))

_SETS = sp_g7.BANK(sp_g7.L3_GROUPS, start=1, seeds=(7031, 7032, 7033))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>\(x^m\cdot x^n\ne x^{m\cdot n}\):</b> add the exponents.', r'<b>\(x^m\cdot x^n\ne x^{m\cdot n}\):</b> phải cộng các số mũ.'),
 (r'<b>\(-\dfrac{1}{2}^{2}\) vs \(\left(-\dfrac{1}{2}\right)^{2}\):</b> brackets matter.', r'<b>\(-\dfrac{1}{2}^{2}\) khác \(\left(-\dfrac{1}{2}\right)^{2}\):</b> chú ý dấu ngoặc.'),
 (r'<b>\(x^0=0\)</b> is wrong: \(x^0=1\) (\(x\ne 0\)).', r'<b>\(x^0=0\)</b> là sai: \(x^0=1\) (\(x\ne 0\)).'),
 (r'<b>Scientific notation:</b> \(34.7\cdot 10^{10}\) is not scientific notation because \(34.7\ge 10\).', r'<b>Kí hiệu khoa học:</b> \(34{,}7\cdot 10^{10}\) không phải kí hiệu khoa học vì \(34{,}7\ge 10\).')]
summary = [
 (r'\(x^m\cdot x^n=x^{m+n}\), \(x^m\div x^n=x^{m-n}\), \((x^m)^n=x^{mn}\), \(x^0=1\).', r'\(x^m\cdot x^n=x^{m+n}\), \(x^m:x^n=x^{m-n}\), \((x^m)^n=x^{mn}\), \(x^0=1\).'),
 (r'\(\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}\); even power of a negative number is positive.', r'\(\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}\); lũy thừa bậc chẵn của số âm là số dương.'),
 (r'Key English: power, base, exponent, power of a power, evaluate, scientific notation.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[lũy thừa]], [[cơ số]], [[số mũ]], [[lũy thừa của lũy thừa]], [[tính giá trị]], [[kí hiệu khoa học]].')]
checks = [
 (r'I can evaluate powers of rational numbers.', r'Em tính được lũy thừa của số hữu tỉ.'),
 (r'I can use the rules for powers with the same base.', r'Em dùng được quy tắc nhân, chia lũy thừa cùng cơ số.'),
 (r'I can write numbers in scientific notation.', r'Em viết được số dưới dạng kí hiệu khoa học.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Natural-Number Exponents with Rational Bases', title_vi='Lũy thừa với số mũ tự nhiên của một số hữu tỉ', topic=TOPIC,
       folder='rational-numbers', file='powers', catalog_title_vi='Lũy thừa với số mũ tự nhiên của một số hữu tỉ',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Powers of rational numbers; multiplying and dividing powers; scientific notation.', level='Basic', minutes=45,
       description_vi='Bài 3 – Lũy thừa với số mũ tự nhiên của số hữu tỉ; nhân, chia lũy thừa cùng cơ số; kí hiệu khoa học.',
       tags_vi=['lũy thừa', 'số hữu tỉ'],
       prerequisites=['g7-rational-02'], tags=['powers', 'exponents'], order=30)
