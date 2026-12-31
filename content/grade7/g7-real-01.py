# -*- coding: utf-8 -*-
"""Nội dung bài g7-real-01 = Toán 7 KNTT, Bài 5: Làm quen với số thập phân vô hạn tuần hoàn – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 2 – Lesson 5 (tr. 20–21). Q2: Mức 1 viết 0,(3); Mức 2–3 viết 0.(3) (= 0.333…)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fractions import Fraction as F

LID = 'g7-real-01'
CH = 'Số thực'
TOPIC = ('Real Numbers', CH)
ensure_vocab([
 ('g7-term-dec', 'terminating decimal', 'số thập phân hữu hạn', CH, '0.25 is a terminating decimal.', ''),
 ('g7-period', 'period (repeating block)', 'chu kì (số thập phân vô hạn tuần hoàn)', CH, 'The period of 0.(63) is 63.', ''),
 ('g7-round', 'round', 'làm tròn số', CH, 'Round the number to the nearest tenth.', ''),
 ('g7-accuracy', 'degree of accuracy', 'độ chính xác (làm tròn số)', CH, 'Round with a degree of accuracy of 0.05.', '\\(d\\)'),
 ('g7-approx', 'approximately', 'xấp xỉ', CH, '18.472 is approximately 18.5.', '\\(\\approx\\)'),
])
load_vocab()
assert sp_g7.rep(F(7, 11))[0] == '0.(63)' and sp_g7.rep(F(5, 8))[0] == '0.625' and sp_g7._round(F('18.472'), F('0.1')) == F('18.5')

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Chapter I', 'Chương I'))
goals = [
 (r'recognize terminating and repeating decimals and the period;', r'nhận biết [[số thập phân hữu hạn]], [[số thập phân vô hạn tuần hoàn]] và [[chu kì|chu kì (số thập phân vô hạn tuần hoàn)]];'),
 (r'write a fraction as a decimal;', r'viết phân số dưới dạng số thập phân;'),
 (r'round numbers with a given degree of accuracy.', r'[[làm tròn số]] với [[độ chính xác|độ chính xác (làm tròn số)]] cho trước.')]
vocab = [
 (r'<b>terminating decimal</b> – e.g. \(0.625\).', r'[[Số thập phân hữu hạn]] – ví dụ \(0{,}625\).'),
 (r'<b>repeating decimal</b> – e.g. \(0.6363\ldots=0.(63)\); <b>period</b> \(63\).', r'[[Số thập phân vô hạn tuần hoàn]] – ví dụ \(0{,}6363\ldots=0{,}(63)\); [[chu kì|chu kì (số thập phân vô hạn tuần hoàn)]] \(63\).'),
 (r'<b>round</b>, <b>degree of accuracy</b>, <b>approximately</b> \(\approx\).', r'[[Làm tròn số]], [[độ chính xác|độ chính xác (làm tròn số)]], [[xấp xỉ]] \(\approx\).')]
phrases = [
 (r'<b>Convert the fraction into a decimal.</b>', r'Viết phân số dưới dạng số thập phân.'),
 (r'<b>Does the decimal terminate or does it repeat?</b>', r'Số thập phân này hữu hạn hay vô hạn tuần hoàn?'),
 (r'<b>The digits 6 and 3 repeat forever.</b>', r'Hai chữ số 6 và 3 lặp lại mãi.'),
 (r'<b>A degree of accuracy of 0.05 means we round to the tenths place.</b>', r'Độ chính xác 0,05 nghĩa là làm tròn đến hàng phần mười.')]
review = (T(r'<b>Grade 6.</b> Rounding to the nearest tenth: \(18.47\approx 18.5\).', r'<b>Lớp 6.</b> Làm tròn đến hàng phần mười: \(18{,}47\approx 18{,}5\).'))

theory = '<h3>5.1 %s</h3>' % TI('Terminating and repeating decimals', 'Số thập phân hữu hạn và vô hạn tuần hoàn')
theory += BOX('blue', ('From fraction to decimal', 'Từ phân số sang số thập phân'),
  T(r'Divide the numerator by the denominator: \(\dfrac{5}{8}=0.625\) (terminating); \(\dfrac{7}{11}=0.6363\ldots\) (repeating). We write \(0.6363\ldots=0.(63)\); the repeating block \(63\) is the <b>period</b>.', r'Chia tử cho mẫu: \(\dfrac{5}{8}=0{,}625\) (hữu hạn); \(\dfrac{7}{11}=0{,}6363\ldots\) (vô hạn tuần hoàn). Ta viết \(0{,}6363\ldots=0{,}(63)\); nhóm chữ số lặp lại \(63\) là <b>chu kì</b>.'),
  T(r'A fraction in simplest form with a positive denominator is a terminating decimal if its denominator has no prime factors other than 2 and 5; otherwise it is a repeating decimal. Every rational number is a terminating or repeating decimal.', r'Phân số tối giản với mẫu dương viết được dưới dạng số thập phân hữu hạn nếu mẫu không có ước nguyên tố khác 2 và 5; ngược lại là số thập phân vô hạn tuần hoàn. Mọi số hữu tỉ đều là số thập phân hữu hạn hoặc vô hạn tuần hoàn.'))
theory += '<h3>5.2 %s</h3>' % TI('Rounding with a degree of accuracy', 'Làm tròn số theo độ chính xác')
theory += BOX('mint', ('Rule', 'Quy tắc'),
  T(r'Accuracy \(0.5\) → round to the units; \(0.05\) → to the tenths; \(0.005\) → to the hundredths. If the next digit is \(\ge 5\), round up; otherwise keep the digit.', r'Độ chính xác \(0{,}5\) → làm tròn đến hàng đơn vị; \(0{,}05\) → hàng phần mười; \(0{,}005\) → hàng phần trăm. Nếu chữ số bỏ đi đầu tiên \(\ge 5\) thì tăng chữ số cuối thêm 1; ngược lại giữ nguyên.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Terminate or repeat?', 'Hữu hạn hay vô hạn tuần hoàn?'),
  T(r'Write \(\dfrac{5}{8}\) and \(\dfrac{7}{11}\) as decimals. Which one repeats? Give its period.', r'Viết \(\dfrac{5}{8}\) và \(\dfrac{7}{11}\) dưới dạng số thập phân. Số nào vô hạn tuần hoàn? Tìm chu kì.'),
  ('Divide.', 'Thực hiện phép chia.'),
  [T(r'\(5\div 8=0.625\) (terminating); \(7\div 11=0.6363\ldots=0.(63)\), period \(63\).', r'\(5:8=0{,}625\) (hữu hạn); \(7:11=0{,}6363\ldots=0{,}(63)\), chu kì \(63\).')], T(r'\(\dfrac{7}{11}\); period 63.', r'\(\dfrac{7}{11}\); chu kì 63.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Without dividing', 'Không cần chia'),
  T(r'Which of \(\dfrac{7}{20}\), \(\dfrac{5}{6}\), \(\dfrac{-3}{35}\) are terminating decimals?', r'Trong các phân số \(\dfrac{7}{20}\), \(\dfrac{5}{6}\), \(\dfrac{-3}{35}\), phân số nào viết được dưới dạng số thập phân hữu hạn?'),
  ('Factor the denominators.', 'Phân tích mẫu ra thừa số nguyên tố.'),
  [T(r'\(20=2^2\cdot 5\): terminating (\(0.35\)). \(6=2\cdot 3\) and \(35=5\cdot 7\): repeating.', r'\(20=2^2\cdot 5\): hữu hạn (\(0{,}35\)). \(6=2\cdot 3\) và \(35=5\cdot 7\): vô hạn tuần hoàn.')],
  T(r'Only \(\dfrac{7}{20}\).', r'Chỉ \(\dfrac{7}{20}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Rounding', 'Làm tròn'),
  T(r'Round \(18.472\) with a degree of accuracy of \(0.05\).', r'Làm tròn \(18{,}472\) với độ chính xác \(0{,}05\).'),
  ('Round to the tenths.', 'Làm tròn đến hàng phần mười.'),
  [T(r'Tenths digit 4, next digit \(7\ge 5\): \(18.472\approx 18.5\).', r'Chữ số hàng phần mười là 4, chữ số tiếp theo \(7\ge 5\): \(18{,}472\approx 18{,}5\).')], T(r'\(18.5\).', r'\(18{,}5\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Ordering by dividing', 'Sắp xếp nhờ phép chia'),
  T(r'Arrange \(\dfrac{8}{11}\), \(\dfrac{7}{8}\), \(\dfrac{4}{5}\) in ascending order.', r'Sắp xếp \(\dfrac{8}{11}\), \(\dfrac{7}{8}\), \(\dfrac{4}{5}\) theo thứ tự tăng dần.'),
  ('Compare the decimals.', 'So sánh các số thập phân.'),
  [T(r'\(\dfrac{8}{11}=0.(72)\), \(\dfrac{7}{8}=0.875\), \(\dfrac{4}{5}=0.8\).', r'\(\dfrac{8}{11}=0{,}(72)\), \(\dfrac{7}{8}=0{,}875\), \(\dfrac{4}{5}=0{,}8\).')],
  T(r'\(\dfrac{8}{11}<\dfrac{4}{5}<\dfrac{7}{8}\).', r'\(\dfrac{8}{11}<\dfrac{4}{5}<\dfrac{7}{8}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Sharing a bill', 'Chia tiền'),
  T(r'Three friends share a bill of 200 000 VND equally. How much does each pay? Round to the nearest hundred.', r'Ba bạn chia đều hóa đơn 200 000 đồng. Mỗi bạn trả bao nhiêu? Làm tròn đến hàng trăm.'),
  ('\\(200\\,000\\div 3\\).', '\\(200\\,000:3\\).'),
  [T(r'\(200\,000\div 3=66\,666.(6)\approx 66\,700\) VND (a repeating decimal).', r'\(200\,000:3=66\,666{,}(6)\approx 66\,700\) đồng (số thập phân vô hạn tuần hoàn).')], T(r'About 66 700 VND.', r'Khoảng 66 700 đồng.'))
assert sp_g7._round(F(200000, 3), 100) == 66700 and F(8, 11) < F(4, 5) < F(7, 8)

_SETS = sp_g7.BANK(sp_g7.L5_GROUPS, start=1, seeds=(7051, 7052, 7053))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Checking the denominator before simplifying.</b> \(\dfrac{3}{6}=\dfrac{1}{2}=0.5\) is terminating.', r'<b>Xét mẫu khi chưa rút gọn.</b> \(\dfrac{3}{6}=\dfrac{1}{2}=0{,}5\) là số thập phân hữu hạn.'),
 (r'<b>Wrong period:</b> in \(0.1666\ldots=0.1(6)\) the period is \(6\), not \(16\).', r'<b>Sai chu kì:</b> \(0{,}1666\ldots=0{,}1(6)\) có chu kì là \(6\), không phải \(16\).'),
 (r'<b>Accuracy \(0.05\) is not “two decimal places”:</b> round to the tenths.', r'<b>Độ chính xác \(0{,}05\) không phải “hai chữ số thập phân”:</b> làm tròn đến hàng phần mười.')]
summary = [
 (r'Simplest fraction, positive denominator: only 2 and 5 → terminating; otherwise repeating.', r'Phân số tối giản mẫu dương: mẫu chỉ có ước nguyên tố 2 và 5 → hữu hạn; ngược lại → vô hạn tuần hoàn.'),
 (r'\(0.6363\ldots=0.(63)\), period \(63\).', r'\(0{,}6363\ldots=0{,}(63)\), chu kì \(63\).'),
 (r'Accuracy \(0.5, 0.05, 0.005\) → units, tenths, hundredths.', r'Độ chính xác \(0{,}5;\ 0{,}05;\ 0{,}005\) → hàng đơn vị, phần mười, phần trăm.'),
 (r'Key English: terminating decimal, repeating decimal, period, round, degree of accuracy, approximately.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số thập phân hữu hạn]], [[số thập phân vô hạn tuần hoàn]], [[chu kì|chu kì (số thập phân vô hạn tuần hoàn)]], [[làm tròn số]], [[độ chính xác|độ chính xác (làm tròn số)]], [[xấp xỉ]].')]
checks = [
 (r'I can write a fraction as a decimal.', r'Em viết được phân số dưới dạng số thập phân.'),
 (r'I can tell terminating from repeating decimals and find the period.', r'Em phân biệt được số thập phân hữu hạn, vô hạn tuần hoàn và tìm chu kì.'),
 (r'I can round with a given degree of accuracy.', r'Em làm tròn được số với độ chính xác cho trước.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Repeating Decimals', title_vi='Làm quen với số thập phân vô hạn tuần hoàn', topic=TOPIC,
       folder='real-numbers', file='repeating-decimals', catalog_title_vi='Làm quen với số thập phân vô hạn tuần hoàn',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Terminating and repeating decimals; the period; rounding with a degree of accuracy.', level='Basic', minutes=45,
       description_vi='Bài 5 – Số thập phân hữu hạn, vô hạn tuần hoàn, chu kì; làm tròn số theo độ chính xác.',
       tags_vi=['số thập phân', 'làm tròn'],
       prerequisites=['g7-rational-04'], tags=['repeating decimals', 'rounding'], order=50)
