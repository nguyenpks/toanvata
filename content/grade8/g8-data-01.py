# -*- coding: utf-8 -*-
"""Nội dung bài g8-data-01 = Toán 8 KNTT, Bài 18: Thu thập và phân loại dữ liệu – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 5 – Lesson 18 (tr. 73–75); Part 3 "Continuous and Discrete Data" (tr. 170); Mini project "The Campus Data Detective" (tr. 185)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8d

LID = 'g8-data-01'
CH = 'Dữ liệu và biểu đồ'
TOPIC = ('Data and Charts', CH)
ensure_vocab([
 ('g8-collect-data', 'collect data', 'thu thập dữ liệu', CH, 'We collect data by observation, questionnaires, interviews or experiments.', ''),
 ('g8-classify-data', 'classify data', 'phân loại dữ liệu', CH, 'Classify the data as numerical or non-numerical.', ''),
 ('g8-direct-method', 'direct method', 'phương pháp trực tiếp', CH, 'A questionnaire is a direct method of collecting data.', ''),
 ('g8-indirect-method', 'indirect method', 'phương pháp gián tiếp', CH, 'Using a statistical yearbook is an indirect method.', ''),
 ('g8-quant-data', 'quantitative (numerical) data', 'số liệu', CH, 'Heights in centimeters are numerical data.', ''),
 ('g8-qual-data', 'qualitative (non-numerical) data', 'dữ liệu không là số', CH, 'Favorite colors are non-numerical data.', ''),
 ('g8-discrete', 'discrete data', 'số liệu rời rạc', CH, 'The number of siblings is discrete data (counted).', ''),
 ('g8-continuous', 'continuous data', 'số liệu liên tục', CH, 'Heights are continuous data (measured).', ''),
 ('g8-representative', 'representative (sample)', 'tính đại diện (của mẫu)', CH, 'A sample chosen at random from all grades is representative.', ''),
 ('g8-ordered', 'can be ordered', 'có thể sắp thứ tự', CH, 'Levels of satisfaction can be ordered.', ''),
])
load_vocab()

DIAG = ('<div class="mbl-tablewrap"><table class="mbl-table"><thead><tr><th colspan="2">%s</th><th colspan="2">%s</th></tr></thead>'
        '<tbody><tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr><tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr></tbody></table></div>') % (
    TI('Numerical data (numbers)', 'Số liệu (dữ liệu là số)'), TI('Non-numerical data (words, categories)', 'Dữ liệu không là số'),
    TI('<b>Discrete</b> – counted', '<b>Rời rạc</b> – có được nhờ đếm'), TI('<b>Continuous</b> – measured', '<b>Liên tục</b> – có được nhờ đo'),
    TI('<b>Can be ordered</b>', '<b>Có thể sắp thứ tự</b>'), TI('<b>Cannot be ordered</b>', '<b>Không thể sắp thứ tự</b>'),
    TI('number of siblings, goals, students', 'số anh chị em, số bàn thắng, sĩ số'), TI('height, mass, time, temperature', 'chiều cao, cân nặng, thời gian, nhiệt độ'),
    TI('S, M, L, XL; very good, good, fair', 'cỡ S, M, L, XL; tốt, khá, đạt'), TI('favorite color, birthplace, sport', 'màu yêu thích, nơi sinh, môn thể thao'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('collecting and classifying data (grade 7)', 'thu thập, phân loại dữ liệu (lớp 7)'))
goals = [
 (r'choose a suitable method (direct or indirect) to collect data;', r'chọn được cách [[thu thập dữ liệu]] phù hợp (trực tiếp hay gián tiếp);'),
 (r'classify data: numerical (discrete or continuous) and non-numerical (ordered or not);', r'[[phân loại dữ liệu]]: [[số liệu]] ([[rời rạc|số liệu rời rạc]] hay [[liên tục|số liệu liên tục]]) và [[dữ liệu không là số]] (có thể sắp thứ tự hay không);'),
 (r'judge whether a sample is representative and whether data are reasonable.', r'đánh giá được [[tính đại diện|tính đại diện (của mẫu)]] của mẫu và tính hợp lí của dữ liệu.')]
vocab = [
 (r'<b>collect data</b> – gather information to answer a question.', r'[[Thu thập dữ liệu]] – thu nhận thông tin để trả lời một câu hỏi.'),
 (r'<b>direct method</b> – observation, questionnaire, interview, experiment.', r'[[Phương pháp trực tiếp]] – quan sát, lập phiếu hỏi, phỏng vấn, làm thí nghiệm.'),
 (r'<b>indirect method</b> – using available sources: books, newspapers, the internet.', r'[[Phương pháp gián tiếp]] – dùng nguồn có sẵn: sách, báo, Internet.'),
 (r'<b>quantitative (numerical) data</b> – data that are numbers.', r'[[Số liệu]] – dữ liệu là số.'),
 (r'<b>qualitative (non-numerical) data</b> – data that are words or categories.', r'[[Dữ liệu không là số]] – dữ liệu là chữ, tên gọi.'),
 (r'<b>discrete data</b> – counted; <b>continuous data</b> – measured.', r'[[Số liệu rời rạc]] – có được nhờ đếm; [[số liệu liên tục]] – có được nhờ đo.'),
 (r'<b>representative</b> – a sample that reflects the whole population.', r'[[Tính đại diện|tính đại diện (của mẫu)]] – mẫu phản ánh được toàn bộ đối tượng.')]
phrases = [
 (r'<b>Which method would you use to collect the data?</b>', r'Em sẽ dùng cách nào để thu thập dữ liệu?'),
 (r'<b>Classify the data as numerical or non-numerical.</b>', r'Phân loại dữ liệu thành số liệu hay dữ liệu không là số.'),
 (r'<b>Heights are measured, so they are continuous data.</b>', r'Chiều cao có được nhờ đo nên là số liệu liên tục.'),
 (r'<b>Is the sample representative of the whole school?</b>', r'Mẫu này có đại diện cho toàn trường không?'),
 (r'<b>This value is not reasonable because…</b>', r'Giá trị này không hợp lí vì…')]
review = (T(r'<b>Grade 7.</b> Data can be collected from observation, questionnaires, interviews, or available sources such as books, newspapers and the internet.', r'<b>Lớp 7.</b> Dữ liệu có thể thu thập qua quan sát, lập phiếu hỏi, phỏng vấn hoặc từ nguồn có sẵn như sách, báo, Internet.'))

theory = '<h3>18.1 %s</h3>' % TI('Collecting data', 'Thu thập dữ liệu')
theory += BOX('blue', ('Two ways of collecting data', 'Hai cách thu thập dữ liệu'),
  T(r'<b>Direct method:</b> we collect the data ourselves – observation, questionnaire, interview, experiment.', r'<b>Thu thập trực tiếp:</b> tự mình thu thập – quan sát, lập phiếu hỏi, phỏng vấn, làm thí nghiệm.'),
  T(r'<b>Indirect method:</b> we use available sources – books, newspapers, statistical yearbooks, the internet.', r'<b>Thu thập gián tiếp:</b> lấy từ nguồn có sẵn – sách, báo, niên giám thống kê, Internet.'))
theory += '<h3>18.2 %s</h3>' % TI('Classifying data', 'Phân loại dữ liệu')
theory += BOX('mint', ('Types of data', 'Các loại dữ liệu'),
  T(r'Data that are numbers are <b>numerical data</b>: <b>discrete</b> if they are counted, <b>continuous</b> if they are measured (they can take any value in an interval).', r'Dữ liệu là số gọi là <b>số liệu</b>: <b>rời rạc</b> nếu có được nhờ đếm, <b>liên tục</b> nếu có được nhờ đo (có thể nhận mọi giá trị trong một khoảng).'),
  T(r'<b>Non-numerical data</b> are words or categories; some can be ordered (levels, sizes), some cannot (colors, places).', r'<b>Dữ liệu không là số</b> là chữ, tên gọi; có loại sắp được thứ tự (mức độ, cỡ), có loại không (màu sắc, nơi chốn).'),
  DIAG)
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'A sample is <b>representative</b> only if it is chosen at random from the whole population. Always check that the data are reasonable (a score out of 10 cannot be 12; percentages of one whole add up to 100%).', r'Mẫu chỉ có <b>tính đại diện</b> khi được chọn ngẫu nhiên từ toàn bộ đối tượng. Luôn kiểm tra tính hợp lí của dữ liệu (điểm thang 10 không thể là 12; các tỉ lệ của một tổng thể cộng lại bằng 100%).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Choosing a method', 'Chọn cách thu thập'),
  T(r'Which method is suitable? (a) Find the favorite sports of your classmates. (b) Find the rice output of Vietnam in 2024.', r'Chọn cách thu thập phù hợp: (a) Tìm môn thể thao yêu thích của các bạn trong lớp. (b) Tìm sản lượng lúa của Việt Nam năm 2024.'),
  ('Can you ask the people yourself?', 'Em có tự hỏi được không?'),
  [T(r'(a) Make a questionnaire for the class – a direct method.', r'(a) Lập phiếu hỏi cho cả lớp – thu thập trực tiếp.'),
   T(r'(b) Look in the statistical yearbook or on the website of the General Statistics Office – an indirect method.', r'(b) Tra niên giám thống kê hoặc trang web của Tổng cục Thống kê – thu thập gián tiếp.')],
  T(r'(a) direct; (b) indirect.', r'(a) trực tiếp; (b) gián tiếp.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Discrete or continuous?', 'Rời rạc hay liên tục?'),
  T(r'Classify: (a) the number of books each student has; (b) the time each student spends on a phone per day; (c) the masses of school bags.', r'Phân loại: (a) số cuốn sách mỗi bạn có; (b) thời gian mỗi bạn dùng điện thoại trong ngày; (c) cân nặng của các cặp sách.'),
  ('Counted or measured?', 'Đếm hay đo?'),
  [T(r'(a) Counted, so discrete data.', r'(a) Có được nhờ đếm: số liệu rời rạc.'),
   T(r'(b), (c) Measured, so continuous data.', r'(b), (c) Có được nhờ đo: số liệu liên tục.')],
  T(r'(a) discrete; (b) and (c) continuous.', r'(a) rời rạc; (b), (c) liên tục.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Non-numerical data', 'Dữ liệu không là số'),
  T(r'Which of these data can be ordered? (a) T-shirt sizes S, M, L; (b) favorite colors; (c) satisfaction levels: very satisfied, satisfied, not satisfied.', r'Dữ liệu nào sắp được thứ tự? (a) cỡ áo S, M, L; (b) màu yêu thích; (c) mức độ hài lòng: rất hài lòng, hài lòng, không hài lòng.'),
  ('Is there a natural order?', 'Có thứ tự tự nhiên không?'),
  [T(r'(a) and (c) have a natural order (small → large, high → low).', r'(a) và (c) có thứ tự tự nhiên (nhỏ → lớn, cao → thấp).'),
   T(r'(b) Colors have no natural order.', r'(b) Màu sắc không có thứ tự tự nhiên.')],
  T(r'(a) and (c) can be ordered; (b) cannot.', r'(a) và (c) sắp được thứ tự; (b) thì không.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Is the sample representative?', 'Mẫu có đại diện không?'),
  T(r'To find how long students of a school spend on homework, Nam asks only the students in the library after school. Is his sample representative? Suggest a better way.', r'Để biết thời gian làm bài tập về nhà của học sinh toàn trường, Nam chỉ hỏi các bạn ở thư viện sau giờ học. Mẫu có đại diện không? Đề xuất cách tốt hơn.'),
  ('Who is left out?', 'Những ai bị bỏ sót?'),
  [T(r'Students in the library are likely to study more than others, so the sample is not representative.', r'Các bạn ở thư viện thường học nhiều hơn, nên mẫu không có tính đại diện.'),
   T(r'Better: ask students chosen at random from every class of every grade.', r'Tốt hơn: hỏi các bạn chọn ngẫu nhiên ở mọi lớp, mọi khối.')],
  T(r'Not representative; choose students at random from all classes.', r'Không đại diện; nên chọn ngẫu nhiên học sinh ở tất cả các lớp.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Campus Data Detective', 'Thám tử dữ liệu học đường'),
  T(r'Your group studies the canteen. Questions: (1) How many minutes do you wait in line? (2) What do you usually buy? (3) How satisfied are you (very / quite / not)? State the type of data for each question and a way to collect it.', r'Nhóm em tìm hiểu về căng tin với ba câu hỏi: (1) Bạn xếp hàng bao nhiêu phút? (2) Bạn thường mua món gì? (3) Bạn hài lòng ở mức nào (rất / khá / không)? Nêu loại dữ liệu của mỗi câu và cách thu thập.'),
  ('Measured, named, or ordered?', 'Đo, gọi tên hay xếp mức?'),
  [T(r'(1) Time is measured: continuous numerical data – time it directly (observation) or ask in a questionnaire.', r'(1) Thời gian có được nhờ đo: số liệu liên tục – bấm giờ trực tiếp (quan sát) hoặc hỏi qua phiếu.'),
   T(r'(2) Names of foods: non-numerical data that cannot be ordered – questionnaire.', r'(2) Tên món ăn: dữ liệu không là số, không sắp được thứ tự – lập phiếu hỏi.'),
   T(r'(3) Levels: non-numerical data that can be ordered – questionnaire.', r'(3) Mức độ: dữ liệu không là số, sắp được thứ tự – lập phiếu hỏi.')],
  T(r'(1) continuous; (2) non-numerical, not ordered; (3) non-numerical, ordered. All can be collected directly.', r'(1) liên tục; (2) không là số, không có thứ tự; (3) không là số, có thứ tự. Đều thu thập trực tiếp được.'))

_SETS = sp_g8d.BANK(sp_g8d.L18_GROUPS, start=1, seeds=(8181, 8182, 8183))
practice = LEVEL_PRACTICE(sp_g8d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Numbers are not always numerical data.</b> Student ID numbers or house numbers are only labels.', r'<b>Con số chưa chắc là số liệu.</b> Mã số học sinh, số nhà chỉ là kí hiệu để gọi tên.'),
 (r'<b>Counted vs measured.</b> “Number of …” is discrete; height, mass, time are continuous.', r'<b>Đếm hay đo.</b> “Số …” là rời rạc; chiều cao, cân nặng, thời gian là liên tục.'),
 (r'<b>A convenient sample is not a representative sample.</b> Asking only your friends or one club gives biased results.', r'<b>Mẫu tiện lợi không phải mẫu đại diện.</b> Chỉ hỏi bạn thân hay một câu lạc bộ sẽ cho kết quả thiên lệch.'),
 (r'<b>Not checking data.</b> Percentages of one whole must add up to 100%; ages and scores must be realistic.', r'<b>Không kiểm tra dữ liệu.</b> Các tỉ lệ của một tổng thể phải có tổng 100%; tuổi, điểm phải hợp thực tế.')]
summary = [
 (r'Collect data directly (observation, questionnaire, interview, experiment) or indirectly (available sources).', r'Thu thập trực tiếp (quan sát, phiếu hỏi, phỏng vấn, thí nghiệm) hoặc gián tiếp (nguồn có sẵn).'),
 (r'Numerical data: discrete (counted), continuous (measured). Non-numerical data: can be ordered or not.', r'Số liệu: rời rạc (đếm), liên tục (đo). Dữ liệu không là số: sắp được thứ tự hoặc không.'),
 (r'A representative sample is chosen at random from the whole population; check that data are reasonable.', r'Mẫu đại diện được chọn ngẫu nhiên từ toàn bộ đối tượng; luôn kiểm tra tính hợp lí của dữ liệu.'),
 (r'Key English: collect, classify, direct / indirect method, numerical, non-numerical, discrete, continuous, representative.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[thu thập dữ liệu]], [[phân loại dữ liệu]], [[phương pháp trực tiếp]], [[phương pháp gián tiếp]], [[số liệu rời rạc]], [[số liệu liên tục]], [[dữ liệu không là số]], [[tính đại diện|tính đại diện (của mẫu)]].')]
checks = [
 (r'I can choose a suitable way to collect data.', r'Em chọn được cách thu thập dữ liệu phù hợp.'),
 (r'I can classify data as discrete, continuous, ordered or not ordered.', r'Em phân loại được dữ liệu: rời rạc, liên tục, có hay không có thứ tự.'),
 (r'I can judge whether a sample is representative.', r'Em đánh giá được tính đại diện của mẫu.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Collecting and Classifying Data', title_vi='Thu thập và phân loại dữ liệu', topic=TOPIC,
       folder='data', file='collecting-classifying', catalog_title_vi='Thu thập và phân loại dữ liệu',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Direct and indirect data collection; discrete, continuous and non-numerical data; representative samples.', level='Basic', minutes=45,
       description_vi='Bài 18 – Thu thập dữ liệu trực tiếp, gián tiếp; số liệu rời rạc, liên tục; dữ liệu không là số; tính đại diện của mẫu.',
       tags_vi=['thu thập dữ liệu', 'phân loại dữ liệu', 'số liệu'],
       prerequisites=[], tags=['data', 'discrete', 'continuous'], order=180)
