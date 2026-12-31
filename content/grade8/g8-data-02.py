# -*- coding: utf-8 -*-
"""Nội dung bài g8-data-02 = Toán 8 KNTT, Bài 19: Biểu diễn dữ liệu bằng bảng, biểu đồ – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 5 – Lesson 19 (tr. 76–78). Thuật ngữ: column chart (bar chart) – đề xuất Q3."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8d
from chart_g8 import CHART8
from chart_g9 import HT

LID = 'g8-data-02'
CH = 'Dữ liệu và biểu đồ'
TOPIC = ('Data and Charts', CH)
ensure_vocab([
 ('g8-stat-table', 'statistical table', 'bảng thống kê', CH, 'A statistical table lists each category with its count.', ''),
 ('g8-pictogram', 'pictogram', 'biểu đồ tranh', CH, 'In this pictogram, each symbol stands for 10 students.', ''),
 ('g8-column-chart', 'column chart (bar chart)', 'biểu đồ cột (lớp 8)', CH, 'The column chart compares the numbers of club members.', ''),
 ('g8-dcolumn-chart', 'double column chart', 'biểu đồ cột kép', CH, 'A double column chart compares boys and girls in each class.', ''),
 ('g8-symbol', 'symbol (icon)', 'biểu tượng', CH, 'Each symbol stands for 4 students.', ''),
 ('g8-legend', 'legend (key)', 'chú giải', CH, 'The legend shows which color stands for each group.', ''),
])
load_vocab()

CL = [('Robotics', 'Rô-bốt'), ('Singing', 'Hát'), ('Math', 'Toán'), ('Art', 'Vẽ')]
VALS = [6, 5, 7, 4]
TAB = HT([(('Club', 'Câu lạc bộ'), [TI(*c) for c in CL]), (('Number of students', 'Số học sinh'), VALS)])
F_PICT = CHART8('pict', dict(cats=['Robotics', 'Singing', 'Math', 'Art'], vals=[30, 25, 35, 20], unit=10, key='= 10 students', title='Club members'),
                dict(cats=['Rô-bốt', 'Hát', 'Toán', 'Vẽ'], vals=[30, 25, 35, 20], unit=10, key='= 10 học sinh', title='Thành viên các câu lạc bộ'),
                cap=('Pictogram (half a symbol = 5 students).', 'Biểu đồ tranh (nửa biểu tượng = 5 học sinh).'), px=380)
F_COL = CHART8('bar', dict(cats=['Robotics', 'Singing', 'Math', 'Art'], vals=VALS, xlab='Club', ylab='Students', title='Clubs of class 8A'),
               dict(cats=['Rô-bốt', 'Hát', 'Toán', 'Vẽ'], vals=VALS, xlab='Câu lạc bộ', ylab='Số học sinh', title='Câu lạc bộ của lớp 8A'),
               cap=('Column chart (bar chart) of the table above.', 'Biểu đồ cột của bảng trên.'))
F_DCOL = CHART8('dbar', dict(cats=['8A', '8B', '8C', '8D'], v1=[18, 20, 17, 21], v2=[22, 19, 23, 20], names=['Boys', 'Girls'], xlab='Class', ylab='Students', title='Students of grade 8'),
                dict(cats=['8A', '8B', '8C', '8D'], v1=[18, 20, 17, 21], v2=[22, 19, 23, 20], names=['Nam', 'Nữ'], xlab='Lớp', ylab='Số học sinh', title='Học sinh khối 8'),
                cap=('Double column chart: two groups side by side.', 'Biểu đồ cột kép: hai nhóm đặt cạnh nhau.'))
F_LINE = CHART8('line', dict(cats=['6h', '9h', '12h', '15h', '18h'], vals=[24, 28, 33, 31, 27], xlab='Time', ylab='Temperature (°C)', title='Temperature in Hue on 1 June'),
                dict(cats=['6h', '9h', '12h', '15h', '18h'], vals=[24, 28, 33, 31, 27], xlab='Giờ', ylab='Nhiệt độ (°C)', title='Nhiệt độ ở Huế ngày 1/6'),
                cap=('Line graph: change over time.', 'Biểu đồ đoạn thẳng: sự thay đổi theo thời gian.'))
F_PIE = CHART8('pie', dict(cats=['Walk', 'Bicycle', 'Bus', 'Motorbike'], pcts=[20, 35, 15, 30], title='How 400 students get to school'),
               dict(cats=['Đi bộ', 'Xe đạp', 'Xe buýt', 'Xe máy'], pcts=[20, 35, 15, 30], title='Cách 400 học sinh đến trường'),
               cap=('Pie chart: parts of a whole.', 'Biểu đồ hình quạt tròn: các phần của một tổng thể.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 18; line graphs and pie charts (grade 7)', 'Bài 18; biểu đồ đoạn thẳng, hình quạt tròn (lớp 7)'))
goals = [
 (r'read and make statistical tables, pictograms, column charts, double column charts, line graphs and pie charts;', r'đọc và lập được [[bảng thống kê]], [[biểu đồ tranh]], [[biểu đồ cột|biểu đồ cột (lớp 8)]], [[biểu đồ cột kép]], [[biểu đồ đoạn thẳng]], [[biểu đồ hình quạt tròn]];'),
 (r'choose a suitable chart for a purpose;', r'chọn được loại biểu đồ phù hợp với mục đích;'),
 (r'change a table into a chart and percentages into numbers.', r'chuyển bảng thành biểu đồ, chuyển tỉ lệ phần trăm thành số lượng.')]
vocab = [
 (r'<b>statistical table</b> – lists each category with its count.', r'[[Bảng thống kê]] – ghi mỗi nhóm cùng số lượng.'),
 (r'<b>pictogram</b> – uses symbols; each symbol stands for a number of objects.', r'[[Biểu đồ tranh]] – dùng [[biểu tượng]], mỗi biểu tượng ứng với một số đối tượng.'),
 (r'<b>column chart (bar chart)</b> – compares categories by column heights.', r'[[Biểu đồ cột|biểu đồ cột (lớp 8)]] – so sánh các nhóm bằng chiều cao cột.'),
 (r'<b>double column chart</b> – compares two groups on the same categories; read the <b>legend</b>.', r'[[Biểu đồ cột kép]] – so sánh hai đối tượng trên cùng các nhóm; xem [[chú giải]].'),
 (r'<b>line graph</b> – shows change over time.', r'[[Biểu đồ đoạn thẳng]] – biểu diễn sự thay đổi theo thời gian.'),
 (r'<b>pie chart</b> – shows parts of a whole as percentages (total 100%).', r'[[Biểu đồ hình quạt tròn]] – biểu diễn các phần của tổng thể theo phần trăm (tổng 100%).')]
phrases = [
 (r'<b>Each symbol represents 10 students.</b>', r'Mỗi biểu tượng biểu diễn 10 học sinh.'),
 (r'<b>Organize the data into a statistical table.</b>', r'Sắp xếp dữ liệu vào bảng thống kê.'),
 (r'<b>Draw a column chart to represent the data.</b>', r'Vẽ biểu đồ cột biểu diễn dữ liệu.'),
 (r'<b>Which chart is the most suitable for this purpose?</b>', r'Loại biểu đồ nào phù hợp nhất cho mục đích này?'),
 (r'<b>35% of 400 students is 140 students.</b>', r'35% của 400 học sinh là 140 học sinh.')]
review = (T(r'<b>Grade 7.</b> A line graph joins points by segments; a pie chart divides a circle into sectors whose percentages add up to 100%.', r'<b>Lớp 7.</b> Biểu đồ đoạn thẳng nối các điểm bằng đoạn thẳng; biểu đồ hình quạt tròn chia hình tròn thành các hình quạt có tổng tỉ lệ 100%.'))

theory = '<h3>19.1 %s</h3>' % TI('Statistical tables', 'Bảng thống kê')
theory += BOX('blue', ('From raw data to a table', 'Từ dãy dữ liệu đến bảng'),
  T(r'Data on the clubs chosen by 22 students of class 8A (R: Robotics, S: Singing, M: Math, A: Art) are counted category by category and written in a statistical table:', r'Dữ liệu về câu lạc bộ 22 bạn lớp 8A đăng kí (R: Rô-bốt, S: Hát, M: Toán, A: Vẽ) được đếm theo từng nhóm và ghi vào bảng thống kê:'),
  TAB)
theory += '<h3>19.2 %s</h3>' % TI('Charts', 'Các loại biểu đồ')
theory += BOX('mint', ('Five common charts', 'Năm loại biểu đồ thường gặp'),
  T(r'<b>Pictogram</b> – symbols; <b>column chart</b> – compare categories; <b>double column chart</b> – compare two groups; <b>line graph</b> – change over time; <b>pie chart</b> – parts of a whole.', r'<b>Biểu đồ tranh</b> – dùng biểu tượng; <b>biểu đồ cột</b> – so sánh các nhóm; <b>biểu đồ cột kép</b> – so sánh hai đối tượng; <b>biểu đồ đoạn thẳng</b> – thay đổi theo thời gian; <b>biểu đồ hình quạt tròn</b> – các phần của tổng thể.'),
  F_PICT, F_COL, F_DCOL, F_LINE, F_PIE)
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'Always read the title, the axes, the key of a pictogram and the legend of a double column chart. To draw a pie chart from numbers, first change each number into a percentage of the total.', r'Luôn đọc tên biểu đồ, các trục, chú thích của biểu đồ tranh và chú giải của biểu đồ cột kép. Muốn vẽ biểu đồ hình quạt tròn từ số lượng, trước hết đổi mỗi số lượng thành tỉ lệ phần trăm của tổng.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reading a pictogram', 'Đọc biểu đồ tranh'),
  T(r'In the pictogram of club members, how many students are in the Singing club?', r'Theo biểu đồ tranh về thành viên các câu lạc bộ, câu lạc bộ Hát có bao nhiêu bạn?'),
  ('Each symbol = 10 students.', 'Mỗi biểu tượng = 10 học sinh.'),
  [T(r'Singing has 2 symbols and a half: \(2\cdot 10+5=25\).', r'Câu lạc bộ Hát có 2 biểu tượng và nửa biểu tượng: \(2\cdot 10+5=25\).')],
  T(r'25 students.', r'25 học sinh.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Choosing a chart', 'Chọn biểu đồ'),
  T(r'Which chart would you use to (a) show the temperature in Hue from 6 h to 18 h; (b) compare boys and girls in the classes of grade 8; (c) show the percentage of students using each means of transport?', r'Em dùng biểu đồ nào để (a) biểu diễn nhiệt độ ở Huế từ 6 giờ đến 18 giờ; (b) so sánh số học sinh nam, nữ các lớp khối 8; (c) biểu diễn tỉ lệ học sinh dùng mỗi loại phương tiện?'),
  ('Time? Two groups? Parts of a whole?', 'Theo thời gian? Hai đối tượng? Các phần của tổng thể?'),
  [T(r'(a) change over time: line graph; (b) two groups: double column chart; (c) parts of a whole: pie chart.', r'(a) thay đổi theo thời gian: biểu đồ đoạn thẳng; (b) hai đối tượng: biểu đồ cột kép; (c) các phần của tổng thể: biểu đồ hình quạt tròn.')],
  T(r'(a) line graph; (b) double column chart; (c) pie chart.', r'(a) đoạn thẳng; (b) cột kép; (c) hình quạt tròn.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('From raw data to a table', 'Từ dãy dữ liệu đến bảng'),
  T(r'Students registered for clubs: R, S, M, M, A, R, S, M, R, A, M, S, R, M, A, S, R, M, A, S, R, M. Make the statistical table.', r'Các bạn đăng kí câu lạc bộ: R, S, M, M, A, R, S, M, R, A, M, S, R, M, A, S, R, M, A, S, R, M. Lập bảng thống kê.'),
  ('Count each letter; check the total.', 'Đếm từng chữ; kiểm tra tổng.'),
  [T(r'R: 6, S: 5, M: 7, A: 4; total \(6+5+7+4=22\) (equal to the number of data values).', r'R: 6, S: 5, M: 7, A: 4; tổng \(6+5+7+4=22\) (bằng số dữ liệu).'), TAB],
  T(r'Robotics 6, Singing 5, Math 7, Art 4.', r'Rô-bốt 6, Hát 5, Toán 7, Vẽ 4.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('From a table to a chart', 'Từ bảng đến biểu đồ'),
  T(r'Draw a column chart for the table of Example 3. Which club has the most members?', r'Vẽ biểu đồ cột cho bảng ở Ví dụ 3. Câu lạc bộ nào đông thành viên nhất?'),
  ('One column for each club.', 'Mỗi câu lạc bộ một cột.'),
  [T(r'Horizontal axis: the clubs; vertical axis: the numbers of students; column heights 6, 5, 7, 4 (see the column chart in 19.2).', r'Trục ngang: các câu lạc bộ; trục đứng: số học sinh; chiều cao các cột 6, 5, 7, 4 (xem biểu đồ cột ở mục 19.2).'),
   T(r'The tallest column is Math (7).', r'Cột cao nhất là Toán (7).')],
  T(r'The Math club has the most members.', r'Câu lạc bộ Toán đông nhất.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Percentages to numbers', 'Từ phần trăm đến số lượng'),
  T(r'The pie chart in 19.2 shows how 400 students get to school. How many students go by each means of transport?', r'Biểu đồ hình quạt tròn ở mục 19.2 cho biết cách 400 học sinh đến trường. Mỗi loại phương tiện có bao nhiêu học sinh?'),
  ('Multiply each percentage by 400.', 'Nhân mỗi tỉ lệ với 400.'),
  [T(r'Walk: \(20\%\cdot 400=80\); bicycle: \(35\%\cdot 400=140\).', r'Đi bộ: \(20\%\cdot 400=80\); xe đạp: \(35\%\cdot 400=140\).'),
   T(r'Bus: \(15\%\cdot 400=60\); motorbike: \(30\%\cdot 400=120\). Check: \(80+140+60+120=400\).', r'Xe buýt: \(15\%\cdot 400=60\); xe máy: \(30\%\cdot 400=120\). Kiểm tra: \(80+140+60+120=400\).')],
  T(r'80, 140, 60 and 120 students.', r'80, 140, 60 và 120 học sinh.'))

_SETS = sp_g8d.BANK(sp_g8d.L19_GROUPS, start=1, seeds=(8191, 8192, 8193))
practice = LEVEL_PRACTICE(sp_g8d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Counting symbols instead of objects.</b> If each symbol stands for 10, three symbols mean 30.', r'<b>Đếm biểu tượng thay vì đối tượng.</b> Nếu mỗi biểu tượng ứng với 10 thì ba biểu tượng là 30.'),
 (r'<b>Pie chart for changes over time.</b> Use a line graph instead.', r'<b>Dùng biểu đồ hình quạt cho sự thay đổi theo thời gian.</b> Hãy dùng biểu đồ đoạn thẳng.'),
 (r'<b>Ignoring the legend.</b> In a double column chart, check which color is which group.', r'<b>Bỏ qua chú giải.</b> Với biểu đồ cột kép, xem màu nào ứng với nhóm nào.'),
 (r'<b>Percentages not adding to 100%.</b> Check the total before drawing a pie chart.', r'<b>Tổng phần trăm khác 100%.</b> Kiểm tra tổng trước khi vẽ biểu đồ hình quạt tròn.')]
summary = [
 (r'A statistical table lists each category with its count; the counts add up to the number of data values.', r'Bảng thống kê ghi mỗi nhóm cùng số lượng; tổng các số lượng bằng số dữ liệu.'),
 (r'Pictogram (symbols), column chart (compare), double column chart (two groups), line graph (time), pie chart (parts of a whole).', r'Biểu đồ tranh (biểu tượng), cột (so sánh), cột kép (hai đối tượng), đoạn thẳng (theo thời gian), hình quạt tròn (các phần của tổng thể).'),
 (r'Number = percentage × total; percentage = number ÷ total × 100%.', r'Số lượng = tỉ lệ · tổng; tỉ lệ = số lượng : tổng · 100%.'),
 (r'Key English: statistical table, pictogram, column chart (bar chart), double column chart, line graph, pie chart, legend.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[bảng thống kê]], [[biểu đồ tranh]], [[biểu đồ cột|biểu đồ cột (lớp 8)]], [[biểu đồ cột kép]], [[biểu đồ đoạn thẳng]], [[biểu đồ hình quạt tròn]], [[chú giải]].')]
checks = [
 (r'I can read the five kinds of charts.', r'Em đọc được năm loại biểu đồ.'),
 (r'I can make a table from raw data and draw a chart from a table.', r'Em lập được bảng từ dãy dữ liệu và vẽ biểu đồ từ bảng.'),
 (r'I can choose a suitable chart and convert percentages to numbers.', r'Em chọn được biểu đồ phù hợp và đổi tỉ lệ phần trăm thành số lượng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Representing Data with Tables and Charts', title_vi='Biểu diễn dữ liệu bằng bảng, biểu đồ', topic=TOPIC,
       folder='data', file='tables-charts', catalog_title_vi='Biểu diễn dữ liệu bằng bảng, biểu đồ',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Statistical tables, pictograms, column, double column, line and pie charts.', level='Basic', minutes=45,
       description_vi='Bài 19 – Bảng thống kê; biểu đồ tranh, cột, cột kép, đoạn thẳng, hình quạt tròn; chọn biểu đồ phù hợp.',
       tags_vi=['biểu đồ', 'bảng thống kê', 'biểu đồ cột kép'],
       prerequisites=['g8-data-01'], tags=['charts', 'tables', 'pie chart'], order=190)
