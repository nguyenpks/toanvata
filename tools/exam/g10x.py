# -*- coding: utf-8 -*-
"""Hàm sinh BÙ cho đề kiểm tra Toán 10 – chỉ dùng ở các ô mà ngân hàng câu hỏi của giáo viên chưa đủ câu
(chủ yếu câu đúng/sai của các bài không có câu đúng/sai trong ngân hàng). Số liệu do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz
from core import fit4 as _fit4


def fit4(x):
    a, w = _fit4(x)
    return (a, '') if abs(float(a.replace(',', '.')) - float(x)) < 1e-9 else (a, w)

X = {}          # X[mã bài][loại ô] = [hàm sinh]


def add(lid, kind):
    def deco(fn):
        X.setdefault(lid, {}).setdefault(kind, []).append(fn)
        return fn
    return deco


def coin(r):
    return r.random() < .5


def lin2(a, b, c, rel='\\le'):
    """ax+by REL c"""
    t = ('' if a == 1 else '-' if a == -1 else str(a)) + 'x'
    t += ('+' if b > 0 else '-') + ('' if abs(b) == 1 else str(abs(b))) + 'y'
    return '%s%s %s' % (t, rel, c)


def line(a, b, c):
    """ax+by+c=0"""
    s = ('' if a == 1 else '-' if a == -1 else str(a)) + 'x' if a else ''
    if b:
        s += ('+' if b > 0 and s else '-' if b < 0 else '') + ('' if abs(b) == 1 else str(abs(b))) + 'y'
    if c:
        s += ('+' if c > 0 else '-') + str(abs(c))
    return s + '=0'


def show(r, right, wrongs):
    """Giá trị hiển thị trong ý đúng/sai: (giá trị, đúng?)"""
    if coin(r):
        return right, True
    w = [x for x in wrongs if x != right]
    return pick(r, w), False


# =========================================================================== Bài 3. BPT bậc nhất hai ẩn
@add('g10-ineq2-01', 'TF')
def _ineq_tf1(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    c = a * b * r.randint(1, 3)
    while True:
        x0, y0 = r.randint(0, 6), r.randint(0, 6)
        if a * x0 + b * y0 != c:
            break
    inside = a * x0 + b * y0 <= c
    cnt = sum(1 for x in range(c // a + 1) for y in range(c // b + 1) if a * x + b * y <= c)
    xi = F(c, a)
    v3, t3 = show(r, xi, [xi + 1, F(c, b), -xi])
    v4, t4 = show(r, cnt, [cnt + 1, cnt - 1, cnt + 2])
    t1 = coin(r)
    return tf('Cho bất phương trình \\(%s\\).' % lin2(a, b, c),
              [('Điểm \\(M(%d;%d)\\) %s miền nghiệm của bất phương trình.' % (x0, y0, 'thuộc' if inside == t1 else 'không thuộc'), t1, 'NB'),
               ('Gốc tọa độ \\(O(0;0)\\) thuộc miền nghiệm của bất phương trình.', True, 'NB'),
               ('Đường thẳng \\(%s\\) cắt trục hoành tại điểm có hoành độ bằng \\(%s\\).' % (line(a, b, -c), num(v3)), t3, 'TH'),
               ('Có đúng \\(%d\\) cặp số tự nhiên \\((x;y)\\) thỏa mãn bất phương trình.' % v4, t4, 'VD')],
              'a) Thay \\(M\\): \\(%d\\cdot%d+%d\\cdot%d=%d\\). b) \\(0\\le %d\\) đúng. c) Cho \\(y=0\\) được \\(x=%s\\). d) Với mỗi \\(x\\) từ \\(0\\) đến \\(%d\\), đếm số \\(y\\) tự nhiên với \\(%dy\\le %d-%dx\\); tổng là \\(%d\\).'
              % (a, x0, b, y0, a * x0 + b * y0, c, num(xi), c // a, b, c, a, cnt))


@add('g10-ineq2-01', 'TF')
def _ineq_tf2(r):
    a, b = r.sample(range(3, 13), 2)
    c = r.randint(5, 12) * 10
    y0 = r.randint(1, (c - 2 * a) // b)
    mx = (c - b * y0) // a
    x1, y1 = r.randint(1, 8), r.randint(1, 6)
    ok = a * x1 + b * y1 <= c
    v2, t2 = show(r, '%d x+%d y\\le %d' % (a, b, c), ['%d x+%d y\\ge %d' % (a, b, c), '%d x+%d y\\le %d' % (b, a, c), '%d x+%d y\\lt %d' % (a, b, c)])
    v4, t4 = show(r, mx, [mx + 1, mx + 2] + ([mx - 1] if mx > 1 else []))
    t3 = coin(r)
    return tf('Một bạn có \\(%d\\) nghìn đồng để mua bút (giá \\(%d\\) nghìn đồng/cây) và vở (giá \\(%d\\) nghìn đồng/quyển). Gọi \\(x, y\\) lần lượt là số bút và số vở mua được.' % (c, a, b),
              [('\\(x, y\\) là các số tự nhiên.', True, 'NB'),
               ('Điều kiện về tiền là \\(%s\\).' % v2.replace(' ', ''), t2, 'NB'),
               ('Bạn đó %s mua \\(%d\\) bút và \\(%d\\) vở.' % ('có thể' if ok == t3 else 'không thể', x1, y1), t3, 'TH'),
               ('Nếu mua \\(%d\\) quyển vở thì mua thêm được nhiều nhất \\(%d\\) cây bút.' % (y0, v4), t4, 'VD')],
              'b) Tổng tiền \\(%dx+%dy\\) không vượt quá \\(%d\\). c) \\(%d\\cdot%d+%d\\cdot%d=%d\\). d) \\(%dx\\le %d-%d\\cdot%d=%d\\Rightarrow x\\le %d\\).'
              % (a, b, c, a, x1, b, y1, a * x1 + b * y1, a, c, b, y0, c - b * y0, mx))


@add('g10-ineq2-01', 'III-VD')
def _ineq_vd1(r):
    a, b = r.randint(1, 4), r.randint(1, 4)
    c = r.randint(6, 14)
    cnt = sum(1 for x in range(c // a + 1) for y in range(c // b + 1) if a * x + b * y <= c)
    return short('Có bao nhiêu cặp số tự nhiên \\((x;y)\\) thỏa mãn bất phương trình \\(%s\\)?' % lin2(a, b, c), cnt,
                 'Với mỗi \\(x=0,1,\\dots,%d\\), số giá trị \\(y\\) tự nhiên là \\(\\left\\lfloor\\dfrac{%d-%dx}{%d}\\right\\rfloor+1\\); cộng lại được \\(%d\\).' % (c // a, c, a, b, cnt), 'VD')


@add('g10-ineq2-01', 'III-VD')
def _ineq_vd2(r):
    a, b = sorted(r.sample(range(4, 20), 2))
    n = r.randint(10, 30)
    c = a * n + r.randint(1, n - 1) * (b - a) + r.randint(0, b - a - 1)
    y = (c - a * n) // (b - a)
    return short('Một cửa hàng cần mua đúng \\(%d\\) thùng hàng gồm hai loại: loại I giá \\(%d\\) nghìn đồng/thùng, loại II giá \\(%d\\) nghìn đồng/thùng. Số tiền không vượt quá \\(%d\\) nghìn đồng. Hỏi mua được nhiều nhất bao nhiêu thùng loại II?' % (n, a, b, c), y,
                 'Gọi \\(y\\) là số thùng loại II: \\(%d(%d-y)+%dy\\le %d\\Leftrightarrow %dy\\le %d\\Rightarrow y\\le %d\\).' % (a, n, b, c, b - a, c - a * n, y), 'VD')


# =========================================================================== Bài 5. Giá trị lượng giác 0°–180°
TRIP = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]
SPEC = {0: ('0', '1'), 30: ('\\dfrac{1}{2}', '\\dfrac{\\sqrt3}{2}'), 45: ('\\dfrac{\\sqrt2}{2}', '\\dfrac{\\sqrt2}{2}'), 60: ('\\dfrac{\\sqrt3}{2}', '\\dfrac{1}{2}'),
        90: ('1', '0'), 120: ('\\dfrac{\\sqrt3}{2}', '-\\dfrac{1}{2}'), 135: ('\\dfrac{\\sqrt2}{2}', '-\\dfrac{\\sqrt2}{2}'), 150: ('\\dfrac{1}{2}', '-\\dfrac{\\sqrt3}{2}'), 180: ('0', '-1')}


@add('g10-trig-01', 'TF')
def _trig_tf1(r):
    p, q, h = pick(r, TRIP)
    if coin(r):
        p, q = q, p
    s, c = F(p, h), F(-q, h)                     # góc tù
    t = s / c
    v1 = coin(r)
    v3, t3 = show(r, c, [-c, F(q, p), F(-p, h)])
    e = t + 1 / t
    v4, t4 = show(r, e, [-e, t - 1 / t, 1 / t])
    return tf('Cho góc \\(\\alpha\\) với \\(90^\\circ\\lt\\alpha\\lt 180^\\circ\\) và \\(\\sin\\alpha=%s\\).' % num(s),
              [('\\(\\cos\\alpha %s 0\\).' % ('\\lt' if v1 else '\\gt'), v1, 'NB'),
               ('\\(\\sin(180^\\circ-\\alpha)=%s\\).' % num(s), True, 'NB'),
               ('\\(\\cos\\alpha=%s\\).' % num(v3), t3, 'TH'),
               ('\\(\\tan\\alpha+\\cot\\alpha=%s\\).' % num(v4), t4, 'VD')],
              'a) Góc tù nên \\(\\cos\\alpha\\lt 0\\). b) Hai góc bù nhau có sin bằng nhau. c) \\(\\cos\\alpha=-\\sqrt{1-\\sin^2\\alpha}=%s\\). d) \\(\\tan\\alpha=%s\\), \\(\\cot\\alpha=%s\\), tổng bằng \\(%s\\).'
              % (num(c), num(t), num(1 / t), num(e)))


@add('g10-trig-01', 'TF')
def _trig_tf2(r):
    angs = r.sample([30, 45, 60, 120, 135, 150], 3)
    items = []
    a1 = angs[0]
    w = SPEC[a1][1] if SPEC[a1][1] != SPEC[a1][0] else '-' + SPEC[a1][0]
    t1 = coin(r)
    items.append(('\\(\\sin %d^\\circ=%s\\).' % (a1, SPEC[a1][0] if t1 else w), t1, 'NB'))
    a2 = angs[1]
    c2 = SPEC[a2][1]
    w2 = c2[1:] if c2.startswith('-') else '-' + c2
    t2 = coin(r)
    items.append(('\\(\\cos %d^\\circ=%s\\).' % (a2, c2 if t2 else w2), t2, 'NB'))
    b = pick(r, [120, 135, 150])
    tv = {120: '-\\sqrt3', 135: '-1', 150: '-\\dfrac{\\sqrt3}{3}'}[b]
    tw = {120: '\\sqrt3', 135: '1', 150: '\\dfrac{\\sqrt3}{3}'}[b]
    t3 = coin(r)
    items.append(('\\(\\tan %d^\\circ=%s\\).' % (b, tv if t3 else tw), t3, 'TH'))
    x = pick(r, [30, 45, 60])
    k = r.randint(2, 5)
    # P = sin^2 x + cos^2 (180-x) + k*cos(180-x)*... dùng: sin(180-x)+cos(180-x)+ ... → chọn biểu thức gọn
    val = 1 + k * {30: F(1, 4), 45: F(1, 2), 60: F(3, 4)}[x]          # sin^2(180-x)+cos^2 x + k sin^2 x
    t4 = coin(r)
    shown = val if t4 else val + pick(r, [F(1, 2), F(1, 4), -F(1, 2)])
    items.append(('\\(\\sin^2(180^\\circ-%d^\\circ)+\\cos^2%d^\\circ+%d\\sin^2%d^\\circ=%s\\).' % (x, x, k, x, num(shown)), t4, 'VD'))
    return tf('Xét tính đúng/sai của các khẳng định sau về giá trị lượng giác.', items,
              'a), b), c) Dùng bảng giá trị lượng giác đặc biệt và quan hệ góc bù. d) \\(\\sin^2(180^\\circ-%d^\\circ)+\\cos^2%d^\\circ=1\\) nên biểu thức bằng \\(%s\\).' % (x, x, num(val)))


@add('g10-trig-01', 'III-VD')
def _trig_vd1(r):
    p, q, h = pick(r, TRIP)
    t = F(-p, q)                                 # tan âm ⇒ góc tù
    a, b, c, d = nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4)
    den = c * t + d
    if den == 0:
        raise ValueError
    v = (a * t + b) / den
    ans, word = fit4(v)
    sn = lambda k, s: ('' if k == 1 else '-' if k == -1 else str(k)) + s
    def comb(k1, k2):
        return sn(k1, '\\sin\\alpha') + ('+' if k2 > 0 else '-') + ('' if abs(k2) == 1 else str(abs(k2))) + '\\cos\\alpha'
    return short('Cho góc \\(\\alpha\\) thỏa mãn \\(\\tan\\alpha=%s\\). Tính giá trị biểu thức \\(P=\\dfrac{%s}{%s}\\)%s.' % (num(t), comb(a, b), comb(c, d), ' (làm tròn kết quả đến %s)' % word if word else ''), ans,
                 'Chia cả tử và mẫu cho \\(\\cos\\alpha\\ne 0\\): \\(P=\\dfrac{%d\\tan\\alpha%+d}{%d\\tan\\alpha%+d}=%s\\).' % (a, b, c, d, num(v)), 'VD')


@add('g10-trig-01', 'III-VD')
def _trig_vd2(r):
    p, q, h = pick(r, TRIP)
    k = pick(r, [h, 2 * h, h * p, h * q])
    s, c = F(p, h), F(-q, h)
    v = k * (s - c) if coin(r) else k * s * c
    expr = '\\sin\\alpha-\\cos\\alpha' if v == k * (s - c) else '\\sin\\alpha\\cos\\alpha'
    ans, word = fit4(v)
    return short('Cho góc tù \\(\\alpha\\) có \\(\\sin\\alpha=%s\\). Tính \\(%d\\left(%s\\right)\\)%s.' % (num(s), k, expr, ' (làm tròn kết quả đến %s)' % word if word else ''), ans,
                 'Góc tù nên \\(\\cos\\alpha=-\\sqrt{1-\\sin^2\\alpha}=%s\\); thay vào được \\(%s\\).' % (num(c), num(v)), 'VD')


# =========================================================================== Bài 12. Số gần đúng và sai số
PLACE = [(10, 'hàng chục'), (100, 'hàng trăm'), (1000, 'hàng nghìn'), (F(1, 10), 'hàng phần chục'), (F(1, 100), 'hàng phần trăm')]


def dec(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = ('%.4f' % float(x)).rstrip('0').rstrip('.')
    return s.replace('.', '{,}')


def term(x):
    d = F(x).denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    return d == 1 and len(('%.6f' % float(x)).rstrip('0').split('.')[-1]) <= 4


def dq(x):
    """số thập phân nếu hữu hạn (≤ 4 chữ số sau dấu phẩy), ngược lại phân số"""
    return dec(x) if term(x) else num(F(x))


def rnd(x, u):
    """làm tròn x đến bội của u (nửa đi lên)"""
    return F(math.floor(F(x) / u + F(1, 2))) * u


@add('g10-stats-01', 'I-NB')
def _st_round(r):
    u, w = pick(r, PLACE)
    if u >= 10:
        x = r.randint(1000, 99999)
    else:
        x = F(r.randint(10000, 999999), 10000)
    if (F(x) / u) % 1 == F(1, 2):
        raise ValueError
    a = rnd(x, u)
    wr = [a + u, a - u, rnd(x, u * 10) if u < 1000 else a + 2 * u, F(math.floor(F(x) / u)) * u]
    return mcq(r, 'Làm tròn số \\(%s\\) đến %s ta được số nào?' % (dec(x), w), m(dec(a)), [m(dec(y)) for y in wr],
               'Xét chữ số ngay sau %s để làm tròn: được \\(%s\\).' % (w, dec(a)), 'NB')


@add('g10-stats-01', 'I-NB')
def _st_abs(r):
    a = r.randint(20, 300)
    d = F(r.randint(1, 40), 10)
    x = a + d if coin(r) else a - d
    return mcq(r, 'Một đoạn thẳng có độ dài thực là \\(%s\\) cm. Bạn An đo được \\(%s\\) cm. Sai số tuyệt đối của phép đo là' % (dec(a), dec(x)),
               m(dec(d) + '\\text{ cm}'), [m(dec(y) + '\\text{ cm}') for y in (2 * d, d / 2 if d / 2 != d else d + 1, d + F(1, 10), x)],
               'Sai số tuyệt đối \\(\\Delta=|%s-%s|=%s\\) cm.' % (dec(a), dec(x), dec(d)), 'NB')


@add('g10-stats-01', 'I-TH')
def _st_rel(r):
    a = r.randint(2, 50) * 10
    d = pick(r, [F(1, 10), F(2, 10), F(5, 10), 1, 2])
    v = F(d) / a * 100
    good = lambda z: '%s\\%%' % dec(z)
    if not term(v) or len(dec(v)) > 9:
        raise ValueError
    return mcq(r, 'Một phép đo cho kết quả \\(a=%s\\) với độ chính xác \\(d=%s\\). Sai số tương đối của số gần đúng \\(a\\) không vượt quá' % (dec(a), dec(d)),
               m(good(v)), [m(good(y)) for y in (v * 10, v / 10, F(d) * a / 100 if F(d) * a / 100 != v else v * 2)],
               '\\(\\delta_a\\le\\dfrac{d}{|a|}=\\dfrac{%s}{%s}=%s\\%%\\).' % (dec(d), dec(a), dec(v)), 'TH')


@add('g10-stats-01', 'I-TH')
def _st_prec(r):
    k = pick(r, [1, 2, 3])
    d = F(r.randint(1, 4), 10 ** k) if coin(r) else F(r.randint(1, 4) * 10, 10 ** k) if k > 1 else F(r.randint(1, 4), 10)
    a = F(r.randint(10 ** (k + 2), 10 ** (k + 3) - 1), 10 ** k)
    # quy tròn đến hàng nhỏ nhất có một đơn vị lớn hơn d
    ex = -int(math.floor(math.log10(float(d))))    # d = c·10^-ex
    u = F(1, 10 ** (ex - 1)) if ex >= 1 else F(10 ** (1 - ex))
    ra = rnd(a, u)
    if (a / u) % 1 == F(1, 2):
        raise ValueError
    wr = [rnd(a, u / 10) if rnd(a, u / 10) != ra else ra + u, ra + u, ra - u]
    return mcq(r, 'Cho số gần đúng \\(a=%s\\) với độ chính xác \\(d=%s\\). Số quy tròn của \\(a\\) là' % (dec(a), dec(d)), m(dec(ra)), [m(dec(y)) for y in wr],
               'Độ chính xác đến hàng của \\(%s\\) nên quy tròn \\(a\\) đến hàng liền trước (hàng của \\(%s\\)): \\(%s\\).' % (dec(F(1, 10 ** ex)), dec(u), dec(ra)), 'TH')


@add('g10-stats-01', 'TF')
def _st_tf(r):
    L = F(r.randint(1000, 9999), 100)
    d = F(r.randint(1, 30), 100)
    a = L + d if coin(r) else L - d
    v1, t1 = show(r, d, [2 * d, d + F(1, 10), d / 2])
    rel = d / a * 100
    v3, t3 = show(r, rnd(rel, F(1, 100)), [rnd(rel * 10, F(1, 100)), rnd(rel, F(1, 100)) + F(1, 10)])
    u = pick(r, [F(1, 10), 1])
    ra = rnd(a, u)
    if (a / u) % 1 == F(1, 2):
        raise ValueError
    v4, t4 = show(r, ra, [ra + u, ra - u])
    return tf('Chiều dài thực của một chiếc bàn là \\(%s\\) cm, bạn Minh đo được \\(%s\\) cm.' % (dec(L), dec(a)),
              [('Kết quả đo của bạn Minh là một số gần đúng.', True, 'NB'),
               ('Sai số tuyệt đối của phép đo bằng \\(%s\\) cm.' % dec(v1), t1, 'NB'),
               ('Sai số tương đối của phép đo (làm tròn đến hàng phần trăm) bằng \\(%s\\%%\\).' % dec(v3), t3, 'TH'),
               ('Làm tròn kết quả đo đến %s được \\(%s\\) cm.' % ('hàng phần chục' if u < 1 else 'hàng đơn vị', dec(v4)), t4, 'VD')],
              'b) \\(\\Delta=|%s-%s|=%s\\). c) \\(\\delta=\\dfrac{%s}{%s}\\approx %s\\%%\\). d) Được \\(%s\\).' % (dec(L), dec(a), dec(d), dec(d), dec(a), dec(rnd(rel, F(1, 100))), dec(ra)))


@add('g10-stats-01', 'TF')
def _st_tf2(r):
    a1 = pick(r, [200, 250, 400, 500, 800, 1000, 1250, 2000])
    d1 = r.randint(1, 5)
    a2 = pick(r, [20, 25, 40, 50, 80, 100, 125])
    d2 = F(r.randint(1, 5), 10)
    r1, r2 = F(d1, a1) * 100, d2 / a2 * 100
    if r1 == r2:
        raise ValueError
    tA = coin(r)
    seg = (a2 - d2, a2 + d2) if tA else (a2 - 2 * d2, a2 + 2 * d2)
    v3, t3 = show(r, r1, [r1 * 10, F(a1, d1) / 100 if F(a1, d1) / 100 != r1 else r1 / 10])
    better = 'thứ nhất' if r1 < r2 else 'thứ hai'
    t4 = coin(r)
    return tf('Phép đo thứ nhất cho chiều dài một con đường là \\(%d\\pm %d\\) m. Phép đo thứ hai cho chiều dài một cái bàn là \\(%s\\pm %s\\) cm.' % (a1, d1, dec(a2), dec(d2)),
              [('Độ chính xác của phép đo thứ nhất là \\(%d\\) m.' % d1, True, 'NB'),
               ('Chiều dài thực của cái bàn thuộc đoạn \\([%s;%s]\\) (cm) và đây là đoạn nhỏ nhất chứa nó mà phép đo cho biết.' % (dec(seg[0]), dec(seg[1])), tA, 'NB'),
               ('Cận trên \\(\\dfrac{d}{a}\\) của sai số tương đối của phép đo thứ nhất bằng \\(%s\\%%\\).' % dq(v3), t3, 'TH'),
               ('Phép đo %s chính xác hơn (so sánh theo sai số tương đối).' % (better if t4 else ('thứ hai' if better == 'thứ nhất' else 'thứ nhất')), t4, 'VD')],
              'b) Chiều dài thực thuộc \\([%s;%s]\\). c) \\(\\dfrac{%d}{%d}=%s\\%%\\). d) Phép đo thứ hai: \\(\\dfrac{%s}{%s}=%s\\%%\\); phép đo có cận trên sai số tương đối nhỏ hơn thì chính xác hơn.'
              % (dec(a2 - d2), dec(a2 + d2), d1, a1, dq(r1), dec(d2), dec(a2), dq(r2)))


@add('g10-stats-01', 'III-TH')
def _st_s1(r):
    L = F(r.randint(1000, 9999), 100)
    d = F(r.randint(1, 99), 100)
    a = L + d if coin(r) else L - d
    return short('Khối lượng thực của một gói hàng là \\(%s\\) kg, cân được \\(%s\\) kg. Tính sai số tuyệt đối (kg).' % (dec(L), dec(a)), dec(d).replace('{,}', ','),
                 '\\(\\Delta=|%s-%s|=%s\\).' % (dec(L), dec(a), dec(d)), 'TH')


@add('g10-stats-01', 'III-TH')
def _st_s2(r):
    a = r.randint(20, 900)
    d = pick(r, [F(1, 10), F(2, 10), F(5, 10), 1, 2, 3])
    v = F(d) / a * 100
    ans, word = fit4(v)
    return short('Một phép đo cho kết quả \\(%d\\) với độ chính xác \\(%s\\). Tính cận trên của sai số tương đối theo đơn vị phần trăm (làm tròn đến %s).' % (a, dec(d), word or 'hàng phần trăm'), ans,
                 '\\(\\delta\\le\\dfrac{%s}{%d}\\cdot 100\\%%\\approx %s\\%%\\).' % (dec(d), a, ans.replace(',', '{,}')), 'TH')


@add('g10-stats-01', 'III-VD')
def _st_v1(r):
    a, b = r.randint(10, 60), r.randint(5, 40)
    da, db = F(r.randint(1, 9), 10), F(r.randint(1, 9), 10)
    up = (a + da) * (b + db) - a * b
    lo = a * b - (a - da) * (b - db)
    v = max(up, lo)
    ans, word = fit4(v)
    return short('Một mảnh vườn hình chữ nhật đo được chiều dài \\(%d\\pm %s\\) m và chiều rộng \\(%d\\pm %s\\) m. Diện tích tính theo số đo là \\(%d\\) m². Hỏi sai số tuyệt đối của diện tích không vượt quá bao nhiêu m² (làm tròn đến %s)?' % (a, dec(da), b, dec(db), a * b, word or 'hàng phần trăm'), ans,
                 'Diện tích thực nằm giữa \\((%d-%s)(%d-%s)\\) và \\((%d+%s)(%d+%s)\\); độ lệch lớn nhất so với \\(%d\\) là \\(%s\\).' % (a, dec(da), b, dec(db), a, dec(da), b, dec(db), a * b, dec(v)), 'VD')


# =========================================================================== Bài 13. (bù một ô đúng/sai)
@add('g10-stats-02', 'TF')
def _st2_tf(r):
    while True:
        xs = sorted(r.choices(range(2, 11), k=r.choice([6, 7, 8])))
        c = {x: xs.count(x) for x in xs}
        mx = max(c.values())
        if list(c.values()).count(mx) == 1:
            break
    n = len(xs)
    mean = F(sum(xs), n)
    med = F(xs[n // 2]) if n % 2 else F(xs[n // 2 - 1] + xs[n // 2], 2)
    mode = max(c, key=c.get)
    v1, t1 = show(r, mean, [mean + F(1, 2), F(sum(xs), n - 1)])
    v2, t2 = show(r, med, [F(xs[n // 2]), med + 1])
    v3, t3 = show(r, mode, [xs[-1], xs[0]])
    k = r.randint(2, 5)
    v4, t4 = show(r, mean + k, [mean * k, mean])
    return tf('Điểm kiểm tra của một nhóm học sinh: %s.' % '; '.join(str(x) for x in r.sample(xs, n)),
              [('Số trung bình của mẫu bằng \\(%s\\).' % dq(v1), t1, 'NB'),
               ('Trung vị của mẫu bằng \\(%s\\).' % dq(v2), t2, 'NB'),
               ('Mốt của mẫu bằng \\(%s\\).' % dq(v3), t3, 'TH'),
               ('Nếu cộng thêm \\(%d\\) điểm cho mỗi bạn thì số trung bình mới bằng \\(%s\\).' % (k, dq(v4)), t4, 'VD')],
              'Sắp xếp: %s. Trung bình \\(%s\\); trung vị \\(%s\\); mốt \\(%d\\); cộng mỗi giá trị thêm \\(%d\\) thì trung bình tăng \\(%d\\).' % ('; '.join(map(str, xs)), dq(mean), dq(med), mode, k, k))


# =========================================================================== Bài 15. Hàm số
@add('g10-func-01', 'TF')
def _f1_tf(r):
    a, b = nz(r, -6, 6), r.randint(-6, 6)
    p = nz(r, -5, 5)
    if p == -a:
        raise ValueError
    x0 = nz(r, -4, 4)
    if x0 == p:
        raise ValueError
    f0 = F(x0 + a, x0 - p)
    v1, t1 = show(r, f0, [F(x0 - a, x0 - p), F(x0 + a, x0 + p), -f0])
    t2 = coin(r)
    dom = '\\mathbb R\\setminus\\{%d\\}' % (p if t2 else -p)
    # d) số nghiệm nguyên x ∈ [-8;8] với f(x) ≥ 0
    cnt = sum(1 for x in range(-8, 9) if x != p and F(x + a, x - p) >= 0)
    v4, t4 = show(r, cnt, [cnt + 1, cnt - 1, 17 - cnt])
    y1 = F(b + a, b - p) if b != p else None
    if y1 is None:
        raise ValueError
    t3 = coin(r)
    sh3 = y1 if t3 else y1 + 1
    fx = '\\dfrac{x%+d}{x%+d}' % (a, -p)
    return tf('Cho hàm số \\(f(x)=%s\\).' % fx,
              [('\\(f(%d)=%s\\).' % (x0, num(v1)), t1, 'NB'),
               ('Tập xác định của hàm số là \\(D=%s\\).' % dom, t2, 'NB'),
               ('Điểm \\(M\\left(%d;%s\\right)\\) thuộc đồ thị hàm số.' % (b, num(sh3)), t3, 'TH'),
               ('Có đúng \\(%d\\) số nguyên \\(x\\in[-8;8]\\) thỏa mãn \\(f(x)\\ge 0\\).' % v4, t4, 'VD')],
              'a) \\(f(%d)=%s\\). b) Điều kiện \\(x\\ne %d\\). c) \\(f(%d)=%s\\). d) Xét dấu tử và mẫu, đếm được \\(%d\\) số nguyên.' % (x0, num(f0), p, b, num(y1), cnt))


@add('g10-func-01', 'TF')
def _f1_tf2(r):
    k1, k2 = r.randint(12, 25), r.randint(5, 11)
    n0 = r.randint(3, 8)
    cost = lambda n: k1 * n if n <= n0 else k1 * n0 + k2 * (n - n0)
    x = r.randint(n0 + 1, n0 + 10)
    v2, t2 = show(r, cost(x), [k1 * x, cost(x) + k2])
    M = cost(n0) + k2 * r.randint(3, 12) + r.randint(0, k2 - 1)
    mx = n0 + (M - cost(n0)) // k2
    v4, t4 = show(r, mx, [mx + 1, M // k1])
    t1 = coin(r)
    return tf('Một tiệm in tính giá in ảnh như sau: \\(%d\\) ảnh đầu tiên giá \\(%d\\) nghìn đồng/ảnh, từ ảnh thứ \\(%d\\) trở đi giá \\(%d\\) nghìn đồng/ảnh. Gọi \\(T(n)\\) (nghìn đồng) là số tiền in \\(n\\) ảnh.' % (n0, k1, n0 + 1, k2),
              [('\\(T(%d)=%d\\).' % (n0, k1 * n0 if t1 else k2 * n0), t1, 'NB'),
               ('\\(T(%d)=%d\\).' % (x, v2), t2, 'NB'),
               ('Với \\(n\\gt %d\\) thì \\(T(n)=%dn%+d\\).' % (n0, k2, (k1 - k2) * n0), True, 'TH'),
               ('Với \\(%d\\) nghìn đồng, in được nhiều nhất \\(%d\\) ảnh.' % (M, v4), t4, 'VD')],
              'a) \\(T(%d)=%d\\cdot%d\\). b) \\(T(%d)=%d+%d\\cdot%d=%d\\). c) \\(T(n)=%d+%d(n-%d)\\). d) Giải \\(T(n)\\le %d\\) được \\(n\\le %d\\).' % (n0, k1, n0, x, cost(n0), k2, x - n0, cost(x), cost(n0), k2, n0, M, mx))


# =========================================================================== Bài 19. Phương trình đường thẳng
def gcdn(*a):
    g = 0
    for x in a:
        g = math.gcd(g, x)
    return g or 1


@add('g10-coord-01', 'TF')
def _c1_tf(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6)
    if gcdn(a, b) > 1 or abs(a) == abs(b):
        raise ValueError
    x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    c = -(a * x0 + b * y0)
    v1, t1 = show(r, (-b, a), [(a, b), (b, a), (a, -b)])
    t2 = coin(r)
    eq = line(a, b, c) if t2 else line(a, b, -c) if c else line(a, b, 1)
    x1 = r.randint(-6, 6)
    on = (-(c + a * x1)) % b == 0
    y1 = -(c + a * x1) // b if on else r.randint(-6, 6)
    t3 = a * x1 + b * y1 + c == 0
    xi = F(-c, a)
    v4, t4 = show(r, xi, [F(c, a), F(-c, b), xi + 1])
    return tf('Cho đường thẳng \\(d\\) đi qua điểm \\(A(%d;%d)\\) và có vectơ pháp tuyến \\(\\vec n=(%d;%d)\\).' % (x0, y0, a, b),
              [('\\(d\\) có một vectơ chỉ phương là \\(\\vec u=(%d;%d)\\).' % v1, t1, 'NB'),
               ('Phương trình tổng quát của \\(d\\) là \\(%s\\).' % eq, t2, 'NB'),
               ('Điểm \\(B(%d;%d)\\) thuộc \\(d\\).' % (x1, y1), t3, 'TH'),
               ('\\(d\\) cắt trục hoành tại điểm có hoành độ bằng \\(%s\\).' % num(v4), t4, 'VD')],
              'a) \\(\\vec u=(%d;%d)\\) vuông góc với \\(\\vec n\\). b) \\(%d(x%+d)%+d(y%+d)=0\\Leftrightarrow %s\\). c) Thay tọa độ \\(B\\) được \\(%d\\). d) Cho \\(y=0\\): \\(x=%s\\).'
              % (-b, a, a, -x0, b, -y0, line(a, b, c), a * x1 + b * y1 + c, num(xi)))


@add('g10-coord-01', 'TF')
def _c1_tf2(r):
    x0, y0 = r.randint(-5, 5), r.randint(-5, 5)
    u1, u2 = nz(r, -5, 5), nz(r, -5, 5)
    if gcdn(u1, u2) > 1 or abs(u1) == abs(u2):
        raise ValueError
    t = nz(r, -3, 3)
    P = (x0 + t * u1, y0 + t * u2)
    a, b = u2, -u1
    c = -(a * x0 + b * y0)
    v2, t2 = show(r, (a, b), [(u1, u2), (-u1, u2), (b, a)])
    t3 = coin(r)
    sh = P if t3 else (P[0] + 1, P[1])
    v4, t4 = show(r, line(a, b, c), [line(a, -b, c), line(b, a, c), line(a, b, -c) if c else line(a, b, 2)])
    return tf('Cho đường thẳng \\(\\Delta:\\begin{cases}x=%d%+dt\\\\y=%d%+dt\\end{cases}\\).' % (x0, u1, y0, u2),
              [('\\(\\Delta\\) có một vectơ chỉ phương là \\(\\vec u=(%d;%d)\\).' % (u1, u2), True, 'NB'),
               ('\\(\\Delta\\) có một vectơ pháp tuyến là \\(\\vec n=(%d;%d)\\).' % v2, t2, 'NB'),
               ('Điểm \\(P(%d;%d)\\) thuộc \\(\\Delta\\).' % sh, t3, 'TH'),
               ('Phương trình tổng quát của \\(\\Delta\\) là \\(%s\\).' % v4, t4, 'VD')],
              'b) \\(\\vec n=(%d;%d)\\). c) Ứng với \\(t=%d\\) được \\(P(%d;%d)\\). d) Qua \\((%d;%d)\\), pháp tuyến \\((%d;%d)\\): \\(%s\\).' % (a, b, t, P[0], P[1], x0, y0, a, b, line(a, b, c)))


@add('g10-coord-01', 'III-TH')
def _c1_s1(r):
    a, b = nz(r, -7, 7), nz(r, -7, 7)
    x0, y0 = r.randint(-8, 8), r.randint(-8, 8)
    c = -(a * x0 + b * y0)
    return short('Đường thẳng \\(d\\) đi qua \\(A(%d;%d)\\) và có vectơ pháp tuyến \\(\\vec n=(%d;%d)\\) có phương trình \\(%dx%+dy+c=0\\). Tìm \\(c\\).' % (x0, y0, a, b, a, b), c,
                 'Thay tọa độ \\(A\\): \\(%d\\cdot(%d)%+d\\cdot(%d)+c=0\\Rightarrow c=%d\\).' % (a, x0, b, y0, c), 'TH')


@add('g10-coord-01', 'III-TH')
def _c1_s2(r):
    x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    u1, u2 = nz(r, -5, 5), nz(r, -5, 5)
    t = F(-x0, u1)
    yv = y0 + t * u2
    ans, word = fit4(yv)
    return short('Cho đường thẳng \\(\\Delta:\\begin{cases}x=%d%+dt\\\\y=%d%+dt\\end{cases}\\). Tìm tung độ giao điểm của \\(\\Delta\\) với trục tung%s.' % (x0, u1, y0, u2, ' (làm tròn kết quả đến %s)' % word if word else ''), ans,
                 'Cho \\(x=0\\Rightarrow t=%s\\Rightarrow y=%s\\).' % (num(t), num(yv)), 'TH')


@add('g10-coord-01', 'III-TH')
def _c1_s3(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6)
    c = r.randint(-12, 12)
    x0 = r.randint(-6, 6)
    y0v = F(-(c + a * x0), b)
    ans, word = fit4(y0v)
    return short('Điểm \\(M(%d;y_0)\\) thuộc đường thẳng \\(%s\\). Tìm \\(y_0\\)%s.' % (x0, line(a, b, c), ' (làm tròn kết quả đến %s)' % word if word else ''), ans,
                 'Thay \\(x=%d\\): \\(%dy_0=%d\\Rightarrow y_0=%s\\).' % (x0, b, -(c + a * x0), num(y0v)), 'TH')


@add('g10-coord-01', 'III-VD')
def _c1_v1(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6)
    c = r.randint(-10, 10)
    x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    perp = coin(r)
    if perp:
        A, Bc = -b, a                   # pháp tuyến của đường vuông góc = chỉ phương của d
    else:
        A, Bc = a, b
    C = -(A * x0 + Bc * y0)
    if A == 0:
        raise ValueError
    xi = F(-C, A)
    ans, word = fit4(xi)
    return short('Đường thẳng \\(\\Delta\\) đi qua \\(M(%d;%d)\\) và %s với đường thẳng \\(d: %s\\). Tìm hoành độ giao điểm của \\(\\Delta\\) với trục hoành%s.' % (x0, y0, 'vuông góc' if perp else 'song song', line(a, b, c), ' (làm tròn kết quả đến %s)' % word if word else ''), ans,
                 '\\(\\Delta: %s\\); cho \\(y=0\\) được \\(x=%s\\).' % (line(A, Bc, C), num(xi)), 'VD')


@add('g10-coord-01', 'III-VD')
def _c1_v2(r):
    A = (r.randint(-6, 6), r.randint(-6, 6))
    B = (r.randint(-6, 6), r.randint(-6, 6))
    if A[0] == B[0]:
        raise ValueError
    k = F(B[1] - A[1], B[0] - A[0])
    y0 = A[1] - k * A[0]
    ans, word = fit4(y0)
    return short('Đường thẳng đi qua hai điểm \\(A(%d;%d)\\) và \\(B(%d;%d)\\) cắt trục tung tại điểm có tung độ bằng bao nhiêu%s?' % (A + B + ((' (làm tròn kết quả đến %s)' % word) if word else '',)), ans,
                 'Vectơ chỉ phương \\(\\overrightarrow{AB}=(%d;%d)\\); cho \\(x=0\\) được \\(y=%s\\).' % (B[0] - A[0], B[1] - A[1], num(y0)), 'VD')


# =========================================================================== Bài 20. Vị trí tương đối, góc, khoảng cách
PY = [(3, 4), (4, 3), (5, 12), (12, 5), (6, 8), (8, 6), (8, 15), (15, 8)]
NORM = {(3, 4): 5, (4, 3): 5, (5, 12): 13, (12, 5): 13, (6, 8): 10, (8, 6): 10, (8, 15): 17, (15, 8): 17}


def _c2_tf_fix(r):
    """bản chuẩn của _c2_tf (xác định đúng/sai rõ ràng cho từng ý)"""
    a, b = pick(r, PY)
    if coin(r):
        b = -b
    n = NORM[(abs(a), abs(b))]
    c = nz(r, -20, 20)
    x0, y0 = r.randint(-6, 6), r.randint(-6, 6)
    dist = F(abs(a * x0 + b * y0 + c), n)
    perp = coin(r)
    a2, b2 = (-b, a) if perp else (a + nz(r, -2, 2), b)
    if a2 == 0 and b2 == 0:
        raise ValueError
    c2 = r.randint(-10, 10)
    dot = abs(a * a2 + b * b2)
    den2 = a2 * a2 + b2 * b2
    claim_perp = coin(r)
    t1 = claim_perp == (dot == 0)
    s1 = '\\(d_1\\perp d_2\\).' if claim_perp else '\\(d_1\\) và \\(d_2\\) không vuông góc với nhau.'
    v2, t2 = show(r, dist, [dist + 1, F(abs(a * x0 + b * y0), n), dist * 2])
    sq = math.isqrt(den2)
    if sq * sq == den2:
        cosv = F(dot, n * sq)
        v3, t3 = show(r, cosv, [F(dot + n, n * sq) if dot + n <= n * sq else cosv / 2, F(dot, n * n)])
        s3 = '\\(\\cos(d_1,d_2)=%s\\).' % num(v3)
    else:
        sh = dot if coin(r) else dot + 1
        t3 = sh == dot
        s3 = '\\(\\cos(d_1,d_2)=\\dfrac{%d}{%d\\sqrt{%d}}\\).' % (sh, n, den2)
    S = F(c * c, 2 * abs(a * b))
    v4, t4 = show(r, S, [2 * S, S / 2])
    return tf('Cho hai đường thẳng \\(d_1: %s\\), \\(d_2: %s\\) và điểm \\(M(%d;%d)\\).' % (line(a, b, c), line(a2, b2, c2), x0, y0),
              [(s1, t1, 'NB'),
               ('Khoảng cách từ \\(M\\) đến \\(d_1\\) bằng \\(%s\\).' % num(v2), t2, 'NB'),
               (s3, t3, 'TH'),
               ('Đường thẳng \\(d_1\\) cùng hai trục tọa độ tạo thành một tam giác có diện tích bằng \\(%s\\).' % num(v4), t4, 'VD')],
              'a) \\(\\vec n_1\\cdot\\vec n_2=%d\\). b) \\(d(M,d_1)=\\dfrac{|%d\\cdot(%d)%+d\\cdot(%d)%+d|}{%d}=%s\\). c) \\(\\cos(d_1,d_2)=\\dfrac{|\\vec n_1\\cdot\\vec n_2|}{|\\vec n_1||\\vec n_2|}=\\dfrac{%d}{%d\\sqrt{%d}}\\). d) Giao điểm với hai trục là \\(\\left(%s;0\\right)\\), \\(\\left(0;%s\\right)\\); diện tích bằng \\(%s\\).'
              % (a * a2 + b * b2, a, x0, b, y0, c, n, num(dist), dot, n, den2, num(F(-c, a)), num(F(-c, b)), num(S)))


X.setdefault('g10-coord-02', {})['TF'] = [_c2_tf_fix]


# =========================================================================== Bài 23. Quy tắc đếm
@add('g10-comb-01', 'TF')
def _cb1_tf(r):
    a, b, c = r.randint(3, 9), r.randint(2, 8), r.randint(2, 6)
    v1, t1 = show(r, a + b, [a * b, a + b + c])
    v2, t2 = show(r, a * b * c, [a + b + c, a * b + c])
    v3, t3 = show(r, a * b + a * c + b * c, [a * b * c, a + b + c, a * b + b * c])
    t4 = coin(r)
    v4 = a * b * c + a * b + a * c + b * c + a + b + c if t4 else a * b * c + a * b + a * c + b * c
    return tf('Một quán ăn có \\(%d\\) món chính, \\(%d\\) món phụ và \\(%d\\) loại đồ uống, các món đôi một khác nhau.' % (a, b, c),
              [('Có \\(%d\\) cách chọn một món ăn (món chính hoặc món phụ).' % v1, t1, 'NB'),
               ('Có \\(%d\\) cách chọn một suất gồm một món chính, một món phụ và một đồ uống.' % v2, t2, 'NB'),
               ('Có \\(%d\\) cách chọn đúng hai thứ thuộc hai nhóm khác nhau (mỗi nhóm nhiều nhất một thứ).' % v3, t3, 'TH'),
               ('Có \\(%d\\) cách gọi một đơn gồm ít nhất một thứ, mỗi nhóm nhiều nhất một thứ.' % v4, t4, 'VD')],
              'a) Quy tắc cộng: \\(%d+%d\\). b) Quy tắc nhân: \\(%d\\cdot%d\\cdot%d\\). c) \\(%d\\cdot%d+%d\\cdot%d+%d\\cdot%d=%d\\). d) Mỗi nhóm có thêm lựa chọn "không lấy": \\((%d+1)(%d+1)(%d+1)-1=%d\\).'
              % (a, b, a, b, c, a, b, a, c, b, c, a * b + a * c + b * c, a, b, c, (a + 1) * (b + 1) * (c + 1) - 1))


@add('g10-comb-01', 'TF')
def _cb1_tf2(r):
    n = r.randint(5, 8)                         # chữ số 1..n (không có 0) hoặc 0..n-1
    zero = coin(r)
    digs = list(range(0, n)) if zero else list(range(1, n + 1))
    from itertools import permutations
    nums = [p for p in permutations(digs, 3) if p[0] != 0]
    tot = len(nums)
    ev = sum(1 for p in nums if p[2] % 2 == 0)
    T = 100 * digs[len(digs) // 2]
    big = sum(1 for p in nums if p[0] * 100 + p[1] * 10 + p[2] > T)
    v1, t1 = show(r, len(digs), [len(digs) - 1, len(digs) + 1])
    v2, t2 = show(r, tot, [len(digs) ** 3, len(digs) * (len(digs) - 1) * (len(digs) - 2) if zero else tot + len(digs)])
    v3, t3 = show(r, ev, [tot - ev, ev + 2])
    v4, t4 = show(r, big, [big + len(digs) - 1, tot - big])
    return tf('Từ các chữ số %s, lập các số tự nhiên có ba chữ số đôi một khác nhau.' % ', '.join(str(d) for d in digs),
              [('Có \\(%d\\) chữ số được dùng.' % v1, t1, 'NB'),
               ('Lập được \\(%d\\) số.' % v2, t2, 'NB'),
               ('Trong đó có \\(%d\\) số chẵn.' % v3, t3, 'TH'),
               ('Trong đó có \\(%d\\) số lớn hơn \\(%d\\).' % (v4, T), t4, 'VD')],
              'b) %s. c) Chọn chữ số hàng đơn vị chẵn trước%s; được \\(%d\\). d) Đếm theo chữ số hàng trăm (tách trường hợp chữ số hàng trăm bằng chữ số hàng trăm của mốc), được \\(%d\\).'
              % ('Hàng trăm khác 0 nên có \\(%d\\) số' % tot if zero else '\\(A_{%d}^3=%d\\)' % (len(digs), tot), ' (tách trường hợp chữ số 0)' if zero else '', ev, big))
