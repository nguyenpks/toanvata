# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12: Vectơ và hệ toạ độ trong không gian (Bài 6–8). Số liệu tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, fit4
from g12 import lesson

TF = lambda r: r.random() < .5


def mnum(r, correct, wrong, q, sol, lv):
    return mcq(r, q, m(num(correct)), [m(num(w)) for w in wrong], sol, lv)


def rad(n, a=''):
    """k√t·a từ n = (k√t)^2 (n nguyên ≥ 0)"""
    k, t = 1, n
    for d in range(int(math.isqrt(n)), 1, -1):
        if n % (d * d) == 0:
            k, t = d, n // (d * d)
            break
    if t == 1:
        s = str(k) if (k != 1 or not a) else ''
        return (s + a) or '1'
    return ('' if k == 1 else str(k)) + a + r'\sqrt{%d}' % t


def dec(x, nd=2):
    """làm tròn kiểu thông thường (5 thì làm tròn lên), dấu phẩy thập phân"""
    from decimal import Decimal, ROUND_HALF_UP
    d = (Decimal(x.numerator) / Decimal(x.denominator)) if isinstance(x, F) else Decimal(repr(float(x)))
    t = format(d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP), 'f')
    if '.' in t:
        t = t.rstrip('0').rstrip('.')
    if t in ('-0', ''):
        t = '0'
    return t.replace('.', '{,}')


def deg(u, v):
    d = sum(a * b for a, b in zip(u, v))
    nu = math.sqrt(sum(a * a for a in u)); nv = math.sqrt(sum(a * a for a in v))
    return math.degrees(math.acos(max(-1, min(1, d / (nu * nv)))))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def sub(p, q):
    return tuple(a - b for a, b in zip(p, q))


def add(p, q):
    return tuple(a + b for a, b in zip(p, q))


# ---------- hình hộp / hình lập phương ABCD.A'B'C'D' ----------
CUBE = {(0, 0, 0): 'A', (1, 0, 0): 'B', (1, 1, 0): 'C', (0, 1, 0): 'D',
        (0, 0, 1): "A'", (1, 0, 1): "B'", (1, 1, 1): "C'", (0, 1, 1): "D'"}
PTS = list(CUBE)


def V(p, q):
    return r'\overrightarrow{%s%s}' % (CUBE[p], CUBE[q])


def pair_with(d, start=None):
    """một cặp đỉnh (P, Q) với Q − P = d (ưu tiên P = start)"""
    if start is not None:
        q = add(start, d)
        if q in CUBE:
            return start, q
    for p in PTS:
        q = add(p, d)
        if q in CUBE:
            return p, q
    return None


NICE = {0: '0^\\circ', 45: '45^\\circ', 60: '60^\\circ', 90: '90^\\circ', 120: '120^\\circ', 135: '135^\\circ', 180: '180^\\circ'}

# ---------- tứ diện đều: toạ độ tiện tính ----------
TET = {'A': (1, 1, 1), 'B': (1, -1, -1), 'C': (-1, 1, -1), 'D': (-1, -1, 1)}


def tet_point(name):
    """điểm theo tên: đỉnh, trung điểm cạnh 'M_AB', trọng tâm mặt 'G_ABC'"""
    if len(name) == 1:
        return TET[name]
    ps = [TET[c] for c in name]
    return tuple(F(sum(p[i] for p in ps), len(ps)) for i in range(3))


