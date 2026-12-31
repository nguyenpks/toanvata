# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-02 = Toán 6 KNTT, Bài 2: Cách ghi số tự nhiên (Tập hợp các số tự nhiên) – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 2."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import sp_g6

LID = 'g6-natural-02'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-digit', 'digit', 'chữ số', CH, '32 019 has five digits.', ''),
 ('g6-place-value', 'place value', 'giá trị theo hàng (của chữ số)', CH, 'In 32 019 the place value of 3 is 30 000.', ''),
 ('g6-expanded-form', 'expanded form', 'dạng tổng giá trị các chữ số', CH, '345 = 300 + 40 + 5.', ''),
 ('g6-roman', 'Roman numeral', 'số La Mã', CH, 'XIV = 14.', ''),
 ('g6-decimal-system', 'decimal (base-ten) system', 'hệ thập phân', CH, 'We write numbers in the decimal system.', ''),
])
load_vocab()
assert 3 * 10000 + 2 * 1000 + 0 * 100 + 1 * 10 + 9 == 32019 and 3 * 10000 + 4 * 1000 + 6 * 100 + 4 == 34604

F_PLACE = TBL([('Place', 'Hàng'), ('ten thousands', 'chục nghìn'), ('thousands', 'nghìn'), ('hundreds', 'trăm'), ('tens', 'chục'), ('ones', 'đơn vị')],
              [[('Digit', 'Chữ số'), '3', '2', '0', '1', '9'], [('Value', 'Giá trị'), '\\(30\\,000\\)', '\\(2000\\)', '\\(0\\)', '\\(10\\)', '\\(9\\)']],
              ('The number 32 019', 'Số 32 019'))
F_ROMAN = TBL([('Symbol', 'Kí hiệu'), 'I', 'V', 'X', 'IV', 'IX'], [[('Value', 'Giá trị'), '1', '5', '10', '4', '9']])

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Sets (Lesson 1)', 'Tập hợp (Bài 1)'))
goals = [
 (r'read and write natural numbers; name the place of each digit and its value;', r'đọc, viết số tự nhiên; chỉ ra hàng và giá trị của mỗi [[chữ số]];'),
 (r'write a natural number as the sum of the values of its digits;', r'viết số tự nhiên dưới dạng tổng giá trị các chữ số của nó;'),
 (r'read and write Roman numerals up to 30.', r'đọc, viết các [[số La Mã]] không quá 30.')]
vocab = [
 (r'<b>digit</b> – the ten symbols 0, 1, 2, …, 9; <b>place</b>: ones, tens, hundreds, thousands, …', r'[[Chữ số]] – mười kí hiệu 0; 1; 2; …; 9; [[hàng|hàng (của chữ số)]]: đơn vị, chục, trăm, nghìn, …'),
 (r'<b>place value</b>, <b>expanded form</b>: \(345=300+40+5\).', r'[[Giá trị của chữ số|giá trị theo hàng (của chữ số)]], [[dạng tổng|dạng tổng giá trị các chữ số]]: \(345=300+40+5\).'),
 (r'<b>Roman numeral</b>, <b>decimal system</b>.', r'[[Số La Mã]], [[hệ thập phân]].')]
phrases = [
 (r'<b>In 32 019, the digit 3 is in the ten thousands place; its value is 30 000.</b>', r'Trong số 32 019, chữ số 3 ở hàng chục nghìn, có giá trị 30 000.'),
 (r'<b>Write 34 604 in expanded form.</b>', r'Viết số 34 604 dưới dạng tổng giá trị các chữ số của nó.'),
 (r'<b>XIV is the Roman numeral for 14.</b>', r'XIV là số La Mã biểu diễn số 14.')]
review = T(r'<b>Lesson 1.</b> \(\mathbb{N}=\{0; 1; 2; 3; \ldots\}\), \(\mathbb{N}^*=\{1; 2; 3; \ldots\}\).', r'<b>Bài 1.</b> \(\mathbb{N}=\{0; 1; 2; 3; \ldots\}\), \(\mathbb{N}^*=\{1; 2; 3; \ldots\}\).')

