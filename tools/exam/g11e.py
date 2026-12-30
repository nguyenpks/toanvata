# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK2, Chương VI: Hàm số mũ và hàm số lôgarit (Bài 18–21).
Câu do máy tự sinh số liệu (không chép đề có sẵn); đáp án tính lại bằng máy."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, poly
from g12 import lesson
from g11d import tv, sa

TF = lambda r: r.random() < .5


# ---------------------------------------------------------------- tiện ích dùng chung cho Toán 11 HK2
def pool_mcq(r, pool, lv, sol, intro=''):
    """Câu 'khẳng định nào đúng/sai' từ kho (mệnh đề đúng, mệnh đề sai)."""
    i = r.randrange(len(pool))
    others = r.sample([x for j, x in enumerate(pool) if j != i], 3)
    pre = (intro + ' ') if intro else ''
    if TF(r):
        return mcq(r, pre + 'Khẳng định nào sau đây đúng?', pool[i][0] + '.', [o[1] + '.' for o in others], sol, lv)
    return mcq(r, pre + 'Khẳng định nào sau đây sai?', pool[i][1] + '.', [o[0] + '.' for o in others], sol, lv)


def pool_tf(r, stem, items, sol):
    """items: 4 bộ (mệnh đề đúng, mệnh đề sai, mức); mỗi ý chọn ngẫu nhiên bản đúng hoặc sai."""
    out = []
    for t, f, lv in items:
        ok = TF(r)
        out.append(((t if ok else f) + '.', ok, lv))
    return tf(stem, out, sol)


def log_eq(r):
    """(cơ số b, k, x0, val, mm): log_b x + log_b(x-k) = mm, nghiệm x0 > k, nghiệm kia k - x0 < 0"""
    for _ in range(50):
        b = pick(r, [2, 3, 5]); mm = r.randint(2, {2: 7, 3: 4, 5: 3}[b]); val = b ** mm
        ds = [d for d in range(2, val + 1) if val % d == 0 and d * d > val]
        if not ds:
            continue
        x0 = pick(r, ds); k = x0 - val // x0
        if k > 0:
            return b, k, x0, val, mm
    raise ValueError


def dc(x):
    return ('%.4f' % x).rstrip('0').rstrip('.').replace('.', '{,}')


def pw(b, e):
    """b^e dạng TeX, e là Fraction"""
    e = F(e)
    if e == 1:
        return b
    s = str(e.numerator) if e.denominator == 1 else ('%s\\frac{%d}{%d}' % ('-' if e < 0 else '', abs(e.numerator), e.denominator))
    return '%s^{%s}' % (b, s)


def par(x):
    s = num(x)
    return '\\left(%s\\right)' % s if (F(x) < 0 or F(x).denominator != 1) else s


# =====================================================================
# Bài 18. Lũy thừa với số mũ thực
# =====================================================================
POW_RULES = [
    ('\\(a^m\\cdot a^n=a^{m+n}\\)', '\\(a^m\\cdot a^n=a^{mn}\\)'),
    ('\\(\\dfrac{a^m}{a^n}=a^{m-n}\\)', '\\(\\dfrac{a^m}{a^n}=a^{\\frac{m}{n}}\\)'),
    ('\\((a^m)^n=a^{mn}\\)', '\\((a^m)^n=a^{m+n}\\)'),
    ('\\((ab)^n=a^n b^n\\)', '\\((ab)^n=a^n+b^n\\)'),
    ('\\(a^{-n}=\\dfrac{1}{a^n}\\)', '\\(a^{-n}=-a^n\\)'),
    ('\\(a^{\\frac{m}{n}}=\\sqrt[n]{a^m}\\)', '\\(a^{\\frac{m}{n}}=\\sqrt[m]{a^n}\\)'),
    ('\\(\\left(\\dfrac{a}{b}\\right)^n=\\dfrac{a^n}{b^n}\\)', '\\(\\left(\\dfrac{a}{b}\\right)^n=\\dfrac{a^n}{b}\\)'),
    ('\\(a^0=1\\)', '\\(a^0=0\\)'),
]
POW_INTRO = 'Cho các số thực dương \\(a, b\\) và các số thực \\(m, n\\) (với \\(n\\) nguyên dương khi dùng căn bậc \\(n\\)).'


def root_val(r):
    """(biểu thức b^{p/q}, giá trị)"""
    k = pick(r, [2, 3, 5])
    q = pick(r, [2, 3, 4]) if k == 2 else pick(r, [2, 3])
    p = pick(r, [x for x in range(-3, 4) if x and math.gcd(abs(x), q) == 1])
    return '%d^{%s}' % (k ** q, ('-' if p < 0 else '') + '\\frac{%d}{%d}' % (abs(p), q)), F(k) ** p


