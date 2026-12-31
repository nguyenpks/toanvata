# -*- coding: utf-8 -*-
"""Nội dung bài g6-data-01 = Toán 6 KNTT, Bài 38: Dữ liệu và thu thập dữ liệu – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 9 – Lesson 38."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6h
from fig_g7 import TBL

LID = 'g6-data-01'
CH = 'Dữ liệu và xác suất thực nghiệm'
TOPIC = ('Data and experimental probability', CH)
ensure_vocab([
 ('g6-data', 'data', 'dữ liệu', CH, 'The data show how students travel to school.', ''),
 ('g6-survey', 'survey', 'khảo sát', CH, 'Our class conducts a survey about favorite sports.', ''),
 ('g6-num-data', 'numerical data', 'dữ liệu là số', CH, 'The number of books read is numerical data.', ''),
 ('g6-nonnum-data', 'non-numerical data', 'dữ liệu không phải là số', CH, 'Favorite color is non-numerical data.', ''),
])
load_vocab()

T_METH = TBL([('Method', 'Cách thu thập'), ('Example', 'Ví dụ')],
  [[('Observation', 'Quan sát'), ('counting bicycles passing the school gate', 'đếm số xe đạp đi qua cổng trường')],
   [('Survey (questionnaire, interview)', 'Lập phiếu hỏi, phỏng vấn'), ('asking each student about their favorite sport', 'hỏi mỗi bạn về môn thể thao yêu thích')],
   [('Measurement', 'Đo'), ('measuring the height of each student', 'đo chiều cao của mỗi bạn')],
   [('Existing sources', 'Nguồn có sẵn'), ('looking up the population of provinces on a website', 'tra cứu dân số các tỉnh trên trang web')]],
  cap=('Ways to collect data', 'Các cách thu thập dữ liệu'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes (1 period)', '45 phút (1 tiết)'), before=('Natural numbers, counting', 'Số tự nhiên, phép đếm'))
goals = [
 (r'recognise data, numerical and non-numerical data;', r'nhận biết [[dữ liệu]], [[dữ liệu là số]], [[dữ liệu không phải là số]];'),
 (r'choose a suitable way to collect data (observation, survey, measurement, existing sources);', r'chọn cách [[thu thập dữ liệu]] phù hợp (quan sát, lập phiếu hỏi, phỏng vấn, đo, nguồn có sẵn);'),
 (r'classify data and check whether data are reasonable.', r'phân loại dữ liệu và kiểm tra tính hợp lí của dữ liệu.')]
vocab = [
 (r'<b>data</b>, <b>data collection</b>, <b>observation</b>, <b>survey</b>, <b>questionnaire</b>.', r'[[Dữ liệu]], [[thu thập dữ liệu]], [[quan sát]], [[khảo sát]], [[phiếu hỏi]].'),
 (r'<b>numerical data</b>, <b>non-numerical data</b>, <b>category</b>.', r'[[Dữ liệu là số]], [[dữ liệu không phải là số]], nhóm (loại).')]
phrases = [
 (r'<b>Ask each student the same question.</b>', r'Hỏi mọi bạn cùng một câu hỏi.'),
 (r'<b>The data were collected by observation / a survey.</b>', r'Dữ liệu được thu thập bằng cách quan sát / khảo sát.'),
 (r'<b>The data are non-numerical because the answers are names.</b>', r'Dữ liệu không phải là số vì câu trả lời là tên gọi.')]
review = T(r'<b>Primary school.</b> We have counted and recorded objects in tables.', r'<b>Tiểu học.</b> Em đã biết đếm và ghi lại số lượng vào bảng.')

theory = '<h3>38.1 %s</h3>' % TI('Data', 'Dữ liệu')
theory += BOX('blue', ('Numerical and non-numerical data', 'Dữ liệu là số và không phải là số'),
  T(r'Information we collect (numbers, words, pictures…) is called <b>data</b>. Data that are numbers (counts or measurements) are <b>numerical data</b>; data such as names, colors, kinds are <b>non-numerical data</b>.', r'Những thông tin thu thập được (số, chữ, hình ảnh…) gọi là <b>dữ liệu</b>. Dữ liệu là các số (đếm, đo được) gọi là <b>dữ liệu là số</b> (số liệu); dữ liệu như tên gọi, màu sắc, loại… là <b>dữ liệu không phải là số</b>.'),
  T(r'Example: the height of a student (numerical); the favorite subject of a student (non-numerical).', r'Ví dụ: chiều cao của một bạn (dữ liệu là số); môn học yêu thích của một bạn (dữ liệu không phải là số).'),
  T(r'Data must be <b>reasonable</b>: a grade 6 student who is 45 years old or 15 cm tall is not reasonable.', r'Dữ liệu cần <b>hợp lí</b>: một học sinh lớp 6 có tuổi là 45 hay cao 15 cm là không hợp lí.'))
theory += '<h3>38.2 %s</h3>' % TI('Collecting data', 'Thu thập dữ liệu')
theory += BOX('mint', ('Choosing a method', 'Chọn cách thu thập'),
  T(r'We can collect data by <b>observation</b>, by a <b>survey</b> (questionnaire or interview), by <b>measurement</b> or from <b>existing sources</b> (books, newspapers, websites).', r'Có thể thu thập dữ liệu bằng cách <b>quan sát</b>, <b>lập phiếu hỏi</b>, <b>phỏng vấn</b>, <b>đo</b> hoặc thu thập từ <b>nguồn có sẵn</b> (sách, báo, trang web).'),
  T(r'In a survey, ask everyone the <b>same clear question</b> and record the answers carefully; then classify the answers into categories.', r'Khi khảo sát, hỏi mọi người <b>cùng một câu hỏi rõ ràng</b>, ghi chép cẩn thận; sau đó phân loại câu trả lời theo nhóm.'))
theory += T_METH

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Kinds of data', 'Phân loại dữ liệu'),
  T(r'Which are numerical data and which are non-numerical data? a) a student’s height; b) favorite subject; c) number of siblings; d) type of pet.', r'Dữ liệu nào là số, dữ liệu nào không phải là số? a) chiều cao của một bạn; b) môn học yêu thích; c) số anh chị em ruột; d) loại vật nuôi.'),
  ('Is the answer a number?', 'Câu trả lời có phải là số không?'),
  [T(r'a) and c) are numbers (a measurement and a count). b) and d) are words.', r'a) và c) là số (số đo, số đếm). b) và d) là tên gọi.')],
  T(r'Numerical: a), c); non-numerical: b), d).', r'Dữ liệu là số: a), c); không phải là số: b), d).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Choosing a method', 'Chọn cách thu thập'),
  T(r'A school wants to know how grade 6 students travel to school. Should the class use observation, a survey or measurement? Suggest a question and some categories.', r'Nhà trường muốn biết học sinh lớp 6 đến trường bằng phương tiện gì. Nên quan sát, lập phiếu hỏi hay đo? Đề xuất câu hỏi và các nhóm câu trả lời.'),
  ('Who knows the answer?', 'Ai biết câu trả lời?'),
  [T(r'A survey is suitable: each student can say how they usually travel. Question: “How do you usually travel to school?”', r'Nên lập phiếu hỏi: mỗi bạn tự trả lời mình thường đến trường bằng gì. Câu hỏi: “Bạn thường đến trường bằng phương tiện gì?”'),
   T(r'Categories: walking, bicycle, motorbike, bus, car.', r'Các nhóm: đi bộ, xe đạp, xe máy, xe buýt, ô tô.')],
  T(r'A survey; same question for every student.', r'Lập phiếu hỏi; hỏi mọi bạn cùng một câu.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Classifying data', 'Phân loại dữ liệu'),
  T(r'Ten students named their favorite after-school activity: reading, football, music, football, reading, badminton, music, football, reading, music. Organize the answers into categories.', r'Mười bạn nêu hoạt động yêu thích sau giờ học: đọc sách, bóng đá, âm nhạc, bóng đá, đọc sách, cầu lông, âm nhạc, bóng đá, đọc sách, âm nhạc. Phân loại các câu trả lời.'),
  ('Count each answer; check the total is 10.', 'Đếm từng câu trả lời; kiểm tra tổng bằng 10.'),
  [T(r'Reading 3, football 3, music 3, badminton 1; \(3+3+3+1=10\).', r'Đọc sách 3, bóng đá 3, âm nhạc 3, cầu lông 1; \(3+3+3+1=10\).'),
   T(r'The data are non-numerical (names of activities).', r'Dữ liệu không phải là số (tên các hoạt động).')],
  T(r'Reading, football, music: 3 each; badminton: 1.', r'Đọc sách, bóng đá, âm nhạc: mỗi loại 3 bạn; cầu lông: 1 bạn.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Reasonable data', 'Dữ liệu hợp lí'),
  T(r'Mai recorded the heights (cm) of five grade 6 students: 145, 152, 15, 148, 150. Which value is not reasonable? Why?', r'Bạn Mai ghi lại chiều cao (cm) của năm bạn lớp 6: 145; 152; 15; 148; 150. Giá trị nào không hợp lí? Vì sao?'),
  ('Compare with the usual height of grade 6 students.', 'So sánh với chiều cao thường gặp của học sinh lớp 6.'),
  [T(r'Grade 6 students are usually 130–170 cm tall; 15 cm is far too small (perhaps Mai forgot a digit).', r'Học sinh lớp 6 thường cao khoảng 130–170 cm; 15 cm là quá nhỏ (có thể Mai ghi thiếu chữ số).')],
  T(r'15 cm.', r'Giá trị 15 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Reading time', 'Thời gian đọc sách'),
  T(r'Nam asked five classmates how many minutes they read each day: 20, 35, 15, 40, 30. Is this numerical data? Find the smallest and largest values and their difference.', r'Bạn Nam hỏi năm bạn mỗi ngày đọc sách bao nhiêu phút: 20; 35; 15; 40; 30. Đây có phải dữ liệu là số không? Tìm giá trị nhỏ nhất, lớn nhất và hiệu của chúng.'),
  ('Order the values.', 'Sắp xếp các giá trị.'),
  [T(r'The answers are numbers, so the data are numerical. Smallest 15, largest 40; \(40-15=25\) minutes.', r'Các câu trả lời là số nên đây là dữ liệu là số. Nhỏ nhất 15, lớn nhất 40; \(40-15=25\) phút.')],
  T(r'Yes; 15 and 40; 25 minutes.', r'Có; 15 và 40; 25 phút.'))

_SETS = sp_g6h.BANK(sp_g6h.L38_GROUPS, start=1, seeds=(6381, 6382, 6383))
practice = LEVEL_PRACTICE(sp_g6h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>“Numbers written as words are non-numerical”:</b> “three siblings” is still a count, so it is numerical data.', r'<b>Nhầm số viết bằng chữ là dữ liệu không phải là số:</b> “ba anh chị em” vẫn là số đếm, là dữ liệu là số.'),
 (r'<b>Asking different questions:</b> in a survey, everyone must answer the same question.', r'<b>Hỏi mỗi người một kiểu:</b> khi khảo sát, mọi người phải trả lời cùng một câu hỏi.'),
 (r'<b>Not checking the data:</b> unreasonable values (a score of 12 out of 10) must be checked again.', r'<b>Không kiểm tra dữ liệu:</b> giá trị không hợp lí (điểm 12 theo thang 10) cần kiểm tra lại.')]
summary = [
 (r'Data: numerical (counts, measurements) or non-numerical (names, colors, kinds).', r'Dữ liệu: là số (đếm, đo) hoặc không phải là số (tên gọi, màu sắc, loại).'),
 (r'Collect data by observation, survey, measurement or existing sources.', r'Thu thập dữ liệu bằng quan sát, lập phiếu hỏi, phỏng vấn, đo hoặc từ nguồn có sẵn.'),
 (r'Check that the data are reasonable.', r'Kiểm tra tính hợp lí của dữ liệu.'),
 (r'Key English: data, survey, questionnaire, observation, numerical data.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[dữ liệu]], [[khảo sát]], [[phiếu hỏi]], [[quan sát]], [[dữ liệu là số]].')]
checks = [
 (r'I can tell numerical from non-numerical data.', r'Em phân biệt được dữ liệu là số và không phải là số.'),
 (r'I can choose a suitable way to collect data.', r'Em chọn được cách thu thập dữ liệu phù hợp.'),
 (r'I can find unreasonable data.', r'Em phát hiện được dữ liệu không hợp lí.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Data and Data Collection', title_vi='Dữ liệu và thu thập dữ liệu', topic=TOPIC,
       folder='data-probability', file='data-collection', catalog_title_vi='Dữ liệu và thu thập dữ liệu',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Numerical and non-numerical data; ways to collect data; classifying data; reasonable data.', level='Basic', minutes=45,
       description_vi='Bài 38 – Dữ liệu là số, không phải là số; cách thu thập dữ liệu; phân loại; tính hợp lí của dữ liệu.',
       tags_vi=['dữ liệu', 'thu thập dữ liệu'], prerequisites=['g6-geometry-06'], tags=['data', 'survey'], order=380)
