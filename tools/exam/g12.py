# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12 (KNTT), học kì I. Mỗi bài: danh sách 22 hàm sinh theo core.PLAN.
Dạng câu bám đề cương ôn tập theo chương HK1 (các dạng thường gặp), số liệu tự sinh – không chép đề gốc."""
from fractions import Fraction as F
from core import num, poly, peval, deriv, iv, m, sign_table, var_table, mcq, tf, short, pick, nz, ans_text

LESSONS = {}


def lesson(lid):
    def deco(fn):
        LESSONS[lid] = fn()
        return fn
    return deco


# ---------- công cụ riêng cho hàm bậc ba ----------
def cubic(rng, a=None, lo=-4, hi=4):
    """f'(x) = 3a(x-p)(x-q), p<q nguyên, hệ số nguyên. Trả về (hệ số, p, q, a)."""
    while True:
        a = a or pick(rng, [1, 1, 1, -1, -1, 2, -2])
        p, q = sorted(rng.sample(range(lo, hi + 1), 2))
        if (3 * a * (p + q)) % 2:
            continue
        d = rng.randint(-5, 5)
        c = [a, F(-3 * a * (p + q), 2), 3 * a * p * q, d]
        return c, p, q, a


def cd_ct(c, p, q, a):
    """(x cực đại, x cực tiểu)"""
    return (p, q) if a > 0 else (q, p)


def fname_f(c):
    return 'f(x)=' + poly(c)


def tab_from(rng, k=None):
    """Bảng biến thiên trừu tượng: các mốc nguyên tăng dần, dấu xen kẽ."""
    k = k or pick(rng, [2, 3])
    xs = sorted(rng.sample(range(-4, 5), k))
    s0 = pick(rng, ['+', '-'])
    signs = [s0]
    for _ in xs:
        signs.append('-' if signs[-1] == '+' else '+')
    # giá trị tại mốc: cực đại > cực tiểu kế bên
    vals, v = [], rng.randint(-3, 3)
    for i, x in enumerate(xs):
        if signs[i] == '+':      # đi lên tới mốc → cực đại
            v = v + rng.randint(2, 5) if i else rng.randint(1, 5)
        else:
            v = v - rng.randint(2, 5) if i else rng.randint(-5, -1)
        vals.append(v)
    ends = ('-inf' if signs[0] == '+' else 'inf', 'inf' if signs[-1] == '+' else '-inf')
    return xs, signs, vals, ends


def intervals(xs, signs, sg):
    pts = ['-inf'] + list(xs) + ['inf']
    return [(pts[i], pts[i + 1]) for i, s in enumerate(signs) if s == sg]


