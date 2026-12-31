# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương V. Dữ liệu và biểu đồ (Bài 18–20).
Biểu đồ tĩnh hai bản nhãn (chart_g8.CHART8_Q); bảng trong đề: chart_g8.TABLE_Q."""
from fractions import Fraction as F
from sp_g9 import tx, pick_opts, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g8c import E, V, nopt
from chart_g8 import CHART8_Q, TABLE_Q


def Q(en, vi, good, bads, ee, ev, fig=None):
    d = dict(en=en, vi=vi, opts=[good] + list(bads), ans=0, ee=ee, ev=ev)
    assert len(d['opts']) == 4 and len(set(d['opts'])) == 4
    if fig: d['fig'] = fig
    return d

def T2(p): return tx(*p)

SCHOOLS = ['Nguyen Du', 'Le Loi', 'Tran Phu', 'Quang Trung', 'Ly Thuong Kiet', 'Chu Van An', 'Le Quy Don', 'Pham Kiet']
SCHV = {'Nguyen Du': 'Nguyễn Du', 'Le Loi': 'Lê Lợi', 'Tran Phu': 'Trần Phú', 'Quang Trung': 'Quang Trung', 'Ly Thuong Kiet': 'Lý Thường Kiệt',
        'Chu Van An': 'Chu Văn An', 'Le Quy Don': 'Lê Quý Đôn', 'Pham Kiet': 'Phạm Kiệt'}

def sch(r):
    e = PICK(r, SCHOOLS); return '%s Secondary School' % e, 'trường THCS %s' % SCHV[e]

def grp(r):
    g, c = r.randint(1, 6), r.choice('ABCDE')
    return 'Group %d of class 8%s' % (g, c), 'Nhóm %d lớp 8%s' % (g, c)

# =====================================================================================================
# BÀI 18. THU THẬP VÀ PHÂN LOẠI DỮ LIỆU
# =====================================================================================================
DT = dict(disc=('discrete numerical data', 'số liệu rời rạc'), cont=('continuous numerical data', 'số liệu liên tục'),
          ord=('non-numerical data that can be ordered', 'dữ liệu không là số, có thể sắp thứ tự'),
          nord=('non-numerical data that cannot be ordered', 'dữ liệu không là số, không thể sắp thứ tự'))
ITEMS = [  # (en, vi, loại)
 ('the number of siblings of each student', 'số anh chị em ruột của mỗi học sinh', 'disc'),
 ('the number of books each student read last month', 'số cuốn sách mỗi học sinh đọc trong tháng trước', 'disc'),
 ('the number of goals scored in each match', 'số bàn thắng trong mỗi trận đấu', 'disc'),
 ('the number of students in each class', 'sĩ số của mỗi lớp', 'disc'),
 ('the number of cars passing the school gate each hour', 'số ô tô đi qua cổng trường mỗi giờ', 'disc'),
 ('the heights of the students in a class (cm)', 'chiều cao (cm) của các học sinh trong lớp', 'cont'),
 ('the masses of newborn babies (kg)', 'cân nặng (kg) của các em bé sơ sinh', 'cont'),
 ('the time each student spends on a phone per day (minutes)', 'thời gian (phút) mỗi học sinh dùng điện thoại trong ngày', 'cont'),
 ('the daily rainfall in Hue (mm)', 'lượng mưa (mm) hằng ngày ở Huế', 'cont'),
 ('the time students wait in line at the canteen (minutes)', 'thời gian (phút) học sinh xếp hàng ở căng tin', 'cont'),
 ('the noon temperatures in Da Nang (°C)', 'nhiệt độ (°C) lúc 12 giờ trưa ở Đà Nẵng', 'cont'),
 ('the levels of satisfaction: very satisfied, satisfied, not satisfied', 'mức độ hài lòng: rất hài lòng, hài lòng, không hài lòng', 'ord'),
 ('the academic results: excellent, good, pass, fail', 'kết quả học tập: tốt, khá, đạt, chưa đạt', 'ord'),
 ('the T-shirt sizes S, M, L, XL', 'cỡ áo S, M, L, XL', 'ord'),
 ('how often students exercise: never, sometimes, often, always', 'mức độ tập thể dục: không bao giờ, thỉnh thoảng, thường xuyên, luôn luôn', 'ord'),
 ('the favorite colors of the students', 'màu sắc yêu thích của các học sinh', 'nord'),
 ('the provinces where the students were born', 'tỉnh nơi các học sinh sinh ra', 'nord'),
 ('the favorite sports of the students', 'môn thể thao yêu thích của các học sinh', 'nord'),
 ('the means of transport students use to get to school', 'phương tiện học sinh dùng để đến trường', 'nord'),
 ('the brands of the phones used by the teachers', 'hãng điện thoại các thầy cô đang dùng', 'nord')]

def b18_type(r, lv):
    e, v, k = PICK(r, ITEMS); o = [k] + [x for x in DT if x != k]
    why = dict(disc=('It is obtained by counting, so it is discrete numerical data.', 'Có được bằng cách đếm nên là số liệu rời rạc.'),
               cont=('It is obtained by measuring, so it can take any value in an interval: continuous numerical data.', 'Có được bằng cách đo, có thể nhận mọi giá trị trong một khoảng: số liệu liên tục.'),
               ord=('The values are words, but they have a natural order.', 'Giá trị là chữ nhưng có thứ tự tự nhiên.'),
               nord=('The values are words with no natural order.', 'Giá trị là chữ và không có thứ tự tự nhiên.'))[k]
    return Q('Which type of data is %s?' % e, 'Dữ liệu về %s thuộc loại nào?' % v, T2(DT[o[0]]), [T2(DT[x]) for x in o[1:]], why[0], why[1])

METH = dict(ques=('a questionnaire (direct)', 'lập phiếu hỏi (trực tiếp)'), obs=('observation (direct)', 'quan sát (trực tiếp)'),
            exp=('an experiment (direct)', 'làm thí nghiệm (trực tiếp)'), src=('collecting from available sources (indirect)', 'thu thập từ nguồn có sẵn (gián tiếp)'))
SCEN = [('find the favorite subjects of the students in your class', 'tìm hiểu môn học yêu thích của các bạn trong lớp', 'ques'),
        ('find out how students in your grade spend their weekend', 'tìm hiểu các bạn trong khối dùng thời gian cuối tuần thế nào', 'ques'),
        ('count the vehicles passing the school gate from 6:30 to 7:00', 'đếm số xe đi qua cổng trường từ 6 giờ 30 đến 7 giờ', 'obs'),
        ('record the colors of the cars in a parking lot', 'ghi lại màu của các ô tô trong một bãi đỗ xe', 'obs'),
        ('find how long ice cubes take to melt at room temperature', 'tìm thời gian các viên đá tan ở nhiệt độ phòng', 'exp'),
        ('record how many times a coin lands heads in 50 tosses', 'ghi lại số lần đồng xu ra mặt ngửa khi tung 50 lần', 'exp'),
        ('find the population of the provinces of Vietnam in 2024', 'tìm dân số các tỉnh của Việt Nam năm 2024', 'src'),
        ('find the gold medals Vietnam won at recent SEA Games', 'tìm số huy chương vàng của Việt Nam ở các kì SEA Games gần đây', 'src'),
        ('find the average monthly temperature in Hanoi last year', 'tìm nhiệt độ trung bình các tháng năm ngoái ở Hà Nội', 'src')]

def b18_method(r, lv):
    e, v, k = PICK(r, SCEN); o = [k] + [x for x in METH if x != k]
    return Q('Which way of collecting data is most suitable to %s?' % e, 'Cách thu thập dữ liệu nào phù hợp nhất để %s?' % v,
             T2(METH[o[0]]), [T2(METH[x]) for x in o[1:]],
             'Suitable method: %s.' % METH[k][0], 'Cách phù hợp: %s.' % METH[k][1])

def b18_which(r, lv):
    k = PICK(r, list(DT)); good = PICK(r, [x for x in ITEMS if x[2] == k])
    bads = r.sample([x for x in ITEMS if x[2] != k], 3)
    ge, gv = grp(r)
    return Q('%s collected the data below. Which of them is %s?' % (ge, DT[k][0]), '%s thu thập các dữ liệu dưới đây. Dữ liệu nào là %s?' % (gv, DT[k][1]),
             T2(good[:2]), [T2(b[:2]) for b in bads],
             '%s: %s.' % (good[0][0].upper() + good[0][1:], DT[k][0]), '%s: %s.' % (good[1][0].upper() + good[1][1:], DT[k][1]))

SAMP = [(('the favorite sport of the students of a school', 'môn thể thao yêu thích của học sinh toàn trường'),
         ('ask 10 randomly chosen students from every class', 'hỏi 10 học sinh chọn ngẫu nhiên ở mỗi lớp'),
         [('ask only the members of the football club', 'chỉ hỏi các thành viên câu lạc bộ bóng đá'), ('ask only the students of class 8A', 'chỉ hỏi học sinh lớp 8A'), ('ask only the boys of grade 9', 'chỉ hỏi các bạn nam khối 9')]),
        (('the average time students of a school spend on homework', 'thời gian làm bài tập về nhà trung bình của học sinh toàn trường'),
         ('ask students chosen at random from all grades', 'hỏi các học sinh chọn ngẫu nhiên ở tất cả các khối'),
         [('ask only students in the library after school', 'chỉ hỏi các bạn ở thư viện sau giờ học'), ('ask only the class monitors', 'chỉ hỏi các lớp trưởng'), ('ask only students of grade 6', 'chỉ hỏi học sinh khối 6')]),
        (('how residents of a ward travel to work', 'phương tiện người dân trong một phường dùng để đi làm'),
         ('ask people chosen at random from every residential group', 'hỏi những người chọn ngẫu nhiên ở mọi tổ dân phố'),
         [('ask people waiting at one bus stop', 'hỏi những người đang chờ ở một trạm xe buýt'), ('ask people in one car park', 'hỏi những người trong một bãi đỗ ô tô'), ('ask only the cyclists in a park', 'chỉ hỏi những người đạp xe trong công viên')]),
        (('the favorite drink of students at the canteen', 'đồ uống học sinh yêu thích ở căng tin'),
         ('ask students chosen at random at different times of the week', 'hỏi các học sinh chọn ngẫu nhiên vào nhiều thời điểm trong tuần'),
         [('ask only the students buying milk tea', 'chỉ hỏi các bạn đang mua trà sữa'), ('ask only one table of friends', 'chỉ hỏi một bàn các bạn thân'), ('ask only on one hot afternoon', 'chỉ hỏi vào một buổi chiều nắng nóng')])]

def b18_sample(r, lv):
    (te, tv), g, bads = PICK(r, SAMP)
    ge, gv = grp(r)
    return Q('%s wants to find out %s. Which sample is the most representative?' % (ge, te), '%s muốn tìm hiểu %s. Cách chọn mẫu nào có tính đại diện nhất?' % (gv, tv),
             T2(g), [T2(b) for b in bads],
             'A representative sample is chosen at random from the whole population, not from one special group.',
             'Mẫu đại diện được chọn ngẫu nhiên từ toàn bộ đối tượng, không chỉ từ một nhóm đặc biệt.')

def b18_invalid(r, lv):
    kind = r.choice(['pct', 'score', 'age'])
    if kind == 'pct':
        n = r.randint(4, 5); vals = [r.randint(5, 40) for _ in range(n - 1)]; bad = 100 - sum(vals) + r.choice([10, 15, 20])
        vals.append(bad)
        cats = r.sample([('Football', 'Bóng đá'), ('Badminton', 'Cầu lông'), ('Swimming', 'Bơi'), ('Chess', 'Cờ vua'), ('Basketball', 'Bóng rổ')], n)
        fig = TABLE_Q([('Sport', 'Môn'), ('Percentage', 'Tỉ lệ')], [[c, '%d%%' % v] for c, v in zip(cats, vals)])
        ge, gv = grp(r)
        return Q(ge + ' made a table of the percentages of students choosing each sport (each student chose one sport). Why is the table not reasonable?',
                 gv + ' lập bảng tỉ lệ học sinh chọn mỗi môn thể thao (mỗi bạn chọn đúng một môn). Vì sao bảng không hợp lí?',
                 tx('The percentages add up to %d%%, not 100%%' % sum(vals), 'Tổng các tỉ lệ là %d%%, khác 100%%' % sum(vals)),
                 [tx('Football has the largest percentage', 'Bóng đá có tỉ lệ lớn nhất'), tx('Some percentages are less than 20%', 'Có tỉ lệ nhỏ hơn 20%'), tx('The sports are not ordered', 'Các môn không được sắp thứ tự')],
                 'The total must be 100%%, but it is %d%%.' % sum(vals), 'Tổng phải bằng 100%%, nhưng ở đây là %d%%.' % sum(vals), fig)
    if kind == 'score':
        vals = [r.randint(4, 10) for _ in range(5)]; i = r.randrange(5); vals[i] = r.choice([11, 12, 15])
        names = r.sample(['An', 'Mai', 'Chi', 'Nam', 'Lan', 'Khoa', 'Linh', 'Minh'], 5)
        fig = TABLE_Q([('Student', 'Học sinh')] + names, [[('Math score (out of 10)', 'Điểm Toán (thang 10)')] + vals])
        ge, gv = grp(r)
        return Q(ge + ' recorded the math scores (out of 10) of five students. Which value is not reasonable?',
                 gv + ' ghi lại điểm Toán (thang điểm 10) của năm bạn. Giá trị nào không hợp lí?',
                 tx('%s\'s score %d' % (names[i], vals[i]), 'Điểm %d của %s' % (vals[i], names[i])),
                 [tx('%s\'s score %d' % (names[j], vals[j]), 'Điểm %d của %s' % (vals[j], names[j])) for j in range(5) if j != i][:3],
                 'A score out of 10 cannot be greater than 10.', 'Điểm theo thang 10 không thể lớn hơn 10.', fig)
    vals = [r.randint(12, 15) for _ in range(5)]; i = r.randrange(5); vals[i] = r.choice([3, 41, 113])
    names = r.sample(['An', 'Mai', 'Chi', 'Nam', 'Lan', 'Khoa', 'Linh', 'Minh'], 5)
    fig = TABLE_Q([('Student (grade 8)', 'Học sinh (lớp 8)')] + names, [[('Age', 'Tuổi')] + vals])
    ge, gv = grp(r)
    return Q(ge + ' recorded the ages of five grade 8 students (table). Which value is not reasonable?', gv + ' ghi lại tuổi của năm học sinh lớp 8 (bảng). Giá trị nào không hợp lí?',
             tx('%s: %d years old' % (names[i], vals[i]), '%s: %d tuổi' % (names[i], vals[i])),
             [tx('%s: %d years old' % (names[j], vals[j]), '%s: %d tuổi' % (names[j], vals[j])) for j in range(5) if j != i][:3],
             'Grade 8 students are about 13–14 years old; %d is not reasonable.' % vals[i], 'Học sinh lớp 8 khoảng 13–14 tuổi; %d không hợp lí.' % vals[i], fig)

QS = [('How many brothers and sisters do you have?', 'Bạn có bao nhiêu anh chị em ruột?', 'disc'), ('How tall are you (cm)?', 'Bạn cao bao nhiêu xentimét?', 'cont'),
      ('How many minutes do you use your phone each day?', 'Mỗi ngày bạn dùng điện thoại bao nhiêu phút?', 'cont'), ('What is your favorite color?', 'Màu bạn thích nhất là màu gì?', 'nord'),
      ('How do you get to school?', 'Bạn đến trường bằng phương tiện gì?', 'nord'), ('How satisfied are you with the canteen (very / quite / not)?', 'Bạn hài lòng với căng tin ở mức nào (rất / khá / không)?', 'ord'),
      ('How many books did you borrow from the library this term?', 'Học kì này bạn mượn bao nhiêu cuốn sách ở thư viện?', 'disc'), ('How long do you wait in line at the canteen (minutes)?', 'Bạn xếp hàng ở căng tin bao lâu (phút)?', 'cont'),
      ('Which club do you join?', 'Bạn tham gia câu lạc bộ nào?', 'nord'), ('How heavy is your school bag (kg)?', 'Cặp sách của bạn nặng bao nhiêu kilôgam?', 'cont')]

def b18_project(r, lv):
    e, v, k = PICK(r, QS)
    return Q('<b>Campus Data Detective.</b> A survey asks: “%s” What type of data will the answers be?' % e,
             '<b>Thám tử dữ liệu học đường.</b> Phiếu khảo sát có câu hỏi: “%s” Câu trả lời thu được thuộc loại dữ liệu nào?' % v,
             T2(DT[k]), [T2(DT[x]) for x in DT if x != k], 'The answers are %s.' % DT[k][0], 'Câu trả lời là %s.' % DT[k][1])

def b18_tf_type(r, lv):
    e, v, k = PICK(r, ITEMS); c = PICK(r, [k, k] + [x for x in DT if x != k])
    return dict(en='The data on %s are %s.' % (e, DT[c][0]), vi='Dữ liệu về %s là %s.' % (v, DT[c][1]), ans=c == k,
                ee='They are %s.' % DT[k][0], ev='Đây là %s.' % DT[k][1])

TFM = [('Reading the population figures in a statistical yearbook is an indirect way of collecting data.', 'Đọc số liệu dân số trong niên giám thống kê là cách thu thập dữ liệu gián tiếp.', True),
       ('Interviewing classmates is a direct way of collecting data.', 'Phỏng vấn các bạn trong lớp là cách thu thập dữ liệu trực tiếp.', True),
       ('Counting the bicycles in the school parking lot is an indirect way of collecting data.', 'Đếm số xe đạp trong nhà xe của trường là cách thu thập dữ liệu gián tiếp.', False),
       ('Data taken from the internet are always reliable.', 'Dữ liệu lấy từ Internet luôn đáng tin cậy.', False),
       ('Surveying only the members of the chess club gives a representative sample of the whole school.', 'Chỉ khảo sát các thành viên câu lạc bộ cờ vua cho một mẫu đại diện cho toàn trường.', False),
       ('Measured data such as heights and masses are continuous numerical data.', 'Dữ liệu có được nhờ đo như chiều cao, cân nặng là số liệu liên tục.', True),
       ('Counted data such as the number of students are discrete numerical data.', 'Dữ liệu có được nhờ đếm như số học sinh là số liệu rời rạc.', True)]

def b18_tf_method(r, lv):
    e, v, a = PICK(r, TFM)
    return dict(en=e, vi=v, ans=a, ee='Direct: observation, questionnaire, interview, experiment. Indirect: available sources. A representative sample is chosen at random.',
                ev='Trực tiếp: quan sát, lập phiếu hỏi, phỏng vấn, làm thí nghiệm. Gián tiếp: từ nguồn có sẵn. Mẫu đại diện được chọn ngẫu nhiên.')

def b18_short_count(r, lv):
    k = r.choice(['disc', 'cont']); its = r.sample(ITEMS, 6); n = sum(1 for x in its if x[2] == k)
    le = '; '.join('(%d) %s' % (i + 1, x[0]) for i, x in enumerate(its)); lvv = '; '.join('(%d) %s' % (i + 1, x[1]) for i, x in enumerate(its))
    ids = ', '.join('(%d)' % (i + 1) for i, x in enumerate(its) if x[2] == k) or 'none'
    return dict(en='How many of the following data sets are %s? %s.' % (DT[k][0], le), vi='Có bao nhiêu dãy dữ liệu là %s trong các dãy sau? %s.' % (DT[k][1], lvv),
                key=str(n), ee='They are %s.' % ids, ev='Đó là %s.' % ids.replace('none', 'không có'))

def b18_short_missing(r, lv):
    n = r.randint(32, 45); a, b, c = r.randint(5, 12), r.randint(5, 12), r.randint(4, 10); d = n - a - b - c
    if d <= 0: raise AssertionError
    return dict(en=E('A class of %(n)s students each chose one favorite subject: %(a)s chose Math, %(b)s chose English, %(c)s chose Literature and the rest chose Science. How many chose Science?', n=n, a=a, b=b, c=c),
                vi=V('Lớp có %(n)s học sinh, mỗi bạn chọn đúng một môn yêu thích: %(a)s bạn chọn Toán, %(b)s bạn chọn Tiếng Anh, %(c)s bạn chọn Ngữ văn, các bạn còn lại chọn Khoa học tự nhiên. Có bao nhiêu bạn chọn Khoa học tự nhiên?', n=n, a=a, b=b, c=c),
                key=str(d), ee='%d − %d − %d − %d = %d.' % (n, a, b, c, d), ev='%d − %d − %d − %d = %d.' % (n, a, b, c, d))

L18_GROUPS = [[('mcq', b18_type), ('mcq', b18_method), ('mcq', b18_which)], [('tf', b18_tf_type), ('tf', b18_tf_method)], [('short', b18_short_count), ('short', b18_short_missing)],
              [('mcq', b18_type), ('mcq', b18_method), ('mcq', b18_type)], [('mcq', b18_which), ('mcq', b18_which), ('mcq', b18_method)],
              [('mcq', b18_sample), ('mcq', b18_invalid), ('mcq', b18_sample)], [('mcq', b18_project), ('mcq', b18_invalid), ('mcq', b18_project)]]

# =====================================================================================================
# BÀI 19. BIỂU DIỄN DỮ LIỆU BẰNG BẢNG, BIỂU ĐỒ
# =====================================================================================================
CK = dict(line=('line graph', 'biểu đồ đoạn thẳng'), pie=('pie chart', 'biểu đồ hình quạt tròn'), col=('column chart (bar chart)', 'biểu đồ cột'),
          dcol=('double column chart', 'biểu đồ cột kép'), pict=('pictogram', 'biểu đồ tranh'))
PURP = [('show how the temperature in a city changed during a day', 'biểu diễn sự thay đổi nhiệt độ của một thành phố trong ngày', 'line'),
        ('show how the number of tourists to Ha Long changed from 2018 to 2024', 'biểu diễn sự thay đổi số khách du lịch đến Hạ Long từ năm 2018 đến 2024', 'line'),
        ('show the percentage of each means of transport out of all students', 'biểu diễn tỉ lệ phần trăm mỗi loại phương tiện trên tổng số học sinh', 'pie'),
        ('show what part of a family budget is spent on each item', 'biểu diễn mỗi khoản chi chiếm bao nhiêu phần của ngân sách gia đình', 'pie'),
        ('compare the numbers of students in the clubs of a school', 'so sánh số học sinh ở các câu lạc bộ của trường', 'col'),
        ('compare the rice output of five provinces in one year', 'so sánh sản lượng lúa của năm tỉnh trong một năm', 'col'),
        ('compare the numbers of boys and girls in each class of grade 8', 'so sánh số học sinh nam và nữ ở mỗi lớp khối 8', 'dcol'),
        ('compare the scores of two classes in four competitions', 'so sánh điểm của hai lớp trong bốn cuộc thi', 'dcol'),
        ('show young children the numbers of each kind of fruit in a basket with pictures', 'biểu diễn số quả mỗi loại trong giỏ bằng hình ảnh cho trẻ nhỏ dễ xem', 'pict')]

def b19_choice(r, lv):
    e, v, k = PICK(r, PURP); o = [k] + r.sample([x for x in CK if x != k], 3)
    return Q('Which chart is the most suitable to %s?' % e, 'Loại biểu đồ nào phù hợp nhất để %s?' % v, T2(CK[o[0]]), [T2(CK[x]) for x in o[1:]],
             'Line graph: change over time; pie chart: parts of a whole; column chart: compare categories; double column chart: compare two groups.',
             'Đoạn thẳng: thay đổi theo thời gian; hình quạt tròn: các phần của một tổng thể; cột: so sánh các nhóm; cột kép: so sánh hai đối tượng.')

FRUIT = [('Apple', 'Táo'), ('Mango', 'Xoài'), ('Banana', 'Chuối'), ('Orange', 'Cam'), ('Durian', 'Sầu riêng'), ('Lychee', 'Vải')]
SPORT = [('Football', 'Bóng đá'), ('Badminton', 'Cầu lông'), ('Swimming', 'Bơi'), ('Chess', 'Cờ vua'), ('Basketball', 'Bóng rổ'), ('Table tennis', 'Bóng bàn')]
CLUB = [('Robotics', 'Rô-bốt'), ('Singing', 'Hát'), ('Math', 'Toán'), ('Art', 'Vẽ')]
MON = [('January', 'T1'), ('February', 'T2'), ('March', 'T3'), ('April', 'T4'), ('May', 'T5'), ('June', 'T6'), ('July', 'T7'), ('August', 'T8'), ('September', 'T9'), ('October', 'T10'), ('November', 'T11'), ('December', 'T12')]
_FULL = {m[0] for m in MON}
def ab(c): return c[:3] if c in _FULL else c
MONL = dict(MON); MONV = {e: v for e, v in MON}

def pict_fig(cats, vals, unit, te, tv):
    return CHART8_Q('pict', dict(cats=[c[0] for c in cats], vals=vals, unit=unit, key='= %d students' % unit, title=te),
                    dict(cats=[c[1] for c in cats], vals=vals, unit=unit, key='= %d học sinh' % unit, title=tv), px=380)

def b19_pict(r, lv):
    unit = PICK(r, [2, 4, 10]); cats = r.sample(FRUIT, 4); vals = [unit * r.randint(2, 6) + (unit // 2 if r.random() < .4 else 0) for _ in cats]
    i = r.randrange(4)
    se, sv = sch(r)
    return Q('The pictogram shows the favorite fruits of some students of %s. How many students chose %s?' % (se, cats[i][0].lower()),
             'Biểu đồ tranh cho biết loại quả yêu thích của một nhóm học sinh %s. Có bao nhiêu bạn chọn %s?' % (sv, cats[i][1].lower()),
             str(vals[i]), [str(x) for x in dict.fromkeys([vals[i] // unit + (1 if vals[i] % unit else 0), vals[i] + unit, vals[i] - unit // 2 if vals[i] % unit == 0 else vals[i] + unit // 2, vals[i] * 2]) if x != vals[i] and x > 0][:3],
             'Each symbol stands for %d students (half a symbol: %d), so %s: %d.' % (unit, unit // 2, cats[i][0].lower(), vals[i]),
             'Mỗi biểu tượng ứng với %d học sinh (nửa biểu tượng: %d), nên %s: %d.' % (unit, unit // 2, cats[i][1].lower(), vals[i]),
             pict_fig(cats, vals, unit, 'Favorite fruits', 'Loại quả yêu thích'))

def bar_fig(cats, vals, xe, xv, ye, yv, te, tv):
    return CHART8_Q('bar', dict(cats=[ab(c[0]) for c in cats], vals=vals, xlab=xe, ylab=ye, title=te), dict(cats=[c[1] for c in cats], vals=vals, xlab=xv, ylab=yv, title=tv))

def b19_bar(r, lv):
    cats = r.sample(SPORT, 5); vals = r.sample(range(8, 40), 5); i = r.randrange(5)
    fig = bar_fig(cats, vals, 'Sport', 'Môn', 'Students', 'Số học sinh', 'Favorite sports', 'Môn thể thao yêu thích')
    se, sv = sch(r)
    if r.random() < .5:
        return Q('The column chart shows the favorite sports of grade 8 students of %s. How many students chose %s?' % (se, cats[i][0].lower()), 'Biểu đồ cột cho biết môn thể thao yêu thích của học sinh khối 8 %s. Có bao nhiêu bạn chọn %s?' % (sv, cats[i][1].lower()),
                 str(vals[i]), [str(x) for x in r.sample([v for v in vals if v != vals[i]], 3)], 'Read the height of the %s column: %d.' % (cats[i][0].lower(), vals[i]),
                 'Đọc chiều cao cột %s: %d.' % (cats[i][1].lower(), vals[i]), fig)
    j = vals.index(max(vals))
    return Q('The column chart shows the favorite sports of grade 8 students of %s. Which sport was chosen by the most students?' % se, 'Biểu đồ cột cho biết môn thể thao yêu thích của học sinh khối 8 %s. Môn nào được nhiều bạn chọn nhất?' % sv,
             T2(cats[j]), [T2(cats[k]) for k in r.sample([k for k in range(5) if k != j], 3)], 'The tallest column: %s (%d).' % (cats[j][0], vals[j]), 'Cột cao nhất: %s (%d).' % (cats[j][1], vals[j]), fig)

def b19_tally(r, lv):
    L = 'RSMA'; seq = [r.choice(L) for _ in range(r.randint(18, 24))]; c = r.choice(L); n = seq.count(c)
    if n < 2: raise AssertionError
    names = dict(R=('Robotics', 'Rô-bốt'), S=('Singing', 'Hát'), M=('Math', 'Toán'), A=('Art', 'Vẽ'))
    return Q('Students registered for clubs (R: Robotics, S: Singing, M: Math, A: Art): %s. How many students registered for the %s club?' % (', '.join(seq), names[c][0]),
             'Các bạn đăng kí câu lạc bộ (R: Rô-bốt, S: Hát, M: Toán, A: Vẽ): %s. Có bao nhiêu bạn đăng kí câu lạc bộ %s?' % (', '.join(seq), names[c][1]),
             str(n), [str(x) for x in dict.fromkeys([n + 1, n - 1, seq.count(PICK(r, [x for x in L if x != c])), n + 2]) if x != n and x > 0][:3],
             'Count the letter %s: %d times.' % (c, n), 'Đếm chữ %s: %d lần.' % (c, n))

def b19_pct(r, lv):
    N = PICK(r, [200, 400, 500, 600, 800, 1200]); p = PICK(r, [5, 10, 15, 20, 25, 30, 35, 40, 45])
    if N * p % 100: raise AssertionError
    m, mv = PICK(r, [('walk', 'đi bộ'), ('cycle', 'đi xe đạp'), ('take the bus', 'đi xe buýt'), ('are taken by motorbike', 'được chở bằng xe máy')])
    n = N * p // 100
    return Q('A pie chart shows that %d%% of the %d students of a school %s to school. How many students is that?' % (p, N, m),
             'Biểu đồ hình quạt tròn cho biết %d%% trong %d học sinh của trường %s đến trường. Đó là bao nhiêu học sinh?' % (p, N, mv),
             str(n), [str(x) for x in dict.fromkeys([N // p if N % p == 0 else n + 10, n * 2, n + 20, n - 10]) if x != n and x > 0][:3],
             '%d%% × %d = %d.' % (p, N, n), '%d%% · %d = %d.' % (p, N, n))

def b19_topct(r, lv):
    N = PICK(r, [20, 25, 40, 50]); st = N // __import__('math').gcd(N, 100); a = st * r.randint(1, max(1, N // 2 // st))
    p = a * 100 // N
    return Q('In a class of %d students, %d students chose chess. What percentage should the chess sector show in a pie chart?' % (N, a),
             'Lớp có %d học sinh, %d bạn chọn cờ vua. Trên biểu đồ hình quạt tròn, hình quạt "cờ vua" ứng với bao nhiêu phần trăm?' % (N, a),
             '%d\\%%' % p, ['%s\\%%' % vn(x) for x in dict.fromkeys([a, F(a * 100, N + 10), p * 2, 100 - p]) if x != p and x > 0][:3],
             '\\(\\dfrac{%d}{%d}\\cdot 100\\%% = %d\\%%\\).' % (a, N, p), '\\(\\dfrac{%d}{%d}\\cdot 100\\%% = %d\\%%\\).' % (a, N, p))

def dbar_fig(cats, v1, v2, names, xe, xv, ye, yv, te, tv):
    return CHART8_Q('dbar', dict(cats=[c[0] for c in cats], v1=v1, v2=v2, names=[n[0] for n in names], xlab=xe, ylab=ye, title=te),
                    dict(cats=[c[1] for c in cats], v1=v1, v2=v2, names=[n[1] for n in names], xlab=xv, ylab=yv, title=tv))

CLS = [('8A', '8A'), ('8B', '8B'), ('8C', '8C'), ('8D', '8D')]

def b19_dbar(r, lv):
    v1 = [r.randint(14, 24) for _ in CLS]; v2 = [r.randint(14, 24) for _ in CLS]; i = r.randrange(4)
    fig = dbar_fig(CLS, v1, v2, [('Boys', 'Nam'), ('Girls', 'Nữ')], 'Class', 'Lớp', 'Students', 'Số học sinh', 'Students of grade 8', 'Học sinh khối 8')
    se, sv = sch(r); w = r.choice(['tot', 'b', 'g', 'diff'])
    tot = v1[i] + v2[i]; good = dict(tot=tot, b=v1[i], g=v2[i], diff=abs(v1[i] - v2[i]))[w]
    qe = dict(tot='how many students are there in class %s', b='how many boys are there in class %s', g='how many girls are there in class %s', diff='what is the difference between the numbers of boys and girls in class %s')[w] % CLS[i][0]
    qv = dict(tot='lớp %s có bao nhiêu học sinh', b='lớp %s có bao nhiêu học sinh nam', g='lớp %s có bao nhiêu học sinh nữ', diff='số học sinh nam và nữ của lớp %s chênh lệch bao nhiêu')[w] % CLS[i][1]
    ex = dict(tot=('Boys + girls: %d + %d = %d.' % (v1[i], v2[i], tot), 'Nam + nữ: %d + %d = %d.' % (v1[i], v2[i], tot)),
              b=('Read the first column of %s: %d.' % (CLS[i][0], v1[i]), 'Đọc cột thứ nhất của lớp %s: %d.' % (CLS[i][1], v1[i])),
              g=('Read the second column of %s: %d.' % (CLS[i][0], v2[i]), 'Đọc cột thứ hai của lớp %s: %d.' % (CLS[i][1], v2[i])),
              diff=('|%d − %d| = %d.' % (v1[i], v2[i], good), '|%d − %d| = %d.' % (v1[i], v2[i], good)))[w]
    return Q('The double column chart shows the students of grade 8 of %s. According to the chart, %s?' % (se, qe), 'Biểu đồ cột kép cho biết số học sinh khối 8 %s. Theo biểu đồ, %s?' % (sv, qv),
             str(good), [str(x) for x in dict.fromkeys([tot, v1[i], v2[i], abs(v1[i] - v2[i]), tot + 2, v1[i] + 1]) if x != good][:3], ex[0], ex[1], fig)

def line_fig(cats, vals, xe, xv, ye, yv, te, tv):
    return CHART8_Q('line', dict(cats=[ab(c[0]) for c in cats], vals=vals, xlab=xe, ylab=ye, title=te), dict(cats=[c[1] for c in cats], vals=vals, xlab=xv, ylab=yv, title=tv))

def b19_line(r, lv):
    s = r.randrange(0, 7); ms = MON[s:s + 6]; vals = [r.randint(20, 60) for _ in ms]; i = r.randrange(6)
    fig = line_fig(ms, vals, 'Month', 'Tháng', 'Books', 'Số sách', 'Books borrowed from the library', 'Số sách thư viện cho mượn')
    se, sv = sch(r)
    return Q('The line graph shows the books borrowed from the library of %s. How many books were borrowed in %s?' % (se, ms[i][0]), 'Biểu đồ đoạn thẳng cho biết số sách thư viện %s cho mượn. Tháng %s thư viện cho mượn bao nhiêu cuốn sách?' % (sv, ms[i][1][1:]),
             str(vals[i]), r.sample([str(v) for v in dict.fromkeys(vals + [vals[i] + 5, vals[i] - 5]) if v != vals[i]], 3),
             'Read the point above %s: %d.' % (ms[i][0], vals[i]), 'Đọc điểm ứng với tháng %s: %d.' % (ms[i][1][1:], vals[i]), fig)

TF19 = [('A line graph is suitable for showing how a quantity changes over time.', 'Biểu đồ đoạn thẳng phù hợp để biểu diễn sự thay đổi của một đại lượng theo thời gian.', True),
        ('A pie chart is suitable for showing the parts of a whole as percentages.', 'Biểu đồ hình quạt tròn phù hợp để biểu diễn các phần của một tổng thể theo tỉ lệ phần trăm.', True),
        ('A double column chart compares two sets of data on the same categories.', 'Biểu đồ cột kép dùng để so sánh hai bộ dữ liệu theo cùng các nhóm.', True),
        ('In a pie chart, the percentages of all sectors add up to 100%.', 'Trong biểu đồ hình quạt tròn, tổng tỉ lệ phần trăm của các hình quạt bằng 100%.', True),
        ('A pie chart is the best choice for showing how the temperature changes from hour to hour.', 'Biểu đồ hình quạt tròn là lựa chọn tốt nhất để biểu diễn nhiệt độ thay đổi theo từng giờ.', False),
        ('In a pictogram, every symbol must stand for exactly one object.', 'Trong biểu đồ tranh, mỗi biểu tượng luôn phải ứng với đúng một đối tượng.', False),
        ('A column chart cannot be used for data about favorite colors.', 'Không thể dùng biểu đồ cột cho dữ liệu về màu sắc yêu thích.', False)]

def b19_tf(r, lv):
    e, v, a = PICK(r, TF19)
    return dict(en=e, vi=v, ans=a, ee='Line graph: changes over time; pie chart: parts of a whole (total 100%); column charts: compare categories; a pictogram symbol can stand for several objects.',
                ev='Đoạn thẳng: thay đổi theo thời gian; hình quạt tròn: các phần của tổng thể (tổng 100%); biểu đồ cột: so sánh các nhóm; một biểu tượng có thể ứng với nhiều đối tượng.')

def b19_tf_pct(r, lv):
    N = PICK(r, [200, 400, 500]); p = PICK(r, [10, 15, 20, 25, 30, 35]); n = N * p // 100; ok = r.random() < .5
    c = n if ok else PICK(r, [n + 10, n * 2, p])
    return dict(en='%d%% of %d students is %d students.' % (p, N, c), vi='%d%% của %d học sinh là %d học sinh.' % (p, N, c), ans=c == n,
                ee='%d%% × %d = %d.' % (p, N, n), ev='%d%% · %d = %d.' % (p, N, n))

def b19_short_pct(r, lv):
    N = PICK(r, [300, 400, 500, 600]); p = PICK(r, [12, 15, 18, 24, 35, 42]); n = N * p // 100
    if N * p % 100: raise AssertionError
    return dict(en='A school has %d students; %d%% of them walk to school. How many students walk to school?' % (N, p),
                vi='Trường có %d học sinh, trong đó %d%% đi bộ đến trường. Có bao nhiêu học sinh đi bộ đến trường?' % (N, p),
                key=str(n), ee='%d%% × %d = %d.' % (p, N, n), ev='%d%% · %d = %d.' % (p, N, n))

def b19_short_tally(r, lv):
    q = b19_tally(r, lv); good = q['opts'][0]
    return dict(en=q['en'], vi=q['vi'], key=good, ee=q['ee'], ev=q['ev'])

L19_GROUPS = [[('mcq', b19_choice), ('mcq', b19_pict), ('mcq', b19_bar)], [('tf', b19_tf), ('tf', b19_tf_pct)], [('short', b19_short_pct), ('short', b19_short_tally)],
              [('mcq', b19_choice), ('mcq', b19_pict), ('mcq', b19_bar)], [('mcq', b19_choice), ('mcq', b19_line), ('mcq', b19_dbar)],
              [('mcq', b19_tally), ('mcq', b19_topct), ('mcq', b19_dbar)], [('mcq', b19_pct), ('mcq', b19_topct), ('mcq', b19_pct)]]

# =====================================================================================================
# BÀI 20. PHÂN TÍCH SỐ LIỆU THỐNG KÊ DỰA VÀO BIỂU ĐỒ
# =====================================================================================================
TR = dict(up=('it increased steadily', 'tăng dần'), down=('it decreased steadily', 'giảm dần'), updown=('it increased, then decreased', 'tăng rồi giảm'),
          downup=('it decreased, then increased', 'giảm rồi tăng'), flat=('it stayed the same', 'không đổi'))

def _series(r, k, n=6):
    while True:
        if k == 'up': v = sorted(r.sample(range(20, 90), n))
        elif k == 'down': v = sorted(r.sample(range(20, 90), n), reverse=True)
        elif k == 'updown':
            m = r.randint(2, n - 3); a = sorted(r.sample(range(20, 90), n)); v = a[:m] + [a[-1]] + sorted(a[m:-1], reverse=True)
        else:
            m = r.randint(2, n - 3); a = sorted(r.sample(range(20, 90), n), reverse=True); v = a[:m] + [a[-1]] + sorted(a[m:-1])
        return v

def b20_trend(r, lv):
    k = r.choice(['up', 'down', 'updown', 'downup']); s = r.randrange(0, 7); ms = MON[s:s + 6]; v = _series(r, k)
    what = PICK(r, [(('Revenue (million dong)', 'Doanh thu (triệu đồng)'), ('Monthly revenue of a shop', 'Doanh thu hằng tháng của cửa hàng')),
                    (('Visitors (hundreds)', 'Khách (trăm lượt)'), ('Visitors to a museum', 'Khách tham quan bảo tàng')),
                    (('Rainfall (mm)', 'Lượng mưa (mm)'), ('Monthly rainfall', 'Lượng mưa hằng tháng'))])
    fig = line_fig(ms, v, 'Month', 'Tháng', what[0][0], what[0][1], what[1][0], what[1][1])
    o = [k] + [x for x in ('up', 'down', 'updown', 'downup', 'flat') if x != k][:3]
    return Q('The line graph shows the %s. Which statement best describes the trend from %s to %s?' % (what[1][0].lower(), ms[0][0], ms[-1][0]),
             'Biểu đồ đoạn thẳng biểu diễn %s. Nhận xét nào mô tả đúng xu hướng từ tháng %s đến tháng %s?' % (what[1][1].lower(), ms[0][1][1:], ms[-1][1][1:]),
             T2(TR[o[0]]), [T2(TR[x]) for x in o[1:]], 'Follow the points from left to right: %s.' % TR[k][0], 'Đi theo các điểm từ trái sang phải: %s.' % TR[k][1], fig)

def b20_change(r, lv):
    s = r.randrange(0, 7); ms = MON[s:s + 6]; v = [r.randint(4, 30) * 10 for _ in ms]; i = r.randrange(5)
    a, b = v[i], v[i + 1]
    if a == b: raise AssertionError
    fig = line_fig(ms, v, 'Month', 'Tháng', 'Revenue (million dong)', 'Doanh thu (triệu đồng)', 'Monthly revenue of a shop', 'Doanh thu hằng tháng của cửa hàng')
    d = b - a; we, wv = ('increase', 'tăng') if d > 0 else ('decrease', 'giảm')
    return Q('According to the line graph, by how many million dong did the revenue change from %s to %s?' % (ms[i][0], ms[i + 1][0]),
             'Theo biểu đồ, doanh thu tháng %s so với tháng %s thay đổi bao nhiêu triệu đồng?' % (ms[i + 1][1][1:], ms[i][1][1:]),
             tx('an %s of %d' % (we, abs(d)) if we == 'increase' else 'a %s of %d' % (we, abs(d)), '%s %d' % (wv, abs(d))),
             [tx('an increase of %d' % abs(d) if d < 0 else 'a decrease of %d' % abs(d), ('tăng' if d < 0 else 'giảm') + ' %d' % abs(d)),
              tx('an %s of %d' % (we, abs(d) + 10) if we == 'increase' else 'a %s of %d' % (we, abs(d) + 10), '%s %d' % (wv, abs(d) + 10)),
              tx('no change', 'không đổi')],
             '%d − %d = %d.' % (b, a, d), '%d − %d = %d.' % (b, a, d), fig)

def b20_pctinc(r, lv):
    while True:
        a = PICK(r, [20, 25, 40, 50, 80, 100, 200]); p = PICK(r, [10, 20, 25, 30, 40, 50, 60, 75])
        if a * p % 100 == 0: break
    b = a + a * p // 100
    s = r.randrange(0, 11); ms = MON[s:s + 2]
    fig = bar_fig(ms, [a, b], 'Month', 'Tháng', 'Bicycles sold', 'Số xe bán được', 'Bicycles sold by a shop', 'Số xe đạp cửa hàng bán được')
    return Q('According to the column chart, by what percentage did the number of bicycles sold increase from %s to %s?' % (ms[0][0], ms[1][0]),
             'Theo biểu đồ cột, số xe bán được tháng %s tăng bao nhiêu phần trăm so với tháng %s?' % (ms[1][1][1:], ms[0][1][1:]),
             '%d\\%%' % p, ['%s\\%%' % vn(x) for x in dict.fromkeys([b - a, F((b - a) * 100, b), p + 10, F(b * 100, a)]) if x != p][:3],
             '\\(\\dfrac{%d-%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (b, a, a, p), '\\(\\dfrac{%d-%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (b, a, a, p), fig)

def b20_gap(r, lv):
    subs = [('Math', 'Toán'), ('English', 'Tiếng Anh'), ('Science', 'KHTN'), ('History', 'Lịch sử')]
    v1 = [r.randint(5, 10) * 10 for _ in subs]; v2 = [r.randint(5, 10) * 10 for _ in subs]
    gaps = [abs(a - b) for a, b in zip(v1, v2)]
    if gaps.count(max(gaps)) > 1: raise AssertionError
    j = gaps.index(max(gaps))
    fig = dbar_fig(subs, v1, v2, [('Class 8A', 'Lớp 8A'), ('Class 8B', 'Lớp 8B')], 'Subject', 'Môn', 'Students passing (%)', 'Tỉ lệ đạt (%)', 'Pass rates of two classes', 'Tỉ lệ đạt của hai lớp')
    se, sv = sch(r)
    return Q('The double column chart shows the pass rates of classes 8A and 8B of %s. In which subject is the difference between the two classes the largest?' % se,
             'Biểu đồ cột kép cho biết tỉ lệ đạt của lớp 8A và 8B %s. Ở môn nào chênh lệch giữa hai lớp lớn nhất?' % sv,
             T2(subs[j]), [T2(subs[k]) for k in range(4) if k != j], 'Differences: %s; the largest is %s.' % (', '.join('%d' % g for g in gaps), subs[j][0]),
             'Chênh lệch: %s; lớn nhất ở môn %s.' % (', '.join('%d' % g for g in gaps), subs[j][1]), fig)

def b20_total(r, lv):
    cats = r.sample(SPORT, 4); vals = [r.randint(3, 15) for _ in cats]; t = sum(vals)
    c = r.choice('ABCDE'); se, sv = sch(r)
    fig = bar_fig(cats, vals, 'Sport', 'Môn', 'Students', 'Số học sinh', 'Sports chosen by class 8' + c, 'Môn thể thao lớp 8' + c + ' chọn')
    return Q('Each student of class 8%s of %s chose exactly one sport. According to the column chart, how many students are there in the class?' % (c, se),
             'Mỗi học sinh lớp 8%s %s chọn đúng một môn thể thao. Theo biểu đồ cột, lớp có bao nhiêu học sinh?' % (c, sv),
             str(t), [str(x) for x in dict.fromkeys([t + 2, t - 3, max(vals) * 4, t + 5]) if x != t][:3],
             '%s = %d.' % (' + '.join(map(str, vals)), t), '%s = %d.' % (' + '.join(map(str, vals)), t), fig)

def b20_pie(r, lv):
    while True:
        p = [r.randint(2, 9) * 5 for _ in range(3)]
        if sum(p) < 95: break
    p.append(100 - sum(p)); cats = [('Food', 'Ăn uống'), ('Education', 'Học tập'), ('Transport', 'Đi lại'), ('Other', 'Khác')]
    M = PICK(r, [10, 12, 15, 20, 24]); i = r.randrange(4); m = F(M * p[i], 100)
    fig = CHART8_Q('pie', dict(cats=[c[0] for c in cats], pcts=p, title='Monthly spending of a family'), dict(cats=[c[1] for c in cats], pcts=p, title='Chi tiêu hằng tháng của một gia đình'))
    ce = ['food', 'education', 'transport', 'other items'][i]; cv = ['ăn uống', 'học tập', 'đi lại', 'các khoản khác'][i]
    return Q(E('The pie chart shows how a family spends %(M)s million dong a month. How many million dong do they spend on %(c)s?', M=M, c=ce),
             V('Biểu đồ hình quạt tròn cho biết cách một gia đình chi tiêu %(M)s triệu đồng mỗi tháng. Họ chi bao nhiêu triệu đồng cho %(c)s?', M=M, c=cv),
             vn(m), [vn(x) for x in dict.fromkeys([F(p[i], 10), m + 1, F(M * p[(i + 1) % 4], 100), m * 2]) if x != m][:3],
             E('%(p)s%% × %(M)s = %(m)s million dong.', p=p[i], M=M, m=m), V('%(p)s%% · %(M)s = %(m)s triệu đồng.', p=p[i], M=M, m=m), fig)

MIS = [('the vertical axis does not start at 0, so small differences look large', 'trục đứng không bắt đầu từ 0 nên chênh lệch nhỏ trông rất lớn'),
       ('the columns are colored', 'các cột được tô màu'), ('the horizontal axis shows months', 'trục ngang ghi các tháng'), ('the title is written in bold', 'tiêu đề được in đậm')]

def b20_mis(r, lv):
    a = r.randint(80, 95); b = a + r.randint(2, 5); s = r.randrange(0, 11); ms = MON[s:s + 2]
    return Q('A column chart shows sales of %d (%s) and %d (%s), but its vertical axis starts at %d, so the %s column looks several times taller. Why is the chart misleading?' % (a, ms[0][0], b, ms[1][0], a - 2, ms[1][0]),
             'Một biểu đồ cột biểu diễn doanh số %d (tháng %s) và %d (tháng %s), nhưng trục đứng bắt đầu từ %d nên cột tháng %s trông cao gấp nhiều lần. Vì sao biểu đồ gây hiểu nhầm?' % (a, ms[0][1][1:], b, ms[1][1][1:], a - 2, ms[1][1][1:]),
             T2(MIS[0]), [T2(x) for x in MIS[1:]], 'The real increase is only %d (about %d%%).' % (b - a, round((b - a) * 100 / a)), 'Thực tế chỉ tăng %d (khoảng %d%%).' % (b - a, round((b - a) * 100 / a)))

def b20_tf(r, lv):
    s = r.randrange(0, 7); ms = MON[s:s + 6]; k = r.choice(['up', 'down', 'updown', 'downup']); v = _series(r, k)
    j = v.index(max(v)); ok = r.random() < .5; jj = j if ok else PICK(r, [x for x in range(6) if x != j])
    fig = line_fig(ms, v, 'Month', 'Tháng', 'Visitors (hundreds)', 'Khách (trăm lượt)', 'Visitors to a museum', 'Khách tham quan bảo tàng')
    return dict(en='According to the line graph, the museum had the most visitors in %s.' % ms[jj][0], vi='Theo biểu đồ, bảo tàng đông khách nhất vào tháng %s.' % ms[jj][1][1:],
                ans=jj == j, ee='The highest point is at %s (%d hundred).' % (ms[j][0], v[j]), ev='Điểm cao nhất ở tháng %s (%d trăm lượt).' % (ms[j][1][1:], v[j]), fig=fig)

def b20_tf_pct(r, lv):
    a = PICK(r, [40, 50, 80, 100, 200]); p = PICK(r, [10, 20, 25, 50]); b = a + a * p // 100; ok = r.random() < .5
    c = p if ok else PICK(r, [b - a, p * 2, F((b - a) * 100, b)])
    if c == p: ok = True
    return dict(en=E('Sales rose from %(a)s to %(b)s, an increase of %(c)s%%.', a=a, b=b, c=c), vi=V('Doanh số tăng từ %(a)s lên %(b)s, tức là tăng %(c)s%%.', a=a, b=b, c=c), ans=ok,
                ee='(%d − %d) : %d × 100%% = %d%%.' % (b, a, a, p), ev='(%d − %d) : %d · 100%% = %d%%.' % (b, a, a, p))

def b20_short_pct(r, lv):
    a = PICK(r, [20, 40, 50, 80, 120, 200, 250]); p = PICK(r, [5, 10, 15, 20, 25, 30, 40, 60])
    if a * p % 100: raise AssertionError
    b = a + a * p // 100
    return dict(en='The number of students joining the reading club rose from %d to %d. By what percentage did it increase?' % (a, b),
                vi='Số học sinh tham gia câu lạc bộ đọc sách tăng từ %d lên %d. Số học sinh đã tăng bao nhiêu phần trăm?' % (a, b),
                key=str(p), ee='(%d − %d) : %d × 100%% = %d%%.' % (b, a, a, p), ev='(%d − %d) : %d · 100%% = %d%%.' % (b, a, a, p))

def b20_short_total(r, lv):
    q = b20_total(r, lv)
    return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], fig=q['fig'])

L20_GROUPS = [[('mcq', b20_trend), ('mcq', b20_total), ('mcq', b20_gap)], [('tf', b20_tf), ('tf', b20_tf_pct)], [('short', b20_short_pct), ('short', b20_short_total)],
              [('mcq', b20_total), ('mcq', b20_trend), ('mcq', b20_total)], [('mcq', b20_trend), ('mcq', b20_change), ('mcq', b20_gap)],
              [('mcq', b20_pctinc), ('mcq', b20_pie), ('mcq', b20_change)], [('mcq', b20_mis), ('mcq', b20_pie), ('mcq', b20_pctinc)]]
