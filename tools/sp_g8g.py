# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 8 (KNTT) – Chương VIII. Mở đầu về tính xác suất của biến cố (Bài 30–32).
Vòng quay tĩnh: sp_g9p.spinner_svg."""
import math
from fractions import Fraction as F
from sp_g9 import tx, pick_opts, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g8c import E, V, fr
from sp_g8e import Q
from sp_g9p import spinner_svg
from fig2d import img

def primes(n): return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]
def fopts(good, bads):
    good = F(good); out = [fr(good)]
    for b in bads:
        b = F(b)
        if 0 <= b <= 1 and b != good and fr(b) not in out: out.append(fr(b))
    return out[:4]

EV = [  # (en, vi, điều kiện trên số k)
 ('an even number', 'số chẵn', lambda k: k % 2 == 0), ('an odd number', 'số lẻ', lambda k: k % 2 == 1),
 ('a prime number', 'số nguyên tố', lambda k: k in primes(100)), ('a multiple of 3', 'bội của 3', lambda k: k % 3 == 0),
 ('a multiple of 4', 'bội của 4', lambda k: k % 4 == 0), ('a perfect square', 'số chính phương', lambda k: int(k ** .5) ** 2 == k),
 ('a number greater than %d', 'số lớn hơn %d', None), ('a number less than %d', 'số nhỏ hơn %d', None)]

def _ev(r, lo, hi):
    while True:
        e, v, f = PICK(r, EV)
        if f is None:
            t = r.randint(lo + 1, hi - 1); g = (lambda k, t=t: k > t) if 'greater' in e else (lambda k, t=t: k < t); e, v, f = e % t, v % t, g
        fav = [k for k in range(lo, hi + 1) if f(k)]
        if 0 < len(fav) < hi - lo + 1: return e, v, fav

def _sv(xs): return '\\{%s\\}' % ';\\ '.join(map(str, xs))

# =====================================================================================================
# BÀI 30. KẾT QUẢ CÓ THỂ VÀ KẾT QUẢ THUẬN LỢI
# =====================================================================================================
EXP = [('roll a fair six-sided die', 'gieo một con xúc xắc cân đối', 6), ('toss a coin', 'tung một đồng xu', 2),
       ('draw a card at random from cards numbered 1 to %d', 'rút ngẫu nhiên một thẻ từ các thẻ đánh số 1 đến %d', None),
       ('choose a student at random from a class of %d', 'chọn ngẫu nhiên một bạn trong lớp có %d học sinh', None),
       ('choose a month of the year at random', 'chọn ngẫu nhiên một tháng trong năm', 12)]

def b30_count(r, lv):
    e, v, n = PICK(r, EXP)
    if n is None: n = r.randint(10, 40); e, v = e % n, v % n
    return Q('How many possible outcomes are there when you %s?' % e, 'Khi %s, có bao nhiêu kết quả có thể?' % v, str(n),
             [str(x) for x in dict.fromkeys([n - 1, n + 1, n // 2, 2 * n]) if x != n and x > 0][:3], 'There are %d equally likely outcomes.' % n, 'Có %d kết quả có thể, đồng khả năng.' % n)

def b30_fav(r, lv):
    hi = PICK(r, [6, 10, 12, 15, 20]); e, v, fav = _ev(r, 1, hi)
    obj = ('a die is rolled', 'gieo một con xúc xắc') if hi == 6 else ('a card is drawn at random from cards numbered 1 to %d' % hi, 'rút ngẫu nhiên một thẻ từ các thẻ đánh số 1 đến %d' % hi)
    other = [k for k in range(1, hi + 1) if k not in fav]
    bads = [_sv(other[:len(fav)]) if other else _sv([hi + 1]), _sv(fav[:-1]) if len(fav) > 1 else _sv(fav + [other[0]]), _sv(sorted(set(fav[1:] + other[:1])))]
    return Q('When %s, which outcomes are favorable for the event “the number is %s”?' % (obj[0], e),
             'Khi %s, các kết quả thuận lợi cho biến cố “số xuất hiện là %s” là' % (obj[1], v), _sv(fav), bads,
             'Favorable outcomes: %s.' % ', '.join(map(str, fav)), 'Các kết quả thuận lợi: %s.' % ', '.join(map(str, fav)))

def b30_nfav(r, lv):
    hi = PICK(r, [12, 15, 20, 24, 30]); e, v, fav = _ev(r, 1, hi); n = len(fav)
    return Q('A card is drawn at random from cards numbered 1 to %d. How many outcomes are favorable for “the number is %s”?' % (hi, e),
             'Rút ngẫu nhiên một thẻ từ các thẻ đánh số 1 đến %d. Có bao nhiêu kết quả thuận lợi cho biến cố “số trên thẻ là %s”?' % (hi, v),
             str(n), [str(x) for x in dict.fromkeys([n + 1, n - 1, hi - n, hi]) if x != n and x >= 0][:3], 'They are %s.' % ', '.join(map(str, fav)), 'Đó là %s.' % ', '.join(map(str, fav)))

WORDS = ['MATHEMATICS', 'PROBABILITY', 'STATISTICS', 'VIETNAM', 'GEOMETRY', 'EQUATION']

def b30_letters(r, lv):
    w = PICK(r, WORDS); k = r.choice(['vowel', 'letter'])
    if k == 'vowel':
        n = sum(1 for c in w if c in 'AEIOU'); ee, vv = 'a vowel (A, E, I, O, U)', 'là nguyên âm (A, E, I, O, U)'
    else:
        c = PICK(r, [c for c in set(w) if w.count(c) >= 2] or list(w)); n = w.count(c); ee, vv = 'the letter %s' % c, 'là chữ %s' % c
    return Q('A letter is chosen at random from the word %s (%d letters). How many outcomes are favorable for “the letter is %s”?' % (w, len(w), ee),
             'Chọn ngẫu nhiên một chữ cái trong từ %s (%d chữ cái). Có bao nhiêu kết quả thuận lợi cho biến cố “chữ cái được chọn %s”?' % (w, len(w), vv),
             str(n), [str(x) for x in dict.fromkeys([n + 1, n - 1 if n > 1 else n + 2, len(w) - n, len(set(w))]) if x != n and x > 0][:3],
             'Count the letters in %s: %d.' % (w, n), 'Đếm trong từ %s: %d.' % (w, n))

def b30_books(r, lv):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9); k = r.choice(['not_n', 'n_or_c'])
    good = b + c if k == 'not_n' else a + b
    qe = 'the book is not a novel' if k == 'not_n' else 'the book is a novel or a comic'; qv = 'cuốn sách không phải tiểu thuyết' if k == 'not_n' else 'cuốn sách là tiểu thuyết hoặc truyện tranh'
    return Q('A shelf has %d novels, %d comics and %d science books. One book is taken at random. How many outcomes are favorable for “%s”?' % (a, b, c, qe),
             'Một giá sách có %d cuốn tiểu thuyết, %d cuốn truyện tranh và %d cuốn sách khoa học. Lấy ngẫu nhiên một cuốn. Có bao nhiêu kết quả thuận lợi cho biến cố “%s”?' % (a, b, c, qv),
             str(good), [str(x) for x in dict.fromkeys([a + b + c, a, c, b]) if x != good][:3], 'Favorable outcomes: %d.' % good, 'Số kết quả thuận lợi: %d.' % good)

def b30_coins(r, lv):
    k = r.choice(['one', 'two', 'atleast', 'same']); g = {'one': 2, 'two': 1, 'atleast': 3, 'same': 2}[k]
    qe = {'one': 'exactly one head', 'two': 'two heads', 'atleast': 'at least one head', 'same': 'both coins show the same face'}[k]
    qv = {'one': 'có đúng một mặt ngửa', 'two': 'cả hai đồng xu ngửa', 'atleast': 'có ít nhất một mặt ngửa', 'same': 'hai đồng xu cùng mặt'}[k]
    c = r.choice(['two coins', 'a coin twice'])
    return Q('Toss %s. The possible outcomes are HH, HT, TH, TT. How many are favorable for “%s”?' % (c, qe), 'Tung %s. Các kết quả có thể là NN, NS, SN, SS. Có bao nhiêu kết quả thuận lợi cho biến cố “%s”?' % ('hai đồng xu' if c == 'two coins' else 'một đồng xu hai lần', qv),
             str(g), [str(x) for x in (1, 2, 3, 4) if x != g][:3], {'one': 'HT, TH', 'two': 'HH', 'atleast': 'HH, HT, TH', 'same': 'HH, TT'}[k] + '.', {'one': 'NS, SN', 'two': 'NN', 'atleast': 'NN, NS, SN', 'same': 'NN, SS'}[k] + '.')

def b30_dice(r, lv):
    s = r.randint(3, 11); n = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
    pairs = ', '.join('(%d; %d)' % (a, b) for a in range(1, 7) for b in range(1, 7) if a + b == s)
    return Q('Two dice are rolled; an outcome is an ordered pair (first die; second die), so there are 36 outcomes. How many outcomes give a sum of %d?' % s,
             'Gieo hai con xúc xắc; mỗi kết quả là một cặp có thứ tự (xúc xắc thứ nhất; xúc xắc thứ hai), có 36 kết quả. Có bao nhiêu kết quả có tổng hai số chấm bằng %d?' % s,
             str(n), [str(x) for x in dict.fromkeys([n + 1, n - 1 if n > 1 else n + 2, (n + 1) // 2, 36 - n]) if x != n and x > 0][:3], pairs + '.', pairs + '.')

TF30 = [('When a fair die is rolled, the six outcomes are equally likely.', 'Khi gieo một con xúc xắc cân đối, sáu kết quả có thể là đồng khả năng.', True),
        ('When a coin is tossed, there are three possible outcomes.', 'Khi tung một đồng xu, có ba kết quả có thể.', False),
        ('Every favorable outcome of an event is also a possible outcome.', 'Mỗi kết quả thuận lợi cho một biến cố cũng là một kết quả có thể.', True),
        ('When two coins are tossed, HT and TH are the same outcome.', 'Khi tung hai đồng xu, NS và SN là cùng một kết quả.', False),
        ('When two dice are rolled, there are 36 possible outcomes.', 'Khi gieo hai con xúc xắc, có 36 kết quả có thể.', True)]

def b30_tf(r, lv):
    e, v, a = PICK(r, TF30)
    return dict(en=e, vi=v, ans=a, ee='List all possible outcomes carefully; ordered pairs are different outcomes.', ev='Liệt kê đầy đủ các kết quả có thể; các cặp có thứ tự khác nhau là các kết quả khác nhau.')

def b30_tf_count(r, lv):
    hi = PICK(r, [10, 12, 15, 20]); e, v, fav = _ev(r, 1, hi); ok = r.random() < .5; c = len(fav) if ok else len(fav) + PICK(r, [1, -1, 2])
    if c <= 0: raise AssertionError
    return dict(en='Cards are numbered 1 to %d. There are %d outcomes favorable for “the number drawn is %s”.' % (hi, c, e), vi='Các thẻ đánh số 1 đến %d. Có %d kết quả thuận lợi cho biến cố “số trên thẻ rút được là %s”.' % (hi, c, v),
                ans=c == len(fav), ee='They are %s.' % ', '.join(map(str, fav)), ev='Đó là %s.' % ', '.join(map(str, fav)))

def b30_short(r, lv):
    q = b30_nfav(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b30_short_dice(r, lv):
    q = b30_dice(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L30_GROUPS = [[('mcq', b30_count), ('mcq', b30_fav), ('mcq', b30_nfav)], [('tf', b30_tf), ('tf', b30_tf_count)], [('short', b30_short), ('short', b30_short_dice)],
              [('mcq', b30_count), ('mcq', b30_fav), ('mcq', b30_count)], [('mcq', b30_nfav), ('mcq', b30_letters), ('mcq', b30_fav)],
              [('mcq', b30_books), ('mcq', b30_letters), ('mcq', b30_books)], [('mcq', b30_coins), ('mcq', b30_dice), ('mcq', b30_coins)]]

# =====================================================================================================
# BÀI 31. TÍNH XÁC SUẤT BẰNG TỈ SỐ
# =====================================================================================================
def b31_die(r, lv):
    e, v, fav = _ev(r, 1, 6); p = F(len(fav), 6)
    return Q('A fair die is rolled. Find the probability that the number shown is %s.' % e, 'Gieo một con xúc xắc cân đối. Tính xác suất của biến cố “số chấm xuất hiện là %s”.' % v,
             fr(p), fopts(p, [F(len(fav), 5), 1 - p, F(1, 6), F(len(fav) + 1, 6)])[1:],
             'Favorable outcomes %s: \\(P=\\dfrac{%d}{6}=%s\\).' % (', '.join(map(str, fav)), len(fav), fr(p)), 'Kết quả thuận lợi %s: \\(P=\\dfrac{%d}{6}=%s\\).' % (', '.join(map(str, fav)), len(fav), fr(p)))

COL = [('red', 'đỏ'), ('blue', 'xanh'), ('green', 'xanh lá'), ('yellow', 'vàng'), ('white', 'trắng')]

def b31_bag(r, lv):
    cs = r.sample(COL, 3); ns = [r.randint(2, 9) for _ in cs]; i = r.randrange(3); T = sum(ns); p = F(ns[i], T)
    return Q('A bag has %s balls of the same size. One ball is taken at random. Find the probability that it is %s.' % (', '.join('%d %s' % (n, c[0]) for n, c in zip(ns, cs)), cs[i][0]),
             'Một túi có %s; các quả bóng cùng kích thước. Lấy ngẫu nhiên một quả. Tính xác suất lấy được bóng %s.' % (', '.join('%d bóng %s' % (n, c[1]) for n, c in zip(ns, cs)), cs[i][1]),
             fr(p), fopts(p, [F(1, 3), F(ns[i], T - ns[i]), 1 - p, F(ns[i], 10)])[1:],
             '\\(P=\\dfrac{%d}{%d}=%s\\).' % (ns[i], T, fr(p)), '\\(P=\\dfrac{%d}{%d}=%s\\).' % (ns[i], T, fr(p)))

def b31_spin(r, lv):
    n = PICK(r, [8, 10, 12]); e, v, fav = _ev(r, 1, n); p = F(len(fav), n)
    fn = spinner_svg([str(k) for k in range(1, n + 1)])
    return Q('A spinner is divided into %d equal sectors numbered 1 to %d. Find the probability that the arrow stops at %s.' % (n, n, e),
             'Một vòng quay chia thành %d hình quạt bằng nhau, đánh số từ 1 đến %d. Tính xác suất mũi tên dừng ở hình quạt ghi %s.' % (n, n, v),
             fr(p), fopts(p, [1 - p, F(len(fav), n - 1), F(1, n), F(len(fav) + 1, n)])[1:],
             'Favorable: %s; \\(P=\\dfrac{%d}{%d}=%s\\).' % (', '.join(map(str, fav)), len(fav), n, fr(p)), 'Thuận lợi: %s; \\(P=\\dfrac{%d}{%d}=%s\\).' % (', '.join(map(str, fav)), len(fav), n, fr(p)),
             fig=(img(fn, 'Spinner', 220), img(fn, 'Vòng quay', 220)))

def b31_cards(r, lv):
    lo = r.randint(5, 15); hi = lo + r.randint(10, 16); e, v, fav = _ev(r, lo, hi); n = hi - lo + 1; p = F(len(fav), n)
    return Q('A box has %d cards numbered %d, %d, …, %d. One card is drawn at random. Find the probability that its number is %s.' % (n, lo, lo + 1, hi, e),
             'Một hộp có %d tấm thẻ đánh số %d, %d, …, %d. Rút ngẫu nhiên một thẻ. Tính xác suất số trên thẻ là %s.' % (n, lo, lo + 1, hi, v),
             fr(p), fopts(p, [F(len(fav), hi), 1 - p, F(len(fav), n - 1), F(len(fav) + 1, n)])[1:],
             'There are \\(%d-%d+1=%d\\) cards; favorable: %s; \\(P=%s\\).' % (hi, lo, n, ', '.join(map(str, fav)), fr(p)), 'Có \\(%d-%d+1=%d\\) thẻ; thuận lợi: %s; \\(P=%s\\).' % (hi, lo, n, ', '.join(map(str, fav)), fr(p)))

def b31_points(r, lv):
    vals = [r.choice([5, 10, 20, 50, 100]) for _ in range(8)]; t = r.choice([10, 20, 50]); fav = [x for x in vals if x >= t]
    if not 0 < len(fav) < 8: raise AssertionError
    p = F(len(fav), 8); fn = spinner_svg([str(x) for x in vals])
    return Q('A lucky wheel has 8 equal sectors with the points shown. Find the probability of scoring at least %d points in one spin.' % t,
             'Vòng quay may mắn có 8 hình quạt bằng nhau ghi số điểm như hình. Tính xác suất quay một lần được ít nhất %d điểm.' % t,
             fr(p), fopts(p, [1 - p, F(len(set(fav)), len(set(vals))), F(len(fav), 7), F(1, 8)])[1:],
             '%d of the 8 sectors have at least %d points: \\(P=%s\\).' % (len(fav), t, fr(p)), 'Có %d trong 8 hình quạt ghi từ %d điểm trở lên: \\(P=%s\\).' % (len(fav), t, fr(p)),
             fig=(img(fn, 'Lucky wheel', 220), img(fn, 'Vòng quay may mắn', 220)))

def b31_find(r, lv):
    while True:
        a, k = r.randint(3, 12), r.randint(1, 6); p = F(a + k, r.randint(a + k + 2, 3 * (a + k)))
        T0 = (a + k) / p - k
        if T0.denominator == 1 and T0 > a and p.denominator <= 6: break
    T0 = int(T0)
    return Q('A shelf has some books, %d of which are comics. After %d more comics are added, the probability of taking a comic at random is \\(%s\\). How many books were there at first?' % (a, k, fr(p)),
             'Một giá sách có một số cuốn, trong đó %d cuốn truyện tranh. Sau khi thêm %d cuốn truyện tranh, xác suất lấy ngẫu nhiên được truyện tranh là \\(%s\\). Lúc đầu giá có bao nhiêu cuốn sách?' % (a, k, fr(p)),
             str(T0), [str(x) for x in dict.fromkeys([T0 + k, T0 - k, int((a + k) / p), T0 + 1]) if x != T0 and x > 0][:3],
             '\\(\\dfrac{%d}{x+%d}=%s\\Rightarrow x=%d\\).' % (a + k, k, fr(p), T0), '\\(\\dfrac{%d}{x+%d}=%s\\Rightarrow x=%d\\).' % (a + k, k, fr(p), T0))

def b31_error(r, lv):
    cs = r.sample(COL, 3); ns = r.sample(range(2, 9), 3); T = sum(ns); p = F(ns[0], T)
    return Q('A bag has %s. Minh says: “There are 3 colors, so the probability of a %s ball is \\(\\dfrac{1}{3}\\).” Which statement is correct?' % (', '.join('%d %s balls' % (n, c[0]) for n, c in zip(ns, cs)), cs[0][0]),
             'Một túi có %s. Minh nói: “Có 3 màu nên xác suất lấy được bóng %s là \\(\\dfrac{1}{3}\\).” Nhận xét nào đúng?' % (', '.join('%d bóng %s' % (n, c[1]) for n, c in zip(ns, cs)), cs[0][1]),
             tx('Minh is wrong: the colors are not equally likely; \\(P=%s\\)' % fr(p), 'Minh sai: các màu không đồng khả năng; \\(P=%s\\)' % fr(p)),
             [tx('Minh is right', 'Minh đúng'), tx('Minh is wrong: \\(P=\\dfrac{1}{%d}\\)' % T, 'Minh sai: \\(P=\\dfrac{1}{%d}\\)' % T), tx('Minh is wrong: \\(P=%s\\)' % fr(F(ns[0], T - ns[0])), 'Minh sai: \\(P=%s\\)' % fr(F(ns[0], T - ns[0])))],
             'The outcomes are the %d balls, not the 3 colors: \\(P=\\dfrac{%d}{%d}\\).' % (T, ns[0], T), 'Các kết quả có thể là %d quả bóng chứ không phải 3 màu: \\(P=\\dfrac{%d}{%d}\\).' % (T, ns[0], T))

def b31_tf(r, lv):
    e, v, fav = _ev(r, 1, 6); p = F(len(fav), 6); ok = r.random() < .5; c = p if ok else PICK(r, [1 - p if 1 - p != p else F(1, 6), F(len(fav), 5), F(1, 6)])
    if c == p: ok = True
    return dict(en='When a fair die is rolled, the probability of %s is \\(%s\\).' % (e, fr(c)), vi='Gieo một con xúc xắc cân đối, xác suất ra %s là \\(%s\\).' % (v, fr(c)), ans=ok,
                ee='\\(P=\\dfrac{%d}{6}=%s\\).' % (len(fav), fr(p)), ev='\\(P=\\dfrac{%d}{6}=%s\\).' % (len(fav), fr(p)))

TF31 = [('The probability of an event is always between 0 and 1.', 'Xác suất của một biến cố luôn nằm trong khoảng từ 0 đến 1.', True),
        ('If the outcomes are equally likely, \\(P(A)\\) = number of favorable outcomes ÷ number of possible outcomes.', 'Nếu các kết quả đồng khả năng thì \\(P(A)\\) = số kết quả thuận lợi : số kết quả có thể.', True),
        ('A bag with 5 red and 1 blue ball: the probability of red is \\(\\dfrac{1}{2}\\) because there are two colors.', 'Túi có 5 bóng đỏ và 1 bóng xanh: xác suất lấy được bóng đỏ là \\(\\dfrac{1}{2}\\) vì có hai màu.', False),
        ('The probability of an impossible event is 1.', 'Xác suất của biến cố không thể là 1.', False)]

def b31_tf_rule(r, lv):
    e, v, a = PICK(r, TF31)
    return dict(en=e, vi=v, ans=a, ee='\\(0\\le P(A)\\le 1\\); use the ratio only when outcomes are equally likely.', ev='\\(0\\le P(A)\\le 1\\); chỉ dùng tỉ số khi các kết quả đồng khả năng.')

def b31_short(r, lv):
    cs = r.sample(COL, 2); a = r.randint(2, 9); p = PICK(r, [F(1, 2), F(1, 3), F(1, 4), F(2, 5), F(1, 5)])
    T = a / p
    if T.denominator != 1: raise AssertionError
    b = int(T) - a
    return dict(en='A bag has %d %s balls and some %s balls. The probability of taking a %s ball is \\(%s\\). How many %s balls are there?' % (a, cs[0][0], cs[1][0], cs[0][0], fr(p), cs[1][0]),
                vi='Một túi có %d bóng %s và một số bóng %s. Xác suất lấy được bóng %s là \\(%s\\). Có bao nhiêu bóng %s?' % (a, cs[0][1], cs[1][1], cs[0][1], fr(p), cs[1][1]),
                key=str(b), ee='Total \\(=%d:%s=%d\\); \\(%d-%d=%d\\).' % (a, fr(p), int(T), int(T), a, b), ev='Tổng số bóng \\(=%d:%s=%d\\); \\(%d-%d=%d\\).' % (a, fr(p), int(T), int(T), a, b))

def b31_short_cards(r, lv):
    hi = PICK(r, [10, 20, 25, 40, 50]); e, v, fav = _ev(r, 1, hi); p = F(len(fav), hi)
    if p.denominator not in (2, 4, 5, 10, 20, 25, 50): raise AssertionError
    return dict(en='Cards are numbered 1 to %d. One card is drawn at random. Find the probability (as a decimal) that its number is %s.' % (hi, e),
                vi='Các thẻ đánh số 1 đến %d. Rút ngẫu nhiên một thẻ. Tính xác suất (viết dạng số thập phân) để số trên thẻ là %s.' % (hi, v),
                key=num(p), ee='\\(P=\\dfrac{%d}{%d}=%s\\).' % (len(fav), hi, num(p)), ev='\\(P=\\dfrac{%d}{%d}=%s\\).' % (len(fav), hi, vn(p)))

L31_GROUPS = [[('mcq', b31_die), ('mcq', b31_bag), ('mcq', b31_spin)], [('tf', b31_tf), ('tf', b31_tf_rule)], [('short', b31_short), ('short', b31_short_cards)],
              [('mcq', b31_die), ('mcq', b31_bag), ('mcq', b31_die)], [('mcq', b31_spin), ('mcq', b31_bag), ('mcq', b31_cards)],
              [('mcq', b31_cards), ('mcq', b31_points), ('mcq', b31_cards)], [('mcq', b31_find), ('mcq', b31_error), ('mcq', b31_find)]]

# =====================================================================================================
# BÀI 32. XÁC SUẤT THỰC NGHIỆM
# =====================================================================================================
def b32_exp(r, lv):
    n = PICK(r, [20, 25, 40, 50, 80, 100, 200])
    what = PICK(r, [('tossed a coin %d times and got heads %d times', 'tung đồng xu %d lần, có %d lần mặt ngửa', 'heads', 'mặt ngửa', 0.3, 0.7),
                    ('shot at a basketball hoop %d times and scored %d times', 'ném bóng vào rổ %d lần, có %d lần trúng', 'scoring', 'ném trúng', 0.2, 0.8),
                    ('rolled a die %d times and got a six %d times', 'gieo xúc xắc %d lần, có %d lần ra mặt 6 chấm', 'a six', 'ra mặt 6 chấm', 0.1, 0.25)])
    k = r.randint(int(n * what[4]), int(n * what[5])); p = F(k, n)
    return Q('Lan %s. What is the experimental probability of %s?' % (what[0] % (n, k), what[2]), 'Lan %s. Xác suất thực nghiệm của biến cố %s là' % (what[1] % (n, k), what[3]),
             fr(p), fopts(p, [F(n - k, n), F(k, n - k) if k != n - k else F(k, n + 1), F(1, 2), F(k, 100) if n != 100 else F(k + 1, 100)])[1:],
             '\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, fr(p)), '\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, fr(p)))

def b32_defect(r, lv):
    n = PICK(r, [100, 200, 250, 400, 500]); d = r.randint(2, 12); N = PICK(r, [1000, 2000, 5000, 10000])
    est = F(N * d, n)
    if est.denominator != 1: raise AssertionError
    return Q('In a sample of %d products, %d are defective. Estimate the number of defective products in a batch of %d.' % (n, d, N),
             'Kiểm tra %d sản phẩm thấy có %d sản phẩm lỗi. Hãy ước lượng số sản phẩm lỗi trong lô hàng %d sản phẩm.' % (n, d, N),
             str(est), [str(x) for x in dict.fromkeys([d * 10, int(est) + d, int(est) // 2, N // n]) if x != est and x > 0][:3],
             '\\(%d\\cdot\\dfrac{%d}{%d}=%d\\).' % (N, d, n, est), '\\(%d\\cdot\\dfrac{%d}{%d}=%d\\).' % (N, d, n, est))

def b32_traffic(r, lv):
    n = PICK(r, [20, 30, 40, 50, 60]); k = r.randint(n // 10, n // 2); N = PICK(r, [100, 200, 300, 120, 180, 240])
    est = F(N * k, n)
    if est.denominator != 1: raise AssertionError
    return Q('On %d school days, a road had traffic jams on %d days. Estimate the number of days with traffic jams in %d school days.' % (n, k, N),
             'Trong %d ngày đi học, một tuyến đường bị tắc %d ngày. Hãy ước lượng số ngày tắc đường trong %d ngày đi học.' % (n, k, N),
             str(est), [str(x) for x in dict.fromkeys([k * 2, int(est) + k, N - int(est), int(est) - 5]) if x != est and x > 0][:3],
             '\\(%d\\cdot\\dfrac{%d}{%d}=%d\\).' % (N, k, n, est), '\\(%d\\cdot\\dfrac{%d}{%d}=%d\\).' % (N, k, n, est))

def b32_dice(r, lv):
    n = PICK(r, [100, 200, 50]); k = r.randint(10, 25) * n // 100; m = PICK(r, [100, 120, 150, 200, 300])
    est = F(m * k, n)
    if est.denominator != 1: raise AssertionError
    return Q('Two dice were rolled %d times; a total of 7 appeared %d times. Predict how many times a total of 7 will appear in the next %d rolls.' % (n, k, m),
             'Gieo hai con xúc xắc %d lần thì có %d lần tổng số chấm bằng 7. Dự đoán trong %d lần gieo tiếp theo, tổng bằng 7 xuất hiện khoảng bao nhiêu lần.' % (n, k, m),
             str(est), [str(x) for x in dict.fromkeys([k, m // 6, int(est) + 6, m // 7]) if x != est and x > 0][:3],
             'Experimental probability \\(\\dfrac{%d}{%d}\\); \\(%d\\cdot\\dfrac{%d}{%d}=%d\\).' % (k, n, m, k, n, est), 'Xác suất thực nghiệm \\(\\dfrac{%d}{%d}\\); \\(%d\\cdot\\dfrac{%d}{%d}=%d\\).' % (k, n, m, k, n, est))

def b32_compare(r, lv):
    n1, n2 = PICK(r, [10, 20, 30]), PICK(r, [500, 1000, 2000]); A, B = PICK(r, [('An', 'Nam'), ('Mai', 'Khoa'), ('Lan', 'Minh'), ('Chi', 'Linh')])
    return Q('A coin is tossed %d times by %s and %d times by %s. Whose experimental probability of heads is likely to be closer to \\(\\dfrac{1}{2}\\)?' % (n1, A, n2, B),
             '%s tung đồng xu %d lần, %s tung %d lần. Xác suất thực nghiệm của mặt ngửa của bạn nào nhiều khả năng gần \\(\\dfrac{1}{2}\\) hơn?' % (A, n1, B, n2),
             tx('%s’s, because of the larger number of trials' % B, 'Của %s, vì số lần thử nhiều hơn' % B),
             [tx('%s’s, because of the smaller number of trials' % A, 'Của %s, vì tung ít lần hơn' % A), tx('They are always equal', 'Luôn bằng nhau'), tx('Both are always exactly \\(\\dfrac{1}{2}\\)', 'Cả hai luôn đúng bằng \\(\\dfrac{1}{2}\\)')],
             'The larger the number of trials, the closer the experimental probability usually is to the probability.', 'Số lần thử càng lớn thì xác suất thực nghiệm càng gần xác suất của biến cố.')

def b32_table(r, lv):
    n = PICK(r, [60, 120]); f = [r.randint(n // 9, n // 4) for _ in range(5)]; f.append(n - sum(f))
    if f[-1] <= 0: raise AssertionError
    i = r.randrange(6); p = F(f[i], n)
    tab = '\\begin{array}{|c|c|c|c|c|c|c|}\\hline %s&1&2&3&4&5&6\\\\\\hline %s&' + '&'.join(map(str, f)) + '\\\\\\hline\\end{array}'
    return Q('A die was rolled %d times: \\(%s\\). What is the experimental probability of getting %d?' % (n, tab % ('\\text{Face}', '\\text{Times}'), i + 1),
             'Gieo một con xúc xắc %d lần: \\(%s\\). Xác suất thực nghiệm của biến cố ra mặt %d chấm là' % (n, tab % ('\\text{Mặt}', '\\text{Số lần}'), i + 1),
             fr(p), fopts(p, [F(1, 6), F(f[i], 100), F(f[(i + 1) % 6], n), F(f[i] + 1, n)])[1:],
             '\\(\\dfrac{%d}{%d}=%s\\).' % (f[i], n, fr(p)), '\\(\\dfrac{%d}{%d}=%s\\).' % (f[i], n, fr(p)))

TF32 = [('Experimental probability = number of times the event occurs ÷ number of trials.', 'Xác suất thực nghiệm = số lần biến cố xảy ra : số lần thử.', True),
        ('With many trials, the experimental probability is close to the probability of the event.', 'Khi số lần thử lớn, xác suất thực nghiệm gần với xác suất của biến cố.', True),
        ('If a coin shows heads 6 times in 10 tosses, the probability of heads is exactly 0.6.', 'Nếu tung đồng xu 10 lần có 6 lần ngửa thì xác suất ra mặt ngửa đúng bằng 0,6.', False),
        ('The experimental probability is always equal to the probability of the event.', 'Xác suất thực nghiệm luôn bằng xác suất của biến cố.', False)]

def b32_tf_rule(r, lv):
    e, v, a = PICK(r, TF32)
    return dict(en=e, vi=v, ans=a, ee='Experimental probability is an estimate; it gets closer to the probability as the number of trials grows.', ev='Xác suất thực nghiệm là một ước lượng; số lần thử càng lớn thì càng gần xác suất.')

def b32_tf(r, lv):
    n = PICK(r, [20, 40, 50, 100]); k = r.randint(n // 5, n * 4 // 5); ok = r.random() < .5; c = F(k, n) if ok else F(n - k, n)
    if F(k, n) == F(n - k, n): ok = True
    return dict(en='A basketball player scored %d times in %d shots. The experimental probability of scoring is \\(%s\\).' % (k, n, fr(c)),
                vi='Một cầu thủ ném trúng %d lần trong %d lần ném. Xác suất thực nghiệm của biến cố ném trúng là \\(%s\\).' % (k, n, fr(c)), ans=ok,
                ee='\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, fr(F(k, n))), ev='\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, fr(F(k, n))))

def b32_short(r, lv):
    q = b32_defect(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b32_short_exp(r, lv):
    n = PICK(r, [20, 25, 40, 50]); k = r.randint(n // 5, n * 4 // 5); p = F(k, n)
    return dict(en='A coin was tossed %d times and landed heads %d times. Write the experimental probability of heads as a decimal.' % (n, k),
                vi='Tung một đồng xu %d lần, có %d lần mặt ngửa. Viết xác suất thực nghiệm của mặt ngửa dưới dạng số thập phân.' % (n, k),
                key=num(p), ee='\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, num(p)), ev='\\(\\dfrac{%d}{%d}=%s\\).' % (k, n, vn(p)))

L32_GROUPS = [[('mcq', b32_exp), ('mcq', b32_compare), ('mcq', b32_table)], [('tf', b32_tf), ('tf', b32_tf_rule)], [('short', b32_short), ('short', b32_short_exp)],
              [('mcq', b32_exp), ('mcq', b32_table), ('mcq', b32_exp)], [('mcq', b32_compare), ('mcq', b32_table), ('mcq', b32_exp)],
              [('mcq', b32_defect), ('mcq', b32_traffic), ('mcq', b32_defect)], [('mcq', b32_dice), ('mcq', b32_traffic), ('mcq', b32_dice)]]
