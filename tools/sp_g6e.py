# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 6. Phân số (Bài 23–27).
Bám theo TLTA Toán 6 (2026), Lesson 23–27. Phân số viết \\dfrac; kết quả ở dạng tối giản, mẫu dương; hỗn số dương;
phép chia Mức 1 “:”, Mức 2–3 “÷”; tiền VND, tách nhóm 3 chữ số bằng dấu cách."""
import math
from fractions import Fraction as Fr
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ
from sp_g6 import G, P

def F(x):
    """Giá trị phân số (Fraction/int) → TeX tối giản, mẫu dương."""
    x = Fr(x)
    if x.denominator == 1: return str(x.numerator)
    return ('-' if x < 0 else '') + '\\dfrac{%d}{%d}' % (abs(x.numerator), x.denominator)
def FR(p, q):
    """Viết nguyên dạng p/q (chưa rút gọn), cho phép tử/mẫu âm."""
    return '\\dfrac{%d}{%d}' % (p, q)
def FP(x):
    """Phân số trong biểu thức: số âm đặt trong ngoặc."""
    s = F(x); return '\\left(%s\\right)' % s if Fr(x) < 0 else s
def MX(x):
    """Hỗn số dương."""
    x = Fr(x); w = x.numerator // x.denominator; r = x - w
    return F(x) if w == 0 or r == 0 else '%d\\dfrac{%d}{%d}' % (w, r.numerator, r.denominator)
def rfr(r, lo=1, hi=12, neg=True, proper=False):
    while True:
        q = r.randint(2, hi); p = r.randint(lo, hi if not proper else q - 1)
        if math.gcd(p, q) == 1 and p != q:
            return Fr(p * (PICK(r, [1, -1]) if neg else 1), q)
def opts(good, cands, n=3):
    out = []
    for c in cands:
        c = Fr(c)
        if c != good and c not in out: out.append(c)
    return out[:n] if len(out) >= n else out

# =====================================================================================================
# BÀI 23. MỞ RỘNG PHÂN SỐ. PHÂN SỐ BẰNG NHAU
# =====================================================================================================
def b23_parts(r, lv):
    p, q = r.randint(-15, 15), r.randint(2, 20)
    if p == 0: raise AssertionError
    k = PICK(r, ['num', 'den', 'div'])
    if k == 'num': return Q4('What is the numerator of \\(%s\\)?' % FR(p, q), 'Tử số của phân số \\(%s\\) là' % FR(p, q), str(p), [str(q), str(-p), str(p + q)], 'The numerator is written above the bar.', 'Tử số viết trên gạch ngang.')
    if k == 'den': return Q4('What is the denominator of \\(%s\\)?' % FR(p, q), 'Mẫu số của phân số \\(%s\\) là' % FR(p, q), str(q), [str(p), str(-q), str(q - p) if q - p not in (q, p) else str(q + 1)], 'The denominator is written below the bar.', 'Mẫu số viết dưới gạch ngang.')
    return Q4('Write the quotient \\(%d\\div %d\\) as a fraction.' % (p, q) if p > 0 else 'Write the quotient \\((%d)\\div %d\\) as a fraction.' % (p, q), ('Viết thương \\(%d:%d\\) dưới dạng phân số.' % (p, q)) if p > 0 else 'Viết thương \\((%d):%d\\) dưới dạng phân số.' % (p, q),
              FR(p, q), [FR(q, p), FR(-p, q), FR(p, -q) if False else FR(q, -p)], '\\(a\\div b=\\dfrac{a}{b}\\) (\\(b\\ne 0\\)).', '\\(a:b=\\dfrac{a}{b}\\) (\\(b\\ne 0\\)).')

def b23_equiv(r, lv):
    x = rfr(r, 1, 9); k = r.randint(2, 6); a, b = x.numerator * k, x.denominator * k
    if PICK(r, [0, 1]): a, b = -a, -b
    good = FR(a, b)
    bads = [FR(a + 1, b), FR(-a, b), FR(b, a), FR(a, b + k)]
    return Q4('Which fraction is equivalent to \\(%s\\)?' % F(x), 'Phân số nào bằng phân số \\(%s\\)?' % F(x), good, bads[:3] if a != -a else bads,
              'Multiply the numerator and the denominator by %d: \\(%s\\).' % (k if a * x.numerator > 0 else -k, good), 'Nhân cả tử và mẫu với %d: \\(%s\\).' % (k if a * x.numerator > 0 else -k, good))

def b23_simplify(r, lv):
    x = rfr(r, 1, 11); k = r.randint(2, 9); p, q = x.numerator * k, x.denominator * k
    if PICK(r, [0, 1]): p, q = -p, -q
    v = Fr(p, q)
    return Q4('Write \\(%s\\) in its simplest form.' % FR(p, q), 'Rút gọn phân số \\(%s\\) về phân số tối giản.' % FR(p, q), F(v), [F(z) for z in opts(v, [-v, Fr(p // 2 if p % 2 == 0 else p, q // 2 if q % 2 == 0 else q + 1), 1 / v if v else 2, v + 1, v * 2])],
              'Divide the numerator and the denominator by their GCF %d%s.' % (k, ' (and make the denominator positive)' if q < 0 else ''), 'Chia cả tử và mẫu cho ƯCLN của chúng là %d%s.' % (k, ' (và đưa mẫu về số dương)' if q < 0 else ''))

def b23_cross(r, lv):
    x = rfr(r, 1, 9); k1, k2 = r.sample(range(2, 7), 2); a, b = x.numerator * k1, x.denominator * k1; c, d = x.numerator * k2, -x.denominator * k2 if PICK(r, [0, 1]) else x.denominator * k2
    if d < 0: c = -c
    ok = r.random() < .5
    if not ok: c += PICK(r, [1, -1])
    if c == 0: raise AssertionError
    eq = a * d == b * c
    return Q4('Are \\(%s\\) and \\(%s\\) equivalent?' % (FR(a, b), FR(c, d)), 'Hai phân số \\(%s\\) và \\(%s\\) có bằng nhau không?' % (FR(a, b), FR(c, d)),
              tx('Yes, because %s' % ('\\(%d\\cdot %s=%d\\cdot %s\\)' % (a, '(%d)' % d if d < 0 else d, b, '(%d)' % c if c < 0 else c)), 'Có, vì \\(%d\\cdot %s=%d\\cdot %s\\)' % (a, '(%d)' % d if d < 0 else d, b, '(%d)' % c if c < 0 else c)) if eq else
              tx('No, because %s' % ('\\(%d\\cdot %s\\ne %d\\cdot %s\\)' % (a, '(%d)' % d if d < 0 else d, b, '(%d)' % c if c < 0 else c)), 'Không, vì \\(%d\\cdot %s\\ne %d\\cdot %s\\)' % (a, '(%d)' % d if d < 0 else d, b, '(%d)' % c if c < 0 else c)),
              [tx('Yes, because %d = %d' % (a, c) if eq else 'Yes, because the cross products are equal', 'Có, vì %d = %d' % (a, c) if eq else 'Có, vì hai tích chéo bằng nhau') if not eq else tx('No, because their numerators are different', 'Không, vì hai tử số khác nhau'),
               tx('No, because their denominators are different', 'Không, vì hai mẫu số khác nhau') if eq else tx('Yes, because both are fractions', 'Có, vì cả hai đều là phân số'), tx('It cannot be decided', 'Không xác định được')],
              'Compare the cross products \\(a\\cdot d\\) and \\(b\\cdot c\\): \\(%d\\) and \\(%d\\).' % (a * d, b * c), 'So sánh hai tích chéo \\(a\\cdot d\\) và \\(b\\cdot c\\): \\(%d\\) và \\(%d\\).' % (a * d, b * c))

def b23_findx(r, lv):
    x = rfr(r, 1, 9); k = r.randint(2, 8); a, b = x.numerator, x.denominator; k2 = PICK(r, [k, -k]); w = PICK(r, ['num', 'den'])
    if w == 'num': e = '\\dfrac{x}{%d}=%s' % (b * k2, F(x)) if b * k2 > 0 else '\\dfrac{x}{%d}=%s' % (b * k2, F(x)); ans = a * k2
    else:
        if a * k2 == 0: raise AssertionError
        e = '%s=\\dfrac{%d}{x}' % (F(x), a * k2); ans = b * k2
    return Q4('Find the integer \\(x\\): \\(%s\\).' % e, 'Tìm số nguyên \\(x\\), biết \\(%s\\).' % e, 'x=%d' % ans, ['x=%d' % v for v in [-ans, ans + k, a * b * k if a * b * k not in (ans, -ans) else ans + 1]],
              'Use equal cross products: \\(x=%d\\).' % ans, 'Dùng tích chéo bằng nhau: \\(x=%d\\).' % ans)

def b23_part(r, lv):
    k = PICK(r, ['pens', 'books', 'class'])
    if k == 'pens':
        n = r.randint(7, 24); a = r.randint(2, n - 2); col = PICK(r, [('red', 'đỏ', 'blue', 'xanh'), ('black', 'đen', 'green', 'xanh lá')])
        v = Fr(n - a, n)
        return Q4('A box has %d pens: %d are %s and the rest are %s. What fraction of the pens are %s?' % (n, a, col[0], col[2], col[2]), 'Một hộp có %d cây bút, trong đó %d cây màu %s, còn lại màu %s. Số bút màu %s chiếm bao nhiêu phần số bút trong hộp?' % (n, a, col[1], col[3], col[3]),
                  F(v), [F(z) for z in opts(v, [Fr(a, n), Fr(n - a, a), Fr(a, n - a), Fr(n, n - a)])], '\\(%d-%d=%d\\) %s pens out of %d: \\(%s\\).' % (n, a, n - a, col[2], n, F(v)), '\\(%d-%d=%d\\) bút màu %s trên %d bút: \\(%s\\).' % (n, a, n - a, col[3], n, F(v)))
    if k == 'books':
        m, s = 10 * r.randint(3, 20), 10 * r.randint(2, 15); v = Fr(s, m + s)
        return Q4('A library has %d math books and %d science books. What fraction of these books are science books (in simplest form)?' % (m, s), 'Thư viện có %d quyển sách toán và %d quyển sách khoa học. Sách khoa học chiếm bao nhiêu phần số sách đó (viết dạng tối giản)?' % (m, s),
                  F(v), [F(z) for z in opts(v, [Fr(s, m), Fr(m, m + s), Fr(m, s)])], '\\(\\dfrac{%d}{%d+%d}=\\dfrac{%d}{%d}=%s\\).' % (s, m, s, s, m + s, F(v)), '\\(\\dfrac{%d}{%d+%d}=\\dfrac{%d}{%d}=%s\\).' % (s, m, s, s, m + s, F(v)))
    n = r.randint(30, 45); g = r.randint(10, n - 10); v = Fr(n - g, n)
    return Q4('Class 6%s has %d students, %d of them are girls. What fraction of the class are boys?' % (PICK(r, 'ABCDE'), n, g), 'Lớp 6%s có %d học sinh, trong đó có %d bạn nữ. Số bạn nam chiếm bao nhiêu phần số học sinh của lớp?' % (PICK(r, 'ABCDE'), n, g),
              F(v), [F(z) for z in opts(v, [Fr(g, n), Fr(n - g, g), Fr(g, n - g)])], 'Boys: \\(%d-%d=%d\\); fraction \\(%s\\).' % (n, g, n - g, F(v)), 'Số bạn nam: \\(%d-%d=%d\\); chiếm \\(%s\\).' % (n, g, n - g, F(v)))

def b23_think(r, lv):
    x = rfr(r, 1, 9, neg=False, proper=True); a, b = x.numerator, x.denominator
    k = r.randint(4, 9); lo = a * k - r.randint(1, a); hi = b * k + r.randint(1, b)
    ks = [j for j in range(1, 30) if a * j > lo and b * j < hi]
    if len(ks) != 1: raise AssertionError
    nm = PICK(r, NAMES)
    return Q4('%s thinks of a fraction equivalent to \\(%s\\). Its numerator is greater than %d and its denominator is less than %d. Which fraction is it?' % (nm, F(x), lo, hi),
              'Bạn %s nghĩ một phân số bằng \\(%s\\), có tử số lớn hơn %d và mẫu số nhỏ hơn %d. Đó là phân số nào?' % (nm, F(x), lo, hi),
              FR(a * k, b * k), [FR(a * (k - 1), b * (k - 1)), FR(a * (k + 1), b * (k + 1)), FR(a * k + 1, b * k)], 'Fractions \\(\\dfrac{%dk}{%dk}\\): only \\(k=%d\\) fits.' % (a, b, k), 'Các phân số \\(\\dfrac{%dk}{%dk}\\): chỉ \\(k=%d\\) thỏa mãn.' % (a, b, k))

TF23 = [('The denominator of a fraction can be 0.', 'Mẫu số của phân số có thể bằng 0.', False), ('\\(\\dfrac{a}{b}=\\dfrac{c}{d}\\) if \\(a\\cdot d=b\\cdot c\\).', '\\(\\dfrac{a}{b}=\\dfrac{c}{d}\\) nếu \\(a\\cdot d=b\\cdot c\\).', True),
        ('\\(\\dfrac{3}{-4}=\\dfrac{-3}{4}\\).', '\\(\\dfrac{3}{-4}=\\dfrac{-3}{4}\\).', True), ('Every integer \\(n\\) can be written as the fraction \\(\\dfrac{n}{1}\\).', 'Mọi số nguyên \\(n\\) đều viết được dưới dạng phân số \\(\\dfrac{n}{1}\\).', True),
        ('In the fraction \\(\\dfrac{3}{8}\\), the number 8 is the numerator.', 'Trong phân số \\(\\dfrac{3}{8}\\), số 8 là tử số.', False), ('\\(\\dfrac{-2}{-5}\\) is a negative fraction.', '\\(\\dfrac{-2}{-5}\\) là phân số âm.', False)]

def b23_tf_calc(r, lv):
    x = rfr(r, 1, 9); k = r.randint(2, 6); ok = r.random() < .5; p, q = x.numerator * k, x.denominator * k
    if not ok: p += 1
    return dict(en='\\(%s=%s\\).' % (F(x), FR(p, q)), vi='\\(%s=%s\\).' % (F(x), FR(p, q)), ans=ok, ee='Cross products: \\(%d\\cdot %d\\) and \\(%d\\cdot %d\\).' % (x.numerator, q, x.denominator, p),
                ev='Tích chéo: \\(%d\\cdot %d\\) và \\(%d\\cdot %d\\).' % (x.numerator, q, x.denominator, p))

def b23_short(r, lv):
    q = b23_findx(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('=')[1], ee=q['ee'], ev=q['ev'], hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

def b23_short2(r, lv):
    x = rfr(r, 1, 11, neg=False); k = r.randint(2, 9)
    return dict(en='The fraction \\(%s\\) in simplest form is \\(\\dfrac{a}{%d}\\). Find \\(a\\).' % (FR(x.numerator * k, x.denominator * k), x.denominator), vi='Phân số tối giản bằng \\(%s\\) có dạng \\(\\dfrac{a}{%d}\\). Tìm \\(a\\).' % (FR(x.numerator * k, x.denominator * k), x.denominator),
                key=str(x.numerator), ee='Divide by %d: \\(%s\\).' % (k, F(x)), ev='Chia cả tử và mẫu cho %d: \\(%s\\).' % (k, F(x)))

L23_GROUPS = [[('mcq', b23_parts), ('mcq', b23_equiv), ('mcq', b23_parts)], [('tf', TFQ(TF23)), ('tf', b23_tf_calc)], [('short', b23_short), ('short', b23_short2)],
              [('mcq', b23_equiv), ('mcq', b23_simplify), ('mcq', b23_cross)], [('mcq', b23_simplify), ('mcq', b23_findx), ('mcq', b23_cross)],
              [('mcq', b23_findx), ('mcq', b23_part), ('mcq', b23_simplify)], [('mcq', b23_part), ('mcq', b23_think), ('mcq', b23_part)]]

# =====================================================================================================
# BÀI 24. SO SÁNH PHÂN SỐ. HỖN SỐ DƯƠNG
# =====================================================================================================
def _cmp(a, b): return '\\lt ' if a < b else ('\\gt ' if a > b else '=')
def b24_compare(r, lv):
    while True:
        a, b = rfr(r, 1, 12), rfr(r, 1, 12)
        if a != b and a.denominator != b.denominator or r.random() < .3 and a != b: break
    s = _cmp(a, b)
    common = a.denominator * b.denominator // math.gcd(a.denominator, b.denominator)
    return Q4('Compare \\(%s\\) and \\(%s\\).' % (F(a), F(b)), 'So sánh \\(%s\\) và \\(%s\\).' % (F(a), F(b)), '%s%s%s' % (F(a), s, F(b)), ['%s%s%s' % (F(a), t, F(b)) for t in ['\\lt ', '\\gt ', '='] if t != s] + ['%s%s%s' % (F(-a), s, F(-b))],
              'Common denominator %d: \\(%s\\) and \\(%s\\).' % (common, FR(a.numerator * common // a.denominator, common), FR(b.numerator * common // b.denominator, common)),
              'Mẫu chung %d: \\(%s\\) và \\(%s\\).' % (common, FR(a.numerator * common // a.denominator, common), FR(b.numerator * common // b.denominator, common)))

def b24_order(r, lv):
    xs = []
    while len(xs) < 3:
        x = rfr(r, 1, 12, neg=r.random() < .4)
        if x not in xs: xs.append(x)
    k = PICK(r, ['inc', 'dec']); o = sorted(xs, reverse=(k == 'dec'))
    f = lambda L: '; '.join(F(v) for v in L)
    return Q4('Arrange \\(%s\\) in %s order.' % (f(xs), 'increasing' if k == 'inc' else 'decreasing'), 'Sắp xếp các phân số \\(%s\\) theo thứ tự %s.' % (f(xs), 'tăng dần' if k == 'inc' else 'giảm dần'),
              f(o), [f(sorted(xs, reverse=(k != 'dec'))), f([o[1], o[0], o[2]]), f([o[0], o[2], o[1]])], 'Write them with a common denominator and compare the numerators.', 'Quy đồng mẫu rồi so sánh các tử số.')

def b24_tomixed(r, lv):
    q = r.randint(2, 12); w = r.randint(1, 9); p = r.randint(1, q - 1)
    if math.gcd(p, q) != 1: raise AssertionError
    n = w * q + p
    return Q4('Write \\(%s\\) as a mixed number.' % FR(n, q), 'Viết phân số \\(%s\\) dưới dạng hỗn số.' % FR(n, q), '%d\\dfrac{%d}{%d}' % (w, p, q),
              ['%d\\dfrac{%d}{%d}' % (w + 1, p, q), '%d\\dfrac{%d}{%d}' % (w, p, n), '%d\\dfrac{%d}{%d}' % (p, w, q) if w < q and w != p else '%d\\dfrac{%d}{%d}' % (w - 1 if w > 1 else w + 2, p, q)],
              '\\(%d\\div %d=%d\\) remainder %d.' % (n, q, w, p), '\\(%d:%d=%d\\) dư %d.' % (n, q, w, p))

def b24_toimp(r, lv):
    q = r.randint(2, 12); w = r.randint(1, 9); p = r.randint(1, q - 1)
    if math.gcd(p, q) != 1: raise AssertionError
    n = w * q + p
    return Q4('Write \\(%d\\dfrac{%d}{%d}\\) as a fraction.' % (w, p, q), 'Viết hỗn số \\(%d\\dfrac{%d}{%d}\\) dưới dạng phân số.' % (w, p, q), FR(n, q), [FR(w * p + q, q), FR(w + p, q), FR(n, w)],
              '\\(%d\\cdot %d+%d=%d\\).' % (w, q, p, n), '\\(%d\\cdot %d+%d=%d\\).' % (w, q, p, n))

def b24_bench(r, lv):
    k = PICK(r, ['0', '1'])
    if k == '0':
        a = Fr(-r.randint(1, 40), r.randint(41, 90)); b = Fr(r.randint(1, 40), r.randint(41, 90)); h = ('\\(%s\\lt 0\\lt %s\\).' % (F(a), F(b)),) * 2
    else:
        q1 = r.randint(10, 40); a = Fr(q1 - r.randint(1, 5), q1); q2 = r.randint(10, 40); b = Fr(q2 + r.randint(1, 9), q2); h = ('\\(%s\\lt 1\\lt %s\\).' % (F(a), F(b)),) * 2
    if r.random() < .5: a, b = b, a
    s = _cmp(a, b)
    return Q4('Use a benchmark to compare \\(%s\\) and \\(%s\\).' % (F(a), F(b)), 'Dùng số trung gian để so sánh \\(%s\\) và \\(%s\\).' % (F(a), F(b)), '%s%s%s' % (F(a), s, F(b)), ['%s%s%s' % (F(a), t, F(b)) for t in ['\\lt ', '\\gt ', '='] if t != s] + ['%s%s%s' % (F(a), '\\ge ' if s == '\\lt ' else '\\le ', F(b))],
              'Benchmark %s: ' % k + h[0], 'Số trung gian %s: ' % k + h[1])

def b24_cake(r, lv):
    n, s = r.randint(3, 8), PICK(r, [6, 8, 10, 12]); left = r.randint(1, s - 1); eaten = Fr(n * s - left, s); nm = PICK(r, NAMES)
    return Q4('%s made %d cakes and cut each into %d equal pieces. %d pieces were not eaten. How many cakes were eaten (as a mixed number)?' % (nm, n, s, left), 'Bạn %s làm %d chiếc bánh, mỗi chiếc cắt thành %d phần bằng nhau. Còn %d phần chưa ăn. Số bánh đã ăn là bao nhiêu (viết dưới dạng hỗn số)?' % (nm, n, s, left),
              MX(eaten), [MX(z) for z in opts(eaten, [Fr(left, s), eaten - 1, Fr(n * s - left, s * 2) + 1, eaten + Fr(1, s)])], '\\(%d\\cdot %d-%d=%d\\) pieces: \\(%s=%s\\).' % (n, s, left, n * s - left, FR(n * s - left, s), MX(eaten)),
              '\\(%d\\cdot %d-%d=%d\\) phần: \\(%s=%s\\).' % (n, s, left, n * s - left, FR(n * s - left, s), MX(eaten)))

def b24_carpet(r, lv):
    while True:
        a = Fr(r.randint(5, 30), r.randint(2, 6)); b = Fr(r.randint(5, 30), r.randint(2, 7))
        if a != b and a.denominator > 1 and b.denominator > 1 and a > 1 and b > 1: break
    ob = PICK(r, [('pieces of carpet', 'tấm thảm', 'm'), ('ribbons', 'dải ruy băng', 'm'), ('pipes', 'đoạn ống nước', 'm')]); nm = PICK(r, NAMES)
    g = 'first' if a > b else 'second'
    return Q4('%s has two %s: the first is \\(%s\\) m long, the second \\(%s\\) m long. Which one is longer?' % (nm, ob[0], MX(a), F(b)), 'Bạn %s có hai %s: tấm thứ nhất dài \\(%s\\) m, tấm thứ hai dài \\(%s\\) m. Tấm nào dài hơn?'.replace('tấm', 'cái' if ob[1] != 'tấm thảm' else 'tấm') % (nm, ob[1], MX(a), F(b)),
              tx('the %s one' % g, 'cái thứ nhất' if g == 'first' else 'cái thứ hai'), [tx('the %s one' % ('second' if g == 'first' else 'first'), 'cái thứ hai' if g == 'first' else 'cái thứ nhất'), tx('they are equally long', 'hai cái dài bằng nhau'), tx('it cannot be decided', 'không so sánh được')],
              '\\(%s=%s\\); compare with \\(%s\\).' % (MX(a), F(a), F(b)), '\\(%s=%s\\); so sánh với \\(%s\\).' % (MX(a), F(a), F(b)))

TF24 = [('\\(\\dfrac{-3}{5}\\lt \\dfrac{1}{5}\\).', '\\(\\dfrac{-3}{5}\\lt \\dfrac{1}{5}\\).', True), ('Every negative fraction is less than every positive fraction.', 'Mọi phân số âm đều nhỏ hơn mọi phân số dương.', True),
        ('\\(2\\dfrac{1}{3}=\\dfrac{7}{3}\\).', '\\(2\\dfrac{1}{3}=\\dfrac{7}{3}\\).', True), ('\\(\\dfrac{8}{9}\\gt 1\\).', '\\(\\dfrac{8}{9}\\gt 1\\).', False),
        ('Of two fractions with the same positive denominator, the one with the greater numerator is greater.', 'Trong hai phân số có cùng mẫu dương, phân số nào có tử lớn hơn thì lớn hơn.', True), ('\\(\\dfrac{1}{3}\\gt \\dfrac{1}{2}\\).', '\\(\\dfrac{1}{3}\\gt \\dfrac{1}{2}\\).', False)]

def b24_tf_calc(r, lv):
    a, b = rfr(r, 1, 10), rfr(r, 1, 10)
    if a == b: raise AssertionError
    ok = r.random() < .5; s = _cmp(a, b) if ok else ('\\gt ' if a < b else '\\lt ')
    return dict(en='\\(%s%s%s\\).' % (F(a), s, F(b)), vi='\\(%s%s%s\\).' % (F(a), s, F(b)), ans=ok, ee='\\(%s%s%s\\).' % (F(a), _cmp(a, b), F(b)), ev='\\(%s%s%s\\).' % (F(a), _cmp(a, b), F(b)))

def b24_short(r, lv):
    q = r.randint(2, 12); w = r.randint(1, 9); p = r.randint(1, q - 1)
    if math.gcd(p, q) != 1: raise AssertionError
    return dict(en='Write \\(%d\\dfrac{%d}{%d}=\\dfrac{a}{%d}\\). Find \\(a\\).' % (w, p, q, q), vi='Viết \\(%d\\dfrac{%d}{%d}=\\dfrac{a}{%d}\\). Tìm \\(a\\).' % (w, p, q, q), key=str(w * q + p), ee='\\(%d\\cdot %d+%d=%d\\).' % (w, q, p, w * q + p), ev='\\(%d\\cdot %d+%d=%d\\).' % (w, q, p, w * q + p))

def b24_short2(r, lv):
    q = r.randint(3, 12); w = r.randint(2, 9); p = r.randint(1, q - 1); n = w * q + p
    return dict(en='\\(%s\\) is written as a mixed number. What is its whole-number part?' % FR(n, q), vi='Viết \\(%s\\) dưới dạng hỗn số. Phần nguyên của hỗn số đó là bao nhiêu?' % FR(n, q), key=str(w),
                ee='\\(%d\\div %d=%d\\) remainder %d.' % (n, q, w, p), ev='\\(%d:%d=%d\\) dư %d.' % (n, q, w, p))

L24_GROUPS = [[('mcq', b24_compare), ('mcq', b24_tomixed), ('mcq', b24_toimp)], [('tf', TFQ(TF24)), ('tf', b24_tf_calc)], [('short', b24_short), ('short', b24_short2)],
              [('mcq', b24_compare), ('mcq', b24_toimp), ('mcq', b24_tomixed)], [('mcq', b24_order), ('mcq', b24_bench), ('mcq', b24_compare)],
              [('mcq', b24_bench), ('mcq', b24_order), ('mcq', b24_cake)], [('mcq', b24_cake), ('mcq', b24_carpet), ('mcq', b24_order)]]

# =====================================================================================================
# BÀI 25. PHÉP CỘNG VÀ PHÉP TRỪ PHÂN SỐ
# =====================================================================================================
def b25_add(r, lv):
    a, b = rfr(r, 1, 10), rfr(r, 1, 10); k = PICK(r, ['+', '-']); v = a + b if k == '+' else a - b
    if k == '+' and PICK(r, [0, 1]): b = Fr(r.randint(-12, 12), a.denominator); v = a + b
    if b == 0: raise AssertionError
    wrong = Fr(a.numerator + (b.numerator if k == '+' else -b.numerator), a.denominator + b.denominator)
    return Q4('Calculate \\(%s%s%s\\) (simplest form).' % (F(a), k, FP(b)), 'Tính \\(%s%s%s\\) (kết quả tối giản).' % (F(a), k, FP(b)), F(v), [F(z) for z in opts(v, [wrong, -v, a - b if k == '+' else a + b, v + 1])],
              'Common denominator, then %s the numerators: \\(%s\\).' % ('add' if k == '+' else 'subtract', F(v)), 'Quy đồng mẫu rồi %s các tử: \\(%s\\).' % ('cộng' if k == '+' else 'trừ', F(v)))

def b25_opp(r, lv):
    x = rfr(r, 1, 15); k = PICK(r, ['plain', 'negden'])
    shown = FR(x.numerator, x.denominator) if k == 'plain' else FR(-x.numerator, -x.denominator)
    return Q4('What is the opposite number of \\(%s\\)?' % shown, 'Số đối của \\(%s\\) là' % shown, F(-x), [F(x), F(1 / x), F(-1 / x)], 'The sum of opposite numbers is 0: \\(%s+%s=0\\).' % (F(x), FP(-x)), 'Tổng hai số đối bằng 0: \\(%s+%s=0\\).' % (F(x), FP(-x)))

def b25_group(r, lv):
    d1, d2 = r.sample([3, 5, 7, 9, 11, 13], 2); a, c = r.randint(1, 8), r.randint(1, 8); b = r.randint(1, 12)
    if math.gcd(b, d2) != 1 or a == c: raise AssertionError
    x1, x2, y = Fr(-a, d1), Fr(-(d1 - a) if d1 > a else -c, d1), Fr(b, d2)
    if d1 <= a: raise AssertionError
    v = x1 + x2 + y
    e = '%s+%s-%s' % (FR(-a, d1), F(y), F(-x2))
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, F(v), [F(z) for z in opts(v, [-v, y, y - x1 - x2, v + 1])],
              'Group the fractions with denominator %d: \\(\\left(%s-%s\\right)+%s=-1+%s=%s\\).' % (d1, FR(-a, d1), F(-x2), F(y), F(y), F(v)), 'Nhóm các phân số có mẫu %d: \\(\\left(%s-%s\\right)+%s=-1+%s=%s\\).' % (d1, FR(-a, d1), F(-x2), F(y), F(y), F(v)))

def b25_findx(r, lv):
    a, b = rfr(r, 1, 9), rfr(r, 1, 9); k = PICK(r, ['+', '-']); x = b - a if k == '+' else b + a
    e = 'x%s%s=%s' % (k, FP(a), F(b))
    return Q4('Find \\(x\\): \\(%s\\).' % e, 'Tìm \\(x\\), biết \\(%s\\).' % e, 'x=%s' % F(x), ['x=%s' % F(z) for z in opts(x, [b + a if k == '+' else b - a, -x, a - b])],
              '\\(x=%s\\).' % F(x), '\\(x=%s\\).' % F(x))

def b25_garden(r, lv):
    a, b = rfr(r, 1, 6, neg=False, proper=True), rfr(r, 1, 8, neg=False, proper=True)
    if a + b >= 1 or a.denominator == b.denominator: raise AssertionError
    k = PICK(r, ['total', 'rest']); v = a + b if k == 'total' else 1 - a - b
    c = PICK(r, [('tomatoes', 'cà chua', 'carrots', 'cà rốt'), ('cabbages', 'bắp cải', 'beans', 'đậu'), ('flowers', 'hoa', 'herbs', 'rau thơm')])
    return Q4('In a school garden, \\(%s\\) of the area is for %s and \\(%s\\) for %s. What fraction of the garden is %s?' % (F(a), c[0], F(b), c[2], 'used for these two crops' if k == 'total' else 'left for other plants'),
              'Trong vườn trường, \\(%s\\) diện tích trồng %s, \\(%s\\) diện tích trồng %s. %s chiếm bao nhiêu phần diện tích vườn?' % (F(a), c[1], F(b), c[3], 'Hai loại cây đó' if k == 'total' else 'Phần còn lại để trồng cây khác'),
              F(v), [F(z) for z in opts(v, [a + b if k == 'rest' else 1 - a - b, Fr(a.numerator + b.numerator, a.denominator + b.denominator), a * b, v + Fr(1, a.denominator * b.denominator)])],
              '\\(%s\\).' % ('%s+%s=%s' % (F(a), F(b), F(v)) if k == 'total' else '1-%s-%s=%s' % (F(a), F(b), F(v))), '\\(%s\\).' % ('%s+%s=%s' % (F(a), F(b), F(v)) if k == 'total' else '1-%s-%s=%s' % (F(a), F(b), F(v))))

def b25_wood(r, lv):
    L = r.randint(2, 6); a, b = rfr(r, 1, 9, neg=False), rfr(r, 1, 9, neg=False); v = L - a - b; nm = PICK(r, NAMES)
    if v <= 0 or a.denominator == b.denominator: raise AssertionError
    return Q4('%s has a %d m piece of wood and cuts off two pieces of \\(%s\\) m and \\(%s\\) m. How long is the piece left?' % (nm, L, F(a), F(b)), 'Bạn %s có một thanh gỗ dài %d m, cắt đi hai đoạn dài \\(%s\\) m và \\(%s\\) m. Đoạn còn lại dài bao nhiêu mét?' % (nm, L, F(a), F(b)),
              '%s\\text{ m}' % F(v), ['%s\\text{ m}' % F(z) for z in opts(v, [L - a + b, a + b, L - (a - b) if a > b else L - b + a, v + 1])], '\\(%d-%s-%s=%s\\).' % (L, F(a), F(b), F(v)), '\\(%d-%s-%s=%s\\).' % (L, F(a), F(b), F(v)))

TF25 = [('To add fractions with the same denominator, add the numerators and keep the denominator.', 'Muốn cộng hai phân số cùng mẫu, ta cộng các tử và giữ nguyên mẫu.', True), ('\\(\\dfrac{1}{2}+\\dfrac{1}{3}=\\dfrac{2}{5}\\).', '\\(\\dfrac{1}{2}+\\dfrac{1}{3}=\\dfrac{2}{5}\\).', False),
        ('The sum of two opposite fractions is 0.', 'Tổng của hai phân số đối nhau bằng 0.', True), ('\\(\\dfrac{a}{b}-\\dfrac{c}{d}=\\dfrac{a}{b}+\\left(-\\dfrac{c}{d}\\right)\\).', '\\(\\dfrac{a}{b}-\\dfrac{c}{d}=\\dfrac{a}{b}+\\left(-\\dfrac{c}{d}\\right)\\).', True),
        ('The opposite number of \\(-\\dfrac{3}{7}\\) is \\(-\\dfrac{7}{3}\\).', 'Số đối của \\(-\\dfrac{3}{7}\\) là \\(-\\dfrac{7}{3}\\).', False)]

def b25_tf_calc(r, lv):
    a, b = rfr(r, 1, 9), rfr(r, 1, 9); ok = r.random() < .5; v = a + b; w = v if ok else Fr(a.numerator + b.numerator, a.denominator + b.denominator)
    if (w == v) != ok: raise AssertionError
    return dict(en='\\(%s+%s=%s\\).' % (F(a), FP(b), F(w)), vi='\\(%s+%s=%s\\).' % (F(a), FP(b), F(w)), ans=ok, ee='The sum is \\(%s\\).' % F(v), ev='Tổng bằng \\(%s\\).' % F(v))

def b25_short(r, lv):
    a, b = rfr(r, 1, 9), rfr(r, 1, 9); v = a + b; L = v.denominator
    return dict(en='\\(%s+%s=\\dfrac{a}{%d}\\) (simplest form, \\(a\\) is an integer). Find \\(a\\).' % (F(a), FP(b), L) if L > 1 else '\\(%s+%s\\) is an integer. Find it.' % (F(a), FP(b)),
                vi='\\(%s+%s=\\dfrac{a}{%d}\\) (tối giản, \\(a\\) là số nguyên). Tìm \\(a\\).' % (F(a), FP(b), L) if L > 1 else '\\(%s+%s\\) là một số nguyên. Tìm số đó.' % (F(a), FP(b)),
                key=str(v.numerator), ee='The sum is \\(%s\\).' % F(v), ev='Tổng bằng \\(%s\\).' % F(v), hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

def b25_short2(r, lv):
    x = rfr(r, 1, 9); y = -x
    return dict(en='\\(%s+\\dfrac{a}{%d}=0\\). Find the integer \\(a\\).' % (F(x), x.denominator), vi='\\(%s+\\dfrac{a}{%d}=0\\). Tìm số nguyên \\(a\\).' % (F(x), x.denominator), key=str(-x.numerator),
                ee='Opposite fractions: \\(a=%d\\).' % (-x.numerator), ev='Hai phân số đối nhau: \\(a=%d\\).' % (-x.numerator), hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

L25_GROUPS = [[('mcq', b25_add), ('mcq', b25_opp), ('mcq', b25_add)], [('tf', TFQ(TF25)), ('tf', b25_tf_calc)], [('short', b25_short), ('short', b25_short2)],
              [('mcq', b25_add), ('mcq', b25_opp), ('mcq', b25_add)], [('mcq', b25_group), ('mcq', b25_findx), ('mcq', b25_add)],
              [('mcq', b25_findx), ('mcq', b25_garden), ('mcq', b25_group)], [('mcq', b25_garden), ('mcq', b25_wood), ('mcq', b25_findx)]]

# =====================================================================================================
# BÀI 26. PHÉP NHÂN VÀ PHÉP CHIA PHÂN SỐ
# =====================================================================================================
def b26_mul(r, lv):
    a, b = rfr(r, 1, 16), rfr(r, 1, 16); v = a * b
    return Q4('Calculate \\(%s\\cdot %s\\) (simplest form).' % (F(a), FP(b)), 'Tính \\(%s\\cdot %s\\) (kết quả tối giản).' % (F(a), FP(b)), F(v), [F(z) for z in opts(v, [-v, a / b, Fr(a.numerator * b.denominator, a.denominator * b.numerator) if b else 1, a + b, v * 2])],
              'Multiply the numerators and the denominators (cancel first): \\(%s\\).' % F(v), 'Nhân tử với tử, mẫu với mẫu (rút gọn trước): \\(%s\\).' % F(v))

def b26_div(r, lv):
    a, b = rfr(r, 1, 12), rfr(r, 1, 12); v = a / b
    return Q4('Calculate \\(%s\\div %s\\) (simplest form).' % (F(a), FP(b)), 'Tính \\(%s:%s\\) (kết quả tối giản).' % (F(a), FP(b)), F(v), [F(z) for z in opts(v, [a * b, -v, b / a, v + 1])],
              'Multiply by the reciprocal: \\(%s\\cdot %s=%s\\).' % (F(a), FP(1 / b), F(v)), 'Nhân với số nghịch đảo: \\(%s\\cdot %s=%s\\).' % (F(a), FP(1 / b), F(v)))

def b26_recip(r, lv):
    k = PICK(r, ['frac', 'int', 'mixed'])
    if k == 'frac': x = rfr(r, 1, 15); sh = F(x)
    elif k == 'int': x = Fr(PICK(r, [-1, 1]) * r.randint(2, 15)); sh = str(x)
    else:
        q = r.randint(2, 9); w = r.randint(1, 5); p = r.randint(1, q - 1)
        if math.gcd(p, q) != 1: raise AssertionError
        x = w + Fr(p, q); sh = MX(x)
    return Q4('What is the reciprocal of \\(%s\\)?' % sh, 'Số nghịch đảo của \\(%s\\) là' % sh, F(1 / x), [F(z) for z in opts(1 / x, [-x, -1 / x, x])] + (['%d\\dfrac{%d}{%d}' % (x.numerator // x.denominator, x.denominator - (x.numerator % x.denominator), x.denominator)] if k == 'mixed' else []),
              'Their product is 1: \\(%s\\cdot %s=1\\).' % (FP(x), FP(1 / x)), 'Tích của chúng bằng 1: \\(%s\\cdot %s=1\\).' % (FP(x), FP(1 / x)))

def b26_dist(r, lv):
    a = rfr(r, 1, 9); d = r.randint(3, 13); b, c = Fr(r.randint(-12, 12), d), Fr(r.randint(-12, 12), d)
    if b == 0 or c == 0 or b + c == 0: raise AssertionError
    v = a * (b + c)
    e = '%s\\cdot %s+%s\\cdot %s' % (F(a), FP(b), FP(a), FP(c))
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, F(v), [F(z) for z in opts(v, [-v, a * b * c, a + b + c, a * (b - c)])],
              '\\(%s\\cdot\\left(%s+%s\\right)=%s\\cdot %s=%s\\).' % (F(a), F(b), FP(c), F(a), FP(b + c), F(v)), '\\(%s\\cdot\\left(%s+%s\\right)=%s\\cdot %s=%s\\).' % (F(a), F(b), FP(c), F(a), FP(b + c), F(v)))

def b26_area(r, lv):
    w, l = rfr(r, 3, 15, neg=False), rfr(r, 3, 15, neg=False); S = w * l
    if w == l or w <= 1 or l <= 1 or w >= l or S.denominator > 40: raise AssertionError
    return Q4('A rectangular garden has area \\(%s\\) m² and length \\(%s\\) m. What is its width?' % (F(S), F(l)), 'Một mảnh vườn hình chữ nhật có diện tích \\(%s\\) m², chiều dài \\(%s\\) m. Chiều rộng của mảnh vườn là' % (F(S), F(l)),
              '%s\\text{ m}' % F(w), ['%s\\text{ m}' % F(z) for z in opts(w, [S * l, 1 / w, S - l if S > l else l - S, w * 2])], 'width = area ÷ length: \\(%s\\div %s=%s\\).' % (F(S), F(l), F(w)), 'chiều rộng = diện tích : chiều dài: \\(%s:%s=%s\\).' % (F(S), F(l), F(w)))

def b26_cinema(r, lv):
    a, b = rfr(r, 1, 7, neg=False, proper=True), rfr(r, 1, 7, neg=False, proper=True); k = PICK(r, ['girls', 'boys']); v = a * b if k == 'girls' else a * (1 - b)
    return Q4('In a cinema, \\(%s\\) of the audience are children; \\(%s\\) of the children are girls. What fraction of the whole audience are %s?' % (F(a), F(b), 'girls' if k == 'girls' else 'boys (children)'),
              'Trong rạp chiếu phim, \\(%s\\) số khán giả là trẻ em; trong số trẻ em có \\(%s\\) là bé gái. %s chiếm bao nhiêu phần tổng số khán giả?' % (F(a), F(b), 'Số bé gái' if k == 'girls' else 'Số bé trai'),
              F(v), [F(z) for z in opts(v, [a * (1 - b) if k == 'girls' else a * b, a + b if a + b != v else v + Fr(1, 2), b, 1 - v])],
              '\\(%s\\cdot %s=%s\\).' % (F(a), F(b) if k == 'girls' else FP(1 - b), F(v)), '\\(%s\\cdot %s=%s\\).' % (F(a), F(b) if k == 'girls' else FP(1 - b), F(v)))

def b26_serv(r, lv):
    n = r.randint(2, 9); s = Fr(r.randint(1, 3), PICK(r, [2, 3, 4, 6]))
    if s >= 1 or (n / s).denominator != 1: raise AssertionError
    v = int(n / s); ob = PICK(r, [('cups of flour', 'cốc bột', 'cup servings', 'cốc'), ('liters of juice', 'lít nước cam', 'liter bottles', 'lít'), ('kilograms of rice', 'kg gạo', 'kg bags', 'kg')])
    return Q4('How many \\(%s\\)-%s can be made from %d %s?' % (F(s), ob[2], n, ob[0]), 'Từ %d %s chia được bao nhiêu phần, mỗi phần \\(%s\\) %s?' % (n, ob[1], F(s), ob[3]),
              str(v), [str(x) for x in [v + 1 if v + 1 != n else v + 2, n * s.numerator, v * 2] if str(x) != str(v)] + [str(n)], '\\(%d\\div %s=%d\\cdot %s=%d\\).' % (n, F(s), n, F(1 / s), v), '\\(%d:%s=%d\\cdot %s=%d\\).' % (n, F(s), n, F(1 / s), v))

TF26 = [('To multiply two fractions, multiply the numerators and multiply the denominators.', 'Muốn nhân hai phân số, ta nhân các tử với nhau và nhân các mẫu với nhau.', True), ('The reciprocal of \\(\\dfrac{3}{5}\\) is \\(-\\dfrac{3}{5}\\).', 'Số nghịch đảo của \\(\\dfrac{3}{5}\\) là \\(-\\dfrac{3}{5}\\).', False),
        ('Dividing by a fraction is the same as multiplying by its reciprocal.', 'Chia cho một phân số là nhân với số nghịch đảo của nó.', True), ('0 has a reciprocal.', 'Số 0 có số nghịch đảo.', False),
        ('Multiplying a positive fraction by itself always gives a bigger number.', 'Nhân một phân số dương với chính nó luôn được số lớn hơn.', False), ('\\(\\dfrac{2}{3}\\cdot\\dfrac{3}{2}=1\\).', '\\(\\dfrac{2}{3}\\cdot\\dfrac{3}{2}=1\\).', True)]

def b26_tf_calc(r, lv):
    a, b = rfr(r, 1, 9), rfr(r, 1, 9); ok = r.random() < .5; v = a * b; w = v if ok else a / b
    if (w == v) != ok: raise AssertionError
    return dict(en='\\(%s\\cdot %s=%s\\).' % (F(a), FP(b), F(w)), vi='\\(%s\\cdot %s=%s\\).' % (F(a), FP(b), F(w)), ans=ok, ee='The product is \\(%s\\).' % F(v), ev='Tích bằng \\(%s\\).' % F(v))

def b26_short(r, lv):
    q = b26_serv(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b26_short2(r, lv):
    a = rfr(r, 1, 9); k = r.randint(2, 9) * PICK(r, [1, -1]); b = Fr(k * a.denominator, a.numerator) if False else Fr(k, 1) / a
    if b.denominator == 1: raise AssertionError
    return dict(en='\\(%s\\cdot %s\\) is an integer. Find it.' % (F(a), FP(b)), vi='\\(%s\\cdot %s\\) là một số nguyên. Tìm số đó.' % (F(a), FP(b)), key=str(k), ee='\\(%s\\).' % k, ev='\\(%s\\).' % k, hint=('Enter an integer, e.g. -5.', 'Nhập một số nguyên, ví dụ -5.'))

L26_GROUPS = [[('mcq', b26_mul), ('mcq', b26_recip), ('mcq', b26_div)], [('tf', TFQ(TF26)), ('tf', b26_tf_calc)], [('short', b26_short), ('short', b26_short2)],
              [('mcq', b26_mul), ('mcq', b26_div), ('mcq', b26_recip)], [('mcq', b26_div), ('mcq', b26_dist), ('mcq', b26_mul)],
              [('mcq', b26_dist), ('mcq', b26_area), ('mcq', b26_cinema)], [('mcq', b26_cinema), ('mcq', b26_serv), ('mcq', b26_area)]]

# =====================================================================================================
# BÀI 27. HAI BÀI TOÁN VỀ PHÂN SỐ
# =====================================================================================================
def _fr_nice(r, hi=9):
    while True:
        q = r.randint(2, hi); p = r.randint(1, q - 1)
        if math.gcd(p, q) == 1: return Fr(p, q)

def b27_of(r, lv):
    f = _fr_nice(r); k = PICK(r, ['speed', 'class', 'money', 'pages'])
    if k == 'speed':
        T = f.denominator * r.randint(10, 40); v = f * T
        return Q4('A train travels at %d km/h. A car’s speed is \\(%s\\) of the train’s speed. What is the car’s speed?' % (T, F(f)), 'Một đoàn tàu chạy với vận tốc %d km/h. Vận tốc ô tô bằng \\(%s\\) vận tốc đoàn tàu. Vận tốc ô tô là' % (T, F(f)),
                  '%d\\text{ km/h}' % v, ['%d\\text{ km/h}' % x for x in [T - v, T * f.denominator // f.numerator if (T * f.denominator) % f.numerator == 0 else T + v, v + 10]], '\\(%d\\cdot %s=%d\\).' % (T, F(f), v), '\\(%d\\cdot %s=%d\\).' % (T, F(f), v))
    if k == 'class':
        T = f.denominator * r.randint(3, 9); v = f * T
        if T > 48 or T < 20: raise AssertionError
        return Q4('Class 6%s has %d students; \\(%s\\) of them take part in the art club. How many students is that?' % (PICK(r, 'ABCDE'), T, F(f)), 'Lớp 6%s có %d học sinh; \\(%s\\) số học sinh tham gia câu lạc bộ mĩ thuật. Có bao nhiêu học sinh tham gia?' % (PICK(r, 'ABCDE'), T, F(f)),
                  str(v), [str(x) for x in [T - v, v + 1, int(T / f) if (T / f).denominator == 1 else v + 3] if x != v], '\\(%d\\cdot %s=%d\\).' % (T, F(f), v), '\\(%d\\cdot %s=%d\\).' % (T, F(f), v))
    if k == 'money':
        T = 1000 * f.denominator * r.randint(10, 60); v = f * T; nm = PICK(r, NAMES)
        return Q4('%s has %s VND and spends \\(%s\\) of it on books. How much does %s spend?' % (nm, P(T), F(f), nm), 'Bạn %s có %s đồng, dành \\(%s\\) số tiền đó để mua sách. Bạn %s đã mua sách hết bao nhiêu tiền?' % (nm, P(T), F(f), nm),
                  tx('%s VND' % P(int(v)), '%s đồng' % P(int(v))), [tx('%s VND' % P(int(x)), '%s đồng' % P(int(x))) for x in [T - v, v + 10000, v * 2]], '\\(%s\\cdot %s=%s\\).' % (G(T), F(f), G(int(v))), '\\(%s\\cdot %s=%s\\).' % (G(T), F(f), G(int(v))))
    T = f.denominator * r.randint(10, 40); v = f * T; nm = PICK(r, NAMES)
    return Q4('A book has %d pages. %s has read \\(%s\\) of the book. How many pages has %s read?' % (T, nm, F(f), nm), 'Một quyển sách có %d trang. Bạn %s đã đọc \\(%s\\) quyển sách. Bạn %s đã đọc bao nhiêu trang?' % (T, nm, F(f), nm),
              str(v), [str(x) for x in [T - v, v + 2, v * 2] if x != v], '\\(%d\\cdot %s=%d\\).' % (T, F(f), v), '\\(%d\\cdot %s=%d\\).' % (T, F(f), v))

def b27_whole(r, lv):
    f = _fr_nice(r); k = PICK(r, ['save', 'trip', 'cable', 'tank'])
    W = f.denominator * r.randint(3, 30); part = f * W
    if k == 'save':
        W = 10000 * f.denominator * r.randint(2, 20); part = f * W; nm = PICK(r, NAMES)
        return Q4('%s spent %s VND on gifts, which is \\(%s\\) of %s savings. How much were the savings?' % (nm, P(int(part)), F(f), 'the'), 'Bạn %s đã tiêu %s đồng mua quà, bằng \\(%s\\) số tiền tiết kiệm. Số tiền tiết kiệm là bao nhiêu?' % (nm, P(int(part)), F(f)),
                  tx('%s VND' % P(W), '%s đồng' % P(W)), [tx('%s VND' % P(int(x)), '%s đồng' % P(int(x))) for x in [W - part, W + 10000 * f.denominator, 2 * W]], '\\(%s\\div %s=%s\\).' % (G(int(part)), F(f), G(W)), '\\(%s:%s=%s\\).' % (G(int(part)), F(f), G(W)))
    u = {'trip': ('km', 'He has driven %d km, which is \\(%s\\) of the whole trip. How long is the trip?', 'Bác ấy đã lái xe được %d km, bằng \\(%s\\) quãng đường. Quãng đường dài bao nhiêu?'),
         'cable': ('m', '\\(%s\\) of a cable is %d m long. How long is the whole cable?', '\\(%s\\) sợi cáp dài %d m. Cả sợi cáp dài bao nhiêu mét?'),
         'tank': ('l', 'A tank holds %d liters of water when it is \\(%s\\) full. How many liters does it hold when full?', 'Một bể chứa %d lít nước khi đầy \\(%s\\) bể. Bể đầy chứa bao nhiêu lít?')}[k]
    if k == 'cable': en, vi = u[1] % (F(f), part), u[2] % (F(f), part)
    else: en, vi = u[1] % (part, F(f)), u[2] % (part, F(f))
    return Q4(en, vi, '%d\\text{ %s}' % (W, u[0]), ['%s\\text{ %s}' % (F(x), u[0]) for x in opts(Fr(W), [part * f, W - part, W + f.denominator])], '\\(%d\\div %s=%d\\).' % (part, F(f), W), '\\(%d:%s=%d\\).' % (part, F(f), W))

def b27_rest(r, lv):
    f = _fr_nice(r); N = 1000 * f.denominator * r.randint(2, 12); v = N - f * N
    if not 15000 <= N <= 60000: raise AssertionError
    t = PICK(r, [('Viet Nam', 'Việt Nam', 'Thailand', 'Thái Lan'), ('Viet Nam', 'Việt Nam', 'Indonesia', 'In-đô-nê-xi-a'), ('the home team', 'đội chủ nhà', 'the visiting team', 'đội khách')])
    return Q4('At a football match there were %s fans; \\(%s\\) of them supported %s and the rest supported %s. How many fans supported %s?' % (P(N), F(f), t[0], t[2], t[2]),
              'Một trận bóng đá có %s cổ động viên; \\(%s\\) số đó cổ vũ %s, còn lại cổ vũ %s. Có bao nhiêu cổ động viên cổ vũ %s?' % (P(N), F(f), t[1], t[3], t[3]),
              G(int(v)), [G(int(x)) for x in [f * N, N - v // 2, v + 1000]], '\\(%s\\cdot\\left(1-%s\\right)=%s\\).' % (G(N), F(f), G(int(v))), '\\(%s\\cdot\\left(1-%s\\right)=%s\\).' % (G(N), F(f), G(int(v))))

def b27_book(r, lv):
    a, b = _fr_nice(r, 6), _fr_nice(r, 6); q = a.denominator * b.denominator; N = q * r.randint(4, 15); d1 = a * N; d2 = b * (N - d1); left = N - d1 - d2; nm = PICK(r, NAMES)
    if left <= 0 or d2.denominator != 1: raise AssertionError
    return Q4('A book has %d pages. On day 1 %s reads \\(%s\\) of the book; on day 2 %s reads \\(%s\\) of the remaining pages. How many pages are left?' % (N, nm, F(a), nm, F(b)),
              'Một quyển sách có %d trang. Ngày thứ nhất bạn %s đọc \\(%s\\) quyển sách, ngày thứ hai đọc \\(%s\\) số trang còn lại. Còn bao nhiêu trang chưa đọc?' % (N, nm, F(a), F(b)),
              str(int(left)), [str(int(x)) for x in [N - d1 - b * N if N - d1 - b * N > 0 and (b * N).denominator == 1 else left + 2, d2, N - d1] if x != left] + [str(int(left) + 1)],
              'Day 1: \\(%d\\); left \\(%d\\); day 2: \\(%d\\); left \\(%d\\).' % (d1, N - d1, d2, left), 'Ngày 1: \\(%d\\) trang; còn \\(%d\\); ngày 2: \\(%d\\) trang; còn \\(%d\\) trang.' % (d1, N - d1, d2, left))

def b27_which(r, lv):
    k = PICK(r, ['of', 'whole'])
    if k == 'of': return Q4('To find \\(\\dfrac{m}{n}\\) of a number \\(a\\), we…', 'Muốn tìm \\(\\dfrac{m}{n}\\) của số \\(a\\), ta', tx('calculate \\(a\\cdot\\dfrac{m}{n}\\)', 'tính \\(a\\cdot\\dfrac{m}{n}\\)'),
                             [tx('calculate \\(a\\div\\dfrac{m}{n}\\)', 'tính \\(a:\\dfrac{m}{n}\\)'), tx('calculate \\(a+\\dfrac{m}{n}\\)', 'tính \\(a+\\dfrac{m}{n}\\)'), tx('calculate \\(\\dfrac{m}{n}\\div a\\)', 'tính \\(\\dfrac{m}{n}:a\\)')], 'Multiply the amount by the fraction.', 'Nhân số đó với phân số.')
    return Q4('If \\(\\dfrac{m}{n}\\) of a number is \\(b\\), the number is…', 'Nếu \\(\\dfrac{m}{n}\\) của một số bằng \\(b\\) thì số đó bằng', tx('\\(b\\div\\dfrac{m}{n}\\)', '\\(b:\\dfrac{m}{n}\\)'),
              [tx('\\(b\\cdot\\dfrac{m}{n}\\)', '\\(b\\cdot\\dfrac{m}{n}\\)'), tx('\\(b-\\dfrac{m}{n}\\)', '\\(b-\\dfrac{m}{n}\\)'), tx('\\(\\dfrac{m}{n}\\div b\\)', '\\(\\dfrac{m}{n}:b\\)')], 'Divide the known amount by the fraction.', 'Lấy số đã biết chia cho phân số.')

TF27 = [('To find \\(\\dfrac{3}{4}\\) of 40, we multiply 40 by \\(\\dfrac{3}{4}\\).', 'Muốn tìm \\(\\dfrac{3}{4}\\) của 40, ta nhân 40 với \\(\\dfrac{3}{4}\\).', True), ('\\(\\dfrac{2}{5}\\) of 20 is 50.', '\\(\\dfrac{2}{5}\\) của 20 là 50.', False),
        ('If \\(\\dfrac{1}{3}\\) of a cable is 6 m, the cable is 18 m long.', 'Nếu \\(\\dfrac{1}{3}\\) sợi cáp dài 6 m thì sợi cáp dài 18 m.', True), ('To find the whole when a fraction of it is known, we multiply the known amount by the fraction.', 'Muốn tìm một số khi biết giá trị một phân số của nó, ta nhân giá trị đó với phân số.', False)]

def b27_tf_calc(r, lv):
    f = _fr_nice(r); T = f.denominator * r.randint(2, 20); ok = r.random() < .5; v = f * T; w = v if ok else T / f
    if (w == v) != ok: raise AssertionError
    return dict(en='\\(%s\\) of %d is \\(%s\\).' % (F(f), T, F(w)), vi='\\(%s\\) của %d là \\(%s\\).' % (F(f), T, F(w)), ans=ok, ee='\\(%d\\cdot %s=%s\\).' % (T, F(f), F(v)), ev='\\(%d\\cdot %s=%s\\).' % (T, F(f), F(v)))

def b27_short(r, lv):
    f = _fr_nice(r); T = f.denominator * r.randint(2, 30)
    return dict(en='Find \\(%s\\) of %d.' % (F(f), T), vi='Tìm \\(%s\\) của %d.' % (F(f), T), key=str(int(f * T)), ee='\\(%d\\cdot %s=%d\\).' % (T, F(f), f * T), ev='\\(%d\\cdot %s=%d\\).' % (T, F(f), f * T))

def b27_short2(r, lv):
    f = _fr_nice(r); W = f.denominator * r.randint(2, 30); b = int(f * W)
    return dict(en='\\(%s\\) of a number is %d. Find the number.' % (F(f), b), vi='Biết \\(%s\\) của một số bằng %d. Tìm số đó.' % (F(f), b), key=str(W), ee='\\(%d\\div %s=%d\\).' % (b, F(f), W), ev='\\(%d:%s=%d\\).' % (b, F(f), W))

L27_GROUPS = [[('mcq', b27_of), ('mcq', b27_which), ('mcq', b27_whole)], [('tf', TFQ(TF27)), ('tf', b27_tf_calc)], [('short', b27_short), ('short', b27_short2)],
              [('mcq', b27_of), ('mcq', b27_whole), ('mcq', b27_of)], [('mcq', b27_whole), ('mcq', b27_of), ('mcq', b27_rest)],
              [('mcq', b27_rest), ('mcq', b27_whole), ('mcq', b27_book)], [('mcq', b27_book), ('mcq', b27_rest), ('mcq', b27_whole)]]

def _ctx(f):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); n = r.randint(1, 12)
        q['en'] = 'Question %d, %s’s group: ' % (n, nm) + q['en']; q['vi'] = 'Câu %d, nhóm bạn %s: ' % (n, nm) + q['vi']; return q
    g.__name__ = f.__name__; return g
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g):
            if _b.__name__ in ('b27_which',) and _k == 'mcq': _g[_i] = (_k, _ctx(_b))
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
