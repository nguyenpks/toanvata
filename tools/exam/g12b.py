# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12, Chương I (Bài 2 – Bài 5). Số liệu tự sinh."""
from fractions import Fraction as F
import math
from core import num, poly, peval, deriv, iv, m, sign_table, var_table, mcq, tf, short, pick, nz, ans_text
from g12 import lesson, cubic, cd_ct, tab_from, num_sgn

TF = lambda r: r.random() < .5


def mnum(r, correct, wrong, q, sol, lv):
    """MCQ đáp án số: các phương án là \\(số\\)"""
    return mcq(r, q, m(num(correct)), [m(num(w)) for w in wrong], sol, lv)


def frac1(a, b, c, d):
    """\\dfrac{ax+b}{cx+d}"""
    return '\\dfrac{%s}{%s}' % (poly([a, b]), poly([c, d]))


# =====================================================================
# Bài 2. Giá trị lớn nhất và giá trị nhỏ nhất của hàm số
# =====================================================================
def cubic_on(r):
    """bậc ba có hai cực trị nằm trong đoạn [L;R] (hoặc một trong) → (c, L, R, max, min, argmax, argmin)"""
    c, p, q, a = cubic(r, lo=-3, hi=3)
    L = r.randint(min(p, q) - 2, min(p, q))
    R = r.randint(max(p, q), max(p, q) + 2)
    if L == R:
        R += 1
    pts = [x for x in {L, R, p, q} if L <= x <= R]
    vals = {x: peval(c, x) for x in pts}
    xm = max(vals, key=vals.get); xn = min(vals, key=vals.get)
    return c, L, R, vals[xm], vals[xn], xm, xn, vals


