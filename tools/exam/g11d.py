# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK1, Chương V: Giới hạn. Hàm số liên tục (Bài 15–17).
Dạng câu bám đề cương ôn tập HK1; số liệu do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, fit4, poly
from g12 import lesson

TF = lambda r: r.random() < .5
INF, NINF = '+\\infty', '-\\infty'


def tv(r, right, wrong):
    s = right if TF(r) else wrong
    try:
        same = abs(float(s) - float(right)) < 1e-12
    except (TypeError, ValueError):
        same = s == right
    return s, same


def sa(q, v, sol, lv):
    a, w = fit4(float(v))
    if abs(float(v) - float(a.replace(',', '.'))) > 1e-9:
        q = q.rstrip('.?') + ' (làm tròn kết quả đến %s)%s' % (w, '?' if q.rstrip().endswith('?') else '.')
    return short(q, a, sol, lv)


def cx(c, v):
    return v if c == 1 else '-' + v if c == -1 else '0\\cdot ' + v if c == 0 else '%d%s' % (c, v)


def lim(expr, to='n\\to+\\infty'):
    return '\\lim\\limits_{%s}%s' % (to, expr)


def L(x):
    return x if isinstance(x, str) else num(x)


def mau(roots):
    """tích các nhân tử (x − x0), viết x thay cho (x) và đặt lên đầu"""
    s = ['(x%+d)' % -x for x in roots if x]
    return ('x' if 0 in roots else '') + (s[0][1:-1] if len(roots) == 1 and s else ''.join(s))


def dfr(a, b):
    return '\\dfrac{%s}{%s}' % (a, b)


# =====================================================================
# Bài 15. Giới hạn của dãy số
# =====================================================================
ZERO = ['\\dfrac{1}{n}', '\\dfrac{1}{n^2}', '\\left(\\dfrac{2}{3}\\right)^n', '\\left(-\\dfrac{1}{2}\\right)^n', '\\dfrac{(-1)^n}{n}', '\\dfrac{1}{\\sqrt n}', '(0{,}9)^n', '\\dfrac{5}{n+1}']
NZERO = ['\\left(\\dfrac{3}{2}\\right)^n', 'n', '(-1)^n', '\\dfrac{n+1}{n}', '2^n', 'n^2-1', '\\dfrac{2n}{n+3}', '(1{,}2)^n']


