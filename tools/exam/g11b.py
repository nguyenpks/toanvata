# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK1, Chương II (Dãy số, cấp số cộng, cấp số nhân – Bài 5–7)
và Chương III (Mẫu số liệu ghép nhóm – Bài 8–9). Dạng câu bám đề cương ôn tập HK1; số liệu do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, fit4, poly
from g12 import lesson
from g12d import G, vtable, dec

TF = lambda r: r.random() < .5


def tv(r, right, wrong):
    """giá trị hiển thị trong ý đúng/sai và tính đúng/sai (so sánh thật, tránh trùng ngẫu nhiên)"""
    s = right if TF(r) else wrong
    try:
        same = abs(float(s) - float(right)) < 1e-12
    except (TypeError, ValueError):
        same = s == right
    return s, same


def ex(v, a):
    return abs(float(v) - float(a.replace(',', '.'))) < 1e-9


def sa(q, v, sol, lv, unit=''):
    """câu trả lời ngắn, tự thêm lời dặn làm tròn khi cần"""
    a, w = fit4(float(v))
    if not ex(v, a):
        q = q.rstrip('.?') + ' (làm tròn kết quả đến %s)%s' % (w, '?' if q.rstrip().endswith('?') else '.')
    return short(q, a, sol, lv)


def seq(xs):
    return '; '.join(num(x) for x in xs)


def frac_n(a, b, c, d):
    """(an+b)/(cn+d) dạng TeX"""
    return '\\dfrac{%s}{%s}' % (poly([a, b], 'n'), poly([c, d], 'n'))


# =====================================================================
# Bài 5. Dãy số
# =====================================================================
FORMS = [  # (TeX, hàm, tăng/giảm/không, bị chặn?)
    ('2n+1', lambda n: 2 * n + 1, 'tăng', False), ('3-n', lambda n: 3 - n, 'giảm', False), ('n^2', lambda n: n * n, 'tăng', False),
    ('\\dfrac{1}{n}', lambda n: F(1, n), 'giảm', True), ('(-1)^n', lambda n: (-1) ** n, 'không', True), ('\\dfrac{n}{n+1}', lambda n: F(n, n + 1), 'tăng', True),
    ('-n^2', lambda n: -n * n, 'giảm', False), ('2^n', lambda n: 2 ** n, 'tăng', False), ('\\dfrac{(-1)^n}{n}', lambda n: F((-1) ** n, n), 'không', True),
    ('\\dfrac{1}{2^n}', lambda n: F(1, 2 ** n), 'giảm', True), ('\\sqrt{n}', lambda n: math.sqrt(n), 'tăng', False), ('5-\\dfrac{1}{n}', lambda n: 5 - F(1, n), 'tăng', True)]


