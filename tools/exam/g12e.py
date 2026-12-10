# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12 HK2, Chương IV: Nguyên hàm – Tích phân (Bài 11–13).
Dạng câu hỏi tham khảo cấu trúc bộ đề ôn tập theo bài (GV Ngô Đức Tài); số liệu, cách hỏi do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, poly, peval, deriv, m, mcq, tf, short, pick, nz, fit4
from g12 import lesson

TF = lambda r: r.random() < .5


def mnum(r, correct, wrong, q, sol, lv):
    return mcq(r, q, m(num(correct)), [m(num(w)) for w in wrong], sol, lv)


def integ(c):
    """nguyên hàm của đa thức (hệ số bậc cao → thấp), hằng số 0"""
    n = len(c) - 1
    return [F(a) / (n - i + 1) for i, a in enumerate(c)] + [F(0)]


def pint(c, a, b):
    P = integ(c)
    return peval(P, b) - peval(P, a)


def D(x, nd=2):
    from decimal import Decimal, ROUND_HALF_UP
    d = (Decimal(x.numerator) / Decimal(x.denominator)) if isinstance(x, F) else Decimal(repr(float(x)))
    t = format(d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP), 'f')
    if '.' in t:
        t = t.rstrip('0').rstrip('.')
    return ('0' if t in ('-0', '') else t).replace('.', '{,}')


def sh(q, val, sol, lv):
    a, w = fit4(val)
    return short(q + (' (làm tròn kết quả đến %s)' % w if w else '') + '.', a, sol, lv)


# ------------------ các "số hạng" hàm số sơ cấp ------------------
# Mỗi số hạng: (loại, hệ số, tham số). Hàm hiển thị trả về (hệ số, thân) để ghép thành tổng.
def body_pow(n):
    n = F(n)
    if n == 0:
        return ''
    if n == 1:
        return 'x'
    if n == F(1, 2):
        return r'\sqrt{x}'
    if n == F(3, 2):
        return r'x\sqrt{x}'
    if n < 0 and n.denominator == 1:
        return r'\dfrac{1}{x^{%d}}' % (-n.numerator) if n != -1 else r'\dfrac{1}{x}'
    return 'x^{%s}' % num(n)


def term_f(t):
    k, kind, p = t
    return {'pow': lambda: (k, body_pow(p)), 'inv': lambda: (k, r'\dfrac{1}{x}'), 'exp': lambda: (k, 'e^{x}'),
            'ax': lambda: (k, '%d^{x}' % p), 'sin': lambda: (k, r'\sin x'), 'cos': lambda: (k, r'\cos x'),
            'sec2': lambda: (k, r'\dfrac{1}{\cos^2 x}'), 'csc2': lambda: (k, r'\dfrac{1}{\sin^2 x}')}[kind]()


def term_F(t):
    k, kind, p = t
    if kind == 'pow':
        return (F(k) / (F(p) + 1), body_pow(F(p) + 1))
    p = p if kind == 'ax' else 2
    return {'inv': (k, r'\ln|x|'), 'exp': (k, 'e^{x}'), 'ax': (k, r'\dfrac{%d^{x}}{\ln %d}' % (p, p)),
            'sin': (-k, r'\cos x'), 'cos': (k, r'\sin x'), 'sec2': (k, r'\tan x'), 'csc2': (-k, r'\cot x')}[kind]


def term_bad(t, which):
    """các nguyên hàm SAI hay gặp"""
    k, kind, p = t
    if kind == 'pow':
        p = F(p)
        return [(k * p, body_pow(p - 1)), (k, body_pow(p + 1)), (F(k) / p if p else F(k) * 2, body_pow(p + 1)) if p != -1 else (k, r'\ln x')][which % 3]
    p = p if kind == 'ax' else 2
    return {'inv': [(-k, r'\dfrac{1}{x^{2}}'), (k, r'\ln x^{2}'), (k, 'x')],
            'exp': [(k, 'xe^{x}'), (-k, 'e^{x}'), (k, r'\dfrac{e^{x+1}}{x+1}')],
            'ax': [(k, r'%d^{x}\ln %d' % (p, p)), (k, r'\dfrac{%d^{x+1}}{x+1}' % p), (k, '%d^{x}' % p)],
            'sin': [(k, r'\cos x'), (-k, r'\sin x'), (k, r'\sin x')],
            'cos': [(-k, r'\sin x'), (k, r'\cos x'), (-k, r'\cos x')],
            'sec2': [(-k, r'\tan x'), (k, r'\cot x'), (-k, r'\cot x')],
            'csc2': [(k, r'\cot x'), (-k, r'\tan x'), (k, r'\tan x')]}[kind][which % 3]


def join(parts, C=True):
    merged = {}
    for k, b in parts:                      # gộp số hạng đồng dạng
        merged[b] = merged.get(b, 0) + F(k)
    parts = list(merged.items())
    parts = [(k, b) for b, k in parts]
    s = ''
    for k, b in parts:
        k = F(k)
        if k == 0:
            continue
        sg = '-' if k < 0 else '+'
        A = abs(k)
        if b == '':
            t = num(A)
        elif b.startswith(r'\dfrac{1}{') and A != 1:
            t = r'\dfrac{%d}{%s' % (A.numerator, '' if A.denominator == 1 else A.denominator) + b[len(r'\dfrac{1}{'):]
        elif A == 1:
            t = b
        elif b[0].isdigit() or b.startswith(r'\dfrac'):
            t = num(A) + r'\cdot ' + b
        else:
            t = num(A) + b
        s += (sg if s or sg == '-' else '') + t
    s = s or '0'
    return s + ('+C' if C else '')


KINDS = ['pow', 'inv', 'exp', 'ax', 'sin', 'cos', 'sec2', 'csc2']


def rterm(r, kind=None, kmax=6):
    kind = kind or pick(r, KINDS)
    k = nz(r, -kmax, kmax)
    p = {'pow': pick(r, [2, 3, 4, 5, 6, -2, -3, F(1, 2)]), 'ax': pick(r, [2, 3, 5, 7, 10])}.get(kind)
    return (k, kind, p)


def prim_mcq(r, terms, q, lv, sol_extra=''):
    good = join([term_F(t) for t in terms])
    wrong = []
    for w in range(3):
        j = w % len(terms)
        parts = [term_bad(t, w) if i == j else term_F(t) for i, t in enumerate(terms)]
        wrong.append(join(parts))
    wrong.append(join([term_f(t) for t in terms]))
    return mcq(r, q, r'\(%s\)' % good, [r'\(%s\)' % w for w in wrong],
               r'Dùng bảng nguyên hàm từng số hạng: \(\displaystyle\int f(x)\,dx=%s\).%s' % (good, sol_extra), lv)


