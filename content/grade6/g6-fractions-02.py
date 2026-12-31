# -*- coding: utf-8 -*-
"""Nội dung bài g6-fractions-02 = Toán 6 KNTT, Bài 24: So sánh phân số. Hỗn số dương – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 6 – Lesson 24."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import fig_g6 as F
import sp_g6e

LID = 'g6-fractions-02'
CH = 'Phân số'
TOPIC = ('Fractions', CH)
ensure_vocab([
 ('g6-common-den', 'common denominator', 'mẫu chung', CH, '12 is a common denominator of 1/4 and 1/6.', ''),
 ('g6-same-den', 'write with a common denominator', 'quy đồng mẫu', CH, 'Write the fractions with a common denominator before comparing.', ''),
 ('g6-benchmark', 'benchmark', 'số trung gian (mốc so sánh)', CH, 'Use 0 as a benchmark to compare 1/2 and −3/4.', ''),
 ('g6-mixed', 'mixed number', 'hỗn số', CH, '1 2/3 is a mixed number.', ''),
 ('g6-whole-part', 'whole-number part', 'phần nguyên (của hỗn số)', CH, 'The whole-number part of 1 2/3 is 1.', ''),
 ('g6-frac-part', 'fractional part', 'phần phân số (của hỗn số)', CH, 'The fractional part of 1 2/3 is 2/3.', ''),
])
load_vocab()

F_BARS = F.frac_bars([(3, 2, '\\dfrac{2}{3}=\\dfrac{8}{12}'), (4, 3, '\\dfrac{3}{4}=\\dfrac{9}{12}'), (12, 8, '\\dfrac{8}{12}')], cap=('\\(\\dfrac{2}{3}\\lt\\dfrac{3}{4}\\) because \\(\\dfrac{8}{12}\\lt\\dfrac{9}{12}\\).', '\\(\\dfrac{2}{3}\\lt\\dfrac{3}{4}\\) vì \\(\\dfrac{8}{12}\\lt\\dfrac{9}{12}\\).'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Equivalent fractions (Lesson 23); LCM (Lesson 12)', 'Phân số bằng nhau (Bài 23); BCNN (Bài 12)'))
goals = [
 (r'write fractions with a common denominator and compare them;', r'[[quy đồng mẫu]] các phân số và so sánh phân số;'),
 (r'compare fractions using a benchmark such as 0 or 1;', r'so sánh phân số bằng [[số trung gian|số trung gian (mốc so sánh)]] như 0 hoặc 1;'),
 (r'convert between improper fractions and positive mixed numbers.', r'đổi phân số dương lớn hơn 1 sang [[hỗn số]] và ngược lại.')]
vocab = [
 (r'<b>compare</b>, <b>common denominator</b>, <b>least common denominator</b>.', r'[[So sánh]], [[mẫu chung]], [[mẫu chung nhỏ nhất]].'),
 (r'<b>ascending / increasing order</b>, <b>descending / decreasing order</b>, <b>benchmark</b>.', r'[[Thứ tự tăng dần]], [[thứ tự giảm dần]], [[số trung gian|số trung gian (mốc so sánh)]].'),
 (r'<b>mixed number</b>, <b>whole-number part</b>, <b>fractional part</b>.', r'[[Hỗn số]], [[phần nguyên|phần nguyên (của hỗn số)]], [[phần phân số|phần phân số (của hỗn số)]].')]
phrases = [
 (r'<b>\(\dfrac{1}{4}\) is less than \(\dfrac{3}{4}\).</b>', r'\(\dfrac{1}{4}\) nhỏ hơn \(\dfrac{3}{4}\).'),
 (r'<b>Find the lowest common multiple of the denominators.</b>', r'Tìm bội chung nhỏ nhất của các mẫu.'),
 (r'<b>Convert the mixed number to a fraction.</b>', r'Đổi hỗn số ra phân số.')]
review = T(r'<b>Lessons 12, 23.</b> LCM; \(\dfrac{a}{b}=\dfrac{am}{bm}\).', r'<b>Bài 12, 23.</b> BCNN; \(\dfrac{a}{b}=\dfrac{am}{bm}\).')

theory = '<h3>24.1 %s</h3>' % TI('Comparing fractions', 'So sánh phân số')
theory += BOX('blue', ('Common denominator', 'Quy đồng mẫu'),
  T(r'Two fractions with the same positive denominator: the one with the greater numerator is greater: \(\dfrac{-5}{7}\lt\dfrac{2}{7}\).', r'Hai phân số cùng mẫu dương: phân số nào có tử lớn hơn thì lớn hơn: \(\dfrac{-5}{7}\lt\dfrac{2}{7}\).'),
  T(r'Different denominators: write them with a common positive denominator (usually the LCM of the denominators), then compare the numerators: \(\dfrac{8}{9}=\dfrac{40}{45}\lt\dfrac{84}{45}=\dfrac{28}{15}\).', r'Khác mẫu: quy đồng mẫu (thường dùng BCNN của các mẫu, mẫu dương) rồi so sánh các tử: \(\dfrac{8}{9}=\dfrac{40}{45}\lt\dfrac{84}{45}=\dfrac{28}{15}\).'), F_BARS,
  T(r'<b>Benchmarks:</b> negative fraction \(\lt 0\lt\) positive fraction; a positive fraction with numerator less than denominator is \(\lt 1\), with numerator greater than denominator is \(\gt 1\).', r'<b>Số trung gian:</b> phân số âm \(\lt 0\lt\) phân số dương; phân số dương có tử nhỏ hơn mẫu thì \(\lt 1\), có tử lớn hơn mẫu thì \(\gt 1\).'))
theory += '<h3>24.2 %s</h3>' % TI('Positive mixed numbers', 'Hỗn số dương')
theory += BOX('mint', ('Mixed numbers', 'Hỗn số'),
  T(r'\(\dfrac{23}{5}\): \(23\div 5=4\) remainder 3, so \(\dfrac{23}{5}=4+\dfrac{3}{5}=4\dfrac{3}{5}\) (read “four and three fifths”). 4 is the <b>whole-number part</b>, \(\dfrac{3}{5}\) the <b>fractional part</b>.', r'\(\dfrac{23}{5}\): \(23:5=4\) dư 3 nên \(\dfrac{23}{5}=4+\dfrac{3}{5}=4\dfrac{3}{5}\) (đọc là “bốn và ba phần năm”). 4 là <b>phần nguyên</b>, \(\dfrac{3}{5}\) là <b>phần phân số</b>.'),
  T(r'Conversely: \(3\dfrac{1}{2}=\dfrac{3\cdot 2+1}{2}=\dfrac{7}{2}\).', r'Ngược lại: \(3\dfrac{1}{2}=\dfrac{3\cdot 2+1}{2}=\dfrac{7}{2}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Same denominator', 'Cùng mẫu'),
  T(r'Compare: a) \(\dfrac{-5}{7}\) and \(\dfrac{2}{7}\); b) \(\dfrac{-3}{11}\) and \(\dfrac{-8}{11}\); c) \(\dfrac{5}{-9}\) and \(\dfrac{-4}{9}\).', r'So sánh: a) \(\dfrac{-5}{7}\) và \(\dfrac{2}{7}\); b) \(\dfrac{-3}{11}\) và \(\dfrac{-8}{11}\); c) \(\dfrac{5}{-9}\) và \(\dfrac{-4}{9}\).'),
  ('Make the denominators positive first.', 'Đưa mẫu về số dương trước.'),
  [T(r'a) \(-5\lt 2\): \(\dfrac{-5}{7}\lt\dfrac{2}{7}\). b) \(-3\gt -8\): \(\dfrac{-3}{11}\gt\dfrac{-8}{11}\).', r'a) \(-5\lt 2\): \(\dfrac{-5}{7}\lt\dfrac{2}{7}\). b) \(-3\gt -8\): \(\dfrac{-3}{11}\gt\dfrac{-8}{11}\).'),
   T(r'c) \(\dfrac{5}{-9}=\dfrac{-5}{9}\lt\dfrac{-4}{9}\).', r'c) \(\dfrac{5}{-9}=\dfrac{-5}{9}\lt\dfrac{-4}{9}\).')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Two methods', 'Hai cách'),
  T(r'Compare \(\dfrac{8}{9}\) and \(\dfrac{28}{15}\) in two ways.', r'So sánh \(\dfrac{8}{9}\) và \(\dfrac{28}{15}\) bằng hai cách.'),
  ('Common denominator; benchmark 1.', 'Quy đồng mẫu; số trung gian 1.'),
  [T(r'Method 1: \(\text{LCM}(9, 15)=45\); \(\dfrac{8}{9}=\dfrac{40}{45}\), \(\dfrac{28}{15}=\dfrac{84}{45}\); \(40\lt 84\).', r'Cách 1: \(\text{BCNN}(9, 15)=45\); \(\dfrac{8}{9}=\dfrac{40}{45}\), \(\dfrac{28}{15}=\dfrac{84}{45}\); \(40\lt 84\).'),
   T(r'Method 2: \(\dfrac{8}{9}\lt 1\) (\(8\lt 9\)) and \(\dfrac{28}{15}\gt 1\) (\(28\gt 15\)).', r'Cách 2: \(\dfrac{8}{9}\lt 1\) (vì \(8\lt 9\)) và \(\dfrac{28}{15}\gt 1\) (vì \(28\gt 15\)).')],
  T(r'\(\dfrac{8}{9}\lt\dfrac{28}{15}\).', r'\(\dfrac{8}{9}\lt\dfrac{28}{15}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Ordering', 'Sắp xếp'),
  T(r'Write in increasing order: \(\dfrac{2}{3}\); \(\dfrac{5}{6}\); \(\dfrac{7}{12}\); \(-\dfrac{21}{29}\).', r'Sắp xếp theo thứ tự tăng dần: \(\dfrac{2}{3}\); \(\dfrac{5}{6}\); \(\dfrac{7}{12}\); \(-\dfrac{21}{29}\).'),
  ('The negative fraction is the smallest.', 'Phân số âm nhỏ nhất.'),
  [T(r'\(\dfrac{2}{3}=\dfrac{8}{12}\), \(\dfrac{5}{6}=\dfrac{10}{12}\); \(7\lt 8\lt 10\).', r'\(\dfrac{2}{3}=\dfrac{8}{12}\), \(\dfrac{5}{6}=\dfrac{10}{12}\); \(7\lt 8\lt 10\).'),
   T(r'\(-\dfrac{21}{29}\lt 0\) is smaller than all of them.', r'\(-\dfrac{21}{29}\lt 0\) nên nhỏ hơn cả ba phân số kia.')],
  T(r'\(-\dfrac{21}{29}; \dfrac{7}{12}; \dfrac{2}{3}; \dfrac{5}{6}\).', r'\(-\dfrac{21}{29}; \dfrac{7}{12}; \dfrac{2}{3}; \dfrac{5}{6}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Mixed numbers', 'Hỗn số'),
  T(r'a) Write \(\dfrac{19}{4}\) and \(\dfrac{31}{6}\) as mixed numbers and compare them. b) Write \(3\dfrac{1}{2}\) as a fraction.', r'a) Viết \(\dfrac{19}{4}\) và \(\dfrac{31}{6}\) dưới dạng hỗn số rồi so sánh. b) Viết hỗn số \(3\dfrac{1}{2}\) dưới dạng phân số.'),
  ('Divide the numerator by the denominator.', 'Chia tử cho mẫu.'),
  [T(r'a) \(\dfrac{19}{4}=4\dfrac{3}{4}\), \(\dfrac{31}{6}=5\dfrac{1}{6}\); \(4\lt 5\), so \(\dfrac{19}{4}\lt\dfrac{31}{6}\).', r'a) \(\dfrac{19}{4}=4\dfrac{3}{4}\), \(\dfrac{31}{6}=5\dfrac{1}{6}\); \(4\lt 5\) nên \(\dfrac{19}{4}\lt\dfrac{31}{6}\).'),
   T(r'b) \(3\dfrac{1}{2}=\dfrac{7}{2}\).', r'b) \(3\dfrac{1}{2}=\dfrac{7}{2}\).')],
  T(r'\(\dfrac{19}{4}\lt\dfrac{31}{6}\); \(\dfrac{7}{2}\).', r'\(\dfrac{19}{4}\lt\dfrac{31}{6}\); \(\dfrac{7}{2}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Cakes and carpets', 'Bánh và thảm'),
  T(r'a) Lan made 5 cakes and cut each into 12 pieces; 7 pieces were not eaten. Write the amount of cake eaten as a fraction and as a mixed number. b) Nam has two pieces of carpet: \(3\dfrac{1}{2}\) m and \(\dfrac{19}{5}\) m long. Which is longer?', r'a) Lan làm 5 chiếc bánh, mỗi chiếc cắt thành 12 phần; còn 7 phần chưa ăn. Viết lượng bánh đã ăn dưới dạng phân số và hỗn số. b) Nam có hai tấm thảm dài \(3\dfrac{1}{2}\) m và \(\dfrac{19}{5}\) m. Tấm nào dài hơn?'),
  ('Count the pieces eaten.', 'Đếm số phần đã ăn.'),
  [T(r'a) \(5\cdot 12-7=53\) pieces: \(\dfrac{53}{12}=4\dfrac{5}{12}\) cakes.', r'a) \(5\cdot 12-7=53\) phần: \(\dfrac{53}{12}=4\dfrac{5}{12}\) chiếc bánh.'),
   T(r'b) \(3\dfrac{1}{2}=\dfrac{7}{2}=\dfrac{35}{10}\), \(\dfrac{19}{5}=\dfrac{38}{10}\): the \(\dfrac{19}{5}\) m piece is longer.', r'b) \(3\dfrac{1}{2}=\dfrac{7}{2}=\dfrac{35}{10}\), \(\dfrac{19}{5}=\dfrac{38}{10}\): tấm dài \(\dfrac{19}{5}\) m dài hơn.')],
  T(r'\(\dfrac{53}{12}=4\dfrac{5}{12}\); the second piece.', r'\(\dfrac{53}{12}=4\dfrac{5}{12}\); tấm thứ hai.'))

_SETS = sp_g6e.BANK(sp_g6e.L24_GROUPS, start=1, seeds=(6241, 6242, 6243))
practice = LEVEL_PRACTICE(sp_g6e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Comparing with a negative denominator:</b> first write \(\dfrac{5}{-9}=\dfrac{-5}{9}\).', r'<b>So sánh khi mẫu âm:</b> trước hết viết \(\dfrac{5}{-9}=\dfrac{-5}{9}\).'),
 (r'<b>Bigger denominator = bigger fraction?</b> No: \(\dfrac{1}{3}\lt\dfrac{1}{2}\).', r'<b>Mẫu lớn hơn thì phân số lớn hơn?</b> Sai: \(\dfrac{1}{3}\lt\dfrac{1}{2}\).'),
 (r'<b>Mixed number conversion:</b> \(3\dfrac{1}{2}=\dfrac{7}{2}\), not \(\dfrac{4}{2}\) or \(\dfrac{3}{2}\).', r'<b>Đổi hỗn số sai:</b> \(3\dfrac{1}{2}=\dfrac{7}{2}\), không phải \(\dfrac{4}{2}\) hay \(\dfrac{3}{2}\).')]
summary = [
 (r'Same positive denominator: compare the numerators. Otherwise write with a common positive denominator.', r'Cùng mẫu dương: so sánh các tử. Khác mẫu: quy đồng mẫu (mẫu dương) rồi so sánh.'),
 (r'Benchmarks: negative \(\lt 0\lt\) positive; compare with 1.', r'Số trung gian: âm \(\lt 0\lt\) dương; so sánh với 1.'),
 (r'\(\dfrac{a}{b}=q\dfrac{r}{b}\) where \(a=bq+r\); \(q\dfrac{r}{b}=\dfrac{qb+r}{b}\).', r'\(\dfrac{a}{b}=q\dfrac{r}{b}\) với \(a=bq+r\); \(q\dfrac{r}{b}=\dfrac{qb+r}{b}\).'),
 (r'Key English: compare, common denominator, benchmark, mixed number, whole-number part, fractional part.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[so sánh]], [[mẫu chung]], [[quy đồng mẫu]], [[hỗn số]], [[phần nguyên|phần nguyên (của hỗn số)]], [[phần phân số|phần phân số (của hỗn số)]].')]
checks = [
 (r'I can compare two fractions.', r'Em so sánh được hai phân số.'),
 (r'I can order several fractions.', r'Em sắp xếp được các phân số.'),
 (r'I can convert between fractions and mixed numbers.', r'Em đổi được phân số sang hỗn số và ngược lại.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Comparing Fractions. Mixed Numbers', title_vi='So sánh phân số. Hỗn số dương', topic=TOPIC,
       folder='fractions', file='compare-mixed', catalog_title_vi='So sánh phân số. Hỗn số dương',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Comparing and ordering fractions; common denominators; benchmarks; positive mixed numbers.', level='Basic', minutes=90,
       description_vi='Bài 24 – So sánh, sắp xếp phân số; quy đồng mẫu; số trung gian; hỗn số dương.',
       tags_vi=['so sánh phân số', 'hỗn số'], prerequisites=['g6-fractions-01'], tags=['compare fractions', 'mixed number'], order=240)
