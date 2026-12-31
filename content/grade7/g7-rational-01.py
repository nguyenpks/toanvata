# -*- coding: utf-8 -*-
"""Nội dung bài g7-rational-01 = Toán 7 KNTT, Bài 1: Tập hợp các số hữu tỉ – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 1 – Lesson 1 (tr. 7–9); Part 3 – giáo án Bài 1 (tr. 147); dự án Extremes of the Earth (tr. 160)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fig_g7 import NUMLINE
from fractions import Fraction as F

LID = 'g7-rational-01'
CH = 'Số hữu tỉ'
TOPIC = ('Rational Numbers', CH)
ensure_vocab([
 ('g7-rational', 'rational number', 'số hữu tỉ (lớp 7)', CH, 'A rational number can be written as a fraction a/b with b ≠ 0.', '\\(\\dfrac{a}{b}\\)'),
 ('g7-set-q', 'the set of rational numbers', 'tập hợp các số hữu tỉ', CH, 'The set of rational numbers is denoted by Q.', '\\(\\mathbb{Q}\\)'),
 ('g7-opposite', 'opposite number', 'số đối', CH, 'The opposite number of 2/3 is −2/3.', '\\(-a\\)'),
 ('g7-origin', 'origin (of a number line)', 'gốc (trục số)', CH, 'Point 0 is the origin of the number line.', ''),
 ('g7-pos-rat', 'positive rational number', 'số hữu tỉ dương', CH, '3/4 is a positive rational number.', ''),
 ('g7-neg-rat', 'negative rational number', 'số hữu tỉ âm', CH, '−0.5 is a negative rational number.', ''),
])
load_vocab()

NL1 = NUMLINE(-2, 2, 3, pts=[(F(4, 3), '\\tfrac{4}{3}'), (F(-2, 3), '-\\tfrac{2}{3}')],
              cap=('The unit segment is divided into 3 equal parts: \\(\\dfrac{4}{3}\\) and \\(-\\dfrac{2}{3}\\).', 'Đoạn đơn vị chia thành 3 phần bằng nhau: điểm \\(\\dfrac{4}{3}\\) và \\(-\\dfrac{2}{3}\\).'))
assert F(-3, 4) < F(-2, 3) and F('-0.75') == F(-3, 4) and F(5, 4) < F(7, 4)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('fractions, integers (grade 6)', 'phân số, số nguyên (lớp 6)'))
goals = [
 (r'recognize rational numbers and the set \(\mathbb{Q}\); find the opposite of a rational number;', r'nhận biết [[số hữu tỉ|số hữu tỉ (lớp 7)]], [[tập hợp các số hữu tỉ]] \(\mathbb{Q}\); tìm [[số đối]];'),
 (r'represent rational numbers on the number line;', r'biểu diễn số hữu tỉ trên [[trục số]];'),
 (r'compare and order rational numbers in fraction and decimal forms.', r'so sánh, sắp xếp các số hữu tỉ viết dưới dạng phân số, số thập phân.')]
vocab = [
 (r'<b>rational number</b> – a number that can be written as \(\dfrac{a}{b}\) with \(a, b\in\mathbb{Z}\), \(b\ne 0\).', r'[[Số hữu tỉ|số hữu tỉ (lớp 7)]] – số viết được dưới dạng \(\dfrac{a}{b}\) với \(a, b\in\mathbb{Z}\), \(b\ne 0\).'),
 (r'<b>the set of rational numbers</b> \(\mathbb{Q}\); <b>positive / negative rational number</b>.', r'[[Tập hợp các số hữu tỉ]] \(\mathbb{Q}\); [[số hữu tỉ dương]], [[số hữu tỉ âm]].'),
 (r'<b>opposite number</b> – \(-a\) is the opposite of \(a\).', r'[[Số đối]] – \(-a\) là số đối của \(a\).'),
 (r'<b>number line</b>, <b>origin</b> – the point \(0\).', r'[[Trục số]], [[gốc|gốc (trục số)]] – điểm \(0\).')]
phrases = [
 (r'<b>\(-0.75\) can be written as \(-\dfrac{3}{4}\), so it is a rational number.</b>', r'\(-0{,}75\) viết được thành \(-\dfrac{3}{4}\) nên là số hữu tỉ.'),
 (r'<b>The opposite number of \(\dfrac{7}{8}\) is \(-\dfrac{7}{8}\).</b>', r'Số đối của \(\dfrac{7}{8}\) là \(-\dfrac{7}{8}\).'),
 (r'<b>Plot \(\dfrac{4}{3}\) on the number line.</b>', r'Biểu diễn \(\dfrac{4}{3}\) trên trục số.'),
 (r'<b>\(-\dfrac{3}{4}\) is less than \(-\dfrac{2}{3}\).</b>', r'\(-\dfrac{3}{4}\) nhỏ hơn \(-\dfrac{2}{3}\).')]
review = (T(r'<b>Grade 6.</b> \(\dfrac{a}{b}=\dfrac{a\cdot m}{b\cdot m}\); integers \(\dots,-2,-1,0,1,2,\dots\)', r'<b>Lớp 6.</b> \(\dfrac{a}{b}=\dfrac{a\cdot m}{b\cdot m}\); số nguyên \(\dots,-2,-1,0,1,2,\dots\)'))

theory = '<h3>1.1 %s</h3>' % TI('Rational numbers', 'Số hữu tỉ')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'A <b>rational number</b> is a number that can be written as a fraction \(\dfrac{a}{b}\) with \(a, b\in\mathbb{Z}\), \(b\ne 0\). The set of rational numbers is \(\mathbb{Q}\).', r'<b>Số hữu tỉ</b> là số viết được dưới dạng phân số \(\dfrac{a}{b}\) với \(a, b\in\mathbb{Z}\), \(b\ne 0\). Tập hợp các số hữu tỉ kí hiệu là \(\mathbb{Q}\).'),
  T(r'Integers, fractions, mixed numbers and terminating decimals are rational: \(-3=\dfrac{-3}{1}\), \(0.4=\dfrac{2}{5}\), \(2\dfrac{1}{3}=\dfrac{7}{3}\). Note: \(\dfrac{3}{0}\) is undefined.', r'Số nguyên, phân số, hỗn số, số thập phân hữu hạn đều là số hữu tỉ: \(-3=\dfrac{-3}{1}\), \(0{,}4=\dfrac{2}{5}\), \(2\dfrac{1}{3}=\dfrac{7}{3}\). Chú ý: \(\dfrac{3}{0}\) không có nghĩa.'))
theory += '<h3>1.2 %s</h3>' % TI('The number line and opposite numbers', 'Biểu diễn trên trục số. Số đối')
theory += BOX('mint', ('Plotting a rational number', 'Biểu diễn số hữu tỉ'),
  T(r'To plot \(\dfrac{a}{b}\) (\(b>0\)), divide each unit segment into \(b\) equal parts and count \(|a|\) parts from \(0\): to the right if \(a>0\), to the left if \(a<0\).', r'Để biểu diễn \(\dfrac{a}{b}\) (\(b>0\)), chia mỗi đoạn đơn vị thành \(b\) phần bằng nhau rồi đếm \(|a|\) phần từ điểm \(0\): sang phải nếu \(a>0\), sang trái nếu \(a<0\).'), NL1,
  T(r'Two numbers whose points are at the same distance from \(0\) on opposite sides are <b>opposite numbers</b>; the opposite of \(a\) is \(-a\), and \(-(-a)=a\).', r'Hai số có điểm biểu diễn cách đều điểm \(0\) và nằm về hai phía là <b>hai số đối nhau</b>; số đối của \(a\) là \(-a\), và \(-(-a)=a\).'))
theory += '<h3>1.3 %s</h3>' % TI('Comparing rational numbers', 'So sánh các số hữu tỉ')
theory += BOX('yellow', ('Rules', 'Quy tắc'),
  T(r'Write both numbers as fractions with the same positive denominator (or both as decimals), then compare. On a horizontal number line, the smaller number lies to the left. Negative \(<0<\) positive.', r'Viết hai số dưới dạng phân số cùng mẫu dương (hoặc cùng dạng số thập phân) rồi so sánh. Trên trục số nằm ngang, số nhỏ hơn nằm bên trái. Số âm \(<0<\) số dương.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Is it rational?', 'Có là số hữu tỉ không?'),
  T(r'Are \(-3\), \(0.4\), \(2\dfrac{1}{3}\) rational numbers? Find the opposite of each.', r'Các số \(-3\), \(0{,}4\), \(2\dfrac{1}{3}\) có là số hữu tỉ không? Tìm số đối của mỗi số.'),
  ('Write each one as a fraction.', 'Viết mỗi số dưới dạng phân số.'),
  [T(r'\(-3=\dfrac{-3}{1}\), \(0.4=\dfrac{2}{5}\), \(2\dfrac{1}{3}=\dfrac{7}{3}\): all rational.', r'\(-3=\dfrac{-3}{1}\), \(0{,}4=\dfrac{2}{5}\), \(2\dfrac{1}{3}=\dfrac{7}{3}\): đều là số hữu tỉ.'),
   T(r'Opposites: \(3\), \(-0.4\), \(-2\dfrac{1}{3}\).', r'Số đối: \(3\), \(-0{,}4\), \(-2\dfrac{1}{3}\).')], T(r'Yes; \(3\), \(-0.4\), \(-2\dfrac{1}{3}\).', r'Có; \(3\), \(-0{,}4\), \(-2\dfrac{1}{3}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Plotting', 'Biểu diễn trên trục số'),
  T(r'Plot \(\dfrac{4}{3}\) and \(-\dfrac{2}{3}\) on a number line.', r'Biểu diễn \(\dfrac{4}{3}\) và \(-\dfrac{2}{3}\) trên trục số.'),
  ('Divide each unit into 3 parts.', 'Chia mỗi đoạn đơn vị thành 3 phần.'),
  [T(r'Count 4 parts to the right of \(0\) for \(\dfrac{4}{3}\), and 2 parts to the left for \(-\dfrac{2}{3}\) (see the figure above).', r'Đếm 4 phần sang phải điểm \(0\) được \(\dfrac{4}{3}\); 2 phần sang trái được \(-\dfrac{2}{3}\) (xem hình ở trên).')],
  T(r'See the figure.', r'Xem hình.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Comparing', 'So sánh'),
  T(r'Compare \(-0.75\) and \(-\dfrac{2}{3}\).', r'So sánh \(-0{,}75\) và \(-\dfrac{2}{3}\).'),
  ('Common denominator 12.', 'Quy đồng mẫu 12.'),
  [T(r'\(-0.75=-\dfrac{3}{4}=-\dfrac{9}{12}\), \(-\dfrac{2}{3}=-\dfrac{8}{12}\). Since \(-9<-8\), \(-0.75<-\dfrac{2}{3}\).', r'\(-0{,}75=-\dfrac{3}{4}=-\dfrac{9}{12}\), \(-\dfrac{2}{3}=-\dfrac{8}{12}\). Vì \(-9<-8\) nên \(-0{,}75<-\dfrac{2}{3}\).')],
  T(r'\(-0.75<-\dfrac{2}{3}\).', r'\(-0{,}75<-\dfrac{2}{3}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Who has more juice?', 'Ai có nhiều nước cam hơn?'),
  T(r'Tom has \(1.25\) liters of orange juice and Lisa has \(\dfrac{7}{4}\) liters. Who has more?', r'Bạn Tâm có \(1{,}25\) lít nước cam, bạn Lan có \(\dfrac{7}{4}\) lít. Ai có nhiều hơn?'),
  ('Write \\(1.25\\) as a fraction.', 'Viết \\(1{,}25\\) dưới dạng phân số.'),
  [T(r'\(1.25=\dfrac{5}{4}<\dfrac{7}{4}\).', r'\(1{,}25=\dfrac{5}{4}<\dfrac{7}{4}\).')], T(r'Lisa.', r'Bạn Lan.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Extremes of the Earth', 'Những nơi đặc biệt trên Trái Đất'),
  T(r'Elevations (m, relative to sea level): Dead Sea shore \(-430.5\); Death Valley \(-86\); Lake Assal \(-155\); Caspian Sea \(-28\). Order them from lowest to highest.', r'Độ cao (m, so với mực nước biển): bờ Biển Chết \(-430{,}5\); Thung lũng Chết \(-86\); hồ Assal \(-155\); biển Caspi \(-28\). Sắp xếp từ thấp đến cao.'),
  ('The more negative, the lower.', 'Số càng âm thì càng thấp.'),
  [T(r'\(-430.5<-155<-86<-28\).', r'\(-430{,}5<-155<-86<-28\).')], T(r'Dead Sea, Lake Assal, Death Valley, Caspian Sea.', r'Biển Chết, hồ Assal, Thung lũng Chết, biển Caspi.'))

_SETS = sp_g7.BANK(sp_g7.L1_GROUPS, start=1, seeds=(7011, 7012, 7013))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Thinking a fraction always lies between \(-1\) and \(1\).</b> \(-\dfrac{4}{3}\) lies to the left of \(-1\).', r'<b>Nghĩ rằng phân số luôn nằm giữa \(-1\) và \(1\).</b> \(-\dfrac{4}{3}\) nằm bên trái \(-1\).'),
 (r'<b>Comparing negative numbers like positive ones.</b> \(-\dfrac{3}{4}<-\dfrac{2}{3}\) although \(\dfrac{3}{4}>\dfrac{2}{3}\).', r'<b>So sánh số âm như số dương.</b> \(-\dfrac{3}{4}<-\dfrac{2}{3}\) dù \(\dfrac{3}{4}>\dfrac{2}{3}\).'),
 (r'<b>Comparing with a negative denominator.</b> Make the denominators positive first.', r'<b>So sánh khi mẫu âm.</b> Phải đưa về mẫu dương trước.'),
 (r'<b>\(0\) is neither positive nor negative.</b>', r'<b>Số \(0\) không là số hữu tỉ dương, cũng không là số hữu tỉ âm.</b>')]
summary = [
 (r'Rational number: \(\dfrac{a}{b}\), \(a, b\in\mathbb{Z}\), \(b\ne 0\); \(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\).', r'Số hữu tỉ: \(\dfrac{a}{b}\), \(a, b\in\mathbb{Z}\), \(b\ne 0\); \(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\).'),
 (r'The opposite of \(a\) is \(-a\); \(-(-a)=a\).', r'Số đối của \(a\) là \(-a\); \(-(-a)=a\).'),
 (r'Compare by a common positive denominator; smaller numbers lie to the left.', r'So sánh bằng cách quy đồng mẫu dương; số nhỏ hơn nằm bên trái.'),
 (r'Key English: rational number, set, opposite number, number line, origin, compare.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số hữu tỉ|số hữu tỉ (lớp 7)]], [[tập hợp các số hữu tỉ]], [[số đối]], [[trục số]], [[gốc|gốc (trục số)]].')]
checks = [
 (r'I can tell whether a number is rational.', r'Em nhận biết được số hữu tỉ.'),
 (r'I can plot rational numbers on a number line.', r'Em biểu diễn được số hữu tỉ trên trục số.'),
 (r'I can compare and order rational numbers.', r'Em so sánh, sắp xếp được các số hữu tỉ.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Set of Rational Numbers', title_vi='Tập hợp các số hữu tỉ', topic=TOPIC,
       folder='rational-numbers', file='set-of-rational-numbers', catalog_title_vi='Tập hợp các số hữu tỉ',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Rational numbers, the set Q, opposite numbers, the number line, comparing.', level='Basic', minutes=45,
       description_vi='Bài 1 – Số hữu tỉ, tập hợp Q, số đối, biểu diễn trên trục số, so sánh số hữu tỉ.',
       tags_vi=['số hữu tỉ', 'trục số', 'so sánh'],
       prerequisites=[], tags=['rational numbers', 'number line'], order=10)