# =====================================================================
# Bài 11. Nguyên hàm
# =====================================================================
@lesson('g12-int-01')
def _b11():
    def i1(r):
        t = rterm(r, 'pow')
        return prim_mcq(r, [t], r'Họ nguyên hàm của hàm số \(f(x)=%s\) là' % join([term_f(t)], False), 'NB')

    def i2(r):
        a, b = nz(r, -9, 9), nz(r, -9, 9)
        t = [(a, 'pow', 1), (b, 'pow', 0)]
        return prim_mcq(r, t, r'Họ nguyên hàm của hàm số \(f(x)=%s\) là' % poly([a, b]), 'NB')

    def i3(r):
        t = rterm(r, pick(r, ['exp', 'sin', 'cos', 'sec2', 'csc2', 'inv']))
        return prim_mcq(r, [t], r'Khẳng định nào sau đây đúng? Với \(f(x)=%s\), ta có \(\displaystyle\int f(x)\,dx=\)' % join([term_f(t)], False), 'NB')

    def i4(r):
        c = [nz(r, -4, 4) * 3, r.randint(-5, 5) * 2, r.randint(-6, 6)]
        Fp = integ(c)
        k = r.randint(-9, 9)
        good = poly(Fp[:-1] + [k])
        wrong = [poly(deriv(c)), poly([x * 2 for x in Fp[:-1]] + [k]), poly(c[:1] + c[1:]) if False else poly([F(c[0]), F(c[1]), F(c[2]), k]), poly([Fp[0], -Fp[1], Fp[2], k])]
        return mcq(r, r'Hàm số nào sau đây là một nguyên hàm của hàm số \(f(x)=%s\)?' % poly(c), r'\(F(x)=%s\)' % good, [r'\(F(x)=%s\)' % w for w in wrong],
                   r"\(F'(x)=%s=f(x)\)." % poly(c), 'NB')

    CON = [
        (r'Cho \(F(x)\) là một nguyên hàm của \(f(x)\) trên \(K\). Khẳng định nào sau đây đúng?', r"\(F'(x)=f(x),\ \forall x\in K\)",
         [r"\(f'(x)=F(x),\ \forall x\in K\)", r"\(F(x)=f(x),\ \forall x\in K\)", r"\(f'(x)=F(x)+C,\ \forall x\in K\)"]),
        (r'Với \(k\) là hằng số khác 0, khẳng định nào sau đây đúng?', r'\(\displaystyle\int kf(x)\,dx=k\int f(x)\,dx\)',
         [r'\(\displaystyle\int kf(x)\,dx=\dfrac1k\int f(x)\,dx\)', r'\(\displaystyle\int kf(x)\,dx=k+\int f(x)\,dx\)', r'\(\displaystyle\int kf(x)\,dx=kx\int f(x)\,dx\)']),
        (r'Cho hàm số \(f(x)\) có đạo hàm liên tục trên \(\mathbb R\). Khẳng định nào sau đây đúng?', r"\(\displaystyle\int f'(x)\,dx=f(x)+C\)",
         [r"\(\displaystyle\int f(x)\,dx=f'(x)+C\)", r"\(\displaystyle\int f'(x)\,dx=f(x)\)", r"\(\displaystyle\int f(x)\,dx=f'(x)\)"]),
        (r'Khẳng định nào sau đây đúng?', r'\(\displaystyle\int [f(x)+g(x)]\,dx=\int f(x)\,dx+\int g(x)\,dx\)',
         [r'\(\displaystyle\int f(x)g(x)\,dx=\int f(x)\,dx\cdot\int g(x)\,dx\)', r'\(\displaystyle\int [f(x)-g(x)]\,dx=\int f(x)\,dx+\int g(x)\,dx\)', r'\(\displaystyle\int \dfrac{f(x)}{g(x)}\,dx=\dfrac{\int f(x)\,dx}{\int g(x)\,dx}\)']),
    ]

    def i5(r):
        q, a, w = r.choice(CON)
        return mcq(r, q, a, list(w), 'Theo định nghĩa và tính chất của nguyên hàm.', 'NB')

    def i6(r):
        t = (nz(r, -6, 6), 'pow', pick(r, [-2, -3, F(1, 2), -4]))
        return prim_mcq(r, [t], r'Họ nguyên hàm của hàm số \(f(x)=%s\) (với \(x>0\)) là' % join([term_f(t)], False), 'NB')

    def i7(r):
        t = rterm(r, 'ax')
        return prim_mcq(r, [t], r'Họ nguyên hàm của hàm số \(f(x)=%s\) là' % join([term_f(t)], False), 'NB')

    def i8(r):
        t1, t2 = rterm(r, 'inv'), (nz(r, -5, 5), 'pow', pick(r, [1, 2, 3]))
        return prim_mcq(r, [t2, t1], r'Họ nguyên hàm của hàm số \(f(x)=%s\) trên khoảng \((0;+\infty)\) là' % join([term_f(t2), term_f(t1)], False), 'NB')

    def i9(r):
        a, b, c = nz(r, -4, 4), r.randint(-4, 4), r.randint(-4, 4)
        # f = (x+a)(bx+c) khai triển
        if b == 0:
            b = 2
        f = [b, a * b + c, a * c]
        terms = [(f[0], 'pow', 2), (f[1], 'pow', 1), (f[2], 'pow', 0)]
        terms = [t for t in terms if t[0]]
        return prim_mcq(r, terms, r'Họ nguyên hàm của hàm số \(f(x)=(%s)(%s)\) là' % (poly([1, a]), poly([b, c])), 'TH',
                        r' (Khai triển \(f(x)=%s\).)' % poly(f))

    def i10(r):
        a, b, c = nz(r, -5, 5), r.randint(-6, 6), nz(r, -9, 9)
        terms = [t for t in [(a, 'pow', 1), (b, 'pow', 0), (c, 'inv', None)] if t[0]]
        return prim_mcq(r, terms, r'Họ nguyên hàm của hàm số \(f(x)=\dfrac{%s}{x}\) trên \((0;+\infty)\) là' % poly([a, b, c]), 'TH',
                        r' (Viết \(f(x)=%s\).)' % join([term_f(t) for t in terms], False))

    def i11(r):
        c = [nz(r, -3, 3) * 3, r.randint(-3, 3) * 2, r.randint(-5, 5)]
        x0, y0, x1 = r.randint(-2, 2), r.randint(-9, 9), r.randint(-3, 3)
        if x1 == x0:
            return i11(r)
        P = integ(c)
        C = y0 - peval(P, x0)
        v = peval(P, x1) + C
        return mnum(r, v, [peval(P, x1), v + 2 * C if C else v + 1, peval(c, x1), v - y0 if y0 else v + 3],
                    r'Biết \(F(x)\) là một nguyên hàm của \(f(x)=%s\) và \(F(%d)=%d\). Giá trị \(F(%d)\) bằng' % (poly(c), x0, y0, x1),
                    r'\(F(x)=%s+C\); \(F(%d)=%d\Rightarrow C=%s\); \(F(%d)=%s\).' % (poly(P[:-1] + [0]), x0, y0, num(C), x1, num(v)), 'TH')

    def i12(r):
        k = nz(r, -5, 5); mm = r.randint(1, 6)
        q = pick(r, ['tan', 'sc'])
        if q == 'tan':
            # ∫ (k tan²x + m) dx = k(tan x − x) + m x
            good = join([(k, r'\tan x'), (mm - k, 'x')])
            wrong = [join([(k, r'\tan x'), (mm + k, 'x')]), join([(k, r'\dfrac{\tan^3 x}{3}'), (mm, 'x')]), join([(-k, r'\cot x'), (mm - k, 'x')]), join([(k, r'\tan x'), (mm, 'x')])]
            return mcq(r, r'Họ nguyên hàm của hàm số \(f(x)=%s\tan^2 x+%d\) là' % (('' if k == 1 else '-' if k == -1 else str(k)), mm), r'\(%s\)' % good, [r'\(%s\)' % w for w in wrong],
                       r'\(\tan^2x=\dfrac{1}{\cos^2x}-1\) nên \(f(x)=\dfrac{%d}{\cos^2x}%+d\); nguyên hàm \(%s\).' % (k, mm - k, good), 'TH')
        # (sin x/2 + cos x/2)^2 = 1 + sin x ; nhân hệ số k
        good = join([(k, 'x'), (-k, r'\cos x')])
        wrong = [join([(k, 'x'), (k, r'\cos x')]), join([(k, 'x'), (k, r'\sin x')]), join([(k, r'\cos x')]), join([(2 * k, 'x'), (-k, r'\cos x')])]
        return mcq(r, r'Họ nguyên hàm của hàm số \(f(x)=%s\left(\sin\dfrac x2+\cos\dfrac x2\right)^2\) là' % ('' if k == 1 else '-' if k == -1 else str(k)), r'\(%s\)' % good, [r'\(%s\)' % w for w in wrong],
                   r'\(\left(\sin\dfrac x2+\cos\dfrac x2\right)^2=1+\sin x\); nguyên hàm \(%s\).' % good, 'TH')

    def ii1(r):
        a, b, c = nz(r, -3, 3), r.randint(-6, 6), nz(r, -9, 9)
        x0, y0 = 1, r.randint(-6, 6)
        Cc = y0 - (F(a, 2) + b)              # F(x) = a x²/2 + b x + c ln|x| + C, F(1) = a/2 + b + C
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        F2 = F(a, 2) * 4 + 2 * b + Cc         # phần không chứa ln
        return tf(r'Cho hàm số \(f(x)=\dfrac{%s}{x}\) trên \((0;+\infty)\) và \(F(x)\) là nguyên hàm của \(f(x)\) thoả mãn \(F(1)=%d\).' % (poly([a, b, c]), y0), [
            (r'\(f(x)=%s\).' % join([(a, 'x'), (b, ''), (c if oa else -c, r'\dfrac{1}{x}')], False), oa, 'NB'),
            (r"\(F'(x)=f(x)\) với mọi \(x>0\).", True if ob else True, 'NB'),
            (r'\(F(x)=%s\).' % join([(F(a, 2), 'x^{2}'), (b, 'x'), (c, r'\ln x'), (Cc if oc else Cc + 1, '')], False), oc, 'TH'),
            (r'\(F(2)=%s\).' % join([(F2 if od else F2 + 1, ''), (c, r'\ln 2')], False), od, 'VD')],
            r'\(F(x)=%s+C\), \(F(1)=%s+C=%d\Rightarrow C=%s\); \(F(2)=%s\).' % (join([(F(a, 2), 'x^{2}'), (b, 'x'), (c, r'\ln x')], False), num(F(a, 2) + b), y0, num(Cc), join([(F2, ''), (c, r'\ln 2')], False)))

    def ii2(r):
        k, mm = nz(r, -4, 4), nz(r, -4, 4)
        y0 = r.randint(-5, 5)
        # f = k e^x + 2 m x ; F = k e^x + m x² + C ; F(0) = k + C = y0
        Cc = y0 - k
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Gọi \(F(x)\) là một nguyên hàm của \(f(x)=%s\) trên \(\mathbb R\) thoả mãn \(F(0)=%d\).' % (join([(k, 'e^{x}'), (2 * mm, 'x')], False), y0), [
            (r"\(F'(0)=%d\)." % (k if oa else k + 2 * mm), oa or 2 * mm == 0, 'NB'),
            (r'\(\displaystyle\int f(x)\,dx=%s\).' % join([(k, 'e^{x}'), (mm if ob else 2 * mm, 'x^{2}')]), ob, 'NB'),
            (r'\(F(x)=%s\).' % join([(k, 'e^{x}'), (mm, 'x^{2}'), (Cc if oc else -Cc if Cc else 1, '')], False), oc, 'TH'),
            (r'\(F(1)=%s\).' % join([(k, 'e'), (mm + Cc if od else mm + Cc + k, '')], False), od, 'VD')],
            r'\(F(x)=%s+C\), \(F(0)=%d+C=%d\Rightarrow C=%d\); \(F(1)=%s\).' % (join([(k, 'e^{x}'), (mm, 'x^{2}')], False), k, y0, Cc, join([(k, 'e'), (mm + Cc, '')], False)))

    def ii3(r):
        a = pick(r, [2, 3, 4, 5]); v0 = pick(r, [10, 12, 15, 18, 20, 24])
        T = F(v0, a)
        S = F(v0 * v0, 2 * a)
        t1 = r.randint(1, max(1, int(T) - 1))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Một ô tô đang chạy với vận tốc \(%d\) m/s thì hãm phanh, sau đó chuyển động chậm dần đều với vận tốc \(v(t)=%d-%dt\) (m/s), \(t\) tính bằng giây kể từ lúc hãm phanh. Gọi \(s(t)\) là quãng đường ô tô đi được sau \(t\) giây (\(s(0)=0\)).' % (v0, v0, a), [
            (r'\(s(t)\) là một nguyên hàm của \(v(t)\).', True if oa else True, 'NB'),
            (r'\(s(t)=%s\).' % poly([F(-a, 2) if ob else -a, v0, 0], 't'), ob, 'NB'),
            (r'Quãng đường ô tô đi được trong \(%d\) giây đầu sau khi hãm phanh là \(%s\) m.' % (t1, num(v0 * t1 - F(a, 2) * t1 * t1 if oc else v0 * t1 - a * t1 * t1)), oc, 'TH'),
            (r'Từ lúc hãm phanh đến khi dừng hẳn, ô tô đi được \(%s\) m.' % num(S if od else S * 2), od, 'VD')],
            r'\(s(t)=%s\); xe dừng khi \(v=0\Leftrightarrow t=%s\); \(s(%s)=%s\) m.' % (poly([F(-a, 2), v0, 0], 't'), num(T), num(T), num(S)))

    def ii4(r):
        N0 = pick(r, [500, 800, 1000, 1200]); a, b = pick(r, [2, 4, 6]), pick(r, [10, 20, 30])
        # N'(t) = a t + b ; N(t) = a t²/2 + b t + N0
        T = pick(r, [5, 10])
        NT = F(a, 2) * T * T + b * T + N0
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        T2 = pick(r, [4, 6, 8])
        return tf(r'Số lượng vi khuẩn \(N(t)\) (con) trong một mẫu nuôi cấy sau \(t\) giờ tăng với tốc độ \(N\'(t)=%dt+%d\) (con/giờ). Ban đầu có \(%d\) con.' % (a, b, N0), [
            (r'\(N(t)\) là một nguyên hàm của \(%dt+%d\).' % ((a, b) if oa else (b, a)), oa, 'NB'),
            (r'\(N(0)=%d\).' % (N0 if ob else 0), ob, 'NB'),
            (r'\(N(t)=%s\).' % poly([F(a, 2) if oc else a, b, N0], 't'), oc, 'TH'),
            (r'Sau \(%d\) giờ, số vi khuẩn là \(%s\) con.' % (T, num(NT if od else NT - N0)), od, 'VD')],
            r'\(N(t)=%s\), \(N(%d)=%s\).' % (poly([F(a, 2), b, N0], 't'), T, num(NT)))

    def iii1(r):
        c = [nz(r, -3, 3) * 3, r.randint(-3, 3) * 2, r.randint(-6, 6)]
        y0, x1 = r.randint(-9, 9), pick(r, [2, 3, -1, -2])
        P = integ(c)
        v = peval(P, x1) + y0
        return short(r'Biết \(F(x)\) là nguyên hàm của \(f(x)=%s\) và \(F(0)=%d\). Tính \(F(%d)\).' % (poly(c), y0, x1), v,
                     r'\(F(x)=%s\Rightarrow F(%d)=%s\).' % (poly(P[:-1] + [y0]), x1, num(v)), 'TH')

    def iii2(r):
        a, b, c = nz(r, -5, 5), r.randint(-6, 6), r.randint(-9, 9)
        f = [3 * a, 2 * b, c]
        return short(r'Biết \(\displaystyle\int (%s)\,dx=ax^3+bx^2+cx+C\). Tính \(a+b+c\).' % poly(f), a + b + c,
                     r'\(\displaystyle\int(%s)\,dx=%s+C\Rightarrow a+b+c=%d\).' % (poly(f), poly([a, b, c, 0]), a + b + c), 'TH')

    def iii3(r):
        k, mm = nz(r, -4, 4), nz(r, -5, 5); y0 = r.randint(-5, 5)
        # f = k e^x + m ; F(0)=y0 → F = k e^x + m x + y0 − k ; F(ln 2) = 2k + m ln 2 + y0 − k
        v = k + mm * math.log(2) + y0
        return sh(r'Biết \(F(x)\) là nguyên hàm của \(f(x)=%s\) thoả mãn \(F(0)=%d\). Tính \(F(\ln 2)\)' % (join([(k, 'e^{x}'), (mm, '')], False), y0), v,
                  r'\(F(x)=%s\); \(F(\ln2)=%s\approx %s\).' % (join([(k, 'e^{x}'), (mm, 'x'), (y0 - k, '')], False), join([(k + y0, ''), (mm, r'\ln 2')], False), D(v)), 'TH')

    def iii4(r):
        a, b, c = r.randint(1, 3), r.randint(0, 6), r.randint(1, 10)
        T = r.randint(2, 8)
        # v(t) = 3a t² + 2b t + c ; s(t) = a t³ + b t² + c t
        S = a * T ** 3 + b * T * T + c * T
        if S > 9999:
            return iii4(r)
        return short(r'Một vật chuyển động với vận tốc \(v(t)=%s\) (m/s). Tính quãng đường vật đi được trong \(%d\) giây đầu (mét).' % (poly([3 * a, 2 * b, c], 't'), T), S,
                     r'\(s(t)=%s\) (\(s(0)=0\)); \(s(%d)=%d\).' % (poly([a, b, c, 0], 't'), T, S), 'TH')

    def iii5(r):
        a, b, c = pick(r, [3, 6]), pick(r, [2, 4, 6]), pick(r, [8, 10, 12])
        C0 = pick(r, [200, 300, 500])
        p = pick(r, [150, 200, 250, 300])
        X = pick(r, [15, 20])
        # C'(x) = a x² − b x + c → C(x) = a/3 x³ − b/2 x² + c x + C0 ; lợi nhuận L(x) = p x − C(x), x ∈ [0;X]
        C = lambda x: F(a, 3) * x ** 3 - F(b, 2) * x * x + c * x + C0
        best = max(range(0, X + 1), key=lambda x: p * x - C(x))
        v = p * best - C(best)
        if v <= 0 or v > 9999 or v.denominator != 1:
            return iii5(r)
        return short(r'Một xưởng làm \(x\) sản phẩm mỗi ngày (\(0\le x\le %d\), \(x\) nguyên). Chi phí biên là \(C\'(x)=%s\) (nghìn đồng), chi phí cố định \(%d\) nghìn đồng. Giá bán mỗi sản phẩm \(%d\) nghìn đồng. Tính lợi nhuận lớn nhất mỗi ngày (nghìn đồng).' % (X, poly([a, -b, c]), C0, p),
                     v, r'\(C(x)=%s\); lợi nhuận \(L(x)=%dx-C(x)\) lớn nhất tại \(x=%d\): \(L=%s\).' % (poly([F(a, 3), F(-b, 2), c, C0]), p, best, num(v)), 'VD')

    def iii6(r):
        V0 = pick(r, [20000, 30000, 50000]); k = pick(r, [300, 450, 600, 750])
        T = pick(r, [4, 9, 16]); T2 = pick(r, [9, 16, 25])
        # V'(t) = k√t → V(t) = 2k/3 t√t + V0 ; đơn vị nghìn lít
        v = (V0 + F(2 * k, 3) * T2 ** F(3, 2)) / 1000 if False else (V0 + F(2 * k, 3) * int(math.isqrt(T2)) ** 3) / 1000
        return sh(r'Một bể chứa ban đầu có \(%d\) lít nước. Nước được bơm vào với tốc độ \(V\'(t)=%d\sqrt t\) (lít/giờ), \(t\) tính bằng giờ. Hỏi sau \(%d\) giờ bể chứa bao nhiêu nghìn lít nước' % (V0, k, T2), v,
                  r'\(V(t)=\dfrac{%d}{3}t\sqrt t+%d\); \(V(%d)=%s\) lít \(\approx %s\) nghìn lít.' % (2 * k, V0, T2, num(V0 + F(2 * k, 3) * int(math.isqrt(T2)) ** 3), D(v)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 12. Tích phân
# =====================================================================
def rpoly(r, deg=2, lo=-4, hi=4):
    while True:
        c = [r.randint(lo, hi) for _ in range(deg + 1)]
        if c[0]:
            return c


def I(a, b, f='f(x)'):
    return r'\displaystyle\int_{%s}^{%s} %s\,dx' % (a, b, f)


@lesson('g12-int-02')
def _b12():
    def i1(r):
        a, b = sorted(r.sample(range(-3, 6), 2)); Fa, Fb = r.randint(-9, 9), r.randint(-9, 9)
        return mnum(r, Fb - Fa, [Fa - Fb, Fa + Fb, Fb, (Fb - Fa) * (b - a) if b - a != 1 else Fb - Fa + 1],
                    r'Cho \(F(x)\) là một nguyên hàm của \(f(x)\) trên \(\mathbb R\), \(F(%d)=%d\), \(F(%d)=%d\). Giá trị \(\(%s\)\)' % (a, Fa, b, Fb, I(a, b)) if False else
                    r'Cho \(F(x)\) là một nguyên hàm của \(f(x)\) trên \(\mathbb R\) với \(F(%d)=%d\), \(F(%d)=%d\). Tích phân \(%s\) bằng' % (a, Fa, b, Fb, I(a, b)),
                    r'\(%s=F(%d)-F(%d)=%d\).' % (I(a, b), b, a, Fb - Fa), 'NB')

    def i2(r):
        a, b, c = sorted(r.sample(range(-2, 9), 3)); p, q = nz(r, -9, 9), nz(r, -9, 9)
        k = r.randint(0, 1)
        if k:
            return mnum(r, p + q, [p - q, q - p, p * q], r'Biết \(%s=%d\) và \(%s=%d\). Khi đó \(%s\) bằng' % (I(a, b), p, I(b, c), q, I(a, c)),
                        r'\(%s=%s+%s=%d\).' % (I(a, c), I(a, b), I(b, c), p + q), 'NB')
        return mnum(r, -p, [p, 0, 2 * p], r'Biết \(%s=%d\). Khi đó \(%s\) bằng' % (I(a, b), p, I(b, a)), r'Đổi cận thì tích phân đổi dấu: \(%d\).' % -p, 'NB')

    def i3(r):
        a, b = sorted(r.sample(range(-4, 8), 2)); k = nz(r, -9, 9)
        return mnum(r, k * (b - a), [k * (a - b), k * b, k + b - a, k * (b + a) if b + a != b - a else k], r'Tích phân \(%s\) bằng' % I(a, b, str(k)),
                    r'\(%s=%dx\Big|_{%d}^{%d}=%d\).' % (I(a, b, str(k)), k, a, b, k * (b - a)), 'NB')

    def i4(r):
        n, b = pick(r, [1, 2, 3]), r.randint(1, 4)
        v = F(b ** (n + 1), n + 1)
        return mnum(r, v, [b ** n, F(b ** n, n), n * b ** (n - 1), F(b ** (n + 1), n)], r'Tích phân \(%s\) bằng' % I(0, b, 'x' if n == 1 else 'x^{%d}' % n),
                    r'\(\left.\dfrac{x^{%d}}{%d}\right|_0^{%d}=%s\).' % (n + 1, n + 1, b, num(v)), 'NB')

    def i5(r):
        a, b = sorted(r.sample(range(-2, 6), 2)); p, q, k, l = nz(r, -9, 9), nz(r, -9, 9), nz(r, -4, 4), nz(r, -4, 4)
        v = k * p + l * q
        return mnum(r, v, [k * p - l * q, p + q, k * q + l * p, (k + l) * (p + q)], r'Biết \(%s=%d\), \(%s=%d\). Giá trị \(%s\) bằng' % (I(a, b), p, I(a, b, 'g(x)'), q, I(a, b, r'\left[%s\right]' % join([(k, 'f(x)'), (l, 'g(x)')], False))),
                    r'\(%d\cdot(%d)+%d\cdot(%d)=%d\).' % (k, p, l, q, v), 'NB')

    def i6(r):
        k, n = nz(r, -6, 6), r.randint(1, 4)
        return mnum(r, k * n, [k, n, k * (n - 1), k + n], r'Tích phân \(%s\) bằng' % I(1, 'e^{%d}' % n if n > 1 else 'e', r'\dfrac{%d}{x}' % k if k != 1 else r'\dfrac{1}{x}'),
                    r'\(%d\ln x\Big|_1^{e^{%d}}=%d\).' % (k, n, k * n), 'NB')

    TRIG = [  # (hàm, cận trên, giá trị)
        (r'\cos x', r'\dfrac{\pi}{2}', 1), (r'\sin x', r'\dfrac{\pi}{2}', 1), (r'\sin x', r'\pi', 2), (r'\cos x', r'\pi', 0),
        (r'\cos x', r'\dfrac{\pi}{6}', F(1, 2)), (r'\sin x', r'\dfrac{\pi}{3}', F(1, 2)), (r'\dfrac{1}{\cos^2x}', r'\dfrac{\pi}{4}', 1)]

    def i7(r):
        f, u, v = r.choice(TRIG); k = nz(r, -5, 5)
        return mnum(r, k * v, [-k * v if v else k, k * (v + 1), k * 2 if v != 2 else k, 0 if v else k], r'Tích phân \(%s\) bằng' % I(0, u, join([(k, f)], False)),
                    r'Dùng nguyên hàm của \(%s\) rồi thay cận: kết quả \(%s\).' % (f, num(k * v)), 'NB')

    def i8(r):
        a, b = sorted(r.sample(range(0, 10), 2))
        good = r'\(%s\)' % I(a, b, 'v(t)').replace('dx', 'dt')
        wrong = [r'\(%s\)' % I(a, b, "v'(t)").replace('dx', 'dt'), r'\(v(%d)-v(%d)\)' % (b, a), r'\(%s\)' % I(0, b, 'v(t)').replace('dx', 'dt') if a else r'\(%s\)' % I(a, b, 'tv(t)').replace('dx', 'dt')]
        return mcq(r, r'Một vật chuyển động thẳng với vận tốc \(v(t)\ge 0\) (m/s). Quãng đường vật đi được từ thời điểm \(t=%d\) đến \(t=%d\) (giây) là' % (a, b), good, wrong,
                   r'Quãng đường là tích phân của vận tốc trên khoảng thời gian đó.', 'NB')

    def i9(r):
        c = rpoly(r, 2); a, b = sorted(r.sample(range(-2, 4), 2))
        v = pint(c, a, b)
        P = integ(c)
        return mnum(r, v, [peval(P, b), peval(c, b) - peval(c, a), -v if v else 1, v + 1], r'Tích phân \(%s\) bằng' % I(a, b, '(%s)' % poly(c)),
                    r'\(\left.\left(%s\right)\right|_{%d}^{%d}=%s\).' % (poly(P), a, b, num(v)), 'TH')

    def i10(r):
        cc = r.randint(-2, 3); a, b = cc - r.randint(1, 3), cc + r.randint(1, 3)
        v = F((cc - a) ** 2 + (b - cc) ** 2, 2)
        return mnum(r, v, [F((b - a) ** 2, 2), F((b - cc) ** 2 - (cc - a) ** 2, 2), (b - a) * abs(cc), v + 1], r'Tích phân \(%s\) bằng' % I(a, b, '|%s|' % poly([1, -cc])),
                    r'Tách tại \(x=%d\): \(%s+%s=%s\).' % (cc, I(a, cc, '(%s)' % poly([-1, cc])), I(cc, b, '(%s)' % poly([1, -cc])), num(v)), 'TH')

    def i11(r):
        a, b = 0, r.randint(1, 3); k = nz(r, -3, 3)
        good = join([(k, 'e^{%d}' % b if b > 1 else 'e'), (-k, '')], False)
        wrong = [join([(k, 'e^{%d}' % b if b > 1 else 'e')], False), join([(k, 'e^{%d}' % (b + 1)), (-k, '')], False), join([(k, 'e^{%d}' % b if b > 1 else 'e'), (k, '')], False), join([(k * b, 'e^{%d}' % (b - 1) if b > 2 else ('e' if b == 2 else '')), (0, '')], False) or '0']
        return mcq(r, r'Tích phân \(%s\) bằng' % I(0, b, join([(k, 'e^{x}')], False)), r'\(%s\)' % good, [r'\(%s\)' % w for w in wrong if w],
                   r'\(%se^{x}\Big|_0^{%d}=%s\).' % ('' if k == 1 else '-' if k == -1 else str(k), b, good), 'TH')

    def i12(r):
        b = r.randint(1, 4); p = nz(r, -9, 9); k, l = nz(r, -4, 4), nz(r, -3, 3)
        v = k * p + l * F(b * b, 2)
        return mnum(r, v, [k * p + l * b, k * p, k * p - l * F(b * b, 2), p + l * F(b * b, 2)], r'Biết \(%s=%d\). Giá trị \(%s\) bằng' % (I(0, b), p, I(0, b, r'\left[%s\right]' % join([(k, 'f(x)'), (l, 'x')], False))),
                    r'\(%d\cdot %d+%d\cdot\dfrac{%d^2}{2}=%s\).' % (k, p, l, b, num(v)), 'TH')

    def ii1(r):
        c = rpoly(r, 2); a, b = sorted(r.sample(range(-2, 4), 2))
        if b - a < 2:
            return ii1(r)
        P = integ(c); v = pint(c, a, b); avg = v / (b - a)
        k = nz(r, -3, 3)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Cho hàm số \(f(x)=%s\).' % poly(c), [
            (r'Một nguyên hàm của \(f(x)\) là \(F(x)=%s\).' % poly(P if oa else [x * 2 for x in P]), oa or all(x == 0 for x in P), 'NB'),
            (r'\(%s=%s\).' % (I(a, b), num(v if ob else peval(P, b))), ob or v == peval(P, b), 'NB'),
            (r'\(%s=%s\).' % (I(b, a, '%sf(x)' % ('' if k == 1 else '-' if k == -1 else k)), num(-k * v if oc else k * v)), oc or k * v == 0, 'TH'),
            (r'Giá trị trung bình của \(f(x)\) trên \([%d;%d]\), tức là \(\dfrac{1}{%d}%s\), bằng \(%s\).' % (a, b, b - a, I(a, b), num(avg if od else avg + 1)), od, 'VD')],
            r'\(F(x)=%s\); \(%s=%s\); giá trị trung bình \(%s\).' % (poly(P), I(a, b), num(v), num(avg)))

    def ii2(r):
        cc = r.randint(-1, 2); a, b = cc - r.randint(1, 3), cc + r.randint(1, 3)
        L, R = F((cc - a) ** 2, 2), F((b - cc) ** 2, 2)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Xét tích phân \(I=%s\).' % I(a, b, '|%s|' % poly([1, -cc])), [
            (r'Trên \([%d;%d]\) ta có \(|%s|=%s\).' % (a, cc, poly([1, -cc]), poly([-1, cc]) if oa else poly([1, -cc])), oa, 'NB'),
            (r'\(%s=%s\).' % (I(cc, b, '(%s)' % poly([1, -cc])), num(R if ob else -R)), ob, 'NB'),
            (r'\(I=%s\).' % num(L + R if oc else R - L if R != L else L + R + 1), oc, 'TH'),
            (r'\(%s=%s\).' % (I(a, b, '(%s)' % poly([1, -cc])), num(R - L if od else L + R if L else R + 1)), od, 'VD')],
            r'\(I=%s+%s=%s\); không có trị tuyệt đối thì tích phân bằng \(%s\).' % (num(L), num(R), num(L + R), num(R - L)))

    def ii3(r):
        a = pick(r, [2, 3, 4]); T1 = pick(r, [4, 5, 6]); T2 = pick(r, [10, 15, 20])
        vmax = a * T1
        S1 = F(a * T1 * T1, 2); S2 = vmax * T2
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        avg = (S1 + S2) / (T1 + T2)
        return tf(r'Một xe xuất phát từ trạng thái nghỉ, trong \(%d\) giây đầu chuyển động với vận tốc \(v(t)=%dt\) (m/s), sau đó chuyển động đều với vận tốc đạt được thêm \(%d\) giây nữa.' % (T1, a, T2), [
            (r'Vận tốc của xe khi chuyển động đều là \(%d\) m/s.' % (vmax if oa else vmax + a), oa, 'NB'),
            (r'Quãng đường đi trong \(%d\) giây đầu là \(%s\) m.' % (T1, num(S1 if ob else 2 * S1)), ob, 'NB'),
            (r'Tổng quãng đường xe đi được là \(%s\) m.' % num(S1 + S2 if oc else S2), oc, 'TH'),
            (r'Vận tốc trung bình của xe trên cả hành trình xấp xỉ \(%s\) m/s.' % D(avg if od else avg + 1), od, 'VD')],
            r'\(S_1=%s=%s\), \(S_2=%d\cdot %d=%s\); \(v_{tb}=\dfrac{%s}{%d}\approx %s\).' % (I(0, T1, '%dt' % a).replace('dx', 'dt'), num(S1), vmax, T2, num(S2), num(S1 + S2), T1 + T2, D(avg)))

    def ii4(r):
        a, b = pick(r, [2, 4, 6]), pick(r, [10, 20, 30, 40]); T = pick(r, [5, 10, 15])
        V = F(a, 2) * T * T + b * T
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        T1 = T // 5 * 2
        return tf(r'Nước chảy vào bể với tốc độ \(r(t)=%dt+%d\) (lít/phút), \(t\) tính bằng phút. Ban đầu bể rỗng.' % (a, b), [
            (r'Lượng nước chảy vào bể từ \(t=0\) đến \(t=%d\) là \(%s\).' % (T, I(0, T, 'r(t)').replace('dx', 'dt') if oa else "r(%d)-r(0)" % T), oa, 'NB'),
            (r'\(r(%d)=%d\) lít/phút.' % (T, a * T + b if ob else a * T), ob, 'NB'),
            (r'Sau \(%d\) phút bể có \(%s\) lít nước.' % (T, num(V if oc else a * T * T + b * T)), oc, 'TH'),
            (r'Lượng nước chảy vào trong khoảng từ phút thứ \(%d\) đến phút thứ \(%d\) là \(%s\) lít.' % (T1, T, num(V - (F(a, 2) * T1 * T1 + b * T1) if od else V - F(a, 2) * T1 * T1)), od, 'VD')],
            r'\(%s=\left.\left(%s\right)\right|_0^{%d}=%s\).' % (I(0, T, '(%dt+%d)' % (a, b)).replace('dx', 'dt'), poly([F(a, 2), b, 0], 't'), T, num(V)))

    def iii1(r):
        c = rpoly(r, 3, -3, 3); a, b = sorted(r.sample(range(-2, 4), 2))
        v = pint(c, a, b)
        return sh(r'Tính \(%s\)' % I(a, b, '(%s)' % poly(c)), v, r'\(=\left.\left(%s\right)\right|_{%d}^{%d}=%s\).' % (poly(integ(c)), a, b, num(v)), 'TH')

    def iii2(r):
        a, b, c = sorted(r.sample(range(0, 12), 3)); p, q = r.randint(-20, 20), r.randint(-20, 20)
        return short(r'Biết \(%s=%d\) và \(%s=%d\). Tính \(%s\).' % (I(a, c), p, I(b, c), q, I(a, b)), p - q,
                     r'\(%s=%s-%s=%d\).' % (I(a, b), I(a, c), I(b, c), p - q), 'TH')

    def iii3(r):
        k, l = nz(r, -5, 5), r.randint(1, 4)
        v = 2 * k + l * math.pi
        return sh(r'Tính \(%s\)' % I(0, r'\pi', '(%s\\sin x+%d)' % ('' if k == 1 else '-' if k == -1 else k, l)), v,
                  r'\(=\left.(%s)\right|_0^{\pi}=%d+%d\pi\approx %s\).' % (join([(-k, r'\cos x'), (l, 'x')], False), 2 * k, l, D(v)), 'TH')

    def iii4(r):
        k, n = nz(r, -5, 5), r.randint(1, 3); c = rpoly(r, 1, -3, 3); b = r.randint(1, 3)
        v = k * n + pint(c, 0, b)
        return sh(r'Biết \(%s=%d\). Tính \(%s+%s\)' % (I(0, b, 'f(x)'), 0, I(1, 'e^{%d}' % n, r'\dfrac{%d}{x}' % k), I(0, b, '(%s)' % poly(c))) if False else
                  r'Tính \(%s+%s\)' % (I(1, 'e^{%d}' % n, r'\dfrac{%d}{x}' % k), I(0, b, '(%s)' % poly(c))), v,
                  r'\(%d\ln x\Big|_1^{e^{%d}}=%d\); \(%s=%s\); tổng \(%s\).' % (k, n, k * n, I(0, b, '(%s)' % poly(c)), num(pint(c, 0, b)), num(v)), 'TH')

    def iii5(r):
        v0 = r.randint(10, 30); a = pick(r, [2, 4, 5, 8]); t0 = pick(r, [1, 2])
        S = v0 * t0 + F(v0 * v0, 2 * a)
        return sh(r'Một ô tô đang chạy với vận tốc \(%d\) m/s thì người lái phát hiện chướng ngại vật. Sau \(%d\) giây phản ứng (xe vẫn chạy đều), người lái đạp phanh, từ đó xe có vận tốc \(v(t)=%d-%dt\) (m/s). Tính quãng đường xe đi được từ lúc phát hiện chướng ngại vật đến khi dừng hẳn (mét)' % (v0, t0, v0, a), S,
                  r'\(%d\cdot %d+%s=%s\).' % (v0, t0, I(0, num(F(v0, a)), '(%d-%dt)' % (v0, a)).replace('dx', 'dt'), num(S)), 'VD')

    def iii6(r):
        a, b, c = pick(r, [-1, F(-1, 2)]), r.randint(2, 6), r.randint(20, 30)
        T = pick(r, [6, 8, 10, 12])
        f = [a, b, c]
        avg = pint(f, 0, T) / T
        return sh(r'Nhiệt độ (°C) tại một địa điểm sau \(t\) giờ kể từ 6 giờ sáng được mô hình hoá bởi \(T(t)=%s\), \(0\le t\le %d\). Tính nhiệt độ trung bình trong khoảng thời gian đó, tức là \(\dfrac{1}{%d}%s\)' % (poly(f, 't'), T, T, I(0, T, 'T(t)').replace('dx', 'dt')), avg,
                  r'\(\dfrac{1}{%d}\left.\left(%s\right)\right|_0^{%d}=%s\approx %s\).' % (T, poly(integ(f), 't'), T, num(avg), D(avg)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 13. Ứng dụng hình học của tích phân
# =====================================================================
@lesson('g12-int-03')
def _b13():
    def i1(r):
        a, b = sorted(r.sample(['a', 'b'], 2)) if False else ('a', 'b')
        return mcq(r, r'Cho hàm số \(y=f(x)\) liên tục trên \([a;b]\). Diện tích hình phẳng giới hạn bởi đồ thị hàm số, trục hoành và hai đường thẳng \(x=a,\ x=b\) (\(a<b\)) là',
                   r'\(S=\displaystyle\int_a^b |f(x)|\,dx\)', [r'\(S=\displaystyle\int_a^b f(x)\,dx\)', r'\(S=\pi\displaystyle\int_a^b f^2(x)\,dx\)', r'\(S=\left|\displaystyle\int_b^a f(x)\,dx\right|^2\)'],
                   'Công thức diện tích hình phẳng.', 'NB')

    def i2(r):
        g = pick(r, ['f(x)', 'g(x)', 'h(x)'])
        return mcq(r, r'Cho hàm số \(y=%s\) liên tục trên \([a;b]\). Thể tích khối tròn xoay tạo thành khi quay hình phẳng giới hạn bởi đồ thị \(y=%s\), trục \(Ox\), \(x=a\), \(x=b\) quanh trục \(Ox\) là' % (g, g),
                   r'\(V=\pi\displaystyle\int_a^b %s^2\,dx\)' % g.replace('(x)', '') .replace(g[0], g[0] + '(x)') if False else r'\(V=\pi\displaystyle\int_a^b [%s]^2\,dx\)' % g,
                   [r'\(V=\displaystyle\int_a^b [%s]^2\,dx\)' % g, r'\(V=\pi\displaystyle\int_a^b |%s|\,dx\)' % g, r'\(V=\pi^2\displaystyle\int_a^b [%s]^2\,dx\)' % g],
                   'Công thức thể tích khối tròn xoay quay quanh \\(Ox\\).', 'NB')

    def i3(r):
        return mcq(r, r'Diện tích hình phẳng giới hạn bởi đồ thị hai hàm số liên tục \(y=f(x)\), \(y=g(x)\) và hai đường thẳng \(x=a\), \(x=b\) (\(a<b\)) là',
                   r'\(\displaystyle\int_a^b |f(x)-g(x)|\,dx\)', [r'\(\displaystyle\int_a^b [f(x)-g(x)]\,dx\)', r'\(\pi\displaystyle\int_a^b |f(x)-g(x)|\,dx\)', r'\(\displaystyle\int_a^b |f(x)+g(x)|\,dx\)'],
                   'Công thức diện tích hình phẳng giới hạn bởi hai đồ thị.', 'NB')

    def i4(r):
        a = r.randint(1, 6); k = r.randint(1, 5)
        S = F(k * a * a, 2)
        return mnum(r, S, [k * a * a, F(k * a, 2), S + a, F(k * a * a, 3)], r'Diện tích hình phẳng giới hạn bởi đường thẳng \(y=%sx\), trục hoành và đường thẳng \(x=%d\) bằng' % ('' if k == 1 else k, a),
                    r'\(S=%s=%s\).' % (I(0, a, '%sx' % ('' if k == 1 else k)), num(S)), 'NB')

    def i5(r):
        a = r.randint(1, 6)
        V = F(a * a, 2)
        good = r'\(%s\pi\)' % num(V)
        return mcq(r, r'Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi \(y=\sqrt x\), trục \(Ox\) và đường thẳng \(x=%d\) quanh trục \(Ox\) bằng' % a,
                   good, [r'\(%s\)' % num(V), r'\(%s\pi\)' % num(a * a), r'\(%s\pi\)' % num(F(2 * a ** 3, 3) if a > 1 else F(1, 3))],
                   r'\(V=\pi%s=%s\pi\).' % (I(0, a, 'x'), num(V)), 'NB')

    def i6(r):
        k = r.randint(1, 5); h = r.randint(1, 6)
        V = F(k * h ** 3, 3)
        return mnum(r, V, [k * h ** 3, F(k * h * h, 2), V * 3 if False else k * h * h, V + k], r'Một vật thể nằm giữa hai mặt phẳng \(x=0\) và \(x=%d\). Thiết diện của vật thể khi cắt bởi mặt phẳng vuông góc với \(Ox\) tại điểm có hoành độ \(x\) có diện tích \(S(x)=%sx^2\). Thể tích vật thể bằng' % (h, '' if k == 1 else k),
                    r'\(V=%s=%s\).' % (I(0, h, 'S(x)'), num(V)), 'NB')

    def i7(r):
        a = r.randint(1, 5)
        return mnum(r, F(a ** 3, 3), [a ** 3, F(a * a, 2), F(a ** 3, 2), a * a], r'Diện tích hình phẳng giới hạn bởi parabol \(y=x^2\), trục hoành và đường thẳng \(x=%d\) bằng' % a,
                    r'\(S=%s=%s\).' % (I(0, a, 'x^2'), num(F(a ** 3, 3))), 'NB')

    def i8(r):
        p, q = sorted(r.sample(range(-3, 5), 2))
        c = [-1, p + q, -p * q]      # dương trên (p;q)
        good = r'\(%s\)' % I(p, q, '(%s)' % poly(c))
        wrong = [r'\(%s\)' % I(p, q, '(%s)' % poly([-x for x in c])), r'\(\pi%s\)' % I(p, q, '(%s)^2' % poly(c)), r'\(%s\)' % I(0, q, '(%s)' % poly(c)) if p else r'\(%s\)' % I(p, q + 1, '(%s)' % poly(c))]
        return mcq(r, r'Diện tích hình phẳng giới hạn bởi đồ thị \(y=%s\) và trục hoành được tính bởi' % poly(c), good, wrong,
                   r'Đồ thị cắt \(Ox\) tại \(x=%d,\ x=%d\) và \(y\ge 0\) trên \([%d;%d]\).' % (p, q, p, q), 'NB')

    def i9(r):
        p, q = sorted(r.sample(range(-3, 5), 2)); a = nz(r, -2, 2)
        c = [a, -a * (p + q), a * p * q]
        S = F(abs(a) * (q - p) ** 3, 6)
        return mnum(r, S, [-S, F(abs(a) * (q - p) ** 3, 3), F((q - p) ** 2, 2), S + 1], r'Diện tích hình phẳng giới hạn bởi đồ thị \(y=%s\) và trục hoành bằng' % poly(c),
                    r'Hoành độ giao điểm \(x=%d,\ x=%d\); \(S=%s=%s\).' % (p, q, I(p, q, '|%s|' % poly(c)), num(S)), 'TH')

    def i10(r):
        k = nz(r, -4, 4)
        S = F(abs(k) ** 3, 6)
        return mnum(r, S, [F(abs(k) ** 3, 3), F(abs(k) ** 3, 2), F(k * k, 2), S + 1], r'Diện tích hình phẳng giới hạn bởi parabol \(y=x^2\) và đường thẳng \(y=%sx\) bằng' % ('' if k == 1 else '-' if k == -1 else k),
                    r'Giao điểm \(x=0,\ x=%d\); \(S=%s=%s\).' % (k, I(min(0, k), max(0, k), '|%s|' % poly([1, -k, 0])), num(S)), 'TH')

    def i11(r):
        a, h = r.randint(1, 3), r.randint(1, 4)
        V = F(a * a * h ** 3, 3)
        return mcq(r, r'Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi \(y=%sx\), trục \(Ox\), \(x=0\), \(x=%d\) quanh trục \(Ox\) bằng' % ('' if a == 1 else a, h), r'\(%s\pi\)' % num(V),
                   [r'\(%s\pi\)' % num(F(a * h * h, 2)), r'\(%s\pi\)' % num(a * a * h ** 3), r'\(%s\)' % num(V)], r'\(V=\pi%s=%s\pi\).' % (I(0, h, '%sx^2' % ('' if a == 1 else a * a)), num(V)), 'TH')

    def i12(r):
        a = r.randint(1, 3)
        V = F(a ** 5, 5)
        return mcq(r, r'Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi \(y=x^2\), trục \(Ox\) và đường thẳng \(x=%d\) quanh trục \(Ox\) bằng' % a, r'\(%s\pi\)' % num(V),
                   [r'\(%s\pi\)' % num(F(a ** 3, 3)), r'\(%s\)' % num(V), r'\(%s\pi\)' % num(F(a ** 5, 3))], r'\(V=\pi%s=%s\pi\).' % (I(0, a, 'x^4'), num(V)), 'TH')

    def ii1(r):
        p, q = sorted(r.sample(range(-3, 5), 2)); a = pick(r, [-1, 1])
        c = [a, -a * (p + q), a * p * q]
        S = F((q - p) ** 3, 6)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        V = F((q - p) ** 5, 30)
        return tf(r'Cho parabol \((P): y=%s\). Gọi \((H)\) là hình phẳng giới hạn bởi \((P)\) và trục hoành.' % poly(c), [
            (r'\((P)\) cắt trục hoành tại hai điểm có hoành độ \(%d\) và \(%d\).' % ((p, q) if oa else (-p, -q)), oa or {p, q} == {-p, -q}, 'NB'),
            (r'Diện tích \((H)\) là \(S=%s%s\).' % ('' if ob else r'\pi', I(p, q, '|%s|' % poly(c))), ob, 'NB'),
            (r'Diện tích \((H)\) bằng \(%s\).' % num(S if oc else 2 * S), oc, 'TH'),
            (r'Thể tích khối tròn xoay khi quay \((H)\) quanh \(Ox\) bằng \(%s\pi\).' % num(V if od else 2 * V), od, 'VD')],
            r'\(S=%s\); \(V=\pi%s=%s\pi\).' % (num(S), I(p, q, '(%s)^2' % poly(c)), num(V)))

    def ii2(r):
        a = r.randint(1, 6)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        S = F(2, 3) * a * math.isqrt(a) if math.isqrt(a) ** 2 == a else None
        V = F(a * a, 2)
        k = pick(r, [2, 3])
        return tf(r'Cho hình phẳng \((H)\) giới hạn bởi \(y=\sqrt x\), trục \(Ox\) và đường thẳng \(x=%d\).' % a, [
            (r'Thể tích khối tròn xoay khi quay \((H)\) quanh \(Ox\) là \(V=\pi%s\).' % I(0, a, 'x' if oa else r'\sqrt x'), oa, 'NB'),
            (r'Diện tích \((H)\) là \(%s\).' % I(0, a, r'\sqrt x' if ob else 'x'), ob, 'NB'),
            (r'\(V=%s\pi\).' % num(V if oc else a * a), oc, 'TH'),
            (r'Nếu thay đường thẳng \(x=%d\) bởi \(x=%d\) thì thể tích khối tròn xoay tăng lên \(%d\) lần.' % (a, k * a, k * k if od else k), od, 'VD')],
            r'\(V=\pi%s=%s\pi\); với cận \(%da\) thể tích là \(\dfrac{(%da)^2}{2}\pi\), gấp \(%d\) lần.' % (I(0, a, 'x'), num(V), k, k, k * k))

    def ii3(r):
        k = r.randint(1, 4)
        S = F(k ** 3, 6); V = F(2 * k ** 5, 15)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Cho hình phẳng \((H)\) giới hạn bởi parabol \(y=x^2\) và đường thẳng \(y=%sx\).' % ('' if k == 1 else k), [
            (r'Hai đồ thị cắt nhau tại các điểm có hoành độ \(0\) và \(%d\).' % (k if oa else k * k), oa or k == 1, 'NB'),
            (r'Trên \((0;%d)\) ta có \(%sx>x^2\).' % (k, '' if k == 1 else k), True if ob else True, 'NB'),
            (r'Diện tích \((H)\) bằng \(%s\).' % num(S if oc else F(k ** 3, 3)), oc, 'TH'),
            (r'Thể tích khối tròn xoay khi quay \((H)\) quanh \(Ox\) bằng \(%s\pi\).' % num(V if od else F(k ** 5, 15)), od, 'VD')],
            r'\(S=%s=%s\); \(V=\pi%s=%s\pi\).' % (I(0, k, '(%sx-x^2)' % ('' if k == 1 else k)), num(S), I(0, k, '(%sx^2-x^4)' % ('' if k == 1 else k * k)), num(V)))

    def ii4(r):
        w, h = pick(r, [4, 6, 8]), pick(r, [3, 4, 5, 6]); cost = pick(r, [800, 1000, 1200, 1500])
        S = F(2 * w * h, 3)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        half = w // 2
        coef = F(-h, half * half)
        return tf(r'Một cổng có dạng parabol, chân cổng rộng \(%d\) m, chiều cao \(%d\) m. Chọn hệ trục với gốc \(O\) ở chính giữa chân cổng, trục \(Oy\) hướng lên.' % (w, h), [
            (r'Parabol đi qua các điểm \((%d;0)\), \((%d;0)\), \((0;%d)\).' % ((-half, half, h) if oa else (0, w, h)), oa, 'NB'),
            (r'Phương trình parabol là \(y=%s\).' % poly([coef if ob else -coef, 0, h]), ob, 'NB'),
            (r'Diện tích cửa cổng bằng \(%s\) m\(^2\).' % num(S if oc else w * h), oc, 'TH'),
            (r'Chi phí làm cánh cổng với giá \(%d\) nghìn đồng/m\(^2\) là \(%s\) nghìn đồng.' % (cost, num(S * cost if od else w * h * cost)), od, 'VD')],
            r'\(y=%s\); \(S=%s=%s\) m\(^2\); chi phí \(%s\) nghìn đồng.' % (poly([coef, 0, h]), I(-half, half, '(%s)' % poly([coef, 0, h])), num(S), num(S * cost)))

    def iii1(r):
        p, q = sorted(r.sample(range(-4, 5), 2)); a = nz(r, -3, 3)
        c = [a, -a * (p + q), a * p * q]
        S = F(abs(a) * (q - p) ** 3, 6)
        return sh(r'Tính diện tích hình phẳng giới hạn bởi đồ thị \(y=%s\) và trục hoành' % poly(c), S, r'\(S=%s=%s\).' % (I(p, q, '|%s|' % poly(c)), num(S)), 'TH')

    def iii2(r):
        a, b = r.randint(1, 3), r.randint(1, 3)
        # y = x² + b và y = (a+?)... dùng y = x² và y = m (đường ngang): S = 4 m√m/3, m chính phương
        d = pick(r, [1, 4, 9]); b0 = r.randint(-5, 5); k = pick(r, [1, 2, 3])
        # y = k x² + b0 và y = b0 + k d: giao tại x = ±√d, S = 4k d√d/3
        q = math.isqrt(d)
        S = F(4 * k, 3) * d * q
        return sh(r'Tính diện tích hình phẳng giới hạn bởi parabol \(y=%s\) và đường thẳng \(y=%d\)' % (poly([k, 0, b0]), b0 + k * d), S,
                  r'Giao điểm \(x=\pm %d\); \(S=%s=%s\).' % (q, I(-q, q, '(%s)' % poly([-k, 0, k * d])), num(S)), 'TH')

    def iii3(r):
        a, b = sorted(r.sample(range(0, 5), 2)); k = r.randint(1, 3)
        V = math.pi * pint([k * k, 0, 0], a, b)
        return sh(r'Tính thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi \(y=%sx\), trục \(Ox\), \(x=%d\), \(x=%d\) quanh trục \(Ox\)' % ('' if k == 1 else k, a, b), V,
                  r'\(V=\pi%s=%s\pi\approx %s\).' % (I(a, b, '%sx^2' % ('' if k == 1 else k * k)), num(pint([k * k, 0, 0], a, b)), D(V)), 'TH')

    def iii4(r):
        h = r.randint(2, 9); k = pick(r, [F(1, 2), 1, 2, 3])
        # thiết diện là hình vuông cạnh kx → S = k²x²
        V = k * k * F(h ** 3, 3)
        return sh(r'Một vật thể nằm giữa hai mặt phẳng \(x=0\), \(x=%d\). Thiết diện vuông góc với \(Ox\) tại điểm có hoành độ \(x\) là hình vuông cạnh \(%sx\). Tính thể tích vật thể' % (h, num(k) if k != 1 else ''), V,
                  r'\(S(x)=%sx^2\), \(V=%s=%s\).' % (num(k * k) if k != 1 else '', I(0, h, 'S(x)'), num(V)), 'TH')

    def iii5(r):
        w, h = pick(r, [4, 5, 6, 8]), pick(r, [3, 4, 5]); cost = pick(r, [700, 900, 1100])
        wd, hd = pick(r, [1, 2]), pick(r, [2, 3])     # cửa ra vào hình chữ nhật không trang trí
        if hd >= h or wd >= w:
            return iii5(r)
        S = F(2 * w * h, 3) - wd * hd
        v = S * cost / 1000
        return sh(r'Mặt trước một nhà kính có dạng parabol, chân rộng \(%d\) m, cao \(%d\) m. Người ta lắp kính cho phần mặt trước, trừ một cửa ra vào hình chữ nhật rộng \(%d\) m, cao \(%d\) m. Giá kính là \(%d\) nghìn đồng/m\(^2\). Tính chi phí lắp kính (triệu đồng)' % (w, h, wd, hd, cost), v,
                  r'Diện tích parabol \(\dfrac23\cdot %d\cdot %d=%s\); phần lắp kính \(%s\) m\(^2\); chi phí \(\approx %s\) triệu đồng.' % (w, h, num(F(2 * w * h, 3)), num(S), D(v)), 'VD')

    def iii6(r):
        a = pick(r, [F(1, 2), 1, 2]); h = pick(r, [8, 10, 12, 16, 20])
        # bình tạo bởi quay y = a√x? → bán kính r(x)=√(k x): V = π k h²/2 (cm³) → lít
        k = pick(r, [2, 3, 4, 5, 6])
        V = math.pi * k * h * h / 2
        return sh(r'Một chiếc cốc có lòng trong là khối tròn xoay tạo bởi khi quay hình phẳng giới hạn bởi \(y=\sqrt{%dx}\), trục \(Ox\) và đường thẳng \(x=%d\) quanh \(Ox\) (đơn vị cm). Tính thể tích lòng cốc (cm\(^3\))' % (k, h), V,
                  r'\(V=\pi%s=%s\pi\approx %s\).' % (I(0, h, '%dx' % k), num(F(k * h * h, 2)), D(V)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
