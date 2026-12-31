# -*- coding: utf-8 -*-
"""Nội dung bài g7-data-01 = Toán 7 KNTT, Bài 17: Thu thập và phân loại dữ liệu – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 5 – Lesson 17 (tr. 63–64), Part 2 (tr. 142)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c
from fig_g7 import TBL

LID = 'g7-data-01'
CH = 'Thu thập và biểu diễn dữ liệu'
TOPIC = ('Collecting and Representing Data', CH)
ensure_vocab([
 ('g7-survey', 'survey', 'khảo sát (thu thập dữ liệu)', CH, 'We did a survey of 40 students about their favorite sport.', ''),
 ('g7-questionnaire', 'questionnaire', 'phiếu hỏi', CH, 'Each student filled in a questionnaire.', ''),
 ('g7-observe', 'observation', 'quan sát', CH, 'We counted the cars by observation.', ''),
 ('g7-unreasonable', 'unreasonable data', 'dữ liệu không hợp lí', CH, 'A height of 305 cm for a student is unreasonable data.', ''),
])
load_vocab()

PETS = [('An', ('Dog', 'Chó'), 2), ('Binh', ('Cat', 'Mèo'), 1), ('Lan', ('Fish', 'Cá'), 5), ('Minh', ('Dog', 'Chó'), 1), ('Hoa', ('Bird', 'Chim'), 3)]
F_PETS = TBL([('Name', 'Tên'), ('Kind of pet', 'Loại vật nuôi'), ('Number of pets', 'Số vật nuôi')], [[n, k, c] for n, k, c in PETS])
HT = [('Khoa', 152), ('Linh', 147), ('Tuan', 305), ('Hoa', 149), ('Nam', 158)]
F_HT = TBL([('Student', 'Học sinh')] + [h[0] for h in HT], [[('Height (cm)', 'Chiều cao (cm)')] + [h[1] for h in HT]])
assert sum(c for _, _, c in PETS) == 12

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Statistics in grade 6', 'Thống kê lớp 6'))
goals = [
 (r'choose a suitable way to collect data (observation, questionnaire, interview, measuring, documents);', r'chọn được cách [[thu thập dữ liệu]] phù hợp ([[quan sát]], [[phiếu hỏi]], phỏng vấn, đo đạc, tra cứu tài liệu);'),
 (r'classify data into numerical data and non-numerical data;', r'[[phân loại dữ liệu]] thành [[số liệu]] và [[dữ liệu không là số]];'),
 (r'check whether data are reasonable and whether a sample is representative.', r'nhận ra [[dữ liệu không hợp lí]] và đánh giá [[tính đại diện|tính đại diện (của mẫu)]] của dữ liệu.')]
vocab = [
 (r'<b>collect data</b>, <b>survey</b>, <b>questionnaire</b>, <b>observation</b>.', r'[[Thu thập dữ liệu]], [[khảo sát|khảo sát (thu thập dữ liệu)]], [[phiếu hỏi]], [[quan sát]].'),
 (r'<b>numerical (quantitative) data</b> – numbers: heights, scores, counts.', r'[[Số liệu]] (dữ liệu định lượng) – các con số: chiều cao, điểm số, số lượng.'),
 (r'<b>non-numerical (qualitative) data</b> – words, categories: colors, names, opinions.', r'[[Dữ liệu không là số]] (dữ liệu định tính) – từ ngữ, loại: màu sắc, tên, ý kiến.'),
 (r'<b>representative</b> sample, chosen <b>at random</b>.', r'Mẫu có [[tính đại diện|tính đại diện (của mẫu)]], chọn [[ngẫu nhiên]].')]
phrases = [
 (r'<b>We collected data by doing a survey.</b>', r'Chúng em thu thập dữ liệu bằng cách khảo sát.'),
 (r'<b>Is this numerical or non-numerical data?</b>', r'Đây là số liệu hay dữ liệu không là số?'),
 (r'<b>This sample is not representative because …</b>', r'Mẫu này không có tính đại diện vì …'),
 (r'<b>This value is unreasonable.</b>', r'Giá trị này không hợp lí.')]
review = T(r'<b>Grade 6.</b> Data, statistical tables, pictograms and bar charts.', r'<b>Lớp 6.</b> Dữ liệu, bảng thống kê, biểu đồ tranh và biểu đồ cột.')

theory = '<h3>17.1 %s</h3>' % TI('Collecting data', 'Thu thập dữ liệu')
theory += BOX('blue', ('Ways to collect data', 'Các cách thu thập dữ liệu'),
  T(r'We can collect data by <b>observation</b> (watching and counting), by a <b>questionnaire</b> or an <b>interview</b>, by <b>measuring</b>, or by looking up <b>documents</b> (books, the Internet, statistical yearbooks).',
    r'Có thể thu thập dữ liệu bằng cách <b>quan sát</b> (nhìn và đếm), lập <b>phiếu hỏi</b> hoặc <b>phỏng vấn</b>, <b>đo đạc</b>, hoặc <b>tra cứu tài liệu</b> (sách báo, Internet, niên giám thống kê).'),
  T(r'A good questionnaire asks clear, neutral questions and gives answer options that cover every possible answer.', r'Phiếu hỏi tốt có câu hỏi rõ ràng, khách quan và các phương án trả lời bao quát mọi khả năng.'))
theory += '<h3>17.2 %s</h3>' % TI('Classifying data', 'Phân loại dữ liệu')
theory += BOX('mint', ('Two kinds of data', 'Hai loại dữ liệu'),
  T(r'<b>Numerical data</b> (quantitative data) are numbers obtained by counting or measuring: heights, masses, scores, numbers of pets.', r'<b>Số liệu</b> (dữ liệu định lượng) là các con số có được nhờ đếm hoặc đo: chiều cao, cân nặng, điểm số, số vật nuôi.'),
  T(r'<b>Non-numerical data</b> (qualitative data) are words or categories: names, colors, kinds of pets, opinions. Some non-numerical data can be ordered, e.g. <i>bad – normal – good</i>.', r'<b>Dữ liệu không là số</b> (dữ liệu định tính) là các từ, các loại: tên, màu sắc, loại vật nuôi, ý kiến. Có loại dữ liệu không là số sắp thứ tự được, ví dụ <i>không ngon – bình thường – ngon</i>.'),
  T(r'Note: numbers used only as names (a class “7A”, a phone number) are not numerical data.', r'Lưu ý: số dùng để gọi tên (lớp “7A”, số điện thoại) không phải là số liệu.'))
theory += '<h3>17.3 %s</h3>' % TI('Reasonable and representative data', 'Tính hợp lí và tính đại diện của dữ liệu')
theory += BOX('yellow', ('Checking the data', 'Kiểm tra dữ liệu'),
  T(r'Data must be <b>reasonable</b>: a grade 7 student cannot be 305 cm tall or 31 years old.', r'Dữ liệu phải <b>hợp lí</b>: học sinh lớp 7 không thể cao 305 cm hay 31 tuổi.'),
  T(r'A sample is <b>representative</b> when it includes all the groups we want to know about and the people are chosen <b>at random</b>. Asking only one special group (e.g. only the soccer team about a new soccer field) gives biased results.',
    r'Mẫu có <b>tính đại diện</b> khi gồm đủ các nhóm cần tìm hiểu và các đối tượng được chọn <b>ngẫu nhiên</b>. Chỉ hỏi một nhóm đặc biệt (ví dụ chỉ hỏi đội bóng đá về việc làm sân bóng mới) sẽ cho kết quả thiên lệch.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Maria’s pet survey', 'Khảo sát về vật nuôi'),
  T(r'A student asked five friends about their pets and recorded the table below. Which column is numerical data and which is non-numerical data?', r'Một bạn hỏi năm người bạn về vật nuôi và ghi vào bảng dưới đây. Cột nào là số liệu, cột nào là dữ liệu không là số?') + F_PETS,
  ('Numbers from counting → numerical.', 'Con số có được nhờ đếm → số liệu.'),
  [T(r'“Number of pets” (2, 1, 5, 1, 3) are counts: numerical data.', r'“Số vật nuôi” (2, 1, 5, 1, 3) là kết quả đếm: số liệu.'),
   T(r'“Kind of pet” (dog, cat, fish, …) are categories: non-numerical data. Names are also non-numerical.', r'“Loại vật nuôi” (chó, mèo, cá, …) là các loại: dữ liệu không là số. Tên cũng là dữ liệu không là số.')],
  T(r'Numerical: number of pets. Non-numerical: name, kind of pet.', r'Số liệu: số vật nuôi. Không là số: tên, loại vật nuôi.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Choosing a method', 'Chọn cách thu thập'),
  T(r'Choose a way to collect data: (a) the number of motorbikes passing the school gate from 6:30 to 7:00; (b) the favorite subjects of your classmates; (c) the population of Quang Ngai province.',
    r'Chọn cách thu thập dữ liệu: (a) số xe máy đi qua cổng trường từ 6 giờ 30 đến 7 giờ; (b) môn học yêu thích của các bạn trong lớp; (c) dân số tỉnh Quảng Ngãi.'),
  ('Which way gives the data directly?', 'Cách nào cho dữ liệu trực tiếp?'),
  [T(r'(a) observation (count the motorbikes); (b) a questionnaire or interview; (c) look up documents (statistical yearbook, official websites).', r'(a) quan sát (đếm số xe); (b) phiếu hỏi hoặc phỏng vấn; (c) tra cứu tài liệu (niên giám thống kê, trang thông tin chính thức).')],
  T(r'Observation; questionnaire; documents.', r'Quan sát; phiếu hỏi; tra cứu tài liệu.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Is the sample representative?', 'Mẫu có tính đại diện không?'),
  T(r'A principal wants to know whether the students of the school want a new soccer field. He asks the 30 members of the school soccer team. Is this sample representative? Suggest a better way.',
    r'Thầy hiệu trưởng muốn biết học sinh toàn trường có muốn làm sân bóng đá mới không. Thầy hỏi 30 thành viên đội bóng đá của trường. Mẫu này có tính đại diện không? Đề xuất cách tốt hơn.'),
  ('Who is missing from the sample?', 'Mẫu còn thiếu nhóm nào?'),
  [T(r'No: soccer players almost surely want a new field, and students who do not play soccer are not asked.', r'Không: các bạn trong đội bóng hầu như chắc chắn muốn có sân mới, còn các bạn không chơi bóng đá thì không được hỏi.'),
   T(r'Better: ask, for example, 5 students chosen at random from every class.', r'Tốt hơn: chẳng hạn hỏi 5 bạn chọn ngẫu nhiên ở mỗi lớp.')],
  T(r'Not representative; choose students at random from all classes.', r'Không có tính đại diện; chọn ngẫu nhiên học sinh ở tất cả các lớp.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Finding unreasonable data', 'Tìm dữ liệu không hợp lí'),
  T(r'Group 2 of class 7B measured the heights of five members. Which value is unreasonable? What was probably meant?', r'Tổ 2 lớp 7B đo chiều cao của năm bạn. Giá trị nào không hợp lí? Có thể đã ghi nhầm thế nào?') + F_HT,
  ('Compare with real heights of 12-year-olds.', 'So với chiều cao thực tế của học sinh 12 tuổi.'),
  [T(r'Heights of grade 7 students are about 140–170 cm, so 305 cm is impossible.', r'Học sinh lớp 7 cao khoảng 140–170 cm, nên 305 cm là không thể.'),
   T(r'Perhaps the digits were swapped: 153 cm. The group should measure Tuan again.', r'Có thể bạn ghi đảo chữ số: 153 cm. Tổ nên đo lại chiều cao của bạn Tuan.')],
  T(r'Tuan: 305 cm.', r'Tuan: 305 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Designing a questionnaire', 'Thiết kế phiếu hỏi'),
  T(r'Class 7A wants to know how much time students spend reading books each week. Write one good question with answer options.', r'Lớp 7A muốn biết mỗi tuần các bạn dành bao nhiêu thời gian đọc sách. Hãy viết một câu hỏi tốt kèm các phương án trả lời.'),
  ('Clear, neutral, options without gaps or overlaps.', 'Rõ ràng, khách quan, phương án không bỏ sót, không trùng nhau.'),
  [T(r'“How many hours do you read books each week? ☐ Less than 1 hour ☐ From 1 to less than 3 hours ☐ From 3 to less than 5 hours ☐ 5 hours or more.”', r'“Mỗi tuần bạn đọc sách bao nhiêu giờ? ☐ Dưới 1 giờ ☐ Từ 1 đến dưới 3 giờ ☐ Từ 3 đến dưới 5 giờ ☐ Từ 5 giờ trở lên.”'),
   T(r'Avoid questions like “Reading is good, isn’t it?” (not neutral) or “Do you read a lot?” (not clear).', r'Tránh câu hỏi kiểu “Đọc sách rất tốt, đúng không?” (không khách quan) hay “Bạn có đọc nhiều không?” (không rõ ràng).')],
  T(r'See the sample question above.', r'Xem câu hỏi mẫu ở trên.'))

_SETS = sp_g7c.BANK(sp_g7c.L17_GROUPS, start=1, seeds=(7171, 7172, 7173))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Numbers used as names</b> (class 7A, house number 25) are not numerical data.', r'<b>Số dùng để gọi tên</b> (lớp 7A, số nhà 25) không phải là số liệu.'),
 (r'<b>Asking only friends or one club</b> does not give a representative sample.', r'<b>Chỉ hỏi bạn thân hoặc một câu lạc bộ</b> thì mẫu không có tính đại diện.'),
 (r'<b>Leading questions</b> (“… isn’t it?”) make the answers biased.', r'<b>Câu hỏi gợi ý câu trả lời</b> (“… đúng không?”) làm kết quả thiên lệch.')]
summary = [
 (r'Collect data by observation, questionnaire/interview, measuring or documents.', r'Thu thập dữ liệu bằng quan sát, phiếu hỏi/phỏng vấn, đo đạc hoặc tra cứu tài liệu.'),
 (r'Numerical data: numbers from counting or measuring. Non-numerical data: words, categories.', r'Số liệu: con số có được nhờ đếm, đo. Dữ liệu không là số: từ ngữ, các loại.'),
 (r'Check that data are reasonable and that the sample is representative (random, all groups).', r'Kiểm tra dữ liệu hợp lí và mẫu có tính đại diện (ngẫu nhiên, đủ các nhóm).'),
 (r'Key English: collect data, survey, questionnaire, numerical / non-numerical data, representative, at random.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[thu thập dữ liệu]], [[khảo sát|khảo sát (thu thập dữ liệu)]], [[phiếu hỏi]], [[số liệu]], [[dữ liệu không là số]], [[tính đại diện|tính đại diện (của mẫu)]], [[ngẫu nhiên]].')]
checks = [
 (r'I can choose a suitable way to collect data.', r'Em chọn được cách thu thập dữ liệu phù hợp.'),
 (r'I can tell numerical data from non-numerical data.', r'Em phân biệt được số liệu và dữ liệu không là số.'),
 (r'I can find unreasonable data and judge whether a sample is representative.', r'Em nhận ra được dữ liệu không hợp lí và đánh giá được tính đại diện của mẫu.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Data Collection and Classification', title_vi='Thu thập và phân loại dữ liệu', topic=TOPIC,
       folder='data', file='data-collection', catalog_title_vi='Thu thập và phân loại dữ liệu',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Ways to collect data; numerical and non-numerical data; reasonable data and representative samples.', level='Basic', minutes=45,
       description_vi='Bài 17 – Cách thu thập dữ liệu; số liệu và dữ liệu không là số; tính hợp lí, tính đại diện của dữ liệu.',
       tags_vi=['thu thập dữ liệu', 'phân loại dữ liệu'],
       prerequisites=['g7-congruent-05'], tags=['data collection', 'survey'], order=170)