# =====================================================================
# Bài 6. Vectơ trong không gian
# =====================================================================
@lesson('g12-vec-01')
def _b6():
    def i1(r):   # NB: quy tắc hình hộp
        P = pick(r, PTS)
        es = [pair_with(e, P) for e in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]]
        es = [e for e in es if e and e[0] == P]
        d = add(add(sub(es[0][1], P), sub(es[1][1], P)), sub(es[2][1], P))
        Q = add(P, d)
        wrong = []
        for x in PTS:
            if x not in (P, Q):
                wrong.append(r'\(%s\)' % V(P, x))
        r.shuffle(wrong)
        return mcq(r, r"Cho hình hộp \(ABCD.A'B'C'D'\). Vectơ \(%s+%s+%s\) bằng" % (V(P, es[0][1]), V(P, es[1][1]), V(P, es[2][1])),
                   r'\(%s\)' % V(P, Q), wrong, r'Theo quy tắc hình hộp, tổng ba vectơ cạnh xuất phát từ \(%s\) bằng vectơ đường chéo \(%s\).' % (CUBE[P], V(P, Q)), 'NB')

    def i2(r):   # NB: vectơ bằng vectơ cho trước
        while True:
            P, Q = r.sample(PTS, 2)
            d = sub(Q, P)
            others = [(p, add(p, d)) for p in PTS if add(p, d) in CUBE and p != P]
            if others:
                break
        good = r.choice(others)
        wrong = [r'\(%s\)' % V(good[1], good[0]), r'\(%s\)' % V(Q, P)]
        for x in PTS:
            for y in PTS:
                if x != y and sub(y, x) != d and len(wrong) < 8:
                    wrong.append(r'\(%s\)' % V(x, y))
        r.shuffle(wrong)
        return mcq(r, r"Cho hình hộp \(ABCD.A'B'C'D'\). Vectơ nào sau đây bằng vectơ \(%s\)?" % V(P, Q), r'\(%s\)' % V(*good), wrong[:2] + wrong[2:5],
                   r'\(%s\) cùng hướng và cùng độ dài với \(%s\).' % (V(*good), V(P, Q)), 'NB')

    def i3(r):   # NB: quy tắc ba điểm
        X, Y, Z = r.sample(PTS, 3)
        wrong = [r'\(%s\)' % V(Z, X), r'\(%s\)' % V(X, Y), r'\(%s\)' % V(Y, X), r'\(%s\)' % V(Z, Y)]
        return mcq(r, r"Cho hình hộp \(ABCD.A'B'C'D'\). Vectơ \(%s+%s\) bằng" % (V(X, Y), V(Y, Z)), r'\(%s\)' % V(X, Z), wrong,
                   r'Quy tắc ba điểm: \(%s+%s=%s\).' % (V(X, Y), V(Y, Z), V(X, Z)), 'NB')

    def i4(r):   # NB: trọng tâm, trung điểm
        L = pick(r, ['ABCD', 'SABC', 'MNPQ'])
        a, b, c, d = L
        k = r.randint(0, 2)
        if k == 0:
            q = r'Cho tứ diện \(%s\) có trọng tâm \(G\). Khẳng định nào sau đây đúng?' % L
            good = r'\(\overrightarrow{G%s}+\overrightarrow{G%s}+\overrightarrow{G%s}+\overrightarrow{G%s}=\vec 0\)' % (a, b, c, d)
            wrong = [r'\(\overrightarrow{G%s}+\overrightarrow{G%s}+\overrightarrow{G%s}=\vec 0\)' % (a, b, c),
                     r'\(\overrightarrow{%sG}=\overrightarrow{G%s}\)' % (a, b),
                     r'\(\overrightarrow{%s%s}+\overrightarrow{%s%s}+\overrightarrow{%s%s}=\overrightarrow{%sG}\)' % (a, b, a, c, a, d, a)]
        elif k == 1:
            q = r'Cho tứ diện \(%s\), gọi \(I\) là trung điểm của \(%s%s\). Khẳng định nào sau đây đúng?' % (L, a, b)
            good = r'\(\overrightarrow{%sI}+\overrightarrow{%sI}=\vec 0\)' % (a, b)
            wrong = [r'\(\overrightarrow{%sI}=\overrightarrow{%sI}\)' % (a, b), r'\(\overrightarrow{I%s}+\overrightarrow{I%s}=\overrightarrow{%s%s}\)' % (a, b, a, b),
                     r'\(\overrightarrow{%s%s}=\overrightarrow{%sI}\)' % (a, b, a)]
        else:
            q = r'Cho tứ diện \(%s\), gọi \(M\) là trung điểm của \(%s%s\). Khẳng định nào sau đây đúng?' % (L, b, c)
            good = r'\(\overrightarrow{%s%s}+\overrightarrow{%s%s}=2\overrightarrow{%sM}\)' % (a, b, a, c, a)
            wrong = [r'\(\overrightarrow{%s%s}+\overrightarrow{%s%s}=\overrightarrow{%sM}\)' % (a, b, a, c, a),
                     r'\(\overrightarrow{%s%s}+\overrightarrow{%s%s}=2\overrightarrow{M%s}\)' % (a, b, a, c, a),
                     r'\(\overrightarrow{%s%s}-\overrightarrow{%s%s}=2\overrightarrow{%sM}\)' % (a, b, a, c, a)]
        return mcq(r, q, good, wrong, 'Áp dụng tính chất trung điểm, trọng tâm.', 'NB')

    def cube_angle_pair(r, allowed):
        while True:
            P, Q, X, Y = [r.choice(PTS) for _ in range(4)]
            if P == Q or X == Y or (P, Q) == (X, Y) or (P, Q) == (Y, X):
                continue
            u, v = sub(Q, P), sub(Y, X)
            a = round(deg(u, v))
            if a in allowed and abs(deg(u, v) - a) < 1e-6:
                return P, Q, X, Y, a

    def i5(r):   # NB: góc giữa hai vectơ trong hình lập phương
        P, Q, X, Y, a = cube_angle_pair(r, (0, 45, 90, 135, 180))
        wrong = [r'\(%s\)' % NICE[t] for t in NICE if t != a]
        r.shuffle(wrong)
        return mcq(r, r"Cho hình lập phương \(ABCD.A'B'C'D'\). Góc giữa hai vectơ \(%s\) và \(%s\) bằng" % (V(P, Q), V(X, Y)), r'\(%s\)' % NICE[a], wrong,
                   r'Dời các vectơ về chung gốc rồi xác định góc: \((%s,%s)=%s\).' % (V(P, Q), V(X, Y), NICE[a]), 'NB')

    def i6(r):   # NB: tích vô hướng theo định nghĩa
        p, q = r.randint(1, 8), r.randint(1, 8)
        al = pick(r, [60, 90, 120, 180, 0])
        cs = {0: F(1), 60: F(1, 2), 90: F(0), 120: F(-1, 2), 180: F(-1)}[al]
        v = p * q * cs
        return mnum(r, v, [p * q, -v if v else 1, p + q, p * q * F(1, 2) if cs != F(1, 2) else -p * q * F(1, 2)],
                    r'Cho hai vectơ \(\vec a,\vec b\) với \(|\vec a|=%d,\ |\vec b|=%d\) và \((\vec a,\vec b)=%s\). Tích vô hướng \(\vec a\cdot\vec b\) bằng' % (p, q, NICE[al]),
                    r'\(\vec a\cdot\vec b=|\vec a|\cdot|\vec b|\cos(\vec a,\vec b)=%d\cdot %d\cdot\cos %s=%s\).' % (p, q, NICE[al], num(v)), 'NB')

    def i7(r):   # NB: độ dài vectơ trong hình lập phương cạnh a
        while True:
            P, Q = r.sample(PTS, 2)
            n = dot(sub(Q, P), sub(Q, P))
            if n >= 2:
                break
        others = [rad(t, 'a') for t in (1, 2, 3, 4) if t != n]
        return mcq(r, r"Cho hình lập phương \(ABCD.A'B'C'D'\) cạnh \(a\). Độ dài vectơ \(%s\) bằng" % V(P, Q), r'\(%s\)' % rad(n, 'a'), [r'\(%s\)' % o for o in others] + [r'\(\dfrac{a\sqrt{%d}}{2}\)' % n],
                   r'\(%s%s\) là đường chéo %s nên \(%s%s=%s\).' % (CUBE[P], CUBE[Q], 'của một mặt' if n == 2 else 'của hình lập phương', CUBE[P], CUBE[Q], rad(n, 'a')), 'NB')

    def i8(r):   # NB: tứ diện đều cạnh a – tích vô hướng hai cạnh
        a = r.randint(1, 6)
        X, Y, Z, W = r.sample('ABCD', 4)
        k = r.randint(0, 2)
        if k == 0:
            e, v = (X + Y, X + Z), F(a * a, 2)
        elif k == 1:
            e, v = (X + Y, Z + X), -F(a * a, 2)
        else:
            e, v = (X + Y, Z + W), F(0)
        return mnum(r, v, [a * a, -v if v else F(a * a, 2), F(a * a, 4), -a * a], r'Cho tứ diện đều \(ABCD\) cạnh bằng \(%d\). Tích vô hướng \(\overrightarrow{%s}\cdot\overrightarrow{%s}\) bằng' % (a, e[0], e[1]),
                    r'Hai vectơ tạo góc %s, độ dài mỗi vectơ bằng \(%d\): tích vô hướng bằng \(%s\).' % ({0: '\\(60^\\circ\\)', 1: '\\(120^\\circ\\)', 2: '\\(90^\\circ\\) (hai cạnh đối của tứ diện đều vuông góc)'}[k], a, num(v)), 'NB')

    def i9(r):   # TH: tích vô hướng trong hình lập phương cạnh a (số)
        a = r.randint(1, 6)
        while True:
            P, Q, X, Y = [r.choice(PTS) for _ in range(4)]
            if P != Q and X != Y and (P, Q) != (X, Y):
                break
        v = a * a * dot(sub(Q, P), sub(Y, X))
        return mnum(r, v, [-v if v else a * a, v + a * a, 2 * a * a if v != 2 * a * a else 3 * a * a, a], r"Cho hình lập phương \(ABCD.A'B'C'D'\) cạnh \(%d\). Tích vô hướng \(%s\cdot%s\) bằng" % (a, V(P, Q), V(X, Y)),
                    r'Biểu diễn theo ba vectơ cạnh đôi một vuông góc \(\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AA^{\prime}}\) rồi nhân: kết quả \(%s\).' % num(v), 'TH')

    def i10(r):  # TH: góc 60°/120° giữa các đường chéo mặt
        P, Q, X, Y, a = cube_angle_pair(r, (60, 120))
        wrong = [r'\(%s\)' % NICE[t] for t in (45, 90, 135, 30 if False else 0, 120 if a == 60 else 60)]
        return mcq(r, r"Cho hình lập phương \(ABCD.A'B'C'D'\). Góc giữa hai vectơ \(%s\) và \(%s\) bằng" % (V(P, Q), V(X, Y)), r'\(%s\)' % NICE[a], wrong,
                   r'Dời về chung gốc, hai vectơ là hai đường chéo của hai mặt kề nhau, tạo thành tam giác đều; góc giữa hai vectơ bằng \(%s\).' % NICE[a], 'TH')

    QUAD = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 10, 11, 15), (1, 12, 12, 17), (8, 9, 12, 17), (2, 5, 14, 15), (4, 8, 19, 21)]

    def i11(r):  # TH: hợp lực ba lực đôi một vuông góc
        p, q, s, t = pick(r, QUAD); k = r.randint(1, 5)
        p, q, s, t = p * k, q * k, s * k, t * k
        return mnum(r, t, [p + q + s, t + k, int(math.isqrt(p * p + q * q)) if math.isqrt(p * p + q * q) ** 2 == p * p + q * q else t - k, t * t],
                    r'Ba lực \(\vec F_1,\vec F_2,\vec F_3\) cùng tác dụng vào một vật, đôi một vuông góc với nhau và có độ lớn lần lượt \(%d\) N, \(%d\) N, \(%d\) N. Độ lớn hợp lực (N) là' % (p, q, s),
                    r'\(|\vec F|=\sqrt{%d^2+%d^2+%d^2}=%d\).' % (p, q, s, t), 'TH')

    def i12(r):  # TH: |a+b|
        p, q = r.randint(1, 6), r.randint(1, 6)
        al = pick(r, [60, 120])
        n = p * p + q * q + (p * q if al == 60 else -p * q)
        alt = p * p + q * q - (p * q if al == 60 else -p * q)
        return mcq(r, r'Cho \(|\vec a|=%d,\ |\vec b|=%d\) và \((\vec a,\vec b)=%s\). Độ dài \(|\vec a+\vec b|\) bằng' % (p, q, NICE[al]), r'\(%s\)' % rad(n),
                   [r'\(%s\)' % rad(alt), r'\(%s\)' % rad(p * p + q * q), r'\(%d\)' % (p + q), r'\(%s\)' % rad(n + 1)],
                   r'\(|\vec a+\vec b|^2=%d+%d+2\cdot %d\cdot %d\cos %s=%d\).' % (p * p, q * q, p, q, NICE[al], n), 'TH')

    def ii1(r):  # TF: hình hộp
        X, Y, Z = r.sample(PTS, 3)
        a = r.randint(1, 6)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        A, B, D, A1, C1 = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)
        return tf(r"Cho hình lập phương \(ABCD.A'B'C'D'\) có cạnh bằng \(%d\)." % a, [
            (r'\(%s+%s=%s\).' % (V(X, Y), V(Y, Z), V(X, Z) if oa else V(Z, X)), oa, 'NB'),
            (r"\(\overrightarrow{AB}=%s\)." % (r"\overrightarrow{D'C'}" if ob else r"\overrightarrow{C'D'}"), ob, 'NB'),
            (r"\(\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}=%s\)." % (r"\overrightarrow{AC'}" if oc else r"\overrightarrow{AC}"), oc, 'TH'),
            (r"\(\left|\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}\right|=%s\)." % (rad(3 * a * a) if od else rad(2 * a * a)), od, 'VD')],
            r"Quy tắc ba điểm, quy tắc hình hộp; \(AC'=%s\)." % rad(3 * a * a))

    def ii2(r):  # TF: tứ diện đều
        a = r.randint(1, 6)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Cho tứ diện đều \(ABCD\) có cạnh bằng \(%d\).' % a, [
            (r'\((\overrightarrow{AB},\overrightarrow{AC})=%s\).' % ('60^\\circ' if oa else '120^\\circ'), oa, 'NB'),
            (r'\(\overrightarrow{AB}\cdot\overrightarrow{AC}=%s\).' % num(F(a * a, 2) if ob else a * a), ob, 'NB'),
            (r'\(\overrightarrow{AB}\cdot\overrightarrow{CD}=%s\).' % num(0 if oc else F(a * a, 2)), oc, 'TH'),
            (r'\(\left|\overrightarrow{AB}+\overrightarrow{AC}\right|=%s\).' % (rad(3 * a * a) if od else rad(2 * a * a)), od, 'VD')],
            r'\(\overrightarrow{AB}\cdot\overrightarrow{AC}=%s\); \(\overrightarrow{AB}\cdot\overrightarrow{CD}=\overrightarrow{AB}\cdot\overrightarrow{AD}-\overrightarrow{AB}\cdot\overrightarrow{AC}=0\); \(|\overrightarrow{AB}+\overrightarrow{AC}|^2=%d+%d+%d=%d\).' % (num(F(a * a, 2)), a * a, a * a, a * a, 3 * a * a))

    def ii3(r):  # TF: hình lập phương, góc và tích vô hướng
        a = r.randint(1, 6)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r"Cho hình lập phương \(ABCD.A'B'C'D'\) có cạnh bằng \(%d\)." % a, [
            (r'\(AC=%s\).' % (rad(2 * a * a) if oa else rad(3 * a * a)), oa, 'NB'),
            (r"\((\overrightarrow{AB},\overrightarrow{A'C'})=%s\)." % ('45^\\circ' if ob else '90^\\circ'), ob, 'NB'),
            (r"\(\overrightarrow{AB}\cdot\overrightarrow{AC'}=%s\)." % num(a * a if oc else 2 * a * a), oc, 'TH'),
            (r"\(\cos(\overrightarrow{AC'},\overrightarrow{BD'})=%s\)." % (r'\dfrac13' if od else r'-\dfrac13'), od, 'VD')],
            r"Đặt \(\overrightarrow{AB}=\vec x,\overrightarrow{AD}=\vec y,\overrightarrow{AA'}=\vec z\): \(\overrightarrow{AC'}=\vec x+\vec y+\vec z\), \(\overrightarrow{BD'}=-\vec x+\vec y+\vec z\), tích vô hướng bằng \(%d\), mỗi độ dài \(%s\) ⇒ \(\cos=\dfrac13\)." % (a * a, rad(3 * a * a)))

    def ii4(r):  # TF: lực
        p, q, s, t = pick(r, QUAD); k = r.randint(1, 4)
        p, q, s, t = p * k, q * k, s * k, t * k
        n12 = p * p + q * q
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Một vật chịu tác dụng của ba lực \(\vec F_1,\vec F_2,\vec F_3\) đôi một vuông góc, có độ lớn lần lượt \(%d\) N, \(%d\) N, \(%d\) N.' % (p, q, s), [
            (r'\(\vec F_1\cdot\vec F_2=%s\).' % ('0' if oa else str(p * q)), oa, 'NB'),
            (r'\(|\vec F_1+\vec F_2|=%s\) N.' % (rad(n12) if ob else str(p + q)), ob or rad(n12) == str(p + q), 'NB'),
            (r'Độ lớn hợp lực của ba lực bằng \(%d\) N.' % (t if oc else p + q + s), oc, 'TH'),
            (r'Để vật đứng yên cần thêm một lực \(\vec F_4\) có độ lớn \(%d\) N, ngược hướng với hợp lực trên.' % (t if od else t + k), od, 'VD')],
            r'\(|\vec F_1+\vec F_2+\vec F_3|=\sqrt{%d+%d+%d}=%d\); \(\vec F_4=-(\vec F_1+\vec F_2+\vec F_3)\).' % (p * p, q * q, s * s, t))

    def iii1(r):  # TH: tích vô hướng hình lập phương
        a = r.randint(1, 9)
        while True:
            P, Q, X, Y = [r.choice(PTS) for _ in range(4)]
            if P != Q and X != Y and dot(sub(Q, P), sub(Y, X)) != 0:
                break
        v = a * a * dot(sub(Q, P), sub(Y, X))
        return short(r"Cho hình lập phương \(ABCD.A'B'C'D'\) cạnh \(%d\). Tính \(%s\cdot%s\)." % (a, V(P, Q), V(X, Y)), v,
                     r'Phân tích theo ba vectơ cạnh đôi một vuông góc, kết quả \(%d\).' % v, 'TH')

    def iii2(r):  # TH: |a+b| hoặc |a−b| làm tròn
        p, q = r.randint(1, 9), r.randint(1, 9)
        al = pick(r, [60, 120]); sg = pick(r, [1, -1])
        n = p * p + q * q + sg * (p * q if al == 60 else -p * q)
        a, w = fit4(math.sqrt(n))
        return short(r'Cho \(|\vec a|=%d,\ |\vec b|=%d,\ (\vec a,\vec b)=%s\). Tính \(|\vec a%s\vec b|\)%s.' % (p, q, NICE[al], '+' if sg > 0 else '-', ' (làm tròn đến %s)' % w if w else ''), a,
                     r'\(|\vec a%s\vec b|^2=%d\Rightarrow|\vec a%s\vec b|=%s\approx %s\).' % ('+' if sg > 0 else '-', n, '+' if sg > 0 else '-', rad(n), a), 'TH')

    def iii3(r):  # TH: góc từ tích vô hướng
        p, q = r.randint(1, 8), r.randint(1, 8)
        al = pick(r, [60, 90, 120, 180, 0])
        cs = {0: F(1), 60: F(1, 2), 90: F(0), 120: F(-1, 2), 180: F(-1)}[al]
        return short(r'Cho \(|\vec a|=%d,\ |\vec b|=%d\) và \(\vec a\cdot\vec b=%s\). Tính số đo góc \((\vec a,\vec b)\) theo đơn vị độ.' % (p, q, num(p * q * cs)), al,
                     r'\(\cos(\vec a,\vec b)=\dfrac{%s}{%d}=%s\Rightarrow(\vec a,\vec b)=%s\).' % (num(p * q * cs), p * q, num(cs), NICE[al]), 'TH')

    def iii4(r):  # TH: hợp lực
        p, q, s, t = pick(r, QUAD); k = r.randint(1, 20)
        return short(r'Ba lực đôi một vuông góc có độ lớn \(%d\) N, \(%d\) N, \(%d\) N cùng tác dụng vào một điểm. Tính độ lớn hợp lực (N).' % (p * k, q * k, s * k), t * k,
                     r'\(\sqrt{%d^2+%d^2+%d^2}=%d\).' % (p * k, q * k, s * k, t * k), 'TH')

    def iii5(r):  # VD: góc trong tứ diện đều (toạ độ hoá)
        while True:
            names = list('ABCD') + ['AB', 'AC', 'AD', 'BC', 'BD', 'CD', 'BCD', 'ACD', 'ABD', 'ABC']
            P, Q, X, Y = [r.choice(names) for _ in range(4)]
            if P == Q or X == Y or {P, Q} == {X, Y}:
                continue
            if not (len(P) == 1 or len(Q) == 1):
                continue
            u, v = sub(tet_point(Q), tet_point(P)), sub(tet_point(Y), tet_point(X))
            if dot(u, u) == 0 or dot(v, v) == 0:
                continue
            g = deg([float(x) for x in u], [float(x) for x in v])
            if abs(g - round(g)) < 1e-6:
                continue
            break

        def lab(n):
            return n if len(n) == 1 else ('M' if n == P or n == Q else 'N') if False else n

        desc, sym = [], {}
        for n in (P, Q, X, Y):
            if len(n) == 1 or n in sym:
                continue
            s = 'MNPQ'[len(sym)]
            sym[n] = s
            desc.append(r'\(%s\) là %s' % (s, ('trung điểm cạnh \\(%s\\)' % n) if len(n) == 2 else ('trọng tâm tam giác \\(%s\\)' % n)))
        nm = lambda n: sym.get(n, n)
        ans = round(g)
        return short(r'Cho tứ diện đều \(ABCD\); %s. Tính góc giữa hai vectơ \(\overrightarrow{%s%s}\) và \(\overrightarrow{%s%s}\) (đơn vị độ, làm tròn đến hàng đơn vị).' % (', '.join(desc), nm(P), nm(Q), nm(X), nm(Y)), ans,
                     r'Biểu diễn hai vectơ theo \(\overrightarrow{AB},\overrightarrow{AC},\overrightarrow{AD}\) (đôi một tạo góc \(60^\circ\), cùng độ dài) rồi tính \(\cos\); góc \(\approx %d^\circ\).' % ans, 'VD')

    def iii6(r):  # VD: góc trong hình lập phương với trung điểm cạnh
        EDG = [(p, q) for p in PTS for q in PTS if p < q and dot(sub(q, p), sub(q, p)) == 1]
        while True:
            e1, e2 = r.sample(EDG, 2)
            M = tuple(F(a + b, 2) for a, b in zip(*e1)); N = tuple(F(a + b, 2) for a, b in zip(*e2))
            P, Q = r.choice(PTS), r.choice(PTS)
            u, v = sub(M, P), sub(N, Q)
            if dot(u, u) == 0 or dot(v, v) == 0:
                continue
            g = deg([float(x) for x in u], [float(x) for x in v])
            if abs(g - round(g)) < 1e-6:
                continue
            break
        ans = round(g)
        return short(r"Cho hình lập phương \(ABCD.A'B'C'D'\); \(M, N\) lần lượt là trung điểm của \(%s%s\) và \(%s%s\). Tính góc giữa hai vectơ \(\overrightarrow{%sM}\) và \(\overrightarrow{%sN}\) (đơn vị độ, làm tròn đến hàng đơn vị)." % (CUBE[e1[0]], CUBE[e1[1]], CUBE[e2[0]], CUBE[e2[1]], CUBE[P], CUBE[Q]), ans,
                     r"Biểu diễn theo \(\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AA'}\) (đôi một vuông góc, cùng độ dài) rồi tính \(\cos\); góc \(\approx %d^\circ\)." % ans, 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 7. Hệ trục toạ độ trong không gian
# =====================================================================
def P3(p):
    return '(%s;%s;%s)' % tuple(num(x) for x in p)


def rp(r, lo=-6, hi=6, nz_=True):
    while True:
        p = tuple(r.randint(lo, hi) for _ in range(3))
        if not nz_ or all(p):
            return p


def vec_ijk(p):
    s = ''
    for c, e in zip(p, (r'\vec i', r'\vec j', r'\vec k')):
        if c == 0:
            continue
        t = ('' if abs(c) == 1 else str(abs(c))) + e
        s += ('-' if c < 0 else ('+' if s else '')) + t
    return s or r'\vec 0'


PLANES = {'Oxy': (1, 1, 0), 'Oyz': (0, 1, 1), 'Oxz': (1, 0, 1)}
AXES = {'Ox': (1, 0, 0), 'Oy': (0, 1, 0), 'Oz': (0, 0, 1)}


def proj(p, mask):
    return tuple(a * k for a, k in zip(p, mask))


def sym(p, mask):     # đối xứng qua mặt phẳng/trục: giữ toạ độ thuộc mask, đổi dấu phần còn lại
    return tuple(a if k else -a for a, k in zip(p, mask))


@lesson('g12-coord-01')
def _b7():
    def opts_perm(r, p, good):
        c = [P3((p[1], p[0], p[2])), P3((-p[0], -p[1], -p[2])), P3((p[0], p[1], -p[2])), P3((p[2], p[1], p[0])), P3((-p[0], p[1], p[2]))]
        return mcq(r, good[0], r'\(%s\)' % good[1], [r'\(%s\)' % x for x in c], good[2], good[3])

    def i1(r):
        p = rp(r)
        return opts_perm(r, p, (r'Trong không gian \(Oxyz\), cho \(\vec u=%s\). Toạ độ của vectơ \(\vec u\) là' % vec_ijk(p), P3(p), r'\(\vec u=a\vec i+b\vec j+c\vec k\Leftrightarrow\vec u=(a;b;c)\).', 'NB'))

    def i2(r):
        p = rp(r)
        return opts_perm(r, p, (r'Trong không gian \(Oxyz\), cho điểm \(M\) thoả mãn \(\overrightarrow{OM}=%s\). Toạ độ điểm \(M\) là' % vec_ijk(p), P3(p), r'Toạ độ của \(M\) là toạ độ của \(\overrightarrow{OM}\).', 'NB'))

    def i3(r):
        p = rp(r); pl = pick(r, list(PLANES))
        good = proj(p, PLANES[pl])
        wrong = [P3(proj(p, PLANES[x])) for x in PLANES if x != pl] + [P3(sym(p, PLANES[pl])), P3(proj(p, (1, 0, 0)))]
        return mcq(r, r'Trong không gian \(Oxyz\), hình chiếu vuông góc của điểm \(M%s\) trên mặt phẳng \((%s)\) là điểm' % (P3(p), pl), r'\(%s\)' % P3(good), [r'\(%s\)' % w for w in wrong],
                   r'Hình chiếu trên \((%s)\) giữ nguyên hai toạ độ thuộc mặt phẳng, toạ độ còn lại bằng 0.' % pl, 'NB')

    def i4(r):
        p = rp(r); ax = pick(r, list(AXES))
        good = proj(p, AXES[ax])
        wrong = [P3(proj(p, AXES[x])) for x in AXES if x != ax] + [P3(sym(p, AXES[ax])), P3(proj(p, (1, 1, 1) if ax != 'Ox' else (0, 1, 1)))]
        return mcq(r, r'Trong không gian \(Oxyz\), hình chiếu vuông góc của điểm \(M%s\) trên trục \(%s\) là điểm' % (P3(p), ax), r'\(%s\)' % P3(good), [r'\(%s\)' % w for w in wrong],
                   r'Hình chiếu trên trục \(%s\) chỉ giữ lại toạ độ ứng với trục đó.' % ax, 'NB')

    def i5(r):
        A, B = rp(r), rp(r)
        if A == B:
            return i5(r)
        good = sub(B, A)
        wrong = [sub(A, B), add(A, B), tuple(F(a + b, 2) for a, b in zip(A, B)), (good[0], good[1], -good[2])]
        return mcq(r, r'Trong không gian \(Oxyz\), cho hai điểm \(A%s\) và \(B%s\). Toạ độ vectơ \(\overrightarrow{AB}\) là' % (P3(A), P3(B)), r'\(%s\)' % P3(good), [r'\(%s\)' % P3(w) for w in wrong],
                   r'\(\overrightarrow{AB}=(x_B-x_A;y_B-y_A;z_B-z_A)=%s\).' % P3(good), 'NB')

    def i6(r):
        p = rp(r)
        k = r.randint(0, 2)
        if k == 0:
            what, good = 'gốc toạ độ \\(O\\)', tuple(-a for a in p)
        elif k == 1:
            pl = pick(r, list(PLANES)); what, good = 'mặt phẳng \\((%s)\\)' % pl, sym(p, PLANES[pl])
        else:
            ax = pick(r, list(AXES)); what, good = 'trục \\(%s\\)' % ax, sym(p, AXES[ax])
        cands = [tuple(-a for a in p)] + [sym(p, PLANES[x]) for x in PLANES] + [sym(p, AXES[x]) for x in AXES]
        wrong = [P3(c) for c in cands if c != good]
        r.shuffle(wrong)
        return mcq(r, r'Trong không gian \(Oxyz\), điểm đối xứng với \(M%s\) qua %s là' % (P3(p), what), r'\(%s\)' % P3(good), [r'\(%s\)' % w for w in wrong],
                   r'Đối xứng qua %s: kết quả \(%s\).' % (what, P3(good)), 'NB')

    def i7(r):
        p = rp(r); pl = pick(r, list(PLANES))
        idx = [i for i in range(3) if PLANES[pl][i] == 0][0]
        d = abs(p[idx])
        cand = [abs(p[i]) for i in range(3) if i != idx] + [p[idx] if p[idx] < 0 else -p[idx], d + 1]
        return mnum(r, d, cand, r'Trong không gian \(Oxyz\), khoảng cách từ điểm \(M%s\) đến mặt phẳng \((%s)\) bằng' % (P3(p), pl),
                    r'Khoảng cách bằng giá trị tuyệt đối của toạ độ không thuộc mặt phẳng: \(%d\).' % d, 'NB')

    def i8(r):
        p = rp(r)
        good = vec_ijk(p)
        wrong = [vec_ijk((p[1], p[0], p[2])), vec_ijk((-p[0], p[1], p[2])), vec_ijk((p[0], p[1], -p[2])), vec_ijk((p[2], p[1], p[0]))]
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(\vec u=%s\). Khẳng định nào sau đây đúng?' % P3(p), r'\(\vec u=%s\)' % good, [r'\(\vec u=%s\)' % w for w in wrong],
                   r'\(\vec u=(a;b;c)\Leftrightarrow\vec u=a\vec i+b\vec j+c\vec k\).', 'NB')

    def box(r):
        a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
        V = {'O': (0, 0, 0), 'A': (a, 0, 0), 'B': (a, b, 0), 'C': (0, b, 0), "O'": (0, 0, c), "A'": (a, 0, c), "B'": (a, b, c), "C'": (0, b, c)}
        return a, b, c, V

    def i9(r):
        a, b, c, Vx = box(r)
        nm = pick(r, ['B', "A'", "B'", "C'"])
        good = Vx[nm]
        wrong = [P3(Vx[x]) for x in Vx if Vx[x] != good and x != 'O']
        r.shuffle(wrong)
        return mcq(r, r"Trong không gian \(Oxyz\), cho hình hộp chữ nhật \(OABC.O'A'B'C'\) có \(A(%d;0;0)\), \(C(0;%d;0)\), \(O'(0;0;%d)\). Toạ độ điểm \(%s\) là" % (a, b, c, nm), r'\(%s\)' % P3(good), [r'\(%s\)' % w for w in wrong],
                   r"\(\overrightarrow{O%s}\) là tổng các vectơ cạnh tương ứng nên \(%s%s\)." % (nm, nm, P3(good)), 'TH')

    def i10(r):
        A, u = rp(r), rp(r)
        B = add(A, u)
        wrong = [sub(A, u), u, sub(u, A), add(A, (u[0], u[1], -u[2]))]
        return mcq(r, r'Trong không gian \(Oxyz\), cho điểm \(A%s\) và \(\overrightarrow{AB}=%s\). Toạ độ điểm \(B\) là' % (P3(A), P3(u)), r'\(%s\)' % P3(B), [r'\(%s\)' % P3(w) for w in wrong],
                   r'\(x_B=x_A+%s\), … nên \(B%s\).' % (num(u[0]) if u[0] >= 0 else '(%d)' % u[0], P3(B)), 'TH')

    PY = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10), (4, 3, 5), (12, 5, 13), (9, 12, 15), (12, 9, 15), (8, 15, 17), (15, 8, 17)]

    def i11(r):
        y, z, d = pick(r, PY); x = nz(r, -9, 9)
        if r.random() < .5:
            y = -y
        if r.random() < .5:
            z = -z
        ax = pick(r, ['Ox', 'Oy', 'Oz'])
        p = {'Ox': (x, y, z), 'Oy': (y, x, z), 'Oz': (y, z, x)}[ax]
        return mnum(r, d, [abs(x), abs(y) + abs(z), d * d, abs(y)], r'Trong không gian \(Oxyz\), khoảng cách từ điểm \(M%s\) đến trục \(%s\) bằng' % (P3(p), ax),
                    r'Gọi \(H\) là hình chiếu của \(M\) trên \(%s\); \(MH=\sqrt{%d^2+%d^2}=%d\).' % (ax, abs(y), abs(z), d), 'TH')

    def i12(r):
        a, b, h = r.randrange(4, 13, 2), r.randrange(4, 13, 2), r.randint(3, 5)
        good = (F(a, 2), F(b, 2), h)
        wrong = [(a, b, h), (F(a, 2), F(b, 2), 0), (F(b, 2), F(a, 2), h), (F(a, 2), F(b, 2), F(h, 2))]
        return mcq(r, r'Một căn phòng dạng hình hộp chữ nhật dài \(%d\) m, rộng \(%d\) m, cao \(%d\) m. Chọn hệ trục \(Oxyz\) với \(O\) là một góc sàn, các trục \(Ox, Oy, Oz\) lần lượt theo chiều dài, chiều rộng, chiều cao (đơn vị: mét). Một bóng đèn treo ở chính giữa trần nhà có toạ độ là' % (a, b, h),
                   r'\(%s\)' % P3(good), [r'\(%s\)' % P3(w) for w in wrong], r'Tâm trần nhà có hoành độ \(%s\), tung độ \(%s\), cao độ \(%d\).' % (num(F(a, 2)), num(F(b, 2)), h), 'TH')

    def ii1(r):
        p = rp(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        n = p[0] ** 2 + p[1] ** 2
        return tf(r'Trong không gian \(Oxyz\), cho điểm \(M%s\).' % P3(p), [
            (r'Hình chiếu của \(M\) trên mặt phẳng \((Oxy)\) là \(%s\).' % P3((p[0], p[1], 0) if oa else (0, p[1], p[2])), oa, 'NB'),
            (r'Điểm đối xứng với \(M\) qua mặt phẳng \((Oxz)\) là \(%s\).' % P3((p[0], -p[1], p[2]) if ob else (-p[0], p[1], -p[2])), ob, 'NB'),
            (r'Khoảng cách từ \(M\) đến mặt phẳng \((Oyz)\) bằng \(%d\).' % (abs(p[0]) if oc else abs(p[2])), oc or abs(p[0]) == abs(p[2]), 'TH'),
            (r'Khoảng cách từ \(M\) đến trục \(Oz\) bằng \(%s\).' % (rad(n) if od else rad(n + p[2] ** 2)), od, 'VD')],
            r'Hình chiếu trên \((Oxy)\): \(%s\); đối xứng qua \((Oxz)\): \(%s\); \(d(M,(Oyz))=%d\); \(d(M,Oz)=\sqrt{%d}=%s\).' % (P3((p[0], p[1], 0)), P3((p[0], -p[1], p[2])), abs(p[0]), n, rad(n)))

    def ii2(r):
        A, B, C = rp(r), rp(r), rp(r)
        if len({A, B, C}) < 3:
            return ii2(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        D = add(A, sub(C, B))
        return tf(r'Trong không gian \(Oxyz\), cho ba điểm \(A%s\), \(B%s\), \(C%s\).' % (P3(A), P3(B), P3(C)), [
            (r'\(\overrightarrow{AB}=%s\).' % P3(sub(B, A) if oa else sub(A, B)), oa, 'NB'),
            (r'Hình chiếu của \(A\) trên trục \(Oy\) là \(%s\).' % P3((0, A[1], 0) if ob else (A[0], 0, A[2])), ob, 'NB'),
            (r'\(\overrightarrow{BC}=%s\).' % P3(sub(C, B) if oc else add(B, C)), oc, 'TH'),
            (r'Điểm \(D\) thoả mãn \(\overrightarrow{AD}=\overrightarrow{BC}\) có toạ độ \(%s\).' % P3(D if od else add(A, sub(B, C))), od, 'VD')],
            r'\(\overrightarrow{AB}=%s,\ \overrightarrow{BC}=%s\); \(D=A+\overrightarrow{BC}=%s\).' % (P3(sub(B, A)), P3(sub(C, B)), P3(D)))

    def ii3(r):
        a, b, c, Vx = box(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        I = (F(a, 2), F(b, 2), F(c, 2))
        return tf(r"Trong không gian \(Oxyz\), cho hình hộp chữ nhật \(OABC.O'A'B'C'\) có \(A(%d;0;0)\), \(C(0;%d;0)\), \(O'(0;0;%d)\)." % (a, b, c), [
            (r'Điểm \(B\) có toạ độ \(%s\).' % P3((a, b, 0) if oa else (a, 0, b)), oa or b == 0, 'NB'),
            (r"Điểm \(B'\) có toạ độ \(%s\)." % P3((a, b, c) if ob else (a, b, 0)), ob, 'NB'),
            (r"\(\overrightarrow{AC'}=%s\)." % P3((-a, b, c) if oc else (a, b, c)), oc, 'TH'),
            (r"Tâm của hình hộp có toạ độ \(%s\)." % P3(I if od else (a, b, F(c, 2))), od, 'VD')],
            r"\(B%s,\ B'%s\), \(\overrightarrow{AC'}=%s\); tâm là trung điểm \(OB'\): \(%s\)." % (P3((a, b, 0)), P3((a, b, c)), P3((-a, b, c)), P3(I)))

    def ii4(r):
        x, y, h = r.randint(2, 20), r.randint(2, 20), r.randint(5, 40)
        u = rp(r, -5, 5)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Chọn hệ trục \(Oxyz\) (đơn vị: mét) với mặt phẳng \((Oxy)\) là mặt đất. Một flycam bay ở độ cao \(%d\) m, hình chiếu của nó trên mặt đất là điểm \(H(%d;%d;0)\).' % (h, x, y), [
            (r'Toạ độ flycam là \(%s\).' % P3((x, y, h) if oa else (x, h, y)), oa, 'NB'),
            (r'Khoảng cách từ flycam đến mặt phẳng \((Oxy)\) bằng \(%d\) m.' % (h if ob else x), ob or h == x, 'NB'),
            (r'Hình chiếu của flycam trên trục \(Oz\) là \(%s\).' % P3((0, 0, h) if oc else (0, 0, x)), oc or h == x, 'TH'),
            (r'Sau khi flycam dịch chuyển theo vectơ \(\vec u=%s\), toạ độ mới của nó là \(%s\).' % (P3(u), P3(add((x, y, h), u) if od else sub((x, y, h), u))), od, 'VD')],
            r'Flycam ở \(%s\); dịch chuyển theo \(\vec u\) được \(%s\).' % (P3((x, y, h)), P3(add((x, y, h), u))))

    def iii1(r):
        p = rp(r)
        k = r.randint(0, 2)
        if k == 0:
            pl = pick(r, list(PLANES)); q = proj(p, PLANES[pl]); what = 'hình chiếu vuông góc của \\(M\\) trên mặt phẳng \\((%s)\\)' % pl
        elif k == 1:
            pl = pick(r, list(PLANES)); q = sym(p, PLANES[pl]); what = 'điểm đối xứng với \\(M\\) qua mặt phẳng \\((%s)\\)' % pl
        else:
            ax = pick(r, list(AXES)); q = sym(p, AXES[ax]); what = 'điểm đối xứng với \\(M\\) qua trục \\(%s\\)' % ax
        return short(r'Trong không gian \(Oxyz\), cho \(M%s\). Gọi \(N(a;b;c)\) là %s. Tính \(a+2b+3c\).' % (P3(p), what), q[0] + 2 * q[1] + 3 * q[2],
                     r'\(N%s\Rightarrow a+2b+3c=%d\).' % (P3(q), q[0] + 2 * q[1] + 3 * q[2]), 'TH')

    def iii2(r):
        A, u = rp(r), rp(r)
        B = add(A, u)
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\) và \(\overrightarrow{AB}=%s\). Tính tổng các toạ độ của điểm \(B\).' % (P3(A), P3(u)), sum(B), r'\(B%s\), tổng \(%d\).' % (P3(B), sum(B)), 'TH')

    def iii3(r):
        y, z, d = pick(r, [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25), (20, 21, 29)])
        x = nz(r, -9, 9)
        ax = pick(r, ['Ox', 'Oy', 'Oz'])
        y, z = y * pick(r, [1, -1]), z * pick(r, [1, -1])
        p = {'Ox': (x, y, z), 'Oy': (y, x, z), 'Oz': (y, z, x)}[ax]
        return short(r'Trong không gian \(Oxyz\), tính khoảng cách từ điểm \(M%s\) đến trục \(%s\).' % (P3(p), ax), d, r'\(\sqrt{%d^2+%d^2}=%d\).' % (abs(y), abs(z), d), 'TH')

    def iii4(r):
        a, b, h = r.randint(3, 12), r.randint(3, 12), r.randint(3, 6)
        k = r.randint(0, 1)
        if k == 0:
            q = r'Một căn phòng hình hộp chữ nhật dài \(%d\) m, rộng \(%d\) m, cao \(%d\) m. Chọn hệ trục \(Oxyz\) với \(O\) là một góc sàn, \(Ox, Oy, Oz\) lần lượt theo chiều dài, chiều rộng, chiều cao. Camera đặt ở góc trần đối diện với \(O\) có toạ độ \((a;b;c)\). Tính \(a+b+c\).' % (a, b, h)
            v = a + b + h
        else:
            q = r'Một căn phòng hình hộp chữ nhật dài \(%d\) m, rộng \(%d\) m, cao \(%d\) m. Chọn hệ trục \(Oxyz\) với \(O\) là một góc sàn, \(Ox, Oy, Oz\) lần lượt theo chiều dài, chiều rộng, chiều cao. Đèn treo ở tâm trần nhà có toạ độ \((a;b;c)\). Tính \(a+b+c\) (làm tròn đến hàng phần chục).' % (a, b, h)
            v = F(a + b, 2) + h
        return short(q, float(v) if isinstance(v, F) else v, r'Kết quả \(%s\).' % num(v), 'TH')

    def iii5(r):
        A, u, w, z = rp(r), rp(r, -4, 4), rp(r, -4, 4), rp(r, -4, 4)
        B, D, A1 = add(A, u), add(A, w), add(A, z)
        C1 = add(add(add(A, u), w), z)
        return short(r"Trong không gian \(Oxyz\), cho hình hộp \(ABCD.A'B'C'D'\) có \(A%s\), \(B%s\), \(D%s\), \(A'%s\). Tính tổng các toạ độ của điểm \(C'\)." % (P3(A), P3(B), P3(D), P3(A1)), sum(C1),
                     r"\(\overrightarrow{AC'}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}=%s\Rightarrow C'%s\), tổng \(%d\)." % (P3(add(add(u, w), z)), P3(C1), sum(C1)), 'VD')

    def iii6(r):
        p = rp(r)
        pl = pick(r, list(PLANES)); ax = pick(r, list(AXES))
        N = sym(p, PLANES[pl]); Pp = sym(N, AXES[ax])
        v = Pp[0] + 2 * Pp[1] + 3 * Pp[2]
        return short(r'Trong không gian \(Oxyz\), cho \(M%s\). Gọi \(N\) là điểm đối xứng với \(M\) qua mặt phẳng \((%s)\), \(P(a;b;c)\) là điểm đối xứng với \(N\) qua trục \(%s\). Tính \(a+2b+3c\).' % (P3(p), pl, ax), v,
                     r'\(N%s\), \(P%s\Rightarrow a+2b+3c=%d\).' % (P3(N), P3(Pp), v), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 8. Biểu thức toạ độ của các phép toán vectơ
# =====================================================================
QD = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 10, 11, 15), (2, 5, 14, 15), (8, 9, 12, 17), (1, 12, 12, 17)]


