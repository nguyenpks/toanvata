# -*- coding: utf-8 -*-
"""Nội dung bài g6-decimals-01 = Toán 6 KNTT, Bài 28: Số thập phân – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 7 – Lesson 28. Số thập phân viết {,} (Mức 1 dấu phẩy, tiếng Anh dấu chấm)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import NUMLINE, TBL
import sp_g6f

LID = 'g6-decimals-01'
CH = 'Số thập phân'
TOPIC = ('Decimals', CH)
ensure_vocab([
 ('g6-decimal', 'decimal', 'số thập phân', CH, 'A number like 3.14 is a decimal.', ''),
 ('g6-dec-frac', 'decimal fraction', 'phân số thập phân', CH, 'The fraction 17/10 is a decimal fraction.', ''),
 ('g6-dec-point', 'decimal point', 'dấu phẩy (dấu chấm) thập phân', CH, 'In English we write a point for the decimal point.', ''),
 ('g6-dec-whole', 'whole-number part (of a decimal)', 'phần số nguyên (của số thập phân)', CH, 'For −215.417 the whole-number part is 215.', ''),
 ('g6-dec-part', 'decimal part', 'phần thập phân', CH, 'For −215.417 the decimal part is 417.', ''),
 ('g6-tenth', 'tenth / hundredth / thousandth', 'hàng phần mười / phần trăm / phần nghìn', CH, 'In 4.25 the digit 2 is in the tenths place.', ''),
])
load_vocab()

F_NL = NUMLINE(-2, 2, 1, pts=[('-1.5', 'A'), ('0.5', 'B')], cap=('\\(-1{,}5\\lt 0{,}5\\): \\(A\\) lies to the left of \\(B\\).', '\\(-1{,}5\\lt 0{,}5\\): điểm \\(A\\) nằm bên trái điểm \\(B\\).'), px=440, u=1.6)
F_PL = TBL([('Number', 'Số'), ('Whole-number part', 'Phần số nguyên'), ('Tenths', 'Phần mười'), ('Hundredths', 'Phần trăm'), ('Thousandths', 'Phần nghìn')],
           [['\\(-215{,}417\\)', '\\(215\\)', '\\(4\\)', '\\(1\\)', '\\(7\\)']], ('\\(-215{,}417\\) is read “negative two hundred fifteen point four one seven”.', '\\(-215{,}417\\) đọc là “âm hai trăm mười lăm phẩy bốn trăm mười bảy”.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Fractions (Chapter 6)', 'Phân số (Chương 6)'))
goals = [
 (r'recognize decimal fractions and write them as decimals (including negative decimals);', r'nhận biết [[phân số thập phân]] và viết dưới dạng [[số thập phân]] (kể cả số thập phân âm);'),
 (r'name the whole-number part, the decimal part and the places of a decimal; find the opposite number;', r'chỉ ra [[phần số nguyên|phần số nguyên (của số thập phân)]], [[phần thập phân]], các hàng của số thập phân; tìm số đối;'),
 (r'compare and order decimals.', r'so sánh, sắp xếp các số thập phân.')]
vocab = [
 (r'<b>decimal</b>, <b>decimal fraction</b>, <b>decimal point</b>.', r'[[Số thập phân]], [[phân số thập phân]], [[dấu phẩy|dấu phẩy (dấu chấm) thập phân]].'),
 (r'<b>whole-number part</b>, <b>decimal part</b>; <b>tenths</b>, <b>hundredths</b>, <b>thousandths</b>.', r'[[Phần số nguyên|phần số nguyên (của số thập phân)]], [[phần thập phân]]; [[hàng phần mười|hàng phần mười / phần trăm / phần nghìn]], phần trăm, phần nghìn.'),
 (r'In English the decimal point is a point: 3.14 (Vietnamese: 3,14).', r'Tiếng Việt dùng dấu phẩy: 3,14; tiếng Anh dùng dấu chấm: 3.14.')]
phrases = [
 (r'<b>\(3.14\) is read “three point one four”.</b>', r'\(3{,}14\) đọc là “ba phẩy mười bốn”.'),
 (r'<b>Line up the decimal points before comparing the place values.</b>', r'Viết thẳng hàng dấu phẩy trước khi so sánh các hàng.'),
 (r'<b>Every negative decimal is less than zero.</b>', r'Mọi số thập phân âm đều nhỏ hơn 0.')]
review = T(r'<b>Primary school.</b> Decimals such as 2.5 and 0.75. <b>Chapter 6.</b> Fractions; negative fractions.', r'<b>Tiểu học.</b> Số thập phân như 2,5; 0,75. <b>Chương 6.</b> Phân số; phân số âm.')

theory = '<h3>28.1 %s</h3>' % TI('Decimal fractions and decimals', 'Phân số thập phân và số thập phân')
theory += BOX('blue', ('Decimals', 'Số thập phân'),
  T(r'A <b>decimal fraction</b> has a denominator that is a power of 10: \(\dfrac{17}{10}\), \(\dfrac{-34}{100}\), \(\dfrac{5}{1000}\). It can be written as a <b>decimal</b>: \(\dfrac{17}{10}=1.7\), \(\dfrac{-34}{100}=-0.34\), \(\dfrac{5}{1000}=0.005\) (as many digits after the point as zeros in the denominator).', r'<b>Phân số thập phân</b> là phân số có mẫu là lũy thừa của 10: \(\dfrac{17}{10}\), \(\dfrac{-34}{100}\), \(\dfrac{5}{1000}\). Nó viết được dưới dạng <b>số thập phân</b>: \(\dfrac{17}{10}=1{,}7\), \(\dfrac{-34}{100}=-0{,}34\), \(\dfrac{5}{1000}=0{,}005\) (số chữ số ở phần thập phân bằng số chữ số 0 ở mẫu).'),
  T(r'A decimal has a <b>whole-number part</b> and a <b>decimal part</b>. The opposite of \(2.5\) is \(-2.5\).', r'Số thập phân gồm <b>phần số nguyên</b> (viết bên trái dấu phẩy) và <b>phần thập phân</b> (bên phải dấu phẩy). Số đối của \(2{,}5\) là \(-2{,}5\).'), F_PL)
theory += '<h3>28.2 %s</h3>' % TI('Comparing decimals', 'So sánh hai số thập phân')
theory += BOX('mint', ('Rules', 'Quy tắc'), F_NL,
  T(r'Every negative decimal is less than 0 and less than every positive decimal. For two positive decimals: compare the whole-number parts; if equal, compare tenths, then hundredths, … For two negative decimals: the one whose opposite is greater is smaller: \(-10.186\lt -10.08\) because \(10.186\gt 10.08\).', r'Mọi số thập phân âm đều nhỏ hơn 0 và nhỏ hơn mọi số thập phân dương. Với hai số thập phân dương: so sánh phần số nguyên; nếu bằng nhau thì so sánh hàng phần mười, phần trăm, … Với hai số thập phân âm: số nào có số đối lớn hơn thì nhỏ hơn: \(-10{,}186\lt -10{,}08\) vì \(10{,}186\gt 10{,}08\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Writing decimals', 'Viết số thập phân'),
  T(r'Write \(-\dfrac{17}{1000}\) as a decimal; then name its whole-number part and decimal part. Write \(\dfrac{-34}{100}\) and \(\dfrac{125}{10}\) as decimals.', r'Viết \(-\dfrac{17}{1000}\) dưới dạng số thập phân, chỉ ra phần số nguyên và phần thập phân. Viết \(\dfrac{-34}{100}\) và \(\dfrac{125}{10}\) dưới dạng số thập phân.'),
  ('Count the zeros of the denominator.', 'Đếm số chữ số 0 ở mẫu.'),
  [T(r'\(-\dfrac{17}{1000}=-0.017\) (3 digits after the point): whole-number part 0, decimal part 017.', r'\(-\dfrac{17}{1000}=-0{,}017\) (3 chữ số sau dấu phẩy): phần số nguyên 0, phần thập phân 017.'),
   T(r'\(\dfrac{-34}{100}=-0.34\); \(\dfrac{125}{10}=12.5\).', r'\(\dfrac{-34}{100}=-0{,}34\); \(\dfrac{125}{10}=12{,}5\).')],
  T(r'\(-0.017\); \(-0.34\); \(12.5\).', r'\(-0{,}017\); \(-0{,}34\); \(12{,}5\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Comparing', 'So sánh'),
  T(r'Compare: a) \(-10.186\) and \(-10.08\); b) \(7.009\) and \(7.09\); c) \(-0.5\) and \(0.01\).', r'So sánh: a) \(-10{,}186\) và \(-10{,}08\); b) \(7{,}009\) và \(7{,}09\); c) \(-0{,}5\) và \(0{,}01\).'),
  ('Line up the decimal points.', 'Viết thẳng hàng dấu phẩy.'),
  [T(r'a) \(10.186\gt 10.080\) (hundredths: \(8\gt 0\)), so \(-10.186\lt -10.08\).', r'a) \(10{,}186\gt 10{,}080\) (hàng phần trăm: \(8\gt 0\)) nên \(-10{,}186\lt -10{,}08\).'),
   T(r'b) Tenths equal (0), hundredths \(0\lt 9\): \(7.009\lt 7.09\). c) Negative \(\lt\) positive: \(-0.5\lt 0.01\).', r'b) Hàng phần mười bằng nhau (0), hàng phần trăm \(0\lt 9\): \(7{,}009\lt 7{,}09\). c) Số âm nhỏ hơn số dương: \(-0{,}5\lt 0{,}01\).')],
  T(r'\(\lt\); \(\lt\); \(\lt\).', r'\(\lt\); \(\lt\); \(\lt\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Decimals and fractions', 'Số thập phân và phân số'),
  T(r'Write as fractions in simplest form: \(0.25\); \(-1.2\); \(0.125\).', r'Viết các số sau dưới dạng phân số tối giản: \(0{,}25\); \(-1{,}2\); \(0{,}125\).'),
  ('Write a decimal fraction first, then simplify.', 'Viết phân số thập phân rồi rút gọn.'),
  [T(r'\(0.25=\dfrac{25}{100}=\dfrac{1}{4}\); \(-1.2=-\dfrac{12}{10}=-\dfrac{6}{5}\).', r'\(0{,}25=\dfrac{25}{100}=\dfrac{1}{4}\); \(-1{,}2=-\dfrac{12}{10}=-\dfrac{6}{5}\).'),
   T(r'\(0.125=\dfrac{125}{1000}=\dfrac{1}{8}\).', r'\(0{,}125=\dfrac{125}{1000}=\dfrac{1}{8}\).')],
  T(r'\(\dfrac{1}{4}\); \(-\dfrac{6}{5}\); \(\dfrac{1}{8}\).', r'\(\dfrac{1}{4}\); \(-\dfrac{6}{5}\); \(\dfrac{1}{8}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Ordering', 'Sắp xếp'),
  T(r'Arrange in ascending order: \(-1.5\); \(2.05\); \(-1.05\); \(0\); \(2.5\).', r'Sắp xếp theo thứ tự tăng dần: \(-1{,}5\); \(2{,}05\); \(-1{,}05\); \(0\); \(2{,}5\).'),
  ('Negative numbers first.', 'Các số âm đứng trước.'),
  [T(r'Negatives: \(1.5\gt 1.05\), so \(-1.5\lt -1.05\). Positives: \(2.05\lt 2.5\).', r'Số âm: \(1{,}5\gt 1{,}05\) nên \(-1{,}5\lt -1{,}05\). Số dương: \(2{,}05\lt 2{,}5\).')],
  T(r'\(-1.5; -1.05; 0; 2.05; 2.5\).', r'\(-1{,}5; -1{,}05; 0; 2{,}05; 2{,}5\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Winter temperatures', 'Nhiệt độ mùa đông'),
  T(r'The lowest temperatures one week in Sa Pa were \(-1.2\) °C, \(0.5\) °C, \(-2.4\) °C, \(-0.8\) °C, \(1.3\) °C. a) Which day was the coldest? b) Which temperatures are below \(-1\) °C?', r'Nhiệt độ thấp nhất trong một tuần ở Sa Pa lần lượt là \(-1{,}2\) °C; \(0{,}5\) °C; \(-2{,}4\) °C; \(-0{,}8\) °C; \(1{,}3\) °C. a) Ngày nào lạnh nhất? b) Những nhiệt độ nào thấp hơn \(-1\) °C?'),
  ('Compare negative decimals.', 'So sánh các số thập phân âm.'),
  [T(r'a) \(-2.4\lt -1.2\lt -0.8\lt 0.5\lt 1.3\): the day with \(-2.4\) °C.', r'a) \(-2{,}4\lt -1{,}2\lt -0{,}8\lt 0{,}5\lt 1{,}3\): ngày có \(-2{,}4\) °C.'),
   T(r'b) \(-2.4\) °C and \(-1.2\) °C.', r'b) \(-2{,}4\) °C và \(-1{,}2\) °C.')],
  T(r'\(-2.4\) °C; \(-2.4\) and \(-1.2\).', r'\(-2{,}4\) °C; \(-2{,}4\) và \(-1{,}2\).'))

_SETS = sp_g6f.BANK(sp_g6f.L28_GROUPS, start=1, seeds=(6281, 6282, 6283))
practice = LEVEL_PRACTICE(sp_g6f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Comparing by length:</b> \(7.009\) is not greater than \(7.09\) just because it has more digits.', r'<b>So sánh theo số chữ số:</b> \(7{,}009\) không lớn hơn \(7{,}09\) chỉ vì có nhiều chữ số hơn.'),
 (r'<b>Negative decimals:</b> \(-10.186\lt -10.08\), not the other way round.', r'<b>Số thập phân âm:</b> \(-10{,}186\lt -10{,}08\), không phải ngược lại.'),
 (r'<b>Wrong number of digits:</b> \(\dfrac{17}{1000}=0.017\), not \(0.17\).', r'<b>Sai số chữ số thập phân:</b> \(\dfrac{17}{1000}=0{,}017\), không phải \(0{,}17\).')]
summary = [
 (r'Decimal fractions (denominators 10, 100, 1000, …) can be written as decimals.', r'Phân số thập phân (mẫu 10, 100, 1000, …) viết được dưới dạng số thập phân.'),
 (r'A decimal has a whole-number part and a decimal part; the opposite of \(a\) is \(-a\).', r'Số thập phân gồm phần số nguyên và phần thập phân; số đối của \(a\) là \(-a\).'),
 (r'Compare: negative \(\lt\) 0 \(\lt\) positive; line up the points and compare place by place.', r'So sánh: âm \(\lt\) 0 \(\lt\) dương; viết thẳng hàng dấu phẩy, so sánh từng hàng.'),
 (r'Key English: decimal, decimal fraction, decimal point, whole-number part, decimal part, tenths, hundredths.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số thập phân]], [[phân số thập phân]], [[phần thập phân]], [[phần số nguyên|phần số nguyên (của số thập phân)]].')]
checks = [
 (r'I can write a decimal fraction as a decimal.', r'Em viết được phân số thập phân dưới dạng số thập phân.'),
 (r'I can compare decimals, including negative ones.', r'Em so sánh được các số thập phân, kể cả số âm.'),
 (r'I can order decimals.', r'Em sắp xếp được các số thập phân.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Decimals', title_vi='Số thập phân', topic=TOPIC,
       folder='decimals', file='decimals', catalog_title_vi='Số thập phân',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Decimal fractions and decimals (including negative decimals); places; opposite numbers; comparing and ordering decimals.', level='Basic', minutes=45,
       description_vi='Bài 28 – Phân số thập phân, số thập phân (kể cả số âm); các hàng; số đối; so sánh, sắp xếp số thập phân.',
       tags_vi=['số thập phân'], prerequisites=['g6-fractions-05'], tags=['decimal'], order=280)
