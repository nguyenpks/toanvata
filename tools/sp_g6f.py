# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 7. Số thập phân (Bài 28–31).
Bám theo TLTA Toán 6 (2026), Lesson 28–31. Số thập phân viết trong công thức dạng 3{,}45 (Mức 1 dấu phẩy;
tiếng Anh tự đổi sang dấu chấm); phép chia Mức 1 “:”, Mức 2–3 “÷”; tiền VND; số người, tiền tách nhóm 3 chữ số."""
import math
from decimal import Decimal as Dc, ROUND_HALF_UP
from fractions import Fraction as Fr
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ
from sp_g6 import G, P

def D(x):
    """Số thập phân (Decimal/str/int) → TeX với dấu phẩy {,}; tách nhóm phần nguyên ≥ 10 000."""
    x = Dc(str(x)).normalize()
    s = format(x, 'f')
    neg = s.startswith('-'); s = s.lstrip('-')
    ip, _, fp = s.partition('.')
    ip = G(int(ip)) if int(ip) >= 10000 else ip
    out = ip + ('{,}' + fp if fp else '')
    return ('-' if neg else '') + out
def DP(x): return '(%s)' % D(x) if Dc(str(x)) < 0 else D(x)
def DT(x):
    """Số thập phân trong văn bản thường (tiếng Việt dấu phẩy) – trả (en, vi)."""
    s = D(x).replace('\\,', '\u00a0'); return s.replace('{,}', '.'), s.replace('{,}', ',')
def rd(r, lo, hi, nd):
    """Số thập phân ngẫu nhiên có đúng nd chữ số thập phân (chữ số cuối khác 0)."""
    while True:
        v = Dc(r.randint(int(lo * 10 ** nd), int(hi * 10 ** nd))) / Dc(10 ** nd)
        if nd == 0 or int(v * 10 ** nd) % 10 != 0: return v
def DF(x, nd):
    """Như D nhưng giữ đúng nd chữ số thập phân (kết quả làm tròn: 295{,}0)."""
    t = format(Dc(str(x)).quantize(Dc('1e-%d' % nd)), 'f'); neg = t.startswith('-'); ip, _, fp = t.lstrip('-').partition('.')
    return ('-' if neg else '') + D(int(ip)) + '{,}' + fp
def RND(x, q): return Dc(str(x)).quantize(Dc(q), rounding=ROUND_HALF_UP)
def opts(good, cands, n=3):
    out = []
    for c in cands:
        c = Dc(str(c)).normalize()
        if c != Dc(str(good)).normalize() and c not in out: out.append(c)
    return out[:n]

# =====================================================================================================
# BÀI 28. SỐ THẬP PHÂN
# =====================================================================================================
def b28_fromfrac(r, lv):
    k = PICK(r, [10, 100, 1000]); n = r.randint(1, 3 * k) * PICK(r, [1, -1])
    if n % 10 == 0: raise AssertionError
    v = Dc(n) / Dc(k)
    return Q4('Write \\(%s\\) as a decimal.' % ('%s\\dfrac{%d}{%d}' % ('-' if n < 0 else '', abs(n), k)), 'Viết phân số thập phân \\(%s\\) dưới dạng số thập phân.' % ('%s\\dfrac{%d}{%d}' % ('-' if n < 0 else '', abs(n), k)),
              D(v), [D(x) for x in opts(v, [v * 10, v / 10, -v, v * 100])], 'The denominator %d has %d zeros: %d digit%s after the decimal point.' % (k, len(str(k)) - 1, len(str(k)) - 1, 's' if k > 10 else ''),
              'Mẫu %d có %d chữ số 0: phần thập phân có %d chữ số.' % (k, len(str(k)) - 1, len(str(k)) - 1))

def b28_tofrac(r, lv):
    nd = PICK(r, [1, 2, 2, 3]); v = rd(r, 0.01, 9.99, nd) * PICK(r, [1, -1]); f = Fr(str(v))
    fs = lambda x: ('-' if x < 0 else '') + ('\\dfrac{%d}{%d}' % (abs(x.numerator), x.denominator) if x.denominator > 1 else str(abs(x.numerator)))
    bads = [Fr(int(v * 10 ** nd), 10 ** (nd + 1)), -f, Fr(int(abs(v) * 10 ** nd) * (1 if v > 0 else -1), 10 ** max(1, nd - 1))]
    raw = '\\dfrac{%d}{%d}' % (int(v * 10 ** nd), 10 ** nd)
    if v < 0: raw = '-\\dfrac{%d}{%d}' % (-int(v * 10 ** nd), 10 ** nd)
    chain = '%s=%s' % (D(v), raw) + ('' if raw == fs(f) else '=' + fs(f))
    return Q4('Write \\(%s\\) as a fraction in simplest form.' % D(v), 'Viết số thập phân \\(%s\\) dưới dạng phân số tối giản.' % D(v), fs(f), [fs(b) for b in bads if b != f],
              '\\(%s\\).' % chain, '\\(%s\\).' % chain)

def b28_parts(r, lv):
    v = rd(r, 10, 999, 3) * PICK(r, [1, -1]); ip = int(abs(v)); fp = abs(v) - ip; k = PICK(r, ['int', 'dec', 'opp'])
    if k == 'int': return Q4('What is the whole-number part of \\(%s\\)?' % D(v), 'Phần nguyên của số thập phân \\(%s\\) là' % D(v), str(ip), [D(fp), str(ip + 1), str(int(str(fp)[2:]))], 'The digits before the decimal point (without the sign).', 'Các chữ số đứng trước dấu phẩy (không kể dấu).')
    if k == 'dec': return Q4('What is the decimal part of \\(%s\\)?' % D(v), 'Phần thập phân của số \\(%s\\) là' % D(v), str(fp)[2:], [str(ip), str(fp)[2:][::-1] if str(fp)[2:][::-1] != str(fp)[2:] else str(ip + 1), D(v * 10)[-3:].replace('{', '').replace('}', '').replace(',', '') + '0'],
                         'The digits after the decimal point.', 'Các chữ số đứng sau dấu phẩy.')
    return Q4('What is the opposite number of \\(%s\\)?' % D(v), 'Số đối của \\(%s\\) là' % D(v), D(-v), [D(v), D(-v / 10), D(Dc(1) / v) if False else D(-v * 10)], 'The opposite number has the opposite sign.', 'Số đối có dấu ngược lại.')

def b28_compare(r, lv):
    a = rd(r, 1, 30, PICK(r, [2, 3])); s = list(D(a).replace('{,}', '.')); b = None
    k = PICK(r, ['pos', 'neg', 'mix'])
    b = a + rd(r, 0.01, 0.9, 2) * PICK(r, [1, -1])
    if b <= 0: raise AssertionError
    if k == 'neg': a, b = -a, -b
    elif k == 'mix': a = -a
    sym = '\\lt ' if a < b else '\\gt '
    return Q4('Compare \\(%s\\) and \\(%s\\).' % (D(a), D(b)), 'So sánh \\(%s\\) và \\(%s\\).' % (D(a), D(b)), '%s%s%s' % (D(a), sym, D(b)),
              ['%s%s%s' % (D(a), '\\gt ' if sym == '\\lt ' else '\\lt ', D(b)), '%s=%s' % (D(a), D(b)), '%s%s%s' % (D(-a), sym, D(-b))],
              'Line up the decimal points and compare the digits from left to right; for negative decimals, the one farther from 0 is smaller.' if k == 'neg' else ('Every negative decimal is less than every positive decimal.' if k == 'mix' else 'Line up the decimal points and compare place by place from the left.'),
              'Viết thẳng hàng dấu phẩy, so sánh từng hàng từ trái sang; với hai số âm, số nào xa 0 hơn thì nhỏ hơn.' if k == 'neg' else ('Mọi số thập phân âm đều nhỏ hơn mọi số thập phân dương.' if k == 'mix' else 'Viết thẳng hàng dấu phẩy, so sánh từng hàng từ trái sang.'))

def b28_order(r, lv):
    base = rd(r, 1, 9, 1); xs = list({base, base + Dc('0.05'), base - Dc('0.3'), -base, base + Dc('0.11')}); r.shuffle(xs); xs = xs[:4]
    if len(set(xs)) < 4: raise AssertionError
    k = PICK(r, ['inc', 'dec']); o = sorted(xs, reverse=(k == 'dec')); f = lambda L: '; '.join(D(v) for v in L)
    return Q4('Arrange \\(%s\\) in %s order.' % (f(xs), 'increasing' if k == 'inc' else 'decreasing'), 'Sắp xếp các số \\(%s\\) theo thứ tự %s.' % (f(xs), 'tăng dần' if k == 'inc' else 'giảm dần'),
              f(o), [f(sorted(xs, reverse=(k != 'dec'))), f([o[1], o[0], o[2], o[3]]), f([o[0], o[1], o[3], o[2]])], 'Negative numbers first; compare place by place.', 'Số âm đứng trước; so sánh từng hàng.')

def b28_place(r, lv):
    v = rd(r, 100, 999, 3); s = format(v, 'f'); i = r.randint(1, 3); dg = s.split('.')[1][i - 1]
    if s.count(dg) > 1: raise AssertionError
    pl = [('tenths', 'phần mười'), ('hundredths', 'phần trăm'), ('thousandths', 'phần nghìn')]
    return Q4('In \\(%s\\), which place is the digit %s in?' % (D(v), dg), 'Trong số \\(%s\\), chữ số %s thuộc hàng nào?' % (D(v), dg), tx(pl[i - 1][0], 'hàng ' + pl[i - 1][1]),
              [tx(p[0], 'hàng ' + p[1]) for j, p in enumerate(pl) if j != i - 1] + [tx('tens', 'hàng chục')], 'After the decimal point: tenths, hundredths, thousandths.', 'Sau dấu phẩy: hàng phần mười, phần trăm, phần nghìn.')

def b28_temp(r, lv):
    cs = r.sample(['Sa Pa', 'Moscow', 'Seoul', 'Oslo', 'Helsinki', 'Ottawa'], 4); ts = [rd(r, -9, 5, 1) for _ in range(4)]
    if len(set(ts)) < 4: raise AssertionError
    k = PICK(r, ['low', 'high']); i = ts.index(min(ts) if k == 'low' else max(ts))
    vi = {'Sa Pa': 'Sa Pa', 'Moscow': 'Mát-xcơ-va', 'Seoul': 'Xơ-un', 'Oslo': 'Ô-xlô', 'Helsinki': 'Hen-xin-ki', 'Ottawa': 'Ốt-ta-oa'}
    return Q4('Temperatures at 6 a.m.: %s. Which city was the %s?' % (', '.join('%s \\(%s\\) °C' % (c, D(t)) for c, t in zip(cs, ts)), 'coldest' if k == 'low' else 'warmest'),
              'Nhiệt độ lúc 6 giờ sáng: %s. Thành phố nào %s?' % ('; '.join('%s \\(%s\\) °C' % (vi[c], D(t)) for c, t in zip(cs, ts)), 'lạnh nhất' if k == 'low' else 'ấm nhất'),
              tx(cs[i], vi[cs[i]]), [tx(c, vi[c]) for j, c in enumerate(cs) if j != i], 'In increasing order: \\(%s\\).' % '; '.join(D(t) for t in sorted(ts)), 'Theo thứ tự tăng dần: \\(%s\\).' % '; '.join(D(t) for t in sorted(ts)))

TF28 = [('Every negative decimal is less than zero.', 'Mọi số thập phân âm đều nhỏ hơn 0.', True), ('\\(0{,}5=\\dfrac{5}{10}\\).', '\\(0{,}5=\\dfrac{5}{10}\\).', True),
        ('\\(-10{,}186\\gt -10{,}08\\).', '\\(-10{,}186\\gt -10{,}08\\).', False), ('\\(2{,}50=2{,}5\\).', '\\(2{,}50=2{,}5\\).', True),
        ('The opposite number of \\(-3{,}7\\) is \\(-3{,}7\\).', 'Số đối của \\(-3{,}7\\) là \\(-3{,}7\\).', False), ('In \\(4{,}25\\), the digit 2 is in the tenths place.', 'Trong số \\(4{,}25\\), chữ số 2 thuộc hàng phần mười.', True)]

def b28_tf_calc(r, lv):
    q = b28_compare(r, lv); ok = r.random() < .5; s = q['opts'][0] if ok else q['opts'][1]
    return dict(en='\\(%s\\).' % s, vi='\\(%s\\).' % s, ans=ok, ee=q['ee'], ev=q['ev'])

def b28_short(r, lv):
    k = PICK(r, [10, 100, 1000]); n = r.randint(1, 3 * k)
    if n % 10 == 0: raise AssertionError
    v = Dc(n) / Dc(k)
    return dict(en='Write \\(\\dfrac{%d}{%d}\\) as a decimal.' % (n, k), vi='Viết \\(\\dfrac{%d}{%d}\\) dưới dạng số thập phân.' % (n, k), key=format(v.normalize(), 'f'), ee='\\(%s\\).' % D(v), ev='\\(%s\\).' % D(v),
                hint=('Use a decimal point, e.g. 0.25.', 'Có thể gõ dấu phẩy hoặc dấu chấm, ví dụ 0,25.'))

def b28_short2(r, lv):
    v = rd(r, 10, 999, 2); return dict(en='How many digits are there after the decimal point in \\(%s\\)?' % D(v * 10 if False else v), vi='Phần thập phân của \\(%s\\) có bao nhiêu chữ số?' % D(v), key='2', ee='Two: the hundredths place is the last.', ev='Hai chữ số (đến hàng phần trăm).')

L28_GROUPS = [[('mcq', b28_fromfrac), ('mcq', b28_parts), ('mcq', b28_fromfrac)], [('tf', TFQ(TF28)), ('tf', b28_tf_calc)], [('short', b28_short), ('short', b28_short)],
              [('mcq', b28_parts), ('mcq', b28_compare), ('mcq', b28_place)], [('mcq', b28_tofrac), ('mcq', b28_compare), ('mcq', b28_place)],
              [('mcq', b28_order), ('mcq', b28_tofrac), ('mcq', b28_temp)], [('mcq', b28_temp), ('mcq', b28_order), ('mcq', b28_compare)]]

# =====================================================================================================
# BÀI 29. TÍNH TOÁN VỚI SỐ THẬP PHÂN
# =====================================================================================================
def b29_add(r, lv):
    a, b = rd(r, 0.1, 40, PICK(r, [1, 2])) * PICK(r, [1, -1]), rd(r, 0.1, 40, PICK(r, [1, 2])) * PICK(r, [1, -1]); k = PICK(r, ['+', '-']); v = a + b if k == '+' else a - b
    return Q4('Calculate \\(%s%s%s\\).' % (D(a), k, DP(b)), 'Tính \\(%s%s%s\\).' % (D(a), k, DP(b)), D(v), [D(x) for x in opts(v, [-v, a - b if k == '+' else a + b, v + 1, v * 10])],
              'Line up the decimal points; use the sign rules of integers.', 'Đặt thẳng cột dấu phẩy; dùng quy tắc dấu như với số nguyên.')

def b29_mul(r, lv):
    a, b = rd(r, 0.1, 20, PICK(r, [1, 2])), rd(r, 0.1, 9, 1)
    if PICK(r, [0, 1]): a = -a
    if PICK(r, [0, 1]): b = -b
    v = a * b; n = len(format(abs(a), 'f').split('.')[1]) + len(format(abs(b), 'f').split('.')[1])
    return Q4('Calculate \\(%s\\cdot %s\\).' % (D(a), DP(b)), 'Tính \\(%s\\cdot %s\\).' % (D(a), DP(b)), D(v), [D(x) for x in opts(v, [-v, v * 10, v / 10, a + b])],
              'Multiply as natural numbers, then put %d decimal place%s in the product; %s.' % (n, '' if n == 1 else 's', 'same signs: positive' if v > 0 else 'different signs: negative'),
              'Nhân như số tự nhiên rồi đặt dấu phẩy sao cho phần thập phân của tích có %d chữ số; %s.' % (n, 'cùng dấu: dương' if v > 0 else 'khác dấu: âm'))

def b29_div(r, lv):
    b = rd(r, 0.2, 9, 1); q = rd(r, 0.5, 20, PICK(r, [0, 1])); a = b * q
    if PICK(r, [0, 1]): a = -a; q = -q
    if len(format(a.normalize(), 'f').split('.')[-1]) > 3: raise AssertionError
    return Q4('Calculate \\(%s\\div %s\\).' % (D(a), D(b)), 'Tính \\(%s:%s\\).' % (D(a), D(b)), D(q), [D(x) for x in opts(q, [-q, q * 10, q / 10, a * b])],
              'Move the decimal point one place to the right in both numbers: \\(%s\\div %s\\).' % (D(a * 10), D(b * 10)), 'Dời dấu phẩy ở cả hai số sang phải một chữ số: \\(%s:%s\\).' % (D(a * 10), D(b * 10)))

def b29_quick(r, lv):
    a = rd(r, 1, 9, 2); c = Dc(PICK(r, [10, 12, 15, 20])) - a; b = rd(r, 1, 9, 1); v = a + c - b
    if c <= 0: raise AssertionError
    xs = [D(a), '-' + D(b), '+' + D(c)]
    e = '%s-%s+%s' % (D(a), D(b), D(c))
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, D(v), [D(x) for x in opts(v, [a + c + b, v + 1, a - c - b, -v])],
              '\\((%s+%s)-%s=%s-%s=%s\\).' % (D(a), D(c), D(b), D(a + c), D(b), D(v)), '\\((%s+%s)-%s=%s-%s=%s\\).' % (D(a), D(c), D(b), D(a + c), D(b), D(v)))

def b29_order(r, lv):
    a, b = rd(r, 1, 9, 1), rd(r, 0.2, 3, 1); c, d = rd(r, 0.5, 5, 1), PICK(r, [2, -2, 3, -3, 4])
    if (a * 10) % (b * 10) != 0: raise AssertionError
    v = -a / b + c * d
    e = '%s\\div %s+%s\\cdot %s' % (DP(-a), DP(-b) if False else D(b), D(c), DP(Dc(d)))
    v = -a / b + c * d
    wrong = (-a / b + c) * d
    return Q4('Calculate \\(%s\\).' % e, 'Tính \\(%s\\).' % e.replace('\\div', ':'), D(v), [D(x) for x in opts(v, [wrong, -v, v + 1])],
              'Division and multiplication first: \\(%s+%s=%s\\).' % (D(-a / b), DP(c * d), D(v)), 'Nhân, chia trước: \\(%s+%s=%s\\).' % (D(-a / b), DP(c * d), D(v)))

def b29_sub(r, lv):
    a, d, u = rd(r, 0.5, 3, 1), rd(r, 0.1, 1, 1), rd(r, 0.05, 0.9, 2); v = -a - d + u
    return Q4('A submarine is at \\(%s\\) km relative to sea level. It dives another \\(%s\\) km, then rises \\(%s\\) km. Where is it now?' % (D(-a), D(d), D(u)), 'Một tàu ngầm ở độ cao \\(%s\\) km so với mực nước biển. Tàu lặn xuống thêm \\(%s\\) km rồi nổi lên \\(%s\\) km. Bây giờ tàu ở độ cao nào?' % (D(-a), D(d), D(u)),
              '%s\\text{ km}' % D(v), ['%s\\text{ km}' % D(x) for x in opts(v, [-a + d - u, -v, -a - d - u])], '\\(%s-%s+%s=%s\\).' % (D(-a), D(d), D(u), D(v)), '\\(%s-%s+%s=%s\\).' % (D(-a), D(d), D(u), D(v)))

def b29_shop(r, lv):
    ws = [rd(r, 0.5, 4, 1) for _ in range(3)]; p = 1000 * r.randint(15, 45); T = sum(ws); C = T * p; nm = PICK(r, NAMES)
    return Q4('%s buys \\(%s\\) kg of apples, \\(%s\\) kg of oranges and \\(%s\\) kg of bananas, all at %s VND per kilogram. How much does %s pay?' % (nm, D(ws[0]), D(ws[1]), D(ws[2]), P(p), nm),
              'Bạn %s mua \\(%s\\) kg táo, \\(%s\\) kg cam và \\(%s\\) kg chuối, cùng giá %s đồng mỗi ki-lô-gam. Bạn %s phải trả bao nhiêu tiền?' % (nm, D(ws[0]), D(ws[1]), D(ws[2]), P(p), nm),
              tx('%s VND' % P(int(C)), '%s đồng' % P(int(C))), [tx('%s VND' % P(int(x)), '%s đồng' % P(int(x))) for x in [C + p, C - p, (T + 1) * p * 2]],
              '\\((%s+%s+%s)\\cdot %s=%s\\cdot %s=%s\\).' % (D(ws[0]), D(ws[1]), D(ws[2]), G(p), D(T), G(p), G(int(C))), '\\((%s+%s+%s)\\cdot %s=%s\\cdot %s=%s\\).' % (D(ws[0]), D(ws[1]), D(ws[2]), G(p), D(T), G(p), G(int(C))))

TF29 = [('The product of two negative decimals is positive.', 'Tích của hai số thập phân âm là số dương.', True), ('\\(0{,}2\\cdot 0{,}3=0{,}6\\).', '\\(0{,}2\\cdot 0{,}3=0{,}6\\).', False),
        ('To divide by \\(1{,}5\\), we can move the decimal point one place to the right in both numbers.', 'Muốn chia cho \\(1{,}5\\), ta có thể dời dấu phẩy ở cả hai số sang phải một chữ số.', True),
        ('\\(-1{,}2+3{,}4=2{,}2\\).', '\\(-1{,}2+3{,}4=2{,}2\\).', True), ('\\(5{,}25\\div(-1{,}5)=3{,}5\\).', '\\(5{,}25:(-1{,}5)=3{,}5\\).', False)]

def b29_tf_calc(r, lv):
    a, b = rd(r, 0.1, 9, 1), rd(r, 0.1, 9, 1); ok = r.random() < .5; v = a * b; w = v if ok else v * 10
    return dict(en='\\(%s\\cdot %s=%s\\).' % (D(a), D(b), D(w)), vi='\\(%s\\cdot %s=%s\\).' % (D(a), D(b), D(w)), ans=ok, ee='The product is \\(%s\\).' % D(v), ev='Tích bằng \\(%s\\).' % D(v))

def b29_short(r, lv):
    q = b29_add(r, lv); v = q['opts'][0]
    return dict(en=q['en'], vi=q['vi'], key=v.replace('{,}', '.').replace('\\,', ''), ee=q['ee'], ev=q['ev'], hint=('Use a decimal point, e.g. -2.5.', 'Có thể gõ dấu phẩy hoặc dấu chấm, ví dụ -2,5.'))

def b29_short2(r, lv):
    q = b29_mul(r, lv); v = q['opts'][0]
    return dict(en=q['en'], vi=q['vi'], key=v.replace('{,}', '.').replace('\\,', ''), ee=q['ee'], ev=q['ev'], hint=('Use a decimal point, e.g. -2.5.', 'Có thể gõ dấu phẩy hoặc dấu chấm, ví dụ -2,5.'))

L29_GROUPS = [[('mcq', b29_add), ('mcq', b29_mul), ('mcq', b29_add)], [('tf', TFQ(TF29)), ('tf', b29_tf_calc)], [('short', b29_short), ('short', b29_short2)],
              [('mcq', b29_add), ('mcq', b29_mul), ('mcq', b29_div)], [('mcq', b29_div), ('mcq', b29_quick), ('mcq', b29_mul)],
              [('mcq', b29_order), ('mcq', b29_sub), ('mcq', b29_quick)], [('mcq', b29_shop), ('mcq', b29_sub), ('mcq', b29_order)]]

# =====================================================================================================
# BÀI 30. LÀM TRÒN VÀ ƯỚC LƯỢNG
# =====================================================================================================
PLACES = [('0.1', 'the nearest tenth', 'hàng phần mười'), ('0.01', 'the nearest hundredth', 'hàng phần trăm'), ('1', 'the nearest whole number', 'hàng đơn vị'), ('1E1', 'the nearest ten', 'hàng chục'), ('1E2', 'the nearest hundred', 'hàng trăm')]
def b30_round(r, lv):
    q, en, vi = PICK(r, PLACES)
    if q in ('0.1', '0.01', '1'): v = rd(r, 1, 900, 3)
    else: v = rd(r, 100, 99999, 1)
    res = RND(v, q) if q in ('0.1', '0.01', '1') else (RND(v / Dc(q.replace('1E', '1e')), '1') * Dc(q.replace('1E', '1e')))
    res = res if q in ('0.1', '0.01') else Dc(int(res))
    trunc = (v.quantize(Dc(q), rounding='ROUND_DOWN') if q in ('0.1', '0.01', '1') else Dc(int(v // Dc(q.replace('1E', '1e')) * Dc(q.replace('1E', '1e')))))
    up = trunc + (Dc(q) if q in ('0.1', '0.01', '1') else Dc(q.replace('1E', '1e')))
    sres = format(res, 'f') if q in ('0.1', '0.01') else str(int(res))
    show = lambda x: DF(x, 1 if q == '0.1' else 2) if q in ('0.1', '0.01') else D(int(x))
    cands = [trunc, up, v.quantize(Dc('0.01'), rounding=ROUND_HALF_UP) if q != '0.01' else up + Dc('0.01')]
    bads = [c for c in cands if Dc(str(c)) != res]
    if len(set(map(str, bads))) < 2: raise AssertionError
    out = []
    for b in bads:
        s = (show(b) if Dc(str(b)).as_tuple().exponent >= -(1 if q == '0.1' else 2) else D(b)) if q in ('0.1', '0.01') else (show(b) if Dc(b) == int(b) else D(b))
        if s != show(res) and s not in out: out.append(s)
    out.append(show(res + (Dc(q) if q in ('0.1', '0.01', '1') else Dc(q.replace('1E', '1e'))) * 2))
    return Q4('Round \\(%s\\) to %s.' % (D(v), en), 'Làm tròn số \\(%s\\) đến %s.' % (D(v), vi), show(res), out[:3],
              'Look at the digit to the right of the rounding place: 5 or more – round up; less than 5 – keep.', 'Xét chữ số ngay bên phải hàng làm tròn: lớn hơn hoặc bằng 5 thì cộng thêm 1 vào hàng làm tròn; nhỏ hơn 5 thì giữ nguyên.')

def b30_dp(r, lv):
    nd = PICK(r, [1, 2]); v = rd(r, 1, 200, nd + 2); res = RND(v, '1e-%d' % nd); dn = v.quantize(Dc('1e-%d' % nd), rounding='ROUND_DOWN'); up = dn + Dc('1e-%d' % nd)
    bads = [x for x in [dn, up, RND(v, '1e-%d' % (nd + 1))] if x != res]
    return Q4('Round \\(%s\\) to %d decimal place%s.' % (D(v), nd, '' if nd == 1 else 's'), 'Làm tròn số \\(%s\\) với độ chính xác %s (đến %d chữ số thập phân).' % (D(v), '0,1' if nd == 1 else '0,01', nd), DF(res, nd), [DF(b, nd) if len(str(b).split('.')[-1]) <= nd else D(b) for b in bads] + [DF(res + Dc('1e-%d' % nd) * 2, nd)],
              'Keep %d digit%s after the decimal point; look at the next digit.' % (nd, '' if nd == 1 else 's'), 'Giữ %d chữ số sau dấu phẩy; xét chữ số tiếp theo.' % nd)

def b30_est(r, lv):
    a, b = rd(r, 1.6, 9.4, 1), r.randint(101, 990)
    ra, rb = int(RND(a, '1')), int(RND(Dc(b) / 100, '1')) * 100
    if ra == 0 or rb == 0 or a == ra or b == rb: raise AssertionError
    e = ra * rb; ex = a * b
    return Q4('Estimate \\(%s\\cdot %d\\) by rounding each number to one non-zero digit.' % (D(a), b), 'Ước lượng \\(%s\\cdot %d\\) bằng cách làm tròn mỗi số đến chữ số khác 0 đầu tiên.' % (D(a), b),
              G(e), [G(x) for x in [e * 10, int(ex), ra * b if ra * b != e else e + 100, e // 10]], '\\(%s\\cdot %d\\approx %d\\cdot %d=%s\\) (exact value \\(%s\\)).' % (D(a), b, ra, rb, G(e), D(ex)), '\\(%s\\cdot %d\\approx %d\\cdot %d=%s\\) (giá trị đúng \\(%s\\)).' % (D(a), b, ra, rb, G(e), D(ex)))

def b30_who(r, lv):
    a = r.randint(10001, 10049); b = PICK(r, [2487, 3512, 4471, 1530, 5491]) + r.randint(0, 4); ns = r.sample(NAMES, 3)
    good = (10000, int(RND(Dc(b) / 100, '1')) * 100); bad1 = (10000, b // 100 * 100) if b // 100 * 100 != good[1] else (10000, b // 1000 * 1000); bad2 = (10100, good[1])
    if bad1 == good: raise AssertionError
    vals = [(ns[0], bad1), (ns[1], good), (ns[2], bad2)]; r.shuffle(vals)
    who = [n for n, v in vals if v == good][0]
    en = '; '.join('%s rounds \\(%s\\) to \\(%s\\) and \\(%d\\) to \\(%d\\)' % (n, G(a), G(v[0]), b, v[1]) for n, v in vals); vi = '; '.join('%s làm tròn \\(%s\\) thành \\(%s\\) và \\(%d\\) thành \\(%d\\)' % (n, G(a), G(v[0]), b, v[1]) for n, v in vals)
    return Q4('To estimate \\(%s\\cdot %d\\), each number should be rounded to the nearest hundred. %s. Who is right?' % (G(a), b, en), 'Để ước lượng \\(%s\\cdot %d\\), cần làm tròn mỗi số đến hàng trăm. %s. Bạn nào đúng?' % (G(a), b, vi),
              tx(who, who), [tx(n, n) for n, v in vals if n != who] + [tx('Nobody', 'Không bạn nào')], '\\(%s\\approx 10\\,000\\), \\(%d\\approx %d\\).' % (G(a), b, good[1]), '\\(%s\\approx 10\\,000\\), \\(%d\\approx %d\\).' % (G(a), b, good[1]))

def b30_price(r, lv):
    n = r.randint(12, 48); p = 1000 * r.randint(11, 49) + 100 * r.randint(1, 9); rp = int(RND(Dc(p) / 1000, '1')) * 1000; nm = PICK(r, NAMES)
    if rp == p: raise AssertionError
    return Q4('%s buys %d notebooks at %s VND each. Round the price to the nearest thousand to estimate the total cost.' % (nm, n, P(p)), 'Bạn %s mua %d quyển vở, mỗi quyển %s đồng. Làm tròn giá đến hàng nghìn để ước lượng tổng số tiền.' % (nm, n, P(p)),
              tx('about %s VND' % P(n * rp), 'khoảng %s đồng' % P(n * rp)), [tx('about %s VND' % P(x), 'khoảng %s đồng' % P(x)) for x in [n * (rp + 1000), n * (rp - 1000), n * rp * 10]],
              '\\(%s\\approx %s\\); \\(%d\\cdot %s=%s\\).' % (G(p), G(rp), n, G(rp), G(n * rp)), '\\(%s\\approx %s\\); \\(%d\\cdot %s=%s\\).' % (G(p), G(rp), n, G(rp), G(n * rp)))

def b30_exact(r, lv):
    k = PICK(r, [('There are 42 students in our class.', 'Lớp em có 42 học sinh.', True), ('The distance from Ha Noi to Hue is about 660 km.', 'Quãng đường Hà Nội – Huế khoảng 660 km.', False),
                 ('Viet Nam has about 100 million people.', 'Việt Nam có khoảng 100 triệu dân.', False), ('A week has 7 days.', 'Một tuần có 7 ngày.', True), ('The bottle holds about 1.5 liters.', 'Chai nước chứa khoảng 1,5 lít.', False),
                 ('A notebook costs 12 500 VND.', 'Một quyển vở giá 12 500 đồng.', True)])
    return Q4('Is the number in this sentence exact or an estimate? “%s”' % k[0], 'Số liệu trong câu sau là số đúng hay số gần đúng (ước lượng)? “%s”' % k[1], tx('exact', 'số đúng') if k[2] else tx('an estimate', 'số gần đúng'),
              [tx('an estimate', 'số gần đúng') if k[2] else tx('exact', 'số đúng'), tx('neither', 'không phải cả hai'), tx('it cannot be a number', 'không phải số liệu')], 'Words like “about” show an estimate; counted quantities are exact.', 'Từ “khoảng” cho biết số gần đúng; số đếm được là số đúng.')

TF30 = [('Rounding \\(4{,}8\\) to the nearest whole number gives 5.', 'Làm tròn \\(4{,}8\\) đến hàng đơn vị được 5.', True), ('Rounding \\(24{,}037\\) to the nearest tenth gives \\(24{,}1\\).', 'Làm tròn \\(24{,}037\\) đến hàng phần mười được \\(24{,}1\\).', False),
        ('\\(2{,}8\\cdot 495\\approx 1500\\) is an estimate.', '\\(2{,}8\\cdot 495\\approx 1500\\) là một giá trị ước lượng.', True), ('When the digit to the right of the rounding place is 5, we keep the rounding digit.', 'Khi chữ số ngay bên phải hàng làm tròn là 5, ta giữ nguyên chữ số ở hàng làm tròn.', False),
        ('Rounding \\(885{,}5\\) to the nearest ten gives 890.', 'Làm tròn \\(885{,}5\\) đến hàng chục được 890.', True)]

def b30_tf_calc(r, lv):
    v = rd(r, 1, 99, 2); ok = r.random() < .5; res = RND(v, '0.1'); w = res if ok else v.quantize(Dc('0.1'), rounding='ROUND_DOWN') if res != v.quantize(Dc('0.1'), rounding='ROUND_DOWN') else res + Dc('0.1')
    return dict(en='Rounding \\(%s\\) to the nearest tenth gives \\(%s\\).' % (D(v), D(format(w, 'f'))), vi='Làm tròn \\(%s\\) đến hàng phần mười được \\(%s\\).' % (D(v), D(format(w, 'f'))), ans=(w == res),
                ee='The result is \\(%s\\).' % D(format(res, 'f')), ev='Kết quả là \\(%s\\).' % D(format(res, 'f')))

def b30_short(r, lv):
    v = rd(r, 1, 999, 2); res = int(RND(v, '1'))
    return dict(en='Round \\(%s\\) to the nearest whole number.' % D(v), vi='Làm tròn \\(%s\\) đến hàng đơn vị.' % D(v), key=str(res), ee='\\(%s\\approx %d\\).' % (D(v), res), ev='\\(%s\\approx %d\\).' % (D(v), res))

def b30_short2(r, lv):
    v = r.randint(1000, 99999); res = int(RND(Dc(v) / 100, '1')) * 100
    return dict(en='Round %s to the nearest hundred (write the number without spaces).' % G(v).replace('\\,', ' ') if False else 'Round \\(%s\\) to the nearest hundred (write the number without spaces).' % G(v), vi='Làm tròn \\(%s\\) đến hàng trăm (viết số liền, không có dấu cách).' % G(v), key=str(res), ee='\\(%s\\).' % G(res), ev='\\(%s\\).' % G(res))

L30_GROUPS = [[('mcq', b30_round), ('mcq', b30_exact), ('mcq', b30_round)], [('tf', TFQ(TF30)), ('tf', b30_tf_calc)], [('short', b30_short), ('short', b30_short2)],
              [('mcq', b30_round), ('mcq', b30_dp), ('mcq', b30_round)], [('mcq', b30_dp), ('mcq', b30_round), ('mcq', b30_est)],
              [('mcq', b30_est), ('mcq', b30_price), ('mcq', b30_dp)], [('mcq', b30_price), ('mcq', b30_who), ('mcq', b30_est)]]

# =====================================================================================================
# BÀI 31. MỘT SỐ BÀI TOÁN VỀ TỈ SỐ VÀ TỈ SỐ PHẦN TRĂM
# =====================================================================================================
def fs(f):
    f = Fr(f); return str(f.numerator) if f.denominator == 1 else '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)
def b31_ratio(r, lv):
    k = PICK(r, ['class', 'len', 'mass'])
    if k == 'class':
        b, g = r.randint(10, 24), r.randint(10, 24); f = Fr(b, g)
        if b == g: raise AssertionError
        return Q4('Class 6%s has %d boys and %d girls. What is the ratio of boys to girls?' % (PICK(r, 'ABCDE'), b, g), 'Lớp 6%s có %d bạn nam và %d bạn nữ. Tỉ số giữa số bạn nam và số bạn nữ là' % (PICK(r, 'ABCDE'), b, g),
                  fs(f), [fs(x) for x in [1 / f, Fr(b, b + g), Fr(g, b + g)] if x != f], '\\(\\dfrac{%d}{%d}=%s\\).' % (b, g, fs(f)), '\\(\\dfrac{%d}{%d}=%s\\).' % (b, g, fs(f)))
    if k == 'len':
        a, b = r.randint(2, 9) * 10, r.randint(1, 5); f = Fr(a, b * 100)
        return Q4('What is the ratio of %d cm to %d m?' % (a, b), 'Tỉ số giữa %d cm và %d m là' % (a, b), fs(f), [fs(x) for x in [Fr(a, b), 1 / f, Fr(a, b * 10)] if x != f],
                  'Same unit first: \\(%d\\text{ m}=%d\\text{ cm}\\); \\(\\dfrac{%d}{%d}=%s\\).' % (b, b * 100, a, b * 100, fs(f)), 'Đổi về cùng đơn vị: \\(%d\\text{ m}=%d\\text{ cm}\\); \\(\\dfrac{%d}{%d}=%s\\).' % (b, b * 100, a, b * 100, fs(f)))
    a, b = r.randint(2, 9) * 100, r.randint(1, 4); f = Fr(a, b * 1000)
    return Q4('What is the ratio of %d g to %d kg?' % (a, b), 'Tỉ số giữa %d g và %d kg là' % (a, b), fs(f), [fs(x) for x in [Fr(a, b), 1 / f, Fr(a, b * 100)] if x != f],
              '\\(%d\\text{ kg}=%d\\text{ g}\\); \\(\\dfrac{%d}{%d}=%s\\).' % (b, b * 1000, a, b * 1000, fs(f)), '\\(%d\\text{ kg}=%d\\text{ g}\\); \\(\\dfrac{%d}{%d}=%s\\).' % (b, b * 1000, a, b * 1000, fs(f)))

def b31_pct(r, lv):
    T = PICK(r, [20, 25, 40, 50, 80, 200, 250, 400]); a = r.randint(1, T - 1); p = Fr(a * 100, T)
    if p.denominator != 1: raise AssertionError
    p = int(p); k = PICK(r, [('students like football', 'học sinh thích bóng đá', 'students in the survey', 'học sinh được khảo sát'), ('trees are mango trees', 'cây là cây xoài', 'trees in the garden', 'cây trong vườn'), ('questions were answered correctly', 'câu trả lời đúng', 'questions in the test', 'câu hỏi trong bài kiểm tra')])
    return Q4('Out of %d %s, %d %s. What percentage is that?' % (T, k[2], a, k[0]), 'Trong %d %s có %d %s. Số đó chiếm bao nhiêu phần trăm?' % (T, k[3], a, k[1]),
              '%d\\%%' % p, ['%s\\%%' % x for x in [str(a), D(Dc(a) / Dc(T)), str(100 - p)] if x != str(p)][:3] + ['%d\\%%' % (p + 10)],
              '\\(\\dfrac{%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (a, T, p), '\\(\\dfrac{%d}{%d}\\cdot 100\\%%=%d\\%%\\).' % (a, T, p))

def b31_of(r, lv):
    p = PICK(r, [5, 10, 15, 20, 25, 30, 40, 60, 75]); T = 1000 * r.randint(20, 400); v = T * p // 100
    if T * p % 100: raise AssertionError
    k = PICK(r, ['discount', 'pay', 'save'])
    if k == 'discount':
        return Q4('A shop offers a %d%% discount on a bag that costs %s VND. What is the sale price?' % (p, P(T)), 'Một cửa hàng giảm giá %d%% cho chiếc cặp giá %s đồng. Giá sau khi giảm là bao nhiêu?' % (p, P(T)),
                  tx('%s VND' % P(T - v), '%s đồng' % P(T - v)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [v, T + v, T - p * 1000]],
                  'Discount \\(%s\\cdot\\dfrac{%d}{100}=%s\\); price \\(%s-%s=%s\\).' % (G(T), p, G(v), G(T), G(v), G(T - v)), 'Số tiền giảm \\(%s\\cdot\\dfrac{%d}{100}=%s\\); giá mới \\(%s-%s=%s\\).' % (G(T), p, G(v), G(T), G(v), G(T - v)))
    return Q4('Find %d%% of %s VND.' % (p, P(T)), 'Tìm %d%% của %s đồng.' % (p, P(T)), tx('%s VND' % P(v), '%s đồng' % P(v)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [T - v, v * 10, T // p * 10 if T // p * 10 != v else v + 1000]],
              '\\(%s\\cdot\\dfrac{%d}{100}=%s\\).' % (G(T), p, G(v)), '\\(%s\\cdot\\dfrac{%d}{100}=%s\\).' % (G(T), p, G(v)))

def b31_whole(r, lv):
    p = PICK(r, [20, 25, 40, 50, 60, 75, 80]); T = PICK(r, [40, 60, 75, 80, 100, 120, 200]); v = T * p / 100
    if v != int(v): raise AssertionError
    v = int(v); nm = PICK(r, NAMES)
    return Q4('In a class election, %s received %d votes, which is %d%% of all the votes. How many students voted?' % (nm, v, p), 'Trong cuộc bầu lớp trưởng, bạn %s được %d phiếu, chiếm %d%% tổng số phiếu. Có bao nhiêu học sinh bỏ phiếu?' % (nm, v, p),
              str(T), [str(x) for x in [v * p // 100 if v * p // 100 else T + 5, T + v if T + v != T else T + 10, v * 100 // (100 - p) if v * 100 // (100 - p) != T else T - 5]],
              '\\(%d\\div\\dfrac{%d}{100}=%d\\cdot\\dfrac{100}{%d}=%d\\).' % (v, p, v, p, T), '\\(%d:\\dfrac{%d}{100}=%d\\cdot\\dfrac{100}{%d}=%d\\).' % (v, p, v, p, T))

def b31_interest(r, lv):
    T = 1000000 * r.randint(2, 50); p = PICK(r, [Dc('5'), Dc('6'), Dc('4.5'), Dc('5.5')]); i = T * p / 100
    if i != int(i): raise AssertionError
    i = int(i)
    return Q4('A family deposits %s VND in a bank at an interest rate of %s%% per year. How much interest do they receive after one year?' % (P(T), DT(p)[0]), 'Một gia đình gửi tiết kiệm %s đồng với lãi suất %s%% một năm. Sau một năm họ nhận được bao nhiêu tiền lãi?' % (P(T), DT(p)[1]),
              tx('%s VND' % P(i), '%s đồng' % P(i)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [T + i, i * 10, i // 10]], '\\(%s\\cdot %s\\%%=%s\\).' % (G(T), D(p), G(i)), '\\(%s\\cdot %s\\%%=%s\\).' % (G(T), D(p), G(i)))

def b31_conv(r, lv):
    k = PICK(r, ['todec', 'tofrac', 'topct'])
    if k == 'todec':
        p = r.randint(1, 150); v = Dc(p) / 100
        return Q4('Write \\(%d\\%%\\) as a decimal.' % p, 'Viết \\(%d\\%%\\) dưới dạng số thập phân.' % p, D(v), [D(x) for x in opts(v, [v * 10, v / 10, Dc(p)])], '\\(%d\\%%=\\dfrac{%d}{100}=%s\\).' % (p, p, D(v)), '\\(%d\\%%=\\dfrac{%d}{100}=%s\\).' % (p, p, D(v)))
    if k == 'tofrac':
        p = PICK(r, [5, 10, 20, 25, 40, 50, 60, 75, 80, 125]); f = Fr(p, 100)
        return Q4('Write \\(%d\\%%\\) as a fraction in simplest form.' % p, 'Viết \\(%d\\%%\\) dưới dạng phân số tối giản.' % p, fs(f), [fs(x) for x in [Fr(p, 10), 1 / f, Fr(p, 1000)] if x != f], '\\(\\dfrac{%d}{100}=%s\\).' % (p, fs(f)), '\\(\\dfrac{%d}{100}=%s\\).' % (p, fs(f)))
    v = rd(r, 0.01, 1.5, 2); p = v * 100
    return Q4('Write \\(%s\\) as a percentage.' % D(v), 'Viết \\(%s\\) dưới dạng tỉ số phần trăm.' % D(v), '%s\\%%' % D(p), ['%s\\%%' % D(x) for x in opts(p, [v, p / 10, p * 10])], '\\(%s=%s\\%%\\).' % (D(v), D(p)), '\\(%s=%s\\%%\\).' % (D(v), D(p)))

TF31 = [('\\(25\\%=\\dfrac{1}{4}=0{,}25\\).', '\\(25\\%=\\dfrac{1}{4}=0{,}25\\).', True), ('To express \\(a\\) as a percentage of \\(b\\), calculate \\(\\dfrac{a}{b}\\cdot 100\\%\\).', 'Tỉ số phần trăm của \\(a\\) và \\(b\\) là \\(\\dfrac{a}{b}\\cdot 100\\%\\).', True),
        ('The ratio of 50 cm to 2 m is \\(\\dfrac{50}{2}\\).', 'Tỉ số giữa 50 cm và 2 m là \\(\\dfrac{50}{2}\\).', False), ('If 20% of a number is 40, the number is 8.', 'Nếu 20% của một số là 40 thì số đó là 8.', False),
        ('To find 30% of a number, multiply the number by \\(\\dfrac{30}{100}\\).', 'Muốn tìm 30% của một số, ta nhân số đó với \\(\\dfrac{30}{100}\\).', True)]

def b31_tf_calc(r, lv):
    p = PICK(r, [10, 20, 25, 50]); T = 20 * r.randint(2, 30); ok = r.random() < .5; v = T * p // 100; w = v if ok else T * 100 // p
    return dict(en='%d%% of %d is %d.' % (p, T, w), vi='%d%% của %d là %d.' % (p, T, w), ans=ok, ee='\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (T, p, v), ev='\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (T, p, v))

def b31_short(r, lv):
    q = b31_whole(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b31_short2(r, lv):
    p = PICK(r, [10, 20, 25, 30, 40, 50, 75]); T = 4 * r.randint(5, 60); v = T * p / 100
    if v != int(v): raise AssertionError
    return dict(en='Find %d%% of %d.' % (p, T), vi='Tìm %d%% của %d.' % (p, T), key=str(int(v)), ee='\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (T, p, v), ev='\\(%d\\cdot\\dfrac{%d}{100}=%d\\).' % (T, p, v))

L31_GROUPS = [[('mcq', b31_ratio), ('mcq', b31_conv), ('mcq', b31_ratio)], [('tf', TFQ(TF31)), ('tf', b31_tf_calc)], [('short', b31_short), ('short', b31_short2)],
              [('mcq', b31_conv), ('mcq', b31_ratio), ('mcq', b31_pct)], [('mcq', b31_pct), ('mcq', b31_of), ('mcq', b31_conv)],
              [('mcq', b31_of), ('mcq', b31_whole), ('mcq', b31_pct)], [('mcq', b31_whole), ('mcq', b31_interest), ('mcq', b31_of)]]

def _ctx(f):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); n = r.randint(1, 12)
        q['en'] = 'Question %d, %s’s group: ' % (n, nm) + q['en']; q['vi'] = 'Câu %d, nhóm bạn %s: ' % (n, nm) + q['vi']; return q
    g.__name__ = f.__name__; return g
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g):
            if _b.__name__ in ('b30_exact',) and _k == 'mcq': _g[_i] = (_k, _ctx(_b))
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
