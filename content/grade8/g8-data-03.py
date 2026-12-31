# -*- coding: utf-8 -*-
"""Nội dung bài g8-data-03 = Toán 8 KNTT, Bài 20: Phân tích số liệu thống kê dựa vào biểu đồ – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 5 – Lesson 20 (tr. 79–81); Mini project "Data for a Better School" (tr. 185–191)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8d
from chart_g8 import CHART8

LID = 'g8-data-03'
CH = 'Dữ liệu và biểu đồ'
TOPIC = ('Data and Charts', CH)
ensure_vocab([
 ('g8-analyze', 'analyze (data)', 'phân tích (số liệu)', CH, 'Analyze the chart to find the month with the highest revenue.', ''),
 ('g8-interpret', 'interpret', 'giải thích, nhận xét', CH, 'Interpret the trend shown by the line graph.', ''),
 ('g8-trend', 'trend', 'xu hướng', CH, 'The trend is increasing from January to June.', ''),
 ('g8-increase', 'increase / decrease', 'tăng / giảm', CH, 'Sales increased by 25%.', ''),
 ('g8-scale', 'scale (of an axis)', 'thang đo (của trục)', CH, 'Check the scale of the vertical axis.', ''),
 ('g8-misleading', 'misleading chart', 'biểu đồ gây hiểu nhầm', CH, 'A vertical axis that does not start at 0 can make a misleading chart.', ''),
])
load_vocab()

REV = [120, 150, 140, 180, 210, 200]
F_LINE = CHART8('line', dict(cats=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'], vals=REV, xlab='Month', ylab='Revenue (million dong)', title='Revenue of a bookshop'),
                dict(cats=['T1', 'T2', 'T3', 'T4', 'T5', 'T6'], vals=REV, xlab='Tháng', ylab='Doanh thu (triệu đồng)', title='Doanh thu của một hiệu sách'),
                cap=('Example 1–2: revenue in the first six months.', 'Ví dụ 1–2: doanh thu sáu tháng đầu năm.'))
A8, B8 = [70, 85, 60, 90], [80, 75, 65, 70]
F_DCOL = CHART8('dbar', dict(cats=['Math', 'English', 'Science', 'History'], v1=A8, v2=B8, names=['Class 8A', 'Class 8B'], xlab='Subject', ylab='Pass rate (%)', title='Pass rates of two classes'),
                dict(cats=['Toán', 'Tiếng Anh', 'KHTN', 'Lịch sử'], v1=A8, v2=B8, names=['Lớp 8A', 'Lớp 8B'], xlab='Môn', ylab='Tỉ lệ đạt (%)', title='Tỉ lệ đạt của hai lớp'),
                cap=('Example 3: comparing two classes.', 'Ví dụ 3: so sánh hai lớp.'))
F_MIS = ('<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center">%s%s</div>' % (
    CHART8('bary', dict(cats=['Jan', 'Feb'], vals=[96, 100], xlab='Month', ylab='Sales', title='Axis starts at 95', ymin=95, ymax=101, step=1),
           dict(cats=['T1', 'T2'], vals=[96, 100], xlab='Tháng', ylab='Doanh số', title='Trục bắt đầu từ 95', ymin=95, ymax=101, step=1), px=260),
    CHART8('bary', dict(cats=['Jan', 'Feb'], vals=[96, 100], xlab='Month', ylab='Sales', title='Axis starts at 0'),
           dict(cats=['T1', 'T2'], vals=[96, 100], xlab='Tháng', ylab='Doanh số', title='Trục bắt đầu từ 0'), px=260)))

# kiểm tra số liệu
assert max(REV) == 210 and REV.index(210) == 4 and (180 - 140) * 100 // 140 == 28 and (210 - 120) * 100 % 120 == 0 and (210 - 120) * 100 // 120 == 75
assert [abs(a - b) for a, b in zip(A8, B8)] == [10, 10, 5, 20]
assert round((100 - 96) * 100 / 96, 1) == 4.2

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 19', 'Bài 19'))
goals = [
 (r'read values from a chart and describe trends (increase, decrease);', r'đọc được số liệu từ biểu đồ và nhận xét [[xu hướng]] ([[tăng|tăng / giảm]], giảm);'),
 (r'compare two groups and compute totals, differences and percentage changes;', r'so sánh hai đối tượng, tính tổng, hiệu, tỉ lệ phần trăm tăng (giảm);'),
 (r'recognize misleading charts and draw conclusions supported by data.', r'nhận ra [[biểu đồ gây hiểu nhầm]] và rút ra kết luận có căn cứ.')]
vocab = [
 (r'<b>analyze</b> – study the data to find information.', r'[[Phân tích|phân tích (số liệu)]] – xem xét số liệu để tìm thông tin.'),
 (r'<b>interpret</b> – explain what the data mean.', r'[[Giải thích, nhận xét]] – nói rõ số liệu cho biết điều gì.'),
 (r'<b>trend</b> – the general direction: increasing, decreasing, steady.', r'[[Xu hướng]] – chiều thay đổi chung: tăng, giảm, ổn định.'),
 (r'<b>increase / decrease</b> – go up / go down.', r'[[Tăng / giảm|tăng / giảm]] – đi lên / đi xuống.'),
 (r'<b>scale</b> – the values marked on an axis.', r'[[Thang đo|thang đo (của trục)]] – các giá trị ghi trên trục.'),
 (r'<b>misleading chart</b> – a chart that gives a wrong impression.', r'[[Biểu đồ gây hiểu nhầm]] – biểu đồ tạo ấn tượng sai lệch.')]
phrases = [
 (r'<b>According to the chart, …</b>', r'Theo biểu đồ, …'),
 (r'<b>The revenue increased from January to May, then decreased slightly.</b>', r'Doanh thu tăng từ tháng 1 đến tháng 5 rồi giảm nhẹ.'),
 (r'<b>The percentage increase is \(\dfrac{\text{new}-\text{old}}{\text{old}}\cdot 100\%\).</b>', r'Tỉ lệ tăng bằng \(\dfrac{\text{mới}-\text{cũ}}{\text{cũ}}\cdot 100\%\).'),
 (r'<b>The vertical axis does not start at zero, so the chart is misleading.</b>', r'Trục đứng không bắt đầu từ 0 nên biểu đồ gây hiểu nhầm.'),
 (r'<b>Based on the data, we suggest that …</b>', r'Dựa vào số liệu, chúng em đề xuất …')]
review = (T(r'<b>Lesson 19.</b> Line graph: change over time; double column chart: two groups; pie chart: parts of a whole.', r'<b>Bài 19.</b> Biểu đồ đoạn thẳng: thay đổi theo thời gian; cột kép: hai đối tượng; hình quạt tròn: các phần của tổng thể.'))

theory = '<h3>20.1 %s</h3>' % TI('Analyzing charts', 'Phân tích biểu đồ')
theory += BOX('blue', ('Steps', 'Các bước'),
  T(r'1. Read the title, the axes and the legend. 2. Read the data. 3. Compare, compute totals, differences and percentages. 4. Describe the trend and draw a conclusion supported by the data.', r'1. Đọc tên biểu đồ, các trục, chú giải. 2. Đọc số liệu. 3. So sánh, tính tổng, hiệu, tỉ lệ phần trăm. 4. Nhận xét xu hướng và rút ra kết luận có căn cứ.'),
  T(r'Percentage change: \(\dfrac{\text{new value}-\text{old value}}{\text{old value}}\cdot 100\%\).', r'Tỉ lệ tăng (giảm): \(\dfrac{\text{giá trị mới}-\text{giá trị cũ}}{\text{giá trị cũ}}\cdot 100\%\).'))
theory += BOX('mint', ('Example data', 'Số liệu mẫu'), F_LINE, F_DCOL)
theory += '<h3>20.2 %s</h3>' % TI('Misleading charts', 'Biểu đồ gây hiểu nhầm')
theory += BOX('yellow', ('Check the scale!', 'Kiểm tra thang đo!'),
  T(r'The same data (96 and 100) look very different when the vertical axis starts at 95 instead of 0. The real increase is only 4, about 4.2%.', r'Cùng số liệu (96 và 100) nhưng trông rất khác khi trục đứng bắt đầu từ 95 thay vì 0. Thực tế chỉ tăng 4, khoảng 4,2%.'),
  F_MIS)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reading a line graph', 'Đọc biểu đồ đoạn thẳng'),
  T(r'Use the line graph of the bookshop. What was the revenue in April? In which month was it the highest?', r'Dùng biểu đồ doanh thu của hiệu sách. Doanh thu tháng 4 là bao nhiêu? Tháng nào cao nhất?'),
  ('Read the points.', 'Đọc các điểm.'),
  [T(r'April: 180 million dong. The highest point is May: 210 million dong.', r'Tháng 4: 180 triệu đồng. Điểm cao nhất ở tháng 5: 210 triệu đồng.')],
  T(r'180 million dong; May.', r'180 triệu đồng; tháng 5.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Describing a trend', 'Nhận xét xu hướng'),
  T(r'Describe the trend of the revenue from January to June and find the percentage increase from January to May.', r'Nhận xét xu hướng doanh thu từ tháng 1 đến tháng 6 và tính tỉ lệ tăng của tháng 5 so với tháng 1.'),
  ('Follow the points from left to right.', 'Đi theo các điểm từ trái sang phải.'),
  [T(r'In general the revenue increased (from 120 to 210), with small drops in March and June.', r'Nhìn chung doanh thu tăng (từ 120 lên 210), có giảm nhẹ ở tháng 3 và tháng 6.'),
   T(r'\(\dfrac{210-120}{120}\cdot 100\%=75\%\).', r'\(\dfrac{210-120}{120}\cdot 100\%=75\%\).')],
  T(r'An increasing trend; May is 75% higher than January.', r'Xu hướng tăng; tháng 5 cao hơn tháng 1 là 75%.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Comparing two groups', 'So sánh hai đối tượng'),
  T(r'Use the double column chart. In which subjects did class 8A do better than 8B? Where is the difference largest?', r'Dùng biểu đồ cột kép. Lớp 8A có tỉ lệ đạt cao hơn 8B ở những môn nào? Chênh lệch lớn nhất ở môn nào?'),
  ('Compare the two columns of each subject.', 'So sánh hai cột của từng môn.'),
  [T(r'8A is higher in English (85 > 75) and History (90 > 70).', r'8A cao hơn ở Tiếng Anh (85 > 75) và Lịch sử (90 > 70).'),
   T(r'Differences: 10, 10, 5, 20; the largest is History (20).', r'Chênh lệch: 10, 10, 5, 20; lớn nhất ở Lịch sử (20).')],
  T(r'English and History; History.', r'Tiếng Anh và Lịch sử; môn Lịch sử.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A misleading chart', 'Biểu đồ gây hiểu nhầm'),
  T(r'An advertisement shows the left chart in 20.2 and says “Sales more than doubled!”. Is that true?', r'Một quảng cáo dùng biểu đồ bên trái ở mục 20.2 và nói “Doanh số tăng hơn gấp đôi!”. Có đúng không?'),
  ('Look at the vertical axis.', 'Xem trục đứng.'),
  [T(r'The axis starts at 95, so the February column only looks much taller.', r'Trục đứng bắt đầu từ 95 nên cột tháng 2 chỉ trông cao hơn nhiều.'),
   T(r'Real change: from 96 to 100, an increase of \(\dfrac{4}{96}\cdot 100\%\approx 4.2\%\).', r'Thực tế: từ 96 lên 100, tăng \(\dfrac{4}{96}\cdot 100\%\approx 4{,}2\%\).')],
  T(r'Not true: sales rose only about 4.2%.', r'Không đúng: doanh số chỉ tăng khoảng 4,2%.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Data for a Better School', 'Dữ liệu vì trường học tốt hơn'),
  T(r'A survey of 200 students: 45% wait more than 10 minutes in line at the canteen at the long break, 30% wait 5–10 minutes, the rest less than 5 minutes. Find the number of students in each group and suggest one improvement.', r'Khảo sát 200 học sinh: 45% xếp hàng ở căng tin hơn 10 phút vào giờ ra chơi, 30% xếp hàng 5–10 phút, còn lại dưới 5 phút. Tính số học sinh mỗi nhóm và đề xuất một cải tiến.'),
  ('Compute, then make a suggestion based on the data.', 'Tính toán rồi đề xuất dựa vào số liệu.'),
  [T(r'More than 10 min: \(45\%\cdot 200=90\); 5–10 min: \(30\%\cdot 200=60\); less than 5 min: \(200-90-60=50\).', r'Hơn 10 phút: \(45\%\cdot 200=90\); 5–10 phút: \(30\%\cdot 200=60\); dưới 5 phút: \(200-90-60=50\).'),
   T(r'Almost half the students wait more than 10 minutes, so the canteen could open a second counter at the long break.', r'Gần một nửa số bạn chờ hơn 10 phút, nên căng tin có thể mở thêm một quầy vào giờ ra chơi.')],
  T(r'90, 60 and 50 students; e.g. open another counter.', r'90, 60 và 50 học sinh; ví dụ: mở thêm quầy.'))

_SETS = sp_g8d.BANK(sp_g8d.L20_GROUPS, start=1, seeds=(8201, 8202, 8203))
practice = LEVEL_PRACTICE(sp_g8d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong base for the percentage.</b> Divide the change by the <i>old</i> value, not the new one.', r'<b>Sai mẫu số khi tính phần trăm.</b> Chia mức thay đổi cho giá trị <i>cũ</i>, không phải giá trị mới.'),
 (r'<b>Judging by column heights only.</b> Check where the vertical axis starts.', r'<b>Chỉ nhìn chiều cao cột.</b> Kiểm tra trục đứng bắt đầu từ đâu.'),
 (r'<b>Mixing up the two series.</b> Read the legend of a double column chart.', r'<b>Nhầm hai dãy số liệu.</b> Đọc chú giải của biểu đồ cột kép.'),
 (r'<b>Conclusions not supported by the data.</b> A chart about one class does not describe the whole school.', r'<b>Kết luận không có căn cứ.</b> Biểu đồ của một lớp không mô tả được cả trường.')]
summary = [
 (r'Read title, axes, legend → read data → compare and compute → describe the trend → conclude.', r'Đọc tên, trục, chú giải → đọc số liệu → so sánh, tính toán → nhận xét xu hướng → kết luận.'),
 (r'Percentage change \(=\dfrac{\text{new}-\text{old}}{\text{old}}\cdot 100\%\).', r'Tỉ lệ tăng (giảm) \(=\dfrac{\text{mới}-\text{cũ}}{\text{cũ}}\cdot 100\%\).'),
 (r'A vertical axis that does not start at 0 can make a chart misleading.', r'Trục đứng không bắt đầu từ 0 có thể làm biểu đồ gây hiểu nhầm.'),
 (r'Key English: analyze, interpret, trend, increase / decrease, scale, misleading chart.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[phân tích|phân tích (số liệu)]], [[giải thích, nhận xét]], [[xu hướng]], [[tăng / giảm]], [[thang đo|thang đo (của trục)]], [[biểu đồ gây hiểu nhầm]].')]
checks = [
 (r'I can read values and describe trends from charts.', r'Em đọc được số liệu và nhận xét xu hướng từ biểu đồ.'),
 (r'I can compute totals, differences and percentage changes.', r'Em tính được tổng, hiệu, tỉ lệ tăng (giảm).'),
 (r'I can spot a misleading chart.', r'Em nhận ra được biểu đồ gây hiểu nhầm.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Analyzing Statistical Data Based on Charts', title_vi='Phân tích số liệu thống kê dựa vào biểu đồ', topic=TOPIC,
       folder='data', file='analyzing-charts', catalog_title_vi='Phân tích số liệu thống kê dựa vào biểu đồ',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Reading charts, trends, percentage changes and misleading charts.', level='Basic', minutes=45,
       description_vi='Bài 20 – Đọc và phân tích biểu đồ: xu hướng, so sánh, tỉ lệ tăng giảm; biểu đồ gây hiểu nhầm.',
       tags_vi=['phân tích biểu đồ', 'xu hướng', 'tỉ lệ phần trăm'],
       prerequisites=['g8-data-02'], tags=['analyze charts', 'trend', 'misleading chart'], order=200)