theory = '<h3>2.1 %s</h3>' % TI('The decimal system', 'Hệ thập phân')
theory += BOX('blue', ('Digits and places', 'Chữ số và hàng'),
  T(r'We write natural numbers with the ten <b>digits</b> 0, 1, 2, …, 9. In the <b>decimal system</b>, every 10 units of a place make 1 unit of the next place on the left.', r'Ta dùng mười <b>chữ số</b> 0; 1; 2; …; 9 để ghi số tự nhiên. Trong <b>hệ thập phân</b>, cứ 10 đơn vị ở một hàng thì làm thành 1 đơn vị ở hàng liền trước nó.'),
  T(r'The <b>value</b> of a digit depends on its place:', r'<b>Giá trị</b> của mỗi chữ số phụ thuộc vào vị trí (hàng) của nó:'), F_PLACE,
  T(r'<b>Expanded form:</b> \(32\,019=30\,000+2000+10+9\); \(\overline{abc}=a\cdot 100+b\cdot 10+c\) (\(a\ne 0\)).', r'<b>Dạng tổng:</b> \(32\,019=30\,000+2000+10+9\); \(\overline{abc}=a\cdot 100+b\cdot 10+c\) (\(a\ne 0\)).'),
  T(r'Large numbers are written in groups of three digits from the right: \(4\,500\,000\) (four million five hundred thousand).', r'Số có nhiều chữ số được tách thành từng nhóm ba chữ số kể từ phải sang: \(4\,500\,000\) (bốn triệu năm trăm nghìn).'))
theory += '<h3>2.2 %s</h3>' % TI('Roman numerals', 'Số La Mã')
theory += BOX('mint', ('Roman numerals up to 30', 'Số La Mã không quá 30'), F_ROMAN,
  T(r'Combine the symbols: XX = 20, XXIV = 24, XXIX = 29. A symbol is not repeated more than three times in a row (4 is IV, not IIII). There is no Roman numeral for 0.', r'Ghép các kí hiệu: XX = 20, XXIV = 24, XXIX = 29. Một kí hiệu không viết liền nhau quá ba lần (4 là IV, không viết IIII). Không có số La Mã biểu diễn số 0.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Places and values', 'Hàng và giá trị'),
  T(r'In the number \(32\,019\): a) which digit is in the thousands place? b) what is the value of the digit 3? c) in which place is the digit 0?', r'Trong số \(32\,019\): a) chữ số hàng nghìn là chữ số nào? b) chữ số 3 có giá trị bao nhiêu? c) chữ số 0 thuộc hàng nào?'),
  ('Count places from the right.', 'Đếm hàng từ phải sang trái.'),
  [T(r'Ones 9, tens 1, hundreds 0, thousands 2, ten thousands 3.', r'Đơn vị 9, chục 1, trăm 0, nghìn 2, chục nghìn 3.')],
  T(r'a) 2; b) \(30\,000\); c) the hundreds place.', r'a) 2; b) \(30\,000\); c) hàng trăm.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Expanded form', 'Dạng tổng giá trị các chữ số'),
  T(r'Write in expanded form: a) \(34\,604\); b) \(\overline{ab0c}\) (\(a\ne 0\)).', r'Viết dưới dạng tổng giá trị các chữ số: a) \(34\,604\); b) \(\overline{ab0c}\) (\(a\ne 0\)).'),
  ('Skip the digits 0.', 'Bỏ qua các chữ số 0.'),
  [T(r'a) \(34\,604=30\,000+4000+600+4\).', r'a) \(34\,604=30\,000+4000+600+4\).'),
   T(r'b) \(\overline{ab0c}=a\cdot 1000+b\cdot 100+c\).', r'b) \(\overline{ab0c}=a\cdot 1000+b\cdot 100+c\).')],
  T(r'\(30\,000+4000+600+4\); \(a\cdot 1000+b\cdot 100+c\).', r'\(30\,000+4000+600+4\); \(a\cdot 1000+b\cdot 100+c\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Roman numerals', 'Số La Mã'),
  T(r'a) Read XVI, XXII, XXIX. b) Write 14 and 27 in Roman numerals.', r'a) Đọc các số La Mã XVI, XXII, XXIX. b) Viết các số 14 và 27 bằng số La Mã.'),
  ('Split into tens and ones.', 'Tách thành phần chục và phần đơn vị.'),
  [T(r'a) XVI = 10 + 6 = 16; XXII = 20 + 2 = 22; XXIX = 20 + 9 = 29.', r'a) XVI = 10 + 6 = 16; XXII = 20 + 2 = 22; XXIX = 20 + 9 = 29.'),
   T(r'b) 14 = 10 + 4 = XIV; 27 = 20 + 7 = XXVII.', r'b) 14 = 10 + 4 = XIV; 27 = 20 + 7 = XXVII.')],
  T(r'16, 22, 29; XIV, XXVII.', r'16; 22; 29; XIV, XXVII.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('How many tens?', 'Có bao nhiêu chục?'),
  T(r'a) How many hundreds does \(2345\) have altogether? b) How many tens? c) Is “the hundreds digit” the same as “the number of hundreds”?', r'a) Số \(2345\) có tất cả bao nhiêu trăm? b) Có tất cả bao nhiêu chục? c) “Chữ số hàng trăm” có giống “số trăm” không?'),
  ('Remove the last digits.', 'Bỏ đi các chữ số cuối.'),
  [T(r'a) \(2345=23\cdot 100+45\): 23 hundreds. b) \(2345=234\cdot 10+5\): 234 tens.', r'a) \(2345=23\cdot 100+45\): có 23 trăm. b) \(2345=234\cdot 10+5\): có 234 chục.'),
   T(r'c) No: the hundreds digit is 3, but the number of hundreds is 23.', r'c) Không: chữ số hàng trăm là 3, còn số trăm là 23.')],
  T(r'23 hundreds; 234 tens.', r'23 trăm; 234 chục.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Making numbers', 'Lập số'),
  T(r'Using each of the digits 0, 3, 5, 8 exactly once, write a) the largest four-digit number; b) the smallest four-digit number. c) With matchsticks, how can you move one stick to turn the wrong statement “XI = IX” into a true one?', r'Dùng mỗi chữ số 0; 3; 5; 8 đúng một lần, hãy viết a) số lớn nhất có bốn chữ số; b) số nhỏ nhất có bốn chữ số. c) Với các que diêm xếp thành “XI = IX” (sai), hãy chuyển một que để được đẳng thức đúng.'),
  ('The first digit cannot be 0.', 'Chữ số đầu tiên phải khác 0.'),
  [T(r'a) Largest digits first: 8530. b) Smallest non-zero digit first, then 0: 3058.', r'a) Chữ số lớn đứng trước: 8530. b) Chữ số nhỏ nhất khác 0 đứng đầu, rồi đến 0: 3058.'),
   T(r'c) Move the I of “XI” to the right of the X on the other side: “X = X”, which is true.', r'c) Chuyển que I của “XI” sang bên phải chữ X còn lại: “X = X” là đẳng thức đúng.')],
  T(r'8530; 3058.', r'8530; 3058.'))

_SETS = sp_g6.BANK(sp_g6.L2_GROUPS, start=1, seeds=(6021, 6022, 6023))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Digit or value?</b> In \(5\,738\) the digit 7 has value 700, not 7.', r'<b>Chữ số hay giá trị?</b> Trong \(5738\), chữ số 7 có giá trị 700, không phải 7.'),
 (r'<b>Writing IIII or VIIII:</b> 4 is IV and 9 is IX.', r'<b>Viết IIII hoặc VIIII:</b> 4 là IV, 9 là IX.'),
 (r'<b>Putting 0 first:</b> 0358 is not a four-digit number.', r'<b>Đặt chữ số 0 lên đầu:</b> 0358 không phải là số có bốn chữ số.')]
