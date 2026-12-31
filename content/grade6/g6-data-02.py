# -*- coding: utf-8 -*-
"""Nội dung bài g6-data-02 = Toán 6 KNTT, Bài 39: Bảng thống kê và biểu đồ tranh – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 9 – Lesson 39."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6h
from fig_g7 import TBL
from chart_g8 import CHART8

LID = 'g6-data-02'
CH = 'Dữ liệu và xác suất thực nghiệm'
TOPIC = ('Data and experimental probability', CH)
ensure_vocab([
 ('g6-represent-data', 'represent', 'biểu diễn', CH, 'One star represents five votes.', ''),
])
load_vocab()
assert 5 + 4 + 2 + 1 == 12 and 3 * 2 + 4 + 8 + 2 == 20

T_FRUIT = TBL([('Fruit', 'Loại quả'), ('Number of students', 'Số học sinh')], [[('Apple', 'Táo'), 5], [('Banana', 'Chuối'), 4], [('Orange', 'Cam'), 2], [('Mango', 'Xoài'), 1]],
  cap=('Statistical table: favorite fruits of 12 students', 'Bảng thống kê: loại quả yêu thích của 12 bạn'))
F_BOOK = CHART8('pict', dict(cats=['An', 'Binh', 'Chi', 'Dung'], vals=[6, 4, 8, 2], unit=2, key='= 2 books', title='Books read by four students'),
  dict(cats=['An', 'Binh', 'Chi', 'Dung'], vals=[6, 4, 8, 2], unit=2, key='= 2 quyển sách', title='Số sách bốn bạn đã đọc'),
  cap=('Each symbol represents 2 books.', 'Mỗi biểu tượng ứng với 2 quyển sách.'), px=380)
F_TREE = CHART8('pict', dict(cats=['6A', '6B', '6C', '6D'], vals=[25, 15, 30, 20], unit=10, key='= 10 trees', title='Trees planted by four classes'),
  dict(cats=['6A', '6B', '6C', '6D'], vals=[25, 15, 30, 20], unit=10, key='= 10 cây', title='Số cây bốn lớp đã trồng'),
  cap=('One symbol = 10 trees; half a symbol = 5 trees.', 'Mỗi biểu tượng = 10 cây; nửa biểu tượng = 5 cây.'), px=380)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Data and data collection (Lesson 38)', 'Dữ liệu và thu thập dữ liệu (Bài 38)'))
goals = [
 (r'organise data in a statistical table;', r'sắp xếp dữ liệu vào [[bảng thống kê]];'),
 (r'read and draw a pictogram using a key;', r'đọc và vẽ [[biểu đồ tranh]] có [[chú giải]];'),
 (r'answer questions from a table or a pictogram.', r'trả lời câu hỏi dựa vào bảng thống kê, biểu đồ tranh.')]
vocab = [
 (r'<b>statistical table</b>, <b>row</b>, <b>column</b>, <b>frequency</b>.', r'[[Bảng thống kê]], hàng, cột, [[tần số]] (số lần xuất hiện).'),
 (r'<b>pictogram</b>, <b>symbol</b>, <b>key</b>, <b>represent</b>.', r'[[Biểu đồ tranh]], [[biểu tượng]], [[chú giải]], [[biểu diễn]].')]
phrases = [
 (r'<b>According to the pictogram, …</b>', r'Theo biểu đồ tranh, …'),
 (r'<b>One symbol represents 2 books.</b>', r'Mỗi biểu tượng ứng với 2 quyển sách.'),
 (r'<b>There are 4 more books than …</b>', r'Nhiều hơn … 4 quyển sách.')]
review = T(r'<b>Lesson 38.</b> Data can be collected and classified into categories.', r'<b>Bài 38.</b> Dữ liệu được thu thập và phân loại theo nhóm.')

theory = '<h3>39.1 %s</h3>' % TI('Statistical tables', 'Bảng thống kê')
theory += BOX('blue', ('Statistical table', 'Bảng thống kê'),
  T(r'A <b>statistical table</b> organises data in rows and columns: one column for the categories, one for the numbers (frequencies).', r'<b>Bảng thống kê</b> sắp xếp dữ liệu theo hàng và cột: một cột ghi các nhóm, một cột ghi số lượng tương ứng.'),
  T(r'Check: the sum of the numbers equals the number of answers collected.', r'Kiểm tra: tổng các số trong bảng bằng số câu trả lời thu được.'))
theory += T_FRUIT
theory += '<h3>39.2 %s</h3>' % TI('Pictograms', 'Biểu đồ tranh')
theory += BOX('mint', ('Pictogram', 'Biểu đồ tranh'),
  T(r'A <b>pictogram</b> uses symbols to represent data. The <b>key</b> tells us how many objects one symbol represents; half a symbol represents half of that number.', r'<b>Biểu đồ tranh</b> dùng biểu tượng để biểu diễn dữ liệu. <b>Chú giải</b> cho biết mỗi biểu tượng ứng với bao nhiêu đối tượng; nửa biểu tượng ứng với một nửa số đó.'),
  T(r'Actual number = number of symbols · value of one symbol.', r'Số lượng = số biểu tượng · giá trị của một biểu tượng.'))
theory += F_BOOK

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('From raw data to a table', 'Lập bảng thống kê'),
  T(r'Twelve students choose a fruit: apple, banana, apple, orange, banana, apple, mango, banana, apple, orange, banana, apple. Make a statistical table.', r'Mười hai bạn chọn loại quả: táo, chuối, táo, cam, chuối, táo, xoài, chuối, táo, cam, chuối, táo. Lập bảng thống kê.'),
  ('Count each fruit, then check the total.', 'Đếm từng loại quả rồi kiểm tra tổng.'),
  [T(r'Apple 5, banana 4, orange 2, mango 1. Check: \(5+4+2+1=12\).', r'Táo 5, chuối 4, cam 2, xoài 1. Kiểm tra: \(5+4+2+1=12\).')],
  T(r'The table in 39.1.', r'Bảng ở mục 39.1.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Reading a pictogram', 'Đọc biểu đồ tranh'),
  T(r'Look at the pictogram in 39.2 (one symbol = 2 books). How many books did each student read? How many altogether? Who read the most?', r'Quan sát biểu đồ tranh ở mục 39.2 (mỗi biểu tượng = 2 quyển). Mỗi bạn đọc bao nhiêu quyển? Tổng cộng bao nhiêu? Ai đọc nhiều nhất?'),
  ('Multiply the number of symbols by 2.', 'Nhân số biểu tượng với 2.'),
  [T(r'An \(3\cdot 2=6\); Binh 4; Chi 8; Dung 2. Total \(6+4+8+2=20\).', r'An \(3\cdot 2=6\); Binh 4; Chi 8; Dung 2. Tổng \(6+4+8+2=20\).')],
  T(r'20 books; Chi read the most.', r'20 quyển; Chi đọc nhiều nhất.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Half symbols', 'Nửa biểu tượng'),
  T(r'In the pictogram below, one symbol represents 10 trees. How many trees did each class plant? How many more trees did 6C plant than 6B?', r'Trong biểu đồ tranh dưới đây, mỗi biểu tượng ứng với 10 cây. Mỗi lớp trồng bao nhiêu cây? Lớp 6C trồng nhiều hơn lớp 6B bao nhiêu cây?') + F_TREE,
  ('Half a symbol = 5 trees.', 'Nửa biểu tượng = 5 cây.'),
  [T(r'6A: \(2\cdot 10+5=25\); 6B: 15; 6C: 30; 6D: 20.', r'6A: \(2\cdot 10+5=25\); 6B: 15; 6C: 30; 6D: 20.'), T(r'\(30-15=15\).', r'\(30-15=15\).')],
  T(r'25, 15, 30, 20 trees; 15 more.', r'25, 15, 30, 20 cây; nhiều hơn 15 cây.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Number of symbols', 'Số biểu tượng'),
  T(r'A pictogram uses one bicycle symbol for 4 bicycles. A shop sold 28 bicycles on Monday and 18 on Tuesday. How many symbols should be drawn for each day?', r'Một biểu đồ tranh dùng mỗi biểu tượng xe đạp cho 4 xe. Cửa hàng bán được 28 xe vào thứ Hai và 18 xe vào thứ Ba. Mỗi ngày cần vẽ bao nhiêu biểu tượng?'),
  ('Divide by 4; a remainder of 2 is half a symbol.', 'Chia cho 4; dư 2 thì vẽ nửa biểu tượng.'),
  [T(r'Monday: \(28\div 4=7\) symbols. Tuesday: \(18=4\cdot 4+2\): 4 and a half symbols.', r'Thứ Hai: \(28:4=7\) biểu tượng. Thứ Ba: \(18=4\cdot 4+2\): 4 biểu tượng và nửa biểu tượng.')],
  T(r'7 symbols; 4 and a half symbols.', r'7 biểu tượng; 4 biểu tượng rưỡi.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Choosing a key', 'Chọn chú giải'),
  T(r'The numbers of students in four school clubs are: Art 8, Music 12, Science 6, Sports 10. Make a statistical table and choose a suitable key for a pictogram.', r'Số học sinh tham gia bốn câu lạc bộ: Mĩ thuật 8, Âm nhạc 12, Khoa học 6, Thể thao 10. Lập bảng thống kê và chọn chú giải phù hợp để vẽ biểu đồ tranh.'),
  ('All numbers are even.', 'Các số đều chẵn.'),
  [T(r'One symbol = 2 students: Art 4 symbols, Music 6, Science 3, Sports 5. Total \(8+12+6+10=36\) students.', r'Mỗi biểu tượng = 2 học sinh: Mĩ thuật 4 biểu tượng, Âm nhạc 6, Khoa học 3, Thể thao 5. Tổng \(8+12+6+10=36\) học sinh.')],
  T(r'Key: 1 symbol = 2 students.', r'Chú giải: mỗi biểu tượng = 2 học sinh.'))

_SETS = sp_g6h.BANK(sp_g6h.L39_GROUPS, start=1, seeds=(6391, 6392, 6393))
practice = LEVEL_PRACTICE(sp_g6h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Counting symbols but forgetting the key:</b> 3 symbols with key “= 2 books” means 6 books, not 3.', r'<b>Đếm biểu tượng mà quên chú giải:</b> 3 biểu tượng với chú giải “= 2 quyển” là 6 quyển, không phải 3.'),
 (r'<b>Half symbols:</b> half a symbol is worth half of the key value.', r'<b>Nửa biểu tượng:</b> có giá trị bằng một nửa giá trị của một biểu tượng.'),
 (r'<b>Missing data in a table:</b> always check that the total equals the number of answers.', r'<b>Bỏ sót dữ liệu khi lập bảng:</b> luôn kiểm tra tổng bằng số câu trả lời.')]
summary = [
 (r'A statistical table shows each category and its number.', r'Bảng thống kê ghi mỗi nhóm và số lượng tương ứng.'),
 (r'A pictogram uses symbols; the key gives the value of one symbol.', r'Biểu đồ tranh dùng biểu tượng; chú giải cho biết giá trị một biểu tượng.'),
 (r'Key English: statistical table, pictogram, symbol, key, represent.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[bảng thống kê]], [[biểu đồ tranh]], [[biểu tượng]], [[chú giải]], [[biểu diễn]].')]
checks = [
 (r'I can make a statistical table from raw data.', r'Em lập được bảng thống kê từ dữ liệu ban đầu.'),
 (r'I can read and draw a pictogram.', r'Em đọc và vẽ được biểu đồ tranh.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Statistical Tables and Pictograms', title_vi='Bảng thống kê và biểu đồ tranh', topic=TOPIC,
       folder='data-probability', file='tables-pictograms', catalog_title_vi='Bảng thống kê và biểu đồ tranh',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Statistical tables; reading and drawing pictograms with a key.', level='Basic', minutes=90,
       description_vi='Bài 39 – Bảng thống kê; đọc và vẽ biểu đồ tranh có chú giải.',
       tags_vi=['bảng thống kê', 'biểu đồ tranh'], prerequisites=['g6-data-01'], tags=['statistical table', 'pictogram'], order=390)
