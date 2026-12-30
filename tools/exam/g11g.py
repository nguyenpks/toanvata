# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK2, Chương VIII: Các quy tắc tính xác suất (Bài 28–30) và Chương IX: Đạo hàm (Bài 31–33).
Số liệu do máy tự sinh, đáp án tính lại bằng máy."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, poly, peval, deriv
from g12 import lesson
from g11d import tv, sa
from g11e import pool_mcq, pool_tf

TF = lambda r: r.random() < .5


def dc(x, nd=4):
    return ('%.*f' % (nd, x)).rstrip('0').rstrip('.').replace('.', '{,}')


def pp():
    return [F(k, 10) for k in range(1, 10)]


def setx(xs):
    return '\\{' + ';\\,'.join(str(x) for x in sorted(xs)) + '\\}' if xs else '\\varnothing'


# ---------------------------------------------------------------- bối cảnh xúc xắc / số
def dice_events(r):
    """Gieo một con xúc xắc: hai biến cố A, B mô tả bằng lời + tập."""
    E = [('"Số chấm là số chẵn"', {2, 4, 6}), ('"Số chấm là số lẻ"', {1, 3, 5}), ('"Số chấm chia hết cho 3"', {3, 6}),
         ('"Số chấm lớn hơn 3"', {4, 5, 6}), ('"Số chấm nhỏ hơn 3"', {1, 2}), ('"Số chấm là số nguyên tố"', {2, 3, 5}), ('"Số chấm không vượt quá 4"', {1, 2, 3, 4})]
    (n1, a), (n2, b) = r.sample(E, 2)
    return n1, a, n2, b


# =====================================================================
# Bài 28. Biến cố hợp, biến cố giao, biến cố độc lập
# =====================================================================
EV = [
    ('Biến cố \\(A\\cup B\\) xảy ra khi và chỉ khi có ít nhất một trong hai biến cố \\(A, B\\) xảy ra', 'Biến cố \\(A\\cup B\\) xảy ra khi và chỉ khi cả hai biến cố \\(A, B\\) cùng xảy ra'),
    ('Biến cố \\(A\\cap B\\) (hay \\(AB\\)) xảy ra khi và chỉ khi cả \\(A\\) và \\(B\\) cùng xảy ra', 'Biến cố \\(A\\cap B\\) xảy ra khi và chỉ khi có đúng một trong hai biến cố xảy ra'),
    ('Hai biến cố \\(A, B\\) xung khắc nếu \\(A\\cap B=\\varnothing\\)', 'Hai biến cố \\(A, B\\) xung khắc nếu \\(A\\cup B=\\Omega\\)'),
    ('Hai biến cố \\(A, B\\) độc lập nếu việc xảy ra hay không xảy ra của biến cố này không ảnh hưởng đến xác suất của biến cố kia', 'Hai biến cố \\(A, B\\) độc lập nếu chúng không thể cùng xảy ra'),
    ('Nếu \\(A, B\\) độc lập thì \\(\\overline{A}\\) và \\(B\\) cũng độc lập', 'Nếu \\(A, B\\) độc lập thì \\(\\overline{A}\\) và \\(B\\) xung khắc'),
    ('Biến cố đối của \\(A\\) là \\(\\overline{A}=\\Omega\\setminus A\\)', 'Biến cố đối của \\(A\\) là \\(\\overline{A}=A\\cap\\Omega\\)'),
]


