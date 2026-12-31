# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương VII. Biểu thức đại số và đa thức một biến (Bài 24–28).
Bám theo TLTA Toán 7 (2026), Lesson 24–28 (Worked Examples, Worksheet) và SGK KNTT 7.
Đa thức một biến biểu diễn bằng dict {số mũ: hệ số (Fraction)}."""
from fractions import Fraction as F
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g7 import NAMES, Q4, term, _en_dot

# ------------------------------------------------------------------ đa thức
def cf(c):
    """Hệ số dạng TeX (không dấu): số nguyên, thập phân ngắn hoặc phân số."""
    c = abs(F(c))
    if c.denominator == 1: return str(c.numerator)
    if term(c) and len(num(c).split('.')[-1]) <= 2: return vn(c)
    return '\\frac{%d}{%d}' % (c.numerator, c.denominator)

def mono(c, e, v='x', first=True):
    c = F(c); s = '-' if c < 0 else ('' if first else '+')
    if e == 0: return s + cf(c)
    a = '' if abs(c) == 1 else cf(c)
    return s + a + (v if e == 1 else '%s^{%d}' % (v, e))

def pt(terms, v='x'):
    """Viết dãy hạng tử (c, e) theo đúng thứ tự cho trước."""
    out = []
    for c, e in terms:
        if c == 0: continue
        out.append(mono(c, e, v, not out))
    return ''.join(out) if out else '0'

def clean(d): return {e: F(c) for e, c in d.items() if c != 0}
def pd(d, v='x', asc=False):
    d = clean(d); ks = sorted(d, reverse=not asc)
    return pt([(d[k], k) for k in ks], v)
def add(a, b): return clean({e: a.get(e, 0) + b.get(e, 0) for e in set(a) | set(b)})
def neg(a): return {e: -c for e, c in a.items()}
def sub(a, b): return add(a, neg(b))
def mul(a, b):
    o = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items(): o[e1 + e2] = o.get(e1 + e2, 0) + c1 * c2
    return clean(o)
def deg(a): a = clean(a); return max(a) if a else None
def val(a, x): return sum(F(c) * F(x) ** e for e, c in a.items())
def divmod_p(a, b):
    a = clean(a); q = {}; db = deg(b); lb = b[db]
    while a and deg(a) >= db:
        e = deg(a) - db; c = a[deg(a)] / lb; q[e] = c; a = sub(a, mul({e: c}, b))
    return clean(q), a
def nz(r, lo=-9, hi=9):
    while True:
        v = r.randint(lo, hi)
        if v: return v
def rp(r, d, n=None, cr=9, const=True):
    """Đa thức bậc d, n hạng tử (gồm hạng tử bậc d)."""
    n = n or r.randint(min(3, d + 1), d + 1)
    es = [d] + r.sample([e for e in range(0 if const else 1, d)], min(n - 1, d if const else d - 1))
    return {e: F(nz(r, -cr, cr)) for e in es}
def P_(s): return '\\left(%s\\right)' % s
def br(v): v = F(v); return P_(cf(v) if v >= 0 else '-' + cf(v)) if v < 0 else cf(v)
def sv(v): v = F(v); return ('-' if v < 0 else '') + cf(v)

def popt(good, bads):
    """Phương án đa thức (TeX) khác nhau."""
    return pd(good), [pd(b) for b in bads]

DIVE, DIVV = '\\div', ':'

# =====================================================================================================
# BÀI 24. BIỂU THỨC ĐẠI SỐ
# =====================================================================================================
def _num_expr(r):
    a, b, c = r.randint(2, 30), r.randint(2, 9), r.randint(2, 9)
    return PICK(r, ['%d+%d\\cdot %d' % (a, b, c), '\\dfrac{%d^2-%d}{%d}' % (b, a, c), '%d\\cdot(%d-%d)^2' % (b, a + c, c), '%d^3-\\sqrt{%d}' % (b, c * c), '(%d+%d)\\cdot %d-%d' % (a, b, c, b)])

def _alg_expr(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    return PICK(r, [('%da+%d' % (a, b), ['a']), ('%dx^2-%d' % (a, b), ['x']), ('\\dfrac{%d}{x}-y^2+%d' % (a, b), ['x', 'y']), ('%dm+n' % a, ['m', 'n']),
                    ('x\\cdot(%d+y)' % a, ['x', 'y']), ('%dp-q+%d' % (a, b), ['p', 'q']), ('(%da+b)\\cdot c' % a, ['a', 'b', 'c']), ('\\dfrac{t^2+%d}{%d}' % (a, b), ['t'])])

def b24_kind(r, lv):
    if r.random() < .4:
        s = _num_expr(r); good = tx('A numerical expression', 'Biểu thức số'); vs = None
    else:
        s, vs = _alg_expr(r); good = tx('An algebraic expression with variable%s \\(%s\\)' % ('s' if len(vs) > 1 else '', ', '.join(vs)), 'Biểu thức đại số với biến \\(%s\\)' % ', '.join(vs))
    pool = [tx('A numerical expression', 'Biểu thức số'), tx('An algebraic expression with variables \\(x, 2\\)', 'Biểu thức đại số với biến \\(x, 2\\)'),
            tx('An algebraic expression with variable \\(y\\)', 'Biểu thức đại số với biến \\(y\\)'), tx('An algebraic expression with variables \\(a, b, c\\)', 'Biểu thức đại số với biến \\(a, b, c\\)'),
            tx('An algebraic expression with variable \\(a\\)', 'Biểu thức đại số với biến \\(a\\)'), tx('An algebraic expression with variables \\(x, y\\)', 'Biểu thức đại số với biến \\(x, y\\)')]
    return Q4('What kind of expression is \\(%s\\)?' % s, 'Biểu thức \\(%s\\) là loại biểu thức nào?' % s, good, [p for p in pool if p != good],
              'A numerical expression contains only numbers; an algebraic expression contains letters (variables).' + ('' if vs is None else ' Variables: \\(%s\\).' % ', '.join(vs)),
              'Biểu thức số chỉ gồm các số; biểu thức đại số có chứa chữ (biến).' + ('' if vs is None else ' Các biến: \\(%s\\).' % ', '.join(vs)))

def b24_write(r, lv):
    k = r.randint(2, 9); a = r.randint(2, 9)
    T = [(('%d times the sum of \\(x\\) and %d' % (k, a), '%d lần tổng của \\(x\\) và %d' % (k, a)), '%d(x+%d)' % (k, a), ['%dx+%d' % (k, a), 'x+%d\\cdot %d' % (k, a), '%d+x+%d' % (k, a)]),
         (('the square of the difference of \\(x\\) and %d' % a, 'bình phương của hiệu \\(x\\) và %d' % a), '(x-%d)^2' % a, ['x^2-%d^2' % a, 'x-%d^2' % a, '2(x-%d)' % a]),
         (('the difference of the squares of \\(x\\) and \\(y\\), plus %d' % a, 'hiệu các bình phương của \\(x\\) và \\(y\\), cộng %d' % a), 'x^2-y^2+%d' % a, ['(x-y)^2+%d' % a, 'x-y^2+%d' % a, '2x-2y+%d' % a]),
         (('half of the sum of \\(x\\) and %d' % a, 'nửa tổng của \\(x\\) và %d' % a), '\\dfrac{x+%d}{2}' % a, ['x+\\dfrac{%d}{2}' % a, '2(x+%d)' % a, '\\dfrac{x}{2}+%d' % a]),
         (('the product of \\(x\\) and the sum of \\(y\\) and %d' % a, 'tích của \\(x\\) với tổng của \\(y\\) và %d' % a), 'x(y+%d)' % a, ['xy+%d' % a, 'x+y+%d' % a, '(x+y)\\cdot %d' % a]),
         (('%d less than %d times \\(x\\)' % (a, k), '%d lần \\(x\\) bớt đi %d' % (k, a)), '%dx-%d' % (k, a), ['%d-%dx' % (a, k), '%d(x-%d)' % (k, a), '%dx+%d' % (k, a)]),
         (('the cube of \\(x\\) plus %d times \\(y\\)' % k, 'lập phương của \\(x\\) cộng %d lần \\(y\\)' % k), 'x^3+%dy' % k, ['3x+%dy' % k, '(x+%dy)^3' % k, 'x^3+y^{%d}' % k])]
    (de, dv), g, b = PICK(r, T)
    return Q4('Which algebraic expression represents %s?' % de, 'Biểu thức đại số nào biểu thị %s?' % dv, g, b,
              'Translate word by word, keeping the brackets: \\(%s\\).' % g, 'Dịch từng phần, giữ đúng dấu ngoặc: \\(%s\\).' % g)

XV = [F(-3), F(-2), F(-1), F(2), F(3), F(4), F(1, 2), F(-1, 2), F('1.5'), F('2.5')]
def b24_eval(r, lv):
    a, b, c = nz(r, -4, 4), nz(r, -6, 6), r.randint(-9, 9); x = PICK(r, XV)
    if x.denominator != 1 and not term(x): raise AssertionError
    e = {2: a, 1: b, 0: c}; v = val(e, x)
    bads = [a * x * x - b * x + c, -a * x * x + b * x + c if x < 0 else a * x * 2 + b * x + c, v + 2 * c if c else v + 1, a * x * x + b + c]
    return Q4('Evaluate \\(%s\\) at \\(x=%s\\).' % (pd(e), sv(x)), 'Tính giá trị của biểu thức \\(%s\\) tại \\(x=%s\\).' % (pd(e), sv(x)), sv(v), [sv(t) for t in bads],
              'Substitute \\(%s\\) for \\(x\\): \\(%s\\cdot %s^2%s\\cdot %s%s=%s\\).' % (sv(x), sv(a), br(x), mono(b, 0, first=False), br(x), mono(c, 0, first=False) if c else '', sv(v)),
              'Thay \\(x=%s\\): \\(%s\\cdot %s^2%s\\cdot %s%s=%s\\).' % (sv(x), sv(a), br(x), mono(b, 0, first=False), br(x), mono(c, 0, first=False) if c else '', sv(v)))

def b24_eval2(r, lv):
    a, b = nz(r, -6, 6), nz(r, -6, 6); x, y = nz(r, -5, 5), nz(r, -5, 5); k = PICK(r, ['lin', 'sq'])
    if k == 'lin': s = '%s%s' % (mono(a, 1, 'x'), mono(b, 1, 'y', False)); v = a * x + b * y; bads = [a * x - b * y, a * y + b * x, a + x + b + y]
    else: s = 'x^2%s' % mono(b, 1, 'xy', False).replace('xy', 'xy'); v = x * x + b * x * y; bads = [-x * x + b * x * y, x * x - b * x * y, 2 * x + b * x * y]
    return Q4('Find the value of \\(%s\\) when \\(x=%d\\) and \\(y=%d\\).' % (s, x, y), 'Tính giá trị của biểu thức \\(%s\\) tại \\(x=%d\\), \\(y=%d\\).' % (s, x, y), str(v), [str(t) for t in bads],
              'Substitute both values, then calculate: the value is \\(%d\\).' % v, 'Thay cả hai giá trị rồi tính: giá trị bằng \\(%d\\).' % v)

def b24_perim(r, lv):
    k = r.randint(2, 9); kind = PICK(r, ['P', 'S', 'P2'])
    if kind == 'P':
        return Q4('A rectangle is \\(x\\) cm wide and its length is %d cm greater than its width. Which expression gives its perimeter (cm)?' % k,
                  'Một hình chữ nhật có chiều rộng \\(x\\) cm, chiều dài hơn chiều rộng %d cm. Biểu thức nào biểu thị chu vi (cm) của hình chữ nhật?' % k,
                  '2(x+x+%d)' % k, ['x+x+%d' % k, 'x(x+%d)' % k, '2x+%d' % k], '\\(P=2(\\text{width}+\\text{length})=2(x+x+%d)=4x+%d\\).' % (k, 2 * k), '\\(P=2(\\text{dài}+\\text{rộng})=2(x+x+%d)=4x+%d\\).' % (k, 2 * k))
    if kind == 'S':
        return Q4('A rectangle is \\(x\\) m wide and its length is %d times its width. Which expression gives its area (m²)?' % k,
                  'Một hình chữ nhật có chiều rộng \\(x\\) m, chiều dài gấp %d lần chiều rộng. Biểu thức nào biểu thị diện tích (m²)?' % k,
                  '%dx^2' % k, ['%dx' % k, '2(x+%dx)' % k, '(%dx)^2' % k], '\\(S=x\\cdot %dx=%dx^2\\).' % (k, k), '\\(S=x\\cdot %dx=%dx^2\\).' % (k, k))
    h = r.randint(2, 9)
    return Q4('A trapezoid has bases \\(a\\) cm and \\(b\\) cm and height %d cm. Which expression gives its area (cm²)?' % h,
              'Một hình thang có hai đáy \\(a\\) cm, \\(b\\) cm và chiều cao %d cm. Biểu thức nào biểu thị diện tích (cm²)?' % h,
              '\\dfrac{(a+b)\\cdot %d}{2}' % h, ['(a+b)\\cdot %d' % h, '\\dfrac{a\\cdot b\\cdot %d}{2}' % h, 'a+b+%d' % h],
              'Area of a trapezoid: half of (sum of the bases) times the height.', 'Diện tích hình thang bằng nửa tích của tổng hai đáy với chiều cao.')

def b24_cost(r, lv):
    p = PICK(r, [25, 30, 35, 40, 45, 50]); q = PICK(r, [10, 12, 15, 18, 20]); x = PICK(r, [F(2), F(3), F('1.5'), F('2.5'), F('3.5')])
    it = PICK(r, [('oranges', 'cam', 'a bag of vegetables', 'một túi rau'), ('apples', 'táo', 'a bunch of flowers', 'một bó hoa'), ('mangoes', 'xoài', 'a loaf of bread', 'một ổ bánh mì')])
    nm = PICK(r, NAMES); v = p * x + q
    return Q4('%s buys \\(x\\) kg of %s at %d thousand VND per kilogram and %s for %d thousand VND. The total cost is \\(%dx+%d\\) (thousand VND). How much does %s pay when \\(x=%s\\)?' % (nm, it[0], p, it[2], q, p, q, nm, vn(x)),
              'Bạn %s mua \\(x\\) kg %s giá %d nghìn đồng mỗi ki-lô-gam và %s giá %d nghìn đồng. Tổng số tiền là \\(%dx+%d\\) (nghìn đồng). Khi \\(x=%s\\), bạn %s phải trả bao nhiêu?' % (nm, it[1], p, it[3], q, p, q, vn(x), nm),
              '%s' % vn(v), [vn(t) for t in [p * x, p * (x + q), (p + q) * x, v + p]],
              '\\(%d\\cdot %s+%d=%s\\) (thousand VND).' % (p, vn(x), q, vn(v)), '\\(%d\\cdot %s+%d=%s\\) (nghìn đồng).' % (p, vn(x), q, vn(v)))

def b24_taxi(r, lv):
    a = PICK(r, [12, 15, 18, 20]); b = PICK(r, [11, 12, 14, 15, 16]); n = r.randint(5, 25)
    k = PICK(r, ['expr', 'val'])
    if k == 'expr':
        return Q4('A taxi charges %d thousand VND for the first kilometer and %d thousand VND for each further kilometer. Which expression gives the fare (thousand VND) for \\(x\\) km (\\(x\\gt 1\\))?' % (a, b),
                  'Một hãng taxi tính %d nghìn đồng cho ki-lô-mét đầu tiên và %d nghìn đồng cho mỗi ki-lô-mét tiếp theo. Biểu thức nào biểu thị số tiền (nghìn đồng) đi \\(x\\) km (\\(x\\gt 1\\))?' % (a, b),
                  '%d+%d(x-1)' % (a, b), ['%d+%dx' % (a, b), '%dx' % (a + b), '%d(x-1)' % b], 'First km: %d; the remaining \\(x-1\\) km: \\(%d(x-1)\\).' % (a, b), 'Ki-lô-mét đầu: %d; \\(x-1\\) ki-lô-mét còn lại: \\(%d(x-1)\\).' % (a, b))
    v = a + b * (n - 1)
    return Q4('A taxi fare (thousand VND) for \\(x\\) km is \\(%d+%d(x-1)\\). How much is a trip of %d km?' % (a, b, n), 'Tiền taxi (nghìn đồng) khi đi \\(x\\) km là \\(%d+%d(x-1)\\). Đi %d km hết bao nhiêu tiền?' % (a, b, n),
              '%d\\text{ thousand VND}' % v, ['%d\\text{ thousand VND}' % t for t in [a + b * n, (a + b) * (n - 1), b * n]],
              '\\(%d+%d\\cdot %d=%d\\).' % (a, b, n - 1, v), '\\(%d+%d\\cdot %d=%d\\).' % (a, b, n - 1, v))

def b24_trip(r, lv):
    v1 = PICK(r, [30, 40, 45, 50, 60]); v2 = PICK(r, [4, 5, 6]); x = PICK(r, [F(1), F(2), F('1.5'), F('2.5')]); y = PICK(r, [F('0.5'), F(1), F('1.5')])
    d = v1 * x + v2 * y
    return Q4('A person travels by car at %d km/h for \\(x\\) hours and then walks at %d km/h for \\(y\\) hours. The total distance is \\(%dx+%dy\\) km. Find it when \\(x=%s\\), \\(y=%s\\).' % (v1, v2, v1, v2, vn(x), vn(y)),
              'Một người đi ô tô với vận tốc %d km/h trong \\(x\\) giờ rồi đi bộ với vận tốc %d km/h trong \\(y\\) giờ. Tổng quãng đường là \\(%dx+%dy\\) km. Tính quãng đường khi \\(x=%s\\), \\(y=%s\\).' % (v1, v2, v1, v2, vn(x), vn(y)),
              '%s\\text{ km}' % vn(d), ['%s\\text{ km}' % vn(t) for t in [v1 * y + v2 * x, (v1 + v2) * (x + y), v1 * x, d + v2]],
              '\\(%d\\cdot %s+%d\\cdot %s=%s\\).' % (v1, vn(x), v2, vn(y), vn(d)), '\\(%d\\cdot %s+%d\\cdot %s=%s\\).' % (v1, vn(x), v2, vn(y), vn(d)))

def TFQ(lst):
    def f(r, lv):
        e, v, a = PICK(r, lst)
        return dict(en=e, vi=v, ans=a, ee='Recall the definitions and rules of the lesson.', ev='Nhớ lại các khái niệm, quy tắc trong bài.')
    f.__name__ = 'tf_list'; return f

TF24 = [('\\(23+8\\cdot 9\\) is a numerical expression.', '\\(23+8\\cdot 9\\) là một biểu thức số.', True),
        ('\\(3a+7\\) is a numerical expression.', '\\(3a+7\\) là một biểu thức số.', False),
        ('The expression \\(3a+b\\) has two variables, \\(a\\) and \\(b\\).', 'Biểu thức \\(3a+b\\) có hai biến là \\(a\\) và \\(b\\).', True),
        ('In an algebraic expression we usually omit the multiplication sign between a number and a letter: \\(2\\cdot a\\) is written \\(2a\\).', 'Trong biểu thức đại số, thường bỏ dấu nhân giữa số và chữ: \\(2\\cdot a\\) viết là \\(2a\\).', True),
        ('“Half of the sum of \\(x\\) and \\(y\\)” is written \\(x+\\dfrac{y}{2}\\).', '“Nửa tổng của \\(x\\) và \\(y\\)” được viết là \\(x+\\dfrac{y}{2}\\).', False),
        ('\\(x\\cdot x\\cdot x\\) is written \\(3x\\).', '\\(x\\cdot x\\cdot x\\) được viết là \\(3x\\).', False)]

def b24_tf_calc(r, lv):
    a, b = nz(r, -5, 5), r.randint(-9, 9); x = nz(r, -4, 4); v = a * x * x + b; ok = r.random() < .5; c = v if ok else PICK(r, [-a * x * x + b, a * 2 * x + b, v + 1])
    if c == v and not ok: raise AssertionError
    e = pd({2: a, 0: b})
    return dict(en='The value of \\(%s\\) at \\(x=%d\\) is \\(%d\\).' % (e, x, c), vi='Giá trị của biểu thức \\(%s\\) tại \\(x=%d\\) là \\(%d\\).' % (e, x, c), ans=ok,
                ee='\\(%s\\cdot %s^2%s=%d\\).' % (sv(a), br(x), mono(b, 0, first=False) if b else '', v), ev='\\(%s\\cdot %s^2%s=%d\\).' % (sv(a), br(x), mono(b, 0, first=False) if b else '', v))

def b24_short(r, lv):
    a, b, c = nz(r, -4, 4), nz(r, -6, 6), r.randint(-9, 9); x = nz(r, -3, 3); e = {2: a, 1: b, 0: c}; v = val(e, x)
    return dict(en='Evaluate \\(%s\\) at \\(x=%d\\).' % (pd(e), x), vi='Tính giá trị của biểu thức \\(%s\\) tại \\(x=%d\\).' % (pd(e), x), key=str(v), ee='The value is \\(%d\\).' % v, ev='Giá trị bằng \\(%d\\).' % v)

def b24_short2(r, lv):
    q = b24_taxi(r, lv)
    if 'How much' not in q['en']: raise AssertionError
    return dict(en=q['en'] + ' (in thousand VND)', vi=q['vi'] + ' (đơn vị nghìn đồng)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L24_GROUPS = [[('mcq', b24_kind), ('mcq', b24_write), ('mcq', b24_eval)], [('tf', TFQ(TF24)), ('tf', b24_tf_calc)], [('short', b24_short), ('short', b24_short2)],
              [('mcq', b24_kind), ('mcq', b24_write), ('mcq', b24_kind)], [('mcq', b24_eval), ('mcq', b24_write), ('mcq', b24_eval2)],
              [('mcq', b24_perim), ('mcq', b24_eval2), ('mcq', b24_cost)], [('mcq', b24_taxi), ('mcq', b24_trip), ('mcq', b24_perim)]]

# =====================================================================================================
# BÀI 25. ĐA THỨC MỘT BIẾN
# =====================================================================================================
def b25_mono(r, lv):
    a, n = nz(r, -9, 9), r.randint(2, 6)
    good = mono(a, n)
    bads = ['x^{%d}+%d' % (n, abs(a)), '\\dfrac{%d}{x^{%d}}' % (abs(a), n), '%sx^{%d}y' % (cf(a) if abs(a) != 1 else '', n), '\\sqrt{x}+%d' % abs(a), 'x-%d' % abs(a)]
    r.shuffle(bads)
    bads = bads[:2] + [mono(a, n + 1)]
    return Q4('Which of the following is a monomial in the variable \\(x\\) with coefficient \\(%d\\) and degree %d?' % (a, n), 'Biểu thức nào sau đây là đơn thức một biến \\(x\\) có hệ số \\(%d\\) và bậc %d?' % (a, n), good, bads,
              'A monomial in one variable has the form \\(ax^n\\): a number times a power of \\(x\\).', 'Đơn thức một biến có dạng \\(ax^n\\): tích của một số với một lũy thừa của \\(x\\).')

def b25_degcoef(r, lv):
    k = PICK(r, ['plain', 'frac', 'pow', 'prod'])
    if k == 'plain': c, n = F(nz(r, -9, 9)), r.randint(1, 7); s = mono(c, n)
    elif k == 'frac': c, n = F(nz(r, -5, 5), PICK(r, [2, 3, 5, 7])), r.randint(1, 6); s = mono(c, n)
    elif k == 'pow': b = r.randint(2, 4); c, n = F(b * b), r.randint(1, 5); s = '%d^2%s' % (b, 'x' if n == 1 else 'x^{%d}' % n)
    else:
        a, b, m, n0 = nz(r, -6, 6), nz(r, -5, 5), r.randint(1, 4), r.randint(1, 4); c, n = F(a * b), m + n0
        s = '%s\\cdot %s' % (P_(mono(a, m)) if a < 0 else mono(a, m), P_(mono(b, n0)))
    if c.denominator != 1 and not term(c) and k != 'frac': raise AssertionError
    cs = sv(c) if c.denominator == 1 or term(c) else ('-' if c < 0 else '') + '\\frac{%d}{%d}' % (abs(c.numerator), c.denominator)
    good = tx('coefficient \\(%s\\), degree \\(%d\\)' % (cs, n), 'hệ số \\(%s\\), bậc \\(%d\\)' % (cs, n))
    alt = [(sv(-c) if c.denominator == 1 else '-' + cs if c > 0 else cs[1:], n), (cs, n + 1), (str(n), int(c) if c.denominator == 1 and c != n else n - 1)]
    bads = [tx('coefficient \\(%s\\), degree \\(%s\\)' % a, 'hệ số \\(%s\\), bậc \\(%s\\)' % a) for a in alt] + [tx('coefficient \\(%s\\), degree \\(%d\\)' % (cs, max(0, n - 1)), 'hệ số \\(%s\\), bậc \\(%d\\)' % (cs, max(0, n - 1)))]
    return Q4('Simplify if necessary, then give the coefficient and the degree of the monomial \\(%s\\).' % s, 'Thu gọn (nếu cần) rồi cho biết hệ số và bậc của đơn thức \\(%s\\).' % s, good, bads,
              'The monomial is \\(%s\\).' % mono(c, n), 'Đơn thức là \\(%s\\).' % mono(c, n))

def _split(r, P, k=2):
    """Viết P chưa thu gọn: tách k hạng tử thành hai hạng tử đồng dạng, xáo trộn."""
    ts = []
    es = list(P); sp = r.sample(es, min(k, len(es)))
    for e in es:
        if e in sp:
            a = nz(r, -7, 7)
            if a == P[e]: a += 1
            ts += [(F(a), e), (P[e] - a, e)]
        else: ts.append((P[e], e))
    r.shuffle(ts); return ts

def b25_simplify(r, lv):
    P = rp(r, r.randint(3, 4), 4); ts = _split(r, P)
    if any(c == 0 for c, _ in ts): raise AssertionError
    e1 = r.choice(list(P)); w1 = dict(P); w1[e1] = P[e1] + PICK(r, [2, -2, 1])
    e2 = r.choice(list(P)); w2 = dict(P); w2[e2] = -P[e2]
    w3 = dict(P); e3 = min(P); w3.pop(e3)
    g, b = popt(P, [w1, w2, w3])
    return Q4('Simplify \\(P(x)=%s\\) and arrange it in descending powers of \\(x\\).' % pt(ts), 'Thu gọn và sắp xếp theo lũy thừa giảm của biến: \\(P(x)=%s\\).' % pt(ts), g, b,
              'Collect the like terms: \\(P(x)=%s\\).' % g, 'Cộng các hạng tử cùng bậc: \\(P(x)=%s\\).' % g)

def b25_info(r, lv):
    d = r.randint(2, 4); P = rp(r, d, d + 1); top = d + 1; a = nz(r, -6, 6)
    ts = _split(r, P, 1) + [(F(a), top), (F(-a), top)]; r.shuffle(ts)
    if any(c == 0 for c, _ in ts): raise AssertionError
    k = PICK(r, ['deg', 'lead', 'const']); c0 = P.get(0, F(0))
    if k == 'deg': good, bads = str(d), [str(top), str(d - 1), str(len(ts))]; qe, qv = 'the degree', 'bậc'
    elif k == 'lead': good, bads = sv(P[d]), [sv(a), sv(-P[d]), sv(c0) if c0 != P[d] else sv(P[d] + 1), '1']; qe, qv = 'the leading coefficient', 'hệ số cao nhất'
    else: good, bads = sv(c0), [sv(P[d]), sv(c0 + 1), sv(-c0) if c0 else '1', str(d)]; qe, qv = 'the constant term', 'hệ số tự do'
    return Q4('Find %s of \\(P(x)=%s\\).' % (qe, pt(ts)), 'Tìm %s của đa thức \\(P(x)=%s\\).' % (qv, pt(ts)), good, bads,
              'Simplify first (the terms in \\(x^{%d}\\) cancel): \\(P(x)=%s\\).' % (top, pd(P)), 'Thu gọn trước (các hạng tử chứa \\(x^{%d}\\) triệt tiêu): \\(P(x)=%s\\).' % (top, pd(P)))

def b25_value(r, lv):
    P = rp(r, r.randint(2, 3), 3, cr=6); x = PICK(r, [F(-2), F(-1), F(2), F(3), F(1, 2), F(-1, 2)]); v = val(P, x)
    if not term(v): raise AssertionError
    bads = [val(P, -x), v + P.get(0, 1), val({e: abs(c) for e, c in P.items()}, x), v * 2 if v else F(1)]
    return Q4('Let \\(P(x)=%s\\). Find \\(P\\left(%s\\right)\\).' % (pd(P), sv(x)), 'Cho \\(P(x)=%s\\). Tính \\(P\\left(%s\\right)\\).' % (pd(P), sv(x)), sv(v), [sv(t) for t in bads],
              'Substitute \\(x=%s\\): \\(P\\left(%s\\right)=%s\\).' % (sv(x), sv(x), sv(v)), 'Thay \\(x=%s\\): \\(P\\left(%s\\right)=%s\\).' % (sv(x), sv(x), sv(v)))

def b25_root(r, lv):
    p, q = r.sample([x for x in range(-5, 6) if x], 2); P = mul({1: 1, 0: -p}, {1: 1, 0: -q})
    cand = [c for c in range(-6, 7) if c not in (p, q)]; bads = r.sample(cand, 3)
    return Q4('Which number is a root of \\(Q(x)=%s\\)?' % pd(P), 'Số nào là nghiệm của đa thức \\(Q(x)=%s\\)?' % pd(P), str(PICK(r, [p, q])), [str(b) for b in bads],
              '\\(Q(%d)=0\\) and \\(Q(%d)=0\\); the other numbers give non-zero values.' % (p, q), '\\(Q(%d)=0\\) và \\(Q(%d)=0\\); các số còn lại cho giá trị khác 0.' % (p, q))

def b25_rootlin(r, lv):
    a = nz(r, -8, 8); x0 = PICK(r, [F(nz(r, -9, 9)), F(nz(r, -5, 5), PICK(r, [2, 4, 5]))]); b = -a * x0
    if b.denominator != 1 or b == 0: raise AssertionError
    P = {1: a, 0: b}
    return Q4('Find the root of \\(P(x)=%s\\).' % pd(P), 'Tìm nghiệm của đa thức \\(P(x)=%s\\).' % pd(P), 'x=%s' % sv(x0), ['x=%s' % sv(t) for t in [-x0, F(1) / x0 if x0 else 1, b * a if abs(b * a) < 100 else x0 + 1, x0 + 1]],
              '\\(%s=0\\Rightarrow x=%s\\).' % (pd(P), sv(x0)), '\\(%s=0\\Rightarrow x=%s\\).' % (pd(P), sv(x0)))

def b25_tank(r, lv):
    a, b = PICK(r, [18, 20, 22, 25]), PICK(r, [12, 14, 15, 16]); c = PICK(r, [F('1.5'), F(2), F('2.5'), F(3)]); k = PICK(r, ['poly', 'const'])
    P = {1: a + b, 0: b * F(1, 2) + c}
    if k == 'poly':
        return Q4('Two pumps fill a tank: the first delivers %d m³ per hour, the second %d m³ per hour. Both run for \\(x\\) hours, then the second runs alone for 0.5 hour more. The tank already contained %s m³. Which polynomial gives the capacity of the tank (m³)?' % (a, b, vn(c)),
                  'Hai máy bơm bơm nước vào bể: máy thứ nhất bơm %d m³ mỗi giờ, máy thứ hai %d m³ mỗi giờ. Cả hai chạy trong \\(x\\) giờ, sau đó máy thứ hai chạy thêm 0,5 giờ. Trong bể có sẵn %s m³ nước. Đa thức nào biểu thị dung tích của bể (m³)?' % (a, b, vn(c)),
                  pd(P), [pd(t) for t in [{1: a + b, 0: c}, {1: a + b + F(1, 2), 0: c}, {1: a * b, 0: b * F(1, 2) + c}]],
                  '\\(%dx+%d(x+0{,}5)+%s=%s\\).' % (a, b, vn(c), pd(P)), '\\(%dx+%d(x+0{,}5)+%s=%s\\).' % (a, b, vn(c), pd(P)))
    return Q4('The capacity of a tank is \\(%dx+%d(x+0{,}5)+%s\\) m³. After simplifying, what is the constant term of this polynomial?' % (a, b, vn(c)),
              'Dung tích một bể nước là \\(%dx+%d(x+0{,}5)+%s\\) m³. Sau khi thu gọn, hệ số tự do của đa thức này là bao nhiêu?' % (a, b, vn(c)),
              vn(P[0]), [vn(t) for t in [c, F(a + b), P[0] + b * F(1, 2), F(b)]], 'Simplified: \\(%s\\).' % pd(P), 'Thu gọn: \\(%s\\).' % pd(P))

TF25 = [('\\(-4x^3\\) is a monomial of degree 3.', '\\(-4x^3\\) là đơn thức bậc 3.', True), ('A non-zero number is a monomial of degree 0.', 'Một số khác 0 là đơn thức bậc 0.', True),
        ('The zero polynomial has degree 0.', 'Đa thức không có bậc là 0.', False), ('The degree of \\(3x^2-5x^4+1\\) is 2.', 'Bậc của đa thức \\(3x^2-5x^4+1\\) là 2.', False),
        ('\\(x=0\\) is a root of every polynomial whose constant term is 0.', '\\(x=0\\) là nghiệm của mọi đa thức có hệ số tự do bằng 0.', True),
        ('The leading coefficient of \\(-2x^2+4x+5\\) is 5.', 'Hệ số cao nhất của \\(-2x^2+4x+5\\) là 5.', False),
        ('\\(\\dfrac{1}{x}+2\\) is a polynomial in \\(x\\).', '\\(\\dfrac{1}{x}+2\\) là một đa thức của biến \\(x\\).', False)]

def b25_tf_root(r, lv):
    p, q = r.sample([x for x in range(-4, 5) if x], 2); P = mul({1: 1, 0: -p}, {1: 1, 0: -q}); ok = r.random() < .5; c = PICK(r, [p, q]) if ok else PICK(r, [-p if -p != q else p + q + 7, -q if -q != p else p + q + 7])
    if (val(P, c) == 0) != ok: raise AssertionError
    return dict(en='\\(x=%d\\) is a root of \\(%s\\).' % (c, pd(P)), vi='\\(x=%d\\) là nghiệm của đa thức \\(%s\\).' % (c, pd(P)), ans=ok,
                ee='The value at \\(x=%d\\) is \\(%s\\).' % (c, sv(val(P, c))), ev='Giá trị tại \\(x=%d\\) là \\(%s\\).' % (c, sv(val(P, c))))

def b25_short(r, lv):
    P = rp(r, r.randint(2, 3), 3, cr=6); x = nz(r, -3, 3); v = val(P, x)
    return dict(en='Let \\(P(x)=%s\\). Find \\(P(%d)\\).' % (pd(P), x), vi='Cho \\(P(x)=%s\\). Tính \\(P(%d)\\).' % (pd(P), x), key=str(v), ee='\\(P(%d)=%d\\).' % (x, v), ev='\\(P(%d)=%d\\).' % (x, v))

def b25_short2(r, lv):
    q = b25_info(r, lv)
    return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer.', 'Nhập một số nguyên.'))

L25_GROUPS = [[('mcq', b25_mono), ('mcq', b25_degcoef), ('mcq', b25_simplify)], [('tf', TFQ(TF25)), ('tf', b25_tf_root)], [('short', b25_short), ('short', b25_short2)],
              [('mcq', b25_degcoef), ('mcq', b25_mono), ('mcq', b25_degcoef)], [('mcq', b25_simplify), ('mcq', b25_info), ('mcq', b25_value)],
              [('mcq', b25_root), ('mcq', b25_rootlin), ('mcq', b25_info)], [('mcq', b25_tank), ('mcq', b25_root), ('mcq', b25_rootlin)]]

# =====================================================================================================
# BÀI 26. CỘNG, TRỪ ĐA THỨC MỘT BIẾN
# =====================================================================================================
def _pq(r, dmin=2, dmax=4):
    while True:
        P = rp(r, r.randint(dmin, dmax), None, cr=7); Q = rp(r, r.randint(dmin, dmax), None, cr=7)
        if len(set(P) & set(Q)) >= 2 and add(P, Q) and sub(P, Q): return P, Q

def _wrong_minus(P, Q):
    """Lỗi hay gặp: chỉ đổi dấu hạng tử đầu của Q."""
    ks = sorted(Q, reverse=True); W = dict(P)
    for i, e in enumerate(ks): W[e] = W.get(e, 0) + (-Q[e] if i == 0 else Q[e])
    return clean(W)

def b26_sum(r, lv):
    P, Q = _pq(r); S = add(P, Q)
    e = r.choice(list(S)); w1 = dict(S); w1[e] += PICK(r, [1, -1, 2])
    g, b = popt(S, [sub(P, Q), w1, add(P, {e2: -c if e2 == max(Q) else c for e2, c in Q.items()})])
    return Q4('Let \\(P(x)=%s\\) and \\(Q(x)=%s\\). Find \\(P(x)+Q(x)\\).' % (pd(P), pd(Q)), 'Cho \\(P(x)=%s\\) và \\(Q(x)=%s\\). Tính \\(P(x)+Q(x)\\).' % (pd(P), pd(Q)), g, b,
              'Remove the brackets and collect the like terms: \\(%s\\).' % g, 'Bỏ dấu ngoặc rồi cộng các hạng tử cùng bậc: \\(%s\\).' % g)

def b26_diff(r, lv):
    P, Q = _pq(r); D = sub(P, Q)
    g, b = popt(D, [_wrong_minus(P, Q), sub(Q, P), add(P, Q)])
    return Q4('Let \\(P(x)=%s\\) and \\(Q(x)=%s\\). Find \\(P(x)-Q(x)\\).' % (pd(P), pd(Q)), 'Cho \\(P(x)=%s\\) và \\(Q(x)=%s\\). Tính \\(P(x)-Q(x)\\).' % (pd(P), pd(Q)), g, b,
              'A minus sign before the brackets changes the sign of every term of \\(Q(x)\\): \\(%s\\).' % g, 'Dấu trừ trước ngoặc đổi dấu mọi hạng tử của \\(Q(x)\\): \\(%s\\).' % g)

def b26_find(r, lv):
    P, R = _pq(r); k = PICK(r, ['plus', 'minus'])
    if k == 'plus': Q = sub(R, P); se = 'P(x)+Q(x)=%s' % pd(R); bads = [add(R, P), sub(P, R), _wrong_minus(R, P)]
    else: Q = sub(P, R); se = 'P(x)-Q(x)=%s' % pd(R); bads = [sub(R, P), add(P, R), _wrong_minus(P, R)]
    g, b = popt(Q, bads)
    return Q4('Given \\(P(x)=%s\\) and \\(%s\\). Find \\(Q(x)\\).' % (pd(P), se), 'Cho \\(P(x)=%s\\) và \\(%s\\). Tìm đa thức \\(Q(x)\\).' % (pd(P), se), g, b,
              ('\\(Q(x)=%s-P(x)\\)' % P_(pd(R)) if k == 'plus' else '\\(Q(x)=P(x)-%s\\)' % P_(pd(R))) + ' \\(=%s\\).' % g,
              ('\\(Q(x)=%s-P(x)\\)' % P_(pd(R)) if k == 'plus' else '\\(Q(x)=P(x)-%s\\)' % P_(pd(R))) + ' \\(=%s\\).' % g)

def b26_coef(r, lv):
    P, Q = _pq(r, 3, 4); k = PICK(r, ['+', '-']); S = add(P, Q) if k == '+' else sub(P, Q); e = PICK(r, sorted(set(P) & set(Q)))
    c = S.get(e, F(0)); bads = [P.get(e, 0) - Q.get(e, 0) if k == '+' else P.get(e, 0) + Q.get(e, 0), -c, c + 1, P.get(e, 0)]
    return Q4('Let \\(P(x)=%s\\) and \\(Q(x)=%s\\). What is the coefficient of \\(%s\\) in \\(P(x)%sQ(x)\\)?' % (pd(P), pd(Q), mono(1, e) if e else '\\text{the constant term}', k),
              'Cho \\(P(x)=%s\\) và \\(Q(x)=%s\\). Hệ số của \\(%s\\) trong \\(P(x)%sQ(x)\\) là bao nhiêu?' % (pd(P), pd(Q), mono(1, e) if e else '\\text{hạng tử tự do}', k),
              sv(c), [sv(t) for t in bads], '\\(%s%s%s=%s\\).' % (sv(P.get(e, 0)), k, br(Q.get(e, 0)), sv(c)), '\\(%s%s%s=%s\\).' % (sv(P.get(e, 0)), k, br(Q.get(e, 0)), sv(c)))

def b26_deg(r, lv):
    d = r.randint(3, 5); a = nz(r, -7, 7); P = rp(r, d - 1, None, cr=6); P[d] = F(a); Q = rp(r, d - 1, None, cr=6); Q[d] = F(-a)
    S = add(P, Q)
    if not S: raise AssertionError
    good = str(deg(S))
    return Q4('Let \\(P(x)=%s\\) and \\(Q(x)=%s\\). What is the degree of \\(P(x)+Q(x)\\)?' % (pd(P), pd(Q)), 'Cho \\(P(x)=%s\\) và \\(Q(x)=%s\\). Bậc của đa thức \\(P(x)+Q(x)\\) là' % (pd(P), pd(Q)),
              good, [str(x) for x in [d, 2 * d, d + 1, deg(S) - 1 if deg(S) > 0 else d - 2]],
              'The terms in \\(x^{%d}\\) cancel: \\(P(x)+Q(x)=%s\\).' % (d, pd(S)), 'Các hạng tử chứa \\(x^{%d}\\) triệt tiêu: \\(P(x)+Q(x)=%s\\).' % (d, pd(S)))

def b26_val(r, lv):
    P, Q = _pq(r, 2, 3); x = nz(r, -2, 2); D = sub(P, Q); v = val(D, x)
    return Q4('Let \\(P(x)=%s\\) and \\(Q(x)=%s\\). Find the value of \\(P(x)-Q(x)\\) at \\(x=%d\\).' % (pd(P), pd(Q), x), 'Cho \\(P(x)=%s\\) và \\(Q(x)=%s\\). Tính giá trị của \\(P(x)-Q(x)\\) tại \\(x=%d\\).' % (pd(P), pd(Q), x),
              sv(v), [sv(t) for t in [val(add(P, Q), x), -v if v else F(1), val(_wrong_minus(P, Q), x), v + 1]],
              '\\(P(%d)=%s\\), \\(Q(%d)=%s\\), so \\(P(%d)-Q(%d)=%s\\).' % (x, sv(val(P, x)), x, sv(val(Q, x)), x, x, sv(v)), '\\(P(%d)=%s\\), \\(Q(%d)=%s\\) nên \\(P(%d)-Q(%d)=%s\\).' % (x, sv(val(P, x)), x, sv(val(Q, x)), x, x, sv(v)))

def b26_books(r, lv):
    a, b, c = PICK(r, [F(15), F(18), F(20)]), PICK(r, [F('12.5'), F(12), F(14)]), PICK(r, [F('21.5'), F(22), F(25)]); m, n = r.randint(3, 9), r.randint(2, 8); nm = PICK(r, NAMES)
    T = {1: a + b + c, 0: b * m + a * n}
    return Q4('%s buys \\(x\\) science books at %s thousand VND each, \\(x+%d\\) reference books at %s thousand VND each and \\(x+%d\\) comic books at %s thousand VND each. Which polynomial gives the total cost (thousand VND)?' % (nm, vn(c), m, vn(b), n, vn(a)),
              'Bạn %s mua \\(x\\) quyển sách khoa học giá %s nghìn đồng mỗi quyển, \\(x+%d\\) quyển sách tham khảo giá %s nghìn đồng mỗi quyển và \\(x+%d\\) quyển truyện tranh giá %s nghìn đồng mỗi quyển. Đa thức nào biểu thị tổng số tiền (nghìn đồng)?' % (nm, vn(c), m, vn(b), n, vn(a)),
              pd(T), [pd(t) for t in [{1: a + b + c, 0: F(m + n)}, {1: a + b + c, 0: a * m + b * n}, {1: 3 * (a + b + c), 0: b * m + a * n}]],
              '\\(%sx+%s(x+%d)+%s(x+%d)=%s\\).' % (vn(c), vn(b), m, vn(a), n, pd(T)), '\\(%sx+%s(x+%d)+%s(x+%d)=%s\\).' % (vn(c), vn(b), m, vn(a), n, pd(T)))

def b26_tri(r, lv):
    pos = lambda: {2: F(r.randint(1, 4)), 1: F(r.randint(1, 6)), 0: F(r.randint(-3, 6))}
    A, B, C = pos(), pos(), pos(); Pm = add(add(A, B), C)
    return Q4('A triangle has perimeter \\(%s\\) (cm); two of its sides are \\(%s\\) and \\(%s\\) (cm). Which polynomial gives the third side?' % (pd(Pm), pd(A), pd(B)),
              'Một tam giác có chu vi \\(%s\\) (cm), hai cạnh là \\(%s\\) và \\(%s\\) (cm). Đa thức nào biểu thị cạnh thứ ba?' % (pd(Pm), pd(A), pd(B)),
              pd(C), [pd(t) for t in [add(Pm, add(A, B)), sub(add(A, B), Pm), sub(Pm, sub(A, B))]],
              '\\(%s-%s-%s=%s\\).' % (P_(pd(Pm)), P_(pd(A)), P_(pd(B)), pd(C)), '\\(%s-%s-%s=%s\\).' % (P_(pd(Pm)), P_(pd(A)), P_(pd(B)), pd(C)))

TF26 = [('To add two polynomials, we add the coefficients of like terms.', 'Muốn cộng hai đa thức, ta cộng các hệ số của các hạng tử cùng bậc.', True),
        ('\\(P(x)-Q(x)\\) is obtained by changing the sign of only the first term of \\(Q(x)\\).', '\\(P(x)-Q(x)\\) có được bằng cách chỉ đổi dấu hạng tử đầu tiên của \\(Q(x)\\).', False),
        ('The sum of two polynomials of degree 4 always has degree 4.', 'Tổng của hai đa thức bậc 4 luôn là đa thức bậc 4.', False),
        ('When setting out in columns, we line up the like terms and leave a gap for a missing term.', 'Khi đặt tính theo cột, ta đặt các hạng tử cùng bậc thẳng cột và để trống chỗ hạng tử bị thiếu.', True),
        ('\\(P(x)-Q(x)=-\\big(Q(x)-P(x)\\big)\\).', '\\(P(x)-Q(x)=-\\big(Q(x)-P(x)\\big)\\).', True),
        ('\\((3x^2-x)-(x^2-x)=2x^2-2x\\).', '\\((3x^2-x)-(x^2-x)=2x^2-2x\\).', False)]

def b26_tf_calc(r, lv):
    P, Q = _pq(r, 2, 3); ok = r.random() < .5; S = sub(P, Q) if ok else _wrong_minus(P, Q)
    if S == sub(P, Q) and not ok: raise AssertionError
    return dict(en='If \\(P(x)=%s\\) and \\(Q(x)=%s\\), then \\(P(x)-Q(x)=%s\\).' % (pd(P), pd(Q), pd(S)), vi='Nếu \\(P(x)=%s\\) và \\(Q(x)=%s\\) thì \\(P(x)-Q(x)=%s\\).' % (pd(P), pd(Q), pd(S)), ans=ok,
                ee='\\(P(x)-Q(x)=%s\\).' % pd(sub(P, Q)), ev='\\(P(x)-Q(x)=%s\\).' % pd(sub(P, Q)))

def b26_short(r, lv):
    q = b26_coef(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer.', 'Nhập một số nguyên.'))

def b26_short2(r, lv):
    P, Q = _pq(r, 2, 3); x = nz(r, -2, 3); v = val(add(P, Q), x)
    return dict(en='Let \\(P(x)=%s\\) and \\(Q(x)=%s\\). Find the value of \\(P(x)+Q(x)\\) at \\(x=%d\\).' % (pd(P), pd(Q), x), vi='Cho \\(P(x)=%s\\) và \\(Q(x)=%s\\). Tính giá trị của \\(P(x)+Q(x)\\) tại \\(x=%d\\).' % (pd(P), pd(Q), x),
                key=str(v), ee='\\(P(x)+Q(x)=%s\\); value \\(%d\\).' % (pd(add(P, Q)), v), ev='\\(P(x)+Q(x)=%s\\); giá trị \\(%d\\).' % (pd(add(P, Q)), v))

L26_GROUPS = [[('mcq', b26_sum), ('mcq', b26_diff), ('mcq', b26_sum)], [('tf', TFQ(TF26)), ('tf', b26_tf_calc)], [('short', b26_short), ('short', b26_short2)],
              [('mcq', b26_sum), ('mcq', b26_coef), ('mcq', b26_diff)], [('mcq', b26_diff), ('mcq', b26_deg), ('mcq', b26_val)],
              [('mcq', b26_find), ('mcq', b26_coef), ('mcq', b26_tri)], [('mcq', b26_books), ('mcq', b26_find), ('mcq', b26_deg)]]

# =====================================================================================================
# BÀI 27. PHÉP NHÂN ĐA THỨC MỘT BIẾN
# =====================================================================================================
def b27_mono(r, lv):
    a, m = nz(r, -6, 6), r.randint(1, 4); M = {m: F(a)}; P = rp(r, r.randint(2, 3), 3, cr=6); R = mul(M, P)
    w1 = clean({e * m if e else m: c * a for e, c in P.items()})
    w2 = clean({e + m: c * a if e == max(P) else c for e, c in P.items()})
    w3 = mul({m: F(-a)}, P)
    g, b = popt(R, [w1, w2, w3])
    return Q4('Find the product \\(%s\\cdot %s\\).' % (P_(mono(a, m)) if a < 0 else mono(a, m), P_(pd(P))), 'Tính tích \\(%s\\cdot %s\\).' % (P_(mono(a, m)) if a < 0 else mono(a, m), P_(pd(P))), g, b,
              'Multiply \\(%s\\) by each term (add the exponents): \\(%s\\).' % (mono(a, m), g), 'Nhân \\(%s\\) với từng hạng tử (cộng số mũ): \\(%s\\).' % (mono(a, m), g))

def b27_pp(r, lv):
    k = PICK(r, ['11', '12'])
    if k == '11': A = {1: F(nz(r, -4, 4)), 0: F(nz(r, -7, 7))}; B = {1: F(nz(r, -4, 4)), 0: F(nz(r, -7, 7))}
    else: A = {1: F(1), 0: F(nz(r, -5, 5))}; B = rp(r, 2, 3, cr=6)
    R = mul(A, B)
    w1 = clean({max(A) + max(B): A[max(A)] * B[max(B)], 0: A.get(0, 0) * B.get(0, 0)}) if k == '11' else mul({1: F(1)}, B)
    w2 = mul({1: A[1], 0: -A[0]}, B); w3 = dict(R); e = r.choice(list(R)); w3[e] = -R[e]
    g, b = popt(R, [w1, w2, w3])
    return Q4('Find the product \\(%s\\cdot %s\\).' % (P_(pd(A)), P_(pd(B))), 'Tính tích \\(%s\\cdot %s\\).' % (P_(pd(A)), P_(pd(B))), g, b,
              'Multiply each term of the first polynomial by each term of the second, then collect like terms: \\(%s\\).' % g, 'Nhân mỗi hạng tử của đa thức thứ nhất với từng hạng tử của đa thức thứ hai rồi thu gọn: \\(%s\\).' % g)

def b27_coef(r, lv):
    A = rp(r, 2, 3, cr=5); B = {1: F(nz(r, -5, 5)), 0: F(nz(r, -5, 5))}; R = mul(A, B); e = r.randint(1, 2); c = R.get(e, F(0))
    bads = [A.get(e - 1, 0) * B[1], A.get(e, 0) * B[0], -c, c + 1]
    return Q4('Without expanding everything, find the coefficient of \\(%s\\) in \\(%s\\cdot %s\\).' % (mono(1, e), P_(pd(A)), P_(pd(B))), 'Không cần khai triển hết, tìm hệ số của \\(%s\\) trong tích \\(%s\\cdot %s\\).' % (mono(1, e), P_(pd(A)), P_(pd(B))),
              sv(c), [sv(t) for t in bads], 'Terms giving \\(%s\\): \\(%s\\cdot %s+%s\\cdot %s=%s\\).' % (mono(1, e), br(A.get(e - 1, 0)), br(B[1]), br(A.get(e, 0)), br(B[0]), sv(c)),
              'Các tích cho \\(%s\\): \\(%s\\cdot %s+%s\\cdot %s=%s\\).' % (mono(1, e), br(A.get(e - 1, 0)), br(B[1]), br(A.get(e, 0)), br(B[0]), sv(c)))

def b27_deg(r, lv):
    m, n = r.randint(2, 5), r.randint(1, 4); A = rp(r, m, None, cr=6); B = rp(r, n, None, cr=6)
    return Q4('What is the degree of the product \\(%s\\cdot %s\\)?' % (P_(pd(A)), P_(pd(B))), 'Bậc của tích \\(%s\\cdot %s\\) là' % (P_(pd(A)), P_(pd(B))),
              str(m + n), [str(m * n) if m * n != m + n else str(m + n + 1), str(max(m, n)), str(m + n - 1)], 'The degree of a product is the sum of the degrees: \\(%d+%d=%d\\).' % (m, n, m + n), 'Bậc của tích bằng tổng các bậc: \\(%d+%d=%d\\).' % (m, n, m + n))

def b27_simpl(r, lv):
    a, b, c, d = nz(r, -5, 5), nz(r, -6, 6), nz(r, -5, 5), nz(r, -6, 6)
    A = add(mul({1: F(a)}, {1: F(1), 0: F(b)}), mul({1: F(c)}, {1: F(1), 0: F(d)}))
    s = '%s(x%s)%s(x%s)' % (mono(a, 1), mono(b, 0, first=False), mono(c, 1, first=False), mono(d, 0, first=False))
    if not A: raise AssertionError
    w1 = add(mul({1: F(a)}, {1: F(1), 0: F(b)}), mul({1: F(c)}, {1: F(1), 0: F(-d)})); w2 = clean({2: F(a + c), 0: F(a * b + c * d)}); w3 = clean({2: F(a + c), 1: F(b + d)})
    g, bb = popt(A, [w1, w2, w3])
    return Q4('Simplify \\(%s\\).' % s, 'Thu gọn biểu thức \\(%s\\).' % s, g, bb, 'Expand each product, then collect like terms: \\(%s\\).' % g, 'Nhân phá ngoặc rồi cộng các hạng tử đồng dạng: \\(%s\\).' % g)

def b27_box(r, lv):
    a, b = r.sample([1, 2, 3, 4, 5], 2); k = PICK(r, ['vol', 'area'])
    if k == 'vol':
        V = mul(mul({1: F(1)}, {1: F(1), 0: F(a)}), {1: F(1), 0: F(-1)}) if r.random() < .5 else mul(mul({1: F(1)}, {1: F(1), 0: F(a)}), {1: F(1), 0: F(b)})
        h = '1' if V == mul(mul({1: F(1)}, {1: F(1), 0: F(a)}), {1: F(1), 0: F(-1)}) else None
        hs = 'x-1' if h else 'x+%d' % b
        return Q4('A box (cuboid) has width \\(x\\) cm, length \\(x+%d\\) cm and height \\(%s\\) cm. Which polynomial gives its volume (cm³)?' % (a, hs), 'Một hộp hình hộp chữ nhật có chiều rộng \\(x\\) cm, chiều dài \\(x+%d\\) cm, chiều cao \\(%s\\) cm. Đa thức nào biểu thị thể tích (cm³)?' % (a, hs),
                  pd(V), [pd(t) for t in [{3: F(1), 0: F(a * (-1 if h else b))}, add({1: F(3)}, {0: F(a + (-1 if h else b))}), clean({3: F(1), 2: V.get(2, 0), 1: -V.get(1, 0)})]],
                  '\\(V=x(x+%d)(%s)=%s\\).' % (a, hs, pd(V)), '\\(V=x(x+%d)(%s)=%s\\).' % (a, hs, pd(V)))
    S = mul({1: F(2), 0: F(a)}, {1: F(1), 0: F(b)})
    return Q4('A rectangle has sides \\(2x+%d\\) m and \\(x+%d\\) m. Which polynomial gives its area (m²)?' % (a, b), 'Một hình chữ nhật có hai cạnh \\(2x+%d\\) m và \\(x+%d\\) m. Đa thức nào biểu thị diện tích (m²)?' % (a, b),
              pd(S), [pd(t) for t in [{2: F(2), 0: F(a * b)}, {1: F(3), 0: F(a + b)}, {1: F(6), 0: F(2 * (a + b))}]],
              '\\((2x+%d)(x+%d)=%s\\).' % (a, b, pd(S)), '\\((2x+%d)(x+%d)=%s\\).' % (a, b, pd(S)))

TF27 = [('\\(x^2\\cdot x^3=x^5\\).', '\\(x^2\\cdot x^3=x^5\\).', True), ('\\(x^2\\cdot x^3=x^6\\).', '\\(x^2\\cdot x^3=x^6\\).', False),
        ('\\((x+2)(x+3)=x^2+6\\).', '\\((x+2)(x+3)=x^2+6\\).', False), ('The product of a polynomial of degree 2 and a polynomial of degree 3 has degree 5.', 'Tích của một đa thức bậc 2 và một đa thức bậc 3 là đa thức bậc 5.', True),
        ('To multiply a monomial by a polynomial, we multiply the monomial by each term of the polynomial and add the products.', 'Muốn nhân một đơn thức với một đa thức, ta nhân đơn thức với từng hạng tử của đa thức rồi cộng các tích.', True),
        ('\\(-2x(3x-1)=-6x^2-2x\\).', '\\(-2x(3x-1)=-6x^2-2x\\).', False)]

def b27_tf_calc(r, lv):
    a, b = nz(r, -6, 6), nz(r, -6, 6); R = mul({1: F(1), 0: F(a)}, {1: F(1), 0: F(b)}); ok = r.random() < .5; S = R if ok else PICK(r, [clean({2: F(1), 0: F(a * b)}), clean({2: F(1), 1: F(a + b), 0: F(-a * b)}), clean({2: F(1), 1: F(a * b), 0: F(a + b)})])
    if S == R and not ok: raise AssertionError
    s = '(x%s)(x%s)' % (mono(a, 0, first=False), mono(b, 0, first=False))
    return dict(en='\\(%s=%s\\).' % (s, pd(S)), vi='\\(%s=%s\\).' % (s, pd(S)), ans=ok, ee='\\(%s=%s\\).' % (s, pd(R)), ev='\\(%s=%s\\).' % (s, pd(R)))

def b27_short(r, lv):
    q = b27_coef(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer.', 'Nhập một số nguyên.'))

def b27_short2(r, lv):
    a, b = nz(r, -5, 5), nz(r, -5, 5); x = nz(r, -3, 3); R = mul({1: F(1), 0: F(a)}, {1: F(2), 0: F(b)}); v = val(R, x)
    s = '(x%s)(2x%s)' % (mono(a, 0, first=False), mono(b, 0, first=False))
    return dict(en='Find the value of \\(%s\\) at \\(x=%d\\).' % (s, x), vi='Tính giá trị của biểu thức \\(%s\\) tại \\(x=%d\\).' % (s, x), key=str(v), ee='\\(%s=%s\\); value \\(%d\\).' % (s, pd(R), v), ev='\\(%s=%s\\); giá trị \\(%d\\).' % (s, pd(R), v))

L27_GROUPS = [[('mcq', b27_mono), ('mcq', b27_pp), ('mcq', b27_mono)], [('tf', TFQ(TF27)), ('tf', b27_tf_calc)], [('short', b27_short), ('short', b27_short2)],
              [('mcq', b27_mono), ('mcq', b27_deg), ('mcq', b27_mono)], [('mcq', b27_pp), ('mcq', b27_coef), ('mcq', b27_pp)],
              [('mcq', b27_simpl), ('mcq', b27_coef), ('mcq', b27_deg)], [('mcq', b27_box), ('mcq', b27_simpl), ('mcq', b27_box)]]

# =====================================================================================================
# BÀI 28. PHÉP CHIA ĐA THỨC MỘT BIẾN
# =====================================================================================================
def dsx(a, b, lv=None): return '%s%s%s' % (a, DIVE, b), '%s%s%s' % (a, DIVV, b)

def b28_mm(r, lv):
    n = r.randint(1, 4); m = n + r.randint(0, 4); b = nz(r, -6, 6); q = F(nz(r, -9, 9)) if r.random() < .7 else F(nz(r, -9, 9), 2); a = q * b
    if a.denominator != 1: raise AssertionError
    se, svv = dsx(P_(mono(a, m)) if a < 0 else mono(a, m), P_(mono(b, n)))
    good = mono(q, m - n); bads = [mono(q, m + n), mono(a - b, m - n) if a != b else mono(q, m - n + 1), mono(-q, m - n), mono(q, m // n) if m // n != m - n else mono(q * 2, m - n)]
    return Q4('Find \\(%s\\).' % se, 'Tính \\(%s\\).' % svv, good, bads, 'Divide the coefficients and subtract the exponents: \\(%s\\).' % good, 'Chia hệ số cho hệ số, trừ các số mũ: \\(%s\\).' % good)

def b28_divisible(r, lv):
    b, n = nz(r, -5, 5), r.randint(2, 4); M = mono(b, n)
    good = mono(nz(r, -9, 9), n + r.randint(0, 3)); bads = [mono(nz(r, -9, 9), n - 1), mono(nz(r, -9, 9), 1) if n > 2 else '%d' % nz(r, 2, 9), mono(nz(r, -9, 9), max(0, n - 2)) if n > 2 else mono(1, n - 1)]
    return Q4('Which monomial is divisible by \\(%s\\)?' % M, 'Đơn thức nào chia hết cho \\(%s\\)?' % M, good, bads,
              'A monomial \\(ax^m\\) is divisible by \\(bx^n\\) (\\(b\\ne 0\\)) when \\(m\\ge n\\).', 'Đơn thức \\(ax^m\\) chia hết cho \\(bx^n\\) (\\(b\\ne 0\\)) khi \\(m\\ge n\\).')

def b28_pm(r, lv):
    k = r.randint(1, 2); c = nz(r, -4, 4); Qt = rp(r, r.randint(1, 3), None, cr=5); A = mul({k: F(c)}, Qt)
    se, svv = dsx(P_(pd(A)), P_(mono(c, k)))
    w1 = mul({0: F(-1)}, Qt)
    w2 = clean({e: v / c for e, v in A.items()}); w3 = dict(Qt); e = max(Qt); w3[e] = Qt[e] * c if c not in (1, -1) else Qt[e] + 1
    g, b = popt(Qt, [w1, w2, w3])
    return Q4('Find \\(%s\\).' % se, 'Tính \\(%s\\).' % svv, g, b, 'Divide each term of the polynomial by \\(%s\\): \\(%s\\).' % (mono(c, k), g), 'Chia từng hạng tử của đa thức cho \\(%s\\): \\(%s\\).' % (mono(c, k), g))

def b28_long(r, lv):
    a = nz(r, -4, 4); Qt = rp(r, 2, 3, cr=5); A = mul({1: F(1), 0: F(-a)}, Qt)
    se, svv = dsx(P_(pd(A)), P_(pd({1: 1, 0: -a})))
    w1 = mul({0: F(-1)}, Qt); w2 = dict(Qt); w2[0] = Qt.get(0, 0) + 1; w2 = clean(w2); w3, _ = divmod_p(A, {1: F(1), 0: F(a)})
    g, b = popt(Qt, [w1, w2, w3])
    return Q4('Find the quotient \\(%s\\).' % se, 'Tìm thương của phép chia \\(%s\\).' % svv, g, b,
              'Long division (or check): \\(%s\\cdot %s=%s\\).' % (P_(pd({1: 1, 0: -a})), P_(g), pd(A)), 'Đặt tính chia (hoặc thử lại): \\(%s\\cdot %s=%s\\).' % (P_(pd({1: 1, 0: -a})), P_(g), pd(A)))

def b28_rem(r, lv):
    a = nz(r, -3, 3); A = rp(r, r.randint(2, 3), None, cr=5); Qt, R = divmod_p(A, {1: F(1), 0: F(-a)}); rv = R.get(0, F(0))
    if any(c.denominator != 1 for c in Qt.values()) or rv == 0: raise AssertionError
    se, svv = dsx(P_(pd(A)), P_(pd({1: 1, 0: -a})))
    return Q4('Find the remainder of the division \\(%s\\).' % se, 'Tìm số dư của phép chia \\(%s\\).' % svv, sv(rv), [sv(t) for t in [val(A, -a), -rv, A.get(0, 0) if A.get(0, 0) != rv else rv + 1, 0]],
              'Long division gives quotient \\(%s\\) and remainder \\(%s\\) (equal to the value of the dividend at \\(x=%d\\)).' % (pd(Qt), sv(rv), a), 'Đặt tính chia được thương \\(%s\\), số dư \\(%s\\) (bằng giá trị của đa thức bị chia tại \\(x=%d\\)).' % (pd(Qt), sv(rv), a))

def b28_rect(r, lv):
    a, b = r.sample([1, 2, 3, 4, 5], 2); m = PICK(r, [1, 2, 3]); S = mul({1: F(m), 0: F(a)}, {1: F(1), 0: F(b)}); W = {1: F(1), 0: F(b)}
    k = PICK(r, ['rect', 'speed'])
    if k == 'rect':
        en = 'A rectangle has area \\(%s\\) m² and width \\(x+%d\\) m. Which polynomial gives its length (m)?' % (pd(S), b); vi = 'Một hình chữ nhật có diện tích \\(%s\\) m² và chiều rộng \\(x+%d\\) m. Đa thức nào biểu thị chiều dài (m)?' % (pd(S), b)
    else:
        en = 'A car travels \\(%s\\) km in \\(x+%d\\) hours at a constant speed. Which polynomial gives its speed (km/h)?' % (pd(S), b); vi = 'Một ô tô đi quãng đường \\(%s\\) km trong \\(x+%d\\) giờ với vận tốc không đổi. Đa thức nào biểu thị vận tốc (km/h)?' % (pd(S), b)
    g = pd({1: F(m), 0: F(a)})
    return Q4(en, vi, g, [pd(t) for t in [{1: F(m), 0: F(-a)}, {1: F(m + 1), 0: F(a)}, {1: F(m), 0: F(a + b)}]],
              '\\(%s\\) divided by \\(x+%d\\) equals \\(%s\\).' % (P_(pd(S)), b, g), '\\(%s\\) chia cho \\(x+%d\\) được \\(%s\\).' % (P_(pd(S)), b, g))

TF28 = [('\\(x^5\\) is divisible by \\(x^3\\).', '\\(x^5\\) chia hết cho \\(x^3\\).', True), ('\\(x^2\\) is divisible by \\(x^3\\).', '\\(x^2\\) chia hết cho \\(x^3\\).', False),
        ('In a division of polynomials, the remainder is 0 or has a smaller degree than the divisor.', 'Trong phép chia đa thức, số dư bằng 0 hoặc có bậc nhỏ hơn bậc của đa thức chia.', True),
        ('Dividend = divisor · quotient + remainder.', 'Đa thức bị chia = đa thức chia · thương + dư.', True),
        ('\\(6x^4\\) divided by \\(2x^2\\) equals \\(3x^2\\).', '\\(6x^4\\) chia cho \\(2x^2\\) bằng \\(3x^2\\).', True),
        ('\\(6x^4\\) divided by \\(2x^2\\) equals \\(4x^2\\).', '\\(6x^4\\) chia cho \\(2x^2\\) bằng \\(4x^2\\).', False)]

def b28_tf_calc(r, lv):
    a = nz(r, -4, 4); Qt = {1: F(1), 0: F(nz(r, -5, 5))}; A = mul({1: F(1), 0: F(-a)}, Qt); ok = r.random() < .5; S = Qt if ok else {1: F(1), 0: -Qt[0]}
    se, svv = dsx(P_(pd(A)), P_(pd({1: 1, 0: -a})))
    return dict(en='\\(%s=%s\\).' % (se, pd(S)), vi='\\(%s=%s\\).' % (svv, pd(S)), ans=ok, ee='Check: \\(%s\\cdot %s=%s\\).' % (P_(pd({1: 1, 0: -a})), P_(pd(Qt)), pd(A)), ev='Thử lại: \\(%s\\cdot %s=%s\\).' % (P_(pd({1: 1, 0: -a})), P_(pd(Qt)), pd(A)))

def b28_short(r, lv):
    q = b28_rem(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'], hint=('Enter an integer.', 'Nhập một số nguyên.'))

def b28_short2(r, lv):
    n = r.randint(1, 3); m = n + r.randint(1, 4); b = nz(r, -6, 6); q = nz(r, -9, 9); a = q * b
    se, svv = dsx(P_(mono(a, m)) if a < 0 else mono(a, m), P_(mono(b, n)))
    return dict(en='\\(%s=kx^{%d}\\). Find \\(k\\).' % (se, m - n), vi='\\(%s=kx^{%d}\\). Tìm \\(k\\).' % (svv, m - n), key=str(q), ee='\\(k=%d\\).' % q, ev='\\(k=%d\\).' % q)

L28_GROUPS = [[('mcq', b28_mm), ('mcq', b28_divisible), ('mcq', b28_mm)], [('tf', TFQ(TF28)), ('tf', b28_tf_calc)], [('short', b28_short), ('short', b28_short2)],
              [('mcq', b28_mm), ('mcq', b28_divisible), ('mcq', b28_pm)], [('mcq', b28_pm), ('mcq', b28_mm), ('mcq', b28_pm)],
              [('mcq', b28_long), ('mcq', b28_rem), ('mcq', b28_long)], [('mcq', b28_rect), ('mcq', b28_rem), ('mcq', b28_rect)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