def qvec(r, k=1):
    p = list(pick(r, QD)[:3]); t = pick(r, QD)
    a = list(t[:3]); r.shuffle(a)
    a = [x * pick(r, [1, -1]) * k for x in a]
    return tuple(a), t[3] * k


def nice_pair(r, allowed=(0, 45, 60, 90, 120, 135, 180)):
    while True:
        u, v = rp(r, -4, 4, False), rp(r, -4, 4, False)
        if dot(u, u) == 0 or dot(v, v) == 0:
            continue
        g = deg(u, v)
        if abs(g - round(g)) < 1e-6 and round(g) in allowed and round(g) not in (0, 180):
            return u, v, round(g)


COS = {45: r'\dfrac{\sqrt2}{2}', 60: r'\dfrac12', 90: '0', 120: r'-\dfrac12', 135: r'-\dfrac{\sqrt2}{2}'}


@lesson('g12-coord-02')
def _b8():
    def i1(r):
        u, v = rp(r), rp(r)
        g = add(u, v)
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(\vec u=%s\) và \(\vec v=%s\). Toạ độ của \(\vec u+\vec v\) là' % (P3(u), P3(v)), r'\(%s\)' % P3(g),
                   [r'\(%s\)' % P3(x) for x in (sub(u, v), sub(v, u), (g[0], g[1], -g[2]), tuple(a * b for a, b in zip(u, v)))], r'Cộng từng toạ độ: \(%s\).' % P3(g), 'NB')

    def i2(r):
        u = rp(r); k = nz(r, -4, 4)
        if abs(k) == 1:
            k = 3
        g = tuple(k * a for a in u)
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(\vec u=%s\). Toạ độ của vectơ \(%d\vec u\) là' % (P3(u), k), r'\(%s\)' % P3(g),
                   [r'\(%s\)' % P3(x) for x in ((k * u[0], u[1], u[2]), tuple(-a for a in g), tuple(a + k for a in u), (g[0], g[1], -g[2]))], r'Nhân mỗi toạ độ với \(%d\).' % k, 'NB')

    def i3(r):
        u, v = rp(r), rp(r)
        d = dot(u, v)
        return mnum(r, d, [d + 2 * u[2] * v[2] if u[2] * v[2] else d + 1, -d if d else 5, sum(u) + sum(v), u[0] * v[0] + u[1] * v[1] - u[2] * v[2] if u[2] * v[2] else d - 3],
                    r'Trong không gian \(Oxyz\), cho \(\vec u=%s\) và \(\vec v=%s\). Tích vô hướng \(\vec u\cdot\vec v\) bằng' % (P3(u), P3(v)),
                    r'\(\vec u\cdot\vec v=%s=%d\).' % ('+'.join('(%d)\\cdot(%d)' % (a, b) for a, b in zip(u, v)), d), 'NB')

    def i4(r):
        u, L = qvec(r)
        return mnum(r, L, [L * L, abs(u[0]) + abs(u[1]) + abs(u[2]), L + 1, L - 1], r'Trong không gian \(Oxyz\), cho \(\vec u=%s\). Độ dài của \(\vec u\) bằng' % P3(u),
                    r'\(|\vec u|=\sqrt{%d+%d+%d}=%d\).' % (u[0] ** 2, u[1] ** 2, u[2] ** 2, L), 'NB')

    def i5(r):
        A, B = rp(r), rp(r)
        Mm = tuple(F(a + b, 2) for a, b in zip(A, B))
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\). Toạ độ trung điểm \(M\) của đoạn \(AB\) là' % (P3(A), P3(B)), r'\(%s\)' % P3(Mm),
                   [r'\(%s\)' % P3(x) for x in (add(A, B), sub(B, A), tuple(F(b - a, 2) for a, b in zip(A, B)), (Mm[0], Mm[1], -Mm[2]) if Mm[2] else (Mm[1], Mm[0], 1))],
                   r'\(M\left(\dfrac{x_A+x_B}{2};\dfrac{y_A+y_B}{2};\dfrac{z_A+z_B}{2}\right)=%s\).' % P3(Mm), 'NB')

    def i6(r):
        A, B, C = rp(r), rp(r), rp(r)
        G = tuple(F(a + b + c, 3) for a, b, c in zip(A, B, C))
        S = tuple(a + b + c for a, b, c in zip(A, B, C))
        return mcq(r, r'Trong không gian \(Oxyz\), cho tam giác \(ABC\) với \(A%s\), \(B%s\), \(C%s\). Toạ độ trọng tâm \(G\) của tam giác là' % (P3(A), P3(B), P3(C)), r'\(%s\)' % P3(G),
                   [r'\(%s\)' % P3(x) for x in (S, tuple(F(s, 2) for s in S), (G[0], G[1], -G[2]) if G[2] else (G[1], G[0], 1), tuple(-g for g in G) if any(G) else (1, 1, 1))],
                   r'\(G\left(\dfrac{x_A+x_B+x_C}{3};\dots\right)=%s\).' % P3(G), 'NB')

    def i7(r):
        while True:
            u = rp(r, -4, 4)
            a, b = nz(r, -3, 3), nz(r, -3, 3)
            # v ⊥ u: chọn hai toạ độ, giải toạ độ còn lại
            if (a * u[0] + b * u[1]) % u[2] == 0:
                v = (a, b, -(a * u[0] + b * u[1]) // u[2])
                break
        ws = []
        while len(ws) < 3:
            w = rp(r, -4, 4)
            if dot(u, w) != 0 and w not in ws:
                ws.append(w)
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(\vec u=%s\). Vectơ nào sau đây vuông góc với \(\vec u\)?' % P3(u), r'\(%s\)' % P3(v), [r'\(%s\)' % P3(w) for w in ws],
                   r'\(\vec u\cdot\vec v=0\Leftrightarrow\vec u\perp\vec v\); chỉ có \(%s\) cho tích vô hướng bằng 0.' % P3(v), 'NB')

    def i8(r):
        u, v = rp(r), rp(r)
        k = pick(r, [2, 3])
        g = sub(tuple(k * a for a in u), v)
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(\vec a=%s\) và \(\vec b=%s\). Toạ độ của vectơ \(%d\vec a-\vec b\) là' % (P3(u), P3(v), k), r'\(%s\)' % P3(g),
                   [r'\(%s\)' % P3(x) for x in (add(tuple(k * a for a in u), v), sub(u, v), sub(v, tuple(k * a for a in u)), sub(tuple(k * a for a in u), tuple(k * b for b in v)))],
                   r'\(%d\vec a=%s\), trừ \(\vec b\) được \(%s\).' % (k, P3(tuple(k * a for a in u)), P3(g)), 'NB')

    def i9(r):
        u, v, g = nice_pair(r)
        wrong = [r'\(%s\)' % NICE[t] for t in (45, 60, 90, 120, 135) if t != g]
        return mcq(r, r'Trong không gian \(Oxyz\), góc giữa hai vectơ \(\vec u=%s\) và \(\vec v=%s\) bằng' % (P3(u), P3(v)), r'\(%s\)' % NICE[g], wrong,
                   r'\(\cos(\vec u,\vec v)=\dfrac{%d}{\sqrt{%d}\cdot\sqrt{%d}}=%s\).' % (dot(u, v), dot(u, u), dot(v, v), COS[g]), 'TH')

    def i10(r):
        A = rp(r); u, L = qvec(r)
        B = add(A, u)
        return mnum(r, L, [L * L, L + 2, abs(sum(u)) if abs(sum(u)) != L else L + 1, L - 2 if L > 2 else 2 * L], r'Trong không gian \(Oxyz\), cho \(A%s\) và \(B%s\). Độ dài đoạn \(AB\) bằng' % (P3(A), P3(B)),
                    r'\(\overrightarrow{AB}=%s\), \(AB=%d\).' % (P3(u), L), 'TH')

    def i11(r):
        A, B, C = rp(r), rp(r), rp(r)
        if len({A, B, C}) < 3:
            return i11(r)
        D = sub(add(A, C), B)
        return mcq(r, r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\), \(C%s\). Toạ độ điểm \(D\) để \(ABCD\) là hình bình hành là' % (P3(A), P3(B), P3(C)), r'\(%s\)' % P3(D),
                   [r'\(%s\)' % P3(x) for x in (sub(add(A, B), C), sub(add(B, C), A), add(add(A, B), C), sub(B, add(A, C)))],
                   r'\(\overrightarrow{AD}=\overrightarrow{BC}\Rightarrow D(x_A+x_C-x_B;\,y_A+y_C-y_B;\,z_A+z_C-z_B)\), tức là \(D%s\).' % P3(D), 'TH')

    def i12(r):
        while True:
            u = rp(r, -5, 5); mm = nz(r, -6, 6); b, c = rp(r, -5, 5)[:2]
            if u[0] * mm + u[1] * b + u[2] * c == 0:
                break
            # v = (m; b; c), cần a m + ... = 0 → điều chỉnh
            s = u[1] * b + u[2] * c
            if s % u[0] == 0 and s != 0:
                mm = -s // u[0]
                break
        return mnum(r, mm, [-mm, mm + 1, mm - 1, 2 * mm], r'Trong không gian \(Oxyz\), cho \(\vec u=%s\) và \(\vec v=(m;%d;%d)\). Giá trị của \(m\) để \(\vec u\perp\vec v\) là' % (P3(u), b, c),
                    r'\(\vec u\cdot\vec v=%dm%s=0\Leftrightarrow m=%d\).' % (u[0], '%+d' % (u[1] * b + u[2] * c), mm), 'TH')

    def ii1(r):
        u, v, g = nice_pair(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong không gian \(Oxyz\), cho \(\vec u=%s\) và \(\vec v=%s\).' % (P3(u), P3(v)), [
            (r'\(\vec u+\vec v=%s\).' % P3(add(u, v) if oa else sub(u, v)), oa or v == (0, 0, 0), 'NB'),
            (r'\(\vec u\cdot\vec v=%d\).' % (dot(u, v) if ob else dot(u, v) + 2), ob, 'NB'),
            (r'\(|\vec u|=%s\).' % (rad(dot(u, u)) if oc else rad(dot(u, u) + 1)), oc, 'TH'),
            (r'Góc giữa hai vectơ \(\vec u\) và \(\vec v\) bằng \(%s\).' % NICE[g if od else (180 - g if g != 90 else 60)], od, 'VD')],
            r'\(\vec u\cdot\vec v=%d\), \(|\vec u|=%s\), \(|\vec v|=%s\), \(\cos=%s\Rightarrow\) góc \(%s\).' % (dot(u, v), rad(dot(u, u)), rad(dot(v, v)), COS[g], NICE[g]))

    def ii2(r):
        A, B, C = rp(r), rp(r), rp(r)
        if len({A, B, C}) < 3:
            return ii2(r)
        AB, AC = sub(B, A), sub(C, A)
        Mm = tuple(F(a + b, 2) for a, b in zip(B, C)); G = tuple(F(a + b + c, 3) for a, b, c in zip(A, B, C))
        d = dot(AB, AC)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        kind = 'nhọn' if d > 0 else ('vuông' if d == 0 else 'tù')
        alt = {'nhọn': 'tù', 'vuông': 'nhọn', 'tù': 'nhọn'}[kind]
        return tf(r'Trong không gian \(Oxyz\), cho tam giác \(ABC\) với \(A%s\), \(B%s\), \(C%s\).' % (P3(A), P3(B), P3(C)), [
            (r'Trung điểm của \(BC\) là \(%s\).' % P3(Mm if oa else add(B, C)), oa, 'NB'),
            (r'Trọng tâm tam giác \(ABC\) là \(%s\).' % P3(G if ob else tuple(a + b + c for a, b, c in zip(A, B, C))), ob, 'NB'),
            (r'\(\overrightarrow{AB}\cdot\overrightarrow{AC}=%d\).' % (d if oc else -d if d else 4), oc, 'TH'),
            (r'Góc \(\widehat{BAC}\) là góc %s.' % (kind if od else alt), od, 'VD')],
            r'\(\overrightarrow{AB}=%s,\ \overrightarrow{AC}=%s\), tích vô hướng \(%d\) nên góc \(A\) %s.' % (P3(AB), P3(AC), d, kind))

    def ii3(r):
        A = rp(r, -20, 20); A = (A[0], A[1], r.randint(0, 2))          # mặt đất z = 0
        u, L = qvec(r, pick(r, [1, 2, 3])); u = (u[0], u[1], abs(u[2]))
        B = add(A, u)
        R = pick(r, [L - 1, L, L + 3])
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        Mm = tuple(F(a + b, 2) for a, b in zip(A, B))
        ok = L <= R
        return tf(r'Trong không gian \(Oxyz\) (đơn vị: km), một trạm rađa đặt tại \(A%s\) có thể phát hiện vật thể ở khoảng cách không quá \(%d\) km. Một máy bay đang ở vị trí \(B%s\).' % (P3(A), R, P3(B)), [
            (r'\(\overrightarrow{AB}=%s\).' % P3(u if oa else tuple(-a for a in u)), oa, 'NB'),
            (r'Trung điểm của đoạn \(AB\) là \(%s\).' % P3(Mm if ob else add(A, B)), ob, 'NB'),
            (r'Khoảng cách từ trạm rađa đến máy bay là \(%d\) km.' % (L if oc else L + 1), oc, 'TH'),
            ('Rađa %s máy bay.' % ('phát hiện được' if ok == od else 'không phát hiện được'), od, 'VD')],
            r'\(AB=\sqrt{%d}=%d%s%d\) (km) nên rađa %s máy bay.' % (dot(u, u), L, '\\le ' if ok else '>', R, 'phát hiện được' if ok else 'không phát hiện được'))

    def ii4(r):
        A, B, C = rp(r), rp(r), rp(r)
        if len({A, B, C}) < 3:
            return ii4(r)
        D = sub(add(A, C), B)
        AC = sub(C, A)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        k = r.randint(2, 3)
        E = add(A, tuple(k * a for a in sub(B, A)))
        return tf(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\), \(C%s\).' % (P3(A), P3(B), P3(C)), [
            (r'\(\overrightarrow{BC}=%s\).' % P3(sub(C, B) if oa else sub(B, C)), oa, 'NB'),
            (r'Điểm \(E%s\) thẳng hàng với \(A\) và \(B\).' % P3(E if ob else add(E, (0, 0, 1))), ob, 'NB'),
            (r'\(ABCD\) là hình bình hành khi \(D%s\).' % P3(D if oc else sub(add(B, C), A)), oc, 'TH'),
            (r'\(AC=%s\).' % (rad(dot(AC, AC)) if od else rad(dot(AC, AC) + 2)), od, 'VD')],
            r'\(\overrightarrow{AE}=%d\overrightarrow{AB}\) khi \(E%s\); \(\overrightarrow{AD}=\overrightarrow{BC}\) khi \(D%s\); \(AC=\sqrt{%d}\).' % (k, P3(E), P3(D), dot(AC, AC)))

    def iii1(r):
        u, v = rp(r, -9, 9), rp(r, -9, 9)
        return short(r'Trong không gian \(Oxyz\), cho \(\vec u=%s\), \(\vec v=%s\). Tính \(\vec u\cdot\vec v\).' % (P3(u), P3(v)), dot(u, v), r'\(\vec u\cdot\vec v=%d\).' % dot(u, v), 'TH')

    def iii2(r):
        w, L = qvec(r, pick(r, [1, 2]))
        u = rp(r, -6, 6); v = sub(w, u)
        return short(r'Trong không gian \(Oxyz\), cho \(\vec a=%s\), \(\vec b=%s\). Tính \(|\vec a+\vec b|\).' % (P3(u), P3(v)), L, r'\(\vec a+\vec b=%s\Rightarrow|\vec a+\vec b|=%d\).' % (P3(w), L), 'TH')

    def iii3(r):
        while True:
            u = rp(r, -6, 6); b, c = nz(r, -6, 6), nz(r, -6, 6)
            s = u[1] * b + u[2] * c
            if s % u[0] == 0:
                mm = -s // u[0]
                break
        return short(r'Trong không gian \(Oxyz\), cho \(\vec u=%s\) và \(\vec v=(m;%d;%d)\). Tìm \(m\) để \(\vec u\perp\vec v\).' % (P3(u), b, c), mm,
                     r'\(%dm%+d=0\Leftrightarrow m=%d\).' % (u[0], s, mm), 'TH')

    def iii4(r):
        A, B, C = rp(r, -9, 9), rp(r, -9, 9), rp(r, -9, 9)
        G = tuple(F(a + b + c, 3) for a, b, c in zip(A, B, C))
        v = sum(G)
        a, w = fit4(v)
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\), \(C%s\). Gọi \(G(a;b;c)\) là trọng tâm tam giác \(ABC\). Tính \(a+b+c\)%s.' % (P3(A), P3(B), P3(C), ' (làm tròn đến %s)' % w if w else ''), a,
                     r'\(G%s\), \(a+b+c=%s\).' % (P3(G), num(v)), 'TH')

    def iii5(r):
        while True:
            A, B = rp(r, -6, 6), rp(r, -6, 6)
            ax = r.randint(0, 2)
            if A[ax] != B[ax]:
                break
        x = F(dot(B, B) - dot(A, A), 2 * (B[ax] - A[ax]))
        a, w = fit4(x)
        nm = 'xyz'[ax]
        return short(r'Trong không gian \(Oxyz\), cho \(A%s\), \(B%s\). Điểm \(M\) thuộc trục \(O%s\) sao cho \(MA=MB\). Tìm %s độ của \(M\)%s.' % (P3(A), P3(B), nm, {'x': 'hoành', 'y': 'tung', 'z': 'cao'}[nm], ' (làm tròn đến %s)' % w if w else ''), a,
                     r'\(MA^2=MB^2\Leftrightarrow %d t=%d\) (với \(t\) là toạ độ của \(M\) trên trục) \(\Rightarrow t=%s\).' % (2 * (B[ax] - A[ax]), dot(B, B) - dot(A, A), num(x)), 'VD')

    def iii6(r):
        while True:
            A, B, C = [(q[0], q[1], abs(q[2]) + 1) for q in (rp(r, -5, 5), rp(r, -5, 5), rp(r, -5, 5))]     # độ cao dương
            u, v = sub(B, A), sub(C, A)
            if dot(u, u) and dot(v, v):
                g = deg(u, v)
                if abs(g - round(g)) > 1e-6 and 0 < g < 180:
                    break
        return short(r'Trong không gian \(Oxyz\) (đơn vị: mét), ba chiếc flycam ở các vị trí \(A%s\), \(B%s\), \(C%s\). Tính góc \(\widehat{BAC}\) (đơn vị độ, làm tròn đến hàng đơn vị).' % (P3(A), P3(B), P3(C)), round(g),
                     r'\(\cos\widehat{BAC}=\dfrac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{AB\cdot AC}=\dfrac{%d}{\sqrt{%d}\cdot\sqrt{%d}}\Rightarrow\widehat{BAC}\approx %d^\circ\).' % (dot(u, v), dot(u, u), dot(v, v), round(g)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
