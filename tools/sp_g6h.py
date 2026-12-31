# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 9. Dữ liệu và xác suất thực nghiệm (Bài 38–43).
Bám theo TLTA Toán 6 (2026), Lesson 38–43. Biểu đồ tranh, cột, cột kép vẽ bằng chart_g8 (Q8).
Đồng xu: Mức 1 mặt ngửa (N) / mặt sấp (S); Mức 2–3 heads (H) / tails (T). Xác suất thực nghiệm ghi phân số tối giản."""
from fractions import Fraction as Fr
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from chart_g8 import CHART8_Q, TABLE_Q

def QF(en, vi, good, bads, ee, ev, fig=None):
    q = Q4(en, vi, good, bads, ee, ev)
    if fig: q['fig'] = fig
    return q
def nb(g, c):
    """3 phương án nhiễu (số) khác nhau, dương, khác đáp án."""
    out = []
    for x in list(c) + [g + 1, g + 2, g - 1, g + 3, g - 2, g + 4]:
        if x != g and x not in out and x > 0: out.append(x)
    return [str(x) for x in out[:3]]
def FR(x):
    x = Fr(x); return str(x.numerator) if x.denominator == 1 else '\\dfrac{%d}{%d}' % (x.numerator, x.denominator)
def DEC(x):
    s = ('%.4f' % float(x)).rstrip('0').rstrip('.'); return s.replace('.', '{,}')
def lw(x): return x if x in ('English', 'Tiếng Anh') else x.lower()
def lo(c): return (lw(c[0]), lw(c[1]))
def TFX(lst):
    def f(r, lv):
        e, v, a, ee, ev = PICK(r, lst)
        return dict(en=e, vi=v, ans=a, ee=ee, ev=ev)
    return f
def SH(q, key, hint=None):
    d = dict(en=q['en'], vi=q['vi'], key=key, ee=q['ee'], ev=q['ev'])
    if 'fig' in q: d['fig'] = q['fig']
    if hint: d['hint'] = hint
    return d

FRUIT = [('Apple', 'Táo'), ('Banana', 'Chuối'), ('Orange', 'Cam'), ('Mango', 'Xoài'), ('Grape', 'Nho'), ('Durian', 'Sầu riêng')]
SPORT = [('Football', 'Bóng đá'), ('Badminton', 'Cầu lông'), ('Swimming', 'Bơi'), ('Basketball', 'Bóng rổ'), ('Chess', 'Cờ vua'), ('Table tennis', 'Bóng bàn')]
PET = [('Dog', 'Chó'), ('Cat', 'Mèo'), ('Fish', 'Cá'), ('Bird', 'Chim'), ('Rabbit', 'Thỏ')]
TRANS = [('Walking', 'Đi bộ'), ('Bicycle', 'Xe đạp'), ('Motorbike', 'Xe máy'), ('Bus', 'Xe buýt'), ('Car', 'Ô tô')]
COLOR = [('Red', 'Đỏ'), ('Blue', 'Xanh dương'), ('Green', 'Xanh lá'), ('Yellow', 'Vàng'), ('Purple', 'Tím')]
CLUB = [('Art', 'Mĩ thuật'), ('Music', 'Âm nhạc'), ('Science', 'Khoa học'), ('Sports', 'Thể thao'), ('Chess', 'Cờ vua'), ('English', 'Tiếng Anh')]
SUBJ = [('Math', 'Toán'), ('Literature', 'Ngữ văn'), ('English', 'Tiếng Anh'), ('Science', 'Khoa học tự nhiên'), ('History', 'Lịch sử')]
DAYS = [('Monday', 'Thứ Hai'), ('Tuesday', 'Thứ Ba'), ('Wednesday', 'Thứ Tư'), ('Thursday', 'Thứ Năm'), ('Friday', 'Thứ Sáu')]
TOPICS = [(FRUIT, ('favorite fruit', 'loại quả yêu thích')), (SPORT, ('favorite sport', 'môn thể thao yêu thích')), (PET, ('favorite pet', 'vật nuôi yêu thích')),
          (TRANS, ('way of traveling to school', 'cách đến trường')), (COLOR, ('favorite color', 'màu yêu thích')), (CLUB, ('favorite club', 'câu lạc bộ yêu thích'))]
CLS = ['6A', '6B', '6C', '6D', '6E']

# =====================================================================================================
# BÀI 38. DỮ LIỆU VÀ THU THẬP DỮ LIỆU
# =====================================================================================================
NUM = [('the height of each student', 'chiều cao của mỗi học sinh'), ('the number of siblings of each student', 'số anh chị em ruột của mỗi học sinh'), ('the mass of each school bag', 'khối lượng cặp sách của mỗi bạn'),
       ('the number of books each student read last month', 'số sách mỗi bạn đọc trong tháng trước'), ('the time (in minutes) each student spends reading each day', 'thời gian (phút) mỗi bạn đọc sách mỗi ngày'),
       ('the shoe size of each student', 'cỡ giày của mỗi bạn'), ('the daily temperature in a week', 'nhiệt độ mỗi ngày trong một tuần'), ('the score of each student in a math test', 'điểm kiểm tra Toán của mỗi bạn')]
NON = [('the favorite subject of each student', 'môn học yêu thích của mỗi bạn'), ('the type of pet each student has', 'loại vật nuôi của mỗi bạn'), ('the eye color of each student', 'màu mắt của mỗi bạn'),
       ('the way each student travels to school', 'cách đến trường của mỗi bạn'), ('the favorite color of each student', 'màu yêu thích của mỗi bạn'), ('the name of each student', 'tên của mỗi học sinh'),
       ('the province where each student was born', 'tỉnh nơi mỗi bạn sinh ra'), ('the favorite fruit of each student', 'loại quả yêu thích của mỗi bạn')]

def b38_type(r, lv):
    k = PICK(r, ['num', 'non'])
    g = PICK(r, NUM if k == 'num' else NON); bads = r.sample(NON if k == 'num' else NUM, 3)
    return Q4('Which of the following is %s data?' % ('numerical' if k == 'num' else 'non-numerical'), 'Dữ liệu nào sau đây %s?' % ('là số (số liệu)' if k == 'num' else 'không phải là số'),
              tx(*g), [tx(*b) for b in bads], 'Numerical data are numbers (counts or measurements); non-numerical data are words (names, colors, kinds).',
              'Dữ liệu là số: các số đếm hoặc đo được; dữ liệu không phải là số: tên gọi, màu sắc, loại…')

METH = {'obs': ('observation', 'quan sát'), 'sur': ('a survey (questionnaire or interview)', 'lập phiếu hỏi hoặc phỏng vấn'), 'mea': ('measurement', 'đo'), 'src': ('existing sources (books, newspapers, websites)', 'thu thập từ nguồn có sẵn (sách, báo, trang web)')}
SIT = [('the number of bicycles passing the school gate from 7:00 to 7:15 a.m.', 'số xe đạp đi qua cổng trường từ 7 giờ đến 7 giờ 15 phút sáng', 'obs'), ('the weather (sunny, cloudy, rainy) each day of a month', 'thời tiết (nắng, mây, mưa) mỗi ngày trong một tháng', 'obs'),
       ('the favorite sport of each student in the class', 'môn thể thao yêu thích của mỗi bạn trong lớp', 'sur'), ('how each student usually travels to school', 'cách mỗi bạn thường đến trường', 'sur'), ('whether students prefer paper books or e-books', 'các bạn thích sách giấy hay sách điện tử', 'sur'),
       ('the height of each student in the class', 'chiều cao của mỗi bạn trong lớp', 'mea'), ('the mass of each student’s school bag', 'khối lượng cặp sách của mỗi bạn', 'mea'),
       ('the population of the provinces of Viet Nam', 'dân số các tỉnh của Việt Nam', 'src'), ('the length of the longest rivers in the world', 'chiều dài các con sông dài nhất thế giới', 'src')]
def b38_method(r, lv):
    s = PICK(r, SIT)
    return Q4('Which method is the most suitable to collect data about %s?' % s[0], 'Cách thu thập dữ liệu nào phù hợp nhất để biết %s?' % s[1], tx(*METH[s[2]]), [tx(*METH[k]) for k in METH if k != s[2]],
              'Count what you see: observation; ask people: survey; use a ruler or scale: measurement; data already published: existing sources.',
              'Đếm những gì nhìn thấy: quan sát; hỏi mọi người: phiếu hỏi, phỏng vấn; dùng thước, cân: đo; số liệu đã công bố: nguồn có sẵn.')

def raw(r, cats, n, uniq=True):
    while True:
        seq = [r.choice(cats) for _ in range(n)]; cnt = [seq.count(c) for c in cats]
        if min(cnt) >= 1 and (not uniq or cnt.count(max(cnt)) == 1): return seq, cnt
def b38_count(r, lv):
    L, (te, tv) = PICK(r, TOPICS); cats = r.sample(L, 4); n = r.randint(10, 16); seq, cnt = raw(r, cats, n, False); i = r.randrange(4)
    return Q4('%d students were asked about their %s. The answers were: %s. How many students chose %s?' % (n, te, ', '.join(lw(c[0]) for c in seq), lw(cats[i][0])),
              'Hỏi %d bạn về %s, các câu trả lời là: %s. Có bao nhiêu bạn chọn %s?' % (n, tv, ', '.join(lw(c[1]) for c in seq), lw(cats[i][1])),
              str(cnt[i]), nb(cnt[i], [c for c in cnt if c != cnt[i]]), 'Count the answer “%s”: %d times.' % (lw(cats[i][0]), cnt[i]), 'Đếm câu trả lời “%s”: %d lần.' % (lw(cats[i][1]), cnt[i]))

def b38_most(r, lv):
    L, (te, tv) = PICK(r, TOPICS); cats = r.sample(L, 4); n = r.randint(10, 15); seq, cnt = raw(r, cats, n); j = cnt.index(max(cnt))
    return Q4('%s asked %d classmates about their %s. The answers were: %s. Which answer is the most common?' % (PICK(r, NAMES), n, te, ', '.join(lw(c[0]) for c in seq)),
              'Bạn %s hỏi %d bạn cùng lớp về %s, các câu trả lời là: %s. Câu trả lời nào được chọn nhiều nhất?' % (PICK(r, NAMES), n, tv, ', '.join(lw(c[1]) for c in seq)),
              tx(*lo(cats[j])), [tx(*lo(c)) for k, c in enumerate(cats) if k != j], 'Counts: %s.' % '; '.join('%s %d' % (lw(c[0]), m) for c, m in zip(cats, cnt)),
              'Số lần: %s.' % '; '.join('%s %d' % (lw(c[1]), m) for c, m in zip(cats, cnt)))

def b38_bad(r, lv):
    k = PICK(r, ['age', 'score', 'fruit', 'height'])
    names = r.sample(['An', 'Mai', 'Chi', 'Nam', 'Lan', 'Khoa', 'Linh', 'Minh', 'Hoa'], 5); i = r.randrange(5)
    if k == 'age':
        v = [r.randint(11, 12) for _ in names]; v[i] = PICK(r, [3, 41, 112]); te, tv, ue, uv = 'the ages of five grade 6 students', 'tuổi của năm học sinh lớp 6', ' years old', ' tuổi'
        why = ('A grade 6 student is about 11–12 years old.', 'Học sinh lớp 6 khoảng 11–12 tuổi.')
    elif k == 'score':
        v = [r.randint(5, 10) for _ in names]; v[i] = PICK(r, [11, 12, 15, 20]); te, tv, ue, uv = 'the math scores (out of 10) of five students', 'điểm Toán (thang điểm 10) của năm bạn', ' points', ' điểm'
        why = ('A score out of 10 cannot be greater than 10.', 'Điểm theo thang 10 không thể lớn hơn 10.')
    elif k == 'height':
        v = [r.randint(138, 156) for _ in names]; v[i] = PICK(r, [15, 45, 240, 310]); te, tv, ue, uv = 'the heights (in cm) of five grade 6 students', 'chiều cao (cm) của năm học sinh lớp 6', ' cm', ' cm'
        why = ('A grade 6 student is usually 130–170 cm tall.', 'Học sinh lớp 6 thường cao khoảng 130–170 cm.')
    else:
        F = r.sample(FRUIT, 5); bad = PICK(r, [('Monday', 'Thứ Hai'), ('Blue', 'Màu xanh'), ('Football', 'Bóng đá'), ('Carrot', 'Cà rốt')])
        vals = [f for f in F]; vals[i] = bad
        return Q4('%s recorded the favorite fruits of five friends: %s. Which answer is not reasonable?' % (PICK(r, NAMES), ', '.join(x[0] for x in vals)), 'Bạn %s ghi lại loại quả yêu thích của năm người bạn: %s. Dữ liệu nào không hợp lí?' % (PICK(r, NAMES), ', '.join(x[1] for x in vals)),
                  tx(*bad), [tx(*vals[j]) for j in range(5) if j != i][:3], '“%s” is not a fruit.' % bad[0], '“%s” không phải là một loại quả.' % bad[1])
    return Q4('A group recorded %s: %s. Which value is not reasonable?' % (te, ', '.join('%s %d' % (a, b) for a, b in zip(names, v))), 'Một nhóm ghi lại %s: %s. Giá trị nào không hợp lí?' % (tv, '; '.join('%s %d' % (a, b) for a, b in zip(names, v))),
              tx('%s: %d%s' % (names[i], v[i], ue), '%s: %d%s' % (names[i], v[i], uv)), [tx('%s: %d%s' % (names[j], v[j], ue), '%s: %d%s' % (names[j], v[j], uv)) for j in range(5) if j != i][:3], why[0], why[1])

def b38_range(r, lv):
    n = r.randint(5, 7); v = r.sample(range(10, 61, 5), n); nm = PICK(r, NAMES)
    d = max(v) - min(v)
    return Q4('%s asked %d classmates how many minutes they spend reading each day: %s. What is the difference between the largest and the smallest value?' % (nm, n, ', '.join(map(str, v))),
              'Bạn %s hỏi %d bạn cùng lớp mỗi ngày đọc sách bao nhiêu phút, kết quả: %s. Hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất là bao nhiêu?' % (nm, n, '; '.join(map(str, v))),
              str(d), nb(d, [max(v), min(v), max(v) + min(v)]), 'Largest %d, smallest %d: \\(%d-%d=%d\\).' % (max(v), min(v), max(v), min(v), d), 'Lớn nhất %d, nhỏ nhất %d: \\(%d-%d=%d\\).' % (max(v), min(v), max(v), min(v), d))

TF38 = [('The number of siblings is numerical data.', 'Số anh chị em ruột là dữ liệu là số.', True, 'It is a count.', 'Đó là số đếm được.'),
        ('Favorite color is numerical data.', 'Màu yêu thích là dữ liệu là số.', False, 'Colors are words, not numbers.', 'Màu sắc là tên gọi, không phải số.'),
        ('To count cars passing a road, we can use observation.', 'Để đếm số ô tô đi qua một con đường, ta có thể quan sát.', True, 'We watch and count.', 'Ta quan sát và đếm.'),
        ('In a survey, each student should be asked the same question.', 'Khi khảo sát, cần hỏi mọi bạn cùng một câu hỏi.', True, 'So the data are collected consistently.', 'Để dữ liệu thu được thống nhất.'),
        ('A height of 15 cm for a grade 6 student is reasonable.', 'Chiều cao 15 cm của một học sinh lớp 6 là hợp lí.', False, 'It is far too small.', 'Giá trị đó quá nhỏ.'),
        ('Heights of students are best collected by measurement.', 'Chiều cao của các bạn nên thu thập bằng cách đo.', True, 'Use a measuring tape.', 'Dùng thước đo.')]
def b38_tf_calc(r, lv):
    L, (te, tv) = PICK(r, TOPICS); cats = r.sample(L, 3); n = r.randint(8, 12); seq, cnt = raw(r, cats, n, False); i = r.randrange(3); ok = r.random() < .5; c = cnt[i] if ok else cnt[i] + PICK(r, [1, -1])
    if c <= 0: raise AssertionError
    return dict(en='The answers about %s were: %s. So %d student%s chose %s.' % (te, ', '.join(lw(x[0]) for x in seq), c, '' if c == 1 else 's', lw(cats[i][0])),
                vi='Các câu trả lời về %s là: %s. Vậy có %d bạn chọn %s.' % (tv, ', '.join(lw(x[1]) for x in seq), c, lw(cats[i][1])), ans=ok,
                ee='“%s” appears %d times.' % (lw(cats[i][0]), cnt[i]), ev='“%s” xuất hiện %d lần.' % (lw(cats[i][1]), cnt[i]))

def b38_short(r, lv): q = b38_count(r, lv); return SH(q, q['opts'][0])
def b38_short2(r, lv): q = b38_range(r, lv); return SH(q, q['opts'][0])

L38_GROUPS = [[('mcq', b38_type), ('mcq', b38_method), ('mcq', b38_type)], [('tf', TFX(TF38)), ('tf', b38_tf_calc)], [('short', b38_short), ('short', b38_short2)],
              [('mcq', b38_type), ('mcq', b38_method), ('mcq', b38_count)], [('mcq', b38_method), ('mcq', b38_count), ('mcq', b38_bad)],
              [('mcq', b38_most), ('mcq', b38_bad), ('mcq', b38_range)], [('mcq', b38_bad), ('mcq', b38_most), ('mcq', b38_range)]]

# =====================================================================================================
# BÀI 39. BẢNG THỐNG KÊ VÀ BIỂU ĐỒ TRANH
# =====================================================================================================
UNITS = [('students', 'học sinh'), ('books', 'quyển sách'), ('trees', 'cây'), ('notebooks', 'quyển vở'), ('bicycles', 'xe đạp')]
PQ = [('How many students chose %s?', 'Có bao nhiêu học sinh chọn %s?'), ('How many books did class %s read?', 'Lớp %s đã đọc bao nhiêu quyển sách?'), ('How many trees did class %s plant?', 'Lớp %s đã trồng bao nhiêu cây?'),
      ('How many notebooks did %s collect?', '%s quyên góp được bao nhiêu quyển vở?'), ('How many bicycles were sold on %s?', '%s bán được bao nhiêu xe đạp?')]
PT = [(('Number of students choosing each fruit', 'Số học sinh chọn mỗi loại quả'), FRUIT, 0), (('Books read by four classes', 'Số sách bốn lớp đã đọc'), [(c, c) for c in CLS], 1),
      (('Trees planted by four classes', 'Số cây bốn lớp đã trồng'), [(c, c) for c in CLS], 2), (('Notebooks collected by four groups', 'Số vở bốn tổ quyên góp'), [('Group %d' % i, 'Tổ %d' % i) for i in range(1, 6)], 3),
      (('Bicycles sold from Monday to Thursday', 'Số xe đạp bán được từ Thứ Hai đến Thứ Năm'), DAYS[:4], 4)]
def pict(r):
    (te, tv), L, ui = PICK(r, PT); u = PICK(r, [2, 4, 5, 10]); cats = L[:4] if ui in (3, 4) else (sorted(r.sample(L, 4)) if ui in (1, 2) else r.sample(L, 4))
    vals = [u * r.randint(2, 6) + (u // 2 if u % 2 == 0 and r.random() < .3 else 0) for _ in cats]
    if len(set(vals)) < 4: raise AssertionError
    U = UNITS[ui]
    fig = CHART8_Q('pict', dict(cats=[c[0] for c in cats], vals=vals, unit=u, key='= %d %s' % (u, U[0]), title=te), dict(cats=[c[1] for c in cats], vals=vals, unit=u, key='= %d %s' % (u, U[1]), title=tv), px=380)
    return cats, vals, u, U, (te, tv), fig
def b39_read(r, lv):
    cats, vals, u, U, (te, tv), fig = pict(r); i = r.randrange(4); v = vals[i]; s = Fr(v, u); qe, qv = PQ[UNITS.index(U)]
    ce, cv = (lw(cats[i][0]), lw(cats[i][1])) if U == UNITS[0] else cats[i]
    return QF('Look at the pictogram “%s”. %s' % (te, qe % ce), 'Quan sát biểu đồ tranh “%s”. %s' % (tv, qv % cv),
              str(v), nb(v, [int(s) if s.denominator == 1 else v + u // 2, v + u, v - u // 2 if v % u == 0 and u % 2 == 0 else v + 2 * u]),
              'Each symbol = %d; %s symbols: \\(%s\\cdot %d=%d\\).' % (u, FR(s), FR(s), u, v), 'Mỗi biểu tượng = %d; %s biểu tượng: \\(%s\\cdot %d=%d\\).' % (u, FR(s), FR(s), u, v), fig)
def b39_total(r, lv):
    cats, vals, u, U, (te, tv), fig = pict(r); t = sum(vals)
    return QF('Look at the pictogram “%s”. How many %s are there altogether?' % (te, U[0]), 'Quan sát biểu đồ tranh “%s”. Tổng cộng có bao nhiêu %s?' % (tv, U[1]),
              str(t), nb(t, [t // u, t + u, t - u]), '\\(%s=%d\\).' % ('+'.join(map(str, vals)), t), '\\(%s=%d\\).' % ('+'.join(map(str, vals)), t), fig)
def b39_diff(r, lv):
    cats, vals, u, U, (te, tv), fig = pict(r); i, j = r.sample(range(4), 2)
    if vals[i] < vals[j]: i, j = j, i
    d = vals[i] - vals[j]
    return QF('Look at the pictogram “%s”. How many more %s are there for %s than for %s?' % (te, U[0], cats[i][0], cats[j][0]), 'Quan sát biểu đồ tranh “%s”. %s nhiều hơn %s bao nhiêu %s?' % (tv, cats[i][1], cats[j][1], U[1]),
              str(d), nb(d, [vals[i] + vals[j], Fr(d, u) if Fr(d, u).denominator == 1 else d + u, d + u]), '\\(%d-%d=%d\\).' % (vals[i], vals[j], d), '\\(%d-%d=%d\\).' % (vals[i], vals[j], d), fig)
def b39_symbols(r, lv):
    u = PICK(r, [2, 3, 4, 5, 10]); k = r.randint(3, 9); N = u * k; U = PICK(r, UNITS)
    return Q4('In a pictogram, one symbol represents %d %s. How many symbols should be drawn to show %d %s?' % (u, U[0], N, U[0]), 'Trong một biểu đồ tranh, mỗi biểu tượng ứng với %d %s. Cần vẽ bao nhiêu biểu tượng để biểu diễn %d %s?' % (u, U[1], N, U[1]),
              str(k), nb(k, [N, N - u, k + 2]), '\\(%d:%d=%d\\).' % (N, u, k), '\\(%d:%d=%d\\).' % (N, u, k))
def b39_missing(r, lv):
    L, (te, tv) = PICK(r, TOPICS); cats = r.sample(L, 4); v = [r.randint(2, 12) for _ in cats]; T = sum(v); i = r.randrange(4)
    fig = TABLE_Q([(te.capitalize(), tv.capitalize()), ('Number of students', 'Số học sinh')], [[c, '?' if k == i else v[k]] for k, c in enumerate(cats)])
    return QF('A class of %d students made a statistical table of their %s (each student chose one answer). Find the missing number.' % (T, te), 'Lớp có %d học sinh lập bảng thống kê về %s (mỗi bạn chọn một câu trả lời). Tìm số còn thiếu.' % (T, tv),
              str(v[i]), nb(v[i], [T - sum(v[k] for k in range(4) if k != i) + 1, sum(v[k] for k in range(4) if k != i)]), '\\(%d-(%s)=%d\\).' % (T, '+'.join(str(v[k]) for k in range(4) if k != i), v[i]),
              '\\(%d-(%s)=%d\\).' % (T, '+'.join(str(v[k]) for k in range(4) if k != i), v[i]), fig)
def b39_table(r, lv):
    L, (te, tv) = PICK(r, TOPICS); cats = r.sample(L, 4)
    while True:
        v = [r.randint(3, 15) for _ in cats]
        if v.count(max(v)) == 1 and v.count(min(v)) == 1: break
    k = PICK(r, ['max', 'min']); j = v.index(max(v) if k == 'max' else min(v))
    fig = TABLE_Q([(te.capitalize(), tv.capitalize()), ('Number of students', 'Số học sinh')], [[c, v[m]] for m, c in enumerate(cats)])
    return QF('The statistical table shows the %s of a class. Which answer has the %s frequency?' % (te, 'greatest' if k == 'max' else 'smallest'), 'Bảng thống kê cho biết %s của một lớp. Câu trả lời nào có số bạn chọn %s?' % (tv, 'nhiều nhất' if k == 'max' else 'ít nhất'),
              tx(*cats[j]), [tx(*c) for m, c in enumerate(cats) if m != j], 'Compare the numbers in the table.', 'So sánh các số trong bảng.', fig)

TF39 = [('A pictogram must have a key that shows the value of each symbol.', 'Biểu đồ tranh cần có chú thích giá trị của mỗi biểu tượng.', True, 'Without a key we cannot find the actual numbers.', 'Không có chú thích thì không biết số lượng thực.'),
        ('In a pictogram, half a symbol can represent half of the value of one symbol.', 'Trong biểu đồ tranh, nửa biểu tượng biểu diễn một nửa giá trị của một biểu tượng.', True, 'For example, if one symbol = 10, half a symbol = 5.', 'Chẳng hạn mỗi biểu tượng = 10 thì nửa biểu tượng = 5.'),
        ('In a statistical table, the sum of the frequencies equals the number of answers collected.', 'Trong bảng thống kê, tổng các số liệu bằng số câu trả lời thu được.', True, 'Every answer is counted once.', 'Mỗi câu trả lời được đếm đúng một lần.'),
        ('In a pictogram, every symbol always represents 1 object.', 'Trong biểu đồ tranh, mỗi biểu tượng luôn biểu diễn 1 đối tượng.', False, 'A symbol can represent 2, 5, 10… objects; read the key.', 'Mỗi biểu tượng có thể ứng với 2, 5, 10… đối tượng; xem chú thích.'),
        ('If one symbol represents 4 bicycles, then 28 bicycles need 7 symbols.', 'Nếu mỗi biểu tượng ứng với 4 xe đạp thì 28 xe đạp cần 7 biểu tượng.', True, '\\(28:4=7\\).', '\\(28:4=7\\).')]
def b39_tf_calc(r, lv):
    u = PICK(r, [2, 3, 5, 10]); k = r.randint(2, 8); ok = r.random() < .5; s = u * k if ok else u * k + PICK(r, [1, u])
    return dict(en='In a pictogram one symbol represents %d students; %d symbols represent %d students.' % (u, k, s), vi='Trong biểu đồ tranh, mỗi biểu tượng ứng với %d học sinh; %d biểu tượng biểu diễn %d học sinh.' % (u, k, s), ans=ok,
                ee='\\(%d\\cdot %d=%d\\).' % (k, u, u * k), ev='\\(%d\\cdot %d=%d\\).' % (k, u, u * k))
def b39_short(r, lv): q = b39_total(r, lv); return SH(q, q['opts'][0])
def b39_short2(r, lv): q = b39_symbols(r, lv); return SH(q, q['opts'][0])

L39_GROUPS = [[('mcq', b39_table), ('mcq', b39_symbols), ('mcq', b39_read)], [('tf', TFX(TF39)), ('tf', b39_tf_calc)], [('short', b39_short), ('short', b39_short2)],
              [('mcq', b39_read), ('mcq', b39_table), ('mcq', b39_symbols)], [('mcq', b39_read), ('mcq', b39_missing), ('mcq', b39_total)],
              [('mcq', b39_diff), ('mcq', b39_total), ('mcq', b39_missing)], [('mcq', b39_diff), ('mcq', b39_missing), ('mcq', b39_total)]]

# =====================================================================================================
# BÀI 40. BIỂU ĐỒ CỘT
# =====================================================================================================
BT = [((('Favorite sports of class %s', 'Môn thể thao yêu thích của lớp %s'), ('Sport', 'Môn'), ('Number of students', 'Số học sinh')), SPORT, ('students', 'học sinh')),
      ((('Books borrowed from the class library (class %s)', 'Số sách mượn ở thư viện lớp %s'), ('Day', 'Ngày'), ('Number of books', 'Số sách')), DAYS, ('books', 'quyển sách')),
      ((('Members of school clubs (grade 6)', 'Số thành viên các câu lạc bộ (khối 6)'), ('Club', 'Câu lạc bộ'), ('Number of students', 'Số học sinh')), CLUB, ('students', 'học sinh')),
      ((('Bottles of juice sold by the school canteen', 'Số chai nước ép căng tin trường bán được'), ('Day', 'Ngày'), ('Number of bottles', 'Số chai')), DAYS, ('bottles', 'chai'))]
BSTEP = {'students': [1, 2], 'books': [2, 5], 'bottles': [5, 10]}
def barq(r, n=4):
    (tt, xl, yl), L, U = PICK(r, BT); cats = L[:n] if L is DAYS else r.sample(L, n); st = PICK(r, BSTEP[U[0]] if 'club' not in tt[0].lower() else [2, 5])
    while True:
        vals = [st * r.randint(1, 8) for _ in cats]
        if len(set(vals)) == n: break
    c = PICK(r, CLS); tt = (tt[0] if '%s' in tt[0] else tt[0] + '%.0s', tt[1] if '%s' in tt[1] else tt[1] + '%.0s')
    ab = (lambda s: s[:3]) if L is DAYS else (lambda s: s)
    fig = CHART8_Q('bar', dict(cats=[ab(x[0]) for x in cats], vals=vals, xlab=xl[0], ylab=yl[0], title=tt[0] % c, step=st, labels=False), dict(cats=[x[1] for x in cats], vals=vals, xlab=xl[1], ylab=yl[1], title=tt[1] % c, step=st, labels=False))
    return cats, vals, U, (tt[0] % c, tt[1] % c), fig, st
def b40_read(r, lv):
    cats, vals, U, (te, tv), fig, st = barq(r); i = r.randrange(len(cats))
    return QF('The bar chart “%s” is shown. What is the value for %s?' % (te, cats[i][0]), 'Cho biểu đồ cột “%s”. Giá trị ứng với %s là bao nhiêu?' % (tv, cats[i][1]), str(vals[i]), nb(vals[i], [v for v in vals if v != vals[i]] + [vals[i] + st]),
              'Read the top of the %s bar on the vertical axis: %d.' % (cats[i][0], vals[i]), 'Đọc đỉnh cột %s trên trục đứng: %d.' % (cats[i][1], vals[i]), fig)
def b40_most(r, lv):
    cats, vals, U, (te, tv), fig, st = barq(r); k = PICK(r, ['max', 'min']); j = vals.index(max(vals) if k == 'max' else min(vals))
    return QF('The bar chart “%s” is shown. Which category has the %s value?' % (te, 'greatest' if k == 'max' else 'smallest'), 'Cho biểu đồ cột “%s”. Nhóm nào có giá trị %s?' % (tv, 'lớn nhất' if k == 'max' else 'nhỏ nhất'),
              tx(*cats[j]), [tx(*c) for m, c in enumerate(cats) if m != j], 'The %s bar: %s (%d).' % ('tallest' if k == 'max' else 'shortest', cats[j][0], vals[j]), 'Cột %s: %s (%d).' % ('cao nhất' if k == 'max' else 'thấp nhất', cats[j][1], vals[j]), fig)
def b40_diff(r, lv):
    cats, vals, U, (te, tv), fig, st = barq(r); i, j = r.sample(range(4), 2)
    if vals[i] < vals[j]: i, j = j, i
    d = vals[i] - vals[j]
    return QF('The bar chart “%s” is shown. How many more %s are there for %s than for %s?' % (te, U[0], cats[i][0], cats[j][0]), 'Cho biểu đồ cột “%s”. %s nhiều hơn %s bao nhiêu %s?' % (tv, cats[i][1], cats[j][1], U[1]),
              str(d), nb(d, [vals[i] + vals[j], vals[i], d + st]), '\\(%d-%d=%d\\).' % (vals[i], vals[j], d), '\\(%d-%d=%d\\).' % (vals[i], vals[j], d), fig)
def b40_total(r, lv):
    cats, vals, U, (te, tv), fig, st = barq(r); t = sum(vals)
    return QF('The bar chart “%s” is shown. What is the total of all the values?' % te, 'Cho biểu đồ cột “%s”. Tổng các giá trị trên biểu đồ là bao nhiêu?' % tv, str(t), nb(t, [t + st, t - st, t + 2 * st]),
              '\\(%s=%d\\).' % ('+'.join(map(str, vals)), t), '\\(%s=%d\\).' % ('+'.join(map(str, vals)), t), fig)
def b40_more(r, lv):
    cats, vals, U, (te, tv), fig, st = barq(r); m = sorted(vals)[r.randint(0, 2)]; n = sum(1 for v in vals if v > m)
    return QF('The bar chart “%s” is shown. How many categories have a value greater than %d?' % (te, m), 'Cho biểu đồ cột “%s”. Có bao nhiêu nhóm có giá trị lớn hơn %d?' % (tv, m), str(n), nb(n, [n + 1, n - 1, 4 - n]),
              'Values: %s.' % ', '.join(map(str, vals)), 'Các giá trị: %s.' % '; '.join(map(str, vals)), fig)
def b40_scale(r, lv):
    m = r.randint(20, 80); good = 10 if m > 40 else 5
    opts = {1: ('1', '1'), 5: ('5', '5'), 10: ('10', '10'), 100: ('100', '100')}
    if m <= 40: good = 5
    return Q4('The greatest value in a data set is %d and all values are whole numbers between 5 and %d. Which step for the vertical axis gives a clear bar chart with about 5–10 grid lines?' % (m, m),
              'Giá trị lớn nhất của dãy dữ liệu là %d, các giá trị là số tự nhiên từ 5 đến %d. Nên chọn mỗi vạch chia trên trục đứng ứng với bao nhiêu để biểu đồ cột rõ ràng (khoảng 5–10 vạch)?' % (m, m),
              str(good), [str(k) for k in (1, 5, 10, 100) if k != good], '\\(%d:%d\\approx %d\\) grid lines.' % (m, good, -(-m // good)), '\\(%d:%d\\approx %d\\) vạch chia.' % (m, good, -(-m // good)))

TF40 = [('All bars in a bar chart should have the same width.', 'Các cột trong biểu đồ cột có độ rộng bằng nhau.', True, 'Only the height shows the value.', 'Chỉ chiều cao cột biểu diễn số liệu.'),
        ('The tallest bar shows the greatest value.', 'Cột cao nhất biểu diễn số liệu lớn nhất.', True, 'Height = value.', 'Chiều cao cột = số liệu.'),
        ('The scale on the vertical axis may change from one grid line to the next.', 'Các vạch chia trên trục đứng có thể cách đều hoặc không cách đều.', False, 'The scale must be consistent.', 'Các vạch chia phải cách đều.'),
        ('A bar chart needs a title and labels for both axes.', 'Biểu đồ cột cần có tên biểu đồ và tên hai trục.', True, 'So that readers understand the data.', 'Để người đọc hiểu dữ liệu.'),
        ('In a bar chart, the width of a bar shows the value.', 'Trong biểu đồ cột, độ rộng của cột biểu diễn số liệu.', False, 'The height shows the value.', 'Chiều cao cột biểu diễn số liệu.')]
def b40_tf_calc(r, lv):
    a, b = r.sample(range(4, 30, 2), 2); ok = r.random() < .5; d = abs(a - b) if ok else a + b
    return dict(en='In a bar chart, football has height %d and swimming %d, so the difference is %d students.' % (a, b, d), vi='Trên biểu đồ cột, cột bóng đá cao %d, cột bơi cao %d nên hai môn chênh lệch %d học sinh.' % (a, b, d), ans=ok,
                ee='\\(|%d-%d|=%d\\).' % (a, b, abs(a - b)), ev='Hiệu: %d.' % abs(a - b))
def b40_short(r, lv): q = b40_total(r, lv); return SH(q, q['opts'][0])
def b40_short2(r, lv): q = b40_diff(r, lv); return SH(q, q['opts'][0])

L40_GROUPS = [[('mcq', b40_read), ('mcq', b40_most), ('mcq', b40_read)], [('tf', TFX(TF40)), ('tf', b40_tf_calc)], [('short', b40_short), ('short', b40_short2)],
              [('mcq', b40_most), ('mcq', b40_read), ('mcq', b40_scale)], [('mcq', b40_diff), ('mcq', b40_more), ('mcq', b40_read)],
              [('mcq', b40_total), ('mcq', b40_diff), ('mcq', b40_more)], [('mcq', b40_diff), ('mcq', b40_total), ('mcq', b40_scale)]]

# =====================================================================================================
# BÀI 41. BIỂU ĐỒ CỘT KÉP
# =====================================================================================================
MON = [('Jan', 'T1'), ('Feb', 'T2'), ('Mar', 'T3'), ('Apr', 'T4'), ('May', 'T5')]
MONF = {'Jan': ('January', 'tháng 1'), 'Feb': ('February', 'tháng 2'), 'Mar': ('March', 'tháng 3'), 'Apr': ('April', 'tháng 4'), 'May': ('May', 'tháng 5')}
DT = [(('Books read by two classes', 'Số sách hai lớp đã đọc'), 'mon', ('Month', 'Tháng'), ('Number of books', 'Số sách'), 'cls'),
      (('Plastic bottles collected by two classes', 'Số vỏ chai nhựa hai lớp thu gom'), 'week', ('Week', 'Tuần'), ('Number of bottles', 'Số vỏ chai'), 'cls'),
      (('Boys and girls in school clubs', 'Số học sinh nam, nữ trong các câu lạc bộ'), 'club', ('Club', 'Câu lạc bộ'), ('Number of students', 'Số học sinh'), 'bg'),
      (('Goals scored by two teams', 'Số bàn thắng của hai đội'), 'match', ('Match', 'Trận'), ('Number of goals', 'Số bàn thắng'), 'team')]
def dbq(r):
    (te, tv), kc, xl, yl, kn = PICK(r, DT); n = 4
    cats = {'mon': MON[:4], 'week': [('Week %d' % i, 'Tuần %d' % i) for i in range(1, 5)], 'club': r.sample(CLUB, 4), 'match': [('Match %d' % i, 'Trận %d' % i) for i in range(1, 5)]}[kc]
    if kn == 'cls': a, b = r.sample(CLS, 2); names = [('Class %s' % a, 'Lớp %s' % a), ('Class %s' % b, 'Lớp %s' % b)]
    elif kn == 'bg': names = [('Boys', 'Nam'), ('Girls', 'Nữ')]
    else: names = [('Team A', 'Đội A'), ('Team B', 'Đội B')]
    lo_, hi = (0, 5) if kc == 'match' else (6, 30)
    while True:
        v1 = [r.randint(lo_, hi) for _ in cats]; v2 = [r.randint(lo_, hi) for _ in cats]; d = [abs(x - y) for x, y in zip(v1, v2)]; t = [x + y for x, y in zip(v1, v2)]
        if d.count(max(d)) == 1 and t.count(max(t)) == 1 and d.count(min(d)) == 1 and sum(v1) != sum(v2): break
    fig = CHART8_Q('dbar', dict(cats=[c[0] for c in cats], v1=v1, v2=v2, names=[x[0] for x in names], xlab=xl[0], ylab=yl[0], title=te), dict(cats=[c[1] for c in cats], v1=v1, v2=v2, names=[x[1] for x in names], xlab=xl[1], ylab=yl[1], title=tv))
    full = lambda c: MONF.get(c[0], c)
    return [full(c) for c in cats], v1, v2, names, (te, tv), fig
def b41_read(r, lv):
    cats, v1, v2, nm, (te, tv), fig = dbq(r); i = r.randrange(4); k = r.randrange(2); v = (v1, v2)[k][i]
    return QF('Look at the double bar chart “%s”. What is the value of %s in %s?' % (te, nm[k][0], cats[i][0]), 'Quan sát biểu đồ cột kép “%s”. Giá trị của %s ở %s là bao nhiêu?' % (tv, nm[k][1], cats[i][1]),
              str(v), nb(v, [(v1, v2)[1 - k][i], v1[i] + v2[i], (v1, v2)[k][(i + 1) % 4]]), 'Use the legend to choose the right bar, then read its height: %d.' % v, 'Dùng chú giải để chọn đúng cột rồi đọc chiều cao: %d.' % v, fig)
def b41_tot(r, lv):
    cats, v1, v2, nm, (te, tv), fig = dbq(r); i = r.randrange(4); t = v1[i] + v2[i]
    return QF('Look at the double bar chart “%s”. What is the total of %s and %s in %s?' % (te, nm[0][0], nm[1][0], cats[i][0]), 'Quan sát biểu đồ cột kép “%s”. Tổng của %s và %s ở %s là bao nhiêu?' % (tv, nm[0][1], nm[1][1], cats[i][1]),
              str(t), nb(t, [abs(v1[i] - v2[i]), t + 1, max(v1[i], v2[i])]), '\\(%d+%d=%d\\).' % (v1[i], v2[i], t), '\\(%d+%d=%d\\).' % (v1[i], v2[i], t), fig)
def b41_maxdiff(r, lv):
    cats, v1, v2, nm, (te, tv), fig = dbq(r); d = [abs(x - y) for x, y in zip(v1, v2)]; k = PICK(r, ['max', 'min']); j = d.index(max(d) if k == 'max' else min(d))
    return QF('Look at the double bar chart “%s”. In which category is the difference between %s and %s the %s?' % (te, nm[0][0], nm[1][0], 'greatest' if k == 'max' else 'smallest'),
              'Quan sát biểu đồ cột kép “%s”. Ở đâu %s và %s chênh lệch %s?' % (tv, nm[0][1], nm[1][1], 'nhiều nhất' if k == 'max' else 'ít nhất'),
              tx(*cats[j]), [tx(*c) for m, c in enumerate(cats) if m != j], 'Differences: %s.' % ', '.join(map(str, d)), 'Các hiệu: %s.' % '; '.join(map(str, d)), fig)
def b41_maxtot(r, lv):
    cats, v1, v2, nm, (te, tv), fig = dbq(r); t = [x + y for x, y in zip(v1, v2)]; j = t.index(max(t))
    return QF('Look at the double bar chart “%s”. In which category is the total of the two bars the greatest?' % te, 'Quan sát biểu đồ cột kép “%s”. Ở đâu tổng hai cột lớn nhất?' % tv,
              tx(*cats[j]), [tx(*c) for m, c in enumerate(cats) if m != j], 'Totals: %s.' % ', '.join(map(str, t)), 'Các tổng: %s.' % '; '.join(map(str, t)), fig)
def b41_sum(r, lv):
    cats, v1, v2, nm, (te, tv), fig = dbq(r); k = r.randrange(2); s = sum((v1, v2)[k])
    return QF('Look at the double bar chart “%s”. What is the total for %s over the four categories?' % (te, nm[k][0]), 'Quan sát biểu đồ cột kép “%s”. Tổng giá trị của %s qua bốn nhóm là bao nhiêu?' % (tv, nm[k][1]),
              str(s), nb(s, [sum((v1, v2)[1 - k]), sum(v1) + sum(v2), s + 2]), '\\(%s=%d\\).' % ('+'.join(map(str, (v1, v2)[k])), s), '\\(%s=%d\\).' % ('+'.join(map(str, (v1, v2)[k])), s), fig)
def b41_higher(r, lv):
    cats, v1, v2, nm, (te, tv), fig = dbq(r); n = sum(1 for x, y in zip(v1, v2) if x > y)
    return QF('Look at the double bar chart “%s”. In how many categories is the bar for %s higher than the bar for %s?' % (te, nm[0][0], nm[1][0]), 'Quan sát biểu đồ cột kép “%s”. Có bao nhiêu nhóm mà %s cao hơn %s?' % (tv, nm[0][1], nm[1][1]),
              str(n), nb(n, [4 - n, n + 1, n + 2]) if n > 0 else ['1', '2', '3'], 'Compare each pair of bars.', 'So sánh từng cặp cột.', fig)

TF41 = [('A double bar chart is used to compare two related data sets.', 'Biểu đồ cột kép dùng để so sánh hai bộ dữ liệu cùng loại.', True, 'Each category has a pair of bars.', 'Mỗi nhóm có một cặp cột.'),
        ('A double bar chart does not need a legend.', 'Biểu đồ cột kép không cần chú giải.', False, 'The legend tells which bar belongs to which data set.', 'Chú giải cho biết mỗi cột thuộc bộ dữ liệu nào.'),
        ('In a double bar chart, the two bars of a pair have different colors.', 'Trong biểu đồ cột kép, hai cột của một cặp có màu khác nhau.', True, 'So we can tell the data sets apart.', 'Để phân biệt hai bộ dữ liệu.'),
        ('In a double bar chart, both data sets must use the same scale.', 'Trong biểu đồ cột kép, hai bộ dữ liệu dùng chung một trục đứng.', True, 'Otherwise we cannot compare the bars.', 'Nếu không thì không so sánh được.'),
        ('If class 6A read 18 books and class 6B read 15 books in January, then 6B read 3 more books.', 'Tháng 1 lớp 6A đọc 18 quyển, lớp 6B đọc 15 quyển thì lớp 6B đọc nhiều hơn 3 quyển.', False, '6A read 3 more books.', 'Lớp 6A đọc nhiều hơn 3 quyển.')]
def b41_tf_calc(r, lv):
    a, b = r.sample(range(10, 30), 2); ok = r.random() < .5; s = a + b if ok else a + b + PICK(r, [-2, 2, 10])
    return dict(en='In March, class 6A collected %d bottles and class 6B collected %d bottles, %d bottles in total.' % (a, b, s), vi='Tháng 3, lớp 6A thu gom %d vỏ chai, lớp 6B thu gom %d vỏ chai, tổng cộng %d vỏ chai.' % (a, b, s), ans=ok,
                ee='\\(%d+%d=%d\\).' % (a, b, a + b), ev='\\(%d+%d=%d\\).' % (a, b, a + b))
def b41_short(r, lv): q = b41_tot(r, lv); return SH(q, q['opts'][0])
def b41_short2(r, lv): q = b41_sum(r, lv); return SH(q, q['opts'][0])

L41_GROUPS = [[('mcq', b41_read), ('mcq', b41_tot), ('mcq', b41_read)], [('tf', TFX(TF41)), ('tf', b41_tf_calc)], [('short', b41_short), ('short', b41_short2)],
              [('mcq', b41_read), ('mcq', b41_maxtot), ('mcq', b41_tot)], [('mcq', b41_maxdiff), ('mcq', b41_higher), ('mcq', b41_read)],
              [('mcq', b41_sum), ('mcq', b41_maxdiff), ('mcq', b41_maxtot)], [('mcq', b41_maxdiff), ('mcq', b41_sum), ('mcq', b41_higher)]]

# =====================================================================================================
# BÀI 42. KẾT QUẢ CÓ THỂ VÀ SỰ KIỆN TRONG TRÒ CHƠI, THÍ NGHIỆM
# =====================================================================================================
def ST(s): return '\\{%s\\}' % '; '.join(map(str, s))
def b42_count(r, lv):
    k = PICK(r, ['coin', 'die', 'spin', 'card', 'two', 'ball'])
    if k == 'coin': e, v, n = 'A coin is tossed once.', 'Tung một đồng xu một lần.', 2
    elif k == 'die': e, v, n = 'A six-sided die is rolled once.', 'Gieo một con xúc xắc sáu mặt một lần.', 6
    elif k == 'spin': n = r.randint(3, 8); e, v = 'A spinner has %d equal sections numbered 1 to %d. It is spun once.' % (n, n), 'Một vòng quay có %d phần bằng nhau ghi số từ 1 đến %d. Quay một lần.' % (n, n)
    elif k == 'card': n = r.randint(5, 12); e, v = 'A box contains %d cards numbered 1 to %d. One card is drawn.' % (n, n), 'Một hộp có %d tấm thẻ ghi số từ 1 đến %d. Rút ngẫu nhiên một thẻ.' % (n, n)
    elif k == 'two': e, v, n = 'Two coins are tossed at the same time.', 'Tung đồng thời hai đồng xu.', 4
    else:
        cs = r.sample(COLOR, r.randint(2, 5)); n = len(cs)
        e, v = 'A bag contains balls of %d colors: %s (several balls of each color). One ball is taken out and its color is recorded.' % (n, ', '.join(lw(c[0]) for c in cs)), 'Một túi có các quả bóng %d màu: %s (mỗi màu có vài quả). Lấy ra một quả và ghi lại màu.' % (n, ', '.join(lw(c[1]) for c in cs))
    return Q4(e + ' How many possible outcomes are there?', v + ' Có bao nhiêu kết quả có thể?', str(n), nb(n, [2 * n, n - 1, n + 1]),
              'List all the outcomes that can happen and count them.', 'Liệt kê và đếm các kết quả có thể.')

DIEEV = [('is even', 'là số chẵn', lambda x: x % 2 == 0), ('is odd', 'là số lẻ', lambda x: x % 2 == 1), ('is a multiple of 3', 'là bội của 3', lambda x: x % 3 == 0),
         ('is a prime number', 'là số nguyên tố', lambda x: x in (2, 3, 5, 7, 11)), ('is greater than 4', 'lớn hơn 4', lambda x: x > 4), ('is less than 3', 'nhỏ hơn 3', lambda x: x < 3),
         ('is a factor of 6', 'là ước của 6', lambda x: 6 % x == 0), ('is greater than 2', 'lớn hơn 2', lambda x: x > 2)]
def b42_event(r, lv):
    e, v, f = PICK(r, DIEEV); n = PICK(r, [6, 6, 8, 10]); S = [x for x in range(1, n + 1) if f(x)]; NS = [x for x in range(1, n + 1) if not f(x)]
    obj = ('a six-sided die is rolled', 'gieo một con xúc xắc') if n == 6 else ('a card is drawn from %d cards numbered 1 to %d' % (n, n), 'rút một thẻ từ %d thẻ ghi số 1 đến %d' % (n, n))
    bads = [ST(NS), ST(S[:-1]) if len(S) > 1 else ST(S + [NS[0]]), ST(sorted(S + [NS[-1]]))]
    return Q4('When %s, which outcomes make the event “the number %s” occur?' % (obj[0], e), 'Khi %s, những kết quả nào làm cho sự kiện “%s %s” xảy ra?' % (obj[1], 'số chấm xuất hiện' if n == 6 else 'số ghi trên thẻ', v),
              ST(S), bads, 'Check each outcome from 1 to %d.' % n, 'Xét lần lượt các kết quả từ 1 đến %d.' % n)
def b42_occur(r, lv):
    e, v, f = PICK(r, DIEEV); S = [x for x in range(1, 7) if f(x)]; NS = [x for x in range(1, 7) if not f(x)]
    if len(NS) < 3 or not S: raise AssertionError
    g = PICK(r, S)
    return Q4('A die is rolled. For which outcome does the event “the number %s” occur?' % e, 'Gieo một con xúc xắc. Với kết quả nào thì sự kiện “số chấm xuất hiện %s” xảy ra?' % v,
              tx('the die shows %d' % g, 'xuất hiện mặt %d chấm' % g), [tx('the die shows %d' % x, 'xuất hiện mặt %d chấm' % x) for x in r.sample(NS, 3)], 'Outcomes for the event: %s.' % ST(S), 'Các kết quả làm sự kiện xảy ra: %s.' % ST(S))
POSS = [('getting 7 when rolling a die', 'gieo xúc xắc được mặt 7 chấm', 'imp'), ('getting 0 when rolling a die', 'gieo xúc xắc được mặt 0 chấm', 'imp'), ('getting a number less than 10 when rolling a die', 'gieo xúc xắc được số chấm nhỏ hơn 10', 'cer'),
        ('getting 4 when rolling a die', 'gieo xúc xắc được mặt 4 chấm', 'pos'), ('getting heads when tossing a coin', 'tung đồng xu được mặt ngửa', 'pos'), ('getting heads or tails when tossing a coin', 'tung đồng xu được mặt ngửa hoặc mặt sấp', 'cer'),
        ('drawing a red ball from a bag containing only blue balls', 'lấy được quả bóng đỏ từ túi chỉ có bóng xanh', 'imp'), ('drawing a blue ball from a bag containing only blue balls', 'lấy được quả bóng xanh từ túi chỉ có bóng xanh', 'cer'),
        ('drawing an even number from cards numbered 1 to 5', 'rút được số chẵn từ các thẻ ghi số 1 đến 5', 'pos'), ('getting two heads when tossing two coins', 'tung hai đồng xu được hai mặt ngửa', 'pos')]
PK = {'imp': ('it cannot occur', 'không thể xảy ra'), 'pos': ('it may or may not occur', 'có thể xảy ra, có thể không'), 'cer': ('it always occurs', 'chắc chắn xảy ra')}
def b42_poss(r, lv):
    s = PICK(r, POSS)
    return Q4('Consider the event “%s”. Which statement is correct?' % s[0], 'Xét sự kiện “%s”. Khẳng định nào đúng?' % s[1], tx(*PK[s[2]]), [tx(*PK[k]) for k in PK if k != s[2]] + [tx('it occurs exactly twice', 'xảy ra đúng hai lần')],
              'Check whether some, none or all possible outcomes make the event occur.', 'Xét xem có kết quả nào, không có kết quả nào hay mọi kết quả đều làm sự kiện xảy ra.')
TWO = [('exactly one head', 'có đúng một mặt ngửa', ['HT', 'TH'], ['NS', 'SN']), ('at least one tail', 'có ít nhất một mặt sấp', ['HT', 'TH', 'TT'], ['NS', 'SN', 'SS']),
       ('two heads', 'cả hai mặt ngửa', ['HH'], ['NN']), ('the two coins show the same face', 'hai đồng xu cùng mặt', ['HH', 'TT'], ['NN', 'SS']), ('at least one head', 'có ít nhất một mặt ngửa', ['HH', 'HT', 'TH'], ['NN', 'NS', 'SN'])]
def b42_two(r, lv):
    e, v, Se, Sv = PICK(r, TWO); n = len(Se)
    return Q4('Two coins are tossed (H: heads, T: tails). How many outcomes make the event “%s” occur?' % e, 'Tung hai đồng xu (N: mặt ngửa, S: mặt sấp). Có bao nhiêu kết quả làm cho sự kiện “%s” xảy ra?' % v,
              str(n), nb(n, [4, 4 - n, n + 1]), 'Outcomes: HH, HT, TH, TT; the event: %s.' % ', '.join(Se), 'Các kết quả: NN, NS, SN, SS; sự kiện xảy ra: %s.' % ', '.join(Sv))
def b42_cards(r, lv):
    n = r.randint(8, 20); k = PICK(r, [2, 3, 4, 5]); c = n // k
    return Q4('A box contains %d cards numbered 1 to %d. One card is drawn. How many outcomes make the event “the number is a multiple of %d” occur?' % (n, n, k), 'Một hộp có %d thẻ ghi số từ 1 đến %d. Rút một thẻ. Có bao nhiêu kết quả làm cho sự kiện “số trên thẻ là bội của %d” xảy ra?' % (n, n, k),
              str(c), nb(c, [n - c, c + 1, k]), 'Multiples of %d: %s.' % (k, ST(range(k, n + 1, k))), 'Các bội của %d: %s.' % (k, ST(range(k, n + 1, k))))

TF42 = [('Tossing a coin has 2 possible outcomes.', 'Tung một đồng xu có 2 kết quả có thể.', True, 'Heads or tails.', 'Mặt ngửa hoặc mặt sấp.'),
        ('Rolling a six-sided die has 7 possible outcomes.', 'Gieo một con xúc xắc sáu mặt có 7 kết quả có thể.', False, 'There are 6 outcomes: 1, 2, 3, 4, 5, 6.', 'Có 6 kết quả: 1; 2; 3; 4; 5; 6.'),
        ('When a die is rolled, the event “the number is 8” cannot occur.', 'Khi gieo xúc xắc, sự kiện “xuất hiện mặt 8 chấm” không thể xảy ra.', True, 'A die has faces 1 to 6.', 'Xúc xắc chỉ có các mặt 1 đến 6 chấm.'),
        ('When two coins are tossed, the possible outcomes are HH, HT, TH, TT.', 'Khi tung hai đồng xu, các kết quả có thể là NN, NS, SN, SS.', True, 'Four outcomes.', 'Bốn kết quả.'),
        ('The event “an even number” occurs when a die shows 3.', 'Sự kiện “số chấm là số chẵn” xảy ra khi xúc xắc xuất hiện mặt 3 chấm.', False, '3 is odd.', '3 là số lẻ.')]
def b42_tf_calc(r, lv):
    e, v, f = PICK(r, DIEEV); x = r.randint(1, 6)
    return dict(en='A die shows %d, so the event “the number %s” occurs.' % (x, e), vi='Xúc xắc xuất hiện mặt %d chấm nên sự kiện “số chấm xuất hiện %s” xảy ra.' % (x, v), ans=f(x), ee='Check %d.' % x, ev='Kiểm tra số %d.' % x)
def b42_short(r, lv): q = b42_cards(r, lv); return SH(q, q['opts'][0])
def b42_short2(r, lv): q = b42_count(r, lv); return SH(q, q['opts'][0])

L42_GROUPS = [[('mcq', b42_count), ('mcq', b42_occur), ('mcq', b42_count)], [('tf', TFX(TF42)), ('tf', b42_tf_calc)], [('short', b42_short), ('short', b42_short2)],
              [('mcq', b42_occur), ('mcq', b42_poss), ('mcq', b42_count)], [('mcq', b42_event), ('mcq', b42_poss), ('mcq', b42_two)],
              [('mcq', b42_event), ('mcq', b42_two), ('mcq', b42_cards)], [('mcq', b42_two), ('mcq', b42_event), ('mcq', b42_cards)]]

# =====================================================================================================
# BÀI 43. XÁC SUẤT THỰC NGHIỆM
# =====================================================================================================
def pq(g, others): return QFR(g, others)
def QFR(g, c):
    out = []
    for x in list(c) + [g + Fr(1, 10), 1 - g + Fr(1, 20)]:
        x = Fr(x)
        if 0 < x and x != g and FR(x) not in out: out.append(FR(x))
    return out[:3]
def b43_coin(r, lv):
    n = PICK(r, [20, 25, 30, 40, 50, 60, 80, 100]); k = r.randint(int(n * .3), int(n * .7)); w = PICK(r, ['H', 'T']); nm = PICK(r, NAMES)
    c = k if w == 'H' else n - k; p = Fr(c, n)
    return Q4('%s tosses a coin %d times and gets heads %d times. What is the experimental probability of getting %s?' % (nm, n, k, 'heads' if w == 'H' else 'tails'),
              'Bạn %s tung một đồng xu %d lần, có %d lần xuất hiện mặt ngửa. Xác suất thực nghiệm xuất hiện mặt %s là' % (nm, n, k, 'ngửa' if w == 'H' else 'sấp'),
              FR(p), QFR(p, [Fr(n - c, n), Fr(c, n - c) if n != 2 * c else Fr(c + 1, n), Fr(c, 100) if n != 100 else Fr(c + 2, n)]),
              '%s occurred %d times out of %d: \\(\\dfrac{%d}{%d}=%s\\).' % ('Heads' if w == 'H' else 'Tails', c, n, c, n, FR(p)), 'Mặt %s xuất hiện %d lần trong %d lần tung: \\(\\dfrac{%d}{%d}=%s\\).' % ('ngửa' if w == 'H' else 'sấp', c, n, c, n, FR(p)))
def b43_die(r, lv):
    n = PICK(r, [30, 40, 50, 60, 100, 120]); f = r.randint(1, 6); k = r.randint(n // 10, n // 4); p = Fr(k, n)
    return Q4('A die is rolled %d times. The number %d appears %d times. What is the experimental probability of rolling a %d?' % (n, f, k, f), 'Gieo một con xúc xắc %d lần, mặt %d chấm xuất hiện %d lần. Xác suất thực nghiệm xuất hiện mặt %d chấm là' % (n, f, k, f),
              FR(p), QFR(p, [Fr(n - k, n), Fr(1, 6) if p != Fr(1, 6) else Fr(1, 5), Fr(k, n + k)]), '\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, FR(p)), '\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, FR(p)))
def spin(r):
    cs = r.sample(COLOR, 4); n = PICK(r, [40, 50, 60, 80, 100, 120])
    while True:
        a = [r.randint(n // 8, n // 3) for _ in range(3)]
        if sum(a) < n - 4: break
    v = a + [n - sum(a)]
    return cs, v, n
def b43_spin(r, lv):
    cs, v, n = spin(r); i = r.randrange(4); p = Fr(v[i], n)
    fig = TABLE_Q([('Color', 'Màu')] + [c for c in cs], [[('Number of times', 'Số lần')] + v])
    return QF('A spinner is spun %d times; the results are shown in the table. What is the experimental probability of landing on %s?' % (n, cs[i][0].lower()), 'Quay một vòng quay %d lần, kết quả cho ở bảng. Xác suất thực nghiệm để mũi tên chỉ vào màu %s là' % (n, cs[i][1].lower()),
              FR(p), QFR(p, [Fr(v[(i + 1) % 4], n), Fr(n - v[i], n), Fr(1, 4) if p != Fr(1, 4) else Fr(1, 3)]), '\\(\\dfrac{%d}{%d}=%s\\).' % (v[i], n, FR(p)), '\\(\\dfrac{%d}{%d}=%s\\).' % (v[i], n, FR(p)), fig)
def b43_est(r, lv):
    k = PICK(r, ['spin', 'throw'])
    if k == 'spin':
        n = PICK(r, [40, 50, 80, 100]); c = r.randint(n // 5, n // 2); N = PICK(r, [200, 300, 400, 500, 800]); p = Fr(c, n); E = p * N
        if E.denominator != 1 or N <= n: raise AssertionError
        col = PICK(r, COLOR)
        return Q4('A spinner landed on %s %d times in %d spins. Use the experimental probability to estimate how many times it lands on %s in %d spins.' % (col[0].lower(), c, n, col[0].lower(), N),
                  'Một vòng quay chỉ vào màu %s %d lần trong %d lần quay. Dùng xác suất thực nghiệm, hãy ước lượng số lần chỉ vào màu %s trong %d lần quay.' % (col[1].lower(), c, n, col[1].lower(), N),
                  str(E), nb(int(E), [N - int(E), c + N - n, int(E) + 10]), '\\(%d\\cdot %s=%d\\).' % (N, FR(p), E), '\\(%d\\cdot %s=%d\\).' % (N, FR(p), E))
    n = PICK(r, [20, 25, 40, 50]); c = r.randint(n // 3, n * 4 // 5); N = PICK(r, [50, 75, 100, 150, 200]); p = Fr(c, n); E = p * N
    if E.denominator != 1: raise AssertionError
    nm = PICK(r, NAMES)
    return Q4('In %d free throws, %s scores %d times. Estimate how many times %s may score in %d similar throws.' % (n, nm, c, nm, N), 'Trong %d lần ném phạt, bạn %s ném trúng %d lần. Hãy ước lượng số lần bạn ném trúng trong %d lần ném tương tự.' % (n, nm, c, N),
              str(E), nb(int(E), [N - int(E), c * N // n + 5, c + (N - n)]), 'Experimental probability \\(%s\\); \\(%d\\cdot %s=%d\\).' % (FR(p), N, FR(p), E), 'Xác suất thực nghiệm \\(%s\\); \\(%d\\cdot %s=%d\\).' % (FR(p), N, FR(p), E))
def b43_back(r, lv):
    n = PICK(r, [20, 25, 40, 50]); k = r.randint(n // 4, n * 3 // 4); p = Fr(k, n)
    if p.denominator not in (2, 4, 5, 10, 20, 25, 50): raise AssertionError
    return Q4('A die is rolled %d times. The experimental probability of an even number is \\(%s\\). How many even outcomes were recorded?' % (n, DEC(p)), 'Gieo một con xúc xắc %d lần, xác suất thực nghiệm xuất hiện mặt có số chấm chẵn là \\(%s\\). Có bao nhiêu lần xuất hiện mặt chẵn?' % (n, DEC(p)),
              str(k), nb(k, [n - k, k + 2, int(round(float(p) * 100))]), '\\(%d\\cdot %s=%d\\).' % (n, DEC(p), k), '\\(%d\\cdot %s=%d\\).' % (n, DEC(p), k))
def b43_trust(r, lv):
    a, b = r.sample(NAMES, 2); n1 = PICK(r, [10, 20]); n2 = PICK(r, [200, 500, 1000]); k1 = r.randint(n1 * 3 // 10, n1 * 7 // 10); k2 = n2 // 2 + r.randint(-n2 // 25, n2 // 25)
    return Q4('%s tosses a coin %d times and gets %d heads; %s tosses the same coin %d times and gets %d heads. Whose result is the better estimate of the probability of heads?' % (a, n1, k1, b, n2, k2),
              'Bạn %s tung đồng xu %d lần được %d lần mặt ngửa; bạn %s tung %d lần được %d lần mặt ngửa. Kết quả của bạn nào cho ước lượng tốt hơn về khả năng xuất hiện mặt ngửa?' % (a, n1, k1, b, n2, k2),
              tx('%s’s, because there are more trials' % b, 'Của bạn %s, vì số lần thử nhiều hơn' % b), [tx('%s’s, because there are fewer trials' % a, 'Của bạn %s, vì số lần thử ít hơn' % a), tx('They are equally good', 'Như nhau'), tx('Neither result can be used', 'Không dùng được kết quả nào')],
              'The more trials, the more reliable the experimental probability.', 'Số lần thử càng nhiều thì xác suất thực nghiệm càng đáng tin cậy.')

TF43 = [('Experimental probability = number of times the event occurs ÷ total number of trials.', 'Xác suất thực nghiệm = số lần sự kiện xảy ra : tổng số lần thực hiện.', True, 'Definition.', 'Định nghĩa.'),
        ('If heads occurs 28 times in 50 tosses, the experimental probability of tails is \\(\\dfrac{22}{50}=\\dfrac{11}{25}\\).', 'Tung đồng xu 50 lần, mặt ngửa xuất hiện 28 lần thì xác suất thực nghiệm xuất hiện mặt sấp là \\(\\dfrac{22}{50}=\\dfrac{11}{25}\\).', True, '\\(50-28=22\\).', '\\(50-28=22\\).'),
        ('An experimental probability can be greater than 1.', 'Xác suất thực nghiệm có thể lớn hơn 1.', False, 'The event cannot occur more often than the number of trials.', 'Số lần sự kiện xảy ra không vượt quá số lần thực hiện.'),
        ('Repeating an experiment always gives exactly the same results.', 'Lặp lại một thí nghiệm luôn cho kết quả giống hệt nhau.', False, 'Results change from one experiment to another.', 'Kết quả có thể khác nhau ở mỗi lần.'),
        ('The experimental probabilities of heads and tails in the same experiment add up to 1.', 'Trong cùng một thí nghiệm tung đồng xu, tổng xác suất thực nghiệm của mặt ngửa và mặt sấp bằng 1.', True, 'Heads + tails = all trials.', 'Số lần ngửa + số lần sấp = tổng số lần tung.')]
def b43_tf_calc(r, lv):
    n = PICK(r, [20, 40, 50, 60]); k = r.randint(n // 4, n * 3 // 4); ok = r.random() < .5; p = Fr(k, n) if ok else Fr(n - k, n)
    if p == Fr(k, n) and not ok: raise AssertionError
    return dict(en='In %d tosses, heads occurs %d times; the experimental probability of heads is \\(%s\\).' % (n, k, FR(p)), vi='Tung đồng xu %d lần, mặt ngửa xuất hiện %d lần; xác suất thực nghiệm xuất hiện mặt ngửa là \\(%s\\).' % (n, k, FR(p)), ans=ok,
                ee='\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, FR(Fr(k, n))), ev='\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, FR(Fr(k, n))))
def b43_short(r, lv):
    n = PICK(r, [20, 25, 40, 50, 100]); k = r.randint(n // 4, n * 3 // 4); p = Fr(k, n); nm = PICK(r, NAMES); w = PICK(r, [('heads', 'ngửa'), ('tails', 'sấp')])
    c = k if w[0] == 'heads' else n - k; p = Fr(c, n)
    return dict(en='%s tosses a coin %d times and gets %s %d times. Write the experimental probability of getting %s as a decimal.' % (nm, n, w[0], c, w[0]), vi='Bạn %s tung đồng xu %d lần, mặt %s xuất hiện %d lần. Viết xác suất thực nghiệm xuất hiện mặt %s dưới dạng số thập phân.' % (nm, n, w[1], c, w[1]),
                key=('%.4f' % float(p)).rstrip('0').rstrip('.'), ee='\\(\\dfrac{%d}{%d}=%s\\).' % (c, n, DEC(p)), ev='\\(\\dfrac{%d}{%d}=%s\\).' % (c, n, DEC(p)), hint=('A decimal point or comma is accepted.', 'Có thể gõ dấu phẩy hoặc dấu chấm.'))
def b43_short2(r, lv): q = b43_est(r, lv); return SH(q, q['opts'][0])

L43_GROUPS = [[('mcq', b43_coin), ('mcq', b43_die), ('mcq', b43_coin)], [('tf', TFX(TF43)), ('tf', b43_tf_calc)], [('short', b43_short), ('short', b43_short2)],
              [('mcq', b43_coin), ('mcq', b43_die), ('mcq', b43_trust)], [('mcq', b43_spin), ('mcq', b43_die), ('mcq', b43_coin)],
              [('mcq', b43_spin), ('mcq', b43_est), ('mcq', b43_back)], [('mcq', b43_est), ('mcq', b43_back), ('mcq', b43_spin)]]

_FEW = ('b38_type', 'b38_method', 'b42_poss', 'b42_two', 'b42_count', 'b43_trust', 'b42_occur', 'b38_bad', 'b42_event')
def _ctx(f):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); c = '6' + PICK(r, 'ABCDEGH'); n = r.randint(1, 12)
        q['en'] = 'Card %d, %s (class %s): ' % (n, nm, c) + q['en']; q['vi'] = 'Thẻ số %d, bạn %s (lớp %s): ' % (n, nm, c) + q['vi']; return q
    g.__name__ = f.__name__; return g
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g):
            if _b.__name__ in _FEW + ('b42_short2', 'b39_short2') or _b.__name__[:3] in ('b39', 'b40', 'b41') and 'tf' not in _b.__name__ and _k != 'tf': _g[_i] = (_k, _ctx(_b))
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