@lesson('g11-prob-01')
def _b28():
    def i1(r):
        return pool_mcq(r, EV, 'NB', 'Định nghĩa biến cố hợp, giao, xung khắc, độc lập.')

    def i2(r):     # A ∩ B
        n1, a, n2, b = dice_events(r)
        g = a & b
        return mcq(r, 'Gieo một con xúc xắc. Gọi \\(A\\) là biến cố %s, \\(B\\) là biến cố %s. Biến cố \\(A\\cap B\\) là' % (n1, n2), m(setx(g)),
                   [m(setx(x)) for x in (a | b, a - b, b - a, (a | b) - g) if x != g][:3] + [m(setx(set(range(1, 7)) - g))], 'Các kết quả thuộc cả \\(A\\) và \\(B\\).', 'NB')

    def i3(r):     # A ∪ B số phần tử
        n1, a, n2, b = dice_events(r)
        k = len(a | b)
        return mcq(r, 'Gieo một con xúc xắc. Gọi \\(A\\) là biến cố %s, \\(B\\) là biến cố %s. Số kết quả thuận lợi cho biến cố \\(A\\cup B\\) là' % (n1, n2), m(str(k)),
                   [m(str(x)) for x in sorted({len(a) + len(b), len(a & b), k + 1, k - 1, 6} - {k})][:3], '\\(A\\cup B=%s\\).' % setx(a | b), 'NB')

    def i4(r):     # xung khắc?
        E = [('"Mặt sấp ở lần 1"', '"Mặt ngửa ở lần 1"', True), ('"Có ít nhất một mặt sấp"', '"Cả hai lần đều ngửa"', True), ('"Lần 1 sấp"', '"Lần 2 sấp"', False), ('"Có đúng một mặt sấp"', '"Lần 1 ngửa"', False)]
        good = pick(r, [e for e in E if e[2]]); bad = [e for e in E if not e[2]]
        f = lambda e: '\\(A\\): %s và \\(B\\): %s' % (e[0], e[1])
        return mcq(r, 'Gieo một đồng xu hai lần. Cặp biến cố nào sau đây xung khắc?', f(good), [f(e) for e in bad] + [f(('"Lần 2 ngửa"', '"Cả hai lần sấp"', True)) if good[1] != '"Cả hai lần đều ngửa"' else f(('"Lần 1 ngửa"', '"Lần 2 ngửa"', False))],
                   'Hai biến cố xung khắc khi không thể cùng xảy ra.', 'NB')

    def i5(r):     # P(AB) độc lập
        a, b = pick(r, pp()), pick(r, pp())
        return mcq(r, 'Cho \\(A, B\\) là hai biến cố độc lập với \\(P(A)=%s\\), \\(P(B)=%s\\). Khi đó \\(P(AB)\\) bằng' % (dc(a), dc(b)), m(dc(a * b)),
                   [m(dc(x)) for x in sorted({a + b, a + b - a * b, abs(a - b), 1 - a * b} - {a * b}) if x <= 2][:3], '\\(P(AB)=P(A)P(B)\\).', 'NB')

    def i6(r):     # biến cố đối
        a = pick(r, pp())
        return mcq(r, 'Cho biến cố \\(A\\) có \\(P(A)=%s\\). Xác suất của biến cố đối \\(\\overline{A}\\) là' % dc(a), m(dc(1 - a)), [m(dc(x)) for x in (a, 1 + a, F(1, 2) if a != F(1, 2) else F(1, 4)) if x != 1 - a][:3] + [m(dc(1 - a / 2))],
                   '\\(P(\\overline A)=1-P(A)\\).', 'NB')

    def i7(r):
        return pool_mcq(r, EV, 'NB', 'Các khái niệm về biến cố.')

    def i8(r):     # mô tả bằng lời
        k = pick(r, [('A\\cup B', 'Có ít nhất một xạ thủ bắn trúng'), ('A\\cap B', 'Cả hai xạ thủ đều bắn trúng'), ('\\overline{A}\\cap\\overline{B}', 'Cả hai xạ thủ đều bắn trượt')])
        allw = ['Có ít nhất một xạ thủ bắn trúng', 'Cả hai xạ thủ đều bắn trúng', 'Cả hai xạ thủ đều bắn trượt', 'Có đúng một xạ thủ bắn trúng', 'Xạ thủ thứ nhất bắn trúng']
        return mcq(r, 'Hai xạ thủ mỗi người bắn một viên. Gọi \\(A\\): "Xạ thủ thứ nhất bắn trúng", \\(B\\): "Xạ thủ thứ hai bắn trúng". Biến cố \\(%s\\) là' % k[0], '"' + k[1] + '"',
                   ['"' + x + '"' for x in allw if x != k[1]][:3], 'Hợp: ít nhất một xảy ra; giao: cùng xảy ra.', 'NB')

    def i9(r):     # P(cả hai trượt), ít nhất một
        a, b = pick(r, pp()), pick(r, pp())
        kind = pick(r, ['both_miss', 'atleast', 'exactly'])
        v = {'both_miss': (1 - a) * (1 - b), 'atleast': 1 - (1 - a) * (1 - b), 'exactly': a * (1 - b) + (1 - a) * b}[kind]
        t = {'both_miss': 'cả hai đều bắn trượt', 'atleast': 'có ít nhất một người bắn trúng', 'exactly': 'có đúng một người bắn trúng'}[kind]
        return mcq(r, 'Hai xạ thủ độc lập với nhau mỗi người bắn một viên, xác suất bắn trúng lần lượt là \\(%s\\) và \\(%s\\). Xác suất để %s là' % (dc(a), dc(b), t), m(dc(v)),
                   [m(dc(x)) for x in sorted({a * b, 1 - a * b, (1 - a) * (1 - b), 1 - (1 - a) * (1 - b), a * (1 - b) + (1 - a) * b, a + b - a * b} - {v}) if x != v][:3],
                   'Dùng quy tắc nhân cho các biến cố độc lập và biến cố đối.', 'TH')

    def i10(r):    # hai xúc xắc độc lập
        k1, k2 = r.randint(1, 6), r.randint(1, 6)
        e1 = pick(r, [('ra mặt %d chấm' % k1, F(1, 6)), ('ra mặt chẵn', F(1, 2)), ('ra số chấm lớn hơn 4', F(1, 3))])
        e2 = pick(r, [('ra mặt %d chấm' % k2, F(1, 6)), ('ra mặt lẻ', F(1, 2)), ('ra số chấm chia hết cho 3', F(1, 3))])
        v = e1[1] * e2[1]
        return mcq(r, 'Gieo đồng thời hai con xúc xắc cân đối. Xác suất để con thứ nhất %s và con thứ hai %s là' % (e1[0], e2[0]), m(num(v)),
                   [m(num(x)) for x in sorted({e1[1] + e2[1], e1[1] + e2[1] - v, 1 - v, v * 2} - {v}) if x <= 1][:3] + [m(num(v / 2))], 'Hai biến cố độc lập: \\(P=%s\\cdot %s\\).' % (num(e1[1]), num(e2[1])), 'TH')

    def i11(r):    # kiểm tra độc lập
        a, b = pick(r, [F(1, 2), F(1, 3), F(2, 5), F(1, 4), F(3, 5)]), pick(r, [F(1, 2), F(1, 3), F(2, 5), F(1, 4), F(3, 5)])
        ind = TF(r)
        ab = a * b if ind else a * b + F(1, 20)
        if ab > min(a, b):
            raise ValueError
        return mcq(r, 'Cho hai biến cố \\(A, B\\) có \\(P(A)=%s\\), \\(P(B)=%s\\), \\(P(AB)=%s\\). Khẳng định nào sau đây đúng?' % (num(a), num(b), num(ab)),
                   'Hai biến cố \\(A, B\\) độc lập' if ind else 'Hai biến cố \\(A, B\\) không độc lập', ['Hai biến cố \\(A, B\\) không độc lập' if ind else 'Hai biến cố \\(A, B\\) độc lập', 'Hai biến cố \\(A, B\\) xung khắc', '\\(A\\cup B=\\Omega\\)'],
                   'So sánh \\(P(AB)\\) với \\(P(A)P(B)=%s\\).' % num(a * b), 'TH')

    def i12(r):    # ba người độc lập
        a, b, c = pick(r, pp()), pick(r, pp()), pick(r, pp())
        v = 1 - (1 - a) * (1 - b) * (1 - c)
        return mcq(r, 'Ba bạn độc lập giải một bài toán với xác suất giải đúng lần lượt là \\(%s\\); \\(%s\\); \\(%s\\). Xác suất để có ít nhất một bạn giải đúng là' % (dc(a), dc(b), dc(c)), m(dc(v)),
                   [m(dc(x)) for x in sorted({a * b * c, (1 - a) * (1 - b) * (1 - c), 1 - a * b * c, min(a + b + c, F(99, 100))} - {v})][:3], '\\(P=1-(1-%s)(1-%s)(1-%s)\\).' % (dc(a), dc(b), dc(c)), 'TH')

    def ii1(r):
        n1, a, n2, b = dice_events(r)
        g, u = a & b, a | b
        return pool_tf(r, 'Gieo một con xúc xắc cân đối. Gọi \\(A\\) là biến cố %s, \\(B\\) là biến cố %s.' % (n1, n2), [
            ('\\(A=%s\\)' % setx(a), '\\(A=%s\\)' % setx(set(range(1, 7)) - a), 'NB'),
            ('\\(A\\cap B=%s\\)' % setx(g), '\\(A\\cap B=%s\\)' % setx(u), 'NB'),
            ('\\(P(A\\cup B)=%s\\)' % num(F(len(u), 6)), '\\(P(A\\cup B)=%s\\)' % num(F(len(a) + len(b), 6)) if len(a) + len(b) != len(u) else '\\(P(A\\cup B)=%s\\)' % num(F(len(u) + 1, 6)), 'TH'),
            ('\\(A\\) và \\(B\\) %s' % ('xung khắc' if not g else 'không xung khắc'), '\\(A\\) và \\(B\\) %s' % ('không xung khắc' if not g else 'xung khắc'), 'VD')],
            '\\(A\\cap B=%s\\), \\(A\\cup B=%s\\).' % (setx(g), setx(u)))

    def ii2(r):
        a, b = pick(r, pp()), pick(r, pp())
        return pool_tf(r, 'Hai xạ thủ độc lập với nhau mỗi người bắn một viên vào bia, xác suất bắn trúng lần lượt là \\(%s\\) và \\(%s\\).' % (dc(a), dc(b)), [
            ('Xác suất cả hai bắn trúng là \\(%s\\)' % dc(a * b), 'Xác suất cả hai bắn trúng là \\(%s\\)' % dc(a + b - a * b), 'NB'),
            ('Xác suất xạ thủ thứ nhất bắn trượt là \\(%s\\)' % dc(1 - a), 'Xác suất xạ thủ thứ nhất bắn trượt là \\(%s\\)' % dc(1 - b) if a != b else 'Xác suất xạ thủ thứ nhất bắn trượt là \\(%s\\)' % dc(a), 'NB'),
            ('Xác suất cả hai bắn trượt là \\(%s\\)' % dc((1 - a) * (1 - b)), 'Xác suất cả hai bắn trượt là \\(%s\\)' % dc(1 - a * b), 'TH'),
            ('Xác suất có đúng một người bắn trúng là \\(%s\\)' % dc(a * (1 - b) + (1 - a) * b), 'Xác suất có đúng một người bắn trúng là \\(%s\\)' % dc(1 - (1 - a) * (1 - b)), 'VD')],
            'Quy tắc nhân cho biến cố độc lập: đúng một người trúng có xác suất \\(%s\\cdot %s+%s\\cdot %s\\).' % (dc(a), dc(1 - b), dc(1 - a), dc(b)))

    def ii3(r):
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [EV[0] + ('NB',), EV[2] + ('NB',), EV[3] + ('TH',), EV[4] + ('VD',)], 'Định nghĩa và tính chất các loại biến cố.')

    def ii4(r):    # hai hộp
        r1, b1, r2, b2 = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
        pa, pb = F(r1, r1 + b1), F(r2, r2 + b2)
        return pool_tf(r, 'Hộp I có \\(%d\\) bi đỏ và \\(%d\\) bi xanh, hộp II có \\(%d\\) bi đỏ và \\(%d\\) bi xanh. Lấy ngẫu nhiên từ mỗi hộp một viên bi.' % (r1, b1, r2, b2), [
            ('Xác suất lấy được bi đỏ từ hộp I là \\(%s\\)' % num(pa), 'Xác suất lấy được bi đỏ từ hộp I là \\(%s\\)' % num(F(r1, b1)) if F(r1, b1) != pa else 'Xác suất lấy được bi đỏ từ hộp I là \\(%s\\)' % num(1 - pa) if pa != F(1, 2) else 'Xác suất lấy được bi đỏ từ hộp I là \\(1\\)', 'NB'),
            ('Biến cố "lấy được bi đỏ từ hộp I" và "lấy được bi đỏ từ hộp II" độc lập', 'Biến cố "lấy được bi đỏ từ hộp I" và "lấy được bi đỏ từ hộp II" xung khắc', 'NB'),
            ('Xác suất lấy được hai bi đỏ là \\(%s\\)' % num(pa * pb), 'Xác suất lấy được hai bi đỏ là \\(%s\\)' % num(pa + pb - pa * pb), 'TH'),
            ('Xác suất lấy được hai bi cùng màu là \\(%s\\)' % num(pa * pb + (1 - pa) * (1 - pb)), 'Xác suất lấy được hai bi cùng màu là \\(%s\\)' % num(pa * pb + (1 - pa) * (1 - pb) + F(1, (r1 + b1) * (r2 + b2))), 'VD')],
            '\\(P(\\text{đỏ, đỏ})=%s\\cdot %s\\); cùng màu: \\(%s\\cdot %s+%s\\cdot %s\\).' % (num(pa), num(pb), num(pa), num(pb), num(1 - pa), num(1 - pb)))

    def iii1(r):
        a, b = pick(r, pp()), pick(r, pp())
        return sa('Hai biến cố \\(A, B\\) độc lập, \\(P(A)=%s\\), \\(P(B)=%s\\). Tính \\(P(AB)\\).' % (dc(a), dc(b)), a * b, '\\(P(AB)=P(A)P(B)\\).', 'TH')

    def iii2(r):
        a, b = pick(r, pp()), pick(r, pp())
        return sa('Hai xạ thủ độc lập bắn mỗi người một viên với xác suất trúng \\(%s\\) và \\(%s\\). Tính xác suất có ít nhất một người bắn trúng.' % (dc(a), dc(b)), 1 - (1 - a) * (1 - b), '\\(1-(1-%s)(1-%s)\\).' % (dc(a), dc(b)), 'TH')

    def iii3(r):
        n1, a, n2, b = dice_events(r)
        return short('Gieo một con xúc xắc. \\(A\\) là biến cố %s, \\(B\\) là biến cố %s. Biến cố \\(A\\cup B\\) có bao nhiêu kết quả thuận lợi?' % (n1, n2), len(a | b), '\\(A\\cup B=%s\\).' % setx(a | b), 'TH')

    def iii4(r):
        a, b = pick(r, pp()), pick(r, pp())
        return sa('Hai xạ thủ độc lập bắn mỗi người một viên với xác suất trúng \\(%s\\) và \\(%s\\). Tính xác suất có đúng một người bắn trúng.' % (dc(a), dc(b)), a * (1 - b) + (1 - a) * b, '\\(%s\\cdot %s+%s\\cdot %s\\).' % (dc(a), dc(1 - b), dc(1 - a), dc(b)), 'TH')

    def iii5(r):
        p = pick(r, [F(k, 10) for k in range(1, 10)]); n_ = r.randint(2, 3)
        return sa('Một xạ thủ bắn \\(%d\\) viên độc lập, mỗi viên trúng với xác suất \\(%s\\). Tính xác suất có ít nhất một viên trúng.' % (n_, dc(p)), 1 - (1 - p) ** n_, '\\(1-(1-%s)^{%d}\\).' % (dc(p), n_), 'VD')

    def iii6(r):
        r1, b1, r2, b2 = r.randint(1, 8), r.randint(1, 8), r.randint(1, 8), r.randint(1, 8)
        pa, pb = F(r1, r1 + b1), F(r2, r2 + b2)
        return sa('Hộp I có \\(%d\\) bi đỏ, \\(%d\\) bi xanh; hộp II có \\(%d\\) bi đỏ, \\(%d\\) bi xanh. Lấy ngẫu nhiên mỗi hộp một bi. Tính xác suất hai bi khác màu.' % (r1, b1, r2, b2), pa * (1 - pb) + (1 - pa) * pb,
                  '\\(%s\\cdot %s+%s\\cdot %s\\).' % (num(pa), num(1 - pb), num(1 - pa), num(pb)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 29. Công thức cộng xác suất
# =====================================================================
ADD = [
    ('Với hai biến cố bất kì: \\(P(A\\cup B)=P(A)+P(B)-P(AB)\\)', 'Với hai biến cố bất kì: \\(P(A\\cup B)=P(A)+P(B)\\)'),
    ('Nếu \\(A, B\\) xung khắc thì \\(P(A\\cup B)=P(A)+P(B)\\)', 'Nếu \\(A, B\\) xung khắc thì \\(P(A\\cup B)=P(A)\\cdot P(B)\\)'),
    ('\\(P(\\overline{A})=1-P(A)\\)', '\\(P(\\overline{A})=P(A)-1\\)'),
    ('\\(0\\le P(A)\\le 1\\) với mọi biến cố \\(A\\)', '\\(P(A)\\gt 0\\) với mọi biến cố \\(A\\)'),
    ('Nếu \\(A, B\\) xung khắc thì \\(P(AB)=0\\)', 'Nếu \\(A, B\\) xung khắc thì \\(P(AB)=P(A)P(B)\\)'),
]


def div_count(N, d):
    return N // d


@lesson('g11-prob-02')
def _b29():
    def i1(r):
        return pool_mcq(r, ADD, 'NB', 'Công thức cộng xác suất.')

    def i2(r):
        a, b, ab = sorted(r.sample(range(1, 10), 3))
        A, B, AB = F(b, 10), F(ab, 10), F(a, 10)   # P(AB) nhỏ nhất
        v = A + B - AB
        if v > 1:
            raise ValueError
        return mcq(r, 'Cho \\(P(A)=%s\\), \\(P(B)=%s\\), \\(P(AB)=%s\\). Khi đó \\(P(A\\cup B)\\) bằng' % (dc(A), dc(B), dc(AB)), m(dc(v)), [m(dc(x)) for x in (A + B, A * B, A + B - 2 * AB if A + B - 2 * AB >= 0 else A + B + AB) if x != v] + [m(dc(1 - v))] if 1 - v != v else [m(dc(x)) for x in (A + B, A * B, v / 2)],
                   '\\(P(A\\cup B)=P(A)+P(B)-P(AB)\\).', 'NB')

    def i3(r):     # xung khắc
        a, b = sorted(r.sample(range(1, 10), 2))
        if a + b > 10:
            raise ValueError
        A, B = F(a, 10), F(b, 10)
        return mcq(r, 'Cho \\(A, B\\) là hai biến cố xung khắc với \\(P(A)=%s\\), \\(P(B)=%s\\). Khi đó \\(P(A\\cup B)\\) bằng' % (dc(A), dc(B)), m(dc(A + B)), [m(dc(x)) for x in (A * B, abs(B - A), 1 - A - B, A + B - A * B) if x != A + B][:3],
                   'Xung khắc: \\(P(A\\cup B)=P(A)+P(B)\\).', 'NB')

    def i4(r):     # chọn số chia hết cho 2 hoặc 3
        N = pick(r, [20, 24, 30, 36, 40, 50, 60]); d1, d2 = pick(r, [(2, 3), (2, 5), (3, 5), (3, 4)])
        l = d1 * d2 // math.gcd(d1, d2)
        k = N // d1 + N // d2 - N // l
        v = F(k, N)
        return mcq(r, 'Chọn ngẫu nhiên một số nguyên dương không vượt quá \\(%d\\). Xác suất để số đó chia hết cho \\(%d\\) hoặc \\(%d\\) là' % (N, d1, d2), m(num(v)),
                   [m(num(x)) for x in (F(N // d1 + N // d2, N), F(N // l, N), F(N - k, N), v + F(1, N)) if x != v][:3], 'Số chia hết cho \\(%d\\): %d; cho \\(%d\\): %d; cho cả hai (chia hết cho \\(%d\\)): %d. Thuận lợi: \\(%d\\).' % (d1, N // d1, d2, N // d2, l, N // l, k), 'NB')

    def i5(r):
        a = pick(r, pp())
        return mcq(r, 'Cho \\(P(A)=%s\\). Tính \\(P(\\overline A)\\).' % dc(a), m(dc(1 - a)), [m(dc(x)) for x in (a, 1 + a, a / 2, 2 * a) if x != 1 - a and x <= 2][:3], '\\(P(\\overline A)=1-P(A)\\).', 'NB')

    def i6(r):
        return pool_mcq(r, ADD, 'NB', 'Các tính chất của xác suất.')

    def i7(r):     # khảo sát lớp
        n_ = r.randint(30, 45); a = r.randint(10, 25); b = r.randint(10, 25); c = r.randint(3, min(a, b) - 1)
        if a + b - c > n_:
            raise ValueError
        v = F(a + b - c, n_)
        return mcq(r, 'Lớp có \\(%d\\) học sinh, trong đó \\(%d\\) em thích Toán, \\(%d\\) em thích Tiếng Anh và \\(%d\\) em thích cả hai môn. Chọn ngẫu nhiên một học sinh. Xác suất để học sinh đó thích ít nhất một trong hai môn là' % (n_, a, b, c),
                   m(num(v)), [m(num(x)) for x in (F(a + b, n_), F(c, n_), F(n_ - a - b + c, n_)) if x != v] + [m(num(F(a + b - 2 * c, n_)))], '\\(P=\\dfrac{%d+%d-%d}{%d}\\).' % (a, b, c, n_), 'NB')

    def i8(r):     # hai biến cố đối - xúc xắc
        n1, a, n2, b = dice_events(r)
        v = F(len(a | b), 6)
        return mcq(r, 'Gieo một con xúc xắc. \\(A\\) là biến cố %s, \\(B\\) là biến cố %s. Tính \\(P(A\\cup B)\\).' % (n1, n2), m(num(v)),
                   [m(num(x)) for x in sorted({F(len(a) + len(b), 6), F(len(a & b), 6), 1 - v, v + F(1, 6)} - {v}) if x <= 1][:3] + [m(num(F(len(a), 6)))], '\\(P(A)+P(B)-P(AB)=%s+%s-%s\\).' % (num(F(len(a), 6)), num(F(len(b), 6)), num(F(len(a & b), 6))), 'NB')

    def i9(r):     # tìm P(AB)
        A, B = F(r.randint(3, 8), 10), F(r.randint(3, 8), 10)
        U = F(r.randint(max(int(A * 10), int(B * 10)), min(10, int((A + B) * 10))), 10)
        AB = A + B - U
        return mcq(r, 'Cho \\(P(A)=%s\\), \\(P(B)=%s\\) và \\(P(A\\cup B)=%s\\). Khi đó \\(P(AB)\\) bằng' % (dc(A), dc(B), dc(U)), m(dc(AB)), [m(dc(x)) for x in sorted({A * B, U - A, A + B + U - 1 if A + B + U > 1 else F(1, 20), U - AB if U != 2 * AB else F(1, 20)} - {AB}) if x >= 0][:3],
                   '\\(P(AB)=P(A)+P(B)-P(A\\cup B)\\).', 'TH')

    def i10(r):    # độc lập + cộng
        a, b = pick(r, pp()), pick(r, pp())
        v = a + b - a * b
        return mcq(r, 'Cho \\(A, B\\) độc lập với \\(P(A)=%s\\), \\(P(B)=%s\\). Khi đó \\(P(A\\cup B)\\) bằng' % (dc(a), dc(b)), m(dc(v)), [m(dc(x)) for x in sorted({a + b, a * b, 1 - a * b, (1 - a) * (1 - b)} - {v}) if x <= 2][:3],
                   '\\(P(A\\cup B)=P(A)+P(B)-P(A)P(B)\\).', 'TH')

    def i11(r):    # chọn 2 bi cùng màu (xung khắc)
        x, y = r.randint(2, 7), r.randint(2, 7)
        n_ = x + y
        v = F(math.comb(x, 2) + math.comb(y, 2), math.comb(n_, 2))
        return mcq(r, 'Một hộp có \\(%d\\) bi đỏ và \\(%d\\) bi xanh. Lấy ngẫu nhiên đồng thời 2 viên. Xác suất để hai viên cùng màu là' % (x, y), m(num(v)),
                   [m(num(t)) for t in sorted({F(math.comb(x, 2), math.comb(n_, 2)), F(x * y, math.comb(n_, 2)), F(math.comb(x, 2) + math.comb(y, 2), n_ * n_)} - {v})][:3] + [m(num(1 - v / 2))],
                   'Hai biến cố "cùng đỏ", "cùng xanh" xung khắc: \\(P=\\dfrac{C_{%d}^2+C_{%d}^2}{C_{%d}^2}\\).' % (x, y, n_), 'TH')

    def i12(r):    # chia hết cho 2 hoặc 3 trong 2 chữ số...
        N = pick(r, [50, 80, 100, 120]); d1, d2 = pick(r, [(2, 3), (3, 5), (2, 7), (4, 6)])
        l = d1 * d2 // math.gcd(d1, d2)
        k = N - (N // d1 + N // d2 - N // l)
        v = F(k, N)
        return mcq(r, 'Chọn ngẫu nhiên một số trong các số \\(1, 2, \\dots, %d\\). Xác suất để số được chọn không chia hết cho \\(%d\\) và không chia hết cho \\(%d\\) là' % (N, d1, d2), m(num(v)),
                   [m(num(x)) for x in (1 - v, F(N - N // d1 - N // d2, N), v + F(1, N)) if x != v][:3] + [m(num(F(N // l, N)))], 'Biến cố đối của "chia hết cho \\(%d\\) hoặc \\(%d\\)"; dùng công thức cộng.' % (d1, d2), 'TH')

    def ii1(r):
        A, B = F(r.randint(3, 7), 10), F(r.randint(3, 7), 10); AB = F(r.randint(1, 2), 10)
        U = A + B - AB
        return pool_tf(r, 'Cho hai biến cố \\(A, B\\) với \\(P(A)=%s\\), \\(P(B)=%s\\), \\(P(AB)=%s\\).' % (dc(A), dc(B), dc(AB)), [
            ('\\(P(\\overline A)=%s\\)' % dc(1 - A), '\\(P(\\overline A)=%s\\)' % dc(A + F(1, 10)), 'NB'),
            ('\\(P(A\\cup B)=%s\\)' % dc(U), '\\(P(A\\cup B)=%s\\)' % dc(A + B), 'NB'),
            ('\\(A\\) và \\(B\\) %s' % ('độc lập' if AB == A * B else 'không độc lập'), '\\(A\\) và \\(B\\) %s' % ('không độc lập' if AB == A * B else 'độc lập'), 'TH'),
            ('Xác suất để không biến cố nào xảy ra là \\(%s\\)' % dc(1 - U), 'Xác suất để không biến cố nào xảy ra là \\(%s\\)' % dc(1 - A - B if A + B < 1 else F(1, 20)), 'VD')],
            '\\(P(A\\cup B)=%s\\); \\(P(A)P(B)=%s\\); \\(P(\\overline A\\,\\overline B)=1-P(A\\cup B)\\).' % (dc(U), dc(A * B)))

    def ii2(r):
        n_ = r.randint(30, 45); a = r.randint(12, 24); b = r.randint(12, 24); c = r.randint(3, 10)
        if a + b - c > n_:
            raise ValueError
        return pool_tf(r, 'Lớp có \\(%d\\) học sinh: \\(%d\\) em thích bóng đá, \\(%d\\) em thích cầu lông, \\(%d\\) em thích cả hai. Chọn ngẫu nhiên một học sinh.' % (n_, a, b, c), [
            ('Xác suất chọn được em thích bóng đá là \\(%s\\)' % num(F(a, n_)), 'Xác suất chọn được em thích bóng đá là \\(%s\\)' % num(F(a - c, n_)), 'NB'),
            ('Xác suất chọn được em thích cả hai môn là \\(%s\\)' % num(F(c, n_)), 'Xác suất chọn được em thích cả hai môn là \\(%s\\)' % num(F(a * b, n_ * n_)), 'NB'),
            ('Xác suất chọn được em thích ít nhất một môn là \\(%s\\)' % num(F(a + b - c, n_)), 'Xác suất chọn được em thích ít nhất một môn là \\(%s\\)' % num(F(a + b, n_)) if a + b <= n_ else 'Xác suất chọn được em thích ít nhất một môn là \\(%s\\)' % num(F(a + b - 2 * c, n_)), 'TH'),
            ('Xác suất chọn được em không thích môn nào là \\(%s\\)' % num(F(n_ - a - b + c, n_)), 'Xác suất chọn được em không thích môn nào là \\(%s\\)' % num(F(n_ - a - b + 2 * c, n_)), 'VD')],
            'Công thức cộng: \\(P=\\dfrac{%d+%d-%d}{%d}\\); biến cố đối cho "không thích môn nào".' % (a, b, c, n_))

    def ii3(r):
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [ADD[2] + ('NB',), ADD[3] + ('NB',), ADD[1] + ('TH',), ADD[0] + ('VD',)], 'Công thức cộng và tính chất xác suất.')

    def ii4(r):
        N = pick(r, [30, 40, 60, 100]); d1, d2 = pick(r, [(2, 3), (2, 5), (3, 5)])
        l = d1 * d2
        n1, n2, n12 = N // d1, N // d2, N // l
        return pool_tf(r, 'Chọn ngẫu nhiên một số trong các số nguyên từ \\(1\\) đến \\(%d\\). Gọi \\(A\\): "số chia hết cho %d", \\(B\\): "số chia hết cho %d".' % (N, d1, d2), [
            ('\\(P(A)=%s\\)' % num(F(n1, N)), '\\(P(A)=%s\\)' % num(F(n1 + 1, N)), 'NB'),
            ('\\(P(AB)=%s\\)' % num(F(n12, N)), '\\(P(AB)=%s\\)' % num(F(n1 * n2, N * N) if F(n1 * n2, N * N) != F(n12, N) else F(n12 + 1, N)), 'NB'),
            ('\\(P(A\\cup B)=%s\\)' % num(F(n1 + n2 - n12, N)), '\\(P(A\\cup B)=%s\\)' % num(F(n1 + n2, N)), 'TH'),
            ('Xác suất để số chọn được không chia hết cho cả %d và %d là \\(%s\\)' % (d1, d2, num(F(N - n1 - n2 + n12, N))), 'Xác suất để số chọn được không chia hết cho cả %d và %d là \\(%s\\)' % (d1, d2, num(F(N - n1 - n2, N))), 'VD')],
            '\\(|A|=%d\\), \\(|B|=%d\\), \\(|AB|=%d\\).' % (n1, n2, n12))

    def iii1(r):
        A, B = F(r.randint(2, 7), 10), F(r.randint(2, 7), 10); AB = F(r.randint(1, 2), 10)
        return sa('Cho \\(P(A)=%s\\), \\(P(B)=%s\\), \\(P(AB)=%s\\). Tính \\(P(A\\cup B)\\).' % (dc(A), dc(B), dc(AB)), A + B - AB, '\\(P(A)+P(B)-P(AB)\\).', 'TH')

    def iii2(r):
        N = pick(r, [20, 30, 40, 50, 60, 100]); d1, d2 = pick(r, [(2, 3), (2, 5), (3, 5), (3, 4)])
        l = d1 * d2 // math.gcd(d1, d2)
        k = N // d1 + N // d2 - N // l
        return sa('Chọn ngẫu nhiên một số nguyên từ \\(1\\) đến \\(%d\\). Tính xác suất số đó chia hết cho \\(%d\\) hoặc \\(%d\\).' % (N, d1, d2), F(k, N), '\\(\\dfrac{%d+%d-%d}{%d}\\).' % (N // d1, N // d2, N // l, N), 'TH')

    def iii3(r):
        n_ = r.randint(30, 45); a = r.randint(10, 25); b = r.randint(10, 25); c = r.randint(3, 9)
        if a + b - c > n_:
            raise ValueError
        return sa('Lớp có \\(%d\\) học sinh, \\(%d\\) em thích Toán, \\(%d\\) em thích Văn, \\(%d\\) em thích cả hai. Chọn ngẫu nhiên một em. Tính xác suất em đó không thích môn nào trong hai môn.' % (n_, a, b, c), F(n_ - a - b + c, n_),
                  '\\(1-\\dfrac{%d+%d-%d}{%d}\\).' % (a, b, c, n_), 'TH')

    def iii4(r):
        A, B = F(r.randint(3, 8), 10), F(r.randint(3, 8), 10)
        U = F(r.randint(max(int(A * 10), int(B * 10)), min(10, int((A + B) * 10))), 10)
        return sa('Cho \\(P(A)=%s\\), \\(P(B)=%s\\), \\(P(A\\cup B)=%s\\). Tính \\(P(AB)\\).' % (dc(A), dc(B), dc(U)), A + B - U, '\\(P(AB)=P(A)+P(B)-P(A\\cup B)\\).', 'TH')

    def iii5(r):
        x, y = r.randint(2, 8), r.randint(2, 8)
        n_ = x + y
        return sa('Một hộp có \\(%d\\) bi đỏ và \\(%d\\) bi xanh. Lấy ngẫu nhiên đồng thời 2 viên. Tính xác suất hai viên cùng màu.' % (x, y), F(math.comb(x, 2) + math.comb(y, 2), math.comb(n_, 2)),
                  '\\(\\dfrac{C_{%d}^2+C_{%d}^2}{C_{%d}^2}\\).' % (x, y, n_), 'VD')

    def iii6(r):
        a, b = pick(r, pp()), pick(r, pp())
        return sa('Hai biến cố \\(A, B\\) độc lập, \\(P(A)=%s\\), \\(P(B)=%s\\). Tính \\(P(A\\cup B)\\).' % (dc(a), dc(b)), a + b - a * b, '\\(P(A)+P(B)-P(A)P(B)\\).', 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 30. Công thức nhân xác suất cho hai biến cố độc lập
# =====================================================================
MUL = [
    ('Nếu \\(A, B\\) độc lập thì \\(P(AB)=P(A)\\cdot P(B)\\)', 'Nếu \\(A, B\\) độc lập thì \\(P(AB)=P(A)+P(B)\\)'),
    ('Nếu \\(P(AB)=P(A)\\cdot P(B)\\) thì \\(A, B\\) độc lập', 'Nếu \\(P(AB)=0\\) thì \\(A, B\\) độc lập'),
    ('Nếu \\(A, B\\) độc lập thì \\(\\overline A, \\overline B\\) độc lập', 'Nếu \\(A, B\\) độc lập thì \\(A, \\overline B\\) xung khắc'),
    ('Nếu \\(A, B\\) độc lập thì \\(P(\\overline A\\,\\overline B)=(1-P(A))(1-P(B))\\)', 'Nếu \\(A, B\\) độc lập thì \\(P(\\overline A\\,\\overline B)=1-P(A)P(B)\\)'),
]


@lesson('g11-prob-03')
def _b30():
    def i1(r):
        return pool_mcq(r, MUL, 'NB', 'Công thức nhân xác suất cho hai biến cố độc lập.')

    def i2(r):
        a, b = pick(r, pp()), pick(r, pp())
        return mcq(r, 'Cho \\(A, B\\) độc lập, \\(P(A)=%s\\), \\(P(B)=%s\\). Tính \\(P(AB)\\).' % (dc(a), dc(b)), m(dc(a * b)), [m(dc(x)) for x in sorted({a + b, a + b - a * b, 1 - a * b, (1 - a) * (1 - b)} - {a * b}) if x <= 2][:3],
                   '\\(P(AB)=P(A)P(B)\\).', 'NB')

    def i3(r):     # đồng xu và xúc xắc
        f = pick(r, ['ngửa', 'sấp'])
        t, k = pick(r, [('ra mặt 6 chấm', 1), ('ra mặt 1 chấm', 1), ('ra số chấm lớn hơn 4', 2), ('ra số chấm chia hết cho 3', 2), ('ra số chấm là số chẵn', 3), ('ra số chấm là số nguyên tố', 3), ('ra số chấm không vượt quá 4', 4), ('ra số chấm lớn hơn 1', 5)])
        v = F(k, 12)
        return mcq(r, 'Gieo đồng thời một đồng xu và một con xúc xắc cân đối. Xác suất để đồng xu xuất hiện mặt %s và con xúc xắc %s là' % (f, t), m(num(v)), [m(num(x)) for x in (F(k, 6), F(1, 2) + F(k, 6), F(k, 8), F(k, 36))],
                   'Hai biến cố độc lập: \\(\\dfrac12\\cdot %s=%s\\).' % (num(F(k, 6)), num(v)), 'NB')

    def i4(r):     # P(A) từ P(AB)
        a = pick(r, [F(1, 2), F(2, 5), F(1, 4), F(3, 5), F(4, 5)]); b = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(3, 4)])
        return mcq(r, 'Cho \\(A, B\\) độc lập với \\(P(AB)=%s\\) và \\(P(B)=%s\\). Khi đó \\(P(A)\\) bằng' % (num(a * b), num(b)), m(num(a)), [m(num(x)) for x in sorted({a * b * b, a * b + b if a * b + b <= 1 else F(1, 7), 1 - a, b - a * b} - {a}) if 0 < x <= 1][:3] + [m(num(a / 2))],
                   '\\(P(A)=\\dfrac{P(AB)}{P(B)}\\).', 'NB')

    def i5(r):     # máy độc lập
        a, b = pick(r, pp()), pick(r, pp())
        return mcq(r, 'Hai máy hoạt động độc lập, xác suất mỗi máy hoạt động tốt trong ngày lần lượt là \\(%s\\) và \\(%s\\). Xác suất để cả hai máy cùng hoạt động tốt là' % (dc(a), dc(b)), m(dc(a * b)),
                   [m(dc(x)) for x in sorted({a + b - a * b, (1 - a) * (1 - b), 1 - a * b, abs(a - b)} - {a * b})][:3], '\\(P=%s\\cdot %s\\).' % (dc(a), dc(b)), 'NB')

    def i6(r):
        return pool_mcq(r, MUL, 'NB', 'Công thức nhân xác suất.')

    def i7(r):     # xúc xắc 2 lần
        k = r.randint(1, 6)
        v = F(1, 36)
        q = pick(r, [('đều ra mặt %d chấm' % k, F(1, 36)), ('đều ra mặt chẵn', F(1, 4)), ('đều ra mặt có số chấm lớn hơn 4', F(1, 9)), ('lần đầu ra mặt %d chấm, lần sau ra mặt lẻ' % k, F(1, 12))])
        return mcq(r, 'Gieo một con xúc xắc cân đối hai lần. Xác suất để hai lần %s là' % q[0], m(num(q[1])), [m(num(x)) for x in sorted({F(1, 6), F(1, 3), F(1, 2), F(1, 12), F(1, 36), F(1, 4), F(1, 9)} - {q[1]})][:3],
                   'Hai lần gieo độc lập, dùng quy tắc nhân.', 'NB')

    def i8(r):     # ít nhất một
        a, b = pick(r, pp()), pick(r, pp())
        v = 1 - (1 - a) * (1 - b)
        return mcq(r, 'Hai bạn An và Bình độc lập giải một bài toán, xác suất giải đúng lần lượt là \\(%s\\) và \\(%s\\). Xác suất để bài toán được giải đúng (ít nhất một bạn giải đúng) là' % (dc(a), dc(b)), m(dc(v)),
                   [m(dc(x)) for x in sorted({a * b, (1 - a) * (1 - b), min(a + b, F(99, 100)), 1 - a * b} - {v})][:3], '\\(1-(1-%s)(1-%s)\\).' % (dc(a), dc(b)), 'NB')

    def i9(r):     # bi có hoàn lại
        x, y = r.randint(1, 7), r.randint(1, 7)
        n_ = x + y; px = F(x, n_)
        v = px * px
        return mcq(r, 'Một hộp có \\(%d\\) bi đỏ và \\(%d\\) bi xanh. Lấy ngẫu nhiên một viên, ghi màu rồi trả lại, sau đó lấy tiếp một viên. Xác suất để cả hai lần đều lấy được bi đỏ là' % (x, y), m(num(v)),
                   [m(num(t)) for t in sorted({F(x * (x - 1), n_ * (n_ - 1)) if x > 1 else F(1, n_ * n_), 2 * px if 2 * px <= 1 else F(1, 7), px, px * (1 - px)} - {v})][:3],
                   'Hai lần lấy (có hoàn lại) độc lập: \\(\\left(%s\\right)^2\\).' % num(px), 'TH')

    def i10(r):    # đúng một
        a, b = pick(r, pp()), pick(r, pp())
        v = a * (1 - b) + (1 - a) * b
        return mcq(r, 'Hai xạ thủ bắn độc lập, mỗi người một viên, xác suất trúng lần lượt là \\(%s\\) và \\(%s\\). Xác suất có đúng một người bắn trúng là' % (dc(a), dc(b)), m(dc(v)),
                   [m(dc(x)) for x in sorted({a * b, 1 - a * b, (1 - a) * (1 - b), 1 - (1 - a) * (1 - b)} - {v})][:3], '\\(%s\\cdot %s+%s\\cdot %s\\).' % (dc(a), dc(1 - b), dc(1 - a), dc(b)), 'TH')

    def i11(r):    # trắc nghiệm đoán bừa
        n_ = r.randint(2, 4)
        v = F(1, 4) ** n_
        return mcq(r, 'Một học sinh chọn ngẫu nhiên đáp án cho \\(%d\\) câu trắc nghiệm, mỗi câu có 4 phương án và chỉ 1 phương án đúng. Xác suất để học sinh đó trả lời đúng cả \\(%d\\) câu là' % (n_, n_), m(num(v)),
                   [m(num(x)) for x in (F(n_, 4), F(1, 4 * n_), F(3, 4) ** n_, 1 - v)], 'Các câu độc lập: \\(\\left(\\dfrac14\\right)^{%d}\\).' % n_, 'TH')

    def i12(r):    # ba máy
        a, b, c = pick(r, pp()), pick(r, pp()), pick(r, pp())
        v = (1 - a) * (1 - b) * (1 - c)
        return mcq(r, 'Ba máy hoạt động độc lập, xác suất mỗi máy bị hỏng trong ngày lần lượt là \\(%s\\); \\(%s\\); \\(%s\\). Xác suất để cả ba máy đều không hỏng là' % (dc(a), dc(b), dc(c)), m(dc(v)),
                   [m(dc(x)) for x in sorted({a * b * c, 1 - a * b * c, 1 - v, (1 - a) * (1 - b)} - {v})][:3], '\\((1-%s)(1-%s)(1-%s)\\).' % (dc(a), dc(b), dc(c)), 'TH')

    def ii1(r):
        a, b = pick(r, pp()), pick(r, pp())
        return pool_tf(r, 'Hai bạn độc lập giải một bài toán, xác suất giải đúng lần lượt là \\(%s\\) và \\(%s\\).' % (dc(a), dc(b)), [
            ('Xác suất cả hai bạn giải đúng là \\(%s\\)' % dc(a * b), 'Xác suất cả hai bạn giải đúng là \\(%s\\)' % dc(a + b - a * b), 'NB'),
            ('Xác suất cả hai bạn giải sai là \\(%s\\)' % dc((1 - a) * (1 - b)), 'Xác suất cả hai bạn giải sai là \\(%s\\)' % dc(1 - a * b), 'NB'),
            ('Xác suất bài toán được giải đúng là \\(%s\\)' % dc(1 - (1 - a) * (1 - b)), 'Xác suất bài toán được giải đúng là \\(%s\\)' % dc(a * b), 'TH'),
            ('Xác suất chỉ có bạn thứ nhất giải đúng là \\(%s\\)' % dc(a * (1 - b)), 'Xác suất chỉ có bạn thứ nhất giải đúng là \\(%s\\)' % dc(a), 'VD')],
            'Dùng công thức nhân cho các biến cố độc lập (và biến cố đối).')

    def ii2(r):
        p = pick(r, [F(k, 10) for k in range(5, 10)]); n_ = r.randint(2, 4)
        return pool_tf(r, 'Một xạ thủ bắn \\(%d\\) viên một cách độc lập, xác suất trúng mỗi viên là \\(%s\\).' % (n_, dc(p)), [
            ('Xác suất viên đầu tiên trượt là \\(%s\\)' % dc(1 - p), 'Xác suất viên đầu tiên trượt là \\(%s\\)' % dc(p), 'NB'),
            ('Xác suất tất cả các viên đều trúng là \\(%s\\)' % dc(p ** n_), 'Xác suất tất cả các viên đều trúng là \\(%s\\)' % dc(n_ * p / 10), 'NB'),
            ('Xác suất tất cả các viên đều trượt là \\(%s\\)' % dc((1 - p) ** n_), 'Xác suất tất cả các viên đều trượt là \\(%s\\)' % dc(1 - p ** n_), 'TH'),
            ('Xác suất có ít nhất một viên trúng là \\(%s\\)' % dc(1 - (1 - p) ** n_), 'Xác suất có ít nhất một viên trúng là \\(%s\\)' % dc(p ** n_), 'VD')],
            '\\(P(\\text{tất cả trúng})=%s^{%d}\\), \\(P(\\text{ít nhất một trúng})=1-%s^{%d}\\).' % (dc(p), n_, dc(1 - p), n_))

    def ii3(r):
        return pool_tf(r, 'Cho hai biến cố \\(A, B\\). Xét tính đúng sai của các khẳng định sau.', [MUL[0] + ('NB',), MUL[1] + ('NB',), MUL[2] + ('TH',), MUL[3] + ('VD',)], 'Công thức nhân và tính chất của biến cố độc lập.')

    def ii4(r):
        x, y = r.randint(2, 6), r.randint(2, 6); n_ = x + y; px = F(x, n_)
        return pool_tf(r, 'Một hộp có \\(%d\\) bi đỏ và \\(%d\\) bi xanh. Lấy ngẫu nhiên một viên, xem màu rồi trả lại; làm như vậy hai lần.' % (x, y), [
            ('Xác suất lần thứ nhất lấy được bi đỏ là \\(%s\\)' % num(px), 'Xác suất lần thứ nhất lấy được bi đỏ là \\(%s\\)' % num(1 - px if px != F(1, 2) else F(x, n_ + 1)), 'NB'),
            ('Hai lần lấy là độc lập', 'Hai lần lấy là xung khắc', 'NB'),
            ('Xác suất hai lần đều lấy được bi xanh là \\(%s\\)' % num((1 - px) ** 2), 'Xác suất hai lần đều lấy được bi xanh là \\(%s\\)' % num(F(y * (y - 1), n_ * (n_ - 1))), 'TH'),
            ('Xác suất hai lần lấy được hai bi khác màu là \\(%s\\)' % num(2 * px * (1 - px)), 'Xác suất hai lần lấy được hai bi khác màu là \\(%s\\)' % num(px * (1 - px)), 'VD')],
            'Có hoàn lại nên hai lần độc lập; khác màu: \\(2\\cdot %s\\cdot %s\\).' % (num(px), num(1 - px)))

    def iii1(r):
        a, b = pick(r, pp()), pick(r, pp())
        return sa('Hai máy độc lập, xác suất hoạt động tốt là \\(%s\\) và \\(%s\\). Tính xác suất cả hai máy hoạt động tốt.' % (dc(a), dc(b)), a * b, '\\(%s\\cdot %s\\).' % (dc(a), dc(b)), 'TH')

    def iii2(r):
        n_ = r.randint(2, 3)
        if r.random() < .1:
            return sa('Gieo một đồng xu cân đối \\(%d\\) lần. Tính xác suất để có ít nhất một lần xuất hiện mặt sấp.' % n_, 1 - F(1, 2 ** n_), '\\(1-\\left(\\dfrac12\\right)^{%d}\\).' % n_, 'TH')
        k = r.randint(1, 6)
        return sa('Gieo một con xúc xắc cân đối \\(%d\\) lần. Tính xác suất để có ít nhất một lần xuất hiện mặt %d chấm.' % (n_, k), 1 - F(5, 6) ** n_, '\\(1-\\left(\\dfrac56\\right)^{%d}\\).' % n_, 'TH')

    def iii3(r):
        a, b, c = pick(r, pp()), pick(r, pp()), pick(r, pp())
        return sa('Ba người độc lập bắn vào một mục tiêu, xác suất trúng lần lượt là \\(%s\\); \\(%s\\); \\(%s\\). Tính xác suất mục tiêu bị trúng ít nhất một viên.' % (dc(a), dc(b), dc(c)),
                  1 - (1 - a) * (1 - b) * (1 - c), '\\(1-(1-%s)(1-%s)(1-%s)\\).' % (dc(a), dc(b), dc(c)), 'TH')

    def iii4(r):
        x, y = r.randint(1, 8), r.randint(1, 8); n_ = x + y
        return sa('Hộp có \\(%d\\) bi đỏ, \\(%d\\) bi xanh. Lấy có hoàn lại hai lần, mỗi lần một viên. Tính xác suất hai lần đều lấy được bi đỏ.' % (x, y), F(x * x, n_ * n_), '\\(\\left(\\dfrac{%d}{%d}\\right)^2\\).' % (x, n_), 'TH')

    def iii5(r):   # tìm xác suất thành phần
        p, q = pick(r, pp()), pick(r, pp())
        s = 1 - (1 - p) * (1 - q)
        return sa('Hai xạ thủ bắn độc lập, mỗi người một viên. Xác suất xạ thủ thứ nhất bắn trúng là \\(%s\\), xác suất có ít nhất một người bắn trúng là \\(%s\\). Tính xác suất xạ thủ thứ hai bắn trúng.' % (dc(p), dc(s)), q,
                  'Gọi xác suất cần tìm là \\(x\\): \\((1-%s)(1-x)=1-%s\\) nên \\(1-x=%s\\), \\(x=%s\\).' % (dc(p), dc(s), dc(1 - q), dc(q)), 'VD')

    def iii6(r):   # sơ đồ cây hai, ba lần thử
        n_, k = pick(r, [(2, 1), (3, 1), (3, 2)]); p = pick(r, pp())
        v = math.comb(n_, k) * p ** k * (1 - p) ** (n_ - k)
        return sa('Một xạ thủ bắn \\(%d\\) viên độc lập, mỗi viên trúng với xác suất \\(%s\\). Tính xác suất để có đúng \\(%d\\) viên trúng.' % (n_, dc(p), k), v,
                  'Vẽ sơ đồ hình cây: có \\(%d\\) nhánh gồm đúng \\(%d\\) viên trúng, mỗi nhánh có xác suất \\(%s\\).' % (math.comb(n_, k), k, '\\cdot '.join([dc(p)] * k + [dc(1 - p)] * (n_ - k))), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Chương IX. Đạo hàm
# =====================================================================
def rpoly(r, deg):
    c = [nz(r, -4, 4)] + [r.randint(-6, 6) for _ in range(deg)]
    return c


DER_RULES = [
    ('\\((x^n)\'=nx^{n-1}\\)', '\\((x^n)\'=x^{n-1}\\)'),
    ('\\((\\sqrt x)\'=\\dfrac{1}{2\\sqrt x}\\)', '\\((\\sqrt x)\'=\\dfrac{1}{\\sqrt x}\\)'),
    ('\\((\\sin x)\'=\\cos x\\)', '\\((\\sin x)\'=-\\cos x\\)'),
    ('\\((\\cos x)\'=-\\sin x\\)', '\\((\\cos x)\'=\\sin x\\)'),
    ('\\((\\tan x)\'=\\dfrac{1}{\\cos^2 x}\\)', '\\((\\tan x)\'=\\dfrac{1}{\\sin^2 x}\\)'),
    ('\\((e^x)\'=e^x\\)', '\\((e^x)\'=xe^{x-1}\\)'),
    ('\\((a^x)\'=a^x\\ln a\\)', '\\((a^x)\'=xa^{x-1}\\)'),
    ('\\((\\ln x)\'=\\dfrac1x\\)', '\\((\\ln x)\'=\\dfrac{1}{x\\ln 10}\\)'),
    ('\\((\\log_a x)\'=\\dfrac{1}{x\\ln a}\\)', '\\((\\log_a x)\'=\\dfrac{\\ln a}{x}\\)'),
    ('\\((uv)\'=u\'v+uv\'\\)', '\\((uv)\'=u\'v\'\\)'),
    ('\\(\\left(\\dfrac uv\\right)\'=\\dfrac{u\'v-uv\'}{v^2}\\)', '\\(\\left(\\dfrac uv\\right)\'=\\dfrac{u\'}{v\'}\\)'),
]


@lesson('g11-deriv-01')
def _b31():
    def i1(r):     # định nghĩa
        good = '\\(f\'(x_0)=\\lim\\limits_{x\\to x_0}\\dfrac{f(x)-f(x_0)}{x-x_0}\\)'
        bad = ['\\(f\'(x_0)=\\lim\\limits_{x\\to x_0}\\dfrac{f(x)+f(x_0)}{x-x_0}\\)', '\\(f\'(x_0)=\\lim\\limits_{x\\to 0}\\dfrac{f(x)-f(x_0)}{x}\\)', '\\(f\'(x_0)=\\dfrac{f(x)-f(x_0)}{x-x_0}\\)']
        return mcq(r, 'Cho hàm số \\(y=f(x)\\) xác định trên khoảng \\((a;b)\\) chứa \\(x_0\\). Đạo hàm của hàm số tại \\(x_0\\) (nếu có) là', good, bad, 'Định nghĩa đạo hàm tại một điểm.', 'NB')

    def i2(r):     # ý nghĩa hình học
        a, b, c = nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5); x0 = r.randint(-3, 3)
        k = 2 * a * x0 + b
        return mcq(r, 'Hệ số góc của tiếp tuyến của đồ thị hàm số \\(y=%s\\) tại điểm có hoành độ \\(x_0=%d\\) là' % (poly([a, b, c]), x0), m(str(k)),
                   [m(str(x)) for x in sorted({a * x0 * x0 + b * x0 + c, a * x0 + b, 2 * a + b, k + 1, -k} - {k})][:3], '\\(y\'=%s\\), \\(k=y\'(%d)=%d\\).' % (poly([2 * a, b]), x0, k), 'NB')

    def i3(r):     # ý nghĩa vật lí
        a, b = r.randint(1, 5), r.randint(-5, 10); t0 = r.randint(1, 6)
        v = 2 * a * t0 + b
        return mcq(r, 'Một chất điểm chuyển động có phương trình \\(s(t)=%s\\) (\\(s\\) tính bằng mét, \\(t\\) tính bằng giây). Vận tốc tức thời tại \\(t=%d\\) giây là' % (poly([a, b, 0], 't'), t0), m('%d\\text{ m/s}' % v),
                   [m('%d\\text{ m/s}' % x) for x in sorted({a * t0 * t0 + b * t0, 2 * a, a * t0 + b, v + a} - {v})][:3], '\\(v(t)=s\'(t)=%s\\).' % poly([2 * a, b], 't'), 'NB')

    def i4(r):     # đạo hàm của ax^2, ax^3 theo định nghĩa
        n_ = pick(r, [2, 3]); a = nz(r, -4, 4); x0 = r.randint(-3, 3)
        f = poly([a] + [0] * n_); v = a * n_ * x0 ** (n_ - 1)
        return mcq(r, 'Cho \\(f(x)=%s\\). Giá trị \\(f\'(%d)\\) bằng' % (f, x0), m(str(v)), [m(str(x)) for x in sorted({a * x0 ** n_, n_ * a * x0 ** n_, a * x0 ** (n_ - 1), v + 1, -v, v - 2} - {v})][:3],
                   '\\(f\'(x)=%s\\).' % poly([a * n_] + [0] * (n_ - 1)), 'NB')

    def i5(r):     # tiếp tuyến dạng
        good = '\\(y=f\'(x_0)(x-x_0)+f(x_0)\\)'
        bad = ['\\(y=f\'(x_0)(x+x_0)+f(x_0)\\)', '\\(y=f(x_0)(x-x_0)+f\'(x_0)\\)', '\\(y=f\'(x_0)x+f(x_0)\\)']
        return mcq(r, 'Phương trình tiếp tuyến của đồ thị hàm số \\(y=f(x)\\) tại điểm \\(M(x_0;f(x_0))\\) là', m(good[2:-2]), [m(b[2:-2]) for b in bad], 'Tiếp tuyến có hệ số góc \\(f\'(x_0)\\) và đi qua \\(M\\).', 'NB')

    def i6(r):     # (1/x)'
        x0 = nz(r, -4, 4)
        v = F(-1, x0 * x0)
        return mcq(r, 'Cho \\(f(x)=\\dfrac1x\\). Giá trị \\(f\'(%d)\\) bằng' % x0, m(num(v)), [m(num(x)) for x in (-v, F(1, x0), F(-1, x0), F(-2, x0 ** 3)) if x != v][:3], '\\(f\'(x)=-\\dfrac{1}{x^2}\\).', 'NB')

    def i7(r):     # (√x)'
        x0 = pick(r, [1, 4, 9, 16, 25])
        v = F(1, 2 * math.isqrt(x0))
        return mcq(r, 'Cho \\(f(x)=\\sqrt x\\). Giá trị \\(f\'(%d)\\) bằng' % x0, m(num(v)), [m(num(x)) for x in (F(1, math.isqrt(x0)), F(math.isqrt(x0), 2), 2 * v * 4, F(1, 2 * x0)) if x != v][:3], '\\(f\'(x)=\\dfrac{1}{2\\sqrt x}\\).', 'NB')

    def i8(r):     # đạo hàm hằng / bậc nhất
        a, b = nz(r, -9, 9), r.randint(-9, 9)
        return mcq(r, 'Đạo hàm của hàm số \\(y=%s\\) là' % poly([a, b]), m("y'=%d" % a), [m(x) for x in ("y'=%d" % b if b != a else "y'=0", "y'=%s" % poly([a, b]), "y'=%s" % poly([a, 0]), "y'=%d" % -a)], '\\((ax+b)\'=a\\).', 'NB')

    def i9(r):     # phương trình tiếp tuyến
        a, b, c = nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5); x0 = r.randint(-2, 2)
        k = 2 * a * x0 + b; y0 = a * x0 * x0 + b * x0 + c
        bb = y0 - k * x0
        good = 'y=' + poly([k, bb]) if k else 'y=%d' % y0
        bad = ['y=' + poly([k, y0 + k * x0]) if k else 'y=%d' % (y0 + 1), 'y=' + poly([y0, bb]) if y0 else 'y=%d' % (bb + 2), 'y=' + poly([k, bb + 1]) if k else 'y=%d' % (y0 - 1)]
        return mcq(r, 'Phương trình tiếp tuyến của đồ thị hàm số \\(y=%s\\) tại điểm có hoành độ \\(x_0=%d\\) là' % (poly([a, b, c]), x0), m(good), [m(x) for x in bad],
                   '\\(y_0=%d\\), \\(y\'(%d)=%d\\): \\(y=%d(x%+d)%+d\\).' % (y0, x0, k, k, -x0, y0), 'TH')

    def i10(r):    # đạo hàm bằng định nghĩa: lim
        a, b = nz(r, -4, 4), r.randint(-5, 5); x0 = r.randint(-3, 3)
        v = 2 * a * x0 + b
        return mcq(r, 'Cho \\(f(x)=%s\\). Giới hạn \\(\\lim\\limits_{x\\to %d}\\dfrac{f(x)-f(%d)}{x%+d}\\) bằng' % (poly([a, b, 0]), x0, x0, -x0) if x0 else 'Cho \\(f(x)=%s\\). Giới hạn \\(\\lim\\limits_{x\\to 0}\\dfrac{f(x)-f(0)}{x}\\) bằng' % poly([a, b, 0]),
                   m(str(v)), [m(str(x)) for x in sorted({a * x0 * x0 + b * x0, a * x0 + b, 2 * a, v + 1, v - 1} - {v})][:3], 'Giới hạn đó chính là \\(f\'(%d)=%d\\).' % (x0, v), 'TH')

    def i11(r):    # tiếp tuyến song song
        a = nz(r, -3, 3); b, c = r.randint(-5, 5), r.randint(-5, 5); k = r.randint(-8, 8)
        if (k - b) % (2 * a):
            raise ValueError
        x0 = (k - b) // (2 * a)
        return mcq(r, 'Tiếp tuyến của đồ thị hàm số \\(y=%s\\) có hệ số góc bằng \\(%d\\) tại điểm có hoành độ' % (poly([a, b, c]), k), m('x_0=%d' % x0),
                   [m('x_0=%d' % x) for x in sorted({-x0, x0 + 1, x0 - 1, k - b} - {x0})][:3], '\\(y\'=%s=%d\\Leftrightarrow x=%d\\).' % (poly([2 * a, b]), k, x0), 'TH')

    def i12(r):    # vận tốc và gia tốc trung bình... vận tốc tại thời điểm vật dừng
        a, b = r.randint(1, 4), r.randint(4, 20)
        # s = b t - a t^2 → v = b - 2 a t = 0 → t = b/(2a)
        t = F(b, 2 * a)
        return mcq(r, 'Một vật được ném lên có độ cao \\(h(t)=%s\\) (mét, \\(t\\) giây). Vật đạt độ cao lớn nhất (vận tốc bằng 0) tại thời điểm' % poly([-a, b, 0], 't'), m('t=%s\\text{ s}' % num(t)),
                   [m('t=%s\\text{ s}' % num(x)) for x in (F(b, a), F(b, 4 * a), t + 1)], '\\(h\'(t)=%s=0\\Leftrightarrow t=%s\\).' % (poly([-2 * a, b], 't'), num(t)), 'TH')

    def ii1(r):
        a, b, c = nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5); x0 = r.randint(-2, 2)
        k = 2 * a * x0 + b; y0 = a * x0 * x0 + b * x0 + c
        return pool_tf(r, 'Cho hàm số \\(y=f(x)=%s\\) có đồ thị \\((C)\\).' % poly([a, b, c]), [
            ("\\(f'(x)=%s\\)" % poly([2 * a, b]), "\\(f'(x)=%s\\)" % poly([a, b]), 'NB'),
            ('\\(f(%d)=%d\\)' % (x0, y0), '\\(f(%d)=%d\\)' % (x0, y0 + 1), 'NB'),
            ('Hệ số góc tiếp tuyến của \\((C)\\) tại điểm có hoành độ \\(%d\\) bằng \\(%d\\)' % (x0, k), 'Hệ số góc tiếp tuyến của \\((C)\\) tại điểm có hoành độ \\(%d\\) bằng \\(%d\\)' % (x0, y0 if y0 != k else k + 2), 'TH'),
            ('Tiếp tuyến tại điểm có hoành độ \\(%d\\) là \\(y=%s\\)' % (x0, poly([k, y0 - k * x0]) if k else str(y0)), 'Tiếp tuyến tại điểm có hoành độ \\(%d\\) là \\(y=%s\\)' % (x0, poly([k, y0 + k * x0]) if k and x0 else poly([k + 1, y0 - (k + 1) * x0])), 'VD')],
            '\\(y=%d(x%+d)%+d\\).' % (k, -x0, y0))

    def ii2(r):
        a, b = r.randint(1, 5), r.randint(1, 10); t0 = r.randint(1, 5)
        return pool_tf(r, 'Một chất điểm chuyển động thẳng có phương trình \\(s(t)=%s\\) (mét, giây).' % poly([a, b, 0], 't'), [
            ("Vận tốc tức thời là \\(v(t)=s'(t)\\)", "Vận tốc tức thời là \\(v(t)=s(t)\\)", 'NB'),
            ('\\(v(t)=%s\\)' % poly([2 * a, b], 't'), '\\(v(t)=%s\\)' % poly([a, b], 't'), 'NB'),
            ('Vận tốc tại \\(t=%d\\) là \\(%d\\) m/s' % (t0, 2 * a * t0 + b), 'Vận tốc tại \\(t=%d\\) là \\(%d\\) m/s' % (t0, a * t0 * t0 + b * t0), 'TH'),
            ('Vận tốc bằng \\(%d\\) m/s tại thời điểm \\(t=%d\\) giây' % (2 * a * (t0 + 1) + b, t0 + 1), 'Vận tốc bằng \\(%d\\) m/s tại thời điểm \\(t=%d\\) giây' % (2 * a * (t0 + 1) + b, t0 + 2), 'VD')],
            '\\(v(t)=%s\\).' % poly([2 * a, b], 't'))

    def ii3(r):
        x0 = pick(r, [1, 4, 9]); x1 = nz(r, -3, 3)
        return pool_tf(r, 'Xét tính đúng sai của các khẳng định sau.', [
            ('Nếu \\(f(x)=x^3\\) thì \\(f\'(2)=12\\)', 'Nếu \\(f(x)=x^3\\) thì \\(f\'(2)=8\\)', 'NB'),
            ('Đạo hàm của hàm hằng bằng \\(0\\)', 'Đạo hàm của hàm hằng bằng chính hằng số đó', 'NB'),
            ('Nếu \\(f(x)=\\dfrac1x\\) thì \\(f\'(%d)=%s\\)' % (x1, num(F(-1, x1 * x1))), 'Nếu \\(f(x)=\\dfrac1x\\) thì \\(f\'(%d)=%s\\)' % (x1, num(F(1, x1 * x1))), 'TH'),
            ('Nếu \\(f(x)=\\sqrt x\\) thì \\(f\'(%d)=%s\\)' % (x0, num(F(1, 2 * math.isqrt(x0)))), 'Nếu \\(f(x)=\\sqrt x\\) thì \\(f\'(%d)=%s\\)' % (x0, num(F(1, math.isqrt(x0))) if x0 != 1 else '2'), 'VD')],
            '\\((x^3)\'=3x^2\\), \\(\\left(\\dfrac1x\\right)\'=-\\dfrac1{x^2}\\), \\((\\sqrt x)\'=\\dfrac{1}{2\\sqrt x}\\).')

    def ii4(r):
        a = nz(r, -3, 3); b, c = r.randint(-5, 5), r.randint(-5, 5)
        k = 2 * a * r.randint(-3, 3) + b
        x0 = (k - b) // (2 * a)
        y0 = a * x0 * x0 + b * x0 + c
        return pool_tf(r, 'Cho parabol \\((P): y=%s\\).' % poly([a, b, c]), [
            ("\\(y'=%s\\)" % poly([2 * a, b]), "\\(y'=%s\\)" % poly([2 * a, b + c]), 'NB'),
            ('Tiếp tuyến tại đỉnh của \\((P)\\) có hệ số góc bằng \\(0\\)', 'Tiếp tuyến tại đỉnh của \\((P)\\) có hệ số góc bằng \\(1\\)', 'NB'),
            ('Tiếp tuyến có hệ số góc \\(%d\\) tiếp xúc với \\((P)\\) tại điểm có hoành độ \\(%d\\)' % (k, x0), 'Tiếp tuyến có hệ số góc \\(%d\\) tiếp xúc với \\((P)\\) tại điểm có hoành độ \\(%d\\)' % (k, x0 + 1), 'TH'),
            ('Tiếp tuyến có hệ số góc \\(%d\\) là \\(y=%s\\)' % (k, poly([k, y0 - k * x0]) if k else str(y0)), 'Tiếp tuyến có hệ số góc \\(%d\\) là \\(y=%s\\)' % (k, poly([k, y0 - k * x0 + 1]) if k else str(y0 + 1)), 'VD')],
            '\\(y\'=%d\\Leftrightarrow x=%d\\), \\(y=%d\\).' % (k, x0, y0))

    def iii1(r):
        a, b, c = nz(r, -4, 4), r.randint(-6, 6), r.randint(-6, 6); x0 = r.randint(-4, 4)
        return short('Tính hệ số góc tiếp tuyến của đồ thị \\(y=%s\\) tại điểm có hoành độ \\(%d\\).' % (poly([a, b, c]), x0), 2 * a * x0 + b, '\\(y\'(%d)\\).' % x0, 'TH')

    def iii2(r):
        a, b = r.randint(1, 6), r.randint(-5, 10); t0 = r.randint(1, 9)
        return short('Chất điểm chuyển động theo phương trình \\(s(t)=%s\\) (mét, giây). Tính vận tốc (m/s) tại thời điểm \\(t=%d\\).' % (poly([a, b, 0], 't'), t0), 2 * a * t0 + b, '\\(v=s\'(t)\\).', 'TH')

    def iii3(r):
        a = nz(r, -3, 3); c = r.randint(-5, 5); x0 = r.randint(-3, 3)
        return short('Cho \\(f(x)=%s\\). Tính \\(f\'(%d)\\).' % (poly([a, 0, 0, c]), x0), 3 * a * x0 * x0, '\\(f\'(x)=%s\\).' % poly([3 * a, 0, 0]), 'TH')

    def iii4(r):
        a, b, c = nz(r, -3, 3), r.randint(-5, 5), r.randint(-5, 5); x0 = r.randint(-3, 3)
        k = 2 * a * x0 + b; y0 = a * x0 * x0 + b * x0 + c
        return short('Tiếp tuyến của đồ thị \\(y=%s\\) tại điểm có hoành độ \\(%d\\) có phương trình \\(y=ax+b\\). Tính \\(a+b\\).' % (poly([a, b, c]), x0), k + y0 - k * x0,
                     '\\(y=%d(x%+d)%+d\\).' % (k, -x0, y0), 'TH')

    def iii5(r):
        a, b = r.randint(1, 5), r.randint(5, 40)
        return sa('Một vật được ném lên theo phương thẳng đứng có độ cao \\(h(t)=%s\\) (mét, \\(t\\) giây). Tính độ cao lớn nhất của vật (mét).' % poly([-a, b, 0], 't'), F(b * b, 4 * a),
                  '\\(h\'(t)=0\\Leftrightarrow t=%s\\); \\(h_{\\max}=h(%s)\\).' % (num(F(b, 2 * a)), num(F(b, 2 * a))), 'VD')

    def iii6(r):
        a = nz(r, -3, 3); b, c = r.randint(-5, 5), r.randint(-6, 6); k = r.randint(-8, 8)
        if (k - b) % (2 * a):
            raise ValueError
        x0 = (k - b) // (2 * a); y0 = a * x0 * x0 + b * x0 + c
        return short('Tiếp tuyến của parabol \\(y=%s\\) song song với đường thẳng \\(y=%s\\) cắt trục tung tại điểm có tung độ bằng bao nhiêu?' % (poly([a, b, c]), poly([k, 100])), y0 - k * x0,
                     'Tiếp điểm có hoành độ \\(%d\\), tiếp tuyến \\(y=%d(x%+d)%+d\\).' % (x0, k, -x0, y0), 'VD') if y0 - k * x0 != 100 else (_ for _ in ()).throw(ValueError())

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


@lesson('g11-deriv-02')
def _b32():
    def i1(r):
        return pool_mcq(r, DER_RULES, 'NB', 'Bảng đạo hàm và quy tắc tính đạo hàm.', 'Cho \\(u, v\\) là các hàm có đạo hàm, \\(0\\lt a\\ne 1\\).')

    def i2(r):     # đạo hàm đa thức
        c = rpoly(r, 3)
        d = deriv(c)
        good = poly(d)
        bad = [poly([c[0], c[1], c[2]]), poly([3 * c[0], c[1], c[2]]), poly([3 * c[0], 2 * c[1], c[2], 0]) if c[2] else poly([3 * c[0], 2 * c[1], 1])]
        return mcq(r, 'Đạo hàm của hàm số \\(y=%s\\) là' % poly(c), m("y'=" + good), [m("y'=" + b) for b in bad], '\\((x^n)\'=nx^{n-1}\\).', 'NB')

    def i3(r):     # sin/cos/tan/e/ln
        k = pick(r, [('\\sin x', '\\cos x', ['-\\cos x', '\\sin x', '-\\sin x']), ('\\cos x', '-\\sin x', ['\\sin x', '\\cos x', '-\\cos x']), ('\\tan x', '\\dfrac{1}{\\cos^2x}', ['\\dfrac{1}{\\sin^2x}', '-\\dfrac{1}{\\cos^2x}', '\\cot x']),
                     ('e^x', 'e^x', ['xe^{x-1}', 'e^{x-1}', 'e']), ('\\ln x', '\\dfrac1x', ['\\dfrac{1}{x\\ln 10}', 'x', 'e^x']), ('2^x', '2^x\\ln 2', ['x\\cdot 2^{x-1}', '\\dfrac{2^x}{\\ln 2}', '2^x']),
                     ('\\log_3 x', '\\dfrac{1}{x\\ln 3}', ['\\dfrac{\\ln 3}{x}', '\\dfrac{1}{x}', '\\dfrac{3}{x}']), ('\\cot x', '-\\dfrac{1}{\\sin^2x}', ['\\dfrac{1}{\\sin^2x}', '\\dfrac{1}{\\cos^2x}', '-\\tan x'])])
        return mcq(r, 'Đạo hàm của hàm số \\(y=%s\\) là' % k[0], m("y'=" + k[1]), [m("y'=" + x) for x in k[2]], 'Bảng đạo hàm các hàm sơ cấp.', 'NB')

    def i4(r):     # f'(x0) đa thức
        c = rpoly(r, 3); x0 = r.randint(-2, 2)
        v = peval(deriv(c), x0)
        return mcq(r, 'Cho \\(f(x)=%s\\). Giá trị \\(f\'(%d)\\) bằng' % (poly(c), x0), m(str(v)), [m(str(x)) for x in sorted({peval(c, x0), v + 1, -v, v + 2} - {v})][:3], "\\(f'(x)=%s\\)." % poly(deriv(c)), 'NB')

    def i5(r):     # quotient (ax+b)/(cx+d)
        a, b, c, d = nz(r, -5, 5), r.randint(-6, 6), nz(r, -4, 4), r.randint(-6, 6)
        D = a * d - b * c
        if D == 0:
            raise ValueError
        den = '(%s)^2' % poly([c, d])
        return mcq(r, 'Đạo hàm của hàm số \\(y=\\dfrac{%s}{%s}\\) là' % (poly([a, b]), poly([c, d])), m("y'=\\dfrac{%d}{%s}" % (D, den)), [m("y'=\\dfrac{%d}{%s}" % (x, den)) for x in sorted({a * d + b * c, -D, b * c - a * d + 1 if -D == b * c - a * d else b * c, D + 1} - {D})][:3],
                   "\\(\\left(\\dfrac{ax+b}{cx+d}\\right)'=\\dfrac{ad-bc}{(cx+d)^2}\\).", 'NB')

    def i6(r):     # chain sin(ax+b)
        a = nz(r, -5, 5); b = r.randint(-3, 3)
        inner = poly([a, b])
        f = pick(r, [('\\sin(%s)' % inner, '%s\\cos(%s)' % (a, inner), ['\\cos(%s)' % inner, '-%s\\cos(%s)' % (a, inner) if a > 0 else '%d\\cos(%s)' % (-a, inner), '%s\\sin(%s)' % (a, inner)]),
                     ('\\cos(%s)' % inner, '%s\\sin(%s)' % (-a, inner), ['\\sin(%s)' % inner, '%s\\sin(%s)' % (a, inner), '-\\sin(%s)' % inner if a != 1 else '%s\\cos(%s)' % (a, inner)]),
                     ('e^{%s}' % inner, '%se^{%s}' % (a, inner), ['e^{%s}' % inner, '(%s)e^{%s}' % (inner, poly([a, b - 1])), '%se^{%s}' % (-a, inner)])])
        cl = lambda s: s.replace('1\\cos', '\\cos').replace('1\\sin', '\\sin').replace('1e^', 'e^').replace('-1\\', '-\\').replace('-1e', '-e') if not s.startswith(('10', '11', '-10')) else s
        return mcq(r, 'Đạo hàm của hàm số \\(y=%s\\) là' % f[0], m("y'=" + cl(f[1])), [m("y'=" + cl(x)) for x in f[2]], 'Đạo hàm hàm hợp: \\((f(u))\'=u\'f\'(u)\\).', 'NB')

    def i7(r):     # (ax+b)^n chain
        a, b = nz(r, -3, 3), r.randint(-4, 4); n_ = r.randint(2, 5)
        inner = poly([a, b])
        good = '%d(%s)^{%d}' % (n_ * a, inner, n_ - 1) if n_ > 2 else '%d(%s)' % (n_ * a, inner)
        bad = ['%d(%s)^{%d}' % (n_, inner, n_ - 1) if n_ > 2 else '%d(%s)' % (n_, inner), '%d(%s)^{%d}' % (a, inner, n_ - 1) if n_ > 2 else '%d(%s)' % (a, inner), '%d(%s)^{%d}' % (n_ * a, inner, n_)]
        if n_ * a == n_ or n_ * a == a:
            raise ValueError
        return mcq(r, 'Đạo hàm của hàm số \\(y=(%s)^{%d}\\) là' % (inner, n_), m("y'=" + good), [m("y'=" + x) for x in bad], '\\((u^n)\'=nu^{n-1}u\'\\).', 'NB')

    def i8(r):
        return pool_mcq(r, DER_RULES, 'NB', 'Các quy tắc tính đạo hàm.', 'Cho \\(u, v\\) là các hàm có đạo hàm, \\(0\\lt a\\ne 1\\).')

    def i9(r):     # quotient value
        a, b, c, d = nz(r, -5, 5), r.randint(-6, 6), nz(r, -4, 4), r.randint(-6, 6); x0 = r.randint(-2, 2)
        D = a * d - b * c; den = c * x0 + d
        if D == 0 or den == 0:
            raise ValueError
        v = F(D, den * den)
        return mcq(r, 'Cho \\(f(x)=\\dfrac{%s}{%s}\\). Giá trị \\(f\'(%d)\\) bằng' % (poly([a, b]), poly([c, d]), x0), m(num(v)), [m(num(x)) for x in sorted({F(D, den), -v, F(a * d + b * c, den * den), v + 1} - {v})][:3],
                   "\\(f'(x)=\\dfrac{%d}{(%s)^2}\\)." % (D, poly([c, d])), 'TH')

    def i10(r):    # √(ax+b)
        a, b = r.randint(1, 6), r.randint(-3, 9); x0 = r.randint(0, 5)
        u = a * x0 + b
        if u <= 0 or math.isqrt(u) ** 2 != u:
            raise ValueError
        v = F(a, 2 * math.isqrt(u))
        return mcq(r, 'Cho \\(f(x)=\\sqrt{%s}\\). Giá trị \\(f\'(%d)\\) bằng' % (poly([a, b]), x0), m(num(v)), [m(num(x)) for x in sorted({F(1, 2 * math.isqrt(u)), F(a, math.isqrt(u)), F(math.isqrt(u), 2), v * 2} - {v})][:3],
                   "\\(f'(x)=\\dfrac{%d}{2\\sqrt{%s}}\\)." % (a, poly([a, b])), 'TH')

    def i11(r):    # product x·e^x / x sin x tại điểm
        x0 = r.randint(0, 3); k = pick(r, ['ln', 'poly'])
        if k == 'ln':
            x0 = pick(r, [1]); v = 1  # (x ln x)' = ln x + 1 → 1 at x=1
            return mcq(r, 'Cho \\(f(x)=x\\ln x\\). Giá trị \\(f\'(1)\\) bằng', m('1'), [m(x) for x in ('0', 'e', '2')], "\\(f'(x)=\\ln x+1\\).", 'TH')
        a, b = nz(r, -3, 3), r.randint(-3, 3); c, d = nz(r, -3, 3), r.randint(-3, 3)
        # (ax+b)(cx+d) = ac x² + (ad+bc) x + bd
        v = 2 * a * c * x0 + a * d + b * c
        return mcq(r, 'Cho \\(f(x)=(%s)(%s)\\). Giá trị \\(f\'(%d)\\) bằng' % (poly([a, b]), poly([c, d]), x0), m(str(v)), [m(str(x)) for x in sorted({a * c, (a * x0 + b) * (c * x0 + d), v + 1, -v} - {v})][:3],
                   "\\((uv)'=u'v+uv'\\): \\(f'(%d)=(%d)\\cdot(%d)+(%d)\\cdot(%d)\\)." % (x0, a, c * x0 + d, a * x0 + b, c), 'TH')

    def i12(r):    # giải f'(x)=0 cho bậc 3
        p, q = r.sample(range(-3, 4), 2)
        # f'(x) = 3(x-p)(x-q) → f = x³ − (3/2)(p+q)x² + 3pq x
        if (p + q) % 2:
            raise ValueError
        c = [1, -3 * (p + q) // 2, 3 * p * q, r.randint(-5, 5)]
        return mcq(r, 'Cho \\(f(x)=%s\\). Tập nghiệm của phương trình \\(f\'(x)=0\\) là' % poly(c), m(setx({p, q})), [m(setx(x)) for x in ({-p, -q}, {p}, {q}, {p, -q}) if x != {p, q}][:3],
                   "\\(f'(x)=%s=3(x%+d)(x%+d)\\)." % (poly(deriv(c)), -p, -q), 'TH')

    def ii1(r):
        c = rpoly(r, 3); x0 = r.randint(-2, 2)
        d = deriv(c)
        return pool_tf(r, 'Cho hàm số \\(f(x)=%s\\).' % poly(c), [
            ("\\(f'(x)=%s\\)" % poly(d), "\\(f'(x)=%s\\)" % poly([c[0], c[1], c[2]]), 'NB'),
            ("\\(f'(0)=%d\\)" % d[-1], "\\(f'(0)=%d\\)" % c[-1] if c[-1] != d[-1] else "\\(f'(0)=%d\\)" % (d[-1] + 1), 'NB'),
            ("\\(f'(%d)=%d\\)" % (x0, peval(d, x0)), "\\(f'(%d)=%d\\)" % (x0, peval(c, x0)) if peval(c, x0) != peval(d, x0) else "\\(f'(%d)=%d\\)" % (x0, peval(d, x0) + 1), 'TH'),
            ("Hệ số góc tiếp tuyến của đồ thị tại điểm có hoành độ \\(%d\\) bằng \\(%d\\)" % (x0 + 1, peval(d, x0 + 1)), "Hệ số góc tiếp tuyến của đồ thị tại điểm có hoành độ \\(%d\\) bằng \\(%d\\)" % (x0 + 1, peval(d, x0 + 1) + 2), 'VD')],
            "\\(f'(x)=%s\\)." % poly(d))

    def ii2(r):
        a, b, c, d = nz(r, -4, 4), r.randint(-5, 5), nz(r, -3, 3), r.randint(-5, 5)
        D = a * d - b * c
        if D == 0 or d == 0:
            raise ValueError
        return pool_tf(r, 'Cho hàm số \\(y=\\dfrac{%s}{%s}\\).' % (poly([a, b]), poly([c, d])), [
            ("\\(y'=\\dfrac{%d}{(%s)^2}\\)" % (D, poly([c, d])), "\\(y'=\\dfrac{%d}{(%s)^2}\\)" % (-D, poly([c, d])), 'NB'),
            ("\\(y'(0)=%s\\)" % num(F(D, d * d)), "\\(y'(0)=%s\\)" % num(F(D, d)) if F(D, d) != F(D, d * d) else "\\(y'(0)=%s\\)" % num(-F(D, d * d)), 'NB'),
            ("Hàm số có \\(y'%s 0\\) với mọi \\(x\\) thuộc tập xác định" % ('\\gt' if D > 0 else '\\lt'), "Hàm số có \\(y'%s 0\\) với mọi \\(x\\) thuộc tập xác định" % ('\\lt' if D > 0 else '\\gt'), 'TH'),
            ("Phương trình \\(y'=0\\) vô nghiệm", "Phương trình \\(y'=0\\) có đúng một nghiệm", 'VD')],
            "\\(ad-bc=%d\\)." % D)

    def ii3(r):
        ps = r.sample(DER_RULES, 4)
        return pool_tf(r, 'Cho \\(u, v\\) là các hàm số có đạo hàm. Xét tính đúng sai của các khẳng định sau.', [p + (lv,) for p, lv in zip(ps, ('NB', 'NB', 'TH', 'VD'))], 'Bảng đạo hàm và quy tắc tính đạo hàm.')

    def ii4(r):
        a = nz(r, -4, 4)
        return pool_tf(r, 'Cho hàm số \\(f(x)=\\sin(%s)\\).' % poly([a, 0]), [
            ("\\(f'(x)=%s\\cos(%s)\\)" % ('' if a == 1 else '-' if a == -1 else a, poly([a, 0])), "\\(f'(x)=\\cos(%s)\\)" % poly([a, 0]) if a != 1 else "\\(f'(x)=-\\cos x\\)", 'NB'),
            ("\\(f'(0)=%d\\)" % a, "\\(f'(0)=0\\)", 'NB'),
            ("\\(f'\\left(\\dfrac{\\pi}{%d}\\right)=%d\\)" % (abs(a), -a) if abs(a) > 1 else "\\(f'(\\pi)=%d\\)" % (-a), "\\(f'\\left(\\dfrac{\\pi}{%d}\\right)=%d\\)" % (abs(a), a) if abs(a) > 1 else "\\(f'(\\pi)=%d\\)" % a, 'TH'),
            ("\\([f'(x)]^2+%d[f(x)]^2=%d\\) với mọi \\(x\\)" % (a * a, a * a), "\\([f'(x)]^2+[f(x)]^2=1\\) với mọi \\(x\\)" if abs(a) > 1 else "\\([f'(x)]^2+[f(x)]^2=2\\) với mọi \\(x\\)", 'VD')],
            "\\(f'(x)=%d\\cos(%s)\\); \\([f']^2+%d f^2=%d(\\cos^2+\\sin^2)=%d\\)." % (a, poly([a, 0]), a * a, a * a, a * a))

    def iii1(r):
        c = rpoly(r, 3); x0 = r.randint(-3, 3)
        return short('Cho \\(f(x)=%s\\). Tính \\(f\'(%d)\\).' % (poly(c), x0), peval(deriv(c), x0), "\\(f'(x)=%s\\)." % poly(deriv(c)), 'TH')

    def iii2(r):
        a, b, c, d = nz(r, -5, 5), r.randint(-6, 6), nz(r, -4, 4), r.randint(-6, 6); x0 = r.randint(-2, 2)
        D = a * d - b * c; den = c * x0 + d
        if D == 0 or den == 0:
            raise ValueError
        return sa('Cho \\(f(x)=\\dfrac{%s}{%s}\\). Tính \\(f\'(%d)\\).' % (poly([a, b]), poly([c, d]), x0), F(D, den * den), "\\(f'(x)=\\dfrac{%d}{(%s)^2}\\)." % (D, poly([c, d])), 'TH')

    def iii3(r):
        a, b = nz(r, -3, 3), r.randint(-4, 4); n_ = r.randint(2, 5); x0 = r.randint(-2, 2)
        v = n_ * a * (a * x0 + b) ** (n_ - 1)
        if abs(v) > 9999:
            raise ValueError
        return short('Cho \\(f(x)=(%s)^{%d}\\). Tính \\(f\'(%d)\\).' % (poly([a, b]), n_, x0), v, ("\\(f'(x)=%d(%s)^{%d}\\)." % (n_ * a, poly([a, b]), n_ - 1)).replace('^{1}', ''), 'TH')

    def iii4(r):
        a, b = r.randint(1, 8), r.randint(1, 9); x0 = r.randint(0, 6)
        u = a * x0 + b
        return sa('Cho \\(f(x)=\\sqrt{%s}\\). Tính \\(f\'(%d)\\).' % (poly([a, b]), x0), a / (2 * math.sqrt(u)), "\\(f'(x)=\\dfrac{%d}{2\\sqrt{%s}}\\)." % (a, poly([a, b])), 'TH')

    def iii5(r):   # tiếp tuyến của hàm bậc 3
        c = rpoly(r, 3); x0 = r.randint(-2, 2)
        k = peval(deriv(c), x0); y0 = peval(c, x0)
        return short('Tiếp tuyến của đồ thị \\(y=%s\\) tại điểm có hoành độ \\(%d\\) cắt trục tung tại điểm có tung độ bằng bao nhiêu?' % (poly(c), x0), y0 - k * x0, '\\(y=%d(x%+d)%+d\\), cho \\(x=0\\).' % (k, -x0, y0), 'VD')

    def iii6(r):   # e^{kx} tại 0 / ln
        k = nz(r, -5, 5); a = r.randint(1, 5)
        return short('Cho \\(f(x)=%de^{%s}+\\ln(%s)\\). Tính \\(f\'(0)\\).' % (a, poly([k, 0]), poly([1, 1])), a * k + 1, "\\(f'(x)=%de^{%s}+\\dfrac{1}{x+1}\\)." % (a * k, poly([k, 0])), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


@lesson('g11-deriv-03')
def _b33():
    def i1(r):     # f'' đa thức
        c = rpoly(r, 3)
        d2 = deriv(deriv(c))
        return mcq(r, 'Đạo hàm cấp hai của hàm số \\(y=%s\\) là' % poly(c), m("y''=" + poly(d2)), [m("y''=" + x) for x in (poly(deriv(c)), poly([6 * c[0], c[1]]), poly([3 * c[0], 2 * c[1]]))],
                   "\\(y'=%s\\), \\(y''=%s\\)." % (poly(deriv(c)), poly(d2)), 'NB')

    def i2(r):     # gia tốc
        a, b, c = r.randint(1, 3), r.randint(-6, 6), r.randint(-9, 9); t0 = r.randint(1, 5)
        acc = 6 * a * t0 + 2 * b
        s = [a, b, c, 0]
        return mcq(r, 'Một chất điểm chuyển động có phương trình \\(s(t)=%s\\) (mét, giây). Gia tốc tại thời điểm \\(t=%d\\) là' % (poly(s, 't'), t0), m('%d\\text{ m/s}^2' % acc),
                   [m('%d\\text{ m/s}^2' % x) for x in sorted({3 * a * t0 * t0 + 2 * b * t0 + c, 6 * a * t0, acc + 2 * b if b else acc + 1, 3 * a * t0 + 2 * b} - {acc})][:3], "\\(a(t)=s''(t)=%s\\)." % poly([6 * a, 2 * b], 't'), 'NB')

    def i3(r):     # ý nghĩa
        good = 'Gia tốc tức thời của chuyển động tại thời điểm \\(t_0\\) là \\(s\'\'(t_0)\\)'
        bad = ['Gia tốc tức thời tại \\(t_0\\) là \\(s\'(t_0)\\)', 'Vận tốc tức thời tại \\(t_0\\) là \\(s\'\'(t_0)\\)', 'Gia tốc tức thời tại \\(t_0\\) là \\(s(t_0)\\)']
        return mcq(r, 'Một chuyển động có phương trình \\(s=s(t)\\). Khẳng định nào sau đây đúng?', good + '.', [b + '.' for b in bad], 'Ý nghĩa cơ học của đạo hàm cấp hai.', 'NB')

    def i4(r):     # sin(ax)''
        a = r.randint(2, 5)
        f = pick(r, [('\\sin %dx' % a, '-%d\\sin %dx' % (a * a, a), ['%d\\sin %dx' % (a * a, a), '-\\sin %dx' % a, '-%d\\cos %dx' % (a * a, a)]),
                     ('\\cos %dx' % a, '-%d\\cos %dx' % (a * a, a), ['%d\\cos %dx' % (a * a, a), '-%d\\sin %dx' % (a, a), '-\\cos %dx' % a]),
                     ('e^{%dx}' % a, '%de^{%dx}' % (a * a, a), ['%de^{%dx}' % (a, a), 'e^{%dx}' % a, '%de^{%dx}' % (2 * a, a)])])
        return mcq(r, 'Đạo hàm cấp hai của hàm số \\(y=%s\\) là' % f[0], m("y''=" + f[1]), [m("y''=" + x) for x in f[2]], 'Lấy đạo hàm hai lần (hàm hợp).', 'NB')

    def i5(r):     # f''(x0)
        c = rpoly(r, 3); x0 = r.randint(-3, 3)
        v = peval(deriv(deriv(c)), x0)
        return mcq(r, 'Cho \\(f(x)=%s\\). Giá trị \\(f\'\'(%d)\\) bằng' % (poly(c), x0), m(str(v)), [m(str(x)) for x in sorted({peval(deriv(c), x0), peval(c, x0), v + 1, -v} - {v})][:3],
                   "\\(f''(x)=%s\\)." % poly(deriv(deriv(c))), 'NB')

    def i6(r):     # x^n ''
        n_ = r.randint(3, 7)
        return mcq(r, 'Đạo hàm cấp hai của hàm số \\(y=x^{%d}\\) là' % n_, m("y''=%dx^{%d}" % (n_ * (n_ - 1), n_ - 2) if n_ > 3 else "y''=%dx" % (n_ * (n_ - 1))),
                   [m(x) for x in ("y''=%dx^{%d}" % (n_, n_ - 1), "y''=%dx^{%d}" % (n_ * (n_ - 1), n_ - 1), "y''=%dx^{%d}" % ((n_ - 1) * (n_ - 2), n_ - 2) if n_ > 3 else "y''=%d" % n_)],
                   ("\\(y'=%dx^{%d}\\)." % (n_, n_ - 1)).replace('x^{1}', 'x'), 'NB')

    def i7(r):     # 1/x ''
        x0 = nz(r, -3, 3)
        v = F(2, x0 ** 3)
        return mcq(r, 'Cho \\(f(x)=\\dfrac1x\\). Giá trị \\(f\'\'(%d)\\) bằng' % x0, m(num(v)), [m(num(x)) for x in (F(-1, x0 * x0), -v, F(1, x0 ** 3), F(2, x0 * x0)) if x != v][:3], "\\(f'(x)=-\\dfrac1{x^2}\\), \\(f''(x)=\\dfrac{2}{x^3}\\).", 'NB')

    def i8(r):     # vận tốc khi gia tốc bằng 0
        a, b = r.randint(1, 3), r.randint(-9, -1); c = r.randint(0, 9)
        # s = a t³ + b t² + c t ; s'' = 6 a t + 2 b = 0 → t = -b/(3a)
        t = F(-b, 3 * a)
        return mcq(r, 'Chất điểm chuyển động theo phương trình \\(s(t)=%s\\) (mét, giây). Gia tốc bằng 0 tại thời điểm' % poly([a, b, c, 0], 't'), m('t=%s\\text{ s}' % num(t)),
                   [m('t=%s\\text{ s}' % num(x)) for x in (F(-b, a), F(-2 * b, 3 * a), t + 1)], "\\(s''(t)=%s=0\\)." % poly([6 * a, 2 * b], 't'), 'NB')

    def i9(r):     # gia tốc khi vận tốc = v1
        a = r.randint(1, 3); b = r.randint(-6, 6); t1 = r.randint(1, 5)
        c = r.randint(0, 9)
        v1 = 3 * a * t1 * t1 + 2 * b * t1 + c
        acc = 6 * a * t1 + 2 * b
        if 3 * a * 0 + 2 * b * 0 + c == v1:
            raise ValueError
        # ensure unique positive root of 3a t² + 2b t + c = v1
        disc = (2 * b) ** 2 - 4 * 3 * a * (c - v1)
        t2 = (-2 * b - math.sqrt(disc)) / (6 * a)
        if t2 > 0:
            raise ValueError
        return mcq(r, 'Chất điểm chuyển động theo phương trình \\(s(t)=%s\\) (mét, giây). Gia tốc tại thời điểm vận tốc bằng \\(%d\\) m/s là' % (poly([a, b, c, 0], 't'), v1), m('%d\\text{ m/s}^2' % acc),
                   [m('%d\\text{ m/s}^2' % x) for x in sorted({v1, acc + 2, 6 * a * t1, acc - 2 * b if b else acc - 1} - {acc})][:3], "\\(v=%s=%d\\Leftrightarrow t=%d\\); \\(a=6\\cdot %d\\cdot %d%+d\\)." % (poly([3 * a, 2 * b, c], 't'), v1, t1, a, t1, 2 * b), 'TH')

    def i10(r):    # y'' + k²y = 0
        k = r.randint(2, 5)
        return mcq(r, 'Hàm số \\(y=\\sin %dx\\) thỏa mãn hệ thức nào sau đây?' % k, m("y''+%dy=0" % (k * k)), [m(x) for x in ("y''-%dy=0" % (k * k), "y''+%dy=0" % k, "y''+y=0")],
                   "\\(y''=-%d\\sin %dx=-%dy\\)." % (k * k, k, k * k), 'TH')

    def i11(r):    # f''(x) = 0 nghiệm
        a0 = nz(r, -3, 3); x0 = r.randint(-4, 4)
        c = [a0, -3 * a0 * x0, r.randint(-6, 6), r.randint(-6, 6)]
        return mcq(r, 'Cho \\(f(x)=%s\\). Nghiệm của phương trình \\(f\'\'(x)=0\\) là' % poly(c), m('x=%d' % x0), [m('x=%d' % x) for x in sorted({-x0 if x0 else 2, x0 + 1, x0 - 1, 3 * x0 if x0 else -2} - {x0})][:3],
                   "\\(f''(x)=%s\\)." % poly(deriv(deriv(c))), 'TH')

    def i12(r):    # e^{kx} '' tại 0
        k = nz(r, -4, 4); a = nz(r, -3, 3)
        v = a * k * k
        return mcq(r, 'Cho \\(f(x)=%se^{%s}\\). Giá trị \\(f\'\'(0)\\) bằng' % ('' if a == 1 else '-' if a == -1 else a, poly([k, 0])), m(str(v)), [m(str(x)) for x in sorted({a * k, a, -v, 2 * a * k} - {v})][:3],
                   "\\(f''(x)=%de^{%s}\\)." % (a * k * k, poly([k, 0])), 'TH')

    def ii1(r):
        c = rpoly(r, 3); x0 = r.randint(-2, 2)
        d1, d2 = deriv(c), deriv(deriv(c))
        return pool_tf(r, 'Cho hàm số \\(f(x)=%s\\).' % poly(c), [
            ("\\(f'(x)=%s\\)" % poly(d1), "\\(f'(x)=%s\\)" % poly(d2), 'NB'),
            ("\\(f''(x)=%s\\)" % poly(d2), "\\(f''(x)=%s\\)" % poly([3 * c[0], c[1]]), 'NB'),
            ("\\(f''(%d)=%d\\)" % (x0, peval(d2, x0)), "\\(f''(%d)=%d\\)" % (x0, peval(d1, x0)) if peval(d1, x0) != peval(d2, x0) else "\\(f''(%d)=%d\\)" % (x0, peval(d2, x0) + 1), 'TH'),
            ('Phương trình \\(f\'\'(x)=0\\) có nghiệm \\(x=%s\\)' % num(F(-c[1], 3 * c[0])), 'Phương trình \\(f\'\'(x)=0\\) có nghiệm \\(x=%s\\)' % num(F(-c[1], 3 * c[0]) + 1), 'VD')],
            "\\(f'=%s\\), \\(f''=%s\\), \\(f''(x)=0\\Leftrightarrow x=%s\\)." % (poly(d1), poly(d2), num(F(-c[1], 3 * c[0]))))

    def ii2(r):
        a, b, c = r.randint(1, 3), r.randint(-6, 0), r.randint(1, 9); t0 = r.randint(1, 4)
        s = [a, b, c, 0]
        return pool_tf(r, 'Một chất điểm chuyển động theo phương trình \\(s(t)=%s\\) (mét, giây).' % poly(s, 't'), [
            ('\\(v(t)=%s\\)' % poly([3 * a, 2 * b, c], 't'), '\\(v(t)=%s\\)' % poly([a, b, c], 't'), 'NB'),
            ('\\(a(t)=%s\\)' % poly([6 * a, 2 * b], 't'), '\\(a(t)=%s\\)' % poly([3 * a, 2 * b], 't'), 'NB'),
            ('Gia tốc tại \\(t=%d\\) bằng \\(%d\\) m/s\\(^2\\)' % (t0, 6 * a * t0 + 2 * b), 'Gia tốc tại \\(t=%d\\) bằng \\(%d\\) m/s\\(^2\\)' % (t0, 3 * a * t0 * t0 + 2 * b * t0 + c), 'TH'),
            ('Gia tốc bằng 0 tại thời điểm \\(t=%s\\) giây' % num(F(-b, 3 * a)), 'Gia tốc bằng 0 tại thời điểm \\(t=%s\\) giây' % num(F(-b, a) if b else 1), 'VD')],
            '\\(v=s\'\\), \\(a=s\'\'=%s\\).' % poly([6 * a, 2 * b], 't'))

    def ii3(r):
        k = r.randint(2, 5)
        return pool_tf(r, 'Cho hàm số \\(y=\\cos %dx\\).' % k, [
            ("\\(y'=-%d\\sin %dx\\)" % (k, k), "\\(y'=%d\\sin %dx\\)" % (k, k), 'NB'),
            ("\\(y''=-%d\\cos %dx\\)" % (k * k, k), "\\(y''=%d\\cos %dx\\)" % (k * k, k), 'NB'),
            ("\\(y''(0)=-%d\\)" % (k * k), "\\(y''(0)=0\\)", 'TH'),
            ("\\(y''+%dy=0\\) với mọi \\(x\\)" % (k * k), "\\(y''+%dy=0\\) với mọi \\(x\\)" % k, 'VD')],
            "\\(y''=-%d\\cos %dx=-%dy\\)." % (k * k, k, k * k))

    def ii4(r):
        x0 = nz(r, -3, 3)
        return pool_tf(r, 'Cho hàm số \\(f(x)=\\dfrac1x\\).', [
            ("\\(f'(x)=-\\dfrac{1}{x^2}\\)", "\\(f'(x)=\\dfrac{1}{x^2}\\)", 'NB'),
            ("\\(f''(x)=\\dfrac{2}{x^3}\\)", "\\(f''(x)=-\\dfrac{2}{x^3}\\)", 'NB'),
            ("\\(f''(%d)=%s\\)" % (x0, num(F(2, x0 ** 3))), "\\(f''(%d)=%s\\)" % (x0, num(F(-2, x0 ** 3))), 'TH'),
            ("\\(x^3f''(x)=2\\) với mọi \\(x\\ne 0\\)", "\\(x^2f''(x)=2\\) với mọi \\(x\\ne 0\\)", 'VD')],
            "\\(f''(x)=\\dfrac{2}{x^3}\\).")

    def iii1(r):
        c = rpoly(r, 3); x0 = r.randint(-3, 3)
        return short('Cho \\(f(x)=%s\\). Tính \\(f\'\'(%d)\\).' % (poly(c), x0), peval(deriv(deriv(c)), x0), "\\(f''(x)=%s\\)." % poly(deriv(deriv(c))), 'TH')

    def iii2(r):
        a, b, c = r.randint(1, 4), r.randint(-6, 6), r.randint(-9, 9); t0 = r.randint(1, 6)
        return short('Chất điểm chuyển động theo phương trình \\(s(t)=%s\\) (mét, giây). Tính gia tốc (m/s\\(^2\\)) tại \\(t=%d\\).' % (poly([a, b, c, 0], 't'), t0), 6 * a * t0 + 2 * b, '\\(a(t)=%s\\).' % poly([6 * a, 2 * b], 't'), 'TH')

    def iii3(r):
        n_ = r.randint(3, 6); x0 = r.randint(-2, 2)
        return short('Cho \\(f(x)=x^{%d}\\). Tính \\(f\'\'(%d)\\).' % (n_, x0), n_ * (n_ - 1) * x0 ** (n_ - 2), ("\\(f''(x)=%dx^{%d}\\)." % (n_ * (n_ - 1), n_ - 2)).replace('x^{1}', 'x'), 'TH')

    def iii4(r):
        x0 = nz(r, -4, 4); k = nz(r, -6, 6)
        return sa('Cho \\(f(x)=\\dfrac{%d}{x}\\). Tính \\(f\'\'(%d)\\).' % (k, x0), F(2 * k, x0 ** 3), "\\(f''(x)=\\dfrac{%d}{x^3}\\)." % (2 * k), 'TH')

    def iii5(r):
        a, b = r.randint(1, 3), r.randint(-9, -1); c = r.randint(0, 9);
        t = F(-b, 3 * a)
        v = 3 * a * t * t + 2 * b * t + c
        return sa('Chất điểm chuyển động theo phương trình \\(s(t)=%s\\) (mét, giây). Tính vận tốc (m/s) tại thời điểm gia tốc bằng 0.' % poly([a, b, c, 0], 't'), v,
                  "\\(s''=0\\Leftrightarrow t=%s\\); \\(v=s'(%s)\\)." % (num(t), num(t)), 'VD')

    def iii6(r):
        k = r.randint(2, 6); a = nz(r, -4, 4)
        return short('Cho \\(f(x)=%s\\sin %dx\\). Tính \\(f\'\'(x)+%df(x)\\) tại \\(x=\\dfrac{\\pi}{%d}\\).' % ('' if a == 1 else '-' if a == -1 else a, k, k * k, 2 * k), 0,
                     "\\(f''(x)=-%d f(x)\\) nên biểu thức luôn bằng 0." % (k * k), 'VD') if TF(r) else short(
            'Cho \\(f(x)=%s\\cos %dx\\). Tính \\(f\'\'(0)\\).' % ('' if a == 1 else '-' if a == -1 else a, k), -a * k * k, "\\(f''(x)=%d\\cos %dx\\)." % (-a * k * k, k), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
