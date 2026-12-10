# -*- coding: utf-8 -*-
"""Bộ sinh ĐỀ KIỂM TRA THEO BÀI (10/12/2026) – thư viện chung.

Cấu trúc đề (theo Công văn 7991, bỏ tự luận) – thang 10:
  Phần I  : 12 câu trắc nghiệm 4 phương án – 3 điểm (0,25/câu)   → 8 Nhận biết + 4 Thông hiểu
  Phần II :  4 câu đúng/sai, mỗi câu 4 ý      – 4 điểm (1/câu)   → ý a, b Nhận biết; c Thông hiểu; d Vận dụng
  Phần III:  6 câu trả lời ngắn              – 3 điểm (0,5/câu) → 4 Thông hiểu + 2 Vận dụng
  ⇒ theo điểm: Nhận biết 4 – Thông hiểu 4 – Vận dụng 2 (40% – 40% – 20%).

Mỗi bài học khai báo 22 "ô" (slot) theo đúng thứ tự trên; mỗi ô là một hàm sinh nhận random.Random và trả về một câu.
tools/exam/build.py gọi mỗi ô nhiều lần (khác hạt giống) để có nhiều biến thể cùng dạng, cùng mức độ.
Ngân hàng (CÓ ĐÁP ÁN) chỉ lưu trên Google Drive của giáo viên, KHÔNG đưa lên GitHub.
"""
from fractions import Fraction as F
import math

PLAN = [('I', 'NB')] * 8 + [('I', 'TH')] * 4 + [('II', 'NB,NB,TH,VD')] * 4 + [('III', 'TH')] * 4 + [('III', 'VD')] * 2


# ---------------- định dạng số, biểu thức ----------------
def num(x):
    """Số dạng TeX: nguyên, phân số \\dfrac, thập phân dùng dấu phẩy."""
    if isinstance(x, float):
        s = ('%.4f' % x).rstrip('0').rstrip('.')
        return s.replace('.', '{,}')
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = '-' if x < 0 else ''
    return '%s\\dfrac{%d}{%d}' % (s, abs(x.numerator), x.denominator)


def ans_text(x, nd=2):
    """Đáp án Phần III (tối đa 4 kí tự theo phiếu trả lời): số nguyên hoặc thập phân dấu phẩy."""
    if isinstance(x, F) and x.denominator == 1:
        x = x.numerator
    if isinstance(x, int):
        return str(x)
    t = float(x) * 10 ** nd
    if abs(abs(t - math.floor(t)) - .5) < 1e-7:
        raise ValueError('làm tròn rơi đúng nửa đơn vị – dễ gây tranh cãi, sinh lại')
    v = round(float(x), nd)
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return ('%.*f' % (nd, v)).rstrip('0').rstrip('.').replace('.', ',')


def poly(c, var='x'):
    """Đa thức từ hệ số bậc cao → thấp, ví dụ [1,-3,0,2] → x^3-3x^2+2."""
    n = len(c) - 1
    out = []
    for i, a in enumerate(c):
        a = F(a)
        if a == 0:
            continue
        k = n - i
        mono = '' if k == 0 else (var if k == 1 else '%s^{%d}' % (var, k))
        sgn = '-' if a < 0 else '+'
        A = abs(a)
        coef = num(A) if (A != 1 or k == 0) else ''
        out.append((sgn, coef + mono))
    if not out:
        return '0'
    s = ''.join(('%s%s' % (sg, t)) if i else (('-' if sg == '-' else '') + t) for i, (sg, t) in enumerate(out))
    return s


def lin(a, b, var='x'):
    return poly([a, b], var)


def peval(c, x):
    v = F(0)
    for a in c:
        v = v * x + F(a)
    return v


def deriv(c):
    n = len(c) - 1
    return [F(a) * (n - i) for i, a in enumerate(c[:-1])]


def iv(a, b):
    """Khoảng (a; b) với ±∞."""
    f = lambda t: '-\\infty' if t == '-inf' else '+\\infty' if t == 'inf' else num(t)
    return '\\left(%s;\\,%s\\right)' % (f(a), f(b))


def m(t):
    return '\\(' + t + '\\)'


def fx(name='f(x)'):
    return name