# =====================================================================
# Bài 1. Tính đơn điệu và cực trị của hàm số
# =====================================================================
@lesson('g12-mono-01')
def _b1():
    def i1(r):     # NB: đọc khoảng đồng biến từ bảng xét dấu
        xs, signs, vals, ends = tab_from(r)
        up, dn = intervals(xs, signs, '+'), intervals(xs, signs, '-')
        c = pick(r, up)
        wrong = [iv(*x) for x in dn] + [iv(xs[0], xs[-1]), iv('-inf', xs[-1]), iv(xs[0], 'inf')]
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) có bảng xét dấu đạo hàm như sau:' + sign_table(xs, signs) +
                   'Hàm số đã cho đồng biến trên khoảng nào dưới đây?', m(iv(*c)), [m(w) for w in wrong],
                   "Hàm số đồng biến trên khoảng mà \\(f'(x)>0\\), tức là " + m(iv(*c)) + '.', 'NB')

    def i2(r):     # NB: nghịch biến từ bảng biến thiên
        xs, signs, vals, ends = tab_from(r)
        up, dn = intervals(xs, signs, '+'), intervals(xs, signs, '-')
        c = pick(r, dn)
        wrong = [iv(*x) for x in up] + [iv(min(vals), max(vals)), iv(xs[0], xs[-1]), iv('-inf', 'inf')]
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:' + var_table(xs, signs, vals, ends=ends) +
                   'Hàm số đã cho nghịch biến trên khoảng nào dưới đây?', m(iv(*c)), [m(w) for w in wrong],
                   'Trên ' + m(iv(*c)) + ' mũi tên đi xuống nên hàm số nghịch biến.', 'NB')

    def i3(r):     # NB: điểm cực đại từ BBT
        xs, signs, vals, ends = tab_from(r)
        cds = [x for i, x in enumerate(xs) if signs[i] == '+']
        if not cds:
            return i3(r)
        x0 = cds[0]
        v0 = vals[xs.index(x0)]
        cts = [x for x in xs if x not in cds]
        wrong = ['\\(x=%s\\)' % num(t) for t in cts + [v0] + [x0 + 1, x0 - 1]]
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:' + var_table(xs, signs, vals, ends=ends) +
                   'Hàm số đã cho đạt cực đại tại điểm', '\\(x=%s\\)' % num(x0), wrong,
                   "\\(f'(x)\\) đổi dấu từ \\(+\\) sang \\(-\\) khi qua \\(x=%s\\) nên hàm số đạt cực đại tại \\(x=%s\\)." % (num(x0), num(x0)), 'NB')

    def i4(r):     # NB: giá trị cực tiểu
        xs, signs, vals, ends = tab_from(r)
        cts = [(x, vals[i]) for i, x in enumerate(xs) if signs[i] == '-']
        if not cts:
            return i4(r)
        x0, v0 = cts[0]
        others = [v for i, v in enumerate(vals) if xs[i] != x0]
        wrong = [m(num(t)) for t in others + [x0, -v0, v0 + 1]]
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:' + var_table(xs, signs, vals, ends=ends) +
                   'Giá trị cực tiểu của hàm số đã cho bằng', m(num(v0)), wrong,
                   'Hàm số đạt cực tiểu tại \\(x=%s\\), giá trị cực tiểu là \\(%s\\).' % (num(x0), num(v0)), 'NB')

    def i5(r):     # NB: số điểm cực trị từ bảng xét dấu (có mốc không đổi dấu)
        k = pick(r, [3, 4])
        xs = sorted(r.sample(range(-4, 5), k))
        signs = [pick(r, ['+', '-'])]
        for _ in xs:
            signs.append(pick(r, ['+', '-']))
        n = sum(1 for i in range(len(xs)) if signs[i] != signs[i + 1])
        wrong = [m(str(t)) for t in [k, n + 1, abs(n - 1) if n != 1 else 3, k + 1, 0]]
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) liên tục trên \\(\\mathbb{R}\\) và có bảng xét dấu đạo hàm như sau:' + sign_table(xs, signs) +
                   'Số điểm cực trị của hàm số đã cho là', m(str(n)), wrong,
                   "Chỉ tính các điểm mà \\(f'(x)\\) đổi dấu khi đi qua: có \\(%d\\) điểm." % n, 'NB')

    def i6(r):     # NB: đạo hàm của hàm bậc ba
        c, p, q, a = cubic(r)
        d = deriv(c)
        w = [[d[0], c[1], d[2]], [c[0], c[1], c[2]], [d[0], -d[1], d[2]], [d[0], d[1], d[2] + c[3]], [d[0], d[1], -d[2]]]
        return mcq(r, 'Đạo hàm của hàm số \\(%s\\) là' % fname_f(c), "\\(f'(x)=%s\\)" % poly(d),
                   ["\\(f'(x)=%s\\)" % poly(t) for t in w], "\\(f'(x)=%s\\)." % poly(d), 'NB')

    def i7(r):     # NB: hàm số nào đồng biến trên R
        a, k = r.randint(1, 3), r.randint(1, 6)
        good = poly([a, 0, k, r.randint(-3, 3)])
        bad = [poly([-a, 0, r.randint(1, 4), 1]), poly([1, -r.randint(2, 5), 0]),
               '\\dfrac{x+%d}{x-%d}' % (r.randint(1, 4), r.randint(1, 4)), poly([1, 0, -r.randint(2, 6), 1])]
        return mcq(r, 'Hàm số nào dưới đây đồng biến trên \\(\\mathbb{R}\\)?', '\\(y=%s\\)' % good, ['\\(y=%s\\)' % t for t in bad],
                   "\\(y=%s\\) có \\(y'=%s>0\\) với mọi \\(x\\) nên đồng biến trên \\(\\mathbb{R}\\)." % (good, poly([3 * a, 0, k])), 'NB')

    def i8(r):     # NB: hàm phân thức bậc nhất / bậc nhất
        a, b, c, d = nz(r, -4, 4), r.randint(-5, 5), 1, nz(r, -4, 4)
        det = a * d - b * c
        if det == 0:
            return i8(r)
        f = '\\dfrac{%s}{%s}' % (poly([a, b]), poly([c, d]))
        x0 = -d
        good = 'Hàm số %s biến trên mỗi khoảng %s và %s.' % ('đồng' if det > 0 else 'nghịch', m(iv('-inf', x0)), m(iv(x0, 'inf')))
        wrong = ['Hàm số %s biến trên mỗi khoảng %s và %s.' % ('nghịch' if det > 0 else 'đồng', m(iv('-inf', x0)), m(iv(x0, 'inf'))),
                 'Hàm số %s biến trên \\(\\mathbb{R}\\).' % ('đồng' if det > 0 else 'nghịch'),
                 'Hàm số %s biến trên mỗi khoảng %s và %s.' % ('đồng' if det > 0 else 'nghịch', m(iv('-inf', -x0)), m(iv(-x0, 'inf')))]
        return mcq(r, 'Khẳng định nào sau đây đúng về hàm số \\(y=%s\\)?' % f, good, wrong,
                   "\\(y'=\\dfrac{%d}{(%s)^2}\\) %s 0 với mọi \\(x\\neq %d\\)." % (det, poly([c, d]), '>' if det > 0 else '<', x0), 'NB')

    def i9(r):     # TH: khoảng nghịch biến của hàm bậc ba
        c, p, q, a = cubic(r)
        good = iv(p, q) if a > 0 else iv('-inf', p)
        wrong = [iv('-inf', p) if a > 0 else iv(p, q), iv(q, 'inf') if a > 0 else iv(p, q), iv(-q, -p), iv(p - 1, q + 1)]
        return mcq(r, 'Hàm số \\(y=%s\\) nghịch biến trên khoảng nào dưới đây?' % poly(c), m(good), [m(w) for w in wrong],
                   "\\(y'=%s=%s(x%s)(x%s)\\); \\(y'<0\\) trên %s." % (poly(deriv(c)), num(3 * a), num_sgn(-p), num_sgn(-q), 'khoảng ' + m(iv(p, q)) if a > 0 else 'các khoảng ' + m(iv('-inf', p)) + ' và ' + m(iv(q, 'inf'))), 'TH')

    def i10(r):    # TH: điểm cực đại của hàm bậc ba
        c, p, q, a = cubic(r)
        xcd, xct = cd_ct(c, p, q, a)
        wrong = ['\\(x=%s\\)' % num(t) for t in [xct, -xcd, peval(c, xcd), xcd + xct]]
        return mcq(r, 'Hàm số \\(y=%s\\) đạt cực đại tại điểm' % poly(c), '\\(x=%s\\)' % num(xcd), wrong,
                   "\\(y'=%s\\) có hai nghiệm \\(x=%s,\\ x=%s\\); lập bảng biến thiên: cực đại tại \\(x=%s\\)." % (poly(deriv(c)), num(p), num(q), num(xcd)), 'TH')

    def i11(r):    # TH: giá trị cực đại
        c, p, q, a = cubic(r)
        xcd, xct = cd_ct(c, p, q, a)
        ycd, yct = peval(c, xcd), peval(c, xct)
        wrong = [m(num(t)) for t in [yct, xcd, ycd + 1, -ycd]]
        return mcq(r, 'Giá trị cực đại của hàm số \\(y=%s\\) bằng' % poly(c), m(num(ycd)), wrong,
                   'Hàm số đạt cực đại tại \\(x=%s\\), \\(y_{CĐ}=y(%s)=%s\\).' % (num(xcd), num(xcd), num(ycd)), 'TH')

    def i12(r):    # TH: vận tốc tức thời
        a = r.randint(1, 2)
        b, cc = r.randint(3, 9), r.randint(2, 15)
        t0 = r.randint(1, 5)
        c = [a, -b, cc, r.randint(0, 9)]
        v = peval(deriv(c), t0)
        if v <= 0:
            return i12(r)
        wrong = [m(num(t)) for t in [peval(c, t0), v + a * t0, abs(v - 2 * a), v + 1]]
        return mcq(r, 'Một chất điểm chuyển động thẳng có toạ độ \\(x(t)=%s\\) (mét), \\(t\\) tính bằng giây. Vận tốc của chất điểm tại thời điểm \\(t=%d\\) giây là (m/s)' % (poly(c, 't'), t0),
                   m(num(v)), wrong, "\\(v(t)=x'(t)=%s\\), \\(v(%d)=%s\\)." % (poly(deriv(c), 't'), t0, num(v)), 'TH')

    def ii1(r):    # TF: hàm bậc ba cụ thể
        c, p, q, a = cubic(r)
        d = deriv(c)
        xcd, xct = cd_ct(c, p, q, a)
        ycd, yct = peval(c, xcd), peval(c, xct)
        s_a_true = r.random() < .6
        fa = d if s_a_true else [d[0], -d[1], d[2]]
        s_b_true = r.random() < .5
        rb = (p, q) if s_b_true else (p, q + 1)
        s_c_true = r.random() < .5
        cint = iv(p, q) if s_c_true else iv('-inf', p) if a < 0 else iv(q, 'inf')
        # c) "nghịch biến trên ..." đúng nếu khoảng là khoảng nghịch biến
        dec = [iv(p, q)] if a > 0 else [iv('-inf', p), iv(q, 'inf')]
        ok_c = cint in dec
        tot = ycd + yct
        s_d_true = r.random() < .5
        dv = tot if s_d_true else tot + pick(r, [1, -1, 2])
        return tf('Cho hàm số \\(%s\\).' % fname_f(c), [
            ("\\(f'(x)=%s\\)." % poly(fa), s_a_true, 'NB'),
            ("Phương trình \\(f'(x)=0\\) có hai nghiệm \\(x=%s\\) và \\(x=%s\\)." % (num(rb[0]), num(rb[1])), s_b_true, 'NB'),
            ('Hàm số nghịch biến trên khoảng %s.' % m(cint), ok_c, 'TH'),
            ('Tổng giá trị cực đại và giá trị cực tiểu của hàm số bằng \\(%s\\).' % num(dv), s_d_true, 'VD')],
            "\\(f'(x)=%s\\) có nghiệm \\(x=%s;\\ x=%s\\). \\(y_{CĐ}=%s,\\ y_{CT}=%s\\), tổng bằng \\(%s\\)." % (poly(d), num(p), num(q), num(ycd), num(yct), num(tot)))

    def ii2(r):    # TF: bảng biến thiên, số nghiệm f(x)=m
        while True:
            xs, signs, vals, ends = tab_from(r, 2)
            if ends in (('-inf', 'inf'), ('inf', '-inf')):
                break
        up = intervals(xs, signs, '+')
        ok_a = r.random() < .5
        A = up[0] if ok_a else intervals(xs, signs, '-')[0]
        cdx = xs[0] if signs[0] == '+' else xs[1]
        ctx = xs[1] if signs[0] == '+' else xs[0]
        ycd, yct = vals[xs.index(cdx)], vals[xs.index(ctx)]
        ok_b = r.random() < .5
        B = cdx if ok_b else ctx
        ok_c = r.random() < .5
        C = yct if ok_c else ycd
        cnt = len([k for k in range(yct + 1, ycd)])
        ok_d = r.random() < .5
        D = cnt if ok_d else cnt + pick(r, [1, 2])
        return tf('Cho hàm số \\(y=f(x)\\) có bảng biến thiên như sau:' + var_table(xs, signs, vals, ends=ends), [
            ('Hàm số đồng biến trên khoảng %s.' % m(iv(*A)), ok_a, 'NB'),
            ('Hàm số đạt cực đại tại \\(x=%s\\).' % num(B), ok_b, 'NB'),
            ('Giá trị cực tiểu của hàm số bằng \\(%s\\).' % num(C), ok_c, 'TH'),
            ('Có đúng \\(%d\\) giá trị nguyên của \\(m\\) để phương trình \\(f(x)=m\\) có ba nghiệm phân biệt.' % D, ok_d, 'VD')],
            'Cực đại tại \\(x=%s\\) (\\(y_{CĐ}=%s\\)), cực tiểu tại \\(x=%s\\) (\\(y_{CT}=%s\\)). Phương trình có ba nghiệm khi \\(%s<m<%s\\): có \\(%d\\) số nguyên.' % (num(cdx), num(ycd), num(ctx), num(yct), num(yct), num(ycd), cnt))

    def ii3(r):    # TF: chuyển động
        while True:
            p, q = sorted(r.sample(range(1, 7), 2))
            if (p + q) % 2 == 0:
                break
        c = [1, F(-3 * (p + q), 2), 3 * p * q, r.randint(0, 6)]   # s'(t)=3(t-p)(t-q)
        v = deriv(c)
        t0 = r.randint(0, 6)
        ok_a = r.random() < .5
        va = v if ok_a else [v[0], v[1], v[2] + 3]
        ok_b = r.random() < .5
        vb = peval(v, t0) if ok_b else peval(v, t0) + pick(r, [3, -3, 6])
        ok_c = r.random() < .5
        tc = p if ok_c else F(p + q, 2)
        if tc != p and tc == q:
            tc = q + 1
        T = q + r.randint(1, 3)
        vmax = max(peval(v, 0), peval(v, T))
        ok_d = r.random() < .5
        vd = vmax if ok_d else vmax + pick(r, [3, 6, -3])
        return tf('Một chất điểm chuyển động thẳng với phương trình \\(s(t)=%s\\) (mét), \\(t\\ge 0\\) tính bằng giây.' % poly(c, 't'), [
            ('Vận tốc của chất điểm là \\(v(t)=%s\\) (m/s).' % poly(va, 't'), ok_a, 'NB'),
            ('Tại thời điểm \\(t=%d\\) giây, vận tốc của chất điểm bằng \\(%s\\) m/s.' % (t0, num(vb)), ok_b, 'NB'),
            ('Chất điểm đổi chiều chuyển động lần đầu tiên tại thời điểm \\(t=%s\\) giây.' % num(tc), ok_c, 'TH'),
            ('Trong khoảng thời gian \\([0;%d]\\), vận tốc lớn nhất của chất điểm bằng \\(%s\\) m/s.' % (T, num(vd)), ok_d, 'VD')],
            "\\(v(t)=s'(t)=%s=3(t-%d)(t-%d)\\) đổi dấu lần đầu tại \\(t=%d\\). \\(v\\) là parabol có đỉnh \\(t=%s\\) (cực tiểu) nên trên \\([0;%d]\\) giá trị lớn nhất là \\(\\max\\{v(0);v(%d)\\}=%s\\)." % (poly(v, 't'), p, q, p, num(F(p + q, 2)), T, T, num(vmax)))

    def ii4(r):    # TF: hàm phân thức bậc nhất trên bậc nhất
        a, b, k = nz(r, -3, 3), r.randint(-6, 6), r.randint(1, 5)
        det = a * k - b
        if det == 0:
            return ii4(r)
        f = '\\dfrac{%s}{x+%d}' % (poly([a, b]), k)
        ok_a = r.random() < .5
        A = -k if ok_a else k
        ok_b = r.random() < .5
        B = det if ok_b else -det
        ok_c = r.random() < .5
        mono = 'đồng' if (det > 0) == ok_c else 'nghịch'
        # d) số giá trị nguyên của m ∈ [-10;10] để y=(x+m)/(x+k) đồng biến trên từng khoảng: k-m>0 → m<k
        cnt = len([mm for mm in range(-10, 11) if k - mm > 0])
        ok_d = r.random() < .5
        D = cnt if ok_d else cnt + pick(r, [1, -1])
        return tf('Cho hàm số \\(y=%s\\).' % f, [
            ('Tập xác định của hàm số là \\(\\mathbb{R}\\setminus\\{%d\\}\\).' % A, ok_a, 'NB'),
            ("\\(y'=\\dfrac{%d}{(x+%d)^2}\\)." % (B, k), ok_b, 'NB'),
            ('Hàm số %s biến trên mỗi khoảng xác định.' % mono, ok_c, 'TH'),
            ('Có đúng \\(%d\\) giá trị nguyên của \\(m\\in[-10;10]\\) để hàm số \\(y=\\dfrac{x+m}{x+%d}\\) đồng biến trên từng khoảng xác định.' % (D, k), ok_d, 'VD')],
            "\\(y'=\\dfrac{%d}{(x+%d)^2}\\) nên hàm số %s biến trên mỗi khoảng xác định. Với \\(y=\\dfrac{x+m}{x+%d}\\): \\(y'=\\dfrac{%d-m}{(x+%d)^2}>0\\Leftrightarrow m<%d\\), có \\(%d\\) giá trị nguyên." % (det, k, 'đồng' if det > 0 else 'nghịch', k, k, k, k, cnt))

    def iii1(r):   # TH: số điểm cực trị từ f'(x) dạng tích
        rts = r.sample(range(-5, 6), 3)
        e = [pick(r, [1, 2, 3]) for _ in rts]
        fac = ''.join(('x' if t == 0 and k == 1 else '(x%s)%s' % (num_sgn(-t) if t else '', '' if k == 1 else '^{%d}' % k)) if t else ('x' if k == 1 else 'x^{%d}' % k) for t, k in zip(rts, e))
        n = sum(1 for k in e if k % 2)
        return short("Cho hàm số \\(f(x)\\) có đạo hàm \\(f'(x)=%s\\) với mọi \\(x\\in\\mathbb{R}\\). Hàm số \\(f(x)\\) có bao nhiêu điểm cực trị?" % fac,
                     n, "\\(f'(x)\\) chỉ đổi dấu tại nghiệm bội lẻ, nên có \\(%d\\) điểm cực trị." % n, 'TH')

    def iii2(r):   # TH: y_CĐ - y_CT
        c, p, q, a = cubic(r)
        xcd, xct = cd_ct(c, p, q, a)
        val = peval(c, xcd) - peval(c, xct)
        return short('Cho hàm số \\(y=%s\\). Gọi \\(y_{CĐ}, y_{CT}\\) lần lượt là giá trị cực đại và giá trị cực tiểu của hàm số. Tính \\(y_{CĐ}-y_{CT}\\).' % poly(c),
                     val, '\\(y_{CĐ}=y(%s)=%s,\\ y_{CT}=y(%s)=%s\\), hiệu bằng \\(%s\\).' % (num(xcd), num(peval(c, xcd)), num(xct), num(peval(c, xct)), num(val)), 'TH')

    def iii3(r):   # TH: a + 2b từ bảng xét dấu (có nghiệm kép)
        xs = sorted(r.sample(range(-5, 6), 4))
        a_, b_ = xs[1], xs[2]
        # đồng biến (-inf;a), nghịch (a;b), đồng (b;+inf); thêm mốc kép không đổi dấu
        signs = ['+', '+', '-', '+', '+'] if r.random() < .5 else ['+', '-', '-', '+', '+']
        # tính lại a, b theo dấu
        pts = xs
        ch = [pts[i] for i in range(4) if signs[i] != signs[i + 1]]
        a_, b_ = ch[0], ch[1]
        return short("Cho hàm số \\(y=f(x)\\) có bảng xét dấu đạo hàm như sau:" + sign_table(xs, signs) +
                     'Biết hàm số đồng biến trên khoảng \\((-\\infty;a)\\), nghịch biến trên khoảng \\((a;b)\\) và đồng biến trên khoảng \\((b;+\\infty)\\). Tính \\(a+2b\\).',
                     a_ + 2 * b_, '\\(a=%d,\\ b=%d\\) nên \\(a+2b=%d\\).' % (a_, b_, a_ + 2 * b_), 'TH')

    def iii4(r):   # TH: thời gian thể tích giảm
        while True:
            p, q = sorted(r.sample(range(1, 10), 2))
            if (p + q) % 2 == 0:
                break
        T = q + r.randint(1, 3)
        c = [1, F(-3 * (p + q), 2), 3 * p * q, 200]
        return short('Thể tích nước trong một bể (lít) sau \\(t\\) phút kể từ lúc bắt đầu theo dõi là \\(V(t)=%s\\) với \\(0\\le t\\le %d\\). Trong \\(%d\\) phút đó, tổng thời gian (phút) mà thể tích nước trong bể giảm là bao nhiêu?' % (poly(c, 't'), T, T),
                     q - p, "\\(V'(t)=3(t-%d)(t-%d)<0\\Leftrightarrow %d<t<%d\\): giảm trong \\(%d\\) phút." % (p, q, p, q, q - p), 'TH')

    def iii5(r):   # VD: số m nguyên để bậc ba đồng biến trên R
        a = pick(r, [1, 1, 2])
        b = pick(r, [-3, 3, -6, 6]) * a // a
        # y = a x^3 + b x^2 + m x + 1 ; y' = 3a x^2 + 2b x + m ≥ 0 ⇔ Δ' = b^2 - 3a m ≤ 0 ⇔ m ≥ b^2/(3a)
        lo = F(b * b, 3 * a)
        N = pick(r, [10, 15, 20])
        cnt = len([mm for mm in range(-N, N + 1) if mm >= lo])
        return short('Có bao nhiêu giá trị nguyên của tham số \\(m\\) thuộc đoạn \\([-%d;%d]\\) để hàm số \\(y=%s+mx+1\\) đồng biến trên \\(\\mathbb{R}\\)?' % (N, N, poly([a, b, 0, 0]).replace('+0', '')),
                     cnt, "\\(y'=%s+m\\ge 0,\\ \\forall x\\Leftrightarrow \\Delta'=%d-%dm\\le 0\\Leftrightarrow m\\ge %s\\); có \\(%d\\) giá trị nguyên." % (poly([3 * a, 2 * b, 0]), b * b, 3 * a, num(lo), cnt), 'VD')

    def iii6(r):   # VD: y=(x+a)/(x+m) đồng biến trên (-inf; -k)
        a, k = r.randint(-3, 4), r.randint(2, 9)
        # y' = (m-a)/(x+m)^2 > 0 ⇔ m > a ; -m ∉ (-inf;-k) ⇔ -m ≥ -k ⇔ m ≤ k
        cnt = len([mm for mm in range(a + 1, k + 1)])
        if cnt <= 0:
            return iii6(r)
        return short('Có bao nhiêu giá trị nguyên của tham số \\(m\\) để hàm số \\(y=\\dfrac{x%s}{x+m}\\) đồng biến trên khoảng \\((-\\infty;-%d)\\)?' % (num_sgn(a) if a else '', k),
                     cnt, "\\(y'=\\dfrac{m%s}{(x+m)^2}\\). Cần \\(m%s>0\\) và \\(-m\\notin(-\\infty;-%d)\\Leftrightarrow m\\le %d\\). Vậy \\(%d<m\\le %d\\): có \\(%d\\) giá trị." % (num_sgn(-a) if a else '', num_sgn(-a) if a else '', k, k, a, k, cnt), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def num_sgn(t):
    """+3 / -3 để ghép (x-3)"""
    t = F(t)
    return ('+' if t >= 0 else '-') + num(abs(t))
