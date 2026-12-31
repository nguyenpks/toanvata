# -*- coding: utf-8 -*-
"""Nội dung bài g6-data-03 = Toán 6 KNTT, Bài 40: Biểu đồ cột – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 9 – Lesson 40."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6h
from chart_g8 import CHART8

LID = 'g6-data-03'
CH = 'Dữ liệu và xác suất thực nghiệm'
TOPIC = ('Data and experimental probability', CH)
ensure_vocab([
 ('g6-axis-scale', 'scale (of an axis)', 'thang chia (trên trục)', CH, 'The scale increases by 2 each step.', ''),
])
load_vocab()
assert 14 - 8 == 6 and 14 + 10 + 8 + 12 == 44

F_LIB = CHART8('bar', dict(cats=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], vals=[12, 18, 10, 16, 14], xlab='Day', ylab='Number of books', title='Books borrowed from the class library', step=2),
  dict(cats=['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu'], vals=[12, 18, 10, 16, 14], xlab='Ngày', ylab='Số sách', title='Số sách mượn ở thư viện lớp', step=2),
  cap=('The categories are on the horizontal axis; the vertical axis goes up by 2.', 'Các ngày ghi trên trục ngang; trục đứng chia vạch cách nhau 2 đơn vị.'))
F_SPORT = CHART8('bar', dict(cats=['Football', 'Badminton', 'Swimming', 'Basketball'], vals=[14, 10, 8, 12], xlab='Sport', ylab='Number of students', title='Favorite sports of class 6A', step=2, labels=False),
  dict(cats=['Bóng đá', 'Cầu lông', 'Bơi', 'Bóng rổ'], vals=[14, 10, 8, 12], xlab='Môn', ylab='Số học sinh', title='Môn thể thao yêu thích của lớp 6A', step=2, labels=False))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Statistical tables (Lesson 39)', 'Bảng thống kê (Bài 39)'))
goals = [
 (r'read and interpret a bar chart;', r'đọc và phân tích [[biểu đồ cột]];'),
 (r'draw a bar chart from a statistical table with a suitable scale;', r'vẽ biểu đồ cột từ bảng thống kê với [[thang chia|thang chia (trên trục)]] phù hợp;'),
 (r'compare categories using a bar chart.', r'so sánh các nhóm dữ liệu nhờ biểu đồ cột.')]
vocab = [
 (r'<b>bar chart</b>, <b>bar</b>, <b>height of a bar</b>.', r'[[Biểu đồ cột]], cột, chiều cao cột.'),
 (r'<b>horizontal axis</b>, <b>vertical axis</b>, <b>scale</b>, <b>label</b>.', r'[[Trục ngang]], [[trục đứng]], [[thang chia|thang chia (trên trục)]], nhãn (tên trục).')]
phrases = [
 (r'<b>The tallest bar represents the greatest value.</b>', r'Cột cao nhất biểu diễn số liệu lớn nhất.'),
 (r'<b>Read the value from the vertical axis.</b>', r'Đọc số liệu trên trục đứng.'),
 (r'<b>There are 6 more students who choose football than swimming.</b>', r'Số bạn chọn bóng đá nhiều hơn số bạn chọn bơi là 6.')]
review = T(r'<b>Lesson 39.</b> A statistical table lists categories and their numbers.', r'<b>Bài 39.</b> Bảng thống kê ghi các nhóm và số lượng tương ứng.')

theory = '<h3>40.1 %s</h3>' % TI('Bar charts', 'Biểu đồ cột')
theory += BOX('blue', ('Reading a bar chart', 'Đọc biểu đồ cột'),
  T(r'In a <b>bar chart</b>, the categories are on the <b>horizontal axis</b>; the <b>height</b> of each bar, read on the <b>vertical axis</b>, shows the number for that category.', r'Trong <b>biểu đồ cột</b>, các nhóm ghi trên <b>trục ngang</b>; <b>chiều cao</b> mỗi cột, đọc trên <b>trục đứng</b>, cho biết số liệu của nhóm đó.'),
  T(r'The tallest bar shows the greatest value; bars of equal height show equal values.', r'Cột cao nhất ứng với số liệu lớn nhất; các cột cao bằng nhau ứng với số liệu bằng nhau.'))
theory += F_LIB
theory += '<h3>40.2 %s</h3>' % TI('Drawing a bar chart', 'Vẽ biểu đồ cột')
theory += BOX('mint', ('Steps', 'Các bước'),
  T(r'1) Draw the two axes; write the categories on the horizontal axis. 2) Choose a <b>scale</b> on the vertical axis (equal steps, starting at 0). 3) Draw bars of <b>equal width</b>, with heights equal to the data. 4) Write the title and the labels of the axes.', r'1) Vẽ hai trục; ghi các nhóm trên trục ngang. 2) Chọn <b>thang chia</b> trên trục đứng (các vạch cách đều, bắt đầu từ 0). 3) Vẽ các cột có <b>độ rộng bằng nhau</b>, chiều cao bằng số liệu. 4) Ghi tên biểu đồ và tên các trục.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reading values', 'Đọc số liệu'),
  T(r'Look at the bar chart in 40.1. How many books were borrowed on Wednesday? Which day was the busiest?', r'Quan sát biểu đồ cột ở mục 40.1. Thứ Tư có bao nhiêu quyển sách được mượn? Ngày nào được mượn nhiều nhất?'),
  ('Read the heights; find the tallest bar.', 'Đọc chiều cao các cột; tìm cột cao nhất.'),
  [T(r'Wednesday: 10 books. The tallest bar is Tuesday (18 books).', r'Thứ Tư: 10 quyển. Cột cao nhất là Thứ Ba (18 quyển).')],
  T(r'10 books; Tuesday.', r'10 quyển; Thứ Ba.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Interpreting a bar chart', 'Phân tích biểu đồ cột'),
  T(r'The bar chart below shows the favorite sports of class 6A. Which sport is the most popular? How many more students choose football than swimming? How many students are represented?', r'Biểu đồ cột dưới đây cho biết môn thể thao yêu thích của lớp 6A. Môn nào được yêu thích nhất? Số bạn chọn bóng đá nhiều hơn số bạn chọn bơi bao nhiêu? Biểu đồ biểu diễn bao nhiêu học sinh?') + F_SPORT,
  ('Read each bar on the vertical axis.', 'Đọc chiều cao từng cột trên trục đứng.'),
  [T(r'Football 14, badminton 10, swimming 8, basketball 12. Football is the most popular.', r'Bóng đá 14, cầu lông 10, bơi 8, bóng rổ 12. Bóng đá được yêu thích nhất.'),
   T(r'\(14-8=6\); total \(14+10+8+12=44\).', r'\(14-8=6\); tổng \(14+10+8+12=44\).')],
  T(r'Football; 6; 44 students.', r'Bóng đá; 6 bạn; 44 học sinh.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Choosing a scale', 'Chọn thang chia'),
  T(r'The numbers of students in four clubs are Art 16, Music 20, Chess 12, Science 18. Which scale for the vertical axis is suitable: 1, 2 or 10 students per step?', r'Số học sinh của bốn câu lạc bộ: Mĩ thuật 16, Âm nhạc 20, Cờ vua 12, Khoa học 18. Nên chọn mỗi vạch chia trên trục đứng ứng với 1, 2 hay 10 học sinh?'),
  ('About 5–10 steps up to the greatest value.', 'Khoảng 5–10 vạch đến giá trị lớn nhất.'),
  [T(r'Step 1 needs 20 grid lines (too many); step 10 gives only 2 (heights 16, 18 hard to read). Step 2 gives 10 grid lines and all values are on grid lines.', r'Vạch 1 cần 20 vạch (quá nhiều); vạch 10 chỉ có 2 vạch (khó đọc 16, 18). Vạch 2 có 10 vạch và mọi số liệu đều nằm trên vạch.')],
  T(r'2 students per step.', r'Mỗi vạch ứng với 2 học sinh.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Totals and differences', 'Tổng và hiệu'),
  T(r'Using the data of Example 3: how many students are in the four clubs altogether? How many more are in music than in chess?', r'Dùng số liệu ở Ví dụ 3: bốn câu lạc bộ có tất cả bao nhiêu học sinh? Câu lạc bộ Âm nhạc nhiều hơn Cờ vua bao nhiêu học sinh?'),
  ('Add; subtract.', 'Cộng; trừ.'),
  [T(r'\(16+20+12+18=66\); \(20-12=8\).', r'\(16+20+12+18=66\); \(20-12=8\).')],
  T(r'66 students; 8 more.', r'66 học sinh; nhiều hơn 8 học sinh.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Juice sales', 'Bán nước ép'),
  T(r'A shop sold 25, 30, 20, 35 and 40 bottles of juice from Monday to Friday. Describe the bar chart (scale) and write two comparison sentences.', r'Một cửa hàng bán được 25; 30; 20; 35; 40 chai nước ép từ Thứ Hai đến Thứ Sáu. Mô tả biểu đồ cột (thang chia) và viết hai câu so sánh.'),
  ('All values are multiples of 5.', 'Các số liệu đều là bội của 5.'),
  [T(r'Scale: 5 bottles per step, from 0 to 40 (8 steps); five bars of heights 25, 30, 20, 35, 40.', r'Thang chia: mỗi vạch 5 chai, từ 0 đến 40 (8 vạch); năm cột cao 25, 30, 20, 35, 40.'),
   T(r'Friday has the most sales (40), Wednesday the fewest (20). Friday sold \(40-20=20\) more bottles than Wednesday.', r'Thứ Sáu bán nhiều nhất (40), Thứ Tư ít nhất (20). Thứ Sáu bán nhiều hơn Thứ Tư \(40-20=20\) chai.')],
  T(r'Scale 5; e.g. “Friday sold the most”.', r'Thang chia 5; chẳng hạn “Thứ Sáu bán nhiều nhất”.'))

_SETS = sp_g6h.BANK(sp_g6h.L40_GROUPS, start=1, seeds=(6401, 6402, 6403))
practice = LEVEL_PRACTICE(sp_g6h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Uneven scale:</b> the steps on the vertical axis must be equal (0, 2, 4, 6, …).', r'<b>Vạch chia không đều:</b> các vạch trên trục đứng phải cách đều (0; 2; 4; 6; …).'),
 (r'<b>Bars of different widths:</b> only the height shows the value; all bars have the same width.', r'<b>Cột rộng hẹp khác nhau:</b> chỉ chiều cao biểu diễn số liệu; các cột rộng bằng nhau.'),
 (r'<b>Reading between grid lines:</b> look carefully at where the top of the bar meets the vertical axis.', r'<b>Đọc sai khi đỉnh cột nằm giữa hai vạch:</b> dóng đỉnh cột sang trục đứng cẩn thận.')]
summary = [
 (r'A bar chart: categories on the horizontal axis, values on the vertical axis; bar height = value.', r'Biểu đồ cột: các nhóm trên trục ngang, số liệu trên trục đứng; chiều cao cột = số liệu.'),
 (r'Use an equal scale starting at 0, bars of equal width, a title and axis labels.', r'Thang chia đều bắt đầu từ 0, các cột rộng bằng nhau, có tên biểu đồ và tên trục.'),
 (r'Key English: bar chart, horizontal axis, vertical axis, scale.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biểu đồ cột]], [[trục ngang]], [[trục đứng]], [[thang chia|thang chia (trên trục)]].')]
checks = [
 (r'I can read values from a bar chart.', r'Em đọc được số liệu trên biểu đồ cột.'),
 (r'I can draw a bar chart with a suitable scale.', r'Em vẽ được biểu đồ cột với thang chia phù hợp.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Bar Charts', title_vi='Biểu đồ cột', topic=TOPIC,
       folder='data-probability', file='bar-charts', catalog_title_vi='Biểu đồ cột',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Reading, drawing and interpreting bar charts; choosing a scale.', level='Basic', minutes=90,
       description_vi='Bài 40 – Đọc, vẽ và phân tích biểu đồ cột; chọn thang chia.',
       tags_vi=['biểu đồ cột'], prerequisites=['g6-data-02'], tags=['bar chart'], order=400)
