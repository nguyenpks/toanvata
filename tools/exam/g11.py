# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK1, Chương I: Hàm số lượng giác và phương trình lượng giác (Bài 1–4).
Dạng câu bám đề cương ôn tập theo chương HK1 (giáo viên cung cấp); số liệu, bối cảnh do máy tự sinh – không chép đề gốc."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, fit4, poly
from g12 import lesson

TF = lambda r: r.random() < .5


def tv(r, right, wrong):
    """giá trị hiển thị trong ý đúng/sai và tính đúng/sai (so sánh thật, tránh trùng ngẫu nhiên)"""
    s = right if TF(r) else wrong
    try:
        same = abs(float(s) - float(right)) < 1e-12
    except (TypeError, ValueError):
        same = s == right
    return s, same
PI = math.pi
TRIP = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]


# ---------------------------------------------------------------- góc, radian
def rad(fr):
    """F (hệ số của π) → TeX"""
    fr = F(fr)
    if fr == 0:
        return '0'
    s = '-' if fr < 0 else ''
    a, b = abs(fr.numerator), fr.denominator
    top = ('' if a == 1 else str(a)) + '\\pi'
    return s + (top if b == 1 else '\\dfrac{%s}{%d}' % (top, b))


def deg(d):
    d = F(d)
    if d.denominator == 1:
        return '%d^\\circ' % d.numerator
    return '%s^\\circ' % ('%g' % float(d)).replace('.', '{,}')


# giá trị lượng giác đặc biệt: góc (độ, 0–359) → (sin, cos) dạng (TeX, số)
R2, R3 = '\\sqrt2', '\\sqrt3'
BASE = {0: ('0', '1'), 30: ('\\dfrac12', '\\dfrac{%s}{2}' % R3), 45: ('\\dfrac{%s}{2}' % R2, '\\dfrac{%s}{2}' % R2),
        60: ('\\dfrac{%s}{2}' % R3, '\\dfrac12'), 90: ('1', '0')}


def neg(t):
    return t[1:] if t.startswith('-') else ('0' if t == '0' else '-' + t)


def sc(d):
    """(sin, cos) TeX của góc d độ (d là bội của 30 hoặc 45)"""
    d %= 360
    q, rr = divmod(d, 90)
    if rr not in BASE:
        raise ValueError
    s, c = BASE[rr]
    for _ in range(q):              # quay thêm 90°: (s, c) → (c, −s)
        s, c = c, neg(s)
    return s, c


def tan_t(d):
    d %= 180
    T = {0: '0', 30: '\\dfrac{%s}{3}' % R3, 45: '1', 60: R3, 120: '-' + R3, 135: '-1', 150: '-\\dfrac{%s}{3}' % R3}
    if d not in T:
        raise ValueError
    return T[d]


def val(d, f):
    x = math.radians(d)
    return {'sin': math.sin, 'cos': math.cos, 'tan': math.tan}[f](x)


SPEC = [0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330]
ALLV = ['0', '1', '-1', '\\dfrac12', '-\\dfrac12', '\\dfrac{%s}{2}' % R2, '-\\dfrac{%s}{2}' % R2, '\\dfrac{%s}{2}' % R3, '-\\dfrac{%s}{2}' % R3]


def angle_tex(d, use_rad):
    return rad(F(d, 180)) if use_rad else deg(d)


def qinfo(r):
    """góc phần tư II hoặc III hoặc IV với sin, cos từ bộ ba Pytago"""
    p, q, h = pick(r, TRIP)
    if TF(r):
        p, q = q, p
    quad = pick(r, [2, 3, 4])
    s, c = {2: (F(p, h), F(-q, h)), 3: (F(-p, h), F(-q, h)), 4: (F(-p, h), F(q, h))}[quad]
    rng = {2: '\\dfrac{\\pi}{2}\\lt\\alpha\\lt\\pi', 3: '\\pi\\lt\\alpha\\lt\\dfrac{3\\pi}{2}', 4: '\\dfrac{3\\pi}{2}\\lt\\alpha\\lt 2\\pi'}[quad]
    return s, c, quad, rng


def sq(n):
    k = math.isqrt(n)
    return str(k) if k * k == n else '\\sqrt{%d}' % n


def lincomb(a, f1, b, f2):
    sn = lambda k: '' if k == 1 else '-' if k == -1 else str(k)
    return sn(a) + f1 + ('+' if b > 0 else '-') + ('' if abs(b) == 1 else str(abs(b))) + f2