@lesson('g12-mono-03')
def _b2():
    def i1(r):   # NB: max/min từ bảng biến thiên trên đoạn
        L = r.randint(-3, 0); xs = sorted(r.sample(range(L + 1, L + 6), 2)); R = xs[-1] + r.randint(1, 2)
        s0 = pick(r, ['+', '-'])
        signs = [s0, '-' if s0 == '+' else '+', s0]
        v = [r.randint(-4, 4)]
        for s in signs:
            v.append(v[-1] + (r.randint(2, 5) if s == '+' else -r.randint(2, 5)))
        pts = [L] + xs + [R]
        want = pick(r, ['lớn nhất', 'nhỏ nhất'])
        ans = max(v) if want == 'lớn nhất' else min(v)
        head = ''.join('<td>%s</td>%s' % (m(num(x)), '<td></td>' if i < 3 else '') for i, x in enumerate(pts))
        r2 = '<td></td>' + ''.join('<td>\\(%s\\)</td>%s' % (s, '<td>\\(0\\)</td>' if i < 2 else '') for i, s in enumerate(signs)) + '<td></td>'
        r3 = ''.join('<td>\\(%s\\)</td>%s' % (num(v[i]), ('<td class="arr">%s</td>' % ('↗' if signs[i] == '+' else '↘')) if i < 3 else '') for i in range(4))
        tbl = '<table class="bbt"><tr><th>\\(x\\)</th>%s</tr><tr><th>\\(f\'(x)\\)</th>%s</tr><tr><th>\\(f(x)\\)</th>%s</tr></table>' % (head, r2, r3)
        wrong = [x for x in v if x != ans] + [ans + 1, -ans]
        return mnum(r, ans, wrong, 'Cho hàm số \\(y=f(x)\\) liên tục trên đoạn \\([%s;%s]\\) và có bảng biến thiên như sau:%sGiá trị %s của hàm số trên đoạn \\([%s;%s]\\) bằng' % (num(L), num(R), tbl, want, num(L), num(R)),
                    'Từ bảng biến thiên, giá trị %s là \\(%s\\).' % (want, num(ans)), 'NB')

    def i2(r):   # NB: GTNN của bậc hai trên đoạn chứa đỉnh
        h, k = r.randint(-3, 3), r.randint(-5, 5)
        c = [1, -2 * h, h * h + k]
        L, R = h - r.randint(1, 3), h + r.randint(1, 3)
        wrong = [peval(c, L), peval(c, R), k - 1, h]
        return mnum(r, k, wrong, 'Giá trị nhỏ nhất của hàm số \\(y=%s\\) trên đoạn \\([%s;%s]\\) là' % (poly(c), num(L), num(R)),
                    "\\(y'=%s=0\\Leftrightarrow x=%s\\in[%s;%s]\\); \\(\\min y=y(%s)=%s\\)." % (poly(deriv(c)), num(h), num(L), num(R), num(h), num(k)), 'NB')

    def i3(r):   # NB: hàm đơn điệu trên đoạn → đầu mút (phân thức bậc nhất)
        a, b, d = nz(r, -3, 3), r.randint(-5, 5), r.randint(1, 4)
        det = a * d - b
        if det == 0:
            return i3(r)
        L = r.randint(0, 2); R = L + r.randint(1, 3)
        f = lambda x: F(a * x + b, x + d)
        want = pick(r, ['lớn nhất', 'nhỏ nhất'])
        inc = det > 0
        ans = f(R) if (want == 'lớn nhất') == inc else f(L)
        other = f(L) if ans == f(R) else f(R)
        return mnum(r, ans, [other, F(a), ans + 1, -ans], 'Giá trị %s của hàm số \\(y=%s\\) trên đoạn \\([%d;%d]\\) là' % (want, frac1(a, b, 1, d), L, R),
                    "\\(y'=\\dfrac{%d}{(x+%d)^2}\\) %s 0 nên hàm số %s biến trên \\([%d;%d]\\); giá trị %s là \\(%s\\)." % (det, d, '>' if inc else '<', 'đồng' if inc else 'nghịch', L, R, want, num(ans)), 'NB')

    def i4(r):   # NB: đọc M, m trên đoạn từ BBT → M + m
        L = r.randint(-3, -1); x0 = r.randint(L + 1, L + 3); R = x0 + r.randint(1, 3)
        vL, v0, vR = r.randint(-3, 3), None, r.randint(-3, 3)
        v0 = max(vL, vR) + r.randint(1, 4)
        head = ''.join('<td>%s</td>%s' % (m(num(x)), '<td></td>' if i < 2 else '') for i, x in enumerate([L, x0, R]))
        tbl = ('<table class="bbt"><tr><th>\\(x\\)</th>%s</tr><tr><th>\\(f\'(x)\\)</th><td></td><td>\\(+\\)</td><td>\\(0\\)</td><td>\\(-\\)</td><td></td></tr>'
               '<tr><th>\\(f(x)\\)</th><td>\\(%s\\)</td><td class="arr">↗</td><td>\\(%s\\)</td><td class="arr">↘</td><td>\\(%s\\)</td></tr></table>') % (head, num(vL), num(v0), num(vR))
        M_, n_ = v0, min(vL, vR)
        return mnum(r, M_ + n_, [M_ - n_, M_ + max(vL, vR), v0 + vL + vR, M_ * n_], 'Cho hàm số \\(y=f(x)\\) liên tục trên \\([%d;%d]\\) có bảng biến thiên:%sGọi \\(M, m\\) lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số trên đoạn đó. Giá trị \\(M+m\\) bằng' % (L, R, tbl),
                    '\\(M=%s,\\ m=%s\\) nên \\(M+m=%s\\).' % (num(M_), num(n_), num(M_ + n_)), 'NB')

    def i5(r):   # NB: y = x + k/x trên đoạn
        k = pick(r, [1, 4, 9, 16]); s = int(math.isqrt(k))
        L, R = r.randint(max(1, s - 2), s), r.randint(s + 1, s + 3)
        if L == 0:
            L = 1
        ans = 2 * s if L <= s <= R else min(F(L) + F(k, L), F(R) + F(k, R))
        wrong = [F(L) + F(k, L), F(R) + F(k, R), s, ans + 1]
        return mnum(r, ans, wrong, 'Giá trị nhỏ nhất của hàm số \\(y=x+\\dfrac{%d}{x}\\) trên đoạn \\([%d;%d]\\) là' % (k, L, R),
                    "\\(y'=1-\\dfrac{%d}{x^2}=0\\Leftrightarrow x=%d\\). So sánh \\(y(%d), y(%d), y(%d)\\) được giá trị nhỏ nhất \\(%s\\)." % (k, s, L, s, R, num(ans)), 'NB')

    def i6(r):   # NB: đạo hàm bằng 0 trên đoạn → các điểm cần xét
        c, L, R, M_, n_, xm, xn, vals = cubic_on(r)
        crit = sorted(x for x in vals if x not in (L, R))
        good = ', '.join('\\(x=%s\\)' % num(x) for x in crit) if crit else 'không có'
        return mcq(r, 'Để tìm giá trị lớn nhất của hàm số \\(y=%s\\) trên đoạn \\([%s;%s]\\), ngoài hai đầu mút ta cần tính giá trị của hàm số tại' % (poly(c), num(L), num(R)),
                   good, [', '.join('\\(x=%s\\)' % num(-x) for x in crit) or '\\(x=0\\)', '\\(x=%s\\)' % num(L + R), '\\(x=%s\\)' % num(R + 1), 'mọi \\(x\\in[%s;%s]\\)' % (num(L), num(R))],
                   "Nghiệm của \\(y'=%s=0\\) thuộc đoạn: %s." % (poly(deriv(c)), good), 'NB')

    def i7(r):   # NB: GTLN của hàm bậc hai lồi trên đoạn
        h, k = r.randint(-3, 3), r.randint(-3, 8)
        c = [-1, 2 * h, -h * h + k]
        L, R = h - r.randint(1, 2), h + r.randint(1, 3)
        return mnum(r, k, [peval(c, L), peval(c, R), -k, k + 2], 'Giá trị lớn nhất của hàm số \\(y=%s\\) trên đoạn \\([%s;%s]\\) là' % (poly(c), num(L), num(R)),
                    'Hàm bậc hai có hệ số \\(a<0\\), đỉnh \\(x=%s\\) thuộc đoạn nên \\(\\max y=y(%s)=%s\\).' % (num(h), num(h), num(k)), 'NB')

    def i8(r):   # NB: max trên khoảng (phân tích ý nghĩa)
        k = pick(r, [1, 4, 9])
        s = math.isqrt(k)
        return mnum(r, 2 * s, [s, k, 2 * k, s + 1], 'Giá trị nhỏ nhất của hàm số \\(y=x+\\dfrac{%d}{x}\\) trên khoảng \\((0;+\\infty)\\) bằng' % k,
                    "\\(y'=1-\\dfrac{%d}{x^2}=0\\Leftrightarrow x=%d\\); lập bảng biến thiên: \\(\\min=y(%d)=%d\\)." % (k, s, s, 2 * s), 'NB')

    def i9(r):   # TH: GTLN bậc ba trên đoạn
        c, L, R, M_, n_, xm, xn, vals = cubic_on(r)
        wrong = [x for x in vals.values() if x != M_] + [M_ + 2, -n_]
        return mnum(r, M_, wrong, 'Giá trị lớn nhất của hàm số \\(y=%s\\) trên đoạn \\([%s;%s]\\) là' % (poly(c), num(L), num(R)),
                    'Tính giá trị tại các điểm tới hạn và hai đầu mút: ' + ', '.join('\\(y(%s)=%s\\)' % (num(x), num(v)) for x, v in sorted(vals.items())) + '. Lớn nhất: \\(%s\\).' % num(M_), 'TH')

    def i10(r):  # TH: GTNN bậc ba trên đoạn
        c, L, R, M_, n_, xm, xn, vals = cubic_on(r)
        wrong = [x for x in vals.values() if x != n_] + [n_ - 2, -M_]
        return mnum(r, n_, wrong, 'Giá trị nhỏ nhất của hàm số \\(y=%s\\) trên đoạn \\([%s;%s]\\) là' % (poly(c), num(L), num(R)),
                    'Tính giá trị tại các điểm tới hạn và hai đầu mút: ' + ', '.join('\\(y(%s)=%s\\)' % (num(x), num(v)) for x, v in sorted(vals.items())) + '. Nhỏ nhất: \\(%s\\).' % num(n_), 'TH')

    def i11(r):  # TH: vận tốc lớn nhất s=bt^2-t^3
        b = pick(r, [3, 6, 9, 12])
        T = pick(r, [b, b - 1, b + 2])
        # v = 2bt - 3t^2, max tại t=b/3, vmax = b^2/3
        vmax = F(b * b, 3)
        return mnum(r, vmax, [vmax * 2, F(b * b, 2), b, vmax - 3], 'Một chất điểm chuyển động theo quy luật \\(s(t)=%s\\) (\\(t\\) tính bằng giây, \\(s\\) tính bằng mét), \\(0\\le t\\le %d\\). Vận tốc lớn nhất của chất điểm (m/s) là' % (poly([-1, b, 0, 0], 't'), T),
                    "\\(v(t)=s'(t)=%s\\), \\(v'(t)=%s=0\\Leftrightarrow t=%s\\); \\(v_{\\max}=v(%s)=%s\\)." % (poly([-3, 2 * b, 0], 't'), poly([-6, 2 * b], 't'), num(F(b, 3)), num(F(b, 3)), num(vmax)), 'TH')

    def i12(r):  # TH: GTNN y=(x^2+k)/x ... dạng phân thức (ax+b)/(cx+d) trên đoạn, M - m
        a, b, d = nz(r, -3, 3), r.randint(-5, 5), r.randint(1, 4)
        if a * d - b == 0:
            return i12(r)
        L = r.randint(0, 2); R = L + r.randint(2, 4)
        f = lambda x: F(a * x + b, x + d)
        M_, n_ = max(f(L), f(R)), min(f(L), f(R))
        return mnum(r, M_ - n_, [M_ + n_, n_ - M_, M_ * n_, f(R) - a], 'Gọi \\(M, m\\) lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số \\(y=%s\\) trên đoạn \\([%d;%d]\\). Giá trị \\(M-m\\) bằng' % (frac1(a, b, 1, d), L, R),
                    'Hàm số đơn điệu trên đoạn nên \\(M, m\\) là \\(y(%d)=%s\\) và \\(y(%d)=%s\\); \\(M-m=%s\\).' % (L, num(f(L)), R, num(f(R)), num(M_ - n_)), 'TH')

    def ii1(r):  # TF: bậc ba trên đoạn
        c, L, R, M_, n_, xm, xn, vals = cubic_on(r)
        d = deriv(c)
        oa = TF(r); ob = TF(r); oc = TF(r); od = TF(r)
        crit = sorted(x for x in vals if x not in (L, R))
        A = d if oa else [d[0], d[1], -d[2]] if d[2] else [d[0], -d[1], d[2] + 1]
        B = crit if ob else [x + 1 for x in crit]
        Cv = M_ if oc else M_ + pick(r, [1, 2])
        Dv = M_ + n_ if od else M_ - n_ if M_ - n_ != M_ + n_ else M_ + n_ + 1
        return tf('Cho hàm số \\(f(x)=%s\\) xét trên đoạn \\([%s;%s]\\).' % (poly(c), num(L), num(R)), [
            ("\\(f'(x)=%s\\)." % poly(A), oa, 'NB'),
            ("Các nghiệm của \\(f'(x)=0\\) thuộc đoạn \\([%s;%s]\\) là %s." % (num(L), num(R), ', '.join('\\(%s\\)' % num(x) for x in B) or 'không có'), sorted(B) == crit, 'NB'),
            ('Giá trị lớn nhất của hàm số trên đoạn bằng \\(%s\\).' % num(Cv), oc, 'TH'),
            ('Tổng giá trị lớn nhất và giá trị nhỏ nhất của hàm số trên đoạn bằng \\(%s\\).' % num(Dv), Dv == M_ + n_, 'VD')],
            "\\(f'(x)=%s\\). " % poly(d) + ', '.join('\\(f(%s)=%s\\)' % (num(x), num(v)) for x, v in sorted(vals.items())) + '. \\(\\max=%s,\\ \\min=%s\\).' % (num(M_), num(n_)))

    def ii2(r):  # TF: rào vườn hình chữ nhật
        L = pick(r, [40, 60, 80, 100, 120])
        # rào 3 cạnh (một cạnh tựa tường): 2x + y = L, S = x(L-2x), max tại x=L/4
        x0 = F(L, 4); S = x0 * (L - 2 * x0)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf('Bác An có \\(%d\\) m lưới để rào một mảnh vườn hình chữ nhật, một cạnh tựa vào bức tường (không cần rào). Gọi \\(x\\) (m) là độ dài mỗi cạnh vuông góc với tường.' % L, [
            ('Cạnh song song với tường dài \\(%s\\) (m).' % (poly([-2, L]) if oa else poly([-1, L])), oa, 'NB'),
            ('Diện tích mảnh vườn là \\(S(x)=%s\\) với \\(0<x<%s\\).' % (poly([-2, L, 0]) if ob else poly([-1, L, 0]), num(F(L, 2))), ob, 'NB'),
            ('Diện tích lớn nhất đạt được khi \\(x=%s\\).' % num(x0 if oc else F(L, 3)), oc, 'TH'),
            ('Diện tích lớn nhất của mảnh vườn là \\(%s\\) m\\(^2\\).' % num(S if od else S + 50), od, 'VD')],
            "\\(S(x)=x(%s)\\), \\(S'(x)=%s=0\\Leftrightarrow x=%s\\); \\(S_{\\max}=%s\\) m\\(^2\\)." % (poly([-2, L]), poly([-4, L]), num(x0), num(S)))

    def ii3(r):  # TF: BBT trên đoạn
        L = r.randint(-3, -1); x0 = L + r.randint(1, 2); x1 = x0 + r.randint(1, 2); R = x1 + r.randint(1, 2)
        vL = r.randint(-2, 2); v0 = vL + r.randint(2, 4); v1 = v0 - r.randint(3, 7); vR = v1 + r.randint(2, 6)
        head = ''.join('<td>%s</td>%s' % (m(num(x)), '<td></td>' if i < 3 else '') for i, x in enumerate([L, x0, x1, R]))
        tbl = ('<table class="bbt"><tr><th>\\(x\\)</th>%s</tr><tr><th>\\(f\'(x)\\)</th><td></td><td>\\(+\\)</td><td>\\(0\\)</td><td>\\(-\\)</td><td>\\(0\\)</td><td>\\(+\\)</td><td></td></tr>'
               '<tr><th>\\(f(x)\\)</th><td>\\(%s\\)</td><td class="arr">↗</td><td>\\(%s\\)</td><td class="arr">↘</td><td>\\(%s\\)</td><td class="arr">↗</td><td>\\(%s\\)</td></tr></table>') % (head, num(vL), num(v0), num(v1), num(vR))
        M_, n_ = max(v0, vR), min(vL, v1)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        cnt = len([k for k in range(n_, M_ + 1)])
        return tf('Cho hàm số \\(y=f(x)\\) liên tục trên đoạn \\([%d;%d]\\) và có bảng biến thiên như sau:%s' % (L, R, tbl), [
            ('Hàm số đồng biến trên khoảng \\((%d;%d)\\).' % ((x1, R) if oa else (x0, x1)), oa, 'NB'),
            ('\\(\\max\\limits_{[%d;%d]} f(x)=%s\\).' % (L, R, num(M_ if ob else v0 if v0 != M_ else vR)), ob or (v0 == vR), 'NB'),
            ('\\(\\min\\limits_{[%d;%d]} f(x)=%s\\).' % (L, R, num(n_ if oc else max(vL, v1))), oc or vL == v1, 'TH'),
            ('Phương trình \\(f(x)=m\\) có nghiệm trên đoạn \\([%d;%d]\\) với đúng \\(%d\\) giá trị nguyên của \\(m\\).' % (L, R, cnt if od else cnt + 1), od, 'VD')],
            '\\(\\max=%s,\\ \\min=%s\\); phương trình có nghiệm \\(\\Leftrightarrow %s\\le m\\le %s\\): \\(%d\\) số nguyên.' % (num(M_), num(n_), num(n_), num(M_), cnt))

    def ii4(r):  # TF: lợi nhuận bậc ba
        k = pick(r, [10, 20, 30])        # P(x) = -x^3 + 3k x^2 ... P'=-3x^2+6kx → max tại x=2k? dùng P(x)=-x^3/... đơn giản:
        a = pick(r, [30, 45, 60])
        # P(x) = -x^3 + a x^2 (triệu), 0<x<a ; P' = -3x^2+2ax = 0 → x = 2a/3
        x0 = F(2 * a, 3); Pm = peval([-1, a, 0, 0], x0)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf('Lợi nhuận (nghìn đồng) khi một cơ sở bán \\(x\\) sản phẩm mỗi ngày là \\(P(x)=%s\\), \\(0< x< %d\\).' % (poly([-1, a, 0, 0]), a), [
            ("\\(P'(x)=%s\\)." % poly([-3, 2 * a, 0] if oa else [-3, a, 0]), oa, 'NB'),
            ('\\(P(10)=%s\\).' % num(peval([-1, a, 0, 0], 10) if ob else peval([-1, a, 0, 0], 10) + 100), ob, 'NB'),
            ('Lợi nhuận lớn nhất khi bán \\(%s\\) sản phẩm mỗi ngày.' % num(x0 if oc else F(a, 2)), oc, 'TH'),
            ('Lợi nhuận lớn nhất mỗi ngày là \\(%s\\) nghìn đồng.' % num(Pm if od else Pm + 1000), od, 'VD')],
            "\\(P'(x)=%s=0\\Leftrightarrow x=%s\\); \\(P_{\\max}=P(%s)=%s\\)." % (poly([-3, 2 * a, 0]), num(x0), num(x0), num(Pm)))

    def iii1(r):  # TH: M + m bậc ba
        c, L, R, M_, n_, xm, xn, vals = cubic_on(r)
        return short('Gọi \\(M, m\\) lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số \\(y=%s\\) trên đoạn \\([%s;%s]\\). Tính \\(M+m\\).' % (poly(c), num(L), num(R)),
                     M_ + n_, '\\(M=%s,\\ m=%s\\Rightarrow M+m=%s\\).' % (num(M_), num(n_), num(M_ + n_)), 'TH')

    def iii2(r):  # TH: GTNN của y=x^2+k/x? dùng x + k/x trên (0;+∞) → giá trị nhỏ nhất
        a, k = r.randint(1, 9), r.randint(1, 64)
        if math.isqrt(a * k) ** 2 != a * k:
            return iii2(r)
        v = 2 * math.isqrt(a * k)
        return short('Tìm giá trị nhỏ nhất của hàm số \\(y=%sx+\\dfrac{%d}{x}\\) trên khoảng \\((0;+\\infty)\\).' % ('' if a == 1 else a, k),
                     v, "\\(y'=%d-\\dfrac{%d}{x^2}=0\\Leftrightarrow x=%s\\); giá trị nhỏ nhất là \\(%d\\)." % (a, k, num(F(math.isqrt(a * k), a)), v), 'TH')

    def iii3(r):  # TH: GTLN trên đoạn của hàm bậc hai trong thực tế (ném vật)
        v0 = pick(r, [10, 15, 20, 25]); h0 = r.randint(1, 5)
        # h(t)=h0 + v0 t - 5 t^2 ; max tại t=v0/10, hmax = h0 + v0^2/20
        hm = F(h0) + F(v0 * v0, 20)
        return short('Một vật được ném thẳng đứng lên từ độ cao \\(%d\\) m, độ cao của vật sau \\(t\\) giây là \\(h(t)=%s\\) (m). Độ cao lớn nhất của vật là bao nhiêu mét (làm tròn đến hàng phần chục)?' % (h0, poly([-5, v0, h0], 't')),
                     float(hm), "\\(h'(t)=%s=0\\Leftrightarrow t=%s\\); \\(h_{\\max}=%s\\)." % (poly([-10, v0], 't'), num(F(v0, 10)), num(hm) if hm.denominator == 1 else num(hm) + '=' + ans_text(float(hm), 2).replace(',', '{,}')), 'TH')

    def iii4(r):  # TH: M*m của phân thức
        a, b, d = nz(r, -3, 3), r.randint(-4, 4), r.randint(1, 3)
        if a * d - b == 0:
            return iii4(r)
        L = r.randint(0, 2); R = L + r.randint(1, 3)
        f = lambda x: F(a * x + b, x + d)
        v = f(L) * f(R)
        if v.denominator > 4 and v.denominator not in (5, 8):
            return iii4(r)
        return short('Gọi \\(M, m\\) lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số \\(y=%s\\) trên đoạn \\([%d;%d]\\). Tính \\(M\\cdot m\\) (làm tròn đến hàng phần trăm).' % (frac1(a, b, 1, d), L, R),
                     float(v), 'Hàm số đơn điệu trên đoạn: \\(y(%d)=%s,\\ y(%d)=%s\\), tích bằng \\(%s\\).' % (L, num(f(L)), R, num(f(R)), num(v)), 'TH')

    def iii5(r):  # VD: hộp không nắp từ tấm bìa vuông
        a = pick(r, list(range(6, 61, 6)))
        x0 = F(a, 6); V = x0 * (a - 2 * x0) ** 2
        if V >= 10000:
            return iii5(r)
        return short('Từ một tấm bìa hình vuông cạnh \\(%d\\) cm, người ta cắt bỏ ở bốn góc bốn hình vuông bằng nhau cạnh \\(x\\) cm rồi gấp thành một chiếc hộp không nắp. Thể tích lớn nhất của chiếc hộp là bao nhiêu cm\\(^3\\)?' % a,
                     V, "\\(V(x)=x(%d-2x)^2,\\ 0<x<%s\\); \\(V'(x)=(%d-2x)(%d-6x)=0\\Rightarrow x=%s\\); \\(V_{\\max}=%s\\)." % (a, num(F(a, 2)), a, a, num(x0), num(V)), 'VD')

    def iii6(r):  # VD: doanh thu khi giảm giá (villa)
        p0 = pick(r, [3, 4, 5]); n0 = pick(r, [120, 160, 200]); dn = pick(r, [10, 20])
        # giảm 100 nghìn → thêm dn khách. Giá p = p0 - 0.1x (triệu), khách n0 + dn x. R(x) = (p0-0.1x)(n0+dn x)
        # R'(x) = -0.1 n0 + dn p0 - 0.2 dn x = 0 → x = (dn p0 - 0.1 n0)/(0.2 dn)
        x0 = F(dn * p0 * 10 - n0, 2 * dn)
        if x0 <= 0 or x0.denominator != 1:
            return iii6(r)
        price = F(p0) - F(x0, 10)
        return short('Một khu nghỉ dưỡng có \\(%d\\) lượt khách mỗi tháng với giá \\(%d\\) triệu đồng/người/ngày. Cứ giảm giá \\(100\\) nghìn đồng thì có thêm \\(%d\\) lượt khách. Để doanh thu lớn nhất, giá mỗi ngày nên là bao nhiêu triệu đồng?' % (n0, p0, dn),
                     float(price), "Giảm \\(x\\) lần: \\(R(x)=(%d-0{,}1x)(%d+%dx)\\); \\(R'(x)=0\\Leftrightarrow x=%s\\). Giá \\(%s\\) triệu đồng." % (p0, n0, dn, num(x0), ans_text(float(price)).replace(',', '{,}')), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 3. Đường tiệm cận của đồ thị hàm số
# =====================================================================
def frac_q(b, c, d):
    """y = (x^2+bx+c)/(x+d) = x + (b-d) + (c - d(b-d))/(x+d)"""
    return '\\dfrac{%s}{%s}' % (poly([1, b, c]), poly([1, d]))


@lesson('g12-deriv-app-01')
def _b3():
    def hv(r):
        a, b, c, d = nz(r, -4, 4), r.randint(-5, 5), nz(r, -3, 3), r.randint(-5, 5)
        if a * d - b * c == 0:
            return hv(r)
        return a, b, c, d

    def i1(r):   # NB: tiệm cận đứng
        a, b, c, d = hv(r)
        x0 = F(-d, c)
        return mcq(r, 'Tiệm cận đứng của đồ thị hàm số \\(y=%s\\) là đường thẳng' % frac1(a, b, c, d), '\\(x=%s\\)' % num(x0),
                   ['\\(x=%s\\)' % num(-x0), '\\(y=%s\\)' % num(x0), '\\(x=%s\\)' % num(F(a, c)), '\\(y=%s\\)' % num(F(a, c))],
                   '\\(\\lim\\limits_{x\\to \\left(%s\\right)^{+}}y=%s\\infty\\) nên tiệm cận đứng là \\(x=%s\\).' % (num(x0), '+' if (a * x0 + b) * c > 0 else '-', num(x0)), 'NB')

    def i2(r):   # NB: tiệm cận ngang
        a, b, c, d = hv(r)
        y0 = F(a, c)
        return mcq(r, 'Tiệm cận ngang của đồ thị hàm số \\(y=%s\\) là đường thẳng' % frac1(a, b, c, d), '\\(y=%s\\)' % num(y0),
                   ['\\(y=%s\\)' % num(-y0) if y0 else '\\(y=1\\)', '\\(x=%s\\)' % num(y0), '\\(y=%s\\)' % num(F(-d, c)), '\\(y=%s\\)' % num(F(b, d) if d else 2)],
                   '\\(\\lim\\limits_{x\\to\\pm\\infty}y=%s\\) nên tiệm cận ngang là \\(y=%s\\).' % (num(y0), num(y0)), 'NB')

    def i3(r):   # NB: từ bảng biến thiên (giới hạn) → tiệm cận
        x0, y0 = r.randint(-3, 3), r.randint(-3, 3)
        up = TF(r)
        tbl = ('<table class="bbt"><tr><th>\\(x\\)</th><td>\\(-\\infty\\)</td><td></td><td>\\(%s\\)</td><td></td><td>\\(+\\infty\\)</td></tr>'
               '<tr><th>\\(y\'\\)</th><td></td><td>\\(%s\\)</td><td>||</td><td>\\(%s\\)</td><td></td></tr>'
               '<tr><th>\\(y\\)</th><td>\\(%s\\)</td><td class="arr">%s</td><td>\\(%s\\ \\|\\ %s\\)</td><td class="arr">%s</td><td>\\(%s\\)</td></tr></table>') % (
            num(x0), '+' if up else '-', '+' if up else '-', num(y0), '↗' if up else '↘', '+\\infty' if up else '-\\infty', '-\\infty' if up else '+\\infty', '↗' if up else '↘', num(y0))
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:%sĐồ thị hàm số có tiệm cận đứng và tiệm cận ngang lần lượt là' % tbl,
                   '\\(x=%s;\\ y=%s\\)' % (num(x0), num(y0)), ['\\(x=%s;\\ y=%s\\)' % (num(y0), num(x0)), '\\(y=%s;\\ x=%s\\)' % (num(x0), num(y0)), '\\(x=%s;\\ y=%s\\)' % (num(-x0), num(y0)), '\\(x=%s;\\ y=%s\\)' % (num(x0), num(-y0) if y0 else '1')],
                   'Giới hạn vô cực tại \\(x=%s\\) cho tiệm cận đứng; giới hạn \\(%s\\) khi \\(x\\to\\pm\\infty\\) cho tiệm cận ngang.' % (num(x0), num(y0)), 'NB')

    def i4(r):   # NB: tiệm cận xiên dạng y=ax+b+c/(x+d)
        a, b, c, d = nz(r, -3, 3), r.randint(-5, 5), nz(r, -5, 5), r.randint(-4, 4)
        return mcq(r, 'Tiệm cận xiên của đồ thị hàm số \\(y=%s+\\dfrac{%d}{%s}\\) là đường thẳng' % (poly([a, b]), c, poly([1, d])),
                   '\\(y=%s\\)' % poly([a, b]), ['\\(y=%s\\)' % poly([a, -b]) if b else '\\(y=%s\\)' % poly([a, 1]), '\\(y=%s\\)' % poly([a, b + c]), '\\(x=%s\\)' % num(-d), '\\(y=%s\\)' % poly([-a, b])],
                   '\\(\\lim\\limits_{x\\to\\pm\\infty}[y-(%s)]=0\\) nên tiệm cận xiên là \\(y=%s\\).' % (poly([a, b]), poly([a, b])), 'NB')

    def i5(r):   # NB: tâm đối xứng của đồ thị hàm phân thức
        a, b, c, d = hv(r)
        I = (F(-d, c), F(a, c))
        P = lambda p: '\\(I\\left(%s;%s\\right)\\)' % (num(p[0]), num(p[1]))
        return mcq(r, 'Tâm đối xứng của đồ thị hàm số \\(y=%s\\) là giao điểm hai đường tiệm cận, có toạ độ' % frac1(a, b, c, d), P(I),
                   [P((I[1], I[0])), P((-I[0], I[1])), P((I[0], -I[1])) if I[1] else P((I[0], 1)), P((F(d, c), F(b, d) if d else 3))],
                   'Tiệm cận đứng \\(x=%s\\), tiệm cận ngang \\(y=%s\\).' % (num(I[0]), num(I[1])), 'NB')

    def i6(r):   # NB: số tiệm cận đứng của f = 1/((x-a)(x-b)) ...
        rts = r.sample(range(-4, 5), 2)
        k = TF(r)
        num_root = rts[0] if k else r.choice([t for t in range(-4, 5) if t not in rts])
        n = 1 if k else 2
        return mnum(r, n, [0, 3, 2 if n == 1 else 1], 'Đồ thị hàm số \\(y=\\dfrac{%s}{(%s)(%s)}\\) có bao nhiêu đường tiệm cận đứng?' % (poly([1, -num_root]), poly([1, -rts[0]]), poly([1, -rts[1]])),
                    'Mẫu có nghiệm \\(x=%d,\\ x=%d\\); %s' % (rts[0], rts[1], 'nghiệm \\(x=%d\\) triệt tiêu với tử nên chỉ có 1 tiệm cận đứng.' % num_root if k else 'tử khác 0 tại cả hai nghiệm nên có 2 tiệm cận đứng.'), 'NB')

    def i7(r):   # NB: tổng số tiệm cận đứng + ngang của phân thức bậc nhất
        a, b, c, d = hv(r)
        return mnum(r, 2, [1, 3, 0], 'Tổng số đường tiệm cận đứng và tiệm cận ngang của đồ thị hàm số \\(y=%s\\) là' % frac1(a, b, c, d),
                    'Có một tiệm cận đứng \\(x=%s\\) và một tiệm cận ngang \\(y=%s\\).' % (num(F(-d, c)), num(F(a, c))), 'NB')

    def i8(r):   # NB: lim nhận biết
        x0, y0 = r.randint(-4, 4), r.randint(-4, 4)
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) có \\(\\lim\\limits_{x\\to+\\infty}f(x)=%d\\) và \\(\\lim\\limits_{x\\to %d^+}f(x)=+\\infty\\). Khẳng định nào sau đây đúng?' % (y0, x0),
                   'Đồ thị có tiệm cận ngang \\(y=%d\\) và tiệm cận đứng \\(x=%d\\).' % (y0, x0),
                   ['Đồ thị có tiệm cận ngang \\(x=%d\\) và tiệm cận đứng \\(y=%d\\).' % (y0, x0), 'Đồ thị không có tiệm cận.', 'Đồ thị có tiệm cận ngang \\(y=%d\\) và không có tiệm cận đứng.' % y0, 'Đồ thị có tiệm cận đứng \\(x=%d\\) và tiệm cận ngang \\(y=%d\\).' % (y0, x0) if x0 != y0 else 'Đồ thị chỉ có một tiệm cận đứng.'],
                   'Theo định nghĩa tiệm cận ngang và tiệm cận đứng.', 'NB')

    def i9(r):   # TH: tiệm cận xiên của (x^2+bx+c)/(x+d)
        b, c, d = r.randint(-5, 5), r.randint(-6, 6), nz(r, -4, 4)
        rem = c - d * (b - d)
        if rem == 0:
            return i9(r)
        k = b - d
        return mcq(r, 'Tiệm cận xiên của đồ thị hàm số \\(y=%s\\) là đường thẳng' % frac_q(b, c, d), '\\(y=%s\\)' % poly([1, k]),
                   ['\\(y=%s\\)' % poly([1, b]), '\\(y=%s\\)' % poly([1, -k]) if k else '\\(y=x+1\\)', '\\(y=%s\\)' % poly([1, k + 2 * d]), '\\(x=%s\\)' % num(-d)],
                   'Chia đa thức: \\(y=%s+\\dfrac{%d}{%s}\\) nên tiệm cận xiên \\(y=%s\\).' % (poly([1, k]), rem, poly([1, d]), poly([1, k])), 'TH')

    def i10(r):  # TH: tham số để TCĐ đi qua điểm
        a, b, mm = nz(r, -3, 3), r.randint(-5, 5), nz(r, -5, 5)
        if a * mm - b == 0:
            return i10(r)
        return mnum(r, mm, [-mm, a, b, mm + 1], 'Tìm \\(m\\) để đồ thị hàm số \\(y=\\dfrac{%s}{x+m}\\) có tiệm cận đứng đi qua điểm \\(A(%d;%d)\\).' % (poly([a, b]), -mm, r.randint(-5, 5)),
                    'Tiệm cận đứng \\(x=-m\\) qua \\(A\\) nên \\(-m=%d\\Rightarrow m=%d\\) (thử lại tử khác 0).' % (-mm, mm), 'TH')

    def i11(r):  # TH: diện tích hình chữ nhật tạo bởi 2 tiệm cận và 2 trục
        a, b, c, d = hv(r)
        S = abs(F(-d, c) * F(a, c))
        if S == 0:
            return i11(r)
        return mnum(r, S, [2 * S, S / 2 if S / 2 != S else S + 1, abs(F(a, c)) + abs(F(d, c))], 'Hai đường tiệm cận của đồ thị hàm số \\(y=%s\\) cùng hai trục toạ độ tạo thành một hình chữ nhật có diện tích bằng' % frac1(a, b, c, d),
                    'Tiệm cận \\(x=%s,\\ y=%s\\); diện tích \\(=|%s|\\cdot|%s|=%s\\).' % (num(F(-d, c)), num(F(a, c)), num(F(-d, c)), num(F(a, c)), num(S)), 'TH')

    def i12(r):  # TH: thực tế – chi phí trung bình, tiệm cận ngang
        c0 = pick(r, [5000, 8000, 10000]); v = pick(r, [20, 25, 30, 40])
        # C(x) = v x + c0 ; bình quân A(x) = v + c0/x → tiệm cận ngang y = v
        return mnum(r, v, [c0, v + 1, F(c0, 100), 0], 'Chi phí sản xuất \\(x\\) sản phẩm là \\(C(x)=%dx+%d\\) (nghìn đồng). Chi phí trung bình mỗi sản phẩm \\(\\overline{C}(x)=\\dfrac{C(x)}{x}\\). Đồ thị \\(\\overline{C}(x)\\) có tiệm cận ngang \\(y=k\\). Giá trị \\(k\\) là' % (v, c0),
                    '\\(\\overline{C}(x)=%d+\\dfrac{%d}{x}\\to %d\\) khi \\(x\\to+\\infty\\): chi phí trung bình tiến dần về \\(%d\\) nghìn đồng.' % (v, c0, v, v), 'TH')

    def ii1(r):  # TF: phân thức bậc nhất
        a, b, c, d = hv(r)
        x0, y0 = F(-d, c), F(a, c)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        S = abs(x0 * y0)
        return tf('Cho hàm số \\(y=%s\\) có đồ thị \\((C)\\).' % frac1(a, b, c, d), [
            ('Đồ thị \\((C)\\) có tiệm cận đứng \\(x=%s\\).' % num(x0 if oa else -x0 if x0 else 1), oa or x0 == 0 and False, 'NB'),
            ('Đồ thị \\((C)\\) có tiệm cận ngang \\(y=%s\\).' % num(y0 if ob else y0 + 1), ob, 'NB'),
            ('Giao điểm hai tiệm cận là \\(I(%s;%s)\\).' % ((num(x0), num(y0)) if oc else (num(y0), num(x0))), oc or x0 == y0, 'TH'),
            ('Hai tiệm cận và hai trục toạ độ tạo thành hình chữ nhật có diện tích \\(%s\\).' % num(S if od else S + 1), od, 'VD')],
            'Tiệm cận đứng \\(x=%s\\), ngang \\(y=%s\\); diện tích \\(=%s\\).' % (num(x0), num(y0), num(S)))

    def ii2(r):  # TF: tiệm cận xiên
        b, c, d = r.randint(-5, 5), r.randint(-6, 6), nz(r, -4, 4)
        rem = c - d * (b - d); k = b - d
        if rem == 0:
            return ii2(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        # d) tiệm cận xiên cắt hai trục tạo tam giác diện tích k^2/2
        S = F(k * k, 2)
        return tf('Cho hàm số \\(y=%s\\).' % frac_q(b, c, d), [
            ('Tập xác định của hàm số là \\(\\mathbb{R}\\setminus\\{%s\\}\\).' % num(-d if oa else d), oa, 'NB'),
            ('Đồ thị hàm số có tiệm cận đứng \\(x=%s\\).' % num(-d if ob else d), ob, 'NB'),
            ('Đồ thị hàm số có tiệm cận xiên \\(y=%s\\).' % poly([1, k if oc else b]), oc or k == b, 'TH'),
            ('Tiệm cận xiên cùng hai trục toạ độ tạo thành tam giác có diện tích \\(%s\\).' % num(S if od else S + 2), od, 'VD')],
            '\\(y=%s+\\dfrac{%d}{%s}\\): tiệm cận đứng \\(x=%s\\), tiệm cận xiên \\(y=%s\\) cắt hai trục tại \\((%s;0)\\) và \\((0;%s)\\), diện tích \\(%s\\).' % (poly([1, k]), rem, poly([1, d]), num(-d), poly([1, k]), num(-k), num(k), num(S)))

    def ii3(r):  # TF: bài toán thực tế – nồng độ
        a, b = pick(r, [20, 30, 40]), pick(r, [2, 4, 5])
        # C(t) = a t / (t + b) (mg/l)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        t1 = b
        return tf('Nồng độ một chất trong dung dịch sau \\(t\\) phút là \\(C(t)=\\dfrac{%dt}{t+%d}\\) (g/l), \\(t\\ge 0\\).' % (a, b), [
            ('\\(C(%d)=%s\\).' % (t1, num(F(a, 2) if oa else a)), oa, 'NB'),
            ('Hàm số \\(C(t)\\) đồng biến trên \\([0;+\\infty)\\).' , True if ob else True, 'NB'),
            ('Đồ thị \\(C(t)\\) có tiệm cận ngang \\(y=%d\\).' % (a if oc else b), oc, 'TH'),
            ('Nồng độ luôn nhỏ hơn \\(%d\\) g/l dù thời gian kéo dài bao lâu.' % (a if od else a - 5), od, 'VD')],
            "\\(C'(t)=\\dfrac{%d}{(t+%d)^2}>0\\); \\(\\lim\\limits_{t\\to+\\infty}C(t)=%d\\) và \\(C(t)<%d\\) với mọi \\(t\\)." % (a * b, b, a, a))

    def ii4(r):  # TF: từ BBT (hai tiệm cận ngang khác nhau)
        x0, y1, y2 = r.randint(-3, 3), r.randint(-4, 0), r.randint(1, 4)
        tbl = ('<table class="bbt"><tr><th>\\(x\\)</th><td>\\(-\\infty\\)</td><td></td><td>\\(%s\\)</td><td></td><td>\\(+\\infty\\)</td></tr>'
               '<tr><th>\\(y\\)</th><td>\\(%s\\)</td><td class="arr">↗</td><td>\\(+\\infty\\ \\|\\ -\\infty\\)</td><td class="arr">↗</td><td>\\(%s\\)</td></tr></table>') % (num(x0), num(y1), num(y2))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf('Cho hàm số \\(y=g(x)\\) có bảng biến thiên như sau:%s' % tbl, [
            ('Đồ thị có tiệm cận đứng \\(x=%s\\).' % num(x0 if oa else y1), oa or x0 == y1, 'NB'),
            ('\\(\\lim\\limits_{x\\to+\\infty}g(x)=%s\\).' % num(y2 if ob else y1), ob, 'NB'),
            ('Đồ thị có đúng \\(%d\\) đường tiệm cận ngang.' % (2 if oc else 1), oc, 'TH'),
            ('Tổng số đường tiệm cận (đứng và ngang) của đồ thị là \\(%d\\).' % (3 if od else 2), od, 'VD')],
            'Tiệm cận đứng \\(x=%s\\); hai tiệm cận ngang \\(y=%s\\), \\(y=%s\\): tổng 3 đường.' % (num(x0), num(y1), num(y2)))

    def iii1(r):  # TH: a+b của tiệm cận xiên
        b, c, d = r.randint(-5, 5), r.randint(-6, 6), nz(r, -4, 4)
        rem = c - d * (b - d); k = b - d
        if rem == 0:
            return iii1(r)
        return short('Đồ thị hàm số \\(y=%s\\) có tiệm cận xiên \\(y=ax+b\\). Tính \\(a+b\\).' % frac_q(b, c, d), 1 + k,
                     '\\(y=%s+\\dfrac{%d}{%s}\\Rightarrow a=1,\\ b=%d\\).' % (poly([1, k]), rem, poly([1, d]), k), 'TH')

    def iii2(r):  # TH: tổng số tiệm cận đứng + ngang của (x+p)/(x^2 - ...)
        rts = r.sample(range(-4, 5), 2); p = r.randint(-4, 4)
        n_v = len([t for t in rts if t != -p])
        total = n_v + 1
        return short('Tìm tổng số đường tiệm cận đứng và tiệm cận ngang của đồ thị hàm số \\(y=\\dfrac{%s}{%s}\\).' % (poly([1, p]), poly([1, -(rts[0] + rts[1]), rts[0] * rts[1]])),
                     total, 'Mẫu có nghiệm \\(%d, %d\\); có \\(%d\\) tiệm cận đứng và 1 tiệm cận ngang \\(y=0\\).' % (rts[0], rts[1], n_v), 'TH')

    def iii3(r):  # TH: khoảng cách từ tâm đối xứng đến gốc toạ độ (bình phương)
        a, b, c, d = hv(r)
        x0, y0 = F(-d, c), F(a, c)
        v = x0 * x0 + y0 * y0
        return short('Gọi \\(I\\) là giao điểm hai đường tiệm cận của đồ thị hàm số \\(y=%s\\). Tính \\(OI^2\\) (làm tròn đến hàng phần trăm).' % frac1(a, b, c, d), float(v),
                     '\\(I(%s;%s)\\Rightarrow OI^2=%s\\).' % (num(x0), num(y0), num(v)), 'TH')

    def iii4(r):  # TH: thực tế – vi khuẩn
        a, b = pick(r, [50, 80, 100, 120]), pick(r, [2, 3, 5])
        return short('Số lượng (nghìn con) một quần thể vi khuẩn sau \\(t\\) giờ là \\(N(t)=\\dfrac{%dt+%d}{t+%d}\\). Theo mô hình, số lượng vi khuẩn sẽ dần ổn định ở mức bao nhiêu nghìn con?' % (a, b * 10, b),
                     a, '\\(\\lim\\limits_{t\\to+\\infty}N(t)=%d\\) (tiệm cận ngang).' % a, 'TH')

    def iii5(r):  # VD: số giá trị nguyên m để đồ thị có 2 tiệm cận đứng: (x+1)/(x^2-2x+m)
        N = pick(r, [10, 15, 20]); a, b = r.randint(-3, 3), nz(r, -4, 4)
        # mẫu x^2 - 2a x + m: hai nghiệm phân biệt (a^2 - m > 0) và khác -b (b^2 + 2ab + m ≠ 0)
        bad = -(b * b + 2 * a * b)
        cnt = len([mm for mm in range(-N, N + 1) if a * a - mm > 0 and mm != bad])
        return short('Có bao nhiêu giá trị nguyên của \\(m\\in[-%d;%d]\\) để đồ thị hàm số \\(y=\\dfrac{%s}{%s+m}\\) có hai đường tiệm cận đứng?' % (N, N, poly([1, b]), poly([1, -2 * a, 0]).replace('+0', '')), cnt,
                     "Cần mẫu có hai nghiệm phân biệt khác \\(%d\\): \\(\\Delta'=%d-m>0\\) và \\(m\\neq %d\\): \\(%d\\) giá trị." % (-b, a * a, bad, cnt), 'VD')

    def iii6(r):  # VD: điểm trên đồ thị có tổng khoảng cách đến 2 tiệm cận nhỏ nhất
        k = pick(r, [1, 4, 9, 16, 25])
        # y = x + k/x ... dùng y = (x+1)/(x-1)? tổng quát y = a + k/(x - b): d1=|x-b|, d2=|k|/|x-b| ≥ 2√k
        b, a = r.randint(-3, 3), r.randint(-3, 3)
        v = 2 * math.isqrt(k)
        return short('Cho hàm số \\(y=%s\\dfrac{%d}{%s}\\) có đồ thị \\((C)\\). Tổng khoảng cách nhỏ nhất từ một điểm \\(M\\in(C)\\) đến hai đường tiệm cận của \\((C)\\) bằng bao nhiêu?' % (num(a) + '+' if a else '', k, poly([1, -b])),
                     v, 'Đặt \\(t=|%s|>0\\) thì tổng khoảng cách là \\(g(t)=t+\\dfrac{%d}{t}\\); \\(g\'(t)=1-\\dfrac{%d}{t^2}=0\\Leftrightarrow t=%d\\). Giá trị nhỏ nhất là \\(g(%d)=%d\\).' % (poly([1, -b]), k, k, v // 2, v // 2, v), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 4. Khảo sát sự biến thiên và vẽ đồ thị hàm số
# =====================================================================
@lesson('g12-deriv-app-02')
def _b4():
    def roots_cubic(r):
        rts = sorted(r.sample(range(-3, 4), 3)); a = pick(r, [1, -1])
        c = [a, -a * sum(rts), a * (rts[0] * rts[1] + rts[0] * rts[2] + rts[1] * rts[2]), -a * rts[0] * rts[1] * rts[2]]
        return c, rts

    def i1(r):   # NB: BBT của hàm nào (bậc ba)
        c, p, q, a = cubic(r)
        xcd, xct = cd_ct(c, p, q, a)
        xs = [p, q]; signs = ['+', '-', '+'] if a > 0 else ['-', '+', '-']
        vals = [peval(c, p), peval(c, q)]
        ends = ('-inf', 'inf') if a > 0 else ('inf', '-inf')
        neg = [-x for x in c]
        sh = [c[0], c[1], c[2], c[3] + 2]
        rev = [c[0], -c[1], c[2], c[3]]
        return mcq(r, 'Bảng biến thiên sau là của hàm số nào?' + var_table(xs, signs, vals, ends=ends), '\\(y=%s\\)' % poly(c),
                   ['\\(y=%s\\)' % poly(t) for t in (neg, sh, rev)], 'Kiểm tra các điểm cực trị \\(x=%s, x=%s\\) và giá trị tương ứng.' % (num(p), num(q)), 'NB')

    def i2(r):   # NB: số giao điểm với Ox của bậc ba có 3 nghiệm
        c, rts = roots_cubic(r)
        return mnum(r, 3, [1, 2, 0], 'Số giao điểm của đồ thị hàm số \\(y=%s\\) với trục hoành là' % poly(c),
                    'Phương trình \\(%s=0\\) có ba nghiệm \\(%s\\).' % (poly(c), ', '.join(map(str, rts))), 'NB')

    def i3(r):   # NB: giao với Oy
        c, p, q, a = cubic(r)
        return mcq(r, 'Đồ thị hàm số \\(y=%s\\) cắt trục tung tại điểm' % poly(c), '\\((0;%s)\\)' % num(c[3]),
                   ['\\((%s;0)\\)' % num(c[3]), '\\((0;%s)\\)' % num(c[3] + c[2]), '\\((0;%s)\\)' % num(-c[3]) if c[3] else '\\((0;1)\\)', '\\((1;%s)\\)' % num(sum(c))],
                   'Thay \\(x=0\\): \\(y=%s\\).' % num(c[3]), 'NB')

    def i4(r):   # NB: số nghiệm f(x)=k từ BBT
        xs, signs, vals, ends = tab_from(r, 2)
        if ends not in (('-inf', 'inf'), ('inf', '-inf')):
            return i4(r)
        hi, lo = max(vals), min(vals)
        k = pick(r, [hi + 1, lo - 1, F(hi + lo, 2)])
        n = 3 if lo < k < hi else 1
        return mnum(r, n, [2, 0, 3 if n == 1 else 1], 'Cho hàm số \\(y=f(x)\\) có bảng biến thiên:' + var_table(xs, signs, vals, ends=ends) + 'Số nghiệm của phương trình \\(f(x)=%s\\) là' % num(k),
                    'Đường thẳng \\(y=%s\\) cắt đồ thị tại \\(%d\\) điểm.' % (num(k), n), 'NB')

    def i5(r):   # NB: tâm đối xứng của đồ thị bậc ba (điểm uốn)
        c, p, q, a = cubic(r)
        x0 = F(p + q, 2); y0 = peval(c, x0)
        P = lambda u, v: '\\(I(%s;%s)\\)' % (num(u), num(v))
        return mcq(r, 'Tâm đối xứng của đồ thị hàm số \\(y=%s\\) là' % poly(c), P(x0, y0),
                   [P(-x0, y0) if x0 else P(1, y0), P(x0, -y0) if y0 else P(x0, 1), P(p, peval(c, p)), P(q, peval(c, q))],
                   "\\(y''=%s=0\\Leftrightarrow x=%s\\), \\(y(%s)=%s\\)." % (poly(deriv(deriv(c))), num(x0), num(x0), num(y0)), 'NB')

    def i6(r):   # NB: dạng đồ thị – hệ số a
        a = pick(r, [1, -1]);
        desc = 'nhánh bên phải đi lên (khi \\(x\\to+\\infty\\) thì \\(y\\to+\\infty\\))' if a > 0 else 'nhánh bên phải đi xuống (khi \\(x\\to+\\infty\\) thì \\(y\\to-\\infty\\))'
        return mcq(r, 'Đồ thị hàm số \\(y=ax^3+bx^2+cx+d\\) có hai điểm cực trị và %s. Khẳng định nào đúng?' % desc,
                   '\\(a%s0\\)' % ('>' if a > 0 else '<'), ['\\(a%s0\\)' % ('<' if a > 0 else '>'), '\\(a=0\\)', '\\(d%s0\\)' % ('>' if a > 0 else '<'), '\\(b=0\\)'],
                   'Dấu của \\(a\\) quyết định chiều của nhánh vô cực.', 'NB')

    def i7(r):   # NB: số cực trị từ BBT
        xs, signs, vals, ends = tab_from(r)
        return mnum(r, len(xs), [len(xs) - 1, len(xs) + 1, 0], 'Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:' + var_table(xs, signs, vals, ends=ends) + 'Hàm số có bao nhiêu điểm cực trị?',
                    'Đạo hàm đổi dấu tại \\(%d\\) điểm.' % len(xs), 'NB')

    def i8(r):   # NB: tâm đối xứng phân thức
        a, b, c, d = nz(r, -3, 3), r.randint(-4, 4), 1, nz(r, -4, 4)
        if a * d - b == 0:
            return i8(r)
        P = lambda u, v: '\\(I(%s;%s)\\)' % (num(u), num(v))
        return mcq(r, 'Tâm đối xứng của đồ thị hàm số \\(y=%s\\) là' % frac1(a, b, c, d), P(-d, a), [P(d, a), P(a, -d), P(-d, -a), P(F(-b, a), 0)],
                   'Giao của tiệm cận đứng \\(x=%d\\) và tiệm cận ngang \\(y=%d\\).' % (-d, a), 'NB')

    def i9(r):   # TH: phương trình tiếp tuyến tại điểm có hoành độ x0
        c, p, q, a = cubic(r)
        x0 = r.randint(-2, 2); k = peval(deriv(c), x0); y0 = peval(c, x0)
        tt = lambda kk, yy: '\\(y=%s\\)' % poly([kk, yy - kk * x0])
        return mcq(r, 'Phương trình tiếp tuyến của đồ thị hàm số \\(y=%s\\) tại điểm có hoành độ \\(x_0=%d\\) là' % (poly(c), x0), tt(k, y0),
                   [tt(k, -y0) if y0 else tt(k, 1), tt(-k, y0) if k else tt(1, y0), tt(y0, k) if (y0, k) != (k, y0) else tt(k + 1, y0), '\\(y=%s\\)' % poly([k, y0])],
                   "\\(y'(%d)=%s,\\ y(%d)=%s\\); \\(y=%s(x%s)%s\\)." % (x0, num(k), x0, num(y0), num(k), num_sgn(-x0), num_sgn(y0)), 'TH')

    def i10(r):  # TH: số giao điểm bậc ba với đường thẳng y=k
        c, p, q, a = cubic(r)
        xcd, xct = cd_ct(c, p, q, a)
        ycd, yct = peval(c, xcd), peval(c, xct)
        k = pick(r, [ycd, yct, ycd + 1, F(ycd + yct, 2)])
        n = 2 if k in (ycd, yct) else 3 if yct < k < ycd else 1
        return mnum(r, n, [x for x in (0, 1, 2, 3) if x != n], 'Số giao điểm của đồ thị hàm số \\(y=%s\\) với đường thẳng \\(y=%s\\) là' % (poly(c), num(k)),
                    '\\(y_{CĐ}=%s,\\ y_{CT}=%s\\); đường thẳng \\(y=%s\\) cắt đồ thị tại \\(%d\\) điểm.' % (num(ycd), num(yct), num(k), n), 'TH')

    def quad_lin(r, ext=False):
        """y = (x² + bx + c)/(x − p) = x + n + k/(x − p); ext: có hai điểm cực trị x = p ± √k (k chính phương)."""
        p, n = r.randint(-4, 4), r.randint(-4, 4)
        k = pick(r, [1, 4, 9, 16]) if ext else nz(r, -6, 6)
        return p, n, k, '\\dfrac{%s}{%s}' % (poly([1, n - p, k - n * p]), poly([1, -p]))

    def i11(r):  # TH: tâm đối xứng của đồ thị hàm bậc hai trên bậc nhất
        p, n, k, fx = quad_lin(r)
        P = lambda u, v: '\\(I(%d;%d)\\)' % (u, v)
        good = (p, p + n); w = [q for q in ((p, n), (-p, n - p), (p, -(p + n)), (-p, p + n), (p + n, p), (p, p + n + 1), (p + 1, p + n)) if q != good]
        return mcq(r, 'Tâm đối xứng của đồ thị hàm số \\(y=%s\\) là' % fx, P(*good), [P(*q) for q in w],
                   '\\(y=%s%s\\dfrac{%d}{%s}\\): tiệm cận đứng \\(x=%d\\), tiệm cận xiên \\(y=%s\\); hai đường này cắt nhau tại \\(I(%d;%d)\\).' % (poly([1, n]), '+' if k > 0 else '-', abs(k), poly([1, -p]), p, poly([1, n]), p, p + n), 'TH')

    def i12(r):  # TH: ném vật – độ cao lớn nhất
        v0 = pick(r, [10, 20, 30]); h0 = r.randint(1, 10)
        hm = F(h0) + F(v0 * v0, 20)
        return mnum(r, hm, [hm + 5, F(v0 * v0, 10), F(h0) + v0, hm - h0], 'Một vật được ném lên từ độ cao \\(%d\\) m với vận tốc \\(%d\\) m/s; độ cao sau \\(t\\) giây là \\(h(t)=%s\\) (m). Độ cao lớn nhất vật đạt được là' % (h0, v0, poly([-5, v0, h0], 't')),
                    "\\(h'(t)=0\\Leftrightarrow t=%s\\); \\(h_{\\max}=%s\\) m." % (num(F(v0, 10)), num(hm)), 'TH')

    def ii1(r):  # TF: khảo sát bậc ba
        c, p, q, a = cubic(r)
        xcd, xct = cd_ct(c, p, q, a)
        ycd, yct = peval(c, xcd), peval(c, xct)
        x0 = F(p + q, 2)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        n = len([k for k in range(math.floor(yct) + 1, math.ceil(ycd))])
        return tf('Cho hàm số \\(y=%s\\) có đồ thị \\((C)\\).' % poly(c), [
            ('Hàm số đạt cực đại tại \\(x=%s\\).' % num(xcd if oa else xct), oa, 'NB'),
            ('Đồ thị \\((C)\\) cắt trục tung tại điểm có tung độ \\(%s\\).' % num(c[3] if ob else -c[3] if c[3] else 1), ob or c[3] == 0 and False, 'NB'),
            ('Tâm đối xứng của \\((C)\\) có hoành độ \\(x=%s\\).' % num(x0 if oc else -x0 if x0 else 1), oc, 'TH'),
            ('Đường thẳng \\(y=m\\) cắt \\((C)\\) tại ba điểm phân biệt với đúng \\(%d\\) giá trị nguyên của \\(m\\).' % (n if od else n + 1), od, 'VD')],
            '\\(y_{CĐ}=%s\\) tại \\(x=%s\\), \\(y_{CT}=%s\\) tại \\(x=%s\\); ba giao điểm khi \\(%s<m<%s\\): \\(%d\\) số nguyên.' % (num(ycd), num(xcd), num(yct), num(xct), num(yct), num(ycd), n))

    def ii2(r):  # TF: phân thức bậc nhất
        a, b, d = nz(r, -3, 3), r.randint(-4, 4), nz(r, -4, 4)
        det = a * d - b
        if det == 0:
            return ii2(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        x0 = r.randint(-d + 1, -d + 3) if -d + 1 != 0 else 1
        if x0 == -d:
            x0 += 1
        k = F(det, (x0 + d) ** 2); y0 = F(a * x0 + b, x0 + d)
        return tf('Cho hàm số \\(y=%s\\) có đồ thị \\((C)\\).' % frac1(a, b, 1, d), [
            ('Hàm số %s biến trên từng khoảng xác định.' % ('đồng' if (det > 0) == oa else 'nghịch'), oa, 'NB'),
            ('Đồ thị \\((C)\\) cắt trục hoành tại điểm có hoành độ \\(%s\\).' % num(F(-b, a) if ob else F(b, a) if b else 1), ob or b == 0 and False, 'NB'),
            ('Tâm đối xứng của \\((C)\\) là \\(I(%d;%d)\\).' % ((-d, a) if oc else (a, -d)), oc or (-d, a) == (a, -d), 'TH'),
            ('Tiếp tuyến của \\((C)\\) tại điểm có hoành độ \\(%d\\) có hệ số góc \\(%s\\).' % (x0, num(k if od else -k)), od, 'VD')],
            "\\(y'=\\dfrac{%d}{(x%s)^2}\\); cắt \\(Ox\\) tại \\(x=%s\\); tâm \\(I(%d;%d)\\); \\(y'(%d)=%s\\)." % (det, num_sgn(d), num(F(-b, a)), -d, a, x0, num(k)))

    def ii3(r):  # TF: BBT → số nghiệm, giao điểm
        xs, signs, vals, ends = tab_from(r, 2)
        if ends not in (('-inf', 'inf'), ('inf', '-inf')):
            return ii3(r)
        hi, lo = max(vals), min(vals)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        cnt = len([k for k in range(lo + 1, hi)])
        return tf('Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:' + var_table(xs, signs, vals, ends=ends), [
            ('Hàm số có hai điểm cực trị.', oa or True, 'NB'),
            ('Phương trình \\(f(x)=%s\\) có đúng hai nghiệm.' % num(hi if ob else hi + 1), ob, 'NB'),
            ('Phương trình \\(f(x)=%s\\) có ba nghiệm phân biệt.' % num(F(hi + lo, 2) if oc else hi + 2), oc, 'TH'),
            ('Có đúng \\(%d\\) giá trị nguyên của \\(m\\) để phương trình \\(f(x)=m\\) có ba nghiệm phân biệt.' % (cnt if od else cnt + 2), od, 'VD')],
            'Đường thẳng \\(y=m\\) cắt đồ thị tại 3 điểm khi \\(%s<m<%s\\) (có \\(%d\\) số nguyên), 2 điểm khi \\(m=%s\\) hoặc \\(m=%s\\).' % (num(lo), num(hi), cnt, num(lo), num(hi)))

    def ii4(r):  # TF: hàm bậc ba có nghiệm nguyên – giao với Ox
        c, rts = roots_cubic(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        s = sum(rts)
        k = peval(deriv(c), rts[0])
        return tf('Cho hàm số \\(y=%s\\) có đồ thị \\((C)\\).' % poly(c), [
            ('Điểm \\((%d;0)\\) thuộc \\((C)\\).' % (rts[1] if oa else rts[1] + 5), oa, 'NB'),
            ('\\((C)\\) cắt trục hoành tại ba điểm phân biệt.', ob or True, 'NB'),
            ('Tổng hoành độ các giao điểm của \\((C)\\) với trục hoành bằng \\(%d\\).' % (s if oc else s + 1), oc, 'TH'),
            ('Tiếp tuyến của \\((C)\\) tại điểm \\((%d;0)\\) có hệ số góc \\(%s\\).' % (rts[0], num(k if od else k + 1)), od, 'VD')],
            '\\(%s=%s(x%s)(x%s)(x%s)\\); tổng nghiệm \\(%d\\); \\(y\'(%d)=%s\\).' % (poly(c), '' if c[0] == 1 else '-', num_sgn(-rts[0]), num_sgn(-rts[1]), num_sgn(-rts[2]), s, rts[0], num(k)))

    def iii1(r):  # TH: tổng hoành độ giao điểm với y=x hoặc Ox
        c, rts = roots_cubic(r)
        return short('Tính tổng hoành độ các giao điểm của đồ thị hàm số \\(y=%s\\) với trục hoành.' % poly(c), sum(rts),
                     'Nghiệm \\(%s\\), tổng \\(%d\\).' % (', '.join(map(str, rts)), sum(rts)), 'TH')

    def iii2(r):  # TH: tổng giá trị cực đại và cực tiểu của hàm bậc hai trên bậc nhất
        p, n, k, fx = quad_lin(r, True); s = math.isqrt(k); y1, y2 = p - s + n - s, p + s + n + s
        return short('Tính tổng giá trị cực đại và giá trị cực tiểu của hàm số \\(y=%s\\).' % fx, y1 + y2,
                     "\\(y=%s+\\dfrac{%d}{%s}\\), \\(y'=1-\\dfrac{%d}{(%s)^2}=0\\Leftrightarrow x=%d\\) hoặc \\(x=%d\\); \\(y_{CĐ}=y(%d)=%d\\), \\(y_{CT}=y(%d)=%d\\), tổng \\(%d\\)." % (poly([1, n]), k, poly([1, -p]), k, poly([1, -p]), p - s, p + s, p - s, y1, p + s, y2, y1 + y2), 'TH')

    def iii3(r):  # TH: y_CĐ + y_CT từ khảo sát
        c, p, q, a = cubic(r)
        v = peval(c, p) + peval(c, q)
        return short('Tính tổng tung độ hai điểm cực trị của đồ thị hàm số \\(y=%s\\).' % poly(c), v, '\\(y(%s)+y(%s)=%s\\).' % (num(p), num(q), num(v)), 'TH')

    def iii4(r):  # TH: tung độ tâm đối xứng
        c, p, q, a = cubic(r)
        x0 = F(p + q, 2); y0 = peval(c, x0)
        if y0.denominator not in (1, 2, 4):
            return iii4(r)
        return short('Tìm tung độ tâm đối xứng của đồ thị hàm số \\(y=%s\\) (làm tròn đến hàng phần trăm).' % poly(c), float(y0), "\\(y''=0\\Leftrightarrow x=%s\\), \\(y=%s\\)." % (num(x0), num(y0)), 'TH')

    def iii5(r):  # VD: số m để x^3-3x^2 = m có 3 nghiệm
        c, p, q, a = cubic(r, a=1)
        c[3] = 0
        ycd, yct = peval(c, p), peval(c, q)
        cnt = len([k for k in range(math.floor(yct) + 1, math.ceil(ycd))])
        return short('Có bao nhiêu giá trị nguyên của \\(m\\) để phương trình \\(%s=m\\) có ba nghiệm phân biệt?' % poly(c), cnt,
                     '\\(y_{CĐ}=%s,\\ y_{CT}=%s\\); cần \\(%s<m<%s\\): \\(%d\\) giá trị.' % (num(ycd), num(yct), num(yct), num(ycd), cnt), 'VD')

    def iii6(r):  # VD: số giá trị nguyên m để đường thẳng y = m không cắt đồ thị hàm bậc hai trên bậc nhất
        p, n, k, fx = quad_lin(r, True); s = math.isqrt(k); lo, hi = p + n - 2 * s, p + n + 2 * s
        cnt = hi - lo - 1
        return short('Có bao nhiêu giá trị nguyên của \\(m\\) để đường thẳng \\(y=m\\) không cắt đồ thị hàm số \\(y=%s\\)?' % fx, cnt,
                     '\\(y_{CĐ}=y(%d)=%d\\), \\(y_{CT}=y(%d)=%d\\). Từ bảng biến thiên, đường thẳng \\(y=m\\) không cắt đồ thị khi và chỉ khi \\(%d<m<%d\\): \\(%d\\) giá trị.' % (p - s, lo, p + s, hi, lo, hi, cnt), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 5. Ứng dụng đạo hàm để giải quyết một số vấn đề thực tiễn
# =====================================================================
@lesson('g12-optim-01')
def _b5():
    def i1(r):   # NB: vận tốc là đạo hàm của quãng đường
        c = [r.randint(1, 3), r.randint(-6, 6), r.randint(1, 9), 0]
        return mcq(r, 'Một vật chuyển động có quãng đường \\(s(t)=%s\\) (m). Biểu thức vận tốc \\(v(t)\\) (m/s) là' % poly(c, 't'), '\\(v(t)=%s\\)' % poly(deriv(c), 't'),
                   ['\\(v(t)=%s\\)' % poly(t, 't') for t in ([c[0], c[1], c[2]], deriv(deriv(c)), [3 * c[0], c[1], c[2]], [c[0] * 3, c[1] * 2, 0])],
                   "\\(v(t)=s'(t)=%s\\)." % poly(deriv(c), 't'), 'NB')

    def i2(r):   # NB: gia tốc
        c = [r.randint(1, 3), r.randint(-6, 6), r.randint(1, 9), 0]
        t0 = r.randint(1, 4); a = peval(deriv(deriv(c)), t0)
        return mnum(r, a, [peval(deriv(c), t0), a + 2, peval(c, t0), 2 * a if a else 1], 'Quãng đường của một vật là \\(s(t)=%s\\) (m). Gia tốc của vật tại thời điểm \\(t=%d\\) s là (m/s\\(^2\\))' % (poly(c, 't'), t0),
                    "\\(a(t)=s''(t)=%s\\), \\(a(%d)=%s\\)." % (poly(deriv(deriv(c)), 't'), t0, num(a)), 'NB')

    def i3(r):   # NB: chi phí biên = đạo hàm
        c = [r.randint(1, 3), r.randint(10, 40), r.randint(100, 900)]
        x0 = pick(r, [10, 20, 50])
        mc = peval(deriv(c), x0)
        return mnum(r, mc, [peval(c, x0), mc + c[1], F(peval(c, x0), x0), mc - c[1]], 'Chi phí sản xuất \\(x\\) sản phẩm là \\(C(x)=%s\\) (nghìn đồng). Chi phí biên tại mức \\(x=%d\\) là \\(C\'(%d)\\) bằng' % (poly(c), x0, x0),
                    "\\(C'(x)=%s\\Rightarrow C'(%d)=%s\\)." % (poly(deriv(c)), x0, num(mc)), 'NB')

    def i4(r):   # NB: tốc độ thay đổi
        a, b = r.randint(2, 6), r.randint(10, 50)
        t0 = r.randint(1, 5)
        return mnum(r, 2 * a * t0, [a * t0 * t0 + b, a * t0, 2 * a, 2 * a * t0 + b], 'Thể tích nước (lít) trong bồn sau \\(t\\) phút là \\(V(t)=%dt^2+%d\\). Tốc độ thay đổi thể tích tại \\(t=%d\\) phút (lít/phút) là' % (a, b, t0),
                    "\\(V'(t)=%dt\\Rightarrow V'(%d)=%d\\)." % (2 * a, t0, 2 * a * t0), 'NB')

    def i5(r):   # NB: hàm lợi nhuận = doanh thu - chi phí
        p, a, b = r.randint(50, 90), r.randint(10, 30), r.randint(200, 800)
        return mcq(r, 'Mỗi sản phẩm bán giá \\(%d\\) nghìn đồng, chi phí sản xuất \\(x\\) sản phẩm là \\(C(x)=x^2+%dx+%d\\). Hàm lợi nhuận \\(P(x)\\) là' % (p, a, b),
                   '\\(P(x)=%s\\)' % poly([-1, p - a, -b]), ['\\(P(x)=%s\\)' % poly(t) for t in ([1, p + a, b], [-1, p + a, -b], [-1, p - a, b], [1, a - p, b])],
                   '\\(P(x)=%dx-(x^2+%dx+%d)=%s\\).' % (p, a, b, poly([-1, p - a, -b])), 'NB')

    def i6(r):   # NB: điểm làm lợi nhuận lớn nhất là nghiệm P'(x)=0
        p, a = r.randint(60, 120), r.randint(10, 40)
        if (p - a) % 2:
            p += 1
        x0 = F(p - a, 2)
        return mnum(r, x0, [p - a, F(p + a, 2), p, a], 'Lợi nhuận khi bán \\(x\\) sản phẩm là \\(P(x)=%s\\). Số sản phẩm cần bán để lợi nhuận lớn nhất là' % poly([-1, p - a, -100]),
                    "\\(P'(x)=%s=0\\Leftrightarrow x=%s\\)." % (poly([-2, p - a]), num(x0)), 'NB')

    def i7(r):   # NB: chuyển động – thời điểm dừng
        v0, a = pick(r, [10, 12, 15, 20]), pick(r, [2, 4, 5])
        return mnum(r, F(v0, a), [F(v0, 2 * a), v0 * a, F(v0 * v0, 2 * a), v0], 'Một ô tô hãm phanh với vận tốc \\(v(t)=%d-%dt\\) (m/s). Thời điểm ô tô dừng hẳn là \\(t\\) bằng (giây)' % (v0, a),
                    '\\(v(t)=0\\Leftrightarrow t=%s\\).' % num(F(v0, a)), 'NB')

    def i8(r):   # NB: chi phí trung bình
        a, b = r.randint(2, 6), pick(r, [400, 900, 1600])
        x0 = math.isqrt(b // a) if (b % a == 0 and math.isqrt(b // a) ** 2 == b // a) else None
        if not x0:
            return i8(r)
        return mnum(r, x0, [b // a, 2 * x0, x0 + 5, a], 'Chi phí trung bình (nghìn đồng/sản phẩm) khi sản xuất \\(x\\) sản phẩm là \\(\\overline{C}(x)=%dx+\\dfrac{%d}{x}\\). Chi phí trung bình nhỏ nhất khi \\(x\\) bằng' % (a, b),
                    "\\(\\overline{C}'(x)=%d-\\dfrac{%d}{x^2}=0\\Leftrightarrow x=%d\\)." % (a, b, x0), 'NB')

    def i9(r):   # TH: hàng rào – diện tích lớn nhất (4 cạnh)
        L = pick(r, [40, 60, 80, 100, 120])
        return mnum(r, F(L * L, 16), [F(L * L, 8), F(L * L, 4), L * 2, F(L * L, 12)], 'Với \\(%d\\) m dây rào, người ta rào một mảnh đất hình chữ nhật (rào đủ 4 cạnh). Diện tích lớn nhất có thể rào được là (m\\(^2\\))' % L,
                    'Nửa chu vi \\(%s\\): \\(S=x(%s-x)\\) lớn nhất khi \\(x=%s\\), \\(S=%s\\).' % (num(F(L, 2)), num(F(L, 2)), num(F(L, 4)), num(F(L * L, 16))), 'TH')

    def i10(r):  # TH: hộp không nắp từ tấm vuông → x tối ưu
        a = pick(r, [12, 18, 24, 30, 36, 42])
        return mnum(r, F(a, 6), [F(a, 4), F(a, 3), F(a, 2), F(a, 8)], 'Từ tấm bìa vuông cạnh \\(%d\\) cm, cắt ở bốn góc các hình vuông cạnh \\(x\\) cm rồi gấp thành hộp không nắp. Để thể tích hộp lớn nhất thì \\(x\\) bằng' % a,
                    "\\(V=x(%d-2x)^2\\), \\(V'=(%d-2x)(%d-6x)=0\\Rightarrow x=%s\\)." % (a, a, a, num(F(a, 6))), 'TH')

    def i11(r):  # TH: doanh thu R=p*q với q tuyến tính
        a, b = pick(r, [100, 200, 300]), pick(r, [2, 4, 5])
        # q = a - b p ; R = p(a - b p) max tại p = a/(2b)
        p0 = F(a, 2 * b)
        return mnum(r, p0, [F(a, b), F(a, 4 * b), a, p0 + 5], 'Số sản phẩm bán được khi đặt giá \\(p\\) (nghìn đồng) là \\(q=%d-%dp\\). Để doanh thu lớn nhất, giá bán \\(p\\) là' % (a, b),
                    "\\(R(p)=p(%d-%dp)\\), \\(R'(p)=%d-%dp=0\\Rightarrow p=%s\\)." % (a, b, a, 2 * b, num(p0)), 'TH')

    def i12(r):  # TH: thể tích lon nước – bán kính tối ưu? dùng tốc độ lớn nhất
        b = pick(r, [6, 9, 12, 15])
        vmax = F(b * b, 3)
        return mnum(r, vmax, [F(b * b, 2), b * b, F(b, 3), vmax + b], 'Quãng đường (m) của vật theo thời gian \\(t\\) (s) là \\(s(t)=%s\\). Vận tốc lớn nhất của vật là (m/s)' % poly([-1, b, 0, 0], 't'),
                    "\\(v=%s\\) lớn nhất tại \\(t=%s\\): \\(v=%s\\)." % (poly([-3, 2 * b, 0], 't'), num(F(b, 3)), num(vmax)), 'TH')

    def ii1(r):  # TF: chuyển động thẳng
        b = pick(r, [6, 9, 12]); T = b
        c = [-1, b, 0, 0]
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        vmax = F(b * b, 3)
        return tf('Một vật chuyển động với quãng đường \\(s(t)=%s\\) (m), \\(0\\le t\\le %d\\) (s).' % (poly(c, 't'), T), [
            ('\\(v(t)=%s\\).' % poly([-3, 2 * b, 0] if oa else [-3, b, 0], 't'), oa, 'NB'),
            ('Gia tốc \\(a(t)=%s\\).' % poly([-6, 2 * b] if ob else [-6, b], 't'), ob, 'NB'),
            ('Vận tốc của vật lớn nhất tại thời điểm \\(t=%s\\).' % num(F(b, 3) if oc else F(b, 2)), oc, 'TH'),
            ('Vận tốc lớn nhất của vật là \\(%s\\) m/s.' % num(vmax if od else vmax + 3), od, 'VD')],
            "\\(v=%s\\), \\(a=%s\\), \\(v_{\\max}=v(%s)=%s\\)." % (poly([-3, 2 * b, 0], 't'), poly([-6, 2 * b], 't'), num(F(b, 3)), num(vmax)))

    def ii2(r):  # TF: sản xuất – lợi nhuận
        p = pick(r, [80, 100, 120]); a = pick(r, [20, 40]); b = 500
        P = [-1, p - a, -b]
        x0 = F(p - a, 2); Pm = peval(P, x0)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf('Giá bán mỗi sản phẩm là \\(%d\\) nghìn đồng, chi phí sản xuất \\(x\\) sản phẩm là \\(C(x)=x^2+%dx+%d\\) (nghìn đồng).' % (p, a, b), [
            ('Doanh thu khi bán \\(x\\) sản phẩm là \\(%dx\\).' % (p if oa else p - a), oa, 'NB'),
            ('Lợi nhuận \\(P(x)=%s\\).' % poly(P if ob else [-1, p + a, -b]), ob, 'NB'),
            ('Lợi nhuận lớn nhất khi sản xuất \\(%s\\) sản phẩm.' % num(x0 if oc else p - a), oc, 'TH'),
            ('Lợi nhuận lớn nhất là \\(%s\\) nghìn đồng.' % num(Pm if od else Pm + 100), od, 'VD')],
            "\\(P(x)=%s\\), \\(P'(x)=0\\Leftrightarrow x=%s\\), \\(P_{\\max}=%s\\)." % (poly(P), num(x0), num(Pm)))

    def ii3(r):  # TF: hộp không nắp
        a = pick(r, [12, 18, 24, 30])
        x0 = F(a, 6); V = x0 * (a - 2 * x0) ** 2
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf('Từ một tấm tôn hình vuông cạnh \\(%d\\) dm, người ta cắt bỏ bốn hình vuông bằng nhau cạnh \\(x\\) dm ở bốn góc rồi gò thành một chiếc thùng không nắp.' % a, [
            ('Điều kiện của \\(x\\) là \\(0<x<%s\\).' % num(F(a, 2) if oa else a), oa, 'NB'),
            ('Thể tích thùng là \\(V(x)=x(%d-2x)^2\\).' % (a if ob else a // 2), ob, 'NB'),
            ('Thể tích lớn nhất khi \\(x=%s\\).' % num(x0 if oc else F(a, 4)), oc, 'TH'),
            ('Thể tích lớn nhất của thùng là \\(%s\\) dm\\(^3\\).' % num(V if od else V + a), od, 'VD')],
            "\\(V'(x)=(%d-2x)(%d-6x)\\Rightarrow x=%s\\), \\(V_{\\max}=%s\\)." % (a, a, num(x0), num(V)))

    def ii4(r):  # TF: chi phí trung bình
        a, b = pick(r, [1, 2, 4]), pick(r, [100, 400, 900])
        if math.isqrt(b // a) ** 2 != b // a or b % a:
            return ii4(r)
        x0 = math.isqrt(b // a); cm = 2 * math.isqrt(a * b)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf('Tổng chi phí (nghìn đồng) để sản xuất \\(x\\) sản phẩm là \\(C(x)=%sx^2+%d\\), \\(x>0\\).' % ('' if a == 1 else a, b), [
            ('Chi phí trung bình \\(\\overline{C}(x)=%sx+\\dfrac{%d}{x}\\).' % ('' if a == 1 else a, b if oa else b * 2), oa, 'NB'),
            ("\\(C'(x)=%dx\\)." % (2 * a if ob else a), ob, 'NB'),
            ('Chi phí trung bình nhỏ nhất khi \\(x=%d\\).' % (x0 if oc else x0 * 2), oc, 'TH'),
            ('Chi phí trung bình nhỏ nhất là \\(%d\\) nghìn đồng/sản phẩm.' % (cm if od else cm + 10), od, 'VD')],
            '\\(\\overline{C}(x)=%sx+\\dfrac{%d}{x}\\ge %d\\), dấu bằng khi \\(x=%d\\).' % ('' if a == 1 else a, b, cm, x0))

    def iii1(r):  # TH: lợi nhuận lớn nhất
        p, a, c0 = r.randrange(60, 160, 10), r.randrange(10, 50, 10), r.randrange(200, 900, 100)
        P = [-1, p - a, -c0]; x0 = F(p - a, 2)
        return short('Lợi nhuận (nghìn đồng) khi bán \\(x\\) sản phẩm là \\(P(x)=%s\\). Tính lợi nhuận lớn nhất.' % poly(P), peval(P, x0),
                     '\\(P_{\\max}=P(%s)=%s\\).' % (num(x0), num(peval(P, x0))), 'TH')

    def iii2(r):  # TH: quãng đường đến khi dừng
        v0, a = r.randint(8, 30), pick(r, [2, 4, 5, 8])
        S = F(v0 * v0, 2 * a)
        if S.denominator > 4:
            return iii2(r)
        return short('Ô tô đang chạy với vận tốc \\(%d\\) m/s thì hãm phanh; quãng đường ô tô đi thêm sau \\(t\\) giây kể từ lúc hãm phanh là \\(s(t)=%s\\) (m). Tính đến khi dừng hẳn, ô tô đi thêm được bao nhiêu mét?' % (v0, poly([F(-a, 2), v0, 0], 't')),
                     S, "\\(v(t)=s'(t)=%s=0\\Leftrightarrow t=%s\\); \\(s=%s\\) m." % (poly([-a, v0], 't'), num(F(v0, a)), num(S)), 'TH')

    def iii3(r):  # TH: diện tích lớn nhất rào 3 cạnh
        L = r.randrange(20, 200, 4)
        S = F(L * L, 8)
        if S >= 10000:
            return iii3(r)
        return short('Dùng \\(%d\\) m lưới rào ba cạnh một mảnh vườn hình chữ nhật (cạnh còn lại là bờ tường). Diện tích lớn nhất của mảnh vườn là bao nhiêu m\\(^2\\)?' % L, S,
                     '\\(S=x(%d-2x)\\) lớn nhất khi \\(x=%s\\): \\(S=%s\\).' % (L, num(F(L, 4)), num(S)), 'TH')

    def iii4(r):  # TH: giá bán tối ưu
        a, b = r.randrange(100, 400, 20), r.randint(1, 8)
        p0 = F(a, 2 * b)
        if p0.denominator > 4:
            return iii4(r)
        return short('Số sản phẩm bán được khi đặt giá \\(p\\) (nghìn đồng) là \\(q=%d-%dp\\). Giá bán bao nhiêu nghìn đồng để doanh thu lớn nhất?' % (a, b), float(p0),
                     '\\(R=p(%d-%dp)\\) lớn nhất khi \\(p=%s\\).' % (a, b, num(p0)), 'TH')

    def iii5(r):  # VD: hộp chữ nhật đáy vuông có thể tích cho trước, diện tích vật liệu nhỏ nhất (không nắp)
        x = r.randrange(2, 21, 2)                # S = x^2 + 4V/x, S' = 0 ⇔ x^3 = 2V
        Vv = F(x ** 3, 2)
        S = x * x + 4 * Vv / x
        return short('Một chiếc hộp không nắp đáy là hình vuông, thể tích \\(%s\\) dm\\(^3\\). Diện tích vật liệu (đáy và bốn mặt bên) nhỏ nhất là bao nhiêu dm\\(^2\\)?' % num(Vv), S,
                     "Cạnh đáy \\(x\\), cao \\(h=\\dfrac{%s}{x^2}\\): \\(S=x^2+\\dfrac{%s}{x}\\), \\(S'=0\\Leftrightarrow x=%d\\); \\(S_{\\min}=%s\\)." % (num(Vv), num(4 * Vv), x, num(S)), 'VD')

    def iii6(r):  # VD: thời điểm tốc độ tăng dân số lớn nhất / thuốc nồng độ cao nhất
        a = r.randint(2, 12); t0 = r.randint(1, 6); b = t0 * t0
        # C(t) = a t /(t^2 + b) → max tại t = sqrt(b)
        Cm = F(a * t0, t0 * t0 + b)
        return short('Nồng độ thuốc trong máu sau \\(t\\) giờ là \\(C(t)=\\dfrac{%dt}{t^2+%d}\\) (mg/l). Nồng độ thuốc cao nhất là bao nhiêu mg/l (làm tròn đến hàng phần trăm)?' % (a, b), float(Cm),
                     "\\(C'(t)=\\dfrac{%d(%d-t^2)}{(t^2+%d)^2}=0\\Leftrightarrow t=%d\\); \\(C_{\\max}=%s\\)." % (a, b, b, t0, num(Cm)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