# ---------------- bảng xét dấu / bảng biến thiên (HTML) ----------------
def sign_table(xs, signs, fname="f'(x)", zero_at=None, undefined_at=()):
    """xs: các mốc bên trong (không gồm ±∞); signs: len(xs)+1 dấu '+'/'-'.
    Tại mốc: '0' (mặc định) hoặc '||' nếu không xác định."""
    head = ['\\(-\\infty\\)'] + [m(num(x)) for x in xs] + ['\\(+\\infty\\)']
    row = []
    for i, s in enumerate(signs):
        row.append('\\(%s\\)' % s)
        if i < len(xs):
            row.append('||' if xs[i] in undefined_at else '\\(0\\)')
    hx = ''.join('<td>%s</td>%s' % (h, '<td></td>' if i < len(head) - 1 else '') for i, h in enumerate(head))
    return ('<table class="bbt"><tr><th>\\(x\\)</th>%s</tr><tr><th>\\(%s\\)</th><td></td>%s<td></td></tr></table>'
            % (hx, fname, ''.join('<td>%s</td>' % c for c in row)))


def var_table(xs, signs, vals, fname='f(x)', ends=('-inf', 'inf')):
    """Bảng biến thiên: vals[i] = giá trị tại mốc xs[i]; ends = giới hạn hai đầu ('-inf'/'inf'/số)."""
    T = lambda t: '-\\infty' if t == '-inf' else '+\\infty' if t == 'inf' else num(t)
    cols = ['\\(-\\infty\\)'] + [m(num(x)) for x in xs] + ['\\(+\\infty\\)']
    n = len(cols)
    r1 = ''.join('<td>%s</td>%s' % (c, '<td></td>' if i < n - 1 else '') for i, c in enumerate(cols))
    r2 = ''
    for i, s in enumerate(signs):
        r2 += '<td></td><td>\\(%s\\)</td>' % s
        if i < len(xs):
            pass
    r2 = ''.join('<td></td><td>\\(%s\\)</td>' % s for s in signs)
    r2 = '<td></td>' + ''.join('<td>\\(%s\\)</td>%s' % (s, '<td>\\(0\\)</td>' if i < len(xs) else '') for i, s in enumerate(signs)) + '<td></td>'
    # hàng giá trị: đặt giá trị ở cột mốc, mũi tên ↗/↘ ở cột khoảng
    allv = [ends[0]] + list(vals) + [ends[1]]
    r3 = ''
    for i in range(n):
        r3 += '<td>\\(%s\\)</td>' % T(allv[i])
        if i < n - 1:
            r3 += '<td class="arr">%s</td>' % ('↗' if signs[i] == '+' else '↘')
    return ('<table class="bbt"><tr><th>\\(x\\)</th>%s</tr><tr><th>\\(%s\\)</th>%s</tr><tr><th>\\(%s\\)</th>%s</tr></table>'
            % (r1, "f'(x)" if fname == 'f(x)' else "y'", r2, fname if fname != 'f(x)' else 'f(x)', r3))


# ---------------- dựng câu hỏi ----------------
def mcq(rng, q, correct, wrong, sol, lv):
    opts = [correct] + [w for w in wrong if w != correct]
    seen, uniq = set(), []
    for o in opts:
        if o not in seen:
            seen.add(o)
            uniq.append(o)
    if len(uniq) < 4:
        raise ValueError('ít phương án')
    uniq = uniq[:4]
    order = list(range(4))
    rng.shuffle(order)
    return {'part': 1, 'lv': lv, 'q': q, 'opts': [uniq[i] for i in order], 'ans': order.index(0), 'sol': sol}


def tf(stem, items, sol):
    """items: [(phát biểu, đúng/sai, mức)] × 4"""
    assert len(items) == 4
    return {'part': 2, 'q': stem, 'items': [{'s': s, 'ans': bool(a), 'lv': lv} for s, a, lv in items], 'sol': sol}


def short(q, ans, sol, lv):
    a = ans_text(ans) if not isinstance(ans, str) else ans
    assert len(a) <= 4, a          # phiếu trả lời ngắn: 4 ô, dấu "-" và "," mỗi dấu chiếm một ô
    return {'part': 3, 'lv': lv, 'q': q, 'ans': a, 'sol': sol}


def pick(rng, seq, k=None):
    return rng.choice(seq) if k is None else rng.sample(seq, k)


def nz(rng, lo, hi):
    while True:
        v = rng.randint(lo, hi)
        if v:
            return v


def fit4(x):
    """Làm tròn để đáp án vừa 4 ô: trả về (chuỗi đáp án, cụm 'làm tròn đến …' hoặc '')."""
    x = float(x)
    if abs(x - round(x)) < 1e-9 and len(str(int(round(x)))) <= 4:
        return str(int(round(x))), ''
    for nd, word in ((2, 'hàng phần trăm'), (1, 'hàng phần chục'), (0, 'hàng đơn vị')):
        a = ans_text(x, nd)
        if len(a) <= 4:
            return a, word
    raise ValueError('không vừa 4 ô')