# =====================================================================
# Bài 1. Giá trị lượng giác của góc lượng giác
# =====================================================================
@lesson('g11-trigf-01')
def _b1():
    def i1(r):     # độ → radian
        d = r.choice([x for x in range(15, 721, 15) if x % 360])
        c = F(d, 180)
        wr = [F(d, 360), F(2 * d, 180), c + F(1, 6), c - F(1, 4), F(180, d)]
        return mcq(r, 'Góc có số đo \\(%s\\) đổi sang radian là' % deg(d), m(rad(c)), [m(rad(x)) for x in wr if x > 0],
                   'Dùng \\(1^\\circ=\\dfrac{\\pi}{180}\\) rad: \\(%d\\cdot\\dfrac{\\pi}{180}=%s\\).' % (d, rad(c)), 'NB')

    def i2(r):     # radian → độ
        k, d = r.choice([(k, d) for d in (3, 4, 5, 6, 9, 10, 12) for k in range(1, 3 * d) if math.gcd(k, d) == 1])
        dg = F(180 * k, d)
        wr = [dg / 2, dg * 2, F(360 * k, d) + 30, dg + 90, F(k, d) * 180 / 2 + 15]
        return mcq(r, 'Góc có số đo \\(%s\\) rad đổi sang độ là' % rad(F(k, d)), m(deg(dg)), [m(deg(x)) for x in wr],
                   '\\(\\pi\\) rad \\(=180^\\circ\\) nên \\(%s=%s\\).' % (rad(F(k, d)), deg(dg)), 'NB')

    def i3(r):     # độ dài cung l = Rα
        R = r.randint(2, 20)
        if TF(r):
            a = r.randint(1, 5)
            return mcq(r, 'Trên đường tròn bán kính \\(%d\\) cm, cung có độ dài \\(%d\\) cm chắn một góc ở tâm có số đo radian là' % (R, R * a), m('%d' % a),
                       [m(num(x)) for x in (R * a * R, F(a, 2), a + 1, F(R, R * a) if a > 1 else 3)], 'Số đo \\(\\alpha=\\dfrac{l}{R}=\\dfrac{%d}{%d}=%d\\) (rad).' % (R * a, R, a), 'NB')
        c = F(pick(r, [1, 1, 2, 3, 5]), pick(r, [2, 3, 4, 6]))
        l = R * c
        return mcq(r, 'Một cung tròn của đường tròn bán kính \\(%d\\) cm có số đo \\(%s\\) rad. Độ dài cung đó là' % (R, rad(c)), m(rad(l) + '\\text{ cm}'),
                   [m(rad(x) + '\\text{ cm}') for x in (c, l / 2, 2 * l, l + 1)], '\\(l=R\\alpha=%d\\cdot%s=%s\\) (cm).' % (R, rad(c), rad(l)), 'NB')

    def i4(r):     # cùng điểm biểu diễn
        a = r.choice(range(10, 350, 10))
        k = nz(r, -3, 3)
        b = a + 360 * k
        wr = [a + 180, a + 90 + 360 * k, 360 - a, b + 180]
        return mcq(r, 'Góc lượng giác có số đo \\(%s\\) có cùng điểm biểu diễn trên đường tròn lượng giác với góc có số đo nào sau đây?' % deg(b), m(deg(a)),
                   [m(deg(x)) for x in wr], '\\(%s=%s%+d\\cdot 360^\\circ\\).' % (deg(b), deg(a), k), 'NB')

    def i5(r):     # dấu của giá trị lượng giác
        quad = pick(r, [1, 2, 3, 4])
        sg = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}[quad]
        rngt = {1: '0\\lt\\alpha\\lt\\dfrac{\\pi}{2}', 2: '\\dfrac{\\pi}{2}\\lt\\alpha\\lt\\pi', 3: '\\pi\\lt\\alpha\\lt\\dfrac{3\\pi}{2}', 4: '\\dfrac{3\\pi}{2}\\lt\\alpha\\lt 2\\pi'}[quad]
        st = [('\\sin\\alpha', sg[0]), ('\\cos\\alpha', sg[1]), ('\\tan\\alpha', sg[0] * sg[1]), ('\\cot\\alpha', sg[0] * sg[1])]
        good = [('%s%s0' % (f, '\\gt ' if s > 0 else '\\lt ')) for f, s in st]
        bad = [('%s%s0' % (f, '\\lt ' if s > 0 else '\\gt ')) for f, s in st]
        i = r.randrange(4)
        return mcq(r, 'Cho \\(%s\\). Khẳng định nào sau đây đúng?' % rngt, m(good[i]), [m(x) for x in bad],
                   'Điểm biểu diễn \\(\\alpha\\) thuộc góc phần tư thứ %s nên \\(%s\\).' % ('I II III IV'.split()[quad - 1], good[i]), 'NB')

    def i6(r):     # giá trị đặc biệt (kể cả góc lớn, góc âm)
        d = pick(r, [30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330])
        k = pick(r, [0, 1, 2, -1, -2])
        D = d + 360 * k
        f = pick(r, ['sin', 'cos'])
        s, c = sc(d)
        right = s if f == 'sin' else c
        use_rad = TF(r)
        return mcq(r, 'Giá trị của \\(\\%s\\left(%s\\right)\\) bằng' % (f, angle_tex(D, use_rad)), m(right), [m(x) for x in ALLV if x != right][:6] if False else [m(x) for x in r.sample([x for x in ALLV if x != right], 5)],
                   '\\(\\%s\\left(%s\\right)=\\%s %s=%s\\).' % (f, angle_tex(D, use_rad), f, deg(d), right), 'NB')

    def i7(r):     # hệ thức cơ bản đúng
        T = ['\\sin^2\\alpha+\\cos^2\\alpha=1', '1+\\tan^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}', '1+\\cot^2\\alpha=\\dfrac{1}{\\sin^2\\alpha}', '\\tan\\alpha\\cdot\\cot\\alpha=1']
        Fs = ['\\sin^2\\alpha-\\cos^2\\alpha=1', '1+\\tan^2\\alpha=\\dfrac{1}{\\sin^2\\alpha}', '1+\\cot^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}', '\\tan\\alpha+\\cot\\alpha=1', '\\sin\\alpha+\\cos\\alpha=1', '\\sin 2\\alpha=2\\sin\\alpha']
        if TF(r):
            return mcq(r, 'Với điều kiện các biểu thức có nghĩa, đẳng thức nào sau đây đúng?', m(pick(r, T)), [m(x) for x in r.sample(Fs, 3)],
                       'Đây là một hệ thức lượng giác cơ bản.', 'NB')
        return mcq(r, 'Với điều kiện các biểu thức có nghĩa, đẳng thức nào sau đây sai?', m(pick(r, Fs)), [m(x) for x in r.sample(T, 3)],
                   'Ba đẳng thức còn lại là các hệ thức lượng giác cơ bản.', 'NB')

    def i8(r):     # góc liên quan đặc biệt
        rel = pick(r, [('\\pi-\\alpha', {'sin': '\\sin\\alpha', 'cos': '-\\cos\\alpha', 'tan': '-\\tan\\alpha'}),
                       ('\\pi+\\alpha', {'sin': '-\\sin\\alpha', 'cos': '-\\cos\\alpha', 'tan': '\\tan\\alpha'}),
                       ('-\\alpha', {'sin': '-\\sin\\alpha', 'cos': '\\cos\\alpha', 'tan': '-\\tan\\alpha'}),
                       ('\\dfrac{\\pi}{2}-\\alpha', {'sin': '\\cos\\alpha', 'cos': '\\sin\\alpha', 'tan': '\\cot\\alpha'})])
        f = pick(r, ['sin', 'cos', 'tan'])
        right = rel[1][f]
        pool = ['\\sin\\alpha', '-\\sin\\alpha', '\\cos\\alpha', '-\\cos\\alpha', '\\tan\\alpha', '-\\tan\\alpha', '\\cot\\alpha', '-\\cot\\alpha']
        return mcq(r, 'Với mọi \\(\\alpha\\) (để biểu thức có nghĩa), \\(\\%s\\left(%s\\right)\\) bằng' % (f, rel[0]), m(right), [m(x) for x in r.sample([x for x in pool if x != right], 3)],
                   'Công thức giá trị lượng giác của các góc có liên quan đặc biệt.', 'NB')

    def i9(r):     # TH: biết sin/cos, tìm giá trị khác
        s, c, quad, rngt = qinfo(r)
        give, ask = pick(r, [('sin', 'cos'), ('cos', 'sin'), ('sin', 'tan'), ('cos', 'tan')])
        g = s if give == 'sin' else c
        v = {'sin': s, 'cos': c, 'tan': s / c}[ask]
        return mcq(r, 'Cho \\(\\%s\\alpha=%s\\) với \\(%s\\). Giá trị của \\(\\%s\\alpha\\) là' % (give, num(g), rngt, ask), m(num(v)),
                   [m(num(x)) for x in (-v, 1 / v if v not in (1, -1) else v + 1, g, -g)],
                   'Dùng \\(\\sin^2\\alpha+\\cos^2\\alpha=1\\) và dấu của giá trị lượng giác trong góc phần tư thứ %s: \\(\\%s\\alpha=%s\\).' % ('I II III IV'.split()[quad - 1], ask, num(v)), 'TH')

    def i10(r):    # TH: biểu thức các góc đặc biệt
        while True:
            ds = r.sample([30, 45, 60, 120, 135, 150, 210, 240, 300, 330], 3)
            fs = [pick(r, ['sin', 'cos']) for _ in ds]
            tot = sum(val(d, f) for d, f in zip(ds, fs))
            s2, s3 = tot, 0
            # chỉ nhận tổng là số hữu tỉ
            if abs(tot * 2 - round(tot * 2)) < 1e-9:
                break
        v = F(round(tot * 2), 2)
        expr = '+'.join('\\%s %s' % (f, deg(d)) for d, f in zip(ds, fs))
        return mcq(r, 'Giá trị của biểu thức \\(A=%s\\) bằng' % expr, m(num(v)), [m(num(x)) for x in (v + 1, v - 1, -v if v else F(1, 2), v + F(1, 2))],
                   'Thay giá trị: ' + ', '.join('\\(\\%s %s=%s\\)' % (f, deg(d), sc(d)[0] if f == 'sin' else sc(d)[1]) for d, f in zip(ds, fs)) + '; \\(A=%s\\).' % num(v), 'TH')

    def i11(r):    # TH: mô hình nhiệt độ
        A, B = r.randint(22, 30), r.randint(2, 6)
        t = pick(r, [4, 6, 8, 12, 16, 18, 20, 24])
        cv = F({0: 1, 60: F(1, 2), 90: 0, 120: F(-1, 2), 180: -1, 240: F(-1, 2), 270: 0, 300: F(1, 2), 360: 1}[(15 * t) % 360 if (15 * t) % 360 in (0, 60, 90, 120, 180, 240, 270, 300) else 360])
        v = A - B * cv
        dd = lambda x: num(x).replace('\\dfrac', '\\tfrac')
        return mcq(r, 'Nhiệt độ (\\(^\\circ\\)C) của một thành phố trong ngày được mô tả bởi \\(T=%d-%d\\cos\\dfrac{\\pi t}{12}\\), với \\(t\\) (giờ) tính từ 0 giờ, \\(0\\le t\\le 24\\). Nhiệt độ lúc \\(%d\\) giờ là' % (A, B, t),
                   m(dec1(v) + '^\\circ\\text{C}'), [m(dec1(x) + '^\\circ\\text{C}') for x in (A + B * cv, A - B, A + B, v + F(1, 2), A)],
                   '\\(T=%d-%d\\cos\\dfrac{%d\\pi}{12}=%s\\).' % (A, B, t, dec1(v)), 'TH')

    def i12(r):    # TH: bánh răng / quay
        n = pick(r, [24, 36, 40, 45, 48, 60, 72, 90, 120])
        k = r.randint(2, n // 2)
        if (360 * k) % n:
            raise ValueError
        a = F(360 * k, n)
        return mcq(r, 'Một bánh xe có \\(%d\\) răng. Khi bánh xe quay được \\(%d\\) răng thì góc quay (theo chiều quay) có số đo bằng' % (n, k), m(deg(a)),
                   [m(deg(x)) for x in (a / 2, 2 * a, F(180 * k, n) + 5, a + 10)], 'Mỗi răng ứng với \\(\\dfrac{360^\\circ}{%d}\\); \\(%d\\) răng ứng với \\(%s\\).' % (n, k, deg(a)), 'TH')

    def ii1(r):    # biết sin, góc phần tư II
        p, q, h = pick(r, TRIP)
        s, c = F(p, h), F(-q, h)
        t = s / c
        v2, t2 = tv(r, c, -c)
        v3, t3 = tv(r, t, -t)
        P = (s + c) / (s - c)
        v4, t4 = tv(r, P, (s - c) / (s + c) if s + c else P + 1)
        return tf('Cho \\(\\sin\\alpha=%s\\) với \\(\\dfrac{\\pi}{2}\\lt\\alpha\\lt\\pi\\).' % num(s),
                  [('\\(\\cos\\alpha\\lt 0\\).', True, 'NB'), ('\\(\\cos\\alpha=%s\\).' % num(v2), t2, 'NB'),
                   ('\\(\\tan\\alpha=%s\\).' % num(v3), t3, 'TH'), ('\\(\\dfrac{\\sin\\alpha+\\cos\\alpha}{\\sin\\alpha-\\cos\\alpha}=%s\\).' % num(v4), t4, 'VD')],
                  'Góc thuộc phần tư thứ II nên \\(\\cos\\alpha\\lt 0\\), \\(\\cos\\alpha=-\\sqrt{1-\\sin^2\\alpha}=%s\\), \\(\\tan\\alpha=%s\\); biểu thức bằng \\(%s\\).' % (num(c), num(t), num(P)))

    def ii2(r):    # cùng điểm biểu diễn
        items = []
        lv = ['NB', 'NB', 'TH', 'VD']
        for j in range(4):
            a = r.choice(range(-330, 360, 6 if j < 2 else 15))
            same = TF(r)
            if j < 3:
                b = a + 360 * nz(r, -3, 3) if same else a + 180 * pick(r, [1, 3, -1]) + (0 if TF(r) else 360)
                items.append(('Hai góc \\(%s\\) và \\(%s\\) có cùng điểm biểu diễn trên đường tròn lượng giác.' % (deg(a), deg(b)), same, lv[j]))
            else:
                k, d = r.choice([(k, d) for d in (3, 4, 5, 6, 7) for k in range(1, 4 * d) if math.gcd(k, d) == 1])
                k2 = k + 2 * d * nz(r, -2, 2) if same else k + d * pick(r, [1, -1, 3])
                items.append(('Hai góc \\(%s\\) và \\(%s\\) (rad) có cùng điểm biểu diễn trên đường tròn lượng giác.' % (rad(F(k, d)), rad(F(k2, d))), same, lv[j]))
        return tf('Xét các cặp góc lượng giác sau.', items, 'Hai góc có cùng điểm biểu diễn khi và chỉ khi số đo của chúng sai khác nhau một bội của \\(360^\\circ\\) (hay \\(2\\pi\\)).')

    def ii3(r):    # bánh xe quay
        R = pick(r, [20, 25, 30, 35, 40, 50])
        n, t = r.randint(2, 6), pick(r, [1, 2, 3, 4])
        if (360 * n) % t:
            raise ValueError
        a_rad = F(2 * n)
        v1, t1 = tv(r, a_rad, F(n))
        dps = F(360 * n, t)
        v2, t2 = tv(r, dps, dps / 2)
        T = r.randint(2, 9)
        dist = 2 * PI * R * n * T / t / 100
        good = ('%.2f' % dist).replace('.', '{,}')
        bad = ('%.2f' % (dist / 2)).replace('.', '{,}')
        t3 = TF(r)
        circ = 2 * PI * R / 100
        t4 = TF(r)
        return tf('Một bánh xe có bán kính \\(%d\\) cm quay đều theo một chiều, cứ \\(%d\\) giây quay được \\(%d\\) vòng.' % (R, t, n),
                  [('Trong \\(%d\\) giây, bánh xe quay được một góc \\(%s\\) rad.' % (t, rad(v1)), t1, 'NB'),
                   ('Mỗi giây bánh xe quay được một góc \\(%s\\).' % deg(v2), t2, 'NB'),
                   ('Chu vi bánh xe xấp xỉ \\(%s\\) m (làm tròn đến hàng phần trăm).' % (('%.2f' % circ) if t3 else ('%.2f' % (circ / 2))).replace('.', '{,}'), t3, 'TH'),
                   ('Trong \\(%d\\) giây, một điểm trên vành bánh xe đi được quãng đường xấp xỉ \\(%s\\) m (làm tròn đến hàng phần trăm).' % (T, good if t4 else bad), t4, 'VD')],
                  'Mỗi vòng ứng với \\(2\\pi\\) rad và quãng đường \\(2\\pi R\\); trong \\(%d\\) giây quay \\(%s\\) vòng.' % (T, num(F(n * T, t))))

    def ii4(r):    # biết tan
        t = F(nz(r, -5, 5), pick(r, [1, 1, 2, 3]))
        if t in (1, -1):
            raise ValueError
        v1, t1 = tv(r, 1 / t, -1 / t)
        c2 = 1 / (1 + t * t)
        v2, t2 = tv(r, c2, t * t / (1 + t * t))
        B = (t + 1) / (t - 1)
        v3, t3 = tv(r, B, (t - 1) / (t + 1))
        C = (t * t - 3 * t) / (1 + t * t)
        v4, t4 = tv(r, C, t * t - 3 * t)
        return tf('Cho góc \\(\\alpha\\) thỏa mãn \\(\\tan\\alpha=%s\\).' % num(t),
                  [('\\(\\cot\\alpha=%s\\).' % num(v1), t1, 'NB'), ('\\(\\cos^2\\alpha=%s\\).' % num(v2), t2, 'NB'),
                   ('\\(\\dfrac{\\sin\\alpha+\\cos\\alpha}{\\sin\\alpha-\\cos\\alpha}=%s\\).' % num(v3), t3, 'TH'),
                   ('\\(\\sin^2\\alpha-3\\sin\\alpha\\cos\\alpha=%s\\).' % num(v4), t4, 'VD')],
                  '\\(\\cot\\alpha=\\dfrac{1}{\\tan\\alpha}\\); \\(\\cos^2\\alpha=\\dfrac{1}{1+\\tan^2\\alpha}\\); chia tử và mẫu cho \\(\\cos\\alpha\\) (hoặc \\(\\cos^2\\alpha\\)) để đưa về \\(\\tan\\alpha\\).')

    def iii1(r):   # kim phút
        if TF(r):
            mins = r.randint(1, 12) * 5
            v = -6 * mins
            return short('Kim phút của đồng hồ quay theo chiều kim đồng hồ. Sau \\(%d\\) phút, kim phút quay được một góc lượng giác có số đo bao nhiêu độ?' % mins, v,
                         'Mỗi phút kim phút quay \\(6^\\circ\\) theo chiều âm: \\(-6\\cdot %d=%d^\\circ\\).' % (mins, v), 'TH')
        h = r.randint(1, 12)
        v = -30 * h
        return short('Kim giờ của đồng hồ quay theo chiều kim đồng hồ. Sau \\(%d\\) giờ, kim giờ quay được một góc lượng giác có số đo bao nhiêu độ?' % h, v,
                     'Mỗi giờ kim giờ quay \\(\\dfrac{360^\\circ}{12}=30^\\circ\\) theo chiều âm: \\(-30\\cdot %d=%d^\\circ\\).' % (h, v), 'TH')

    def iii2(r):   # độ → aπ/b
        b = pick(r, [12, 18, 36, 20, 30])
        d = (180 // b) * r.randint(1, 2 * b - 1)
        a = F(d * b, 180)
        if a.denominator != 1:
            raise ValueError
        return short('Góc có số đo \\(%s\\) đổi sang radian là \\(\\dfrac{a\\pi}{%d}\\) rad. Tìm \\(a\\).' % (deg(d), b), int(a),
                     '\\(%d^\\circ=\\dfrac{%d\\pi}{180}=\\dfrac{%d\\pi}{%d}\\) nên \\(a=%d\\).' % (d, d, a, b, a), 'TH')

    def iii3(r):   # biểu thức theo tan
        t = F(nz(r, -4, 4), pick(r, [1, 1, 2]))
        a, b, c, d = nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5)
        den = c + d * t
        if den == 0:
            raise ValueError
        v = (a + b * t) / den
        ans, w = fit4(v)
        return short('Cho góc \\(x\\) thỏa mãn \\(\\tan x=%s\\). Tính \\(P=\\dfrac{%s}{%s}\\)%s.' % (num(t), lincomb(a, '\\cos x', b, '\\sin x'), lincomb(c, '\\cos x', d, '\\sin x'),
                                                                                          ' (làm tròn kết quả đến %s)' % w if w and abs(float(v) - float(ans.replace(',', '.'))) > 1e-9 else ''), ans,
                     'Chia tử và mẫu cho \\(\\cos x\\): \\(P=\\dfrac{%d%+d\\tan x}{%d%+d\\tan x}=%s\\).' % (a, b, c, d, num(v)), 'TH')

    def iii4(r):   # mực nước
        A, B = r.randint(3, 9), r.randint(1, 3)
        t = pick(r, [2, 3, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22])
        cv = {0: 1, 60: F(1, 2), 90: 0, 120: F(-1, 2), 180: -1, 240: F(-1, 2), 270: 0, 300: F(1, 2)}[(30 * t) % 360]
        v = A + B * cv
        return short('Mực nước (m) tại một cảng biển được mô tả bởi \\(h=%d+%d\\cos\\dfrac{\\pi t}{6}\\), với \\(t\\) (giờ) tính từ lúc 0 giờ. Tính mực nước tại cảng lúc \\(%d\\) giờ (đơn vị: mét).' % (A, B, t),
                     v, '\\(h=%d+%d\\cos\\dfrac{%d\\pi}{6}=%s\\) (m).' % (A, B, t, num(v)), 'TH')

    def iii5(r):   # quãng đường điểm trên vành bánh xe
        R = pick(r, [25, 30, 35, 40, 45, 50, 60])
        n, t = r.randint(2, 6), pick(r, [1, 2, 3])
        T = r.randint(3, 10)
        dist = 2 * PI * R * n * T / t / 100
        ans, w = fit4(dist)
        return short('Một bánh xe có bán kính \\(%d\\) cm quay đều, cứ \\(%d\\) giây quay được \\(%d\\) vòng. Tính quãng đường (mét) mà một điểm trên vành bánh xe đi được trong \\(%d\\) giây (làm tròn kết quả đến %s).' % (R, t, n, T, w or 'hàng phần trăm'),
                     ans, 'Trong \\(%d\\) giây bánh xe quay \\(%s\\) vòng; quãng đường \\(=%s\\cdot 2\\pi\\cdot %s\\approx %s\\) m.' % (T, num(F(n * T, t)), num(F(n * T, t)), num(F(R, 100)), ans.replace(',', '{,}')), 'VD')

    def iii6(r):   # độ dài cung theo độ
        R = r.randint(5, 60)
        d = r.randint(10, 170)
        l = R * d * PI / 180
        ans, w = fit4(l)
        return short('Một đường tròn có bán kính \\(%d\\) m. Tính độ dài cung tròn có số đo \\(%s\\) (đơn vị mét, làm tròn kết quả đến %s).' % (R, deg(d), w or 'hàng phần trăm'), ans,
                     '\\(l=R\\alpha=%d\\cdot\\dfrac{%d\\pi}{180}\\approx %s\\) (m).' % (R, d, ans.replace(',', '{,}')), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def dec1(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ('%.2f' % float(x)).rstrip('0').rstrip('.').replace('.', '{,}')


# ---------------------------------------------------------------- số dạng a + b√2 + c√3 + d√6 (chính xác)
class Q:
    def __init__(self, d=None):
        self.d = {k: F(v) for k, v in (d or {}).items() if v}

    def __add__(s, o):
        o = o if isinstance(o, Q) else Q({1: o})
        k = set(s.d) | set(o.d)
        return Q({x: s.d.get(x, 0) + o.d.get(x, 0) for x in k})

    def __neg__(s):
        return Q({k: -v for k, v in s.d.items()})

    def __sub__(s, o):
        return s + (-(o if isinstance(o, Q) else Q({1: o})))

    def __mul__(s, o):
        o = o if isinstance(o, Q) else Q({1: o})
        res = Q()
        RED = {(1, 1): (1, 1), (1, 2): (1, 2), (1, 3): (1, 3), (1, 6): (1, 6), (2, 2): (2, 1), (3, 3): (3, 1), (6, 6): (6, 1),
               (2, 3): (1, 6), (2, 6): (2, 3), (3, 6): (3, 2)}
        for a, x in s.d.items():
            for b, y in o.d.items():
                c, k = RED[tuple(sorted((a, b)))]
                res = res + Q({k: x * y * c})
        return res

    def __float__(s):
        return float(sum(v * math.sqrt(k) for k, v in s.d.items()))

    def __eq__(s, o):
        return abs(float(s) - float(o if isinstance(o, Q) else Q({1: o}))) < 1e-12

    def __hash__(s):
        return hash(round(float(s), 9))

    def tex(s):
        if not s.d:
            return '0'
        den = 1
        for v in s.d.values():
            den = den * v.denominator // math.gcd(den, v.denominator)
        terms = []
        for k in (1, 2, 3, 6):
            if k in s.d:
                c = s.d[k] * den
                terms.append((int(c), k))
        g = 0
        for c, k in terms:
            g = math.gcd(g, abs(c))
        sgn = ''
        if all(c < 0 for c, _ in terms):
            sgn, terms = '-', [(-c, k) for c, k in terms]
        terms.sort(key=lambda t: t[0] < 0)          # số hạng dương đứng trước
        body = ''
        for i, (c, k) in enumerate(terms):
            rt = '' if k == 1 else '\\sqrt{%d}' % k
            a = abs(c)
            t = (str(a) if (a != 1 or k == 1) else '') + rt
            body += ('-' if c < 0 else ('+' if i else '')) + t
        if den == 1:
            return sgn + body
        if len(terms) == 1 and terms[0][1] != 1 and terms[0][0] == 1:
            return sgn + '\\dfrac{%s}{%d}' % (body, den)
        return sgn + '\\dfrac{%s}{%d}' % (body, den)


S2, S3, S6 = Q({2: 1}), Q({3: 1}), Q({6: 1})
H = F(1, 2)


def qsc(d):
    """(sin, cos) chính xác dạng Q cho góc bội của 15°"""
    d %= 360
    base = {0: (Q(), Q({1: 1})), 15: ((S6 - S2) * F(1, 4), (S6 + S2) * F(1, 4)), 30: (Q({1: H}), S3 * H), 45: (S2 * H, S2 * H),
            60: (S3 * H, Q({1: H})), 75: ((S6 + S2) * F(1, 4), (S6 - S2) * F(1, 4)), 90: (Q({1: 1}), Q())}
    q, rr = divmod(d, 90)
    if rr not in base:
        raise ValueError
    s, c = base[rr]
    for _ in range(q):
        s, c = c, -s
    return s, c


def qtan(d):
    s, c = qsc(d)
    T = {15: Q({1: 2, 3: -1}), 75: Q({1: 2, 3: 1}), 105: Q({1: -2, 3: -1}), 165: Q({1: -2, 3: 1}), 30: S3 * F(1, 3), 45: Q({1: 1}), 60: S3,
         120: -S3, 135: Q({1: -1}), 150: -S3 * F(1, 3), 0: Q(), 180: Q()}
    return T[d % 180]


def qt(x):
    return x.tex() if isinstance(x, Q) else num(x)


# =====================================================================
# Bài 2. Công thức lượng giác
# =====================================================================
FORM = {
    'cos(a+b)': ('\\cos(a+b)', '\\cos a\\cos b-\\sin a\\sin b', ['\\cos a\\cos b+\\sin a\\sin b', '\\sin a\\cos b+\\cos a\\sin b', '\\cos a\\sin b-\\sin a\\cos b']),
    'cos(a-b)': ('\\cos(a-b)', '\\cos a\\cos b+\\sin a\\sin b', ['\\cos a\\cos b-\\sin a\\sin b', '\\sin a\\cos b-\\cos a\\sin b', '\\cos a\\sin b+\\sin a\\cos b']),
    'sin(a+b)': ('\\sin(a+b)', '\\sin a\\cos b+\\cos a\\sin b', ['\\sin a\\cos b-\\cos a\\sin b', '\\cos a\\cos b-\\sin a\\sin b', '\\sin a\\sin b+\\cos a\\cos b']),
    'sin(a-b)': ('\\sin(a-b)', '\\sin a\\cos b-\\cos a\\sin b', ['\\sin a\\cos b+\\cos a\\sin b', '\\cos a\\sin b-\\sin a\\cos b', '\\cos a\\cos b+\\sin a\\sin b']),
    'tan(a+b)': ('\\tan(a+b)', '\\dfrac{\\tan a+\\tan b}{1-\\tan a\\tan b}', ['\\dfrac{\\tan a+\\tan b}{1+\\tan a\\tan b}', '\\dfrac{\\tan a-\\tan b}{1+\\tan a\\tan b}', '\\tan a+\\tan b']),
    'tan(a-b)': ('\\tan(a-b)', '\\dfrac{\\tan a-\\tan b}{1+\\tan a\\tan b}', ['\\dfrac{\\tan a-\\tan b}{1-\\tan a\\tan b}', '\\dfrac{\\tan a+\\tan b}{1-\\tan a\\tan b}', '\\tan a-\\tan b']),
}
DBL = {
    'sin2a': ('\\sin 2a', '2\\sin a\\cos a', ['\\sin a\\cos a', '2\\sin a', '\\cos^2a-\\sin^2a']),
    'cos2a': ('\\cos 2a', pick, None),
    'tan2a': ('\\tan 2a', '\\dfrac{2\\tan a}{1-\\tan^2a}', ['\\dfrac{2\\tan a}{1+\\tan^2a}', '2\\tan a', '\\dfrac{\\tan a}{1-\\tan^2a}']),
    'cos2': ('\\cos^2a', '\\dfrac{1+\\cos 2a}{2}', ['\\dfrac{1-\\cos 2a}{2}', '\\dfrac{1+\\cos a}{2}', '1+\\cos 2a']),
    'sin2': ('\\sin^2a', '\\dfrac{1-\\cos 2a}{2}', ['\\dfrac{1+\\cos 2a}{2}', '\\dfrac{1-\\cos a}{2}', '1-\\cos 2a']),
}
P2S = [('\\cos a\\cos b', '\\dfrac12\\left[\\cos(a-b)+\\cos(a+b)\\right]', ['\\dfrac12\\left[\\cos(a-b)-\\cos(a+b)\\right]', '\\dfrac12\\left[\\sin(a+b)+\\sin(a-b)\\right]', '\\cos(a-b)+\\cos(a+b)']),
       ('\\sin a\\sin b', '\\dfrac12\\left[\\cos(a-b)-\\cos(a+b)\\right]', ['\\dfrac12\\left[\\cos(a+b)-\\cos(a-b)\\right]', '\\dfrac12\\left[\\cos(a-b)+\\cos(a+b)\\right]', '\\dfrac12\\left[\\sin(a-b)-\\sin(a+b)\\right]']),
       ('\\sin a\\cos b', '\\dfrac12\\left[\\sin(a+b)+\\sin(a-b)\\right]', ['\\dfrac12\\left[\\sin(a+b)-\\sin(a-b)\\right]', '\\dfrac12\\left[\\cos(a+b)+\\cos(a-b)\\right]', '\\sin(a+b)+\\sin(a-b)'])]
S2P = [('\\cos a+\\cos b', '2\\cos\\dfrac{a+b}{2}\\cos\\dfrac{a-b}{2}', ['2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', '-2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', '2\\cos\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}']),
       ('\\cos a-\\cos b', '-2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', ['2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', '2\\cos\\dfrac{a+b}{2}\\cos\\dfrac{a-b}{2}', '-2\\cos\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}']),
       ('\\sin a+\\sin b', '2\\sin\\dfrac{a+b}{2}\\cos\\dfrac{a-b}{2}', ['2\\cos\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', '2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', '2\\cos\\dfrac{a+b}{2}\\cos\\dfrac{a-b}{2}']),
       ('\\sin a-\\sin b', '2\\cos\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', ['2\\sin\\dfrac{a+b}{2}\\cos\\dfrac{a-b}{2}', '-2\\cos\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}', '2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}'])]
COS2 = ['\\cos^2a-\\sin^2a', '2\\cos^2a-1', '1-2\\sin^2a']
COS2W = ['2\\sin^2a-1', '\\sin^2a-\\cos^2a', '1-2\\cos^2a', '2\\sin a\\cos a', '\\cos^2a+\\sin^2a']


@lesson('g11-trigf-03')
def _b2():
    def form_q(r, key):
        lhs, rhs, wr = FORM[key]
        return mcq(r, 'Với mọi \\(a, b\\) (để biểu thức có nghĩa), \\(%s\\) bằng' % lhs, m(rhs), [m(x) for x in wr], 'Công thức cộng: \\(%s=%s\\).' % (lhs, rhs), 'NB')

    def i1(r):
        return form_q(r, pick(r, ['cos(a+b)', 'cos(a-b)']))

    def i2(r):
        return form_q(r, pick(r, ['sin(a+b)', 'sin(a-b)', 'tan(a+b)', 'tan(a-b)']))

    def i3(r):     # nhân đôi, hạ bậc
        k = pick(r, ['sin2a', 'cos2a', 'tan2a', 'cos2', 'sin2'])
        if k == 'cos2a':
            if TF(r):
                return mcq(r, 'Với mọi \\(a\\), đẳng thức nào sau đây sai?', m('\\cos 2a=' + pick(r, COS2W)), [m('\\cos 2a=' + x) for x in COS2],
                           '\\(\\cos 2a=\\cos^2a-\\sin^2a=2\\cos^2a-1=1-2\\sin^2a\\).', 'NB')
            return mcq(r, 'Với mọi \\(a\\), \\(\\cos 2a\\) bằng', m(pick(r, COS2)), [m(x) for x in r.sample(COS2W, 3)], 'Công thức nhân đôi.', 'NB')
        lhs, rhs, wr = DBL[k]
        return mcq(r, 'Với mọi \\(a\\) (để biểu thức có nghĩa), \\(%s\\) bằng' % lhs, m(rhs), [m(x) for x in wr], '\\(%s=%s\\).' % (lhs, rhs), 'NB')

    def i4(r):     # tích → tổng
        lhs, rhs, wr = pick(r, P2S)
        return mcq(r, 'Với mọi \\(a, b\\), \\(%s\\) bằng' % lhs, m(rhs), [m(x) for x in wr], 'Công thức biến đổi tích thành tổng.', 'NB')

    def i5(r):     # tổng → tích
        lhs, rhs, wr = pick(r, S2P)
        return mcq(r, 'Với mọi \\(a, b\\), \\(%s\\) bằng' % lhs, m(rhs), [m(x) for x in wr], 'Công thức biến đổi tổng thành tích.', 'NB')

    def i6(r):     # giá trị góc 15°, 75°, 105°...
        d = pick(r, [15, 75, 105, 165, 195, 255, 285])
        f = pick(r, ['sin', 'cos'])
        s, c = qsc(d)
        right = s if f == 'sin' else c
        pool = [(S6 - S2) * F(1, 4), (S6 + S2) * F(1, 4), (S2 - S6) * F(1, 4), -(S6 + S2) * F(1, 4), S3 * H, S2 * H]
        wr = [x for x in pool if not x == right]
        return mcq(r, 'Giá trị của \\(\\%s %s\\) bằng' % (f, deg(d)), m(right.tex()), [m(x.tex()) for x in r.sample(wr, 3)],
                   'Viết \\(%s\\) thành tổng/hiệu các góc đặc biệt rồi dùng công thức cộng: \\(\\%s %s=%s\\).' % (deg(d), f, deg(d), right.tex()), 'NB')

    def i7(r):     # thu gọn bằng công thức cộng
        tot = pick(r, [30, 45, 60, 90, 120, 135, 150])
        a = r.randint(5, tot - 5)
        b = tot - a
        kind = pick(r, ['sin+', 'cos+', 'sin-', 'cos-'])
        if kind == 'sin+':
            e, v = '\\sin %s\\cos %s+\\cos %s\\sin %s' % (deg(a), deg(b), deg(a), deg(b)), qsc(tot)[0]
        elif kind == 'cos+':
            e, v = '\\cos %s\\cos %s-\\sin %s\\sin %s' % (deg(a), deg(b), deg(a), deg(b)), qsc(tot)[1]
        else:
            A = a + tot
            e = ('\\sin %s\\cos %s-\\cos %s\\sin %s' if kind == 'sin-' else '\\cos %s\\cos %s+\\sin %s\\sin %s') % (deg(A), deg(a), deg(A), deg(a))
            v = qsc(tot)[0] if kind == 'sin-' else qsc(tot)[1]
        wr = [x for x in [Q({1: H}), S2 * H, S3 * H, Q({1: 1}), Q(), -S3 * H, Q({1: -H})] if not x == v]
        return mcq(r, 'Giá trị của biểu thức \\(%s\\) bằng' % e, m(v.tex()), [m(x.tex()) for x in r.sample(wr, 3)],
                   'Áp dụng công thức cộng, biểu thức bằng giá trị lượng giác của góc \\(%s\\): \\(%s\\).' % (deg(tot), v.tex()), 'NB')

    def i8(r):     # nhân đôi với góc đặc biệt
        x = pick(r, [15, F(45, 2), 75, F(15, 2) * 9])
        kind = pick(r, ['sc', 'c2', 'cs2'])
        s, c = qsc(int(2 * x)) if (2 * x) % 15 == 0 else (None, None)
        if s is None:
            raise ValueError
        if kind == 'sc':
            e, v = '\\sin %s\\cos %s' % (deg(x), deg(x)), s * H
        elif kind == 'c2':
            e, v = '\\cos^2%s-\\sin^2%s' % (deg(x), deg(x)), c
        else:
            e, v = '2\\cos^2%s-1' % deg(x), c
        wr = [y for y in [Q({1: F(1, 4)}), S2 * F(1, 4), S3 * F(1, 4), Q({1: H}), S2 * H, S3 * H, -S3 * H, Q({1: -H})] if not y == v]
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % e, m(v.tex()), [m(y.tex()) for y in r.sample(wr, 3)],
                   'Dùng công thức nhân đôi đưa về góc \\(%s\\): kết quả \\(%s\\).' % (deg(2 * x), v.tex()), 'NB')

    def i9(r):     # TH: sin2α
        s, c, quad, rngt = qinfo(r)
        give = pick(r, ['sin', 'cos'])
        v = 2 * s * c
        return mcq(r, 'Cho \\(\\%s\\alpha=%s\\) với \\(%s\\). Giá trị của \\(\\sin 2\\alpha\\) là' % (give, num(s if give == 'sin' else c), rngt), m(num(v)),
                   [m(num(x)) for x in (-v, s * c, c * c - s * s, 2 * s)], '\\(\\sin 2\\alpha=2\\sin\\alpha\\cos\\alpha=2\\cdot(%s)\\cdot(%s)=%s\\).' % (num(s), num(c), num(v)), 'TH')

    def i10(r):    # TH: cos 2α
        p, q, h = pick(r, TRIP)
        g = F(p, h) * pick(r, [1, -1])
        give = pick(r, ['sin', 'cos'])
        v = 1 - 2 * g * g if give == 'sin' else 2 * g * g - 1
        return mcq(r, 'Cho \\(\\%s\\alpha=%s\\). Giá trị của \\(\\cos 2\\alpha\\) là' % (give, num(g)), m(num(v)),
                   [m(num(x)) for x in (-v, 1 - g * g, 2 * g, 1 + 2 * g * g)], '\\(\\cos 2\\alpha=%s=%s\\).' % ('1-2\\sin^2\\alpha' if give == 'sin' else '2\\cos^2\\alpha-1', num(v)), 'TH')

    def i11(r):    # TH: tan(a+b)
        u, v = F(nz(r, -5, 5), pick(r, [1, 2, 3])), F(nz(r, -5, 5), pick(r, [1, 2, 3]))
        if u * v == 1 or u * v == -1 or u == v:
            raise ValueError
        sgn = pick(r, ['+', '-'])
        val_ = (u + v) / (1 - u * v) if sgn == '+' else (u - v) / (1 + u * v)
        wr = [(u + v) / (1 + u * v), (u - v) / (1 - u * v), u + v if sgn == '+' else u - v, -val_]
        return mcq(r, 'Cho \\(\\tan a=%s\\) và \\(\\tan b=%s\\). Giá trị của \\(\\tan(a%sb)\\) là' % (num(u), num(v), sgn), m(num(val_)), [m(num(x)) for x in wr],
                   'Công thức cộng: \\(\\tan(a%sb)=\\dfrac{\\tan a%s\\tan b}{1%s\\tan a\\tan b}=%s\\).' % (sgn, sgn, '-' if sgn == '+' else '+', num(val_)), 'TH')

    def i12(r):    # TH: cos(a+b) với a, b nhọn
        (p1, q1, h1), (p2, q2, h2) = r.sample(TRIP, 2)
        sa, ca = F(p1, h1), F(q1, h1)
        sb, cb = F(q2, h2), F(p2, h2)
        kind = pick(r, ['cos', 'sin'])
        v = ca * cb - sa * sb if kind == 'cos' else sa * cb + ca * sb
        wr = [ca * cb + sa * sb, sa * cb - ca * sb, -v, sa * sb]
        return mcq(r, 'Cho hai góc nhọn \\(a, b\\) với \\(\\sin a=%s\\) và \\(\\cos b=%s\\). Giá trị của \\(\\%s(a+b)\\) là' % (num(sa), num(cb), kind), m(num(v)),
                   [m(num(x)) for x in wr], '\\(\\cos a=%s\\), \\(\\sin b=%s\\); áp dụng công thức cộng được \\(%s\\).' % (num(ca), num(sb), num(v)), 'TH')

    def ii1(r):
        p, q, h = pick(r, TRIP)
        s, c = F(p, h), F(-q, h)
        t = s / c
        S, C = 2 * s * c, c * c - s * s
        T4 = (t + 1) / (1 - t)
        a = tv(r, S, -S)
        b = tv(r, C, s * s - c * c) if s * s != c * c else (C + 1, False)
        d = tv(r, T4, (t - 1) / (1 + t))
        return tf('Cho \\(\\sin\\alpha=%s\\) với \\(\\dfrac{\\pi}{2}\\lt\\alpha\\lt\\pi\\).' % num(s),
                  [('\\(\\cos\\alpha=%s\\).' % num(c), True, 'NB'), ('\\(\\sin 2\\alpha=%s\\).' % num(a[0]), a[1], 'NB'),
                   ('\\(\\cos 2\\alpha=%s\\).' % num(b[0]), b[1], 'TH'), ('\\(\\tan\\left(\\alpha+\\dfrac{\\pi}{4}\\right)=%s\\).' % num(d[0]), d[1], 'VD')],
                  '\\(\\cos\\alpha=%s\\), \\(\\sin 2\\alpha=%s\\), \\(\\cos 2\\alpha=%s\\), \\(\\tan\\alpha=%s\\), \\(\\tan\\left(\\alpha+\\dfrac{\\pi}{4}\\right)=\\dfrac{\\tan\\alpha+1}{1-\\tan\\alpha}=%s\\).' % (num(c), num(S), num(C), num(t), num(T4)))

    def ii2(r):
        GOOD = [(F(1, 2), F(1, 3)), (F(1, 4), F(3, 5)), (F(2, 3), F(1, 5)), (F(1, 7), F(3, 4)), (F(1, 6), F(5, 7)), (F(1, 8), F(7, 9))]
        BAD = [(F(1, 2), F(1, 4)), (F(1, 3), F(1, 5)), (F(2, 5), F(1, 3)), (F(1, 2), F(2, 3)), (F(3, 4), F(1, 5))]
        same = TF(r)
        u, v = pick(r, GOOD if same else BAD)
        if TF(r):
            u, v = v, u
        tp, tm = (u + v) / (1 - u * v), (u - v) / (1 + u * v)
        t2 = 2 * u / (1 - u * u)
        A = tv(r, tp, (u + v) / (1 + u * v))
        B = tv(r, tm, -tm)
        C = tv(r, t2, 2 * u)
        return tf('Cho hai góc nhọn \\(a, b\\) thỏa mãn \\(\\tan a=%s\\), \\(\\tan b=%s\\).' % (num(u), num(v)),
                  [('\\(\\tan(a+b)=%s\\).' % num(A[0]), A[1], 'NB'), ('\\(\\tan(a-b)=%s\\).' % num(B[0]), B[1], 'NB'),
                   ('\\(\\tan 2a=%s\\).' % num(C[0]), C[1], 'TH'), ('\\(a+b=\\dfrac{\\pi}{4}\\).', same, 'VD')],
                  '\\(\\tan(a+b)=%s\\), \\(\\tan(a-b)=%s\\), \\(\\tan 2a=%s\\). Vì \\(0\\lt a+b\\lt\\pi\\) nên \\(a+b=\\dfrac{\\pi}{4}\\Leftrightarrow\\tan(a+b)=1\\).' % (num(tp), num(tm), num(t2)))

    def ii3(r):    # tích ↔ tổng với số
        a, b = pick(r, [(75, 15), (105, 15), (75, 45), (105, 45), (165, 15), (165, 45), (135, 15), (105, 75)])
        sa, ca = qsc(a)
        sb, cb = qsc(b)
        items, sols = [], []
        cands = [('\\cos %s\\cos %s' % (deg(a), deg(b)), ca * cb), ('\\sin %s\\sin %s' % (deg(a), deg(b)), sa * sb),
                 ('\\sin %s\\cos %s' % (deg(a), deg(b)), sa * cb), ('\\cos %s+\\cos %s' % (deg(a), deg(b)), ca + cb),
                 ('\\sin %s+\\sin %s' % (deg(a), deg(b)), sa + sb), ('\\cos %s-\\cos %s' % (deg(a), deg(b)), ca - cb)]
        r.shuffle(cands)
        lv = ['NB', 'NB', 'TH', 'VD']
        for j, (e, v) in enumerate(cands[:4]):
            ok = TF(r)
            shown = v if ok else (-v if not v == Q() else Q({1: H}))
            items.append(('\\(%s=%s\\).' % (e, shown.tex()), ok, lv[j]))
            sols.append('\\(%s=%s\\)' % (e, v.tex()))
        return tf('Xét tính đúng/sai của các đẳng thức sau.', items, 'Dùng công thức biến đổi tích thành tổng, tổng thành tích: ' + '; '.join(sols) + '.')

    def ii4(r):    # sinα + cosα = m
        mm = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(1, 5), F(7, 5), F(4, 3), F(6, 5), F(1, 4), F(5, 4)])
        P = (mm * mm - 1) / 2
        S = mm * mm - 1
        D = 2 - mm * mm
        Q4 = 1 - 2 * P * P
        A = tv(r, P, mm * mm - 1)
        B = tv(r, S, 1 - mm * mm)
        C = tv(r, D, 1 - mm * mm) if 1 - mm * mm != D else (D + 1, False)
        E = tv(r, Q4, 1 - P * P)
        return tf('Cho góc \\(\\alpha\\) thỏa mãn \\(\\sin\\alpha+\\cos\\alpha=%s\\).' % num(mm),
                  [('\\(\\sin\\alpha\\cos\\alpha=%s\\).' % num(A[0]), A[1], 'NB'), ('\\(\\sin 2\\alpha=%s\\).' % num(B[0]), B[1], 'NB'),
                   ('\\((\\sin\\alpha-\\cos\\alpha)^2=%s\\).' % num(C[0]), C[1], 'TH'), ('\\(\\sin^4\\alpha+\\cos^4\\alpha=%s\\).' % num(E[0]), E[1], 'VD')],
                  'Bình phương: \\(1+2\\sin\\alpha\\cos\\alpha=%s\\) nên \\(\\sin\\alpha\\cos\\alpha=%s\\), \\(\\sin 2\\alpha=%s\\); \\((\\sin\\alpha-\\cos\\alpha)^2=1-\\sin 2\\alpha=%s\\); \\(\\sin^4\\alpha+\\cos^4\\alpha=1-2\\sin^2\\alpha\\cos^2\\alpha=%s\\).'
                  % (num(mm * mm), num(P), num(S), num(D), num(Q4)))

    def ans_of(v, rt=None):
        a, w = fit4(float(v))
        ex = abs(float(v) - float(a.replace(',', '.'))) < 1e-9
        return a, ('' if ex else ' (làm tròn kết quả đến %s)' % w)

    def iii1(r):
        p, q, h = pick(r, TRIP)
        g = F(p, h)
        v = 1 - 2 * g * g
        a, rt = ans_of(v)
        return short('Cho \\(\\sin\\alpha=%s\\). Tính \\(\\cos 2\\alpha\\)%s.' % (num(g * pick(r, [1, -1])), rt), a, '\\(\\cos 2\\alpha=1-2\\sin^2\\alpha=%s\\).' % num(v), 'TH')

    def iii2(r):
        s, c, quad, rngt = qinfo(r)
        v = 2 * s * c
        a, rt = ans_of(v)
        return short('Cho \\(\\cos\\alpha=%s\\) với \\(%s\\). Tính \\(\\sin 2\\alpha\\)%s.' % (num(c), rngt, rt), a, '\\(\\sin\\alpha=%s\\), \\(\\sin 2\\alpha=2\\sin\\alpha\\cos\\alpha=%s\\).' % (num(s), num(v)), 'TH')

    def iii3(r):
        u, v = F(nz(r, -6, 6), pick(r, [1, 2, 3])), F(nz(r, -6, 6), pick(r, [1, 2, 3]))
        if u * v == 1:
            raise ValueError
        t = (u + v) / (1 - u * v)
        a, rt = ans_of(t)
        return short('Cho \\(\\tan a=%s\\), \\(\\tan b=%s\\). Tính \\(\\tan(a+b)\\)%s.' % (num(u), num(v), rt), a, '\\(\\tan(a+b)=\\dfrac{%s+%s}{1-%s\\cdot%s}=%s\\).' % (num(u), num(v), num(u), num(v), num(t)), 'TH')

    def iii4(r):
        a, b = pick(r, [(75, 15), (105, 15), (75, 45), (105, 45), (165, 15), (165, 45), (135, 15)])
        k = pick(r, [2, 4, 8])
        sa, ca = qsc(a)
        sb, cb = qsc(b)
        e, v = pick(r, [('\\cos %s\\cos %s' % (deg(a), deg(b)), ca * cb), ('\\sin %s\\sin %s' % (deg(a), deg(b)), sa * sb), ('\\sin %s\\cos %s' % (deg(a), deg(b)), sa * cb)])
        val_ = float(v) * k
        ans, rt = ans_of(val_)
        return short('Tính giá trị của biểu thức \\(A=%d%s\\)%s.' % (k, e, rt), ans, 'Biến đổi tích thành tổng: \\(A=%d\\cdot %s\\approx %s\\).' % (k, v.tex(), ans.replace(',', '{,}')), 'TH')

    def iii5(r):   # P = sin2α + cos2α theo tan
        t = F(nz(r, -5, 5), pick(r, [1, 1, 2, 3]))
        k1, k2 = nz(r, -3, 3), nz(r, -3, 3)
        P = (k1 * 2 * t + k2 * (1 - t * t)) / (1 + t * t)
        a, rt = ans_of(P)
        return short('Cho \\(\\tan\\alpha=%s\\). Tính \\(P=%s\\)%s.' % (num(t), lincomb(k1, '\\sin 2\\alpha', k2, '\\cos 2\\alpha'), rt), a,
                     '\\(\\sin 2\\alpha=\\dfrac{2\\tan\\alpha}{1+\\tan^2\\alpha}=%s\\), \\(\\cos 2\\alpha=\\dfrac{1-\\tan^2\\alpha}{1+\\tan^2\\alpha}=%s\\); \\(P=%s\\).' % (num(2 * t / (1 + t * t)), num((1 - t * t) / (1 + t * t)), num(P)), 'VD')

    def iii6(r):
        mm = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(1, 5), F(7, 5), F(4, 3), F(6, 5), F(1, 4), F(5, 4), F(3, 4), F(2, 5)])
        kind = pick(r, ['tc', 's3'])
        sc_ = (mm * mm - 1) / 2
        if kind == 'tc':
            v = 1 / sc_
            e = '\\tan\\alpha+\\cot\\alpha'
            sol = '\\(\\tan\\alpha+\\cot\\alpha=\\dfrac{1}{\\sin\\alpha\\cos\\alpha}=%s\\).' % num(v)
        else:
            v = mm * (1 - sc_)
            e = '\\sin^3\\alpha+\\cos^3\\alpha'
            sol = '\\(\\sin^3\\alpha+\\cos^3\\alpha=(\\sin\\alpha+\\cos\\alpha)(1-\\sin\\alpha\\cos\\alpha)=%s\\).' % num(v)
        a, rt = ans_of(v)
        return short('Cho góc \\(\\alpha\\) thỏa mãn \\(\\sin\\alpha+\\cos\\alpha=%s\\). Tính \\(%s\\)%s.' % (num(mm), e, rt), a,
                     'Bình phương hai vế được \\(\\sin\\alpha\\cos\\alpha=%s\\). ' % num(sc_) + sol, 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 3. Hàm số lượng giác
# =====================================================================
def kpi(base, step, var='k'):
    """base + k·step (π), base, step là F hệ số của π"""
    b = rad(base) if base else ''
    st = F(step)
    if st == 1:
        s = '%s\\pi' % var
    elif st.denominator == 1:
        s = '%s%d\\pi' % (var, st.numerator) if False else '%d%s\\pi' % (st.numerator, var) if st.numerator != 2 else '%s2\\pi' % var
    else:
        s = '\\dfrac{%s%s\\pi}{%d}' % ('' if st.numerator == 1 else st.numerator, var, st.denominator)
    if not base:
        return s
    return '%s+%s' % (b, s)


DOMAINS = {'tan': ('\\tan x', F(1, 2), 1), 'cot': ('\\cot x', 0, 1), '1/sin': ('\\dfrac{1}{\\sin x}', 0, 1), '1/cos': ('\\dfrac{1}{\\cos x}', F(1, 2), 1)}


def dset(base, step):
    return '\\mathbb R\\setminus\\left\\{%s\\mid k\\in\\mathbb Z\\right\\}' % kpi(base, step)


EVEN = ['\\cos x', '\\cos 2x', '|\\sin x|', '\\sin^2x', 'x\\sin x', '\\cos x+x^2']
ODD = ['\\sin x', '\\tan x', '\\cot x', 'x\\cos x', '\\sin 2x', '\\sin x+\\tan x']


@lesson('g11-trigf-02')
def _b3():
    def i1(r):
        k = pick(r, list(DOMAINS))
        f, b, s = DOMAINS[k]
        right = dset(b, s)
        wr = [dset(F(1, 2), 1), dset(0, 1), dset(F(1, 2), 2), dset(0, 2), '\\mathbb R']
        return mcq(r, 'Tập xác định của hàm số \\(y=%s\\) là' % f, m(right), [m(x) for x in wr if x != right], 'Hàm số xác định khi \\(%s\\ne 0\\), tức là \\(x\\ne %s\\).' % ('\\cos x' if b else '\\sin x', kpi(b, s)), 'NB')

    def i2(r):
        if TF(r):
            return mcq(r, 'Hàm số nào sau đây là hàm số chẵn?', m('y=' + pick(r, EVEN)), [m('y=' + x) for x in r.sample(ODD, 3)], 'Hàm số chẵn thỏa mãn \\(f(-x)=f(x)\\) với mọi \\(x\\) thuộc tập xác định (đối xứng).', 'NB')
        return mcq(r, 'Hàm số nào sau đây là hàm số lẻ?', m('y=' + pick(r, ODD)), [m('y=' + x) for x in r.sample(EVEN, 3)], 'Hàm số lẻ thỏa mãn \\(f(-x)=-f(x)\\) với mọi \\(x\\) thuộc tập xác định (đối xứng).', 'NB')

    def i3(r):     # chu kì
        f = pick(r, ['sin', 'cos', 'tan'])
        a = pick(r, [2, 3, 4, 5, 6, F(1, 2), F(1, 3), F(2, 3)])
        b = pick(r, ['', '+\\dfrac{\\pi}{3}', '-\\dfrac{\\pi}{4}', '+1'])
        T = (F(1) if f == 'tan' else F(2)) / a
        ax = ('%dx' % a) if F(a).denominator == 1 else '\\dfrac{%sx}{%d}' % ('' if F(a).numerator == 1 else F(a).numerator, F(a).denominator)
        wr = [T * 2, T / 2, F(2) * a if f != 'tan' else F(a), F(1) / a if f != 'tan' else 2 / F(a)]
        return mcq(r, 'Chu kì tuần hoàn của hàm số \\(y=\\%s\\left(%s%s\\right)\\) là' % (f, ax, b), m(rad(T)), [m(rad(x)) for x in wr if x != T],
                   'Hàm số \\(y=\\%s(ax+b)\\) có chu kì \\(\\dfrac{%s}{|a|}=%s\\).' % (f, '\\pi' if f == 'tan' else '2\\pi', rad(T)), 'NB')

    def i4(r):     # tập giá trị
        a, b = r.randint(-5, 5), nz(r, -5, 5)
        f = pick(r, ['sin', 'cos'])
        lo, hi = a - abs(b), a + abs(b)
        e = ('%d' % a if a else '') + ('+' if b > 0 and a else '-' if b < 0 else '') + ('' if abs(b) == 1 else str(abs(b))) + '\\%s x' % f
        return mcq(r, 'Tập giá trị của hàm số \\(y=%s\\) là' % e, m('[%d;%d]' % (lo, hi)), [m(x) for x in ('[%d;%d]' % (a - 1, a + 1), '[%d;%d]' % (-abs(b), abs(b)), '(%d;%d)' % (lo, hi), '\\mathbb R', '[%d;%d]' % (lo - a, hi + a)) if x != '[%d;%d]' % (lo, hi)],
                   '\\(-1\\le\\%s x\\le 1\\) nên \\(%d\\le y\\le %d\\).' % (f, lo, hi), 'NB')

    def i5(r):     # GTLN/GTNN
        a, b = r.randint(-6, 6), nz(r, -6, 6)
        f = pick(r, ['sin', 'cos'])
        mx = TF(r)
        v = a + abs(b) if mx else a - abs(b)
        e = ('%d' % a if a else '') + ('+' if b > 0 and a else '-' if b < 0 else '') + ('' if abs(b) == 1 else str(abs(b))) + '\\%s x' % f
        return mcq(r, 'Giá trị %s của hàm số \\(y=%s\\) là' % ('lớn nhất' if mx else 'nhỏ nhất', e), m(str(v)), [m(str(x)) for x in (a - abs(b) if mx else a + abs(b), a + b + 1, abs(b), a, -v)],
                   '\\(-1\\le\\%s x\\le 1\\) nên \\(%d\\le y\\le %d\\).' % (f, a - abs(b), a + abs(b)), 'NB')

    def i6(r):     # khoảng đồng biến / nghịch biến
        f = pick(r, ['sin', 'cos', 'tan'])
        k = pick(r, [0, 1, -1, 2])
        if f == 'sin':
            good, bad = (F(-1, 2) + 2 * k, F(1, 2) + 2 * k), [(F(1, 2) + 2 * k, F(3, 2) + 2 * k), (2 * k, F(1) + 2 * k), (F(-1) + 2 * k, F(2 * k))]
        elif f == 'cos':
            good, bad = (F(-1) + 2 * k, F(2 * k)), [(F(2 * k), F(1) + 2 * k), (F(-1, 2) + 2 * k, F(1, 2) + 2 * k), (F(1, 2) + 2 * k, F(3, 2) + 2 * k)]
        else:
            good, bad = (F(-1, 2) + k, F(1, 2) + k), [(F(k), F(1) + k + F(1, 2)), (F(-1) + k, F(1) + k), (F(k), F(2) + k)]
        iv = lambda p: '\\left(%s;%s\\right)' % (rad(p[0]), rad(p[1]))
        return mcq(r, 'Hàm số \\(y=\\%s x\\) đồng biến trên khoảng nào sau đây?' % f, m(iv(good)), [m(iv(b)) for b in bad],
                   'Hàm số \\(y=\\%s x\\) đồng biến trên mỗi khoảng %s.' % (f, {'sin': '\\(\\left(-\\dfrac{\\pi}{2}+k2\\pi;\\dfrac{\\pi}{2}+k2\\pi\\right)\\)', 'cos': '\\((-\\pi+k2\\pi;k2\\pi)\\)', 'tan': '\\(\\left(-\\dfrac{\\pi}{2}+k\\pi;\\dfrac{\\pi}{2}+k\\pi\\right)\\)'}[f]), 'NB')

    def i7(r):     # giá trị tại một điểm
        f = pick(r, ['sin', 'cos'])
        a, c = nz(r, -4, 4), r.randint(-3, 3)
        x0 = pick(r, [30, 45, 60, 90, 120, 135, 150, 180, 270])
        b = pick(r, [1, 2])
        if (b * x0) % 15:
            raise ValueError
        s, co = qsc(b * x0)
        v = (s if f == 'sin' else co) * a + c
        bx = 'x' if b == 1 else '2x'
        e = '%s\\%s %s%s' % ('' if a == 1 else '-' if a == -1 else str(a), f, bx, ('%+d' % c) if c else '')
        wr = [y for y in [v + 1, v - 1, -v, (co if f == 'sin' else s) * a + c] if not y == v]
        return mcq(r, 'Cho hàm số \\(y=%s\\). Giá trị của hàm số tại \\(x=%s\\) bằng' % (e, rad(F(x0, 180))), m(qt(v)), [m(qt(y)) for y in wr],
                   '\\(y\\left(%s\\right)=%s\\).' % (rad(F(x0, 180)), qt(v)), 'NB')

    def i8(r):     # hàm có chu kì π
        P1 = ['\\tan x', '\\cot x', '\\sin 2x', '\\cos 2x', '\\tan(x+1)']
        P2 = ['\\sin x', '\\cos x', '\\sin\\dfrac{x}{2}', '\\cos(x+1)', '\\sin x+1']
        if TF(r):
            return mcq(r, 'Hàm số nào sau đây tuần hoàn với chu kì \\(\\pi\\)?', m('y=' + pick(r, P1)), [m('y=' + x) for x in r.sample(P2, 3)], '\\(y=\\tan x\\), \\(y=\\cot x\\) có chu kì \\(\\pi\\); \\(y=\\sin(2x)\\), \\(y=\\cos(2x)\\) có chu kì \\(\\dfrac{2\\pi}{2}=\\pi\\).', 'NB')
        return mcq(r, 'Hàm số nào sau đây tuần hoàn với chu kì \\(2\\pi\\)?', m('y=' + pick(r, P2[:2] + P2[3:])), [m('y=' + x) for x in r.sample(P1, 3)], '\\(y=\\sin x\\), \\(y=\\cos x\\) có chu kì \\(2\\pi\\).', 'NB')

    def i9(r):     # TXĐ y = tan(ax+b)
        a = pick(r, [1, 2, 3])
        b = pick(r, [F(1, 3), F(-1, 3), F(1, 4), F(-1, 4), F(1, 6), F(-1, 6)])
        base = (F(1, 2) - b) / a
        st = F(1, a)
        right = dset(base, st)
        wr = [dset(F(1, 2) / a, st), dset(base, 2 * st), dset((F(1, 2) + b) / a, st), dset(-b / a, st)]
        return mcq(r, 'Tập xác định của hàm số \\(y=\\tan\\left(%sx%s\\right)\\) là' % ('' if a == 1 else a, ('+' + rad(b)) if b > 0 else rad(b)), m(right), [m(x) for x in wr if x != right],
                   'Điều kiện \\(%sx%s\\ne\\dfrac{\\pi}{2}+k\\pi\\Leftrightarrow x\\ne %s\\).' % ('' if a == 1 else a, ('+' + rad(b)) if b > 0 else rad(b), kpi(base, st)), 'TH')

    def i10(r):    # TXĐ phân thức
        den, b, s = pick(r, [('\\sin x-1', F(1, 2), 2), ('\\sin x+1', F(-1, 2), 2), ('\\cos x-1', 0, 2), ('\\cos x+1', F(1), 2), ('\\sin 2x', 0, F(1, 2)), ('\\cos 2x', F(1, 4), F(1, 2))])
        c = nz(r, -5, 5)
        num_ = pick(r, ['%d' % c, '\\cos x', '%d\\sin x+1' % c])
        right = dset(b, s)
        wr = [dset(F(1, 2), 1), dset(0, 1), dset(F(1, 2), 2), dset(0, 2), dset(F(1), 2), dset(F(1, 4), F(1, 2)), dset(0, F(1, 2))]
        return mcq(r, 'Tập xác định của hàm số \\(y=\\dfrac{%s}{%s}\\) là' % (num_, den), m(right), [m(x) for x in r.sample([w for w in wr if w != right], 3)],
                   'Điều kiện \\(%s\\ne 0\\Leftrightarrow x\\ne %s\\).' % (den, kpi(b, s)), 'TH')

    def i11(r):    # tập giá trị dạng sin², sin cos
        kind = pick(r, ['s2', 'sc', 'c2'])
        a, c = nz(r, -6, 6), r.randint(-5, 5)
        if kind == 'sc':
            a = 2 * a
            lo, hi = sorted((c - F(abs(a), 2), c + F(abs(a), 2)))
            e = '%s\\sin x\\cos x%s' % (a, ('%+d' % c) if c else '')
            sol = '\\(y=%s\\sin 2x%s\\), \\(-1\\le\\sin 2x\\le 1\\).' % (num(F(a, 2)), ('%+d' % c) if c else '')
        else:
            lo, hi = sorted((F(c), F(c + a)))
            e = '%s\\%s^2x%s' % ('' if a == 1 else '-' if a == -1 else a, 'sin' if kind == 's2' else 'cos', ('%+d' % c) if c else '')
            sol = '\\(0\\le\\%s^2x\\le 1\\).' % ('sin' if kind == 's2' else 'cos')
        right = '[%s;%s]' % (num(lo), num(hi))
        wr = ['[%s;%s]' % (num(lo - abs(a)), num(hi)), '[%s;%s]' % (num(-abs(a) + c), num(abs(a) + c)), '[%s;%s]' % (num(lo), num(hi + 1)), '(%s;%s)' % (num(lo), num(hi))]
        return mcq(r, 'Tập giá trị của hàm số \\(y=%s\\) là' % e, m(right), [m(x) for x in wr if x != right], sol + ' Suy ra tập giá trị \\(%s\\).' % right, 'TH')

    def i12(r):    # GTLN trên đoạn
        f = pick(r, ['sin', 'cos'])
        a, c = r.randint(1, 5) * pick(r, [1, -1]), r.randint(-4, 4)
        if f == 'sin':
            I, vals = '\\left[0;\\dfrac{\\pi}{2}\\right]', (0, 1)
        else:
            I, vals = '[0;\\pi]', (-1, 1)
        ys = [a * v + c for v in vals]
        mx = TF(r)
        v = max(ys) if mx else min(ys)
        return mcq(r, 'Giá trị %s của hàm số \\(y=%s\\%s x%+d\\) trên đoạn \\(%s\\) là' % ('lớn nhất' if mx else 'nhỏ nhất', a if abs(a) != 1 else ('' if a == 1 else '-'), f, c, I),
                   m(str(v)), [m(str(x)) for x in (min(ys) if mx else max(ys), c, a + c + 1, -v if v else 2, abs(a) + abs(c) + 1)],
                   'Trên đoạn \\(%s\\), \\(\\%s x\\) nhận mọi giá trị từ \\(%d\\) đến \\(%d\\); suy ra \\(y\\) nằm giữa \\(%d\\) và \\(%d\\).' % (I, f, vals[0], vals[1], min(ys), max(ys)), 'TH')

    def ii1(r):
        a, b = r.randint(-5, 5), r.randint(1, 5)
        c = r.randint(2, 4)
        T = F(2, c)
        A = tv(r, a + b, a + 2 * b)
        B = tv(r, T, T * 2)
        D = tv(r, c, c + 1)
        return tf('Cho hàm số \\(y=%s%d\\sin %dx\\).' % (('%d+' % a) if a else '', b, c),
                  [('Tập xác định của hàm số là \\(\\mathbb R\\).', True, 'NB'), ('Giá trị lớn nhất của hàm số bằng \\(%d\\).' % A[0], A[1], 'NB'),
                   ('Hàm số tuần hoàn với chu kì \\(%s\\).' % rad(B[0]), B[1], 'TH'),
                   ('Trên đoạn \\([0;2\\pi]\\), hàm số đạt giá trị lớn nhất tại đúng \\(%d\\) điểm.' % D[0], D[1], 'VD')],
                  'GTLN \\(=%d\\) khi \\(\\sin %dx=1\\Leftrightarrow x=\\dfrac{\\pi}{%d}+\\dfrac{k2\\pi}{%d}\\); chu kì \\(\\dfrac{2\\pi}{%d}\\); trên \\([0;2\\pi]\\) có \\(%d\\) giá trị.' % (a + b, c, 2 * c, c, c, c))

    def ii2(r):
        fs = r.sample([(x, True) for x in EVEN] + [(x, False) for x in ODD], 4)
        items = []
        lv = ['NB', 'NB', 'TH', 'VD']
        for j, (f, ev) in enumerate(fs):
            claim = TF(r)
            items.append(('Hàm số \\(y=%s\\) là hàm số %s.' % (f, 'chẵn' if claim else 'lẻ'), claim == ev, lv[j]))
        return tf('Xét tính chẵn, lẻ của các hàm số sau.', items, 'Tính \\(f(-x)\\) và so sánh với \\(f(x)\\): ' + '; '.join('\\(y=%s\\) là hàm %s' % (f, 'chẵn' if ev else 'lẻ') for f, ev in fs) + '.')

    def ii3(r):
        A, B = r.randint(4, 12), r.randint(1, 3)
        A1 = tv(r, A + B, A + 2 * B)
        A2 = tv(r, A - B, A)
        t = pick(r, [3, 9, 15, 21])
        A3 = tv(r, A, A + B)
        A4 = tv(r, 3, 2)
        return tf('Độ sâu của mực nước (m) tại một cảng biển được tính bởi \\(h(t)=%d+%d\\cos\\dfrac{\\pi t}{6}\\), với \\(t\\) (giờ) là thời gian tính từ 0 giờ, \\(0\\le t\\le 24\\).' % (A, B),
                  [('Độ sâu lớn nhất của mực nước là \\(%d\\) m.' % A1[0], A1[1], 'NB'), ('Độ sâu nhỏ nhất của mực nước là \\(%d\\) m.' % A2[0], A2[1], 'NB'),
                   ('Lúc \\(%d\\) giờ, độ sâu mực nước là \\(%d\\) m.' % (t, A3[0]), A3[1], 'TH'),
                   ('Trong khoảng thời gian trên, có đúng \\(%d\\) thời điểm độ sâu mực nước lớn nhất.' % A4[0], A4[1], 'VD')],
                  '\\(-1\\le\\cos\\dfrac{\\pi t}{6}\\le 1\\) nên \\(%d\\le h\\le %d\\); \\(h(%d)=%d\\); \\(h\\) lớn nhất khi \\(\\cos\\dfrac{\\pi t}{6}=1\\Leftrightarrow t=12k\\), với \\(0\\le t\\le 24\\) có \\(t=0, 12, 24\\).' % (A - B, A + B, t, A))

    def ii4(r):
        a = r.randint(2, 5)
        A = tv(r, F(1, a), F(2, a))
        B = tv(r, F(1, 2 * a), F(1, a))
        D = tv(r, a - 1, a)
        return tf('Cho hàm số \\(y=\\tan %dx\\).' % a,
                  [('Hàm số đã cho là hàm số lẻ.', True, 'NB'), ('Hàm số tuần hoàn với chu kì \\(%s\\).' % rad(A[0]), A[1], 'NB'),
                   ('Hàm số xác định khi \\(x\\ne %s\\), \\(k\\in\\mathbb Z\\).' % kpi(B[0], F(1, a)), B[1], 'TH'),
                   ('Phương trình \\(\\tan %dx=0\\) có đúng \\(%d\\) nghiệm thuộc khoảng \\((0;\\pi)\\).' % (a, D[0]), D[1], 'VD')],
                  'Chu kì \\(\\dfrac{\\pi}{%d}\\); điều kiện \\(%dx\\ne\\dfrac{\\pi}{2}+k\\pi\\); \\(\\tan %dx=0\\Leftrightarrow x=\\dfrac{k\\pi}{%d}\\), trong \\((0;\\pi)\\) có \\(k=1,\\dots,%d\\).' % (a, a, a, a, a - 1))

    def iii1(r):
        f = pick(r, ['sin', 'cos', 'tan'])
        a = pick(r, [F(1, 2), F(1, 3), F(1, 4), F(2, 3), F(2, 5), 4, 5, 8])
        T = (F(1) if f == 'tan' else F(2)) / a
        ans, w = fit4(T)
        ax = ('%dx' % a) if F(a).denominator == 1 else '\\dfrac{%sx}{%d}' % ('' if F(a).numerator == 1 else F(a).numerator, F(a).denominator)
        return short('Hàm số \\(y=\\%s %s\\) tuần hoàn với chu kì \\(T=k\\pi\\). Tìm \\(k\\)%s.' % (f, ax, '' if abs(float(T) - float(ans.replace(',', '.'))) < 1e-9 else ' (làm tròn kết quả đến %s)' % w), ans,
                     'Chu kì \\(T=%s\\).' % rad(T), 'TH')

    def iii2(r):
        a, b = r.randint(-6, 8), nz(r, -6, 6)
        f = pick(r, ['sin', 'cos'])
        mx = TF(r)
        v = a + abs(b) if mx else a - abs(b)
        e = ('%d' % a if a else '') + ('+' if b > 0 and a else '-' if b < 0 else '') + ('' if abs(b) == 1 else str(abs(b))) + '\\%s\\left(x+\\dfrac{\\pi}{%d}\\right)' % (f, pick(r, [3, 4, 6]))
        return short('Tìm giá trị %s của hàm số \\(y=%s\\).' % ('lớn nhất' if mx else 'nhỏ nhất', e), v, '\\(%d\\le y\\le %d\\).' % (a - abs(b), a + abs(b)), 'TH')

    def iii3(r):   # M - m của a sin x + b cos x + c
        p, q, h = pick(r, [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (1, 1, None), (1, 3, None)])
        c = r.randint(-5, 5)
        a, b = p * pick(r, [1, -1]), q * pick(r, [1, -1])
        Rr = math.sqrt(a * a + b * b)
        kind = pick(r, ['M-m', 'M'])
        v = 2 * Rr if kind == 'M-m' else Rr + c
        ans, w = fit4(v)
        ex = abs(v - float(ans.replace(',', '.'))) < 1e-9
        return short('Gọi \\(M, m\\) lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số \\(y=%s%s\\). Tính \\(%s\\)%s.' % (lincomb(a, '\\sin x', b, '\\cos x'), ('%+d' % c) if c else '', 'M-m' if kind == 'M-m' else 'M', '' if ex else ' (làm tròn kết quả đến %s)' % w),
                     ans, '\\(%s=%s\\sin(x+\\varphi)\\) nên \\(%d-%s\\le y\\le %d+%s\\).' % (lincomb(a, '\\sin x', b, '\\cos x'), sq(a * a + b * b), c, sq(a * a + b * b), c, sq(a * a + b * b)), 'TH')

    def iii4(r):
        f = pick(r, ['sin', 'cos'])
        a, c = nz(r, -5, 5), r.randint(-4, 4)
        x0 = pick(r, [15, 75, 105, 20, 40, 50, 70, 110, 130])
        v = a * val(x0, f) + c
        ans, w = fit4(v)
        return short('Cho hàm số \\(y=%s\\%s x%s\\). Tính giá trị của hàm số tại \\(x=%s\\) (làm tròn kết quả đến %s).' % ('' if a == 1 else '-' if a == -1 else a, f, ('%+d' % c) if c else '', rad(F(x0, 180)), w or 'hàng phần trăm'),
                     ans, '\\(y=%d\\%s %s%s\\approx %s\\).' % (a, f, deg(x0), ('%+d' % c) if c else '', ans.replace(',', '{,}')), 'TH')

    def iii5(r):   # y = a sin²x + b sin x + c
        a = nz(r, -3, 3)
        b, c = r.randint(-4, 4), r.randint(-5, 5)
        ts = [F(-1), F(1)]
        t0 = F(-b, 2 * a)
        if -1 < t0 < 1:
            ts.append(t0)
        ys = [a * t * t + b * t + c for t in ts]
        M, mn = max(ys), min(ys)
        kind = pick(r, ['M', 'm', 'M+m'])
        v = {'M': M, 'm': mn, 'M+m': M + mn}[kind]
        ans, w = fit4(v)
        ex = abs(float(v) - float(ans.replace(',', '.'))) < 1e-9
        e = '%s\\sin^2x%s%s' % ('' if a == 1 else '-' if a == -1 else a, ('' if not b else ('+' if b > 0 else '-') + ('' if abs(b) == 1 else str(abs(b))) + '\\sin x'), ('%+d' % c) if c else '')
        return short('Gọi \\(M, m\\) lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số \\(y=%s\\). Tính \\(%s\\)%s.' % (e, kind, '' if ex else ' (làm tròn kết quả đến %s)' % w), ans,
                     'Đặt \\(t=\\sin x\\in[-1;1]\\), \\(y=%s\\). Xét \\(t=-1\\), \\(t=1\\)%s được \\(M=%s\\), \\(m=%s\\).' % (poly([a, b, c], 't'), (', \\(t=%s\\)' % num(t0)) if len(ts) == 3 else '', num(M), num(mn)), 'VD')

    def iii6(r):   # số thời điểm
        A, B = r.randint(5, 12), r.randint(1, 4)
        cv, tlist = pick(r, [(F(1, 2), [2, 10, 14, 22]), (F(-1, 2), [4, 8, 16, 20]), (F(0), [3, 9, 15, 21]), (F(1), [0, 12, 24]), (F(-1), [6, 18])])
        h = A + B * cv
        kind = TF(r)
        if kind:
            return short('Độ sâu mực nước (m) tại một cảng biển là \\(h(t)=%d+%d\\cos\\dfrac{\\pi t}{6}\\), với \\(t\\) (giờ) tính từ 0 giờ, \\(0\\le t\\le 24\\). Trong khoảng thời gian đó, có bao nhiêu thời điểm độ sâu mực nước bằng \\(%s\\) m?' % (A, B, num(h)),
                         len(tlist), '\\(\\cos\\dfrac{\\pi t}{6}=%s\\) cho \\(t\\in\\{%s\\}\\).' % (num(cv), ';'.join(map(str, tlist))), 'VD')
        t1 = tlist[0] if tlist[0] > 0 else tlist[1]
        return short('Độ sâu mực nước (m) tại một cảng biển là \\(h(t)=%d+%d\\cos\\dfrac{\\pi t}{6}\\), với \\(t\\) (giờ) tính từ 0 giờ. Hỏi sau thời điểm 0 giờ, sớm nhất là lúc mấy giờ thì độ sâu mực nước bằng \\(%s\\) m?' % (A, B, num(h)),
                     t1, '\\(\\cos\\dfrac{\\pi t}{6}=%s\\), nghiệm dương nhỏ nhất là \\(t=%d\\).' % (num(cv), t1), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 4. Phương trình lượng giác cơ bản
# =====================================================================
SVAL = {F(1, 2): (30, '\\dfrac12'), F(-1, 2): (-30, '-\\dfrac12')}
# sin x = v  →  x = α + k2π hoặc π − α + k2π (α theo độ)
SIN_SP = [('\\dfrac12', 30), ('-\\dfrac12', -30), ('\\dfrac{\\sqrt2}{2}', 45), ('-\\dfrac{\\sqrt2}{2}', -45), ('\\dfrac{\\sqrt3}{2}', 60), ('-\\dfrac{\\sqrt3}{2}', -60)]
COS_SP = [('\\dfrac12', 60), ('-\\dfrac12', 120), ('\\dfrac{\\sqrt2}{2}', 45), ('-\\dfrac{\\sqrt2}{2}', 135), ('\\dfrac{\\sqrt3}{2}', 30), ('-\\dfrac{\\sqrt3}{2}', 150)]
TAN_SP = [('1', 45), ('-1', -45), ('\\sqrt3', 60), ('-\\sqrt3', -60), ('\\dfrac{\\sqrt3}{3}', 30), ('-\\dfrac{\\sqrt3}{3}', -30)]


def fam(a_deg, step_pi):
    return 'x=%s' % kpi(F(a_deg, 180), step_pi)


def sinsol(a):
    return '%s;\\ %s' % (fam(a, 2), fam(180 - a, 2))


def cossol(a):
    return 'x=\\pm %s+k2\\pi' % rad(F(abs(a), 180)) if a else 'x=k2\\pi'


def pm(a, st='k2\\pi'):
    return 'x=\\pm %s+%s' % (rad(F(abs(a), 180)), st)


@lesson('g11-trige-01')
def _b4():
    def i1(r):     # sin x = sin a
        a = pick(r, [F(1, 3), F(1, 4), F(1, 5), F(1, 6), F(2, 7), F(3, 8)])
        A = rad(a)
        good = 'x=%s+k2\\pi;\\ x=\\pi-%s+k2\\pi' % (A, A)
        bad = ['x=%s+k\\pi;\\ x=-%s+k\\pi' % (A, A), 'x=\\pm %s+k2\\pi' % A, 'x=%s+k2\\pi;\\ x=-%s+k2\\pi' % (A, A)]
        return mcq(r, 'Nghiệm của phương trình \\(\\sin x=\\sin %s\\) là' % A, m(good), [m(x) for x in bad], '\\(\\sin x=\\sin\\alpha\\Leftrightarrow x=\\alpha+k2\\pi\\) hoặc \\(x=\\pi-\\alpha+k2\\pi\\) \\((k\\in\\mathbb Z)\\).', 'NB')

    def i2(r):     # cos x = cos a
        a = pick(r, [F(1, 3), F(1, 4), F(1, 5), F(1, 6), F(2, 7), F(3, 8)])
        A = rad(a)
        good = 'x=\\pm %s+k2\\pi' % A
        bad = ['x=%s+k2\\pi;\\ x=\\pi-%s+k2\\pi' % (A, A), 'x=\\pm %s+k\\pi' % A, 'x=%s+k\\pi' % A]
        return mcq(r, 'Nghiệm của phương trình \\(\\cos x=\\cos %s\\) là' % A, m(good), [m(x) for x in bad], '\\(\\cos x=\\cos\\alpha\\Leftrightarrow x=\\pm\\alpha+k2\\pi\\) \\((k\\in\\mathbb Z)\\).', 'NB')

    def i3(r):     # tan / cot
        f = pick(r, ['tan', 'cot'])
        a = pick(r, [F(1, 3), F(1, 4), F(1, 5), F(1, 6), F(2, 7)])
        A = rad(a)
        good = 'x=%s+k\\pi' % A
        bad = ['x=%s+k2\\pi' % A, 'x=\\pm %s+k\\pi' % A, 'x=%s+k\\dfrac{\\pi}{2}' % A]
        return mcq(r, 'Nghiệm của phương trình \\(\\%s x=\\%s %s\\) là' % (f, f, A), m(good), [m(x) for x in bad], '\\(\\%s x=\\%s\\alpha\\Leftrightarrow x=\\alpha+k\\pi\\).' % (f, f), 'NB')

    SPECIAL = [('\\sin x=0', 'x=k\\pi', ['x=k2\\pi', 'x=\\dfrac{\\pi}{2}+k\\pi', 'x=\\dfrac{\\pi}{2}+k2\\pi']),
               ('\\sin x=1', 'x=\\dfrac{\\pi}{2}+k2\\pi', ['x=\\dfrac{\\pi}{2}+k\\pi', 'x=k2\\pi', 'x=-\\dfrac{\\pi}{2}+k2\\pi']),
               ('\\sin x=-1', 'x=-\\dfrac{\\pi}{2}+k2\\pi', ['x=\\dfrac{\\pi}{2}+k2\\pi', 'x=\\pi+k2\\pi', 'x=-\\dfrac{\\pi}{2}+k\\pi']),
               ('\\cos x=0', 'x=\\dfrac{\\pi}{2}+k\\pi', ['x=k\\pi', 'x=\\dfrac{\\pi}{2}+k2\\pi', 'x=k2\\pi']),
               ('\\cos x=1', 'x=k2\\pi', ['x=k\\pi', 'x=\\dfrac{\\pi}{2}+k2\\pi', 'x=\\pi+k2\\pi']),
               ('\\cos x=-1', 'x=\\pi+k2\\pi', ['x=-\\pi+k\\pi', 'x=k2\\pi', 'x=-\\dfrac{\\pi}{2}+k2\\pi'])]

    def i4(r):
        e, g, b = pick(r, SPECIAL)
        return mcq(r, 'Nghiệm của phương trình \\(%s\\) là' % e, m(g + ',\\ k\\in\\mathbb Z'), [m(x + ',\\ k\\in\\mathbb Z') for x in b], 'Trường hợp đặc biệt: \\(%s\\Leftrightarrow %s\\).' % (e, g), 'NB')

    def i5(r):     # phương trình vô nghiệm
        bad_eq = ['\\sin x=%s' % num(F(pick(r, [3, 4, 5, 7]), pick(r, [2, 3]))), '\\cos x=-%s' % num(F(pick(r, [3, 5, 7]), 2)), '\\sin x=\\sqrt3', '\\cos x=\\dfrac{\\pi}{2}', '2\\sin x+3=0']
        ok_eq = ['\\tan x=%d' % r.randint(2, 9), '\\sin x=-\\dfrac{2}{3}', '\\cos x=\\dfrac{3}{4}', '\\cot x=-%d' % r.randint(2, 9), '\\sin x=\\dfrac{\\sqrt3}{3}', '\\cos x=-0{,}9', '2\\cos x-1=0']
        if TF(r):
            return mcq(r, 'Phương trình nào sau đây vô nghiệm?', m(pick(r, bad_eq)), [m(x) for x in r.sample(ok_eq, 3)], 'Phương trình \\(\\sin x=m\\) hoặc \\(\\cos x=m\\) chỉ có nghiệm khi \\(-1\\le m\\le 1\\); \\(\\tan x=m\\), \\(\\cot x=m\\) luôn có nghiệm.', 'NB')
        return mcq(r, 'Phương trình nào sau đây có nghiệm?', m(pick(r, ok_eq)), [m(x) for x in r.sample(bad_eq, 3)], 'Phương trình \\(\\sin x=m\\) hoặc \\(\\cos x=m\\) chỉ có nghiệm khi \\(-1\\le m\\le 1\\); \\(\\tan x=m\\), \\(\\cot x=m\\) luôn có nghiệm.', 'NB')

    def i6(r):     # sin x = giá trị đặc biệt
        v, a = pick(r, SIN_SP)
        good = sinsol(a)
        bad = [sinsol(90 - a) if a > 0 else sinsol(-90 - a), pm(a), '%s;\\ %s' % (fam(a, 1), fam(180 - a, 1))]
        return mcq(r, 'Nghiệm của phương trình \\(\\sin x=%s\\) là' % v, m(good), [m(x) for x in bad], '\\(\\sin x=%s=\\sin\\left(%s\\right)\\).' % (v, rad(F(a, 180))), 'NB')

    def i7(r):     # cos x = giá trị đặc biệt
        v, a = pick(r, COS_SP)
        good = cossol(a)
        bad = [cossol(90 - a) if a != 90 else cossol(0), sinsol(a), pm(a, 'k\\pi')]
        return mcq(r, 'Nghiệm của phương trình \\(\\cos x=%s\\) là' % v, m(good), [m(x) for x in bad], '\\(\\cos x=%s=\\cos %s\\).' % (v, rad(F(a, 180))), 'NB')

    def i8(r):     # tan x = giá trị đặc biệt
        v, a = pick(r, TAN_SP)
        good = fam(a, 1)
        bad = [fam(a, 2), fam(90 - a if a > 0 else -90 - a, 1), pm(a, 'k\\pi')]
        return mcq(r, 'Nghiệm của phương trình \\(\\tan x=%s\\) là' % v, m(good), [m(x) for x in bad], '\\(\\tan x=%s=\\tan\\left(%s\\right)\\).' % (v, rad(F(a, 180))), 'NB')

    def i9(r):     # sin(ax+b)=0
        a = pick(r, [2, 3, 4])
        b = pick(r, [F(1, 3), F(-1, 3), F(1, 4), F(-1, 4), F(1, 6), F(-1, 6)])
        f = pick(r, ['sin', 'cos'])
        if f == 'sin':
            base, st = -b / a, F(1, a)
            good = 'x=%s' % kpi(base, st)
            bad = ['x=%s' % kpi(b / a, st), 'x=%s' % kpi(-b / a, F(2, a)), 'x=%s' % kpi(-b, 1)]
        else:
            base, st = (F(1, 2) - b) / a, F(1, a)
            good = 'x=%s' % kpi(base, st)
            bad = ['x=%s' % kpi(-b / a, st), 'x=%s' % kpi(base, F(2, a)), 'x=%s' % kpi(F(1, 2) - b, 1)]
        bb = ('+' + rad(b)) if b > 0 else rad(b)
        return mcq(r, 'Nghiệm của phương trình \\(\\%s\\left(%dx%s\\right)=0\\) là' % (f, a, bb), m(good), [m(x) for x in bad],
                   '\\(%dx%s=%s\\Leftrightarrow %s\\).' % (a, bb, 'k\\pi' if f == 'sin' else '\\dfrac{\\pi}{2}+k\\pi', good), 'TH')

    def i10(r):    # cos(x+b) = v
        v, a = pick(r, COS_SP)
        b = pick(r, [F(1, 3), F(-1, 3), F(1, 6), F(-1, 6), F(1, 4), F(-1, 4)])
        A = F(a, 180)
        good = 'x=%s+k2\\pi;\\ x=%s+k2\\pi' % (rad(A - b), rad(-A - b))
        bad = ['x=%s+k2\\pi;\\ x=%s+k2\\pi' % (rad(A + b), rad(-A + b)), 'x=%s+k\\pi;\\ x=%s+k\\pi' % (rad(A - b), rad(-A - b)), 'x=%s+k2\\pi;\\ x=%s+k2\\pi' % (rad(A - b), rad(1 - A - b))]
        bb = ('+' + rad(b)) if b > 0 else rad(b)
        return mcq(r, 'Nghiệm của phương trình \\(\\cos\\left(x%s\\right)=%s\\) là' % (bb, v), m(good), [m(x) for x in bad],
                   '\\(x%s=\\pm %s+k2\\pi\\).' % (bb, rad(A)), 'TH')

    def count_sin(v, lo, hi):
        """số nghiệm của sin x = v trên [lo; hi] (độ)"""
        if abs(v) > 1:
            return 0
        a = math.degrees(math.asin(v))
        sols = set()
        for k in range(-5, 6):
            for x in (a + 360 * k, 180 - a + 360 * k):
                if lo - 1e-9 <= x <= hi + 1e-9:
                    sols.add(round(x, 6))
        return len(sols)

    def i11(r):    # số nghiệm trên đoạn
        v = pick(r, [F(1, 2), F(-1, 2), F(1, 3), F(-2, 3), F(1), F(-1), F(0), F(3, 4)])
        hi = pick(r, [180, 360, 540, 720])
        lo = pick(r, [0, -180])
        n = count_sin(float(v), lo, hi)
        I = '\\left[%s;%s\\right]' % (rad(F(lo, 180)), rad(F(hi, 180)))
        return mcq(r, 'Số nghiệm của phương trình \\(\\sin x=%s\\) trên đoạn \\(%s\\) là' % (num(v), I), m(str(n)), [m(str(x)) for x in (n + 1, n - 1 if n else n + 2, 2 * n if n else 3, n + 2)],
                   'Dùng đường tròn lượng giác (hoặc đồ thị \\(y=\\sin x\\)) để đếm giao điểm với đường thẳng \\(y=%s\\) trên \\(%s\\): có \\(%d\\) nghiệm.' % (num(v), I, n), 'TH')

    def i12(r):    # nghiệm dương nhỏ nhất (độ)
        f = pick(r, ['sin', 'cos'])
        if f == 'sin':
            v, a = pick(r, SIN_SP)
            sols = sorted(x % 360 for x in (a, 180 - a))
        else:
            v, a = pick(r, COS_SP)
            sols = sorted(x % 360 for x in (a, -a))
        best = sols[0] if sols[0] > 0 else sols[1]
        wr = [x for x in (sols[1] if sols[1] != best else sols[0] + 360, 180 - best, best + 180, 360 - best) if x != best and x > 0]
        return mcq(r, 'Nghiệm dương nhỏ nhất của phương trình \\(\\%s x=%s\\) là' % (f, v), m(rad(F(best, 180))), [m(rad(F(x, 180))) for x in wr],
                   'Các nghiệm trong \\([0;2\\pi)\\) là ' + ', '.join('\\(%s\\)' % rad(F(x, 180)) for x in sols) + '.', 'TH')

    def ii1(r):    # k sin x - c = 0
        v, a = pick(r, SIN_SP)
        k = pick(r, [2])
        x0 = a if TF(r) else -a
        lo, hi = 0, pick(r, [360, 720])
        n = count_sin(math.sin(math.radians(a)), lo, hi)
        D = tv(r, n, n + 1)
        C = TF(r)
        sol_txt = sinsol(a) if C else pm(a)
        cval = {'\\dfrac12': '1', '-\\dfrac12': '-1', '\\dfrac{\\sqrt2}{2}': '\\sqrt2', '-\\dfrac{\\sqrt2}{2}': '-\\sqrt2', '\\dfrac{\\sqrt3}{2}': '\\sqrt3', '-\\dfrac{\\sqrt3}{2}': '-\\sqrt3'}[v]
        eq = '2\\sin x%s=0' % (('-' + cval) if not cval.startswith('-') else '+' + cval[1:])
        return tf('Cho phương trình \\(%s\\).' % eq,
                  [('Phương trình đã cho tương đương với \\(\\sin x=%s\\).' % v, True, 'NB'), ('\\(x=%s\\) là một nghiệm của phương trình.' % rad(F(x0, 180)), x0 == a, 'NB'),
                   ('Phương trình có các họ nghiệm \\(%s\\) \\((k\\in\\mathbb Z)\\).' % sol_txt, C, 'TH'),
                   ('Phương trình có đúng \\(%d\\) nghiệm thuộc đoạn \\(\\left[0;%s\\right]\\).' % (D[0], rad(F(hi, 180))), D[1], 'VD')],
                  '\\(\\sin x=%s\\Leftrightarrow %s\\); trên \\(\\left[0;%s\\right]\\) có \\(%d\\) nghiệm.' % (v, sinsol(a), rad(F(hi, 180)), n))

    def ii2(r):    # cos
        v, a = pick(r, COS_SP)
        x0 = a if TF(r) else 180 - a
        hi = pick(r, [360, 720])
        n = sum(1 for k in range(-3, 4) for x in {a + 360 * k, -a + 360 * k} if 0 <= x <= hi)
        D = tv(r, n, n - 1)
        C = TF(r)
        return tf('Cho phương trình \\(\\cos x=%s\\).' % v,
                  [('Phương trình có nghiệm.', True, 'NB'), ('\\(x=%s\\) là một nghiệm của phương trình.' % rad(F(x0, 180)), x0 == a or x0 == 360 - a, 'NB'),
                   ('Phương trình có các họ nghiệm \\(%s\\) \\((k\\in\\mathbb Z)\\).' % (cossol(a) if C else sinsol(a)), C, 'TH'),
                   ('Phương trình có đúng \\(%d\\) nghiệm thuộc đoạn \\(\\left[0;%s\\right]\\).' % (D[0], rad(F(hi, 180))), D[1], 'VD')],
                  '\\(\\cos x=%s\\Leftrightarrow %s\\); trên \\(\\left[0;%s\\right]\\) có \\(%d\\) nghiệm.' % (v, cossol(a), rad(F(hi, 180)), n))

    def ii3(r):    # tan(x + b) = v
        v, a = pick(r, TAN_SP)
        b = pick(r, [F(1, 6), F(-1, 6), F(1, 4), F(-1, 4), F(1, 3), F(-1, 3)])
        A = F(a, 180)
        base = A - b
        bb = ('+' + rad(b)) if b > 0 else rad(b)
        C = TF(r)
        B = TF(r)
        # d) tổng các nghiệm thuộc (0; 2π)
        sols = [base + k for k in range(-3, 4) if 0 < base + k < 2]
        S = sum(sols, F(0))
        D = tv(r, S, S + 1)
        return tf('Cho phương trình \\(\\tan\\left(x%s\\right)=%s\\).' % (bb, v),
                  [('Điều kiện xác định: \\(x%s\\ne\\dfrac{\\pi}{2}+k\\pi\\).' % bb, True, 'NB'),
                   ('\\(x=%s\\) là một nghiệm của phương trình.' % rad(base if B else A + b), B or (A + b - base) % 1 == 0, 'NB'),
                   ('Phương trình có họ nghiệm \\(x=%s\\) \\((k\\in\\mathbb Z)\\).' % (kpi(base, 1) if C else kpi(base, 2)), C, 'TH'),
                   ('Tổng các nghiệm của phương trình thuộc khoảng \\((0;2\\pi)\\) bằng \\(%s\\).' % rad(D[0]), D[1], 'VD')],
                  '\\(x%s=%s+k\\pi\\Leftrightarrow x=%s\\); các nghiệm thuộc \\((0;2\\pi)\\): %s.' % (bb, rad(A), kpi(base, 1), ', '.join('\\(%s\\)' % rad(x) for x in sols)))

    def ii4(r):    # sin ax = sin bx
        a, b = r.sample([1, 2, 3, 4, 5], 2)
        if a < b:
            a, b = b, a
        f1 = 'x=%s' % kpi(0, F(2, a - b))
        f2 = 'x=%s' % kpi(F(1, a + b), F(2, a + b))
        A1 = TF(r)
        A2 = TF(r)
        sols = set()
        for k in range(-20, 21):
            for x in (F(2 * k, a - b), F(1 + 2 * k, a + b)):
                if 0 <= x <= 1:
                    sols.add(x)
        n = len(sols)
        D = tv(r, n, n + 1)
        ax = lambda c: 'x' if c == 1 else '%dx' % c
        return tf('Cho phương trình \\(\\sin %s=\\sin %s\\).' % (ax(a), ax(b)),
                  [('\\(x=0\\) là một nghiệm của phương trình.', True, 'NB'),
                   ('Phương trình có họ nghiệm \\(%s\\).' % (f1 if A1 else 'x=%s' % kpi(0, F(1, a - b))), A1 or (a - b) == 2 and False, 'NB'),
                   ('Phương trình có họ nghiệm \\(%s\\).' % (f2 if A2 else 'x=%s' % kpi(F(1, a - b), F(2, a - b))), A2, 'TH'),
                   ('Phương trình có đúng \\(%d\\) nghiệm thuộc đoạn \\([0;\\pi]\\).' % D[0], D[1], 'VD')],
                  '\\(%s=%s+k2\\pi\\) hoặc \\(%s=\\pi-%s+k2\\pi\\) nên \\(%s\\) hoặc \\(%s\\); trên \\([0;\\pi]\\) có \\(%d\\) nghiệm.' % (ax(a), ax(b), ax(a), ax(b), f1, f2, n))

    def iii1(r):   # số nghiệm trên đoạn (trả lời ngắn)
        v = pick(r, [F(1, 2), F(-1, 2), F(1, 3), F(-2, 3), F(3, 5), F(-3, 4)])
        hi = pick(r, [540, 720, 900, 1080])
        lo = pick(r, [0, -180, -360])
        n = count_sin(float(v), lo, hi)
        return short('Phương trình \\(\\sin x=%s\\) có bao nhiêu nghiệm thuộc đoạn \\(\\left[%s;%s\\right]\\)?' % (num(v), rad(F(lo, 180)), rad(F(hi, 180))), n,
                     'Mỗi chu kì \\(2\\pi\\) có hai nghiệm; đếm trực tiếp trên đường tròn lượng giác được \\(%d\\) nghiệm.' % n, 'TH')

    def iii2(r):   # nghiệm dương nhỏ nhất theo độ
        f = pick(r, ['sin', 'cos'])
        b = pick(r, [10, 15, 20, 30, 40, 45, 50, 60])
        if f == 'sin':
            v, a = pick(r, SIN_SP)
            cand = [x - b for k in range(-2, 3) for x in (a + 360 * k, 180 - a + 360 * k)]
        else:
            v, a = pick(r, COS_SP)
            cand = [x - b for k in range(-2, 3) for x in (a + 360 * k, -a + 360 * k)]
        best = min(x for x in cand if x > 0)
        return short('Tìm nghiệm dương nhỏ nhất (theo đơn vị độ) của phương trình \\(\\%s\\left(x+%d^\\circ\\right)=%s\\).' % (f, b, v), best,
                     'Giải phương trình theo độ rồi chọn nghiệm dương nhỏ nhất: \\(x=%d^\\circ\\).' % best, 'TH')

    def iii3(r):   # tổng nghiệm trên (0; 2π) theo độ
        f = pick(r, ['sin', 'cos', 'tan'])
        v, a = pick(r, SIN_SP if f == 'sin' else COS_SP if f == 'cos' else TAN_SP)
        if f == 'sin':
            cand = {x % 360 for x in (a, 180 - a)}
        elif f == 'cos':
            cand = {x % 360 for x in (a, -a)}
        else:
            cand = {x % 360 for x in (a, a + 180)}
        S = sum(cand)
        return short('Tính tổng các nghiệm (theo đơn vị độ) của phương trình \\(\\%s x=%s\\) trên khoảng \\((0^\\circ;360^\\circ)\\).' % (f, v), S,
                     'Các nghiệm: ' + ', '.join('\\(%d^\\circ\\)' % x for x in sorted(cand)) + '; tổng bằng \\(%d\\).' % S, 'TH')

    def iii4(r):   # sin 2x = v, số nghiệm
        a = pick(r, [2, 3])
        v, d = pick(r, SIN_SP)
        hi = pick(r, [180, 360])
        sols = set()
        for k in range(-10, 11):
            for x in (d + 360 * k, 180 - d + 360 * k):
                y = F(x, a)
                if 0 <= y <= hi:
                    sols.add(y)
        return short('Phương trình \\(\\sin %dx=%s\\) có bao nhiêu nghiệm thuộc đoạn \\(\\left[0;%s\\right]\\)?' % (a, v, rad(F(hi, 180))), len(sols),
                     '\\(%dx=%s+k2\\pi\\) hoặc \\(%dx=%s+k2\\pi\\); chọn \\(x\\) trong đoạn được \\(%d\\) nghiệm.' % (a, rad(F(d, 180)), a, rad(F(180 - d, 180)), len(sols)), 'TH')

    def iii5(r):   # số m nguyên để có nghiệm
        f = pick(r, ['sin', 'cos'])
        b = r.randint(2, 9)
        c = r.randint(-6, 6)
        n = 2 * b + 1
        return short('Có bao nhiêu số nguyên \\(m\\) để phương trình \\(%d\\%s x=m%s\\) có nghiệm?' % (b, f, ('%+d' % c) if c else ''), n,
                     'Phương trình có nghiệm \\(\\Leftrightarrow -%d\\le m%s\\le %d\\Leftrightarrow %d\\le m\\le %d\\); có \\(%d\\) số nguyên.' % (b, ('%+d' % c) if c else '', b, -b - c, b - c, n), 'VD')

    def iii6(r):   # mô hình: số lần đạt độ cao
        A, B = r.randint(10, 30), r.randint(2, 8)
        v, d = pick(r, [('\\dfrac12', 30), ('-\\dfrac12', -30), ('0', 0)])
        hval = A + B * (F(1, 2) if d == 30 else F(-1, 2) if d == -30 else 0)
        T = pick(r, [12, 24])
        sols = set()
        for k in range(-5, 6):
            for x in (d + 360 * k, 180 - d + 360 * k):
                t = F(x, 15)            # πt/12 = x° ⇒ t = x/15
                if 0 <= t <= T:
                    sols.add(t)
        return short('Chiều cao (m) so với mặt đất của một cabin vòng quay được mô tả bởi \\(h(t)=%d+%d\\sin\\dfrac{\\pi t}{12}\\), với \\(t\\) (phút) tính từ lúc bắt đầu, \\(0\\le t\\le %d\\). Trong khoảng thời gian đó, có bao nhiêu thời điểm cabin ở độ cao \\(%s\\) m?' % (A, B, T, num(hval)),
                     len(sols), '\\(\\sin\\dfrac{\\pi t}{12}=%s\\), giải và chọn \\(t\\in[0;%d]\\) được \\(t\\in\\{%s\\}\\).' % (v, T, ';'.join(num(x) for x in sorted(sols))), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
