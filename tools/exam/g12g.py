# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 12 HK2, Chương VI: Xác suất có điều kiện (Bài 18–19).
Dạng câu hỏi tham khảo cấu trúc bộ đề ôn tập theo bài (GV Ngô Đức Tài); số liệu, bối cảnh do máy tự sinh."""
from fractions import Fraction as F
from itertools import product
import core
from core import num, m, pick, nz, fit4
from g12 import lesson

TF = lambda r: r.random() < .5


def _eq(x):
    """D2/D3 đánh dấu ¤ khi giá trị đúng bằng số thập phân (không phải làm tròn): '≈ ¤0,4' → '= 0,4'."""
    if isinstance(x, str):
        return x.replace('\\approx ¤', '=').replace('¤', '')
    if isinstance(x, (list, tuple)):
        return type(x)(_eq(y) for y in x)
    return x


mcq, tf, short = [(lambda f: (lambda *a: f(*[_eq(x) for x in a])))(f) for f in (core.mcq, core.tf, core.short)]


def pv(x):
    """xác suất: thập phân nếu gọn (≤ 3 chữ số sau dấu phẩy), ngược lại phân số"""
    x = F(x)
    for k in (1, 10, 100, 1000, 10000):
        if (x * k).denominator == 1:
            s = ('%.4f' % float(x)).rstrip('0').rstrip('.')
            return s.replace('.', '{,}')
    return num(x)


def mp(r, correct, wrong, q, sol, lv):
    return mcq(r, q, r'\(%s\)' % pv(correct), [r'\(%s\)' % pv(w) for w in wrong if 0 <= w <= 1 or True], sol, lv)


def sh(q, val, sol, lv):
    a, w = fit4(val)
    return short(q + (' (làm tròn kết quả đến %s)' % w if w else '') + '.', a, sol, lv)


def P(x):
    return F(x, 100)


def pct(x):
    return r'%s\%%' % num(x * 100) if (x * 100).denominator == 1 else pv(x)


TABLES = [  # (đối tượng, hàng A / không A, cột B / không B)
    ('học sinh khối 12', ('Bị cận thị', 'Không bị cận thị'), ('Nam', 'Nữ'), 'bị cận thị', 'là nam'),
    ('học sinh', ('Thích bóng đá', 'Không thích bóng đá'), ('Nam', 'Nữ'), 'thích bóng đá', 'là nam'),
    ('bệnh nhân', ('Khỏi bệnh', 'Không khỏi'), ('Dùng thuốc X', 'Dùng thuốc Y'), 'khỏi bệnh', 'dùng thuốc X'),
    ('khách hàng', ('Mua hàng', 'Không mua'), ('Dưới 30 tuổi', 'Từ 30 tuổi'), 'mua hàng', 'dưới 30 tuổi'),
    ('sản phẩm', ('Đạt chuẩn', 'Không đạt'), ('Máy I', 'Máy II'), 'đạt chuẩn', 'do máy I sản xuất'),
]



def OB(t):
    """Danh từ chỉ đối tượng khảo sát: sản phẩm không gọi là người."""
    return 'sản phẩm' if t[0] == 'sản phẩm' else 'người'


def one(o):
    """'viên bi trắng' → 'viên'; 'sản phẩm tốt' → 'sản phẩm'."""
    return 'sản phẩm' if o.startswith('sản phẩm') else o.split()[0]


def table2(r):
    t = r.choice(TABLES)
    a, b, c, d = [r.randint(10, 90) for _ in range(4)]   # a: A∩B, b: A∩B̄, c: Ā∩B, d: Ā∩B̄
    html = ('<table class="bbt"><tr><th></th><th>%s</th><th>%s</th></tr><tr><th>%s</th><td>%d</td><td>%d</td></tr><tr><th>%s</th><td>%d</td><td>%d</td></tr></table>'
            % (t[2][0], t[2][1], t[1][0], a, b, t[1][1], c, d))
    return t, (a, b, c, d), html


BALLS = [('quả cầu đỏ', 'quả cầu xanh'), ('viên bi trắng', 'viên bi đen'), ('vé trúng thưởng', 'vé không trúng thưởng'), ('sản phẩm tốt', 'sản phẩm lỗi')]


# =====================================================================
# Bài 18. Xác suất có điều kiện
# =====================================================================
@lesson('g12-prob-01')
def _b18():
    def i1(r):
        return mcq(r, r'Cho hai biến cố \(A, B\) với \(P(B)>0\). Xác suất của \(A\) với điều kiện \(B\) được tính bởi',
                   r'\(P(A|B)=\dfrac{P(AB)}{P(B)}\)', [r'\(P(A|B)=\dfrac{P(AB)}{P(A)}\)', r'\(P(A|B)=P(A)\cdot P(B)\)', r'\(P(A|B)=\dfrac{P(A)}{P(B)}\)'],
                   'Định nghĩa xác suất có điều kiện.', 'NB')

    def i2(r):
        pb = P(r.randrange(20, 95, 5)); pab = P(r.randrange(5, int(pb * 100), 5))
        return mp(r, pab / pb, [pab * pb, pb - pab, pab / (1 - pb) if pb != F(1, 2) else pab + pb], r'Cho hai biến cố \(A, B\) với \(P(B)=%s\), \(P(AB)=%s\). Giá trị \(P(A|B)\) bằng' % (pv(pb), pv(pab)),
                  r'\(P(A|B)=\dfrac{%s}{%s}=%s\).' % (pv(pab), pv(pb), pv(pab / pb)), 'NB')

    def i3(r):
        pb = P(r.randrange(20, 95, 5)); pa_b = P(r.randrange(10, 95, 5))
        v = pb * pa_b
        return mp(r, v, [pa_b / pb if pa_b < pb else pb + pa_b - 1 if pb + pa_b > 1 else pb * (1 - pa_b), pb + pa_b - pb * pa_b, (1 - pb) * pa_b], r'Cho \(P(B)=%s\) và \(P(A|B)=%s\). Khi đó \(P(AB)\) bằng' % (pv(pb), pv(pa_b)),
                  r'\(P(AB)=P(B)\cdot P(A|B)=%s\).' % pv(v), 'NB')

    def i4(r):
        pa, pb = P(r.randrange(10, 95, 5)), P(r.randrange(10, 95, 5))
        return mp(r, pa, [pb, pa * pb, 1 - pa], r'Cho hai biến cố độc lập \(A, B\) với \(P(A)=%s\), \(P(B)=%s\). Giá trị \(P(A|B)\) bằng' % (pv(pa), pv(pb)),
                  r'\(A, B\) độc lập nên \(P(A|B)=P(A)=%s\).' % pv(pa), 'NB')

    def i5(r):
        t, (a, b, c, d), html = table2(r)
        v = F(a, a + c)
        return mp(r, v, [F(a, a + b + c + d), F(a, a + b), F(c, a + c)], r'Kết quả khảo sát một nhóm %s cho bởi bảng sau:%sChọn ngẫu nhiên một %s trong nhóm. Biết %s đó %s, xác suất %s đó %s là' % (t[0], html, OB(t), OB(t), t[4], OB(t), t[3]),
                  r'Trong \(%d\) %s thoả mãn điều kiện, có \(%d\) %s %s: \(\dfrac{%d}{%d}\).' % (a + c, OB(t), a, OB(t), t[3], a, a + c), 'NB')

    def i6(r):
        x, y = r.randint(3, 9), r.randint(3, 9); o = r.choice(BALLS)
        v = F(x - 1, x + y - 1)
        return mp(r, v, [F(x, x + y), F(x - 1, x + y), F(x, x + y - 1)], r'Một hộp có \(%d\) %s và \(%d\) %s. Lấy lần lượt hai lần, mỗi lần một %s, không hoàn lại. Biết lần thứ nhất lấy được %s, xác suất lần thứ hai cũng lấy được %s là' % (x, o[0], y, o[1], one(o[0]), o[0], o[0]),
                  r'Sau lần thứ nhất còn \(%d\) %s trong \(%d\): \(\dfrac{%d}{%d}\).' % (x - 1, o[0], x + y - 1, x - 1, x + y - 1), 'NB')

    def dice(cond, ev):
        om = [(i, j) for i in range(1, 7) for j in range(1, 7)]
        B = [w for w in om if cond(w)]
        AB = [w for w in B if ev(w)]
        return F(len(AB), len(B)), len(AB), len(B)

    def i7(r):
        k = r.randint(0, 2)
        if k == 0:
            s = r.randint(5, 9); t = r.randint(1, 6)
            v, n1, n2 = dice(lambda w: w[0] + w[1] == s, lambda w: w[0] == t)
            if n1 == 0:
                return i7(r)
            q = r'Gieo hai con xúc xắc cân đối. Biết tổng số chấm bằng \(%d\), xác suất con thứ nhất xuất hiện mặt \(%d\) chấm là' % (s, t)
        elif k == 1:
            t = r.randint(2, 5)
            v, n1, n2 = dice(lambda w: w[0] % 2 == 1, lambda w: w[0] >= t)
            q = r'Gieo một con xúc xắc cân đối. Biết xuất hiện mặt lẻ, xác suất số chấm không nhỏ hơn \(%d\) là' % t
            v = F(len([x for x in (1, 3, 5) if x >= t]), 3); n1, n2 = len([x for x in (1, 3, 5) if x >= t]), 3
        else:
            s = r.randint(6, 9)
            v, n1, n2 = dice(lambda w: w[0] + w[1] >= s, lambda w: w[0] == w[1])
            q = r'Gieo hai con xúc xắc cân đối. Biết tổng số chấm không nhỏ hơn \(%d\), xác suất hai con xuất hiện cùng số chấm là' % s
        return mp(r, v, [F(n1, 36), F(n1 + 1, n2), F(n2 - n1, n2) if n2 != 2 * n1 else F(1, 6)], q, r'Có \(%d\) kết quả thoả mãn điều kiện, trong đó \(%d\) kết quả thuận lợi: \(\dfrac{%d}{%d}\).' % (n2, n1, n1, n2), 'NB')

    def i8(r):
        pa_b = P(r.randrange(5, 100, 5))
        return mp(r, 1 - pa_b, [pa_b, 1 - pa_b / 2, pa_b / 2], r'Cho \(P(A|B)=%s\). Khi đó \(P(\overline A|B)\) bằng' % pv(pa_b), r'\(P(\overline A|B)=1-P(A|B)=%s\).' % pv(1 - pa_b), 'NB')

    def i9(r):
        t, (a, b, c, d), html = table2(r)
        v = F(a, a + b)
        return mp(r, v, [F(a, a + c), F(a, a + b + c + d), F(b, a + b)], r'Kết quả khảo sát một nhóm %s cho bởi bảng sau:%sChọn ngẫu nhiên một %s. Biết %s đó %s, xác suất %s đó %s là' % (t[0], html, OB(t), OB(t), t[3], OB(t), t[4]),
                  r'Có \(%d\) %s %s, trong đó \(%d\) %s %s: \(\dfrac{%d}{%d}\).' % (a + b, OB(t), t[3], a, OB(t), t[4], a, a + b), 'TH')

    def i10(r):
        x, y = r.randint(3, 9), r.randint(3, 9); o = r.choice(BALLS)
        v = F(x, x + y) * F(x - 1, x + y - 1)
        return mp(r, v, [F(x, x + y) ** 2, F(x - 1, x + y - 1), F(x, x + y) * F(x - 1, x + y)], r'Một hộp có \(%d\) %s và \(%d\) %s. Lấy lần lượt không hoàn lại hai lần, mỗi lần một %s. Xác suất cả hai lần đều lấy được %s là' % (x, o[0], y, o[1], one(o[0]), o[0]),
                  r'\(P=\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}=%s\).' % (x, x + y, x - 1, x + y - 1, pv(v)), 'TH')

    def i11(r):
        p1, p2 = P(r.randrange(60, 100, 2)), P(r.randrange(60, 100, 5))
        return mp(r, p1 * p2, [p1 + p2 - 1, p2, p1 * (1 - p2)], r'Một sản phẩm phải qua hai lần kiểm tra mới được xuất xưởng. Có \(%s\) sản phẩm qua được lần kiểm tra thứ nhất; trong số đó \(%s\) qua được lần thứ hai. Xác suất một sản phẩm được xuất xưởng là' % (pct(p1), pct(p2)),
                  r'\(P(AB)=P(A)\cdot P(B|A)=%s\cdot %s=%s\).' % (pv(p1), pv(p2), pv(p1 * p2)), 'TH')

    def i12(r):
        pa, pb = P(r.randrange(30, 80, 2)), P(r.randrange(30, 80, 2))
        pab = P(r.randrange(10, int(min(pa, pb) * 100), 2))
        pu = pa + pb - pab
        if pu > 1:
            return i12(r)
        v = pab / pb
        return mcq(r, r'Trong một nhóm học sinh, có \(%s\) thích môn Toán, \(%s\) thích môn Văn và \(%s\) thích cả hai môn. Chọn ngẫu nhiên một học sinh. Biết học sinh đó thích Văn, xác suất học sinh đó thích Toán xấp xỉ' % (pct(pa), pct(pb), pct(pab)),
                   r'\(%s\)' % D2(v), [r'\(%s\)' % D2(x) for x in (pab / pa, pab, pb - pab)], r'\(P(T|V)=\dfrac{%s}{%s}\approx %s\).' % (pv(pab), pv(pb), D2(v)), 'TH')

    def ii1(r):
        p1 = P(r.randrange(50, 95, 5)); p2 = P(r.randrange(50, 95, 5)); p3 = P(r.randrange(10, 60, 5))
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Bạn An làm hai thí nghiệm liên tiếp. Thí nghiệm thứ nhất thành công với xác suất \(%s\). Nếu thí nghiệm thứ nhất thành công thì thí nghiệm thứ hai thành công với xác suất \(%s\); nếu không thì xác suất này là \(%s\). Gọi \(A\): "thí nghiệm thứ nhất thành công", \(B\): "thí nghiệm thứ hai thành công".' % (pv(p1), pv(p2), pv(p3)), [
            (r'\(P(B|A)=%s\).' % pv(p2 if oa else p3), oa or p2 == p3, 'NB'),
            (r'\(P(\overline B|A)=%s\).' % pv(1 - p2 if ob else p3), ob or 1 - p2 == p3, 'NB'),
            (r'\(P(AB)=%s\).' % pv(p1 * p2 if oc else p2), oc or p1 * p2 == p2, 'TH'),
            (r'\(P(\overline A\,\overline B)=%s\).' % pv((1 - p1) * (1 - p3) if od else (1 - p1) * p3), od or (1 - p3) == p3, 'VD')],
            r'\(P(AB)=%s\cdot %s=%s\); \(P(\overline A\,\overline B)=P(\overline A)P(\overline B|\overline A)=%s\cdot %s=%s\).' % (pv(p1), pv(p2), pv(p1 * p2), pv(1 - p1), pv(1 - p3), pv((1 - p1) * (1 - p3))))

    def ii2(r):
        t, (a, b, c, d), html = table2(r)
        N = a + b + c + d
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Khảo sát \(%d\) %s, kết quả cho bởi bảng sau. Chọn ngẫu nhiên một %s.%s' % (N, t[0], OB(t), html), [
            (r'Xác suất chọn được %s %s là \(%s\).' % (OB(t), t[3], num(F(a + b, N)) if oa else num(F(a + c, N))), oa or a + b == a + c, 'NB'),
            (r'Xác suất chọn được %s %s là \(%s\).' % (OB(t), t[4], num(F(a + c, N)) if ob else num(F(a, N))), ob, 'NB'),
            (r'Xác suất %s được chọn %s, biết %s đó %s, là \(%s\).' % (OB(t), t[3], OB(t), t[4], num(F(a, a + c)) if oc else num(F(a, a + b))), oc or a + c == a + b, 'TH'),
            (r'Xác suất %s được chọn %s, biết %s đó %s, là \(%s\).' % (OB(t), t[4], OB(t), t[3], num(F(a, a + b)) if od else num(F(a, N))), od, 'VD')],
            r'\(P(A)=\dfrac{%d}{%d}\), \(P(B)=\dfrac{%d}{%d}\), \(P(A|B)=\dfrac{%d}{%d}\), \(P(B|A)=\dfrac{%d}{%d}\).' % (a + b, N, a + c, N, a, a + c, a, a + b))

    def ii3(r):
        pa, pb = P(r.randrange(20, 80, 5)), P(r.randrange(20, 80, 5)); pa_b = P(r.randrange(10, 90, 5))
        pab = pb * pa_b
        if pab > pa or pa + pb - pab > 1:
            return ii3(r)
        indep = pab == pa * pb
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Cho hai biến cố \(A, B\) với \(P(A)=%s\), \(P(B)=%s\), \(P(A|B)=%s\).' % (pv(pa), pv(pb), pv(pa_b)), [
            (r'\(P(AB)=%s\).' % pv(pab if oa else pa_b), oa or pab == pa_b, 'NB'),
            (r'\(P(\overline A|B)=%s\).' % pv(1 - pa_b if ob else 1 - pa), ob or pa == pa_b, 'NB'),
            (r'\(P(B|A)=%s\).' % (pv(pab / pa) if oc else pv(pa_b)), oc or pab / pa == pa_b, 'TH'),
            (r'Hai biến cố \(A\) và \(B\) %s.' % ('độc lập' if indep == od else 'không độc lập'), od, 'VD')],
            r'\(P(AB)=%s\), \(P(B|A)=\dfrac{P(AB)}{P(A)}=%s\); \(P(AB)%s P(A)P(B)=%s\).' % (pv(pab), pv(pab / pa), '=' if indep else r'\neq', pv(pa * pb)))

    def ii4(r):
        s = r.randint(6, 9)
        om = [(i, j) for i in range(1, 7) for j in range(1, 7)]
        B = [w for w in om if w[0] + w[1] >= s]
        A = [w for w in om if w[0] == 6]
        AB = [w for w in B if w[0] == 6]
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Gieo hai con xúc xắc cân đối. Gọi \(A\): "con thứ nhất ra mặt 6 chấm", \(B\): "tổng số chấm không nhỏ hơn \(%d\)".' % s, [
            (r'\(P(A)=\dfrac16\).', True if oa else True, 'NB'),
            (r'Số kết quả thuận lợi cho \(B\) là \(%d\).' % (len(B) if ob else len(B) + 1), ob, 'NB'),
            (r'\(P(AB)=%s\).' % num(F(len(AB), 36) if oc else F(len(AB), len(B))), oc, 'TH'),
            (r'\(P(A|B)=%s\).' % num(F(len(AB), len(B)) if od else F(len(AB), 36)), od, 'VD')],
            r'\(|B|=%d\), \(|AB|=%d\); \(P(A|B)=\dfrac{%d}{%d}\).' % (len(B), len(AB), len(AB), len(B)))

    def iii1(r):
        t, (a, b, c, d), html = table2(r)
        v = F(a, a + c)
        return sh(r'Kết quả khảo sát một nhóm %s cho bởi bảng sau:%sChọn ngẫu nhiên một %s. Biết %s đó %s, tính xác suất %s đó %s' % (t[0], html, OB(t), OB(t), t[4], OB(t), t[3]), v,
                  r'\(\dfrac{%d}{%d}\approx %s\).' % (a, a + c, D2(v)), 'TH')

    def iii2(r):
        x, y = r.randint(4, 12), r.randint(4, 12); o = r.choice(BALLS)
        v = F(y, x + y - 1)
        return sh(r'Một hộp có \(%d\) %s và \(%d\) %s. Lấy lần lượt không hoàn lại hai lần, mỗi lần một %s. Biết lần thứ nhất lấy được %s, tính xác suất lần thứ hai lấy được %s' % (x, o[0], y, o[1], one(o[0]), o[0], o[1]), v,
                  r'\(\dfrac{%d}{%d}\approx %s\).' % (y, x + y - 1, D2(v)), 'TH')

    def iii3(r):
        pa, pb = P(r.randrange(20, 80, 2)), P(r.randrange(20, 80, 2)); pu = P(r.randrange(max(int(pa * 100), int(pb * 100)) + 2, 100, 2))
        pab = pa + pb - pu
        if pab <= 0:
            return iii3(r)
        v = pab / pb
        return sh(r'Cho \(P(A)=%s\), \(P(B)=%s\), \(P(A\cup B)=%s\). Tính \(P(A|B)\)' % (pv(pa), pv(pb), pv(pu)), v,
                  r'\(P(AB)=%s\), \(P(A|B)=\dfrac{%s}{%s}\approx %s\).' % (pv(pab), pv(pab), pv(pb), D2(v)), 'TH')

    def iii4(r):
        om = [(i, j) for i in range(1, 7) for j in range(1, 7)]
        s1, s2, k = r.randint(5, 10), r.randint(3, 11), r.randint(3, 6)
        conds = [('hai con xuất hiện số chấm khác nhau', lambda w: w[0] != w[1]), ('tổng số chấm không nhỏ hơn \\(%d\\)' % s1, lambda w: sum(w) >= s1),
                 ('có ít nhất một con ra mặt chẵn', lambda w: w[0] % 2 == 0 or w[1] % 2 == 0), ('con thứ nhất ra mặt lẻ', lambda w: w[0] % 2 == 1)]
        evs = [('có ít nhất một con ra mặt từ \\(%d\\) chấm trở lên' % k, lambda w: max(w) >= k), ('tổng số chấm bằng \\(%d\\)' % s2, lambda w: sum(w) == s2),
               ('tích số chấm là số chẵn', lambda w: w[0] * w[1] % 2 == 0), ('hai con ra cùng số chấm', lambda w: w[0] == w[1])]
        (cd, cf), (ed, ef) = r.choice(conds), r.choice(evs)
        B = [w for w in om if cf(w)]
        AB = [w for w in B if ef(w)]
        if not AB or len(AB) == len(B):
            return iii4(r)
        v = F(len(AB), len(B))
        return sh(r'Gieo hai con xúc xắc cân đối. Biết %s, tính xác suất %s' % (cd, ed), v,
                  r'Có \(%d\) kết quả thoả mãn điều kiện, trong đó \(%d\) kết quả thuận lợi: \(\dfrac{%d}{%d}\approx %s\).' % (len(B), len(AB), len(AB), len(B), D2(v)), 'TH')

    def iii5(r):
        x, y = r.randint(4, 10), r.randint(3, 8); o = r.choice(BALLS)
        v = F(x, x + y) * F(x - 1, x + y - 1) * F(y, x + y - 2)
        return sh(r'Một hộp có \(%d\) %s và \(%d\) %s. Lấy lần lượt không hoàn lại ba lần, mỗi lần một %s. Tính xác suất hai lần đầu lấy được %s và lần thứ ba lấy được %s' % (x, o[0], y, o[1], one(o[0]), o[0], o[1]), v,
                  r'\(\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}\approx %s\).' % (x, x + y, x - 1, x + y - 1, y, x + y - 2, D2(v)), 'VD')

    def iii6(r):
        y = r.randint(2, 8); n = r.randint(y + 2, y + 12)
        # P(lần 2 cùng loại | lần 1 loại đỏ) = (n−1)/(n+y−1) → cho giá trị, tìm n
        v = F(n - 1, n + y - 1)
        return short(r'Một hộp có \(n\) quả cầu đỏ và \(%d\) quả cầu xanh. Lấy lần lượt không hoàn lại hai quả. Biết rằng xác suất lần thứ hai lấy được quả đỏ, với điều kiện lần thứ nhất lấy được quả đỏ, bằng \(%s\). Tìm \(n\).' % (y, num(v)), n,
                     r'\(\dfrac{n-1}{n+%d}=%s\Rightarrow n=%d\).' % (y - 1, num(v), n), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def D2(x):
    from decimal import Decimal, ROUND_HALF_UP
    d = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, F) else Decimal(repr(float(x)))
    t = format(d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP), 'f')
    t = t.rstrip('0').rstrip('.') if '.' in t else t
    return ('¤' if isinstance(x, F) and F(t) == x else '') + t.replace('.', '{,}')


# =====================================================================
# Bài 19. Công thức xác suất toàn phần và công thức Bayes
# =====================================================================
FACT = [('nhà máy', 'phân xưởng I', 'phân xưởng II', 'lỗi'), ('cửa hàng', 'nhà cung cấp A', 'nhà cung cấp B', 'hỏng'),
        ('xí nghiệp', 'dây chuyền I', 'dây chuyền II', 'không đạt chuẩn')]


@lesson('g12-prob-02')
def _b19():
    def i1(r):
        return mcq(r, r'Cho hai biến cố \(A, B\) với \(0<P(B)<1\). Công thức xác suất toàn phần là',
                   r'\(P(A)=P(B)P(A|B)+P(\overline B)P(A|\overline B)\)', [r'\(P(A)=P(A|B)+P(A|\overline B)\)', r'\(P(A)=P(B)P(A|B)\)', r'\(P(A)=P(B)P(B|A)+P(\overline B)P(\overline B|A)\)'],
                   'Công thức xác suất toàn phần.', 'NB')

    def i2(r):
        return mcq(r, r'Cho hai biến cố \(A, B\) với \(P(A)>0,\ P(B)>0\). Công thức Bayes là',
                   r'\(P(B|A)=\dfrac{P(B)\cdot P(A|B)}{P(A)}\)', [r'\(P(B|A)=\dfrac{P(A)\cdot P(A|B)}{P(B)}\)', r'\(P(B|A)=P(B)\cdot P(A|B)\)', r'\(P(B|A)=\dfrac{P(A|B)}{P(A)\cdot P(B)}\)'],
                   'Công thức Bayes.', 'NB')

    def i3(r):
        pb, p1, p2 = P(r.randrange(10, 95, 5)), P(r.randrange(5, 100, 5)), P(r.randrange(5, 100, 5))
        v = pb * p1 + (1 - pb) * p2
        return mp(r, v, [p1 + p2 if p1 + p2 <= 1 else (p1 + p2) / 2, pb * p1, pb * p2 + (1 - pb) * p1], r'Cho \(P(B)=%s\), \(P(A|B)=%s\), \(P(A|\overline B)=%s\). Khi đó \(P(A)\) bằng' % (pv(pb), pv(p1), pv(p2)),
                  r'\(P(A)=%s\cdot %s+%s\cdot %s=%s\).' % (pv(pb), pv(p1), pv(1 - pb), pv(p2), pv(v)), 'NB')

    def i4(r):
        pb, p1, pa = P(r.randrange(10, 95, 5)), P(r.randrange(5, 100, 5)), None
        pa = P(r.randrange(5, 100, 5))
        if pb * p1 > pa or pa - pb * p1 > 1 - pb:          # 0 ≤ P(A∩B̄) ≤ P(B̄)
            return i4(r)
        v = pb * p1 / pa
        return mcq(r, r'Cho \(P(A)=%s\), \(P(B)=%s\), \(P(A|B)=%s\). Khi đó \(P(B|A)\) bằng' % (pv(pa), pv(pb), pv(p1)), r'\(%s\)' % pv(v),
                   [r'\(%s\)' % pv(x) for x in (pa * p1 / pb if pa * p1 <= pb else p1 * pb, pb * p1, p1)], r'\(P(B|A)=\dfrac{%s\cdot %s}{%s}=%s\).' % (pv(pb), pv(p1), pv(pa), pv(v)), 'NB')

    def i5(r):
        f = r.choice(FACT); x = P(r.randrange(20, 80, 5)); d1, d2 = P(r.randrange(1, 10)), P(r.randrange(1, 10))
        return mp(r, x * d1, [d1, x * d2, (1 - x) * d1], r'Trong một %s, %s cung cấp \(%s\) sản phẩm, %s cung cấp phần còn lại. Tỉ lệ sản phẩm %s của %s là \(%s\). Chọn ngẫu nhiên một sản phẩm. Xác suất sản phẩm đó của %s và là sản phẩm %s là' % (f[0], f[1], pct(x), f[2], f[3], f[1], pct(d1), f[1], f[3]),
                  r'\(P=%s\cdot %s=%s\).' % (pv(x), pv(d1), pv(x * d1)), 'NB')

    def i6(r):
        f = r.choice(FACT); x = P(r.randrange(20, 80, 5)); d1, d2 = P(r.randrange(1, 10)), P(r.randrange(1, 10))
        v = x * d1 + (1 - x) * d2
        if d1 == d2:
            return i6(r)
        return mp(r, v, [d1 + d2, (d1 + d2) / 2, x * d2 + (1 - x) * d1], r'Trong một %s, %s cung cấp \(%s\) sản phẩm, %s cung cấp phần còn lại. Tỉ lệ sản phẩm %s tương ứng là \(%s\) và \(%s\). Chọn ngẫu nhiên một sản phẩm, xác suất đó là sản phẩm %s là' % (f[0], f[1], pct(x), f[2], f[3], pct(d1), pct(d2), f[3]),
                  r'\(P=%s\cdot %s+%s\cdot %s=%s\).' % (pv(x), pv(d1), pv(1 - x), pv(d2), pv(v)), 'NB')

    def i7(r):
        pb, p = P(r.randrange(5, 100, 5)), P(r.randrange(5, 100, 5))
        return mp(r, 1 - p, [p, 1 - pb, pb * p], r'Cho \(P(B)=%s\) và \(P(A|\overline B)=%s\). Khi đó \(P(\overline A|\overline B)\) bằng' % (pv(pb), pv(p)), r'\(P(\overline A|\overline B)=1-P(A|\overline B)=%s\).' % pv(1 - p), 'NB')

    def i8(r):
        pb, p1, p2 = P(r.randrange(10, 95, 5)), P(r.randrange(5, 100, 5)), P(r.randrange(5, 100, 5))
        pa = pb * p1 + (1 - pb) * p2
        return mcq(r, r'Cho \(P(B)=%s\), \(P(A|B)=%s\), \(P(A|\overline B)=%s\). Biểu thức tính \(P(B|A)\) là' % (pv(pb), pv(p1), pv(p2)),
                   r'\(\dfrac{%s\cdot %s}{%s\cdot %s+%s\cdot %s}\)' % (pv(pb), pv(p1), pv(pb), pv(p1), pv(1 - pb), pv(p2)),
                   [r'\(\dfrac{%s\cdot %s}{%s\cdot %s+%s\cdot %s}\)' % (pv(1 - pb), pv(p2), pv(pb), pv(p1), pv(1 - pb), pv(p2)), r'\(%s\cdot %s\)' % (pv(pb), pv(p1)), r'\(\dfrac{%s}{%s\cdot %s+%s\cdot %s}\)' % (pv(p1), pv(pb), pv(p1), pv(1 - pb), pv(p2))],
                   'Công thức Bayes kết hợp xác suất toàn phần ở mẫu số.', 'NB')

    def i9(r):
        n1, k1, n2, k2 = r.randint(5, 10), 0, r.randint(5, 10), 0
        k1, k2 = r.randint(1, n1 - 1), r.randint(1, n2 - 1)
        v = F(1, 2) * F(k1, n1) + F(1, 2) * F(k2, n2)
        return mp(r, v, [F(k1 + k2, n1 + n2) if F(k1 + k2, n1 + n2) != v else v + F(1, 10), F(k1, n1) * F(k2, n2), F(k1, n1)], r'Hộp I có \(%d\) bi, trong đó \(%d\) bi đỏ; hộp II có \(%d\) bi, trong đó \(%d\) bi đỏ. Chọn ngẫu nhiên một hộp rồi lấy ngẫu nhiên một bi. Xác suất lấy được bi đỏ là' % (n1, k1, n2, k2),
                  r'\(P=\dfrac12\cdot\dfrac{%d}{%d}+\dfrac12\cdot\dfrac{%d}{%d}=%s\).' % (k1, n1, k2, n2, pv(v)), 'TH')

    def i10(r):
        f = r.choice(FACT); x = P(r.randrange(20, 80, 5)); d1, d2 = P(r.randrange(1, 10)), P(r.randrange(1, 10))
        if d1 == d2:
            return i10(r)
        pa = x * d1 + (1 - x) * d2; v = x * d1 / pa
        return mcq(r, r'Trong một %s, %s cung cấp \(%s\) sản phẩm, %s cung cấp phần còn lại; tỉ lệ sản phẩm %s tương ứng là \(%s\) và \(%s\). Chọn ngẫu nhiên một sản phẩm, được sản phẩm %s. Xác suất sản phẩm đó của %s xấp xỉ' % (f[0], f[1], pct(x), f[2], f[3], pct(d1), pct(d2), f[3], f[1]),
                   r'\(%s\)' % D2(v), [r'\(%s\)' % D2(y) for y in (1 - v, x * d1, x)], r'\(P(A)=%s\); \(P=\dfrac{%s}{%s}\approx %s\).' % (pv(pa), pv(x * d1), pv(pa), D2(v)), 'TH')

    def i11(r):
        prev = P(r.randrange(1, 20)); se, fp = P(r.randrange(80, 100)), P(r.randrange(1, 15))
        v = prev * se + (1 - prev) * fp
        return mcq(r, r'Một bệnh có tỉ lệ mắc trong cộng đồng là \(%s\). Một xét nghiệm cho kết quả dương tính với \(%s\) người mắc bệnh và \(%s\) người không mắc bệnh. Xác suất một người được chọn ngẫu nhiên có kết quả dương tính xấp xỉ' % (pct(prev), pct(se), pct(fp)),
                   r'\(%s\)' % D3(v), [r'\(%s\)' % D3(y) for y in (prev * se, se, prev * fp + (1 - prev) * se)], r'\(P(+)=%s\cdot %s+%s\cdot %s\approx %s\).' % (pv(prev), pv(se), pv(1 - prev), pv(fp), D3(v)), 'TH')

    def i12(r):
        prev = P(r.randrange(1, 20)); se, fp = P(r.randrange(80, 100)), P(r.randrange(1, 15))
        pa = prev * se + (1 - prev) * fp; v = prev * se / pa
        return mcq(r, r'Một bệnh có tỉ lệ mắc là \(%s\). Xét nghiệm dương tính với \(%s\) người mắc bệnh và \(%s\) người không mắc. Một người có kết quả dương tính. Xác suất người đó thực sự mắc bệnh xấp xỉ' % (pct(prev), pct(se), pct(fp)),
                   r'\(%s\)' % D2(v), [r'\(%s\)' % D2(y) for y in (se, 1 - v, prev * se)], r'\(P(+)=%s\); \(P(\text{bệnh}|+)=\dfrac{%s}{%s}\approx %s\).' % (pv(pa), pv(prev * se), pv(pa), D2(v)), 'TH')

    def ii1(r):
        f = r.choice(FACT); x = P(r.randrange(20, 80, 5)); d1, d2 = P(r.randrange(1, 10)), P(r.randrange(1, 10))
        if d1 == d2:
            return ii1(r)
        pa = x * d1 + (1 - x) * d2; post = x * d1 / pa
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Trong một %s, %s cung cấp \(%s\) sản phẩm, %s cung cấp phần còn lại; tỉ lệ sản phẩm %s tương ứng là \(%s\) và \(%s\). Chọn ngẫu nhiên một sản phẩm. Gọi \(B\): "sản phẩm của %s", \(A\): "chọn được sản phẩm %s".' % (f[0], f[1], pct(x), f[2], f[3], pct(d1), pct(d2), f[1], f[3]), [
            (r'\(P(B)=%s\).' % pv(x if oa else 1 - x), oa or x == 1 - x, 'NB'),
            (r'\(P(A|\overline B)=%s\).' % pv(d2 if ob else d1), ob, 'NB'),
            (r'\(P(A)=%s\).' % pv(pa if oc else d1 + d2), oc, 'TH'),
            (r'\(P(B|A)\approx %s\).' % D2(post if od else 1 - post), od or D2(post) == D2(1 - post), 'VD')],
            r'\(P(A)=%s\cdot %s+%s\cdot %s=%s\); \(P(B|A)=\dfrac{%s}{%s}\approx %s\).' % (pv(x), pv(d1), pv(1 - x), pv(d2), pv(pa), pv(x * d1), pv(pa), D2(post)))

    def ii2(r):
        prev = P(r.randrange(2, 20, 2)); se, fp = P(r.randrange(80, 100, 2)), P(r.randrange(2, 16, 2))
        pa = prev * se + (1 - prev) * fp; post = prev * se / pa
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Tỉ lệ người mắc một bệnh là \(%s\). Một xét nghiệm cho kết quả dương tính với \(%s\) người mắc bệnh và với \(%s\) người không mắc bệnh. Chọn ngẫu nhiên một người đi xét nghiệm.' % (pct(prev), pct(se), pct(fp)), [
            (r'Xác suất người đó không mắc bệnh là \(%s\).' % pv(1 - prev if oa else prev), oa, 'NB'),
            (r'Xác suất người đó mắc bệnh và có kết quả dương tính là \(%s\).' % pv(prev * se if ob else se), ob, 'NB'),
            (r'Xác suất kết quả dương tính là \(%s\).' % pv(pa if oc else prev * se), oc, 'TH'),
            (r'Biết kết quả dương tính, xác suất người đó mắc bệnh %s \(0{,}5\).' % ('lớn hơn' if (post > F(1, 2)) == od else 'không lớn hơn'), od, 'VD')],
            r'\(P(+)=%s\); \(P(\text{bệnh}|+)=\dfrac{%s}{%s}\approx %s\).' % (pv(pa), pv(prev * se), pv(pa), D2(post)))

    def ii3(r):
        n1, n2 = r.randint(5, 10), r.randint(5, 10); k1, k2 = r.randint(1, n1 - 1), r.randint(1, n2 - 1)
        # chuyển 1 bi từ hộp I sang hộp II rồi lấy 1 bi từ hộp II
        pr = F(k1, n1)
        p = pr * F(k2 + 1, n2 + 1) + (1 - pr) * F(k2, n2 + 1)
        post = pr * F(k2 + 1, n2 + 1) / p
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        return tf(r'Hộp I có \(%d\) bi đỏ và \(%d\) bi xanh; hộp II có \(%d\) bi đỏ và \(%d\) bi xanh. Lấy ngẫu nhiên một bi từ hộp I bỏ sang hộp II, rồi lấy ngẫu nhiên một bi từ hộp II.' % (k1, n1 - k1, k2, n2 - k2), [
            (r'Xác suất bi chuyển sang là bi đỏ bằng \(%s\).' % num(pr if oa else F(k1, n1 - k1) if n1 != 2 * k1 else 1 - pr + F(1, 10)), oa, 'NB'),
            (r'Nếu bi chuyển sang là bi đỏ thì xác suất lấy được bi đỏ từ hộp II là \(%s\).' % num(F(k2 + 1, n2 + 1) if ob else F(k2, n2)), ob or F(k2 + 1, n2 + 1) == F(k2, n2), 'NB'),
            (r'Xác suất lấy được bi đỏ từ hộp II là \(%s\).' % num(p if oc else F(k2, n2)), oc or p == F(k2, n2), 'TH'),
            (r'Biết bi lấy từ hộp II là bi đỏ, xác suất bi chuyển sang là bi đỏ bằng \(%s\).' % num(post if od else pr), od or post == pr, 'VD')],
            r'\(P=\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}+\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}=%s\); Bayes: \(%s\).' % (k1, n1, k2 + 1, n2 + 1, n1 - k1, n1, k2, n2 + 1, num(p), num(post)))

    def ii4(r):
        pc = P(r.randrange(30, 90, 10)); p1, p2 = P(r.randrange(60, 100, 5)), P(r.randrange(20, 60, 5))
        pa = pc * p1 + (1 - pc) * p2
        oa, ob, oc, od = TF(r), TF(r), TF(r), TF(r)
        post = (1 - pc) * p2 / pa
        return tf(r'Có \(%s\) học sinh của một trường chọn học thêm môn Toán. Xác suất đạt điểm giỏi của học sinh có học thêm là \(%s\), của học sinh không học thêm là \(%s\). Chọn ngẫu nhiên một học sinh.' % (pct(pc), pv(p1), pv(p2)), [
            (r'Xác suất học sinh đó không học thêm là \(%s\).' % pv(1 - pc if oa else pc), oa or pc == 1 - pc, 'NB'),
            (r'Xác suất học sinh đó có học thêm và đạt điểm giỏi là \(%s\).' % pv(pc * p1 if ob else p1), ob, 'NB'),
            (r'Xác suất học sinh đó đạt điểm giỏi là \(%s\).' % pv(pa if oc else (p1 + p2) / 2), oc or pa == (p1 + p2) / 2, 'TH'),
            (r'Biết học sinh đó đạt điểm giỏi, xác suất học sinh đó không học thêm xấp xỉ \(%s\).' % D2(post if od else 1 - post), od or D2(post) == D2(1 - post), 'VD')],
            r'\(P(G)=%s\); \(P(\overline T|G)=\dfrac{%s}{%s}\approx %s\).' % (pv(pa), pv((1 - pc) * p2), pv(pa), D2(post)))

    def iii1(r):
        pb, p1, p2 = P(r.randrange(10, 95, 5)), P(r.randrange(5, 100, 5)), P(r.randrange(5, 100, 5))
        v = pb * p1 + (1 - pb) * p2
        return sh(r'Cho \(P(B)=%s\), \(P(A|B)=%s\), \(P(A|\overline B)=%s\). Tính \(P(A)\)' % (pv(pb), pv(p1), pv(p2)), v, r'\(P(A)=%s\).' % pv(v), 'TH')

    def iii2(r):
        pb, p1, p2 = P(r.randrange(10, 95, 5)), P(r.randrange(5, 100, 5)), P(r.randrange(5, 100, 5))
        pa = pb * p1 + (1 - pb) * p2; v = pb * p1 / pa
        return sh(r'Cho \(P(B)=%s\), \(P(A|B)=%s\), \(P(A|\overline B)=%s\). Tính \(P(B|A)\)' % (pv(pb), pv(p1), pv(p2)), v, r'\(P(A)=%s\); \(P(B|A)=\dfrac{%s}{%s}\approx %s\).' % (pv(pa), pv(pb * p1), pv(pa), D2(v)), 'TH')

    def iii3(r):
        n1, n2 = r.randint(5, 12), r.randint(5, 12); k1, k2 = r.randint(1, n1 - 1), r.randint(1, n2 - 1); q = pick(r, [F(1, 2), F(1, 3), F(2, 3)])
        v = q * F(k1, n1) + (1 - q) * F(k2, n2)
        return sh(r'Hộp I có \(%d\) bi (\(%d\) bi đỏ), hộp II có \(%d\) bi (\(%d\) bi đỏ). Chọn hộp I với xác suất \(%s\), hộp II với xác suất \(%s\), rồi lấy ngẫu nhiên một bi từ hộp đã chọn. Tính xác suất lấy được bi đỏ' % (n1, k1, n2, k2, num(q), num(1 - q)), v,
                  r'\(%s\cdot\dfrac{%d}{%d}+%s\cdot\dfrac{%d}{%d}\approx %s\).' % (num(q), k1, n1, num(1 - q), k2, n2, D2(v)), 'TH')

    def iii4(r):  # 30/12/2026: hai phân xưởng (chương trình chỉ yêu cầu hai biến cố B và B đối)
        a = r.randrange(20, 85, 5); b = 100 - a
        d1, d2 = [P(x) for x in r.sample(range(1, 9), 2)]
        if a == b:
            return iii4(r)
        v = P(a) * d1 + P(b) * d2
        return sh(r'Hai phân xưởng sản xuất lần lượt \(%d\%%\) và \(%d\%%\) sản phẩm của một nhà máy, với tỉ lệ phế phẩm tương ứng là \(%s\) và \(%s\). Chọn ngẫu nhiên một sản phẩm. Tính xác suất sản phẩm đó là phế phẩm (viết dưới dạng phần trăm, ví dụ 0,052 ghi là 5,2)' % (a, b, pct(d1), pct(d2)), v * 100,
                  r'\(P=%s\cdot %s+%s\cdot %s=%s\), tức là \(%s\%%\).' % (pv(P(a)), pv(d1), pv(P(b)), pv(d2), pv(v), pv(v * 100)), 'TH')

    def iii5(r):  # VD: bốc thăm không hoàn lại – toàn phần rồi Bayes
        x, y = r.randint(3, 9), r.randint(3, 12); n = x + y; k = r.randint(0, 2)
        win = r'Một hộp có \(%d\) lá thăm, trong đó có \(%d\) lá trúng thưởng. An bốc ngẫu nhiên một lá và không trả lại, sau đó Bình bốc một lá. ' % (n, x)
        if k == 0:       # biết Bình trúng, An cũng trúng
            v = F(x - 1, n - 1); q = 'Biết Bình trúng thưởng, tính xác suất An cũng trúng thưởng'; s = (x, x - 1)
        elif k == 1:     # biết Bình trúng, An không trúng
            v = F(y, n - 1); q = 'Biết Bình trúng thưởng, tính xác suất An không trúng thưởng'; s = (y, x)
        else:            # biết Bình không trúng, An trúng
            v = F(x, n - 1); q = 'Biết Bình không trúng thưởng, tính xác suất An trúng thưởng'; s = (x, y)
        pa = F(x, n) if k < 2 else F(y, n); g = (x, x - 1, y, x) if k < 2 else (x, y, y, y - 1)
        return sh(win + q, v, r'Gọi \(A\): "%s". \(P(A)=\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}+\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}=%s\); xác suất cần tìm là \(\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}:%s=%s\approx %s\).' % (
            'Bình trúng thưởng' if k < 2 else 'Bình không trúng thưởng', g[0], n, g[1], n - 1, g[2], n, g[3], n - 1, num(pa), s[0], n, s[1], n - 1, num(pa), num(v), D2(v)), 'VD')

    def iii6(r):
        n1, n2 = r.randint(5, 9), r.randint(5, 9); k1, k2 = r.randint(1, n1 - 1), r.randint(1, n2 - 1)
        pr = F(k1, n1)
        p = pr * F(k2 + 1, n2 + 1) + (1 - pr) * F(k2, n2 + 1)
        return sh(r'Hộp I có \(%d\) bi đỏ và \(%d\) bi xanh; hộp II có \(%d\) bi đỏ và \(%d\) bi xanh. Lấy ngẫu nhiên một bi từ hộp I bỏ sang hộp II, rồi lấy ngẫu nhiên một bi từ hộp II. Tính xác suất bi lấy ra là bi đỏ' % (k1, n1 - k1, k2, n2 - k2), p,
                  r'\(\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}+\dfrac{%d}{%d}\cdot\dfrac{%d}{%d}=%s\approx %s\).' % (k1, n1, k2 + 1, n2 + 1, n1 - k1, n1, k2, n2 + 1, num(p), D2(p)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def D3(x):
    from decimal import Decimal, ROUND_HALF_UP
    d = Decimal(x.numerator) / Decimal(x.denominator)
    t = format(d.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP), 'f').rstrip('0').rstrip('.')
    return ('¤' if F(t) == x else '') + t.replace('.', '{,}')
