# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương VI. Phân thức đại số (Bài 21–24).
Phân thức được dựng từ các nhân tử đã biết (Poly của sp_g8) nên đáp án rút gọn luôn đúng.
Dấu chia (Q10): đề tiếng Anh viết \\div, tiếng Việt viết ":"."""
from fractions import Fraction as F
from sp_g9 import tx, pick_opts, BANK, ABCD_TITLES
from sp_g8 import Poly
from sp_g8b import PICK, num, vn
from sp_g8c import E, V, nopt, fr

X = Poly.of([(1, (1, 0, 0))]); Y = Poly.of([(1, (0, 1, 0))])
def C(c): return Poly.of([(c, (0, 0, 0))])
def L(a, b): return X * a + C(b)            # a x + b
def mono(c, i, j=0): return Poly.of([(c, (i, j, 0))])
def P(p): return p.tex()
def Pp(p):
    """Đa thức trong ngoặc khi có từ hai hạng tử."""
    return '(%s)' % p.tex() if len(p) > 1 else p.tex()
def prod(*ps):
    q = C(1)
    for p in ps: q = q * p
    return q
def ptx(*ps):
    """Viết tích các nhân tử (dạng chưa khai triển), hệ số đứng trước."""
    cs = [p for p in ps if len(p) == 1 and list(p)[0] == (0, 0, 0)]; rest = [p for p in ps if p not in cs]
    c = 1
    for p in cs: c *= list(p.values())[0]
    s = ''.join(Pp(p) if len(rest) > 1 or len(p) > 1 else p.tex() for p in rest)
    if c == 1: return s or '1'
    if c == -1: return '-' + s
    return fr(c) + s if s else fr(c)
def D(a, b): return '\\dfrac{%s}{%s}' % (a, b)
def DF(n, d): return D(P(n), P(d))

def Q(en, vi, good, bads, ee, ev, fig=None):
    d = dict(en=en, vi=vi, opts=[good] + list(bads), ans=0, ee=ee, ev=ev)
    assert len(d['opts']) == 4 and len(set(d['opts'])) == 4
    return d

def nz(r, lo=1, hi=6): return r.choice([i for i in range(-hi, hi + 1) if abs(i) >= lo])
def ival(p, x): return p.at(x)

# =====================================================================================================
# BÀI 21. PHÂN THỨC ĐẠI SỐ
# =====================================================================================================
def b21_parts(r, lv):
    a, b, c, d = nz(r), nz(r), r.randint(1, 4), nz(r)
    n, m = L(a, b), L(c, d)
    w = r.choice(['num', 'den'])
    good, bad = (P(n), P(m)) if w == 'num' else (P(m), P(n))
    return Q('In the algebraic fraction \\(%s\\), the %s is' % (DF(n, m), 'numerator' if w == 'num' else 'denominator'),
             'Trong phân thức \\(%s\\), %s là' % (DF(n, m), 'tử thức' if w == 'num' else 'mẫu thức'),
             good, [bad, '%s+%s' % (Pp(n), Pp(m)), DF(m, n)],
             'In \\(\\dfrac{A}{B}\\), \\(A\\) is the numerator and \\(B\\) the denominator.', 'Trong \\(\\dfrac{A}{B}\\), \\(A\\) là tử thức, \\(B\\) là mẫu thức.')

def b21_cond(r, lv):
    k = r.choice(['lin', 'two', 'mono'])
    num_ = L(nz(r, 1, 3), nz(r))
    if k == 'lin':
        c = r.randint(1, 4); x0 = nz(r); den = L(c, -c * x0)
        g = 'x\\ne %d' % x0; bs = ['x\\ne %d' % -x0, 'x\\ne %d' % (-c * x0) if -c * x0 not in (x0, -x0) else 'x\\ne %d' % (x0 + 1), 'x=%d' % x0]
        ee = '\\(%s\\ne 0\\Leftrightarrow x\\ne %d\\).' % (P(den), x0)
    elif k == 'two':
        a = nz(r); den = X * L(1, -a)
        g = 'x\\ne 0,\\ x\\ne %d' % a; bs = ['x\\ne %d' % a, 'x\\ne 0,\\ x\\ne %d' % -a, 'x\\ne 0']
        ee = '\\(x(x%+d)\\ne 0\\Leftrightarrow x\\ne 0\\) and \\(x\\ne %d\\).' % (-a, a)
    else:
        den = mono(r.randint(2, 6), r.randint(1, 3)); g = 'x\\ne 0'; bs = ['x\\ne 1', 'x>0', 'x\\ne %d' % list(den.values())[0]]
        ee = '\\(%s\\ne 0\\Leftrightarrow x\\ne 0\\).' % P(den)
    den_tex = ptx(X, L(1, -a)) if k == 'two' else P(den)
    return Q('The algebraic fraction \\(%s\\) is defined when' % D(P(num_), den_tex), 'Điều kiện xác định của phân thức \\(%s\\) là' % D(P(num_), den_tex),
             g, bs, ee.replace(' and ', ' and '), ee.replace(' and ', ' và '))

def b21_value(r, lv):
    a, b, c, d = nz(r, 1, 3), nz(r), 1, nz(r)
    n, m = L(a, b), X * X + C(d) if r.random() < .5 else L(c, d)
    x = nz(r, 1, 4); dv = ival(m, x)
    if dv == 0: raise AssertionError
    v = ival(n, x) / dv
    if v.denominator not in (1, 2, 4, 5): raise AssertionError
    return Q('Find the value of \\(%s\\) at \\(x=%d\\).' % (DF(n, m), x), 'Tính giá trị của phân thức \\(%s\\) tại \\(x=%d\\).' % (DF(n, m), x),
             vn(v), [vn(t) for t in dict.fromkeys([-v, ival(n, x), v + 1, ival(n, -x) / (ival(m, -x) or 1), dv]) if t != v][:3],
             '\\(%s=%s\\).' % (D(vn(ival(n, x)), vn(dv)), vn(v)), '\\(%s=%s\\).' % (D(vn(ival(n, x)), vn(dv)), vn(v)))

def _eqpair(r):
    a = nz(r, 1, 5); c = r.choice([x for x in range(-5, 6) if x not in (0, a, -a)])
    A, B = (X, L(1, a)) if r.random() < .5 else (C(r.randint(2, 5)), L(1, a))
    k = L(1, c)
    return A, B, k

def b21_equal(r, lv):
    A, B, k = _eqpair(r)
    good = DF(A * k, B * k); bads = [DF(A + k, B + k), DF(A * k, B), DF(A, B * k)]
    return Q('Which algebraic fraction is equal to \\(%s\\)?' % DF(A, B), 'Phân thức nào bằng phân thức \\(%s\\)?' % DF(A, B), good, bads,
             'Multiply the numerator and the denominator by the same polynomial \\(%s\\); check: \\(%s\\cdot %s=%s\\cdot %s\\).' % (P(k), Pp(A), Pp(B * k), Pp(B), Pp(A * k)),
             'Nhân cả tử và mẫu với cùng đa thức \\(%s\\); kiểm tra: \\(%s\\cdot %s=%s\\cdot %s\\).' % (P(k), Pp(A), Pp(B * k), Pp(B), Pp(A * k)))

def b21_missing(r, lv):
    a = r.randint(1, 6); A = r.choice([X, C(r.randint(2, 5)), L(1, r.choice([x for x in range(-4, 5) if x not in (0, a, -a)]))])
    B = L(1, -a); k = L(1, a); good = A * k
    return Q('Find the polynomial \\(M\\) such that \\(%s=%s\\).' % (DF(A, B), D('M', P(B * k))), 'Tìm đa thức \\(M\\) sao cho \\(%s=%s\\).' % (DF(A, B), D('M', P(B * k))),
             P(good), [P(x) for x in dict.fromkeys([A * L(1, -a), A + k, A * C(a)]) if P(x) != P(good)][:3],
             '\\(%s=%s\\), so the denominator was multiplied by \\(%s\\): \\(M=%s\\cdot %s=%s\\).' % (P(B * k), ptx(B, k), P(k), Pp(A), Pp(k), P(good)),
             '\\(%s=%s\\) nên mẫu đã nhân với \\(%s\\): \\(M=%s\\cdot %s=%s\\).' % (P(B * k), ptx(B, k), P(k), Pp(A), Pp(k), P(good)))

def b21_speed(r, lv):
    d = PICK(r, [24, 30, 36, 42, 48, 60]); v = PICK(r, [x for x in (4, 5, 6, 8, 10, 12, 15, 20) if d % x == 0 or (d * 2) % x == 0])
    t = F(d, v)
    return Q(E('A cyclist travels %(d)s km at a speed of \\(x\\) km/h. Write the travel time as an algebraic fraction and find it when \\(x=%(v)s\\).', d=d, v=v),
             V('Một người đi xe đạp quãng đường %(d)s km với vận tốc \\(x\\) km/h. Viết thời gian đi dưới dạng phân thức và tính thời gian đó khi \\(x=%(v)s\\).', d=d, v=v),
             tx('\\(\\dfrac{%d}{x}\\) h; %s h' % (d, num(t)), '\\(\\dfrac{%d}{x}\\) giờ; %s giờ' % (d, vn(t))),
             [tx('\\(\\dfrac{x}{%d}\\) h; %s h' % (d, num(F(v, d))), '\\(\\dfrac{x}{%d}\\) giờ; %s giờ' % (d, vn(F(v, d)))),
              tx('\\(%dx\\) h; %d h' % (d, d * v), '\\(%dx\\) giờ; %d giờ' % (d, d * v)),
              tx('\\(\\dfrac{%d}{x}\\) h; %s h' % (d, num(t + 1)), '\\(\\dfrac{%d}{x}\\) giờ; %s giờ' % (d, vn(t + 1)))],
             E('time = distance ÷ speed \\(=\\dfrac{%(d)s}{x}\\); at \\(x=%(v)s\\): \\(\\dfrac{%(d)s}{%(v)s}=%(t)s\\) h.', d=d, v=v, t=t),
             V('thời gian = quãng đường : vận tốc \\(=\\dfrac{%(d)s}{x}\\); khi \\(x=%(v)s\\): \\(\\dfrac{%(d)s}{%(v)s}=%(t)s\\) giờ.', d=d, v=v, t=t))

def b21_price(r, lv):
    T = PICK(r, [120, 150, 180, 240, 300]); n = PICK(r, [x for x in (4, 5, 6, 8, 10, 12, 15, 20) if T % x == 0])
    return Q(E('A class spends %(T)s thousand dong on \\(x\\) notebooks of the same price. Which fraction gives the price of one notebook (thousand dong), and what is it when \\(x=%(n)s\\)?', T=T, n=n),
             V('Một lớp mua \\(x\\) quyển vở cùng giá hết %(T)s nghìn đồng. Phân thức nào biểu thị giá một quyển vở (nghìn đồng) và giá đó bằng bao nhiêu khi \\(x=%(n)s\\)?', T=T, n=n),
             '\\dfrac{%d}{x};\\ %d' % (T, T // n), ['\\dfrac{x}{%d};\\ %d' % (T, T // n), '%dx;\\ %d' % (T, T * n), '\\dfrac{%d}{x};\\ %d' % (T, T // n + 2)],
             E('price \\(=\\dfrac{%(T)s}{x}\\); \\(\\dfrac{%(T)s}{%(n)s}=%(p)s\\) thousand dong.', T=T, n=n, p=T // n),
             V('giá \\(=\\dfrac{%(T)s}{x}\\); \\(\\dfrac{%(T)s}{%(n)s}=%(p)s\\) nghìn đồng.', T=T, n=n, p=T // n))

def b21_tf_eq(r, lv):
    a = r.randint(1, 6); ok = r.random() < .5
    lhs = D(P(L(1, -a)), P(X * X - C(a * a))); rhs = D('1', P(L(1, a) if ok else L(1, -a)))
    return dict(en='\\(%s=%s\\)' % (lhs, rhs) + ' (for the values of \\(x\\) where both are defined).', vi='\\(%s=%s\\)' % (lhs, rhs) + ' (với các giá trị của \\(x\\) làm hai phân thức xác định).', ans=ok,
                ee='Cross products: \\((x-%d)(x+%d)=x^2-%d\\), so \\(\\dfrac{x-%d}{x^2-%d}=\\dfrac{1}{x+%d}\\).' % (a, a, a * a, a, a * a, a),
                ev='Nhân chéo: \\((x-%d)(x+%d)=x^2-%d\\) nên \\(\\dfrac{x-%d}{x^2-%d}=\\dfrac{1}{x+%d}\\).' % (a, a, a * a, a, a * a, a))

def b21_tf_def(r, lv):
    a = nz(r); c = r.randint(1, 3); den = L(c, -c * a); ok = r.random() < .5; x = PICK(r, [v for v in range(-6, 7) if v != a]) if ok else a
    n = L(1, nz(r))
    return dict(en='The fraction \\(%s\\) is defined at \\(x=%d\\).' % (DF(n, den), x), vi='Phân thức \\(%s\\) xác định tại \\(x=%d\\).' % (DF(n, den), x), ans=x != a,
                ee='The denominator is 0 only at \\(x=%d\\).' % a, ev='Mẫu thức bằng 0 chỉ khi \\(x=%d\\).' % a)

def b21_short_val(r, lv):
    for _ in range(50):
        a, b, d = nz(r, 1, 3), nz(r), nz(r); x = nz(r, 1, 5); n, m = L(a, b), L(1, d)
        if ival(m, x) and (ival(n, x) / ival(m, x)).denominator == 1: break
    else: raise AssertionError
    v = ival(n, x) / ival(m, x)
    return dict(en='Find the value of \\(%s\\) at \\(x=%d\\).' % (DF(n, m), x), vi='Tính giá trị của phân thức \\(%s\\) tại \\(x=%d\\).' % (DF(n, m), x),
                key=str(v), ee='\\(%s=%s\\).' % (D(ival(n, x), ival(m, x)), v), ev='\\(%s=%s\\).' % (D(ival(n, x), ival(m, x)), v))

def b21_short_cond(r, lv):
    c = r.randint(2, 5); a = nz(r); den = L(c, -c * a); n = L(1, nz(r))
    return dict(en='For which value of \\(x\\) is the fraction \\(%s\\) not defined?' % DF(n, den), vi='Phân thức \\(%s\\) không xác định tại giá trị nào của \\(x\\)?' % DF(n, den),
                key=str(a), ee='\\(%s=0\\Leftrightarrow x=%d\\).' % (P(den), a), ev='\\(%s=0\\Leftrightarrow x=%d\\).' % (P(den), a))

L21_GROUPS = [[('mcq', b21_parts), ('mcq', b21_cond), ('mcq', b21_value)], [('tf', b21_tf_eq), ('tf', b21_tf_def)], [('short', b21_short_val), ('short', b21_short_cond)],
              [('mcq', b21_parts), ('mcq', b21_cond), ('mcq', b21_cond)], [('mcq', b21_value), ('mcq', b21_equal), ('mcq', b21_value)],
              [('mcq', b21_equal), ('mcq', b21_missing), ('mcq', b21_missing)], [('mcq', b21_speed), ('mcq', b21_price), ('mcq', b21_speed)]]

# =====================================================================================================
# BÀI 22. TÍNH CHẤT CƠ BẢN CỦA PHÂN THỨC
# =====================================================================================================
def b22_sign(r, lv):
    a = r.randint(1, 7); b = r.choice([x for x in range(-6, 7) if x not in (0, a, -a)])
    n, m = L(-1, a), L(1, b)          # (a - x)/(x + b)
    good = '-%s' % DF(L(1, -a), m); bads = [DF(L(1, -a), m), '-%s' % DF(L(1, a), m), DF(L(1, a), m)]
    return Q('Which fraction is equal to \\(%s\\)?' % DF(n, m), 'Phân thức nào bằng phân thức \\(%s\\)?' % DF(n, m), good, bads,
             'Sign rule: \\(\\dfrac{A}{B}=\\dfrac{-A}{-B}=-\\dfrac{-A}{B}\\); here \\(-(%s)=%s\\).' % (P(n), P(L(1, -a))),
             'Quy tắc đổi dấu: \\(\\dfrac{A}{B}=\\dfrac{-A}{-B}=-\\dfrac{-A}{B}\\); ở đây \\(-(%s)=%s\\).' % (P(n), P(L(1, -a))))

def b22_mono(r, lv):
    while True:
        g = r.randint(2, 6); p, q = r.randint(1, 5), r.randint(1, 5)
        if __import__('math').gcd(p, q) == 1 and (p, q) != (1, 1): break
    i1, i2, j1, j2 = r.randint(1, 4), r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)
    if i1 == i2 or j1 == j2: raise AssertionError
    n = mono(g * p, i1, j1); m = mono(g * q, i2, j2)
    ni, mi = max(i1 - i2, 0), max(i2 - i1, 0); nj, mj = max(j1 - j2, 0), max(j2 - j1, 0)
    good = DF(mono(p, ni, nj), mono(q, mi, mj))
    bads = [DF(mono(q, ni, nj), mono(p, mi, mj)), DF(mono(p, mi, mj) if (mi or mj) else mono(p, ni + 1, nj), mono(q, ni, nj) if (ni or nj) else mono(q, mi + 1, mj)), DF(mono(g * p, ni, nj), mono(q, mi, mj))]
    return Q('Simplify \\(%s\\).' % DF(n, m), 'Rút gọn phân thức \\(%s\\).' % DF(n, m), good, bads,
             'Divide the numerator and the denominator by the common factor \\(%s\\).' % P(mono(g, min(i1, i2), min(j1, j2))),
             'Chia cả tử và mẫu cho nhân tử chung \\(%s\\).' % P(mono(g, min(i1, i2), min(j1, j2))))

WR = [None]

def _simp(r):
    a = r.randint(1, 6); k = r.choice(['dsq', 'sq', 'com'])
    if k == 'dsq':      # (x^2 - a^2)/(x^2 + a x) = (x - a)/x
        WR[0] = DF(L(1, a), X)
        return X * X - C(a * a), X * X + X * a, L(1, -a), X, '%s=%s,\\ %s=%s' % (P(X * X - C(a * a)), ptx(L(1, -a), L(1, a)), P(X * X + X * a), ptx(X, L(1, a)))
    if k == 'sq':       # (x^2+2ax+a^2)/(x^2-a^2) = (x+a)/(x-a)
        WR[0] = DF(L(1, -a), L(1, a))
        return L(1, a) * L(1, a), X * X - C(a * a), L(1, a), L(1, -a), '%s=%s^2,\\ %s=%s' % (P(L(1, a) * L(1, a)), Pp(L(1, a)), P(X * X - C(a * a)), ptx(L(1, -a), L(1, a)))
    c = r.randint(2, 6)  # (c x + c a)/(x^2 + a x) = c/x
    WR[0] = DF(C(c), L(1, a))
    return L(c, c * a), X * X + X * a, C(c), X, '%s=%s,\\ %s=%s' % (P(L(c, c * a)), ptx(C(c), L(1, a)), P(X * X + X * a), ptx(X, L(1, a)))

def b22_simp(r, lv):
    n, m, gn, gm, fac = _simp(r)
    good = DF(gn, gm); bads = [x for x in dict.fromkeys([DF(gm, gn), WR[0], DF(gn * C(-1), gm), DF(gn, gm * C(2))]) if x != good][:3]
    return Q('Simplify \\(%s\\).' % DF(n, m), 'Rút gọn phân thức \\(%s\\).' % DF(n, m), good, bads,
             'Factorize: \\(%s\\); cancel the common factor.' % fac, 'Phân tích: \\(%s\\); chia cả tử và mẫu cho nhân tử chung.' % fac)

def b22_lcd(r, lv):
    a = r.randint(1, 6); k = r.choice(['dsq', 'mono'])
    if k == 'dsq':
        f1, f2 = D('1', P(X * X - C(a * a))), D('3', P(L(1, a)))
        good = ptx(L(1, -a), L(1, a)); bads = [ptx(X * X - C(a * a), L(1, a)), P(L(1, a)), ptx(L(1, -a), L(1, a), L(1, a))]
        ee = '\\(x^2-%d=(x-%d)(x+%d)\\) already contains \\(x+%d\\).' % (a * a, a, a, a); ev = '\\(x^2-%d=(x-%d)(x+%d)\\) đã chứa \\(x+%d\\).' % (a * a, a, a, a)
    else:
        p, q = r.sample([2, 3, 4, 5, 6], 2); i, j = r.sample([1, 2, 3], 2)
        f1, f2 = D('1', P(mono(p, i))), D('1', P(mono(q, j))); l = p * q // __import__('math').gcd(p, q)
        good = P(mono(l, max(i, j))); bads = [P(mono(p * q, i + j)), P(mono(l, min(i, j))), P(mono(p + q, max(i, j)))]
        if P(mono(p * q, i + j)) == good: bads[0] = P(mono(p * q, max(i, j) + 1))
        ee = 'LCM of the coefficients: %d; highest power: \\(x^%d\\).' % (l, max(i, j)); ev = 'BCNN của các hệ số: %d; lũy thừa cao nhất: \\(x^%d\\).' % (l, max(i, j))
    return Q('Find the (simplest) common denominator of \\(%s\\) and \\(%s\\).' % (f1, f2), 'Tìm mẫu thức chung (đơn giản nhất) của \\(%s\\) và \\(%s\\).' % (f1, f2), good, bads, ee, ev)

def b22_fill(r, lv):
    a = r.randint(1, 6); A = r.choice([X, C(r.randint(2, 5)), L(1, r.choice([b for b in range(-6, 7) if b not in (0, a, -a)]))])
    good = A * L(1, -a)
    return Q('Fill in: \\(%s=%s\\).' % (DF(A, L(1, a)), D('\\ldots', P(X * X - C(a * a)))), 'Điền đa thức thích hợp: \\(%s=%s\\).' % (DF(A, L(1, a)), D('\\ldots', P(X * X - C(a * a)))),
             P(good), [P(x) for x in dict.fromkeys([A * L(1, a), A + L(1, -a), A * C(a)]) if P(x) != P(good)][:3],
             '\\(x^2-%d=(x+%d)(x-%d)\\): multiply the numerator by \\(x-%d\\) too.' % (a * a, a, a, a), '\\(x^2-%d=(x+%d)(x-%d)\\): nhân tử thức với \\(x-%d\\).' % (a * a, a, a, a))

def b22_mistake(r, lv):
    a, b = r.randint(2, 6), r.randint(2, 6)
    n, m = X * X + X * a, mono(b, 3) + X * a
    wrong = D('1', P(mono(b, 1))); right = D(P(L(1, a)), P(mono(b, 2) + C(a)))
    return Q('A student wrote \\(%s=%s\\) by crossing out \\(x^2\\) and \\(%dx\\). What is correct?' % (DF(n, m), wrong, a),
             'Một bạn viết \\(%s=%s\\) bằng cách gạch \\(x^2\\) và \\(%dx\\). Nhận xét nào đúng?' % (DF(n, m), wrong, a),
             tx('Wrong: only common factors can be cancelled; the answer is \\(%s\\)' % right, 'Sai: chỉ được chia cho nhân tử chung; kết quả đúng là \\(%s\\)' % right),
             [tx('Correct', 'Đúng'), tx('Wrong: the answer is \\(%s\\)' % D('1', P(mono(b, 2))), 'Sai: kết quả là \\(%s\\)' % D('1', P(mono(b, 2)))),
              tx('Wrong: the fraction cannot be simplified', 'Sai: phân thức không rút gọn được')],
             '\\(%s=%s\\).' % (D(ptx(X, L(1, a)), ptx(X, mono(b, 2) + C(a))), right), '\\(%s=%s\\).' % (D(ptx(X, L(1, a)), ptx(X, mono(b, 2) + C(a))), right))

TF22 = [('If both the numerator and the denominator of a fraction are multiplied by the same nonzero polynomial, we get an equal fraction.', 'Nhân cả tử và mẫu của một phân thức với cùng một đa thức khác đa thức 0 thì được phân thức bằng nó.', True),
        ('\\(\\dfrac{A}{B}=\\dfrac{-A}{-B}\\).', '\\(\\dfrac{A}{B}=\\dfrac{-A}{-B}\\).', True),
        ('\\(\\dfrac{x+3}{x+5}=\\dfrac{3}{5}\\) because we can cross out \\(x\\).', '\\(\\dfrac{x+3}{x+5}=\\dfrac{3}{5}\\) vì có thể gạch bỏ \\(x\\).', False),
        ('\\(\\dfrac{x-2}{2-x}=-1\\) (for \\(x\\ne 2\\)).', '\\(\\dfrac{x-2}{2-x}=-1\\) (với \\(x\\ne 2\\)).', True),
        ('\\(\\dfrac{x^2-4}{x+2}=x+2\\) (for \\(x\\ne -2\\)).', '\\(\\dfrac{x^2-4}{x+2}=x+2\\) (với \\(x\\ne -2\\)).', False),
        ('The common denominator of \\(\\dfrac{1}{x}\\) and \\(\\dfrac{1}{x^2}\\) can be \\(x^2\\).', 'Mẫu thức chung của \\(\\dfrac{1}{x}\\) và \\(\\dfrac{1}{x^2}\\) có thể là \\(x^2\\).', True)]

def b22_tf(r, lv):
    e, v, a = PICK(r, TF22)
    return dict(en=e, vi=v, ans=a, ee='Use the fundamental property and the sign rule; cancel only common factors.', ev='Dùng tính chất cơ bản và quy tắc đổi dấu; chỉ chia cho nhân tử chung.')

def b22_tf_simp(r, lv):
    n, m, gn, gm, fac = _simp(r); ok = r.random() < .5
    claim = DF(gn, gm) if ok else DF(gm, gn)
    return dict(en='\\(%s=%s\\).' % (DF(n, m), claim), vi='\\(%s=%s\\).' % (DF(n, m), claim), ans=ok,
                ee='\\(%s\\); the simplified fraction is \\(%s\\).' % (fac, DF(gn, gm)), ev='\\(%s\\); phân thức rút gọn là \\(%s\\).' % (fac, DF(gn, gm)))

def b22_short(r, lv):
    for _ in range(60):
        n, m, gn, gm, fac = _simp(r); x = nz(r, 1, 6)
        if ival(m, x) and ival(gm, x) and (ival(gn, x) / ival(gm, x)).denominator == 1: break
    else: raise AssertionError
    v = ival(gn, x) / ival(gm, x)
    return dict(en='Simplify \\(%s\\), then find its value at \\(x=%d\\).' % (DF(n, m), x), vi='Rút gọn rồi tính giá trị của phân thức \\(%s\\) tại \\(x=%d\\).' % (DF(n, m), x),
                key=str(v), ee='\\(%s=%s\\); at \\(x=%d\\): \\(%s\\).' % (DF(n, m), DF(gn, gm), x, v), ev='\\(%s=%s\\); tại \\(x=%d\\): \\(%s\\).' % (DF(n, m), DF(gn, gm), x, v))

def b22_short_coef(r, lv):
    while True:
        g = r.randint(2, 6); p, q = r.randint(1, 6), r.randint(2, 6)
        if __import__('math').gcd(p, q) == 1: break
    i = r.randint(2, 4)
    n, m = mono(g * p, i), mono(g * q, 1)
    return dict(en='After simplifying, \\(%s=\\dfrac{a x^{%d}}{%d}\\). Find \\(a\\).' % (DF(n, m), i - 1, q), vi='Sau khi rút gọn, \\(%s=\\dfrac{a x^{%d}}{%d}\\). Tìm \\(a\\).' % (DF(n, m), i - 1, q),
                key=str(p), ee='Divide by \\(%dx\\): \\(\\dfrac{%s}{%d}\\).' % (g, P(mono(p, i - 1)), q), ev='Chia cả tử và mẫu cho \\(%dx\\): \\(\\dfrac{%s}{%d}\\).' % (g, P(mono(p, i - 1)), q))

L22_GROUPS = [[('mcq', b22_sign), ('mcq', b22_mono), ('mcq', b22_simp)], [('tf', b22_tf), ('tf', b22_tf_simp)], [('short', b22_short), ('short', b22_short_coef)],
              [('mcq', b22_sign), ('mcq', b22_mono), ('mcq', b22_sign)], [('mcq', b22_simp), ('mcq', b22_mono), ('mcq', b22_simp)],
              [('mcq', b22_lcd), ('mcq', b22_fill), ('mcq', b22_lcd)], [('mcq', b22_mistake), ('mcq', b22_fill), ('mcq', b22_mistake)]]

# =====================================================================================================
# BÀI 23. CỘNG, TRỪ PHÂN THỨC
# =====================================================================================================
def b23_like(r, lv):
    d = nz(r); den = L(1, d); a, b, c, e = nz(r, 1, 4), nz(r), nz(r, 1, 4), nz(r)
    op = r.choice(['+', '-']); A, B = L(a, b), L(c, e); S = A + B if op == '+' else A - B
    if not S or len(S) == 0: raise AssertionError
    good = DF(S, den); bads = [DF(A - B if op == '+' else A + B, den), DF(S, den * C(2)), DF(S, den * den)]
    if len(set(bads + [good])) < 4: raise AssertionError
    return Q('\\(%s%s%s=\\ldots\\)' % (DF(A, den), op, DF(B, den)), '\\(%s%s%s=\\ldots\\)' % (DF(A, den), op, DF(B, den)), good, bads,
             'Same denominator: %s the numerators and keep the denominator: \\(%s\\).' % ('add' if op == '+' else 'subtract', D('%s%s%s' % (P(A), op, Pp(B)), P(den))),
             'Cùng mẫu: %s các tử thức, giữ nguyên mẫu: \\(%s\\).' % ('cộng' if op == '+' else 'trừ', D('%s%s%s' % (P(A), op, Pp(B)), P(den))))

def b23_opp(r, lv):
    a, b = nz(r, 1, 5), nz(r); d = nz(r); A, B = L(a, b), L(1, d)
    good = DF(A * C(-1), B); bads = [DF(A, B * C(-1) * C(-1)), DF(B, A), DF(A * C(-1), B * C(-1))]
    return Q('The opposite fraction of \\(%s\\) is' % DF(A, B), 'Phân thức đối của \\(%s\\) là' % DF(A, B), good, bads,
             '\\(-\\dfrac{A}{B}=\\dfrac{-A}{B}\\); \\(-(%s)=%s\\).' % (P(A), P(A * C(-1))), '\\(-\\dfrac{A}{B}=\\dfrac{-A}{B}\\); \\(-(%s)=%s\\).' % (P(A), P(A * C(-1))))

def b23_unlike(r, lv):
    a = r.choice([x for x in range(-6, 7) if x]); k = r.choice(['1x', 'pm'])
    if k == '1x':        # 1/x + 1/(x+a) = (2x+a)/(x(x+a))
        op = r.choice(['+', '-']); num_ = L(2, a) if op == '+' else C(a)
        good = D(P(num_), ptx(X, L(1, a))); bads = [D(P(L(2, a) if op == '-' else C(a)), ptx(X, L(1, a))), (D('2', P(L(2, a))) if op == '+' else '0'), D(P(num_), P(L(1, a)))]
        q = '\\dfrac{1}{x}%s\\dfrac{1}{%s}' % (op, P(L(1, a)))
        ee = 'Common denominator \\(x(%s)\\): \\(\\dfrac{%s%s x}{x(%s)}\\).' % (P(L(1, a)), P(L(1, a)), op, P(L(1, a)))
    else:                # 1/(x-a) - 1/(x+a) = 2a/(x^2-a^2) ; + → 2x/(x^2-a^2)
        a = abs(a); op = r.choice(['+', '-'])
        num_ = C(2 * a) if op == '-' else X * 2
        good = D(P(num_), P(X * X - C(a * a))); bads = [D(P(X * 2 if op == '-' else C(2 * a)), P(X * X - C(a * a))), ('0' if op == '-' else D('2', P(L(2, 0)))), D(P(num_), P(X * X + C(a * a)))]
        q = '\\dfrac{1}{%s}%s\\dfrac{1}{%s}' % (P(L(1, -a)), op, P(L(1, a)))
        ee = 'Common denominator \\((x-%d)(x+%d)=x^2-%d\\): numerator \\((x+%d)%s(x-%d)=%s\\).' % (a, a, a * a, a, op, a, P(num_))
    return Q('\\(%s=\\ldots\\)' % q, '\\(%s=\\ldots\\)' % q, good, bads, ee, ee.replace('Common denominator', 'Mẫu thức chung').replace('numerator', 'tử thức'))

def b23_signcase(r, lv):
    a = r.randint(1, 7); b = r.choice([x for x in range(-5, 6) if x not in (0, -a)])
    q = '\\dfrac{x}{x-%d}+\\dfrac{%d}{%d-x}' % (a, a, a)
    return Q('\\(%s=\\ldots\\)' % q, '\\(%s=\\ldots\\)' % q, '1', ['0', '\\dfrac{x+%d}{x-%d}' % (a, a), '-1'],
             '\\(\\dfrac{%d}{%d-x}=-\\dfrac{%d}{x-%d}\\), so the sum is \\(\\dfrac{x-%d}{x-%d}=1\\).' % (a, a, a, a, a, a),
             '\\(\\dfrac{%d}{%d-x}=-\\dfrac{%d}{x-%d}\\) nên tổng bằng \\(\\dfrac{x-%d}{x-%d}=1\\).' % (a, a, a, a, a, a))

def b23_boat(r, lv):
    v = PICK(r, [8, 10, 12, 15, 20]); d = PICK(r, [12, 15, 18, 20, 24, 30]); x = PICK(r, [k for k in (1, 2, 3, 4, 5) if k < v])
    t = F(d, v + x) + F(d, v - x)
    if t.denominator not in (1, 2, 4, 5, 10, 20): raise AssertionError
    return Q(E('A boat goes %(d)s km downstream and %(d)s km back upstream. Its speed in still water is %(v)s km/h and the current is \\(x\\) km/h. The total time is \\(\\dfrac{%(n)s}{%(vv)s-x^2}\\) h. Find it when \\(x=%(x)s\\).', d=d, v=v, n=2 * d * v, vv=v * v, x=x),
             V('Một ca nô đi xuôi dòng %(d)s km rồi ngược dòng %(d)s km. Vận tốc ca nô khi nước yên lặng là %(v)s km/h, vận tốc dòng nước là \\(x\\) km/h. Tổng thời gian là \\(\\dfrac{%(n)s}{%(vv)s-x^2}\\) giờ. Tính thời gian đó khi \\(x=%(x)s\\).', d=d, v=v, n=2 * d * v, vv=v * v, x=x),
             vn(t) + '\\text{ h}', [vn(s) + '\\text{ h}' for s in dict.fromkeys([F(2 * d, v), t + 1, F(2 * d * v, v * v + x * x), F(d, v - x)]) if s != t][:3],
             E('\\(\\dfrac{%(d)s}{%(v)s+x}+\\dfrac{%(d)s}{%(v)s-x}=\\dfrac{%(n)s}{%(vv)s-x^2}\\); at \\(x=%(x)s\\): \\(\\dfrac{%(n)s}{%(w)s}=%(t)s\\) h.', d=d, v=v, n=2 * d * v, vv=v * v, x=x, w=v * v - x * x, t=t),
             V('\\(\\dfrac{%(d)s}{%(v)s+x}+\\dfrac{%(d)s}{%(v)s-x}=\\dfrac{%(n)s}{%(vv)s-x^2}\\); khi \\(x=%(x)s\\): \\(\\dfrac{%(n)s}{%(w)s}=%(t)s\\) giờ.', d=d, v=v, n=2 * d * v, vv=v * v, x=x, w=v * v - x * x, t=t))

def b23_err(r, lv):
    a = r.randint(1, 6)
    q = '\\dfrac{x+%d}{x}-\\dfrac{x-%d}{x}' % (a, a)
    return Q('A student wrote \\(%s=\\dfrac{x+%d-x-%d}{x}=0\\). What is correct?' % (q, a, a), 'Một bạn viết \\(%s=\\dfrac{x+%d-x-%d}{x}=0\\). Nhận xét nào đúng?' % (q, a, a),
             tx('Wrong: the second numerator must be in brackets; the answer is \\(\\dfrac{%d}{x}\\)' % (2 * a), 'Sai: tử thức thứ hai phải đặt trong ngoặc; kết quả đúng là \\(\\dfrac{%d}{x}\\)' % (2 * a)),
             [tx('Correct', 'Đúng'), tx('Wrong: the answer is \\(\\dfrac{%d}{2x}\\)' % (2 * a), 'Sai: kết quả là \\(\\dfrac{%d}{2x}\\)' % (2 * a)), tx('Wrong: the answer is \\(\\dfrac{2x}{x}\\)', 'Sai: kết quả là \\(\\dfrac{2x}{x}\\)')],
             '\\(\\dfrac{(x+%d)-(x-%d)}{x}=\\dfrac{%d}{x}\\).' % (a, a, 2 * a), '\\(\\dfrac{(x+%d)-(x-%d)}{x}=\\dfrac{%d}{x}\\).' % (a, a, 2 * a))

def b23_tf(r, lv):
    a = r.randint(1, 6); ok = r.random() < .5
    lhs = '\\dfrac{1}{x-%d}-\\dfrac{1}{x+%d}' % (a, a); rhs = '\\dfrac{%d}{x^2-%d}' % (2 * a if ok else 2, a * a)
    return dict(en='\\(%s=%s\\).' % (lhs, rhs), vi='\\(%s=%s\\).' % (lhs, rhs), ans=ok,
                ee='\\(\\dfrac{(x+%d)-(x-%d)}{x^2-%d}=\\dfrac{%d}{x^2-%d}\\).' % (a, a, a * a, 2 * a, a * a), ev='\\(\\dfrac{(x+%d)-(x-%d)}{x^2-%d}=\\dfrac{%d}{x^2-%d}\\).' % (a, a, a * a, 2 * a, a * a))

TF23 = [('To add two fractions with the same denominator, we add the numerators and keep the denominator.', 'Muốn cộng hai phân thức cùng mẫu, ta cộng các tử thức và giữ nguyên mẫu thức.', True),
        ('To add two fractions, we add the numerators and add the denominators.', 'Muốn cộng hai phân thức, ta cộng các tử với nhau và cộng các mẫu với nhau.', False),
        ('\\(\\dfrac{A}{B}-\\dfrac{C}{D}=\\dfrac{A}{B}+\\dfrac{-C}{D}\\).', '\\(\\dfrac{A}{B}-\\dfrac{C}{D}=\\dfrac{A}{B}+\\dfrac{-C}{D}\\).', True),
        ('The sum of a fraction and its opposite fraction is 0.', 'Tổng của một phân thức và phân thức đối của nó bằng 0.', True),
        ('The opposite fraction of \\(\\dfrac{x-1}{x}\\) is \\(\\dfrac{x+1}{x}\\).', 'Phân thức đối của \\(\\dfrac{x-1}{x}\\) là \\(\\dfrac{x+1}{x}\\).', False)]

def b23_tf_rule(r, lv):
    e, v, a = PICK(r, TF23)
    return dict(en=e, vi=v, ans=a, ee='Bring to a common denominator, then add or subtract the numerators.', ev='Quy đồng mẫu thức rồi cộng (trừ) các tử thức.')

def b23_short(r, lv):
    a = r.randint(1, 6); cand = [v for v in range(-9, 10) if v and abs(v) != a and F(2 * a, v * v - a * a).denominator in (1, 2, 4, 5, 10)]
    if not cand: raise AssertionError
    x = r.choice(cand)
    v = F(2 * a, x * x - a * a)
    return dict(en='Find the value of \\(\\dfrac{1}{x-%d}-\\dfrac{1}{x+%d}\\) at \\(x=%d\\).' % (a, a, x), vi='Tính giá trị của biểu thức \\(\\dfrac{1}{x-%d}-\\dfrac{1}{x+%d}\\) tại \\(x=%d\\).' % (a, a, x),
                key=num(v), ee='\\(=\\dfrac{%d}{x^2-%d}=\\dfrac{%d}{%d}=%s\\).' % (2 * a, a * a, 2 * a, x * x - a * a, num(v)), ev='\\(=\\dfrac{%d}{x^2-%d}=\\dfrac{%d}{%d}=%s\\).' % (2 * a, a * a, 2 * a, x * x - a * a, vn(v)))

def b23_short_like(r, lv):
    d = r.randint(1, 6); a, b = r.randint(2, 9), r.randint(2, 9); x = r.randint(1, 9)
    if (a + b) % (x + d): raise AssertionError
    return dict(en='Find the value of \\(\\dfrac{x+%d}{x+%d}+\\dfrac{%d-x}{x+%d}\\) at \\(x=%d\\).' % (a, d, b, d, x),
                vi='Tính giá trị của \\(\\dfrac{x+%d}{x+%d}+\\dfrac{%d-x}{x+%d}\\) tại \\(x=%d\\).' % (a, d, b, d, x),
                key=str((a + b) // (x + d)), ee='\\(=\\dfrac{%d}{x+%d}=\\dfrac{%d}{%d}=%d\\).' % (a + b, d, a + b, x + d, (a + b) // (x + d)),
                ev='\\(=\\dfrac{%d}{x+%d}=\\dfrac{%d}{%d}=%d\\).' % (a + b, d, a + b, x + d, (a + b) // (x + d)))

L23_GROUPS = [[('mcq', b23_like), ('mcq', b23_opp), ('mcq', b23_unlike)], [('tf', b23_tf), ('tf', b23_tf_rule)], [('short', b23_short), ('short', b23_short_like)],
              [('mcq', b23_like), ('mcq', b23_opp), ('mcq', b23_like)], [('mcq', b23_unlike), ('mcq', b23_signcase), ('mcq', b23_unlike)],
              [('mcq', b23_unlike), ('mcq', b23_err), ('mcq', b23_signcase)], [('mcq', b23_boat), ('mcq', b23_err), ('mcq', b23_boat)]]

# =====================================================================================================
# BÀI 24. NHÂN, CHIA PHÂN THỨC
# =====================================================================================================
DV = ('\\div', ':')

def b24_mono(r, lv):
    a, b, c, d = r.sample([2, 3, 4, 5, 6, 8, 9, 10, 12, 15], 4)
    n1, d1, n2, d2 = mono(a, 2), mono(b, 0, 1), mono(c, 0, 2), mono(d, 1)
    res_c = F(a * c, b * d)
    good = DF(mono(res_c.numerator, 1, 1), C(res_c.denominator)) if res_c.denominator > 1 else P(mono(res_c.numerator, 1, 1))
    alt = F(a * d, b * c)
    inv = 1 / res_c
    fx = lambda f: DF(mono(f.numerator, 1, 1), C(f.denominator)) if f.denominator > 1 else P(mono(f.numerator, 1, 1))
    bads = [fx(alt), fx(inv), DF(mono(res_c.numerator, 2, 2), C(res_c.denominator)) if res_c.denominator > 1 else P(mono(res_c.numerator, 2, 2))]
    q = '%s\\cdot %s' % (DF(n1, d1), DF(n2, d2))
    return Q('\\(%s=\\ldots\\)' % q, '\\(%s=\\ldots\\)' % q, good, bads,
             'Multiply numerators and denominators: \\(\\dfrac{%dx^2y^2}{%dxy}\\), then simplify.' % (a * c, b * d), 'Nhân các tử, nhân các mẫu: \\(\\dfrac{%dx^2y^2}{%dxy}\\) rồi rút gọn.' % (a * c, b * d))

def b24_prod(r, lv):
    a = r.randint(1, 6); k = r.randint(2, 5)
    q = '%s\\cdot %s' % (D(P(X * X - C(a * a)), P(mono(k, 1))), D(P(mono(k * 2, 2)), P(L(1, a))))
    good = ptx(mono(2, 1), L(1, -a)); bads = [ptx(mono(2, 1), L(1, a)), ptx(X, L(1, -a)), D(ptx(mono(2, 1), L(1, -a)), P(L(1, a)))]
    return Q('\\(%s=\\ldots\\)' % q, '\\(%s=\\ldots\\)' % q, good, bads,
             '\\(=\\dfrac{(x-%d)(x+%d)\\cdot %dx^2}{%dx(x+%d)}=%s\\).' % (a, a, 2 * k, k, a, good), '\\(=\\dfrac{(x-%d)(x+%d)\\cdot %dx^2}{%dx(x+%d)}=%s\\).' % (a, a, 2 * k, k, a, good))

def b24_recip(r, lv):
    a, b = nz(r), nz(r); A, B = L(1, a), L(1, b) if b != a else L(2, b)
    k = r.choice(['frac', 'poly'])
    if k == 'frac':
        good = DF(B, A); bads = [DF(A * C(-1), B), DF(A, B), '-%s' % DF(A, B)]; s = DF(A, B)
    else:
        good = D('1', P(A)); bads = [P(A * C(-1)), D(P(A), '1'), D('-1', P(A))]; s = P(A)
    return Q('The reciprocal of \\(%s\\) is' % s, 'Phân thức nghịch đảo của \\(%s\\) là' % s, good, bads,
             'The reciprocal of \\(\\dfrac{A}{B}\\) is \\(\\dfrac{B}{A}\\) (product 1).', 'Nghịch đảo của \\(\\dfrac{A}{B}\\) là \\(\\dfrac{B}{A}\\) (tích bằng 1).')

def b24_div(r, lv):
    a = r.randint(1, 6); k = r.randint(2, 6)
    f1 = D(P(L(1, a)), P(mono(k, 1))); f2 = D(P(X * X - C(a * a)), P(mono(k * 2, 2)))
    good = D(P(mono(2, 1)), P(L(1, -a))); bads = [D(P(L(1, -a)), P(mono(2, 1))), D(P(mono(2, 1)), P(L(1, a))), D('2', P(L(1, -a)))]
    return Q('\\(%s\\div %s=\\ldots\\)' % (f1, f2), '\\(%s:%s=\\ldots\\)' % (f1, f2), good, bads,
             'Multiply by the reciprocal: \\(%s\\cdot\\dfrac{%dx^2}{(x-%d)(x+%d)}=\\dfrac{2x}{x-%d}\\).' % (f1, 2 * k, a, a, a),
             'Nhân với phân thức nghịch đảo: \\(%s\\cdot\\dfrac{%dx^2}{(x-%d)(x+%d)}=\\dfrac{2x}{x-%d}\\).' % (f1, 2 * k, a, a, a))

def b24_avg(r, lv):
    x, y = r.sample([10, 12, 15, 20, 30, 40, 60], 2); v = F(2 * x * y, x + y)
    if v.denominator > 2: raise AssertionError
    return Q(E('A cyclist rides to town at \\(x\\) km/h and back along the same road at \\(y\\) km/h. The average speed is \\(\\dfrac{2xy}{x+y}\\) km/h. Find it when \\(x=%(x)s\\), \\(y=%(y)s\\).', x=x, y=y),
             V('Một người đi xe đạp ra thị trấn với vận tốc \\(x\\) km/h và về theo đường cũ với vận tốc \\(y\\) km/h. Vận tốc trung bình cả đi và về là \\(\\dfrac{2xy}{x+y}\\) km/h. Tính vận tốc đó khi \\(x=%(x)s\\), \\(y=%(y)s\\).', x=x, y=y),
             vn(v) + '\\text{ km/h}', [vn(s) + '\\text{ km/h}' for s in dict.fromkeys([F(x + y, 2), F(x * y, x + y), F(2 * x * y, x + y) + 2, F(x + y, 2) + 1]) if s != v][:3],
             E('\\(\\dfrac{2\\cdot %(x)s\\cdot %(y)s}{%(x)s+%(y)s}=%(v)s\\) km/h (not the mean of the two speeds).', x=x, y=y, v=v),
             V('\\(\\dfrac{2\\cdot %(x)s\\cdot %(y)s}{%(x)s+%(y)s}=%(v)s\\) km/h (không phải trung bình cộng hai vận tốc).', x=x, y=y, v=v))

def b24_model(r, lv):
    W, H = PICK(r, [(120, 80), (150, 90), (180, 120), (200, 150), (240, 160)]); k = PICK(r, [4, 5, 10, 20])
    if W % k or H % k: raise AssertionError
    return Q('A display board is %d cm long and %d cm wide. A model is made at scale \\(\\dfrac{1}{%d}\\). What is the ratio of the area of the model to the area of the board?' % (W, H, k),
             'Một bảng trưng bày dài %d cm, rộng %d cm. Làm mô hình thu nhỏ theo tỉ lệ \\(\\dfrac{1}{%d}\\). Tỉ số diện tích mô hình và diện tích bảng là bao nhiêu?' % (W, H, k),
             '\\dfrac{1}{%d}' % (k * k), ['\\dfrac{1}{%d}' % k, '\\dfrac{1}{%d}' % (2 * k), '\\dfrac{%d}{1}' % (k * k)],
             '\\(\\dfrac{(%d:%d)(%d:%d)}{%d\\cdot %d}=\\dfrac{1}{%d}\\cdot\\dfrac{1}{%d}=\\dfrac{1}{%d}\\).' % (W, k, H, k, W, H, k, k, k * k),
             '\\(\\dfrac{(%d:%d)(%d:%d)}{%d\\cdot %d}=\\dfrac{1}{%d}\\cdot\\dfrac{1}{%d}=\\dfrac{1}{%d}\\).' % (W, k, H, k, W, H, k, k, k * k))

TF24 = [('\\(\\dfrac{A}{B}\\cdot\\dfrac{C}{D}=\\dfrac{A\\cdot C}{B\\cdot D}\\).', '\\(\\dfrac{A}{B}\\cdot\\dfrac{C}{D}=\\dfrac{A\\cdot C}{B\\cdot D}\\).', True),
        ('The product of a fraction and its reciprocal is 1.', 'Tích của một phân thức với phân thức nghịch đảo của nó bằng 1.', True),
        ('The reciprocal of \\(\\dfrac{x+1}{x}\\) is \\(\\dfrac{x-1}{x}\\).', 'Phân thức nghịch đảo của \\(\\dfrac{x+1}{x}\\) là \\(\\dfrac{x-1}{x}\\).', False),
        ('To divide \\(\\dfrac{A}{B}\\) by \\(\\dfrac{C}{D}\\) (\\(\\dfrac{C}{D}\\ne 0\\)), we multiply \\(\\dfrac{A}{B}\\) by \\(\\dfrac{D}{C}\\).', 'Muốn chia \\(\\dfrac{A}{B}\\) cho \\(\\dfrac{C}{D}\\) (\\(\\dfrac{C}{D}\\ne 0\\)), ta nhân \\(\\dfrac{A}{B}\\) với \\(\\dfrac{D}{C}\\).', True),
        ('\\(\\dfrac{x}{3}\\cdot\\dfrac{3}{x}=0\\) (for \\(x\\ne 0\\)).', '\\(\\dfrac{x}{3}\\cdot\\dfrac{3}{x}=0\\) (với \\(x\\ne 0\\)).', False),
        ('The polynomial \\(0\\) has no reciprocal.', 'Đa thức \\(0\\) không có phân thức nghịch đảo.', True)]

def b24_tf(r, lv):
    e, v, a = PICK(r, TF24)
    return dict(en=e, vi=v, ans=a, ee='Multiply numerators and denominators; to divide, multiply by the reciprocal.', ev='Nhân các tử với nhau, các mẫu với nhau; muốn chia, nhân với phân thức nghịch đảo.')

def b24_tf_calc(r, lv):
    a = r.randint(1, 6); ok = r.random() < .5
    lhs = '\\dfrac{x^2-%d}{x}\\cdot\\dfrac{x}{x+%d}' % (a * a, a); rhs = P(L(1, -a) if ok else L(1, a))
    return dict(en='\\(%s=%s\\) (for \\(x\\ne 0,\\ x\\ne %d\\)).' % (lhs, rhs, -a), vi='\\(%s=%s\\) (với \\(x\\ne 0,\\ x\\ne %d\\)).' % (lhs, rhs, -a), ans=ok,
                ee='\\(=\\dfrac{(x-%d)(x+%d)x}{x(x+%d)}=x-%d\\).' % (a, a, a, a), ev='\\(=\\dfrac{(x-%d)(x+%d)x}{x(x+%d)}=x-%d\\).' % (a, a, a, a))

def b24_short(r, lv):
    a = r.randint(1, 6); k = r.randint(2, 5); x = r.choice([v for v in range(-9, 10) if v not in (0, a, -a)])
    val = 2 * x * (x - a)
    return dict(en='Find the value of \\(\\dfrac{x^2-%d}{%dx}\\cdot\\dfrac{%dx^2}{x+%d}\\) at \\(x=%d\\).' % (a * a, k, 2 * k, a, x),
                vi='Tính giá trị của \\(\\dfrac{x^2-%d}{%dx}\\cdot\\dfrac{%dx^2}{x+%d}\\) tại \\(x=%d\\).' % (a * a, k, 2 * k, a, x),
                key=str(val), ee='\\(=2x(x-%d)=%d\\).' % (a, val), ev='\\(=2x(x-%d)=%d\\).' % (a, val))

def b24_short_avg(r, lv):
    x, y = r.sample([10, 12, 15, 20, 30, 40, 60], 2); v = F(2 * x * y, x + y)
    if v.denominator > 1: raise AssertionError
    return dict(en='Find \\(\\dfrac{2xy}{x+y}\\) (average speed for a round trip, km/h) when \\(x=%d\\), \\(y=%d\\).' % (x, y),
                vi='Tính \\(\\dfrac{2xy}{x+y}\\) (vận tốc trung bình cả đi và về, km/h) khi \\(x=%d\\), \\(y=%d\\).' % (x, y),
                key=str(v), ee='\\(\\dfrac{2\\cdot %d\\cdot %d}{%d}=%d\\).' % (x, y, x + y, v), ev='\\(\\dfrac{2\\cdot %d\\cdot %d}{%d}=%d\\).' % (x, y, x + y, v))

L24_GROUPS = [[('mcq', b24_mono), ('mcq', b24_recip), ('mcq', b24_prod)], [('tf', b24_tf), ('tf', b24_tf_calc)], [('short', b24_short), ('short', b24_short_avg)],
              [('mcq', b24_recip), ('mcq', b24_mono), ('mcq', b24_recip)], [('mcq', b24_prod), ('mcq', b24_div), ('mcq', b24_mono)],
              [('mcq', b24_div), ('mcq', b24_prod), ('mcq', b24_div)], [('mcq', b24_avg), ('mcq', b24_model), ('mcq', b24_avg)]]
