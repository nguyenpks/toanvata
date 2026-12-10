# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12: Thống kê mẫu số liệu ghép nhóm (Bài 9–10). Số liệu tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, fit4
from g12 import lesson

TF = lambda r: r.random() < .5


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


def D(x, nd=2):
    return r'\(%s\)' % dec(x, nd)


def vtable(heads, groups, *cols):
    """bảng dọc (vừa màn hình điện thoại): cột nhóm + các cột tần số"""
    th = ''.join('<th>%s</th>' % h for h in heads)
    rows = ''.join('<tr><td>\\(%s\\)</td>%s</tr>' % (g, ''.join('<td>%s</td>' % c[i] for c in cols)) for i, g in enumerate(groups))
    return '<table class="bbt"><tr>%s</tr>%s</table>' % (th, rows)


CTX = [
    # (mô tả mẫu, đại lượng (đơn vị), tên tần số, các mốc đầu, độ rộng)
    ('thời gian tự học mỗi ngày (phút) của một nhóm học sinh', 'Thời gian (phút)', 'Số học sinh', (0, 10, 20, 30), (10, 15, 20)),
    ('chiều cao (cm) của một số cây keo giống trong vườn ươm', 'Chiều cao (cm)', 'Số cây', (20, 25, 30, 40), (5, 10)),
    ('cân nặng (kg) của một nhóm học sinh', 'Cân nặng (kg)', 'Số học sinh', (40, 45, 50), (3, 4, 5)),
    ('quãng đường chạy bộ mỗi ngày (km) của một người trong một số ngày', 'Quãng đường (km)', 'Số ngày', (0, 2, 4), (2, 3)),
    ('lượng mưa (mm) đo được trong một số ngày mùa mưa', 'Lượng mưa (mm)', 'Số ngày', (0, 10, 20), (10, 20)),
    ('doanh thu mỗi ngày (triệu đồng) của một cửa hàng', 'Doanh thu (triệu đồng)', 'Số ngày', (5, 10, 15, 20), (5, 10)),
    ('thời gian (phút) đi từ nhà đến trường của một nhóm học sinh', 'Thời gian (phút)', 'Số học sinh', (0, 5, 10), (5, 10)),
    ('tuổi thọ (năm) của một loại bóng đèn được thử nghiệm', 'Tuổi thọ (năm)', 'Số bóng đèn', (1, 2, 3), (1, 2)),
]


class G:
    def __init__(self, r, k=None, lo=1, hi=12, ctx=None):
        c = ctx or r.choice(CTX)
        self.desc, self.qty, self.fname = c[0], c[1], c[2]
        self.k = k or r.randint(5, 6)
        self.h = r.choice(c[4])
        a0 = r.choice(c[3])
        self.a = [a0 + i * self.h for i in range(self.k + 1)]
        self.n_ = [r.randint(lo, hi) for _ in range(self.k)]
        self.N = sum(self.n_)
        self.cf = [sum(self.n_[:i + 1]) for i in range(self.k)]

    def grp(self, i):
        return '[%s;%s)' % (num(self.a[i]), num(self.a[i + 1]))

    def groups(self):
        return [self.grp(i) for i in range(self.k)]

    def table(self, col=None):
        return vtable([self.qty, self.fname], self.groups(), col or [r'\(%d\)' % x for x in self.n_])

    def intro(self):
        return 'Cho mẫu số liệu ghép nhóm về %s:%s' % (self.desc, self.table())

    def R(self):
        return self.a[-1] - self.a[0]

    def qgroup(self, q):
        pos = F(q * self.N, 4)
        for i in range(self.k):
            if self.cf[i] >= pos:
                return i
        return self.k - 1

    def Q(self, q):
        i = self.qgroup(q)
        pos = F(q * self.N, 4)
        before = self.cf[i - 1] if i else 0
        return self.a[i] + (pos - before) / self.n_[i] * self.h

    def Qwrong(self, q):
        """các lỗi hay gặp"""
        i = self.qgroup(q)
        pos = F(q * self.N, 4)
        before = self.cf[i - 1] if i else 0
        w = [self.a[i + 1] - (pos - before) / self.n_[i] * self.h,       # tính từ đầu mút phải
             self.a[i] + (pos - self.cf[i]) / self.n_[i] * self.h if pos != self.cf[i] else self.a[i] - self.h / 2,  # dùng tần số tích luỹ sai
             self.a[i] + (pos - before) / self.N * self.h,               # chia cho N
             F(self.a[i] + self.a[i + 1], 2)]                            # lấy giá trị đại diện
        return w

    def c(self, i):
        return F(self.a[i] + self.a[i + 1], 2)

    def mean(self):
        return sum(F(n) * self.c(i) for i, n in enumerate(self.n_)) / self.N

    def var(self):
        x = self.mean()
        return sum(F(n) * (self.c(i) - x) ** 2 for i, n in enumerate(self.n_)) / self.N

    def sd(self):
        return math.sqrt(self.var())


