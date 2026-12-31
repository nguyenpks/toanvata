# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương V. Thu thập và biểu diễn dữ liệu (Bài 17–19),
Chương VI. Tỉ lệ thức và đại lượng tỉ lệ (Bài 20–23).
Bám theo TLTA Toán 7 (2026), Lesson 17–23 (Worked Examples, Worksheet) và SGK KNTT 7. Biểu đồ tĩnh hai bản nhãn (chart_g8)."""
from fractions import Fraction as F
import math
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g8c import E, V
from chart_g8 import CHART8_Q, TABLE_Q
from sp_g8d import MON, ab, _series, TR, SCHOOLS, SCHV
from sp_g7 import NAMES, FR, term, _en_dot


def QF(en, vi, good, bads, ee, ev, fig=None):
    """MCQ 4 phương án khác nhau (bỏ phương án trùng); fig = (html_en, html_vi) gắn sau đề."""
    out = []
    for b in bads:
        if b != good and b not in out: out.append(b)
    if len(out) < 3: raise AssertionError
    d = dict(en=en, vi=vi, opts=[good] + out[:3], ans=0, ee=ee, ev=ev)
    if fig: d['fig'] = fig
    return d

def T2(p): return tx(*p)
def sch(r):
    e = PICK(r, SCHOOLS); return '%s Secondary School' % e, 'trường THCS %s' % SCHV[e]
def cls(r): return '7' + r.choice('ABCDE')
def money(v): return '{:,}'.format(int(v)).replace(',', ' ')
def moneyv(v): return '{:,}'.format(int(v)).replace(',', '.')

def TFQ(lst, ee=('Recall the definitions in the lesson.', 'Nhớ lại các khái niệm trong bài.')):
    def f(r, lv):
        e, v, a = PICK(r, lst)
        return dict(en=e, vi=v, ans=a, ee=ee[0], ev=ee[1])
    f.__name__ = 'tf_list'; return f

# =====================================================================================================
# BÀI 17. THU THẬP VÀ PHÂN LOẠI DỮ LIỆU
# =====================================================================================================
NUMD = [('the shoe sizes of 20 basketball players', 'cỡ giày của 20 cầu thủ bóng rổ'), ('the times it takes 10 students to run 100 meters', 'thời gian chạy 100 m của 10 học sinh'),
        ('the heights (cm) of the students in a class', 'chiều cao (cm) của các bạn trong lớp'), ('the number of pets in each family', 'số vật nuôi trong mỗi gia đình'),
        ('the number of pages of each book on a shelf', 'số trang của mỗi cuốn sách trên giá'), ('the masses (kg) of the schoolbags of group 1', 'khối lượng (kg) cặp sách của các bạn tổ 1'),
        ('the daily temperatures in Ha Noi in May', 'nhiệt độ hằng ngày ở Hà Nội trong tháng Năm'), ('the scores of a math test', 'điểm bài kiểm tra môn Toán'),
        ('the number of hours each student sleeps at night', 'số giờ ngủ mỗi đêm của từng học sinh'), ('the number of siblings of each student', 'số anh chị em ruột của mỗi học sinh')]
NOND = [('the favorite ice cream flavors of children in a kindergarten', 'vị kem yêu thích của các bé ở trường mẫu giáo'), ('the names of the streets where the students live', 'tên đường nơi các bạn học sinh ở'),
        ('the eye colors of the students in a class', 'màu mắt của các bạn trong lớp'), ('the favorite animals of a group of friends', 'con vật yêu thích của một nhóm bạn'),
        ('the means of transport students use to go to school', 'phương tiện học sinh dùng để đến trường'), ('the favorite subjects of grade 7 students', 'môn học yêu thích của học sinh lớp 7'),
        ('the hometown provinces of the teachers in a school', 'tỉnh quê quán của các thầy cô trong trường'), ('the favorite colors of the students in a club', 'màu sắc yêu thích của các bạn trong câu lạc bộ'),
        ('the types of books borrowed from a library', 'thể loại sách được mượn ở thư viện'), ('the opinions of customers about a new drink (good / normal / bad)', 'ý kiến khách hàng về một loại đồ uống mới (ngon / bình thường / không ngon)')]

def b17_type(r, lv):
    k = PICK(r, ['num', 'non'])
    if k == 'num': good = PICK(r, NUMD); bads = r.sample(NOND, 3); qe, qv = 'numerical', 'là số (số liệu)'
    else: good = PICK(r, NOND); bads = r.sample(NUMD, 3); qe, qv = 'non-numerical', 'không phải là số'
    nm = PICK(r, NAMES); c = cls(r)
    return QF('%s (class %s) collected four kinds of data for a project. Which of them is %s data?' % (nm, c, qe), 'Bạn %s (lớp %s) thu thập bốn loại dữ liệu cho một dự án. Dữ liệu nào %s?' % (nm, c, qv), T2(good), [T2(b) for b in bads],
              'Numerical data are numbers (measurements or counts); non-numerical data are words or categories.', 'Số liệu là các con số (đo, đếm được); dữ liệu không phải là số là các từ, các loại.')

REP = [(('whether students want a new soccer field', 'học sinh có muốn có sân bóng đá mới không'),
        ('ask 60 students chosen at random from all classes of the school', 'hỏi 60 học sinh chọn ngẫu nhiên từ tất cả các lớp trong trường'),
        [('ask the 30 members of the school soccer team', 'hỏi 30 thành viên đội bóng đá của trường'), ('ask only the students of one class', 'chỉ hỏi học sinh của một lớp'), ('ask only the teachers', 'chỉ hỏi các thầy cô giáo')]),
       (('the most popular weekend activity of teenagers in a city', 'hoạt động cuối tuần được yêu thích nhất của thanh thiếu niên trong thành phố'),
        ('send a survey to 50 teenagers chosen at random from several schools across the city', 'gửi phiếu hỏi cho 50 bạn chọn ngẫu nhiên ở nhiều trường khắp thành phố'),
        [('ask 50 teenagers walking out of a movie theater', 'hỏi 50 bạn vừa ra khỏi rạp chiếu phim'), ('ask the members of one chess club', 'hỏi các thành viên một câu lạc bộ cờ vua'), ('ask your 5 best friends', 'hỏi 5 người bạn thân')]),
       (('the favorite book genre of the students of a school', 'thể loại sách học sinh toàn trường yêu thích'),
        ('ask some students chosen at random from every grade', 'hỏi một số học sinh chọn ngẫu nhiên ở mọi khối lớp'),
        [('ask only the students in the comic book club', 'chỉ hỏi các bạn trong câu lạc bộ truyện tranh'), ('ask only the grade 6 students', 'chỉ hỏi học sinh khối 6'), ('ask the students waiting at the science book shelf', 'hỏi các bạn đang đứng ở giá sách khoa học')]),
       (('the average amount of time grade 7 students spend on homework', 'thời gian làm bài tập về nhà trung bình của học sinh khối 7'),
        ('ask some students chosen at random from every grade 7 class', 'hỏi một số bạn chọn ngẫu nhiên ở tất cả các lớp 7'),
        [('ask only the students of the math club', 'chỉ hỏi các bạn câu lạc bộ Toán'), ('ask only the students who stay late in the library', 'chỉ hỏi các bạn ở lại thư viện muộn'), ('ask only one student', 'chỉ hỏi một bạn')]),
       (('the favorite food of the students for the school canteen', 'món ăn học sinh thích nhất cho căng tin trường'),
        ('ask students chosen at random from all classes, boys and girls', 'hỏi học sinh nam, nữ chọn ngẫu nhiên ở tất cả các lớp'),
        [('ask the first 20 students in the noodle queue', 'hỏi 20 bạn đầu tiên đang xếp hàng mua mì'), ('ask only the girls of class 7A', 'chỉ hỏi các bạn nữ lớp 7A'), ('ask only the canteen staff', 'chỉ hỏi nhân viên căng tin')])]

def b17_repr(r, lv):
    goal, good, bads = PICK(r, REP); se, sv = sch(r)
    return QF('%s wants to find out %s. Which way of collecting data gives a representative sample?' % (se, goal[0]), '%s muốn tìm hiểu %s. Cách thu thập dữ liệu nào cho mẫu có tính đại diện?' % (sv[0].upper() + sv[1:], goal[1]),
              T2(good), [T2(b) for b in bads], 'A representative sample comes from all groups and is chosen at random; asking one special group gives biased results.',
              'Mẫu có tính đại diện cần lấy từ mọi nhóm và chọn ngẫu nhiên; chỉ hỏi một nhóm đặc biệt sẽ cho kết quả thiên lệch.')

METH = [(('the number of cars passing the school gate from 7:00 to 7:30', 'số ô tô đi qua cổng trường từ 7 giờ đến 7 giờ 30'), 'obs'),
        (('the favorite subjects of the students in your class', 'môn học yêu thích của các bạn trong lớp'), 'ques'), (('the heights of the students in your group', 'chiều cao của các bạn trong tổ'), 'meas'),
        (('the population of the provinces of Viet Nam', 'dân số các tỉnh của Việt Nam'), 'doc'), (('the opinions of parents about school uniforms', 'ý kiến của phụ huynh về đồng phục'), 'ques'),
        (('the masses of the watermelons on a fruit stall', 'khối lượng các quả dưa hấu ở một sạp trái cây'), 'meas'), (('the colors of the bicycles in the school parking lot', 'màu của các xe đạp trong nhà xe của trường'), 'obs'),
        (('the rainfall in Hue over the last 10 years', 'lượng mưa ở Huế trong 10 năm qua'), 'doc')]
MN = dict(obs=('observation (watching and counting)', 'quan sát (nhìn và đếm)'), ques=('a questionnaire or interview', 'lập phiếu hỏi hoặc phỏng vấn'),
          meas=('measuring', 'đo đạc'), doc=('looking up documents, the Internet or statistical yearbooks', 'tra cứu tài liệu, Internet, niên giám thống kê'))

def b17_method(r, lv):
    (what, k) = PICK(r, METH)
    c = cls(r)
    return QF('Class %s wants to collect data about %s. Which is the most suitable way?' % (c, what[0]), 'Lớp %s muốn thu thập dữ liệu về %s. Cách nào phù hợp nhất?' % (c, what[1]), T2(MN[k]), [T2(MN[x]) for x in MN if x != k],
              'Choose the way that gives the data most directly and reliably: %s.' % MN[k][0], 'Chọn cách cho dữ liệu trực tiếp và tin cậy nhất: %s.' % MN[k][1])

def b17_invalid(r, lv):
    names = r.sample(NAMES, 5); k = PICK(r, ['height', 'age', 'mass'])
    if k == 'height': vals = [r.randint(140, 165) for _ in range(5)]; bad = PICK(r, [305, 16, 1550]); u = 'cm'; ue = ('Height (cm)', 'Chiều cao (cm)')
    elif k == 'age': vals = [PICK(r, [12, 13]) for _ in range(5)]; bad = PICK(r, [31, 3, 120]); u = ''; ue = ('Age', 'Tuổi')
    else: vals = [r.randint(35, 55) for _ in range(5)]; bad = PICK(r, [450, 4, 150]); u = 'kg'; ue = ('Mass (kg)', 'Cân nặng (kg)')
    i = r.randrange(5); vals[i] = bad
    tb = TABLE_Q([('Student', 'Học sinh')] + [(n, n) for n in names], [[ue] + vals])
    g = r.randint(1, 6); c = cls(r); kw = dict(height=('heights', 'chiều cao'), age=('ages', 'tuổi'), mass=('masses', 'cân nặng'))[k]
    return QF('Group %d of class %s recorded the %s of five members in the table. Which value is not reasonable?' % (g, c, kw[0]), 'Tổ %d lớp %s ghi lại %s của năm bạn trong bảng. Giá trị nào không hợp lí?' % (g, c, kw[1]),
              T2(('%s: %d' % (names[i], bad), '%s: %d' % (names[i], bad))), [T2(('%s: %d' % (names[j], vals[j]), '%s: %d' % (names[j], vals[j]))) for j in range(5) if j != i][:3],
              ('%d %s' % (bad, u)).strip() + ' is impossible for a grade 7 student.', ('%d %s' % (bad, u)).strip() + ' là không thể đối với học sinh lớp 7.', fig=tb)

QUES = [(('How often do you exercise? [ ] Never  [ ] 1–2 times a week  [ ] 3–4 times a week  [ ] 5 or more times a week', 'Bạn tập thể dục bao lâu một lần? [ ] Không bao giờ  [ ] 1–2 lần/tuần  [ ] 3–4 lần/tuần  [ ] Từ 5 lần/tuần trở lên'),
         [('Do you exercise often? [ ] Yes  [ ] No', 'Bạn có hay tập thể dục không? [ ] Có  [ ] Không'), ('Exercise is good, isn’t it? [ ] Yes', 'Tập thể dục rất tốt, đúng không? [ ] Đúng'),
          ('How much do you exercise? [ ] A little  [ ] A lot', 'Bạn tập thể dục nhiều không? [ ] Ít  [ ] Nhiều')]),
        (('How many hours do you sleep on a school night? [ ] Less than 7  [ ] 7 to 8  [ ] More than 8 to 9  [ ] More than 9', 'Đêm trước ngày đi học bạn ngủ bao nhiêu giờ? [ ] Dưới 7  [ ] Từ 7 đến 8  [ ] Trên 8 đến 9  [ ] Trên 9'),
         [('Do you sleep well? [ ] Yes  [ ] No', 'Bạn ngủ ngon không? [ ] Có  [ ] Không'), ('Sleeping late is bad, right? [ ] Right', 'Thức khuya là không tốt, đúng không? [ ] Đúng'),
          ('How long do you sleep? [ ] Short  [ ] Long', 'Bạn ngủ lâu không? [ ] Ít  [ ] Lâu')]),
        (('What is your most common lunch on a school day? [ ] Packed lunch from home  [ ] School canteen  [ ] Nearby shop  [ ] Other', 'Bữa trưa ngày đi học bạn thường ăn ở đâu? [ ] Mang cơm từ nhà  [ ] Căng tin trường  [ ] Quán gần trường  [ ] Khác'),
         [('Do you like lunch? [ ] Yes  [ ] No', 'Bạn có thích bữa trưa không? [ ] Có  [ ] Không'), ('The canteen food is the best, isn’t it? [ ] Yes', 'Đồ ăn căng tin là ngon nhất, phải không? [ ] Phải'),
          ('What do you eat? (write anything)', 'Bạn ăn gì? (viết gì cũng được)')])]

def b17_question(r, lv):
    good, bads = PICK(r, QUES); nm = PICK(r, NAMES)
    return QF('%s is writing a questionnaire. Which question with response options is the best?' % nm, 'Bạn %s đang lập phiếu hỏi. Câu hỏi kèm các phương án trả lời nào là tốt nhất?' % nm, T2(good), [T2(b) for b in bads],
              'A good survey question is clear, neutral and has specific options that cover every possible answer.', 'Câu hỏi tốt cần rõ ràng, khách quan, có các phương án cụ thể bao quát mọi câu trả lời.')

def b17_count(r, lv):
    cats = r.sample([('Football', 'Bóng đá'), ('Badminton', 'Cầu lông'), ('Swimming', 'Bơi'), ('Chess', 'Cờ vua'), ('Basketball', 'Bóng rổ'), ('Table tennis', 'Bóng bàn')], 4)
    vals = [r.randint(3, 12) for _ in cats]; N = sum(vals); i = r.randrange(4); c = cls(r)
    row = [('Students', 'Số học sinh')] + [('?', '?') if j == i else vals[j] for j in range(4)]
    tb = TABLE_Q([('Sport', 'Môn')] + cats, [row])
    q = dict(en='Each of the %d students of class %s chose exactly one favorite sport. How many students chose %s? (one value in the table is missing)' % (N, c, cats[i][0].lower()),
             vi='Mỗi bạn trong %d học sinh lớp %s chọn đúng một môn thể thao yêu thích. Có bao nhiêu bạn chọn %s? (bảng bị thiếu một giá trị)' % (N, c, cats[i][1].lower()),
             key=str(vals[i]), ee='%d − (%s) = %d.' % (N, ' + '.join(str(vals[j]) for j in range(4) if j != i), vals[i]), ev='%d − (%s) = %d.' % (N, ' + '.join(str(vals[j]) for j in range(4) if j != i), vals[i]))
    q['fig'] = tb; return q

DIGITS = [(('the jersey numbers of the players in a football team', 'số áo của các cầu thủ trong một đội bóng'), ('the numbers of goals each player scored', 'số bàn thắng mỗi cầu thủ ghi được')),
          (('the phone numbers of the parents in class 7A', 'số điện thoại của phụ huynh lớp 7A'), ('the ages of the parents in class 7A', 'tuổi của phụ huynh lớp 7A')),
          (('the house numbers of the students in a group', 'số nhà của các bạn trong tổ'), ('the distances (km) from home to school of the students in a group', 'quãng đường (km) từ nhà đến trường của các bạn trong tổ')),
          (('the bus route numbers the students take', 'số hiệu tuyến xe buýt các bạn đi'), ('the times (minutes) the students spend on the bus', 'thời gian (phút) các bạn ngồi trên xe buýt')),
          (('the student ID numbers of a class', 'mã số học sinh của một lớp'), ('the scores of a class in a math test', 'điểm kiểm tra Toán của một lớp'))]

def b17_digits(r, lv):
    k = r.sample(range(len(DIGITS)), 4); good = DIGITS[k[0]][0]; bads = [DIGITS[j][1] for j in k[1:]]
    nm = PICK(r, NAMES); c = cls(r)
    return QF('%s (class %s) listed four kinds of data, all written with digits. Which of them are NOT numerical data?' % (nm, c), 'Bạn %s (lớp %s) liệt kê bốn loại dữ liệu đều được viết bằng chữ số. Dữ liệu nào KHÔNG phải là số liệu?' % (nm, c), T2(good), [T2(b) for b in bads],
              'These numbers are only names (labels); we do not count or measure with them.', 'Các số này chỉ dùng để gọi tên (đánh dấu), không phải kết quả đếm hay đo.')

BIAS = [(('the 30 members of the school soccer team', '30 thành viên đội bóng đá của trường'), ('whether students want a new soccer field', 'học sinh có muốn có sân bóng đá mới không')),
        (('the students in the reading club', 'các bạn trong câu lạc bộ đọc sách'), ('how many books students read each month', 'mỗi tháng học sinh đọc bao nhiêu cuốn sách')),
        (('the students waiting in the canteen queue', 'các bạn đang xếp hàng ở căng tin'), ('whether students like the canteen food', 'học sinh có thích đồ ăn ở căng tin không')),
        (('the students of the English club', 'các bạn câu lạc bộ tiếng Anh'), ('whether students want more English lessons', 'học sinh có muốn tăng tiết tiếng Anh không'))]

def b17_bias(r, lv):
    who, what = PICK(r, BIAS); se, sv = sch(r)
    good = ('Not representative: only one special group was asked, so the answers are biased', 'Không có tính đại diện: chỉ hỏi một nhóm đặc biệt nên kết quả bị thiên lệch')
    bads = [('Representative, because many students were asked', 'Có tính đại diện vì đã hỏi nhiều học sinh'), ('Representative, because the students know the topic well', 'Có tính đại diện vì các bạn này hiểu rõ vấn đề'),
            ('Not representative, because the sample has fewer than 100 people', 'Không có tính đại diện vì mẫu có ít hơn 100 người')]
    return QF('To find out %s, %s asked only %s. Which statement is correct?' % (what[0], se, who[0]), 'Để tìm hiểu %s, %s chỉ hỏi %s. Nhận xét nào đúng?' % (what[1], sv, who[1]), T2(good), [T2(b) for b in bads],
              'The sample misses the other students, so it cannot represent the whole school.', 'Mẫu thiếu các nhóm học sinh khác nên không đại diện cho cả trường.')

TF17 = [('The shoe sizes of a group of students are numerical data.', 'Cỡ giày của một nhóm học sinh là số liệu.', True),
        ('The names of the streets where students live are numerical data.', 'Tên đường nơi học sinh ở là số liệu.', False),
        ('Asking only the members of the soccer team about a new soccer field gives a representative sample of the whole school.', 'Chỉ hỏi các bạn trong đội bóng đá về sân bóng mới là mẫu có tính đại diện cho cả trường.', False),
        ('To get a fair result, we should choose the people to ask at random.', 'Để kết quả khách quan, nên chọn ngẫu nhiên những người được hỏi.', True),
        ('Favorite colors are non-numerical data.', 'Màu sắc yêu thích là dữ liệu không phải là số.', True),
        ('A questionnaire is a form with questions that people fill in.', 'Phiếu hỏi là một mẫu gồm các câu hỏi để mọi người điền vào.', True),
        ('Any data we collect is always reasonable and need not be checked.', 'Dữ liệu thu thập được luôn hợp lí, không cần kiểm tra.', False)]

def b17_tf_type(r, lv):
    k = r.random() < .5; it = PICK(r, NUMD if k else NOND); ok = r.random() < .5
    lab = ('numerical data', 'số liệu') if (k == ok) else ('non-numerical data', 'dữ liệu không phải là số')
    return dict(en='%s %s %s.' % (it[0][0].upper() + it[0][1:], 'is' if it[0].startswith('the number') else 'are', lab[0]), vi='%s là %s.' % (it[1][0].upper() + it[1][1:], lab[1]), ans=ok,
                ee='They are %s.' % ('numbers' if k else 'words or categories'), ev='Đó là %s.' % ('các con số' if k else 'các từ, các loại'))

def b17_short_pct(r, lv):
    N = PICK(r, [20, 25, 40, 50]); a = r.randint(2, N // 2); p = F(a * 100, N)
    if p.denominator != 1: raise AssertionError
    c = cls(r); act = PICK(r, [('walk to school', 'đi bộ đến trường'), ('have a pet', 'có nuôi thú cưng'), ('play a musical instrument', 'chơi một nhạc cụ'), ('wear glasses', 'đeo kính'), ('like swimming', 'thích bơi')])
    return dict(en='In a survey of the %d students of class %s, %d students said they %s. What percentage of the class is that? (enter a number)' % (N, c, a, act[0]),
                vi='Khảo sát %d học sinh lớp %s, có %d bạn trả lời là %s. Số bạn đó chiếm bao nhiêu phần trăm số học sinh của lớp? (nhập một số)' % (N, c, a, act[1]), key=str(int(p)),
                ee='\\(\\dfrac{%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (a, N, p), ev='\\(\\dfrac{%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (a, N, p))

L17_GROUPS = [[('mcq', b17_type), ('mcq', b17_method), ('mcq', b17_digits)], [('tf', TFQ(TF17)), ('tf', b17_tf_type)], [('short', b17_count), ('short', b17_short_pct)],
              [('mcq', b17_type), ('mcq', b17_method), ('mcq', b17_digits)], [('mcq', b17_repr), ('mcq', b17_invalid), ('mcq', b17_bias)],
              [('mcq', b17_invalid), ('mcq', b17_bias), ('mcq', b17_type)], [('mcq', b17_question), ('mcq', b17_repr), ('mcq', b17_method)]]

# =====================================================================================================
# BÀI 18. BIỂU ĐỒ HÌNH QUẠT TRÒN
# =====================================================================================================
PIESETS = [(('Favorite sports of grade 7 students', 'Môn thể thao yêu thích của học sinh khối 7'), [('Football', 'Bóng đá'), ('Badminton', 'Cầu lông'), ('Swimming', 'Bơi'), ('Basketball', 'Bóng rổ'), ('Chess', 'Cờ vua')], ('students', 'học sinh'), [200, 240, 300, 400]),
           (('How students travel to school', 'Phương tiện đến trường của học sinh'), [('Bus', 'Xe buýt'), ('Walk', 'Đi bộ'), ('Car', 'Ô tô'), ('Bicycle', 'Xe đạp'), ('Motorbike', 'Xe máy')], ('students', 'học sinh'), [400, 500, 600, 800, 1000]),
           (('Books in a school library', 'Sách trong thư viện trường'), [('Science', 'Khoa học'), ('History', 'Lịch sử'), ('Art', 'Nghệ thuật'), ('Stories', 'Truyện'), ('Dictionaries', 'Từ điển')], ('books', 'cuốn sách'), [400, 1000, 1200, 2000]),
           (('Favorite fruits of class 7A', 'Loại quả yêu thích của lớp 7A'), [('Mango', 'Xoài'), ('Banana', 'Chuối'), ('Orange', 'Cam'), ('Durian', 'Sầu riêng'), ('Lychee', 'Vải')], ('students', 'học sinh'), [20, 40]),
           (('Types of waste collected by a school', 'Các loại rác trường thu gom'), [('Paper', 'Giấy'), ('Plastic', 'Nhựa'), ('Food', 'Thức ăn'), ('Metal', 'Kim loại'), ('Glass', 'Thủy tinh')], ('kg', 'kg'), [200, 300, 400, 500])]

def pcts(r, n, step=5):
    while True:
        p = [r.randint(1, 9) * step for _ in range(n - 1)]
        if sum(p) <= 100 - step: p.append(100 - sum(p))
        else: continue
        if len(set(p)) == n: return p

def pie_fig(title, cats, p):
    return CHART8_Q('pie', dict(cats=[c[0] for c in cats], pcts=p, title=title[0]), dict(cats=[c[1] for c in cats], pcts=p, title=title[1]))

def _pie(r, n=4):
    title, allc, unit, Ns = PICK(r, PIESETS); cats = allc[:n] if r.random() < .5 else r.sample(allc, n); p = pcts(r, n)
    return title, cats, unit, p, Ns

def b18_read(r, lv):
    title, cats, unit, p, Ns = _pie(r); k = PICK(r, ['pct', 'max', 'min'])
    fig = pie_fig(title, cats, p)
    if k == 'pct':
        i = r.randrange(len(cats))
        return QF('The pie chart “%s”. What percentage does the sector “%s” represent?' % (title[0], cats[i][0]), 'Biểu đồ hình quạt tròn “%s”. Hình quạt “%s” ứng với bao nhiêu phần trăm?' % (title[1], cats[i][1]),
                  '%d\\%%' % p[i], ['%d\\%%' % x for x in p if x != p[i]] + ['%d\\%%' % (100 - p[i])], 'Read the number in the sector: %d%%.' % p[i], 'Đọc số ghi trên hình quạt: %d%%.' % p[i], fig)
    j = p.index(max(p) if k == 'max' else min(p))
    if p.count(p[j]) > 1: raise AssertionError
    return QF('The pie chart “%s”. Which category is the %s?' % (title[0], 'largest' if k == 'max' else 'smallest'), 'Biểu đồ hình quạt tròn “%s”. Nhóm nào chiếm tỉ lệ %s?' % (title[1], 'lớn nhất' if k == 'max' else 'nhỏ nhất'),
              T2(cats[j]), [T2(c) for c in cats if c != cats[j]], 'The %s sector has the %s percentage: %d%%.' % (cats[j][0], 'largest' if k == 'max' else 'smallest', p[j]),
              'Hình quạt %s có tỉ lệ %s: %d%%.' % (cats[j][1], 'lớn nhất' if k == 'max' else 'nhỏ nhất', p[j]), fig)

def b18_count(r, lv):
    title, cats, unit, p, Ns = _pie(r); N = PICK(r, Ns); i = r.randrange(len(cats)); n = N * p[i] // 100
    if N * p[i] % 100: raise AssertionError
    fig = pie_fig(title, cats, p)
    return QF('The pie chart “%s” describes %d %s in total. How many %s are in the group “%s”?' % (title[0], N, unit[0], unit[0], cats[i][0]),
              'Biểu đồ hình quạt tròn “%s” mô tả tổng cộng %d %s. Nhóm “%s” có bao nhiêu %s?' % (title[1], N, unit[1], cats[i][1], unit[1]),
              str(n), [str(x) for x in [N - n, n + N // 20, p[i], n * 2, N // p[i] if N % p[i] == 0 else n + 10] if x > 0],
              '\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (N, p[i], n), '\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (N, p[i], n), fig)

def b18_missing(r, lv):
    title, cats, unit, p, Ns = _pie(r); i = r.randrange(len(cats))
    lst_e = ', '.join('%s %d%%' % (cats[j][0], p[j]) for j in range(len(cats)) if j != i); lst_v = ', '.join('%s %d%%' % (cats[j][1], p[j]) for j in range(len(cats)) if j != i)
    return QF('A pie chart “%s” has four sectors. Three of them are %s. What percentage is the fourth sector “%s”?' % (title[0], lst_e, cats[i][0]), 'Biểu đồ hình quạt tròn “%s” có bốn hình quạt, trong đó ba hình quạt là %s. Hình quạt thứ tư “%s” ứng với bao nhiêu phần trăm?' % (title[1], lst_v, cats[i][1]),
              '%d\\%%' % p[i], ['%d\\%%' % x for x in [100 - p[i], p[i] + 5, abs(p[i] - 5) or 15, sum(p) - p[i] - 50 if sum(p) - p[i] - 50 > 0 else p[i] + 10]],
              'All sectors add up to 100%%: %d%% − %d%% = %d%%.' % (100, 100 - p[i], p[i]), 'Tổng các hình quạt là 100%%: 100%% − %d%% = %d%%.' % (100 - p[i], p[i]))

def b18_topct(r, lv):
    N = PICK(r, [20, 25, 40, 50, 200, 400]); a = r.randint(1, N // 2); p = F(a * 100, N)
    if p.denominator != 1 or p in (25, 50): raise AssertionError
    c = cls(r); act = PICK(r, [('chose chess', 'chọn cờ vua'), ('like mangoes', 'thích xoài'), ('ride a bicycle to school', 'đi xe đạp đến trường')])
    return QF('In a survey of %d students of class %s, %d students %s. What percentage should their sector show in a pie chart?' % (N, c, a, act[0]) if N < 100 else
              'In a survey of %d students of a school, %d students %s. What percentage should their sector show in a pie chart?' % (N, a, act[0]),
              'Khảo sát %d học sinh lớp %s, có %d bạn %s. Trên biểu đồ hình quạt tròn, hình quạt của nhóm này ứng với bao nhiêu phần trăm?' % (N, c, a, act[1]) if N < 100 else
              'Khảo sát %d học sinh của trường, có %d bạn %s. Trên biểu đồ hình quạt tròn, hình quạt của nhóm này ứng với bao nhiêu phần trăm?' % (N, a, act[1]),
              '%d\\%%' % p, ['%s\\%%' % x for x in [a, 100 - int(p), int(p) * 2 if p * 2 < 100 else int(p) - 5, int(p) + 5]],
              '\\(\\dfrac{%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (a, N, p), '\\(\\dfrac{%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (a, N, p))

def b18_check(r, lv):
    nm = PICK(r, NAMES); p = [r.randint(2, 6) * 10, r.randint(1, 4) * 10, r.randint(1, 3) * 5]; ok = r.random() < .5
    last = 100 - sum(p) if ok else 100 - sum(p) + PICK(r, [5, 10, 15, -5])
    if last <= 0: raise AssertionError
    it = [('food', 'ăn uống'), ('clothes', 'quần áo'), ('books', 'sách vở'), ('savings', 'tiết kiệm')]
    st_e = ', '.join('%d%% on %s' % (x, i[0]) for x, i in zip(p + [last], it)); st_v = ', '.join('%d%% cho %s' % (x, i[1]) for x, i in zip(p + [last], it))
    s = sum(p) + last
    good = tx('Correct: the percentages add up to 100%', 'Đúng: tổng các tỉ lệ bằng 100%') if ok else tx('Not correct: the percentages add up to %d%%, not 100%%' % s, 'Không đúng: tổng các tỉ lệ là %d%%, không phải 100%%' % s)
    bads = [tx('Not correct: the percentages add up to %d%%, not 100%%' % (s + 10), 'Không đúng: tổng các tỉ lệ là %d%%, không phải 100%%' % (s + 10)) if ok else tx('Correct: the percentages add up to 100%', 'Đúng: tổng các tỉ lệ bằng 100%'),
            tx('Correct, because every sector is smaller than 50%', 'Đúng, vì mỗi hình quạt đều nhỏ hơn 50%'), tx('Cannot be decided without knowing the total money', 'Không thể kết luận khi chưa biết tổng số tiền')]
    return QF('%s draws a pie chart to show how the monthly pocket money is spent: %s. Is the pie chart correct?' % (nm, st_e), 'Bạn %s vẽ biểu đồ hình quạt tròn biểu diễn cách dùng tiền tiêu vặt hằng tháng: %s. Biểu đồ đó có đúng không?' % (nm, st_v), good, bads,
              'The sum is %d%%; a complete pie chart must add up to 100%%.' % s, 'Tổng là %d%%; biểu đồ hình quạt tròn đầy đủ phải có tổng 100%%.' % s)

def b18_frac(r, lv):
    k = PICK(r, [('half', 'một nửa', 50), ('a quarter', 'một phần tư', 25), ('three quarters', 'ba phần tư', 75), ('one fifth', 'một phần năm', 20), ('one tenth', 'một phần mười', 10)])
    N = PICK(r, [40, 80, 120, 200, 360]); n = N * k[2] // 100
    if N * k[2] % 100: raise AssertionError
    ob = PICK(r, [('people chose their favorite color', 'người được hỏi về màu yêu thích', 'blue', 'màu xanh'), ('students chose a club', 'học sinh chọn câu lạc bộ', 'the art club', 'câu lạc bộ vẽ'), ('customers rated a café', 'khách đánh giá một quán', '“very good”', '“rất tốt”')])
    return QF('In a pie chart about how %d %s, the sector for %s takes up exactly %s of the circle. How many is that?' % (N, ob[0], ob[2], k[0]),
              'Trên biểu đồ hình quạt tròn về %d %s, hình quạt ứng với %s chiếm đúng %s hình tròn. Đó là bao nhiêu người?' % (N, ob[1], ob[3], k[1]),
              str(n), [str(x) for x in [k[2], N - n, n + 5, n * 2 if n * 2 < N else n // 2]], '%s of the circle = %d%%; %d · %d%% = %d.' % (k[0][0].upper() + k[0][1:], k[2], N, k[2], n),
              '%s hình tròn = %d%%; %d · %d%% = %d.' % (k[1][0].upper() + k[1][1:], k[2], N, k[2], n))

def b18_more(r, lv):
    title, cats, unit, p, Ns = _pie(r); N = PICK(r, Ns); i, j = r.sample(range(len(cats)), 2)
    if p[i] <= p[j]: i, j = j, i
    d = N * (p[i] - p[j]) // 100
    if N * (p[i] - p[j]) % 100: raise AssertionError
    fig = pie_fig(title, cats, p)
    return QF('The pie chart “%s” describes %d %s. How many more %s are in “%s” than in “%s”?' % (title[0], N, unit[0], unit[0], cats[i][0], cats[j][0]),
              'Biểu đồ hình quạt tròn “%s” mô tả %d %s. Nhóm “%s” nhiều hơn nhóm “%s” bao nhiêu %s?' % (title[1], N, unit[1], cats[i][1], cats[j][1], unit[1]),
              str(d), [str(x) for x in [p[i] - p[j], N * p[i] // 100, d + 10, d * 2] if x != d and x > 0],
              '\\(%d\\cdot\\dfrac{%d-%d}{100}=%d\\).' % (N, p[i], p[j], d), '\\(%d\\cdot\\dfrac{%d-%d}{100}=%d\\).' % (N, p[i], p[j], d), fig)

TF18 = [('The whole circle of a pie chart represents the total data.', 'Cả hình tròn của biểu đồ hình quạt tròn biểu diễn toàn bộ dữ liệu.', True),
        ('The sum of all percentages in a pie chart is 100%.', 'Tổng các tỉ lệ phần trăm trên biểu đồ hình quạt tròn bằng 100%.', True),
        ('A sector that is half of the circle represents 25% of the data.', 'Hình quạt chiếm nửa hình tròn ứng với 25% dữ liệu.', False),
        ('From a pie chart alone (without the total), we can always tell the exact number in each group.', 'Chỉ nhìn biểu đồ hình quạt tròn (không biết tổng) luôn tính được chính xác số lượng mỗi nhóm.', False),
        ('A larger sector represents a larger percentage.', 'Hình quạt lớn hơn ứng với tỉ lệ phần trăm lớn hơn.', True),
        ('A pie chart is the best way to show how a temperature changes during a day.', 'Biểu đồ hình quạt tròn là cách tốt nhất để biểu diễn nhiệt độ thay đổi trong ngày.', False)]

def b18_tf_calc(r, lv):
    N = PICK(r, [200, 400, 500, 600]); p = PICK(r, [10, 15, 20, 25, 30, 35, 40]); n = N * p // 100; ok = r.random() < .5; c = n if ok else PICK(r, [n + 10, n * 2, p, N - n])
    return dict(en='%d%% of %d students is %d students.' % (p, N, c), vi='%d%% của %d học sinh là %d học sinh.' % (p, N, c), ans=c == n,
                ee='\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (N, p, n), ev='\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (N, p, n))

def b18_short(r, lv):
    q = b18_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], fig=q['fig'])

def b18_short2(r, lv):
    q = b18_missing(r, lv); return dict(en=q['en'] + ' (enter a number)', vi=q['vi'] + ' (nhập một số)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L18_GROUPS = [[('mcq', b18_read), ('mcq', b18_missing), ('mcq', b18_read)], [('tf', TFQ(TF18)), ('tf', b18_tf_calc)], [('short', b18_short), ('short', b18_short2)],
              [('mcq', b18_read), ('mcq', b18_frac), ('mcq', b18_missing)], [('mcq', b18_count), ('mcq', b18_topct), ('mcq', b18_count)],
              [('mcq', b18_more), ('mcq', b18_topct), ('mcq', b18_frac)], [('mcq', b18_check), ('mcq', b18_count), ('mcq', b18_more)]]

# =====================================================================================================
# BÀI 19. BIỂU ĐỒ ĐOẠN THẲNG
# =====================================================================================================
HOURS = [('8:00', '8 giờ'), ('10:00', '10 giờ'), ('12:00', '12 giờ'), ('14:00', '14 giờ'), ('16:00', '16 giờ'), ('18:00', '18 giờ')]
WEEKS = [('Week %d' % i, 'Tuần %d' % i) for i in range(1, 7)]
LCTX = [dict(cats='mon', ye=('Books', 'Số sách'), te=('Books read by class %s', 'Số sách lớp %s đã đọc'), qt=('How many books did the class read %s?', 'Lớp đã đọc bao nhiêu cuốn sách %s?'), nm=('the number of books', 'số sách'), lo=30, hi=90),
        dict(cats='mon', ye=('Toy cars', 'Ô tô đồ chơi'), te=('Toy cars sold by a shop', 'Số ô tô đồ chơi cửa hàng bán được'), qt=('How many toy cars did the shop sell %s?', 'Cửa hàng bán được bao nhiêu chiếc ô tô đồ chơi %s?'), nm=('the number of toy cars sold', 'số ô tô bán được'), lo=100, hi=500, step=50),
        dict(cats='hour', ye=('Temperature (°C)', 'Nhiệt độ (°C)'), te=('Temperature in Ha Noi on one day', 'Nhiệt độ ở Hà Nội trong một ngày'), qt=('What was the temperature (°C) %s?', 'Nhiệt độ %s là bao nhiêu độ C?'), nm=('the temperature', 'nhiệt độ'), lo=22, hi=36),
        dict(cats='week', ye=('Score', 'Điểm'), te=('Math test scores of %s', 'Điểm kiểm tra Toán của bạn %s'), qt=('What was the score %s?', 'Điểm %s là bao nhiêu?'), nm=('the score', 'điểm'), lo=40, hi=100, step=5),
        dict(cats='mon', ye=('Rainfall (mm)', 'Lượng mưa (mm)'), te=('Monthly rainfall in Hue', 'Lượng mưa hằng tháng ở Huế'), qt=('What was the rainfall (mm) %s?', 'Lượng mưa %s là bao nhiêu mi-li-mét?'), nm=('the rainfall', 'lượng mưa'), lo=20, hi=300, step=10)]

def _lcats(r, c, n=5):
    if c == 'mon': s = r.randrange(0, 13 - n); return MON[s:s + n], ('Month', 'Tháng')
    if c == 'hour': return HOURS[:n], ('Time', 'Thời điểm')
    return WEEKS[:n], ('Week', 'Tuần')

_LAST = {}
def _ctx(r, n=5, kind=None):
    c = PICK(r, LCTX); cats, xl = _lcats(r, c['cats'], n); st = c.get('step', 1); _LAST['c'] = c
    if kind is None and c['cats'] == 'hour': kind = 'updown'
    if kind is None: vals = [r.randint(-(-c['lo'] // st), c['hi'] // st) * st for _ in cats]
    else: vals = [c['lo'] // st * st + (v - 20) * (c['hi'] - c['lo']) // 70 // st * st for v in _series(r, kind, n)]
    nm = PICK(r, NAMES); cl = cls(r)
    te = (c['te'][0] % (cl if '%s' in c['te'][0] and c['cats'] == 'mon' else nm) if '%s' in c['te'][0] else c['te'][0],
          c['te'][1] % (cl if c['cats'] == 'mon' else nm) if '%s' in c['te'][1] else c['te'][1])
    fig = CHART8_Q('line', dict(cats=[ab(x[0]) if c['cats'] == 'mon' else x[0] for x in cats], vals=vals, xlab=xl[0], ylab=c['ye'][0], title=te[0]),
                   dict(cats=[x[1] for x in cats], vals=vals, xlab=xl[1], ylab=c['ye'][1], title=te[1]))
    return c, cats, vals, te, fig

def cname(c, x, lang):
    if c['cats'] == 'mon': return 'in ' + x[0] if lang == 0 else 'trong tháng ' + x[1][1:]
    if c['cats'] == 'hour': return 'at ' + x[0] if lang == 0 else 'lúc ' + x[1]
    return 'in ' + x[0] if lang == 0 else 'ở ' + x[1].lower()

import re as _re
def NM(f):
    def g(r, lv):
        q = f(r, lv); c = _LAST['c']
        q['en'] = _re.sub(r'\bthe value\b(?!s)', c['nm'][0], q['en']); q['vi'] = _re.sub(r'giá trị(?! đầu)', c['nm'][1], q['vi'])
        return q
    g.__name__ = f.__name__; return g

def b19_read(r, lv):
    c, cats, vals, te, fig = _ctx(r); i = r.randrange(len(cats))
    qe = c['qt'][0] % cname(c, cats[i], 0); qv = c['qt'][1] % cname(c, cats[i], 1)
    return QF('The line graph “%s”. %s' % (te[0], qe), 'Biểu đồ đoạn thẳng “%s”. %s' % (te[1], qv), str(vals[i]), [str(v) for v in vals if v != vals[i]] + [str(vals[i] + 5), str(vals[i] + 10)],
              'Find %s on the horizontal axis and read the height of the point: %d.' % (cats[i][0], vals[i]), 'Tìm %s trên trục ngang rồi đọc độ cao của điểm: %d.' % (cats[i][1], vals[i]), fig)

def b19_trend(r, lv):
    k = r.choice(['up', 'down', 'updown', 'downup']); c, cats, vals, te, fig = _ctx(r, 6, k)
    if len(set(vals)) < len(vals): raise AssertionError
    o = [k] + [x for x in ('up', 'down', 'updown', 'downup', 'flat') if x != k]; r.shuffle(o[1:])
    return QF('The line graph “%s”. Which statement best describes the trend from %s to %s?' % (te[0], cats[0][0], cats[-1][0]),
              'Biểu đồ đoạn thẳng “%s”. Nhận xét nào mô tả đúng xu hướng từ %s đến %s?' % (te[1], cats[0][1], cats[-1][1]),
              T2(TR[k]), [T2(TR[x]) for x in o[1:]], 'Follow the points from left to right: %s.' % TR[k][0], 'Đi theo các điểm từ trái sang phải: %s.' % TR[k][1], fig)

@NM
def b19_change(r, lv):
    c, cats, vals, te, fig = _ctx(r); i = r.randrange(len(cats) - 1); a, b = vals[i], vals[i + 1]
    if a == b: raise AssertionError
    d = b - a; up = d > 0
    good = tx('increased by %d' % abs(d) if up else 'decreased by %d' % abs(d), ('tăng %d' if up else 'giảm %d') % abs(d))
    bads = [tx('decreased by %d' % abs(d) if up else 'increased by %d' % abs(d), ('giảm %d' if up else 'tăng %d') % abs(d)), tx(('increased by %d' if up else 'decreased by %d') % (abs(d) + 5), ('tăng %d' if up else 'giảm %d') % (abs(d) + 5)),
            tx('did not change', 'không đổi')]
    return QF('The line graph “%s”. From %s to %s, the value' % (te[0], cats[i][0], cats[i + 1][0]), 'Biểu đồ đoạn thẳng “%s”. Từ %s đến %s, giá trị' % (te[1], cats[i][1], cats[i + 1][1]),
              good, bads, '\\(%d-%d=%d\\).' % (b, a, d), '\\(%d-%d=%d\\).' % (b, a, d), fig)

@NM
def b19_extreme(r, lv):
    c, cats, vals, te, fig = _ctx(r); k = PICK(r, ['max', 'min']); j = vals.index(max(vals) if k == 'max' else min(vals))
    if vals.count(vals[j]) > 1: raise AssertionError
    return QF('The line graph “%s”. When was the value the %s?' % (te[0], 'highest' if k == 'max' else 'lowest'), 'Biểu đồ đoạn thẳng “%s”. Khi nào giá trị %s?' % (te[1], 'cao nhất' if k == 'max' else 'thấp nhất'),
              T2(cats[j]), [T2(x) for x in cats if x != cats[j]], 'The %s point is above %s (%d).' % ('highest' if k == 'max' else 'lowest', cats[j][0], vals[j]),
              'Điểm %s ứng với %s (%d).' % ('cao nhất' if k == 'max' else 'thấp nhất', cats[j][1], vals[j]), fig)

@NM
def b19_biggest(r, lv):
    c, cats, vals, te, fig = _ctx(r); d = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]; m = max(d)
    if m <= 0 or d.count(m) > 1: raise AssertionError
    j = d.index(m); prs = [(cats[i][0] + ' and ' + cats[i + 1][0], cats[i][1] + ' và ' + cats[i + 1][1]) for i in range(len(d))]
    return QF('The line graph “%s”. Between which two consecutive times was the increase the largest?' % te[0], 'Biểu đồ đoạn thẳng “%s”. Giữa hai thời điểm liên tiếp nào giá trị tăng nhiều nhất?' % te[1],
              T2(prs[j]), [T2(p) for k_, p in enumerate(prs) if k_ != j], 'Changes: \\(%s\\); the largest increase is %d.' % ('; '.join('%+d' % x for x in d), m),
              'Mức thay đổi: \\(%s\\); tăng nhiều nhất là %d.' % ('; '.join('%+d' % x for x in d), m), fig)

@NM
def b19_total(r, lv):
    c, cats, vals, te, fig = _ctx(r); d = vals[-1] - vals[0]
    if d == 0: raise AssertionError
    up = d > 0
    good = tx('increased by %d' % abs(d) if up else 'decreased by %d' % abs(d), ('tăng %d' if up else 'giảm %d') % abs(d))
    bads = [tx('decreased by %d' % abs(d) if up else 'increased by %d' % abs(d), ('giảm %d' if up else 'tăng %d') % abs(d)), tx(('increased by %d' if up else 'decreased by %d') % (max(vals) - min(vals)), ('tăng %d' if up else 'giảm %d') % (max(vals) - min(vals))),
            tx(('increased by %d' if up else 'decreased by %d') % (abs(d) + 10), ('tăng %d' if up else 'giảm %d') % (abs(d) + 10))]
    return QF('The line graph “%s”. Compare the first and the last value: from %s to %s the value' % (te[0], cats[0][0], cats[-1][0]),
              'Biểu đồ đoạn thẳng “%s”. So sánh giá trị đầu và cuối: từ %s đến %s, giá trị' % (te[1], cats[0][1], cats[-1][1]), good, bads,
              '\\(%d-%d=%d\\).' % (vals[-1], vals[0], d), '\\(%d-%d=%d\\).' % (vals[-1], vals[0], d), fig)

def b19_axis(r, lv):
    c, cats, vals, te, fig = _ctx(r); k = PICK(r, ['h', 'v'])
    _, xl = _lcats(r, c['cats'])
    good = (xl[0].lower() if k == 'h' else c['ye'][0].split(' (')[0].lower(), xl[1].lower() if k == 'h' else c['ye'][1].split(' (')[0].lower())
    bads = [(c['ye'][0].split(' (')[0].lower(), c['ye'][1].split(' (')[0].lower()) if k == 'h' else (xl[0].lower(), xl[1].lower()), ('the title of the graph', 'tên biểu đồ'), ('the number of points', 'số điểm trên biểu đồ')]
    return QF('The line graph “%s”. What does the %s axis represent?' % (te[0], 'horizontal' if k == 'h' else 'vertical'), 'Biểu đồ đoạn thẳng “%s”. Trục %s biểu diễn gì?' % (te[1], 'ngang' if k == 'h' else 'đứng'),
              T2(good), [T2(b) for b in bads], 'Read the axis labels.', 'Đọc tên các trục.', fig)

TF19 = [('A line graph joins the points with straight line segments.', 'Biểu đồ đoạn thẳng nối các điểm bằng các đoạn thẳng.', True),
        ('A line graph uses curved lines to join the points.', 'Biểu đồ đoạn thẳng nối các điểm bằng đường cong.', False),
        ('If the line goes down from one point to the next, the data decreased.', 'Nếu đường đi xuống từ điểm này sang điểm tiếp theo thì dữ liệu giảm.', True),
        ('If the line goes down from one point to the next, the data increased.', 'Nếu đường đi xuống từ điểm này sang điểm tiếp theo thì dữ liệu tăng.', False),
        ('In a line graph, time is usually put on the horizontal axis.', 'Trong biểu đồ đoạn thẳng, thời gian thường đặt trên trục ngang.', True),
        ('A line graph is suitable for showing how a quantity changes over time.', 'Biểu đồ đoạn thẳng phù hợp để biểu diễn sự thay đổi của một đại lượng theo thời gian.', True),
        ('The times on the horizontal axis may be written in any order.', 'Các thời điểm trên trục ngang có thể viết theo thứ tự tùy ý.', False)]

@NM
def b19_tf_calc(r, lv):
    c, cats, vals, te, fig = _ctx(r); i = r.randrange(len(cats) - 1); a, b = vals[i], vals[i + 1]
    if a == b: raise AssertionError
    ok = r.random() < .5; claim = (b > a) == ok
    q = dict(en='According to the line graph “%s”, the value %s from %s to %s.' % (te[0], 'increased' if claim else 'decreased', cats[i][0], cats[i + 1][0]),
             vi='Theo biểu đồ đoạn thẳng “%s”, giá trị %s từ %s đến %s.' % (te[1], 'tăng' if claim else 'giảm', cats[i][1], cats[i + 1][1]), ans=ok,
             ee='%d → %d.' % (a, b), ev='%d → %d.' % (a, b))
    q['fig'] = fig; return q

@NM
def b19_short(r, lv):
    c, cats, vals, te, fig = _ctx(r); i = r.randrange(len(cats) - 1); a, b = vals[i], vals[i + 1]
    if a == b: raise AssertionError
    q = dict(en='The line graph “%s”. By how much did the value change from %s to %s? (enter a positive number)' % (te[0], cats[i][0], cats[i + 1][0]),
             vi='Biểu đồ đoạn thẳng “%s”. Từ %s đến %s, giá trị thay đổi bao nhiêu? (nhập số dương)' % (te[1], cats[i][1], cats[i + 1][1]), key=str(abs(b - a)),
             ee='|%d − %d| = %d.' % (b, a, abs(b - a)), ev='|%d − %d| = %d.' % (b, a, abs(b - a)))
    q['fig'] = fig; return q

def b19_short2(r, lv):
    c, cats, vals, te, fig = _ctx(r); s = sum(vals)
    q = dict(en='The line graph “%s”. Find the total of all the values shown.' % te[0], vi='Biểu đồ đoạn thẳng “%s”. Tính tổng tất cả các giá trị trên biểu đồ.' % te[1], key=str(s),
             ee='%s = %d.' % (' + '.join(map(str, vals)), s), ev='%s = %d.' % (' + '.join(map(str, vals)), s)) if c['cats'] != 'hour' else None
    if q is None: raise AssertionError
    q['fig'] = fig; return q

L19_GROUPS = [[('mcq', b19_read), ('mcq', b19_axis), ('mcq', b19_read)], [('tf', TFQ(TF19)), ('tf', b19_tf_calc)], [('short', b19_short), ('short', b19_short2)],
              [('mcq', b19_read), ('mcq', b19_extreme), ('mcq', b19_axis)], [('mcq', b19_change), ('mcq', b19_extreme), ('mcq', b19_change)],
              [('mcq', b19_trend), ('mcq', b19_biggest), ('mcq', b19_total)], [('mcq', b19_trend), ('mcq', b19_biggest), ('mcq', b19_change)]]

# =====================================================================================================
# BÀI 20. TỈ LỆ THỨC
# =====================================================================================================
def b20_isprop(r, lv):
    while True:
        a, b = r.randint(1, 9), r.randint(2, 12)
        if math.gcd(a, b) == 1 and a != b: break
    k = r.randint(2, 6); c, d = a * k, b * k
    bads = ['\\dfrac{%d}{%d}' % (c + 1, d), '\\dfrac{%d}{%d}' % (d, c), '\\dfrac{%d}{%d}' % (c, d + k), '\\dfrac{%d}{%d}' % (a + k, b + k)]
    return QF('Which ratio forms a proportion with \\(\\dfrac{%d}{%d}\\)?' % (a, b), 'Tỉ số nào lập thành tỉ lệ thức với \\(\\dfrac{%d}{%d}\\)?' % (a, b), '\\dfrac{%d}{%d}' % (c, d), bads,
              'Cross products: \\(%d\\cdot %d=%d\\cdot %d=%d\\).' % (a, d, b, c, a * d), 'Tích chéo: \\(%d\\cdot %d=%d\\cdot %d=%d\\).' % (a, d, b, c, a * d))

def b20_findx(r, lv):
    while True:
        a, b = r.randint(2, 9), r.randint(2, 12); k = PICK(r, [2, 3, 4, 5, 7, F(1, 2), F(3, 2), F(5, 2)])
        c, d = a * k, b * k
        if a != b and (c.denominator == 1 if isinstance(c, F) else True): break
    pos = PICK(r, [0, 1, 2, 3]); vals = [F(a), F(b), F(c), F(d)]; x = vals[pos]
    if not term(x): raise AssertionError
    sv = [vn(v) if i != pos else 'x' for i, v in enumerate(vals)]
    s = '\\dfrac{%s}{%s}=\\dfrac{%s}{%s}' % tuple(sv)
    alts = [vals[1] * vals[2] / vals[3] if pos == 0 else vals[0] * vals[3] / vals[2] if pos == 1 else vals[0] * vals[3] / vals[1] if pos == 2 else vals[1] * vals[2] / vals[0]]
    wrong = [v for v in [vals[0] * vals[2] / vals[3 - pos] if vals[3 - pos] else 1, x + 1, x * 2, vals[(pos + 1) % 4] + vals[(pos + 2) % 4]] if term(v)]
    return QF('Find \\(x\\) in the proportion \\(%s\\).' % s, 'Tìm \\(x\\) trong tỉ lệ thức \\(%s\\).' % s, 'x=%s' % vn(x), ['x=%s' % vn(w) for w in wrong],
              'Cross products are equal: \\(x=%s\\).' % num(x), 'Tích trung tỉ bằng tích ngoại tỉ: \\(x=%s\\).' % vn(x))

def b20_fromprod(r, lv):
    while True:
        a, d = r.randint(2, 12), r.randint(2, 12); P = a * d
        divs = [x for x in range(2, P) if P % x == 0 and x not in (a, d) and P // x not in (a, d) and x != P // x]
        if divs: b = PICK(r, divs); c = P // b; break
    good = '\\dfrac{%d}{%d}=\\dfrac{%d}{%d}' % (a, b, c, d)
    bads = ['\\dfrac{%d}{%d}=\\dfrac{%d}{%d}' % (a, c, d, b), '\\dfrac{%d}{%d}=\\dfrac{%d}{%d}' % (a, b, d, c), '\\dfrac{%d}{%d}=\\dfrac{%d}{%d}' % (b, a, c, d)]
    return QF('From the equality \\(%d\\cdot %d=%d\\cdot %d\\), which proportion is correct?' % (a, d, b, c), 'Từ đẳng thức \\(%d\\cdot %d=%d\\cdot %d\\), tỉ lệ thức nào đúng?' % (a, d, b, c), good, bads,
              'If \\(ad=bc\\) then \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\) (also \\(\\dfrac{a}{c}=\\dfrac{b}{d}\\), \\(\\dfrac{d}{b}=\\dfrac{c}{a}\\), \\(\\dfrac{d}{c}=\\dfrac{b}{a}\\)).',
              'Nếu \\(ad=bc\\) thì \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\) (và \\(\\dfrac{a}{c}=\\dfrac{b}{d}\\), \\(\\dfrac{d}{b}=\\dfrac{c}{a}\\), \\(\\dfrac{d}{c}=\\dfrac{b}{a}\\)).')

def b20_terms(r, lv):
    a, b = r.randint(2, 9), r.randint(2, 9); k = r.randint(2, 4); c, d = a * k, b * k; kind = PICK(r, ['ext', 'mean'])
    good = '%d\\ \\text{and}\\ %d' % ((a, d) if kind == 'ext' else (b, c)); bad = ['%d\\ \\text{and}\\ %d' % p for p in [(b, c) if kind == 'ext' else (a, d), (a, b), (c, d)]]
    tv = lambda s: s.replace('\\text{and}', '\\text{và}')
    return QF('In the proportion \\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\), the %s are' % (a, b, c, d, 'extremes' if kind == 'ext' else 'means'), 'Trong tỉ lệ thức \\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\), các %s là' % (a, b, c, d, 'ngoại tỉ' if kind == 'ext' else 'trung tỉ'),
              tx('\\(%s\\)' % good, '\\(%s\\)' % tv(good)), [tx('\\(%s\\)' % x, '\\(%s\\)' % tv(x)) for x in bad],
              'In \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\): extremes \\(a, d\\); means \\(b, c\\).', 'Trong \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\): ngoại tỉ \\(a, d\\); trung tỉ \\(b, c\\).')

RATE = [('A street cleaning machine uses %(a)s liters of water for every %(b)s km of road. How many liters does it need for %(c)s km?', 'Một xe rửa đường dùng %(a)s lít nước cho mỗi %(b)s km đường. Rửa %(c)s km đường cần bao nhiêu lít nước?', 'liters', 'lít', [2, 4, 5, 6], [20, 25, 30], [10, 15, 20, 40]),
        ('A printer prints %(a)s pages in %(b)s minutes. How many pages does it print in %(c)s minutes?', 'Một máy in in được %(a)s trang trong %(b)s phút. Trong %(c)s phút máy in được bao nhiêu trang?', 'pages', 'trang', [2, 3, 4, 5], [15, 20, 25, 30], [7, 9, 12, 15, 20]),
        ('%(b)s kg of rice cost %(a)s thousand VND. How much do %(c)s kg cost (thousand VND)?', '%(b)s kg gạo giá %(a)s nghìn đồng. %(c)s kg gạo giá bao nhiêu nghìn đồng?', 'thousand VND', 'nghìn đồng', [2, 3, 4, 5], [16, 18, 20, 22, 25], [6, 7, 8, 10, 12]),
        ('A car uses %(a)s liters of petrol for %(b)s km. How many liters does it use for %(c)s km?', 'Một ô tô đi %(b)s km hết %(a)s lít xăng. Đi %(c)s km hết bao nhiêu lít xăng?', 'liters', 'lít', [100, 150, 200], [F(7, 100), F(8, 100), F(6, 100)], [50, 250, 300, 350, 400])]

def b20_rate(r, lv):
    t = PICK(r, RATE); b = PICK(r, t[4]); u = PICK(r, t[5]); a = b * u; c = PICK(r, [x for x in t[6] if x != b])
    res = F(a) * c / b
    if not term(res) or F(a).denominator != 1: raise AssertionError
    return QF(E(t[0], a=a, b=b, c=c), V(t[1], a=a, b=b, c=c), vn(res), [vn(x) for x in [F(a) * b / c, res + a, F(a) + c, res * 2] if term(x)],
              E('\\(\\dfrac{%(a)s}{%(b)s}=\\dfrac{x}{%(c)s}\\Rightarrow x=\\dfrac{%(a)s\\cdot %(c)s}{%(b)s}=%(r)s\\) %(u)s.', a=a, b=b, c=c, r=res, u=t[2]),
              V('\\(\\dfrac{%(a)s}{%(b)s}=\\dfrac{x}{%(c)s}\\Rightarrow x=\\dfrac{%(a)s\\cdot %(c)s}{%(b)s}=%(r)s\\) %(u)s.', a=a, b=b, c=c, r=res, u=t[3]))

def b20_part(r, lv):
    p, q = PICK(r, [(3, 8), (2, 5), (3, 4), (5, 8), (2, 3), (4, 7), (3, 10)]); nm = PICK(r, NAMES)
    ob = PICK(r, [('%s’s family drove %%d km before lunch, which is \\(\\dfrac{%%d}{%%d}\\) of their trip. How long is the whole trip?' % nm, 'Gia đình bạn %s đi được %%d km trước bữa trưa, bằng \\(\\dfrac{%%d}{%%d}\\) quãng đường. Cả quãng đường dài bao nhiêu?' % nm, 'km'),
                  ('A tank is filled with %d liters, which is \\(\\dfrac{%d}{%d}\\) of its capacity. What is its capacity?', 'Một bể đã chứa %d lít nước, bằng \\(\\dfrac{%d}{%d}\\) dung tích của bể. Dung tích của bể là bao nhiêu?', 'liters')])
    tot = q * r.randint(4, 12 if ob[2] == 'km' else 40) * 5; part = tot * p // q
    return QF(ob[0] % (part, p, q), ob[1] % (part, p, q), '%d\\text{ %s}' % (tot, 'km' if ob[2] == 'km' else 'L'), ['%d\\text{ %s}' % (x, 'km' if ob[2] == 'km' else 'L') for x in [part * p // q if part * p % q == 0 else tot + 20, part + tot // q, tot * 2, part * q]],
              '\\(\\dfrac{%d}{x}=\\dfrac{%d}{%d}\\Rightarrow x=\\dfrac{%d\\cdot %d}{%d}=%d\\).' % (part, p, q, part, q, p, tot), '\\(\\dfrac{%d}{x}=\\dfrac{%d}{%d}\\Rightarrow x=\\dfrac{%d\\cdot %d}{%d}=%d\\).' % (part, p, q, part, q, p, tot))

def b20_beads(r, lv):
    p, q = PICK(r, [(7, 4), (3, 5), (5, 2), (4, 9), (2, 3), (5, 3)]); k = r.randint(5, 30); a = p * k; b = q * k
    col = PICK(r, [('purple', 'green', 'tím', 'xanh lá'), ('red', 'white', 'đỏ', 'trắng'), ('blue', 'yellow', 'xanh dương', 'vàng')])
    return QF('Beads in a bag are %s and %s in the ratio \\(%d:%d\\). A bag contains %d %s beads. How many %s beads are there?' % (col[0], col[1], p, q, a, col[0], col[1]),
              'Hạt cườm trong một túi gồm màu %s và màu %s theo tỉ lệ \\(%d:%d\\). Túi có %d hạt màu %s. Có bao nhiêu hạt màu %s?' % (col[2], col[3], p, q, a, col[2], col[3]),
              str(b), [str(x) for x in [a * p // q if a * p % q == 0 else b + q, a + b, b + k, a - q]],
              '\\(\\dfrac{%d}{x}=\\dfrac{%d}{%d}\\Rightarrow x=\\dfrac{%d\\cdot %d}{%d}=%d\\).' % (a, p, q, a, q, p, b), '\\(\\dfrac{%d}{x}=\\dfrac{%d}{%d}\\Rightarrow x=\\dfrac{%d\\cdot %d}{%d}=%d\\).' % (a, p, q, a, q, p, b))

def b20_paint(r, lv):
    y1, b1 = PICK(r, [(3, 5), (2, 3), (2, 7), (2, 5), (3, 4), (4, 5)]); k = r.randint(2, 4); same = r.random() < .4
    y2, b2 = y1 * k, b1 * k
    if not same: y2 += PICK(r, [1, -1])
    if same: good = ('exactly the same shade', 'cùng màu như mẻ ban đầu'); ee = 'The ratios are equal: \\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\).' % (y1, b1, y2, b2)
    else:
        more = F(y2, b2) > F(y1, b1); good = ('more yellow' if more else 'more blue', 'ngả vàng hơn' if more else 'ngả xanh hơn')
        ee = '\\(\\dfrac{%d}{%d}%s\\dfrac{%d}{%d}\\).' % (y2, b2, '\\gt ' if more else '\\lt ', y1, b1)
    pool = [('exactly the same shade', 'cùng màu như mẻ ban đầu'), ('more yellow', 'ngả vàng hơn'), ('more blue', 'ngả xanh hơn'), ('impossible to tell', 'không thể biết')]
    return QF('A painter mixes %d cups of yellow paint with %d cups of blue paint. For a larger batch he mixes %d cups of yellow with %d cups of blue. Compared with the first mix, the larger batch is' % (y1, b1, y2, b2),
              'Một thợ sơn trộn %d cốc sơn vàng với %d cốc sơn xanh. Mẻ lớn hơn, thợ trộn %d cốc sơn vàng với %d cốc sơn xanh. So với mẻ đầu, mẻ lớn có màu' % (y1, b1, y2, b2),
              T2(good), [T2(p) for p in pool if p != good], ee, ee.replace('The ratios are equal', 'Hai tỉ số bằng nhau'))

TF20 = [('\\(\\dfrac{2}{5}=\\dfrac{4}{10}\\) is a proportion.', '\\(\\dfrac{2}{5}=\\dfrac{4}{10}\\) là một tỉ lệ thức.', True),
        ('In a proportion, the cross products are equal.', 'Trong một tỉ lệ thức, tích chéo bằng nhau (tích ngoại tỉ bằng tích trung tỉ).', True),
        ('\\(\\dfrac{3}{4}\\) and \\(\\dfrac{4}{5}\\) form a proportion.', '\\(\\dfrac{3}{4}\\) và \\(\\dfrac{4}{5}\\) lập thành tỉ lệ thức.', False),
        ('If \\(ad=bc\\) (\\(a, b, c, d\\ne 0\\)) then \\(\\dfrac{a}{c}=\\dfrac{b}{d}\\).', 'Nếu \\(ad=bc\\) (\\(a, b, c, d\\ne 0\\)) thì \\(\\dfrac{a}{c}=\\dfrac{b}{d}\\).', True),
        ('If \\(ad=bc\\) (\\(a, b, c, d\\ne 0\\)) then \\(\\dfrac{a}{b}=\\dfrac{d}{c}\\).', 'Nếu \\(ad=bc\\) (\\(a, b, c, d\\ne 0\\)) thì \\(\\dfrac{a}{b}=\\dfrac{d}{c}\\).', False),
        ('In \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\), \\(b\\) and \\(c\\) are the means.', 'Trong \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\), \\(b\\) và \\(c\\) là các trung tỉ.', True)]

def b20_tf_calc(r, lv):
    a, b = r.randint(2, 9), r.randint(2, 9); k = r.randint(2, 5); ok = r.random() < .5; c, d = a * k, b * k + (0 if ok else PICK(r, [1, 2, -1]))
    if a == b: raise AssertionError
    return dict(en='\\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\) is a proportion.' % (a, b, c, d), vi='\\(\\dfrac{%d}{%d}=\\dfrac{%d}{%d}\\) là một tỉ lệ thức.' % (a, b, c, d), ans=ok,
                ee='\\(%d\\cdot %d=%d\\), \\(%d\\cdot %d=%d\\).' % (a, d, a * d, b, c, b * c), ev='\\(%d\\cdot %d=%d\\), \\(%d\\cdot %d=%d\\).' % (a, d, a * d, b, c, b * c))

def b20_short(r, lv):
    q = b20_findx(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0][2:].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

def b20_short2(r, lv):
    q = b20_beads(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L20_GROUPS = [[('mcq', b20_isprop), ('mcq', b20_terms), ('mcq', b20_findx)], [('tf', TFQ(TF20)), ('tf', b20_tf_calc)], [('short', b20_short), ('short', b20_short2)],
              [('mcq', b20_isprop), ('mcq', b20_fromprod), ('mcq', b20_terms)], [('mcq', b20_findx), ('mcq', b20_fromprod), ('mcq', b20_findx)],
              [('mcq', b20_rate), ('mcq', b20_beads), ('mcq', b20_part)], [('mcq', b20_rate), ('mcq', b20_paint), ('mcq', b20_part)]]

# =====================================================================================================
# BÀI 21. TÍNH CHẤT CỦA DÃY TỈ SỐ BẰNG NHAU
# =====================================================================================================
def b21_two(r, lv):
    a, b = r.sample(range(2, 10), 2); k = PICK(r, [x for x in range(-6, 9) if x not in (0, 1, -1)]); x, y = a * k, b * k; kind = PICK(r, ['sum', 'diff'])
    if kind == 'sum': cond, S = 'x+y=%d' % (x + y), x + y; den = a + b
    else: cond, S = 'x-y=%d' % (x - y), x - y; den = a - b
    if den == 0: raise AssertionError
    tgt = PICK(r, ['x', 'y']); val = x if tgt == 'x' else y; other = y if tgt == 'x' else x
    return QF('Find \\(%s\\), given \\(\\dfrac{x}{%d}=\\dfrac{y}{%d}\\) and \\(%s\\).' % (tgt, a, b, cond), 'Tìm \\(%s\\), biết \\(\\dfrac{x}{%d}=\\dfrac{y}{%d}\\) và \\(%s\\).' % (tgt, a, b, cond),
              '%s=%d' % (tgt, val), ['%s=%d' % (tgt, v) for v in [other, k, -val, val + (a if tgt == 'x' else b)]],
              '\\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{%s}{%s}=\\dfrac{%d}{%d}=%d\\), so \\(x=%d\\), \\(y=%d\\).' % (a, b, 'x+y' if kind == 'sum' else 'x-y', '%d+%d' % (a, b) if kind == 'sum' else '%d-%d' % (a, b), S, den, k, x, y),
              '\\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{%s}{%s}=\\dfrac{%d}{%d}=%d\\) nên \\(x=%d\\), \\(y=%d\\).' % (a, b, 'x+y' if kind == 'sum' else 'x-y', '%d+%d' % (a, b) if kind == 'sum' else '%d-%d' % (a, b), S, den, k, x, y))

def b21_three(r, lv):
    a, b, c = sorted(r.sample(range(2, 9), 3)); k = r.randint(2, 9); x, y, z = a * k, b * k, c * k
    kind = PICK(r, [('x+y+z', x + y + z, a + b + c), ('x+y-z', x + y - z, a + b - c), ('x-y+z', x - y + z, a - b + c)])
    if kind[2] == 0: raise AssertionError
    tgt = PICK(r, [('x', x), ('y', y), ('z', z)])
    return QF('Find \\(%s\\), given \\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}\\) and \\(%s=%d\\).' % (tgt[0], a, b, c, kind[0], kind[1]), 'Tìm \\(%s\\), biết \\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}\\) và \\(%s=%d\\).' % (tgt[0], a, b, c, kind[0], kind[1]),
              '%s=%d' % tgt, ['%s=%d' % (tgt[0], v) for v in [x, y, z, k, kind[1]] if v != tgt[1]],
              'Common value \\(=\\dfrac{%d}{%d}=%d\\): \\(x=%d, y=%d, z=%d\\).' % (kind[1], kind[2], k, x, y, z), 'Giá trị chung \\(=\\dfrac{%d}{%d}=%d\\): \\(x=%d, y=%d, z=%d\\).' % (kind[1], kind[2], k, x, y, z))

def b21_share(r, lv):
    a, b, c = r.sample(range(1, 8), 3); ns = r.sample(NAMES, 3); i = r.randrange(3)
    ob = PICK(r, [('share a profit of %s million VND', 'chia nhau số tiền lãi %s triệu đồng', 'million VND', 'triệu đồng', [1, 2, 3, 5]), ('plant %s trees', 'trồng tổng cộng %s cây', 'trees', 'cây', [2, 3, 4, 5]),
                  ('collect %s kg of waste paper', 'thu gom được %s kg giấy vụn', 'kg', 'kg', [3, 4, 5, 6, 8])])
    u = PICK(r, ob[4]); T = (a + b + c) * u; tv = tvv = T
    shares = [a * u, b * u, c * u]
    return QF('%s, %s and %s %s. The parts of the three friends are proportional to %d, %d and %d. How much is %s’s part?' % (ns[0], ns[1], ns[2], ob[0] % tv, a, b, c, ns[i]),
              'Ba bạn %s, %s, %s %s. Phần của mỗi bạn tỉ lệ với %d, %d, %d. Phần của bạn %s là bao nhiêu?' % (ns[0], ns[1], ns[2], ob[1] % tvv, a, b, c, ns[i]),
              tx('%s %s' % (shares[i], ob[2]), '%s %s' % (shares[i], ob[3])),
              [tx('%s %s' % (v, ob[2]), '%s %s' % (v, ob[3])) for v in dict.fromkeys([shares[(i + 1) % 3], shares[(i + 2) % 3], u, T // 3 if T % 3 == 0 else shares[i] + u]) if v != shares[i]],
              '\\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}=\\dfrac{%d}{%d}=%d\\).' % (a, b, c, T, a + b + c, u), '\\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}=\\dfrac{%d}{%d}=%d\\).' % (a, b, c, T, a + b + c, u))

def b21_known(r, lv):
    a, b, c = r.sample(range(2, 9), 3); k = r.randint(3, 15); kn = PICK(r, [0, 1, 2]); g = [('science fiction', 'khoa học viễn tưởng'), ('mystery', 'trinh thám'), ('fantasy', 'giả tưởng')]
    vals = [a * k, b * k, c * k]; T = sum(vals)
    return QF('A library buys science fiction, mystery and fantasy books in numbers proportional to %d, %d and %d. It buys %d %s books. How many books does it buy in total?' % (a, b, c, vals[kn], g[kn][0]),
              'Thư viện mua sách khoa học viễn tưởng, trinh thám, giả tưởng với số lượng tỉ lệ với %d, %d, %d. Thư viện mua %d cuốn %s. Tổng cộng thư viện mua bao nhiêu cuốn?' % (a, b, c, vals[kn], g[kn][1]),
              str(T), [str(x) for x in [vals[kn] * 3, T - vals[kn], T + k, (a + b + c) * vals[kn]]],
              'One part \\(=%d:%d=%d\\); total \\(=(%d+%d+%d)\\cdot %d=%d\\).' % (vals[kn], [a, b, c][kn], k, a, b, c, k, T), 'Mỗi phần \\(=%d:%d=%d\\); tổng \\(=(%d+%d+%d)\\cdot %d=%d\\).' % (vals[kn], [a, b, c][kn], k, a, b, c, k, T))

def b21_more(r, lv):
    a, b, c = r.sample(range(1, 9), 3)
    if a <= c: a, c = c, a
    if a == c: raise AssertionError
    k = r.randint(3, 20); d = (a - c) * k
    return QF('A gardener mixes topsoil, compost and sand in amounts proportional to %d, %d and %d. The mix uses %d kg more topsoil than sand. How many kilograms of compost are in the mix?' % (a, b, c, d),
              'Người làm vườn trộn đất mặt, phân hữu cơ và cát theo tỉ lệ %d : %d : %d. Lượng đất mặt nhiều hơn lượng cát %d kg. Trong hỗn hợp có bao nhiêu ki-lô-gam phân hữu cơ?' % (a, b, c, d),
              '%d\\text{ kg}' % (b * k), ['%d\\text{ kg}' % x for x in [a * k, c * k, d, (a + b + c) * k]],
              '\\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}=\\dfrac{x-z}{%d-%d}=\\dfrac{%d}{%d}=%d\\Rightarrow y=%d\\).' % (a, b, c, a, c, d, a - c, k, b * k),
              '\\(\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}=\\dfrac{x-z}{%d-%d}=\\dfrac{%d}{%d}=%d\\Rightarrow y=%d\\).' % (a, b, c, a, c, d, a - c, k, b * k))

def MIL(th):
    v = F(th, 1000)
    if not term(v): raise AssertionError
    return tx('%s million VND' % num(v), '%s triệu đồng' % vn(v).replace('{,}', ','))

def b21_tickets(r, lv):
    p, q = PICK(r, [(2, 7), (1, 3), (2, 5), (3, 7), (1, 4)]); k = PICK(r, [100, 150, 200, 300]); N = (p + q) * k; A = PICK(r, [40, 50, 60, 80]); C = A - PICK(r, [10, 20, 30])
    ch, ad = p * k, q * k; tot = ad * A + ch * C
    return QF('At a football match, the ratio of children to adults is \\(%d:%d\\). There are %d spectators. An adult ticket costs %d thousand VND and a child ticket %d thousand VND. How much money is collected?' % (p, q, N, A, C),
              'Ở một trận bóng đá, số trẻ em và người lớn tỉ lệ \\(%d:%d\\). Có %d khán giả. Vé người lớn %d nghìn đồng, vé trẻ em %d nghìn đồng. Tổng số tiền vé thu được là bao nhiêu?' % (p, q, N, A, C),
              MIL(tot), [MIL(x) for x in [N * A, ch * A + ad * C, tot + 1000 * p, N * C] if x != tot],
              'Children \\(=%d\\), adults \\(=%d\\); \\(%d\\cdot %d+%d\\cdot %d=%s\\) thousand VND.' % (ch, ad, ad, A, ch, C, money(tot).replace(' ', '\\,')), 'Trẻ em \\(=%d\\), người lớn \\(=%d\\); \\(%d\\cdot %d+%d\\cdot %d=%s\\) nghìn đồng.' % (ch, ad, ad, A, ch, C, moneyv(tot).replace('.', '\\,')))

TF21 = [('If \\(\\dfrac{x}{2}=\\dfrac{y}{5}\\), then \\(\\dfrac{x}{2}=\\dfrac{x-y}{2-5}\\).', 'Nếu \\(\\dfrac{x}{2}=\\dfrac{y}{5}\\) thì \\(\\dfrac{x}{2}=\\dfrac{x-y}{2-5}\\).', True),
        ('When using the property, if we add the numerators we may subtract the denominators.', 'Khi dùng tính chất dãy tỉ số bằng nhau, nếu cộng các tử thì có thể trừ các mẫu.', False),
        ('If \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\) then \\(\\dfrac{a}{b}=\\dfrac{a+c}{b+d}\\) (when \\(b+d\\ne 0\\)).', 'Nếu \\(\\dfrac{a}{b}=\\dfrac{c}{d}\\) thì \\(\\dfrac{a}{b}=\\dfrac{a+c}{b+d}\\) (với \\(b+d\\ne 0\\)).', True),
        ('“\\(x, y, z\\) are proportional to 3, 4, 5” means \\(\\dfrac{x}{3}=\\dfrac{y}{4}=\\dfrac{z}{5}\\).', '“\\(x, y, z\\) tỉ lệ với 3, 4, 5” nghĩa là \\(\\dfrac{x}{3}=\\dfrac{y}{4}=\\dfrac{z}{5}\\).', True),
        ('If \\(\\dfrac{x}{3}=\\dfrac{y}{4}\\) then \\(\\dfrac{x}{3}=\\dfrac{x\\cdot y}{3\\cdot 4}\\).', 'Nếu \\(\\dfrac{x}{3}=\\dfrac{y}{4}\\) thì \\(\\dfrac{x}{3}=\\dfrac{x\\cdot y}{3\\cdot 4}\\).', False)]

def b21_tf_calc(r, lv):
    a, b = r.sample(range(2, 9), 2); k = r.randint(2, 9); ok = r.random() < .5; x = a * k if ok else b * k
    return dict(en='If \\(\\dfrac{x}{%d}=\\dfrac{y}{%d}\\) and \\(x+y=%d\\), then \\(x=%d\\).' % (a, b, (a + b) * k, x), vi='Nếu \\(\\dfrac{x}{%d}=\\dfrac{y}{%d}\\) và \\(x+y=%d\\) thì \\(x=%d\\).' % (a, b, (a + b) * k, x), ans=ok,
                ee='\\(\\dfrac{%d}{%d}=%d\\Rightarrow x=%d\\).' % ((a + b) * k, a + b, k, a * k), ev='\\(\\dfrac{%d}{%d}=%d\\Rightarrow x=%d\\).' % ((a + b) * k, a + b, k, a * k))

def b21_short(r, lv):
    q = b21_three(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('=')[1], ee=q['ee'], ev=q['ev'], hint=('Enter an integer.', 'Nhập một số nguyên.'))

def b21_short2(r, lv):
    q = b21_known(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L21_GROUPS = [[('mcq', b21_two), ('mcq', b21_three), ('mcq', b21_two)], [('tf', TFQ(TF21)), ('tf', b21_tf_calc)], [('short', b21_short), ('short', b21_short2)],
              [('mcq', b21_two), ('mcq', b21_three), ('mcq', b21_two)], [('mcq', b21_three), ('mcq', b21_share), ('mcq', b21_three)],
              [('mcq', b21_share), ('mcq', b21_known), ('mcq', b21_more)], [('mcq', b21_tickets), ('mcq', b21_more), ('mcq', b21_known)]]

# =====================================================================================================
# BÀI 22. ĐẠI LƯỢNG TỈ LỆ THUẬN
# =====================================================================================================
def kstr(k): return FR(k) if not term(k) else vn(k)

def b22_k(r, lv):
    k = PICK(r, [2, 3, 4, 5, 7, -2, -3, F(1, 2), F(3, 2), F(-1, 2), F(2, 3)]); k = F(k); x = PICK(r, [2, 4, 6, 8, 10, 12, -4, -6])
    y = k * x
    if y.denominator != 1: raise AssertionError
    return QF('\\(y\\) is directly proportional to \\(x\\). When \\(x=%d\\), \\(y=%d\\). The constant of proportionality of \\(y\\) with respect to \\(x\\) is' % (x, y),
              '\\(y\\) tỉ lệ thuận với \\(x\\). Khi \\(x=%d\\) thì \\(y=%d\\). Hệ số tỉ lệ của \\(y\\) đối với \\(x\\) là' % (x, y), kstr(k), [kstr(1 / k), kstr(-k), kstr(k + 1), str(int(x * y)) if abs(x * y) < 200 else kstr(k * 2)],
              '\\(k=\\dfrac{y}{x}=\\dfrac{%d}{%d}=%s\\).' % (y, x, num(k) if term(k) else FR(k)), '\\(k=\\dfrac{y}{x}=\\dfrac{%d}{%d}=%s\\).' % (y, x, kstr(k)))

def b22_value(r, lv):
    k = F(PICK(r, [2, 3, 4, 5, 6, 7, -3, F(5, 2), F(3, 4)])); x0 = PICK(r, [2, 4, 6, 8, 12]); y0 = k * x0
    if y0.denominator != 1: raise AssertionError
    find = PICK(r, ['y', 'x'])
    if find == 'y':
        x1 = PICK(r, [v for v in [3, 5, 10, 16, 20, -2, -8] if v != x0]); res = k * x1; q = ('Find \\(y\\) when \\(x=%d\\).' % x1, 'Tìm \\(y\\) khi \\(x=%d\\).' % x1)
        bads = [res + k, x1 * y0, res * 2, -res]
    else:
        x1 = PICK(r, [v for v in [3, 5, 10, 11, 20, -2] if v != x0]); y1 = k * x1; res = F(x1); q = ('Find \\(x\\) when \\(y=%s\\).' % vn(y1), 'Tìm \\(x\\) khi \\(y=%s\\).' % vn(y1))
        bads = [y1 * k, F(x1 + 1), -res, y1 / 2]
    good = '%s=%s' % (find, vn(res)) if term(res) else '%s=%s' % (find, FR(res))
    return QF('\\(y\\) is directly proportional to \\(x\\), and \\(y=%s\\) when \\(x=%d\\). %s' % (vn(y0), x0, q[0]), '\\(y\\) tỉ lệ thuận với \\(x\\), khi \\(x=%d\\) thì \\(y=%s\\). %s' % (x0, vn(y0), q[1]),
              good, ['%s=%s' % (find, vn(b) if term(b) else FR(b)) for b in bads],
              '\\(k=\\dfrac{%s}{%d}=%s\\), \\(y=%sx\\), so \\(%s\\).' % (vn(y0), x0, kstr(k), kstr(k), good), '\\(k=\\dfrac{%s}{%d}=%s\\), \\(y=%sx\\) nên \\(%s\\).' % (vn(y0), x0, kstr(k), kstr(k), good))

def b22_table(r, lv):
    xs = sorted(r.sample(range(1, 9), 3)); k = r.randint(2, 6); good = [k * x for x in xs]
    bads = [[k * x + 1 for x in xs], [k * xs[0], k * xs[1] + k, k * xs[2]], [60 // x if 60 % x == 0 else k * x + 2 for x in xs]]
    def row(ys): return '\\(y\\): %s' % ', '.join(map(str, ys))
    if any(b == good for b in bads): raise AssertionError
    return QF('For \\(x\\) = %s, which list of corresponding values of \\(y\\) shows that \\(y\\) is directly proportional to \\(x\\)?' % ', '.join(map(str, xs)), 'Với \\(x\\) lần lượt bằng %s, dãy giá trị tương ứng nào của \\(y\\) cho biết \\(y\\) tỉ lệ thuận với \\(x\\)?' % ', '.join(map(str, xs)), tx(row(good), row(good)), [tx(row(b), row(b)) for b in bads],
              'The ratio \\(\\dfrac{y}{x}\\) must be constant: here \\(%d\\).' % k, 'Tỉ số \\(\\dfrac{y}{x}\\) phải không đổi: ở đây bằng \\(%d\\).' % k)

WORD22 = [('A machine makes %(a)s toy cars in %(b)s hours. Working at the same rate, how many toy cars does it make in %(c)s hours?', 'Một máy làm được %(a)s ô tô đồ chơi trong %(b)s giờ. Với cùng năng suất, trong %(c)s giờ máy làm được bao nhiêu chiếc?', 'toy cars', 'chiếc', [2, 3, 4, 5], [F(30), F(35), F(40)], [6, 7, 8, 9, 10]),
          ('A pancake recipe uses %(a)s cups of milk for %(b)s cups of flour. How many cups of milk are needed for %(c)s cups of flour?', 'Công thức làm bánh dùng %(a)s cốc sữa cho %(b)s cốc bột. Cần bao nhiêu cốc sữa cho %(c)s cốc bột?', 'cups', 'cốc', [3, 6], [F(2, 3)], [9, 12, 15, 18]),
          ('%(b)s m of electric wire weigh %(a)s g. How much do %(c)s m of the same wire weigh (in grams)?', '%(b)s m dây điện nặng %(a)s g. %(c)s m dây cùng loại nặng bao nhiêu gam?', 'g', 'g', [2, 4, 5, 10], [F(25), F(30), F(40)], [7, 12, 15, 20, 25]),
          ('A cyclist rides %(a)s km in %(b)s hours at a constant speed. How far does she ride in %(c)s hours?', 'Một người đi xe đạp với vận tốc không đổi đi được %(a)s km trong %(b)s giờ. Trong %(c)s giờ người đó đi được bao nhiêu ki-lô-mét?', 'km', 'km', [2, 3, 4], [F(12), F(14), F(15)], [5, 6, 7])]

def b22_word(r, lv):
    t = PICK(r, WORD22); b = PICK(r, t[4]); u = PICK(r, t[5]); a = u * b; c = PICK(r, [x for x in t[6] if x != b]); res = u * c
    if a.denominator != 1 or res.denominator != 1: raise AssertionError
    a, res = int(a), int(res)
    return QF(E(t[0], a=a, b=b, c=c), V(t[1], a=a, b=b, c=c), '%d' % res, [str(x) for x in [a * b // c if a * b % c == 0 else res + 2, res + a, a + c, a * c]],
              'The two quantities are directly proportional: \\(\\dfrac{x}{%d}=\\dfrac{%d}{%d}\\Rightarrow x=%d\\) %s.' % (c, a, b, res, t[2]),
              'Hai đại lượng tỉ lệ thuận: \\(\\dfrac{x}{%d}=\\dfrac{%d}{%d}\\Rightarrow x=%d\\) %s.' % (c, a, b, res, t[3]))

def b22_divide(r, lv):
    ns = r.sample(['7A', '7B', '7C', '7D'], 3); s = [r.randint(30, 45) for _ in range(3)]; tot_s = sum(s); m = PICK(r, [2, 3, 4]); T = tot_s * m; i = r.randrange(3)
    return QF('Classes %s, %s, %s have %d, %d, %d students. They plant %d trees, the number of trees of each class being directly proportional to its number of students. How many trees does class %s plant?' % (ns[0], ns[1], ns[2], s[0], s[1], s[2], T, ns[i]),
              'Ba lớp %s, %s, %s có %d, %d, %d học sinh. Ba lớp trồng %d cây, số cây mỗi lớp tỉ lệ thuận với số học sinh. Lớp %s trồng bao nhiêu cây?' % (ns[0], ns[1], ns[2], s[0], s[1], s[2], T, ns[i]),
              str(s[i] * m), [str(x) for x in [s[(i + 1) % 3] * m, T // 3 if T % 3 == 0 else s[i] * m + 3, s[i] * m + m, s[i]]],
              '\\(\\dfrac{%d}{%d}=%d\\) trees per student; class %s: \\(%d\\cdot %d=%d\\).' % (T, tot_s, m, ns[i], s[i], m, s[i] * m), '\\(\\dfrac{%d}{%d}=%d\\) cây mỗi học sinh; lớp %s: \\(%d\\cdot %d=%d\\).' % (T, tot_s, m, ns[i], s[i], m, s[i] * m))

def b22_add(r, lv):
    k = r.randint(2, 6); x = r.randint(2, 9); d = r.randint(2, 6); nm = PICK(r, NAMES)
    return QF('\\(y=%dx\\). %s says: “If I add %d to \\(x\\), then \\(y\\) also increases by %d.” When \\(x\\) increases by %d, \\(y\\) actually increases by' % (k, nm, d, d, d),
              '\\(y=%dx\\). Bạn %s nói: “Nếu cộng thêm %d vào \\(x\\) thì \\(y\\) cũng tăng thêm %d.” Thực ra khi \\(x\\) tăng %d thì \\(y\\) tăng' % (k, nm, d, d, d),
              str(k * d), [str(d), str(k + d), str(k * x)], 'From \\(x=%d\\) to \\(x=%d\\): \\(y\\) goes from %d to %d, an increase of %d.' % (x, x + d, k * x, k * (x + d), k * d),
              'Từ \\(x=%d\\) đến \\(x=%d\\): \\(y\\) từ %d thành %d, tăng %d.' % (x, x + d, k * x, k * (x + d), k * d))

def b22_rev(r, lv):
    k = F(PICK(r, [2, 3, 4, 5, -2, F(1, 2), F(2, 3), -4]))
    return QF('\\(y\\) is directly proportional to \\(x\\) with constant \\(%s\\). Then \\(x\\) is directly proportional to \\(y\\) with constant' % FR(k), '\\(y\\) tỉ lệ thuận với \\(x\\) theo hệ số tỉ lệ \\(%s\\). Khi đó \\(x\\) tỉ lệ thuận với \\(y\\) theo hệ số tỉ lệ' % FR(k),
              FR(1 / k), [FR(k), FR(-k), FR(-1 / k)], '\\(y=kx\\Rightarrow x=\\dfrac{1}{k}y\\): the constant is \\(%s\\).' % FR(1 / k),
              '\\(y=kx\\Rightarrow x=\\dfrac{1}{k}y\\): hệ số tỉ lệ là \\(%s\\).' % FR(1 / k))

TF22 = [('If \\(y\\) is directly proportional to \\(x\\), the ratio \\(\\dfrac{y}{x}\\) is constant.', 'Nếu \\(y\\) tỉ lệ thuận với \\(x\\) thì tỉ số \\(\\dfrac{y}{x}\\) không đổi.', True),
        ('\\(y=5x\\) shows a direct proportion with constant 5.', '\\(y=5x\\) cho biết \\(y\\) tỉ lệ thuận với \\(x\\) theo hệ số tỉ lệ 5.', True),
        ('\\(y=x+3\\) shows a direct proportion.', '\\(y=x+3\\) cho biết \\(y\\) tỉ lệ thuận với \\(x\\).', False),
        ('If \\(y\\) is directly proportional to \\(x\\) and \\(x\\) doubles, then \\(y\\) doubles.', 'Nếu \\(y\\) tỉ lệ thuận với \\(x\\) và \\(x\\) tăng gấp đôi thì \\(y\\) tăng gấp đôi.', True),
        ('If \\(y\\) is directly proportional to \\(x\\) and \\(x\\) increases by 5, then \\(y\\) increases by 5.', 'Nếu \\(y\\) tỉ lệ thuận với \\(x\\) và \\(x\\) tăng thêm 5 thì \\(y\\) tăng thêm 5.', False),
        ('The cost of apples is directly proportional to their mass (same price per kilogram).', 'Số tiền mua táo tỉ lệ thuận với khối lượng táo (cùng giá mỗi ki-lô-gam).', True)]

def b22_tf_calc(r, lv):
    xs = sorted(r.sample(range(1, 9), 2)); k = r.randint(2, 6); ok = r.random() < .5; ys = [k * xs[0], k * xs[1] + (0 if ok else PICK(r, [1, 2, -1]))]
    return dict(en='The table \\(x\\): %d, %d; \\(y\\): %d, %d shows a direct proportion.' % (xs[0], xs[1], ys[0], ys[1]), vi='Bảng \\(x\\): %d, %d; \\(y\\): %d, %d cho biết \\(y\\) tỉ lệ thuận với \\(x\\).' % (xs[0], xs[1], ys[0], ys[1]), ans=ok,
                ee='\\(\\dfrac{%d}{%d}\\) and \\(\\dfrac{%d}{%d}\\) %s.' % (ys[0], xs[0], ys[1], xs[1], 'are equal' if ok else 'are not equal'), ev='\\(\\dfrac{%d}{%d}\\) và \\(\\dfrac{%d}{%d}\\) %s.' % (ys[0], xs[0], ys[1], xs[1], 'bằng nhau' if ok else 'không bằng nhau'))

def b22_short(r, lv):
    q = b22_word(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b22_short2(r, lv):
    k = r.randint(2, 9); x0 = r.randint(2, 9); x1 = r.randint(10, 20)
    return dict(en='\\(y\\) is directly proportional to \\(x\\); \\(y=%d\\) when \\(x=%d\\). Find \\(y\\) when \\(x=%d\\).' % (k * x0, x0, x1), vi='\\(y\\) tỉ lệ thuận với \\(x\\); khi \\(x=%d\\) thì \\(y=%d\\). Tìm \\(y\\) khi \\(x=%d\\).' % (x0, k * x0, x1),
                key=str(k * x1), ee='\\(k=%d\\), \\(y=%d\\cdot %d=%d\\).' % (k, k, x1, k * x1), ev='\\(k=%d\\), \\(y=%d\\cdot %d=%d\\).' % (k, k, x1, k * x1))

L22_GROUPS = [[('mcq', b22_k), ('mcq', b22_table), ('mcq', b22_k)], [('tf', TFQ(TF22)), ('tf', b22_tf_calc)], [('short', b22_short), ('short', b22_short2)],
              [('mcq', b22_k), ('mcq', b22_rev), ('mcq', b22_table)], [('mcq', b22_value), ('mcq', b22_table), ('mcq', b22_value)],
              [('mcq', b22_word), ('mcq', b22_value), ('mcq', b22_add)], [('mcq', b22_divide), ('mcq', b22_word), ('mcq', b22_divide)]]

# =====================================================================================================
# BÀI 23. ĐẠI LƯỢNG TỈ LỆ NGHỊCH
# =====================================================================================================
def b23_a(r, lv):
    x = PICK(r, [2, 3, 4, 5, 6, 8, 12, F('3.5'), F('2.5')]); y = PICK(r, [4, 5, 6, 10, 12, 15, 20, -3, -4]); a = F(x) * y
    if a.denominator != 1: raise AssertionError
    return QF('\\(y\\) is inversely proportional to \\(x\\). When \\(x=%s\\), \\(y=%d\\). The constant of proportionality is' % (vn(F(x)), y), '\\(y\\) tỉ lệ nghịch với \\(x\\). Khi \\(x=%s\\) thì \\(y=%d\\). Hệ số tỉ lệ là' % (vn(F(x)), y),
              str(int(a)), [vn(F(y) / F(x)) if term(F(y) / F(x)) else str(int(a) + 1), str(-int(a)), str(int(a) * 2), vn(F(x) + y)],
              '\\(a=x\\cdot y=%s\\cdot %s=%d\\).' % (num(F(x)), '(%d)' % y if y < 0 else y, a), '\\(a=x\\cdot y=%s\\cdot %s=%d\\).' % (vn(F(x)), '(%d)' % y if y < 0 else y, a))

def b23_value(r, lv):
    a = PICK(r, [24, 36, 48, 60, 72, 120, 90]); x0 = PICK(r, [d for d in [2, 3, 4, 5, 6, 8] if a % d == 0]); y0 = a // x0
    x1 = PICK(r, [d for d in [2, 3, 4, 5, 6, 8, 9, 10, 12, 15] if a % d == 0 and d != x0]); y1 = a // x1
    return QF('\\(y\\) is inversely proportional to \\(x\\), and \\(y=%d\\) when \\(x=%d\\). Find \\(y\\) when \\(x=%d\\).' % (y0, x0, x1), '\\(y\\) tỉ lệ nghịch với \\(x\\), khi \\(x=%d\\) thì \\(y=%d\\). Tìm \\(y\\) khi \\(x=%d\\).' % (x0, y0, x1),
              'y=%d' % y1, ['y=%s' % vn(v) for v in [F(y0 * x1, x0), F(a), F(y1 + 1), F(y0 + x1 - x0)] if term(v) and v != y1],
              '\\(a=%d\\cdot %d=%d\\); \\(y=\\dfrac{%d}{%d}=%d\\).' % (x0, y0, a, a, x1, y1), '\\(a=%d\\cdot %d=%d\\); \\(y=\\dfrac{%d}{%d}=%d\\).' % (x0, y0, a, a, x1, y1))

def b23_table(r, lv):
    a = PICK(r, [12, 24, 36, 48, 60]); xs = sorted(r.sample([d for d in range(1, 13) if a % d == 0], 3)); good = [a // x for x in xs]
    bads = [[x * 2 for x in xs], [a // xs[0], a // xs[1] + 1, a // xs[2]], [a - x for x in xs]]
    def row(ys): return '\\(y\\): %s' % ', '.join(map(str, ys))
    if any(b == good for b in bads): raise AssertionError
    return QF('For \\(x\\) = %s, which list of corresponding values of \\(y\\) shows that \\(y\\) is inversely proportional to \\(x\\)?' % ', '.join(map(str, xs)), 'Với \\(x\\) lần lượt bằng %s, dãy giá trị tương ứng nào của \\(y\\) cho biết \\(y\\) tỉ lệ nghịch với \\(x\\)?' % ', '.join(map(str, xs)), tx(row(good), row(good)), [tx(row(b), row(b)) for b in bads],
              'The product \\(x\\cdot y\\) must be constant: here \\(%d\\).' % a, 'Tích \\(x\\cdot y\\) phải không đổi: ở đây bằng \\(%d\\).' % a)

def b23_work(r, lv):
    n = PICK(r, [4, 6, 8, 10, 12, 15]); t = PICK(r, [3, 4, 5, 6, 8, 9, 10]); W = n * t
    t2 = PICK(r, [d for d in range(2, 16) if W % d == 0 and d != t]); n2 = W // t2
    ob = PICK(r, [('volunteers can clean a park', 'tình nguyện viên dọn sạch công viên', 'hours', 'giờ', 'volunteers', 'tình nguyện viên'), ('workers can build a wall', 'công nhân xây xong một bức tường', 'days', 'ngày', 'workers', 'công nhân'),
                  ('identical machines can print an order of books', 'máy in giống nhau in xong một đơn hàng sách', 'hours', 'giờ', 'machines', 'máy')])
    return QF('%d %s in %d %s. Working at the same rate, how many %s are needed to finish in %d %s?' % (n, ob[0], t, ob[2], ob[4], t2, ob[2]),
              '%d %s trong %d %s. Với cùng năng suất, cần bao nhiêu %s để làm xong trong %d %s?' % (n, ob[1], t, ob[3], ob[5], t2, ob[3]),
              str(n2), [str(x) for x in [n * t2 // t if n * t2 % t == 0 else n2 + 2, n + t - t2 if n + t - t2 > 0 else n2 + 3, n2 + 1, W]],
              'Number of %s and time are inversely proportional: \\(x\\cdot %d=%d\\cdot %d\\Rightarrow x=%d\\).' % (ob[4], t2, n, t, n2), 'Số %s và thời gian tỉ lệ nghịch: \\(x\\cdot %d=%d\\cdot %d\\Rightarrow x=%d\\).' % (ob[5], t2, n, t, n2))

def b23_food(r, lv):
    n = PICK(r, [20, 24, 30, 36, 40, 45, 60]); d = PICK(r, [10, 12, 15, 18, 20]); W = n * d
    k = PICK(r, [x for x in range(2, n // 4 + 1) if W % (n - x) == 0] + [x for x in range(2, n // 4 + 1) if W % (n + x) == 0])
    more = (W % (n + k) == 0) and r.random() < .5 if W % (n - k) == 0 else True
    n2 = n + k if more else n - k
    if W % n2: raise AssertionError
    d2 = W // n2
    return QF('A summer camp has enough food for %d students for %d days. %s How many days will the food last? (everyone eats the same amount each day)' % (n, d, '%d more students join the camp.' % k if more else '%d students drop out.' % k),
              'Một trại hè có đủ lương thực cho %d học sinh trong %d ngày. %s Số lương thực đó đủ dùng trong bao nhiêu ngày? (mỗi người ăn như nhau mỗi ngày)' % (n, d, 'Có thêm %d học sinh tham gia.' % k if more else 'Có %d học sinh không tham gia.' % k),
              str(d2), [str(x) for x in [d + k if not more else d - k, d * n2 // n if d * n2 % n == 0 else d2 + 2, d2 + 1, d2 - 1]],
              '\\(x\\cdot %d=%d\\cdot %d\\Rightarrow x=%d\\) days.' % (n2, n, d, d2), '\\(x\\cdot %d=%d\\cdot %d\\Rightarrow x=%d\\) ngày.' % (n2, n, d, d2))

def b23_speed(r, lv):
    v = PICK(r, [30, 40, 45, 50, 60]); t = PICK(r, [2, 3, 4, 6]); D = v * t; v2 = PICK(r, [x for x in [20, 30, 36, 40, 45, 48, 50, 60, 72, 75, 80, 90] if term(F(D, x)) and len(num(F(D, x))) <= 4 and x != v]); t2 = F(D, v2)
    return QF('A car travels from A to B at %d km/h in %d hours. How long does the trip take at %d km/h?' % (v, t, v2), 'Một ô tô đi từ A đến B với vận tốc %d km/h hết %d giờ. Nếu đi với vận tốc %d km/h thì hết bao lâu?' % (v, t, v2),
              '%s\\text{ h}' % vn(t2), ['%s\\text{ h}' % vn(x) for x in [F(t * v2, v) if term(F(t * v2, v)) else t2 + 1, t2 + 1, F(t), F(D, 100) * 2] if term(x)],
              'Speed and time are inversely proportional: \\(%d\\cdot %d=%d\\cdot x\\Rightarrow x=%s\\).' % (v, t, v2, num(t2)), 'Vận tốc và thời gian tỉ lệ nghịch: \\(%d\\cdot %d=%d\\cdot x\\Rightarrow x=%s\\).' % (v, t, v2, vn(t2)))

def b23_divide(r, lv):
    d = sorted(r.sample([2, 3, 4, 5, 6], 3)); inv = [F(1, x) for x in d]; L = math.lcm(*d); w = [L // x for x in d]; s = sum(w)
    m = PICK(r, [2, 3, 4, 5]); T = s * m; i = r.randrange(3)
    return QF('Three teams with the same productivity do equal amounts of work in %d, %d and %d days respectively. Altogether the three teams have %d workers. How many workers does the team that needs %d days have?' % (d[0], d[1], d[2], T, d[i]),
              'Ba đội làm ba khối lượng công việc như nhau, lần lượt hết %d, %d, %d ngày (năng suất mỗi người như nhau). Ba đội có tổng cộng %d công nhân. Đội làm xong trong %d ngày có bao nhiêu công nhân?' % (d[0], d[1], d[2], T, d[i]),
              str(w[i] * m), [str(w[j] * m) for j in range(3) if j != i] + [str(T // 3) if T % 3 == 0 else str(w[i] * m + 1), str(d[i] * m)],
              'Workers are inversely proportional to days: \\(%d x=%d y=%d z\\Rightarrow\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}=\\dfrac{%d}{%d}=%d\\).' % (d[0], d[1], d[2], w[0], w[1], w[2], T, s, m),
              'Số công nhân tỉ lệ nghịch với số ngày: \\(%d x=%d y=%d z\\Rightarrow\\dfrac{x}{%d}=\\dfrac{y}{%d}=\\dfrac{z}{%d}=\\dfrac{%d}{%d}=%d\\).' % (d[0], d[1], d[2], w[0], w[1], w[2], T, s, m))

def b23_formula(r, lv):
    m = PICK(r, [2, 3, 4, 5, 6]); t = PICK(r, [6, 9, 12, 18, 24, 27]); a = m * t
    return QF('Using %d identical machines, a printing job takes %d hours. Which formula connects the time \\(t\\) (hours) and the number of machines \\(m\\)?' % (m, t), 'Dùng %d máy in giống nhau thì in xong một đơn hàng trong %d giờ. Công thức nào liên hệ thời gian \\(t\\) (giờ) và số máy \\(m\\)?' % (m, t),
              't=\\dfrac{%d}{m}' % a, ['t=%dm' % a, 't=\\dfrac{m}{%d}' % a, 't=\\dfrac{%d}{m}' % t],
              '\\(t\\cdot m=%d\\cdot %d=%d\\).' % (t, m, a), '\\(t\\cdot m=%d\\cdot %d=%d\\).' % (t, m, a))

TF23 = [('If two quantities are inversely proportional and one increases, the other decreases.', 'Nếu hai đại lượng tỉ lệ nghịch và một đại lượng tăng thì đại lượng kia giảm.', True),
        ('If two quantities are inversely proportional and one increases, the other also increases.', 'Nếu hai đại lượng tỉ lệ nghịch và một đại lượng tăng thì đại lượng kia cũng tăng.', False),
        ('\\(x=\\dfrac{45}{y}\\) shows an inverse proportion.', '\\(x=\\dfrac{45}{y}\\) cho biết \\(x\\) tỉ lệ nghịch với \\(y\\).', True),
        ('To find the constant of an inverse proportion, we divide \\(y\\) by \\(x\\).', 'Để tìm hệ số tỉ lệ nghịch, ta chia \\(y\\) cho \\(x\\).', False),
        ('If \\(y\\) is inversely proportional to \\(x\\) and \\(x\\) doubles, then \\(y\\) is halved.', 'Nếu \\(y\\) tỉ lệ nghịch với \\(x\\) và \\(x\\) tăng gấp đôi thì \\(y\\) giảm một nửa.', True),
        ('For a fixed distance, the travel time is inversely proportional to the speed.', 'Trên cùng một quãng đường, thời gian đi tỉ lệ nghịch với vận tốc.', True)]

def b23_tf_calc(r, lv):
    a = PICK(r, [24, 36, 48, 60]); xs = sorted(r.sample([d for d in range(1, 13) if a % d == 0], 2)); ok = r.random() < .5; ys = [a // xs[0], a // xs[1] + (0 if ok else 1)]
    return dict(en='The table \\(x\\): %d, %d; \\(y\\): %d, %d shows an inverse proportion.' % (xs[0], xs[1], ys[0], ys[1]), vi='Bảng \\(x\\): %d, %d; \\(y\\): %d, %d cho biết \\(y\\) tỉ lệ nghịch với \\(x\\).' % (xs[0], xs[1], ys[0], ys[1]), ans=ok,
                ee='Products: %d and %d.' % (xs[0] * ys[0], xs[1] * ys[1]), ev='Các tích: %d và %d.' % (xs[0] * ys[0], xs[1] * ys[1]))

def b23_short(r, lv):
    q = b23_work(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b23_short2(r, lv):
    q = b23_value(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0][2:], ee=q['ee'], ev=q['ev'], hint=('Enter an integer.', 'Nhập một số nguyên.'))

L23_GROUPS = [[('mcq', b23_a), ('mcq', b23_table), ('mcq', b23_a)], [('tf', TFQ(TF23)), ('tf', b23_tf_calc)], [('short', b23_short), ('short', b23_short2)],
              [('mcq', b23_a), ('mcq', b23_formula), ('mcq', b23_table)], [('mcq', b23_value), ('mcq', b23_table), ('mcq', b23_value)],
              [('mcq', b23_work), ('mcq', b23_speed), ('mcq', b23_food)], [('mcq', b23_divide), ('mcq', b23_food), ('mcq', b23_work)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
