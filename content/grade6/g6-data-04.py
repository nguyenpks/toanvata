# -*- coding: utf-8 -*-
"""Nội dung bài g6-data-04 = Toán 6 KNTT, Bài 41: Biểu đồ cột kép – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 9 – Lesson 41 (double bar chart)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6h
from chart_g8 import CHART8

LID = 'g6-data-04'
CH = 'Dữ liệu và xác suất thực nghiệm'
TOPIC = ('Data and experimental probability', CH)
ensure_vocab([
 ('g6-data-set', 'data set', 'bộ dữ liệu', CH, 'The chart contains data sets for class 6A and class 6B.', ''),
])
load_vocab()
assert [6 + 10, 8 + 12, 11 + 9, 14 + 8] == [16, 20, 20, 22]

F_BOOK = CHART8('dbar', dict(cats=['January', 'February', 'March'], v1=[18, 20, 24], v2=[15, 22, 19], names=['Class 6A', 'Class 6B'], xlab='Month', ylab='Number of books', title='Books read by two classes', step=5),
  dict(cats=['Tháng 1', 'Tháng 2', 'Tháng 3'], v1=[18, 20, 24], v2=[15, 22, 19], names=['Lớp 6A', 'Lớp 6B'], xlab='Tháng', ylab='Số sách', title='Số sách hai lớp đã đọc', step=5),
  cap=('Each month has a pair of bars; the legend shows which class each color represents.', 'Mỗi tháng có một cặp cột; chú giải cho biết màu của mỗi lớp.'))
F_CLUB = CHART8('dbar', dict(cats=['Art', 'Music', 'Science', 'Sports'], v1=[6, 8, 11, 14], v2=[10, 12, 9, 8], names=['Boys', 'Girls'], xlab='Club', ylab='Number of students', title='Boys and girls in school clubs', step=2),
  dict(cats=['Mĩ thuật', 'Âm nhạc', 'Khoa học', 'Thể thao'], v1=[6, 8, 11, 14], v2=[10, 12, 9, 8], names=['Nam', 'Nữ'], xlab='Câu lạc bộ', ylab='Số học sinh', title='Số học sinh nam, nữ trong các câu lạc bộ', step=2))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Bar charts (Lesson 40)', 'Biểu đồ cột (Bài 40)'))
goals = [
 (r'read and interpret a double bar chart using its legend;', r'đọc và phân tích [[biểu đồ cột kép]] nhờ [[chú giải]];'),
 (r'draw a double bar chart for two related data sets;', r'vẽ biểu đồ cột kép cho hai [[bộ dữ liệu]] cùng loại;'),
 (r'compare two data sets category by category.', r'so sánh hai bộ dữ liệu theo từng nhóm.')]
vocab = [
 (r'<b>double bar chart</b>, <b>data set</b>, <b>legend</b>, <b>paired bars</b>.', r'[[Biểu đồ cột kép]], [[bộ dữ liệu]], [[chú giải]], cặp cột.'),
 (r'<b>compare</b>, <b>difference</b>, <b>higher than</b>, <b>lower than</b>.', r'[[So sánh]], hiệu (chênh lệch), cao hơn (nhiều hơn), thấp hơn (ít hơn).')]
phrases = [
 (r'<b>In March, class 6A read 5 more books than class 6B.</b>', r'Tháng 3, lớp 6A đọc nhiều hơn lớp 6B 5 quyển sách.'),
 (r'<b>The greatest difference occurs in …</b>', r'Chênh lệch lớn nhất là ở …'),
 (r'<b>The legend identifies the two sets of bars.</b>', r'Chú giải cho biết mỗi loại cột ứng với bộ dữ liệu nào.')]
review = T(r'<b>Lesson 40.</b> In a bar chart, the height of a bar is the value of its category.', r'<b>Bài 40.</b> Trong biểu đồ cột, chiều cao mỗi cột là số liệu của nhóm tương ứng.')

theory = '<h3>41.1 %s</h3>' % TI('Double bar charts', 'Biểu đồ cột kép')
theory += BOX('blue', ('Reading a double bar chart', 'Đọc biểu đồ cột kép'),
  T(r'A <b>double bar chart</b> compares two related <b>data sets</b>. Each category has a <b>pair of bars</b> of two colors; the <b>legend</b> tells which color belongs to which data set. Both data sets use the same vertical axis.', r'<b>Biểu đồ cột kép</b> dùng để so sánh hai <b>bộ dữ liệu</b> cùng loại. Mỗi nhóm có <b>một cặp cột</b> hai màu; <b>chú giải</b> cho biết mỗi màu ứng với bộ dữ liệu nào. Hai bộ dữ liệu dùng chung trục đứng.'),
  T(r'We can compare within a category (which bar is higher, the difference) and across categories (totals, trends).', r'Có thể so sánh trong từng nhóm (cột nào cao hơn, chênh lệch bao nhiêu) và giữa các nhóm (tổng, xu hướng).'))
theory += F_BOOK
theory += '<h3>41.2 %s</h3>' % TI('Drawing a double bar chart', 'Vẽ biểu đồ cột kép')
theory += BOX('mint', ('Steps', 'Các bước'),
  T(r'Draw it like a bar chart, but for each category draw two adjacent bars of different colors, one for each data set. Add a legend, a title and axis labels.', r'Vẽ như biểu đồ cột, nhưng ở mỗi nhóm vẽ hai cột sát nhau, khác màu, mỗi cột ứng với một bộ dữ liệu. Ghi chú giải, tên biểu đồ và tên các trục.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reading values', 'Đọc số liệu'),
  T(r'Look at the chart in 41.1. How many books did class 6B read in February? Which class read more in January?', r'Quan sát biểu đồ ở mục 41.1. Tháng 2 lớp 6B đọc bao nhiêu quyển sách? Tháng 1 lớp nào đọc nhiều hơn?'),
  ('Use the legend to choose the right bar.', 'Dùng chú giải để chọn đúng cột.'),
  [T(r'February, class 6B: 22 books. January: 6A 18, 6B 15, so 6A read more.', r'Tháng 2, lớp 6B: 22 quyển. Tháng 1: 6A 18, 6B 15 nên lớp 6A đọc nhiều hơn.')],
  T(r'22 books; class 6A.', r'22 quyển; lớp 6A.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Comparing two classes', 'So sánh hai lớp'),
  T(r'Using the chart in 41.1, compare the two classes month by month. In which month is the difference greatest?', r'Dùng biểu đồ ở mục 41.1, so sánh hai lớp theo từng tháng. Tháng nào chênh lệch lớn nhất?'),
  ('Subtract the two bars of each month.', 'Lấy hiệu hai cột của mỗi tháng.'),
  [T(r'January: 6A read \(18-15=3\) more. February: 6B read \(22-20=2\) more. March: 6A read \(24-19=5\) more.', r'Tháng 1: 6A nhiều hơn \(18-15=3\) quyển. Tháng 2: 6B nhiều hơn \(22-20=2\) quyển. Tháng 3: 6A nhiều hơn \(24-19=5\) quyển.')],
  T(r'The greatest difference is in March (5 books).', r'Chênh lệch lớn nhất ở tháng 3 (5 quyển).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Clubs', 'Câu lạc bộ'),
  T(r'The double bar chart below shows the boys and girls in four clubs. Which club has the greatest total? In which club is the difference between boys and girls the largest?', r'Biểu đồ cột kép dưới đây cho biết số học sinh nam, nữ trong bốn câu lạc bộ. Câu lạc bộ nào đông nhất? Ở câu lạc bộ nào số nam và số nữ chênh lệch nhiều nhất?') + F_CLUB,
  ('Totals: add the pair; differences: subtract.', 'Tổng: cộng hai cột; chênh lệch: trừ.'),
  [T(r'Totals: Art 16, Music 20, Science 20, Sports 22. Differences: 4, 4, 2, 6.', r'Tổng: Mĩ thuật 16, Âm nhạc 20, Khoa học 20, Thể thao 22. Chênh lệch: 4; 4; 2; 6.')],
  T(r'Sports for both questions (22 students; difference 6).', r'Cả hai câu đều là Thể thao (22 học sinh; chênh lệch 6).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Goals', 'Bàn thắng'),
  T(r'Teams A and B scored these goals in four matches: A: 2, 1, 3, 2; B: 1, 2, 2, 4. How many goals did each team score altogether? In which match is the difference greatest?', r'Đội A và đội B ghi bàn trong bốn trận: A: 2; 1; 3; 2; B: 1; 2; 2; 4. Mỗi đội ghi tất cả bao nhiêu bàn? Trận nào chênh lệch nhiều nhất?'),
  ('Add each team; subtract match by match.', 'Cộng số bàn mỗi đội; trừ theo từng trận.'),
  [T(r'A: \(2+1+3+2=8\); B: \(1+2+2+4=9\). Differences: 1, 1, 1, 2.', r'A: \(2+1+3+2=8\); B: \(1+2+2+4=9\). Chênh lệch: 1; 1; 1; 2.')],
  T(r'A 8, B 9; match 4.', r'Đội A 8 bàn, đội B 9 bàn; trận 4.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Temperatures', 'Nhiệt độ'),
  T(r'The temperatures (°C) of City A and City B on four days are A: 28, 30, 31, 29; B: 26, 29, 30, 30. On which day are the temperatures closest? On which day is City B warmer?', r'Nhiệt độ (°C) của thành phố A và B trong bốn ngày: A: 28; 30; 31; 29; B: 26; 29; 30; 30. Ngày nào nhiệt độ hai thành phố gần nhau nhất? Ngày nào thành phố B nóng hơn?'),
  ('Differences day by day.', 'Hiệu theo từng ngày.'),
  [T(r'Differences: 2, 1, 1, 1. Days 2, 3 and 4 have difference 1; on day 4, B (30) is warmer than A (29).', r'Hiệu: 2; 1; 1; 1. Các ngày 2, 3, 4 chênh lệch 1 °C; ngày 4 thành phố B (30) nóng hơn A (29).')],
  T(r'Days 2, 3, 4 (1 °C); day 4.', r'Ngày 2, 3, 4 (1 °C); ngày 4.'))

_SETS = sp_g6h.BANK(sp_g6h.L41_GROUPS, start=1, seeds=(6411, 6412, 6413))
practice = LEVEL_PRACTICE(sp_g6h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Ignoring the legend:</b> check which color is which data set before reading a bar.', r'<b>Không xem chú giải:</b> phải biết màu nào ứng với bộ dữ liệu nào trước khi đọc.'),
 (r'<b>Comparing bars of different categories</b> when the question asks about one category.', r'<b>So sánh nhầm cột của hai nhóm khác nhau</b> khi đề hỏi trong một nhóm.'),
 (r'<b>Difference with a negative sign:</b> the difference is the greater value minus the smaller one.', r'<b>Hiệu bị âm:</b> chênh lệch = số lớn − số nhỏ.')]
summary = [
 (r'A double bar chart compares two data sets; each category has a pair of bars.', r'Biểu đồ cột kép so sánh hai bộ dữ liệu; mỗi nhóm có một cặp cột.'),
 (r'The legend tells which bar belongs to which data set.', r'Chú giải cho biết mỗi cột thuộc bộ dữ liệu nào.'),
 (r'Key English: double bar chart, data set, legend, compare, difference.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biểu đồ cột kép]], [[bộ dữ liệu]], [[chú giải]], [[so sánh]].')]
checks = [
 (r'I can read a double bar chart using its legend.', r'Em đọc được biểu đồ cột kép nhờ chú giải.'),
 (r'I can compare two data sets.', r'Em so sánh được hai bộ dữ liệu.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Double Bar Charts', title_vi='Biểu đồ cột kép', topic=TOPIC,
       folder='data-probability', file='double-bar-charts', catalog_title_vi='Biểu đồ cột kép',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Reading, drawing and interpreting double bar charts; comparing two data sets.', level='Basic', minutes=90,
       description_vi='Bài 41 – Đọc, vẽ, phân tích biểu đồ cột kép; so sánh hai bộ dữ liệu.',
       tags_vi=['biểu đồ cột kép'], prerequisites=['g6-data-03'], tags=['double bar chart'], order=410)
