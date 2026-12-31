# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương VII. Phương trình bậc nhất và hàm số bậc nhất (Bài 25–29).
Tọa độ viết dấu chấm phẩy: (−1; 2). Đồ thị tĩnh: coord_g8.PLANE_Q."""
import math
from fractions import Fraction as F
from sp_g9 import tx, pick_opts, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g8c import E, V
from sp_g8e import Q, nz, L, P, Pp, C, X
from coord_g8 import PLANE_Q

def pt(x, y): return '(%s;\\ %s)' % (vn(x), vn(y))
def fy(a, b): return 'y=' + P(L(a, b)) if (a or b) else 'y=0'
def nopts(good, bads):
    return [vn(good)] + [vn(b) for b in dict.fromkeys(F(x) for x in bads) if b != F(good)][:3]

# =====================================================================================================
# BÀI 25. PHƯƠNG TRÌNH BẬC NHẤT MỘT ẨN
# =====================================================================================================
def b25_islin(r, lv):
    a, b = nz(r, 1, 7), nz(r, 1, 9); v = PICK(r, ['x', 'y', 't', 'u', 'z'])
    good = ('%s=0' % P(L(a, b))).replace('x', v)
    bads = [('%s=0' % P(X * X * a + C(b))).replace('x', v), '0%s%+d=0' % (v, b), '\\dfrac{%d}{%s}%+d=0' % (a, v, b), '%s%+d%s=0' % (P(L(a, 0)).replace('x', v), b, 'w')]
    st = r.choice([('Which equation is a linear equation in one variable \\(%s\\)?', 'Phương trình nào là phương trình bậc nhất một ẩn \\(%s\\)?'),
                   ('Among the following, which is a linear equation with the unknown \\(%s\\)?', 'Trong các phương trình sau, phương trình nào là phương trình bậc nhất với ẩn \\(%s\\)?')])
    return Q(st[0] % v, st[1] % v, good, r.sample(bads, 3), 'It has the form \\(a%s+b=0\\) with \\(a\\ne 0\\): \\(%s\\).' % (v, good), 'Có dạng \\(a%s+b=0\\) với \\(a\\ne 0\\): \\(%s\\).' % (v, good))

def _lin_sol(r):
    while True:
        a, x0 = nz(r, 1, 9), nz(r, 1, 9)
        b = -a * x0
        if b: return a, b, x0

def b25_solve(r, lv):
    a, b, x0 = _lin_sol(r)
    return Q('Solve \\(%s=0\\).' % P(L(a, b)), 'Giải phương trình \\(%s=0\\).' % P(L(a, b)), 'x=%d' % x0,
             ['x=%s' % vn(F(b, a)), 'x=%s' % vn(F(-a, b)) if F(-a, b) != x0 else 'x=%d' % (x0 + 1), 'x=%d' % (b * -1 if -b != x0 else b + 1)][:3],
             '\\(%dx=%d\\Rightarrow x=%d\\).' % (a, -b, x0), '\\(%dx=%d\\Rightarrow x=%d\\).' % (a, -b, x0))

def _eq(r):
    """a x + b = c x + d có nghiệm nguyên x0."""
    while True:
        a, c, x0 = nz(r, 1, 7), nz(r, 1, 7), nz(r, 1, 6)
        if a == c: continue
        b = nz(r, 1, 9); d = a * x0 + b - c * x0
        if d: return a, b, c, d, x0

def b25_check(r, lv):
    a, b, c, d, x0 = _eq(r); e = '%s=%s' % (P(L(a, b)), P(L(c, d)))
    return Q('Which number is a solution of \\(%s\\)?' % e, 'Số nào là nghiệm của phương trình \\(%s\\)?' % e,
             str(x0), [str(v) for v in r.sample([v for v in range(-8, 9) if v != x0], 3)],
             'At \\(x=%d\\) both sides equal \\(%d\\).' % (x0, a * x0 + b), 'Tại \\(x=%d\\) hai vế cùng bằng \\(%d\\).' % (x0, a * x0 + b))

def b25_move(r, lv):
    a, b, c = nz(r, 2, 7), nz(r, 1, 9), nz(r, 1, 12)
    e = '%s=%d' % (P(L(a, b)), c)
    good = '%dx=%d' % (a, c - b); bads = ['%dx=%d' % (a, c + b), 'x=%d' % (c - b), '%dx=%d' % (a, b - c)]
    if len(set(bads + [good])) < 4: raise AssertionError
    return Q('Moving a term to the other side (transposing) in \\(%s\\) gives' % e, 'Chuyển vế phương trình \\(%s\\) ta được' % e, good, bads,
             'Move \\(%+d\\) to the right side and change its sign.' % b, 'Chuyển \\(%+d\\) sang vế phải và đổi dấu.' % b)

def b25_brackets(r, lv):
    while True:
        a, p, x0 = r.randint(2, 5), nz(r, 1, 6), nz(r, 1, 6); q = nz(r, 1, 8); c = r.choice([k for k in range(1, 5) if k != a])
        d = a * (x0 - p) + q - c * x0
        if d: break
    e = '%d(%s)%+d=%s' % (a, P(L(1, -p)), q, P(L(c, d)))
    return Q('Solve \\(%s\\).' % e, 'Giải phương trình \\(%s\\).' % e, 'x=%d' % x0, ['x=%d' % v for v in r.sample([v for v in range(-9, 10) if v != x0], 3)],
             '\\(%s=%s\\Rightarrow %dx=%d\\Rightarrow x=%d\\).' % (P(L(a, -a * p + q)), P(L(c, d)), a - c, d + a * p - q, x0),
             '\\(%s=%s\\Rightarrow %dx=%d\\Rightarrow x=%d\\).' % (P(L(a, -a * p + q)), P(L(c, d)), a - c, d + a * p - q, x0))

def b25_denoms(r, lv):
    while True:
        m, n = r.sample([2, 3, 4, 5, 6], 2); x0 = nz(r, 1, 9); p, q = nz(r, 1, 6), nz(r, 1, 6)
        cv = F(x0 + p, m) - F(x0 - q, n)
        if cv.denominator == 1 and cv: break
    e = '\\dfrac{%s}{%d}-\\dfrac{%s}{%d}=%d' % (P(L(1, p)), m, P(L(1, -q)), n, cv)
    l = m * n // math.gcd(m, n)
    return Q('Solve \\(%s\\).' % e, 'Giải phương trình \\(%s\\).' % e, 'x=%d' % x0, ['x=%d' % v for v in r.sample([v for v in range(-9, 10) if v != x0], 3)],
             'Multiply both sides by \\(%d\\), then solve the resulting linear equation: \\(x=%d\\).' % (l, x0), 'Nhân hai vế với \\(%d\\) rồi giải phương trình bậc nhất nhận được: \\(x=%d\\).' % (l, x0))

def b25_param(r, lv):
    while True:
        p, q, s_ = r.randint(2, 4), nz(r, 1, 5), nz(r, 1, 6); m0 = nz(r, 1, 6)
        rr = m0 + s_ - (p * m0 + q)
        if rr: break
    e = '(%s)x%+d=%s' % (P(Poly_m(p, q)), rr, P(Poly_m(1, s_)))
    return Q('Find \\(m\\) so that \\(x=1\\) is a solution of \\(%s\\).' % e, 'Tìm \\(m\\) để \\(x=1\\) là nghiệm của phương trình \\(%s\\).' % e,
             'm=%d' % m0, ['m=%d' % v for v in r.sample([v for v in range(-8, 9) if v != m0], 3)],
             'Substitute \\(x=1\\): \\(%dm%+d%+d=m%+d\\Rightarrow m=%d\\).' % (p, q, rr, s_, m0), 'Thay \\(x=1\\): \\(%dm%+d%+d=m%+d\\Rightarrow m=%d\\).' % (p, q, rr, s_, m0))

def Poly_m(a, b): return _MP(a, b)

class _MP:
    def __init__(s, a, b): s.a, s.b = a, b
    def tex(s): return ('m' if s.a == 1 else '%dm' % s.a) + ('%+d' % s.b if s.b else '')
def P(p): return p.tex()

def b25_consec(r, lv):
    n = r.randint(-5, 40); S = 3 * n + 3
    return Q('The sum of three consecutive integers is %d. What is the smallest of them?' % S, 'Tổng của ba số nguyên liên tiếp bằng %d. Số nhỏ nhất là bao nhiêu?' % S,
             str(n), [str(v) for v in (n + 1, n - 1, S // 3 + 1 if S // 3 + 1 not in (n, n + 1, n - 1) else n + 2)],
             '\\(x+(x+1)+(x+2)=%d\\Rightarrow 3x+3=%d\\Rightarrow x=%d\\).' % (S, S, n), '\\(x+(x+1)+(x+2)=%d\\Rightarrow 3x+3=%d\\Rightarrow x=%d\\).' % (S, S, n))

def b25_ticket(r, lv):
    p = PICK(r, [60, 75, 80, 90, 100, 120, 150]); dsc = PICK(r, [10, 15, 20, 25]); n = r.randint(2, 6); T = n * (p - dsc)
    return Q(E('A family buys %(n)s cinema tickets. With a coupon, each ticket is %(d)s thousand dong cheaper, and they pay %(T)s thousand dong in total. What is the original price of one ticket?', n=n, d=dsc, T=T),
             V('Một gia đình mua %(n)s vé xem phim. Nhờ phiếu giảm giá, mỗi vé rẻ hơn %(d)s nghìn đồng và họ trả tổng cộng %(T)s nghìn đồng. Giá gốc một vé là bao nhiêu?', n=n, d=dsc, T=T),
             str(p), [str(v) for v in dict.fromkeys([p - dsc, T // n + 2 * dsc, p + dsc, T // n - dsc]) if v != p and v > 0][:3],
             '\\(%d(x-%d)=%d\\Rightarrow x=%d\\) (thousand dong).' % (n, dsc, T, p), '\\(%d(x-%d)=%d\\Rightarrow x=%d\\) (nghìn đồng).' % (n, dsc, T, p))

def b25_tf_sol(r, lv):
    a, b, c, d, x0 = _eq(r); ok = r.random() < .5; v = x0 if ok else PICK(r, [x0 + 1, x0 - 1, -x0 if x0 else 2])
    e = '%s=%s' % (P(L(a, b)), P(L(c, d)))
    return dict(en='\\(x=%d\\) is a solution of \\(%s\\).' % (v, e), vi='\\(x=%d\\) là nghiệm của phương trình \\(%s\\).' % (v, e), ans=v == x0,
                ee='The solution is \\(x=%d\\).' % x0, ev='Nghiệm của phương trình là \\(x=%d\\).' % x0)

TF25 = [('\\(0x+3=0\\) is a linear equation in one variable.', '\\(0x+3=0\\) là phương trình bậc nhất một ẩn.', False),
        ('Every linear equation \\(ax+b=0\\) (\\(a\\ne 0\\)) has exactly one solution \\(x=-\\dfrac{b}{a}\\).', 'Phương trình bậc nhất \\(ax+b=0\\) (\\(a\\ne 0\\)) luôn có đúng một nghiệm \\(x=-\\dfrac{b}{a}\\).', True),
        ('When a term is moved to the other side of an equation, its sign must be changed.', 'Khi chuyển một hạng tử sang vế kia, ta phải đổi dấu hạng tử đó.', True),
        ('Multiplying both sides of an equation by 0 gives an equivalent equation.', 'Nhân cả hai vế của phương trình với 0 ta được phương trình tương đương.', False),
        ('\\(x^2-1=0\\) is a linear equation in one variable.', '\\(x^2-1=0\\) là phương trình bậc nhất một ẩn.', False)]

def b25_tf_rule(r, lv):
    e, v, a = PICK(r, TF25)
    return dict(en=e, vi=v, ans=a, ee='Linear: \\(ax+b=0\\), \\(a\\ne 0\\); transpose with a sign change; multiply both sides by a nonzero number.',
                ev='Bậc nhất: \\(ax+b=0\\), \\(a\\ne 0\\); chuyển vế đổi dấu; nhân hai vế với cùng một số khác 0.')

def b25_short(r, lv):
    a, b, x0 = _lin_sol(r); c = nz(r, 1, 9)
    return dict(en='Solve \\(%s=%d\\).' % (P(L(a, b + c)), c), vi='Giải phương trình \\(%s=%d\\).' % (P(L(a, b + c)), c), key=str(x0),
                ee='\\(%dx=%d\\Rightarrow x=%d\\).' % (a, -b, x0), ev='\\(%dx=%d\\Rightarrow x=%d\\).' % (a, -b, x0))

def b25_short_br(r, lv):
    q = b25_brackets(r, lv)
    return dict(en=q['en'], vi=q['vi'], key=q['opts'][0][2:], ee=q['ee'], ev=q['ev'])

L25_GROUPS = [[('mcq', b25_islin), ('mcq', b25_solve), ('mcq', b25_check)], [('tf', b25_tf_sol), ('tf', b25_tf_rule)], [('short', b25_short), ('short', b25_short_br)],
              [('mcq', b25_islin), ('mcq', b25_solve), ('mcq', b25_islin)], [('mcq', b25_check), ('mcq', b25_move), ('mcq', b25_check)],
              [('mcq', b25_brackets), ('mcq', b25_denoms), ('mcq', b25_param)], [('mcq', b25_consec), ('mcq', b25_ticket), ('mcq', b25_consec)]]

# =====================================================================================================
# BÀI 26. GIẢI BÀI TOÁN BẰNG CÁCH LẬP PHƯƠNG TRÌNH
# =====================================================================================================
STEP = [('Choose the unknown and state its condition', 'Chọn ẩn số và đặt điều kiện thích hợp cho ẩn'),
        ('Solve the equation', 'Giải phương trình'), ('Check the answer and conclude', 'Kiểm tra nghiệm và kết luận'), ('Draw a chart of the data', 'Vẽ biểu đồ số liệu')]

TOPIC26 = [('the ages of a mother and her daughter', 'tuổi của hai mẹ con'), ('a car and a truck on the same road', 'một ô tô và một xe tải trên cùng quãng đường'),
           ('the length and width of a garden', 'chiều dài, chiều rộng của một mảnh vườn'), ('the number of shirts made by a sewing team', 'số áo một tổ may làm được')]

def b26_steps(r, lv):
    te, tv = PICK(r, TOPIC26); k = r.choice(['first', 'last', 'next'])
    pre_e = 'Nam solves a word problem about %s by setting up an equation. ' % te; pre_v = 'Nam giải bài toán về %s bằng cách lập phương trình. ' % tv
    if k == 'first':
        return Q(pre_e + 'What should he do first?', pre_v + 'Bước đầu tiên bạn cần làm là gì?', tx(*STEP[0]), [tx(*STEP[i]) for i in (1, 2, 3)],
                 'Step 1: choose the unknown, state its condition and represent the other quantities.', 'Bước 1: chọn ẩn, đặt điều kiện và biểu diễn các đại lượng khác theo ẩn.')
    if k == 'next':
        return Q(pre_e + 'He has just set up the equation. What is the next step?', pre_v + 'Bạn vừa lập xong phương trình. Bước tiếp theo là gì?', tx(*STEP[1]), [tx(*STEP[i]) for i in (0, 2, 3)],
                 'After setting up the equation, solve it.', 'Lập xong phương trình thì giải phương trình.')
    return Q(pre_e + 'What is the last step?', pre_v + 'Bước cuối cùng là gì?', tx(*STEP[2]), [tx(*STEP[i]) for i in (0, 1, 3)],
             'Last step: check whether the solution satisfies the condition, then answer.', 'Bước cuối: kiểm tra nghiệm có thỏa mãn điều kiện rồi kết luận.')

def b26_repr(r, lv):
    k = r.choice(['age', 'speed', 'money'])
    if k == 'age':
        m, y = r.randint(2, 4), r.randint(3, 10)
        return Q('Lan is \\(x\\) years old and her mother is %d times as old. Their total age in %d years will be' % (m, y), 'Lan \\(x\\) tuổi, tuổi mẹ gấp %d lần tuổi Lan. Tổng số tuổi hai mẹ con sau %d năm nữa là' % (m, y),
                 P(L(m + 1, 2 * y)), [P(L(m + 1, y)), P(L(m, 2 * y)), P(L(m + 1, 0))], '\\((x+%d)+(%dx+%d)=%s\\).' % (y, m, y, P(L(m + 1, 2 * y))), '\\((x+%d)+(%dx+%d)=%s\\).' % (y, m, y, P(L(m + 1, 2 * y))))
    if k == 'speed':
        t, d = r.randint(2, 5), r.randint(5, 15)
        return Q('A car travels at \\(x\\) km/h. A truck is %d km/h slower. The distance the truck covers in %d hours is' % (d, t), 'Một ô tô đi với vận tốc \\(x\\) km/h, xe tải chậm hơn %d km/h. Quãng đường xe tải đi được trong %d giờ là' % (d, t),
                 '%d(x-%d)' % (t, d), ['%dx-%d' % (t, d), '%d(x+%d)' % (t, d), '\\dfrac{x-%d}{%d}' % (d, t)], 'distance = speed × time \\(=%d(x-%d)\\).' % (t, d), 'quãng đường = vận tốc · thời gian \\(=%d(x-%d)\\).' % (t, d))
    p, n = r.choice([5, 6, 8, 10, 12]), r.randint(3, 9)
    return Q('A notebook costs \\(x\\) thousand dong and a pen is %d thousand dong cheaper. The cost of %d notebooks and %d pens is' % (p, n, n), 'Một quyển vở giá \\(x\\) nghìn đồng, một cái bút rẻ hơn %d nghìn đồng. Giá %d quyển vở và %d cái bút là' % (p, n, n),
             P(L(2 * n, -n * p)), [P(L(2 * n, n * p)), P(L(n, -p)), P(L(2 * n, -p))], '\\(%dx+%d(x-%d)=%s\\).' % (n, n, p, P(L(2 * n, -n * p))), '\\(%dx+%d(x-%d)=%s\\).' % (n, n, p, P(L(2 * n, -n * p))))

def b26_setup(r, lv):
    d = r.randint(2, 10); w = r.randint(5, 20); Pm = 2 * (2 * w + d)
    return Q('A rectangle has perimeter %d cm and its length is %d cm more than its width. If the width is \\(x\\) cm, which equation is correct?' % (Pm, d),
             'Hình chữ nhật có chu vi %d cm, chiều dài hơn chiều rộng %d cm. Gọi chiều rộng là \\(x\\) cm. Phương trình nào đúng?' % (Pm, d),
             '2(x+x+%d)=%d' % (d, Pm), ['x+x+%d=%d' % (d, Pm), '2(x+%d)=%d' % (d, Pm), 'x(x+%d)=%d' % (d, Pm)],
             'Perimeter \\(=2(\\text{length}+\\text{width})\\).', 'Chu vi \\(=2(\\text{dài}+\\text{rộng})\\).')

def b26_rect(r, lv):
    d = r.randint(2, 10); w = r.randint(5, 20); Pm = 2 * (2 * w + d); k = r.choice(['w', 'l', 'S'])
    good = {'w': w, 'l': w + d, 'S': w * (w + d)}[k]
    qe = {'w': 'its width', 'l': 'its length', 'S': 'its area (cm²)'}[k]; qv = {'w': 'chiều rộng', 'l': 'chiều dài', 'S': 'diện tích (cm²)'}[k]
    return Q('A rectangle has perimeter %d cm and its length is %d cm more than its width. Find %s.' % (Pm, d, qe), 'Hình chữ nhật có chu vi %d cm, chiều dài hơn chiều rộng %d cm. Tính %s của hình chữ nhật.' % (Pm, d, qv),
             str(good), [str(v) for v in dict.fromkeys([w, w + d, w * (w + d), Pm // 2, w + 2 * d]) if v != good][:3],
             '\\(2(x+x+%d)=%d\\Rightarrow x=%d\\); width %d cm, length %d cm.' % (d, Pm, w, w, w + d), '\\(2(x+x+%d)=%d\\Rightarrow x=%d\\); chiều rộng %d cm, chiều dài %d cm.' % (d, Pm, w, w, w + d))

def b26_motion(r, lv):
    while True:
        v1, v2 = r.choice([30, 35, 40, 45]), r.choice([50, 55, 60, 65, 70, 75, 80]); t0 = r.choice([1, 2, 3])
        t = F(v1 * t0, v2 - v1)
        if t.denominator == 1 and t <= 5: break
    tw = PICK(r, ['Hue', 'Vinh', 'Quy Nhon', 'Nha Trang', 'Can Tho']); twv = {'Hue': 'Huế', 'Vinh': 'Vinh', 'Quy Nhon': 'Quy Nhơn', 'Nha Trang': 'Nha Trang', 'Can Tho': 'Cần Thơ'}[tw]
    return Q('A truck leaves %s at %d km/h. %d h later a coach leaves %s on the same road at %d km/h. How many hours after leaving does the coach catch up with the truck?' % (tw, v1, t0, tw, v2),
             'Một xe tải đi từ %s với vận tốc %d km/h. Sau %d giờ, một xe khách đi từ %s cùng đường với vận tốc %d km/h. Sau bao lâu kể từ lúc xe khách xuất phát thì xe khách đuổi kịp xe tải?' % (twv, v1, t0, twv, v2),
             '%d\\text{ h}' % t, ['%s\\text{ h}' % vn(v) for v in dict.fromkeys([t + t0, F(v1 * t0, v2), t + 1]) if v != t][:3],
             '\\(%dx=%d(x+%d)\\Rightarrow x=%d\\).' % (v2, v1, t0, t), '\\(%dx=%d(x+%d)\\Rightarrow x=%d\\).' % (v2, v1, t0, t))

def b26_shirts(r, lv):
    while True:
        p = r.choice([20, 25, 30, 40, 50]); q = p + r.choice([5, 10, 15, 20]); e = r.choice([10, 20, 30, 40])
        x = F(p * (q + e), q - p)
        if x.denominator == 1 and x % p == 0 and (x + e) % q == 0: break
    x = int(x)
    return Q('A sewing team planned to make %d shirts a day. In fact it made %d shirts a day, finished one day early and made %d shirts more than planned. How many shirts did it plan to make?' % (p, q, e),
             'Một tổ may dự định mỗi ngày may %d áo. Thực tế mỗi ngày tổ may được %d áo nên hoàn thành sớm hơn 1 ngày và may thêm được %d áo. Theo kế hoạch tổ phải may bao nhiêu áo?' % (p, q, e),
             str(x), [str(v) for v in dict.fromkeys([x + e, x - p, x + q, x // 2]) if v != x][:3],
             '\\(\\dfrac{x}{%d}-\\dfrac{x+%d}{%d}=1\\Rightarrow x=%d\\).' % (p, e, q, x), '\\(\\dfrac{x}{%d}-\\dfrac{x+%d}{%d}=1\\Rightarrow x=%d\\).' % (p, e, q, x))

def b26_mix(r, lv):
    while True:
        a, b = r.choice([50, 60, 70, 80]), r.choice([10, 20, 30]); c = r.choice(range(b + 10, a - 5, 5)); m = r.choice([200, 300, 400, 500])
        x = F(m * (c - b), a - b)
        if x.denominator == 1 and 0 < x < m: break
    return Q('How many grams of a %d%% salt solution must be mixed with a %d%% salt solution to get %d g of a %d%% solution?' % (a, b, m, c),
             'Cần trộn bao nhiêu gam dung dịch muối %d%% với dung dịch muối %d%% để được %d g dung dịch muối %d%%?' % (a, b, m, c),
             '%d\\text{ g}' % x, ['%s\\text{ g}' % vn(v) for v in dict.fromkeys([m - x, F(m, 2), x + 50]) if v != x][:3],
             '\\(%s x+%s(%d-x)=%s\\cdot %d\\Rightarrow x=%d\\).' % (vn(F(a, 100)), vn(F(b, 100)), m, vn(F(c, 100)), m, x),
             '\\(%s x+%s(%d-x)=%s\\cdot %d\\Rightarrow x=%d\\).' % (vn(F(a, 100)), vn(F(b, 100)), m, vn(F(c, 100)), m, x))

def b26_tf(r, lv):
    d = r.randint(2, 10); w = r.randint(5, 20); Pm = 2 * (2 * w + d); ok = r.random() < .5; c = w if ok else w + d
    return dict(en='A rectangle has perimeter %d cm and its length is %d cm more than its width. Its width is %d cm.' % (Pm, d, c),
                vi='Hình chữ nhật có chu vi %d cm, chiều dài hơn chiều rộng %d cm. Chiều rộng là %d cm.' % (Pm, d, c), ans=c == w,
                ee='\\(2(2x+%d)=%d\\Rightarrow x=%d\\).' % (d, Pm, w), ev='\\(2(2x+%d)=%d\\Rightarrow x=%d\\).' % (d, Pm, w))

TF26 = [('When the unknown is a number of people, it must be a natural number.', 'Khi ẩn là số người thì ẩn phải là số tự nhiên.', True),
        ('After solving the equation, we must check whether the solution satisfies the condition of the unknown.', 'Sau khi giải phương trình, cần kiểm tra nghiệm có thỏa mãn điều kiện của ẩn hay không.', True),
        ('If the unknown is a length, a negative solution is still accepted.', 'Nếu ẩn là độ dài thì nghiệm âm vẫn được chấp nhận.', False),
        ('In a motion problem, distance = speed × time.', 'Trong bài toán chuyển động, quãng đường = vận tốc · thời gian.', True)]

def b26_tf_rule(r, lv):
    e, v, a = PICK(r, TF26)
    return dict(en=e, vi=v, ans=a, ee='Choose the unknown with a suitable condition and check the answer against it.', ev='Chọn ẩn với điều kiện thích hợp và đối chiếu nghiệm với điều kiện.')

def b26_short(r, lv):
    n = r.randint(1, 50); S = 3 * n + 3
    return dict(en='The sum of three consecutive natural numbers is %d. Find the largest number.' % S, vi='Tổng ba số tự nhiên liên tiếp bằng %d. Tìm số lớn nhất.' % S, key=str(n + 2),
                ee='\\(3x+3=%d\\Rightarrow x=%d\\); the largest is %d.' % (S, n, n + 2), ev='\\(3x+3=%d\\Rightarrow x=%d\\); số lớn nhất là %d.' % (S, n, n + 2))

def b26_short_rect(r, lv):
    q = b26_rect(r, lv)
    return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L26_GROUPS = [[('mcq', b26_steps), ('mcq', b26_repr), ('mcq', b26_setup)], [('tf', b26_tf), ('tf', b26_tf_rule)], [('short', b26_short), ('short', b26_short_rect)],
              [('mcq', b26_steps), ('mcq', b26_repr), ('mcq', b26_repr)], [('mcq', b26_setup), ('mcq', b26_repr), ('mcq', b26_setup)],
              [('mcq', b26_rect), ('mcq', b26_motion), ('mcq', b26_rect)], [('mcq', b26_shirts), ('mcq', b26_mix), ('mcq', b26_motion)]]

# =====================================================================================================
# BÀI 27. KHÁI NIỆM HÀM SỐ VÀ ĐỒ THỊ
# =====================================================================================================
QUAD = {1: ('quadrant I', 'góc phần tư thứ I'), 2: ('quadrant II', 'góc phần tư thứ II'), 3: ('quadrant III', 'góc phần tư thứ III'), 4: ('quadrant IV', 'góc phần tư thứ IV'),
        'x': ('the \\(x\\)-axis', 'trục hoành'), 'y': ('the \\(y\\)-axis', 'trục tung')}

def _where(x, y):
    if y == 0: return 'x'
    if x == 0: return 'y'
    return 1 if x > 0 and y > 0 else 2 if x < 0 < y else 3 if x < 0 and y < 0 else 4

def b27_quad(r, lv):
    x, y = r.choice([v for v in range(-6, 7) if v]), r.choice([v for v in range(-6, 7) if v])
    if r.random() < .2: x = 0 if r.random() < .5 else x; y = 0 if x and r.random() < .5 else y
    if x == 0 and y == 0: raise AssertionError
    w = _where(x, y); o = [w] + r.sample([k for k in QUAD if k != w], 3)
    return Q('Where does the point \\(M%s\\) lie?' % pt(x, y), 'Điểm \\(M%s\\) nằm ở đâu?' % pt(x, y), tx(*QUAD[o[0]]), [tx(*QUAD[k]) for k in o[1:]],
             'Signs of the coordinates: \\(x %s 0\\), \\(y %s 0\\).' % ('>' if x > 0 else '<' if x < 0 else '=', '>' if y > 0 else '<' if y < 0 else '='),
             'Dấu của tọa độ: \\(x %s 0\\), \\(y %s 0\\).' % ('>' if x > 0 else '<' if x < 0 else '=', '>' if y > 0 else '<' if y < 0 else '='))

def b27_value(r, lv):
    k = r.choice(['lin', 'sq', 'frac'])
    x = nz(r, 1, 5)
    if k == 'lin':
        a, b = nz(r, 1, 5), nz(r); f = P(L(a, b)); v = a * x + b
    elif k == 'sq':
        a, b = nz(r, 1, 3), nz(r, 0, 5); f = ('%dx^2' % a if a not in (1, -1) else ('x^2' if a == 1 else '-x^2')) + ('%+d' % b if b else ''); v = a * x * x + b
    else:
        a = PICK(r, [6, 12, 24, 30, 60]); x = PICK(r, [d for d in (-6, -4, -3, -2, 2, 3, 4, 6) if a % d == 0]); f = '\\dfrac{%d}{x}' % a; v = a // x
    return Q('Given \\(y=f(x)=%s\\). Find \\(f(%d)\\).' % (f, x), 'Cho hàm số \\(y=f(x)=%s\\). Tính \\(f(%d)\\).' % (f, x), str(v),
             [str(t) for t in dict.fromkeys([-v, v + 1, v - 2, v * 2 if v else 3]) if t != v][:3], 'Substitute \\(x=%d\\): \\(f(%d)=%d\\).' % (x, x, v), 'Thay \\(x=%d\\): \\(f(%d)=%d\\).' % (x, x, v))

def _tab(xs, ys):
    return '\\begin{array}{|c|%s}\\hline x&%s\\\\\\hline y&%s\\\\\\hline\\end{array}' % ('c|' * len(xs), '&'.join(map(str, xs)), '&'.join(map(str, ys)))

def b27_func(r, lv):
    xs = sorted(r.sample(range(-3, 5), 4)); good = [r.randint(-5, 9) for _ in xs]
    bad1x = [xs[0], xs[0], xs[2], xs[3]]; bad1y = [r.randint(-5, 9), r.randint(10, 15), r.randint(-5, 9), r.randint(-5, 9)]
    bad2x = [xs[0], xs[1], xs[1], xs[3]]; bad2y = [r.randint(-5, 9), 1, 2, r.randint(-5, 9)]
    bad3x = [xs[0], xs[1], xs[2], xs[2]]; bad3y = [r.randint(-5, 9), r.randint(-5, 9), 0, 4]
    g = r.randint(1, 9)
    return Q('Four groups recorded pairs of values of \\(x\\) and \\(y\\) (activity %d). Which table defines \\(y\\) as a function of \\(x\\)?' % g, 'Bốn nhóm ghi lại các cặp giá trị của \\(x\\) và \\(y\\) (hoạt động %d). Bảng nào cho ta \\(y\\) là hàm số của \\(x\\)?' % g, _tab(xs, good), [_tab(bad1x, bad1y), _tab(bad2x, bad2y), _tab(bad3x, bad3y)],
             'Each value of \\(x\\) must give exactly one value of \\(y\\); in the other tables one \\(x\\) has two values of \\(y\\).', 'Mỗi giá trị của \\(x\\) phải cho đúng một giá trị của \\(y\\); ở các bảng kia có một giá trị \\(x\\) ứng với hai giá trị \\(y\\).')

def b27_read(r, lv):
    x, y = r.choice([v for v in range(-4, 5) if v]), r.choice([v for v in range(-4, 5) if v]); nm = PICK(r, ['A', 'B', 'M', 'N', 'P'])
    fig = PLANE_Q(dict(xr=(-5, 5), yr=(-5, 5), pts=[(x, y, nm)]))
    st = r.choice([('What are the coordinates of the point \\(%s\\) in the figure?', 'Tọa độ của điểm \\(%s\\) trong hình là'), ('Point \\(%s\\) is plotted on the grid. Which pair gives its coordinates?', 'Điểm \\(%s\\) được biểu diễn trên lưới ô vuông. Tọa độ của điểm đó là'), ('Read the coordinates of \\(%s\\) from the coordinate plane.', 'Đọc tọa độ của điểm \\(%s\\) trên mặt phẳng tọa độ.')])
    return Q(st[0] % nm, st[1] % nm, nm + pt(x, y),
             [nm + pt(*c) for c in dict.fromkeys([(y, x), (-x, y), (x, -y), (-x, -y)]) if c != (x, y)][:3],
             'Go %d along the \\(x\\)-axis and %d along the \\(y\\)-axis: \\(%s%s\\).' % (x, y, nm, pt(x, y)), 'Hoành độ %d, tung độ %d: \\(%s%s\\).' % (x, y, nm, pt(x, y)), fig)

def b27_ongraph(r, lv):
    a, b = nz(r, 1, 4), nz(r, 0, 5); x0 = nz(r, 1, 4)
    good = pt(x0, a * x0 + b); bads = [pt(x0, a * x0 + b + 1), pt(a * x0 + b, x0) if a * x0 + b != x0 else pt(x0, -a * x0 - b), pt(-x0, a * x0 + b)]
    return Q('Which point lies on the graph of \\(%s\\)?' % fy(a, b), 'Điểm nào thuộc đồ thị hàm số \\(%s\\)?' % fy(a, b), good, bads,
             'At \\(x=%d\\): \\(y=%d\\), so \\(%s\\) is on the graph.' % (x0, a * x0 + b, good), 'Tại \\(x=%d\\): \\(y=%d\\) nên điểm \\(%s\\) thuộc đồ thị.' % (x0, a * x0 + b, good))

def b27_taxi(r, lv):
    o, c = PICK(r, [10, 12, 15]), PICK(r, [14, 15, 16, 18]); x = r.randint(3, 20); v = o + c * (x - 1)
    return Q(E('A taxi charges %(o)s thousand dong for the first kilometer and %(c)s thousand dong for each further kilometer. The fare for \\(x\\) km (\\(x\\ge 1\\)) is \\(y=%(o)s+%(c)s(x-1)\\). How much is a %(x)s km trip?', o=o, c=c, x=x),
             V('Một hãng taxi tính %(o)s nghìn đồng cho kilômét đầu tiên và %(c)s nghìn đồng cho mỗi kilômét tiếp theo. Giá cước khi đi \\(x\\) km (\\(x\\ge 1\\)) là \\(y=%(o)s+%(c)s(x-1)\\). Đi %(x)s km hết bao nhiêu tiền?', o=o, c=c, x=x),
             str(v), [str(t) for t in dict.fromkeys([o + c * x, c * x, o * x, v + c]) if t != v][:3],
             E('\\(y=%(o)s+%(c)s\\cdot %(x1)s=%(v)s\\) (thousand dong).', o=o, c=c, x1=x - 1, v=v), V('\\(y=%(o)s+%(c)s\\cdot %(x1)s=%(v)s\\) (nghìn đồng).', o=o, c=c, x1=x - 1, v=v))

def b27_temp(r, lv):
    hs = [6, 9, 12, 15, 18]; ts = [r.randint(20, 27)]
    for _ in range(4): ts.append(ts[-1] + r.randint(-2, 4))
    i = r.randrange(5)
    tab = '\\begin{array}{|c|c|c|c|c|c|}\\hline \\text{%s}&' + '&'.join(map(str, hs)) + '\\\\\\hline T\\,(^\\circ C)&' + '&'.join(map(str, ts)) + '\\\\\\hline\\end{array}'
    return Q('The temperature \\(T\\) is a function of the time \\(t\\) (hour): \\(%s\\). Find \\(T\\) at %d h.' % (tab % 't\\,(h)', hs[i]),
             'Nhiệt độ \\(T\\) là hàm số của thời điểm \\(t\\) (giờ): \\(%s\\). Tìm \\(T\\) lúc %d giờ.' % (tab % 't\\,(giờ)', hs[i]),
             '%d^\\circ C' % ts[i], ['%d^\\circ C' % v for v in dict.fromkeys(ts[:i] + ts[i + 1:] + [hs[i], ts[i] + 1]) if v != ts[i]][:3],
             'Read the column \\(t=%d\\): \\(T=%d^\\circ C\\).' % (hs[i], ts[i]), 'Đọc cột \\(t=%d\\): \\(T=%d^\\circ C\\).' % (hs[i], ts[i]))

def b27_tf(r, lv):
    x, y = r.choice([v for v in range(-6, 7) if v]), r.choice([v for v in range(-6, 7) if v]); w = _where(x, y); ok = r.random() < .5
    c = w if ok else PICK(r, [k for k in (1, 2, 3, 4) if k != w])
    return dict(en='The point \\(%s\\) lies in %s.' % (pt(x, y), QUAD[c][0]), vi='Điểm \\(%s\\) nằm ở %s.' % (pt(x, y), QUAD[c][1]), ans=c == w,
                ee='It lies in %s.' % QUAD[w][0], ev='Điểm nằm ở %s.' % QUAD[w][1])

def b27_tf_val(r, lv):
    a, b = nz(r, 1, 5), nz(r); x = nz(r, 1, 5); v = a * x + b; ok = r.random() < .5; c = v if ok else v + PICK(r, [1, -1, 2])
    return dict(en='For \\(f(x)=%s\\), \\(f(%d)=%d\\).' % (P(L(a, b)), x, c), vi='Với \\(f(x)=%s\\) thì \\(f(%d)=%d\\).' % (P(L(a, b)), x, c), ans=c == v,
                ee='\\(f(%d)=%d\\).' % (x, v), ev='\\(f(%d)=%d\\).' % (x, v))

def b27_short(r, lv):
    a, b = nz(r, 1, 6), nz(r); x = nz(r, 1, 6)
    return dict(en='Given \\(f(x)=%s\\). Find \\(f(%d)\\).' % (P(L(a, b)), x), vi='Cho \\(f(x)=%s\\). Tính \\(f(%d)\\).' % (P(L(a, b)), x), key=str(a * x + b),
                ee='\\(f(%d)=%d\\).' % (x, a * x + b), ev='\\(f(%d)=%d\\).' % (x, a * x + b))

def b27_short_taxi(r, lv):
    q = b27_taxi(r, lv)
    return dict(en=q['en'] + ' (Answer in thousand dong.)', vi=q['vi'] + ' (Trả lời theo nghìn đồng.)', key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L27_GROUPS = [[('mcq', b27_quad), ('mcq', b27_value), ('mcq', b27_read)], [('tf', b27_tf), ('tf', b27_tf_val)], [('short', b27_short), ('short', b27_short_taxi)],
              [('mcq', b27_quad), ('mcq', b27_func), ('mcq', b27_quad)], [('mcq', b27_value), ('mcq', b27_read), ('mcq', b27_value)],
              [('mcq', b27_ongraph), ('mcq', b27_read), ('mcq', b27_ongraph)], [('mcq', b27_taxi), ('mcq', b27_temp), ('mcq', b27_taxi)]]

# =====================================================================================================
# BÀI 28. HÀM SỐ BẬC NHẤT VÀ ĐỒ THỊ
# =====================================================================================================
def b28_islin(r, lv):
    a, b = nz(r, 1, 6), nz(r, 1, 9); dv, iv = PICK(r, [('y', 'x'), ('y', 't'), ('s', 't'), ('V', 'x'), ('T', 'h')])
    sub = lambda t: t.replace('x', iv).replace('y=', dv + '=')
    good = sub(fy(a, b)); bads = [sub('y=x^2%+d' % b), sub('y=\\dfrac{%d}{x}%+d' % (a, b)), sub('y=0x%+d' % b), sub('y=%d' % b)]
    st = r.choice([('Which function of \\(%s\\) is a linear function?', 'Hàm số nào của biến \\(%s\\) là hàm số bậc nhất?'), ('Which formula gives \\(%s\\) as a linear function of \\(%s\\)?', 'Công thức nào cho \\(%s\\) là hàm số bậc nhất của \\(%s\\)?'), ('The quantity \\(%s\\) depends on \\(%s\\). In which case is it a linear function?', 'Đại lượng \\(%s\\) phụ thuộc vào \\(%s\\). Trường hợp nào là hàm số bậc nhất?')])
    en = st[0] % iv if st[0].count('%s') == 1 else st[0] % (dv, iv); vi = st[1] % iv if st[1].count('%s') == 1 else st[1] % (dv, iv)
    return Q(en, vi, good, r.sample(bads, 3), 'A linear function has the form \\(%s=a%s+b\\) with \\(a\\ne 0\\).' % (dv, iv), 'Hàm số bậc nhất có dạng \\(%s=a%s+b\\) với \\(a\\ne 0\\).' % (dv, iv))

def b28_ab(r, lv):
    a, b = nz(r, 1, 7), nz(r, 1, 9); form = r.choice(['std', 'rev'])
    s = fy(a, b) if form == 'std' else 'y=%d%s' % (b, ('%+dx' % a).replace('+1x', '+x').replace('-1x', '-x'))
    good = 'a=%d,\\ b=%d' % (a, b); bads = ['a=%d,\\ b=%d' % (b, a), 'a=%d,\\ b=%d' % (-a, b), 'a=%d,\\ b=%d' % (a, -b)]
    if len(set(bads + [good])) < 4: raise AssertionError
    return Q('For the linear function \\(%s\\), the coefficients are' % s, 'Hàm số bậc nhất \\(%s\\) có các hệ số' % s, good, bads,
             'Write it as \\(%s\\): \\(a=%d\\), \\(b=%d\\).' % (fy(a, b), a, b), 'Viết dưới dạng \\(%s\\): \\(a=%d\\), \\(b=%d\\).' % (fy(a, b), a, b))

def b28_int(r, lv):
    a = PICK(r, [1, -1, 2, -2, 3, -3, 4, -4]); x0 = nz(r, 1, 4); b = -a * x0; k = r.choice(['x', 'y'])
    if k == 'y':
        return Q('The graph of \\(%s\\) meets the \\(y\\)-axis at' % fy(a, b), 'Đồ thị hàm số \\(%s\\) cắt trục tung tại điểm' % fy(a, b), pt(0, b), [pt(b, 0), pt(0, a), pt(x0, 0)],
                 'At \\(x=0\\): \\(y=%d\\).' % b, 'Cho \\(x=0\\): \\(y=%d\\).' % b)
    return Q('The graph of \\(%s\\) meets the \\(x\\)-axis at' % fy(a, b), 'Đồ thị hàm số \\(%s\\) cắt trục hoành tại điểm' % fy(a, b), pt(x0, 0), [pt(0, x0), pt(-x0, 0), pt(b, 0) if b != x0 and b != -x0 else pt(0, b)],
             'At \\(y=0\\): \\(%s=0\\Rightarrow x=%d\\).' % (P(L(a, b)), x0), 'Cho \\(y=0\\): \\(%s=0\\Rightarrow x=%d\\).' % (P(L(a, b)), x0))

def b28_graph(r, lv):
    a, b = PICK(r, [1, -1, 2, -2, 3]), nz(r, 1, 3)
    nm = PICK(r, ['d', 'd_1', 'd_2', '\\Delta', 'l'])
    fig = PLANE_Q(dict(xr=(-4, 4), yr=(-4, 4), lines=[(a, b, nm)]))
    good = fy(a, b); bads = [fy(-a, b), fy(a, -b), fy(b, a) if (b, a) != (a, b) else fy(a + 1, b)]
    if len(set(bads + [good])) < 4: raise AssertionError
    st = r.choice([('The line \\(%s\\) in the figure is the graph of which function?', 'Đường thẳng \\(%s\\) trong hình là đồ thị của hàm số nào?'), ('Which linear function has the line \\(%s\\) shown below as its graph?', 'Hàm số bậc nhất nào có đồ thị là đường thẳng \\(%s\\) dưới đây?')])
    return Q(st[0] % nm, st[1] % nm, good, bads,
             'The line meets the \\(y\\)-axis at \\((0;\\ %d)\\) and passes through \\((1;\\ %d)\\).' % (b, a + b), 'Đường thẳng cắt trục tung tại \\((0;\\ %d)\\) và đi qua \\((1;\\ %d)\\).' % (b, a + b), fig)

def b28_mlin(r, lv):
    p, q = nz(r, 1, 6), nz(r, 1, 6); k = r.choice(['m-p', 'pm'])
    if k == 'm-p':
        s = 'y=(m%+d)x%+d' % (-p, q); good = 'm\\ne %d' % p; bads = ['m\\ne %d' % -p, 'm=%d' % p, 'm\\ne %d' % q if q != p else 'm\\ne 0']
    else:
        c = r.randint(2, 5); s = 'y=(%dm%+d)x%+d' % (c, -c * p, q); good = 'm\\ne %d' % p; bads = ['m\\ne %d' % (c * p), 'm=%d' % p, 'm\\ne %d' % -p]
    return Q('Find \\(m\\) so that \\(%s\\) is a linear function.' % s, 'Tìm \\(m\\) để hàm số \\(%s\\) là hàm số bậc nhất.' % s, good, bads,
             'The coefficient of \\(x\\) must be nonzero.', 'Hệ số của \\(x\\) phải khác 0.')

def b28_mthrough(r, lv):
    k = r.choice(['a', 'b']); x0 = nz(r, 1, 4)
    if k == 'a':
        m, b = nz(r, 1, 5), nz(r, 1, 6); y0 = m * x0 + b; s = 'y=mx%+d' % b
    else:
        a, m = nz(r, 1, 4), nz(r, 1, 6); y0 = a * x0 + m; s = 'y=%s+m' % P(L(a, 0))
    return Q('Find \\(m\\) so that the graph of \\(%s\\) passes through \\(A%s\\).' % (s, pt(x0, y0)), 'Tìm \\(m\\) để đồ thị hàm số \\(%s\\) đi qua điểm \\(A%s\\).' % (s, pt(x0, y0)),
             'm=%d' % m, ['m=%d' % v for v in r.sample([v for v in range(-8, 9) if v != m], 3)],
             'Substitute \\(x=%d\\), \\(y=%d\\) and solve for \\(m\\): \\(m=%d\\).' % (x0, y0, m), 'Thay \\(x=%d\\), \\(y=%d\\) rồi giải: \\(m=%d\\).' % (x0, y0, m))

def b28_gym(r, lv):
    f, c = PICK(r, [100, 150, 200, 300]), PICK(r, [250, 300, 350, 400, 450, 500]); x = r.randint(2, 12); k = r.choice(['cost', 'months'])
    if k == 'cost':
        return Q('A gym charges a %d thousand dong registration fee plus %d thousand dong a month. The cost for \\(x\\) months is \\(y=%dx+%d\\). How much are %d months (thousand dong)?' % (f, c, c, f, x),
                 'Một phòng tập thu phí đăng kí %d nghìn đồng và %d nghìn đồng mỗi tháng. Chi phí cho \\(x\\) tháng là \\(y=%dx+%d\\). Tập %d tháng hết bao nhiêu nghìn đồng?' % (f, c, c, f, x),
                 str(c * x + f), [str(v) for v in dict.fromkeys([c * x, (c + f) * x, c * x + 2 * f]) if v != c * x + f][:3], '\\(y=%d\\cdot %d+%d=%d\\).' % (c, x, f, c * x + f), '\\(y=%d\\cdot %d+%d=%d\\).' % (c, x, f, c * x + f))
    T = c * x + f
    return Q('A gym charges a %d thousand dong registration fee plus %d thousand dong a month. Nam paid %d thousand dong in total. For how many months did he train?' % (f, c, T),
             'Một phòng tập thu phí đăng kí %d nghìn đồng và %d nghìn đồng mỗi tháng. Nam đã trả tổng cộng %d nghìn đồng. Nam đã tập bao nhiêu tháng?' % (f, c, T),
             str(x), [str(v) for v in dict.fromkeys([x + 1, x - 1, T // c if T // c != x else x + 2]) if v != x and v > 0][:3], '\\(%dx+%d=%d\\Rightarrow x=%d\\).' % (c, f, T, x), '\\(%dx+%d=%d\\Rightarrow x=%d\\).' % (c, f, T, x))

def b28_earth(r, lv):
    h = PICK(r, [100, 200, 250, 300, 500, 750, 1000]); T = F(4, 100) * h + 15
    return Q(E('Underground, the temperature is \\(T=0.04h+15\\) (°C) at depth \\(h\\) m. Find \\(T\\) at a depth of %(h)s m.', h=h), V('Nhiệt độ trong lòng đất ở độ sâu \\(h\\) m là \\(T=0{,}04h+15\\) (°C). Tính \\(T\\) ở độ sâu %(h)s m.', h=h),
             '%s^\\circ C' % vn(T), ['%s^\\circ C' % vn(v) for v in dict.fromkeys([T - 15, F(4, 10) * h + 15, T + 1]) if v != T][:3],
             E('\\(T=0.04\\cdot %(h)s+15=%(T)s\\).', h=h, T=T), V('\\(T=0{,}04\\cdot %(h)s+15=%(T)s\\).', h=h, T=T))

def b28_tf(r, lv):
    a, b = nz(r, 1, 5), nz(r, 1, 6); x0 = nz(r, 1, 4); ok = r.random() < .5; y0 = a * x0 + b if ok else a * x0 + b + PICK(r, [1, -1, 2])
    return dict(en='The graph of \\(%s\\) passes through \\(%s\\).' % (fy(a, b), pt(x0, y0)), vi='Đồ thị hàm số \\(%s\\) đi qua điểm \\(%s\\).' % (fy(a, b), pt(x0, y0)), ans=ok,
                ee='At \\(x=%d\\): \\(y=%d\\).' % (x0, a * x0 + b), ev='Tại \\(x=%d\\): \\(y=%d\\).' % (x0, a * x0 + b))

TF28 = [('The graph of \\(y=ax+b\\) (\\(a\\ne 0\\)) is a straight line.', 'Đồ thị của hàm số \\(y=ax+b\\) (\\(a\\ne 0\\)) là một đường thẳng.', True),
        ('The graph of \\(y=ax+b\\) meets the \\(y\\)-axis at \\((0;\\ b)\\).', 'Đồ thị của hàm số \\(y=ax+b\\) cắt trục tung tại điểm \\((0;\\ b)\\).', True),
        ('\\(y=3\\) is a linear function.', '\\(y=3\\) là hàm số bậc nhất.', False),
        ('The graph of \\(y=2x\\) passes through the origin.', 'Đồ thị hàm số \\(y=2x\\) đi qua gốc tọa độ.', True),
        ('To draw the graph of a linear function we need at least three points.', 'Để vẽ đồ thị hàm số bậc nhất cần ít nhất ba điểm.', False)]

def b28_tf_rule(r, lv):
    e, v, a = PICK(r, TF28)
    return dict(en=e, vi=v, ans=a, ee='The graph of \\(y=ax+b\\) (\\(a\\ne 0\\)) is a straight line through \\((0;\\ b)\\); two points are enough to draw it.',
                ev='Đồ thị \\(y=ax+b\\) (\\(a\\ne 0\\)) là đường thẳng đi qua \\((0;\\ b)\\); chỉ cần hai điểm để vẽ.')

def b28_short(r, lv):
    q = b28_mthrough(r, lv)
    return dict(en=q['en'], vi=q['vi'], key=q['opts'][0][2:], ee=q['ee'], ev=q['ev'])

def b28_short_int(r, lv):
    a = PICK(r, [1, -1, 2, -2, 3, -3, 4, -4, 5]); x0 = nz(r, 1, 6); b = -a * x0
    return dict(en='The graph of \\(%s\\) meets the \\(x\\)-axis at the point with \\(x\\)-coordinate…' % fy(a, b), vi='Đồ thị hàm số \\(%s\\) cắt trục hoành tại điểm có hoành độ bằng bao nhiêu?' % fy(a, b),
                key=str(x0), ee='\\(%s=0\\Rightarrow x=%d\\).' % (P(L(a, b)), x0), ev='\\(%s=0\\Rightarrow x=%d\\).' % (P(L(a, b)), x0))

L28_GROUPS = [[('mcq', b28_islin), ('mcq', b28_ab), ('mcq', b28_int)], [('tf', b28_tf), ('tf', b28_tf_rule)], [('short', b28_short), ('short', b28_short_int)],
              [('mcq', b28_islin), ('mcq', b28_ab), ('mcq', b28_islin)], [('mcq', b28_int), ('mcq', b28_graph), ('mcq', b28_int)],
              [('mcq', b28_mlin), ('mcq', b28_mthrough), ('mcq', b28_graph)], [('mcq', b28_gym), ('mcq', b28_earth), ('mcq', b28_gym)]]

# =====================================================================================================
# BÀI 29. HỆ SỐ GÓC CỦA ĐƯỜNG THẲNG
# =====================================================================================================
def b29_slope(r, lv):
    a, b = nz(r, 1, 7), nz(r, 1, 9); s = fy(a, b) if r.random() < .6 else 'y=%d%s' % (b, ('%+dx' % a).replace('+1x', '+x').replace('-1x', '-x'))
    return Q('The slope of the line \\(%s\\) is' % s, 'Hệ số góc của đường thẳng \\(%s\\) là' % s, str(a), [str(v) for v in dict.fromkeys([b, -a, a + b if a + b not in (a, b, -a) else b - a]) if v != a][:3],
             'For \\(y=ax+b\\) the slope is \\(a=%d\\).' % a, 'Với \\(y=ax+b\\), hệ số góc là \\(a=%d\\).' % a)

def b29_angle(r, lv):
    a, b = nz(r, 1, 6), nz(r, 0, 6)
    good = tx('an acute angle', 'góc nhọn') if a > 0 else tx('an obtuse angle', 'góc tù')
    bads = [tx('an obtuse angle', 'góc tù') if a > 0 else tx('an acute angle', 'góc nhọn'), tx('a right angle', 'góc vuông'), tx('a straight angle', 'góc bẹt')]
    return Q('The line \\(%s\\) makes with the \\(x\\)-axis' % fy(a, b), 'Đường thẳng \\(%s\\) tạo với trục \\(Ox\\)' % fy(a, b), good, bads,
             'Slope \\(a=%d%s0\\), so the angle is %s.' % (a, '>' if a > 0 else '<', 'acute' if a > 0 else 'obtuse'), 'Hệ số góc \\(a=%d%s0\\) nên góc tạo thành là góc %s.' % (a, '>' if a > 0 else '<', 'nhọn' if a > 0 else 'tù'))

RP = dict(par=('parallel', 'song song'), coin=('coincident', 'trùng nhau'), cut=('intersecting', 'cắt nhau'), perp0=('the same line as the \\(x\\)-axis', 'trùng với trục hoành'))

def b29_relpos(r, lv):
    a, b = nz(r, 1, 6), nz(r, 1, 6); k = r.choice(['par', 'coin', 'cut'])
    a2, b2 = (a, b + nz(r, 1, 3)) if k == 'par' else (a, b) if k == 'coin' else (a + nz(r, 1, 2), r.randint(-6, 6))
    if k == 'cut' and a2 == 0: raise AssertionError
    s1, s2 = fy(a, b), fy(a2, b2) if k != 'coin' else 'y=%d%s' % (b, ('%+dx' % a).replace('+1x', '+x').replace('-1x', '-x'))
    o = [k] + [x for x in ('par', 'coin', 'cut', 'perp0') if x != k]
    return Q('The lines \\(%s\\) and \\(%s\\) are' % (s1, s2), 'Hai đường thẳng \\(%s\\) và \\(%s\\)' % (s1, s2), tx(*RP[o[0]]), [tx(*RP[x]) for x in o[1:]],
             'Compare the slopes (\\(%d\\) and \\(%d\\)) and the \\(y\\)-intercepts (\\(%d\\) and \\(%d\\)).' % (a, a2, b, b2),
             'So sánh hệ số góc (\\(%d\\) và \\(%d\\)) và tung độ gốc (\\(%d\\) và \\(%d\\)).' % (a, a2, b, b2))

def b29_find(r, lv):
    a = nz(r, 1, 5); x0, y0 = nz(r, 1, 4), r.randint(-6, 6); b = y0 - a * x0
    good = fy(a, b); bads = [fy(a, y0), fy(a, -b) if b else fy(a, 1), fy(x0, y0 - x0 * x0) if x0 != a else fy(-a, b)]
    if len(set(bads + [good])) < 4: raise AssertionError
    return Q('Find the linear function whose graph has slope %d and passes through \\(M%s\\).' % (a, pt(x0, y0)), 'Tìm hàm số bậc nhất có đồ thị với hệ số góc %d và đi qua điểm \\(M%s\\).' % (a, pt(x0, y0)),
             good, bads, '\\(y=%dx+b\\); \\(%d=%d\\cdot %d+b\\Rightarrow b=%d\\).' % (a, y0, a, x0, b), '\\(y=%dx+b\\); \\(%d=%d\\cdot %d+b\\Rightarrow b=%d\\).' % (a, y0, a, x0, b))

def b29_mpar(r, lv):
    a, c = nz(r, 1, 6), nz(r, 1, 5); b, b2 = nz(r, 1, 6), nz(r, 1, 6)
    if b == b2: raise AssertionError
    k = r.choice(['par', 'cut'])
    s = 'y=(m%+d)x%+d' % (c, b) if c else 'y=mx%+d' % b; m0 = a - c
    if k == 'par':
        return Q('Find \\(m\\) so that \\(%s\\) is parallel to \\(%s\\).' % (s, fy(a, b2)), 'Tìm \\(m\\) để đường thẳng \\(%s\\) song song với đường thẳng \\(%s\\).' % (s, fy(a, b2)),
                 'm=%d' % m0, ['m=%d' % v for v in dict.fromkeys([a, -m0 if m0 else 1, a + c, m0 + 1]) if v != m0][:3],
                 'Equal slopes: \\(m%+d=%d\\Rightarrow m=%d\\); the intercepts \\(%d\\ne %d\\).' % (c, a, m0, b, b2), 'Hệ số góc bằng nhau: \\(m%+d=%d\\Rightarrow m=%d\\); tung độ gốc \\(%d\\ne %d\\).' % (c, a, m0, b, b2))
    return Q('The lines \\(%s\\) and \\(%s\\) intersect when' % (s, fy(a, b2)), 'Hai đường thẳng \\(%s\\) và \\(%s\\) cắt nhau khi' % (s, fy(a, b2)),
             'm\\ne %d' % m0 + (',\\ m\\ne %d' % (-c) if -c != m0 else ''), ['m=%d' % m0, 'm\\ne %d' % a, 'm\\ne %d' % (-c) if -c != m0 else 'm\\ne 0'] if -c != m0 else ['m=%d' % m0, 'm\\ne %d' % a, 'm\\ne %d' % (m0 + 1)],
             'Different slopes: \\(m%+d\\ne %d\\); also \\(m%+d\\ne 0\\) (linear function).' % (c, a, c), 'Hệ số góc khác nhau: \\(m%+d\\ne %d\\); ngoài ra \\(m%+d\\ne 0\\) (hàm số bậc nhất).' % (c, a, c))

def b29_plans(r, lv):
    while True:
        f1, c1 = PICK(r, [0, 50, 100]), PICK(r, [20, 25, 30]); f2, c2 = f1 + PICK(r, [60, 90, 120, 150]), c1 - PICK(r, [5, 10, 15])
        if c2 > 0 and (f2 - f1) % (c1 - c2) == 0: break
    x = (f2 - f1) // (c1 - c2)
    return Q('Plan A: %d thousand dong a month plus %d thousand dong per GB; plan B: %d thousand dong a month plus %d thousand dong per GB. For how many GB do the two plans cost the same?' % (f1, c1, f2, c2),
             'Gói A: %d nghìn đồng mỗi tháng cộng %d nghìn đồng mỗi GB; gói B: %d nghìn đồng mỗi tháng cộng %d nghìn đồng mỗi GB. Dùng bao nhiêu GB thì hai gói có chi phí bằng nhau?' % (f1, c1, f2, c2),
             '%d\\text{ GB}' % x, ['%d\\text{ GB}' % v for v in dict.fromkeys([x + 2, x * 2, (f2 + f1) // (c1 - c2), x - 1]) if v != x and v > 0][:3],
             'Intersection of \\(y=%dx+%d\\) and \\(y=%dx+%d\\): \\(%dx+%d=%dx+%d\\Rightarrow x=%d\\).' % (c1, f1, c2, f2, c1, f1, c2, f2, x),
             'Giao điểm của \\(y=%dx+%d\\) và \\(y=%dx+%d\\): \\(%dx+%d=%dx+%d\\Rightarrow x=%d\\).' % (c1, f1, c2, f2, c1, f1, c2, f2, x))

def b29_tf(r, lv):
    a, b = nz(r, 1, 6), nz(r, 1, 6); k = r.choice(['par', 'cut']); b2 = b + nz(r, 1, 3); a2 = a if k == 'par' else a + nz(r, 1, 2)
    if a2 == 0: raise AssertionError
    ok = r.random() < .5; claim = k if ok else ('cut' if k == 'par' else 'par')
    return dict(en='The lines \\(%s\\) and \\(%s\\) are %s.' % (fy(a, b), fy(a2, b2), RP[claim][0]), vi='Hai đường thẳng \\(%s\\) và \\(%s\\) %s.' % (fy(a, b), fy(a2, b2), RP[claim][1]), ans=claim == k,
                ee='Slopes \\(%d\\) and \\(%d\\): %s.' % (a, a2, RP[k][0]), ev='Hệ số góc \\(%d\\) và \\(%d\\): %s.' % (a, a2, RP[k][1]))

def b29_tf_angle(r, lv):
    a, b = nz(r, 1, 6), nz(r, 0, 6); ok = r.random() < .5; c = (a > 0) == ok
    return dict(en='The line \\(%s\\) makes an %s angle with the \\(x\\)-axis.' % (fy(a, b), 'acute' if c else 'obtuse'), vi='Đường thẳng \\(%s\\) tạo với trục \\(Ox\\) một góc %s.' % (fy(a, b), 'nhọn' if c else 'tù'),
                ans=ok, ee='Slope %d is %s, so the angle is %s.' % (a, 'positive' if a > 0 else 'negative', 'acute' if a > 0 else 'obtuse'), ev='Hệ số góc %d %s 0 nên góc là góc %s.' % (a, '>' if a > 0 else '<', 'nhọn' if a > 0 else 'tù'))

def b29_short(r, lv):
    a = nz(r, 1, 5); x0, y0 = nz(r, 1, 4), r.randint(-6, 6); b = y0 - a * x0
    return dict(en='The line \\(y=%dx+b\\) passes through \\(M%s\\). Find \\(b\\).' % (a, pt(x0, y0)), vi='Đường thẳng \\(y=%dx+b\\) đi qua điểm \\(M%s\\). Tìm \\(b\\).' % (a, pt(x0, y0)), key=str(b),
                ee='\\(%d=%d\\cdot %d+b\\Rightarrow b=%d\\).' % (y0, a, x0, b), ev='\\(%d=%d\\cdot %d+b\\Rightarrow b=%d\\).' % (y0, a, x0, b))

def b29_short_plans(r, lv):
    q = b29_plans(r, lv)
    return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L29_GROUPS = [[('mcq', b29_slope), ('mcq', b29_angle), ('mcq', b29_relpos)], [('tf', b29_tf), ('tf', b29_tf_angle)], [('short', b29_short), ('short', b29_short_plans)],
              [('mcq', b29_slope), ('mcq', b29_angle), ('mcq', b29_slope)], [('mcq', b29_relpos), ('mcq', b29_relpos), ('mcq', b29_angle)],
              [('mcq', b29_find), ('mcq', b29_mpar), ('mcq', b29_find)], [('mcq', b29_plans), ('mcq', b29_mpar), ('mcq', b29_plans)]]
