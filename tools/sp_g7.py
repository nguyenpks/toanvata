# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương I. Số hữu tỉ (Bài 1–4), Chương II. Số thực (Bài 5–7).
Mỗi hàm trả về dict như sp_g9: mcq (en, vi, opts, ans, ee, ev), tf (ans bool), short (key)."""
from fractions import Fraction as F
import math
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g8c import E, V
from sp_g8e import Q

NAMES = ['An', 'Binh', 'Lan', 'Minh', 'Hoa', 'Nam', 'Mai', 'Tuan', 'Linh', 'Khoa']

def FR(v):
    """Phân số TeX, dấu trừ đặt trước."""
    v = F(v); s = '-' if v < 0 else ''; a = abs(v)
    return s + (str(a.numerator) if a.denominator == 1 else '\\dfrac{%d}{%d}' % (a.numerator, a.denominator))

def term(v):
    """Số thập phân hữu hạn?"""
    d = F(v).denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    return d == 1

def DV(v):
    """Số hữu tỉ dạng thập phân (nếu hữu hạn, ≤ 4 chữ số) hoặc phân số; TeX dùng chung (vn → tách dấu chấm/phẩy)."""
    v = F(v)
    if term(v) and len(num(v).split('.')[-1]) <= 4: return vn(v)
    return FR(v)

def P(v):
    """Bọc ngoặc số âm."""
    s = FR(v) if not isinstance(v, str) else v
    return '\\left(%s\\right)' % s if s.startswith('-') else s

def Q4(en, vi, good, bads, ee, ev):
    out = []
    for b in bads:
        if b != good and b not in out: out.append(b)
    if len(out) < 3: raise AssertionError
    return Q(en, vi, good, out[:3], ee, ev)

def rq(r, lo=-9, hi=9, dens=(2, 3, 4, 5, 6, 8)):
    while True:
        v = F(r.randint(lo, hi), PICK(r, dens))
        if v != 0 and v.denominator > 1: return v

def SH(q, key=None, hint=None):
    d = dict(en=q['en'], vi=q['vi'], key=key, ee=q['ee'], ev=q['ev'])
    if hint: d['hint'] = hint
    return d

HFR = ('Enter a fraction (e.g. -3/4) or a decimal.', 'Nhập phân số (ví dụ -3/4) hoặc số thập phân.')

# =====================================================================================================
# BÀI 1. TẬP HỢP CÁC SỐ HỮU TỈ
# =====================================================================================================
DECS = [F('0.25'), F('-0.75'), F('1.5'), F('-1.25'), F('2.75'), F('-0.6'), F('0.125'), F('-2.4'), F('3.2'), F('-0.35'), F('1.75'), F('-4.5'), F('0.08'), F('-1.6')]

def b1_tofrac(r, lv):
    v = PICK(r, DECS); a = abs(v)
    bads = [FR(-v), FR(F(v.numerator, v.denominator * 10) if v.denominator < 100 else v + 1), FR(v + (1 if v > 0 else -1)), FR(1 / v)]
    s = num(v)
    return Q4(E('Write \\(%(s)s\\) as a fraction in simplest form.', s=s), V('Viết \\(%(s)s\\) dưới dạng phân số tối giản.', s=vn(v)), FR(v), bads,
              E('\\(%(s)s=%(f)s\\).', s=s, f=FR(v)), V('\\(%(s)s=%(f)s\\).', s=vn(v), f=FR(v)))

def b1_opp(r, lv):
    v = PICK(r, [rq(r), PICK(r, DECS), F(r.randint(-12, 12) or 5)]); s = DV(v)
    return Q4('The opposite number of \\(%s\\) is' % s, 'Số đối của \\(%s\\) là' % s, DV(-v), [DV(1 / v) if v else '1', DV(abs(v)) if v < 0 else DV(-1 / v), DV(-abs(v) * 2), DV(v + 1)],
              'The opposite of \\(a\\) is \\(-a\\): \\(-%s=%s\\).' % (P(s), DV(-v)), 'Số đối của \\(a\\) là \\(-a\\): \\(-%s=%s\\).' % (P(s), DV(-v)))

def b1_member(r, lv):
    good = PICK(r, [('-5\\in\\mathbb{Q}', True), ('0{,}5\\in\\mathbb{Q}', True), ('\\dfrac{-3}{7}\\in\\mathbb{Q}', True), ('2\\dfrac{1}{3}\\in\\mathbb{Q}', True), ('0\\in\\mathbb{Q}', True)])[0]
    bads = ['-5\\notin\\mathbb{Q}', '0{,}5\\notin\\mathbb{Q}', '\\dfrac{-3}{7}\\in\\mathbb{Z}', '2\\dfrac{1}{3}\\in\\mathbb{N}', '0\\notin\\mathbb{Q}', '-1{,}2\\in\\mathbb{Z}']
    bads = [b for b in bads if b.split('\\')[0] != good.split('\\')[0]]; r.shuffle(bads)
    ph = PICK(r, [('Which statement is correct?', 'Khẳng định nào đúng?'), ('Choose the correct statement.', 'Chọn khẳng định đúng.'), ('Which of the following is true?', 'Khẳng định nào sau đây đúng?'),
                  ('Which statement about the set \\(\\mathbb{Q}\\) of rational numbers is correct?', 'Khẳng định nào về tập hợp \\(\\mathbb{Q}\\) các số hữu tỉ là đúng?'),
                  ('Which of these memberships is correct?', 'Cách viết nào sau đây đúng?'), ('Which statement is true?', 'Khẳng định nào là đúng?')])
    return Q4(ph[0], ph[1], good, bads, 'Every integer, fraction and terminating decimal is a rational number; \\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\).',
              'Mọi số nguyên, phân số, số thập phân hữu hạn đều là số hữu tỉ; \\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\).')

def b1_numline(r, lv):
    d = PICK(r, [2, 3, 4, 5, 6]); k = r.choice([-1, 1]) * PICK(r, [x for x in range(1, 2 * d + 4) if x % d])
    side = ('right', 'bên phải') if k > 0 else ('left', 'bên trái'); v = F(k, d)
    return Q4('On a number line, the unit segment is divided into %d equal parts. Point \\(M\\) lies %d parts to the %s of \\(0\\). Point \\(M\\) represents the number' % (d, abs(k), side[0]),
              'Trên trục số, đoạn thẳng đơn vị được chia thành %d phần bằng nhau. Điểm \\(M\\) nằm cách \\(0\\) %d phần về %s. Điểm \\(M\\) biểu diễn số' % (d, abs(k), side[1]),
              FR(v), [FR(-v), FR(F(d, abs(k)) * (1 if k > 0 else -1)), FR(v + (1 if k > 0 else -1)), FR(F(k, d + 1))],
              'Each part is \\(\\dfrac{1}{%d}\\); %d parts to the %s give \\(%s\\).' % (d, abs(k), side[0], FR(v)), 'Mỗi phần là \\(\\dfrac{1}{%d}\\); %d phần về %s ứng với \\(%s\\).' % (d, abs(k), side[1], FR(v)))

def _pair(r):
    while True:
        a, b = rq(r, -11, 11), rq(r, -11, 11)
        if a != b and abs(a - b) < 2: return a, b

def b1_compare(r, lv):
    a, b = _pair(r)
    if r.random() < .4: a = F(num(a)) if term(a) else a
    sa, sb = DV(a), DV(b); lt = a < b
    good = '%s%s%s' % (sa, '\\lt ' if lt else '\\gt ', sb)
    bads = ['%s%s%s' % (sa, '\\gt ' if lt else '\\lt ', sb), '%s=%s' % (sa, sb), '%s%s%s' % (DV(-a), '\\lt ' if lt else '\\gt ', DV(-b))]
    if (-a < -b) == lt: raise AssertionError
    return Q4('Compare \\(%s\\) and \\(%s\\).' % (sa, sb), 'So sánh \\(%s\\) và \\(%s\\).' % (sa, sb), good, bads,
              'Write both as fractions with the same positive denominator (or as decimals) and compare: \\(%s\\).' % good, 'Đưa về cùng mẫu dương (hoặc về số thập phân) rồi so sánh: \\(%s\\).' % good)

def b1_order(r, lv):
    vals = []
    while len(vals) < 4:
        v = PICK(r, [rq(r, -9, 9), PICK(r, DECS)])
        if v not in vals and all(abs(v - w) > F(1, 20) for w in vals): vals.append(v)
    s = sorted(vals); good = ';\\ '.join(DV(x) for x in s)
    bads = [';\\ '.join(DV(x) for x in s[::-1]), ';\\ '.join(DV(x) for x in sorted(vals, key=abs)), ';\\ '.join(DV(x) for x in [s[1], s[0], s[2], s[3]]), ';\\ '.join(DV(x) for x in [s[0], s[2], s[1], s[3]])]
    lst = ';\\ '.join(DV(x) for x in vals)
    return Q4('Arrange in ascending order: \\(%s\\).' % lst, 'Sắp xếp theo thứ tự tăng dần: \\(%s\\).' % lst, good, bads,
              'Negative numbers come first; compare using a common denominator.', 'Số âm đứng trước; so sánh bằng cách quy đồng mẫu.')

def b1_ints(r, lv):
    a, b = rq(r, -15, -2, (2, 3, 4, 5)), rq(r, 2, 15, (2, 3, 4, 5)); n = math.floor(b) - math.ceil(a) + 1
    q = dict(en='How many integers \\(x\\) satisfy \\(%s\\lt x\\lt %s\\)?' % (FR(a), FR(b)), vi='Có bao nhiêu số nguyên \\(x\\) thỏa mãn \\(%s\\lt x\\lt %s\\)?' % (FR(a), FR(b)),
             ee='\\(%s=%s\\), \\(%s=%s\\): the integers are \\(%d,\\dots,%d\\), so there are %d.' % (FR(a), num(a) if term(a) else '%s\\ldots' % ('%.2f' % float(a)), FR(b), num(b) if term(b) else '%.2f\\ldots' % float(b), math.ceil(a), math.floor(b), n),
             ev='Các số nguyên là \\(%d,\\dots,%d\\), có %d số.' % (math.ceil(a), math.floor(b), n))
    return SH(q, str(n))

COLD = [('Ha Noi', 'Hà Nội'), ('Sa Pa', 'Sa Pa'), ('Moscow', 'Moscow'), ('Seoul', 'Seoul'), ('Beijing', 'Bắc Kinh'), ('Oslo', 'Oslo'), ('Ottawa', 'Ottawa')]

def b1_temp(r, lv):
    c = r.sample(COLD, 3); t = []
    while len(t) < 3:
        v = F(r.randint(-150, 80), 10)
        if v not in t: t.append(v)
    lo = min(range(3), key=lambda i: t[i]); hi = max(range(3), key=lambda i: t[i])
    which = PICK(r, [('coldest', 'lạnh nhất', lo), ('warmest', 'ấm nhất', hi)])
    lst_e = ', '.join('%s: \\(%s^\\circ\\)C' % (c[i][0], num(t[i])) for i in range(3)); lst_v = ', '.join('%s: \\(%s^\\circ\\)C' % (c[i][1], vn(t[i])) for i in range(3))
    good = tx(c[which[2]][0], c[which[2]][1]); others = [tx(c[i][0], c[i][1]) for i in range(3) if i != which[2]]
    return Q('One winter morning the temperatures were: %s. Which city was the %s?' % (lst_e, which[0]), 'Một buổi sáng mùa đông, nhiệt độ ở ba nơi là: %s. Nơi nào %s?' % (lst_v, which[1]),
             good, others + [tx('All three are equal', 'Cả ba như nhau')], 'Compare the rational numbers: the smaller the number, the colder.', 'So sánh các số hữu tỉ: số càng nhỏ thì càng lạnh.')

def b1_depth(r, lv):
    a = F(r.randint(11, 79), 2); b = F(r.randint(21, 159), 4)
    if a == b: raise AssertionError
    deeper = ('the diver', 'thợ lặn') if a > b else ('the submarine', 'tàu ngầm')
    return Q('A diver is at \\(-%s\\) m and a small submarine is at \\(%s\\) m (relative to sea level). Which one is deeper?' % (num(a), FR(-b)),
             'Một thợ lặn ở độ cao \\(-%s\\) m, một tàu ngầm nhỏ ở độ cao \\(%s\\) m (so với mực nước biển). Ai ở sâu hơn?' % (vn(a), FR(-b)),
             tx(deeper[0][0].upper() + deeper[0][1:], deeper[1][0].upper() + deeper[1][1:]),
             [tx(x[0], x[1]) for x in [('The diver' if a < b else 'The submarine', 'Thợ lặn' if a < b else 'Tàu ngầm'), ('They are at the same depth', 'Ở cùng độ sâu'), ('Cannot be compared', 'Không so sánh được')]],
             '\\(-%s\\) and \\(%s=-%s\\): the smaller number is deeper.' % (num(a), FR(-b), num(b) if term(b) else FR(b)), '\\(-%s\\) và \\(%s\\): số nhỏ hơn thì ở sâu hơn.' % (vn(a), FR(-b)))

TF1 = [('Every integer is a rational number.', 'Mọi số nguyên đều là số hữu tỉ.', True), ('Every rational number is an integer.', 'Mọi số hữu tỉ đều là số nguyên.', False),
       ('The opposite of a negative rational number is a positive rational number.', 'Số đối của một số hữu tỉ âm là một số hữu tỉ dương.', True),
       ('The number \\(0\\) is a positive rational number.', 'Số \\(0\\) là số hữu tỉ dương.', False),
       ('On a horizontal number line, the smaller of two rational numbers lies to the left.', 'Trên trục số nằm ngang, số hữu tỉ nhỏ hơn nằm bên trái.', True),
       ('\\(-\\dfrac{4}{3}\\) lies between \\(-1\\) and \\(0\\) on the number line.', '\\(-\\dfrac{4}{3}\\) nằm giữa \\(-1\\) và \\(0\\) trên trục số.', False),
       ('Any two rational numbers with the same absolute value are equal.', 'Hai số hữu tỉ có cùng giá trị tuyệt đối thì bằng nhau.', False)]

def b1_tf(r, lv):
    e, v, a = PICK(r, TF1)
    return dict(en=e, vi=v, ans=a, ee='\\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\); \\(0\\) is neither positive nor negative.', ev='\\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\); số \\(0\\) không là số hữu tỉ dương, cũng không là số hữu tỉ âm.')

def b1_tf_cmp(r, lv):
    a, b = _pair(r); ok = r.random() < .5; s = '\\lt ' if (a < b) == ok else '\\gt '
    return dict(en='\\(%s%s%s\\).' % (DV(a), s, DV(b)), vi='\\(%s%s%s\\).' % (DV(a), s, DV(b)), ans=ok,
                ee='\\(%s%s%s\\).' % (DV(a), '\\lt ' if a < b else '\\gt ', DV(b)), ev='\\(%s%s%s\\).' % (DV(a), '\\lt ' if a < b else '\\gt ', DV(b)))

def b1_short_opp(r, lv):
    v = PICK(r, DECS)
    return dict(en=E('Find the opposite number of \\(%(a)s\\).', a=v), vi=V('Tìm số đối của \\(%(a)s\\).', a=v), key=num(-v),
                ee=E('\\(-(%(a)s)=%(b)s\\).', a=v, b=-v), ev=V('\\(-(%(a)s)=%(b)s\\).', a=v, b=-v), hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

L1_GROUPS = [[('mcq', b1_member), ('mcq', b1_opp), ('mcq', b1_tofrac)], [('tf', b1_tf), ('tf', b1_tf_cmp)], [('short', b1_ints), ('short', b1_short_opp)],
             [('mcq', b1_tofrac), ('mcq', b1_opp), ('mcq', b1_numline)], [('mcq', b1_compare), ('mcq', b1_numline), ('mcq', b1_compare)],
             [('mcq', b1_order), ('mcq', b1_compare), ('mcq', b1_order)], [('mcq', b1_temp), ('mcq', b1_depth), ('mcq', b1_temp)]]

# =====================================================================================================
# BÀI 2. CỘNG, TRỪ, NHÂN, CHIA SỐ HỮU TỈ
# =====================================================================================================
def b2_addsub(r, lv):
    a = PICK(r, [rq(r), PICK(r, DECS)]); b = rq(r); c = rq(r)
    res = a + b - c; s = '%s+%s-%s' % (DV(a), P(DV(b)), P(DV(c))); f = DV if all(term(t) for t in (a, b, c)) else FR
    return Q4('Calculate \\(%s\\).' % s, 'Tính \\(%s\\).' % s, f(res), [f(a + b + c), f(a - b - c), f(-res), f(res + 1)],
              'Write all numbers in the same form (fractions with a common denominator, or decimals): result \\(%s\\).' % f(res), 'Viết các số về cùng một dạng (phân số cùng mẫu hoặc số thập phân): kết quả \\(%s\\).' % f(res))

def b2_muldiv(r, lv):
    a, b = rq(r), rq(r); op = PICK(r, [('\\cdot', a * b, 'mul'), ('div', a / b, 'div')])
    if op[2] == 'div': se, sv = '%s\\div %s' % (FR(a), P(FR(b))), '%s:%s' % (FR(a), P(FR(b)))
    else: se = sv = '%s\\cdot %s' % (FR(a), P(FR(b)))
    res = op[1]; alt = a / b if op[2] == 'mul' else a * b
    return Q4('Calculate \\(%s\\).' % se, 'Tính \\(%s\\).' % sv, FR(res), [FR(alt), FR(-res), FR(a + b), FR(res * 2)],
              ('Multiply the numerators and the denominators.' if op[2] == 'mul' else 'Multiply by the reciprocal of the divisor.') + ' Result: \\(%s\\).' % FR(res),
              ('Nhân tử với tử, mẫu với mẫu.' if op[2] == 'mul' else 'Nhân với số nghịch đảo của số chia.') + ' Kết quả: \\(%s\\).' % FR(res))

def b2_dist(r, lv):
    k = rq(r, -9, 9, (3, 4, 5, 7, 9)); x = F(r.randint(-60, 60), 10); y = F(PICK(r, [10, 20, -10, 5, -5, 30]) , 1) - x
    if x == 0 or y == 0: raise AssertionError
    s_en = '%s\\cdot %s+%s\\cdot %s' % (FR(k), P(num(x)), P(FR(k)), P(num(y))); s_vi = s_en.replace(num(x), vn(x)).replace(num(y), vn(y))
    res = k * (x + y)
    return Q4('Calculate quickly: \\(%s\\).' % s_en, 'Tính nhanh: \\(%s\\).' % s_vi, DV(res), [DV(res + k), DV(-res), DV(k * (x - y)), DV(res * 2)],
              E('Distributive property: \\(%(k)s\\cdot(%(x)s+%(y)s)=%(k)s\\cdot %(s)s=%(r)s\\).', k=FR(k), x=x, y=P(num(y)), s=x + y, r=DV(res)),
              V('Tính chất phân phối: \\(%(k)s\\cdot(%(x)s+%(y)s)=%(k)s\\cdot %(s)s=%(r)s\\).', k=FR(k), x=x, y=P(vn(y)), s=x + y, r=DV(res)))

def b2_brackets(r, lv):
    a, b, c = rq(r), rq(r), rq(r); res = a - (b - c)
    s = '%s-\\left(%s-%s\\right)' % (FR(a), FR(b), P(FR(c)))
    return Q4('Remove the brackets and calculate \\(%s\\).' % s, 'Bỏ ngoặc rồi tính \\(%s\\).' % s, FR(res), [FR(a - b - c), FR(a + b - c), FR(a - b + c + 1), FR(-res)],
              'A minus sign before the brackets changes the sign of every term inside: \\(%s-%s+%s=%s\\).' % (FR(a), P(FR(b)), P(FR(c)), FR(res)),
              'Dấu “−” trước ngoặc: đổi dấu mọi số hạng trong ngoặc: \\(%s-%s+%s=%s\\).' % (FR(a), P(FR(b)), P(FR(c)), FR(res)))

def b2_balloon(r, lv):
    h = F(r.randint(800, 2000), 10); v = F(PICK(r, [8, 12, 15, 25]), 10); t = PICK(r, [20, 30, 40, 50]); d = F(r.randint(100, 400), 10); res = h + v * t - d
    return Q4(E('A hot air balloon is %(h)s m above the ground. It rises at %(v)s m per second for %(t)s seconds, then goes down %(d)s m. What is its final height?', h=h, v=v, t=t, d=d),
              V('Một khinh khí cầu đang ở độ cao %(h)s m. Nó bay lên với tốc độ %(v)s m/giây trong %(t)s giây, rồi hạ xuống %(d)s m. Độ cao cuối cùng là bao nhiêu?', h=h, v=v, t=t, d=d),
              vn(res) + '\\text{ m}', [vn(h + v * t + d) + '\\text{ m}', vn(h + v - d) + '\\text{ m}', vn(h - v * t + d) + '\\text{ m}', vn(res + 10) + '\\text{ m}'],
              E('\\(%(h)s+%(v)s\\cdot %(t)s-%(d)s=%(r)s\\) m.', h=h, v=v, t=t, d=d, r=res), V('\\(%(h)s+%(v)s\\cdot %(t)s-%(d)s=%(r)s\\) m.', h=h, v=v, t=t, d=d, r=res))

def b2_area(r, lv):
    L1, W1 = PICK(r, [30, 32, 40, 25]), F(r.randint(181, 249), 10); L2, W2 = PICK(r, [10, 12, 15]), F(r.randint(41, 119), 10); res = L1 * W1 - L2 * W2
    ob = PICK(r, [('sheet of dough', 'tấm bột'), ('piece of plywood', 'tấm gỗ dán'), ('sheet of cardboard', 'tấm bìa')])
    return Q4(E('A rectangular %(o)s is %(a)s cm long and %(b)s cm wide. A rectangle %(c)s cm long and %(d)s cm wide is cut out. What area is left?', o=ob[0], a=L1, b=W1, c=L2, d=W2),
              V('Một %(o)s hình chữ nhật dài %(a)s cm, rộng %(b)s cm. Người ta cắt đi một hình chữ nhật dài %(c)s cm, rộng %(d)s cm. Diện tích phần còn lại là bao nhiêu?', o=ob[1], a=L1, b=W1, c=L2, d=W2),
              vn(res) + '\\text{ cm}^2', [vn(L1 * W1 + L2 * W2) + '\\text{ cm}^2', vn((L1 - L2) * (W1 - W2)) + '\\text{ cm}^2', vn(2 * (L1 + W1) - 2 * (L2 + W2)) + '\\text{ cm}^2', vn(res + 10) + '\\text{ cm}^2'],
              E('\\(%(a)s\\cdot %(b)s-%(c)s\\cdot %(d)s=%(r)s\\) cm².', a=L1, b=W1, c=L2, d=W2, r=res), V('\\(%(a)s\\cdot %(b)s-%(c)s\\cdot %(d)s=%(r)s\\) cm².', a=L1, b=W1, c=L2, d=W2, r=res))

def b2_game(r, lv):
    T = 3 * r.randint(15, 30); h = F(r.randint(25, T - 8)) + PICK(r, [F(0), F(1, 2)]); add = T - h
    m = PICK(r, [F(5, 4), F(3, 2), 2]); res = (h + add) * F(2, 3) * m
    if not term(res): raise AssertionError
    return Q4(E('A game character starts with %(h)s health points. It gains %(a)s points, then loses \\(\\dfrac{1}{3}\\) of its current points, then its points are multiplied by %(m)s. How many points does it have at the end?', h=h, a=add, m=m),
              V('Một nhân vật trò chơi có %(h)s điểm sức khỏe. Nhân vật được cộng %(a)s điểm, sau đó mất \\(\\dfrac{1}{3}\\) số điểm đang có, rồi số điểm được nhân với %(m)s. Cuối cùng nhân vật có bao nhiêu điểm?', h=h, a=add, m=m),
              vn(res), [vn((h + add) * F(1, 3) * m), vn((h + add - F(1, 3)) * m) if term((h + add - F(1, 3)) * m) else vn(res + 5), vn((h + add) * m), vn(res - 1)],
              E('\\((%(h)s+%(a)s)\\cdot\\dfrac{2}{3}\\cdot %(m)s=%(r)s\\).', h=h, a=add, m=m, r=res), V('\\((%(h)s+%(a)s)\\cdot\\dfrac{2}{3}\\cdot %(m)s=%(r)s\\).', h=h, a=add, m=m, r=res))

TF2 = [('\\(a\\cdot b+a\\cdot c=a\\cdot(b+c)\\) for all rational numbers \\(a, b, c\\).', '\\(a\\cdot b+a\\cdot c=a\\cdot(b+c)\\) với mọi số hữu tỉ \\(a, b, c\\).', True),
       ('\\(a-(b-c)=a-b-c\\) for all rational numbers \\(a, b, c\\).', '\\(a-(b-c)=a-b-c\\) với mọi số hữu tỉ \\(a, b, c\\).', False),
       ('Dividing by a nonzero rational number is the same as multiplying by its reciprocal.', 'Chia cho một số hữu tỉ khác 0 cũng là nhân với số nghịch đảo của nó.', True),
       ('The product of two negative rational numbers is negative.', 'Tích của hai số hữu tỉ âm là một số âm.', False),
       ('\\(a\\cdot b=b\\cdot a\\) for all rational numbers \\(a, b\\).', '\\(a\\cdot b=b\\cdot a\\) với mọi số hữu tỉ \\(a, b\\).', True),
       ('The reciprocal of \\(-\\dfrac{2}{5}\\) is \\(\\dfrac{5}{2}\\).', 'Số nghịch đảo của \\(-\\dfrac{2}{5}\\) là \\(\\dfrac{5}{2}\\).', False)]

def b2_tf(r, lv):
    e, v, a = PICK(r, TF2)
    return dict(en=e, vi=v, ans=a, ee='Use the properties of operations and the rules for signs and brackets.', ev='Dùng tính chất của phép toán, quy tắc dấu và quy tắc dấu ngoặc.')

def b2_tf_calc(r, lv):
    a, b = rq(r), rq(r); ok = r.random() < .5; c = a + b if ok else a - b
    if a + b == a - b: raise AssertionError
    return dict(en='\\(%s+%s=%s\\).' % (FR(a), P(FR(b)), FR(c)), vi='\\(%s+%s=%s\\).' % (FR(a), P(FR(b)), FR(c)), ans=ok,
                ee='\\(%s+%s=%s\\).' % (FR(a), P(FR(b)), FR(a + b)), ev='\\(%s+%s=%s\\).' % (FR(a), P(FR(b)), FR(a + b)))

def b2_short(r, lv):
    a = F(r.randint(-90, 90), 10); b = F(r.randint(-90, 90), 10); c = F(PICK(r, [2, 4, 5, -2, -4]))
    if 0 in (a, b): raise AssertionError
    res = (a - b) * c
    return dict(en=E('Calculate \\((%(a)s-%(b)s)\\cdot %(c)s\\).', a=a, b=P(num(b)), c=P(num(c))), vi=V('Tính \\((%(a)s-%(b)s)\\cdot %(c)s\\).', a=a, b=P(vn(b)), c=P(vn(c))), key=num(res),
                ee=E('\\(%(d)s\\cdot %(c)s=%(r)s\\).', d=P(num(a - b)), c=P(num(c)), r=res), ev=V('\\(%(d)s\\cdot %(c)s=%(r)s\\).', d=P(vn(a - b)), c=P(vn(c)), r=res), hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

def b2_short2(r, lv):
    q = b2_balloon(r, lv); res = F(q['ee'].split('=')[-1].split('\\)')[0])
    return dict(en=q['en'] + ' (in m)', vi=q['vi'] + ' (theo m)', key=num(res), ee=q['ee'], ev=q['ev'], hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

L2_GROUPS = [[('mcq', b2_muldiv), ('mcq', b2_addsub), ('mcq', b2_brackets)], [('tf', b2_tf), ('tf', b2_tf_calc)], [('short', b2_short), ('short', b2_short2)],
             [('mcq', b2_addsub), ('mcq', b2_muldiv), ('mcq', b2_addsub)], [('mcq', b2_brackets), ('mcq', b2_dist), ('mcq', b2_muldiv)],
             [('mcq', b2_dist), ('mcq', b2_brackets), ('mcq', b2_dist)], [('mcq', b2_balloon), ('mcq', b2_area), ('mcq', b2_game)]]

# =====================================================================================================
# BÀI 3. LŨY THỪA VỚI SỐ MŨ TỰ NHIÊN CỦA MỘT SỐ HỮU TỈ
# =====================================================================================================
BASES = [F(2, 3), F(-3, 5), F(1, 2), F(-1, 2), F(3, 4), F(-2, 7), F(5, 6), F('1.5'), F('-0.5'), F('0.7'), F('1.2'), F(-4, 3)]

def bs(b):
    t = DV(b); return '\\left(%s\\right)' % t if (t.startswith('-') or 'dfrac' in t) else t

def b3_parts(r, lv):
    b = PICK(r, BASES); n = r.randint(3, 9); what = PICK(r, [('base', 'cơ số', bs(b)), ('exponent', 'số mũ', str(n))])
    good = what[2]; bads = [str(n) if what[0] == 'base' else bs(b), str(n + 1), DV(b ** 2) if abs(b ** 2) < 10 else '1', DV(-b) if what[0] == 'base' else str(n - 1)]
    return Q4('In the power \\(%s^{%d}\\), the %s is' % (bs(b), n, what[0]), 'Trong lũy thừa \\(%s^{%d}\\), %s là' % (bs(b), n, what[1]), good, bads,
              'In \\(x^n\\), \\(x\\) is the base and \\(n\\) is the exponent.', 'Trong \\(x^n\\), \\(x\\) là cơ số, \\(n\\) là số mũ.')

def b3_eval(r, lv):
    b = PICK(r, [F(2, 3), F(-3, 4), F(1, 2), F(-1, 3), F(-2, 5), F(3, 2), F('-0.2'), F('0.3'), F('1.5')]); n = PICK(r, [2, 3, 4]) if abs(b.numerator) < 4 else 2
    res = b ** n
    return Q4('Evaluate \\(%s^{%d}\\).' % (bs(b), n), 'Tính \\(%s^{%d}\\).' % (bs(b), n), DV(res), [DV(-res), DV(b * n), DV(F(b.numerator ** n, b.denominator)), DV(res * b)],
              '\\(\\left(\\dfrac{a}{b}\\right)^n=\\dfrac{a^n}{b^n}\\): \\(%s^{%d}=%s\\).' % (bs(b), n, DV(res)), '\\(\\left(\\dfrac{a}{b}\\right)^n=\\dfrac{a^n}{b^n}\\): \\(%s^{%d}=%s\\).' % (bs(b), n, DV(res)))

def b3_single(r, lv):
    b = PICK(r, BASES); m, n = r.randint(2, 9), r.randint(2, 7); kind = PICK(r, ['mul', 'div', 'pow'])
    x = bs(b)
    if kind == 'mul': s, sv, e, bad = '%s^{%d}\\cdot %s^{%d}' % (x, m, x, n), None, m + n, [m * n, abs(m - n) or 1, m + n + 1]
    elif kind == 'div':
        if m <= n: m, n = n + 1, m
        s, sv, e, bad = '%s^{%d}\\div %s^{%d}' % (x, m, x, n), '%s^{%d}:%s^{%d}' % (x, m, x, n), m - n, [m + n, m * n, max(1, m // n) if m // n != m - n else m - n + 1]
    else: s, sv, e, bad = '\\left[%s^{%d}\\right]^{%d}' % (x, m, n), None, m * n, [m + n, m ** n if m ** n < 100 else m * n + 1, abs(m - n) + 1]
    sv = sv or s
    return Q4('Write \\(%s\\) as a single power.' % s, 'Viết \\(%s\\) dưới dạng một lũy thừa.' % sv, '%s^{%d}' % (x, e), ['%s^{%d}' % (x, k) for k in bad] + ['%s^{%d}' % (x, e + 2)],
              {'mul': 'Same base: add the exponents.', 'div': 'Same base: subtract the exponents.', 'pow': 'Power of a power: multiply the exponents.'}[kind] + ' Exponent \\(%d\\).' % e,
              {'mul': 'Cùng cơ số: cộng các số mũ.', 'div': 'Cùng cơ số: trừ các số mũ.', 'pow': 'Lũy thừa của lũy thừa: nhân các số mũ.'}[kind] + ' Số mũ \\(%d\\).' % e)

def b3_findx(r, lv):
    b = PICK(r, BASES); m, n = r.randint(2, 8), r.randint(2, 8); kind = PICK(r, ['mul', 'div']); x = bs(b)
    if kind == 'mul': s = '%s^{x}=%s^{%d}\\cdot %s^{%d}' % (x, x, m, x, n); sv = s; ans = m + n; bad = [m * n, abs(m - n), m + n + 1]
    else: s = '%s^{%d}\\div %s^{x}=%s^{%d}' % (x, m + n, x, x, n); sv = '%s^{%d}:%s^{x}=%s^{%d}' % (x, m + n, x, x, n); ans = m; bad = [m + 2 * n, n, m + 1]
    return Q4('Find the natural number \\(x\\) such that \\(%s\\).' % s, 'Tìm số tự nhiên \\(x\\) biết \\(%s\\).' % sv, 'x=%d' % ans, ['x=%d' % k for k in bad if k != ans] + ['x=%d' % (ans + 2)],
              'Use the rules for multiplying/dividing powers with the same base: \\(x=%d\\).' % ans, 'Dùng quy tắc nhân/chia hai lũy thừa cùng cơ số: \\(x=%d\\).' % ans)

def b3_zero(r, lv):
    b = PICK(r, BASES); x = bs(b)
    return Q4('Evaluate \\(%s^{0}+%s^{1}\\).' % (x, x), 'Tính \\(%s^{0}+%s^{1}\\).' % (x, x), DV(1 + b), [DV(b), DV(2 * b), DV(b + 2), '1'],
              '\\(x^0=1\\) (\\(x\\ne 0\\)), \\(x^1=x\\): \\(1+%s=%s\\).' % (P(DV(b)), DV(1 + b)), '\\(x^0=1\\) (\\(x\\ne 0\\)), \\(x^1=x\\): \\(1+%s=%s\\).' % (P(DV(b)), DV(1 + b)))

SCI_CTX = [('', ''), (' (the number of emails sent in a day)', ' (số thư điện tử gửi đi trong một ngày)'), (' (a distance in kilometres)', ' (một khoảng cách tính bằng ki-lô-mét)'),
           (' (the population of a country)', ' (dân số của một quốc gia)'), (' (the number of bacteria in a sample)', ' (số vi khuẩn trong một mẫu)'), (' (a mass in tonnes)', ' (một khối lượng tính bằng tấn)')]

def b3_sci(r, lv):
    a = PICK(r, [F('1.2'), F('2.5'), F('3.47'), F('4.06'), F('5.9'), F('7.25'), F('8.1'), F('9.3'), F('1.496'), F('3.844'), F('6.02'), F('2.08')]); n = r.randint(5, 12)
    v = int(a * 10 ** n); ctx = PICK(r, SCI_CTX); big = '{:,}'.format(v).replace(',', '\\,')
    def o(x, k): return '%s\\cdot 10^{%d}' % (vn(x), k)
    return Q4('Write \\(%s\\)%s in scientific notation.' % (big, ctx[0].replace('kilometres', 'kilometers')), 'Viết số \\(%s\\)%s dưới dạng kí hiệu khoa học.' % (big, ctx[1]),
              o(a, n), [o(a, n - 1), o(a, n + 1), o(a * 10, n - 1), o(a, n - 2)],
              E('Move the decimal point so that \\(1\\le a\\lt 10\\): \\(%(a)s\\cdot 10^{%(n)s}\\).', a=a, n=n), V('Dời dấu phẩy để \\(1\\le a\\lt 10\\): \\(%(a)s\\cdot 10^{%(n)s}\\).', a=a, n=n))

def b3_square(r, lv):
    s = PICK(r, [F(5, 2), F(3, 2), F(7, 4), F('1.2'), F('2.5'), F('0.8'), F(9, 5), F('3.5')]); kind = PICK(r, [('square garden', 'mảnh vườn hình vuông', 2, 'm', '^2', 'area', 'diện tích'), ('cube-shaped box', 'chiếc hộp hình lập phương', 3, 'dm', '^3', 'volume', 'thể tích')])
    res = s ** kind[2]
    return Q4('A %s has side length \\(%s\\) %s. Its %s is' % (kind[0], DV(s), kind[3], kind[5]), 'Một %s có cạnh dài \\(%s\\) %s. %s của nó là' % (kind[1], DV(s), kind[3], kind[6][0].upper() + kind[6][1:]),
              '%s\\text{ %s}%s' % (DV(res), kind[3], kind[4]), ['%s\\text{ %s}%s' % (DV(x), kind[3], kind[4]) for x in [s * kind[2], s ** (5 - kind[2]), res * 2, s * 4]],
              '\\(%s^{%d}=%s\\).' % (P(DV(s)), kind[2], DV(res)), '\\(%s^{%d}=%s\\).' % (P(DV(s)), kind[2], DV(res)))

TF3 = [('\\(x^0=1\\) for every rational number \\(x\\ne 0\\).', '\\(x^0=1\\) với mọi số hữu tỉ \\(x\\ne 0\\).', True), ('\\(x^m\\cdot x^n=x^{m\\cdot n}\\).', '\\(x^m\\cdot x^n=x^{m\\cdot n}\\).', False),
       ('An even power of a negative number is positive.', 'Lũy thừa bậc chẵn của một số âm là một số dương.', True), ('\\(\\left(-\\dfrac{1}{2}\\right)^3=\\dfrac{1}{8}\\).', '\\(\\left(-\\dfrac{1}{2}\\right)^3=\\dfrac{1}{8}\\).', False),
       ('\\(\\left(x^m\\right)^n=x^{m\\cdot n}\\).', '\\(\\left(x^m\\right)^n=x^{m\\cdot n}\\).', True), ('In \\(\\left(\\dfrac{4}{7}\\right)^5\\), the base is 5.', 'Trong \\(\\left(\\dfrac{4}{7}\\right)^5\\), cơ số là 5.', False),
       ('\\((x\\cdot y)^n=x^n\\cdot y^n\\).', '\\((x\\cdot y)^n=x^n\\cdot y^n\\).', True)]

def b3_tf(r, lv):
    e, v, a = PICK(r, TF3)
    return dict(en=e, vi=v, ans=a, ee='\\(x^m\\cdot x^n=x^{m+n}\\), \\(x^m:x^n=x^{m-n}\\), \\((x^m)^n=x^{mn}\\), \\(x^0=1\\).', ev='\\(x^m\\cdot x^n=x^{m+n}\\), \\(x^m:x^n=x^{m-n}\\), \\((x^m)^n=x^{mn}\\), \\(x^0=1\\).')

def b3_tf_calc(r, lv):
    b = PICK(r, [F(-1, 2), F(-2, 3), F(-1, 3), F('-0.1'), F(-3, 2)]); n = r.randint(2, 5); ok = r.random() < .5; c = b ** n if ok else -(b ** n)
    return dict(en='\\(%s^{%d}=%s\\).' % (bs(b), n, DV(c)), vi='\\(%s^{%d}=%s\\).' % (bs(b), n, DV(c)), ans=ok,
                ee='\\(%s^{%d}=%s\\) (%s exponent).' % (bs(b), n, DV(b ** n), 'even' if n % 2 == 0 else 'odd'), ev='\\(%s^{%d}=%s\\) (số mũ %s).' % (bs(b), n, DV(b ** n), 'chẵn' if n % 2 == 0 else 'lẻ'))

def b3_short(r, lv):
    q = b3_findx(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0][2:], ee=q['ee'], ev=q['ev'])

def b3_short2(r, lv):
    b = PICK(r, [F('0.5'), F('-0.2'), F('1.5'), F('-1.5'), F('0.3'), F('2.5'), F('-0.4')]); n = PICK(r, [2, 3]); res = b ** n
    return dict(en=E('Evaluate \\(%(b)s^{%(n)s}\\).', b=P(num(b)), n=n), vi=V('Tính \\(%(b)s^{%(n)s}\\).', b=P(vn(b)), n=n), key=num(res),
                ee=E('\\(%(b)s^{%(n)s}=%(r)s\\).', b=P(num(b)), n=n, r=res), ev=V('\\(%(b)s^{%(n)s}=%(r)s\\).', b=P(vn(b)), n=n, r=res), hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

L3_GROUPS = [[('mcq', b3_parts), ('mcq', b3_eval), ('mcq', b3_single)], [('tf', b3_tf), ('tf', b3_tf_calc)], [('short', b3_short), ('short', b3_short2)],
             [('mcq', b3_parts), ('mcq', b3_zero), ('mcq', b3_eval)], [('mcq', b3_single), ('mcq', b3_eval), ('mcq', b3_single)],
             [('mcq', b3_findx), ('mcq', b3_single), ('mcq', b3_findx)], [('mcq', b3_sci), ('mcq', b3_square), ('mcq', b3_sci)]]

# =====================================================================================================
# BÀI 4. THỨ TỰ THỰC HIỆN CÁC PHÉP TÍNH. QUY TẮC CHUYỂN VẾ
# =====================================================================================================
def b4_eval(r, lv):
    a = F(r.randint(10, 99), 10); b = F(r.randint(11, 40), 10); c, d = F(r.randint(30, 90), 10), None; d = c - PICK(r, [1, 2, 3]); e = r.randint(2, 4)
    res = a + b * (c - d) - e ** 2
    s_e = '%s+%s\\cdot(%s-%s)-%d^2' % (num(a), num(b), num(c), num(d), e); s_v = '%s+%s\\cdot(%s-%s)-%d^2' % (vn(a), vn(b), vn(c), vn(d), e)
    return Q4('Calculate \\(%s\\).' % s_e, 'Tính \\(%s\\).' % s_v, vn(res), [vn((a + b) * (c - d) - e ** 2), vn(a + b * (c - d) - 2 * e), vn(a + b * c - d - e ** 2), vn(res + 1)],
              E('Brackets, then powers, then multiplication, then addition/subtraction: \\(%(a)s+%(p)s-%(q)s=%(r)s\\).', a=a, p=b * (c - d), q=e ** 2, r=res),
              V('Ngoặc → lũy thừa → nhân → cộng, trừ: \\(%(a)s+%(p)s-%(q)s=%(r)s\\).', a=a, p=b * (c - d), q=e ** 2, r=res))

def b4_eval2(r, lv):
    b = r.randint(1, 4); c = PICK(r, [2, 3, 4, 5]); a = PICK(r, [t for t in range(2, 25) if (t + b * b) % c == 0]); x = a + b * b
    s_e = '\\left[%d+(%d-%d)^2\\right]\\div %d' % (a, b + 3, 3, c); s_v = s_e.replace('\\div', ':')
    res = F(x, c)
    return Q4('Calculate \\(%s\\).' % s_e, 'Tính \\(%s\\).' % s_v, vn(res), [vn(F(a + b * 2, c)) if F(a + b * 2, c) != res else vn(res + 2), vn(F(a, c) + b * b), vn(res * c), vn(res + 1)],
              'Inner brackets first: \\(%d-%d=%d\\), \\(%d^2=%d\\), \\(%d+%d=%d\\), then \\(%d\\div %d=%s\\).' % (b + 3, 3, b, b, b * b, a, b * b, x, x, c, num(res)),
              'Ngoặc tròn trước: \\(%d-%d=%d\\), \\(%d^2=%d\\), \\(%d+%d=%d\\), rồi \\(%d:%d=%s\\).' % (b + 3, 3, b, b, b * b, a, b * b, x, x, c, vn(res)))

def b4_first(r, lv):
    a, b, c, d = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9), r.randint(2, 5)
    form = PICK(r, [('%d+%d\\cdot(%d-%d)^2' % (a, b, c + d, d), '%d-%d' % (c + d, d)), ('%d\\cdot %d+%d^2' % (a, b, c), '%d^2' % c), ('%d+%d\\cdot %d-%d' % (a, b, c, d), '%d\\cdot %d' % (b, c))])
    expr, first = form
    allp = ['%d+%d' % (a, b), '%d\\cdot %d' % (b, c), '%d^2' % c, '%d-%d' % (c + d, d), '%d+%d' % (b, c), '%d\\cdot %d' % (a, b)]
    return Q4('In the expression \\(%s\\), which calculation is done first?' % expr, 'Trong biểu thức \\(%s\\), phép tính nào được thực hiện trước tiên?' % expr, first, [p for p in allp if p != first],
              'Order: brackets → powers → multiplication/division → addition/subtraction.', 'Thứ tự: ngoặc → lũy thừa → nhân, chia → cộng, trừ.')

def b4_findx(r, lv):
    a, b = rq(r), rq(r); kind = PICK(r, ['x+a=b', 'a-x=b', 'x-a=b'])
    if kind == 'x+a=b': s, x = ('x+%s=%s' % (FR(a), FR(b))).replace('+-', '-'), b - a; w = [b + a, a - b]
    elif kind == 'a-x=b': s, x = '%s-x=%s' % (FR(a), FR(b)), a - b; w = [b - a, a + b]
    else: s, x = ('x-%s=%s' % (FR(a), FR(b))).replace('--', '+'), a + b; w = [b - a, a - b]
    if x in w or x == 0: raise AssertionError
    return Q4('Find \\(x\\), given \\(%s\\).' % s, 'Tìm \\(x\\), biết \\(%s\\).' % s, 'x=%s' % FR(x), ['x=%s' % FR(t) for t in w] + ['x=%s' % FR(-x), 'x=%s' % FR(x + 1)],
              'Transpose: a term moved to the other side changes its sign. \\(x=%s\\).' % FR(x), 'Quy tắc chuyển vế: chuyển một số hạng sang vế kia thì đổi dấu. \\(x=%s\\).' % FR(x))

def b4_findx2(r, lv):
    k = PICK(r, [2, 3, 4, 5, F(1, 2), F(2, 3), F(3, 4)]); x = rq(r, -9, 9, (2, 3, 4)); b = rq(r, -5, 5, (2, 4, 3)); c = k * x + b
    s = ('%sx+%s=%s' % (FR(k) if k != 1 else '', FR(b), FR(c))).replace('+-', '-')
    return Q4('Find \\(x\\), given \\(%s\\).' % s, 'Tìm \\(x\\), biết \\(%s\\).' % s, 'x=%s' % FR(x), ['x=%s' % FR(t) for t in [(c + b) / k, (c - b) * k, c / k - b, -x]],
              'Move \\(%s\\) to the right side, then divide by \\(%s\\): \\(x=%s\\).' % (FR(b), FR(k), FR(x)), 'Chuyển \\(%s\\) sang vế phải rồi chia cho \\(%s\\): \\(x=%s\\).' % (FR(b), FR(k), FR(x)))

def b4_change(r, lv):
    n = r.randint(3, 6); p = PICK(r, [8500, 9500, 12500, 15500, 7500]); q = PICK(r, [6000, 8500, 12000, 4500]); pay = PICK(r, [100000, 200000]); res = pay - (n * p + q)
    if res <= 0: raise AssertionError
    nm = PICK(r, NAMES); f = lambda v: '{:,}'.format(v).replace(',', '\\,')
    return Q('%s buys %d notebooks at %s VND each and a pen at %s VND, and pays with a %s VND note. How much change does %s get?' % (nm, n, f(p), f(q), f(pay), nm),
             '%s mua %d quyển vở, mỗi quyển %s đồng, và một chiếc bút giá %s đồng, rồi trả bằng tờ %s đồng. %s được trả lại bao nhiêu tiền?' % (nm, n, f(p).replace('\\,', '.'), f(q).replace('\\,', '.'), f(pay).replace('\\,', '.'), nm),
             tx('%s VND' % '{:,}'.format(res).replace(',', ' '), '%s đồng' % '{:,}'.format(res).replace(',', '.')),
             [tx('%s VND' % '{:,}'.format(x).replace(',', ' '), '%s đồng' % '{:,}'.format(x).replace(',', '.')) for x in dict.fromkeys([pay - n * (p + q), pay - (n * p - q), pay - n * p, res + 1000]) if x != res and x > 0][:3],
             '\\(%s-(%d\\cdot %s+%s)=%s\\).' % (f(pay), n, f(p), f(q), f(res)), '\\(%s-(%d\\cdot %s+%s)=%s\\).' % (f(pay).replace('\\,', '.'), n, f(p).replace('\\,', '.'), f(q).replace('\\,', '.'), f(res).replace('\\,', '.')))

def b4_rice(r, lv):
    a = F(r.randint(20, 41), 2); u1 = F(r.randint(5, 15), 4); u2 = F(r.randint(5, 25), 8); buy = PICK(r, [5, 10]); u3 = F(r.randint(2, 7), 2); res = a - u1 - u2 + buy - u3
    if res <= 0: raise AssertionError
    nm = PICK(r, NAMES)
    def mx(v):
        w = int(v); f = v - w
        return '%d\\dfrac{%d}{%d}' % (w, f.numerator, f.denominator) if f else str(w)
    return Q4('A bakery starts the day with \\(%s\\) kg of flour. It uses \\(%s\\) kg for cookies and \\(%s\\) kg for cakes, buys \\(%d\\) kg more, then uses \\(%s\\) kg for bread. How much flour is left?' % (mx(a), mx(u1), mx(u2), buy, mx(u3)),
              'Một tiệm bánh có \\(%s\\) kg bột mì. Tiệm dùng \\(%s\\) kg làm bánh quy, \\(%s\\) kg làm bánh ngọt, mua thêm \\(%d\\) kg, rồi dùng \\(%s\\) kg làm bánh mì. Còn lại bao nhiêu ki-lô-gam bột?' % (mx(a), mx(u1), mx(u2), buy, mx(u3)),
              vn(res) + '\\text{ kg}', [vn(x) + '\\text{ kg}' for x in [a - u1 - u2 - buy - u3, a + u1 + u2 + buy - u3, res + 1, a - u1 - u2 - u3] if x > 0],
              '\\(%s-%s-%s+%d-%s=%s\\) kg.' % (mx(a), mx(u1), mx(u2), buy, mx(u3), num(res)), '\\(%s-%s-%s+%d-%s=%s\\) kg.' % (mx(a), mx(u1), mx(u2), buy, mx(u3), vn(res)))

TF4 = [('Multiplication is always done before addition, unless there are brackets.', 'Nếu không có ngoặc, phép nhân luôn được thực hiện trước phép cộng.', True),
       ('We always do addition before multiplication.', 'Ta luôn thực hiện phép cộng trước phép nhân.', False),
       ('When a term is moved to the other side of an equality, its sign changes.', 'Khi chuyển một số hạng sang vế kia của một đẳng thức, ta phải đổi dấu số hạng đó.', True),
       ('In \\(5+(3-1)^2\\), the first step is to calculate \\(5+3\\).', 'Trong biểu thức \\(5+(3-1)^2\\), bước đầu tiên là tính \\(5+3\\).', False),
       ('If \\(x+a=b\\) then \\(x=b-a\\).', 'Nếu \\(x+a=b\\) thì \\(x=b-a\\).', True), ('If \\(x-a=b\\) then \\(x=b-a\\).', 'Nếu \\(x-a=b\\) thì \\(x=b-a\\).', False)]

def b4_tf(r, lv):
    e, v, a = PICK(r, TF4)
    return dict(en=e, vi=v, ans=a, ee='Order of operations: brackets, powers, ×÷, +−. Transposing changes the sign.', ev='Thứ tự: ngoặc, lũy thừa, nhân chia, cộng trừ. Chuyển vế thì đổi dấu.')

def b4_tf_x(r, lv):
    a, b = rq(r), rq(r); ok = r.random() < .5; x = b - a if ok else b + a
    if a == 0 or b - a == b + a: raise AssertionError
    eq = ('x+%s=%s' % (FR(a), FR(b))).replace('+-', '-')
    return dict(en='The solution of \\(%s\\) is \\(x=%s\\).' % (eq, FR(x)), vi='Giá trị \\(x\\) thỏa mãn \\(%s\\) là \\(x=%s\\).' % (eq, FR(x)), ans=ok,
                ee='\\(x=%s-%s=%s\\).' % (FR(b), P(FR(a)), FR(b - a)), ev='\\(x=%s-%s=%s\\).' % (FR(b), P(FR(a)), FR(b - a)))

def b4_short(r, lv):
    q = b4_eval(r, lv); res = q['opts'][0]
    return dict(en=q['en'], vi=q['vi'], key=res.replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

def b4_short2(r, lv):
    a = F(r.randint(-50, 50), 10); b = F(r.randint(-50, 50), 10); x = b - a
    if a == 0: raise AssertionError
    return dict(en=E('Find \\(x\\), given \\(x+%(a)s=%(b)s\\).', a=P(num(a)), b=b), vi=V('Tìm \\(x\\), biết \\(x+%(a)s=%(b)s\\).', a=P(vn(a)), b=b), key=num(x),
                ee=E('\\(x=%(b)s-%(a)s=%(x)s\\).', b=b, a=P(num(a)), x=x), ev=V('\\(x=%(b)s-%(a)s=%(x)s\\).', b=b, a=P(vn(a)), x=x), hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

L4_GROUPS = [[('mcq', b4_first), ('mcq', b4_findx), ('mcq', b4_eval2)], [('tf', b4_tf), ('tf', b4_tf_x)], [('short', b4_short), ('short', b4_short2)],
             [('mcq', b4_first), ('mcq', b4_eval2), ('mcq', b4_findx)], [('mcq', b4_eval), ('mcq', b4_findx), ('mcq', b4_eval2)],
             [('mcq', b4_findx2), ('mcq', b4_eval), ('mcq', b4_findx2)], [('mcq', b4_change), ('mcq', b4_rice), ('mcq', b4_change)]]

# =====================================================================================================
# BÀI 5. SỐ THẬP PHÂN VÔ HẠN TUẦN HOÀN
# =====================================================================================================
def rep(v):
    """Số thập phân (hữu hạn hoặc vô hạn tuần hoàn) của phân số v > 0 → (en, vi) TeX, ví dụ 0.(63) / 0{,}(63)."""
    v = F(v); sgn = '-' if v < 0 else ''; v = abs(v); ip = v.numerator // v.denominator; rem = v.numerator % v.denominator; d = v.denominator
    digits = ''; seen = {}
    while rem and rem not in seen:
        seen[rem] = len(digits); rem *= 10; digits += str(rem // d); rem %= d
    if not rem: s = str(ip) + ('.' + digits if digits else '')
    else: k = seen[rem]; s = '%d.%s(%s)' % (ip, digits[:k], digits[k:])
    return sgn + s, sgn + s.replace('.', '{,}')

def period(v):
    s = rep(v)[0]; return s[s.index('(') + 1:-1] if '(' in s else None

RFR = [F(1, 3), F(2, 3), F(5, 6), F(7, 11), F(4, 9), F(5, 12), F(7, 15), F(1, 6), F(8, 11), F(13, 30), F(7, 9), F(2, 11), F(5, 3), F(11, 6), F(1, 12), F(4, 33)]
TFR = [F(5, 8), F(7, 20), F(3, 16), F(9, 25), F(7, 40), F(11, 8), F(13, 20), F(3, 25), F(17, 50), F(21, 8)]

def b5_kind(r, lv):
    good = PICK(r, TFR); bads = r.sample(RFR, 3); kind = PICK(r, [('terminating', 'hữu hạn', good, bads), ('repeating', 'vô hạn tuần hoàn', None, None)])
    if kind[0] == 'repeating': good = PICK(r, RFR); bads = r.sample(TFR, 3)
    lst = [good] + list(bads); r.shuffle(lst); L = ';\\ '.join(FR(x) for x in lst)
    return Q4('Among \\(%s\\), which fraction can be written as a %s decimal?' % (L, kind[0]), 'Trong các phân số \\(%s\\), phân số nào viết được dưới dạng số thập phân %s?' % (L, kind[1]), FR(good), [FR(b) for b in bads],
              'A fraction in simplest form with positive denominator gives a terminating decimal exactly when the denominator has no prime factors other than 2 and 5.',
              'Phân số tối giản mẫu dương viết được dưới dạng số thập phân hữu hạn khi và chỉ khi mẫu không có ước nguyên tố khác 2 và 5.')

def b5_convert(r, lv):
    v = PICK(r, RFR + TFR) * PICK(r, [1, 1, -1]); e, vv = rep(v)
    def alt(x): return rep(x)[1]
    bads = [alt(v + F(1, 10)), alt(-v), alt(F(v.denominator, v.numerator)) if abs(v.numerator) > 1 else alt(v * 2)]
    s = e; ss = vv
    if '(' in s: bads.append(vv.replace('(', '').replace(')', ''))
    else: bads.append(alt(v * 10))
    return Q4('Write \\(%s\\) as a decimal.' % FR(v), 'Viết \\(%s\\) dưới dạng số thập phân.' % FR(v), vv, bads,
              'Divide the numerator by the denominator: \\(%s=%s\\).' % (FR(v), e) + (' The repeating block is written in brackets.' if '(' in e else ''),
              'Chia tử cho mẫu: \\(%s=%s\\).' % (FR(v), vv) + (' Chu kì viết trong ngoặc.' if '(' in e else ''))

def b5_period(r, lv):
    v = PICK(r, RFR + [F(4, 7), F(3, 7), F(1, 37), F(5, 13)]); p = period(v); e, vv = rep(v)
    if p is None: raise AssertionError
    cand = [p[::-1], p + p[0], p[1:] + p[0], str(int(p) + 1), p[:-1] or '0']
    return Q4('The decimal \\(%s=%s\\) has period' % (FR(v), e.replace('(', '').replace(')', '') + p + '\\ldots'), 'Số \\(%s=%s\\) có chu kì là' % (FR(v), vv.replace('(', '').replace(')', '') + p + '\\ldots'), p, cand,
              'The repeating block is \\(%s\\): \\(%s=%s\\).' % (p, FR(v), e), 'Nhóm chữ số lặp lại là \\(%s\\): \\(%s=%s\\).' % (p, FR(v), vv))

def _round(v, step):
    q = (F(v) / step); n = math.floor(q + F(1, 2)); return n * step

def b5_round(r, lv):
    v = F(r.randint(10000, 99999), 1000); acc = PICK(r, [(F('0.5'), 'units', 'hàng đơn vị'), (F('0.05'), 'tenths', 'hàng phần mười'), (F('0.005'), 'hundredths', 'hàng phần trăm')])
    step = acc[0] * 2; res = _round(v, step); trunc = math.floor(v / step) * step
    if res == trunc: bad1 = trunc + step
    else: bad1 = trunc
    return Q4(E('Round \\(%(v)s\\) with a degree of accuracy of \\(%(d)s\\).', v=v, d=acc[0]), V('Làm tròn số \\(%(v)s\\) với độ chính xác \\(%(d)s\\).', v=v, d=acc[0]),
              vn(res), [vn(bad1), vn(_round(v, step / 10)), vn(_round(v, step * 10)), vn(res + step)],
              E('Accuracy %(d)s means rounding to the %(p)s: \\(%(v)s\\approx %(r)s\\).', d=acc[0], p=acc[1], v=v, r=res), V('Độ chính xác %(d)s nghĩa là làm tròn đến %(p)s: \\(%(v)s\\approx %(r)s\\).', d=acc[0], p=acc[2], v=v, r=res))

def b5_tofrac(r, lv):
    v = PICK(r, [F(1, 3), F(2, 3), F(1, 9), F(4, 9), F(7, 9), F(5, 9), F(1, 11), F(2, 11), F(4, 33), F(5, 99), F(1, 6), F(5, 6)]); e, vv = rep(v)
    return Q4('Which fraction is equal to \\(%s\\)?' % e, 'Phân số nào bằng \\(%s\\)?' % vv, FR(v), [FR(x) for x in [F(int(period(v)), 10 ** len(period(v))), v + F(1, 10), F(v.denominator - v.numerator, v.denominator), v * 2]],
              'Divide to check: \\(%s=%s\\).' % (FR(v), e), 'Thực hiện phép chia để kiểm tra: \\(%s=%s\\).' % (FR(v), vv))

def b5_share(r, lv):
    tot = PICK(r, [100000, 200000, 250000, 500000, 50000, 350000]); n = PICK(r, [3, 6, 7, 9]); exact = F(tot, n)
    if exact.denominator == 1: raise AssertionError
    res = _round(exact, 100)
    return Q('%d friends share a bill of %s VND equally. Rounded to the nearest hundred, each person pays about' % (n, '{:,}'.format(tot).replace(',', ' ')),
             '%d bạn chia đều hóa đơn %s đồng. Làm tròn đến hàng trăm, mỗi người trả khoảng' % (n, '{:,}'.format(tot).replace(',', '.')),
             tx('%s VND' % '{:,}'.format(int(res)).replace(',', ' '), '%s đồng' % '{:,}'.format(int(res)).replace(',', '.')),
             [tx('%s VND' % '{:,}'.format(int(x)).replace(',', ' '), '%s đồng' % '{:,}'.format(int(x)).replace(',', '.')) for x in [res + 100, res - 100, _round(exact, 1000) if _round(exact, 1000) != res else res + 1000]],
             '\\(%d\\div %d=%s\\approx %d\\).' % (tot, n, rep(exact)[0], res), '\\(%d:%d=%s\\approx %d\\).' % (tot, n, rep(exact)[1], res))

def b5_jar(r, lv):
    kg = PICK(r, [2, 3, 5, 7]); n = PICK(r, [8, 4, 16, 20, 25]); v = F(kg, n)
    ob = PICK(r, [('coffee beans', 'cà phê hạt'), ('sugar', 'đường'), ('tea', 'chè khô')])
    return Q4('A shop divides %d kg of %s equally into %d jars. How many kilograms go into each jar?' % (kg, ob[0], n), 'Một cửa hàng chia đều %d kg %s vào %d lọ. Mỗi lọ có bao nhiêu ki-lô-gam?' % (kg, ob[1], n),
              vn(v) + '\\text{ kg}', [vn(x) + '\\text{ kg}' for x in [F(n, kg) if term(F(n, kg)) else v * 10, v * 10, v / 10, v + F(1, 10)]],
              '\\(%d\\div %d=%s\\) (terminating decimal).' % (kg, n, num(v)), '\\(%d:%d=%s\\) (số thập phân hữu hạn).' % (kg, n, vn(v)))

TF5 = [('\\(0.875\\) is a repeating decimal.', '\\(0{,}875\\) là số thập phân vô hạn tuần hoàn.', False), ('\\(\\dfrac{1}{3}=0.(3)\\).', '\\(\\dfrac{1}{3}=0{,}(3)\\).', True),
       ('Every fraction can be written as a terminating or a repeating decimal.', 'Mọi phân số đều viết được dưới dạng số thập phân hữu hạn hoặc vô hạn tuần hoàn.', True),
       ('The period of \\(0.1(6)\\) is \\(16\\).', 'Chu kì của \\(0{,}1(6)\\) là \\(16\\).', False), ('A degree of accuracy of \\(0.5\\) means rounding to the units.', 'Độ chính xác \\(0{,}5\\) nghĩa là làm tròn đến hàng đơn vị.', True),
       ('\\(\\dfrac{7}{12}\\) can be written as a terminating decimal.', '\\(\\dfrac{7}{12}\\) viết được dưới dạng số thập phân hữu hạn.', False)]

def b5_tf(r, lv):
    e, v, a = PICK(r, TF5)
    return dict(en=e, vi=v, ans=a, ee='Divide numerator by denominator; the repeating block is the period.', ev='Chia tử cho mẫu; nhóm chữ số lặp lại là chu kì.')

def b5_tf_round(r, lv):
    v = F(r.randint(1000, 9999), 100); ok = r.random() < .5; res = _round(v, 1) if ok else math.floor(v) + (0 if _round(v, 1) > math.floor(v) else 1)
    return dict(en=E('Rounding \\(%(v)s\\) to the units gives \\(%(r)s\\).', v=v, r=res), vi=V('Làm tròn \\(%(v)s\\) đến hàng đơn vị ta được \\(%(r)s\\).', v=v, r=res), ans=ok,
                ee=E('\\(%(v)s\\approx %(r)s\\).', v=v, r=_round(v, 1)), ev=V('\\(%(v)s\\approx %(r)s\\).', v=v, r=_round(v, 1)))

def b5_short(r, lv):
    q = b5_round(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

def b5_short2(r, lv):
    v = PICK(r, TFR); return dict(en='Write \\(%s\\) as a decimal.' % FR(v), vi='Viết \\(%s\\) dưới dạng số thập phân.' % FR(v), key=num(v),
                                  ee='\\(%s=%s\\).' % (FR(v), num(v)), ev='\\(%s=%s\\).' % (FR(v), vn(v)), hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

L5_GROUPS = [[('mcq', b5_kind), ('mcq', b5_convert), ('mcq', b5_period)], [('tf', b5_tf), ('tf', b5_tf_round)], [('short', b5_short), ('short', b5_short2)],
             [('mcq', b5_kind), ('mcq', b5_period), ('mcq', b5_kind)], [('mcq', b5_convert), ('mcq', b5_tofrac), ('mcq', b5_convert)],
             [('mcq', b5_round), ('mcq', b5_tofrac), ('mcq', b5_round)], [('mcq', b5_share), ('mcq', b5_jar), ('mcq', b5_share)]]

# =====================================================================================================
# BÀI 6. SỐ VÔ TỈ. CĂN BẬC HAI SỐ HỌC
# =====================================================================================================
def b6_sqrt(r, lv):
    a = PICK(r, [F(k * k) for k in range(2, 21)] + [F(k * k, m * m) for k, m in [(3, 4), (2, 5), (5, 6), (7, 9), (4, 7), (9, 10)]] + [F('0.49'), F('0.09'), F('1.44'), F('0.25'), F('2.25'), F('0.0016')])
    s = F(math.isqrt(a.numerator), math.isqrt(a.denominator))
    return Q4('Calculate \\(\\sqrt{%s}\\).' % DV(a), 'Tính \\(\\sqrt{%s}\\).' % DV(a), DV(s), [DV(-s), DV(a / 2), DV(s * 10) if s < 10 else DV(s + 1), DV(s / 10), '\\pm ' + DV(s)],
              '\\(%s^2=%s\\) and \\(%s\\ge 0\\), so \\(\\sqrt{%s}=%s\\).' % (P(DV(s)), DV(a), DV(s), DV(a), DV(s)), '\\(%s^2=%s\\) và \\(%s\\ge 0\\) nên \\(\\sqrt{%s}=%s\\).' % (P(DV(s)), DV(a), DV(s), DV(a), DV(s)))

NONSQ = [2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 26, 30, 35, 40, 50]

def b6_irr(r, lv):
    good = '\\sqrt{%d}' % PICK(r, NONSQ)
    pool = ['\\sqrt{%d}' % (k * k) for k in (4, 5, 6, 9, 10)] + ['0{,}(3)', '-\\dfrac{3}{4}', '1{,}25', '0{,}1(6)', '-7', '\\dfrac{22}{7}']
    bads = r.sample(pool, 3); lst = [good] + bads; r.shuffle(lst); L = ';\\ '.join(lst)
    kind = PICK(r, [('Which number is irrational?', 'Số nào là số vô tỉ?'), ('Among \\(%s\\), which number is irrational?' % L.replace('{,}', '.'), 'Trong các số \\(%s\\), số nào là số vô tỉ?' % L)])
    return Q4(kind[0], kind[1], good, bads,
              'Irrational numbers are non-terminating, non-repeating decimals, e.g. \\(\\sqrt{n}\\) when \\(n\\) is not a perfect square.', 'Số vô tỉ là số thập phân vô hạn không tuần hoàn, ví dụ \\(\\sqrt{n}\\) khi \\(n\\) không là số chính phương.')

def b6_between(r, lv):
    n = PICK(r, NONSQ + [27, 33, 45, 55, 60, 70, 80, 90, 99]); k = math.isqrt(n)
    return Q4('Between which two consecutive integers does \\(\\sqrt{%d}\\) lie?' % n, '\\(\\sqrt{%d}\\) nằm giữa hai số nguyên liên tiếp nào?' % n,
              '%d\\text{ and }%d' % (k, k + 1), ['%d\\text{ and }%d' % (a, a + 1) for a in [k - 1, k + 1, n // 2] if a != k and a >= 0] + ['%d\\text{ and }%d' % (k + 2, k + 3)],
              '\\(%d^2=%d\\lt %d\\lt %d=%d^2\\).' % (k, k * k, n, (k + 1) ** 2, k + 1), '\\(%d^2=%d\\lt %d\\lt %d=%d^2\\).' % (k, k * k, n, (k + 1) ** 2, k + 1))

def b6_compare(r, lv):
    n = PICK(r, NONSQ + [27, 33, 45, 55, 60, 70, 80, 90]); c = F(math.isqrt(n)) + PICK(r, [F(1, 2), F(3, 10), F(7, 10), F(1, 5), F(4, 5)])
    lt = n < c * c; good = '\\sqrt{%d}%s%s' % (n, '\\lt ' if lt else '\\gt ', vn(c))
    return Q4('Compare \\(\\sqrt{%d}\\) and \\(%s\\).' % (n, vn(c)), 'So sánh \\(\\sqrt{%d}\\) và \\(%s\\).' % (n, vn(c)), good,
              ['\\sqrt{%d}%s%s' % (n, '\\gt ' if lt else '\\lt ', vn(c)), '\\sqrt{%d}=%s' % (n, vn(c)), '\\sqrt{%d}%s%s' % (n, '\\lt ' if lt else '\\gt ', vn(c - 1 if lt else c + 1))],
              E('\\(%(c)s^2=%(c2)s%(w)s%(n)s\\).', c=c, c2=c * c, w='\\gt ' if lt else '\\lt ', n=n), V('\\(%(c)s^2=%(c2)s%(w)s%(n)s\\).', c=c, c2=c * c, w='\\gt ' if lt else '\\lt ', n=n))

def b6_area(r, lv):
    s = PICK(r, [F(k) for k in (6, 7, 8, 9, 11, 12, 13, 15, 16, 25)] + [F('1.5'), F('2.5'), F('0.8')]); A = s * s
    ob = PICK(r, [('square garden', 'mảnh vườn hình vuông', 'm'), ('square tile', 'viên gạch hình vuông', 'dm'), ('square room', 'căn phòng hình vuông', 'm')])
    return Q4(E('A %(o)s has area %(a)s %(u)s². Its side length is', o=ob[0], a=A, u=ob[2]), V('Một %(o)s có diện tích %(a)s %(u)s². Độ dài cạnh của nó là', o=ob[1], a=A, u=ob[2]),
              '%s\\text{ %s}' % (vn(s), ob[2]), ['%s\\text{ %s}' % (vn(x), ob[2]) for x in [A / 2, A / 4, s * 2, s + 1]],
              E('Side \\(=\\sqrt{%(a)s}=%(s)s\\) %(u)s.', a=A, s=s, u=ob[2]), V('Cạnh \\(=\\sqrt{%(a)s}=%(s)s\\) %(u)s.', a=A, s=s, u=ob[2]))

def b6_speed(r, lv):
    d, S = PICK(r, [(F('1.5'), 15), (F(6), 30), (F('13.5'), 45), (F(24), 60), (F('37.5'), 75), (F(54), 90), (F('8.64'), 36), (F(96), 120)])
    return Q4(E('Traffic police estimate a car’s speed by \\(S=\\sqrt{150d}\\) (km/h), where \\(d\\) (m) is the length of the skid marks. The skid marks are %(d)s m long. The speed was about', d=d),
              V('Cảnh sát giao thông ước tính tốc độ xe theo công thức \\(S=\\sqrt{150d}\\) (km/h), với \\(d\\) (m) là chiều dài vết phanh. Vết phanh dài %(d)s m. Tốc độ xe khoảng', d=d),
              '%d\\text{ km/h}' % S, ['%s\\text{ km/h}' % vn(x) for x in [150 * d, S * 2, S + 10, F(150 * d, 2)]],
              E('\\(S=\\sqrt{150\\cdot %(d)s}=\\sqrt{%(p)s}=%(s)s\\) km/h.', d=d, p=150 * d, s=S), V('\\(S=\\sqrt{150\\cdot %(d)s}=\\sqrt{%(p)s}=%(s)s\\) km/h.', d=d, p=150 * d, s=S))

TF6 = [('\\(\\sqrt{16}=\\pm 4\\).', '\\(\\sqrt{16}=\\pm 4\\).', False), ('\\(\\sqrt{2}\\) is an irrational number.', '\\(\\sqrt{2}\\) là số vô tỉ.', True),
       ('Every non-terminating decimal is irrational.', 'Mọi số thập phân vô hạn đều là số vô tỉ.', False), ('\\(\\sqrt{0{,}09}=0{,}3\\).'.replace('{,}', '.'), '\\(\\sqrt{0{,}09}=0{,}3\\).', True),
       ('\\(\\sqrt{a}\\) is defined only for \\(a\\ge 0\\).', '\\(\\sqrt{a}\\) chỉ xác định khi \\(a\\ge 0\\).', True), ('\\(0.(3)\\) is an irrational number.', '\\(0{,}(3)\\) là số vô tỉ.', False),
       ('\\(\\sqrt{25}+\\sqrt{144}=\\sqrt{169}\\).', '\\(\\sqrt{25}+\\sqrt{144}=\\sqrt{169}\\).', False)]

def b6_tf(r, lv):
    e, v, a = PICK(r, TF6)
    return dict(en=e, vi=v, ans=a, ee='\\(\\sqrt{a}\\) (\\(a\\ge 0\\)) is the non-negative number whose square is \\(a\\); irrational numbers are non-terminating, non-repeating decimals.',
                ev='\\(\\sqrt{a}\\) (\\(a\\ge 0\\)) là số không âm có bình phương bằng \\(a\\); số vô tỉ là số thập phân vô hạn không tuần hoàn.')

def b6_tf_sq(r, lv):
    k = r.randint(11, 30); ok = r.random() < .5; c = k * k if ok else k * k + PICK(r, [1, 10, -1, k])
    return dict(en='\\(\\sqrt{%d}=%d\\).' % (c, k), vi='\\(\\sqrt{%d}=%d\\).' % (c, k), ans=ok, ee='\\(%d^2=%d\\).' % (k, k * k), ev='\\(%d^2=%d\\).' % (k, k * k))

def b6_short(r, lv):
    k = r.randint(11, 30); return dict(en='Calculate \\(\\sqrt{%d}\\).' % (k * k), vi='Tính \\(\\sqrt{%d}\\).' % (k * k), key=str(k), ee='\\(%d^2=%d\\).' % (k, k * k), ev='\\(%d^2=%d\\).' % (k, k * k))

def b6_short2(r, lv):
    q = b6_area(r, lv); return dict(en=q['en'].replace('Its side length is', 'Find its side length.'), vi=q['vi'].replace('Độ dài cạnh của nó là', 'Tính độ dài cạnh.'),
                                    key=q['opts'][0].split('\\')[0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('Enter a number.', 'Nhập một số.'))

L6_GROUPS = [[('mcq', b6_irr), ('mcq', b6_sqrt), ('mcq', b6_between)], [('tf', b6_tf), ('tf', b6_tf_sq)], [('short', b6_short), ('short', b6_short2)],
             [('mcq', b6_sqrt), ('mcq', b6_irr), ('mcq', b6_sqrt)], [('mcq', b6_between), ('mcq', b6_sqrt), ('mcq', b6_between)],
             [('mcq', b6_compare), ('mcq', b6_area), ('mcq', b6_compare)], [('mcq', b6_speed), ('mcq', b6_area), ('mcq', b6_speed)]]

# =====================================================================================================
# BÀI 7. TẬP HỢP CÁC SỐ THỰC
# =====================================================================================================
def b7_set(r, lv):
    n = PICK(r, NONSQ)
    items = [('\\sqrt{%d}\\in\\mathbb{R}' % n, True), ('\\sqrt{%d}\\in\\mathbb{Q}' % n, False), ('-3\\in\\mathbb{N}' , False), ('\\mathbb{Q}\\subset\\mathbb{R}', True), ('0{,}(3)\\in\\mathbb{Q}', True),
             ('\\mathbb{R}\\subset\\mathbb{Q}', False), ('-\\dfrac{2}{5}\\in\\mathbb{Z}', False), ('\\mathbb{Z}\\subset\\mathbb{Q}', True), ('\\sqrt{%d}\\notin\\mathbb{R}' % n, False)]
    good = PICK(r, [x[0] for x in items if x[1]]); bads = [x[0] for x in items if not x[1]]; r.shuffle(bads)
    ph = PICK(r, [('Which statement is correct?', 'Khẳng định nào đúng?'), ('Choose the correct statement.', 'Chọn khẳng định đúng.'), ('Which of the following is true?', 'Khẳng định nào sau đây đúng?'),
                  ('Which statement about number sets is correct?', 'Khẳng định nào về các tập hợp số là đúng?'), ('Which of these is written correctly?', 'Cách viết nào sau đây đúng?'), ('Which statement is true?', 'Khẳng định nào là đúng?'),
                  ('Consider the number \\(\\sqrt{%d}\\). Which statement is correct?' % n, 'Xét số \\(\\sqrt{%d}\\). Khẳng định nào đúng?' % n)])
    return Q4(ph[0], ph[1], good, bads,
              '\\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\subset\\mathbb{R}\\); \\(\\sqrt{n}\\) (\\(n\\) not a perfect square) is irrational but real.', '\\(\\mathbb{N}\\subset\\mathbb{Z}\\subset\\mathbb{Q}\\subset\\mathbb{R}\\); \\(\\sqrt{n}\\) (\\(n\\) không chính phương) là số vô tỉ nhưng là số thực.')

def b7_abs(r, lv):
    v = PICK(r, [rq(r), PICK(r, DECS), F(-r.randint(2, 20))]); k = PICK(r, NONSQ); kind = PICK(r, ['num', 'sqrt'])
    if kind == 'num':
        return Q4('\\(|%s|\\) equals' % DV(v), '\\(|%s|\\) bằng' % DV(v), DV(abs(v)), [DV(-abs(v)), DV(1 / abs(v)), DV(abs(v) + 1), DV(abs(v) * 2)],
                  'The absolute value is the distance to \\(0\\): never negative.', 'Giá trị tuyệt đối là khoảng cách đến điểm \\(0\\), luôn không âm.')
    return Q4('\\(|-\\sqrt{%d}|\\) equals' % k, '\\(|-\\sqrt{%d}|\\) bằng' % k, '\\sqrt{%d}' % k, ['-\\sqrt{%d}' % k, '%d' % k, '-%d' % k, '\\pm\\sqrt{%d}' % k],
              '\\(|-a|=a\\) for \\(a\\ge 0\\).', '\\(|-a|=a\\) với \\(a\\ge 0\\).')

def b7_absx(r, lv):
    a = PICK(r, [rq(r, 1, 9), PICK(r, [F('2.5'), F('0.4'), F('1.2'), F(3), F(7)])]); kind = PICK(r, ['pos', 'neg', 'zero'])
    if kind == 'pos': s, good = '|x|=%s' % DV(a), 'x=%s\\text{ or }x=%s' % (DV(a), DV(-a)); ok = 'two values'
    elif kind == 'neg': s, good = '|x|=%s' % DV(-a), '\\text{no value of }x'; ok = 'none'
    else: s, good = '|x|=0', 'x=0'
    pool = ['x=%s\\text{ or }x=%s' % (DV(a), DV(-a)), '\\text{no value of }x', 'x=0', 'x=%s' % DV(a), 'x=%s' % DV(-a)]
    goodv = good.replace('\\text{ or }', '\\text{ hoặc }').replace('\\text{no value of }x', '\\text{không có }x')
    bads = [p for p in pool if p != good]; r.shuffle(bads)
    return Q('Find \\(x\\), given \\(%s\\).' % s, 'Tìm \\(x\\), biết \\(%s\\).' % s, tx('\\(%s\\)' % good, '\\(%s\\)' % goodv),
             [tx('\\(%s\\)' % b, '\\(%s\\)' % b.replace('\\text{ or }', '\\text{ hoặc }').replace('\\text{no value of }x', '\\text{không có }x')) for b in bads[:3]],
             '\\(|x|=a\\) (\\(a>0\\)) gives \\(x=\\pm a\\); \\(|x|\\) is never negative.', '\\(|x|=a\\) (\\(a>0\\)) cho \\(x=\\pm a\\); \\(|x|\\) không bao giờ âm.')

def b7_order(r, lv):
    k = PICK(r, NONSQ[:12]); s = math.sqrt(k); vals = [('\\sqrt{%d}' % k, s)]
    while len(vals) < 4:
        v = PICK(r, [rq(r, -9, 9), F(r.randint(-40, 40), 10)])
        if all(abs(float(v) - w[1]) > .15 for w in vals): vals.append((DV(v), float(v)))
    srt = sorted(vals, key=lambda t: t[1]); good = ';\\ '.join(t[0] for t in srt)
    bads = [';\\ '.join(t[0] for t in srt[::-1]), ';\\ '.join(t[0] for t in sorted(vals, key=lambda t: abs(t[1]))), ';\\ '.join(t[0] for t in [srt[0], srt[2], srt[1], srt[3]]), ';\\ '.join(t[0] for t in [srt[1], srt[0], srt[2], srt[3]])]
    lst = ';\\ '.join(t[0] for t in vals)
    return Q4('Arrange in ascending order: \\(%s\\).' % lst, 'Sắp xếp theo thứ tự tăng dần: \\(%s\\).' % lst, good, bads,
              E('\\(\\sqrt{%(k)s}\\approx %(s)s\\); compare as decimals.', k=k, s=F('%.2f' % s)), V('\\(\\sqrt{%(k)s}\\approx %(s)s\\); so sánh dưới dạng số thập phân.', k=k, s=F('%.2f' % s)))

def b7_dist(r, lv):
    a = F(r.randint(-80, 80), 10); b = F(r.randint(-80, 80), 10)
    if a == b: raise AssertionError
    d = abs(a - b)
    return Q4(E('On a number line, \\(A\\) represents \\(%(a)s\\) and \\(B\\) represents \\(%(b)s\\). The distance \\(AB\\) is', a=a, b=b), V('Trên trục số, điểm \\(A\\) biểu diễn số \\(%(a)s\\), điểm \\(B\\) biểu diễn số \\(%(b)s\\). Khoảng cách \\(AB\\) là', a=a, b=b),
              vn(d), [vn(abs(a + b)) if abs(a + b) != d else vn(d + 1), vn(abs(a) - abs(b)) if abs(a) != abs(b) else vn(d * 2), vn(-d), vn(d + 2)],
              E('\\(AB=|%(a)s-%(b)s|=%(d)s\\).', a=a, b=P(num(b)), d=d), V('\\(AB=|%(a)s-%(b)s|=%(d)s\\).', a=a, b=P(vn(b)), d=d))

def b7_calc(r, lv):
    a, b, c = F(r.randint(-60, 60), 10), F(r.randint(-60, 60), 10), F(r.randint(-60, 60), 10)
    if 0 in (a, b, c): raise AssertionError
    res = abs(a) + abs(b) - abs(c)
    return Q4(E('Calculate \\(|%(a)s|+|%(b)s|-|%(c)s|\\).', a=a, b=b, c=c), V('Tính \\(|%(a)s|+|%(b)s|-|%(c)s|\\).', a=a, b=b, c=c), vn(res), [vn(a + b - c), vn(abs(a + b - c)) if abs(a + b - c) != res else vn(res + 1), vn(-res) if res else vn(1), vn(abs(a) + abs(b) + abs(c))],
              E('\\(%(x)s+%(y)s-%(z)s=%(r)s\\).', x=abs(a), y=abs(b), z=abs(c), r=res), V('\\(%(x)s+%(y)s-%(z)s=%(r)s\\).', x=abs(a), y=abs(b), z=abs(c), r=res))

def b7_heights(r, lv):
    names = r.sample(NAMES, 4); vals = []
    while len(vals) < 4:
        v = PICK(r, [F(r.randint(150, 170), 100), F(math.isqrt(0) + 1)]); v = F(r.randint(1450, 1700), 1000)
        if v not in vals: vals.append(v)
    k = PICK(r, [F(161, 100), F(155, 100), F(16, 10)]); i_s = 0
    top = max(range(4), key=lambda i: vals[i])
    return Q('The heights (m) of four students are: %s. Who is the tallest?' % ', '.join('%s \\(%s\\)' % (names[i], num(vals[i])) for i in range(4)),
             'Chiều cao (m) của bốn bạn là: %s. Bạn nào cao nhất?' % ', '.join('%s \\(%s\\)' % (names[i], vn(vals[i])) for i in range(4)),
             tx(names[top], names[top]), [tx(names[i], names[i]) for i in range(4) if i != top],
             'Compare the decimals digit by digit from the left.', 'So sánh các số thập phân lần lượt từ trái sang phải.')

TF7 = [('Every rational number is a real number.', 'Mọi số hữu tỉ đều là số thực.', True), ('Every real number is a rational number.', 'Mọi số thực đều là số hữu tỉ.', False),
       ('\\(|x|\\ge 0\\) for every real number \\(x\\).', '\\(|x|\\ge 0\\) với mọi số thực \\(x\\).', True), ('If \\(|x|=|y|\\) then \\(x=y\\).', 'Nếu \\(|x|=|y|\\) thì \\(x=y\\).', False),
       ('The opposite of \\(\\sqrt{3}\\) is \\(-\\sqrt{3}\\).', 'Số đối của \\(\\sqrt{3}\\) là \\(-\\sqrt{3}\\).', True), ('\\(|-x|=-x\\) for every real number \\(x\\).', '\\(|-x|=-x\\) với mọi số thực \\(x\\).', False),
       ('Each real number is represented by exactly one point on the number line.', 'Mỗi số thực được biểu diễn bởi đúng một điểm trên trục số.', True)]

def b7_tf(r, lv):
    e, v, a = PICK(r, TF7)
    return dict(en=e, vi=v, ans=a, ee='\\(\\mathbb{Q}\\subset\\mathbb{R}\\); \\(|x|=x\\) if \\(x\\ge 0\\), \\(|x|=-x\\) if \\(x\\lt 0\\).', ev='\\(\\mathbb{Q}\\subset\\mathbb{R}\\); \\(|x|=x\\) nếu \\(x\\ge 0\\), \\(|x|=-x\\) nếu \\(x\\lt 0\\).')

def b7_tf_abs(r, lv):
    v = F(r.randint(-90, -1), 10); ok = r.random() < .5; c = -v if ok else v
    return dict(en=E('\\(|%(v)s|=%(c)s\\).', v=v, c=c), vi=V('\\(|%(v)s|=%(c)s\\).', v=v, c=c), ans=ok, ee=E('\\(|%(v)s|=%(c)s\\).', v=v, c=-v), ev=V('\\(|%(v)s|=%(c)s\\).', v=v, c=-v))

def b7_short(r, lv):
    q = b7_dist(r, lv); return dict(en=q['en'].replace('The distance \\(AB\\) is', 'Find the distance \\(AB\\).'), vi=q['vi'].replace('Khoảng cách \\(AB\\) là', 'Tính khoảng cách \\(AB\\).'),
                                    key=q['opts'][0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

def b7_short2(r, lv):
    q = b7_calc(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('{,}', '.'), ee=q['ee'], ev=q['ev'], hint=('Enter a decimal number.', 'Nhập một số thập phân.'))

L7_GROUPS = [[('mcq', b7_set), ('mcq', b7_abs), ('mcq', b7_set)], [('tf', b7_tf), ('tf', b7_tf_abs)], [('short', b7_short), ('short', b7_short2)],
             [('mcq', b7_abs), ('mcq', b7_set), ('mcq', b7_abs)], [('mcq', b7_absx), ('mcq', b7_calc), ('mcq', b7_absx)],
             [('mcq', b7_order), ('mcq', b7_dist), ('mcq', b7_order)], [('mcq', b7_heights), ('mcq', b7_dist), ('mcq', b7_heights)]]


# ---------------------------------------------------------------- tiếng Anh: số thập phân dấu chấm
def _en_dot(b):
    def w(r, lv):
        q = b(r, lv); q = dict(q)
        for k in ('en', 'ee'):
            if k in q: q[k] = q[k].replace('{,}', '.')
        return q
    w.__name__ = b.__name__; return w

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