def qsol(g, q):
    i = g.qgroup(q)
    before = g.cf[i - 1] if i else 0
    return (r'Cỡ mẫu \(n=%d\), \(\dfrac{%sn}{4}=%s\) thuộc nhóm \(%s\); \(Q_%d=%s+\dfrac{%s-%d}{%d}\cdot %s\approx %s\).'
            % (g.N, '' if q == 1 else str(q), num(F(q * g.N, 4)), g.grp(i), q, num(g.a[i]), num(F(q * g.N, 4)), before, g.n_[i], num(g.h), dec(g.Q(q))))


RT = ' (làm tròn kết quả đến hàng phần trăm)'


# =====================================================================
# Bài 9. Khoảng biến thiên và khoảng tứ phân vị
# =====================================================================
@lesson('g12-stats-01')
def _b9():
    def i1(r):
        g = G(r)
        return mcq(r, g.intro() + 'Khoảng biến thiên của mẫu số liệu là', r'\(%s\)' % num(g.R()),
                   [r'\(%s\)' % num(x) for x in (g.a[-2] - g.a[0], g.a[-1] - g.a[1], max(g.n_) - min(g.n_), g.N) if x != g.R()],
                   r'\(R=%s-%s=%s\).' % (num(g.a[-1]), num(g.a[0]), num(g.R())), 'NB')

    def grp_q(r, q):
        g = G(r)
        i = g.qgroup(q)
        return mcq(r, g.intro() + 'Tứ phân vị thứ %s \\(Q_%d\\) của mẫu số liệu thuộc nhóm nào?' % ('nhất' if q == 1 else 'ba', q), r'\(%s\)' % g.grp(i),
                   [r'\(%s\)' % g.grp(j) for j in range(g.k) if j != i], r'\(\dfrac{%sn}{4}=%s\); tần số tích luỹ đến nhóm \(%s\) là \(%d\ge %s\).' % ('' if q == 1 else str(q), num(F(q * g.N, 4)), g.grp(i), g.cf[i], num(F(q * g.N, 4))), 'NB')

    def i2(r):
        return grp_q(r, 1)

    def i3(r):
        return grp_q(r, 3)

    def i4(r):
        g = G(r)
        return mcq(r, g.intro() + 'Cỡ mẫu của mẫu số liệu trên là', r'\(%d\)' % g.N, [r'\(%d\)' % x for x in (g.k, g.N - g.n_[0], g.N + g.n_[-1], g.R()) if x != g.N] + [r'\(%d\)' % (g.N + 1)],
                   r'\(n=%s=%d\).' % ('+'.join(map(str, g.n_)), g.N), 'NB')

    def i5(r):
        g = G(r)
        j = r.randrange(g.k)
        return mcq(r, g.intro() + 'Giá trị đại diện của nhóm \\(%s\\) là' % g.grp(j), r'\(%s\)' % num(g.c(j)),
                   [r'\(%s\)' % num(x) for x in (g.a[j], g.a[j + 1], g.n_[j], g.c(j) + g.h) if x != g.c(j)], r'\(\dfrac{%s+%s}{2}=%s\).' % (num(g.a[j]), num(g.a[j + 1]), num(g.c(j))), 'NB')

    def i6(r):
        g = G(r)
        j = r.randint(1, g.k - 2)
        return mcq(r, g.intro() + 'Tần số tích luỹ của nhóm \\(%s\\) là' % g.grp(j), r'\(%d\)' % g.cf[j],
                   [r'\(%d\)' % x for x in (g.n_[j], g.cf[j - 1], g.N - g.cf[j], g.cf[j + 1]) if x != g.cf[j]] + [r'\(%d\)' % (g.cf[j] + 1)],
                   r'Cộng tần số các nhóm từ nhóm đầu đến nhóm \(%s\): \(%d\).' % (g.grp(j), g.cf[j]), 'NB')

    CON = [
        ('Khoảng tứ phân vị \\(\\Delta_Q\\) của mẫu số liệu đo mức độ phân tán của', 'khoảng 50% số liệu nằm giữa mẫu (giữa \\(Q_1\\) và \\(Q_3\\))',
         ['toàn bộ mẫu số liệu, tính từ giá trị nhỏ nhất đến lớn nhất', '25% số liệu nhỏ nhất của mẫu', 'các giá trị ngoại lai của mẫu']),
        ('Trong các số đặc trưng sau, số đặc trưng nào ít bị ảnh hưởng bởi các giá trị ngoại lai nhất?', 'Khoảng tứ phân vị',
         ['Khoảng biến thiên', 'Giá trị lớn nhất của mẫu', 'Hiệu giữa giá trị lớn nhất và số trung bình']),
        ('Với mẫu số liệu ghép nhóm có các nhóm \\([a_1;a_2), \\dots, [a_k;a_{k+1})\\) (nhóm đầu và nhóm cuối có tần số khác 0), khoảng biến thiên được tính bởi', '\\(R=a_{k+1}-a_1\\)',
         ['\\(R=a_k-a_1\\)', '\\(R=a_{k+1}-a_2\\)', '\\(R=\\dfrac{a_{k+1}-a_1}{2}\\)']),
        ('Giá trị \\(x\\) trong mẫu số liệu được xem là giá trị ngoại lai nếu', '\\(x>Q_3+1{,}5\\Delta_Q\\) hoặc \\(x<Q_1-1{,}5\\Delta_Q\\)',
         ['\\(x>Q_3+\\Delta_Q\\) hoặc \\(x<Q_1-\\Delta_Q\\)', '\\(Q_1<x<Q_3\\)', '\\(x>Q_3+1{,}5\\Delta_Q\\) và \\(x<Q_1-1{,}5\\Delta_Q\\)']),
        ('Khoảng tứ phân vị của mẫu số liệu được tính theo công thức', '\\(\\Delta_Q=Q_3-Q_1\\)', ['\\(\\Delta_Q=Q_3+Q_1\\)', '\\(\\Delta_Q=Q_2-Q_1\\)', '\\(\\Delta_Q=\\dfrac{Q_3-Q_1}{2}\\)']),
    ]

    def i7(r):
        q, a, w = r.choice(CON)
        return mcq(r, q, a, list(w), 'Theo định nghĩa và ý nghĩa của các số đặc trưng đo mức độ phân tán.', 'NB')

    def i8(r):
        q1 = F(r.randint(100, 900), 10) * pick(r, [1, 2]); q3 = q1 + F(r.randint(30, 400), 10)
        return mcq(r, r'Mẫu số liệu ghép nhóm có tứ phân vị thứ nhất \(Q_1=%s\) và tứ phân vị thứ ba \(Q_3=%s\). Khoảng tứ phân vị của mẫu số liệu bằng' % (dec(q1), dec(q3)), D(q3 - q1),
                   [D(q3 + q1), D((q3 - q1) / 2), D(q3 - q1 + 1), D(F(3, 2) * (q3 - q1))], r'\(\Delta_Q=Q_3-Q_1=%s\).' % dec(q3 - q1), 'NB')

    def iq(r, q):
        g = G(r)
        v = g.Q(q)
        return mcq(r, g.intro() + 'Tứ phân vị thứ %s \\(Q_%d\\) của mẫu số liệu là%s' % ('nhất' if q == 1 else 'ba', q, RT), D(v), [D(x) for x in g.Qwrong(q)], qsol(g, q), 'TH')

    def i9(r):
        return iq(r, 1)

    def i10(r):
        return iq(r, 3)

    def i11(r):
        g = G(r)
        d = g.Q(3) - g.Q(1)
        w1, w3 = g.Qwrong(1), g.Qwrong(3)
        return mcq(r, g.intro() + 'Khoảng tứ phân vị của mẫu số liệu là' + RT, D(d), [D(w3[0] - w1[0]), D(w3[2] - w1[2]), D(g.R()), D(g.Q(3) + g.Q(1))],
                   qsol(g, 1) + ' ' + qsol(g, 3) + r' \(\Delta_Q\approx %s\).' % dec(d), 'TH')

    def i12(r):
        q1 = F(r.randint(20, 300), 2); q3 = q1 + F(r.randint(4, 80), 2)
        up = TF(r)
        v = q3 + F(3, 2) * (q3 - q1) if up else q1 - F(3, 2) * (q3 - q1)
        wrong = [q3 + (q3 - q1) if up else q1 - (q3 - q1), q3 + F(3, 2) * q1 if up else q1 - F(3, 2) * q3, q1 + F(3, 2) * (q3 - q1) if up else q3 - F(3, 2) * (q3 - q1), v + 1]
        return mcq(r, r'Mẫu số liệu có \(Q_1=%s\), \(Q_3=%s\). Giá trị \(x\) là giá trị ngoại lai nếu \(x%s a\) với \(a\) bằng' % (dec(q1), dec(q3), '>' if up else '<'), D(v), [D(x) for x in wrong],
                   r'\(\Delta_Q=%s\); \(a=%s\).' % (dec(q3 - q1), ('Q_3+1{,}5\\Delta_Q=' if up else 'Q_1-1{,}5\\Delta_Q=') + dec(v)), 'TH')

    def ii1(r):
        g = G(r)
        i = g.qgroup(1); q1 = g.Q(1)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        j = (i + 1) % g.k
        return tf(g.intro(), [
            ('Cỡ mẫu bằng \\(%d\\).' % (g.N if oa else g.N + g.n_[0]), oa, 'NB'),
            ('Khoảng biến thiên của mẫu số liệu bằng \\(%s\\).' % num(g.R() if ob else g.a[-2] - g.a[0]), ob, 'NB'),
            ('Tứ phân vị thứ nhất thuộc nhóm \\(%s\\).' % g.grp(i if oc else j), oc, 'TH'),
            ('Tứ phân vị thứ nhất \\(Q_1\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(q1 if od else g.Qwrong(1)[0]), od or dec(q1) == dec(g.Qwrong(1)[0]), 'VD')],
            r'\(R=%s\). ' % num(g.R()) + qsol(g, 1))

    def ii2(r):
        g = G(r)
        i = g.qgroup(3)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        d = g.Q(3) - g.Q(1)
        j = (i - 1) % g.k
        return tf(g.intro(), [
            ('Tần số tích luỹ của nhóm \\(%s\\) bằng \\(%d\\).' % (g.grp(i), g.cf[i] if oa else g.n_[i]), oa or g.cf[i] == g.n_[i], 'NB'),
            ('Tứ phân vị thứ ba thuộc nhóm \\(%s\\).' % g.grp(i if ob else j), ob, 'NB'),
            ('\\(Q_3\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(g.Q(3) if oc else g.Qwrong(3)[0]), oc or dec(g.Q(3)) == dec(g.Qwrong(3)[0]), 'TH'),
            ('Khoảng tứ phân vị \\(\\Delta_Q\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(d if od else d + g.h / 2), od, 'VD')],
            qsol(g, 1) + ' ' + qsol(g, 3) + r' \(\Delta_Q\approx %s\).' % dec(d))

    def ii3(r):
        c = r.choice(CTX)
        k = r.randint(5, 6)
        A = G(r, k=k, ctx=c); B = G(r, k=k, ctx=c)
        B.h, B.a = A.h, A.a
        B.cf = [sum(B.n_[:i + 1]) for i in range(k)]; B.N = sum(B.n_)
        dA, dB = A.Q(3) - A.Q(1), B.Q(3) - B.Q(1)
        if abs(dA - dB) < F(1, 10):
            return ii3(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        big = 'A' if dA > dB else 'B'
        tb = vtable([A.qty, 'Mẫu A', 'Mẫu B'], A.groups(), [r'\(%d\)' % x for x in A.n_], [r'\(%d\)' % x for x in B.n_])
        return tf('Bảng sau thống kê %s ở hai mẫu A và B (tần số):%s' % (A.desc, tb), [
            ('Hai mẫu có cùng khoảng biến thiên.', True if oa else True, 'NB'),
            ('Cỡ mẫu A bằng \\(%d\\).' % (A.N if ob else A.N - 1), ob, 'NB'),
            ('Khoảng tứ phân vị của mẫu A xấp xỉ \\(%s\\) (làm tròn đến hàng phần trăm).' % dec(dA if oc else dA + 1), oc, 'TH'),
            ('Xét theo khoảng tứ phân vị, số liệu của mẫu %s phân tán hơn.' % (big if od else ('B' if big == 'A' else 'A')), od, 'VD')],
            r'\(R_A=R_B=%s\); \(\Delta_{Q,A}\approx %s\), \(\Delta_{Q,B}\approx %s\) nên mẫu %s phân tán hơn.' % (num(A.R()), dec(dA), dec(dB), big))

    def ii4(r):
        g = G(r)
        q1, q3 = g.Q(1), g.Q(3); d = q3 - q1
        hi = q3 + F(3, 2) * d
        x0 = int(math.floor(hi)) + pick(r, [-2, 1, 3])
        out = x0 > hi
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(g.intro(), [
            ('\\(Q_1\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(q1 if oa else g.Qwrong(1)[2]), oa or dec(q1) == dec(g.Qwrong(1)[2]), 'NB'),
            ('\\(Q_3\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(q3 if ob else g.Qwrong(3)[3]), ob or dec(q3) == dec(g.Qwrong(3)[3]), 'NB'),
            ('\\(Q_3+1{,}5\\Delta_Q\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(hi if oc else q3 + d), oc, 'TH'),
            ('Nếu bổ sung vào mẫu một giá trị bằng \\(%d\\) thì (xét theo các tứ phân vị ở trên) giá trị đó %s giá trị ngoại lai.' % (x0, 'là' if out == od else 'không phải là'), od, 'VD')],
            qsol(g, 1) + ' ' + qsol(g, 3) + r' \(Q_3+1{,}5\Delta_Q\approx %s\); \(%d\) %s ngưỡng này.' % (dec(hi), x0, 'lớn hơn' if out else 'không lớn hơn'))

    def sh(r, val, q, sol, lv):
        a, w = fit4(val)
        return short(q + (' (làm tròn kết quả đến %s)' % w if w else '') + '.', a, sol, lv)

    def iii1(r):
        g = G(r)
        return short(g.intro() + 'Tính khoảng biến thiên của mẫu số liệu.', g.R(), r'\(R=%s-%s=%s\).' % (num(g.a[-1]), num(g.a[0]), num(g.R())), 'TH')

    def iii2(r):
        g = G(r)
        return sh(r, g.Q(1), g.intro() + 'Tính tứ phân vị thứ nhất \\(Q_1\\)', qsol(g, 1), 'TH')

    def iii3(r):
        g = G(r)
        return sh(r, g.Q(3), g.intro() + 'Tính tứ phân vị thứ ba \\(Q_3\\)', qsol(g, 3), 'TH')

    def iii4(r):
        g = G(r)
        d = g.Q(3) - g.Q(1)
        return sh(r, d, g.intro() + 'Tính khoảng tứ phân vị \\(\\Delta_Q\\)', qsol(g, 1) + ' ' + qsol(g, 3) + r' \(\Delta_Q\approx %s\).' % dec(d), 'TH')

    def iii5(r):
        g = G(r)
        d = g.Q(3) - g.Q(1)
        up = TF(r) or g.Q(1) - F(3, 2) * d < 0
        v = g.Q(3) + F(3, 2) * d if up else g.Q(1) - F(3, 2) * d
        return sh(r, v, g.intro() + ('Giá trị \\(x\\) được xem là ngoại lai nếu \\(x>a\\) hoặc \\(x<b\\) (với \\(a=Q_3+1{,}5\\Delta_Q\\), \\(b=Q_1-1{,}5\\Delta_Q\\)). Tính \\(%s\\)' % ('a' if up else 'b')),
                  qsol(g, 1) + ' ' + qsol(g, 3) + r' \(%s\approx %s\).' % ('a' if up else 'b', dec(v)), 'VD')

    def iii6(r):
        c = r.choice(CTX)
        k = r.randint(5, 6)
        A = G(r, k=k, ctx=c); B = G(r, k=k, ctx=c)
        B.h, B.a = A.h, A.a
        dA, dB = A.Q(3) - A.Q(1), B.Q(3) - B.Q(1)
        if abs(dA - dB) < F(1, 10):
            return iii6(r)
        tb = vtable([A.qty, 'Mẫu A', 'Mẫu B'], A.groups(), [r'\(%d\)' % x for x in A.n_], [r'\(%d\)' % x for x in B.n_])
        return sh(r, abs(dA - dB), 'Bảng sau thống kê %s ở hai mẫu A và B (tần số):%sTính giá trị tuyệt đối của hiệu hai khoảng tứ phân vị của hai mẫu' % (A.desc, tb),
                  r'\(\Delta_{Q,A}\approx %s\), \(\Delta_{Q,B}\approx %s\); hiệu \(\approx %s\).' % (dec(dA), dec(dB), dec(abs(dA - dB))), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 10. Phương sai và độ lệch chuẩn
# =====================================================================
def msol(g):
    S = sum(F(n) * g.c(i) for i, n in enumerate(g.n_))
    return (r'Giá trị đại diện các nhóm: %s. \(\sum n_ic_i=%s\), \(\overline{x}=\dfrac{%s}{%d}\approx %s\).'
            % (', '.join(r'\(%s\)' % num(g.c(i)) for i in range(g.k)), num(S), num(S), g.N, dec(g.mean())))


def vsol(g):
    s2 = sum(F(n) * g.c(i) ** 2 for i, n in enumerate(g.n_)) / g.N
    return msol(g) + r' \(s^2=\dfrac{1}{n}\sum n_ic_i^2-\overline{x}^2\approx %s\), \(s=\sqrt{s^2}\approx %s\).' % (dec(g.var(), 4), dec(g.sd()))


@lesson('g12-stats-02')
def _b10():
    def i1(r):
        g = G(r, k=r.randint(4, 5))
        return mcq(r, g.intro() + 'Số trung bình của mẫu số liệu là' + RT, D(g.mean()),
                   [D(sum(g.c(i) for i in range(g.k)) / g.k), D(sum(F(n) * g.a[i] for i, n in enumerate(g.n_)) / g.N), D(g.mean() + F(g.h, 2)), D(sum(F(n) * g.c(i) for i, n in enumerate(g.n_)) / g.k)],
                   'Dùng giá trị đại diện \\(c_i\\) của mỗi nhóm: ' + msol(g), 'NB')

    def i2(r):
        g = G(r)
        j = r.randrange(g.k)
        return mcq(r, g.intro() + 'Để tính phương sai, giá trị đại diện của nhóm \\(%s\\) được lấy là' % g.grp(j), r'\(%s\)' % num(g.c(j)),
                   [r'\(%s\)' % num(x) for x in (g.a[j], g.a[j + 1], g.n_[j], g.c(j) + g.h) if x != g.c(j)], r'\(c=\dfrac{%s+%s}{2}=%s\).' % (num(g.a[j]), num(g.a[j + 1]), num(g.c(j))), 'NB')

    CON = [
        ('Phương sai của mẫu số liệu ghép nhóm (cỡ mẫu \\(n\\), giá trị đại diện \\(c_i\\), tần số \\(n_i\\), số trung bình \\(\\overline{x}\\)) được tính bởi',
         '\\(s^2=\\dfrac{1}{n}\\left[n_1(c_1-\\overline{x})^2+\\dots+n_k(c_k-\\overline{x})^2\\right]\\)',
         ['\\(s^2=\\dfrac{1}{n}\\left[n_1(c_1-\\overline{x})+\\dots+n_k(c_k-\\overline{x})\\right]\\)', '\\(s^2=\\dfrac{1}{k}\\left[(c_1-\\overline{x})^2+\\dots+(c_k-\\overline{x})^2\\right]\\)', '\\(s^2=\\dfrac{1}{n}\\left[n_1c_1+\\dots+n_kc_k\\right]\\)']),
        ('Độ lệch chuẩn \\(s\\) của mẫu số liệu và phương sai \\(s^2\\) có quan hệ', '\\(s=\\sqrt{s^2}\\)', ['\\(s=\\dfrac{s^2}{2}\\)', '\\(s=(s^2)^2\\)', '\\(s=\\dfrac{s^2}{n}\\)']),
        ('Đơn vị đo của độ lệch chuẩn', 'cùng đơn vị với đơn vị đo của số liệu', ['là bình phương đơn vị đo của số liệu', 'luôn là phần trăm', 'không có đơn vị trong mọi trường hợp']),
        ('Nếu cộng thêm cùng một số \\(c\\) vào mọi giá trị của mẫu số liệu thì phương sai của mẫu mới', 'không thay đổi', ['tăng thêm \\(c\\)', 'tăng thêm \\(c^2\\)', 'gấp \\(c\\) lần']),
        ('Phương sai hoặc độ lệch chuẩn của mẫu số liệu càng lớn thì', 'các số liệu càng phân tán (kém đồng đều) quanh số trung bình',
         ['các số liệu càng tập trung quanh số trung bình', 'số trung bình của mẫu càng lớn', 'cỡ mẫu càng lớn']),
    ]

    def i3(r):
        q, a, w = r.choice(CON)
        return mcq(r, q, a, list(w), 'Theo định nghĩa và ý nghĩa của phương sai, độ lệch chuẩn.', 'NB')

    def i4(r):
        s2 = F(r.randint(10, 999), pick(r, [1, 10, 100]))
        return mcq(r, r'Mẫu số liệu ghép nhóm có phương sai \(s^2=%s\). Độ lệch chuẩn của mẫu số liệu là%s' % (dec(s2, 2), RT), D(math.sqrt(s2)),
                   [D(s2 / 2), D(s2 * s2) if s2 < 100 else D(s2 + 1), D(math.sqrt(s2) + 1), D(math.sqrt(float(s2) / 2))], r'\(s=\sqrt{%s}\approx %s\).' % (dec(s2), dec(math.sqrt(s2))), 'NB')

    def i5(r):
        s = F(r.randint(11, 99), 10)
        return mcq(r, r'Mẫu số liệu có độ lệch chuẩn \(s=%s\). Phương sai của mẫu số liệu là' % dec(s), D(s * s), [D(2 * s), D(s / 2), D(math.sqrt(s)), D(s * s + 1)],
                   r'\(s^2=%s^2=%s\).' % (dec(s), dec(s * s)), 'NB')

    def i6(r):
        g = G(r)
        return mcq(r, g.intro() + 'Cỡ mẫu \\(n\\) dùng trong công thức tính phương sai là', r'\(%d\)' % g.N, [r'\(%d\)' % x for x in (g.k, g.N - 1, g.N + 1, g.R()) if x != g.N],
                   r'\(n=%d\).' % g.N, 'NB')

    def i7(r):
        nm = pick(r, [('Hai xạ thủ A và B cùng bắn 30 viên đạn; độ lệch chuẩn điểm số', 'bắn ổn định hơn'), ('Hai giống lúa A và B được trồng thử trên nhiều thửa ruộng; độ lệch chuẩn năng suất', 'cho năng suất ổn định hơn'),
                      ('Hai lớp A và B làm cùng một bài kiểm tra; độ lệch chuẩn điểm số', 'có kết quả đồng đều hơn')])
        sa, sb = F(r.randint(5, 40), 10), F(r.randint(5, 40), 10)
        if sa == sb:
            return i7(r)
        better = 'A' if sa < sb else 'B'
        return mcq(r, r'%s của A là \(%s\), của B là \(%s\). Khẳng định nào sau đây đúng?' % (nm[0], dec(sa), dec(sb)), '%s %s.' % (better, nm[1]),
                   ['%s %s.' % ('B' if better == 'A' else 'A', nm[1]), 'Hai bên ổn định như nhau.', 'Không thể so sánh vì chưa biết số trung bình.'], 'Độ lệch chuẩn nhỏ hơn thì số liệu ít phân tán hơn.', 'NB')

    def i8(r):
        k = r.randint(2, 5); s2 = r.randint(2, 30)
        return mnum(r, k * k * s2, [k * s2, s2, k * k * s2 + k, s2 + k], r'Một mẫu số liệu có phương sai bằng \(%d\). Nếu nhân mọi giá trị của mẫu với \(%d\) thì phương sai của mẫu mới bằng' % (s2, k),
                    r'Nhân mọi giá trị với \(k\) thì phương sai nhân với \(k^2\): \(%d\cdot %d=%d\).' % (k * k, s2, k * k * s2), 'NB')

    def i9(r):
        g = G(r)
        return mcq(r, g.intro() + 'Số trung bình của mẫu số liệu là' + RT, D(g.mean()),
                   [D(sum(g.c(i) for i in range(g.k)) / g.k), D(sum(F(n) * g.a[i] for i, n in enumerate(g.n_)) / g.N), D(g.mean() - F(g.h, 2)), D(sum(F(n) * g.a[i + 1] for i, n in enumerate(g.n_)) / g.N)],
                   msol(g), 'TH')

    def i10(r):
        g = G(r)
        v = g.var()
        return mcq(r, g.intro() + 'Phương sai của mẫu số liệu là' + RT, D(v), [D(math.sqrt(v)), D(v * g.N / (g.N - 1)), D(v + g.h), D(v / 2)], vsol(g), 'TH')

    def i11(r):
        g = G(r)
        s = g.sd()
        return mcq(r, g.intro() + 'Độ lệch chuẩn của mẫu số liệu là' + RT, D(s), [D(g.var()), D(math.sqrt(g.var() * g.N / (g.N - 1))), D(s + 1), D(s / 2)], vsol(g), 'TH')

    def two(r):
        c = r.choice(CTX); k = r.randint(4, 5)
        A = G(r, k=k, ctx=c); B = G(r, k=k, ctx=c)
        B.h, B.a = A.h, A.a
        tb = vtable([A.qty, 'Mẫu A', 'Mẫu B'], A.groups(), [r'\(%d\)' % x for x in A.n_], [r'\(%d\)' % x for x in B.n_])
        return A, B, 'Bảng sau thống kê %s ở hai mẫu A và B (tần số):%s' % (A.desc, tb)

    def i12(r):
        A, B, intro = two(r)
        if abs(A.sd() - B.sd()) < .05:
            return i12(r)
        better = 'A' if A.sd() < B.sd() else 'B'
        return mcq(r, intro + 'Xét theo độ lệch chuẩn, khẳng định nào sau đây đúng?', 'Số liệu của mẫu %s đồng đều hơn.' % better,
                   ['Số liệu của mẫu %s đồng đều hơn.' % ('B' if better == 'A' else 'A'), 'Hai mẫu đồng đều như nhau.', 'Mẫu có số trung bình lớn hơn thì đồng đều hơn.'],
                   r'\(s_A\approx %s\), \(s_B\approx %s\).' % (dec(A.sd()), dec(B.sd())), 'TH')

    def ii1(r):
        g = G(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        x, v, s = g.mean(), g.var(), g.sd()
        return tf(g.intro(), [
            ('Cỡ mẫu bằng \\(%d\\).' % (g.N if oa else g.N - g.n_[-1]), oa, 'NB'),
            ('Số trung bình \\(\\overline{x}\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(x if ob else x + F(g.h, 2)), ob, 'NB'),
            ('Phương sai \\(s^2\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(v if oc else v * g.N / (g.N - 1)), oc or dec(v) == dec(v * g.N / (g.N - 1)), 'TH'),
            ('Độ lệch chuẩn \\(s\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(s if od else s + F(1, 2)), od, 'VD')],
            vsol(g))

    def ii2(r):
        A, B, intro = two(r)
        if abs(A.sd() - B.sd()) < .05:
            return ii2(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        better = 'B' if B.sd() < A.sd() else 'A'
        return tf(intro, [
            ('Số trung bình của mẫu A xấp xỉ \\(%s\\).' % dec(A.mean() if oa else A.mean() + 1), oa, 'NB'),
            ('Số trung bình của mẫu B xấp xỉ \\(%s\\).' % dec(B.mean() if ob else B.mean() - 1), ob, 'NB'),
            ('Độ lệch chuẩn của mẫu A xấp xỉ \\(%s\\).' % dec(A.sd() if oc else A.var()), oc or dec(A.sd()) == dec(A.var()), 'TH'),
            ('Số liệu của mẫu %s đồng đều hơn.' % (better if od else ('A' if better == 'B' else 'B')), od, 'VD')],
            r'\(\overline{x}_A\approx %s,\ \overline{x}_B\approx %s\); \(s_A\approx %s,\ s_B\approx %s\).' % (dec(A.mean()), dec(B.mean()), dec(A.sd()), dec(B.sd())))

    def ii3(r):
        g = G(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        S = sum(F(n) * g.c(i) for i, n in enumerate(g.n_))
        return tf(g.intro(), [
            ('Giá trị đại diện của nhóm \\(%s\\) là \\(%s\\).' % (g.grp(0), num(g.c(0) if oa else g.a[1])), oa, 'NB'),
            ('\\(n_1c_1+n_2c_2+\\dots+n_kc_k=%s\\).' % num(S if ob else S + g.N), ob, 'NB'),
            ('Phương sai \\(s^2\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(g.var() if oc else g.var() + g.h), oc, 'TH'),
            ('Độ lệch chuẩn \\(s\\approx %s\\) (làm tròn đến hàng phần trăm).' % dec(g.sd() if od else g.sd() * 2), od, 'VD')],
            r'\(\sum n_ic_i=%s\). ' % num(S) + vsol(g))

    def ii4(r):
        g = G(r)
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        c = r.randint(2, 9)
        return tf(g.intro(), [
            ('Khoảng biến thiên của mẫu số liệu bằng \\(%s\\).' % num(g.R() if oa else g.a[-2] - g.a[0]), oa, 'NB'),
            ('Số trung bình \\(\\overline{x}\\approx %s\\).' % dec(g.mean() if ob else g.mean() - 1), ob, 'NB'),
            ('Độ lệch chuẩn \\(s\\approx %s\\).' % dec(g.sd() if oc else g.sd() + 1), oc, 'TH'),
            ('Nếu mỗi giá trị của mẫu tăng thêm \\(%d\\) thì độ lệch chuẩn của mẫu mới xấp xỉ \\(%s\\).' % (c, dec(g.sd() if od else g.sd() + c)), od, 'VD')],
            vsol(g) + ' Cộng cùng một số vào mọi giá trị thì độ lệch chuẩn không đổi.')

    def sh(q, val, sol, lv):
        a, w = fit4(val)
        return short(q + (' (làm tròn kết quả đến %s)' % w if w else '') + '.', a, sol, lv)

    def iii1(r):
        g = G(r)
        return sh(g.intro() + 'Tính số trung bình của mẫu số liệu', g.mean(), msol(g), 'TH')

    def iii2(r):
        g = G(r)
        return sh(g.intro() + 'Tính phương sai của mẫu số liệu', g.var(), vsol(g), 'TH')

    def iii3(r):
        g = G(r)
        return sh(g.intro() + 'Tính độ lệch chuẩn của mẫu số liệu', g.sd(), vsol(g), 'TH')

    def iii4(r):
        g = G(r, k=r.randint(4, 5))
        return sh(g.intro() + 'Tính độ lệch chuẩn của mẫu số liệu', g.sd(), vsol(g), 'TH')

    def iii5(r):
        A, B, intro = two(r)
        if abs(A.sd() - B.sd()) < .1:
            return iii5(r)
        return sh(intro + 'Tính giá trị tuyệt đối của hiệu hai độ lệch chuẩn \\(|s_A-s_B|\\)', abs(A.sd() - B.sd()),
                  r'\(s_A\approx %s,\ s_B\approx %s\).' % (dec(A.sd(), 4), dec(B.sd(), 4)), 'VD')

    def iii6(r):
        g = G(r, k=r.randint(4, 5))
        j = r.randrange(g.k)
        x = g.n_[j]
        M = g.mean()
        if M.denominator not in (1, 2, 4, 5, 10, 20, 25, 50, 100) or g.c(j) == M:
            return iii6(r)
        tb = g.table([r'\(x\)' if i == j else r'\(%d\)' % n for i, n in enumerate(g.n_)])
        S0 = sum(F(n) * g.c(i) for i, n in enumerate(g.n_) if i != j); N0 = g.N - x
        return short('Cho mẫu số liệu ghép nhóm về %s:%sBiết số trung bình của mẫu số liệu bằng \\(%s\\). Tìm \\(x\\).' % (g.desc, tb, dec(M)), x,
                     r'\(\dfrac{%s+%sx}{%d+x}=%s\Leftrightarrow x=%d\).' % (num(S0), num(g.c(j)), N0, dec(M), x), 'VD')

    def mnum(r, correct, wrong, q, sol, lv):
        return mcq(r, q, m(num(correct)), [m(num(w)) for w in wrong], sol, lv)

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