@lesson('g11-sequences-01')
def _b5():
    def i1(r):
        a, b, c, d = nz(r, -4, 5), r.randint(-6, 6), r.randint(1, 3), r.randint(-2, 4)
        k = r.randint(2, 9)
        if c * k + d == 0:
            raise ValueError
        v = F(a * k + b, c * k + d)
        return mcq(r, 'Cho dãy số \\((u_n)\\) với \\(u_n=%s\\). Số hạng \\(u_{%d}\\) bằng' % (frac_n(a, b, c, d), k), m(num(v)),
                   [m(num(x)) for x in (F(a * (k + 1) + b, c * (k + 1) + d) if c * (k + 1) + d else v + 2, F(a * (k - 1) + b, c * (k - 1) + d) if c * (k - 1) + d else v + 3, v + 1, F(a + b, c + d) if c + d else -v)],
                   '\\(u_{%d}=\\dfrac{%d\\cdot%d%+d}{%d\\cdot%d%+d}=%s\\).' % (k, a, k, b, c, k, d, num(v)), 'NB')

    def i2(r):
        a, b, c = nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5)
        f = lambda n: a * n * n + b * n + c
        good = [f(n) for n in range(1, 5)]
        bad = [[f(n) for n in range(0, 4)], [f(n) + 1 for n in range(1, 5)], [a * n * n - b * n + c for n in range(1, 5)]]
        return mcq(r, 'Bốn số hạng đầu của dãy số \\(u_n=%s\\) là' % poly([a, b, c], 'n'), m(seq(good)), [m(seq(x)) for x in bad], 'Thay \\(n=1,2,3,4\\).', 'NB')

    def i3(r):
        u1, b, c = r.randint(-4, 5), nz(r, -3, 3), r.randint(-4, 4)
        us = [u1]
        for _ in range(4):
            us.append(b * us[-1] + c)
        k = r.randint(3, 5)
        return mcq(r, 'Cho dãy số \\((u_n)\\) xác định bởi \\(u_1=%d\\) và \\(u_{n+1}=%s\\) với \\(n\\ge 1\\). Số hạng \\(u_{%d}\\) bằng' % (u1, poly([b, c], 'u_n'), k), m(str(us[k - 1])),
                   [m(str(x)) for x in (us[k], us[k - 2], us[k - 1] + c, us[k - 1] - 1)], 'Tính lần lượt: ' + ', '.join('\\(u_%d=%d\\)' % (i + 1, x) for i, x in enumerate(us[:k])) + '.', 'NB')

    def i4(r):
        want = pick(r, ['tăng', 'giảm'])
        good = pick(r, [f for f in FORMS if f[2] == want])
        bad = r.sample([f for f in FORMS if f[2] != want], 3)
        return mcq(r, 'Dãy số nào sau đây là dãy số %s?' % want, m('u_n=' + good[0]), [m('u_n=' + f[0]) for f in bad],
                   'Xét hiệu \\(u_{n+1}-u_n\\) (hoặc tính vài số hạng đầu): dãy \\(u_n=%s\\) là dãy số %s.' % (good[0], want), 'NB')

    def i5(r):
        if TF(r):
            good = pick(r, [f for f in FORMS if f[3]])
            bad = r.sample([f for f in FORMS if not f[3]], 3)
            return mcq(r, 'Dãy số nào sau đây bị chặn?', m('u_n=' + good[0]), [m('u_n=' + f[0]) for f in bad], 'Dãy \\(u_n=%s\\) bị chặn cả trên và dưới.' % good[0], 'NB')
        good = pick(r, [f for f in FORMS if not f[3] and f[2] == 'tăng'])
        bad = r.sample([f for f in FORMS if f[3]], 3)
        return mcq(r, 'Dãy số nào sau đây không bị chặn trên?', m('u_n=' + good[0]), [m('u_n=' + f[0]) for f in bad], 'Dãy \\(u_n=%s\\) tăng lên vô hạn.' % good[0], 'NB')

    def i6(r):
        a, b = r.randint(2, 7), r.randint(-6, 6)
        n = r.randint(8, 60)
        v = a * n + b
        return mcq(r, 'Cho dãy số \\(u_n=%s\\). Số \\(%d\\) là số hạng thứ mấy của dãy?' % (poly([a, b], 'n'), v), m(str(n)), [m(str(x)) for x in (n + 1, n - 1, v // a, n + 2) if x != n],
                   '\\(%s=%d\\Leftrightarrow n=%d\\).' % (poly([a, b], 'n'), v, n), 'NB')

    def i7(r):
        k = r.randint(1, 3)
        T = [('n^2', [n * n for n in range(1, 6)]), ('2^n', [2 ** n for n in range(1, 6)]), ('\\dfrac{n}{n+1}', [F(n, n + 1) for n in range(1, 6)]),
             ('2n-1', [2 * n - 1 for n in range(1, 6)]), ('(-1)^n n', [(-1) ** n * n for n in range(1, 6)]), ('3^{n-1}', [3 ** (n - 1) for n in range(1, 6)]),
             ('\\dfrac{1}{n}', [F(1, n) for n in range(1, 6)]), ('n^2+1', [n * n + 1 for n in range(1, 6)])]
        good = pick(r, T)
        bad = r.sample([t for t in T if t[0] != good[0]], 3)
        return mcq(r, 'Dãy số có năm số hạng đầu là \\(%s;\\dots\\) có thể có số hạng tổng quát là' % seq(good[1]), m('u_n=' + good[0]), [m('u_n=' + t[0]) for t in bad],
                   'Kiểm tra với \\(n=1,2,\\dots,5\\).', 'NB')

    def i8(r):     # dãy truy hồi: số hạng đầu
        u1, u2 = r.randint(1, 4), r.randint(1, 5)
        us = [u1, u2]
        for _ in range(4):
            us.append(us[-1] + us[-2])
        k = r.randint(4, 6)
        return mcq(r, 'Cho dãy số \\(u_1=%d\\), \\(u_2=%d\\), \\(u_{n+2}=u_{n+1}+u_n\\) \\((n\\ge 1)\\). Số hạng \\(u_{%d}\\) bằng' % (u1, u2, k), m(str(us[k - 1])),
                   [m(str(x)) for x in (us[k], us[k - 2], us[k - 1] + 1)], 'Tính lần lượt: ' + ', '.join('\\(%d\\)' % x for x in us[:k]) + '.', 'NB')

    def i9(r):     # tính đơn điệu (an+b)/(n+c)
        a, b, c = nz(r, -5, 5), r.randint(-6, 6), r.randint(1, 5)
        if a * c - b == 0:
            raise ValueError
        inc = a * c - b > 0
        return mcq(r, 'Dãy số \\(u_n=%s\\) là' % frac_n(a, b, 1, c), 'dãy số %s' % ('tăng' if inc else 'giảm'),
                   ['dãy số %s' % x for x in ('giảm' if inc else 'tăng', 'không tăng, không giảm', 'không đổi')],
                   '\\(u_{n+1}-u_n=\\dfrac{%d}{(n+%d)(n+%d)}\\) %s.' % (a * c - b, c + 1, c, '\\(\\gt 0\\)' if inc else '\\(\\lt 0\\)'), 'TH')

    def i10(r):    # bị chặn
        a, b, c = r.randint(1, 5), r.randint(-6, 6), r.randint(1, 4)
        if a * c - b == 0:
            raise ValueError
        u1 = F(a + b, 1 + c)
        lo, hi = (u1, F(a)) if a * c - b > 0 else (F(a), u1)
        good = '%s%s u_n%s %s' % (num(lo), '\\le' if lo == u1 else '\\lt', '\\lt' if hi == a else '\\le', num(hi))
        bad = ['%s\\le u_n\\le %s' % (num(lo - 1), num(lo)), 'u_n\\gt %s' % num(hi), 'u_n\\le %s' % num(lo - 1)]
        return mcq(r, 'Với mọi \\(n\\ge 1\\), dãy số \\(u_n=%s\\) thỏa mãn' % frac_n(a, b, 1, c), m(good), [m(x) for x in bad],
                   '\\(u_n=%d+\\dfrac{%d}{n+%d}\\); dãy %s, \\(u_1=%s\\) và \\(u_n\\) dần tới \\(%d\\) nhưng không bằng \\(%d\\).' % (a, b - a * c, c, 'tăng' if a * c - b > 0 else 'giảm', num(u1), a, a), 'TH')

    def i11(r):    # tổng k số hạng đầu
        a, b = nz(r, -3, 4), r.randint(-5, 5)
        k = r.randint(3, 6)
        S = sum(a * n * n + b for n in range(1, k + 1))
        return mcq(r, 'Cho dãy số \\(u_n=%s\\). Tổng \\(%d\\) số hạng đầu của dãy bằng' % (poly([a, 0, b], 'n'), k), m(str(S)),
                   [m(str(x)) for x in (S - (a * k * k + b), S + a * (k + 1) ** 2 + b, a * k * k + b, S + 1)], 'Cộng: ' + '+'.join('(%d)' % (a * n * n + b) for n in range(1, k + 1)) + '\\(=%d\\).' % S if False else 'Tính từng số hạng rồi cộng được \\(%d\\).' % S, 'TH')

    def i12(r):    # u_{n+1} = u_n + f(n)
        u1, a, b = r.randint(-3, 5), nz(r, -3, 3), r.randint(-3, 3)
        us = [u1]
        for n in range(1, 6):
            us.append(us[-1] + a * n + b)
        k = r.randint(4, 6)
        return mcq(r, 'Cho dãy số \\(u_1=%d\\), \\(u_{n+1}=u_n%s\\) với \\(n\\ge1\\). Giá trị của \\(u_{%d}\\) là' % (u1, ('+' if (a > 0) else '') + poly([a, b], 'n') if True else '', k), m(str(us[k - 1])),
                   [m(str(x)) for x in (us[k], us[k - 2], us[k - 1] + a)], 'Lần lượt: ' + ', '.join('\\(u_%d=%d\\)' % (i + 1, x) for i, x in enumerate(us[:k])) + '.', 'TH')

    def ii1(r):
        a, b, c = r.randint(2, 6), r.randint(-6, 6), r.randint(1, 4)
        if a * c - b <= 0:
            raise ValueError
        u1 = F(a + b, 1 + c)
        T = r.randint(10, 30)
        # số số hạng trong T số hạng đầu lớn hơn ngưỡng
        th = F(a) - F(a * c - b, 10 + c)
        cnt = sum(1 for n in range(1, T + 1) if F(a * n + b, n + c) > th)
        A = tv(r, u1, u1 + 1)
        B = TF(r)
        C = TF(r)
        D = tv(r, cnt, cnt + 1)
        return tf('Cho dãy số \\((u_n)\\) với \\(u_n=%s\\).' % frac_n(a, b, 1, c),
                  [('\\(u_1=%s\\).' % num(A[0]), A[1], 'NB'), ('\\((u_n)\\) là dãy số %s.' % ('tăng' if B else 'giảm'), B, 'NB'),
                   ('\\(u_n\\lt %d\\) với mọi \\(n\\ge 1\\).' % (a if C else a - 1), C or u1 >= a - 1 and False, 'TH'),
                   ('Trong \\(%d\\) số hạng đầu, có đúng \\(%d\\) số hạng lớn hơn \\(%s\\).' % (T, D[0], num(th)), D[1], 'VD')],
                  '\\(u_n=%d-\\dfrac{%d}{n+%d}\\) nên dãy tăng và \\(u_n\\lt %d\\). \\(u_n\\gt %s\\Leftrightarrow n\\gt 10\\); có \\(%d\\) số hạng.' % (a, a * c - b, c, a, num(th), cnt))

    def ii2(r):    # truy hồi
        u1, q, c = r.randint(1, 4), pick(r, [2, 3]), r.randint(-2, 3)
        us = [u1]
        for _ in range(6):
            us.append(q * us[-1] + c)
        A = tv(r, us[1], us[1] + 1)
        B = tv(r, us[3], us[4])
        inc = all(us[i + 1] > us[i] for i in range(6))
        C = TF(r)
        S = sum(us[:5])
        D = tv(r, S, S - us[4])
        return tf('Cho dãy số \\((u_n)\\) xác định bởi \\(u_1=%d\\), \\(u_{n+1}=%s\\) với \\(n\\ge 1\\).' % (u1, poly([q, c], 'u_n')),
                  [('\\(u_2=%d\\).' % A[0], A[1], 'NB'), ('\\(u_4=%d\\).' % B[0], B[1], 'NB'),
                   ('Năm số hạng đầu của dãy là \\(%s\\).' % seq(us[:5] if C else us[1:6]), C, 'TH'),
                   ('Tổng năm số hạng đầu của dãy bằng \\(%d\\).' % D[0], D[1], 'VD')],
                  'Năm số hạng đầu: \\(%s\\); tổng bằng \\(%d\\).' % (seq(us[:5]), S))

    def ii3(r):    # tiết kiệm
        a, d = r.randint(2, 10) * 100, r.randint(1, 5) * 50
        k = r.randint(6, 12)
        un = lambda n: a + (n - 1) * d
        S = sum(un(n) for n in range(1, k + 1))
        A = tv(r, un(2), un(2) + d)
        B = TF(r)
        C = tv(r, un(k), un(k) - d)
        D = tv(r, S, S - un(k))
        return tf('Bạn An để dành tiền: tháng thứ nhất để dành \\(%d\\) nghìn đồng, mỗi tháng sau để dành nhiều hơn tháng liền trước \\(%d\\) nghìn đồng. Gọi \\(u_n\\) (nghìn đồng) là số tiền để dành trong tháng thứ \\(n\\).' % (a, d),
                  [('\\(u_2=%d\\).' % A[0], A[1], 'NB'), ('\\(u_n=%s\\).' % (poly([d, a - d], 'n') if B else poly([d, a], 'n')), B, 'NB'),
                   ('Số tiền để dành trong tháng thứ \\(%d\\) là \\(%d\\) nghìn đồng.' % (k, C[0]), C[1], 'TH'),
                   ('Sau \\(%d\\) tháng, tổng số tiền để dành được là \\(%d\\) nghìn đồng.' % (k, D[0]), D[1], 'VD')],
                  '\\(u_n=%d+(n-1)\\cdot %d\\); \\(u_{%d}=%d\\); tổng \\(%d\\) tháng bằng \\(%d\\).' % (a, d, k, un(k), k, S))

    def ii4(r):    # u_n = n² − kn + c
        k, c = r.randint(5, 12), r.randint(-6, 10)
        u = lambda n: n * n - k * n + c
        nmin = min(range(1, 30), key=lambda n: (u(n), n))
        neg = sum(1 for n in range(1, 40) if u(n) < 0)
        A = tv(r, u(1), u(1) + 1)
        B = TF(r)
        C = tv(r, u(nmin), u(nmin) - 1)
        D = tv(r, neg, neg + 1)
        return tf('Cho dãy số \\(u_n=%s\\).' % poly([1, -k, c], 'n'),
                  [('\\(u_1=%d\\).' % A[0], A[1], 'NB'), ('\\(u_{%d}%s u_{%d}\\).' % (k + 1, '\\gt' if B else '\\lt', k), B, 'NB'),
                   ('Số hạng nhỏ nhất của dãy bằng \\(%d\\).' % C[0], C[1], 'TH'), ('Dãy có đúng \\(%d\\) số hạng âm.' % D[0], D[1], 'VD')],
                  '\\(u_{n+1}-u_n=2n+1-%d\\); số hạng nhỏ nhất \\(u_{%d}=%d\\); số hạng âm: \\(%d\\).' % (k, nmin, u(nmin), neg))

    def iii1(r):
        a, b, c, d = nz(r, -5, 5), r.randint(-9, 9), r.randint(1, 3), r.randint(-2, 6)
        k = r.randint(3, 20)
        if c * k + d == 0:
            raise ValueError
        v = F(a * k + b, c * k + d)
        return sa('Cho dãy số \\(u_n=%s\\). Tính \\(u_{%d}\\).' % (frac_n(a, b, c, d), k), v, '\\(u_{%d}=%s\\).' % (k, num(v)), 'TH')

    def iii2(r):
        a, b, c = r.randint(1, 3), r.randint(-5, 5), r.randint(-10, 10)
        n = r.randint(4, 25)
        v = a * n * n + b * n + c
        if n <= 0 or any(a * x * x + b * x + c == v for x in range(1, 40) if x != n):
            raise ValueError
        return short('Cho dãy số \\(u_n=%s\\). Số \\(%d\\) là số hạng thứ mấy của dãy?' % (poly([a, b, c], 'n'), v), n, 'Giải \\(%s=%d\\) với \\(n\\) nguyên dương được \\(n=%d\\).' % (poly([a, b, c], 'n'), v, n), 'TH')

    def iii3(r):
        u1, a, b = r.randint(-3, 5), nz(r, -3, 3), r.randint(-3, 3)
        us = [u1]
        for n in range(1, 12):
            us.append(us[-1] + a * n + b)
        k = r.randint(6, 10)
        return short('Cho dãy số \\(u_1=%d\\), \\(u_{n+1}=u_n%s\\) \\((n\\ge 1)\\). Tính \\(u_{%d}\\).' % (u1, ('+' if a > 0 else '') + poly([a, b], 'n'), k), us[k - 1],
                     'Tính lần lượt các số hạng: ' + ', '.join(str(x) for x in us[:k]) + '.', 'TH')

    def iii4(r):
        a, b, c = nz(r, -2, 3), r.randint(-4, 4), r.randint(-4, 4)
        k = r.randint(4, 8)
        S = sum(a * n * n + b * n + c for n in range(1, k + 1))
        return short('Cho dãy số \\(u_n=%s\\). Tính tổng \\(%d\\) số hạng đầu của dãy.' % (poly([a, b, c], 'n'), k), S, 'Cộng \\(u_1+u_2+\\dots+u_{%d}=%d\\).' % (k, S), 'TH')

    def iii5(r):   # số hạng nguyên
        a, c = r.randint(1, 5), r.randint(1, 4)
        p = pick(r, [6, 8, 10, 12, 18, 20, 24, 30, 36])
        b = a * c + p
        N = r.randint(20, 60)
        cnt = sum(1 for n in range(1, N + 1) if (a * n + b) % (n + c) == 0)
        return short('Cho dãy số \\(u_n=%s\\). Trong \\(%d\\) số hạng đầu của dãy, có bao nhiêu số hạng là số nguyên?' % (frac_n(a, b, 1, c), N), cnt,
                     '\\(u_n=%d+\\dfrac{%d}{n+%d}\\) nguyên khi \\(n+%d\\) là ước của \\(%d\\) với \\(1\\le n\\le %d\\); có \\(%d\\) số hạng.' % (a, p, c, c, p, N, cnt), 'VD')

    def iii6(r):   # số hạng nhỏ nhất
        k, c = r.randint(5, 21), r.randint(-20, 20)
        u = lambda n: n * n - k * n + c
        v = min(u(n) for n in range(1, 40))
        return short('Tìm số hạng nhỏ nhất của dãy số \\(u_n=%s\\).' % poly([1, -k, c], 'n'), v,
                     '\\(u_n=\\left(n-%s\\right)^2%s%s\\); số hạng nhỏ nhất đạt tại số nguyên \\(n\\) gần \\(%s\\) nhất: \\(%d\\).' % (num(F(k, 2)), '+' if c - F(k * k, 4) >= 0 else '', num(c - F(k * k, 4)), num(F(k, 2)), v), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 6. Cấp số cộng
# =====================================================================
def ap(u1, d, n):
    return [u1 + i * d for i in range(n)]


@lesson('g11-sequences-02')
def _b6():
    def i1(r):
        u1, d = r.randint(-5, 9), nz(r, -5, 5)
        good = ap(u1, d, 5)
        q = pick(r, [2, 3])
        bad = [[u1 * q ** i for i in range(5)] if u1 else [q ** i for i in range(5)], [u1 + i * i for i in range(5)], good[:3] + [good[3] + 1, good[4] + 1]]
        return mcq(r, 'Dãy số nào sau đây là một cấp số cộng?', m(seq(good)), [m(seq(x)) for x in bad], 'Hiệu hai số hạng liên tiếp không đổi, bằng \\(%d\\).' % d, 'NB')

    def i2(r):
        u1, d = r.randint(-9, 9), nz(r, -7, 7)
        xs = ap(u1, d, 4)
        return mcq(r, 'Công sai của cấp số cộng \\(%s;\\dots\\) là' % seq(xs), m(str(d)), [m(str(x)) for x in (-d, u1, xs[1], 2 * d) if x != d],
                   '\\(d=u_2-u_1=%d-(%d)=%d\\).' % (xs[1], u1, d), 'NB')

    def i3(r):
        u1, d = r.randint(-10, 10), nz(r, -6, 6)
        k = r.randint(5, 30)
        v = u1 + (k - 1) * d
        return mcq(r, 'Cho cấp số cộng \\((u_n)\\) có \\(u_1=%d\\) và công sai \\(d=%d\\). Số hạng \\(u_{%d}\\) bằng' % (u1, d, k), m(str(v)),
                   [m(str(x)) for x in (u1 + k * d, u1 + (k - 2) * d, u1 * k + d, k * d)], '\\(u_{%d}=u_1+%d d=%d\\).' % (k, k - 1, v), 'NB')

    def i4(r):
        T = '\\dfrac{n(u_1+u_n)}{2}'
        T2 = '\\dfrac{n\\left[2u_1+(n-1)d\\right]}{2}'
        W = ['\\dfrac{n(u_1+u_n)}{4}', 'n(u_1+u_n)', '\\dfrac{n\\left[u_1+(n-1)d\\right]}{2}', '\\dfrac{(n-1)(u_1+u_n)}{2}', '\\dfrac{n\\left[2u_1+nd\\right]}{2}']
        return mcq(r, 'Cho cấp số cộng \\((u_n)\\) có số hạng đầu \\(u_1\\), công sai \\(d\\). Tổng \\(S_n\\) của \\(n\\) số hạng đầu bằng', m(pick(r, [T, T2])), [m(x) for x in r.sample(W, 3)],
                   'Công thức tổng \\(n\\) số hạng đầu của cấp số cộng.', 'NB')

    def i5(r):
        T = 'u_n=u_1+(n-1)d'
        W = ['u_n=u_1+nd', 'u_n=u_1\\cdot d^{n-1}', 'u_n=u_1-(n-1)d', 'u_n=(u_1+d)n']
        if TF(r):
            return mcq(r, 'Cho cấp số cộng \\((u_n)\\) có số hạng đầu \\(u_1\\), công sai \\(d\\). Số hạng tổng quát là', m(T), [m(x) for x in r.sample(W, 3)], 'Công thức số hạng tổng quát của cấp số cộng.', 'NB')
        W2 = ['u_{k}=\\dfrac{u_{k-1}\\cdot u_{k+1}}{2}', 'u_{k}=u_{k-1}+u_{k+1}', 'u_k^2=u_{k-1}u_{k+1}', 'u_{k}=\\dfrac{u_{k-1}-u_{k+1}}{2}']
        return mcq(r, 'Ba số hạng liên tiếp \\(u_{k-1}, u_k, u_{k+1}\\) của một cấp số cộng thỏa mãn', m('u_k=\\dfrac{u_{k-1}+u_{k+1}}{2}'), [m(x) for x in r.sample(W2, 3)],
                   'Tính chất ba số hạng liên tiếp của cấp số cộng.', 'NB')

    def i6(r):
        a, d = r.randint(-10, 10), nz(r, -8, 8)
        x = a + d
        return mcq(r, 'Ba số \\(%d; x; %d\\) theo thứ tự lập thành một cấp số cộng. Giá trị của \\(x\\) là' % (a, a + 2 * d), m(str(x)), [m(str(y)) for y in (2 * a + 2 * d, d, x + 1, -x) if y != x],
                   '\\(x=\\dfrac{%d+%d}{2}=%d\\).' % (a, a + 2 * d, x), 'NB')

    def i7(r):
        u1, d = r.randint(-8, 10), nz(r, -4, 5)
        n = r.randint(5, 20)
        S = n * (2 * u1 + (n - 1) * d) // 2
        return mcq(r, 'Cho cấp số cộng có \\(u_1=%d\\), \\(d=%d\\). Tổng \\(%d\\) số hạng đầu của cấp số cộng bằng' % (u1, d, n), m(str(S)),
                   [m(str(x)) for x in (n * (2 * u1 + n * d) // 2, n * (u1 + (n - 1) * d), S + d, u1 + (n - 1) * d)],
                   '\\(S_{%d}=\\dfrac{%d\\left[2\\cdot(%d)+%d\\cdot(%d)\\right]}{2}=%d\\).' % (n, n, u1, n - 1, d, S), 'NB')

    def i8(r):
        u1, d = r.randint(-8, 10), nz(r, -6, 6)
        good = poly([d, u1 - d], 'n')
        bad = [poly([d, u1], 'n'), poly([u1, d - u1], 'n') if u1 not in (0, d) else poly([d, u1 - d + 1], 'n'), poly([d, u1 + d], 'n')]
        return mcq(r, 'Cấp số cộng \\((u_n)\\) có \\(u_1=%d\\), \\(d=%d\\). Số hạng tổng quát của cấp số cộng là' % (u1, d), m('u_n=' + good), [m('u_n=' + x) for x in bad],
                   '\\(u_n=%d+(n-1)\\cdot(%d)=%s\\).' % (u1, d, good), 'NB')

    def i9(r):
        u1, d = r.randint(-10, 10), nz(r, -6, 6)
        p, q = sorted(r.sample(range(2, 12), 2))
        k = r.randint(12, 30)
        v = u1 + (k - 1) * d
        return mcq(r, 'Cho cấp số cộng \\((u_n)\\) có \\(u_{%d}=%d\\) và \\(u_{%d}=%d\\). Số hạng \\(u_{%d}\\) bằng' % (p, u1 + (p - 1) * d, q, u1 + (q - 1) * d, k), m(str(v)),
                   [m(str(x)) for x in (v + d, v - d, u1 + k * d + 1, -v if v else 7)], '\\(d=\\dfrac{u_{%d}-u_{%d}}{%d}=%d\\), \\(u_1=%d\\), \\(u_{%d}=%d\\).' % (q, p, q - p, d, u1, k, v), 'TH')

    def i10(r):
        u1, d = r.randint(-5, 10), nz(r, -4, 6)
        n = r.randint(6, 20)
        un = u1 + (n - 1) * d
        S = n * (u1 + un) // 2
        if n * (u1 + un) % 2:
            raise ValueError
        return mcq(r, 'Cho cấp số cộng có \\(u_1=%d\\) và \\(u_{%d}=%d\\). Tổng \\(%d\\) số hạng đầu bằng' % (u1, n, un, n), m(str(S)), [m(str(x)) for x in (n * (u1 + un), S - un, S + u1, (n - 1) * (u1 + un) // 2)],
                   '\\(S_{%d}=\\dfrac{%d\\left[%d+(%d)\\right]}{2}=%d\\).' % (n, n, u1, un, S), 'TH')

    def i11(r):
        u1, d = r.randint(-20, 20), nz(r, -6, 6)
        n = r.randint(5, 50)
        v = u1 + (n - 1) * d
        return mcq(r, 'Cho cấp số cộng có \\(u_1=%d\\), \\(d=%d\\). Số \\(%d\\) là số hạng thứ mấy?' % (u1, d, v), m(str(n)), [m(str(x)) for x in (n - 1, n + 1, n + 2)],
                   '\\(%d+(n-1)\\cdot(%d)=%d\\Leftrightarrow n=%d\\).' % (u1, d, v, n), 'TH')

    def i12(r):    # tìm x để ba số lập CSC
        a, b, c = nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5)
        x = r.randint(-5, 6)
        # ba số: a x + b, 2x + c, ?  → số thứ ba = 2(2x+c) − (ax+b)
        p, q = nz(r, -3, 4), r.randint(-6, 6)
        third = 2 * (p * x + q) - (a * x + b)
        e = r.randint(-5, 5)
        k3 = 1 if TF(r) else 2
        cst = third - k3 * x
        if 2 * p - a - k3 == 0:
            raise ValueError
        return mcq(r, 'Tìm \\(x\\) để ba số \\(%s; %s; %s\\) theo thứ tự lập thành một cấp số cộng.' % (poly([a, b]), poly([p, q]), poly([k3, cst])), m('x=%d' % x),
                   [m('x=%d' % y) for y in (x + 1, x - 1, -x if x else 2, x + 2) if y != x],
                   '\\(2(%s)=(%s)+(%s)\\Leftrightarrow x=%d\\).' % (poly([p, q]), poly([a, b]), poly([k3, cst]), x), 'TH')

    def ii1(r):
        u1, d = r.randint(-6, 10), nz(r, -5, 5)
        n = r.randint(8, 15)
        S = n * (2 * u1 + (n - 1) * d) // 2
        A = tv(r, u1 + d, u1 * d)
        B = TF(r)
        C = tv(r, S, S + d)
        # số số hạng âm (hoặc dương) trong 30 số hạng đầu
        neg = sum(1 for k in range(30) if u1 + k * d < 0)
        D = tv(r, neg, neg + 1)
        return tf('Cho cấp số cộng \\((u_n)\\) có \\(u_1=%d\\) và công sai \\(d=%d\\).' % (u1, d),
                  [('\\(u_2=%d\\).' % A[0], A[1], 'NB'), ('\\(u_n=%s\\).' % (poly([d, u1 - d], 'n') if B else poly([d, u1], 'n')), B, 'NB'),
                   ('\\(S_{%d}=%d\\).' % (n, C[0]), C[1], 'TH'), ('Trong \\(30\\) số hạng đầu có đúng \\(%d\\) số hạng âm.' % D[0], D[1], 'VD')],
                  '\\(u_n=%s\\); \\(S_{%d}=%d\\); số hạng âm trong 30 số hạng đầu: \\(%d\\).' % (poly([d, u1 - d], 'n'), n, S, neg))

    def ii2(r):    # hội trường
        a, d, R = r.randint(10, 25), r.randint(1, 4), r.randint(10, 25)
        A = tv(r, a + d, a + 2 * d)
        last = a + (R - 1) * d
        B = tv(r, last, last + d)
        S = R * (a + last) // 2 if R * (a + last) % 2 == 0 else None
        if S is None:
            raise ValueError
        C = tv(r, S, R * last)
        N = r.randint(S // 3, S - 1)
        need = next(k for k in range(1, R + 1) if k * (2 * a + (k - 1) * d) / 2 >= N)
        D = tv(r, need, need + 1)
        return tf('Một hội trường có \\(%d\\) dãy ghế. Dãy thứ nhất có \\(%d\\) ghế, mỗi dãy sau nhiều hơn dãy liền trước \\(%d\\) ghế.' % (R, a, d),
                  [('Dãy thứ hai có \\(%d\\) ghế.' % A[0], A[1], 'NB'), ('Dãy cuối cùng có \\(%d\\) ghế.' % B[0], B[1], 'NB'),
                   ('Hội trường có tất cả \\(%d\\) ghế.' % C[0], C[1], 'TH'),
                   ('Để có ít nhất \\(%d\\) chỗ ngồi, cần dùng ít nhất \\(%d\\) dãy đầu tiên.' % (N, D[0]), D[1], 'VD')],
                  'Số ghế các dãy lập cấp số cộng \\(u_1=%d\\), \\(d=%d\\): dãy cuối \\(%d\\) ghế, tổng \\(%d\\) ghế; \\(S_k\\ge %d\\Leftrightarrow k\\ge %d\\).' % (a, d, last, S, N, need))

    def ii3(r):    # biết u_p, u_q
        u1, d = r.randint(-10, 10), nz(r, -5, 5)
        p, q = sorted(r.sample(range(2, 10), 2))
        up, uq = u1 + (p - 1) * d, u1 + (q - 1) * d
        A = tv(r, d, -d)
        B = tv(r, u1, u1 + d)
        k = r.randint(15, 40)
        C = tv(r, u1 + (k - 1) * d, u1 + k * d)
        n = r.randint(10, 30)
        S = n * (2 * u1 + (n - 1) * d) // 2
        D = tv(r, S, S - u1)
        return tf('Cho cấp số cộng \\((u_n)\\) có \\(u_{%d}=%d\\) và \\(u_{%d}=%d\\).' % (p, up, q, uq),
                  [('Công sai \\(d=%d\\).' % A[0], A[1], 'NB'), ('\\(u_1=%d\\).' % B[0], B[1], 'NB'), ('\\(u_{%d}=%d\\).' % (k, C[0]), C[1], 'TH'),
                   ('Tổng \\(%d\\) số hạng đầu bằng \\(%d\\).' % (n, D[0]), D[1], 'VD')],
                  '\\(d=\\dfrac{%d-(%d)}{%d}=%d\\), \\(u_1=%d\\), \\(u_{%d}=%d\\), \\(S_{%d}=%d\\).' % (uq, up, q - p, d, u1, k, u1 + (k - 1) * d, n, S))

    def ii4(r):    # S_n = an² + bn
        a, b = nz(r, -3, 4), r.randint(-6, 6)
        u1, d = a + b, 2 * a
        A = tv(r, u1, u1 + 1)
        B = tv(r, d, a)
        k = r.randint(5, 15)
        C = tv(r, u1 + (k - 1) * d, a * k * k + b * k)
        T = r.randint(10, 20)
        val_ = sum(u1 + (i - 1) * d for i in range(T + 1, 2 * T + 1))
        D = tv(r, val_, val_ + d)
        return tf('Cho cấp số cộng \\((u_n)\\) có tổng \\(n\\) số hạng đầu là \\(S_n=%s\\).' % poly([a, b, 0], 'n'),
                  [('\\(u_1=%d\\).' % A[0], A[1], 'NB'), ('Công sai của cấp số cộng là \\(%d\\).' % B[0], B[1], 'NB'), ('\\(u_{%d}=%d\\).' % (k, C[0]), C[1], 'TH'),
                   ('\\(u_{%d}+u_{%d}+\\dots+u_{%d}=%d\\).' % (T + 1, T + 2, 2 * T, D[0]), D[1], 'VD')],
                  '\\(u_1=S_1=%d\\), \\(u_2=S_2-S_1=%d\\) nên \\(d=%d\\); \\(u_{%d}=%d\\); tổng cần tìm \\(=S_{%d}-S_{%d}=%d\\).' % (u1, u1 + d, d, k, u1 + (k - 1) * d, 2 * T, T, val_))

    def iii1(r):
        u1, d = r.randint(-20, 30), nz(r, -9, 9)
        k = r.randint(10, 60)
        return short('Cho cấp số cộng có \\(u_1=%d\\) và \\(d=%d\\). Tính \\(u_{%d}\\).' % (u1, d, k), u1 + (k - 1) * d, '\\(u_{%d}=%d+%d\\cdot(%d)=%d\\).' % (k, u1, k - 1, d, u1 + (k - 1) * d), 'TH')

    def iii2(r):
        u1, d = r.randint(-10, 15), nz(r, -5, 6)
        n = r.randint(8, 30)
        S = n * (2 * u1 + (n - 1) * d) // 2
        if len(str(S)) > 4:
            raise ValueError
        return short('Cho cấp số cộng có \\(u_1=%d\\), \\(d=%d\\). Tính tổng \\(%d\\) số hạng đầu.' % (u1, d, n), S, '\\(S_{%d}=\\dfrac{%d\\left[2\\cdot(%d)+%d\\cdot(%d)\\right]}{2}=%d\\).' % (n, n, u1, n - 1, d, S), 'TH')

    def iii3(r):
        u1, d = r.randint(-10, 10), nz(r, -6, 6)
        p, q = sorted(r.sample(range(2, 12), 2))
        k = r.randint(12, 40)
        return short('Cấp số cộng \\((u_n)\\) có \\(u_{%d}=%d\\), \\(u_{%d}=%d\\). Tính \\(u_{%d}\\).' % (p, u1 + (p - 1) * d, q, u1 + (q - 1) * d, k), u1 + (k - 1) * d,
                     '\\(d=%d\\), \\(u_1=%d\\) nên \\(u_{%d}=%d\\).' % (d, u1, k, u1 + (k - 1) * d), 'TH')

    def iii4(r):   # tìm n biết S_n
        u1, d = r.randint(1, 10), r.randint(1, 5)
        n = r.randint(5, 30)
        S = n * (2 * u1 + (n - 1) * d) // 2
        return short('Cho cấp số cộng có \\(u_1=%d\\), \\(d=%d\\). Biết tổng \\(n\\) số hạng đầu bằng \\(%d\\). Tìm \\(n\\).' % (u1, d, S), n,
                     '\\(\\dfrac{n\\left[%d+(n-1)\\cdot %d\\right]}{2}=%d\\Leftrightarrow n=%d\\) (nghiệm nguyên dương).' % (2 * u1, d, S, n), 'TH')

    def iii5(r):   # mô hình giếng khoan / leo cầu thang
        a, d = r.randint(50, 200) * 1000, r.randint(5, 30) * 1000
        n = r.randint(8, 25)
        S = n * (2 * a + (n - 1) * d) // 2
        return sa('Giá khoan giếng: mét thứ nhất giá \\(%d\\) đồng, mỗi mét sau tăng thêm \\(%d\\) đồng so với mét liền trước. Hỏi khoan một giếng sâu \\(%d\\) m hết bao nhiêu triệu đồng?' % (a, d, n), F(S, 10 ** 6),
                  'Giá các mét lập cấp số cộng \\(u_1=%d\\), \\(d=%d\\); \\(S_{%d}=%d\\) đồng.' % (a, d, n, S), 'VD')

    def iii6(r):   # n nhỏ nhất để S_n vượt ngưỡng
        u1, d = r.randint(1, 8), r.randint(1, 4)
        N = r.randint(100, 2000)
        n = next(k for k in range(1, 500) if k * (2 * u1 + (k - 1) * d) / 2 > N)
        return short('Cho cấp số cộng có \\(u_1=%d\\), \\(d=%d\\). Tìm số nguyên dương \\(n\\) nhỏ nhất sao cho tổng \\(n\\) số hạng đầu lớn hơn \\(%d\\).' % (u1, d, N), n,
                     '\\(S_n=\\dfrac{n\\left[%d+(n-1)\\cdot%d\\right]}{2}\\); \\(S_{%d}=%s\\le %d\\lt S_{%d}=%s\\).' % (2 * u1, d, n - 1, num(F((n - 1) * (2 * u1 + (n - 2) * d), 2)), N, n, num(F(n * (2 * u1 + (n - 1) * d), 2))), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 7. Cấp số nhân
# =====================================================================
def gp(u1, q, n):
    return [u1 * F(q) ** i for i in range(n)]


@lesson('g11-sequences-03')
def _b7():
    def i1(r):
        u1, q = nz(r, -4, 5), pick(r, [2, 3, -2, -3, F(1, 2), F(-1, 2)])
        good = gp(u1, q, 5)
        d = r.randint(1, 4)
        bad = [[u1 + i * d for i in range(5)], [u1 * (i + 1) ** 2 for i in range(5)], good[:3] + [good[3] + 1, good[4] + 2]]
        return mcq(r, 'Dãy số nào sau đây là một cấp số nhân?', m(seq(good)), [m(seq(x)) for x in bad], 'Thương hai số hạng liên tiếp không đổi, bằng \\(%s\\).' % num(q), 'NB')

    def i2(r):
        u1, q = nz(r, -5, 6), pick(r, [2, 3, 4, -2, -3, F(1, 2), F(1, 3), F(-1, 2)])
        xs = gp(u1, q, 4)
        return mcq(r, 'Công bội của cấp số nhân \\(%s;\\dots\\) là' % seq(xs), m(num(q)), [m(num(x)) for x in (-q, 1 / q, xs[1] - xs[0], q + 1) if x != q],
                   '\\(q=\\dfrac{u_2}{u_1}=%s\\).' % num(q), 'NB')

    def i3(r):
        u1, q = nz(r, -5, 6), pick(r, [2, 3, -2, -3, F(1, 2), F(-1, 2)])
        k = r.randint(4, 8)
        v = u1 * F(q) ** (k - 1)
        return mcq(r, 'Cấp số nhân \\((u_n)\\) có \\(u_1=%d\\), công bội \\(q=%s\\). Số hạng \\(u_{%d}\\) bằng' % (u1, num(q), k), m(num(v)),
                   [m(num(x)) for x in (u1 * F(q) ** k, u1 * F(q) ** (k - 2), u1 * q * k, -v)], '\\(u_{%d}=u_1q^{%d}=%s\\).' % (k, k - 1, num(v)), 'NB')

    def i4(r):
        T = ['\\dfrac{u_1(1-q^n)}{1-q}', '\\dfrac{u_1(q^n-1)}{q-1}']
        W = ['\\dfrac{u_1(1-q^{n-1})}{1-q}', '\\dfrac{u_1(1-q^n)}{1+q}', 'u_1\\cdot q^n', '\\dfrac{u_1(1-q)}{1-q^n}', 'n\\cdot u_1q^{n-1}']
        return mcq(r, 'Cấp số nhân \\((u_n)\\) có số hạng đầu \\(u_1\\), công bội \\(q\\ne 1\\). Tổng \\(n\\) số hạng đầu là', m('S_n=' + pick(r, T)), [m('S_n=' + x) for x in r.sample(W, 3)],
                   'Công thức tổng \\(n\\) số hạng đầu của cấp số nhân.', 'NB')

    def i5(r):
        if TF(r):
            W = ['u_n=u_1q^n', 'u_n=u_1+(n-1)q', 'u_n=u_1q^{n+1}', 'u_n=(u_1q)^{n-1}']
            return mcq(r, 'Cấp số nhân \\((u_n)\\) có số hạng đầu \\(u_1\\), công bội \\(q\\). Số hạng tổng quát là', m('u_n=u_1q^{n-1}'), [m(x) for x in r.sample(W, 3)], 'Công thức số hạng tổng quát.', 'NB')
        W = ['u_k=\\dfrac{u_{k-1}+u_{k+1}}{2}', 'u_k^2=u_{k-1}+u_{k+1}', 'u_k=u_{k-1}u_{k+1}', '2u_k=u_{k-1}u_{k+1}']
        return mcq(r, 'Ba số hạng liên tiếp \\(u_{k-1}, u_k, u_{k+1}\\) của một cấp số nhân thỏa mãn', m('u_k^2=u_{k-1}u_{k+1}'), [m(x) for x in r.sample(W, 3)], 'Tính chất ba số hạng liên tiếp của cấp số nhân.', 'NB')

    def i6(r):
        a, q = r.randint(1, 5), pick(r, [2, 3, 4])
        c = a * q * q
        x = a * q
        return mcq(r, 'Ba số \\(%d; x; %d\\) theo thứ tự lập thành một cấp số nhân với công bội dương. Giá trị của \\(x\\) là' % (a, c), m(str(x)),
                   [m(str(y)) for y in (-x, (a + c) // 2 if (a + c) % 2 == 0 else a + c, x + 1, a * c) if y != x], '\\(x^2=%d\\cdot %d=%d\\), công bội dương nên \\(x=%d\\).' % (a, c, a * c, x), 'NB')

    def i7(r):
        u1, q = nz(r, -3, 4), pick(r, [2, 3, -2, F(1, 2)])
        n = r.randint(3, 7)
        S = u1 * (1 - F(q) ** n) / (1 - F(q))
        return mcq(r, 'Cấp số nhân có \\(u_1=%d\\), \\(q=%s\\). Tổng \\(%d\\) số hạng đầu bằng' % (u1, num(q), n), m(num(S)),
                   [m(num(x)) for x in (u1 * (1 - F(q) ** (n - 1)) / (1 - F(q)), u1 * F(q) ** (n - 1), S + u1, u1 * (1 - F(q) ** n) / (1 + F(q)))],
                   '\\(S_{%d}=\\dfrac{u_1(1-q^{%d})}{1-q}=%s\\).' % (n, n, num(S)), 'NB')

    def i8(r):
        u1, q = nz(r, -4, 5), pick(r, [2, 3, -2, -3, 5])
        good = '%s\\cdot %s^{n-1}' % (u1, ('(%d)' % q) if q < 0 else q)
        bad = ['%s\\cdot %s^{n}' % (u1, ('(%d)' % q) if q < 0 else q), '%s\\cdot %s^{n-1}' % (q, ('(%d)' % u1) if u1 < 0 else u1), '%s+%s(n-1)' % (u1, q)]
        return mcq(r, 'Cấp số nhân \\((u_n)\\) có \\(u_1=%d\\), \\(q=%d\\). Số hạng tổng quát là' % (u1, q), m('u_n=' + good), [m('u_n=' + x) for x in bad], '\\(u_n=u_1q^{n-1}\\).', 'NB')

    def i9(r):     # biết u_p, u_q
        u1, q = nz(r, -3, 4), pick(r, [2, 3, -2, -3])
        p = r.randint(1, 3)
        s = p + pick(r, [2, 3])
        k = r.randint(s + 1, 8)
        up, us_ = u1 * q ** (p - 1), u1 * q ** (s - 1)
        if (s - p) % 2 == 0 and q < 0:
            raise ValueError
        v = u1 * q ** (k - 1)
        return mcq(r, 'Cấp số nhân \\((u_n)\\) có \\(u_{%d}=%d\\) và \\(u_{%d}=%d\\). Số hạng \\(u_{%d}\\) bằng' % (p, up, s, us_, k), m(str(v)),
                   [m(str(x)) for x in (-v, v * q, v // q if v % q == 0 else v + 1, v + q)], '\\(q^{%d}=\\dfrac{%d}{%d}\\Rightarrow q=%d\\), \\(u_1=%d\\), \\(u_{%d}=%d\\).' % (s - p, us_, up, q, u1, k, v), 'TH')

    def i10(r):    # S_n với q
        u1, q = r.randint(1, 5), pick(r, [2, 3])
        n = r.randint(4, 8)
        S = u1 * (q ** n - 1) // (q - 1)
        un = u1 * q ** (n - 1)
        return mcq(r, 'Cấp số nhân có \\(u_1=%d\\) và \\(u_{%d}=%d\\), công bội dương. Tổng \\(%d\\) số hạng đầu bằng' % (u1, n, un, n), m(str(S)),
                   [m(str(x)) for x in (S - un, S + u1 * q ** n, un * q, n * un)], '\\(q^{%d}=%d\\Rightarrow q=%d\\); \\(S_{%d}=%d\\).' % (n - 1, q ** (n - 1), q, n, S), 'TH')

    def i11(r):    # số hạng thứ mấy
        u1, q = nz(r, -3, 4), pick(r, [2, 3, -2])
        n = r.randint(4, 10)
        v = u1 * q ** (n - 1)
        return mcq(r, 'Cấp số nhân có \\(u_1=%d\\), \\(q=%d\\). Số \\(%d\\) là số hạng thứ mấy?' % (u1, q, v), m(str(n)), [m(str(x)) for x in (n - 1, n + 1, n + 2)],
                   '\\(%d\\cdot(%d)^{n-1}=%d\\Leftrightarrow n=%d\\).' % (u1, q, v, n), 'TH')

    def i12(r):    # lãi kép
        P = r.randint(10, 100) * 10
        rr = pick(r, [5, 6, 7, 8])
        n = r.randint(2, 4)
        v = P * (1 + F(rr, 100)) ** n
        good = '%s\\cdot(1{,}%02d)^{%d}' % (P, rr, n)
        bad = ['%s\\cdot(1{,}%02d)^{%d}' % (P, rr, n - 1), '%s\\cdot(1+%d\\cdot 0{,}%02d)' % (P, n, rr), '%s\\cdot(0{,}%02d)^{%d}' % (P, rr, n)]
        return mcq(r, 'Một người gửi \\(%d\\) triệu đồng vào ngân hàng với lãi suất \\(%d\\%%\\)/năm theo hình thức lãi kép. Số tiền (triệu đồng) người đó có sau \\(%d\\) năm là' % (P, rr, n), m(good), [m(x) for x in bad],
                   'Số tiền sau mỗi năm lập cấp số nhân công bội \\(1{,}%02d\\).' % rr, 'TH')

    def ii1(r):
        u1, q = nz(r, -3, 4), pick(r, [2, 3, -2])
        n = r.randint(5, 8)
        S = u1 * (q ** n - 1) // (q - 1)
        A = tv(r, u1 * q, u1 + q)
        B = TF(r)
        C = tv(r, S, S - u1 * q ** (n - 1))
        T = abs(u1) * 1000
        cnt = sum(1 for k in range(1, 30) if abs(u1 * q ** (k - 1)) < T)
        D = tv(r, cnt, cnt + 1)
        return tf('Cho cấp số nhân \\((u_n)\\) có \\(u_1=%d\\) và công bội \\(q=%d\\).' % (u1, q),
                  [('\\(u_2=%d\\).' % A[0], A[1], 'NB'), ('\\(u_n=%s\\).' % ('%d\\cdot(%d)^{n-1}' % (u1, q) if B else '%d\\cdot(%d)^{n}' % (u1, q)), B, 'NB'),
                   ('\\(S_{%d}=%d\\).' % (n, C[0]), C[1], 'TH'), ('Có đúng \\(%d\\) số hạng của cấp số nhân có giá trị tuyệt đối nhỏ hơn \\(%d\\).' % (D[0], T), D[1], 'VD')],
                  '\\(u_n=%d\\cdot(%d)^{n-1}\\); \\(S_{%d}=%d\\); \\(|u_n|=%d\\cdot %d^{n-1}\\lt %d\\) với \\(%d\\) giá trị \\(n\\).' % (u1, q, n, S, abs(u1), abs(q), T, cnt))

    def ii2(r):    # lãi kép
        P = r.randint(5, 50) * 10
        rr = pick(r, [5, 6, 7, 8])
        A = tv(r, P * (100 + rr) / 100, P * rr / 100)
        n = r.randint(3, 6)
        Vn = P * (1 + rr / 100) ** n
        B = TF(r)
        C = TF(r)
        target = pick(r, [F(3, 2), 2])
        need = next(k for k in range(1, 60) if (1 + rr / 100) ** k >= float(target))
        D = tv(r, need, need - 1)
        f2 = lambda x: ('%.2f' % x).replace('.', '{,}')
        return tf('Một người gửi \\(%d\\) triệu đồng vào ngân hàng với lãi suất \\(%d\\%%\\)/năm, theo hình thức lãi kép (tiền lãi mỗi năm được cộng vào vốn). Gọi \\(T_n\\) (triệu đồng) là số tiền sau \\(n\\) năm.' % (P, rr),
                  [('Sau một năm người đó có \\(%s\\) triệu đồng.' % f2(A[0]), A[1], 'NB'), ('Dãy \\((T_n)\\) là cấp số nhân với công bội \\(%s\\).' % ('1{,}%02d' % rr if B else '0{,}%02d' % rr), B, 'NB'),
                   ('Sau \\(%d\\) năm người đó có khoảng \\(%s\\) triệu đồng (làm tròn đến hàng phần trăm).' % (n, f2(Vn if C else P * (1 + n * rr / 100))), C or abs(P * (1 + n * rr / 100) - Vn) < .005, 'TH'),
                   ('Sau ít nhất \\(%d\\) năm thì số tiền nhận được không ít hơn \\(%s\\) lần số tiền gửi ban đầu.' % (D[0], num(target) if target != F(3, 2) else '1{,}5'), D[1], 'VD')],
                  '\\(T_n=%d\\cdot(1{,}%02d)^n\\); \\(T_{%d}\\approx %s\\); \\((1{,}%02d)^n\\ge %s\\Leftrightarrow n\\ge %d\\).' % (P, rr, n, f2(Vn), rr, num(target) if target != F(3, 2) else '1{,}5', need))

    def ii3(r):    # biết u2, u5
        u1, q = nz(r, -3, 3), pick(r, [2, 3, -2, -3])
        A = tv(r, q, -q)
        B = tv(r, u1, u1 * q)
        k = r.randint(6, 9)
        C = tv(r, u1 * q ** (k - 1), u1 * q ** k)
        n = r.randint(4, 7)
        S = u1 * (q ** n - 1) // (q - 1)
        D = tv(r, S, S + u1)
        return tf('Cho cấp số nhân \\((u_n)\\) có \\(u_2=%d\\) và \\(u_5=%d\\).' % (u1 * q, u1 * q ** 4),
                  [('Công bội \\(q=%d\\).' % A[0], A[1], 'NB'), ('\\(u_1=%d\\).' % B[0], B[1], 'NB'), ('\\(u_{%d}=%d\\).' % (k, C[0]), C[1], 'TH'),
                   ('Tổng \\(%d\\) số hạng đầu bằng \\(%d\\).' % (n, D[0]), D[1], 'VD')],
                  '\\(q^3=\\dfrac{u_5}{u_2}=%d\\Rightarrow q=%d\\), \\(u_1=%d\\), \\(u_{%d}=%d\\), \\(S_{%d}=%d\\).' % (q ** 3, q, u1, k, u1 * q ** (k - 1), n, S))

    def ii4(r):    # quả bóng nảy
        h = r.randint(4, 20)
        q = pick(r, [F(1, 2), F(2, 3), F(3, 4), F(3, 5)])
        A = tv(r, h * q, h * q * q)
        B = TF(r)
        n = r.randint(3, 5)
        hn = h * q ** n
        C = tv(r, hn, h * q ** (n - 1))
        tot = h + 2 * sum(h * q ** k for k in range(1, n + 1))
        D = tv(r, tot, h + sum(h * q ** k for k in range(1, n + 1)))
        dd = lambda x: num(x)
        return tf('Một quả bóng được thả rơi từ độ cao \\(%d\\) m. Mỗi lần chạm đất, bóng nảy lên độ cao bằng \\(%s\\) độ cao lần rơi trước.' % (h, num(q)),
                  [('Sau lần chạm đất đầu tiên, bóng nảy lên độ cao \\(%s\\) m.' % dd(A[0]), A[1], 'NB'), ('Độ cao các lần nảy lập thành một cấp số %s.' % ('nhân' if B else 'cộng'), B, 'NB'),
                   ('Độ cao lần nảy thứ \\(%d\\) là \\(%s\\) m.' % (n, dd(C[0])), C[1], 'TH'),
                   ('Tính đến lúc bóng chạm đất lần thứ \\(%d\\), tổng quãng đường bóng đã di chuyển là \\(%s\\) m.' % (n + 1, dd(D[0])), D[1], 'VD')],
                  'Độ cao lần nảy thứ \\(k\\) là \\(%d\\cdot\\left(%s\\right)^k\\); quãng đường \\(=%d+2(h_1+\\dots+h_{%d})=%s\\).' % (h, num(q), h, n, num(tot)))

    def iii1(r):
        u1, q = nz(r, -4, 5), pick(r, [2, 3, -2, -3, F(1, 2)])
        k = r.randint(4, 9)
        v = u1 * F(q) ** (k - 1)
        return sa('Cho cấp số nhân có \\(u_1=%d\\), \\(q=%s\\). Tính \\(u_{%d}\\).' % (u1, num(q), k), v, '\\(u_{%d}=%d\\cdot\\left(%s\\right)^{%d}=%s\\).' % (k, u1, num(q), k - 1, num(v)), 'TH')

    def iii2(r):
        u1, q = nz(r, -3, 5), pick(r, [2, 3, -2, F(1, 2), F(1, 3)])
        n = r.randint(4, 8)
        S = u1 * (1 - F(q) ** n) / (1 - F(q))
        return sa('Cho cấp số nhân có \\(u_1=%d\\), \\(q=%s\\). Tính tổng \\(%d\\) số hạng đầu.' % (u1, num(q), n), S, '\\(S_{%d}=%s\\).' % (n, num(S)), 'TH')

    def iii3(r):
        u1, q = nz(r, -4, 5), pick(r, [2, 3, 4, -2, -3])
        p, s = 2, pick(r, [4, 5])
        if (s - p) % 2 == 0 and q < 0:
            raise ValueError
        return short('Cấp số nhân \\((u_n)\\) có \\(u_{%d}=%d\\), \\(u_{%d}=%d\\). Tìm công bội \\(q\\).' % (p, u1 * q, s, u1 * q ** (s - 1)), q,
                     '\\(q^{%d}=\\dfrac{u_{%d}}{u_{%d}}=%d\\Rightarrow q=%d\\).' % (s - p, s, p, q ** (s - p), q), 'TH')

    def iii4(r):
        u1, q = r.randint(1, 5), pick(r, [2, 3])
        n = r.randint(4, 9)
        S = u1 * (q ** n - 1) // (q - 1)
        if S > 9999:
            raise ValueError
        return short('Cấp số nhân có \\(u_1=%d\\), \\(q=%d\\). Biết tổng \\(n\\) số hạng đầu bằng \\(%d\\). Tìm \\(n\\).' % (u1, q, S), n,
                     '\\(\\dfrac{%d(%d^n-1)}{%d}=%d\\Leftrightarrow %d^n=%d\\Leftrightarrow n=%d\\).' % (u1, q, q - 1, S, q, q ** n, n), 'TH')

    def iii5(r):   # lãi kép
        P = r.randint(10, 200)
        rr = pick(r, [F(5), F(6), F(13, 2), F(7), F(15, 2), F(8)])
        n = r.randint(3, 10)
        v = P * (1 + float(rr) / 100) ** n
        return sa('Một người gửi \\(%d\\) triệu đồng với lãi suất \\(%s\\%%\\)/năm theo hình thức lãi kép. Hỏi sau \\(%d\\) năm, tổng số tiền cả vốn lẫn lãi người đó nhận được là bao nhiêu triệu đồng?' % (P, num(rr).replace('\\dfrac{13}{2}', '6{,}5').replace('\\dfrac{15}{2}', '7{,}5'), n), v,
                  '\\(T=%d\\cdot\\left(1+\\dfrac{%s}{100}\\right)^{%d}\\approx %s\\).' % (P, num(rr), n, ('%.2f' % v).replace('.', '{,}')), 'VD')

    def iii6(r):   # bóng nảy
        h = r.randint(3, 20)
        q = pick(r, [F(1, 2), F(2, 3), F(3, 4), F(3, 5), F(4, 5)])
        n = r.randint(3, 7)
        tot = h + 2 * sum(h * q ** k for k in range(1, n + 1))
        return sa('Một quả bóng được thả rơi từ độ cao \\(%d\\) m; mỗi lần chạm đất, bóng nảy lên bằng \\(%s\\) độ cao trước đó. Tính tổng quãng đường (m) bóng đã di chuyển từ lúc thả đến lúc chạm đất lần thứ \\(%d\\).' % (h, num(q), n + 1), tot,
                  'Quãng đường \\(=%d+2\\left(h_1+\\dots+h_{%d}\\right)\\), với \\(h_k=%d\\cdot\\left(%s\\right)^k\\); bằng \\(%s\\).' % (h, n, h, num(q), num(tot)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 8. Mẫu số liệu ghép nhóm
# =====================================================================
from g12d import msol, qsol, RT


def D2(x):
    return '\\(%s\\)' % dec(x)


def raw_sample(r, g):
    """sinh dãy số liệu thô phù hợp với bảng tần số của g (số nguyên trong mỗi nhóm)"""
    xs = []
    for i, n in enumerate(g.n_):
        lo, hi = g.a[i], g.a[i + 1]
        cands = [x for x in range(int(math.ceil(lo)), int(math.ceil(hi))) if lo <= x < hi]
        xs += [r.choice(cands) for _ in range(n)]
    r.shuffle(xs)
    return xs


@lesson('g11-stats-01')
def _b8():
    def i1(r):
        g = G(r)
        return mcq(r, g.intro() + 'Cỡ mẫu của mẫu số liệu là', m(str(g.N)), [m(str(x)) for x in (g.k, g.N - g.n_[0], g.N + g.n_[-1], max(g.n_))], '\\(n=%s=%d\\).' % ('+'.join(map(str, g.n_)), g.N), 'NB')

    def i2(r):
        g = G(r)
        return mcq(r, g.intro() + 'Độ dài của mỗi nhóm là', m(num(g.h)), [m(num(x)) for x in (2 * g.h, F(g.h, 2), g.k, g.a[-1] - g.a[0]) if x != g.h], 'Độ dài nhóm \\([a_i;a_{i+1})\\) là \\(a_{i+1}-a_i=%s\\).' % num(g.h), 'NB')

    def i3(r):
        g = G(r)
        j = r.randrange(g.k)
        return mcq(r, g.intro() + 'Giá trị đại diện của nhóm \\(%s\\) là' % g.grp(j), m(num(g.c(j))), [m(num(x)) for x in (g.a[j], g.a[j + 1], g.n_[j], g.c(j) + g.h) if x != g.c(j)],
                   '\\(c=\\dfrac{%s+%s}{2}=%s\\).' % (num(g.a[j]), num(g.a[j + 1]), num(g.c(j))), 'NB')

    def i4(r):
        g = G(r)
        j = r.randrange(g.k)
        cf = g.cf[j]
        return mcq(r, g.intro() + 'Tần số tích lũy của nhóm \\(%s\\) là' % g.grp(j), m(str(cf)), [m(str(x)) for x in (g.n_[j], cf + g.n_[j + 1] if j + 1 < g.k else cf + 1, g.N - cf if g.N - cf != cf else cf + 2, cf - 1)],
                   'Tần số tích lũy \\(=%s=%d\\).' % ('+'.join(map(str, g.n_[:j + 1])), cf), 'NB')

    def i5(r):
        g = G(r)
        j = r.randrange(g.k)
        x = g.a[j] + F(g.h, 2) if TF(r) else g.a[j]
        return mcq(r, g.intro() + 'Một số liệu bằng \\(%s\\) thuộc nhóm nào?' % num(x), m(g.grp(j)), [m(g.grp(i)) for i in range(g.k) if i != j],
                   'Nhóm \\([a;b)\\) gồm các giá trị \\(x\\) với \\(a\\le x\\lt b\\).', 'NB')

    def i6(r):
        g = G(r)
        j = r.randrange(g.k)
        f = F(100 * g.n_[j], g.N)
        return mcq(r, g.intro() + 'Tần số tương đối của nhóm \\(%s\\) là (làm tròn đến hàng phần trăm)' % g.grp(j), m(dec(f) + '\\%'),
                   [m(dec(x) + '\\%') for x in (F(g.n_[j]), F(100 * g.cf[j], g.N), F(100, g.n_[j]), f + 5) if dec(x) != dec(f)],
                   '\\(\\dfrac{%d}{%d}\\cdot 100\\%%\\approx %s\\%%\\).' % (g.n_[j], g.N, dec(f)), 'NB')

    def i7(r):
        g = G(r)
        mx = max(g.n_)
        if g.n_.count(mx) > 1:
            raise ValueError
        j = g.n_.index(mx)
        return mcq(r, g.intro() + 'Nhóm có nhiều số liệu nhất là', m(g.grp(j)), [m(g.grp(i)) for i in range(g.k) if i != j], 'Nhóm có tần số lớn nhất (\\(%d\\)).' % mx, 'NB')

    def i8(r):
        g = G(r)
        j = r.randint(1, g.k - 1)
        v = g.cf[j - 1]
        return mcq(r, g.intro() + 'Số số liệu nhỏ hơn \\(%s\\) là' % num(g.a[j]), m(str(v)), [m(str(x)) for x in (g.cf[j], g.N - v, g.n_[j - 1], v + 1) if x != v],
                   'Cộng tần số các nhóm đứng trước \\(%s\\): \\(%d\\).' % (num(g.a[j]), v), 'NB')

    def i9(r):     # từ số liệu thô
        g = G(r, k=4, lo=2, hi=7)
        xs = raw_sample(r, g)
        j = r.randrange(g.k)
        return mcq(r, 'Ghi lại %s được: %s. Ghép nhóm số liệu theo các nhóm %s. Tần số của nhóm \\(%s\\) là' % (g.desc, '; '.join(map(str, xs)), ', '.join('\\(%s\\)' % x for x in g.groups()), g.grp(j)),
                   m(str(g.n_[j])), [m(str(x)) for x in (g.n_[j] + 1, g.n_[j] - 1, g.cf[j], g.n_[(j + 1) % g.k]) if x != g.n_[j]],
                   'Đếm các số liệu \\(x\\) với \\(%s\\le x\\lt %s\\): có \\(%d\\) số.' % (num(g.a[j]), num(g.a[j + 1]), g.n_[j]), 'TH')

    def i10(r):    # tỉ lệ số liệu không nhỏ hơn
        g = G(r)
        j = r.randint(1, g.k - 1)
        cnt = g.N - g.cf[j - 1]
        f = F(100 * cnt, g.N)
        return mcq(r, g.intro() + 'Tỉ lệ số liệu không nhỏ hơn \\(%s\\) là (làm tròn đến hàng phần trăm)' % num(g.a[j]), m(dec(f) + '\\%'),
                   [m(dec(x) + '\\%') for x in (F(100 * g.cf[j - 1], g.N), F(100 * (cnt - g.n_[j]), g.N), F(cnt), f + 10) if dec(x) != dec(f)],
                   'Có \\(%d\\) số liệu không nhỏ hơn \\(%s\\); tỉ lệ \\(\\dfrac{%d}{%d}\\approx %s\\%%\\).' % (cnt, num(g.a[j]), cnt, g.N, dec(f)), 'TH')

    def i11(r):    # số số liệu trong khoảng
        g = G(r)
        i, j = sorted(r.sample(range(g.k + 1), 2))
        if j - i < 2:
            raise ValueError
        v = sum(g.n_[i:j])
        return mcq(r, g.intro() + 'Số số liệu thuộc nửa khoảng \\([%s;%s)\\) là' % (num(g.a[i]), num(g.a[j])), m(str(v)), [m(str(x)) for x in (v + g.n_[j] if j < g.k else v - 1, v - g.n_[i], g.cf[j - 1], v + 1) if x != v],
                   'Cộng tần số các nhóm từ \\(%s\\) đến \\(%s\\): \\(%d\\).' % (g.grp(i), g.grp(j - 1), v), 'TH')

    def i12(r):    # bảng tần số tích lũy → tần số
        g = G(r)
        j = r.randint(1, g.k - 1)
        col = ['\\(%d\\)' % x for x in g.cf]
        return mcq(r, 'Cho bảng tần số tích lũy của mẫu số liệu ghép nhóm về %s:%sTần số của nhóm \\(%s\\) là' % (g.desc, vtable([g.qty, 'Tần số tích lũy'], g.groups(), col), g.grp(j)),
                   m(str(g.n_[j])), [m(str(x)) for x in (g.cf[j], g.cf[j - 1], g.cf[j] + g.cf[j - 1]) if x != g.n_[j]] + [m(str(g.n_[j] + 1))],
                   'Tần số \\(=%d-%d=%d\\).' % (g.cf[j], g.cf[j - 1], g.n_[j]), 'TH')

    def ii1(r):
        g = G(r)
        j = r.randrange(g.k)
        t = r.randint(1, g.k - 1)
        p = F(100 * g.cf[t - 1], g.N)
        A = tv(r, g.N, g.N + g.n_[0])
        B = tv(r, g.h, 2 * g.h)
        C = tv(r, g.c(j), g.a[j])
        Dd = tv(r, dec(p), dec(F(100 * g.cf[t], g.N)))
        return tf(g.intro(),
                  [('Cỡ mẫu là \\(%d\\).' % A[0], A[1], 'NB'), ('Độ dài mỗi nhóm bằng \\(%s\\).' % num(B[0]), B[1], 'NB'),
                   ('Giá trị đại diện của nhóm \\(%s\\) là \\(%s\\).' % (g.grp(j), num(C[0])), C[1], 'TH'),
                   ('Có khoảng \\(%s\\%%\\) số liệu nhỏ hơn \\(%s\\) (làm tròn đến hàng phần trăm).' % (Dd[0], num(g.a[t])), Dd[1], 'VD')],
                  '\\(n=%d\\); độ dài nhóm \\(%s\\); giá trị đại diện \\(%s\\); số liệu nhỏ hơn \\(%s\\): \\(%d\\), chiếm \\(%s\\%%\\).' % (g.N, num(g.h), num(g.c(j)), num(g.a[t]), g.cf[t - 1], dec(p)))

    def ii2(r):    # số liệu thô
        g = G(r, k=4, lo=2, hi=6)
        xs = raw_sample(r, g)
        j = r.randrange(g.k)
        A = tv(r, min(xs), min(xs) + 1)
        B = tv(r, g.n_[0], g.n_[0] + 1)
        C = tv(r, g.n_[j], g.cf[j] if g.cf[j] != g.n_[j] else g.n_[j] + 1)
        f = F(100 * g.n_[-1], g.N)
        Dd = tv(r, dec(f), dec(F(100 * g.n_[-1], g.N - g.n_[-1])))
        return tf('Ghi lại %s được: %s. Ghép số liệu thành các nhóm %s.' % (g.desc, '; '.join(map(str, xs)), ', '.join('\\(%s\\)' % x for x in g.groups())),
                  [('Số liệu nhỏ nhất bằng \\(%d\\).' % A[0], A[1], 'NB'), ('Nhóm \\(%s\\) có tần số \\(%d\\).' % (g.grp(0), B[0]), B[1], 'NB'),
                   ('Nhóm \\(%s\\) có tần số \\(%d\\).' % (g.grp(j), C[0]), C[1], 'TH'),
                   ('Tần số tương đối của nhóm \\(%s\\) xấp xỉ \\(%s\\%%\\) (làm tròn đến hàng phần trăm).' % (g.grp(g.k - 1), Dd[0]), Dd[1], 'VD')],
                  'Tần số các nhóm: %s; cỡ mẫu \\(%d\\).' % (', '.join('\\(%d\\)' % x for x in g.n_), g.N))

    def ii3(r):    # tần số tích lũy
        g = G(r)
        j = r.randrange(g.k)
        A = tv(r, g.cf[0], g.cf[1])
        B = tv(r, g.cf[-1], g.cf[-1] - g.n_[-1])
        C = tv(r, g.cf[j], g.cf[j] - 1)
        t = r.randint(1, g.k - 1)
        cnt = g.N - g.cf[t - 1]
        Dd = tv(r, cnt, g.cf[t - 1])
        return tf(g.intro(),
                  [('Tần số tích lũy của nhóm đầu tiên là \\(%d\\).' % A[0], A[1], 'NB'), ('Tần số tích lũy của nhóm cuối cùng là \\(%d\\).' % B[0], B[1], 'NB'),
                   ('Tần số tích lũy của nhóm \\(%s\\) là \\(%d\\).' % (g.grp(j), C[0]), C[1], 'TH'),
                   ('Có \\(%d\\) số liệu lớn hơn hoặc bằng \\(%s\\).' % (Dd[0], num(g.a[t])), Dd[1], 'VD')],
                  'Tần số tích lũy: %s.' % ', '.join('\\(%d\\)' % x for x in g.cf))

    def ii4(r):    # tần số tương đối
        g = G(r)
        j, t = r.sample(range(g.k), 2)
        f = lambda i: F(100 * g.n_[i], g.N)
        A = tv(r, g.N, g.k)
        B = TF(r)
        mx = g.n_.index(max(g.n_))
        C = tv(r, dec(f(j)), dec(f(t)) if dec(f(t)) != dec(f(j)) else dec(f(j) + 1))
        Dd = tv(r, dec(f(mx)), dec(f(mx) - 2))
        return tf(g.intro(),
                  [('Mẫu có \\(%d\\) số liệu.' % A[0], A[1], 'NB'), ('Tổng tần số tương đối của các nhóm bằng \\(%s\\).' % ('100\\%' if B else '1\\%'), B, 'NB'),
                   ('Tần số tương đối của nhóm \\(%s\\) xấp xỉ \\(%s\\%%\\).' % (g.grp(j), C[0]), C[1], 'TH'),
                   ('Tần số tương đối lớn nhất trong các nhóm xấp xỉ \\(%s\\%%\\).' % Dd[0], Dd[1], 'VD')],
                  'Tần số tương đối của nhóm thứ \\(i\\) là \\(\\dfrac{n_i}{n}\\cdot 100\\%%\\) (làm tròn đến hàng phần trăm): %s.' % ', '.join('\\(%s\\%%\\)' % dec(f(i)) for i in range(g.k)))

    def iii1(r):
        g = G(r)
        return short(g.intro() + 'Tìm cỡ mẫu.', g.N, '\\(n=%d\\).' % g.N, 'TH')

    def iii2(r):
        g = G(r)
        i, j = sorted(r.sample(range(g.k + 1), 2))
        v = sum(g.n_[i:j])
        return short(g.intro() + 'Có bao nhiêu số liệu thuộc nửa khoảng \\([%s;%s)\\)?' % (num(g.a[i]), num(g.a[j])), v, 'Cộng tần số các nhóm tương ứng: \\(%d\\).' % v, 'TH')

    def iii3(r):
        g = G(r)
        j = r.randrange(g.k)
        return short(g.intro() + 'Tính giá trị đại diện của nhóm \\(%s\\).' % g.grp(j), dec(g.c(j)).replace('{,}', ','), '\\(\\dfrac{%s+%s}{2}=%s\\).' % (num(g.a[j]), num(g.a[j + 1]), dec(g.c(j))), 'TH')

    def iii4(r):
        g = G(r)
        j = r.randrange(g.k)
        f = F(100 * g.n_[j], g.N)
        return sa(g.intro() + 'Tính tần số tương đối (theo %%) của nhóm \\(%s\\).' % g.grp(j), f, '\\(\\dfrac{%d}{%d}\\cdot 100\\%%\\approx %s\\%%\\).' % (g.n_[j], g.N, dec(f)), 'TH')

    def iii5(r):   # tỉ lệ
        g = G(r)
        t = r.randint(1, g.k - 1)
        f = F(100 * (g.N - g.cf[t - 1]), g.N)
        return sa(g.intro() + 'Số liệu không nhỏ hơn \\(%s\\) chiếm bao nhiêu phần trăm?' % num(g.a[t]), f,
                  'Có \\(%d\\) số liệu, chiếm \\(\\dfrac{%d}{%d}\\cdot 100\\%%\\approx %s\\%%\\).' % (g.N - g.cf[t - 1], g.N - g.cf[t - 1], g.N, dec(f)), 'VD')

    def iii6(r):   # thô → nhóm, đếm
        g = G(r, k=4, lo=2, hi=7)
        xs = raw_sample(r, g)
        j = r.randint(1, g.k - 1)
        v = g.N - g.cf[j - 1]
        return short('Ghi lại %s được: %s. Nếu ghép số liệu thành các nhóm %s thì tổng tần số của các nhóm từ \\(%s\\) trở đi bằng bao nhiêu?' % (g.desc, '; '.join(map(str, xs)), ', '.join('\\(%s\\)' % x for x in g.groups()), g.grp(j)),
                     v, 'Đếm các số liệu lớn hơn hoặc bằng \\(%s\\): \\(%d\\).' % (num(g.a[j]), v), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 9. Các số đặc trưng đo xu thế trung tâm của mẫu số liệu ghép nhóm
# =====================================================================
def mode_of(g):
    mx = max(g.n_)
    if g.n_.count(mx) > 1:
        raise ValueError
    j = g.n_.index(mx)
    lo = g.n_[j - 1] if j else 0
    hi = g.n_[j + 1] if j + 1 < g.k else 0
    if 2 * mx - lo - hi == 0:
        raise ValueError
    return j, g.a[j] + F(mx - lo, 2 * mx - lo - hi) * g.h, lo, hi


def mode_sol(g):
    j, M, lo, hi = mode_of(g)
    return '\\(M_o=%s+\\dfrac{%d-%d}{(%d-%d)+(%d-%d)}\\cdot %s\\approx %s\\).' % (num(g.a[j]), g.n_[j], lo, g.n_[j], lo, g.n_[j], hi, num(g.h), dec(M))


@lesson('g11-stats-02')
def _b9():
    def grp_q(r, q, lv='NB'):
        g = G(r)
        i = g.qgroup(q)
        name = {1: 'tứ phân vị thứ nhất \\(Q_1\\)', 2: 'trung vị \\(M_e\\)', 3: 'tứ phân vị thứ ba \\(Q_3\\)'}[q]
        return mcq(r, g.intro() + '%s của mẫu số liệu thuộc nhóm nào?' % name[0].upper() + name[1:] if False else g.intro() + 'Nhóm chứa %s của mẫu số liệu là' % name, m(g.grp(i)),
                   [m(g.grp(j)) for j in range(g.k) if j != i], '\\(\\dfrac{%sn}{4}=%s\\); tần số tích lũy đến nhóm \\(%s\\) là \\(%d\\ge %s\\) (nhóm đầu tiên như vậy).' % ('' if q == 1 else str(q), num(F(q * g.N, 4)), g.grp(i), g.cf[i], num(F(q * g.N, 4))), lv)

    def i1(r):
        return grp_q(r, 2)

    def i2(r):
        return grp_q(r, 1)

    def i3(r):
        return grp_q(r, 3)

    def i4(r):     # nhóm chứa mốt
        g = G(r)
        j, M, lo, hi = mode_of(g)
        return mcq(r, g.intro() + 'Nhóm chứa mốt của mẫu số liệu là', m(g.grp(j)), [m(g.grp(i)) for i in range(g.k) if i != j], 'Nhóm chứa mốt là nhóm có tần số lớn nhất (\\(%d\\)).' % g.n_[j], 'NB')

    def i5(r):     # công thức
        CON = [('Số trung bình của mẫu số liệu ghép nhóm (giá trị đại diện \\(c_i\\), tần số \\(n_i\\), cỡ mẫu \\(n\\)) là',
                '\\(\\overline{x}=\\dfrac{n_1c_1+n_2c_2+\\dots+n_kc_k}{n}\\)', ['\\(\\overline{x}=\\dfrac{c_1+c_2+\\dots+c_k}{k}\\)', '\\(\\overline{x}=\\dfrac{n_1+n_2+\\dots+n_k}{k}\\)', '\\(\\overline{x}=\\dfrac{n_1c_1+n_2c_2+\\dots+n_kc_k}{k}\\)']),
               ('Giả sử nhóm chứa trung vị là \\([u_m;u_{m+1})\\) có tần số \\(n_m\\), \\(C\\) là tổng tần số các nhóm trước nó, \\(n\\) là cỡ mẫu. Trung vị là',
                '\\(M_e=u_m+\\dfrac{\\frac{n}{2}-C}{n_m}(u_{m+1}-u_m)\\)', ['\\(M_e=u_m+\\dfrac{\\frac{n}{2}-C}{n}(u_{m+1}-u_m)\\)', '\\(M_e=u_m+\\dfrac{C-\\frac{n}{2}}{n_m}(u_{m+1}-u_m)\\)', '\\(M_e=\\dfrac{u_m+u_{m+1}}{2}\\)']),
               ('Giả sử nhóm chứa mốt là \\([u_m;u_{m+1})\\), tần số các nhóm \\(m-1, m, m+1\\) là \\(n_{m-1}, n_m, n_{m+1}\\). Mốt là',
                '\\(M_o=u_m+\\dfrac{n_m-n_{m-1}}{(n_m-n_{m-1})+(n_m-n_{m+1})}(u_{m+1}-u_m)\\)', ['\\(M_o=u_m+\\dfrac{n_m-n_{m+1}}{(n_m-n_{m-1})+(n_m-n_{m+1})}(u_{m+1}-u_m)\\)', '\\(M_o=\\dfrac{u_m+u_{m+1}}{2}\\)', '\\(M_o=u_m+\\dfrac{n_m}{n}(u_{m+1}-u_m)\\)'])]
        q, a, w = pick(r, CON)
        return mcq(r, q, a, w, 'Công thức trong SGK.', 'NB')

    def i6(r):     # số trung bình (MCQ)
        g = G(r, k=r.randint(4, 5))
        return mcq(r, g.intro() + 'Số trung bình của mẫu số liệu là' + RT, D2(g.mean()),
                   [D2(sum(g.c(i) for i in range(g.k)) / g.k), D2(sum(F(n) * g.a[i] for i, n in enumerate(g.n_)) / g.N), D2(g.mean() + F(g.h, 2)), D2(g.mean() - 1)],
                   msol(g), 'NB')

    def i7(r):     # cỡ mẫu và vị trí trung vị
        g = G(r)
        return mcq(r, g.intro() + 'Để tìm trung vị, ta tìm nhóm chứa số liệu thứ', m(num(F(g.N, 2))) if g.N % 2 else m('%d \\text{ và } %d' % (g.N // 2, g.N // 2 + 1)) if False else m(num(F(g.N, 2))),
                   [m(num(x)) for x in (F(g.N, 4), F(3 * g.N, 4), g.N, F(g.k, 2)) if x != F(g.N, 2)], 'Trung vị ứng với vị trí \\(\\dfrac{n}{2}=%s\\).' % num(F(g.N, 2)), 'NB')

    def i8(r):     # giá trị đại diện các nhóm
        g = G(r)
        good = [g.c(i) for i in range(g.k)]
        return mcq(r, g.intro() + 'Các giá trị đại diện của các nhóm lần lượt là', m('; '.join(num(x) for x in good)),
                   [m('; '.join(num(x) for x in xs)) for xs in (g.a[:-1], g.a[1:], [x + g.h for x in good])], 'Giá trị đại diện là trung điểm của mỗi nhóm.', 'NB')

    def i9(r):
        g = G(r)
        return mcq(r, g.intro() + 'Trung vị của mẫu số liệu là' + RT, D2(g.Q(2)), [D2(x) for x in g.Qwrong(2)], qsol(g, 2).replace('Q_2', 'M_e').replace('\\dfrac{2n}{4}', '\\dfrac{n}{2}'), 'TH')

    def i10(r):
        g = G(r)
        j, M, lo, hi = mode_of(g)
        wr = [g.c(j), g.a[j] + F(g.n_[j] - hi, 2 * g.n_[j] - lo - hi) * g.h, g.a[j] + F(g.n_[j], g.N) * g.h, M + g.h / 2]
        return mcq(r, g.intro() + 'Mốt của mẫu số liệu là' + RT, D2(M), [D2(x) for x in wr if dec(x) != dec(M)], mode_sol(g), 'TH')

    def i11(r):
        g = G(r)
        q = pick(r, [1, 3])
        return mcq(r, g.intro() + 'Tứ phân vị thứ %s của mẫu số liệu là' % ('nhất' if q == 1 else 'ba') + RT, D2(g.Q(q)), [D2(x) for x in g.Qwrong(q) if dec(x) != dec(g.Q(q))], qsol(g, q), 'TH')

    def i12(r):    # tần số ẩn từ số trung bình
        g = G(r, k=4)
        j = r.randrange(g.k)
        x = g.n_[j]
        return mcq(r, 'Cho mẫu số liệu ghép nhóm về %s:%sBiết số trung bình của mẫu số liệu bằng \\(%s\\). Giá trị của \\(x\\) là' % (g.desc, g.table(['\\(%d\\)' % v if i != j else '\\(x\\)' for i, v in enumerate(g.n_)]), num(g.mean())),
                   m(str(x)), [m(str(y)) for y in (x + 1, x - 1 if x > 1 else x + 3, x + 2) if y != x], 'Giải phương trình \\(\\dfrac{\\sum n_ic_i}{n}=%s\\) ẩn \\(x\\) được \\(x=%d\\).' % (num(g.mean()), x), 'TH')

    def ii1(r):
        g = G(r)
        A = tv(r, g.N, g.N - 1)
        i2 = g.qgroup(2)
        B = tv(r, g.grp(i2), g.grp((i2 + 1) % g.k))
        C = tv(r, dec(g.mean()), dec(g.mean() + F(g.h, 2)))
        Dd = tv(r, dec(g.Q(2)), dec(g.Qwrong(2)[0]) if dec(g.Qwrong(2)[0]) != dec(g.Q(2)) else dec(g.Q(2) + 1))
        return tf(g.intro(),
                  [('Cỡ mẫu là \\(%d\\).' % A[0], A[1], 'NB'), ('Trung vị thuộc nhóm \\(%s\\).' % B[0], B[1], 'NB'),
                   ('Số trung bình của mẫu số liệu xấp xỉ \\(%s\\) (làm tròn đến hàng phần trăm).' % C[0], C[1], 'TH'),
                   ('Trung vị của mẫu số liệu xấp xỉ \\(%s\\) (làm tròn đến hàng phần trăm).' % Dd[0], Dd[1], 'VD')],
                  msol(g) + ' ' + qsol(g, 2).replace('Q_2', 'M_e').replace('\\dfrac{2n}{4}', '\\dfrac{n}{2}'))

    def ii2(r):
        g = G(r)
        j, M, lo, hi = mode_of(g)
        A = tv(r, g.grp(j), g.grp((j + 1) % g.k))
        B = TF(r)
        C = tv(r, dec(M), dec(g.c(j)) if dec(g.c(j)) != dec(M) else dec(M + 1))
        Dd = tv(r, dec(g.Q(3)), dec(g.Q(1)))
        return tf(g.intro(),
                  [('Nhóm chứa mốt là \\(%s\\).' % A[0], A[1], 'NB'), ('Nhóm chứa tứ phân vị thứ ba là \\(%s\\).' % g.grp(g.qgroup(3) if B else (g.qgroup(3) + 1) % g.k), B or g.qgroup(3) == (g.qgroup(3) + 1) % g.k, 'NB'),
                   ('Mốt của mẫu số liệu xấp xỉ \\(%s\\).' % C[0], C[1], 'TH'), ('Tứ phân vị thứ ba xấp xỉ \\(%s\\).' % Dd[0], Dd[1], 'VD')],
                  mode_sol(g) + ' ' + qsol(g, 3))

    def ii3(r):    # Q1, Q3
        g = G(r)
        A = tv(r, g.grp(g.qgroup(1)), g.grp(g.qgroup(3)) if g.qgroup(3) != g.qgroup(1) else g.grp((g.qgroup(1) + 1) % g.k))
        B = tv(r, num(F(3 * g.N, 4)), num(F(g.N, 4)))
        C = tv(r, dec(g.Q(1)), dec(g.Qwrong(1)[0]) if dec(g.Qwrong(1)[0]) != dec(g.Q(1)) else dec(g.Q(1) + 1))
        Dd = tv(r, dec(g.Q(3) - g.Q(1)), dec(g.Q(3) + g.Q(1)))
        return tf(g.intro(),
                  [('Nhóm chứa tứ phân vị thứ nhất là \\(%s\\).' % A[0], A[1], 'NB'), ('Tứ phân vị thứ ba ứng với vị trí \\(\\dfrac{3n}{4}=%s\\).' % B[0], B[1], 'NB'),
                   ('\\(Q_1\\approx %s\\).' % C[0], C[1], 'TH'), ('\\(Q_3-Q_1\\approx %s\\).' % Dd[0], Dd[1], 'VD')],
                  qsol(g, 1) + ' ' + qsol(g, 3))

    def ii4(r):    # so sánh hai lớp
        g1, g2 = G(r), None
        g2 = G(r, k=g1.k, ctx=None)
        g2.a, g2.h, g2.desc, g2.qty, g2.fname = g1.a, g1.h, g1.desc, g1.qty, g1.fname
        g2.N = sum(g2.n_)
        g2.cf = [sum(g2.n_[:i + 1]) for i in range(g2.k)]
        m1, m2 = g1.mean(), g2.mean()
        if dec(m1) == dec(m2):
            raise ValueError
        A = tv(r, dec(m1), dec(m1 + 1))
        B = tv(r, dec(m2), dec(m2 - 1))
        bigger = 'nhóm I' if m1 > m2 else 'nhóm II'
        C = TF(r)
        Dd = tv(r, dec(abs(m1 - m2)), dec(abs(m1 - m2) + F(g1.h, 2)))
        tab = vtable([g1.qty, 'Nhóm I', 'Nhóm II'], g1.groups(), ['\\(%d\\)' % x for x in g1.n_], ['\\(%d\\)' % x for x in g2.n_])
        return tf('Bảng sau thống kê %s ở hai nhóm I và II:%s' % (g1.desc, tab),
                  [('Số trung bình của nhóm I xấp xỉ \\(%s\\).' % A[0], A[1], 'NB'), ('Số trung bình của nhóm II xấp xỉ \\(%s\\).' % B[0], B[1], 'NB'),
                   ('Số trung bình của %s lớn hơn.' % (bigger if C else ('nhóm II' if bigger == 'nhóm I' else 'nhóm I')), C, 'TH'),
                   ('Hai số trung bình chênh lệch nhau khoảng \\(%s\\).' % Dd[0], Dd[1], 'VD')],
                  'Nhóm I: ' + msol(g1) + ' Nhóm II: ' + msol(g2))

    def iii1(r):
        g = G(r)
        return sa(g.intro() + 'Tính số trung bình của mẫu số liệu.', g.mean(), msol(g), 'TH')

    def iii2(r):
        g = G(r)
        return sa(g.intro() + 'Tính trung vị của mẫu số liệu.', g.Q(2), qsol(g, 2).replace('Q_2', 'M_e').replace('\\dfrac{2n}{4}', '\\dfrac{n}{2}'), 'TH')

    def iii3(r):
        g = G(r)
        j, M, lo, hi = mode_of(g)
        return sa(g.intro() + 'Tính mốt của mẫu số liệu.', M, mode_sol(g), 'TH')

    def iii4(r):
        g = G(r)
        q = pick(r, [1, 3])
        return sa(g.intro() + 'Tính tứ phân vị thứ %s của mẫu số liệu.' % ('nhất' if q == 1 else 'ba'), g.Q(q), qsol(g, q), 'TH')

    def iii5(r):   # tần số ẩn
        g = G(r, k=4)
        j = r.randrange(g.k)
        x = g.n_[j]
        return short('Cho mẫu số liệu ghép nhóm về %s:%sBiết số trung bình của mẫu số liệu bằng \\(%s\\). Tìm \\(x\\).' % (g.desc, g.table(['\\(%d\\)' % v if i != j else '\\(x\\)' for i, v in enumerate(g.n_)]), num(g.mean())),
                     x, 'Lập phương trình \\(\\dfrac{\\sum n_ic_i}{n}=%s\\) với ẩn \\(x\\), giải được \\(x=%d\\).' % (num(g.mean()), x), 'VD')

    def iii6(r):   # Q3 - Q1
        g = G(r)
        v = g.Q(3) - g.Q(1)
        return sa(g.intro() + 'Gọi \\(Q_1, Q_3\\) là các tứ phân vị thứ nhất và thứ ba. Tính \\(Q_3-Q_1\\).', v, qsol(g, 1) + ' ' + qsol(g, 3), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
