# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 7 (KNTT) – Chương VIII. Làm quen với biến cố và xác suất của biến cố (Bài 29–30).
Bám theo TLTA Toán 7 (2026), Lesson 29–30: biến cố chắc chắn / không thể / ngẫu nhiên; xác suất 0, 1;
k biến cố đồng khả năng (luôn có một biến cố xảy ra) thì mỗi biến cố có xác suất 1/k."""
from fractions import Fraction as F
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK, num, vn
from sp_g7 import NAMES, Q4, _en_dot, FR

KIND = dict(cert=('certain', 'chắc chắn'), imp=('impossible', 'không thể'), rand=('random', 'ngẫu nhiên'))
def kopt(k): return tx('%s %s event' % ('An' if k == 'imp' else 'A', KIND[k][0]), 'Biến cố %s' % KIND[k][1])

def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
def issq(n): return int(n ** .5) ** 2 == n

def _exp(r):
    """Một phép thử: (mô tả en, vi, tập kết quả, danh từ en, vi)."""
    k = PICK(r, ['die', 'cards', 'balls', 'wheel', 'dice2', 'spinner', 'clock', 'month', 'seat'])
    if k == 'spinner':
        n = PICK(r, [5, 6, 8, 10]); return ('A spinner has %d equal sectors numbered 1 to %d. The spinner is spun once.' % (n, n), 'Một vòng quay có %d ô bằng nhau đánh số từ 1 đến %d. Quay vòng quay một lần.' % (n, n), list(range(1, n + 1)), ('the number it stops on', 'số ở ô mũi tên dừng lại'))
    if k == 'clock':
        return ('A clock hand is spun and stops at one of the numbers 1 to 12.', 'Quay kim của một chiếc đồng hồ đồ chơi, kim dừng ở một trong các số từ 1 đến 12.', list(range(1, 13)), ('the number the hand points to', 'số mà kim chỉ vào'))
    if k == 'month':
        return ('A student is chosen at random from a class to tell the month of his or her birthday (a number from 1 to 12).', 'Chọn ngẫu nhiên một bạn trong lớp và hỏi tháng sinh (một số từ 1 đến 12).', list(range(1, 13)), ('the month', 'tháng sinh'))
    if k == 'seat':
        n = PICK(r, [20, 24, 30, 36]); return ('In a class of %d students with seat numbers 1 to %d, one seat number is drawn for a prize.' % (n, n), 'Một lớp có %d học sinh, số ghế từ 1 đến %d; rút thăm một số ghế để trao quà.' % (n, n), list(range(1, n + 1)), ('the seat number', 'số ghế rút được'))
    if k == 'die': return ('A fair die is rolled once.', 'Gieo một con xúc xắc cân đối một lần.', list(range(1, 7)), ('the number shown', 'số chấm xuất hiện'))
    if k == 'dice2': return ('Two fair dice are rolled.', 'Gieo đồng thời hai con xúc xắc cân đối.', list(range(2, 13)), ('the sum of the two numbers shown', 'tổng số chấm trên hai con xúc xắc'))
    if k == 'cards':
        s = sorted(r.sample(range(1, 21), r.randint(4, 6)))
        return ('A box contains cards numbered %s. One card is drawn at random.' % ', '.join(map(str, s)), 'Một hộp có các thẻ ghi số %s. Rút ngẫu nhiên một thẻ.' % '; '.join(map(str, s)), s, ('the number drawn', 'số ghi trên thẻ rút được'))
    if k == 'balls':
        m = r.randint(2, 6); s = [m * i for i in range(1, r.randint(5, 7))]
        return ('A bag contains balls numbered %s. One ball is chosen at random.' % ', '.join(map(str, s)), 'Một túi có các quả bóng ghi số %s. Lấy ngẫu nhiên một quả bóng.' % '; '.join(map(str, s)), s, ('the number on the ball', 'số ghi trên quả bóng'))
    s = [100, 200, 300, 400, 500, 1000]
    return ('A lucky wheel has sectors labelled 100, 200, 300, 400, 500 and 1 000 points. The wheel is spun once.', 'Một vòng quay may mắn có các ô 100, 200, 300, 400, 500 và 1 000 điểm. Quay vòng quay một lần.', s, ('the score', 'số điểm'))

def _preds(r, S):
    """Các mệnh đề về kết quả: (en, vi, hàm)."""
    a = r.randint(max(0, min(S) - 2), max(S) + 2); m = r.randint(2, 7)
    if max(S) >= 100: a = r.randint(0, 22) * 50
    return [('greater than %d' % a, 'lớn hơn %d' % a, lambda x: x > a), ('less than %d' % a, 'nhỏ hơn %d' % a, lambda x: x < a),
            ('at least %d' % a, 'lớn hơn hoặc bằng %d' % a, lambda x: x >= a), ('divisible by %d' % m, 'chia hết cho %d' % m, lambda x: x % m == 0),
            ('a prime number', 'là số nguyên tố', isprime), ('an even number', 'là số chẵn', lambda x: x % 2 == 0), ('a perfect square', 'là số chính phương', issq),
            ('equal to %d' % a, 'bằng %d' % a, lambda x: x == a)]

def kind_of(S, f):
    n = sum(1 for x in S if f(x)); return 'cert' if n == len(S) else 'imp' if n == 0 else 'rand'

def _event(r):
    e = _exp(r); ps = [p for p in _preds(r, e[2]) if p[2] is not None]; p = PICK(r, ps)
    return e, p, kind_of(e[2], p[2])

def _is(p, lang): return 'is ' + p[0] if lang == 0 else p[1]

def b29_classify(r, lv):
    e, p, k = _event(r)
    ok = [x for x in e[2] if p[2](x)]
    return Q4('%s Classify the event “%s %s”.' % (e[0], e[3][0][0].upper() + e[3][0][1:], _is(p, 0)), '%s Phân loại biến cố “%s %s”.' % (e[1], e[3][1][0].upper() + e[3][1][1:], p[1]),
              kopt(k), [kopt(x) for x in KIND if x != k] + [tx('It cannot be classified', 'Không phân loại được')],
              {'cert': 'It occurs for every outcome.', 'imp': 'It never occurs.', 'rand': 'It occurs for some outcomes (%s) but not for others.' % ', '.join(map(str, ok))}[k],
              {'cert': 'Biến cố xảy ra với mọi kết quả.', 'imp': 'Biến cố không bao giờ xảy ra.', 'rand': 'Biến cố xảy ra với một số kết quả (%s) nhưng không xảy ra với các kết quả khác.' % '; '.join(map(str, ok))}[k])

def b29_which(r, lv):
    e = _exp(r); S = e[2]; want = PICK(r, ['cert', 'imp'])
    ps = [p for p in _preds(r, S) if p[2] is not None]; r.shuffle(ps)
    good = [p for p in ps if kind_of(S, p[2]) == want]; other = [p for p in ps if kind_of(S, p[2]) != want]
    if not good or len(other) < 3: raise AssertionError
    g = good[0]; fmt = lambda p: tx('%s %s' % (e[3][0][0].upper() + e[3][0][1:], _is(p, 0)), '%s %s' % (e[3][1][0].upper() + e[3][1][1:], p[1]))
    return Q4('%s Which event is %s?' % (e[0], KIND[want][0]), '%s Biến cố nào là biến cố %s?' % (e[1], KIND[want][1]), fmt(g), [fmt(p) for p in other],
              'Check the event against every possible outcome: %s.' % ', '.join(map(str, S)), 'Kiểm tra biến cố với mọi kết quả có thể: %s.' % '; '.join(map(str, S)))

def b29_outcomes(r, lv):
    e, p, k = _event(r)
    if k != 'rand': raise AssertionError
    ok = [x for x in e[2] if p[2](x)]; S = e[2]
    def L(xs): return '\\(%s\\)' % ', '.join(map(str, xs))
    bads = [[x for x in S if not p[2](x)], ok[:-1] if len(ok) > 1 else ok + [x for x in S if x not in ok][:1], S]
    return Q4('%s Which outcomes make the event “%s %s” occur?' % (e[0], e[3][0], _is(p, 0)), '%s Những kết quả nào làm cho biến cố “%s %s” xảy ra?' % (e[1], e[3][1], p[1]),
              tx(L(ok), L(ok).replace(', ', '; ')), [tx(L(b), L(b).replace(', ', '; ')) for b in bads if b and b != ok],
              'Check each outcome: %s.' % ', '.join(map(str, ok)), 'Kiểm tra từng kết quả: %s.' % '; '.join(map(str, ok)))

WORDS = [('MATH', 'MATH'), ('PLANET', 'PLANET'), ('NUMBER', 'NUMBER'), ('TRIANGLE', 'TRIANGLE'), ('SQUARE', 'SQUARE'), ('VIETNAM', 'VIETNAM'), ('HANOI', 'HANOI')]
def b29_letters(r, lv):
    w = PICK(r, WORDS)[0]; L = list(w); vow = [c for c in L if c in 'AEIOU']
    ev = PICK(r, [('a vowel', 'là một nguyên âm (A, E, I, O, U)', lambda c: c in 'AEIOU'), ('a consonant', 'là một phụ âm', lambda c: c not in 'AEIOU'),
                  ('the letter %s' % L[0], 'là chữ %s' % L[0], lambda c: c == L[0]), ('the letter Z', 'là chữ Z', lambda c: c == 'Z'), ('one of the letters of %s' % w, 'là một chữ cái của từ %s' % w, lambda c: True)])
    k = kind_of(L, ev[2])
    return Q4('Each letter of the word “%s” is written on a card (%d cards). One card is drawn at random. Classify the event “the letter drawn is %s”.' % (w, len(L), ev[0]),
              'Mỗi chữ cái của từ “%s” được viết trên một tấm thẻ (%d thẻ). Rút ngẫu nhiên một thẻ. Phân loại biến cố “chữ cái rút được %s”.' % (w, len(L), ev[1]),
              kopt(k), [kopt(x) for x in KIND if x != k] + [tx('It cannot be classified', 'Không phân loại được')],
              'Check every card: %s.' % ', '.join(L), 'Kiểm tra từng thẻ: %s.' % ', '.join(L))

def b29_life(r, lv):
    it = PICK(r, [(('Tomorrow the Sun rises in the east.', 'Ngày mai Mặt Trời mọc ở hướng đông.'), 'cert'), (('Water boils at 100 °C at normal pressure.', 'Ở áp suất bình thường, nước sôi ở 100 °C.'), 'cert'),
                  (('A fair die shows 0 dots.', 'Gieo xúc xắc được mặt 0 chấm.'), 'imp'), (('February of next year has 31 days.', 'Tháng Hai năm sau có 31 ngày.'), 'imp'), (('A person is 3 m tall.', 'Một người cao 3 m.'), 'imp'),
                  (('It rains in Quang Ngai tomorrow.', 'Ngày mai trời mưa ở Quảng Ngãi.'), 'rand'), (('The next car passing the school gate is white.', 'Chiếc ô tô tiếp theo đi qua cổng trường có màu trắng.'), 'rand'),
                  (('Your class team wins the next football match.', 'Đội bóng lớp em thắng trận đấu tới.'), 'rand'), (('The first student to arrive at school tomorrow is a girl.', 'Bạn đến trường đầu tiên vào ngày mai là một bạn nữ.'), 'rand'),
                  (('The sum of two even numbers is even.', 'Tổng hai số chẵn là một số chẵn.'), 'cert'), (('Next Monday comes right after next Sunday.', 'Thứ Hai tuần sau đến ngay sau Chủ nhật tuần sau.'), 'cert')])
    (e, k) = it; nm = PICK(r, NAMES)
    return Q4('%s lists some events. Classify the event: “%s”' % (nm, e[0]), 'Bạn %s liệt kê một số biến cố. Phân loại biến cố: “%s”' % (nm, e[1]), kopt(k), [kopt(x) for x in KIND if x != k] + [tx('It cannot be classified', 'Không phân loại được')],
              {'cert': 'It always happens.', 'imp': 'It can never happen.', 'rand': 'We cannot know in advance.'}[k], {'cert': 'Luôn xảy ra.', 'imp': 'Không bao giờ xảy ra.', 'rand': 'Không biết trước được.'}[k])

GAMES = [(('An wins if the die shows an even number; Binh wins if it shows an odd number.', 'An thắng nếu xúc xắc ra số chẵn; Bình thắng nếu ra số lẻ.'), True, (3, 3)),
         (('An wins if the die shows 1 or 2; Binh wins otherwise.', 'An thắng nếu xúc xắc ra 1 hoặc 2 chấm; ngược lại Bình thắng.'), False, (2, 4)),
         (('An wins if the die shows a prime number; Binh wins otherwise.', 'An thắng nếu xúc xắc ra số nguyên tố; ngược lại Bình thắng.'), True, (3, 3)),
         (('An wins if the die shows a number greater than 4; Binh wins otherwise.', 'An thắng nếu xúc xắc ra số lớn hơn 4; ngược lại Bình thắng.'), False, (2, 4)),
         (('An wins if the die shows a number less than 4; Binh wins otherwise.', 'An thắng nếu xúc xắc ra số nhỏ hơn 4; ngược lại Bình thắng.'), True, (3, 3)),
         (('An wins if the die shows a multiple of 3; Binh wins otherwise.', 'An thắng nếu xúc xắc ra số chia hết cho 3; ngược lại Bình thắng.'), False, (2, 4)),
         (('An wins if the coin lands heads; Binh wins if it lands tails.', 'An thắng nếu đồng xu ra mặt sấp; Bình thắng nếu ra mặt ngửa.'), True, (1, 1))]

def b29_fair(r, lv):
    (g, fair, (a, b)) = PICK(r, GAMES); n1, n2 = r.sample(NAMES, 2)
    ge, gv = g[0].replace('An', n1).replace('Binh', n2), g[1].replace('An', n1).replace('Bình', n2)
    good = tx('Fair: both players have the same number of winning outcomes', 'Công bằng: hai bạn có số kết quả thắng bằng nhau') if fair else tx('Not fair: %s has fewer winning outcomes' % n1, 'Không công bằng: bạn %s có ít kết quả thắng hơn' % n1)
    bads = [tx('Fair: both players have the same number of winning outcomes', 'Công bằng: hai bạn có số kết quả thắng bằng nhau'), tx('Not fair: %s has fewer winning outcomes' % n1, 'Không công bằng: bạn %s có ít kết quả thắng hơn' % n1),
            tx('Not fair: %s has fewer winning outcomes' % n2, 'Không công bằng: bạn %s có ít kết quả thắng hơn' % n2), tx('It cannot be decided before playing', 'Không thể biết trước khi chơi')]
    return Q4('%s plays a game with %s. %s Is the game fair?' % (n1, n2, ge), 'Bạn %s chơi trò chơi với bạn %s. %s Trò chơi có công bằng không?' % (n1, n2, gv), good, [b for b in bads if b != good],
              '%s has %d winning outcome(s), %s has %d.' % (n1, a, n2, b), 'Bạn %s có %d kết quả thắng, bạn %s có %d.' % (n1, a, n2, b))

TF29 = [('When a die is rolled, “the number shown is less than 7” is a certain event.', 'Gieo một con xúc xắc, biến cố “số chấm xuất hiện nhỏ hơn 7” là biến cố chắc chắn.', True),
        ('When a die is rolled, “the number shown is 7” is a random event.', 'Gieo một con xúc xắc, biến cố “xuất hiện mặt 7 chấm” là biến cố ngẫu nhiên.', False),
        ('A random event may or may not occur.', 'Biến cố ngẫu nhiên có thể xảy ra hoặc không xảy ra.', True),
        ('An impossible event always occurs.', 'Biến cố không thể luôn xảy ra.', False),
        ('“The Sun rises in the east tomorrow” is a certain event.', '“Ngày mai Mặt Trời mọc ở hướng đông” là biến cố chắc chắn.', True),
        ('When a coin is tossed, “the coin lands heads” is a certain event.', 'Tung một đồng xu, biến cố “đồng xu ra mặt sấp” là biến cố chắc chắn.', False)]

def TFQ(lst):
    def f(r, lv):
        e, v, a = PICK(r, lst)
        return dict(en=e, vi=v, ans=a, ee='Recall the meaning of certain, impossible and random events.', ev='Nhớ lại khái niệm biến cố chắc chắn, không thể, ngẫu nhiên.')
    f.__name__ = 'tf_list'; return f

def b29_tf_calc(r, lv):
    e, p, k = _event(r); c = PICK(r, list(KIND)); ok = c == k
    return dict(en='%s “%s %s” is %s event.' % (e[0], e[3][0][0].upper() + e[3][0][1:], _is(p, 0), {'cert': 'a certain', 'imp': 'an impossible', 'rand': 'a random'}[c]),
                vi='%s “%s %s” là biến cố %s.' % (e[1], e[3][1][0].upper() + e[3][1][1:], p[1], KIND[c][1]), ans=ok,
                ee='The event is %s.' % KIND[k][0], ev='Đây là biến cố %s.' % KIND[k][1])

def b29_short(r, lv):
    e, p, k = _event(r); n = sum(1 for x in e[2] if p[2](x))
    if e[2] == list(range(2, 13)): raise AssertionError
    return dict(en='%s How many of the possible outcomes make the event “%s %s” occur?' % (e[0], e[3][0], _is(p, 0)), vi='%s Có bao nhiêu kết quả có thể làm cho biến cố “%s %s” xảy ra?' % (e[1], e[3][1], p[1]),
                key=str(n), ee='%d outcome(s).' % n, ev='%d kết quả.' % n)

def b29_short2(r, lv):
    q = b29_short(r, lv); q['en'] = q['en'].replace('How many of the possible outcomes', 'How many outcomes (out of all possible outcomes)'); return q

L29_GROUPS = [[('mcq', b29_classify), ('mcq', b29_life), ('mcq', b29_letters)], [('tf', TFQ(TF29)), ('tf', b29_tf_calc)], [('short', b29_short), ('short', b29_short)],
              [('mcq', b29_classify), ('mcq', b29_which), ('mcq', b29_classify)], [('mcq', b29_outcomes), ('mcq', b29_classify), ('mcq', b29_which)],
              [('mcq', b29_outcomes), ('mcq', b29_which), ('mcq', b29_fair)], [('mcq', b29_fair), ('mcq', b29_outcomes), ('mcq', b29_fair)]]

# =====================================================================================================
# BÀI 30. LÀM QUEN VỚI XÁC SUẤT CỦA BIẾN CỐ
# =====================================================================================================
def pfmt(p): return FR(p)
def popts(p, extra=()):
    out = [pfmt(x) for x in list(extra)]
    return pfmt(p), out

def b30_ci(r, lv):
    e, p, k = _event(r)
    if k == 'rand': raise AssertionError
    v = F(1) if k == 'cert' else F(0)
    return Q4('%s What is the probability of the event “%s %s”?' % (e[0], e[3][0], _is(p, 0)), '%s Xác suất của biến cố “%s %s” bằng bao nhiêu?' % (e[1], e[3][1], p[1]),
              pfmt(v), [pfmt(x) for x in [1 - v, F(1, 2), F(1, len(e[2]))]],
              'The event is %s, so its probability is \\(%s\\).' % (KIND[k][0], pfmt(v)), 'Đây là biến cố %s nên xác suất bằng \\(%s\\).' % (KIND[k][1], pfmt(v)))

def _equal(r):
    k = PICK(r, ['die', 'coin', 'doors', 'slips', 'cards', 'spinner', 'week', 'month', 'letters', 'twocoins', 'guess', 'team', 'pens'])
    if k == 'week':
        d = PICK(r, [('Monday', 'thứ Hai'), ('Wednesday', 'thứ Tư'), ('Saturday', 'thứ Bảy'), ('Sunday', 'Chủ nhật')])
        return ('A teacher chooses one day of next week at random (all 7 days equally likely) for a picnic. What is the probability that it is %s?' % d[0], 'Cô giáo chọn ngẫu nhiên một ngày trong tuần tới (7 ngày đồng khả năng) để đi dã ngoại. Xác suất ngày được chọn là %s là bao nhiêu?' % d[1], 7, ('7 days', '7 ngày'))
    if k == 'month':
        m = r.randint(1, 12); return ('One of the 12 months is drawn at random for a school festival (all months equally likely). What is the probability that month %d is drawn?' % m, 'Rút thăm ngẫu nhiên một trong 12 tháng để tổ chức hội trại (các tháng đồng khả năng). Xác suất rút được tháng %d là bao nhiêu?' % m, 12, ('12 months', '12 tháng'))
    if k == 'letters':
        w = PICK(r, ['MATH', 'PLANET', 'NUMBER', 'SQUARE', 'CLOUD']); c = PICK(r, list(w))
        return ('Each letter of the word “%s” is written on an identical card. One card is drawn at random. What is the probability of drawing the letter %s?' % (w, c), 'Mỗi chữ cái của từ “%s” được viết trên một tấm thẻ giống nhau. Rút ngẫu nhiên một thẻ. Xác suất rút được chữ %s là bao nhiêu?' % (w, c), len(w), ('%d different letters' % len(w), '%d chữ cái khác nhau' % len(w)))
    if k == 'twocoins':
        s = PICK(r, [('both coins land heads', 'cả hai đồng xu đều sấp'), ('both coins land tails', 'cả hai đồng xu đều ngửa'), ('the first lands heads and the second tails', 'đồng thứ nhất sấp, đồng thứ hai ngửa')])
        return ('Two fair coins are tossed. The four outcomes (heads–heads, heads–tails, tails–heads, tails–tails) are equally likely. What is the probability that %s?' % s[0], 'Tung hai đồng xu cân đối. Bốn kết quả (sấp–sấp, sấp–ngửa, ngửa–sấp, ngửa–ngửa) đồng khả năng. Xác suất %s là bao nhiêu?' % s[1], 4, ('4 outcomes', '4 kết quả'))
    if k == 'guess':
        n = PICK(r, [4, 5]); return ('A multiple-choice question has %d options and exactly one is correct. A student guesses at random. What is the probability of guessing correctly?' % n, 'Một câu hỏi trắc nghiệm có %d phương án, chỉ một phương án đúng. Một bạn chọn ngẫu nhiên. Xác suất chọn đúng là bao nhiêu?' % n, n, ('%d options' % n, '%d phương án' % n))
    if k == 'team':
        n = PICK(r, [3, 4, 6, 8]); c = cls_ = '7%s' % PICK(r, 'ABC'); return ('%d classes, including %s, draw lots to decide which class performs first (equally likely). What is the probability that class %s performs first?' % (n, c, c), '%d lớp, trong đó có lớp %s, bốc thăm chọn lớp biểu diễn đầu tiên (đồng khả năng). Xác suất lớp %s biểu diễn đầu tiên là bao nhiêu?' % (n, c, c), n, ('%d classes' % n, '%d lớp' % n))
    if k == 'pens':
        cs = PICK(r, [(('red', 'blue', 'black'), ('đỏ', 'xanh', 'đen')), (('red', 'blue', 'green', 'black', 'purple'), ('đỏ', 'xanh dương', 'xanh lá', 'đen', 'tím'))]); i = r.randrange(len(cs[0]))
        return ('A pencil case contains %d identical pens of different colors: %s. One pen is taken out without looking. What is the probability that it is %s?' % (len(cs[0]), ', '.join(cs[0]), cs[0][i]), 'Hộp bút có %d chiếc bút giống nhau, mỗi chiếc một màu: %s. Lấy ra một chiếc mà không nhìn. Xác suất lấy được bút màu %s là bao nhiêu?' % (len(cs[0]), ', '.join(cs[1]), cs[1][i]), len(cs[0]), ('%d pens' % len(cs[0]), '%d chiếc bút' % len(cs[0])))
    if k == 'die':
        f = r.randint(1, 6); return ('A fair die is rolled once. What is the probability that it shows %d?' % f, 'Gieo một con xúc xắc cân đối một lần. Xác suất xuất hiện mặt %d chấm là bao nhiêu?' % f, 6, ('six faces', 'sáu mặt'))
    if k == 'coin':
        s = PICK(r, [('heads', 'sấp'), ('tails', 'ngửa')]); return ('A fair coin is tossed once. What is the probability that it lands %s?' % s[0], 'Tung một đồng xu cân đối một lần. Xác suất đồng xu xuất hiện mặt %s là bao nhiêu?' % s[1], 2, ('two faces', 'hai mặt'))
    if k == 'doors':
        n = r.randint(3, 6); return ('A game has %d identical doors; exactly one hides a prize. A player chooses a door at random. What is the probability of choosing the prize door?' % n,
                                     'Một trò chơi có %d cánh cửa giống nhau, chỉ một cửa có quà. Người chơi chọn ngẫu nhiên một cửa. Xác suất chọn được cửa có quà là bao nhiêu?' % n, n, ('%d doors' % n, '%d cửa' % n))
    if k == 'slips':
        n = PICK(r, [5, 8, 10, 12, 20, 25]); w = r.randint(1, n); return ('%d identical slips numbered 1 to %d are put in a box. One slip is drawn at random. What is the probability of drawing the slip numbered %d?' % (n, n, w),
                                     'Có %d lá phiếu giống nhau đánh số từ 1 đến %d trong một hộp. Rút ngẫu nhiên một phiếu. Xác suất rút được phiếu số %d là bao nhiêu?' % (n, n, w), n, ('%d slips' % n, '%d phiếu' % n))
    if k == 'cards':
        c = PICK(r, [('red, blue, green and yellow', 'đỏ, xanh dương, xanh lá, vàng', 4, ('blue', 'xanh dương')), ('red, white and black', 'đỏ, trắng, đen', 3, ('white', 'trắng')), ('red, orange, yellow, green and purple', 'đỏ, cam, vàng, xanh lá, tím', 5, ('purple', 'tím'))])
        n = r.randint(2, 6)
        return ('A bag contains %d %s balls of each color: %s (same size). One ball is drawn at random. What is the probability that it is %s?' % (n, 'identical', c[0], c[3][0]),
                'Một túi có %d quả bóng mỗi màu: %s (cùng kích thước). Lấy ngẫu nhiên một quả. Xác suất lấy được bóng màu %s là bao nhiêu?' % (n, c[1], c[3][1]), c[2], ('%d colors with the same number of balls' % c[2], '%d màu có số bóng bằng nhau' % c[2]))
    n = PICK(r, [4, 5, 6, 8]); return ('A spinner is divided into %d equal sectors numbered 1 to %d. What is the probability that it stops on 1?' % (n, n), 'Một vòng quay chia thành %d hình quạt bằng nhau đánh số 1 đến %d. Xác suất mũi tên dừng ở ô số 1 là bao nhiêu?' % (n, n), n, ('%d equal sectors' % n, '%d hình quạt bằng nhau' % n))

def b30_equal(r, lv):
    en, vi, n, why = _equal(r); v = F(1, n)
    return Q4(en, vi, pfmt(v), [pfmt(x) for x in [F(n), F(n - 1, n), F(1, n + 1), F(1, 2) if n != 2 else F(1, 4), F(0)]],
              'There are %s, all equally likely, so the probability is \\(%s\\).' % (why[0], pfmt(v)), 'Có %s đồng khả năng nên xác suất bằng \\(%s\\).' % (why[1], pfmt(v)))

def b30_pct(r, lv):
    n = PICK(r, [2, 4, 5, 10, 20, 25]); v = F(1, n); c = PICK(r, ['dec', 'pct'])
    good = (vn(v) if c == 'dec' else '%s\\%%' % vn(v * 100)); bads = [vn(F(n, 100)) if c == 'dec' else '%d\\%%' % n, vn(v * 10) if c == 'dec' else '%s\\%%' % vn(v * 10), vn(1 - v) if c == 'dec' else '%s\\%%' % vn((1 - v) * 100)]
    return Q4('There are %d equally likely outcomes and the event is exactly one of them. Write its probability as %s.' % (n, 'a decimal' if c == 'dec' else 'a percentage'),
              'Có %d kết quả đồng khả năng và biến cố ứng với đúng một kết quả. Viết xác suất của biến cố dưới dạng %s.' % (n, 'số thập phân' if c == 'dec' else 'tỉ số phần trăm'),
              good, bads, '\\(\\dfrac{1}{%d}=%s\\).' % (n, num(v) if c == 'dec' else num(v * 100) + '\\%'), '\\(\\dfrac{1}{%d}=%s\\).' % (n, vn(v) if c == 'dec' else vn(v * 100) + '\\%'))

def b30_compare(r, lv):
    w = r.randint(35, 65); d = r.randint(5, 20); l = 100 - w - d; A, B = r.sample(['Team A', 'Team B', 'Team C', 'Team D'], 2)
    if l <= 0 or l == w: raise AssertionError
    VT = lambda t: t.replace('Team', 'đội')
    return Q4('Before a match between %s and %s, experts estimate %s has a %d%% chance of winning, a %d%% chance of a draw and a %d%% chance of losing. Which team has the greater chance of winning?' % (A, B, A, w, d, l),
              'Trước trận đấu giữa %s và %s, các chuyên gia dự đoán %s có %d%% khả năng thắng, %d%% khả năng hòa và %d%% khả năng thua. Đội nào có khả năng thắng cao hơn?' % (VT(A), VT(B), VT(A), w, d, l),
              tx(A if w > l else B, VT(A if w > l else B)), [tx(A if w < l else B, VT(A if w < l else B)), tx('Both teams have the same chance', 'Hai đội có khả năng như nhau'), tx('It cannot be compared', 'Không so sánh được')],
              'If %s loses, %s wins: %s has %d%%, %s has %d%%.' % (A, B, A, w, B, l), 'Nếu %s thua thì %s thắng: %s có %d%%, %s có %d%%.' % (VT(A), VT(B), VT(A), w, VT(B), l))

def b30_parity(r, lv):
    k = PICK(r, [('even', 'chẵn'), ('odd', 'lẻ')]); n = PICK(r, [6, 8, 10, 12, 20])
    return Q4('%d identical cards numbered 1 to %d are shuffled and one is drawn at random. The events “the number is even” and “the number is odd” are equally likely. What is the probability that the number is %s?' % (n, n, k[0]),
              'Có %d tấm thẻ giống nhau đánh số từ 1 đến %d, rút ngẫu nhiên một thẻ. Hai biến cố “số trên thẻ là số chẵn” và “số trên thẻ là số lẻ” đồng khả năng. Xác suất số trên thẻ là số %s bằng bao nhiêu?' % (n, n, k[1]),
              pfmt(F(1, 2)), [pfmt(x) for x in [F(1, n), F(n // 2), F(1)]], 'Two equally likely events, one of which always occurs: each has probability \\(\\dfrac{1}{2}\\).', 'Hai biến cố đồng khả năng và luôn có một biến cố xảy ra: mỗi biến cố có xác suất \\(\\dfrac{1}{2}\\).')

def b30_likely(r, lv):
    n = r.randint(3, 6); w, b = r.sample(range(2, 10), 2)
    more = ('white', 'trắng') if w > b else ('black', 'đen')
    return Q4('A bag has %d white balls and %d black balls of the same size. One ball is drawn at random. Which statement is correct?' % (w, b), 'Một túi có %d quả bóng trắng và %d quả bóng đen cùng kích thước. Lấy ngẫu nhiên một quả. Khẳng định nào đúng?' % (w, b),
              tx('Drawing a %s ball is more likely' % more[0], 'Lấy được bóng %s có khả năng cao hơn' % more[1]),
              [tx('Drawing a %s ball is more likely' % ('black' if more[0] == 'white' else 'white'), 'Lấy được bóng %s có khả năng cao hơn' % ('đen' if more[1] == 'trắng' else 'trắng')),
               tx('Both colors are equally likely', 'Hai màu có khả năng như nhau'), tx('Drawing a red ball is a random event', 'Lấy được bóng đỏ là biến cố ngẫu nhiên')],
              'There are more %s balls (%d vs %d).' % (more[0], max(w, b), min(w, b)), 'Có nhiều bóng %s hơn (%d so với %d).' % (more[1], max(w, b), min(w, b)))

def b30_weather(r, lv):
    p = PICK(r, [10, 20, 25, 30, 40, 60, 65, 70, 75, 80, 90]); city = PICK(r, [('Quang Ngai', 'Quảng Ngãi'), ('Da Nang', 'Đà Nẵng'), ('Hue', 'Huế'), ('Ha Noi', 'Hà Nội'), ('Can Tho', 'Cần Thơ')])
    more = p > 50
    return Q4('The weather forecast says there is a %d%% chance of rain in %s tomorrow. Which statement is correct?' % (p, city[0]), 'Dự báo thời tiết cho biết khả năng có mưa ở %s ngày mai là %d%%. Khẳng định nào đúng?' % (city[1], p),
              tx('Rain is %s likely than no rain' % ('more' if more else 'less'), 'Có mưa có khả năng xảy ra %s không mưa' % ('cao hơn' if more else 'thấp hơn')),
              [tx('Rain is %s likely than no rain' % ('less' if more else 'more'), 'Có mưa có khả năng xảy ra %s không mưa' % ('thấp hơn' if more else 'cao hơn')), tx('It will certainly rain', 'Chắc chắn trời sẽ mưa'), tx('It certainly will not rain', 'Chắc chắn trời không mưa')],
              'The chance of no rain is \(100\%%-%d\%%=%d\%%\).' % (p, 100 - p), 'Khả năng không mưa là \(100\%%-%d\%%=%d\%%\).' % (p, 100 - p))

TF30 = [('The probability of a certain event is 1.', 'Xác suất của biến cố chắc chắn bằng 1.', True), ('The probability of an impossible event is 1.', 'Xác suất của biến cố không thể bằng 1.', False),
        ('The probability of an event is a number from 0 to 1.', 'Xác suất của một biến cố là một số từ 0 đến 1.', True),
        ('When a fair coin is tossed, “heads” and “tails” are equally likely.', 'Khi tung một đồng xu cân đối, hai biến cố “mặt sấp”, “mặt ngửa” đồng khả năng.', True),
        ('The probability that a fair die shows 6 is \\(\\dfrac{1}{2}\\).', 'Xác suất gieo xúc xắc cân đối ra mặt 6 chấm là \\(\\dfrac{1}{2}\\).', False),
        ('An event with a larger probability is more likely to occur.', 'Biến cố có xác suất lớn hơn thì có khả năng xảy ra cao hơn.', True)]

def b30_tf_calc(r, lv):
    en, vi, n, why = _equal(r); ok = r.random() < .5; v = F(1, n) if ok else PICK(r, [F(1, n + 1), F(n - 1, n), F(1, 2) if n != 2 else F(1, 3)])
    s = pfmt(v)
    return dict(en=en.replace('What is the probability', 'The probability').rstrip('?') + ' is \\(%s\\).' % s, vi=vi.replace('là bao nhiêu?', 'bằng \\(%s\\).' % s), ans=ok,
                ee='The probability is \\(\\dfrac{1}{%d}\\).' % n, ev='Xác suất bằng \\(\\dfrac{1}{%d}\\).' % n)

def b30_short(r, lv):
    en, vi, n, why = _equal(r)
    return dict(en=en + ' (enter a fraction such as 1/4)', vi=vi + ' (nhập phân số, ví dụ 1/4)', key='1/%d' % n, ee='\\(\\dfrac{1}{%d}\\).' % n, ev='\\(\\dfrac{1}{%d}\\).' % n)

L30_GROUPS = [[('mcq', b30_ci), ('mcq', b30_equal), ('mcq', b30_ci)], [('tf', TFQ(TF30)), ('tf', b30_tf_calc)], [('short', b30_short), ('short', b30_short)],
              [('mcq', b30_ci), ('mcq', b30_equal), ('mcq', b30_likely)], [('mcq', b30_equal), ('mcq', b30_pct), ('mcq', b30_equal)],
              [('mcq', b30_parity), ('mcq', b30_compare), ('mcq', b30_pct)], [('mcq', b30_compare), ('mcq', b30_weather), ('mcq', b30_parity)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
