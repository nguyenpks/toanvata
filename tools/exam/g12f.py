# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12 HK2, Chương V: Phương pháp toạ độ trong không gian (Bài 14–17).
Dạng câu hỏi tham khảo cấu trúc bộ đề ôn tập theo bài (GV Ngô Đức Tài); số liệu, cách hỏi do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, fit4
from g12 import lesson
from g12c import P3, rp, dot, sub, add, rad, deg, QD

TF = lambda r: r.random() < .5


def mnum(r, correct, wrong, q, sol, lv):
    return mcq(r, q, m(num(correct)), [m(num(w)) for w in wrong], sol, lv)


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


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def norm2(u):
    return dot(u, u)


def red(n):
    g = 0
    for x in n:
        g = math.gcd(g, int(x))
    g = g or 1
    n = tuple(int(x) // g for x in n)
    s = next((x for x in n if x), 1)
    return tuple(-x for x in n) if s < 0 else n


def lin3(a, b, c, d=0, rhs='0'):
    s = ''
    for k, v in ((a, 'x'), (b, 'y'), (c, 'z'), (d, '')):
        k = F(k)
        if k == 0:
            continue
        A = abs(k)
        t = (num(A) if (A != 1 or not v) else '') + v
        s += ('-' if k < 0 else ('+' if s else '')) + t
    return (s or '0') + '=' + rhs


def plane(n, d):
    return lin3(n[0], n[1], n[2], d)


def plane_through(n, M):
    return plane(n, -dot(n, M))


def term(v, a):
    """x−a dạng gọn"""
    a = F(a)
    return v if a == 0 else '%s%s%s' % (v, '-' if a > 0 else '+', num(abs(a)))


def coef_t(base, k):
    k = F(k); base = F(base)
    if k == 0:
        return num(base)
    kt = ('' if abs(k) == 1 else num(abs(k))) + 't'
    if base == 0:
        return ('-' if k < 0 else '') + kt
    return num(base) + ('-' if k < 0 else '+') + kt


def param(M, u):
    return r'\left\{\begin{array}{l}x=%s\\ y=%s\\ z=%s\end{array}\right.' % tuple(coef_t(M[i], u[i]) for i in range(3))


def canon(M, u):
    return '='.join(r'\dfrac{%s}{%s}' % (term(v, M[i]), num(u[i])) for i, v in enumerate('xyz'))


def nzv(r, lo=-4, hi=4):
    return tuple(nz(r, lo, hi) for _ in range(3))


def qn(r, k=1):
    t = pick(r, QD); a = list(t[:3]); r.shuffle(a)
    return tuple(x * pick(r, [1, -1]) * k for x in a), t[3] * k


# =====================================================================
# Bài 14. Phương trình mặt phẳng
# =====================================================================
@lesson('g12-coord-03')
def _b14():
    def i1(r):
        n = rp(r, -6, 6, False); d = r.randint(-9, 9)
        if n.count(0) > 1:
            return i1(r)
        w = [(n[0], n[1], -n[2]) if n[2] else (n[0], -n[1], n[2]), (n[1], n[0], n[2]), (n[0], n[1], d), (-n[0], n[1], n[2]) if n[0] else (n[0], n[1] + 1, n[2])]
        return mcq(r, r'Trong không gian \(Oxyz\), một vectơ pháp tuyến của mặt phẳng \((P): %s\) là' % plane(n, d), r'\(\vec n=%s\)' % P3(n),
                   [r'\(\vec n=%s\)' % P3(x) for x in w], r'Mặt phẳng \(ax+by+cz+d=0\) có vectơ pháp tuyến \((a;b;c)=%s\).' % P3(n), 'NB')

    def i2(r):
        n = nzv(r, -4, 4); M = rp(r, -4, 4, False); d = -dot(n, M)
        bad = []
        while len(bad) < 3:
            X = rp(r, -4, 4, False)
            if dot(n, X) + d and X not in bad:
                bad.append(X)
        return mcq(r, r'Trong không gian \(Oxyz\), điểm nào sau đây thuộc mặt phẳng \((P): %s\)?' % plane(n, d), r'\(%s\)' % P3(M), [r'\(%s\)' % P3(x) for x in bad],
                   r'Thay toạ độ vào phương trình: chỉ \(%s\) thoả mãn.' % P3(M), 'NB')

    def i3(r):
        n = nzv(r, -5, 5); M = rp(r, -5, 5, False)
        good = plane_through(n, M)
        w = [plane(n, dot(n, M)) if dot(n, M) else plane(n, 1), plane_through(M, n) if all(M) else plane(n, -dot(n, M) + 2), plane(n, -dot(n, M) + 1)]
        return mcq(r, r'Trong không gian \(Oxyz\), mặt phẳng đi qua \(M%s\) và có vectơ pháp tuyến \(\vec n=%s\) có phương trình là' % (P3(M), P3(n)), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'\(%d(x%s)%+d(y%s)%+d(z%s)=0\Leftrightarrow %s\).' % (n[0], '%+d' % -M[0], n[1], '%+d' % -M[1], n[2], '%+d' % -M[2], good), 'NB')

    def i4(r):
        k = r.randint(0, 1); M = rp(r, -6, 6)
        if k == 0:
            nm = pick(r, ['Oxy', 'Oyz', 'Oxz']); good = {'Oxy': 'z=0', 'Oyz': 'x=0', 'Oxz': 'y=0'}[nm]
            return mcq(r, r'Trong không gian \(Oxyz\), phương trình mặt phẳng \((%s)\) là' % nm, r'\(%s\)' % good, [r'\(%s\)' % x for x in ('x=0', 'y=0', 'z=0', 'x+y+z=0') if x != good],
                       r'Mặt phẳng \((%s)\) gồm các điểm có toạ độ còn lại bằng 0.' % nm, 'NB')
        i = r.randint(0, 2); nm = ['Oyz', 'Oxz', 'Oxy'][i]; v = 'xyz'[i]
        good = '%s%s=0' % (v, '%+d' % -M[i])
        w = ['%s%s=0' % ('xyz'[j], '%+d' % -M[j]) for j in range(3) if j != i] + ['%s%s=0' % (v, '%+d' % M[i])]
        return mcq(r, r'Trong không gian \(Oxyz\), mặt phẳng đi qua \(M%s\) và song song với mặt phẳng \((%s)\) có phương trình' % (P3(M), nm), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'Mặt phẳng song song với \((%s)\) có dạng \(%s=a\); qua \(M\) nên \(%s=%d\).' % (nm, v, v, M[i]), 'NB')

    def i5(r):
        n, L = qn(r); M = rp(r, -5, 5); h = r.randint(1, 4)
        d = -dot(n, M) + pick(r, [1, -1]) * h * L
        return mnum(r, h, [h * L, F(h, L) if h % L else h + 1, h + 1, F(abs(dot(n, M) + d), L * L)], r'Trong không gian \(Oxyz\), khoảng cách từ điểm \(M%s\) đến mặt phẳng \((P): %s\) bằng' % (P3(M), plane(n, d)),
                    r'\(d=\dfrac{|%d|}{\sqrt{%d}}=\dfrac{%d}{%d}=%d\).' % (dot(n, M) + d, L * L, h * L, L, h), 'NB')

    def i6(r):
        n = nzv(r, -4, 4); d = r.randint(-9, 9); k = pick(r, [1, 2, -1, 3])
        good = plane(tuple(k * x for x in n), k * d + nz(r, -5, 5))
        w = [plane((n[0], n[1], -n[2]), d), plane((n[1], n[0], n[2]), d + 1) if n[0] != n[1] else plane((n[0], -n[1], n[2]), d), plane((n[0] * 2, n[1], n[2]), d)]
        return mcq(r, r'Trong không gian \(Oxyz\), mặt phẳng nào sau đây song song với mặt phẳng \((P): %s\)?' % plane(n, d), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'Hai mặt phẳng song song khi hai vectơ pháp tuyến cùng phương và không trùng nhau.', 'NB')

    def i7(r):
        n = nzv(r, -4, 4)
        while True:
            p = cross(n, nzv(r, -2, 2))
            if any(p):
                p = red(p)
                break
        ws = []
        while len(ws) < 3:
            q = nzv(r, -4, 4)
            if dot(q, n) and q not in ws:
                ws.append(q)
        return mcq(r, r'Trong không gian \(Oxyz\), mặt phẳng nào sau đây vuông góc với mặt phẳng \((P): %s\)?' % plane(n, r.randint(-5, 5)), r'\(%s\)' % plane(p, r.randint(-6, 6)), [r'\(%s\)' % plane(q, r.randint(-6, 6)) for q in ws],
                   r'Hai mặt phẳng vuông góc khi tích vô hướng hai vectơ pháp tuyến bằng 0: \(%s\cdot%s=0\).' % (P3(n), P3(p)), 'NB')

    def i8(r):
        a, b, c = nz(r, -6, 6), nz(r, -6, 6), nz(r, -6, 6)
        good = r'\dfrac{x}{%d}+\dfrac{y}{%d}+\dfrac{z}{%d}=1' % (a, b, c)
        w = [r'\dfrac{x}{%d}+\dfrac{y}{%d}+\dfrac{z}{%d}=0' % (a, b, c), r'\dfrac{x}{%d}+\dfrac{y}{%d}+\dfrac{z}{%d}=1' % (b, a, c) if a != b else r'\dfrac{x}{%d}+\dfrac{y}{%d}+\dfrac{z}{%d}=1' % (-a, b, c), r'%sx%+dy%+dz=1' % (a, b, c)]
        return mcq(r, r'Trong không gian \(Oxyz\), mặt phẳng đi qua ba điểm \(A(%d;0;0)\), \(B(0;%d;0)\), \(C(0;0;%d)\) có phương trình là' % (a, b, c), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   'Phương trình mặt phẳng theo đoạn chắn.', 'NB')

    def three(r):
        while True:
            A, B, C = rp(r, -4, 4, False), rp(r, -4, 4, False), rp(r, -4, 4, False)
            n = cross(sub(B, A), sub(C, A))
            if any(n):
                return A, B, C, red(n)

    def i9(r):
        A, B, C, n = three(r)
        d = -dot(n, A)
        w = [plane(n, -d) if d else plane(n, 3), plane((n[0], n[1], -n[2]) if n[2] else (n[0], -n[1], n[2]), d), plane((n[1], n[0], n[2]), d) if n[0] != n[1] else plane((n[0], n[1], n[2] + 1), d)]
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\), \(C%s\). Phương trình mặt phẳng \((ABC)\) là' % (P3(A), P3(B), P3(C)), r'\(%s\)' % plane(n, d), [r'\(%s\)' % x for x in w],
                   r'\(\overrightarrow{AB}=%s,\ \overrightarrow{AC}=%s\), \(\left[\overrightarrow{AB},\overrightarrow{AC}\right]\) cùng phương với \(\vec n=%s\); \((ABC): %s\).' % (P3(sub(B, A)), P3(sub(C, A)), P3(n), plane(n, d)), 'TH')

    def i10(r):
        n = nzv(r, -5, 5); M = rp(r, -5, 5); d0 = r.randint(-9, 9)
        d = -dot(n, M)
        if d == d0:
            return i10(r)
        w = [plane(n, -d) if d else plane(n, 2), plane(n, d0), plane(M, -dot(M, n)) if all(M) else plane(n, d + 1)]
        return mcq(r, r'Trong không gian \(Oxyz\), mặt phẳng đi qua \(M%s\) và song song với \((P): %s\) có phương trình' % (P3(M), plane(n, d0)), r'\(%s\)' % plane(n, d), [r'\(%s\)' % x for x in w],
                   r'Mặt phẳng cần tìm có vectơ pháp tuyến \(%s\) và đi qua \(M\).' % P3(n), 'TH')

    def i11(r):
        n, L = qn(r); d1 = r.randint(-20, 20); h = r.randint(1, 5); k = pick(r, [1, 2])
        d2 = d1 + pick(r, [1, -1]) * h * L
        return mnum(r, h, [h * L, abs(d1 - d2), F(h, 2) if h > 1 else 2, h + 1], r'Trong không gian \(Oxyz\), khoảng cách giữa hai mặt phẳng \((P): %s\) và \((Q): %s\) bằng' % (plane(n, d1), plane(tuple(k * x for x in n), k * d2)),
                    r'Viết \((Q): %s\); khoảng cách \(\dfrac{|%d-(%d)|}{%d}=%d\).' % (plane(n, d2), d1, d2, L, h), 'TH')

    def i12(r):
        A = rp(r, -5, 5, False); u = tuple(2 * x for x in nzv(r, -3, 3)); B = add(A, u)
        Mm = tuple((a + b) // 2 for a, b in zip(A, B)); n = red(u)
        good = plane_through(n, Mm)
        w = [plane_through(n, A), plane_through(n, B), plane_through(Mm, n) if all(Mm) else plane(n, -dot(n, Mm) + 1)]
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\). Mặt phẳng trung trực của đoạn \(AB\) có phương trình' % (P3(A), P3(B)), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'Đi qua trung điểm \(%s\), vectơ pháp tuyến cùng phương \(\overrightarrow{AB}\): \(%s\).' % (P3(Mm), good), 'TH')

    def ii1(r):
        A = rp(r, -4, 4, False); u, v = nzv(r, -3, 3), nzv(r, -3, 3)
        n = cross(u, v)
        if not any(n):
            return ii1(r)
        n = red(n); d = -dot(n, A)
        Mm = add(A, add(u, v)); k = r.randint(1, 9)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        Mx = Mm if oc else add(Mm, (0, 0, 1)) if n[2] else add(Mm, (1, 0, 0))
        return tf(r'Trong không gian \(Oxyz\), cho điểm \(A%s\) và hai vectơ \(\vec u=%s\), \(\vec v=%s\). Mặt phẳng \((\alpha)\) đi qua \(A\) và nhận \(\vec u,\vec v\) làm cặp vectơ chỉ phương.' % (P3(A), P3(u), P3(v)), [
            (r'Một vectơ pháp tuyến của \((\alpha)\) là \(%s\).' % P3(n if oa else (n[0], n[1], -n[2]) if n[2] else (n[0] + 1, n[1], n[2])), oa, 'NB'),
            (r'\((\alpha): %s\).' % plane(n, d if ob else d + 1), ob, 'NB'),
            (r'\((\alpha)\) đi qua điểm \(M%s\).' % P3(Mx), oc, 'TH'),
            (r'Khoảng cách từ gốc toạ độ \(O\) đến \((\alpha)\) bằng \(%s\).' % (r'\dfrac{%d}{\sqrt{%d}}' % (abs(d), norm2(n)) if od else r'\dfrac{%d}{\sqrt{%d}}' % (abs(d) + 1, norm2(n))), od, 'VD')],
            r'\(\vec n=[\vec u,\vec v]\) cùng phương \(%s\); \((\alpha): %s\); \(d(O,(\alpha))=\dfrac{%d}{\sqrt{%d}}\).' % (P3(n), plane(n, d), abs(d), norm2(n)))

    def ii2(r):
        n, L = qn(r); d1 = r.randint(-15, 15); k = pick(r, [2, 3]); h = r.randint(1, 3)
        d2 = d1 + pick(r, [1, -1]) * h * L
        Mm = None
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        mid2 = d1 + d2
        return tf(r'Trong không gian \(Oxyz\), cho hai mặt phẳng \((P): %s\) và \((Q): %s\).' % (plane(n, d1), plane(tuple(k * x for x in n), k * d2)), [
            (r'Các vectơ pháp tuyến của \((P)\) và \((Q)\) cùng phương.', True if oa else True, 'NB'),
            (r'\((P)\) và \((Q)\) %s.' % ('song song với nhau' if ob else 'vuông góc với nhau'), ob, 'NB'),
            (r'Khoảng cách giữa \((P)\) và \((Q)\) bằng \(%d\).' % (h if oc else h * L), oc, 'TH'),
            (r'Mặt phẳng cách đều \((P)\) và \((Q)\) có phương trình \(%s\).' % plane(tuple(2 * x for x in n), mid2 if od else mid2 + 2), od, 'VD')],
            r'\((Q): %s\); \(d=\dfrac{|%d-(%d)|}{%d}=%d\); mặt phẳng cách đều: \(%s\).' % (plane(n, d2), d1, d2, L, h, plane(tuple(2 * x for x in n), mid2)))

    def ii3(r):
        A, B, C, n = three(r)
        d = -dot(n, A)
        bc = red(sub(C, B))
        e = cross((1, 0, 0), C)
        if not any(e) or not any(bc):
            return ii3(r)
        e = red(e)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\), \(C%s\).' % (P3(A), P3(B), P3(C)), [
            (r'Phương trình mặt phẳng \((ABC)\) là \(%s\).' % plane(n, d if oa else -d if d else 2), oa, 'NB'),
            (r'Mặt phẳng qua \(A\) và vuông góc với \(BC\) có phương trình \(%s\).' % plane_through(bc if ob else (bc[0], bc[1], -bc[2]) if bc[2] else (bc[0], bc[1] + 1, bc[2]), A), ob, 'NB'),
            (r'Điểm \(D%s\) thuộc mặt phẳng \((ABC)\).' % P3(add(A, add(sub(B, A), sub(C, A))) if oc else add(add(A, add(sub(B, A), sub(C, A))), (0, 0, 1) if n[2] else (1, 0, 0))), oc, 'TH'),
            (r'Mặt phẳng chứa trục \(Ox\) và đi qua \(C\) có phương trình \(%s\).' % plane(e if od else (e[0], e[1], -e[2]) if e[2] else (e[0], -e[1], e[2]), 0), od, 'VD')],
            r'\((ABC): %s\); mặt phẳng qua \(A\) vuông góc \(BC\): \(%s\); mặt phẳng chứa \(Ox\) và \(C\) có vectơ pháp tuyến \([\vec i,\overrightarrow{OC}]\): \(%s\).' % (plane(n, d), plane_through(bc, A), plane(e, 0)))

    def ii4(r):
        a, b = pick(r, [4, 5, 6, 8]), pick(r, [3, 4, 5, 6]); h1, h2 = r.randint(3, 4), r.randint(5, 6)
        # mái che phẳng qua A(0;0;h1), B(a;0;h1), C(0;b;h2): n = (0, h2−h1, −b)·...
        A, B, C = (0, 0, h1), (a, 0, h1), (0, b, h2)
        n = red(cross(sub(B, A), sub(C, A))); d = -dot(n, A)
        y0 = pick(r, [x for x in range(1, b)])
        z0 = F(-(d + n[1] * y0), n[2])
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        P = (r.randint(1, a - 1), y0, 0)
        dist = F(abs(dot(n, P) + d), 1) / F(math.isqrt(norm2(n))) if math.isqrt(norm2(n)) ** 2 == norm2(n) else None
        return tf(r'Một mái che phẳng được đặt trong hệ trục \(Oxyz\) (đơn vị: mét, mặt đất là \((Oxy)\)), đi qua ba điểm \(A%s\), \(B%s\), \(C%s\).' % (P3(A), P3(B), P3(C)), [
            (r'\(\overrightarrow{AB}=%s\).' % P3(sub(B, A) if oa else sub(A, B)), oa, 'NB'),
            (r'Một vectơ pháp tuyến của mái che là \(%s\).' % P3(n if ob else (n[0], n[1], -n[2])), ob, 'NB'),
            (r'Phương trình mặt phẳng chứa mái che là \(%s\).' % plane(n, d if oc else d + 1), oc, 'TH'),
            (r'Tại vị trí có hình chiếu trên mặt đất là \((%d;%d;0)\), mái che cao \(%s\) m so với mặt đất.' % (P[0], y0, D(z0) if od else D(z0 + F(1, 2))), od, 'VD')],
            r'\(\vec n=[\overrightarrow{AB},\overrightarrow{AC}]\) cùng phương \(%s\); mái: \(%s\); thay \(y=%d\) được \(z=%s\).' % (P3(n), plane(n, d), y0, D(z0)))

    def iii1(r):
        while True:
            A, B = rp(r, -5, 5, False), rp(r, -5, 5, False)
            u = sub(B, A)
            if u[0] and u[1] % u[0] == 0 and u[2] % u[0] == 0:
                break
        n = (1, u[1] // u[0], u[2] // u[0]); d = -dot(n, A)
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\). Mặt phẳng đi qua \(A\) và vuông góc với \(AB\) có dạng \(x+by+cz+d=0\). Tính \(b+c+d\).' % (P3(A), P3(B)), n[1] + n[2] + d,
                     r'Vectơ pháp tuyến \(%s\); phương trình \(%s\); \(b+c+d=%d\).' % (P3(n), plane(n, d), n[1] + n[2] + d), 'TH')

    def iii2(r):
        n = nzv(r, -5, 5); M = rp(r, -6, 6); d = r.randint(-9, 9)
        v = abs(dot(n, M) + d) / math.sqrt(norm2(n))
        if v == 0:
            return iii2(r)
        return sh(r'Trong không gian \(Oxyz\), tính khoảng cách từ \(M%s\) đến mặt phẳng \((P): %s\)' % (P3(M), plane(n, d)), v,
                  r'\(d=\dfrac{%d}{\sqrt{%d}}\approx %s\).' % (abs(dot(n, M) + d), norm2(n), D(v)), 'TH')

    def iii3(r):
        n = nzv(r, -4, 4); k = r.randint(0, 1)
        if k:
            t = pick(r, [2, 3, -2]); mm = t * n[2]
            return short(r'Trong không gian \(Oxyz\), tìm \(m\) để mặt phẳng \((P): %s\) song song với \((Q): %s\).' % (plane(n, r.randint(-5, 5)), lin3(t * n[0], t * n[1], 1, 0).replace('z=0', 'mz%s=0' % '%+d' % r.randint(10, 20)) if False else
                                                                                                                   r'%s' % (lin3(t * n[0], t * n[1], 0, 0)[:-2] + '+mz%+d=0' % r.randint(30, 40))), mm,
                         r'Cần \(\dfrac{%d}{%d}=\dfrac{%d}{%d}=\dfrac{m}{%d}\Rightarrow m=%d\).' % (t * n[0], n[0], t * n[1], n[1], n[2], mm), 'TH')
        b, c = nz(r, -4, 4), nz(r, -4, 4)
        s = n[1] * b + n[2] * c
        if s % n[0]:
            return iii3(r)
        mm = -s // n[0]
        return short(r'Trong không gian \(Oxyz\), tìm \(m\) để mặt phẳng \((P): %s\) vuông góc với \((Q): mx%+dy%+dz+1=0\).' % (plane(n, r.randint(-5, 5)), b, c), mm,
                     r'\(%dm%+d=0\Leftrightarrow m=%d\).' % (n[0], s, mm), 'TH')

    def iii4(r):
        A, B, C, n = three(r)
        if n[0] == 0 or any(x % n[0] for x in n):
            return iii4(r)
        nn = tuple(x // n[0] for x in n); d = -dot(nn, A)
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\), \(C%s\). Mặt phẳng \((ABC)\) có phương trình \(x+by+cz+d=0\). Tính \(b+c+d\).' % (P3(A), P3(B), P3(C)), nn[1] + nn[2] + d,
                     r'\((ABC): %s\Rightarrow b+c+d=%d\).' % (plane(nn, d), nn[1] + nn[2] + d), 'TH')

    def iii5(r):
        n, L = qn(r); A = rp(r, -5, 5); h = r.randint(1, 4)
        s = -2 * dot(n, A)
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\). Các mặt phẳng \((Q): %s\) cách \(A\) một khoảng bằng \(%d\). Tính tổng các giá trị của \(d\).' % (P3(A), lin3(n[0], n[1], n[2], 0).replace('=0', '+d=0'), h), s,
                     r'\(\dfrac{|%d+d|}{%d}=%d\Leftrightarrow d=%d\pm %d\); tổng \(%d\).' % (dot(n, A), L, h, -dot(n, A), h * L, s), 'VD')

    def iii6(r):
        a, b = pick(r, [6, 8, 10]), pick(r, [4, 5, 6]); h1, h2 = r.randint(3, 4), r.randint(5, 7)
        A, B, C = (0, 0, h1), (a, 0, h1), (0, b, h2)
        n = red(cross(sub(B, A), sub(C, A))); d = -dot(n, A)
        L = (r.randint(1, a - 1), r.randint(1, b - 1), F(1, 2) * pick(r, [2, 3, 4]))
        v = abs(dot(n, L) + d) / math.sqrt(norm2(n))
        return sh(r'Trong hệ trục \(Oxyz\) (đơn vị: mét, mặt sàn là \((Oxy)\)), một mái che phẳng đi qua \(A%s\), \(B%s\), \(C%s\). Một bóng đèn đặt tại \(L%s\). Tính khoảng cách từ bóng đèn đến mái che (mét)' % (P3(A), P3(B), P3(C), P3(L)), v,
                  r'Mái: \(%s\); \(d=\dfrac{|%s|}{\sqrt{%d}}\approx %s\).' % (plane(n, d), num(dot(n, L) + d), norm2(n), D(v)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 15. Phương trình đường thẳng trong không gian
# =====================================================================
@lesson('g12-coord-04')
def _b15():
    def i1(r):
        M, u = rp(r, -5, 5, False), rp(r, -4, 4, False)
        if not any(u) or u.count(0) > 1:
            return i1(r)
        w = [M, (u[0], u[1], -u[2]) if u[2] else (u[0], -u[1], u[2]) if u[1] else (-u[0], u[1] + 1, u[2]), add(M, u)]
        return mcq(r, r'Trong không gian \(Oxyz\), một vectơ chỉ phương của đường thẳng \(d: %s\) là' % param(M, u), r'\(\vec u=%s\)' % P3(u), [r'\(\vec u=%s\)' % P3(x) for x in w],
                   r'Hệ số của \(t\) cho vectơ chỉ phương \(%s\).' % P3(u), 'NB')

    def i2(r):
        M, u = rp(r, -5, 5, False), nzv(r, -5, 5)
        w = [M, tuple(-x for x in M) if any(M) else (1, 1, 1), (u[1], u[0], u[2])]
        return mcq(r, r'Trong không gian \(Oxyz\), một vectơ chỉ phương của đường thẳng \(d: %s\) là' % canon(M, u), r'\(\vec u=%s\)' % P3(u), [r'\(\vec u=%s\)' % P3(x) for x in w],
                   r'Các mẫu số cho vectơ chỉ phương \(%s\).' % P3(u), 'NB')

    def i3(r):
        M, u = rp(r, -5, 5, False), nzv(r, -4, 4)
        kk = pick(r, [0, 1, -1]); good = add(M, tuple(kk * x for x in u))
        bad = [tuple(-x for x in M), u, add(M, (u[0], u[1], u[2] + 1))]
        bad = [b for b in bad if b != good]
        return mcq(r, r'Trong không gian \(Oxyz\), điểm nào sau đây thuộc đường thẳng \(d: %s\)?' % canon(M, u), r'\(%s\)' % P3(good), [r'\(%s\)' % P3(b) for b in bad] + [r'\(%s\)' % P3(add(u, (1, 0, 0)))],
                   r'Điểm \(%s\) thoả mãn các tỉ số bằng nhau.' % P3(good), 'NB')

    def i4(r):
        M, u = rp(r, -5, 5, False), nzv(r, -4, 4)
        good = param(M, u)
        w = [param(u, M) if all(M) else param(M, (u[0], u[1], -u[2])), param(tuple(-x for x in M), u) if any(M) else param(M, (u[1], u[0], u[2])), param(M, (u[0], u[1], -u[2]))]
        return mcq(r, r'Trong không gian \(Oxyz\), đường thẳng đi qua \(M%s\) và có vectơ chỉ phương \(\vec u=%s\) có phương trình tham số là' % (P3(M), P3(u)), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'Phương trình tham số \(x=x_0+at,\ y=y_0+bt,\ z=z_0+ct\).', 'NB')

    def i5(r):
        A, B = rp(r, -5, 5, False), rp(r, -5, 5, False)
        u = sub(B, A)
        if not any(u):
            return i5(r)
        w = [add(A, B), A, tuple(F(a + b, 2) for a, b in zip(A, B))]
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\). Một vectơ chỉ phương của đường thẳng \(AB\) là' % (P3(A), P3(B)), r'\(%s\)' % P3(u), [r'\(%s\)' % P3(x) for x in w],
                   r'\(\overrightarrow{AB}=%s\).' % P3(u), 'NB')

    def i6(r):
        n = nzv(r, -5, 5); M = rp(r, -5, 5, False)
        good = canon(M, n)
        w = [canon(M, (n[1], n[0], n[2])) if n[0] != n[1] else canon(M, (n[0], -n[1], n[2])), canon(n, M) if all(M) else canon(M, (n[0], n[1], -n[2])), canon(M, (-n[0], n[1], n[2]))]
        return mcq(r, r'Trong không gian \(Oxyz\), đường thẳng đi qua \(M%s\) và vuông góc với mặt phẳng \((P): %s\) có phương trình' % (P3(M), plane(n, r.randint(-6, 6))), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'Vectơ chỉ phương của đường thẳng là vectơ pháp tuyến \(%s\) của \((P)\).' % P3(n), 'NB')

    def i7(r):
        M, u = rp(r, -4, 4, False), nzv(r, -3, 3); k = pick(r, [2, -1, 3, -2])
        N = add(M, (1, 0, 0)) if u[1] or u[2] else add(M, (0, 1, 0))
        good = canon(N, tuple(k * x for x in u))
        ws = []
        while len(ws) < 3:
            v = nzv(r, -3, 3)
            if any(cross(u, v)) and canon(N, v) not in ws:
                ws.append(canon(N, v))
        return mcq(r, r'Trong không gian \(Oxyz\), đường thẳng nào sau đây song song với \(d: %s\)?' % canon(M, u), r'\(%s\)' % good, [r'\(%s\)' % x for x in ws],
                   r'Hai đường thẳng song song có vectơ chỉ phương cùng phương và không có điểm chung.', 'NB')

    def i8(r):
        M, u = rp(r, -5, 5, False), rp(r, -4, 4, False); t0 = nz(r, -3, 3)
        if not any(u):
            return i8(r)
        P = add(M, tuple(t0 * x for x in u))
        w = [add(M, tuple(-t0 * x for x in u)), add(M, u), add(u, tuple(t0 * x for x in M))]
        return mcq(r, r'Trong không gian \(Oxyz\), cho đường thẳng \(d: %s\). Điểm thuộc \(d\) ứng với \(t=%d\) là' % (param(M, u), t0), r'\(%s\)' % P3(P), [r'\(%s\)' % P3(x) for x in w],
                   r'Thay \(t=%d\): \(%s\).' % (t0, P3(P)), 'NB')

    def inter(r):
        while True:
            M, u, n = rp(r, -4, 4, False), nzv(r, -3, 3), nzv(r, -3, 3)
            if dot(n, u):
                t0 = nz(r, -3, 3); P = add(M, tuple(t0 * x for x in u)); d = -dot(n, P)
                return M, u, n, d, t0, P

    def i9(r):
        M, u, n, d, t0, P = inter(r)
        w = [M, add(M, tuple(-t0 * x for x in u)), add(P, u)]
        return mcq(r, r'Trong không gian \(Oxyz\), toạ độ giao điểm của đường thẳng \(d: %s\) và mặt phẳng \((P): %s\) là' % (param(M, u), plane(n, d)), r'\(%s\)' % P3(P), [r'\(%s\)' % P3(x) for x in w],
                   r'Thay \(x,y,z\) theo \(t\) vào \((P)\): \(%dt%+d=0\Rightarrow t=%d\); giao điểm \(%s\).' % (dot(n, u), dot(n, M) + d, t0, P3(P)), 'TH')

    def two_lines(r, kind):
        M1, u = rp(r, -4, 4, False), nzv(r, -3, 3)
        if kind == 'ss':
            return M1, u, add(M1, (1, 0, 0) if u[1] or u[2] else (0, 1, 0)), tuple(2 * x for x in u)
        if kind == 'trùng':
            return M1, u, add(M1, u), tuple(-x for x in u)
        while True:
            v = nzv(r, -3, 3)
            if any(cross(u, v)):
                break
        if kind == 'cắt':
            kk = nz(r, -2, 2); P = add(M1, tuple(kk * x for x in u))
            return M1, u, add(P, v), v
        while True:
            M2 = rp(r, -4, 4, False)
            if dot(cross(u, v), sub(M2, M1)):
                return M1, u, M2, v

    def i10(r):
        kind = pick(r, ['ss', 'trùng', 'cắt', 'chéo'])
        M1, u, M2, v = two_lines(r, kind)
        name = {'ss': 'song song', 'trùng': 'trùng nhau', 'cắt': 'cắt nhau', 'chéo': 'chéo nhau'}
        if kind in ('ss', 'trùng') and any(cross(sub(M2, M1), u)) == (kind == 'trùng'):
            return i10(r)
        return mcq(r, r'Trong không gian \(Oxyz\), vị trí tương đối của hai đường thẳng \(d_1: %s\) và \(d_2: %s\) là' % (canon(M1, u), canon(M2, v)), name[kind], [name[k] for k in name if k != kind],
                   r'Xét \(\vec u_1=%s,\ \vec u_2=%s\) và \(\overrightarrow{M_1M_2}=%s\): hai đường thẳng %s.' % (P3(u), P3(v), P3(sub(M2, M1)), name[kind]), 'TH')

    def i11(r):
        M, u = rp(r, -5, 5, False), nzv(r, -4, 4); A = rp(r, -5, 5, False)
        good = canon(A, u)
        w = [canon(M, u), canon(A, (u[0], u[1], -u[2])), canon(u, A) if all(A) else canon(A, (u[1], u[0], u[2]))]
        return mcq(r, r'Trong không gian \(Oxyz\), đường thẳng đi qua \(A%s\) và song song với \(d: %s\) có phương trình' % (P3(A), canon(M, u)), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   r'Đường thẳng cần tìm đi qua \(A\), có vectơ chỉ phương \(%s\).' % P3(u), 'TH')

    def i12(r):
        n = nzv(r, -4, 4); k = r.randint(0, 1)
        if k:   # d ⊥ (P): u = (a, b, m) cùng phương n
            t = pick(r, [1, 2, -1]); mm = t * n[2]
            return mnum(r, mm, [-mm, n[2], mm + 1], r'Trong không gian \(Oxyz\), tìm \(m\) để đường thẳng \(d: %s\) vuông góc với mặt phẳng \((P): %s\).' % (canon((1, 0, -2), (t * n[0], t * n[1], 'm')).replace(r'\dfrac{z+2}{m}', r'\dfrac{z+2}{m}') if False else
                                                                                                                                                   r'\dfrac{x-1}{%d}=\dfrac{y}{%d}=\dfrac{z+2}{m}' % (t * n[0], t * n[1]), plane(n, r.randint(-5, 5))),
                        r'\(\vec u\) cùng phương \(\vec n\Rightarrow m=%d\).' % mm, 'TH')
        b, c = nz(r, -4, 4), nz(r, -4, 4); s = n[1] * b + n[2] * c
        if s % n[0]:
            return i12(r)
        mm = -s // n[0]
        return mnum(r, mm, [-mm if mm else 1, mm + 1, mm - 2], r'Trong không gian \(Oxyz\), tìm \(m\) để đường thẳng \(d: \dfrac{x+3}{m}=\dfrac{y-1}{%d}=\dfrac{z}{%d}\) song song với mặt phẳng \((P): %s\).' % (b, c, plane(n, 100)),
                    r'Cần \(\vec u\cdot\vec n=0\): \(%dm%+d=0\Rightarrow m=%d\) (kiểm tra điểm \((-3;1;0)\notin(P)\)).' % (n[0], s, mm), 'TH')

    def ii1(r):
        M, u = rp(r, -5, 5, False), nzv(r, -3, 3)
        t0 = F(-M[2], u[2])
        Z = tuple(M[i] + t0 * u[i] for i in range(3))
        n2 = tuple(2 * x for x in u)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho đường thẳng \(d: %s\).' % param(M, u), [
            (r'Một vectơ chỉ phương của \(d\) là \(%s\).' % P3(u if oa else M), oa or u == M, 'NB'),
            (r'Điểm \(%s\) thuộc \(d\).' % P3(add(M, u) if ob else add(M, (u[0], u[1], u[2] + 1))), ob, 'NB'),
            (r'Giao điểm của \(d\) với mặt phẳng \((Oxy)\) là \(%s\).' % P3(Z if oc else (Z[0], Z[1], 1)), oc, 'TH'),
            (r'Đường thẳng \(d\) vuông góc với mặt phẳng \((Q): %s\).' % plane(n2 if od else (n2[0], n2[1], -n2[2]), 7), od, 'VD')],
            r'\(\vec u=%s\); \(z=0\Leftrightarrow t=%s\), giao điểm \(%s\); \(d\perp(Q)\) khi \(\vec u\) cùng phương với vectơ pháp tuyến của \((Q)\).' % (P3(u), num(t0), P3(Z)))

    def ii2(r):
        kind = pick(r, ['ss', 'cắt', 'chéo'])
        M1, u, M2, v = two_lines(r, kind)
        par = not any(cross(u, v))
        on = not any(cross(sub(M2, M1), u))
        name = {'ss': 'song song', 'cắt': 'cắt nhau', 'chéo': 'chéo nhau'}[kind]
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        alt = 'chéo nhau' if kind != 'chéo' else 'cắt nhau'
        return tf(r'Trong không gian \(Oxyz\), cho \(d_1: %s\) và \(d_2: %s\).' % (param(M1, u), param(M2, v)), [
            (r'Vectơ chỉ phương của \(d_2\) là \(%s\).' % P3(v if oa else M2), oa or v == M2, 'NB'),
            (r'Hai vectơ chỉ phương của \(d_1\) và \(d_2\) cùng phương.', par if ob else par, 'NB'),
            (r'Điểm \(%s\) thuộc \(d_1\).' % P3(M2), on, 'TH'),
            (r'\(d_1\) và \(d_2\) %s.' % (name if od else alt), od, 'VD')],
            r'\(\vec u_1=%s,\ \vec u_2=%s\), \(\overrightarrow{M_1M_2}=%s\); hai đường thẳng %s.' % (P3(u), P3(v), P3(sub(M2, M1)), name))

    def ii3(r):
        M, u, n, d, t0, P = inter(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho đường thẳng \(d: %s\) và mặt phẳng \((P): %s\).' % (param(M, u), plane(n, d)), [
            (r'\(\vec u_d\cdot\vec n_P=%d\).' % (dot(n, u) if oa else dot(n, u) + 1), oa, 'NB'),
            (r'Đường thẳng \(d\) %s mặt phẳng \((P)\).' % ('cắt' if ob else 'song song với'), ob, 'NB'),
            (r'Giao điểm của \(d\) và \((P)\) là \(%s\).' % P3(P if oc else M), oc or P == M, 'TH'),
            (r'Đường thẳng đi qua giao điểm và vuông góc với \((P)\) có phương trình \(%s\).' % param(P, n if od else u), od or not any(cross(n, u)), 'VD')],
            r'\(\vec u\cdot\vec n=%d\neq 0\) nên \(d\) cắt \((P)\) tại \(%s\) (ứng với \(t=%d\)).' % (dot(n, u), P3(P), t0))

    def ii4(r):
        A = (r.randint(-50, 50), r.randint(-50, 50), r.randint(10, 50)); v = nzv(r, -6, 6)
        v = (v[0], v[1], abs(v[2]))
        T = pick(r, [5, 10, 20]); h = A[2] + v[2] * T
        P = add(A, tuple(T * x for x in v))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        sp = math.sqrt(norm2(v))
        return tf(r'Một flycam bay theo đường thẳng, xuất phát từ \(A%s\) (đơn vị: mét). Sau \(t\) giây nó ở vị trí \(M\) thoả mãn \(\overrightarrow{AM}=t\vec v\) với \(\vec v=%s\).' % (P3(A), P3(v)), [
            (r'Vectơ chỉ phương của đường bay là \(%s\).' % P3(v if oa else A), oa, 'NB'),
            (r'Phương trình đường bay là \(%s\).' % param(A, v if ob else (v[0], v[1], -v[2])), ob, 'NB'),
            (r'Sau \(%d\) giây, flycam ở vị trí \(%s\).' % (T, P3(P if oc else add(A, v))), oc, 'TH'),
            (r'Tốc độ của flycam xấp xỉ \(%s\) m/s.' % D(sp if od else sp + 1), od, 'VD')],
            r'Sau \(%d\) giây: \(%s\); tốc độ \(|\vec v|=\sqrt{%d}\approx %s\) m/s.' % (T, P3(P), norm2(v), D(sp)))

    def iii1(r):
        M, u, n, d, t0, P = inter(r)
        return short(r'Trong không gian \(Oxyz\), đường thẳng \(d: %s\) cắt mặt phẳng \((P): %s\) tại \(I(a;b;c)\). Tính \(a+b+c\).' % (canon(M, u), plane(n, d)), sum(P),
                     r'\(I%s\), tổng \(%d\).' % (P3(P), sum(P)), 'TH')

    def iii2(r):
        u = nzv(r, -5, 5); b, c = nz(r, -5, 5), nz(r, -5, 5)
        s = u[1] * b + u[2] * c
        if s % u[0]:
            return iii2(r)
        mm = -s // u[0]
        return short(r'Trong không gian \(Oxyz\), tìm \(m\) để hai đường thẳng \(d_1: %s\) và \(d_2: \dfrac{x}{m}=\dfrac{y+1}{%d}=\dfrac{z-2}{%d}\) vuông góc với nhau.' % (canon((1, 2, 0), u), b, c), mm,
                     r'\(\vec u_1\cdot\vec u_2=%dm%+d=0\Rightarrow m=%d\).' % (u[0], s, mm), 'TH')

    def iii3(r):
        M, u = rp(r, -4, 4, False), nzv(r, -3, 3); t0 = nz(r, -2, 2)
        H = add(M, tuple(t0 * x for x in u))
        while True:
            w = nzv(r, -3, 3)
            if dot(w, u) == 0:
                break
            a, b = nz(r, -3, 3), nz(r, -3, 3)
            if (a * u[0] + b * u[1]) % u[2] == 0:
                w = (a, b, -(a * u[0] + b * u[1]) // u[2])
                break
        A = add(H, w)
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\) và đường thẳng \(d: %s\). Gọi \(H(a;b;c)\) là hình chiếu vuông góc của \(A\) trên \(d\). Tính \(a+b+c\).' % (P3(A), param(M, u)), sum(H),
                     r'\(H\in d\), \(\overrightarrow{AH}\cdot\vec u=0\Rightarrow t=%d\), \(H%s\).' % (t0, P3(H)), 'TH')

    def iii4(r):
        A, B = rp(r, -5, 5, False), rp(r, -5, 5, False)
        u = sub(B, A)
        if u[2] == 0 or u[2] == 0:
            return iii4(r)
        t0 = F(-A[2], u[2]); P = tuple(A[i] + t0 * u[i] for i in range(3))
        v = P[0] + P[1]
        return sh(r'Trong không gian \(Oxyz\), đường thẳng \(AB\) với \(A%s\), \(B%s\) cắt mặt phẳng \((Oxy)\) tại \(M(a;b;0)\). Tính \(a+b\)' % (P3(A), P3(B)), v,
                  r'\(AB: %s\); \(z=0\Leftrightarrow t=%s\), \(M%s\).' % (param(A, u), num(t0), P3(P)), 'TH')

    def iii5(r):
        M, u = rp(r, -4, 4, False), nzv(r, -3, 3); A = rp(r, -5, 5, False)
        c = cross(sub(A, M), u)
        v = math.sqrt(norm2(c) / norm2(u))
        if v < .1:
            return iii5(r)
        return sh(r'Trong không gian \(Oxyz\), tính khoảng cách từ \(A%s\) đến đường thẳng \(d: %s\)' % (P3(A), canon(M, u)), v,
                  r'Gọi \(H\in d\) là hình chiếu của \(A\) trên \(d\): \(\overrightarrow{AH}\cdot\vec u=0\Rightarrow t=%s\) (tham số của \(H\), với \(d\) đi qua \(%s\) và có vectơ chỉ phương \(%s\)); \(AH=\sqrt{%s}\approx %s\).' % (num(F(dot(sub(A, M), u), norm2(u))), P3(M), P3(u), num(F(norm2(c), norm2(u))), D(v)), 'VD')

    def iii6(r):
        A = (r.randint(-30, 30), r.randint(-30, 30), r.randint(80, 150)); v = nzv(r, -5, 5)
        v = (v[0], v[1], -abs(v[2]))
        H = pick(r, [20, 30, 40])
        t = F(A[2] - H, -v[2])
        dist = float(t) * math.sqrt(norm2(v))
        return sh(r'Một flycam hạ độ cao theo đường thẳng từ \(A%s\) với vectơ vận tốc \(\vec v=%s\) (m/s); mặt đất là \((Oxy)\). Tính quãng đường flycam bay được cho đến khi ở độ cao \(%d\) m (mét)' % (P3(A), P3(v), H), dist,
                  r'\(z=%d%dt=%d\Rightarrow t=%s\) giây; quãng đường \(t|\vec v|=%s\sqrt{%d}\approx %s\).' % (A[2], v[2], H, num(t), num(t), norm2(v), D(dist)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 16. Công thức tính góc trong không gian
# =====================================================================
def acute(u, v):
    c = abs(dot(u, v)) / math.sqrt(norm2(u) * norm2(v))
    return math.degrees(math.acos(min(1, c)))


def nice_acute(r, allowed=(30, 45, 60, 90), lo=-3, hi=3, zero_ok=True):
    for _ in range(4000):
        u, v = rp(r, lo, hi, False), rp(r, lo, hi, False)
        if not any(u) or not any(v):
            continue
        g = acute(u, v)
        if abs(g - round(g)) < 1e-7 and round(g) in allowed:
            return u, v, round(g)
    raise ValueError('không tìm được')


COSV = {0: '1', 30: r'\dfrac{\sqrt3}{2}', 45: r'\dfrac{\sqrt2}{2}', 60: r'\dfrac12', 90: '0'}
SINV = {0: '0', 30: r'\dfrac12', 45: r'\dfrac{\sqrt2}{2}', 60: r'\dfrac{\sqrt3}{2}', 90: '1'}
DEG = lambda g: r'%d^\circ' % g


@lesson('g12-coord-05')
def _b16():
    def i1(r):
        return mcq(r, r'Trong không gian \(Oxyz\), cho hai đường thẳng \(\Delta_1,\Delta_2\) có vectơ chỉ phương \(\vec u_1,\vec u_2\). Khi đó \(\cos(\Delta_1,\Delta_2)\) bằng',
                   r'\(\dfrac{|\vec u_1\cdot\vec u_2|}{|\vec u_1|\cdot|\vec u_2|}\)', [r'\(\dfrac{\vec u_1\cdot\vec u_2}{|\vec u_1|+|\vec u_2|}\)', r'\(\dfrac{|\vec u_1\cdot\vec u_2|}{|\vec u_1|}\)', r'\(|\vec u_1|\cdot|\vec u_2|\)'],
                   'Công thức góc giữa hai đường thẳng.', 'NB')

    def i2(r):
        return mcq(r, r'Đường thẳng \(\Delta\) có vectơ chỉ phương \(\vec u\), mặt phẳng \((P)\) có vectơ pháp tuyến \(\vec n\). Khi đó \(\sin(\Delta,(P))\) bằng',
                   r'\(\dfrac{|\vec u\cdot\vec n|}{|\vec u|\cdot|\vec n|}\)', [r'\(\sqrt{1-\dfrac{|\vec u\cdot\vec n|}{|\vec u|\cdot|\vec n|}}\)', r'\(\dfrac{|\vec u|\cdot|\vec n|}{|\vec u\cdot\vec n|}\)', r'\(\dfrac{\vec u\cdot\vec n}{|\vec u|+|\vec n|}\)'],
                   'Góc giữa đường thẳng và mặt phẳng: \\(\\sin\\varphi=|\\cos(\\vec u,\\vec n)|\\).', 'NB')

    def i3(r):
        return mcq(r, r'Hai mặt phẳng \((P),(Q)\) có vectơ pháp tuyến \(\vec n_1,\vec n_2\). Khi đó \(\cos((P),(Q))\) bằng',
                   r'\(\dfrac{|\vec n_1\cdot\vec n_2|}{|\vec n_1|\cdot|\vec n_2|}\)', [r'\(\dfrac{\vec n_1\cdot\vec n_2}{|\vec n_1|\cdot|\vec n_2|}\) (có thể âm)', r'\(|\vec n_1\cdot\vec n_2|\)', r'\(\dfrac{|\vec n_1|\cdot|\vec n_2|}{|\vec n_1\cdot\vec n_2|}\)'],
                   'Công thức góc giữa hai mặt phẳng.', 'NB')

    def i4(r):
        n, _, g = nice_acute(r, (45, 60, 90, 30))
        k = (0, 0, 1)
        g = round(acute(n, k))
        if g not in (0, 30, 45, 60, 90) or abs(acute(n, k) - g) > 1e-7:
            return i4(r)
        return mcq(r, r'Trong không gian \(Oxyz\), góc giữa mặt phẳng \((P): %s\) và mặt phẳng \((Oxy)\) bằng' % plane(n, r.randint(-5, 5)), r'\(%s\)' % DEG(g), [r'\(%s\)' % DEG(x) for x in (0, 30, 45, 60, 90) if x != g][:3],
                   r'\(\cos=\dfrac{|%s\cdot(0;0;1)|}{\sqrt{%d}}=%s\).' % (P3(n), norm2(n), COSV[g]), 'NB')

    CON = [
        (r'Nếu đường thẳng \(\Delta\) vuông góc với mặt phẳng \((P)\) thì góc giữa \(\Delta\) và \((P)\) bằng', r'\(90^\circ\)', [r'\(0^\circ\)', r'\(45^\circ\)', r'\(180^\circ\)']),
        (r'Nếu đường thẳng \(\Delta\) song song với mặt phẳng \((P)\) thì góc giữa \(\Delta\) và \((P)\) bằng', r'\(0^\circ\)', [r'\(90^\circ\)', r'\(45^\circ\)', r'\(180^\circ\)']),
        (r'Góc giữa hai đường thẳng trong không gian nhận giá trị trong đoạn', r'\([0^\circ;90^\circ]\)', [r'\([0^\circ;180^\circ]\)', r'\((0^\circ;90^\circ)\)', r'\([90^\circ;180^\circ]\)']),
        (r'Hai mặt phẳng song song thì góc giữa chúng bằng', r'\(0^\circ\)', [r'\(90^\circ\)', r'\(180^\circ\)', r'\(45^\circ\)']),
    ]

    def i5(r):
        q, a, w = r.choice(CON)
        return mcq(r, q, a, list(w), 'Theo định nghĩa góc trong không gian.', 'NB')

    def i6(r):
        u, v, g = nice_acute(r, (0, 30, 45, 60, 90))
        c = F(abs(dot(u, v)), 1)
        return mcq(r, r'Trong không gian \(Oxyz\), cho hai đường thẳng có vectơ chỉ phương \(\vec u_1=%s\), \(\vec u_2=%s\). Cosin của góc giữa hai đường thẳng bằng' % (P3(u), P3(v)), r'\(%s\)' % COSV[g],
                   [r'\(%s\)' % COSV[x] for x in (0, 30, 45, 60, 90) if x != g][:3], r'\(\cos=\dfrac{%d}{\sqrt{%d}\cdot\sqrt{%d}}=%s\).' % (abs(dot(u, v)), norm2(u), norm2(v), COSV[g]), 'NB')

    def i7(r):
        ax = pick(r, ['Ox', 'Oy', 'Oz']); e = {'Ox': (1, 0, 0), 'Oy': (0, 1, 0), 'Oz': (0, 0, 1)}[ax]
        u, _, _ = nice_acute(r)
        g = acute(u, e)
        if abs(g - round(g)) > 1e-7 or round(g) not in (0, 30, 45, 60, 90):
            return i7(r)
        g = round(g)
        return mcq(r, r'Trong không gian \(Oxyz\), góc giữa đường thẳng có vectơ chỉ phương \(\vec u=%s\) và trục \(%s\) bằng' % (P3(u), ax), r'\(%s\)' % DEG(g), [r'\(%s\)' % DEG(x) for x in (0, 30, 45, 60, 90) if x != g][:3],
                   r'\(\cos=\dfrac{|%d|}{\sqrt{%d}}=%s\).' % (dot(u, e), norm2(u), COSV[g]), 'NB')

    def i8(r):
        u, n, g = nice_acute(r, (0, 30, 45, 60, 90))
        return mcq(r, r'Đường thẳng \(\Delta\) có vectơ chỉ phương \(\vec u=%s\), mặt phẳng \((P)\) có vectơ pháp tuyến \(\vec n=%s\). Giá trị \(\sin(\Delta,(P))\) bằng' % (P3(u), P3(n)), r'\(%s\)' % COSV[g],
                   [r'\(%s\)' % COSV[x] for x in (0, 30, 45, 60, 90) if x != g][:3], r'\(\sin=\dfrac{|\vec u\cdot\vec n|}{|\vec u||\vec n|}=%s\).' % COSV[g], 'NB')

    def i9(r):
        u, v, g = nice_acute(r, (30, 45, 60, 90))
        M1, M2 = rp(r, -3, 3), rp(r, -3, 3)
        return mcq(r, r'Trong không gian \(Oxyz\), góc giữa hai đường thẳng \(d_1: %s\) và \(d_2: %s\) bằng' % (param(M1, u), param(M2, v)), r'\(%s\)' % DEG(g), [r'\(%s\)' % DEG(x) for x in (30, 45, 60, 90, 120) if x != g][:3],
                   r'\(\cos=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}=%s\Rightarrow %s\).' % (abs(dot(u, v)), norm2(u), norm2(v), COSV[g], DEG(g)), 'TH')

    def i10(r):
        u, n, g0 = nice_acute(r, (0, 30, 45, 60))
        g = 90 - g0
        M = rp(r, -3, 3)
        return mcq(r, r'Trong không gian \(Oxyz\), góc giữa đường thẳng \(d: %s\) và mặt phẳng \((P): %s\) bằng' % (param(M, u), plane(n, r.randint(-5, 5))), r'\(%s\)' % DEG(g), [r'\(%s\)' % DEG(x) for x in (0, 30, 45, 60, 90) if x != g][:3],
                   r'\(\sin\varphi=\dfrac{|\vec u\cdot\vec n|}{|\vec u||\vec n|}=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}=%s\Rightarrow\varphi=%s\).' % (abs(dot(u, n)), norm2(u), norm2(n), SINV[g], DEG(g)), 'TH')

    def i11(r):
        n1, n2, g = nice_acute(r, (30, 45, 60, 90))
        if not any(cross(n1, n2)) and g:
            return i11(r)
        return mcq(r, r'Trong không gian \(Oxyz\), góc giữa hai mặt phẳng \((P): %s\) và \((Q): %s\) bằng' % (plane(n1, r.randint(-5, 5)), plane(n2, r.randint(-5, 5))), r'\(%s\)' % DEG(g), [r'\(%s\)' % DEG(x) for x in (0, 30, 45, 60, 90) if x != g][:3],
                   r'\(\cos=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}=%s\).' % (abs(dot(n1, n2)), norm2(n1), norm2(n2), COSV[g]), 'TH')

    def i12(r):
        u = nzv(r, -4, 4); b, c = nz(r, -4, 4), nz(r, -4, 4); s = u[1] * b + u[2] * c
        if s % u[0]:
            return i12(r)
        mm = -s // u[0]
        return mnum(r, mm, [-mm if mm else 2, mm + 1, mm - 1], r'Trong không gian \(Oxyz\), giá trị của \(m\) để góc giữa hai đường thẳng có vectơ chỉ phương \(\vec u_1=%s\) và \(\vec u_2=(m;%d;%d)\) bằng \(90^\circ\) là' % (P3(u), b, c),
                    r'\(\vec u_1\cdot\vec u_2=%dm%+d=0\Rightarrow m=%d\).' % (u[0], s, mm), 'TH')

    def ii1(r):
        u, v, g = nice_acute(r, (30, 45, 60, 90))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        M1, M2 = rp(r, -3, 3), rp(r, -3, 3)
        return tf(r'Trong không gian \(Oxyz\), cho \(d_1: %s\) và \(d_2: %s\).' % (param(M1, u), param(M2, v)), [
            (r'Vectơ chỉ phương của \(d_1\) là \(%s\).' % P3(u if oa else M1), oa or u == M1, 'NB'),
            (r'\(\vec u_1\cdot\vec u_2=%d\).' % (dot(u, v) if ob else dot(u, v) + 2), ob, 'NB'),
            (r'\(\cos(d_1,d_2)=%s\).' % (COSV[g] if oc else COSV[{30: 60, 45: 30, 60: 30, 90: 45}[g]]), oc, 'TH'),
            (r'Góc giữa \(d_1\) và \(d_2\) bằng \(%s\).' % DEG(g if od else 180 - g if g != 90 else 60), od, 'VD')],
            r'\(\cos=\dfrac{|%d|}{\sqrt{%d}\sqrt{%d}}=%s\), góc \(%s\).' % (dot(u, v), norm2(u), norm2(v), COSV[g], DEG(g)))

    def ii2(r):
        u, n, g0 = nice_acute(r, (0, 30, 45, 60))
        g = 90 - g0
        M = rp(r, -3, 3)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho đường thẳng \(d: %s\) và mặt phẳng \((P): %s\).' % (param(M, u), plane(n, r.randint(-5, 5))), [
            (r'Vectơ pháp tuyến của \((P)\) là \(%s\).' % P3(n if oa else u), oa or n == u, 'NB'),
            (r'\(|\vec u\cdot\vec n|=%d\).' % (abs(dot(u, n)) if ob else abs(dot(u, n)) + 1), ob, 'NB'),
            (r'\(\sin(d,(P))=%s\).' % (SINV[g] if oc else COSV[g] if COSV[g] != SINV[g] else '1'), oc or (COSV[g] == SINV[g] and False), 'TH'),
            (r'Góc giữa \(d\) và \((P)\) bằng \(%s\).' % DEG(g if od else g0 if g0 != g else 30), od, 'VD')],
            r'\(\sin\varphi=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}=%s\Rightarrow\varphi=%s\).' % (abs(dot(u, n)), norm2(u), norm2(n), SINV[g], DEG(g)))

    def ii3(r):
        n1, n2, g = nice_acute(r, (30, 45, 60, 90))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        perp = dot(n1, n2) == 0
        return tf(r'Trong không gian \(Oxyz\), cho \((P): %s\) và \((Q): %s\).' % (plane(n1, r.randint(-5, 5)), plane(n2, r.randint(-5, 5))), [
            (r'\(\vec n_P\cdot\vec n_Q=%d\).' % (dot(n1, n2) if oa else dot(n1, n2) - 1), oa, 'NB'),
            (r'\(|\vec n_P|=%s\).' % (rad(norm2(n1)) if ob else rad(norm2(n1) + 1)), ob, 'NB'),
            (r'\(\cos((P),(Q))=%s\).' % (COSV[g] if oc else COSV[{30: 45, 45: 60, 60: 45, 90: 60}[g]]), oc, 'TH'),
            (r'\((P)\) và \((Q)\) %s.' % ('vuông góc với nhau' if perp == od else 'không vuông góc với nhau'), od, 'VD')],
            r'\(\cos=\dfrac{|%d|}{\sqrt{%d}\sqrt{%d}}=%s\); góc \(%s\).' % (dot(n1, n2), norm2(n1), norm2(n2), COSV[g], DEG(g)))

    def ii4(r):
        L, h = pick(r, [3, 4, 5, 6, 8, 12]), pick(r, [1, 2, 3])
        # dốc thẳng từ A(0;0;0) đến B(L;0;h); góc với mặt đất (Oxy)
        u = (L, 0, h)
        g = math.degrees(math.atan2(h, L))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        s = F(h * h, L * L + h * h)
        return tf(r'Một đoạn dốc thẳng nối \(A(0;0;0)\) và \(B(%d;0;%d)\) (đơn vị: mét), mặt đất là \((Oxy)\).' % (L, h), [
            (r'Vectơ chỉ phương của đường dốc là \(%s\).' % P3(u if oa else (L, h, 0)), oa, 'NB'),
            (r'Vectơ pháp tuyến của mặt đất là \((0;0;1)\).', True if ob else True, 'NB'),
            (r'\(\sin^2\) của góc giữa đường dốc và mặt đất bằng \(%s\).' % num(s if oc else 1 - s), oc or s == 1 - s, 'TH'),
            (r'Góc dốc xấp xỉ \(%s^\circ\) (làm tròn đến hàng phần chục).' % D(g if od else g + 2, 1), od, 'VD')],
            r'\(\sin\varphi=\dfrac{%d}{\sqrt{%d}}\Rightarrow\varphi\approx %s^\circ\).' % (h, L * L + h * h, D(g, 1)))

    def iii1(r):
        u, v, g = nice_acute(r, (30, 45, 60, 90))
        M1, M2 = rp(r, -3, 3), rp(r, -3, 3)
        return short(r'Trong không gian \(Oxyz\), tính số đo góc (độ) giữa hai đường thẳng \(d_1: %s\) và \(d_2: %s\).' % (param(M1, u), param(M2, v)), g,
                     r'\(\cos=%s\Rightarrow %s\).' % (COSV[g], DEG(g)), 'TH')

    def iii2(r):
        u, n = nzv(r, -4, 4), nzv(r, -4, 4)
        g = 90 - acute(u, n)
        if g < .5:
            return iii2(r)
        return sh(r'Trong không gian \(Oxyz\), tính góc (độ) giữa đường thẳng có vectơ chỉ phương \(%s\) và mặt phẳng \((P): %s\)' % (P3(u), plane(n, 1)), g,
                  r'\(\sin\varphi=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}\Rightarrow\varphi\approx %s^\circ\).' % (abs(dot(u, n)), norm2(u), norm2(n), D(g)), 'TH')

    def iii3(r):
        n1, n2 = nzv(r, -4, 4), nzv(r, -4, 4)
        g = acute(n1, n2)
        if g < .5:
            return iii3(r)
        return sh(r'Trong không gian \(Oxyz\), tính góc (độ) giữa hai mặt phẳng \((P): %s\) và \((Q): %s\)' % (plane(n1, 2), plane(n2, -3)), g,
                  r'\(\cos=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}\Rightarrow\approx %s^\circ\).' % (abs(dot(n1, n2)), norm2(n1), norm2(n2), D(g)), 'TH')

    def iii4(r):
        u, v = nzv(r, -5, 5), nzv(r, -5, 5)
        c = abs(dot(u, v)) / math.sqrt(norm2(u) * norm2(v))
        if c < .01:
            return iii4(r)
        return sh(r'Trong không gian \(Oxyz\), tính cosin của góc giữa hai đường thẳng có vectơ chỉ phương \(%s\) và \(%s\)' % (P3(u), P3(v)), c,
                  r'\(\cos=\dfrac{%d}{\sqrt{%d}\sqrt{%d}}\approx %s\).' % (abs(dot(u, v)), norm2(u), norm2(v), D(c)), 'TH')

    def iii5(r):
        a, b, h = pick(r, [4, 5, 6, 8]), pick(r, [3, 4, 5, 6]), pick(r, [1, 2])
        # mái nghiêng qua A(0;0;3), B(a;0;3), C(0;b;3+h): góc với mặt đất
        n = (0, -a * h, a * b)
        g = acute(n, (0, 0, 1))
        return sh(r'Một mái hiên phẳng đi qua ba điểm \(A(0;0;3)\), \(B(%d;0;3)\), \(C(0;%d;%d)\) (đơn vị: mét; mặt đất là \((Oxy)\)). Tính góc (độ) giữa mái hiên và mặt đất' % (a, b, 3 + h), g,
                  r'Vectơ pháp tuyến của mái cùng phương \(%s\); \(\cos=\dfrac{%d}{\sqrt{%d}}\Rightarrow\approx %s^\circ\).' % (P3(red(n)), abs(red(n)[2]), norm2(red(n)), D(g)), 'VD')

    def iii6(r):
        A, B = rp(r, -5, 5), rp(r, -5, 5)
        u = sub(B, A)
        if not any(u) or u[2] == 0:
            return iii6(r)
        g = 90 - acute(u, (0, 0, 1))
        return sh(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\). Tính góc (độ) giữa đường thẳng \(AB\) và mặt phẳng \((Oxy)\)' % (P3(A), P3(B)), g,
                  r'\(\overrightarrow{AB}=%s\), \(\sin\varphi=\dfrac{%d}{\sqrt{%d}}\Rightarrow\varphi\approx %s^\circ\).' % (P3(u), abs(u[2]), norm2(u), D(g)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 17. Phương trình mặt cầu
# =====================================================================
def sq(v, a):
    return '%s^2' % v if a == 0 else '(%s)^2' % term(v, a)


def sphere(I, R2):
    return '%s+%s+%s=%s' % (sq('x', I[0]), sq('y', I[1]), sq('z', I[2]), num(R2))


def gsphere(I, d):
    s = 'x^2+y^2+z^2'
    for a, v in zip(I, 'xyz'):
        if a:
            s += '%+d%s' % (-2 * a, v)
    if d:
        s += '%+d' % d
    return s + '=0'


@lesson('g12-coord-06')
def _b17():
    def i1(r):
        I = rp(r, -6, 6, False); R = r.randint(1, 7)
        nI = tuple(-x for x in I)
        return mcq(r, r'Trong không gian \(Oxyz\), mặt cầu \((S): %s\) có tâm và bán kính lần lượt là' % sphere(I, R * R), r'\(I%s,\ R=%d\)' % (P3(I), R),
                   [r'\(I%s,\ R=%d\)' % (P3(nI), R) if any(I) else r'\(I(1;1;1),\ R=%d\)' % R, r'\(I%s,\ R=%d\)' % (P3(I), R * R), r'\(I%s,\ R=%d\)' % (P3(nI), R * R) if any(I) else r'\(I(0;0;1),\ R=%d\)' % R],
                   r'Mặt cầu \((x-a)^2+(y-b)^2+(z-c)^2=R^2\) có tâm \((a;b;c)\), bán kính \(R\).', 'NB')

    def i2(r):
        I = nzv(r, -5, 5); R = r.randint(1, 6); d = dot(I, I) - R * R
        w = [tuple(-x for x in I), tuple(2 * x for x in I), tuple(-2 * x for x in I)]
        return mcq(r, r'Trong không gian \(Oxyz\), tâm của mặt cầu \((S): %s\) là' % gsphere(I, d), r'\(I%s\)' % P3(I), [r'\(I%s\)' % P3(x) for x in w],
                   r'\(x^2+y^2+z^2-2ax-2by-2cz+d=0\) có tâm \((a;b;c)\): \(I%s\).' % P3(I), 'NB')

    def i3(r):
        I = nzv(r, -5, 5); R = r.randint(1, 7); d = dot(I, I) - R * R
        return mnum(r, R, [R * R, dot(I, I) + R * R if False else R + 1, abs(d) if abs(d) != R else R + 2], r'Trong không gian \(Oxyz\), bán kính của mặt cầu \((S): %s\) bằng' % gsphere(I, d),
                    r'\(R=\sqrt{a^2+b^2+c^2-d}=\sqrt{%d-(%d)}=%d\).' % (dot(I, I), d, R), 'NB')

    def i4(r):
        I = rp(r, -5, 5, False); R = r.randint(1, 6)
        nI = tuple(-x for x in I)
        good = sphere(I, R * R)
        w = [sphere(nI, R * R) if any(I) else sphere((1, 0, 0), R * R), sphere(I, R), sphere(nI, R) if any(I) else sphere(I, 2 * R)]
        return mcq(r, r'Trong không gian \(Oxyz\), mặt cầu tâm \(I%s\), bán kính \(R=%d\) có phương trình' % (P3(I), R), r'\(%s\)' % good, [r'\(%s\)' % x for x in w],
                   'Phương trình mặt cầu dạng chính tắc.', 'NB')

    def i5(r):
        I = rp(r, -4, 4); R = r.randint(2, 6)
        k = r.randint(0, 2)
        while True:
            M = add(I, rp(r, -6, 6, False))
            dd = norm2(sub(M, I))
            if (k == 0 and dd < R * R) or (k == 1 and dd == R * R) or (k == 2 and dd > R * R):
                break
        name = ['nằm trong mặt cầu', 'nằm trên mặt cầu', 'nằm ngoài mặt cầu'][k]
        return mcq(r, r'Trong không gian \(Oxyz\), cho mặt cầu \((S): %s\) và điểm \(M%s\). Khẳng định nào đúng?' % (sphere(I, R * R), P3(M)), 'Điểm \\(M\\) ' + name,
                   ['Điểm \\(M\\) ' + x for x in ['nằm trong mặt cầu', 'nằm trên mặt cầu', 'nằm ngoài mặt cầu'] if x != name] + ['Điểm \\(M\\) là tâm mặt cầu'],
                   r'\(IM^2=%d\), \(R^2=%d\).' % (dd, R * R), 'NB')

    def i6(r):
        cands = []
        good = None
        while len(cands) < 4:
            I = nzv(r, -3, 3); d = r.randint(-10, 20)
            ok = dot(I, I) - d > 0
            if ok and good is None:
                good = gsphere(I, d)
            elif not ok and gsphere(I, d) not in cands:
                cands.append(gsphere(I, d))
            if good and len(cands) >= 3:
                break
        return mcq(r, r'Trong không gian \(Oxyz\), phương trình nào sau đây là phương trình của một mặt cầu?', r'\(%s\)' % good, [r'\(%s\)' % x for x in cands[:3]],
                   r'Cần \(a^2+b^2+c^2-d>0\).', 'NB')

    def i7(r):
        A = rp(r, -5, 5, False); u = tuple(2 * x for x in nzv(r, -3, 3)); B = add(A, u)
        I = tuple((a + b) // 2 for a, b in zip(A, B)); R2 = norm2(u) // 4
        return mcq(r, r'Trong không gian \(Oxyz\), mặt cầu đường kính \(AB\) với \(A%s\), \(B%s\) có phương trình' % (P3(A), P3(B)), r'\(%s\)' % sphere(I, R2),
                   [r'\(%s\)' % x for x in (sphere(I, norm2(u)), sphere(A, R2), sphere(tuple(-x for x in I), R2) if any(I) else sphere(I, R2 + 1))],
                   r'Tâm là trung điểm \(%s\), \(R^2=\dfrac{AB^2}{4}=%d\).' % (P3(I), R2), 'NB')

    def i8(r):
        I, A = rp(r, -5, 5), rp(r, -5, 5)
        if I == A:
            return i8(r)
        R2 = norm2(sub(A, I))
        return mcq(r, r'Trong không gian \(Oxyz\), mặt cầu tâm \(I%s\) và đi qua \(A%s\) có phương trình' % (P3(I), P3(A)), r'\(%s\)' % sphere(I, R2),
                   [r'\(%s\)' % x for x in (sphere(A, R2), sphere(I, 2 * R2), sphere(I, R2 + 1))], r'\(R^2=IA^2=%d\).' % R2, 'NB')

    def i9(r):
        n, L = qn(r); I = rp(r, -4, 4); R = r.randint(1, 4)
        d = -dot(n, I) + pick(r, [1, -1]) * R * L
        return mcq(r, r'Trong không gian \(Oxyz\), mặt cầu tâm \(I%s\) tiếp xúc với mặt phẳng \((P): %s\) có phương trình' % (P3(I), plane(n, d)), r'\(%s\)' % sphere(I, R * R),
                   [r'\(%s\)' % x for x in (sphere(I, R), sphere(I, (R * L) ** 2), sphere(tuple(-x for x in I), R * R) if any(I) else sphere(I, R * R + 1))],
                   r'\(R=d(I,(P))=\dfrac{%d}{%d}=%d\).' % (R * L, L, R), 'TH')

    def i10(r):
        n, L = qn(r); I = rp(r, -4, 4); R = r.randint(2, 6)
        h = pick(r, [R - 1, R, R + 1, R + 2])
        d = -dot(n, I) + pick(r, [1, -1]) * h * L
        name = 'cắt nhau theo một đường tròn' if h < R else 'tiếp xúc nhau' if h == R else 'không có điểm chung'
        return mcq(r, r'Trong không gian \(Oxyz\), vị trí tương đối của mặt cầu \((S): %s\) và mặt phẳng \((P): %s\) là' % (sphere(I, R * R), plane(n, d)), name,
                   [x for x in ['cắt nhau theo một đường tròn', 'tiếp xúc nhau', 'không có điểm chung', 'mặt phẳng đi qua tâm mặt cầu'] if x != name],
                   r'\(d(I,(P))=%d\), \(R=%d\).' % (h, R), 'TH')

    def i11(r):
        n, L = qn(r); I = rp(r, -4, 4)
        a, b, c = pick(r, [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (4, 3, 5)])
        h, rr, R = a, b, c
        d = -dot(n, I) + pick(r, [1, -1]) * h * L
        return mnum(r, rr, [R, h, rr + 1, R * R - h * h], r'Trong không gian \(Oxyz\), mặt phẳng \((P): %s\) cắt mặt cầu \((S): %s\) theo đường tròn có bán kính bằng' % (plane(n, d), sphere(I, R * R)),
                    r'\(d(I,(P))=%d\), \(r=\sqrt{R^2-d^2}=\sqrt{%d-%d}=%d\).' % (h, R * R, h * h, rr), 'TH')

    def i12(r):
        I = nzv(r, -4, 4); s = dot(I, I)
        # x²+y²+z²−2ax−2by−2cz+m = 0 là mặt cầu ⇔ m < s
        good = r'\(m<%d\)' % s
        return mcq(r, r'Trong không gian \(Oxyz\), tìm \(m\) để \(%s\) là phương trình mặt cầu.' % gsphere(I, 0).replace('=0', '+m=0'), good, [r'\(m>%d\)' % s, r'\(m\le %d\)' % s, r'\(m<%d\)' % (s - 2 * sum(abs(x) for x in I) if s - 2 * sum(abs(x) for x in I) != s else s + 1)],
                   r'Cần \(a^2+b^2+c^2-m>0\Leftrightarrow m<%d\).' % s, 'TH')

    def ii1(r):
        I = nzv(r, -4, 4); R = r.randint(2, 6); d = dot(I, I) - R * R
        M = add(I, pick(r, [(R, 0, 0), (0, R, 0), (0, 0, R), (0, 0, -R)]))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        n, L = (0, 0, 1), 1
        k = I[2] + R
        return tf(r'Trong không gian \(Oxyz\), cho mặt cầu \((S): %s\).' % gsphere(I, d), [
            (r'\((S)\) có tâm \(I%s\).' % P3(I if oa else tuple(-x for x in I)), oa, 'NB'),
            (r'\((S)\) có bán kính \(R=%d\).' % (R if ob else R * R), ob, 'NB'),
            (r'Điểm \(M%s\) thuộc \((S)\).' % P3(M if oc else add(M, (1, 1, 0))), oc, 'TH'),
            (r'Mặt phẳng \(z=%d\) tiếp xúc với \((S)\).' % (k if od else k + 1), od, 'VD')],
            r'\(I%s,\ R=%d\); mặt phẳng \(z=c\) tiếp xúc khi \(|c-%d|=%d\).' % (P3(I), R, I[2], R))

    def ii2(r):
        n, L = qn(r); I = rp(r, -4, 4)
        a, b, c = pick(r, [(3, 4, 5), (6, 8, 10), (5, 12, 13), (4, 3, 5), (8, 6, 10)])
        h, rr, R = a, b, c
        sg = pick(r, [1, -1]); d = -dot(n, I) + sg * h * L
        H = tuple(I[i] - F(dot(n, I) + d, L * L) * n[i] for i in range(3))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho mặt cầu \((S): %s\) và mặt phẳng \((P): %s\).' % (sphere(I, R * R), plane(n, d)), [
            (r'Khoảng cách từ tâm \(I\) đến \((P)\) bằng \(%d\).' % (h if oa else h + 1), oa, 'NB'),
            (r'\((P)\) cắt \((S)\) theo một đường tròn.', True if ob else True, 'NB'),
            (r'Bán kính đường tròn giao tuyến bằng \(%d\).' % (rr if oc else R), oc, 'TH'),
            (r'Tâm đường tròn giao tuyến là \(%s\).' % P3(H if od else I), od, 'VD')],
            r'\(d=%d<R=%d\); \(r=\sqrt{%d-%d}=%d\); tâm đường tròn là hình chiếu của \(I\) trên \((P)\): \(%s\).' % (h, R, R * R, h * h, rr, P3(H)))

    def ii3(r):
        A = rp(r, -5, 5, False); u = tuple(2 * x for x in nzv(r, -3, 3)); B = add(A, u)
        I = tuple((a + b) // 2 for a, b in zip(A, B)); R2 = norm2(u) // 4
        # điểm C trên mặt cầu: C = I + w với |w|² = R2 nếu tìm được
        C = None
        for _ in range(200):
            w = rp(r, -6, 6, False)
            if norm2(w) == R2 and w != tuple(x // 2 for x in u) and w != tuple(-x // 2 for x in u):
                C = add(I, w); break
        if C is None:
            return ii3(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\) và mặt cầu \((S)\) đường kính \(AB\).' % (P3(A), P3(B)), [
            (r'Tâm của \((S)\) là \(%s\).' % P3(I if oa else u), oa or I == u, 'NB'),
            (r'Bán kính của \((S)\) là \(%s\).' % (rad(R2) if ob else rad(4 * R2)), ob, 'NB'),
            (r'\((S): %s\).' % sphere(I, R2 if oc else 4 * R2), oc, 'TH'),
            (r'Điểm \(C%s\) thuộc \((S)\), do đó \(\widehat{ACB}=90^\circ\).' % P3(C if od else add(C, (1, 0, 0))), od, 'VD')],
            r'Tâm \(%s\), \(R^2=%d\); \(C\in(S)\) khi \(IC^2=R^2\), khi đó \(C\) nhìn \(AB\) dưới góc vuông.' % (P3(I), R2))

    def ii4(r):
        I = (r.randint(-20, 20), r.randint(-20, 20), r.randint(5, 30)); R = pick(r, [30, 40, 50, 60])
        w, L = qn(r, pick(r, [2, 3, 4]))
        M = add(I, w)
        inside = L <= R
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Một trạm phát sóng đặt tại \(I%s\) (đơn vị: mét) phủ sóng trong khối cầu bán kính \(%d\) m. Một chiếc flycam ở vị trí \(M%s\).' % (P3(I), R, P3(M)), [
            (r'Mặt cầu giới hạn vùng phủ sóng có phương trình \(%s\).' % sphere(I, R * R if oa else R), oa, 'NB'),
            (r'\(\overrightarrow{IM}=%s\).' % P3(w if ob else tuple(-x for x in w)), ob, 'NB'),
            (r'Khoảng cách từ trạm đến flycam là \(%d\) m.' % (L if oc else L + 2), oc, 'TH'),
            (r'Flycam %s vùng phủ sóng.' % ('nằm trong' if inside == od else 'nằm ngoài'), od, 'VD')],
            r'\(IM=\sqrt{%d}=%d\) %s \(%d\).' % (L * L, L, '≤' if inside else '>', R))

    def iii1(r):
        I = nzv(r, -5, 5); R = r.randint(1, 9); d = dot(I, I) - R * R
        return short(r'Trong không gian \(Oxyz\), tính bán kính mặt cầu \((S): %s\).' % gsphere(I, d), R, r'\(R=\sqrt{%d-(%d)}=%d\).' % (dot(I, I), d, R), 'TH')

    def iii2(r):
        n, L = qn(r); I = rp(r, -4, 4); R = r.randint(3, 8); h = r.randint(1, R - 1)
        d = -dot(n, I) + pick(r, [1, -1]) * h * L
        v = math.sqrt(R * R - h * h)
        return sh(r'Trong không gian \(Oxyz\), mặt phẳng \((P): %s\) cắt mặt cầu \((S): %s\) theo đường tròn bán kính \(r\). Tính \(r\)' % (plane(n, d), sphere(I, R * R)), v,
                  r'\(d=%d\), \(r=\sqrt{%d-%d}\approx %s\).' % (h, R * R, h * h, D(v)), 'TH')

    def iii3(r):
        I = nzv(r, -4, 4); N = pick(r, [20, 30, 50]); s = dot(I, I)
        cnt = len([mm for mm in range(-N, N + 1) if mm < s])
        return short(r'Có bao nhiêu số nguyên \(m\in[-%d;%d]\) để \(%s\) là phương trình mặt cầu?' % (N, N, gsphere(I, 0).replace('=0', '+m=0')), cnt,
                     r'Cần \(m<%d\): có \(%d\) giá trị.' % (s, cnt), 'TH')

    def iii4(r):
        I, A = rp(r, -5, 5), rp(r, -5, 5)
        if I == A:
            return iii4(r)
        R2 = norm2(sub(A, I))
        d = dot(I, I) - R2
        return short(r'Trong không gian \(Oxyz\), mặt cầu tâm \(I%s\) đi qua \(A%s\) có phương trình \(x^2+y^2+z^2+ax+by+cz+d=0\). Tính \(d\).' % (P3(I), P3(A)), d,
                     r'\(R^2=%d\); \(d=a_I^2+b_I^2+c_I^2-R^2=%d-%d=%d\).' % (R2, dot(I, I), R2, d), 'TH')

    def iii5(r):
        n, L = qn(r); I = rp(r, -4, 4); R = r.randint(1, 4); h = R + r.randint(1, 5)
        d = -dot(n, I) + pick(r, [1, -1]) * h * L
        return short(r'Trong không gian \(Oxyz\), cho mặt cầu \((S): %s\) và mặt phẳng \((P): %s\). Tính khoảng cách nhỏ nhất từ một điểm thuộc \((S)\) đến \((P)\).' % (sphere(I, R * R), plane(n, d)), h - R,
                     r'\(d(I,(P))=%d>R=%d\) nên khoảng cách nhỏ nhất là \(%d-%d=%d\).' % (h, R, h, R, h - R), 'VD')

    def iii6(r):
        I = (r.randint(-10, 10), r.randint(-10, 10), 0); R = pick(r, [20, 25, 30]); hgt = pick(r, [8, 10, 12, 15])
        # vòm bán cầu tâm I bán kính R; tại độ cao h, bán kính mặt cắt √(R²−h²) → diện tích sàn ở độ cao h
        v = math.pi * (R * R - hgt * hgt)
        return sh(r'Một mái vòm có dạng nửa mặt cầu \((S): %s\) với \(z\ge 0\) (đơn vị: mét, mặt đất là \((Oxy)\)). Người ta làm một sàn ngang ở độ cao \(%d\) m, tiếp giáp mái vòm. Tính diện tích sàn (m\(^2\))' % (sphere(I, R * R), hgt), v,
                  r'Mặt phẳng \(z=%d\) cắt mặt cầu theo đường tròn bán kính \(\sqrt{%d-%d}\); diện tích \(%d\pi\approx %s\).' % (hgt, R * R, hgt * hgt, R * R - hgt * hgt, D(v)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