summary = [
 (r'The value of a digit depends on its place: ones, tens, hundreds, thousands, …', r'Giá trị của chữ số phụ thuộc vào hàng: đơn vị, chục, trăm, nghìn, …'),
 (r'Every natural number can be written as the sum of the values of its digits.', r'Mọi số tự nhiên đều viết được dưới dạng tổng giá trị các chữ số của nó.'),
 (r'Roman numerals: I = 1, V = 5, X = 10; IV = 4, IX = 9.', r'Số La Mã: I = 1, V = 5, X = 10; IV = 4, IX = 9.'),
 (r'Key English: digit, place value, expanded form, Roman numeral, decimal system.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[chữ số]], [[hàng|hàng (của chữ số)]], [[dạng tổng giá trị các chữ số]], [[số La Mã]], [[hệ thập phân]].')]
checks = [
 (r'I can name the place and the value of a digit.', r'Em chỉ ra được hàng và giá trị của một chữ số.'),
 (r'I can write a number in expanded form.', r'Em viết được số dưới dạng tổng giá trị các chữ số.'),
 (r'I can read and write Roman numerals up to 30.', r'Em đọc, viết được số La Mã không quá 30.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Set of Natural Numbers', title_vi='Cách ghi số tự nhiên', topic=TOPIC,
       folder='natural-numbers', file='natural-numbers', catalog_title_vi='Cách ghi số tự nhiên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Digits, places and place values; expanded form; Roman numerals up to 30.', level='Basic', minutes=45,
       description_vi='Bài 2 – Hệ thập phân, hàng và giá trị của chữ số, dạng tổng; số La Mã không quá 30.',
       tags_vi=['chữ số', 'số La Mã'], prerequisites=['g6-natural-01'], tags=['digit', 'Roman numeral'], order=20)
