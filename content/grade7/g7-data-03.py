# -*- coding: utf-8 -*-
"""Nội dung bài g7-data-03 = Toán 7 KNTT, Bài 19: Biểu đồ đoạn thẳng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 5 – Lesson 19 (tr. 68–71). Biểu đồ tĩnh hai bản nhãn (chart_g8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c
from chart_g8 import CHART8
from fig_g7 import TBL

LID = 'g7-data-03'
CH = 'Thu thập và biểu diễn dữ liệu'
TOPIC = ('Collecting and Representing Data', CH)
ensure_vocab([
 ('g7-point-data', 'data point', 'điểm dữ liệu (trên biểu đồ)', CH, 'Each data point shows the temperature at one time.', ''),
])
load_vocab()

# Ví dụ 1–3: nhiệt độ Hà Nội (TLTA Worked Example)
HRS = ['8:00', '10:00', '12:00', '14:00', '16:00']; HRV = ['8 giờ', '10 giờ', '12 giờ', '14 giờ', '16 giờ']; TMP = [25, 28, 32, 33, 30]
F_T = CHART8('line', dict(cats=HRS, vals=TMP, xlab='Time', ylab='Temperature (°C)', title='Temperature in Ha Noi on one day'),
             dict(cats=HRV, vals=TMP, xlab='Thời điểm', ylab='Nhiệt độ (°C)', title='Nhiệt độ ở Hà Nội trong một ngày'), cap=('Examples 1–3.', 'Ví dụ 1–3.'))
assert max(TMP) == 33 and min(TMP) == 25 and TMP[2] == 32 and TMP[3] - TMP[0] == 8 and TMP[3] - TMP[4] == 3
# Ví dụ 4: sách đọc theo tháng
BK = [12, 15, 10, 18, 20]
T_BK = TBL([('Month', 'Tháng')] + [('Jan', 'T1'), ('Feb', 'T2'), ('Mar', 'T3'), ('Apr', 'T4'), ('May', 'T5')], [[('Books read', 'Số sách đã đọc')] + BK])
F_BK = CHART8('line', dict(cats=['Jan', 'Feb', 'Mar', 'Apr', 'May'], vals=BK, xlab='Month', ylab='Books', title='Books read by class 7C'),
              dict(cats=['T1', 'T2', 'T3', 'T4', 'T5'], vals=BK, xlab='Tháng', ylab='Số sách', title='Số sách lớp 7C đã đọc'), cap=('Example 4: the finished line graph.', 'Ví dụ 4: biểu đồ hoàn chỉnh.'))
D_BK = [BK[i + 1] - BK[i] for i in range(4)]
assert D_BK == [3, -5, 8, 2] and max(D_BK) == 8 and sum(BK) == 75
# Ví dụ 5: hai cửa hàng – đọc dữ liệu, so sánh tăng
SA = [200, 250, 300, 280, 350]; SAL = SA[-1] - SA[0]
F_SA = CHART8('line', dict(cats=['Jan', 'Feb', 'Mar', 'Apr', 'May'], vals=SA, xlab='Month', ylab='Toy cars sold', title='Toy cars sold by a shop'),
              dict(cats=['T1', 'T2', 'T3', 'T4', 'T5'], vals=SA, xlab='Tháng', ylab='Số ô tô đồ chơi', title='Số ô tô đồ chơi cửa hàng bán được'), cap=('Example 5.', 'Ví dụ 5.'))
assert SAL == 150 and SA.index(max(SA)) == 4 and [SA[i + 1] - SA[i] for i in range(4)] == [50, 50, -20, 70]

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 18', 'Bài 18'))
goals = [
 (r'read the values of a line graph from the horizontal and vertical axes;', r'đọc được giá trị trên [[biểu đồ đoạn thẳng]] nhờ [[trục ngang]] và [[trục đứng]];'),
 (r'find the highest and lowest values and the amount of increase or decrease;', r'tìm được giá trị lớn nhất, nhỏ nhất và mức [[tăng|tăng / giảm]], [[giảm|tăng / giảm]];'),
 (r'describe the trend of the data and draw a line graph from a table.', r'mô tả được [[xu hướng]] của dữ liệu và vẽ được biểu đồ đoạn thẳng từ bảng số liệu.')]
vocab = [
 (r'<b>line graph</b> – data points joined by line segments.', r'[[Biểu đồ đoạn thẳng]] – các [[điểm dữ liệu|điểm dữ liệu (trên biểu đồ)]] nối bằng các đoạn thẳng.'),
 (r'<b>horizontal axis</b> (time), <b>vertical axis</b> (values).', r'[[Trục ngang]] (thời gian), [[trục đứng]] (giá trị).'),
 (r'<b>trend</b>, <b>increase</b>, <b>decrease</b>.', r'[[Xu hướng]], [[tăng / giảm]].')]
phrases = [
 (r'<b>At 12:00 the temperature was 32 °C.</b>', r'Lúc 12 giờ nhiệt độ là 32 °C.'),
 (r'<b>The temperature increased from 8:00 to 14:00 and then decreased.</b>', r'Nhiệt độ tăng từ 8 giờ đến 14 giờ rồi giảm.'),
 (r'<b>The largest increase was between March and April.</b>', r'Mức tăng lớn nhất là từ tháng 3 đến tháng 4.')]
review = T(r'<b>Grade 6.</b> Bar charts: reading values on the vertical axis.', r'<b>Lớp 6.</b> Biểu đồ cột: đọc giá trị trên trục đứng.')

theory = '<h3>19.1 %s</h3>' % TI('What is a line graph?', 'Biểu đồ đoạn thẳng')
theory += BOX('blue', ('Line graph', 'Biểu đồ đoạn thẳng'),
  T(r'A <b>line graph</b> shows how a quantity changes over time. The <b>horizontal axis</b> shows the times (in order); the <b>vertical axis</b> shows the values. Each value is a <b>data point</b>; consecutive points are joined by line segments.',
    r'<b>Biểu đồ đoạn thẳng</b> biểu diễn sự thay đổi của một đại lượng theo thời gian. <b>Trục ngang</b> ghi các thời điểm (theo thứ tự); <b>trục đứng</b> ghi giá trị. Mỗi giá trị là một <b>điểm</b>; hai điểm liên tiếp được nối bằng một đoạn thẳng.'),
  T(r'A segment going up shows an <b>increase</b>; going down shows a <b>decrease</b>; a horizontal segment shows no change. The overall direction of the line is the <b>trend</b>.',
    r'Đoạn thẳng đi lên cho biết giá trị <b>tăng</b>; đi xuống cho biết <b>giảm</b>; nằm ngang cho biết không đổi. Hướng chung của đường gấp khúc là <b>xu hướng</b> của dữ liệu.'))
theory += F_T
theory += '<h3>19.2 %s</h3>' % TI('Drawing a line graph', 'Vẽ biểu đồ đoạn thẳng')
theory += BOX('mint', ('Steps', 'Các bước'),
  T(r'(1) Draw the two axes; write the times on the horizontal axis in order and choose a suitable scale on the vertical axis. (2) Plot one point for each time. (3) Join consecutive points by line segments. (4) Write the title and the names (units) of the axes.',
    r'(1) Vẽ hai trục; ghi các thời điểm trên trục ngang theo thứ tự, chọn đơn vị thích hợp trên trục đứng. (2) Đánh dấu điểm ứng với mỗi thời điểm. (3) Nối các điểm liên tiếp bằng đoạn thẳng. (4) Ghi tên biểu đồ, tên (đơn vị) các trục.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reading values', 'Đọc giá trị'),
  T(r'Use the line graph “Temperature in Ha Noi on one day”. What was the temperature at 12:00? At what time was it 28 °C?', r'Dùng biểu đồ “Nhiệt độ ở Hà Nội trong một ngày”. Lúc 12 giờ nhiệt độ là bao nhiêu? Lúc mấy giờ nhiệt độ là 28 °C?'),
  ('Go up from the time, then across to the vertical axis.', 'Từ thời điểm đi lên tới điểm rồi dóng sang trục đứng.'),
  [T(r'At 12:00 the point is at 32, so 32 °C. The value 28 °C is at 10:00.', r'Lúc 12 giờ điểm ở mức 32, nên 32 °C. Giá trị 28 °C ứng với 10 giờ.')],
  T(r'32 °C; 10:00.', r'32 °C; 10 giờ.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Highest and lowest', 'Cao nhất, thấp nhất'),
  T(r'When was the temperature highest and lowest? Find the difference.', r'Khi nào nhiệt độ cao nhất, thấp nhất? Tính chênh lệch.'),
  ('Highest and lowest points.', 'Điểm cao nhất và thấp nhất.'),
  [T(r'Highest: 33 °C at 14:00; lowest: 25 °C at 8:00. Difference: \(33-25=8\) °C.', r'Cao nhất: 33 °C lúc 14 giờ; thấp nhất: 25 °C lúc 8 giờ. Chênh lệch: \(33-25=8\) °C.')],
  T(r'14:00 and 8:00; 8 °C.', r'14 giờ và 8 giờ; 8 °C.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Describing the trend', 'Mô tả xu hướng'),
  T(r'Describe how the temperature changed during the day.', r'Mô tả sự thay đổi nhiệt độ trong ngày.'),
  ('Follow the line from left to right.', 'Đi theo đường gấp khúc từ trái sang phải.'),
  [T(r'From 8:00 to 14:00 the line goes up: the temperature increased by \(33-25=8\) °C. From 14:00 to 16:00 it goes down: it decreased by \(33-30=3\) °C.', r'Từ 8 giờ đến 14 giờ đường đi lên: nhiệt độ tăng \(33-25=8\) °C. Từ 14 giờ đến 16 giờ đường đi xuống: nhiệt độ giảm \(33-30=3\) °C.')],
  T(r'It increased, then decreased.', r'Tăng rồi giảm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('From a table to a line graph', 'Từ bảng đến biểu đồ'),
  T(r'The table shows the number of books class 7C read each month. Draw a line graph and find the largest increase between two consecutive months.', r'Bảng cho biết số sách lớp 7C đọc mỗi tháng. Vẽ biểu đồ đoạn thẳng và tìm mức tăng lớn nhất giữa hai tháng liên tiếp.') + T_BK,
  ('Follow the four steps; then compute the changes.', 'Làm theo bốn bước; rồi tính các mức thay đổi.'),
  [T(r'Horizontal axis: months Jan–May; vertical axis: 0 to 20 books. Plot \((\text{Jan},12)\), \((\text{Feb},15)\), … and join them.', r'Trục ngang: tháng 1 đến tháng 5; trục đứng: 0 đến 20 cuốn. Đánh dấu các điểm (T1; 12), (T2; 15), … rồi nối lại.') + F_BK,
   T(r'Changes: \(+3,\ -5,\ +8,\ +2\). The largest increase is 8 books, from March to April.', r'Các mức thay đổi: \(+3;\ -5;\ +8;\ +2\). Tăng nhiều nhất là 8 cuốn, từ tháng 3 đến tháng 4.')],
  T(r'From March to April (+8).', r'Từ tháng 3 đến tháng 4 (tăng 8 cuốn).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Sales of a toy shop', 'Doanh số cửa hàng đồ chơi'),
  T(r'The line graph shows the toy cars a shop sold. In which month did sales go down? How many more toy cars were sold in May than in January?', r'Biểu đồ cho biết số ô tô đồ chơi một cửa hàng bán được. Tháng nào số bán giảm? Tháng 5 bán nhiều hơn tháng 1 bao nhiêu chiếc?') + F_SA,
  ('Look for a segment going down.', 'Tìm đoạn thẳng đi xuống.'),
  [T(r'Only from March (300) to April (280) does the line go down: sales decreased by 20.', r'Chỉ từ tháng 3 (300) đến tháng 4 (280) đường đi xuống: giảm 20 chiếc.'),
   T(r'May – January: \(350-200=150\) toy cars. Overall the trend is increasing.', r'Tháng 5 so với tháng 1: \(350-200=150\) chiếc. Nhìn chung số bán có xu hướng tăng.')],
  T(r'April; 150 more.', r'Tháng 4; nhiều hơn 150 chiếc.'))

_SETS = sp_g7c.BANK(sp_g7c.L19_GROUPS, start=1, seeds=(7191, 7192, 7193))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Reading the wrong axis:</b> times are on the horizontal axis, values on the vertical axis.', r'<b>Đọc nhầm trục:</b> thời điểm ở trục ngang, giá trị ở trục đứng.'),
 (r'<b>Writing the times out of order</b> on the horizontal axis.', r'<b>Ghi các thời điểm không theo thứ tự</b> trên trục ngang.'),
 (r'<b>Confusing “increase by” with “increase to”:</b> from 25 to 33 °C is an increase <i>by</i> 8 °C, <i>to</i> 33 °C.', r'<b>Nhầm “tăng thêm” với “tăng lên đến”:</b> từ 25 lên 33 °C là tăng <i>thêm</i> 8 °C, tăng <i>lên đến</i> 33 °C.')]
summary = [
 (r'Line graph: time on the horizontal axis, values on the vertical axis, points joined by segments.', r'Biểu đồ đoạn thẳng: thời gian ở trục ngang, giá trị ở trục đứng, các điểm nối bằng đoạn thẳng.'),
 (r'Up = increase, down = decrease; change = later value − earlier value.', r'Đi lên = tăng, đi xuống = giảm; mức thay đổi = giá trị sau − giá trị trước.'),
 (r'Use line graphs to show changes over time.', r'Dùng biểu đồ đoạn thẳng để biểu diễn sự thay đổi theo thời gian.'),
 (r'Key English: line graph, horizontal axis, vertical axis, trend, increase, decrease.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biểu đồ đoạn thẳng]], [[trục ngang]], [[trục đứng]], [[xu hướng]], [[tăng / giảm]].')]
checks = [
 (r'I can read values on a line graph.', r'Em đọc được giá trị trên biểu đồ đoạn thẳng.'),
 (r'I can find the highest, the lowest value and the changes.', r'Em tìm được giá trị lớn nhất, nhỏ nhất và các mức thay đổi.'),
 (r'I can describe the trend and draw a line graph from a table.', r'Em mô tả được xu hướng và vẽ được biểu đồ đoạn thẳng từ bảng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Line Graphs', title_vi='Biểu đồ đoạn thẳng', topic=TOPIC,
       folder='data', file='line-graphs', catalog_title_vi='Biểu đồ đoạn thẳng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Reading line graphs; highest and lowest values; increase, decrease and trend; drawing from a table.', level='Basic', minutes=45,
       description_vi='Bài 19 – Đọc biểu đồ đoạn thẳng; giá trị lớn nhất, nhỏ nhất; tăng, giảm, xu hướng; vẽ biểu đồ từ bảng.',
       tags_vi=['biểu đồ đoạn thẳng', 'xu hướng'],
       prerequisites=['g7-data-02'], tags=['line graph', 'trend'], order=190)
