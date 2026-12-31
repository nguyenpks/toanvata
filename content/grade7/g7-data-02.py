# -*- coding: utf-8 -*-
"""Nội dung bài g7-data-02 = Toán 7 KNTT, Bài 18: Biểu đồ hình quạt tròn – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 5 – Lesson 18 (tr. 65–67). Biểu đồ tĩnh hai bản nhãn (chart_g8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c
from chart_g8 import CHART8
from fig_g7 import TBL

LID = 'g7-data-02'
CH = 'Thu thập và biểu diễn dữ liệu'
TOPIC = ('Collecting and Representing Data', CH)
ensure_vocab([
 ('g7-percentage', 'percentage', 'tỉ lệ phần trăm', CH, '20% of the students ride a bicycle to school.', '\\(\\%\\)'),
 ('g7-represent-data', 'represent (data)', 'biểu diễn dữ liệu', CH, 'We represent the data in a pie chart.', ''),
 ('g7-whole', 'the whole', 'tổng thể (cả hình tròn)', CH, 'The whole circle represents 100% of the data.', ''),
])
load_vocab()

# Ví dụ 1–2: 200 học sinh, xe đạp 20% (TLTA Worked Example)
TR = [(('Bus', 'Xe buýt'), 40), (('Walk', 'Đi bộ'), 25), (('Bicycle', 'Xe đạp'), 20), (('Car', 'Ô tô'), 15)]
F_TR = CHART8('pie', dict(cats=[c[0] for c, _ in TR], pcts=[p for _, p in TR], title='How 200 students travel to school'),
              dict(cats=[c[1] for c, _ in TR], pcts=[p for _, p in TR], title='Phương tiện đến trường của 200 học sinh'),
              cap=('Examples 1–2.', 'Ví dụ 1–2.'))
N1 = 200; CNT1 = [N1 * p // 100 for _, p in TR]
assert sum(p for _, p in TR) == 100 and CNT1 == [80, 50, 40, 30] and sum(CNT1) == N1
# Ví dụ 3: thư viện 400 cuốn
LIB = [(('Stories', 'Truyện'), 180), (('Science', 'Khoa học'), 120), (('History', 'Lịch sử'), 60), (('Dictionaries', 'Từ điển'), 40)]
N3 = sum(c for _, c in LIB); P3 = [c * 100 // N3 for _, c in LIB]
assert N3 == 400 and all(c * 100 % N3 == 0 for _, c in LIB) and P3 == [45, 30, 15, 10] and sum(P3) == 100
T_LIB = TBL([('Kind of book', 'Loại sách')] + [c for c, _ in LIB] + [('Total', 'Tổng')], [[('Number of books', 'Số cuốn')] + [c for _, c in LIB] + [N3], [('Percentage', 'Tỉ lệ')] + ['%d%%' % p for p in P3] + ['100%']])
F_LIB = CHART8('pie', dict(cats=[c[0] for c, _ in LIB], pcts=P3, title='Books in the school library'), dict(cats=[c[1] for c, _ in LIB], pcts=P3, title='Sách trong thư viện trường'),
               cap=('Example 3: the pie chart made from the table.', 'Ví dụ 3: biểu đồ lập từ bảng.'))
# Ví dụ 4: tổng 115%
AL = [40, 30, 25, 20]; assert sum(AL) == 115
# Ví dụ 5: chi tiêu gia đình 15 triệu
SP = [(('Food', 'Ăn uống'), 40), (('Rent', 'Tiền nhà'), 25), (('Education', 'Học tập'), 15), (('Savings', 'Tiết kiệm'), 12), (('Other', 'Khác'), 8)]
F_SP = CHART8('pie', dict(cats=[c[0] for c, _ in SP], pcts=[p for _, p in SP], title='Monthly spending of a family'), dict(cats=[c[1] for c, _ in SP], pcts=[p for _, p in SP], title='Chi tiêu hằng tháng của một gia đình'),
              cap=('Example 5.', 'Ví dụ 5.'))
assert sum(p for _, p in SP) == 100 and 15 * 40 / 100 == 6 and 15 * (40 - 25) / 100 == 2.25

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 17', 'Bài 17'))
goals = [
 (r'read a pie chart: the whole circle is 100% and each sector shows the percentage of a part;', r'đọc được [[biểu đồ hình quạt tròn]]: cả hình tròn là 100%, mỗi [[hình quạt tròn]] biểu diễn [[tỉ lệ phần trăm]] của một phần;'),
 (r'compute the number in each part from the percentages and the total;', r'tính được số lượng mỗi phần từ tỉ lệ phần trăm và tổng số;'),
 (r'turn a statistical table into percentages and check that a pie chart is correct.', r'chuyển [[bảng thống kê]] sang tỉ lệ phần trăm và kiểm tra một biểu đồ hình quạt tròn có đúng không.')]
vocab = [
 (r'<b>pie chart</b> – a circle divided into <b>sectors</b>.', r'[[Biểu đồ hình quạt tròn]] – hình tròn chia thành các [[hình quạt tròn]].'),
 (r'<b>percentage</b> (%), <b>the whole</b> = 100%.', r'[[Tỉ lệ phần trăm]] (%), [[cả hình tròn|tổng thể (cả hình tròn)]] = 100%.'),
 (r'<b>statistical table</b>, <b>represent</b> data.', r'[[Bảng thống kê]], [[biểu diễn dữ liệu]].')]
phrases = [
 (r'<b>The sector “Bicycle” represents 20% of the students.</b>', r'Hình quạt “Xe đạp” biểu diễn 20% số học sinh.'),
 (r'<b>The percentages must add up to 100%.</b>', r'Tổng các tỉ lệ phần trăm phải bằng 100%.'),
 (r'<b>20% of 200 is 40.</b>', r'20% của 200 là 40.')]
review = T(r'<b>Grade 6.</b> \(p\%\) of \(N\) is \(N\cdot\dfrac{p}{100}\); the percentage of \(a\) in \(N\) is \(\dfrac{a}{N}\cdot 100\%\).', r'<b>Lớp 6.</b> \(p\%\) của \(N\) là \(N\cdot\dfrac{p}{100}\); tỉ số phần trăm của \(a\) và \(N\) là \(\dfrac{a}{N}\cdot 100\%\).')

theory = '<h3>18.1 %s</h3>' % TI('Reading a pie chart', 'Đọc biểu đồ hình quạt tròn')
theory += BOX('blue', ('Pie chart', 'Biểu đồ hình quạt tròn'),
  T(r'A <b>pie chart</b> shows how a whole is divided into parts. The whole circle represents the whole data (100%); each <b>sector</b> represents one part, and its size is proportional to the percentage of that part.',
    r'<b>Biểu đồ hình quạt tròn</b> cho biết tổng thể được chia thành các phần như thế nào. Cả hình tròn biểu diễn toàn bộ dữ liệu (100%); mỗi <b>hình quạt</b> biểu diễn một phần, độ lớn hình quạt tỉ lệ với tỉ lệ phần trăm của phần đó.'),
  T(r'Half of the circle is 50%, a quarter is 25%. The percentages of all sectors add up to 100%.', r'Nửa hình tròn ứng với 50%, một phần tư hình tròn ứng với 25%. Tổng tỉ lệ phần trăm của các hình quạt bằng 100%.'))
theory += '<h3>18.2 %s</h3>' % TI('Numbers and percentages', 'Số lượng và tỉ lệ phần trăm')
theory += BOX('mint', ('Two formulas', 'Hai công thức'),
  T(r'Number in a part \(=N\cdot\dfrac{p}{100}\), where \(N\) is the total and \(p\%\) is the percentage of the part.', r'Số lượng một phần \(=N\cdot\dfrac{p}{100}\), với \(N\) là tổng số, \(p\%\) là tỉ lệ phần trăm của phần đó.'),
  T(r'Percentage of a part \(=\dfrac{a}{N}\cdot 100\%\), where \(a\) is the number in the part and \(N\) is the total.', r'Tỉ lệ phần trăm của một phần \(=\dfrac{a}{N}\cdot 100\%\), với \(a\) là số lượng phần đó, \(N\) là tổng số.'),
  T(r'A pie chart shows percentages, not numbers: to find the numbers we must know the total.', r'Biểu đồ hình quạt tròn cho biết tỉ lệ phần trăm, không cho biết số lượng: muốn tính số lượng phải biết tổng số.'))
theory += F_TR

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Reading the chart', 'Đọc biểu đồ'),
  T(r'Look at the pie chart above. Which way of travelling is the most popular? What percentage of the students walk?', r'Quan sát biểu đồ ở trên. Phương tiện nào được nhiều bạn dùng nhất? Bao nhiêu phần trăm số học sinh đi bộ?'),
  ('Find the largest sector.', 'Tìm hình quạt lớn nhất.'),
  [T(r'The largest sector is “Bus” (40%). The sector “Walk” shows 25%, i.e. a quarter of the circle.', r'Hình quạt lớn nhất là “Xe buýt” (40%). Hình quạt “Đi bộ” ghi 25%, tức là một phần tư hình tròn.')],
  T(r'Bus; 25%.', r'Xe buýt; 25%.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('From percentages to numbers', 'Từ tỉ lệ ra số lượng'),
  T(r'The chart describes 200 students. How many students use each way of travelling?', r'Biểu đồ mô tả 200 học sinh. Có bao nhiêu bạn dùng mỗi loại phương tiện?'),
  ('Number = 200 · p/100.', 'Số lượng = 200 · p/100.'),
  [T(r'Bicycle: \(200\cdot\dfrac{20}{100}=40\); bus: \(200\cdot\dfrac{40}{100}=80\); walk: \(50\); car: \(30\).', r'Xe đạp: \(200\cdot\dfrac{20}{100}=40\); xe buýt: \(200\cdot\dfrac{40}{100}=80\); đi bộ: \(50\); ô tô: \(30\).'),
   T(r'Check: \(80+50+40+30=200\).', r'Kiểm tra: \(80+50+40+30=200\).')],
  T(r'80 bus, 50 walk, 40 bicycle, 30 car.', r'80 xe buýt, 50 đi bộ, 40 xe đạp, 30 ô tô.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('From a table to a pie chart', 'Từ bảng thống kê đến biểu đồ'),
  T(r'A school library has 400 books. Complete the percentage row and describe the pie chart.', r'Thư viện trường có 400 cuốn sách. Hoàn thành dòng tỉ lệ và mô tả biểu đồ hình quạt tròn.') + T_LIB,
  ('Percentage = number/400 · 100%.', 'Tỉ lệ = số cuốn : 400 · 100%.'),
  [T(r'Stories: \(\dfrac{180}{400}\cdot 100\%=45\%\); science: \(30\%\); history: \(15\%\); dictionaries: \(10\%\). Total \(100\%\).', r'Truyện: \(\dfrac{180}{400}\cdot 100\%=45\%\); khoa học: \(30\%\); lịch sử: \(15\%\); từ điển: \(10\%\). Tổng \(100\%\).'),
   T(r'Stories take almost half of the circle; dictionaries take the smallest sector.', r'Truyện chiếm gần nửa hình tròn; từ điển là hình quạt nhỏ nhất.') + F_LIB],
  T(r'45%, 30%, 15%, 10%.', r'45%, 30%, 15%, 10%.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Spot the error', 'Tìm lỗi sai'),
  T(r'Nam surveyed his classmates’ favorite drinks and drew a pie chart: milk tea 40%, juice 30%, water 25%, milk 20%. Is the chart correct?', r'Bạn Nam khảo sát đồ uống yêu thích của các bạn và vẽ biểu đồ hình quạt tròn: trà sữa 40%, nước ép 30%, nước lọc 25%, sữa 20%. Biểu đồ có đúng không?'),
  ('Add the percentages.', 'Cộng các tỉ lệ.'),
  [T(r'\(40+30+25+20=115\ne 100\). The parts of a whole must add up to 100%, so at least one percentage is wrong.', r'\(40+30+25+20=115\ne 100\). Các phần của tổng thể phải có tổng 100%, nên có ít nhất một tỉ lệ sai.')],
  T(r'Not correct (115%).', r'Không đúng (115%).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Family spending', 'Chi tiêu gia đình'),
  T(r'A family spends 15 million VND a month as in the pie chart. How much do they spend on food? How much more on food than on rent?', r'Một gia đình chi tiêu 15 triệu đồng mỗi tháng như biểu đồ. Gia đình chi bao nhiêu cho ăn uống? Chi cho ăn uống nhiều hơn tiền nhà bao nhiêu?') + F_SP,
  ('Food 40%, rent 25%.', 'Ăn uống 40%, tiền nhà 25%.'),
  [T(r'Food: \(15\cdot\dfrac{40}{100}=6\) (million VND).', r'Ăn uống: \(15\cdot\dfrac{40}{100}=6\) (triệu đồng).'),
   T(r'Difference: \(15\cdot\dfrac{40-25}{100}=2.25\) (million VND).', r'Chênh lệch: \(15\cdot\dfrac{40-25}{100}=2{,}25\) (triệu đồng).')],
  T(r'6 million VND; 2.25 million VND more.', r'6 triệu đồng; nhiều hơn 2,25 triệu đồng.'))

_SETS = sp_g7c.BANK(sp_g7c.L18_GROUPS, start=1, seeds=(7181, 7182, 7183))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Reading a percentage as a number:</b> 20% of 200 students is 40 students, not 20.', r'<b>Nhầm tỉ lệ với số lượng:</b> 20% của 200 học sinh là 40 học sinh, không phải 20.'),
 (r'<b>Percentages that do not add up to 100%</b> mean the chart is wrong.', r'<b>Tổng tỉ lệ khác 100%</b> thì biểu đồ sai.'),
 (r'<b>Using a pie chart for changes over time</b> – use a line graph instead (Lesson 19).', r'<b>Dùng biểu đồ hình quạt tròn để biểu diễn sự thay đổi theo thời gian</b> – nên dùng biểu đồ đoạn thẳng (Bài 19).')]
summary = [
 (r'Whole circle = 100%; each sector = the percentage of one part.', r'Cả hình tròn = 100%; mỗi hình quạt = tỉ lệ phần trăm của một phần.'),
 (r'Number = total · p/100; percentage = number/total · 100%.', r'Số lượng = tổng · p/100; tỉ lệ = số lượng/tổng · 100%.'),
 (r'Check: the percentages add up to 100%, the numbers add up to the total.', r'Kiểm tra: tổng các tỉ lệ bằng 100%, tổng các số lượng bằng tổng số.'),
 (r'Key English: pie chart, sector, percentage, statistical table, represent.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biểu đồ hình quạt tròn]], [[hình quạt tròn]], [[tỉ lệ phần trăm]], [[bảng thống kê]], [[biểu diễn dữ liệu]].')]
checks = [
 (r'I can read the percentages in a pie chart.', r'Em đọc được tỉ lệ phần trăm trên biểu đồ hình quạt tròn.'),
 (r'I can compute the number in each part from the total.', r'Em tính được số lượng mỗi phần khi biết tổng số.'),
 (r'I can turn a table into percentages and check a pie chart.', r'Em chuyển được bảng thống kê sang tỉ lệ phần trăm và kiểm tra được biểu đồ.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Pie Charts', title_vi='Biểu đồ hình quạt tròn', topic=TOPIC,
       folder='data', file='pie-charts', catalog_title_vi='Biểu đồ hình quạt tròn',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Reading pie charts; numbers and percentages; from a statistical table to a pie chart.', level='Basic', minutes=45,
       description_vi='Bài 18 – Đọc biểu đồ hình quạt tròn; tính số lượng từ tỉ lệ phần trăm; lập tỉ lệ từ bảng thống kê.',
       tags_vi=['biểu đồ hình quạt tròn', 'tỉ lệ phần trăm'],
       prerequisites=['g7-data-01'], tags=['pie chart', 'percentage'], order=180)