@lesson('g11-exp-03')
def _b18():
    def i1(r):
        return pool_mcq(r, POW_RULES, 'NB', 'Tính chất của lũy thừa với số mũ thực.', POW_INTRO)

    def i2(r):
        e, v = root_val(r)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % e, m(num(v)), [m(num(x)) for x in (-v, 1 / v, v * 2, v + 1)],
                   '\\(%s=%s\\).' % (e, num(v)), 'NB')

    def i3(r):
        n_ = r.randint(2, 7)
        k = pick(r, [x for x in range(1, 9) if x != n_ and math.gcd(x, n_) == 1])
        e = F(k, n_)
        return mcq(r, 'Với \\(a\\gt 0\\), biểu thức \\(\\sqrt[%d]{a^{%d}}\\) viết dưới dạng lũy thừa là' % (n_, k) if k > 1 else 'Với \\(a\\gt 0\\), biểu thức \\(\\sqrt[%d]{a}\\) viết dưới dạng lũy thừa là' % n_,
                   m(pw('a', e)), [m(pw('a', x)) for x in (F(n_, k), F(k - n_), F(k * n_), -e)], '\\(\\sqrt[n]{a^m}=a^{\\frac{m}{n}}\\).', 'NB')

    def i4(r):
        p, q = F(r.randint(1, 5), r.randint(2, 6)), F(r.randint(1, 5), r.randint(2, 6))
        if p == q:
            raise ValueError
        op = pick(r, ['*', '/'])
        v = p + q if op == '*' else p - q
        if v == 0 or v == 1:
            raise ValueError
        e = '%s\\cdot %s' % (pw('a', p), pw('a', q)) if op == '*' else '\\dfrac{%s}{%s}' % (pw('a', p), pw('a', q))
        return mcq(r, 'Với \\(a\\gt 0\\), biểu thức \\(%s\\) bằng' % e, m(pw('a', v)), [m(pw('a', x)) for x in (p * q, (p / q), p - q if op == '*' else p + q, -v) if x != v and x != 1],
                   '\\(a^m\\cdot a^n=a^{m+n}\\), \\(\\dfrac{a^m}{a^n}=a^{m-n}\\).', 'NB')

    def i5(r):     # so sánh
        a = pick(r, [('2', 1), ('3', 1), ('\\sqrt{3}', 1), ('\\pi', 1), ('0{,}5', 0), ('\\dfrac{2}{3}', 0), ('\\dfrac{1}{\\pi}', 0), ('0{,}9', 0)])
        x, y = pick(r, [('\\sqrt{2}', '1{,}5'), ('\\sqrt{3}', '1{,}7'), ('-\\sqrt{2}', '-1{,}4'), ('\\pi', '3{,}2'), ('\\sqrt{5}', '2{,}2')])
        xv = {'\\sqrt{2}': 2 ** .5, '\\sqrt{3}': 3 ** .5, '-\\sqrt{2}': -2 ** .5, '\\pi': math.pi, '\\sqrt{5}': 5 ** .5}[x]
        yv = float(y.replace('{,}', '.'))
        big = (xv > yv) == (a[1] == 1)      # a^x > a^y ?
        b = '\\left(%s\\right)' % a[0] if a[0].startswith('\\dfrac') else a[0]
        good = '\\(%s^{%s}%s %s^{%s}\\)' % (b, x, '\\gt' if big else '\\lt', b, y)
        bad = '\\(%s^{%s}%s %s^{%s}\\)' % (b, x, '\\lt' if big else '\\gt', b, y)
        return mcq(r, 'Khẳng định nào sau đây đúng?', good, [bad, '\\(%s^{%s}=%s^{%s}\\)' % (b, x, b, y), '\\(%s^{%s}%s %s^{%s}\\)' % (b, x, '\\le' if big else '\\ge', b, y)],
                   'Cơ số \\(%s\\) %s nên hàm \\(%s^x\\) %s; so sánh \\(%s\\) với \\(%s\\).' % (a[0], '\\(\\gt 1\\)' if a[1] else 'thuộc \\((0;1)\\)', b, 'đồng biến' if a[1] else 'nghịch biến', x, y), 'NB')

    def i6(r):
        k = r.randint(2, 5)
        v = F(1, 2) + F(1, 2 * 1) * 0 + F(1, 4) if False else None
        # \sqrt{a\sqrt{a}} = a^{3/4};  \sqrt[k]{a\sqrt{a}} = a^{3/(2k)}
        e = F(3, 2 * k)
        expr = '\\sqrt{a\\sqrt{a}}' if k == 2 else '\\sqrt[%d]{a\\sqrt{a}}' % k
        return mcq(r, 'Với \\(a\\gt 0\\), biểu thức \\(%s\\) bằng' % expr, m(pw('a', e)), [m(pw('a', x)) for x in (F(1, k), F(3, k), F(2, 3 * k) if k > 1 else F(1, 3), F(3, 2))],
                   '\\(a\\sqrt a=a^{\\frac32}\\), nên biểu thức bằng \\(a^{\\frac{3}{2}\\cdot\\frac{1}{%d}}=%s\\).' % (k, pw('a', e)), 'NB')

    def i7(r):
        b = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(1, 5), F(3, 2), F(2)])
        n_ = r.randint(1, 4)
        v = b ** (-n_)
        return mcq(r, 'Giá trị của \\(%s^{-%d}\\) bằng' % (par(b), n_), m(num(v)), [m(num(x)) for x in (b ** n_, -v, -(b ** n_), v + 1)],
                   '\\(a^{-n}=\\dfrac{1}{a^n}\\).', 'NB')

    def i8(r):
        return pool_mcq(r, POW_RULES, 'NB', 'Tính chất của lũy thừa.', POW_INTRO)

    def i9(r):     # rút gọn a^p a^q / a^r
        p, q, s = [F(r.randint(1, 7), r.randint(2, 4)) for _ in range(3)]
        v = p + q - s
        if v in (0, 1):
            raise ValueError
        return mcq(r, 'Với \\(a\\gt 0\\), rút gọn \\(P=\\dfrac{%s\\cdot %s}{%s}\\) được' % (pw('a', p), pw('a', q), pw('a', s)), m('P=' + pw('a', v)),
                   [m('P=' + pw('a', x)) for x in (p * q / s, p + q + s, p - q + s, v + 1) if x not in (0, 1)], '\\(P=a^{%s+%s-%s}=%s\\).' % (num(p), num(q), num(s), pw('a', v)), 'TH')

    def i10(r):
        n_, mm, k = r.randint(2, 4), r.randint(1, 3), r.randint(2, 3)
        e = (mm + F(1, k)) / n_
        inner = 'a^{%d}\\sqrt%s{a}' % (mm, '' if k == 2 else '[%d]' % k) if mm > 1 else 'a\\sqrt%s{a}' % ('' if k == 2 else '[%d]' % k)
        expr = ('\\sqrt{%s}' if n_ == 2 else '\\sqrt[%d]{%%s}' % n_) % inner
        return mcq(r, 'Với \\(a\\gt 0\\), biểu thức \\(%s\\) bằng' % expr, m(pw('a', e)), [m(pw('a', x)) for x in (F(mm, n_), (mm + F(1, k)) * n_, F(mm + 1, n_ * k), e + F(1, n_)) if x != 1],
                   'Bên trong bằng \\(a^{%s}\\); khai căn bậc \\(%d\\) được \\(%s\\).' % (num(mm + F(1, k)), n_, pw('a', e)), 'TH')

    def i11(r):    # lãi kép
        P = pick(r, [50, 80, 100, 120, 150, 200]); rate = pick(r, [5, 6, 6.5, 7, 7.5, 8]); n_ = r.randint(2, 6)
        v = P * (1 + rate / 100) ** n_
        f = lambda x: '%s triệu đồng' % ('%.2f' % x).replace('.', ',')
        return mcq(r, 'Gửi \\(%d\\) triệu đồng vào ngân hàng với lãi suất \\(%s\\%%\\)/năm, lãi kép (lãi nhập vào gốc mỗi năm). Sau \\(%d\\) năm số tiền nhận được (làm tròn đến hàng phần trăm) là' % (P, num(rate), n_),
                   f(v), [f(P * (1 + rate * n_ / 100)), f(P * (1 + rate / 100) ** (n_ - 1)), f(P * (1 + rate / 100) ** (n_ + 1))],
                   '\\(T=%d\\cdot(1+%s)^{%d}\\approx %s\\).' % (P, num(rate / 100), n_, ('%.2f' % v).replace('.', '{,}')), 'TH')

    def i12(r):
        k = pick(r, [2, 3, 5])
        u = pick(r, ['\\sqrt{2}', '\\sqrt{3}', '\\sqrt{5}'])
        sq = {'\\sqrt{2}': 2, '\\sqrt{3}': 3, '\\sqrt{5}': 5}[u]
        return mcq(r, 'Giá trị của \\(\\left(%d^{%s}\\right)^{%s}\\) bằng' % (k, u, u), m(str(k ** sq)), [m(x) for x in (str(k * sq), '%d^{2%s}' % (k, u), str(k ** (2 * sq)), str(k ** sq + 1))],
                   '\\((a^m)^n=a^{mn}\\): \\(%d^{%s\\cdot %s}=%d^{%d}=%d\\).' % (k, u, u, k, sq, k ** sq), 'TH')

    def ii1(r):
        p, q = F(r.randint(1, 5), 3), F(r.randint(1, 5), 6)
        return pool_tf(r, 'Cho số thực dương \\(a\\).', [
            ('\\(%s\\cdot %s=%s\\)' % (pw('a', p), pw('a', q), pw('a', p + q)), '\\(%s\\cdot %s=%s\\)' % (pw('a', p), pw('a', q), pw('a', p * q)), 'NB'),
            ('\\(\\sqrt[3]{a^2}=a^{\\frac23}\\)', '\\(\\sqrt[3]{a^2}=a^{\\frac32}\\)', 'NB'),
            ('\\(\\sqrt{a\\sqrt[3]{a}}=a^{\\frac23}\\)', '\\(\\sqrt{a\\sqrt[3]{a}}=a^{\\frac34}\\)', 'TH'),
            ('\\(\\dfrac{a^{\\sqrt2+1}\\cdot a^{2-\\sqrt2}}{\\left(a^{\\sqrt2-2}\\right)^{\\sqrt2+2}}=a^{5}\\)', '\\(\\dfrac{a^{\\sqrt2+1}\\cdot a^{2-\\sqrt2}}{\\left(a^{\\sqrt2-2}\\right)^{\\sqrt2+2}}=a^{3}\\)', 'VD')],
            'Dùng các tính chất lũy thừa; \\(\\left(a^{\\sqrt2-2}\\right)^{\\sqrt2+2}=a^{2-4}=a^{-2}\\) nên biểu thức cuối bằng \\(a^{3}:a^{-2}=a^5\\).')

    def ii2(r):    # lãi kép
        P = pick(r, [100, 200, 300, 500]); rate = pick(r, [5, 6, 8]); n_ = r.randint(3, 5)
        T = P * (1 + rate / 100) ** n_
        A = tv(r, P * (1 + rate / 100), P * rate / 100)
        B = TF(r)
        Cc = tv(r, round(T, 2), round(P * (1 + n_ * rate / 100), 2))
        need = next(k for k in range(1, 100) if P * (1 + rate / 100) ** k >= 1.5 * P)
        D = tv(r, need, need + 1)
        f = lambda x: ('%.2f' % x).replace('.', '{,}') if abs(x - round(x)) > 1e-9 else str(int(round(x)))
        return tf('Một người gửi \\(%d\\) triệu đồng vào ngân hàng, lãi suất \\(%d\\%%\\)/năm theo hình thức lãi kép.' % (P, rate),
                  [('Sau 1 năm, số tiền là \\(%s\\) triệu đồng.' % f(A[0]), A[1], 'NB'),
                   ('Số tiền sau \\(n\\) năm là \\(T_n=%d\\cdot %s^n\\) (triệu đồng).' % (P, dc(1 + rate / 100)) if B else 'Số tiền sau \\(n\\) năm là \\(T_n=%d\\cdot(1+%d n)\\) (triệu đồng).' % (P, rate), B, 'NB'),
                   ('Sau \\(%d\\) năm, số tiền là khoảng \\(%s\\) triệu đồng (làm tròn đến hàng phần trăm).' % (n_, f(Cc[0])), Cc[1], 'TH'),
                   ('Sau ít nhất \\(%d\\) năm thì số tiền vượt \\(1{,}5\\) lần số tiền gửi ban đầu.' % D[0], D[1], 'VD')],
                  '\\(T_n=%d\\cdot(1+%s)^n\\); \\(T_{%d}\\approx %s\\); \\(%s^n\\ge 1{,}5\\) khi \\(n\\ge %d\\).' % (P, dc(rate / 100), n_, f(T), dc(1 + rate / 100), need))

    def ii3(r):
        e1, v1 = root_val(r)
        k = pick(r, [2, 3])
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [
            ('\\(%s=%s\\)' % (e1, num(v1)), '\\(%s=%s\\)' % (e1, num(-v1 if v1 != 0 else 1)), 'NB'),
            ('\\(%s^{-2}=%s\\)' % (k, num(F(1, k * k))), '\\(%s^{-2}=%d\\)' % (k, -k * k), 'NB'),
            ('\\(2^{\\sqrt3}\\lt 2^{1{,}8}\\)', '\\(2^{\\sqrt3}\\gt 2^{1{,}8}\\)', 'TH'),
            ('\\(\\left(\\dfrac{1}{3}\\right)^{\\sqrt2}\\gt\\left(\\dfrac{1}{3}\\right)^{1{,}5}\\)', '\\(\\left(\\dfrac{1}{3}\\right)^{\\sqrt2}\\lt\\left(\\dfrac{1}{3}\\right)^{1{,}5}\\)', 'VD')],
            '\\(\\sqrt3\\approx1{,}732\\lt1{,}8\\) và cơ số \\(2\\gt1\\); \\(\\sqrt2\\approx 1{,}414\\lt 1{,}5\\) và cơ số \\(\\frac13\\in(0;1)\\) nên bất đẳng thức đổi chiều.')

    def ii4(r):
        n_ = r.randint(2, 4); mm = r.randint(1, 3)
        e = F(mm, n_)
        A = tv(r, e, F(n_, mm) if F(n_, mm) != e else e + 1)
        p = F(r.randint(1, 4), 2); B = tv(r, e + p, e * p)
        Cc = tv(r, e * 2, e + 2)
        D = tv(r, F(3, 4), F(1, 2))
        return tf('Cho \\(a\\gt 0\\) và \\(P=\\sqrt[%d]{%s}\\).' % (n_, 'a' if mm == 1 else 'a^{%d}' % mm),
                  [('\\(P=%s\\)' % pw('a', A[0]) + '.', A[1], 'NB'), ('\\(P\\cdot %s=%s\\).' % (pw('a', p), pw('a', B[0])), B[1], 'NB'),
                   ('\\(P^2=%s\\).' % pw('a', Cc[0]), Cc[1], 'TH'), ('\\(\\sqrt{a\\sqrt{a}}=%s\\).' % pw('a', D[0]), D[1], 'VD')],
                  '\\(P=%s\\); nhân thì cộng số mũ, lũy thừa thì nhân số mũ; \\(\\sqrt{a\\sqrt a}=a^{\\frac34}\\).' % pw('a', e))

    def iii1(r):
        e, v = root_val(r)
        return sa('Tính giá trị của \\(%s\\).' % e, v, '\\(%s=%s\\).' % (e, num(v)), 'TH')

    def iii2(r):
        p, q, s = [F(r.randint(1, 7), r.randint(2, 4)) for _ in range(3)]
        v = p + q - s
        return sa('Với \\(a\\gt 0\\), biểu thức \\(\\dfrac{%s\\cdot %s}{%s}\\) viết được dưới dạng \\(a^k\\). Tìm \\(k\\).' % (pw('a', p), pw('a', q), pw('a', s)), v,
                  '\\(k=%s+%s-%s=%s\\).' % (num(p), num(q), num(s), num(v)), 'TH')

    def iii3(r):
        n_, mm, k = r.randint(2, 4), r.randint(1, 3), r.randint(2, 4)
        e = (mm + F(1, k)) / n_
        inner = '%s\\sqrt%s{a}' % ('a' if mm == 1 else 'a^{%d}' % mm, '' if k == 2 else '[%d]' % k)
        expr = ('\\sqrt{%s}' % inner) if n_ == 2 else ('\\sqrt[%d]{%s}' % (n_, inner))
        return sa('Với \\(a\\gt 0\\), viết \\(%s\\) dưới dạng \\(a^k\\). Tìm \\(k\\).' % expr, e, '\\(k=\\dfrac{%s}{%d}=%s\\).' % (num(mm + F(1, k)), n_, num(e)), 'TH')

    def iii4(r):
        a, b = pick(r, [(2, 3), (2, 5), (3, 5), (2, 7), (3, 4)])
        p = r.randint(2, 4); k = r.randint(1, 3)
        v = (a * b) ** p
        if v > 9999:
            raise ValueError
        return short('Tính giá trị của \\(\\dfrac{%d^{%d}\\cdot %d^{%d}}{%d^{%d}}\\).' % (a, p + k, b, p, a, k), v,
                     '\\(=%d^{%d}\\cdot %d^{%d}=%d^{%d}=%d\\).' % (a, p, b, p, a * b, p, v), 'TH')

    def iii5(r):   # lãi kép
        P = pick(r, [50, 100, 150, 200]); rate = pick(r, [5, 6, 7, 8]); n_ = r.randint(3, 8)
        v = P * (1 + rate / 100) ** n_
        return sa('Gửi \\(%d\\) triệu đồng, lãi suất \\(%d\\%%\\)/năm, lãi kép. Sau \\(%d\\) năm số tiền nhận được là bao nhiêu triệu đồng?' % (P, rate, n_), v,
                  '\\(T=%d\\cdot %s^{%d}\\).' % (P, dc(1 + rate / 100), n_), 'VD')

    def iii6(r):   # số năm nhỏ nhất
        rate = pick(r, [5, 6, 7, 8, 9, 10]); k = pick(r, [F(3, 2), F(2), F(5, 2)])
        need = next(n for n in range(1, 200) if (1 + rate / 100) ** n >= float(k))
        return short('Một người gửi tiền với lãi suất \\(%d\\%%\\)/năm theo hình thức lãi kép. Sau ít nhất bao nhiêu năm thì số tiền nhận được không nhỏ hơn \\(%s\\) lần số tiền gửi ban đầu?' % (rate, num(k)), need,
                     'Cần \\(%s^n\\ge %s\\), thử dần (hoặc lấy lôgarit) được \\(n\\ge %d\\).' % (dc(1 + rate / 100), num(k), need), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 19. Lôgarit
# =====================================================================
LOG_RULES = [
    ('\\(\\log_a(bc)=\\log_a b+\\log_a c\\)', '\\(\\log_a(bc)=\\log_a b\\cdot\\log_a c\\)'),
    ('\\(\\log_a\\dfrac{b}{c}=\\log_a b-\\log_a c\\)', '\\(\\log_a\\dfrac{b}{c}=\\dfrac{\\log_a b}{\\log_a c}\\)'),
    ('\\(\\log_a b^{\\alpha}=\\alpha\\log_a b\\)', '\\(\\log_a b^{\\alpha}=(\\log_a b)^{\\alpha}\\)'),
    ('\\(\\log_a b=\\dfrac{\\log_c b}{\\log_c a}\\)', '\\(\\log_a b=\\dfrac{\\log_c a}{\\log_c b}\\)'),
    ('\\(a^{\\log_a b}=b\\)', '\\(a^{\\log_a b}=a\\)'),
    ('\\(\\log_a 1=0\\)', '\\(\\log_a 1=1\\)'),
    ('\\(\\log_a a=1\\)', '\\(\\log_a a=0\\)'),
    ('\\(\\log_{a^{\\alpha}} b=\\dfrac{1}{\\alpha}\\log_a b\\) \\((\\alpha\\ne 0)\\)', '\\(\\log_{a^{\\alpha}} b=\\alpha\\log_a b\\) \\((\\alpha\\ne 0)\\)'),
]
LOG_INTRO = 'Cho các số dương \\(a, b, c\\) với \\(a\\ne 1\\), \\(c\\ne 1\\).'


def log_val(r):
    """(TeX log_a b, giá trị)"""
    a = pick(r, [2, 3, 5, 10, F(1, 2), F(1, 3)])
    k = pick(r, [-3, -2, -1, 2, 3, 4, F(1, 2), F(3, 2)])
    if isinstance(k, F) and k.denominator == 2 and a in (10, 5):
        raise ValueError
    b = F(a) ** k if not (isinstance(k, F) and k.denominator != 1) else None
    if b is None:   # căn
        base = int(a) if F(a).denominator == 1 else None
        if base is None:
            raise ValueError
        bt = '\\sqrt{%d}' % base if k == F(1, 2) else '%d\\sqrt{%d}' % (base, base)
    else:
        bt = num(b)
    at = '10' if a == 10 else num(F(a)).replace('\\dfrac', '\\frac')
    tex = ('\\log %s' % (bt if F(b or 0).denominator == 1 and b is not None else '\\left(%s\\right)' % bt)) if a == 10 else '\\log_{%s} %s' % (at, bt if b is None or F(b).denominator == 1 else bt)
    return tex, F(k)


@lesson('g11-exp-04')
def _b19():
    def i1(r):
        t, v = log_val(r)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % t, m(num(v)), [m(num(x)) for x in (-v, 1 / v, v + 1, 2 * v)], '\\(\\log_a a^k=k\\).', 'NB')

    def i2(r):
        return pool_mcq(r, LOG_RULES, 'NB', 'Các tính chất và quy tắc tính lôgarit.', LOG_INTRO)

    def i3(r):
        a = pick(r, [2, 3, 5, 7]); b = pick(r, [x for x in range(2, 16) if x != a])
        k = pick(r, [1, 2])
        if k == 1:
            return mcq(r, 'Giá trị của \\(%d^{\\log_{%d} %d}\\) bằng' % (a, a, b), m(str(b)), [m(str(x)) for x in (a, a * b, b * b, a + b) if x != b], '\\(a^{\\log_a b}=b\\).', 'NB')
        return mcq(r, 'Giá trị của \\(%d^{\\log_{%d} %d}\\) bằng' % (a * a, a, b), m(str(b * b)), [m(str(x)) for x in (b, 2 * b, a * b, b * b + 1)],
                   '\\(%d^{\\log_{%d} %d}=\\left(%d^{\\log_{%d} %d}\\right)^2=%d^2\\).' % (a * a, a, b, a, a, b, b), 'NB')

    def i4(r):     # điều kiện xác định
        good = pick(r, ['\\log_2 5', '\\log_{\\frac12} 3', '\\log_3\\dfrac{1}{2}', '\\log_{0{,}5} 0{,}2', '\\ln 2'])
        bad = r.sample(['\\log_2(-3)', '\\log_1 5', '\\log_{-2} 4', '\\log_3 0', '\\log_{0} 2', '\\ln(-1)'], 3)
        return mcq(r, 'Biểu thức nào sau đây có nghĩa?', m(good), [m(x) for x in bad], '\\(\\log_a b\\) có nghĩa khi \\(a\\gt 0\\), \\(a\\ne 1\\), \\(b\\gt 0\\).', 'NB')

    def i5(r):
        k = nz(r, -6, 7)
        return mcq(r, 'Giá trị của \\(\\ln e^{%d}\\) bằng' % k if TF(r) else 'Giá trị của \\(\\log 10^{%d}\\) bằng' % k, m(str(k)), [m(str(x)) for x in (-k, k + 1, 10 * k, k - 1)], '\\(\\log_a a^k=k\\).', 'NB')

    def i6(r):
        return pool_mcq(r, LOG_RULES, 'NB', 'Các quy tắc tính lôgarit.', LOG_INTRO)

    def i7(r):     # tổng log thành số nguyên
        a = pick(r, [2, 3, 6, 10]); k = r.randint(1, 3)
        tot = a ** k
        ds = [d for d in range(2, tot) if tot % d == 0 and d != tot // d]
        if not ds:
            raise ValueError
        b = pick(r, ds); c = tot // b
        if a == 10:
            t = '\\log %d+\\log %d' % (b, c)
        else:
            t = '\\log_{%d} %d+\\log_{%d} %d' % (a, b, a, c)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % t, m(str(k)), [m(x) for x in (str(k + 1), '\\log_{%d} %d' % (a, b + c) if a != 10 else '\\log %d' % (b + c), str(b * c), str(k - 1) if k > 1 else '-1')],
                   '\\(\\log_a b+\\log_a c=\\log_a(bc)=\\log_{%d} %d=%d\\).' % (a, tot, k), 'NB')

    def i8(r):
        a = pick(r, [2, 3, 5]); b = r.randint(2, 9)
        if b % a == 0:
            raise ValueError
        al = r.randint(2, 4)
        return mcq(r, 'Cho \\(\\log_{%d} %d=t\\). Khi đó \\(\\log_{%d} %d\\) bằng' % (a, b, a, b ** al), m('%dt' % al), [m(x) for x in ('t^{%d}' % al, '%d+t' % al, '\\dfrac{t}{%d}' % al)],
                   '\\(\\log_a b^{\\alpha}=\\alpha\\log_a b\\).', 'NB')

    def i9(r):     # biểu diễn qua log_2 3 = t
        a, b = pick(r, [(2, 3), (3, 2), (2, 5), (3, 5)])
        p, q = r.randint(0, 3), r.randint(1, 3)
        if p + q < 2:
            raise ValueError
        N = a ** p * b ** q
        good = poly([q, p], 't')
        return mcq(r, 'Cho \\(\\log_{%d} %d=t\\). Biểu diễn \\(\\log_{%d} %d\\) theo \\(t\\) được' % (a, b, a, N), m(good), [m(x) for x in (poly([p, q], 't'), poly([q * p, 0], 't') if p else poly([q, 1], 't'), poly([q, -p], 't') if p else poly([q + 1, 0], 't'), poly([1, p * q], 't'))],
                   '\\(\\log_{%d} %d=\\log_{%d}\\left(%d^{%d}\\cdot %d^{%d}\\right)=%s\\).' % (a, N, a, a, p, b, q, poly([q, p], 't')), 'TH')

    def i10(r):    # đổi cơ số
        a = pick(r, [2, 3]); p, q = r.sample([1, 2, 3, 4], 2)
        v = F(q, p)
        return mcq(r, 'Giá trị của \\(\\log_{%d} %d\\) bằng' % (a ** p, a ** q), m(num(v)), [m(num(x)) for x in (F(p, q), F(q - p) if q != p + 0 and F(q - p) != v else v + 1, F(q * p), F(a ** q, a ** p))],
                   '\\(\\log_{%d^{%d}} %d^{%d}=\\dfrac{%d}{%d}\\).' % (a, p, a, q, q, p), 'TH')

    def i11(r):    # pH
        k = r.randint(2, 12)
        c = pick(r, [1, 2, 3, 4, 5])
        v = k - math.log10(c)
        f = lambda x: ('%.2f' % x).replace('.', ',')
        return mcq(r, 'Độ pH của dung dịch được tính theo công thức \\(\\mathrm{pH}=-\\log[\\mathrm{H}^+]\\). Dung dịch có \\([\\mathrm{H}^+]=%s\\cdot 10^{-%d}\\) mol/L thì pH (làm tròn đến hàng phần trăm) là' % (c, k) if c > 1 else
                   'Độ pH của dung dịch được tính theo công thức \\(\\mathrm{pH}=-\\log[\\mathrm{H}^+]\\). Dung dịch có \\([\\mathrm{H}^+]=10^{-%d}\\) mol/L thì pH (làm tròn đến hàng phần trăm) là' % k,
                   f(v), [f(k + math.log10(c)) if c > 1 else f(k + 1), f(-v), f(k * c) if c > 1 else f(k - 1)], '\\(\\mathrm{pH}=-\\log(%s\\cdot10^{-%d})=%d-\\log %s\\approx %s\\).' % (c, k, k, c, f(v).replace(',', '{,}')), 'TH')

    def i12(r):    # log_a b · log_b c
        a, b, c = pick(r, [(2, 3, 8), (3, 5, 9), (2, 7, 16), (5, 3, 25), (3, 2, 27)])
        v = F(round(math.log(c, a)))
        return mcq(r, 'Giá trị của \\(\\log_{%d} %d\\cdot\\log_{%d} %d\\) bằng' % (a, b, b, c), m(num(v)), [m(num(x)) for x in (v + 1, 1 / v, -v)],
                   '\\(\\log_a b\\cdot\\log_b c=\\log_a c=\\log_{%d} %d=%s\\).' % (a, c, num(v)), 'TH')

    def ii1(r):
        a = pick(r, [2, 3]); b = pick(r, [5, 7]); t = 't'
        return pool_tf(r, 'Cho \\(\\log_{%d} %d=t\\).' % (a, b), [
            ('\\(\\log_{%d} %d=2t\\)' % (a, b * b), '\\(\\log_{%d} %d=t^2\\)' % (a, b * b), 'NB'),
            ('\\(\\log_{%d} %d=1+t\\)' % (a, a * b), '\\(\\log_{%d} %d=%d t\\)' % (a, a * b, a), 'NB'),
            ('\\(\\log_{%d} %d=\\dfrac{1}{t}\\)' % (b, a), '\\(\\log_{%d} %d=-t\\)' % (b, a), 'TH'),
            ('\\(\\log_{%d} %d=\\dfrac{2t+1}{2}\\)' % (a * a, a * b * b), '\\(\\log_{%d} %d=2t+1\\)' % (a * a, a * b * b), 'VD')],
            '\\(\\log_{%d} %d=\\dfrac12\\log_{%d}(%d\\cdot %d^2)=\\dfrac{1+2t}{2}\\); \\(\\log_{%d} %d=\\dfrac{1}{\\log_{%d} %d}\\).' % (a * a, a * b * b, a, a, b, b, a, a, b))

    def ii2(r):
        t1, v1 = log_val(r)
        a = pick(r, [2, 3, 5]); n_ = r.randint(2, 9)
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [
            ('\\(%s=%s\\)' % (t1, num(v1)), '\\(%s=%s\\)' % (t1, num(-v1)), 'NB'),
            ('\\(%d^{\\log_{%d} %d}=%d\\)' % (a, a, n_, n_), '\\(%d^{\\log_{%d} %d}=%d\\)' % (a, a, n_, a), 'NB'),
            ('\\(\\log_{%d} 12-\\log_{%d} 3=\\log_{%d} 4\\)' % (a, a, a), '\\(\\log_{%d} 12-\\log_{%d} 3=\\log_{%d} 9\\)' % (a, a, a), 'TH'),
            ('\\(\\log_2 3\\cdot\\log_3 4\\cdot\\log_4 8=3\\)', '\\(\\log_2 3\\cdot\\log_3 4\\cdot\\log_4 8=6\\)', 'VD')],
            'Dùng \\(\\log_a a^k=k\\), \\(a^{\\log_a b}=b\\), quy tắc hiệu và \\(\\log_a b\\cdot\\log_b c=\\log_a c\\) (tích cuối bằng \\(\\log_2 8=3\\)).')

    def ii3(r):    # pH
        k1, k2 = r.sample(range(2, 12), 2)
        A = tv(r, k1, -k1)
        B = TF(r)
        d = abs(k1 - k2); Cc = tv(r, 10 ** d, d)
        c = pick(r, [2, 3, 4, 5]); v = k1 - math.log10(c)
        D = tv(r, round(v, 2), round(k1 + math.log10(c), 2))
        f = lambda x: ('%.2f' % x).replace('.', '{,}') if abs(x - round(x)) > 1e-9 else str(int(round(x)))
        return tf('Độ pH của dung dịch được tính theo công thức \\(\\mathrm{pH}=-\\log[\\mathrm{H}^+]\\), trong đó \\([\\mathrm{H}^+]\\) là nồng độ ion hiđrô (mol/L).',
                  [('Dung dịch có \\([\\mathrm{H}^+]=10^{-%d}\\) thì pH bằng \\(%d\\).' % (k1, A[0]), A[1], 'NB'),
                   ('Nồng độ \\([\\mathrm{H}^+]\\) càng lớn thì pH càng %s.' % ('nhỏ' if B else 'lớn'), B, 'NB'),
                   ('Dung dịch pH \\(=%d\\) có nồng độ \\([\\mathrm{H}^+]\\) gấp \\(%s\\) lần dung dịch pH \\(=%d\\).' % (min(k1, k2), Cc[0], max(k1, k2)), Cc[1], 'TH'),
                   ('Dung dịch có \\([\\mathrm{H}^+]=%d\\cdot 10^{-%d}\\) thì pH khoảng \\(%s\\) (làm tròn đến hàng phần trăm).' % (c, k1, f(D[0])), D[1], 'VD')],
                  'pH \\(=-\\log[\\mathrm{H}^+]\\) là hàm nghịch biến của nồng độ; hiệu pH bằng \\(%d\\) ứng với tỉ số nồng độ \\(10^{%d}\\); \\(%d-\\log %d\\approx %s\\).' % (d, d, k1, c, f(v)))

    def ii4(r):
        a = pick(r, [2, 3]); x = r.randint(2, 5)
        A = tv(r, a ** x, x ** a)
        B = TF(r)
        Cc = tv(r, F(1, x), F(x))
        D = tv(r, F(x, 2), 2 * x)
        return tf('Cho số thực \\(b\\gt 0\\) thỏa mãn \\(\\log_{%d} b=%d\\).' % (a, x),
                  [('\\(b=%d\\).' % A[0], A[1], 'NB'), ('\\(\\log_{%d} b^2=%d\\).' % (a, 2 * x) if B else '\\(\\log_{%d} b^2=%d\\).' % (a, x * x), B or x * x == 2 * x, 'NB'),
                   ('\\(\\log_b %d=%s\\).' % (a, num(Cc[0])), Cc[1], 'TH'), ('\\(\\log_{%d} b=%s\\).' % (a * a, num(D[0])), D[1], 'VD')],
                  '\\(b=%d^{%d}=%d\\); \\(\\log_b %d=\\dfrac{1}{%d}\\); \\(\\log_{%d} b=\\dfrac{1}{2}\\log_{%d} b=%s\\).' % (a, x, a ** x, a, x, a * a, a, num(F(x, 2))))

    def iii1(r):
        a = pick(r, [2, 3, 6, 10]); k = r.randint(2, 4)
        tot = a ** k; ds = [d for d in range(2, tot) if tot % d == 0 and d * d != tot]
        b = pick(r, ds); c = tot // b
        t = ('\\log %d+\\log %d' % (b, c)) if a == 10 else '\\log_{%d} %d+\\log_{%d} %d' % (a, b, a, c)
        return short('Tính \\(%s\\).' % t, k, '\\(=\\log_{%d} %d=%d\\).' % (a, tot, k), 'TH')

    def iii2(r):
        a = pick(r, [2, 3]); p, q = r.sample([1, 2, 3, 4, 5], 2)
        return sa('Tính \\(\\log_{%d} %d\\).' % (a ** p, a ** q), F(q, p), '\\(\\log_{%d^{%d}} %d^{%d}=\\dfrac{%d}{%d}\\).' % (a, p, a, q, q, p), 'TH')

    def iii3(r):
        a, b = pick(r, [(2, 3), (3, 2), (2, 5)])
        p, q = r.randint(1, 3), r.randint(1, 3)
        N = a ** p * b ** q
        return short('Biết \\(\\log_{%d} %d=x\\cdot\\log_{%d} %d+y\\) với \\(x, y\\) là các số nguyên. Tính \\(x+y\\).' % (a, N, a, b), p + q,
                     '\\(\\log_{%d} %d=%d\\log_{%d} %d+%d\\) nên \\(x+y=%d\\).' % (a, N, q, a, b, p, p + q), 'TH')

    def iii4(r):
        a = pick(r, [2, 3, 5, 7]); b = r.randint(2, 30)
        return short('Tính \\(%d^{\\log_{%d} %d}+\\log_{%d} 1\\).' % (a, a, b, a), b, '\\(a^{\\log_a b}=b\\), \\(\\log_a 1=0\\).', 'TH')

    def iii5(r):   # pH
        k = r.randint(2, 12); c = pick(r, [2, 3, 4, 5, 6, 7, 8, 9])
        return sa('Tính pH của dung dịch có \\([\\mathrm{H}^+]=%d\\cdot 10^{-%d}\\) mol/L, biết \\(\\mathrm{pH}=-\\log[\\mathrm{H}^+]\\).' % (c, k), k - math.log10(c),
                  '\\(\\mathrm{pH}=%d-\\log %d\\).' % (k, c), 'VD')

    def iii6(r):   # động đất Richter M = log(A/A0)
        M1 = r.randint(4, 7); d = pick(r, [F(1, 2), 1, F(3, 2), 2])
        v = 10 ** float(d)
        return sa('Độ lớn động đất theo thang Richter là \\(M=\\log\\dfrac{A}{A_0}\\) (\\(A\\) là biên độ rung chấn, \\(A_0\\) là biên độ chuẩn). Trận động đất \\(%s\\) độ có biên độ gấp bao nhiêu lần trận \\(%d\\) độ?' % (dc(M1 + float(d)), M1), v,
                  'Hiệu độ lớn \\(%s\\) nên tỉ số biên độ là \\(10^{%s}\\).' % (dc(float(d)), dc(float(d))), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 20. Hàm số mũ và hàm số lôgarit
# =====================================================================
EXP_FACTS = [
    ('Hàm số \\(y=a^x\\) \\((0\\lt a\\ne 1)\\) có tập xác định là \\(\\mathbb R\\)', 'Hàm số \\(y=a^x\\) \\((0\\lt a\\ne 1)\\) có tập xác định là \\((0;+\\infty)\\)'),
    ('Hàm số \\(y=a^x\\) \\((0\\lt a\\ne 1)\\) có tập giá trị là \\((0;+\\infty)\\)', 'Hàm số \\(y=a^x\\) \\((0\\lt a\\ne 1)\\) có tập giá trị là \\(\\mathbb R\\)'),
    ('Đồ thị hàm số \\(y=a^x\\) luôn đi qua điểm \\((0;1)\\)', 'Đồ thị hàm số \\(y=a^x\\) luôn đi qua điểm \\((1;0)\\)'),
    ('Đồ thị hàm số \\(y=\\log_a x\\) luôn đi qua điểm \\((1;0)\\)', 'Đồ thị hàm số \\(y=\\log_a x\\) luôn đi qua điểm \\((0;1)\\)'),
    ('Hàm số \\(y=\\log_a x\\) \\((0\\lt a\\ne 1)\\) có tập xác định là \\((0;+\\infty)\\)', 'Hàm số \\(y=\\log_a x\\) \\((0\\lt a\\ne 1)\\) có tập xác định là \\(\\mathbb R\\)'),
    ('Hàm số \\(y=a^x\\) đồng biến trên \\(\\mathbb R\\) khi \\(a\\gt 1\\)', 'Hàm số \\(y=a^x\\) đồng biến trên \\(\\mathbb R\\) khi \\(0\\lt a\\lt 1\\)'),
    ('Hàm số \\(y=\\log_a x\\) nghịch biến trên \\((0;+\\infty)\\) khi \\(0\\lt a\\lt 1\\)', 'Hàm số \\(y=\\log_a x\\) nghịch biến trên \\((0;+\\infty)\\) khi \\(a\\gt 1\\)'),
    ('Đồ thị hàm số \\(y=\\log_a x\\) nằm bên phải trục tung', 'Đồ thị hàm số \\(y=\\log_a x\\) nằm phía trên trục hoành'),
]
INC = ['2', '3', '\\sqrt{3}', '\\pi', 'e', '\\dfrac{3}{2}', '\\dfrac{\\pi}{3}', '\\dfrac{e}{2}']
DEC = ['\\dfrac{1}{2}', '0{,}7', '\\dfrac{2}{3}', '\\dfrac{1}{e}', '\\dfrac{\\sqrt{2}}{2}', '\\dfrac{\\pi}{4}', '\\dfrac{e}{3}', '0{,}5']


def base_tex(b):
    return '\\left(%s\\right)' % b if b.startswith('\\dfrac') else b


@lesson('g11-exp-05')
def _b20():
    def i1(r):
        return pool_mcq(r, EXP_FACTS, 'NB', 'Tính chất của hàm số mũ và hàm số lôgarit.', 'Cho số thực \\(a\\) với \\(0\\lt a\\ne 1\\).')

    def i2(r):     # đồng biến
        inc = TF(r)
        good = pick(r, INC if inc else DEC)
        bad = r.sample(DEC if inc else INC, 3)
        f = (lambda b: 'y=' + base_tex(b) + '^x') if TF(r) else (lambda b: 'y=\\ln x' if b == 'e' else 'y=\\log_{%s} x' % b.replace('\\dfrac', '\\frac'))
        return mcq(r, 'Hàm số nào sau đây %s trên tập xác định của nó?' % ('đồng biến' if inc else 'nghịch biến'), m(f(good)), [m(f(b)) for b in bad],
                   'Hàm số mũ và hàm số lôgarit đồng biến khi cơ số lớn hơn 1, nghịch biến khi cơ số thuộc \\((0;1)\\).', 'NB')

    def i3(r):     # tập xác định log(x - c)
        c = nz(r, -9, 9); k = pick(r, [1, -1])
        a = pick(r, ['2', '3', '\\frac12', '5'])
        if k == 1:
            good, bad = '(%d;+\\infty)' % c, ['(-\\infty;%d)' % c, '[%d;+\\infty)' % c, '(%d;+\\infty)' % (-c)]
            e = 'x%+d' % (-c)
        else:
            good, bad = '(-\\infty;%d)' % c, ['(%d;+\\infty)' % c, '(-\\infty;%d]' % c, '(-\\infty;%d)' % (-c)]
            e = '%d-x' % c
        return mcq(r, 'Tập xác định của hàm số \\(y=\\log_{%s}(%s)\\) là' % (a, e), m(good), [m(b) for b in bad], 'Điều kiện \\(%s\\gt 0\\).' % e, 'NB')

    def i4(r):     # điểm thuộc đồ thị
        a = pick(r, [2, 3, 5]); x = r.randint(-2, 3)
        y = F(a) ** x
        return mcq(r, 'Điểm nào sau đây thuộc đồ thị hàm số \\(y=%d^x\\)?' % a, m('(%d;%s)' % (x, num(y))), [m('(%d;%s)' % (x, num(v))) for v in (y * a, -y, y + 1)] if x != 0 else [m(p) for p in ('(1;0)', '(0;0)', '(1;1)')],
                   'Thay \\(x=%d\\) được \\(y=%s\\).' % (x, num(y)), 'NB')

    def i5(r):
        a = pick(r, [2, 3, 4, 5]); x = pick(r, [1, 2, 3])
        y = a ** x
        return mcq(r, 'Điểm nào sau đây thuộc đồ thị hàm số \\(y=\\log_{%d} x\\)?' % a, m('(%d;%d)' % (y, x)), [m(p) for p in ('(%d;%d)' % (x, y), '(%d;%d)' % (y, x + 1), '(0;1)')],
                   '\\(\\log_{%d} %d=%d\\).' % (a, y, x), 'NB')

    def i6(r):     # tập giá trị của a^x + c
        a = pick(r, ['2', '3', '5', '\\left(\\dfrac12\\right)', '\\left(\\dfrac13\\right)', '\\pi', 'e', '\\left(0{,}7\\right)']); c = nz(r, -6, 6)
        return mcq(r, 'Tập giá trị của hàm số \\(y=%s^x%+d\\) là' % (a, c), m('(%d;+\\infty)' % c), [m(x) for x in ('(0;+\\infty)', '\\mathbb R', '[%d;+\\infty)' % c)],
                   '\\(%s^x\\) nhận mọi giá trị dương nên \\(y=%s^x%+d\\) nhận mọi giá trị lớn hơn \\(%d\\).' % (a, a, c, c), 'NB')

    def i7(r):
        return pool_mcq(r, EXP_FACTS, 'NB', 'Tính chất của hàm số mũ và lôgarit.', 'Cho số thực \\(a\\) với \\(0\\lt a\\ne 1\\).')

    def i8(r):     # tập giá trị / giá trị tại điểm
        a = pick(r, [2, 3, 5]); x = r.randint(1, 4); k = nz(r, -5, 5)
        v = a ** x + k
        return mcq(r, 'Cho hàm số \\(f(x)=%d^x%+d\\). Giá trị \\(f(%d)\\) bằng' % (a, k, x), m(str(v)), [m(str(t)) for t in (a * x + k, a ** x - k if k else v + 2, a ** (x + 1) + k, v + 1)],
                   '\\(f(%d)=%d^{%d}%+d=%d\\).' % (x, a, x, k, v), 'NB')

    def i9(r):     # tập xác định log(-x^2 + ...)
        p, q = sorted(r.sample(range(-6, 7), 2))
        b, c = p + q, -p * q
        e = poly([-1, b, c])
        return mcq(r, 'Tập xác định của hàm số \\(y=\\log_{2}\\left(%s\\right)\\) là' % e, m('(%d;%d)' % (p, q)), [m(x) for x in ('[%d;%d]' % (p, q), '(-\\infty;%d)\\cup(%d;+\\infty)' % (p, q), '(%d;%d)' % (-q, -p) if p != -q else '(%d;%d)' % (p - 1, q))],
                   'Điều kiện \\(%s\\gt 0\\Leftrightarrow %d\\lt x\\lt %d\\).' % (e, p, q), 'TH')

    def i10(r):    # so sánh log
        a = pick(r, ['2', '3', '\\frac12', '0{,}3', '5', '\\frac{1}{3}'])
        inc = a in ('2', '3', 'e')
        x, y = sorted(r.sample([F(1, 2), 2, 3, 5, F(3, 2), 7, F(2, 3)], 2))
        good = '\\log_{%s} %s%s\\log_{%s} %s' % (a, num(x), '\\lt' if inc else '\\gt', a, num(y))
        bad = '\\log_{%s} %s%s\\log_{%s} %s' % (a, num(x), '\\gt' if inc else '\\lt', a, num(y))
        return mcq(r, 'Khẳng định nào sau đây đúng?', m(good), [m(bad), m('\\log_{%s} %s=\\log_{%s} %s' % (a, num(x), a, num(y))), m('\\log_{%s} %s%s 0' % (a, num(y), '\\lt' if (inc == (y > 1)) else '\\gt'))],
                   'Hàm \\(y=\\log_{%s} x\\) %s trên \\((0;+\\infty)\\).' % (a, 'đồng biến' if inc else 'nghịch biến'), 'TH')

    def i11(r):    # tăng trưởng
        S0 = pick(r, [100, 200, 500, 1000]); rr = pick(r, [F(2, 100), F(5, 100), F(1, 10), F(3, 100)]); t = r.randint(2, 10)
        v = S0 * math.exp(float(rr) * t)
        f = lambda x: str(int(round(x)))
        return mcq(r, 'Số lượng vi khuẩn sau \\(t\\) giờ được tính theo công thức \\(N(t)=%d\\cdot e^{%s t}\\). Sau \\(%d\\) giờ số vi khuẩn khoảng (làm tròn đến hàng đơn vị)' % (S0, num(float(rr)), t),
                   f(v) + ' con', [f(S0 * (1 + float(rr) * t)) + ' con', f(S0 * math.exp(float(rr)) * t) + ' con', f(S0 * math.exp(float(rr) * (t + 1))) + ' con'],
                   '\\(N(%d)=%d\\cdot e^{%s}\\approx %s\\).' % (t, S0, num(float(rr) * t), f(v)), 'TH')

    def i12(r):    # số nguyên trong tập xác định
        p, q = sorted(r.sample(range(-6, 8), 2))
        if q - p < 2:
            raise ValueError
        n_ = q - p - 1
        e = poly([-1, p + q, -p * q])
        return mcq(r, 'Tập xác định của hàm số \\(y=\\ln\\left(%s\\right)\\) chứa bao nhiêu số nguyên?' % e, m(str(n_)), [m(str(x)) for x in (n_ + 1, n_ + 2, n_ - 1 if n_ > 1 else n_ + 3)],
                   'Điều kiện \\(%d\\lt x\\lt %d\\): có \\(%d\\) số nguyên.' % (p, q, n_), 'TH')

    def ii1(r):
        a = pick(r, INC); b = pick(r, DEC)
        return pool_tf(r, 'Cho hai hàm số \\(f(x)=%s^x\\) và \\(g(x)=\\log_{%s} x\\).' % (base_tex(a), b.replace('\\dfrac', '\\frac')), [
            ('Hàm số \\(f\\) đồng biến trên \\(\\mathbb R\\)', 'Hàm số \\(f\\) nghịch biến trên \\(\\mathbb R\\)', 'NB'),
            ('Tập xác định của \\(g\\) là \\((0;+\\infty)\\)', 'Tập xác định của \\(g\\) là \\(\\mathbb R\\)', 'NB'),
            ('Hàm số \\(g\\) nghịch biến trên \\((0;+\\infty)\\)', 'Hàm số \\(g\\) đồng biến trên \\((0;+\\infty)\\)', 'TH'),
            ('\\(f(0)+g(1)=1\\)', '\\(f(0)+g(1)=0\\)', 'VD')],
            'Cơ số \\(%s\\gt 1\\), cơ số \\(%s\\in(0;1)\\); \\(f(0)=1\\), \\(g(1)=0\\).' % (a, b))

    def ii2(r):
        p, q = sorted(r.sample(range(-5, 7), 2))
        if q - p < 2:
            raise ValueError
        e = poly([-1, p + q, -p * q]); n_ = q - p - 1
        A = TF(r); B = tv(r, '(%d;%d)' % (p, q), '[%d;%d]' % (p, q)); Cc = tv(r, n_, n_ + 2)
        mid = F(p + q, 2)
        D = TF(r)
        return tf('Cho hàm số \\(y=\\log_3\\left(%s\\right)\\).' % e,
                  [('Điều kiện xác định là \\(%s\\gt 0\\).' % e if A else 'Điều kiện xác định là \\(%s\\ge 0\\).' % e, A, 'NB'),
                   ('Tập xác định của hàm số là \\(%s\\).' % B[0], B[1], 'NB'), ('Tập xác định chứa đúng \\(%d\\) số nguyên.' % Cc[0], Cc[1], 'TH'),
                   ('Giá trị lớn nhất của biểu thức trong lôgarit là \\(%s\\).' % num((mid - p) * (q - mid)) if D else 'Giá trị lớn nhất của biểu thức trong lôgarit là \\(%s\\).' % num((mid - p) * (q - mid) + 1), D, 'VD')],
                  '\\(%s\\gt 0\\Leftrightarrow %d\\lt x\\lt %d\\); biểu thức đạt lớn nhất tại \\(x=%s\\), bằng \\(%s\\).' % (e, p, q, num(mid), num((mid - p) * (q - mid))))

    def ii3(r):    # tăng trưởng mũ
        N0 = pick(r, [100, 200, 500]); k = pick(r, [2, 3]); T = r.randint(2, 6)
        A = tv(r, N0, 0)
        B = tv(r, N0 * k, N0 * k * T)
        t = r.randint(2, 4); Cc = tv(r, N0 * k ** t, N0 * k * t)
        D = tv(r, T * 3, T * 3 + 1) if True else None
        return tf('Một mẻ vi khuẩn ban đầu có \\(%d\\) con và cứ sau \\(%d\\) giờ thì số lượng tăng gấp \\(%d\\) lần. Số vi khuẩn sau \\(t\\) giờ là \\(N(t)=%d\\cdot %d^{\\frac{t}{%d}}\\).' % (N0, T, k, N0, k, T),
                  [('\\(N(0)=%d\\).' % A[0], A[1], 'NB'), ('Sau \\(%d\\) giờ có \\(%d\\) con.' % (T, B[0]), B[1], 'NB'),
                   ('Sau \\(%d\\) giờ có \\(%d\\) con.' % (t * T, Cc[0]), Cc[1], 'TH'),
                   ('Sau \\(%d\\) giờ thì số vi khuẩn gấp \\(%d\\) lần ban đầu.' % (D[0], k ** 3), D[1], 'VD')],
                  '\\(N(%d)=%d\\cdot %d^{%d}\\); \\(N(t)=%d\\cdot N_0\\) khi \\(\\dfrac{t}{%d}=3\\), tức \\(t=%d\\).' % (t * T, N0, k, t, k ** 3, T, 3 * T))

    def ii4(r):
        return pool_tf(r, 'Cho số thực \\(a\\) với \\(0\\lt a\\ne 1\\).', [
            ('Đồ thị hàm số \\(y=a^x\\) nằm phía trên trục hoành', 'Đồ thị hàm số \\(y=a^x\\) cắt trục hoành', 'NB'),
            ('Đồ thị hàm số \\(y=\\log_a x\\) nằm bên phải trục tung', 'Đồ thị hàm số \\(y=\\log_a x\\) nằm phía trên trục hoành', 'NB'),
            ('Hai hàm số \\(y=a^x\\) và \\(y=\\log_a x\\) cùng đồng biến hoặc cùng nghịch biến trên tập xác định của chúng', 'Trong hai hàm số \\(y=a^x\\) và \\(y=\\log_a x\\) luôn có một hàm số đồng biến và một hàm số nghịch biến trên tập xác định', 'TH'),
            ('Nếu hàm số \\(y=a^x\\) đồng biến trên \\(\\mathbb R\\) thì hàm số \\(y=\\left(\\dfrac1a\\right)^x\\) nghịch biến trên \\(\\mathbb R\\)', 'Nếu hàm số \\(y=a^x\\) đồng biến trên \\(\\mathbb R\\) thì hàm số \\(y=\\left(\\dfrac1a\\right)^x\\) cũng đồng biến trên \\(\\mathbb R\\)', 'VD')],
            '\\(a^x\\gt 0\\) với mọi \\(x\\); \\(\\log_a x\\) chỉ xác định khi \\(x\\gt 0\\); cả hai hàm số đồng biến khi \\(a\\gt 1\\), nghịch biến khi \\(0\\lt a\\lt 1\\); \\(a\\gt 1\\) thì \\(0\\lt\\dfrac1a\\lt 1\\).')

    def iii1(r):
        p, q = sorted(r.sample(range(-8, 10), 2))
        if q - p < 2:
            raise ValueError
        return short('Tập xác định của hàm số \\(y=\\log_{2}\\left(%s\\right)\\) có bao nhiêu số nguyên?' % poly([-1, p + q, -p * q]), q - p - 1, 'Số nguyên trong \\((%d;%d)\\).' % (p, q), 'TH')

    def iii2(r):
        a = pick(r, [2, 3]); x = r.randint(2, 5); k = nz(r, -9, 9)
        v = a ** x + k
        if abs(v) > 999:
            raise ValueError
        return short('Cho \\(f(x)=%d^x%+d\\). Tính \\(f(%d)\\).' % (a, k, x), v, '\\(%d^{%d}%+d=%d\\).' % (a, x, k, v), 'TH')

    def iii3(r):
        a = pick(r, [2, 3, 5]); x = r.randint(1, 4); k = r.randint(1, 9)
        y = a ** x
        return short('Đồ thị hàm số \\(y=\\log_{%d}(x%+d)\\) đi qua điểm \\(M(m;%d)\\). Tìm \\(m\\).' % (a, k, x), y - k, '\\(m%+d=%d^{%d}\\).' % (k, a, x), 'TH')

    def iii4(r):
        N = pick(r, [5, 10, 15, 20]); c = nz(r, -N + 1, N - 1)
        return short('Có bao nhiêu số nguyên \\(x\\in[-%d;%d]\\) thuộc tập xác định của hàm số \\(y=\\log(x%+d)\\)?' % (N, N, -c), N - c, '\\(x\\gt %d\\): các số \\(%d,\\dots,%d\\).' % (c, c + 1, N), 'TH')

    def iii5(r):
        N0 = pick(r, [100, 200, 500, 1000]); rr = pick(r, [F(2, 100), F(3, 100), F(5, 100), F(8, 100)]); t = r.randint(2, 12)
        return sa('Số vi khuẩn sau \\(t\\) giờ là \\(N(t)=%d e^{%s t}\\). Tính số vi khuẩn sau \\(%d\\) giờ.' % (N0, num(float(rr)), t), round(N0 * math.exp(float(rr) * t)),
                  '\\(N(%d)=%d e^{%s}\\approx %d\\).' % (t, N0, num(float(rr) * t), round(N0 * math.exp(float(rr) * t))), 'VD')

    def iii6(r):   # thời gian gấp đôi
        rr = F(r.randint(1, 12), 100); k = pick(r, [2, 3, 4, 5])
        v = math.log(k) / float(rr)
        return sa('Số vi khuẩn tăng theo công thức \\(N(t)=N_0 e^{%s t}\\) (\\(t\\) tính bằng giờ). Sau bao nhiêu giờ thì số vi khuẩn gấp %d lần ban đầu?' % (num(float(rr)), k), v,
                  '\\(e^{%s t}=%d\\Leftrightarrow t=\\dfrac{\\ln %d}{%s}\\).' % (num(float(rr)), k, k, num(float(rr))), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 21. Phương trình, bất phương trình mũ và lôgarit
# =====================================================================
@lesson('g11-exp-06')
def _b21():
    def i1(r):     # a^x = b
        a = pick(r, [2, 3, 5, 7]); b = r.randint(2, 20)
        if round(math.log(b, a)) == math.log(b, a):
            raise ValueError
        return mcq(r, 'Nghiệm của phương trình \\(%d^x=%d\\) là' % (a, b), m('x=\\log_{%d} %d' % (a, b)), [m(x) for x in ('x=\\log_{%d} %d' % (b, a), 'x=\\dfrac{%d}{%d}' % (b, a), 'x=%d^{%d}' % (b, a))],
                   '\\(a^x=b\\Leftrightarrow x=\\log_a b\\) \\((b\\gt 0)\\).', 'NB')

    def i2(r):     # a^{x+k} = a^m
        a = pick(r, [2, 3, 5]); k = nz(r, -4, 4); mm = r.randint(1, 4)
        v = mm - k
        return mcq(r, 'Nghiệm của phương trình \\(%d^{x%+d}=%d\\) là' % (a, k, a ** mm), m('x=%d' % v), [m('x=%d' % t) for t in (mm + k, mm, a ** mm - k, -v) if t != v][:3] + [m('x=%d' % (v + 1))],
                   '\\(%d^{x%+d}=%d^{%d}\\Leftrightarrow x%+d=%d\\Leftrightarrow x=%d\\).' % (a, k, a, mm, k, mm, v), 'NB')

    def i3(r):     # log_a(x + c) = b
        a = pick(r, [2, 3, 5]); b = r.randint(1, 3); c = nz(r, -5, 5)
        v = a ** b - c
        return mcq(r, 'Nghiệm của phương trình \\(\\log_{%d}(x%+d)=%d\\) là' % (a, c, b), m('x=%d' % v), [m('x=%d' % t) for t in (a ** b + c, a * b - c, b ** a - c, v + 1) if t != v][:3],
                   '\\(x%+d=%d^{%d}\\Leftrightarrow x=%d\\).' % (c, a, b, v), 'NB')

    def i4(r):     # bpt mũ
        a = pick(r, [2, 3, 5]); k = r.randint(1, 4)
        REV = {'\\gt': '\\lt', '\\ge': '\\le', '\\lt': '\\gt', '\\le': '\\ge'}
        s = pick(r, list(REV)); flip = TF(r)
        base = str(a) if not flip else '\\left(\\dfrac{1}{%d}\\right)' % a
        rhs = a ** k if not flip else '\\dfrac{1}{%d}' % (a ** k)
        sg = s if not flip else s    # (1/a)^x  s  1/a^k  <=>  x  REV[s]... dùng chung: (1/a)^x s (1/a)^k <=> x REV[s] k
        good = 'x%s %d' % (s if not flip else REV[s], k)
        bad = ['x%s %d' % (REV[s] if not flip else s, k), 'x%s %d' % (s, -k), 'x%s %d' % (s if not flip else REV[s], a ** k)]
        return mcq(r, 'Tập nghiệm của bất phương trình \\(%s^x%s %s\\) là tập các số thực \\(x\\) thỏa mãn' % (base, s, rhs), m(good), [m(t) for t in bad],
                   'Đưa về cùng cơ số; cơ số %s nên %s chiều bất đẳng thức.' % ('lớn hơn 1' if not flip else 'thuộc \\((0;1)\\)', 'giữ nguyên' if not flip else 'đổi'), 'NB')

    def i5(r):     # bpt log
        a = pick(r, [2, 3]); k = r.randint(1, 4)
        v = a ** k
        return mcq(r, 'Tập nghiệm của bất phương trình \\(\\log_{%d} x\\lt %d\\) là' % (a, k), m('(0;%d)' % v), [m(x) for x in ('(-\\infty;%d)' % v, '(%d;+\\infty)' % v, '(0;%d)' % (a * k))],
                   'Điều kiện \\(x\\gt 0\\); \\(\\log_{%d} x\\lt %d\\Leftrightarrow x\\lt %d\\).' % (a, k, v), 'NB')

    def i6(r):     # log_a x = log_a b
        a = pick(r, ['2', '3', '\\frac12', '5']); b = r.randint(2, 20)
        return mcq(r, 'Phương trình \\(\\log_{%s}(2x)=\\log_{%s} %d\\) có nghiệm là' % (a, a, 2 * b), m('x=%d' % b), [m('x=%d' % t) for t in (2 * b, 4 * b, b + 2)],
                   '\\(2x=%d\\Leftrightarrow x=%d\\).' % (2 * b, b), 'NB')

    def i7(r):     # cơ số < 1 bpt log
        a = pick(r, ['\\frac12', '\\frac13', '0{,}5']); k = r.randint(1, 3)
        av = {'\\frac12': 2, '\\frac13': 3, '0{,}5': 2}[a]
        v = F(1, av ** k)
        return mcq(r, 'Tập nghiệm của bất phương trình \\(\\log_{%s} x\\gt %d\\) là' % (a, k), m('\\left(0;%s\\right)' % num(v)), [m(x) for x in ('\\left(%s;+\\infty\\right)' % num(v), '\\left(-\\infty;%s\\right)' % num(v), '(0;%d)' % (av ** k))],
                   'Cơ số thuộc \\((0;1)\\) nên \\(0\\lt x\\lt %s\\).' % num(v), 'NB')

    def i8(r):     # a^{f(x)} = a^{g(x)} tổng nghiệm
        p, q = r.sample(range(-4, 6), 2)
        a = pick(r, [2, 3, 5])
        # x^2 - (p+q)x + pq = 0  <=>  a^{x^2+k} = a^{(p+q)x - pq + k}
        k = r.randint(0, 3)
        return mcq(r, 'Tổng các nghiệm của phương trình \\(%d^{%s}=%d^{%s}\\) bằng' % (a, poly([1, 0, k]), a, poly([p + q, -p * q + k])), m(str(p + q)), [m(str(x)) for x in (p * q, -(p + q), p + q + 1, p * q - 1) if x != p + q][:3],
                   'Đưa về \\(%s=0\\), tổng hai nghiệm bằng \\(%d\\).' % (poly([1, -(p + q), p * q]), p + q), 'NB') if p + q not in (p * q,) else (_ for _ in ()).throw(ValueError())

    def i9(r):     # log_a(x^2 - k) = log_a(mx)
        a = pick(r, [2, 3, 5, 7]); u, v = sorted(r.sample(range(1, 9), 2), reverse=True)
        k, mm = u * v, u - v
        mx = '%sx' % ('' if mm == 1 else mm)
        return mcq(r, 'Nghiệm của phương trình \\(\\log_{%d}(x^2-%d)=\\log_{%d}%s\\) là' % (a, k, a, mx if mm == 1 else '(%s)' % mx), m('x=%d' % u), [m(t) for t in ('x=-%d' % v, 'x=%d\\text{ hoặc }x=-%d' % (u, v), 'x=%d' % (u + 1))],
                   'Điều kiện \\(x\\gt 0\\) và \\(x^2-%d\\gt 0\\); \\(x^2-%d=%s\\Leftrightarrow x=%d\\) (nhận) hoặc \\(x=-%d\\) (loại).' % (k, k, mx, u, v), 'TH')

    def i10(r):    # log_2 x + log_2(x - k) = m
        b, k, x0, val, mm = log_eq(r)
        return mcq(r, 'Nghiệm của phương trình \\(\\log_{%d} x+\\log_{%d}(x-%d)=%d\\) là' % (b, b, k, mm), m('x=%d' % x0), [m(t) for t in ('x=%d' % (k - x0), 'x=%d' % (x0 + 1), 'x=%d\\text{ hoặc }x=%d' % (x0, k - x0) if k - x0 != 0 else 'x=%d' % (x0 + 2))],
                   'Điều kiện \\(x\\gt %d\\); \\(x(x-%d)=%d\\) có nghiệm \\(x=%d\\) (nhận) và \\(x=%d\\) (loại).' % (k, k, val, x0, k - x0), 'TH')

    def i11(r):    # số nghiệm nguyên bpt log
        a = pick(r, [2, 3]); k = r.randint(1, 3); c = r.randint(-3, 3)
        hi = a ** k - c   # log_a(x + c) <= k  <=> -c < x <= a^k - c
        n_ = hi - (-c)
        return mcq(r, 'Bất phương trình \\(\\log_{%d}(x%+d)\\le %d\\) có bao nhiêu nghiệm nguyên?' % (a, c, k) if c else 'Bất phương trình \\(\\log_{%d} x\\le %d\\) có bao nhiêu nghiệm nguyên?' % (a, k),
                   m(str(n_)), [m(str(x)) for x in (n_ + 1, n_ - 1, n_ + 2)],
                   '\\(%d\\lt x\\le %d\\): có \\(%d\\) số nguyên.' % (-c, hi, n_), 'TH')

    def i12(r):    # bpt mũ bậc hai
        p, q = sorted(r.sample(range(-4, 6), 2))
        a = pick(r, [2, 3])
        n_ = q - p + 1
        return mcq(r, 'Bất phương trình \\(%d^{%s}\\le 1\\) có bao nhiêu nghiệm nguyên?' % (a, poly([1, -(p + q), p * q])), m(str(n_)), [m(str(x)) for x in (n_ - 1, n_ + 1, n_ - 2 if n_ > 2 else n_ + 2)],
                   '\\(%s\\le 0\\Leftrightarrow %d\\le x\\le %d\\).' % (poly([1, -(p + q), p * q]), p, q), 'TH')

    def ii1(r):    # a^{x^2 - sx + p + c} = a^c
        a = pick(r, [2, 3]); u, v = r.sample(range(-3, 6), 2); c = r.randint(1, 3)
        s, p = u + v, u * v
        f = poly([1, -s, p + c])
        return pool_tf(r, 'Cho phương trình \\(%d^{%s}=%d\\) (1).' % (a, f, a ** c), [
            ('Phương trình (1) tương đương với \\(%s=%d\\)' % (f, c), 'Phương trình (1) tương đương với \\(%s=%d\\)' % (f, a ** c if a ** c != c else c + 1), 'NB'),
            ('\\(x=%d\\) là một nghiệm của (1)' % u, '\\(x=%d\\) là một nghiệm của (1)' % next(t for t in range(u + 1, u + 4) if t != v), 'NB'),
            ('Tổng các nghiệm của (1) bằng \\(%d\\)' % s, 'Tổng các nghiệm của (1) bằng \\(%d\\)' % (-s if s else 1), 'TH'),
            ('Tích các nghiệm của (1) bằng \\(%d\\)' % p, 'Tích các nghiệm của (1) bằng \\(%d\\)' % (p + c), 'VD')],
            '\\(%d=%d^{%d}\\) nên (1) tương đương với \\(%s=0\\), có hai nghiệm \\(x=%d\\) và \\(x=%d\\).' % (a ** c, a, c, poly([1, -s, p]), u, v))

    def ii2(r):
        b, k, x0, val, mm = log_eq(r)
        return pool_tf(r, 'Cho phương trình \\(\\log_{%d} x+\\log_{%d}(x-%d)=%d\\) (1).' % (b, b, k, mm), [
            ('Điều kiện xác định của (1) là \\(x\\gt %d\\)' % k, 'Điều kiện xác định của (1) là \\(x\\gt 0\\)', 'NB'),
            ('Với điều kiện xác định, (1) tương đương \\(x(x-%d)=%d\\)' % (k, val), 'Với điều kiện xác định, (1) tương đương \\(x+x-%d=%d\\)' % (k, val), 'NB'),
            ('\\(x=%d\\) là một nghiệm của (1)' % x0, '\\(x=%d\\) là một nghiệm của (1)' % (k - x0), 'TH'),
            ('Phương trình (1) có đúng một nghiệm', 'Phương trình (1) có hai nghiệm phân biệt', 'VD')],
            '\\(x^2-%dx-%d=0\\) có nghiệm \\(x=%d\\) (nhận) và \\(x=%d\\) (loại vì không thỏa \\(x\\gt %d\\)).' % (k, val, x0, k - x0, k))

    def ii3(r):    # lãi kép / thời gian
        rate = pick(r, [6, 7, 8]); P = pick(r, [100, 200]); goal = pick(r, [F(3, 2), 2])
        n_ = next(n for n in range(1, 200) if (1 + rate / 100) ** n >= float(goal))
        return pool_tf(r, 'Một người gửi \\(%d\\) triệu đồng với lãi suất \\(%d\\%%\\)/năm theo hình thức lãi kép. Gọi \\(n\\) là số năm gửi.' % (P, rate), [
            ('Số tiền sau \\(n\\) năm là \\(%d\\cdot %s^n\\) triệu đồng' % (P, dc(1 + rate / 100)), 'Số tiền sau \\(n\\) năm là \\(%d\\cdot %s\\cdot n\\) triệu đồng' % (P, dc(1 + rate / 100)), 'NB'),
            ('Điều kiện để số tiền đạt \\(%s\\) triệu đồng là \\(%s^n\\ge %s\\)' % (num(P * goal), dc(1 + rate / 100), num(goal)), 'Điều kiện để số tiền đạt \\(%s\\) triệu đồng là \\(%s^n\\le %s\\)' % (num(P * goal), dc(1 + rate / 100), num(goal)), 'NB'),
            ('\\(n\\ge\\log_{%s} %s\\)' % (dc(1 + rate / 100), num(goal)), '\\(n\\ge\\log_{%s} %s\\)' % (num(goal), dc(1 + rate / 100)), 'TH'),
            ('Cần gửi ít nhất \\(%d\\) năm' % n_, 'Cần gửi ít nhất \\(%d\\) năm' % (n_ + 1), 'VD')],
            '\\(\\log_{%s} %s\\approx %s\\) nên \\(n_{\\min}=%d\\).' % (dc(1 + rate / 100), num(goal), ('%.2f' % math.log(float(goal), 1 + rate / 100)).replace('.', '{,}'), n_))

    def ii4(r):
        a = pick(r, [2, 3]); k = r.randint(1, 3); c = r.randint(1, 3)
        hi = a ** k - c
        n_ = hi + c
        return pool_tf(r, 'Cho bất phương trình \\(\\log_{%d}(x+%d)\\le %d\\) (1).' % (a, c, k), [
            ('Điều kiện xác định của (1) là \\(x\\gt %d\\)' % (-c), 'Điều kiện xác định của (1) là \\(x\\ge %d\\)' % (-c), 'NB'),
            ('(1) tương đương \\(x+%d\\le %d\\) (với điều kiện)' % (c, a ** k), '(1) tương đương \\(x+%d\\le %d\\) (với điều kiện)' % (c, a * k if a * k != a ** k else a ** k + 1), 'NB'),
            ('Tập nghiệm của (1) là \\((%d;%d]\\)' % (-c, hi), 'Tập nghiệm của (1) là \\((-\\infty;%d]\\)' % hi, 'TH'),
            ('(1) có \\(%d\\) nghiệm nguyên' % n_, '(1) có \\(%d\\) nghiệm nguyên' % (n_ + 1), 'VD')],
            '\\(0\\lt x+%d\\le %d\\Leftrightarrow %d\\lt x\\le %d\\).' % (c, a ** k, -c, hi))

    def iii1(r):
        a = pick(r, [2, 3, 5]); k = nz(r, -5, 5); mm = r.randint(1, 4)
        return short('Tìm nghiệm của phương trình \\(%d^{x%+d}=%d\\).' % (a, k, a ** mm), mm - k, '\\(x%+d=%d\\).' % (k, mm), 'TH')

    def iii2(r):   # đưa về cùng cơ số
        a = pick(r, [2, 3]); p, q = r.sample([1, 2, 3], 2); b, d = nz(r, -5, 5), nz(r, -5, 5)
        x0 = F(q * d - p * b, p - q)
        if x0.denominator != 1 or abs(x0) > 20:
            raise ValueError
        return short('Tìm nghiệm của phương trình \\(%d^{x%+d}=%d^{x%+d}\\).' % (a ** p, b, a ** q, d), int(x0),
                     'Đưa về cơ số \\(%d\\): \\(%s=%s\\Leftrightarrow x=%d\\).' % (a, poly([p, p * b]), poly([q, q * d]), x0), 'TH')

    def iii3(r):
        a = pick(r, [2, 3]); k = r.randint(1, 4); c = r.randint(-3, 3)
        return short('Bất phương trình \\(\\log_{%d}(x%+d)\\le %d\\) có bao nhiêu nghiệm nguyên?' % (a, c, k) if c else 'Bất phương trình \\(\\log_{%d} x\\le %d\\) có bao nhiêu nghiệm nguyên?' % (a, k),
                     a ** k, '\\(%d\\lt x\\le %d\\).' % (-c, a ** k - c), 'TH')

    def iii4(r):
        a = pick(r, [2, 3, 5]); b = r.randint(1, 3); c = nz(r, -9, 9)
        return short('Giải phương trình \\(\\log_{%d}(x%+d)=%d\\).' % (a, c, b), a ** b - c, '\\(x=%d^{%d}%+d\\).' % (a, b, -c), 'TH')

    def iii5(r):
        rate = pick(r, [5, 6, 7, 8, 9]); goal = pick(r, [F(3, 2), 2, F(5, 2), 3])
        n_ = next(n for n in range(1, 300) if (1 + rate / 100) ** n >= float(goal))
        return short('Gửi tiết kiệm với lãi suất \\(%d\\%%\\)/năm theo hình thức lãi kép. Sau ít nhất bao nhiêu năm số tiền đạt ít nhất \\(%s\\) lần số tiền gửi?' % (rate, num(goal)), n_,
                     '\\(n\\ge\\log_{%s} %s\\approx %s\\).' % (dc(1 + rate / 100), num(goal), ('%.2f' % math.log(float(goal), 1 + rate / 100)).replace('.', '{,}')), 'VD')

    def iii6(r):
        p, q = sorted(r.sample(range(-5, 7), 2))
        a = pick(r, [2, 3])
        return short('Bất phương trình \\(\\left(\\dfrac{1}{%d}\\right)^{%s}\\ge 1\\) có bao nhiêu nghiệm nguyên?' % (a, poly([1, -(p + q), p * q])), q - p + 1,
                     'Cơ số thuộc \\((0;1)\\) nên \\(%s\\le 0\\Leftrightarrow %d\\le x\\le %d\\).' % (poly([1, -(p + q), p * q]), p, q), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