@lesson('g11-limits-03')
def _b15():
    def i1(r):
        if TF(r):
            return mcq(r, 'Dãy số nào sau đây có giới hạn bằng \\(0\\)?', m('u_n=' + pick(r, ZERO)), [m('u_n=' + x) for x in r.sample(NZERO, 3)],
                       '\\(\\lim\\dfrac{1}{n^k}=0\\) \\((k\\gt 0)\\), \\(\\lim q^n=0\\) khi \\(|q|\\lt 1\\).', 'NB')
        return mcq(r, 'Dãy số nào sau đây không có giới hạn bằng \\(0\\)?', m('u_n=' + pick(r, NZERO)), [m('u_n=' + x) for x in r.sample(ZERO, 3)],
                   '\\(\\lim\\dfrac{1}{n^k}=0\\) \\((k\\gt 0)\\), \\(\\lim q^n=0\\) khi \\(|q|\\lt 1\\).', 'NB')

    def i2(r):     # bậc 1 / bậc 1
        a, b, c, d = nz(r, -7, 7), r.randint(-9, 9), nz(r, -6, 6), r.randint(-9, 9)
        v = F(a, c)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(poly([a, b], 'n'), poly([c, d], 'n'))), m(num(v)), [m(L(x)) for x in (F(b, d) if d else F(a, c) + 1, F(c, a), INF, v + 1) if x != v],
                   'Chia tử và mẫu cho \\(n\\): giới hạn bằng \\(\\dfrac{%d}{%d}=%s\\).' % (a, c, num(v)), 'NB')

    def i3(r):     # bậc 2 / bậc 2
        a, b, c = nz(r, -6, 6), r.randint(-6, 6), r.randint(-6, 6)
        p, q, s = nz(r, -6, 6), r.randint(-6, 6), r.randint(-6, 6)
        v = F(a, p)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(poly([a, b, c], 'n'), poly([p, q, s], 'n'))), m(num(v)),
                   [m(L(x)) for x in (F(c, s) if s else v + 2, F(b, q) if q else v - 1, 0, INF, -v) if x != v], 'Chia tử và mẫu cho \\(n^2\\): \\(\\dfrac{%d}{%d}=%s\\).' % (a, p, num(v)), 'NB')

    def i4(r):     # tổng CSN lùi vô hạn – công thức
        W = ['\\dfrac{u_1}{1+q}', '\\dfrac{u_1}{q-1}', 'u_1(1-q)', '\\dfrac{1}{1-q}', '\\dfrac{u_1q}{1-q}']
        return mcq(r, 'Cấp số nhân lùi vô hạn \\((u_n)\\) có số hạng đầu \\(u_1\\), công bội \\(q\\) \\((|q|\\lt 1)\\). Tổng \\(S=u_1+u_2+\\dots\\) bằng', m('S=\\dfrac{u_1}{1-q}'), [m('S=' + x) for x in r.sample(W, 3)],
                   'Công thức tổng cấp số nhân lùi vô hạn.', 'NB')

    def i5(r):     # dạng a^n
        a, b = pick(r, [(2, 3), (3, 4), (2, 5), (3, 5), (4, 5)])
        p, q = nz(r, -5, 5), nz(r, -5, 5)
        c, d = nz(r, -5, 5), nz(r, -5, 5)
        v = F(q, d)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr('%s\\cdot %d^n%s%s\\cdot %d^n' % (p, a, '+' if q > 0 else '-', abs(q), b), '%s\\cdot %d^n%s%s\\cdot %d^n' % (c, a, '+' if d > 0 else '-', abs(d), b))),
                   m(num(v)), [m(L(x)) for x in (F(p, c), INF, 0, -v, v + 1) if x != v], 'Chia tử và mẫu cho \\(%d^n\\), dùng \\(\\lim\\left(\\dfrac{%d}{%d}\\right)^n=0\\): giới hạn bằng \\(\\dfrac{%d}{%d}=%s\\).' % (b, a, b, q, d, num(v)), 'NB')

    def i6(r):     # phép toán giới hạn
        a, b = nz(r, -6, 6), nz(r, -6, 6)
        op = pick(r, [('u_n+v_n', a + b), ('u_n-v_n', a - b), ('u_n\\cdot v_n', a * b), ('\\dfrac{u_n}{v_n}', F(a, b)), ('2u_n+3v_n', 2 * a + 3 * b)])
        return mcq(r, 'Cho \\(\\lim u_n=%d\\) và \\(\\lim v_n=%d\\). Giá trị của \\(\\lim(%s)\\) bằng' % (a, b, op[0]) if op[0][0] != '\\' else 'Cho \\(\\lim u_n=%d\\) và \\(\\lim v_n=%d\\). Giá trị của \\(\\lim %s\\) bằng' % (a, b, op[0]),
                   m(num(op[1])), [m(num(x)) for x in (a + b, a - b, a * b, F(b, a), a + 3 * b) if x != op[1]][:3], 'Quy tắc tính giới hạn của tổng, hiệu, tích, thương.', 'NB')

    def i7(r):     # giới hạn vô cực
        cases = [('n^3-%dn^2' % r.randint(1, 9), INF), ('-2n^2+%dn' % r.randint(1, 9), NINF), ('\\sqrt{n}+%d' % r.randint(1, 9), INF), ('%d-n' % r.randint(1, 9), NINF),
                 ('%d^n' % pick(r, [2, 3, 5]), INF), ('\\dfrac{n^2+1}{n}', INF), ('\\dfrac{1-n^2}{n+%d}' % r.randint(1, 5), NINF)]
        e, v = pick(r, cases)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\left(%s\\right)' % e), m(v), [m(x) for x in (INF, NINF, '0', '1') if x != v], 'Xét số hạng có bậc cao nhất (hoặc cơ số lớn nhất).', 'NB')

    def i8(r):     # giới hạn hằng, 1/n^k
        c = nz(r, -9, 9)
        k = r.randint(1, 4)
        e = pick(r, [('%d+\\dfrac{%d}{n^{%d}}' % (c, nz(r, -9, 9), k), F(c)), ('%d-\\dfrac{1}{%d^n}' % (c, pick(r, [2, 3, 5])), F(c)), ('\\dfrac{%dn^{%d}+1}{n^{%d}}' % (c, k, k), F(c))])
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\left(%s\\right)' % e[0]), m(num(e[1])), [m(L(x)) for x in (0, INF, e[1] + 1, -e[1]) if x != e[1]], 'Dùng \\(\\lim c=c\\), \\(\\lim\\dfrac{1}{n^k}=0\\), \\(\\lim q^n=0\\) \\((|q|\\lt 1)\\).', 'NB')

    def i9(r):     # bậc khác nhau
        kind = pick(r, ['0', 'inf'])
        a, b, c = nz(r, -5, 5), r.randint(-5, 5), r.randint(-6, 6)
        p, q = nz(r, -5, 5), r.randint(-6, 6)
        if kind == '0':
            e, v = dfr(poly([a, b], 'n'), poly([p, 0, q], 'n')), '0'
        else:
            e = dfr(poly([a, b, c], 'n'), poly([p, q], 'n'))
            v = INF if a * p > 0 else NINF
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(e), m(v), [m(x) for x in ('0', INF, NINF, num(F(a, p))) if x != v][:3],
                   'So sánh bậc của tử và mẫu (chia cho lũy thừa bậc cao nhất của mẫu).', 'TH')

    def i10(r):    # √(n²+an) − n
        a = nz(r, -9, 9)
        b = r.randint(-5, 5)
        v = F(a, 2)
        e = '\\left(\\sqrt{n^2%+dn%s}-n\\right)' % (a, ('%+d' % b) if b else '')
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(e), m(num(v)), [m(L(x)) for x in (a, 0, INF, -v) if x != v],
                   'Nhân liên hợp: \\(\\dfrac{%dn%s}{\\sqrt{n^2%+dn%s}+n}\\to\\dfrac{%d}{2}\\).' % (a, ('%+d' % b) if b else '', a, ('%+d' % b) if b else '', a), 'TH')

    def i11(r):    # tổng CSN lùi vô hạn
        u1 = nz(r, -9, 12)
        q = pick(r, [F(1, 2), F(-1, 2), F(1, 3), F(-1, 3), F(2, 3), F(1, 4), F(3, 4), F(-2, 5)])
        S = u1 / (1 - q)
        return mcq(r, 'Tổng của cấp số nhân lùi vô hạn có \\(u_1=%d\\), \\(q=%s\\) bằng' % (u1, num(q)), m(num(S)), [m(num(x)) for x in (u1 / (1 + q), u1 * q / (1 - q), u1 * (1 - q), S + 1) if x != S],
                   '\\(S=\\dfrac{u_1}{1-q}=\\dfrac{%d}{1-\\left(%s\\right)}=%s\\).' % (u1, num(q), num(S)), 'TH')

    def i12(r):    # số thập phân tuần hoàn
        k = pick(r, [1, 2])
        if k == 1:
            d = r.randint(1, 8)
            v = F(d, 9)
            s = '0{,}(%d)' % d
        else:
            d = r.randint(10, 98)
            if d % 11 == 0:
                raise ValueError
            v = F(d, 99)
            s = '0{,}(%02d)' % d
        return mcq(r, 'Số thập phân vô hạn tuần hoàn \\(%s\\) được viết dưới dạng phân số là' % s, m(num(v)), [m(num(x)) for x in (F(int(str(d)), 10 ** k), F(d, 10 ** k - 1) * 10 if F(d, 10 ** k - 1) * 10 < 1 else F(d, 10 ** k + 1), v + F(1, 10 ** k - 1))],
                   '\\(%s=\\dfrac{%d}{%s}+\\dfrac{%d}{%s^2}+\\dots=\\dfrac{%d}{%d}=%s\\) (tổng cấp số nhân lùi vô hạn).' % (s, d, '10' if k == 1 else '100', d, '10' if k == 1 else '100', d, 10 ** k - 1, num(v)), 'TH')

    def ii1(r):
        a, b, c, d = nz(r, -6, 6), r.randint(-8, 8), nz(r, -5, 5), r.randint(1, 8)
        if a * d - b * c == 0:
            raise ValueError
        Lv = F(a, c)
        A = tv(r, F(a + b, c + d) if c + d else 7, F(a + b, c + d) + 1 if c + d else 8)
        if c + d == 0:
            raise ValueError
        B = tv(r, Lv, F(b, d))
        Kv = F(b * c - a * d, c)
        Cc = tv(r, Kv, -Kv)
        Dv = 'u_n%s%s' % ('\\gt' if Kv * c > 0 else '\\lt', num(Lv))
        D = TF(r)
        return tf('Cho dãy số \\(u_n=%s\\).' % dfr(poly([a, b], 'n'), poly([c, d], 'n')),
                  [('\\(u_1=%s\\).' % num(A[0]), A[1], 'NB'), ('\\(\\lim u_n=%s\\).' % num(B[0]), B[1], 'NB'),
                   ('\\(u_n=%s%s\\cdot\\dfrac{1}{%s}\\) với mọi \\(n\\ge 1\\).' % (num(Lv), ('+' if Cc[0] > 0 else '') + num(Cc[0]), poly([c, d], 'n')), Cc[1], 'TH'),
                   ('Với \\(n\\) đủ lớn, \\(u_n%s%s\\).' % (('\\gt' if (Kv * c > 0) == D else '\\lt'), num(Lv)), D, 'VD')],
                  'Chia tử cho mẫu: \\(u_n=%s%s\\cdot\\dfrac{1}{%s}\\); \\(\\lim\\dfrac{1}{%s}=0\\) nên \\(\\lim u_n=%s\\).' % (num(Lv), ('+' if Kv > 0 else '') + num(Kv), poly([c, d], 'n'), poly([c, d], 'n'), num(Lv)))

    def ii2(r):
        u1 = r.randint(1, 12)
        q = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(-1, 2), F(-1, 3)])
        S = u1 / (1 - q)
        k = r.randint(2, 4)
        tail = u1 * q ** (k - 1) / (1 - q)
        A = TF(r)
        B = tv(r, u1 * q, u1 + q)
        Cc = tv(r, S, u1 / (1 + q))
        D = tv(r, tail, S - u1 * q ** (k - 1))
        return tf('Cho cấp số nhân \\((u_n)\\) có \\(u_1=%d\\) và công bội \\(q=%s\\).' % (u1, num(q)),
                  [('\\(\\lim q^n=%s\\).' % ('0' if A else '1'), A, 'NB'), ('\\(u_2=%s\\).' % num(B[0]), B[1], 'NB'),
                   ('\\(u_1+u_2+u_3+\\dots=%s\\).' % num(Cc[0]), Cc[1], 'TH'), ('\\(u_{%d}+u_{%d}+u_{%d}+\\dots=%s\\).' % (k, k + 1, k + 2, num(D[0])), D[1], 'VD')],
                  '\\(|q|\\lt 1\\) nên \\(\\lim q^n=0\\); \\(S=\\dfrac{u_1}{1-q}=%s\\); tổng từ \\(u_{%d}\\) là cấp số nhân lùi vô hạn có số hạng đầu \\(u_{%d}=%s\\): \\(%s\\).' % (num(S), k, k, num(u1 * q ** (k - 1)), num(tail)))

    def ii3(r):    # nhiều giới hạn
        a, p = nz(r, -6, 6), nz(r, -6, 6)
        b = nz(r, -9, 9)
        it = [('\\(%s=%s\\).' % (lim(dfr(poly([a, 0, 1], 'n'), poly([p, -1, 0], 'n'))), num(F(a, p))), '\\(%s=%s\\).' % (lim(dfr(poly([a, 0, 1], 'n'), poly([p, -1, 0], 'n'))), num(F(p, a)) if F(p, a) != F(a, p) else num(F(a, p) + 1)), 'NB'),
              ('\\(%s=0\\).' % lim('\\dfrac{%d}{n^2+1}' % b), '\\(%s=%d\\).' % (lim('\\dfrac{%d}{n^2+1}' % b), b), 'NB'),
              ('\\(%s=%s\\).' % (lim('\\left(\\sqrt{n^2%+dn}-n\\right)' % (2 * b)), b), '\\(%s=%s\\).' % (lim('\\left(\\sqrt{n^2%+dn}-n\\right)' % (2 * b)), 2 * b), 'TH'),
              ('\\(%s=%s\\).' % (lim('\\dfrac{%d^{n+1}+1}{%d^n+3}' % (abs(a) + 1, abs(a) + 1)), abs(a) + 1), '\\(%s=1\\).' % lim('\\dfrac{%d^{n+1}+1}{%d^n+3}' % (abs(a) + 1, abs(a) + 1)), 'VD')]
        items = []
        for t, f, lv in it:
            ok = TF(r)
            items.append((t if ok else f, ok, lv))
        return tf('Xét tính đúng/sai của các khẳng định sau.', items, 'Chia cho lũy thừa bậc cao nhất; nhân liên hợp: \\(\\sqrt{n^2+cn}-n=\\dfrac{cn}{\\sqrt{n^2+cn}+n}\\to\\dfrac{c}{2}\\); chia tử và mẫu cho \\(%d^n\\).' % (abs(a) + 1))

    def ii4(r):    # hình vuông lồng nhau
        a = r.randint(2, 12)
        A = tv(r, a * a, 4 * a)
        B = tv(r, F(a * a, 2), F(a * a, 4))
        k = r.randint(3, 6)
        Cc = tv(r, F(a * a, 2 ** (k - 1)), F(a * a, 2 ** k))
        D = tv(r, 2 * a * a, F(4 * a * a, 3))
        return tf('Cho hình vuông \\(H_1\\) cạnh \\(%d\\). Nối trung điểm các cạnh của \\(H_1\\) được hình vuông \\(H_2\\); tiếp tục như vậy được dãy hình vuông \\(H_1, H_2, H_3,\\dots\\). Gọi \\(S_n\\) là diện tích của \\(H_n\\).' % a,
                  [('\\(S_1=%s\\).' % num(A[0]), A[1], 'NB'), ('\\(S_2=%s\\).' % num(B[0]), B[1], 'NB'), ('\\(S_{%d}=%s\\).' % (k, num(Cc[0])), Cc[1], 'TH'),
                   ('\\(S_1+S_2+S_3+\\dots=%s\\).' % num(D[0]), D[1], 'VD')],
                  'Diện tích mỗi hình vuông bằng một nửa hình trước: \\(S_n=%d\\cdot\\left(\\dfrac12\\right)^{n-1}\\); tổng \\(=\\dfrac{%d}{1-\\frac12}=%d\\).' % (a * a, a * a, 2 * a * a))

    def iii1(r):
        a, b, c = nz(r, -9, 9), r.randint(-9, 9), r.randint(-9, 9)
        p, q, s = nz(r, -6, 6), r.randint(-9, 9), r.randint(-9, 9)
        return sa('Tính \\(%s\\).' % lim(dfr(poly([a, b, c], 'n'), poly([p, q, s], 'n'))), F(a, p), 'Chia tử và mẫu cho \\(n^2\\): \\(%s\\).' % num(F(a, p)), 'TH')

    def iii2(r):
        a, b = nz(r, -9, 9), r.randint(-9, 9)
        k = pick(r, [1, 2, 3])
        v = F(a, 2) * k if False else F(a, 2 * k)
        e = '\\left(\\sqrt{%dn^2%+dn%s}-%dn\\right)' % (k * k, a, ('%+d' % b) if b else '', k)
        return sa('Tính \\(%s\\).' % lim(e), v, 'Nhân liên hợp được giới hạn \\(\\dfrac{%d}{%d}=%s\\).' % (a, 2 * k, num(v)), 'TH')

    def iii3(r):
        u1 = nz(r, -20, 30)
        q = pick(r, [F(1, 2), F(-1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(-1, 3)])
        return sa('Tính tổng \\(S=%s%s%s%s+\\dots\\) của cấp số nhân lùi vô hạn.' % (num(u1), '+' if u1 * q > 0 else '', num(u1 * q), ('+' if u1 * q * q > 0 else '') + num(u1 * q * q)), u1 / (1 - q),
                  '\\(u_1=%d\\), \\(q=%s\\), \\(S=\\dfrac{u_1}{1-q}=%s\\).' % (u1, num(q), num(u1 / (1 - q))), 'TH')

    def iii4(r):
        d = r.randint(10, 98)
        v = F(d, 99)
        return short('Số thập phân vô hạn tuần hoàn \\(0{,}(%02d)\\) viết được dưới dạng phân số tối giản \\(\\dfrac{a}{b}\\) \\((a, b\\in\\mathbb N^*)\\). Tính \\(a+b\\).' % d, v.numerator + v.denominator,
                     '\\(0{,}(%02d)=\\dfrac{%d}{99}=%s\\) nên \\(a+b=%d\\).' % (d, d, num(v), v.numerator + v.denominator), 'TH')

    def iii5(r):   # bóng nảy vô hạn
        h = r.randint(2, 20)
        q = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(2, 5), F(3, 5)])
        tot = h + 2 * h * q / (1 - q)
        return sa('Một quả bóng được thả rơi từ độ cao \\(%d\\) m, mỗi lần chạm đất lại nảy lên độ cao bằng \\(%s\\) độ cao trước đó. Giả sử quá trình này tiếp diễn mãi. Tính tổng quãng đường (m) bóng di chuyển.' % (h, num(q)), tot,
                  'Tổng \\(=%d+2\\cdot\\dfrac{%d\\cdot %s}{1-%s}=%s\\).' % (h, h, num(q), num(q), num(tot)), 'VD')

    def iii6(r):   # tham số
        a = nz(r, -6, 6)
        c = nz(r, -5, 5)
        L_ = F(r.randint(-12, 12), 1)
        # lim (a n² + 2)/(c n² + m n) ... dùng: lim (m n + 3)/(c n − 1) = L ⇒ m = cL
        mval = c * L_
        if mval.denominator != 1 or mval == 0:
            raise ValueError
        return short('Tìm tham số \\(m\\) để \\(%s=%s\\).' % (lim(dfr('mn+%d' % r.randint(1, 9), poly([c, -r.randint(1, 9)], 'n'))), num(L_)), int(mval),
                     'Giới hạn bằng \\(\\dfrac{m}{%d}\\) nên \\(\\dfrac{m}{%d}=%s\\Leftrightarrow m=%d\\).' % (c, c, num(L_), mval), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 16. Giới hạn của hàm số
# =====================================================================
@lesson('g11-limits-04')
def _b16():
    def i1(r):     # thay số
        c = [nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5)]
        x0 = r.randint(-3, 3)
        v = c[0] * x0 * x0 + c[1] * x0 + c[2]
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\left(%s\\right)' % poly(c), 'x\\to %d' % x0), m(str(v)), [m(str(x)) for x in (v + 1, -v if v else 2, c[2], v - c[0])],
                   'Hàm đa thức: thay \\(x=%d\\) được \\(%d\\).' % (x0, v), 'NB')

    def i2(r):     # x → ±∞ bậc 1 / bậc 1
        a, b, c, d = nz(r, -7, 7), r.randint(-9, 9), nz(r, -6, 6), r.randint(-9, 9)
        to = pick(r, ['x\\to+\\infty', 'x\\to-\\infty'])
        v = F(a, c)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(poly([a, b]), poly([c, d])), to), m(num(v)), [m(L(x)) for x in (F(b, d) if d else v + 1, F(c, a), INF, NINF) if x != v][:3],
                   'Chia tử và mẫu cho \\(x\\): \\(\\dfrac{%d}{%d}=%s\\).' % (a, c, num(v)), 'NB')

    def i3(r):     # c/x^k
        c = nz(r, -9, 9)
        k = r.randint(1, 4)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\dfrac{%d}{x^{%d}}' % (c, k), pick(r, ['x\\to+\\infty', 'x\\to-\\infty'])), m('0'), [m(x) for x in (str(c), INF, NINF)],
                   '\\(\\lim\\dfrac{c}{x^k}=0\\) khi \\(x\\to\\pm\\infty\\).', 'NB')

    def i4(r):     # một phía 1/(x−a)
        a = r.randint(-5, 5)
        side = pick(r, ['+', '-'])
        k = nz(r, -5, 5)
        v = INF if (k > 0) == (side == '+') else NINF
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\dfrac{%d}{x%+d}' % (k, -a) if a else '\\dfrac{%d}{x}' % k, 'x\\to %d^{%s}' % (a, side)), m(v), [m(x) for x in (INF, NINF, '0', str(k)) if x != v][:3],
                   'Khi \\(x\\to %d^{%s}\\), mẫu dần tới \\(0\\) và %s, tử bằng \\(%d\\).' % (a, side, 'dương' if side == '+' else 'âm', k), 'NB')

    def i5(r):     # hàm phân thức liên tục tại x0
        a, b, c, d = nz(r, -5, 5), r.randint(-6, 6), nz(r, -4, 4), r.randint(-6, 6)
        x0 = r.randint(-3, 3)
        if c * x0 + d == 0:
            raise ValueError
        v = F(a * x0 + b, c * x0 + d)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(poly([a, b]), poly([c, d])), 'x\\to %d' % x0), m(num(v)), [m(L(x)) for x in (F(a, c), -v if v else 1, v + 1, INF) if x != v][:3] + [m(num(v + 2))],
                   'Thay \\(x=%d\\) (mẫu khác 0): \\(%s\\).' % (x0, num(v)), 'NB')

    def i6(r):     # đa thức tại vô cực
        a = nz(r, -4, 4)
        n_ = pick(r, [2, 3, 4])
        to = pick(r, ['+', '-'])
        sign = a * ((-1) ** n_ if to == '-' else 1)
        v = INF if sign > 0 else NINF
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\left(%s\\right)' % poly([a] + [r.randint(-5, 5) for _ in range(n_)]), 'x\\to%s\\infty' % to), m(v), [m(x) for x in (INF, NINF, '0', str(a)) if x != v][:3],
                   'Đa thức có giới hạn cùng dấu với số hạng bậc cao nhất \\(%dx^{%d}\\).' % (a, n_), 'NB')

    def i7(r):     # điều kiện tồn tại giới hạn
        a, b = r.randint(-6, 6), r.randint(-6, 6)
        same = TF(r)
        b = a if same else b if b != a else a + 1
        return mcq(r, 'Cho hàm số \\(f(x)\\) có \\(%s=%d\\) và \\(%s=%d\\). Khẳng định nào sau đây đúng?' % (lim('f(x)', 'x\\to 1^-'), a, lim('f(x)', 'x\\to 1^+'), b),
                   ('\\(%s=%d\\)' % (lim('f(x)', 'x\\to 1'), a)) if same else 'Không tồn tại \\(%s\\)' % lim('f(x)', 'x\\to 1'),
                   (['Không tồn tại \\(%s\\)' % lim('f(x)', 'x\\to 1'), '\\(%s=%d\\)' % (lim('f(x)', 'x\\to 1'), a + 1), '\\(f(1)=%d\\)' % a] if same else
                    ['\\(%s=%d\\)' % (lim('f(x)', 'x\\to 1'), a), '\\(%s=%d\\)' % (lim('f(x)', 'x\\to 1'), b), '\\(%s=%s\\)' % (lim('f(x)', 'x\\to 1'), num(F(a + b, 2)))]),
                   'Giới hạn tại \\(x_0\\) tồn tại khi và chỉ khi hai giới hạn một phía tồn tại và bằng nhau.', 'NB')

    def i8(r):     # lim x→∞ bậc 2/bậc 2
        a, b, c = nz(r, -6, 6), r.randint(-6, 6), r.randint(-6, 6)
        p, q, s = nz(r, -6, 6), r.randint(-6, 6), r.randint(-6, 6)
        v = F(a, p)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(poly([a, b, c]), poly([p, q, s])), pick(r, ['x\\to+\\infty', 'x\\to-\\infty'])), m(num(v)), [m(L(x)) for x in (F(c, s) if s else v + 1, 0, INF, -v) if x != v][:3],
                   'Chia tử và mẫu cho \\(x^2\\).', 'NB')

    def i9(r):     # 0/0 phân tích
        p, q = r.sample(range(-6, 7), 2)
        a = nz(r, -3, 3)
        num_ = poly([1, -(p + q), p * q])
        den = poly([a, -a * p])
        v = F(p - q, a)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(num_, den), 'x\\to %d' % p), m(num(v)), [m(L(x)) for x in (F(p + q, a), F(q - p, a), 0, INF) if x != v][:3] + [m(num(v + 1))],
                   '\\(\\dfrac{(x%+d)(x%+d)}{%s(x%+d)}=\\dfrac{x%+d}{%d}\\to %s\\).' % (-p, -q, '' if a == 1 else '-' if a == -1 else a, -p, -q, a, num(v)), 'TH')

    def i10(r):    # căn: liên hợp
        c = r.randint(1, 6)
        k = nz(r, -3, 3)
        v = F(1, 2 * c * k)
        e = dfr('\\sqrt{x+%d}-%d' % (c * c, c), '%sx' % ('' if k == 1 else '-' if k == -1 else k))
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(e, 'x\\to 0'), m(num(v)), [m(num(x)) for x in (F(1, c * k), F(1, 2 * c), F(c, 2 * k), 0) if x != v][:3] + [m(num(2 * v))],
                   'Nhân liên hợp: \\(\\dfrac{x}{%sx(\\sqrt{x+%d}+%d)}\\to\\dfrac{1}{%d\\cdot %d}=%s\\).' % ('' if k == 1 else '-' if k == -1 else k, c * c, c, k, 2 * c, num(v)), 'TH')

    def i11(r):    # một phía với tử khác 0
        a = r.randint(-4, 4)
        b = r.randint(-6, 6)
        if a + b == 0:
            raise ValueError
        side = pick(r, ['+', '-'])
        v = INF if ((a + b) > 0) == (side == '+') else NINF
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim(dfr(poly([1, b]), poly([1, -a])), 'x\\to %d^{%s}' % (a, side)), m(v), [m(x) for x in (INF, NINF, '0', '1') if x != v][:3],
                   'Tử dần tới \\(%d\\), mẫu dần tới \\(0\\) và mang dấu %s.' % (a + b, 'dương' if side == '+' else 'âm'), 'TH')

    def i12(r):    # √(x²+ax) − x tại +∞
        a = nz(r, -9, 9)
        v = F(a, 2)
        return mcq(r, 'Giá trị của \\(%s\\) bằng' % lim('\\left(\\sqrt{x^2%+dx}-x\\right)' % a, 'x\\to+\\infty'), m(num(v)), [m(L(x)) for x in (a, 0, INF, -v) if x != v][:3],
                   'Nhân liên hợp: \\(\\dfrac{%dx}{\\sqrt{x^2%+dx}+x}\\to\\dfrac{%d}{2}\\).' % (a, a, a), 'TH')

    def ii1(r):
        p, q = r.sample(range(-5, 6), 2)
        num_ = poly([1, -(p + q), p * q])
        A = tv(r, 'x\\ne %d' % p, 'x\\ne %d' % q)
        B = tv(r, p - q, p + q)
        Cc = TF(r)
        xx = r.choice([x for x in range(-5, 6) if x != p])
        D = tv(r, xx - q, xx + q if q else xx - 1)
        return tf('Cho hàm số \\(f(x)=%s\\).' % dfr(num_, 'x%+d' % (-p) if p else 'x'),
                  [('Hàm số xác định khi \\(%s\\).' % A[0], A[1], 'NB'), ('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d' % p), B[0]), B[1], 'NB'),
                   ('\\(%s=%s\\).' % (lim('\\dfrac{f(x)}{x}', 'x\\to+\\infty'), '1' if Cc else '0'), Cc, 'TH'),
                   ('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d' % xx), D[0]), D[1], 'VD')],
                  'Với \\(x\\ne %d\\), \\(f(x)=x%+d\\); do đó \\(%s=%d\\), \\(\\dfrac{f(x)}{x}\\to 1\\), \\(%s=%d\\).' % (p, -q, lim('f(x)', 'x\\to %d' % p), p - q, lim('f(x)', 'x\\to %d' % xx), xx - q))

    def ii2(r):    # hàm từng khúc
        x0 = r.randint(-3, 3)
        a, b = nz(r, -3, 3), r.randint(-5, 5)
        c = r.randint(-5, 5)
        left = a * x0 + b
        right = x0 * x0 + c
        A = tv(r, left, right if right != left else left + 1)
        B = tv(r, right, left if right != left else right - 1)
        exist = left == right
        Cc = TF(r)
        mval = left - x0 * x0
        D = tv(r, mval, mval + 1)
        return tf('Cho hàm số \\(f(x)=\\begin{cases}%s & \\text{khi } x\\lt %d\\\\ x^2%s & \\text{khi } x\\ge %d\\end{cases}\\).' % (poly([a, b]), x0, ('%+d' % c) if c else '', x0),
                  [('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d^-' % x0), A[0]), A[1], 'NB'), ('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d^+' % x0), B[0]), B[1], 'NB'),
                   (('Tồn tại \\(%s\\).' if Cc else 'Không tồn tại \\(%s\\).') % lim('f(x)', 'x\\to %d' % x0), Cc == exist, 'TH'),
                   ('Nếu thay \\(x^2%s\\) bởi \\(x^2+m\\) thì \\(%s\\) tồn tại khi và chỉ khi \\(m=%d\\).' % (('%+d' % c) if c else '', lim('f(x)', 'x\\to %d' % x0), D[0]), D[1], 'VD')],
                  'Giới hạn trái \\(=%d\\), giới hạn phải \\(=%d\\); tồn tại khi hai giới hạn bằng nhau; \\(%d+m=%d\\Leftrightarrow m=%d\\).' % (left, right, x0 * x0, left, mval))

    def ii3(r):    # các giới hạn vô cực
        a = nz(r, -5, 5)
        k = nz(r, -4, 4)
        it = [('\\(%s=%s\\).' % (lim('(%s)' % poly([a, 0, 0, 1]), 'x\\to+\\infty'), INF if a > 0 else NINF), '\\(%s=%s\\).' % (lim('(%s)' % poly([a, 0, 0, 1]), 'x\\to+\\infty'), NINF if a > 0 else INF), 'NB'),
              ('\\(%s=0\\).' % lim('\\dfrac{%d}{x^2}' % k, 'x\\to-\\infty'), '\\(%s=%s\\).' % (lim('\\dfrac{%d}{x^2}' % k, 'x\\to-\\infty'), INF), 'NB'),
              ('\\(%s=%s\\).' % (lim('\\dfrac{%d}{(x-1)^2}' % k, 'x\\to 1'), INF if k > 0 else NINF), '\\(%s=%s\\).' % (lim('\\dfrac{%d}{(x-1)^2}' % k, 'x\\to 1'), NINF if k > 0 else INF), 'TH'),
              ('\\(%s=%s\\).' % (lim('\\dfrac{2x+1}{x-%d}' % abs(a), 'x\\to %d^+' % abs(a)), INF), '\\(%s=%s\\).' % (lim('\\dfrac{2x+1}{x-%d}' % abs(a), 'x\\to %d^+' % abs(a)), NINF), 'VD')]
        items = []
        for t, f, lv in it:
            ok = TF(r)
            items.append((t if ok else f, ok, lv))
        return tf('Xét tính đúng/sai của các khẳng định sau.', items, 'Xét dấu của tử và mẫu khi \\(x\\) dần tới giá trị đang xét; đa thức có giới hạn theo số hạng bậc cao nhất.')

    def ii4(r):    # căn
        c = r.randint(1, 5)
        a = nz(r, -8, 8)
        A = TF(r)
        B = tv(r, F(1, 2 * c), F(1, c))
        Cc = tv(r, F(a, 2), F(a))
        D = tv(r, F(1), F(-1))
        return tf('Xét các giới hạn sau.',
                  [('\\(%s=%d\\).' % (lim('\\sqrt{x+%d}' % (c * c), 'x\\to 0'), c if A else c * c), A, 'NB'),
                   ('\\(%s=%s\\).' % (lim(dfr('\\sqrt{x+%d}-%d' % (c * c, c), 'x'), 'x\\to 0'), num(B[0])), B[1], 'NB'),
                   ('\\(%s=%s\\).' % (lim('\\left(\\sqrt{%s}-x\\right)' % poly([1, a, 0]), 'x\\to+\\infty'), num(Cc[0])), Cc[1], 'TH'),
                   ('\\(%s=%s\\).' % (lim(dfr('\\sqrt{x^2+%d}' % (c * c), 'x+1'), 'x\\to+\\infty'), num(D[0])), D[1], 'VD')],
                  'Nhân liên hợp hoặc đưa \\(x\\) ra khỏi căn (với \\(x\\gt 0\\): \\(\\sqrt{x^2+%d}=x\\sqrt{1+\\frac{%d}{x^2}}\\)).' % (c * c, c * c))

    def iii1(r):
        p, q = r.sample(range(-7, 8), 2)
        a = nz(r, -3, 3)
        v = F(p - q, a)
        return sa('Tính \\(%s\\).' % lim(dfr(poly([1, -(p + q), p * q]), poly([a, -a * p])), 'x\\to %d' % p), v, 'Rút gọn \\(x%+d\\) được \\(%s\\).' % (-p, num(v)), 'TH')

    def iii2(r):
        c = r.randint(1, 7)
        k = nz(r, -4, 4)
        v = F(1, 2 * c * k)
        return sa('Tính \\(%s\\).' % lim(dfr('\\sqrt{x+%d}-%d' % (c * c, c), '%sx' % ('' if k == 1 else '-' if k == -1 else k)), 'x\\to 0'), v, 'Nhân liên hợp được \\(\\dfrac{1}{%d\\cdot %d}=%s\\).' % (k, 2 * c, num(v)), 'TH')

    def iii3(r):
        a, b, c = nz(r, -9, 9), r.randint(-9, 9), r.randint(-9, 9)
        p, q = nz(r, -6, 6), r.randint(-9, 9)
        return sa('Tính \\(%s\\).' % lim(dfr(poly([a, b, c]), poly([p, q, 1])), 'x\\to+\\infty'), F(a, p), 'Chia tử và mẫu cho \\(x^2\\): \\(\\dfrac{%d}{%d}\\).' % (a, p), 'TH')

    def iii4(r):   # x³ − a³
        a = nz(r, -9, 9)
        v = 3 * a * a
        if v > 9999:
            raise ValueError
        return short('Tính \\(%s\\).' % lim(dfr('x^3%+d' % (-a ** 3), 'x%+d' % (-a)), 'x\\to %d' % a), v, '\\(x^3-%s=(x%+d)(x^2%+dx+%d)\\); giới hạn bằng \\(3\\cdot %s^2=%d\\).' % ('(%d)' % (a ** 3) if a < 0 else str(a ** 3), -a, a, a * a, '(%d)' % a if a < 0 else a, v), 'TH')

    def iii5(r):   # tham số để giới hạn hữu hạn
        p = nz(r, -5, 5)
        b = r.randint(-6, 6)
        # lim_{x→p} (x² + b x + c)/(x − p) hữu hạn ⇔ p² + bp + c = 0
        c = -(p * p + b * p)
        v = 2 * p + b
        return short('Biết \\(%s=L\\) (hữu hạn) với \\(c\\) là hằng số. Tính \\(c+L\\).' % lim(dfr('x^2%s+c' % (('%+dx' % b) if b else ''), 'x%+d' % (-p)), 'x\\to %d' % p), c + v,
                     'Để giới hạn hữu hạn, tử phải nhận \\(x=%d\\) làm nghiệm: \\(c=%d\\); khi đó tử \\(=(x%+d)(x%+d)\\), \\(L=%d\\); \\(c+L=%d\\).' % (p, c, -p, p + b, v, c + v), 'VD')

    def iii6(r):   # liên hợp tại vô cực, hệ số
        a = nz(r, -9, 9)
        k = pick(r, [2, 3, 4])
        v = F(a, 2 * k)
        return sa('Tính \\(%s\\).' % lim('\\left(\\sqrt{%dx^2%+dx+1}-%dx\\right)' % (k * k, a, k), 'x\\to+\\infty'), v, 'Nhân liên hợp: giới hạn bằng \\(\\dfrac{%d}{2\\cdot %d}=%s\\).' % (a, k, num(v)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 17. Hàm số liên tục
# =====================================================================
@lesson('g11-limits-05')
def _b17():
    def i1(r):
        CONT = ['y=x^3-%dx+1' % r.randint(1, 9), 'y=\\sin x', 'y=\\cos 2x', 'y=x^2+%d' % r.randint(1, 9), 'y=\\dfrac{1}{x^2+%d}' % r.randint(1, 9), 'y=|x|']
        NC = ['y=\\dfrac{1}{x}', 'y=\\tan x', 'y=\\dfrac{x+1}{x-%d}' % r.randint(1, 5), 'y=\\sqrt{x}', 'y=\\cot x', 'y=\\dfrac{1}{x^2-1}']
        return mcq(r, 'Hàm số nào sau đây liên tục trên \\(\\mathbb R\\)?', m(pick(r, CONT)), [m(x) for x in r.sample(NC, 3)], 'Hàm đa thức, \\(\\sin\\), \\(\\cos\\), phân thức có mẫu luôn dương liên tục trên \\(\\mathbb R\\).', 'NB')

    def i2(r):     # điểm gián đoạn
        a = r.randint(1, 6)
        b = nz(r, -5, 5)
        if a == abs(b):
            raise ValueError
        return mcq(r, 'Hàm số \\(y=\\dfrac{x%+d}{x^2-%d}\\) gián đoạn tại' % (b, a * a), 'các điểm \\(x=\\pm %d\\)' % a,
                   ['điểm \\(x=%d\\) duy nhất' % (-b), 'điểm \\(x=%d\\) duy nhất' % (a * a), 'không có điểm nào'],
                   'Hàm số không xác định tại \\(x^2=%d\\Leftrightarrow x=\\pm %d\\).' % (a * a, a), 'NB')

    def i3(r):     # định nghĩa
        good = '\\(%s=f(x_0)\\)' % lim('f(x)', 'x\\to x_0')
        bad = ['\\(%s=f(x_0)\\)' % lim('f(x)', 'x\\to x_0^+'), '\\(f(x_0)=0\\)', '\\(%s=0\\)' % lim('f(x)', 'x\\to x_0')]
        return mcq(r, 'Cho hàm số \\(f(x)\\) xác định trên khoảng \\(K\\) chứa \\(x_0\\). Hàm số \\(f(x)\\) liên tục tại \\(x_0\\) khi và chỉ khi', good, bad, 'Định nghĩa hàm số liên tục tại một điểm.', 'NB')

    def i4(r):     # khoảng liên tục của phân thức
        a = r.randint(-5, 5)
        good = '(-\\infty;%d)\\text{ và }(%d;+\\infty)' % (a, a)
        return mcq(r, 'Hàm số \\(y=\\dfrac{2x+1}{x%+d}\\) liên tục trên' % (-a) if a else 'Hàm số \\(y=\\dfrac{2x+1}{x}\\) liên tục trên', 'các khoảng \\((-\\infty;%d)\\) và \\((%d;+\\infty)\\)' % (a, a),
                   ['\\(\\mathbb R\\)', 'khoảng \\((%d;+\\infty)\\) và không liên tục trên \\((-\\infty;%d)\\)' % (a, a), 'các khoảng \\((-\\infty;%d)\\) và \\((%d;+\\infty)\\)' % (-a - 1 if -a - 1 != a else a + 2, -a - 1 if -a - 1 != a else a + 2)],
                   'Hàm phân thức liên tục trên từng khoảng của tập xác định \\(\\mathbb R\\setminus\\{%d\\}\\).' % a, 'NB')

    def i5(r):     # định lí giá trị trung gian
        good = 'phương trình \\(f(x)=0\\) có ít nhất một nghiệm thuộc khoảng \\((a;b)\\)'
        bad = ['phương trình \\(f(x)=0\\) vô nghiệm trên \\((a;b)\\)', 'phương trình \\(f(x)=0\\) có đúng hai nghiệm thuộc \\((a;b)\\)', '\\(f(x)\\gt 0\\) với mọi \\(x\\in(a;b)\\)']
        return mcq(r, 'Cho hàm số \\(f(x)\\) liên tục trên đoạn \\([a;b]\\) và \\(f(a)\\cdot f(b)\\lt 0\\). Khi đó', good, bad, 'Hệ quả của định lí giá trị trung gian.', 'NB')

    def i6(r):     # liên tục của hàm lượng giác
        good, bad = pick(r, [('y=\\tan x', ['y=\\sin x', 'y=\\cos x', 'y=x^2']), ('y=\\cot x', ['y=\\sin x', 'y=\\cos 3x', 'y=x^3'])])
        return mcq(r, 'Hàm số nào sau đây không liên tục trên \\(\\mathbb R\\)?', m(good), [m(x) for x in bad], '\\(%s\\) không xác định tại một số điểm.' % good, 'NB')

    def i7(r):     # f(x0) cần để liên tục
        a = nz(r, -5, 5)
        v = 2 * a
        return mcq(r, 'Cho hàm số \\(f(x)=\\dfrac{x^2-%d}{x%+d}\\) với \\(x\\ne %d\\). Để \\(f\\) liên tục tại \\(x=%d\\) thì \\(f(%d)\\) phải bằng' % (a * a, -a, a, a, a), m(str(v)),
                   [m(str(x)) for x in (a, 0, a * a, -v) if x != v][:3], '\\(%s=%s(x%+d)=%d\\).' % (lim('f(x)', 'x\\to %d' % a), lim('', 'x\\to %d' % a), a, v), 'NB')

    def i8(r):     # tổng, tích hàm liên tục
        good = 'Tổng của hai hàm số liên tục tại \\(x_0\\) là hàm số liên tục tại \\(x_0\\)'
        bad = ['Thương của hai hàm số liên tục tại \\(x_0\\) luôn liên tục tại \\(x_0\\)', 'Hàm số liên tục trên \\((a;b)\\) thì luôn có giá trị lớn nhất trên \\((a;b)\\)', 'Mọi hàm số xác định trên \\(\\mathbb R\\) đều liên tục trên \\(\\mathbb R\\)']
        return mcq(r, 'Khẳng định nào sau đây đúng?', good + '.', [b + '.' for b in bad], 'Tính chất của hàm số liên tục.', 'NB')

    def i9(r):     # tìm m liên tục
        a = nz(r, -5, 5)
        b = r.randint(-5, 5)
        v = 2 * a - b
        return mcq(r, 'Cho hàm số \\(f(x)=\\begin{cases}\\dfrac{x^2-%d}{x%+d} & \\text{khi } x\\ne %d\\\\ m%s & \\text{khi } x=%d\\end{cases}\\). Hàm số liên tục tại \\(x=%d\\) khi \\(m\\) bằng' % (a * a, -a, a, ('%+d' % b) if b else '', a, a),
                   m(str(v)), [m(str(x)) for x in (2 * a, 2 * a + b, a - b, v + 1) if x != v][:3], '\\(%s=%d\\); cần \\(m%s=%d\\Leftrightarrow m=%d\\).' % (lim('f(x)', 'x\\to %d' % a), 2 * a, ('%+d' % b) if b else '', 2 * a, v), 'TH')

    def i10(r):    # số điểm gián đoạn
        roots = sorted(r.sample(range(-5, 6), r.randint(1, 3)))
        den = mau(roots)
        n = len(roots)
        return mcq(r, 'Hàm số \\(y=\\dfrac{x^2+1}{%s}\\) có bao nhiêu điểm gián đoạn?' % den, m(str(n)), [m(str(x)) for x in (0, 1, 2, 3, 4) if x != n][:3], 'Hàm số gián đoạn tại các nghiệm của mẫu: ' + ', '.join('\\(x=%d\\)' % x for x in roots) + '.', 'TH')

    def i11(r):    # khoảng chứa nghiệm
        roots = sorted(r.sample(range(-4, 5), 3))
        k = pick(r, roots)
        shift = F(1, 2)
        rr = [x + shift for x in roots]
        f = lambda x: (x - rr[0]) * (x - rr[1]) * (x - rr[2])
        c = [F(1), -sum(rr), rr[0] * rr[1] + rr[0] * rr[2] + rr[1] * rr[2], -rr[0] * rr[1] * rr[2]]
        c = [x * 8 for x in c]
        good = '(%d;%d)' % (k, k + 1)
        cand = [(x, x + 1) for x in range(-5, 5) if (x, x + 1) not in [(y, y + 1) for y in roots]]
        bad = ['(%d;%d)' % p for p in r.sample(cand, 3)]
        return mcq(r, 'Phương trình \\(%s=0\\) có ít nhất một nghiệm thuộc khoảng nào sau đây?' % poly(c), m(good), [m(x) for x in bad],
                   'Gọi \\(f(x)=%s\\); \\(f(%d)\\cdot f(%d)\\lt 0\\) và \\(f\\) liên tục nên có nghiệm thuộc \\(%s\\). Ở các khoảng còn lại \\(f\\) không đổi dấu.' % (poly(c), k, k + 1, good), 'TH')

    def i12(r):    # hàm từng khúc tìm a
        x0 = r.randint(-3, 3)
        b = r.randint(-5, 5)
        c = nz(r, -4, 4)
        # f = x² + b khi x ≥ x0; = a x + c khi x < x0 ⇒ liên tục khi a x0 + c = x0² + b
        if x0 == 0:
            raise ValueError
        a = F(x0 * x0 + b - c, x0)
        return mcq(r, 'Cho hàm số \\(f(x)=\\begin{cases}x^2%s & \\text{khi } x\\ge %d\\\\ ax%+d & \\text{khi } x\\lt %d\\end{cases}\\). Hàm số liên tục trên \\(\\mathbb R\\) khi \\(a\\) bằng' % (('%+d' % b) if b else '', x0, c, x0),
                   m(num(a)), [m(num(x)) for x in (-a, a + 1, F(x0 * x0 + b + c, x0), F(x0 * x0 - c, x0)) if x != a][:3], 'Liên tục tại \\(x=%d\\): \\(%s%+d=%d\\Leftrightarrow a=%s\\).' % (x0, cx(x0, 'a'), c, x0 * x0 + b, num(a)), 'TH')

    def ii1(r):
        a = nz(r, -4, 4)
        b = r.randint(-4, 4)
        A = TF(r)
        B = tv(r, 2 * a, a)
        Cc = tv(r, 2 * a - b, 2 * a + b)
        mval = 2 * a - b
        D = TF(r)
        return tf('Cho hàm số \\(f(x)=\\begin{cases}\\dfrac{x^2-%d}{x%+d} & \\text{khi } x\\ne %d\\\\ m%s & \\text{khi } x=%d\\end{cases}\\).' % (a * a, -a, a, ('%+d' % b) if b else '', a),
                  [('Hàm số liên tục trên mỗi khoảng \\((-\\infty;%d)\\) và \\((%d;+\\infty)\\).' % (a, a) if A else 'Hàm số gián đoạn tại mọi điểm \\(x\\gt %d\\).' % a, A, 'NB'),
                   ('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d' % a), B[0]), B[1], 'NB'), ('Hàm số liên tục tại \\(x=%d\\) khi \\(m=%d\\).' % (a, Cc[0]), Cc[1], 'TH'),
                   ('Với \\(m=%d\\), hàm số liên tục trên \\(\\mathbb R\\).' % (mval if D else mval + 1), D, 'VD')],
                  'Với \\(x\\ne %d\\), \\(f(x)=x%+d\\) liên tục; \\(%s=%d\\); liên tục tại \\(x=%d\\) khi \\(m%s=%d\\Leftrightarrow m=%d\\).' % (a, a, lim('f(x)', 'x\\to %d' % a), 2 * a, a, ('%+d' % b) if b else '', 2 * a, mval))

    def ii2(r):    # IVT
        roots = sorted(r.sample(range(-4, 5), 3))
        rr = [F(2 * x + 1, 2) for x in roots]
        c = [F(1), -sum(rr), rr[0] * rr[1] + rr[0] * rr[2] + rr[1] * rr[2], -rr[0] * rr[1] * rr[2]]
        c = [x * 8 for x in c]
        f = lambda x: sum(ci * F(x) ** (3 - i) for i, ci in enumerate(c))
        k = roots[0]
        A = tv(r, f(k), f(k) + 1)
        B = TF(r)
        Cc = TF(r)
        D = tv(r, 3, 2)
        return tf('Cho hàm số \\(f(x)=%s\\).' % poly(c),
                  [('\\(f(%d)=%s\\).' % (k, num(A[0])), A[1], 'NB'), (('Hàm số liên tục trên \\(\\mathbb R\\).' if B else 'Hàm số gián đoạn tại \\(x=0\\).'), B, 'NB'),
                   ('Phương trình \\(f(x)=0\\) %s nghiệm thuộc khoảng \\((%d;%d)\\).' % ('có ít nhất một' if Cc else 'không có', k, k + 1), Cc, 'TH'),
                   ('Phương trình \\(f(x)=0\\) có đúng \\(%d\\) nghiệm thực.' % D[0], D[1], 'VD')],
                  'Hàm đa thức liên tục trên \\(\\mathbb R\\). Đổi dấu trên ba khoảng \\((%d;%d)\\), \\((%d;%d)\\), \\((%d;%d)\\) nên có ít nhất 3 nghiệm; bậc ba nên có đúng 3 nghiệm.' % (roots[0], roots[0] + 1, roots[1], roots[1] + 1, roots[2], roots[2] + 1))

    def ii3(r):    # hàm từng khúc hai tham số
        a, b = nz(r, -3, 3), r.randint(-4, 4)
        x1, x2 = sorted(r.sample(range(-3, 4), 2))
        # f = x + a khi x < x1; = p x + q khi x1 ≤ x ≤ x2; = x² + b khi x > x2 ; liên tục khi đoạn giữa nối hai đầu
        y1, y2 = x1 + a, x2 * x2 + b
        p = F(y2 - y1, x2 - x1)
        q = y1 - p * x1
        A = tv(r, y1, y1 + 1)
        B = tv(r, y2, y2 - 1)
        Cc = tv(r, p, -p if p else 1)
        D = tv(r, q, q + 1)
        return tf('Cho hàm số \\(f(x)=\\begin{cases}x%+d & \\text{khi } x\\lt %d\\\\ px+q & \\text{khi } %d\\le x\\le %d\\\\ x^2%s & \\text{khi } x\\gt %d\\end{cases}\\) liên tục trên \\(\\mathbb R\\).' % (a, x1, x1, x2, ('%+d' % b) if b else '', x2),
                  [('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d^-' % x1), A[0]), A[1], 'NB'), ('\\(%s=%d\\).' % (lim('f(x)', 'x\\to %d^+' % x2), B[0]), B[1], 'NB'),
                   ('\\(p=%s\\).' % num(Cc[0]), Cc[1], 'TH'), ('\\(q=%s\\).' % num(D[0]), D[1], 'VD')],
                  'Liên tục tại \\(x=%d\\): \\(%s+q=%d\\); tại \\(x=%d\\): \\(%s+q=%d\\). Giải hệ: \\(p=%s\\), \\(q=%s\\).' % (x1, cx(x1, 'p'), y1, x2, cx(x2, 'p'), y2, num(p), num(q)))

    def ii4(r):
        it = [('Hàm số \\(y=\\sin x\\) liên tục trên \\(\\mathbb R\\).', 'Hàm số \\(y=\\sin x\\) gián đoạn tại \\(x=0\\).', 'NB'),
              ('Hàm số \\(y=\\tan x\\) liên tục trên khoảng \\(\\left(-\\dfrac{\\pi}{2};\\dfrac{\\pi}{2}\\right)\\).', 'Hàm số \\(y=\\tan x\\) liên tục trên \\(\\mathbb R\\).', 'NB'),
              ('Hàm số \\(y=\\sqrt{x-%d}\\) liên tục trên nửa khoảng \\([%d;+\\infty)\\).' % ((k := r.randint(1, 6)), k), 'Hàm số \\(y=\\sqrt{x-%d}\\) liên tục trên \\(\\mathbb R\\).' % k, 'TH'),
              ('Hàm số \\(y=\\dfrac{x}{x^2+%d}\\) liên tục trên \\(\\mathbb R\\).' % r.randint(1, 9), 'Hàm số \\(y=\\dfrac{x}{x^2-%d}\\) liên tục trên \\(\\mathbb R\\).' % (r.randint(1, 4) ** 2), 'VD')]
        items = []
        for t, f, lv in it:
            ok = TF(r)
            items.append((t if ok else f, ok, lv))
        return tf('Xét tính liên tục của các hàm số sau.', items, 'Các hàm số sơ cấp liên tục trên từng khoảng của tập xác định của chúng.')

    def iii1(r):
        a = nz(r, -6, 6)
        b = r.randint(-6, 6)
        return short('Tìm \\(m\\) để hàm số \\(f(x)=\\begin{cases}\\dfrac{x^2-%d}{x%+d} & \\text{khi } x\\ne %d\\\\ m%s & \\text{khi } x=%d\\end{cases}\\) liên tục tại \\(x=%d\\).' % (a * a, -a, a, ('%+d' % b) if b else '', a, a),
                     2 * a - b, '\\(%s=%d\\) nên \\(m%s=%d\\), \\(m=%d\\).' % (lim('f(x)', 'x\\to %d' % a), 2 * a, ('%+d' % b) if b else '', 2 * a, 2 * a - b), 'TH')

    def iii2(r):
        roots = sorted(r.sample(range(-6, 7), r.randint(2, 4)))
        num_r = pick(r, roots + [99])
        n = len([x for x in roots if x != num_r]) + (1 if num_r in roots else 0)
        den = mau(roots)
        return short('Hàm số \\(y=\\dfrac{x^2+%d}{%s}\\) có bao nhiêu điểm gián đoạn?' % (r.randint(1, 9), den), len(roots),
                     'Gián đoạn tại các nghiệm của mẫu: ' + ', '.join('\\(%d\\)' % x for x in roots) + '.', 'TH')

    def iii3(r):   # tìm a
        x0 = nz(r, -3, 3)
        b, c = r.randint(-5, 5), nz(r, -4, 4)
        a = F(x0 * x0 + b - c, x0)
        return sa('Tìm \\(a\\) để hàm số \\(f(x)=\\begin{cases}x^2%s & \\text{khi } x\\ge %d\\\\ ax%+d & \\text{khi } x\\lt %d\\end{cases}\\) liên tục trên \\(\\mathbb R\\).' % (('%+d' % b) if b else '', x0, c, x0), a,
                  '\\(%s%+d=%d\\Leftrightarrow a=%s\\).' % (cx(x0, 'a'), c, x0 * x0 + b, num(a)), 'TH')

    def iii4(r):   # liên hợp
        c = r.randint(1, 5)
        k = r.randint(1, 3)
        v = F(1, 2 * c * k)
        return sa('Tìm \\(m\\) để hàm số \\(f(x)=\\begin{cases}\\dfrac{\\sqrt{x+%d}-%d}{%sx} & \\text{khi } x\\ne 0\\\\ m & \\text{khi } x=0\\end{cases}\\) liên tục tại \\(x=0\\).' % (c * c, c, '' if k == 1 else k), v,
                  '\\(%s=\\dfrac{1}{%d\\cdot %d}=%s\\) nên \\(m=%s\\).' % (lim('f(x)', 'x\\to 0'), k, 2 * c, num(v), num(v)), 'TH')

    def iii5(r):   # số khoảng (k;k+1) chứa nghiệm
        roots = sorted(r.sample(range(-5, 5), 3))
        rr = [F(2 * x + 1, 2) for x in roots]
        c = [F(1), -sum(rr), rr[0] * rr[1] + rr[0] * rr[2] + rr[1] * rr[2], -rr[0] * rr[1] * rr[2]]
        c = [x * 8 for x in c]
        S = sum(roots)
        return short('Phương trình \\(%s=0\\) có ba nghiệm, mỗi nghiệm thuộc một khoảng dạng \\((k;k+1)\\) với \\(k\\in\\mathbb Z\\). Tính tổng ba giá trị \\(k\\) đó.' % poly(c), S,
                     'Xét dấu \\(f(k)\\) tại các số nguyên: \\(f\\) đổi dấu trên \\((%d;%d)\\), \\((%d;%d)\\), \\((%d;%d)\\); tổng \\(=%d\\).' % (roots[0], roots[0] + 1, roots[1], roots[1] + 1, roots[2], roots[2] + 1, S), 'VD')

    def iii6(r):   # hai tham số
        a, b = nz(r, -3, 3), r.randint(-4, 4)
        x1, x2 = sorted(r.sample(range(-3, 4), 2))
        y1, y2 = x1 + a, x2 * x2 + b
        p = F(y2 - y1, x2 - x1)
        q = y1 - p * x1
        return sa('Hàm số \\(f(x)=\\begin{cases}x%+d & \\text{khi } x\\lt %d\\\\ px+q & \\text{khi } %d\\le x\\le %d\\\\ x^2%s & \\text{khi } x\\gt %d\\end{cases}\\) liên tục trên \\(\\mathbb R\\). Tính \\(p+q\\).' % (a, x1, x1, x2, ('%+d' % b) if b else '', x2), p + q,
                  'Liên tục tại \\(x=%d\\) và \\(x=%d\\): \\(%s+q=%d\\), \\(%s+q=%d\\) nên \\(p=%s\\), \\(q=%s\\).' % (x1, x2, cx(x1, 'p'), y1, cx(x2, 'p'), y2, num(p), num(q)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
