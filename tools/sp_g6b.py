# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 3. Số nguyên (Bài 13–17).
Bám theo TLTA Toán 6 (2026), Lesson 13–17 (Worked Examples, Worksheet) và SGK KNTT 6.
Quy ước (GV duyệt 04/12/2026): Q10 – số âm sau dấu phép tính đặt trong ngoặc; đọc −3 là “negative three”;
Q11 – ước của số nguyên: divisor; phép chia Mức 1 “:”, Mức 2–3 “÷”; liệt kê bằng dấu chấm phẩy."""
import math
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ
from sp_g6 import G, P, FL, facs

def zp(n):
    """Số nguyên trong biểu thức: số âm đặt trong ngoặc."""
    return '(%d)' % n if n < 0 else str(n)
def GZ(n): return '-' + G(-n) if n < 0 else G(n)
def SL(xs): return '; '.join(map(str, xs))
def nz(r, lo, hi):
    while True:
        x = r.randint(lo, hi)
        if x: return x
CITIES = ['Sa Pa', 'Moscow', 'Seoul', 'Tokyo', 'Beijing', 'Ottawa', 'Oslo', 'Berlin', 'Helsinki']
CITIES_VI = {'Ha Noi': 'Hà Nội', 'Sa Pa': 'Sa Pa', 'Moscow': 'Mát-xcơ-va', 'Seoul': 'Xơ-un', 'Tokyo': 'Tô-ky-ô', 'Beijing': 'Bắc Kinh', 'Ottawa': 'Ốt-ta-oa', 'Oslo': 'Ô-xlô', 'Berlin': 'Béc-lin', 'Helsinki': 'Hen-xin-ki'}

# =====================================================================================================
# BÀI 13. TẬP HỢP CÁC SỐ NGUYÊN
# =====================================================================================================
def b13_real(r, lv):
    k = PICK(r, ['sea', 'temp', 'floor', 'money', 'year', 'mount'])
    if k == 'sea':
        d = r.randint(5, 300); ob = PICK(r, [('A diver', 'Một thợ lặn'), ('A submarine', 'Một tàu ngầm'), ('A coral reef', 'Một rạn san hô'), ('A shipwreck', 'Xác một con tàu đắm')])
        return Q4('%s is %d m below sea level. Which integer represents its position (sea level is 0)?' % (ob[0], d), '%s ở độ sâu %d m dưới mực nước biển. Số nguyên nào biểu diễn vị trí đó (mực nước biển là 0)?' % (ob[1], d),
                  '-%d' % d, [str(d), '-%d' % (d + 10), '0'], 'Below sea level means a negative integer: \\(-%d\\).' % d, 'Dưới mực nước biển biểu diễn bằng số nguyên âm: \\(-%d\\).' % d)
    if k == 'mount':
        h = r.randint(150, 3143); ob = PICK(r, [('The top of a hill', 'Đỉnh một quả đồi'), ('A weather station', 'Một trạm khí tượng'), ('A mountain village', 'Một bản làng trên núi')])
        return Q4('%s is %s m above sea level. Which integer represents its height?' % (ob[0], G(h)), '%s ở độ cao %s m so với mực nước biển. Số nguyên nào biểu diễn độ cao đó?' % (ob[1], G(h)),
                  G(h), ['-' + G(h), G(h + 100), '-' + G(h - 100)], 'Above sea level: a positive integer.', 'Trên mực nước biển: số nguyên dương.')
    if k == 'temp':
        t = r.randint(2, 30); c = PICK(r, CITIES)
        return Q4('The temperature in %s is %d degrees below zero. Which integer shows it in °C?' % (c, t), 'Nhiệt độ ở %s là %d độ dưới 0 °C. Số nguyên nào biểu diễn nhiệt độ đó?' % (CITIES_VI[c], t),
                  '-%d' % t, [str(t), '-%d' % (t + 1), '%d' % (t - 1)], '%d degrees below zero is \\(-%d\\) °C.' % (t, t), '%d độ dưới 0 °C là \\(-%d\\) °C.' % (t, t))
    if k == 'floor':
        f = r.randint(1, 4)
        return Q4('In a building the ground floor is 0. Which integer represents basement level %d?' % f, 'Trong một tòa nhà, tầng trệt ứng với số 0. Số nguyên nào biểu diễn tầng hầm thứ %d?' % f,
                  '-%d' % f, [str(f), '0', '-%d' % (f + 1)], 'Floors below the ground floor are negative.', 'Các tầng dưới tầng trệt biểu diễn bằng số âm.')
    if k == 'money':
        m = 1000 * r.randint(10, 90); nm = PICK(r, NAMES)
        return Q4('%s spends %s VND. If money received is positive, which integer represents this change?' % (nm, P(m)), 'Bạn %s tiêu %s đồng. Nếu tiền nhận được biểu diễn bằng số dương thì số nguyên nào biểu diễn thay đổi này?' % (nm, P(m)),
                  '-' + G(m), [G(m), '-' + G(m // 1000), '0'], 'Money spent is negative.', 'Tiền tiêu đi biểu diễn bằng số âm.')
    y = r.randint(100, 900)
    return Q4('Taking year 0 as the reference, which integer represents the year %d BC?' % y, 'Lấy năm 0 làm mốc, số nguyên nào biểu diễn năm %d trước Công nguyên?' % y,
              '-%d' % y, [str(y), '-%d' % (y + 100), '%d' % (2000 - y)], 'Years BC are negative.', 'Các năm trước Công nguyên biểu diễn bằng số âm.')

def b13_member(r, lv):
    a = r.randint(2, 30); k = PICK(r, ['neg', 'pos', 'nat'])
    if k == 'neg': good, bads = '-%d\\in\\mathbb{Z}' % a, ['-%d\\in\\mathbb{N}' % a, '%d\\notin\\mathbb{Z}' % a, '-%d\\notin\\mathbb{Z}' % a]
    elif k == 'pos': good, bads = '%d\\in\\mathbb{N}' % a, ['%d\\notin\\mathbb{Z}' % a, '-%d\\in\\mathbb{N}' % a, '0\\notin\\mathbb{Z}']
    else: good, bads = '0\\in\\mathbb{Z}', ['-%d\\in\\mathbb{N}' % a, '-%d\\notin\\mathbb{Z}' % a, '%d\\notin\\mathbb{N}' % a]
    return Q4('Which statement is correct?', 'Khẳng định nào đúng?', good, bads, '\\(\\mathbb{Z}=\\{\\ldots; -2; -1; 0; 1; 2; \\ldots\\}\\); negative integers are not natural numbers.',
              '\\(\\mathbb{Z}=\\{\\ldots; -2; -1; 0; 1; 2; \\ldots\\}\\); số nguyên âm không là số tự nhiên.')

def _b13_member(r, lv):
    q = b13_member(r, lv); nm = PICK(r, NAMES); n = r.randint(2, 9)
    q['en'] = 'Question %d from %s’s worksheet. ' % (n, nm) + q['en']; q['vi'] = 'Câu %d trong phiếu học tập của bạn %s. ' % (n, nm) + q['vi']; return q

def b13_opp(r, lv):
    a = nz(r, -200, 200)
    return Q4('What is the opposite number of \\(%d\\)?' % a, 'Số đối của \\(%d\\) là' % a, str(-a), [str(a), '0', str(-a + (1 if a > 0 else -1))],
              'Opposite numbers are at the same distance from 0 on opposite sides: \\(%d\\) and \\(%d\\).' % (a, -a), 'Hai số đối nhau cách đều 0 và nằm về hai phía của 0: \\(%d\\) và \\(%d\\).' % (a, -a))

def b13_compare(r, lv):
    k = PICK(r, ['nn', 'np', 'n0'])
    if k == 'nn':
        a, b = r.sample(range(-60, -1), 2)
    elif k == 'np': a, b = r.randint(-60, -1), r.randint(1, 60)
    else: a, b = r.randint(-60, -1), 0
    if r.random() < .5: a, b = b, a
    sym = '\\lt ' if a < b else '\\gt '
    return Q4('Compare \\(%d\\) and \\(%d\\). Which statement is correct?' % (a, b), 'So sánh \\(%d\\) và \\(%d\\). Khẳng định nào đúng?' % (a, b), '%d%s%d' % (a, sym, b), ['%d%s%d' % (a, '\\gt ' if a < b else '\\lt ', b), '%d=%d' % (a, b) if a != -b else '%d=%d' % (abs(a), b), '%d%s%d' % (-a, sym, -b) if -a != -b else '%d\\gt %d' % (a, b)],
              'On the number line, the smaller integer lies to the left. %s' % ('For negative integers: the one farther from 0 is smaller.' if k == 'nn' else 'Every negative integer is less than 0 and less than every positive integer.'),
              'Trên trục số, số nhỏ hơn nằm bên trái. %s' % ('Với hai số nguyên âm: số nào xa 0 hơn thì nhỏ hơn.' if k == 'nn' else 'Mọi số nguyên âm đều nhỏ hơn 0 và nhỏ hơn mọi số nguyên dương.'))

def _b13_compare(r, lv):
    q = b13_compare(r, lv); t = PICK(r, [('red', 'Đỏ'), ('blue', 'Xanh'), ('green', 'Lục'), ('yellow', 'Vàng')])
    q['en'] = 'The %s team draws two cards. ' % t[0] + q['en']; q['vi'] = 'Đội %s rút được hai thẻ số. ' % t[1] + q['vi']; return q

def b13_order(r, lv):
    xs = r.sample([x for x in range(-25, 26) if x], 4); k = PICK(r, ['inc', 'dec']); o = sorted(xs, reverse=(k == 'dec'))
    wrong_abs = sorted(xs, key=abs, reverse=(k == 'dec'))
    bads = [sorted(xs, reverse=(k != 'dec')), wrong_abs if wrong_abs != o else [o[1], o[0], o[2], o[3]], [o[0], o[2], o[1], o[3]]]
    return Q4('Arrange \\(%s\\) in %s order.' % (SL(xs), 'increasing' if k == 'inc' else 'decreasing'), 'Sắp xếp các số \\(%s\\) theo thứ tự %s.' % (SL(xs), 'tăng dần' if k == 'inc' else 'giảm dần'),
              SL(o), [SL(b) for b in bads], 'Negative integers come before 0 and the positive integers; \\(-a\\lt -b\\) when \\(a\\gt b\\).', 'Số nguyên âm đứng trước 0 và các số dương; \\(-a\\lt -b\\) khi \\(a\\gt b\\).')

def b13_temps(r, lv):
    cs = r.sample(CITIES, 4); ts = r.sample(range(-15, 12), 4); k = PICK(r, ['low', 'high'])
    if sum(1 for t in ts if t < 0) < 2: raise AssertionError
    i = ts.index(min(ts) if k == 'low' else max(ts))
    en = ', '.join('%s \\(%d\\) °C' % (c, t) for c, t in zip(cs, ts)); vi = '; '.join('%s \\(%d\\) °C' % (CITIES_VI[c], t) for c, t in zip(cs, ts))
    return Q4('At 6 a.m. the temperatures were: %s. Which city had the %s temperature?' % (en, 'lowest' if k == 'low' else 'highest'), 'Lúc 6 giờ sáng nhiệt độ ở các thành phố là: %s. Thành phố nào có nhiệt độ %s?' % (vi, 'thấp nhất' if k == 'low' else 'cao nhất'),
              tx(cs[i], CITIES_VI[cs[i]]), [tx(c, CITIES_VI[c]) for j, c in enumerate(cs) if j != i], 'In increasing order: \\(%s\\).' % SL(sorted(ts)), 'Theo thứ tự tăng dần: \\(%s\\).' % SL(sorted(ts)))

def b13_count(r, lv):
    a = r.randint(-15, -1); b = r.randint(1, 15); k = PICK(r, ['lt', 'le'])
    n = b - a - 1 if k == 'lt' else b - a + 1; s = '\\lt ' if k == 'lt' else '\\le '
    return Q4('How many integers \\(x\\) satisfy \\(%d%sx%s%d\\)?' % (a, s, s, b), 'Có bao nhiêu số nguyên \\(x\\) thỏa mãn \\(%d%sx%s%d\\)?' % (a, s, s, b),
              str(n), [str(x) for x in [n - 1, n + 1, n + 2, b - a, b + a] if x != n and x > 0],
              'Count the integers from %d to %d (0 included): %d.' % (a + 1 if k == 'lt' else a, b - 1 if k == 'lt' else b, n), 'Đếm các số nguyên từ %d đến %d (kể cả số 0): %d số.' % (a + 1 if k == 'lt' else a, b - 1 if k == 'lt' else b, n))

def b13_line(r, lv):
    a = r.randint(-9, 9); d = r.randint(2, 9); k = PICK(r, ['right', 'left']); b = a + d if k == 'right' else a - d
    nm = PICK(r, [('A frog', 'Một chú ếch'), ('An ant', 'Một chú kiến'), ('A robot', 'Một chú rô-bốt')])
    return Q4('%s stands at the point \\(%d\\) on a number line and jumps %d units to the %s. At which point does it land?' % (nm[0], a, d, k), '%s đứng ở điểm \\(%d\\) trên trục số rồi nhảy %d đơn vị sang %s. Nó dừng ở điểm nào?' % (nm[1], a, d, 'phải' if k == 'right' else 'trái'),
              str(b), [str(x) for x in [a - d if k == 'right' else a + d, -b if b else d, b + 1]], 'Moving right adds, moving left subtracts: \\(%d%s%d=%d\\).' % (a, '+' if k == 'right' else '-', d, b), 'Sang phải là cộng, sang trái là trừ: \\(%d%s%d=%d\\).' % (a, '+' if k == 'right' else '-', d, b))

TF13 = [('Every natural number is an integer.', 'Mọi số tự nhiên đều là số nguyên.', True), ('0 is a positive integer.', 'Số 0 là số nguyên dương.', False),
        ('\\(-8\\gt -5\\) because \\(8\\gt 5\\).', '\\(-8\\gt -5\\) vì \\(8\\gt 5\\).', False), ('Every negative integer is less than every positive integer.', 'Mọi số nguyên âm đều nhỏ hơn mọi số nguyên dương.', True),
        ('The opposite number of 0 is 0.', 'Số đối của 0 là 0.', True), ('On a horizontal number line, \\(-3\\) lies to the right of \\(-1\\).', 'Trên trục số nằm ngang, điểm \\(-3\\) nằm bên phải điểm \\(-1\\).', False)]

def b13_tf_calc(r, lv):
    a, b = r.sample(range(-40, 41), 2); ok = r.random() < .5; s = ('\\lt ' if a < b else '\\gt ') if ok else ('\\gt ' if a < b else '\\lt ')
    return dict(en='\\(%d%s%d\\).' % (a, s, b), vi='\\(%d%s%d\\).' % (a, s, b), ans=ok, ee='\\(%d%s%d\\).' % (a, '\\lt ' if a < b else '\\gt ', b), ev='\\(%d%s%d\\).' % (a, '\\lt ' if a < b else '\\gt ', b))

def b13_short(r, lv):
    q = b13_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b13_short2(r, lv):
    q = b13_line(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

L13_GROUPS = [[('mcq', b13_real), ('mcq', _b13_member), ('mcq', b13_opp)], [('tf', TFQ(TF13)), ('tf', b13_tf_calc)], [('short', b13_short), ('short', b13_short2)],
              [('mcq', b13_real), ('mcq', b13_opp), ('mcq', _b13_compare)], [('mcq', _b13_compare), ('mcq', b13_order), ('mcq', b13_line)],
              [('mcq', b13_order), ('mcq', b13_count), ('mcq', b13_temps)], [('mcq', b13_temps), ('mcq', b13_line), ('mcq', b13_real)]]

# =====================================================================================================
# BÀI 14. PHÉP CỘNG VÀ PHÉP TRỪ SỐ NGUYÊN
# =====================================================================================================
def b14_add(r, lv):
    k = PICK(r, ['nn', 'np', 'pn'])
    if k == 'nn': a, b = -r.randint(5, 90), -r.randint(5, 90)
    elif k == 'np': a, b = -r.randint(5, 90), r.randint(5, 90)
    else: a, b = r.randint(5, 90), -r.randint(5, 90)
    if abs(a) == abs(b): b += -1 if b < 0 else 1
    v = a + b
    bads = [-v, abs(a) + abs(b) if abs(a) + abs(b) != v else -(abs(a) + abs(b)), abs(a) - abs(b) if abs(a) - abs(b) not in (v, -v) else v + 10]
    rule = ('Same signs: add the numbers without signs and keep the sign.', 'Cùng dấu: cộng hai phần số tự nhiên rồi đặt dấu chung.') if k == 'nn' else ('Different signs: subtract the smaller number without sign from the larger one; keep the sign of the larger.', 'Khác dấu: lấy phần số tự nhiên lớn trừ phần nhỏ, đặt dấu của số có phần số tự nhiên lớn hơn.')
    return Q4('Calculate \\(%s+%s\\).' % (zp(a), zp(b)), 'Tính \\(%s+%s\\).' % (zp(a), zp(b)), str(v), [str(x) for x in bads], rule[0] + ' Result \\(%d\\).' % v, rule[1] + ' Kết quả \\(%d\\).' % v)

def b14_sub(r, lv):
    a, b = nz(r, -80, 80), nz(r, -80, 80); v = a - b
    bads = [a + b if a + b != v else v + 2, -v if v else 5, b - a + 2 if b - a + 2 != v else v - 2]
    return Q4('Calculate \\(%s-%s\\).' % (zp(a), zp(b)), 'Tính \\(%s-%s\\).' % (zp(a), zp(b)), str(v), [str(x) for x in bads],
              'Subtracting is adding the opposite: \\(%s-%s=%s+%s=%d\\).' % (zp(a), zp(b), zp(a), zp(-b), v), 'Trừ là cộng với số đối: \\(%s-%s=%s+%s=%d\\).' % (zp(a), zp(b), zp(a), zp(-b), v))

def b14_temp(r, lv):
    t = r.randint(-12, 10); d = r.randint(3, 15); k = PICK(r, ['drop', 'rise']); v = t - d if k == 'drop' else t + d; c = PICK(r, CITIES)
    return Q4('At noon the temperature in %s was \\(%d\\) °C. By midnight it had %s by %d °C. What was the temperature at midnight?' % (c, t, 'dropped' if k == 'drop' else 'risen', d),
              'Buổi trưa nhiệt độ ở %s là \\(%d\\) °C. Đến nửa đêm nhiệt độ %s %d °C. Nhiệt độ lúc nửa đêm là bao nhiêu?' % (CITIES_VI[c], t, 'giảm' if k == 'drop' else 'tăng', d),
              '%d\\text{ °C}' % v, ['%d\\text{ °C}' % x for x in [t + d if k == 'drop' else t - d, -v if v else d, v + 1]],
              '\\(%s%s%d=%d\\).' % (zp(t), '-' if k == 'drop' else '+', d, v), '\\(%s%s%d=%d\\).' % (zp(t), '-' if k == 'drop' else '+', d, v))

def b14_sea(r, lv):
    d = r.randint(40, 250); u = r.randint(10, 60); k = PICK(r, ['rise', 'down']); v = -d + u if k == 'rise' else -d - u
    ob = PICK(r, [('A submarine', 'Một tàu ngầm'), ('A diver', 'Một thợ lặn'), ('A robot fish', 'Một chú cá rô-bốt')])
    return Q4('%s is at \\(-%d\\) m relative to sea level. It then %s %d m. Where is it now?' % (ob[0], d, 'rises' if k == 'rise' else 'goes down', u), '%s đang ở độ cao \\(-%d\\) m so với mực nước biển, sau đó %s %d m. Bây giờ nó ở độ cao nào?' % (ob[1], d, 'nổi lên' if k == 'rise' else 'lặn xuống thêm', u),
              '%d\\text{ m}' % v, ['%d\\text{ m}' % x for x in [-v, -d - u if k == 'rise' else -d + u, v + 10]], '\\((-%d)%s%d=%d\\).' % (d, '+' if k == 'rise' else '-', u, v), '\\((-%d)%s%d=%d\\).' % (d, '+' if k == 'rise' else '-', u, v))

def b14_account(r, lv):
    xs = [1000 * r.randint(10, 150) * PICK(r, [1, -1]) for _ in range(4)]; nm = PICK(r, NAMES); v = sum(xs)
    ex = '+'.join(zp(x) if i else str(x) for i, x in enumerate(xs)).replace('+(', '+(')
    sh = ', '.join('\\(%s%s\\)' % ('+' if x > 0 else '', GZ(x)) for x in xs)
    return Q4('In one day %s’s account changes by %s VND. What is the total change?' % (nm, sh), 'Trong một ngày, tài khoản của bạn %s thay đổi lần lượt: %s đồng. Tổng thay đổi là bao nhiêu?' % (nm, sh.replace(', ', '; ')),
              GZ(v), [GZ(x) for x in [-v if v else 10000, sum(abs(x) for x in xs), v + 20000]],
              'Add the changes: \\(%s\\).' % GZ(v), 'Cộng các thay đổi: \\(%s\\).' % GZ(v))

def b14_quick(r, lv):
    a, b = r.randint(100, 999), r.randint(10, 99); c = PICK(r, [2020, 2024, 2025, 1000, 500]); d = PICK(r, [r.randint(10, 99)])
    k = PICK(r, ['opp', 'round'])
    if k == 'opp':
        xs = [a, -b, c, -a]; r.shuffle(xs); v = c - b; e = '+'.join(zp(x) for x in xs)
        h = ('\\(%d+(-%d)=0\\).' % (a, a), '\\(%d+(-%d)=0\\).' % (a, a))
    else:
        p = r.randint(11, 99); q = 100 - p; m = r.randint(11, 99); xs = [-p, m, -q, -m]; r.shuffle(xs); v = -100; e = '+'.join(zp(x) for x in xs)
        h = ('\\((-%d)+(-%d)=-100\\), \\(%d+(-%d)=0\\).' % (p, q, m, m), '\\((-%d)+(-%d)=-100\\), \\(%d+(-%d)=0\\).' % (p, q, m, m))
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, str(v), [str(x) for x in [-v, v + 2 * b if k == 'opp' else 100 + 2 * m, v - 10]],
              'Group opposite numbers or round sums: ' + h[0], 'Nhóm các số đối nhau hoặc có tổng tròn: ' + h[1])

def b14_findx(r, lv):
    a, x = nz(r, -60, 60), nz(r, -60, 60); k = PICK(r, ['plus', 'minus'])
    if k == 'plus': e = 'x+%s=%d' % (zp(a), x + a); bads = [x + 2 * a, -x, a - x if a - x != x else x + 1]
    else: e = 'x-%s=%d' % (zp(a), x - a); bads = [x - 2 * a, -x, x + 1]
    return Q4('Find the integer \\(x\\): \\(%s\\).' % e, 'Tìm số nguyên \\(x\\), biết \\(%s\\).' % e, 'x=%d' % x, ['x=%d' % b for b in bads if b != x],
              '\\(x=%d\\). Check by substituting.' % x, '\\(x=%d\\). Thử lại bằng cách thay vào.' % x)

def b14_years(r, lv):
    b = r.randint(300, 650); life = r.randint(40, 85); d = -b + life
    nm = PICK(r, [('A scholar', 'Một học giả'), ('A king', 'Một vị vua'), ('A poet', 'Một nhà thơ')])
    return Q4('%s was born in %d BC and died in %d BC. How many years did he live (counting by integers)?' % (nm[0], b, -d), '%s sinh năm %d trước Công nguyên và mất năm %d trước Công nguyên. Ông sống bao nhiêu năm (tính theo hiệu hai số nguyên)?' % (nm[1], b, -d),
              str(life), [str(2 * b - life), str(life - 1), str(life + 1), str(b)], '\\(%s-%s=%s+%d=%d\\).' % (zp(d), zp(-b), zp(d), b, life), '\\(%s-%s=%s+%d=%d\\).' % (zp(d), zp(-b), zp(d), b, life))

TF14 = [('The sum of two negative integers is negative.', 'Tổng của hai số nguyên âm là một số nguyên âm.', True), ('The sum of two integers with different signs is always negative.', 'Tổng của hai số nguyên khác dấu luôn là số âm.', False),
        ('Subtracting an integer is the same as adding its opposite.', 'Trừ một số nguyên là cộng với số đối của nó.', True), ('\\((-5)+(-8)=13\\).', '\\((-5)+(-8)=13\\).', False),
        ('\\(a+(-a)=0\\) for every integer \\(a\\).', '\\(a+(-a)=0\\) với mọi số nguyên \\(a\\).', True), ('Addition of integers is not commutative.', 'Phép cộng số nguyên không có tính chất giao hoán.', False)]

def b14_tf_calc(r, lv):
    a, b = nz(r, -50, 50), nz(r, -50, 50); ok = r.random() < .5; v = a + b; w = v if ok else PICK(r, [-v, abs(a) + abs(b)])
    if (w == v) != ok: raise AssertionError
    return dict(en='\\(%s+%s=%d\\).' % (zp(a), zp(b), w), vi='\\(%s+%s=%d\\).' % (zp(a), zp(b), w), ans=ok, ee='The sum is \\(%d\\).' % v, ev='Tổng bằng \\(%d\\).' % v)

def b14_short(r, lv):
    q = b14_sub(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

def b14_short2(r, lv):
    q = b14_temp(r, lv); return dict(en=q['en'] + ' (in °C)', vi=q['vi'] + ' (đơn vị °C)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

L14_GROUPS = [[('mcq', b14_add), ('mcq', b14_sub), ('mcq', b14_add)], [('tf', TFQ(TF14)), ('tf', b14_tf_calc)], [('short', b14_short), ('short', b14_short2)],
              [('mcq', b14_add), ('mcq', b14_sub), ('mcq', b14_findx)], [('mcq', b14_quick), ('mcq', b14_findx), ('mcq', b14_temp)],
              [('mcq', b14_temp), ('mcq', b14_sea), ('mcq', b14_quick)], [('mcq', b14_account), ('mcq', b14_years), ('mcq', b14_sea)]]

# =====================================================================================================
# BÀI 15. QUY TẮC DẤU NGOẶC
# =====================================================================================================
def _sgn(x, first=False): return ('-%d' % -x if x < 0 else ('%d' % x if first else '+%d' % x))
def b15_remove(r, lv):
    a = r.randint(5, 60); t = [nz(r, -40, 40) for _ in range(3)]; k = PICK(r, ['-', '+'])
    inside = _sgn(t[0], True) + _sgn(t[1]) + _sgn(t[2])
    e = '%d%s(%s)' % (a, k, inside)
    if k == '-': good = '%d%s' % (a, ''.join(_sgn(-x) for x in t)); bads = ['%d%s' % (a, ''.join(_sgn(x) for x in t)), '%d%s%s%s' % (a, _sgn(-t[0]), _sgn(t[1]), _sgn(t[2])), '%d%s' % (a, ''.join(_sgn(-x) for x in t[:2]) + _sgn(t[2]))]
    else: good = '%d%s' % (a, ''.join(_sgn(x) for x in t)); bads = ['%d%s' % (a, ''.join(_sgn(-x) for x in t)), '%d%s%s%s' % (a, _sgn(t[0]), _sgn(-t[1]), _sgn(-t[2])), '%d%s%s%s' % (a, _sgn(-t[0]), _sgn(t[1]), _sgn(t[2]))]
    return Q4('Remove the brackets: \\(%s\\).' % e, 'Bỏ dấu ngoặc trong biểu thức \\(%s\\).' % e, '%s=%s' % (e, good), ['%s=%s' % (e, b) for b in bads if b != good],
              'A “%s” sign before the brackets: %s.' % (k, 'change the sign of every term inside' if k == '-' else 'keep all the signs'), 'Trước dấu ngoặc là dấu “%s”: %s.' % (k, 'đổi dấu tất cả các số hạng trong ngoặc' if k == '-' else 'giữ nguyên dấu các số hạng trong ngoặc'))

def b15_eval(r, lv):
    k = PICK(r, ['a', 'b', 'c'])
    if k == 'a':
        A = PICK(r, [2024, 2025, 1999, 357, 846]); b, c = r.randint(10, 99), r.randint(10, 99); e = '(%d+%d)-(%d-%d)' % (A, b, A, c); v = b + c; h = '%d+%d-%d+%d=%d' % (A, b, A, c, v)
    elif k == 'b':
        A = r.randint(100, 900); b, c = r.randint(10, 99), r.randint(100, 500); e = '%d-(%d+%d-%d)' % (A, c, A, b); v = b - c; h = '%d-%d-%d+%d=%d' % (A, c, A, b, v)
    else:
        A, b = r.randint(10, 99), r.randint(10, 99); e = '[%d+(-%d)]-[-%d-(-%d)]' % (A, b, b, A); v = 0; h = '%d-%d+%d-%d=0' % (A, b, b, A)
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, str(v), [str(x) for x in [-v if v else 2 * A, v + 2 * b, v - 2 * (c if k != 'c' else b)] if x != v][:3] + ([str(v + 1)] if True else []),
              'Remove the brackets: \\(%s\\).' % h, 'Bỏ dấu ngoặc: \\(%s\\).' % h)

def b15_findx(r, lv):
    a, b, x = r.randint(10, 60), r.randint(2, 30), nz(r, -40, 40); c = a - (x - b)
    return Q4('Find the integer \\(x\\): \\(%d-(x-%d)=%d\\).' % (a, b, c), 'Tìm số nguyên \\(x\\), biết \\(%d-(x-%d)=%d\\).' % (a, b, c), 'x=%d' % x, ['x=%d' % v for v in [a - c - b, c - a + b, -x] if v != x] + ['x=%d' % (x + 2)],
              '\\(%d-x+%d=%d\\Rightarrow x=%d+%d-%s=%d\\).' % (a, b, c, a, b, zp(c), x), '\\(%d-x+%d=%d\\Rightarrow x=%d+%d-%s=%d\\).' % (a, b, c, a, b, zp(c), x))

def b15_temp(r, lv):
    t = r.randint(-10, 5); ch = [r.randint(2, 9) * PICK(r, [1, -1]) for _ in range(4)]; v = t + sum(ch); c = PICK(r, CITIES)
    w = lambda x: ('rose by %d' % x) if x > 0 else ('dropped by %d' % -x)
    wv = lambda x: ('tăng %d' % x) if x > 0 else ('giảm %d' % -x)
    return Q4('At 6 a.m. the temperature in %s was \\(%d\\) °C. It then %s, %s, %s and %s degrees. What was the final temperature?' % (c, t, w(ch[0]), w(ch[1]), w(ch[2]), w(ch[3])),
              'Lúc 6 giờ nhiệt độ ở %s là \\(%d\\) °C. Sau đó nhiệt độ lần lượt %s, %s, %s, %s độ. Nhiệt độ cuối cùng là bao nhiêu?' % (CITIES_VI[c], t, wv(ch[0]), wv(ch[1]), wv(ch[2]), wv(ch[3])),
              '%d\\text{ °C}' % v, ['%d\\text{ °C}' % x for x in [t + sum(abs(y) for y in ch), -v if v else 4, v - 2 * ch[3]] if x != v] + ['%d\\text{ °C}' % (v + 1)],
              '\\(%d%s=%d\\).' % (t, ''.join(_sgn(x) for x in ch), v), '\\(%d%s=%d\\).' % (t, ''.join(_sgn(x) for x in ch), v))

def b15_who(r, lv):
    a, b, c, d = r.randint(20, 60), r.randint(10, 30), r.randint(2, 9), r.randint(2, 9); v = a - (b - c) + (-d)
    ns = r.sample(NAMES, 3); wrong1 = a - b - c - d; wrong2 = a - b + c + d
    vals = [(ns[0], wrong1), (ns[1], v), (ns[2], wrong2)]; r.shuffle(vals)
    who = [n for n, x in vals if x == v][0]
    lst = '; '.join('%s got %d' % (n, x) for n, x in vals); lsv = '; '.join('%s được %d' % (n, x) for n, x in vals)
    return Q4('Three students calculate \\(%d-(%d-%d)+(-%d)\\): %s. Who is correct?' % (a, b, c, d, lst), 'Ba bạn tính \\(%d-(%d-%d)+(-%d)\\): %s. Bạn nào đúng?' % (a, b, c, d, lsv),
              tx(who, who), [tx(n, n) for n, x in vals if n != who] + [tx('Nobody', 'Không bạn nào')], '\\(%d-%d+%d-%d=%d\\).' % (a, b, c, d, v), '\\(%d-%d+%d-%d=%d\\).' % (a, b, c, d, v))

TF15 = [('With a “+” sign before the brackets, we keep the signs inside.', 'Khi bỏ dấu ngoặc có dấu “+” đằng trước, ta giữ nguyên dấu các số hạng trong ngoặc.', True),
        ('\\(20-(7+5)=20-7+5\\).', '\\(20-(7+5)=20-7+5\\).', False), ('\\(15+(8-12)=15+8-12\\).', '\\(15+(8-12)=15+8-12\\).', True),
        ('\\(-6-(-4+9)=-6+4-9\\).', '\\(-6-(-4+9)=-6+4-9\\).', True), ('With a “−” sign before the brackets, we change only the sign of the first term.', 'Khi bỏ dấu ngoặc có dấu “−” đằng trước, ta chỉ đổi dấu số hạng đầu tiên.', False)]

def b15_tf_calc(r, lv):
    a, b, c = r.randint(10, 50), r.randint(5, 40), r.randint(5, 40); ok = r.random() < .5; s = '%d-%d+%d' % (a, b, c) if ok else '%d-%d-%d' % (a, b, c)
    return dict(en='\\(%d-(%d-%d)=%s\\).' % (a, b, c, s), vi='\\(%d-(%d-%d)=%s\\).' % (a, b, c, s), ans=ok, ee='\\(%d-(%d-%d)=%d-%d+%d\\).' % (a, b, c, a, b, c), ev='\\(%d-(%d-%d)=%d-%d+%d\\).' % (a, b, c, a, b, c))

def b15_short(r, lv):
    q = b15_eval(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

def b15_short2(r, lv):
    q = b15_findx(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('=')[1], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

L15_GROUPS = [[('mcq', b15_remove), ('mcq', b15_eval), ('mcq', b15_remove)], [('tf', TFQ(TF15)), ('tf', b15_tf_calc)], [('short', b15_short), ('short', b15_short2)],
              [('mcq', b15_remove), ('mcq', b15_eval), ('mcq', b15_remove)], [('mcq', b15_eval), ('mcq', b15_findx), ('mcq', b15_eval)],
              [('mcq', b15_findx), ('mcq', b15_temp), ('mcq', b15_who)], [('mcq', b15_temp), ('mcq', b15_who), ('mcq', b15_findx)]]

# =====================================================================================================
# BÀI 16. PHÉP NHÂN SỐ NGUYÊN
# =====================================================================================================
def b16_mul(r, lv):
    a, b = nz(r, -25, 25), nz(r, -25, 25)
    if a > 0 and b > 0: a = -a
    v = a * b
    return Q4('Calculate \\(%s\\cdot %s\\).' % (zp(a), zp(b)), 'Tính \\(%s\\cdot %s\\).' % (zp(a), zp(b)), str(v), [str(x) for x in [-v, a + b if a + b not in (v, -v) else v + a, v + (b if v + b != -v else 2 * b)]],
              '%s signs: the product is %s; \\(%d\\).' % ('Same' if (a < 0) == (b < 0) else 'Different', 'positive' if v > 0 else 'negative', v), 'Hai số %s dấu: tích là số %s; \\(%d\\).' % ('cùng' if (a < 0) == (b < 0) else 'khác', 'dương' if v > 0 else 'âm', v))

def b16_sign(r, lv):
    n = r.randint(4, 9); k = r.randint(1, n); neg = k % 2 == 1
    return Q4('A product has %d non-zero integer factors; %d of them %s negative and the rest are positive. What is the sign of the product?' % (n, k, 'is' if k == 1 else 'are'), 'Một tích có %d thừa số nguyên khác 0, trong đó %d thừa số âm, còn lại là số dương. Tích mang dấu gì?' % (n, k),
              tx('negative' if neg else 'positive', 'âm' if neg else 'dương'), [tx('positive' if neg else 'negative', 'dương' if neg else 'âm'), tx('zero', 'bằng 0'), tx('it depends on the numbers', 'không xác định được')],
              'An %s number of negative factors gives a %s product.' % ('odd' if neg else 'even', 'negative' if neg else 'positive'), 'Số thừa số âm là số %s nên tích mang dấu %s.' % ('lẻ' if neg else 'chẵn', 'âm' if neg else 'dương'))

def b16_quick(r, lv):
    k = PICK(r, ['25x4', 'dist', 'dist2'])
    if k == '25x4': a = r.randint(11, 99); e = '(-25)\\cdot %s\\cdot 4' % zp(-a); v = 100 * a; h = '[(-25)\\cdot 4]\\cdot(-%d)=(-100)\\cdot(-%d)' % (a, a)
    elif k == 'dist': a = r.randint(2, 9); b = r.randint(1000, 2050); c = r.randint(100, 999); e = '%d\\cdot(%d+%d)+%d\\cdot(-%d)' % (a, c, b, a, b); v = a * c; h = '%d\\cdot(%d+%d-%d)=%d\\cdot %d' % (a, c, b, b, a, c)
    else: a = r.randint(11, 59); b = r.randint(11, 89); e = '(-%d)\\cdot %d+(-%d)\\cdot %d' % (a, b, a, 100 - b); v = -100 * a; h = '(-%d)\\cdot(%d+%d)=(-%d)\\cdot 100' % (a, b, 100 - b, a)
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, G(v) if v > 0 else '-' + G(-v), [(G(x) if x > 0 else '-' + G(-x)) for x in [-v, v + 100 if v > 0 else v - 100, v * 10]],
              '\\(%s=%s\\).' % (h, G(v) if v > 0 else '-' + G(-v)), '\\(%s=%s\\).' % (h, G(v) if v > 0 else '-' + G(-v)))

def b16_game(r, lv):
    p, m = r.randint(3, 10), r.randint(1, 5); c, w = r.randint(3, 15), r.randint(2, 12); nm = PICK(r, NAMES); v = c * p - w * m
    return Q4('In a quiz each correct answer gives \\(+%d\\) points and each wrong answer gives \\(-%d\\) %s. %s has %d correct and %d wrong answers. What is the score?' % (p, m, 'point' if m == 1 else 'points', nm, c, w),
              'Trong một trò chơi, mỗi câu đúng được \\(+%d\\) điểm, mỗi câu sai bị \\(-%d\\) điểm. Bạn %s trả lời đúng %d câu, sai %d câu. Bạn được bao nhiêu điểm?' % (p, m, nm, c, w),
              str(v), [str(x) for x in [c * p + w * m, -v if v else 7, (c + w) * (p - m) if (c + w) * (p - m) != v else v + p]],
              '\\(%d\\cdot %d+%d\\cdot(-%d)=%d\\).' % (c, p, w, m, v), '\\(%d\\cdot %d+%d\\cdot(-%d)=%d\\).' % (c, p, w, m, v))

def b16_dive(r, lv):
    d, t = r.randint(3, 15), r.randint(3, 12); v = -d * t; k = PICK(r, ['sub', 'temp'])
    if k == 'sub':
        return Q4('A submarine goes down %d m each minute for %d minutes. Which integer shows the change in its height?' % (d, t), 'Một tàu ngầm lặn xuống %d m mỗi phút trong %d phút. Số nguyên nào biểu diễn sự thay đổi độ cao của nó?' % (d, t),
                  '%d\\text{ m}' % v, ['%d\\text{ m}' % x for x in [-v, -(d + t), v + d]], '\\(%d\\cdot(-%d)=%d\\).' % (t, d, v), '\\(%d\\cdot(-%d)=%d\\).' % (t, d, v))
    return Q4('In a freezer the temperature drops by %d °C every hour. What is the change in temperature after %d hours?' % (d, t), 'Trong tủ đông, nhiệt độ giảm %d °C mỗi giờ. Sau %d giờ nhiệt độ thay đổi bao nhiêu?' % (d, t),
              '%d\\text{ °C}' % v, ['%d\\text{ °C}' % x for x in [-v, -(d + t), v - d]], '\\(%d\\cdot(-%d)=%d\\).' % (t, d, v), '\\(%d\\cdot(-%d)=%d\\).' % (t, d, v))

def b16_shop(r, lv):
    a, pa, b, pb = r.randint(10, 40), r.randint(2, 9), r.randint(2, 12), r.randint(5, 20); v = a * pa - b * pb; nm = PICK(r, NAMES)
    return Q4('A school stall earns %d thousand VND on each of %d boxes of cake sold, and loses %d thousand VND on each of %d boxes that are damaged. Which integer (in thousand VND) shows the overall profit or loss?' % (pa, a, pb, b),
              'Gian hàng của lớp lãi %d nghìn đồng mỗi hộp bánh bán được (bán được %d hộp) và lỗ %d nghìn đồng mỗi hộp bị hỏng (hỏng %d hộp). Số nguyên nào (đơn vị nghìn đồng) biểu diễn tổng lãi, lỗ?' % (pa, a, pb, b),
              str(v), [str(x) for x in [a * pa + b * pb, -v if v else 5, (a - b) * (pa - pb)] if x != v] + [str(v + 10)],
              '\\(%d\\cdot %d+%d\\cdot(-%d)=%d\\): %s.' % (a, pa, b, pb, v, 'a profit' if v > 0 else ('a loss' if v < 0 else 'no profit, no loss')), '\\(%d\\cdot %d+%d\\cdot(-%d)=%d\\): %s.' % (a, pa, b, pb, v, 'lãi' if v > 0 else ('lỗ' if v < 0 else 'hòa vốn')))

def b16_compare(r, lv):
    a, b, c = nz(r, -9, 9), nz(r, -9, 9), nz(r, -9, 9); v = a * b * c; k = PICK(r, ['0', 'x'])
    e = '%s\\cdot %s\\cdot %s' % (zp(a), zp(b), zp(c))
    good = '%s%s0' % (e, '\\gt ' if v > 0 else '\\lt ')
    return Q4('Without calculating, compare \\(%s\\) with 0.' % e, 'Không tính giá trị, so sánh \\(%s\\) với 0.' % e, good, ['%s%s0' % (e, '\\lt ' if v > 0 else '\\gt '), '%s=0' % e, '%s=%d' % (e, -v)],
              'Count the negative factors: %d.' % sum(1 for x in (a, b, c) if x < 0), 'Đếm số thừa số âm: %d.' % sum(1 for x in (a, b, c) if x < 0))

TF16 = [('The product of two negative integers is positive.', 'Tích của hai số nguyên âm là số nguyên dương.', True), ('The product of two integers with different signs is negative.', 'Tích của hai số nguyên khác dấu là số nguyên âm.', True),
        ('\\((-3)\\cdot(-4)=-12\\).', '\\((-3)\\cdot(-4)=-12\\).', False), ('\\(a\\cdot(-1)=-a\\) for every integer \\(a\\).', '\\(a\\cdot(-1)=-a\\) với mọi số nguyên \\(a\\).', True),
        ('A product with three negative factors is positive.', 'Tích có ba thừa số âm là số dương.', False), ('\\(4\\cdot(-7)=(-7)\\cdot 4\\) shows the commutative property.', '\\(4\\cdot(-7)=(-7)\\cdot 4\\) thể hiện tính chất giao hoán.', True)]

def b16_tf_calc(r, lv):
    a, b = nz(r, -15, 15), nz(r, -15, 15); ok = r.random() < .5; v = a * b; w = v if ok else -v
    if v == 0: raise AssertionError
    return dict(en='\\(%s\\cdot %s=%d\\).' % (zp(a), zp(b), w), vi='\\(%s\\cdot %s=%d\\).' % (zp(a), zp(b), w), ans=ok, ee='The product is \\(%d\\).' % v, ev='Tích bằng \\(%d\\).' % v)

def b16_short(r, lv):
    q = b16_mul(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

def b16_short2(r, lv):
    q = b16_game(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

L16_GROUPS = [[('mcq', b16_mul), ('mcq', b16_sign), ('mcq', b16_mul)], [('tf', TFQ(TF16)), ('tf', b16_tf_calc)], [('short', b16_short), ('short', b16_short2)],
              [('mcq', b16_mul), ('mcq', b16_compare), ('mcq', b16_sign)], [('mcq', b16_quick), ('mcq', b16_compare), ('mcq', b16_quick)],
              [('mcq', b16_dive), ('mcq', b16_quick), ('mcq', b16_game)], [('mcq', b16_game), ('mcq', b16_shop), ('mcq', b16_dive)]]

# =====================================================================================================
# BÀI 17. PHÉP CHIA HẾT. ƯỚC VÀ BỘI CỦA MỘT SỐ NGUYÊN
# =====================================================================================================
def b17_div(r, lv):
    b, q = nz(r, -15, 15), nz(r, -20, 20)
    if b > 0 and q > 0: q = -q
    a = b * q
    return Q4('Calculate \\(%s\\div %s\\).' % (zp(a), zp(b)), 'Tính \\(%s:%s\\).' % (zp(a), zp(b)), str(q), [str(x) for x in [-q, a - b if a - b not in (q, -q) else q + 1, b if b not in (q, -q) else q - 1]],
              '%s signs: the quotient is %s; \\(%d\\div %d=%d\\).' % ('Same' if (a < 0) == (b < 0) else 'Different', 'positive' if q > 0 else 'negative', abs(a), abs(b), abs(q)),
              'Hai số %s dấu: thương là số %s; \\(%d:%d=%d\\).' % ('cùng' if (a < 0) == (b < 0) else 'khác', 'dương' if q > 0 else 'âm', abs(a), abs(b), abs(q)))

def _divs(n): return sorted([-d for d in facs(abs(n))] + facs(abs(n)))
def b17_divisors(r, lv):
    n = PICK(r, [6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21]) * PICK(r, [1, -1]); D = _divs(n); Pd = facs(abs(n))
    return Q4('Which list gives all the divisors of \\(%d\\)?' % n, 'Tập hợp các ước của \\(%d\\) là' % n, '\\{%s\\}' % SL(D), ['\\{%s\\}' % SL(Pd), '\\{%s\\}' % SL(sorted(-d for d in Pd)), '\\{%s\\}' % SL([d for d in D if abs(d) not in (1, abs(n))])],
              'The positive divisors of %d are %s; their opposites are divisors too.' % (abs(n), ', '.join(map(str, Pd))), 'Các ước dương của %d là %s; các số đối của chúng cũng là ước.' % (abs(n), '; '.join(map(str, Pd))))

def b17_multiples(r, lv):
    m = PICK(r, [3, 4, 5, 6, 7, 8, 9]) * PICK(r, [1, -1]); L = abs(m) * r.randint(2, 4) + r.randint(1, abs(m) - 1); M = [x for x in range(-L + 1, L) if x % m == 0]
    return Q4('Which list gives all the multiples of \\(%d\\) that are greater than \\(%d\\) and less than \\(%d\\)?' % (m, -L, L), 'Các bội của \\(%d\\) lớn hơn \\(%d\\) và nhỏ hơn \\(%d\\) là' % (m, -L, L),
              SL(M), [SL([x for x in M if x >= 0]), SL([x for x in M if x != 0]), SL(M + [M[-1] + abs(m)])], 'Multiply \\(%d\\) by \\(0; \\pm 1; \\pm 2; \\ldots\\); do not forget 0.' % m, 'Nhân \\(%d\\) với \\(0; \\pm 1; \\pm 2; \\ldots\\); đừng quên số 0.' % m)

def b17_count(r, lv):
    n = PICK(r, [12, 18, 20, 24, 28, 30, 36, 40, 45]) * PICK(r, [1, -1]); c = 2 * len(facs(abs(n)))
    return Q4('How many integer divisors does \\(%d\\) have?' % n, 'Số \\(%d\\) có bao nhiêu ước nguyên?' % n, str(c), [str(c // 2), str(c - 2), str(c + 2)],
              '%d positive divisors and %d negative divisors.' % (c // 2, c // 2), '%d ước dương và %d ước âm.' % (c // 2, c // 2))

def b17_findx(r, lv):
    a, x = nz(r, -12, 12), nz(r, -15, 15); k = PICK(r, ['mul', 'div'])
    if abs(a) == 1: raise AssertionError
    if k == 'mul': e = ('%s\\cdot x=%d' % (zp(a), a * x),) * 2
    else: e = ('x\\div %s=%d' % (zp(a), x // 1), 'x:%s=%d' % (zp(a), x)); x = x * a
    return Q4('Find the integer \\(x\\): \\(%s\\).' % e[0], 'Tìm số nguyên \\(x\\), biết \\(%s\\).' % e[1], 'x=%d' % x, ['x=%d' % v for v in [-x, x + a, x * a if x * a not in (x, -x) else x - 1] if v != x],
              '\\(x=%d\\); check: substitute it back.' % x, '\\(x=%d\\); thử lại bằng cách thay vào.' % x)

def b17_avg(r, lv):
    n = PICK(r, [5, 7]); avg = r.randint(-8, 3); ts = [avg + r.randint(-4, 4) for _ in range(n - 1)]; ts.append(n * avg - sum(ts)); c = PICK(r, CITIES)
    if any(abs(t - avg) > 9 for t in ts): raise AssertionError
    return Q4('The lowest temperatures in %s on %d days were \\(%s\\) °C. What is the average of these temperatures?' % (c, n, SL(ts)), 'Nhiệt độ thấp nhất ở %s trong %d ngày lần lượt là \\(%s\\) °C. Nhiệt độ trung bình là bao nhiêu?' % (CITIES_VI[c], n, SL(ts)),
              '%d\\text{ °C}' % avg, ['%d\\text{ °C}' % x for x in [-avg if avg else 1, avg - 1, avg + 2]], 'Sum \\(%d\\), divided by %d: \\(%d\\).' % (sum(ts), n, avg), 'Tổng \\(%d\\), chia cho %d: \\(%d\\).' % (sum(ts), n, avg))

def b17_common(r, lv):
    a, b = PICK(r, [(6, 8), (4, 6), (6, 9), (4, 10), (10, 15), (8, 12)]); L = a * b // math.gcd(a, b); lo = -L * r.randint(2, 3) - r.randint(1, L - 1)
    C = [x for x in range(lo + 1, 0) if x % L == 0]; k = PICK(r, ['small', 'big'])
    g = min(C) if k == 'small' else max(C)
    return Q4('An integer is a multiple of both \\(-%d\\) and %d. It is greater than \\(%d\\) and less than 0. What is the %s such integer?' % (a, b, lo, 'smallest' if k == 'small' else 'largest'),
              'Một số nguyên là bội của cả \\(-%d\\) và %d, lớn hơn \\(%d\\) và nhỏ hơn 0. Số %s như vậy là số nào?' % (a, b, lo, 'nhỏ nhất' if k == 'small' else 'lớn nhất'),
              str(g), [str(x) for x in [-a * b if -a * b != g else -2 * a * b, max(C) if k == 'small' else min(C), -g]], 'Common multiples of \\(-%d\\) and \\(%d\\) are multiples of %d; between \\(%d\\) and 0: \\(%s\\).' % (a, b, L, lo, SL(C)), 'Bội chung của \\(-%d\\) và \\(%d\\) là bội của %d; trong khoảng từ \\(%d\\) đến 0: \\(%s\\).' % (a, b, L, lo, SL(C)))

TF17 = [('\\(-3\\) is a divisor of 12.', '\\(-3\\) là ước của 12.', True), ('0 is a divisor of every integer.', 'Số 0 là ước của mọi số nguyên.', False),
        ('If \\(a\\) is a divisor of \\(b\\), then \\(-a\\) is also a divisor of \\(b\\).', 'Nếu \\(a\\) là ước của \\(b\\) thì \\(-a\\) cũng là ước của \\(b\\).', True),
        ('The quotient of two negative integers is negative.', 'Thương của hai số nguyên âm là số nguyên âm.', False), ('0 is a multiple of every non-zero integer.', 'Số 0 là bội của mọi số nguyên khác 0.', True),
        ('The multiples of 8 and the multiples of \\(-8\\) are the same.', 'Các bội của 8 và các bội của \\(-8\\) là như nhau.', True)]

def b17_tf_calc(r, lv):
    b, q = nz(r, -12, 12), nz(r, -12, 12); a = b * q; ok = r.random() < .5; w = q if ok else -q
    return dict(en='\\(%s\\div %s=%d\\).' % (zp(a), zp(b), w), vi='\\(%s:%s=%d\\).' % (zp(a), zp(b), w), ans=ok, ee='The quotient is \\(%d\\).' % q, ev='Thương bằng \\(%d\\).' % q)

def b17_short(r, lv):
    q = b17_div(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

def b17_short2(r, lv):
    q = b17_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L17_GROUPS = [[('mcq', b17_div), ('mcq', b17_divisors), ('mcq', b17_div)], [('tf', TFQ(TF17)), ('tf', b17_tf_calc)], [('short', b17_short), ('short', b17_short2)],
              [('mcq', b17_div), ('mcq', b17_multiples), ('mcq', b17_divisors)], [('mcq', b17_findx), ('mcq', b17_count), ('mcq', b17_multiples)],
              [('mcq', b17_findx), ('mcq', b17_common), ('mcq', b17_avg)], [('mcq', b17_avg), ('mcq', b17_common), ('mcq', b17_findx)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
