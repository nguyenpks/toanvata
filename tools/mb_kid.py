# -*- coding: utf-8 -*-
"""Bộ soạn bài Tiểu học (lớp 1–5). Người soạn chỉ khai báo dữ liệu; js/kid-kit.js vẽ hình và chạy hoạt động.

    from mb_kid import *
    kid_lesson('g1-numbers-01', 1, ('Các số 0, 1, 2, 3, 4, 5', 'Numbers 0 to 5'), TOPIC, 'numbers-0-10/numbers-0-5', can=(...), steps=[...])

- Lời viết theo cặp (tiếng Việt, tiếng Anh). Mức 1 chỉ hiện tiếng Việt, Mức 2 hiện cả hai.
- Câu hỏi "Em thử sức": TEST([hàm sinh câu, ...]) – mỗi hàm là một câu; máy sinh 3 biến thể cho mỗi mức, không trùng giữa hai mức.
- Mọi câu có hình đếm được đều khai báo bằng số, nên hình và đáp án luôn khớp nhau. tests/test-kid.py đếm lại trên trang thật.
- Chuẩn hình: docs/CHUAN-HINH-TIEU-HOC.md. Tên đồ vật nằm ở OBJ; hình ở img/kid/."""
import json, os, random, re, zlib
from mb_lib import ROOT, model, ensure_vocab, _ver, _attr
import mb_model

NVI = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín', 'mười']
NEN = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
# mã hình: (tiếng Việt kèm loại từ, số ít, số nhiều)
OBJ = {
 'tangerine': ('quả cam', 'orange', 'oranges'), 'mango': ('quả xoài', 'mango', 'mangoes'), 'red-apple': ('quả táo', 'apple', 'apples'),
 'banana': ('quả chuối', 'banana', 'bananas'), 'strawberry': ('quả dâu', 'strawberry', 'strawberries'), 'carrot': ('củ cà rốt', 'carrot', 'carrots'),
 'egg': ('quả trứng', 'egg', 'eggs'), 'tropical-fish': ('con cá', 'fish', 'fish'), 'duck': ('con vịt', 'duck', 'ducks'),
 'front-facing-baby-chick': ('con gà con', 'chick', 'chicks'), 'rabbit': ('con thỏ', 'rabbit', 'rabbits'), 'cat': ('con mèo', 'cat', 'cats'),
 'dog': ('con chó', 'dog', 'dogs'), 'butterfly': ('con bướm', 'butterfly', 'butterflies'), 'lady-beetle': ('con bọ rùa', 'ladybug', 'ladybugs'),
 'turtle': ('con rùa', 'turtle', 'turtles'), 'snail': ('con ốc sên', 'snail', 'snails'), 'elephant': ('con voi', 'elephant', 'elephants'),
 'mouse': ('con chuột', 'mouse', 'mice'), 'pig': ('con lợn', 'pig', 'pigs'), 'cow': ('con bò', 'cow', 'cows'), 'rooster': ('con gà trống', 'rooster', 'roosters'),
 'tulip': ('bông hoa', 'flower', 'flowers'), 'soccer-ball': ('quả bóng', 'ball', 'balls'), 'balloon': ('quả bóng bay', 'balloon', 'balloons'),
 'kite': ('cái diều', 'kite', 'kites'), 'pencil': ('cái bút chì', 'pencil', 'pencils'), 'closed-book': ('quyển sách', 'book', 'books'),
 'backpack': ('cái cặp', 'backpack', 'backpacks'), 'spoon': ('cái thìa', 'spoon', 'spoons'), 'automobile': ('cái ô tô', 'car', 'cars'),
 'star': ('ngôi sao', 'star', 'stars'), 'umbrella': ('cái ô', 'umbrella', 'umbrellas'), 'candy': ('cái kẹo', 'candy', 'candies'),
 'cookie': ('cái bánh', 'cookie', 'cookies'), 'cupcake': ('cái bánh kem', 'cupcake', 'cupcakes'), 'teddy-bear': ('con gấu bông', 'teddy bear', 'teddy bears'),
}
FOOD = ['tangerine', 'mango', 'red-apple', 'banana', 'strawberry', 'carrot', 'egg', 'cookie', 'candy']
PETS = ['tropical-fish', 'duck', 'front-facing-baby-chick', 'rabbit', 'butterfly', 'lady-beetle', 'turtle']
TOYS = ['soccer-ball', 'balloon', 'kite', 'star', 'pencil', 'umbrella', 'tulip', 'automobile']
COUNT = FOOD + PETS + TOYS
vi = lambda k: OBJ[k][0]
noun = lambda k: OBJ[k][0].split(' ', 1)[1]                      # tên không có loại từ: "cam", "gà con"
en = lambda k, n=2: OBJ[k][1] if n == 1 else OBJ[k][2]
nv = lambda n, k: '%d %s' % (n, vi(k))
ne = lambda n, k: '%d %s' % (n, en(k, n))

# ---------------------------------------------------------------- Hình
def SET(k, n, **o): return dict(t='set', k=k, n=n, **o)
def MAT(k, n, **o): return dict(t='mat', k=k, n=n, **o)            # có khay
def TWO(k, a, b, k2=None, **o): return dict(t='two', k=k, a=a, b=b, **(dict(k2=k2) if k2 else {}), **o)
def TEN(a, b=0): return dict(t='ten', a=a, b=b)
def EX(s): return dict(t='ex', s=s)                              # "3 + ? = 5": dấu ? thành ô trống, [5] thành ô đã điền
def BOND(n, a, b, **o): return dict(t='bond', n=n, a=a, b=b, **o)
def CMP(k, a, k2, b): return dict(t='cmp', k=k, a=a, k2=k2, b=b)
def SHAPE(s, c='blue', r=0, **o): return dict(t='shape', s=s, c=c, r=r, **o)
def SOLID(s, c='blue', **o): return dict(t='solid', s=s, c=c, **o)
def OB(k, **o): return dict(t='obj', k=k, **o)
def LINE(*k): return dict(t='line', o=list(k))
def TABLE(top, under): return dict(t='table', top=top, under=under)
def COL(*o, **k): return dict(t='col', o=list(o), **k)
def ROW(*o, **k): return dict(t='row', o=list(o), **k)
def WHO(w, p): return dict(t='who', w=w, p=p)
def TXT(v, e=''): return dict(t='txt', s=[v, e])
def PUZ(v, d, **o): return dict(t='puz', v=v, d=d, **o)

# ---------------------------------------------------------------- Bước và hoạt động
STEP = {'warm': ('Khởi động', 'Warm up'), 'see': ('Khám phá', 'Explore'), 'name': ('Gọi tên', 'Say it'), 'play': ('Trò chơi', 'Play'),
        'test': ('Thử sức', 'Try it'), 'home': ('Ở nhà', 'At home'), 'note': ('Ghi nhớ', 'Remember'), 'card': ('Thẻ nhớ', 'Cards')}
def ST(k, *a): return dict(k=k, t=list(STEP[k]), a=list(a))
def SL(*r): return dict(t='slides', r=[dict(q=list(q), p=p) for q, p in r])
def CARD(cid, q, f, b=None, w=None): return dict(id=cid, q=list(q), f=f, b=b, w=list(w) if w else None)
def FLASH(*c): return dict(t='flash', c=[x for y in c for x in (y if isinstance(y, list) else [y])])
def WORDS(*w, **o): return dict(t='words', w=[dict(p=p, w=[a, b]) for p, a, b in w], **o)
def HOME(q, p, s=None): return dict(t='home', q=list(q), p=p, s=list(s) if s else None)
def CNT(k, n, **o): return dict(k=k, n=n, t=['Có %s.' % nv(n, k), 'There %s %s.' % ('is' if n == 1 else 'are', ne(n, k))], **o)
def TAKE(*r): return dict(t='take', r=[dict(k=k, n=n, w=list(OBJ[k])) for k, n in r])
def HOW(k): return ('Có mấy %s?' % vi(k), 'How many %s are there?' % en(k))

# ---------------------------------------------------------------- Sinh câu hỏi "Em thử sức"
_cur = {}
def TEST(gens, n=3, free=False):
    """gens: danh sách hàm f(r) -> câu hỏi. Mỗi câu có n biến thể cho Mức 1 và n biến thể khác cho Mức 2."""
    r = random.Random(zlib.crc32(('%s|%d' % (_cur['id'], _cur.setdefault('nt', 0))).encode())); _cur['nt'] += 1
    seen, out = set(), {1: [], 2: []}
    sig = lambda q: json.dumps([q['q'][0], q.get('p'), sorted(json.dumps(o, sort_keys=True) for o in q.get('o') or [])], ensure_ascii=False, sort_keys=True)
    for g in gens:
        vs, t = [], 0
        while len(vs) < 2 * n:
            t += 1
            if t > 4000: raise ValueError('%s: %s chỉ sinh được %d biến thể khác nhau' % (_cur['id'], getattr(g, '__name__', g), len(vs)))
            q = g(r); s = sig(q)
            if s in seen: continue
            seen.add(s); vs.append(check(q))
        out[1].append(vs[:n]); out[2].append(vs[n:])
    return dict(t='quiz', s=out, **(dict(free=1) if free else {}))

def check(q):
    """Kiểm tra ngay khi soạn: phương án khác nhau, đáp án nằm trong phương án, câu không quá dài."""
    k = q['k']
    if k in ('pick', 'multi'):
        o = [json.dumps(x, sort_keys=True, ensure_ascii=False) for x in q['o']]
        assert k == 'multi' or len(set(o)) == len(o), ('phương án trùng', q)
        assert (0 <= q['a'] < len(o)) if k == 'pick' else (q['a'] and max(q['a']) < len(o)), q
    if k == 'pad': assert 0 <= q['a'] < q.get('m', 11), q
    if k == 'order': assert len(set(q['o'])) == len(q['o']) and q['o'] != sorted(q['o'], reverse=bool(q.get('dn'))), q
    for s in re.split(r'[.?!]\s*', q['q'][0]): assert len(s.split()) <= 12, ('câu dài quá 12 tiếng', s)
    q['q'] = list(q['q'])
    if q.get('h'): q['h'] = list(q['h'])
    return q

def shuffled(r, o, right):
    o = list(o); r.shuffle(o); return o, o.index(right)
def pickq(r, q, p, o, right, h=None, **k):
    o, a = shuffled(r, o, right); return dict(k='pick', q=q, p=p, o=o, a=a, h=h, **k)
def padq(q, p, a, h=None, **k): return dict(k='pad', q=q, p=p, a=a, h=h, **k)
def near(r, n, lo, hi, m=3):
    """m số khác nhau quanh n (có n)."""
    s = [x for x in range(lo, hi + 1) if x != n]; s.sort(key=lambda x: (abs(x - n), r.random())); return [n] + s[:m - 1]

def q_count(lo, hi, ks=None):
    def f(r):
        k, n = r.choice(ks or COUNT), r.randint(lo, hi)
        return padq(HOW(k), MAT(k, n), n, ('Em chỉ vào từng vật và đếm.', 'Point to each one and count.'), hp=TEN(n))
    return f
def q_which(lo, hi, ks=None):
    def f(r):
        k, n = r.choice(ks or COUNT), r.randint(max(1, lo), hi)
        return pickq(r, ('Khay nào có %s?' % nv(n, k), 'Which one has %s?' % ne(n, k)), None, [SET(k, x, c=3) for x in near(r, n, max(1, lo - 1), hi)], SET(k, n, c=3))
    return f
def q_num(lo, hi):
    def f(r):
        k, n = r.choice(COUNT), r.randint(max(1, lo), hi)
        return pickq(r, ('Số nào đúng với hình?', 'Which number matches the picture?'), MAT(k, n), [str(x) for x in near(r, n, lo, hi)], str(n))
    return f
def q_miss(lo, hi, m=4):
    def f(r):
        a = r.randint(lo, hi - m + 1); s = list(range(a, a + m)); dn = r.random() < .35; i = r.randint(1, m - 2) if m > 3 else 1
        if dn: s.reverse()
        n = s[i]; t = [str(x) for x in s]; t[i] = '?'
        return padq(('Số nào còn thiếu?', 'Which number is missing?'), EX(' '.join(t)), n, ('Em đọc to dãy số nhé.', 'Read the numbers aloud.'))
    return f
def q_order(lo, hi, m=3, dn=None):
    def f(r):
        d = (r.random() < .4) if dn is None else dn
        while True:
            s = r.sample(range(lo, hi + 1), m)
            if s != sorted(s) and s != sorted(s, reverse=True): break
        q = ('Chạm các số từ lớn đến bé.', 'Tap from greatest to least.') if d else ('Chạm các số từ bé đến lớn.', 'Tap from least to greatest.')
        return dict(k='order', q=q, o=s, **(dict(dn=1) if d else {}))
    return f
PAIRS = [('rabbit', 'carrot'), ('duck', 'tropical-fish'), ('butterfly', 'tulip'), ('cat', 'soccer-ball'), ('front-facing-baby-chick', 'egg'), ('turtle', 'star'), ('candy', 'cupcake'), ('pencil', 'closed-book')]
def q_more(lo, hi):
    def f(r):
        x, y = r.choice(PAIRS); a, b = r.sample(range(lo, hi + 1), 2); more = r.random() < .5
        w = x if (a > b) == more else y
        return pickq(r, ('Bên nào %s hơn?' % ('nhiều' if more else 'ít'), 'Which has %s?' % ('more' if more else 'fewer')), TWO(x, a, b, y), [OB(x), OB(y)], OB(w), ('Em nối từng đôi rồi xem bên nào thừa.', 'Match them one by one.'), hp=CMP(x, a, y, b))
    return f
def q_same(lo, hi):
    def f(r):
        x, y = r.choice(PAIRS); n = r.randint(lo, hi)
        return pickq(r, ('Khay nào có số lượng bằng khay này?', 'Which one has the same number?'), MAT(x, n), [SET(y, m, c=3) for m in near(r, n, 1, hi + 1)], SET(y, n, c=3))
    return f
def q_sign(lo, hi):
    def f(r):
        a, b = r.randint(lo, hi), r.randint(lo, hi)
        if r.random() < .2: b = a
        s = '<' if a < b else '>' if a > b else '='
        return dict(k='pick', q=('Chọn dấu đúng.', 'Choose the correct sign.'), p=EX('%d ? %d' % (a, b)), o=['<', '=', '>'], a='<=>'.index(s), h=('Đầu nhọn của dấu chỉ vào số bé hơn.', 'The point faces the smaller number.'), hp=ROW(TEN(a), TEN(b)))
    return f
def q_ext(lo, hi, m=3):
    def f(r):
        s = r.sample(range(lo, hi + 1), m); g = r.random() < .5; n = max(s) if g else min(s)
        return pickq(r, ('Số nào %s nhất?' % ('lớn' if g else 'bé'), 'Which number is the %s?' % ('greatest' if g else 'least')), None, [str(x) for x in s], str(n), ('Em nghĩ xem đếm số nào sau cùng.', 'Which number comes last when you count?') if g else ('Em nghĩ xem đếm số nào trước.', 'Which number comes first when you count?'))
    return f
def q_bond(lo, hi):
    def f(r):
        n = r.randint(lo, hi); a = r.randint(1, n - 1); b = n - a; w = r.choice('nab')
        d = dict(n=n, a=a, b=b); x = d[w]; d[w] = '?'
        h = ('%d và %d gộp lại được mấy?' % (a, b), 'Put %d and %d together.' % (a, b)) if w == 'n' else ('%d gồm %d và mấy?' % (n, a if w == 'b' else b), '%d is %d and what?' % (n, a if w == 'b' else b))
        return padq(('Số nào ở ô trống?', 'Which number is missing?'), BOND(**d), x, h, hp=TEN(a, b))
    return f
def q_split(lo, hi):
    def f(r):
        k, n = r.choice(FOOD + TOYS), r.randint(lo, hi); a = r.randint(1, n - 1)
        return padq(('Có %s. Khay xanh có %d. Khay cam có mấy?' % (nv(n, k), a), 'There are %s. %d are on the blue tray. How many are on the orange tray?' % (ne(n, k), a)), TWO(k, a, n - a), n - a)
    return f
def q_add(lo, hi, zero=False):
    def f(r):
        k, n = r.choice(COUNT), r.randint(lo, hi); a = r.randint(0 if zero else 1, n if zero else n - 1); b = n - a
        return padq(('Có tất cả mấy %s?' % vi(k), 'How many %s in all?' % en(k)), COL(TWO(k, a, b), EX('%d + %d = ?' % (a, b))), n, ('Em đếm gộp cả hai khay.', 'Count both trays together.'))
    return f
def q_addx(lo, hi, zero=False):
    def f(r):
        n = r.randint(lo, hi); a = r.randint(0 if zero else 1, n if zero else n - 1); b = n - a
        return padq(('%d cộng %d bằng mấy?' % (a, b), 'What is %d plus %d?' % (a, b)), EX('%d + %d = ?' % (a, b)), n, ('Em đếm các chấm trong khung.', 'Count the dots in the frame.'), hp=TEN(a, b))
    return f
def q_addpic(lo, hi):
    def f(r):
        k, n = r.choice(COUNT), r.randint(lo, hi); a = r.randint(1, n - 1); b = n - a
        right = '%d + %d = %d' % (a, b, n); c = max(1, a - 1) if a > 1 else a + 1
        o = [right, '%d + %d = %d' % (c, b, c + b), '%d + %d = %d' % (a, b + 1, n + 1)]
        return pickq(r, ('Phép tính nào đúng với hình?', 'Which one matches the picture?'), TWO(k, a, b), o, right, wd=1)
    return f
KIDS = [('boy', 'Nam'), ('girl', 'Mai'), ('boy', 'Minh'), ('girl', 'Lan')]
def q_addstory(lo, hi):
    def f(r):
        k = r.choice(FOOD + ['soccer-ball', 'balloon', 'pencil', 'star']); n = r.randint(lo, hi); a = r.randint(1, n - 1); b = n - a
        (w, x), (w2, y) = r.sample([KIDS[r.choice([0, 2])], KIDS[r.choice([1, 3])]], 2)
        return padq(('%s có %s. %s cho thêm %d %s. %s có tất cả mấy %s?' % (x, nv(a, k), y, b, vi(k).split()[0], x, vi(k)), '%s has %s. %s gives %s %d more. How many %s does %s have in all?' % (x, ne(a, k), y, 'him' if w == 'boy' else 'her', b, en(k), x)),
                    ROW(WHO(w, MAT(k, a, c=3)), WHO(w2, MAT(k, b, c=3, m='b'))), n, ('Em viết phép cộng rồi tính.', 'Write an addition sentence.'), hp=EX('%d + %d = ?' % (a, b)))
    return f
def q_sub(lo, hi, zero=False):
    def f(r):
        k, n = r.choice(COUNT), r.randint(lo, hi); b = r.randint(0 if zero else 1, n if zero else n - 1)
        return padq(('Còn lại mấy %s?' % vi(k), 'How many %s are left?' % en(k)), COL(MAT(k, n, x=b), EX('%d - %d = ?' % (n, b))), n - b, ('Em đếm các vật không bị gạch.', 'Count the ones not crossed out.'))
    return f
def q_subx(lo, hi, zero=False):
    def f(r):
        n = r.randint(lo, hi); b = r.randint(0 if zero else 1, n if zero else n - 1)
        return padq(('%d trừ %d bằng mấy?' % (n, b), 'What is %d minus %d?' % (n, b)), EX('%d - %d = ?' % (n, b)), n - b, ('Em đếm các vật không bị gạch.', 'Count the ones not crossed out.'), hp=MAT('star', n, x=b))
    return f
def q_subpic(lo, hi):
    def f(r):
        k, n = r.choice(COUNT), r.randint(lo, hi); b = r.randint(1, n - 1)
        right = '%d - %d = %d' % (n, b, n - b); o = {right}
        for c in ('%d - %d = %d' % (n, b + 1, n - b - 1), '%d - %d = %d' % (n + 1, b, n + 1 - b), '%d - %d = %d' % (n, n - b, b)):
            if len(o) < 3: o.add(c)
        return pickq(r, ('Phép tính nào đúng với hình?', 'Which one matches the picture?'), MAT(k, n, x=b), [x.replace('-', '−') for x in sorted(o)], right.replace('-', '−'), wd=1)
    return f
def q_substory(lo, hi):
    def f(r):
        k = r.choice(FOOD + ['balloon', 'pencil', 'star']); n = r.randint(lo, hi); b = r.randint(1, min(4, n - 1)); w, x = r.choice(KIDS); eat = k in ('tangerine', 'mango', 'red-apple', 'banana', 'strawberry', 'cookie', 'candy')
        return padq(('%s có %s. %s %s %d %s. Còn lại mấy %s?' % (x, nv(n, k), x, 'ăn' if eat else 'cho bạn', b, vi(k).split()[0], vi(k)), '%s has %s. %s %s %d. How many %s are left?' % (x, ne(n, k), 'He' if w == 'boy' else 'She', 'eats' if eat else 'gives away', b, en(k))),
                    WHO(w, MAT(k, n, c=3)), n - b, ('Em viết phép trừ rồi tính.', 'Write a subtraction sentence.'), hp=COL(MAT(k, n, x=b), EX('%d - %d = ?' % (n, b))))
    return f
def q_part(lo, hi):
    def f(r):
        n = r.randint(lo, hi); a = r.randint(1, n - 1); b = n - a
        if r.random() < .5: return padq(('Số nào ở ô trống?', 'Which number is missing?'), EX('%d + ? = %d' % (a, n)), b, ('%d thêm mấy thì được %d?' % (a, n), '%d and how many more make %d?' % (a, n)), hp=TEN(a, b))
        return padq(('Số nào ở ô trống?', 'Which number is missing?'), EX('%d - ? = %d' % (n, b)), a, ('%d bớt mấy thì còn %d?' % (n, b), '%d take away what leaves %d?' % (n, b)), hp=MAT('star', n, x=a))
    return f
def q_eqn(lo, hi, m=3):
    """Phép tính nào có kết quả bằng n?"""
    def f(r):
        n = r.randint(lo, hi); mk = lambda v: r.choice(['%d + %d' % (a, v - a) for a in range(1, v)] or ['0 + %d' % v]) if r.random() < .55 or v > 8 else (lambda b: '%d − %d' % (v + b, b))(r.randint(1, 10 - v))
        right = mk(n); o = [right] + [mk(x) for x in near(r, n, 2, 10, m)[1:]]
        return pickq(r, ('Phép tính nào có kết quả bằng %d?' % n, 'Which one equals %d?' % n), None, o, right, ('Em tính từng phép tính nhé.', 'Work out each one.'), wd=1)
    return f

# ---- Hình phẳng, hình khối, vị trí
SH = {'square': ('hình vuông', 'square'), 'circle': ('hình tròn', 'circle'), 'triangle': ('hình tam giác', 'triangle'), 'rect': ('hình chữ nhật', 'rectangle')}
CL = ['blue', 'red', 'yellow', 'green', 'purple', 'orange']
def rs(r, s):
    """Một hình phẳng loại s với màu, cỡ, hướng ngẫu nhiên (để em nhận dạng theo hình, không theo màu hay cỡ)."""
    rot = {'square': [0, 0, 45], 'rect': [0, 90, 0], 'triangle': [0, 180, 90], 'circle': [0]}.get(s, [0])
    return SHAPE({'triangle': r.choice(['triangle', 'tri2'])}.get(s, s), r.choice(CL), r.choice(rot), z=r.choice([.75, .9, 1]))
def q_shape(r):
    s = r.choice(list(SH)); o = [rs(r, x) for x in SH]
    return pickq(r, ('Đâu là %s?' % SH[s][0], 'Which one is a %s?' % SH[s][1]), None, o, o[list(SH).index(s)])
def q_shapeall(r):
    s = r.choice(list(SH)); m = r.choice([2, 3]); o = [rs(r, s) for _ in range(m)] + [rs(r, x) for x in r.sample([x for x in SH if x != s] + ['oval', 'star5'], 6 - m)]
    r.shuffle(o); fam = ('triangle', 'tri2') if s == 'triangle' else (s,)
    return dict(k='multi', q=('Chọn tất cả %s.' % SH[s][0], 'Choose all the %ss.' % SH[s][1]), o=o, a=[i for i, x in enumerate(o) if x['s'] in fam], h=('Có hình chưa đúng. Em nhìn kĩ các cạnh nhé.', 'Look at the sides again.'))
THING = {'circle': ['two-oclock', 'cookie'], 'square': ['framed-picture', 'window'], 'triangle': ['warning'], 'rect': ['door']}
def q_thing(r):
    s = r.choice(list(SH)); right = OB(r.choice(THING[s])); o = [right] + [OB(r.choice(THING[x])) for x in r.sample([x for x in SH if x != s], 2)]
    return pickq(r, ('Vật nào có dạng %s?' % SH[s][0], 'Which one looks like a %s?' % SH[s][1]), None, o, right)
FIGS = [  # (viewBox, các mảnh [loại, dữ liệu, màu], số hình từng loại) – các mảnh không chồng nhau, không tạo thêm hình ngoài ý muốn
 ('0 0 200 190', [('p', 'M100 8L176 84H24z', 'red'), ('p', 'M44 88h112v92H44z', 'yellow'), ('p', 'M58 128h28v52H58z', 'blue'), ('c', (124, 126, 16), 'green')], dict(triangle=1, circle=1)),
 ('0 0 240 160', [('p', 'M10 60h100v60H10z', 'blue'), ('p', 'M116 60h60v60h-60z', 'red'), ('p', 'M182 60l48 60h-48z', 'yellow'), ('c', (40, 138, 17), 'green'), ('c', (90, 138, 17), 'green'), ('c', (146, 138, 17), 'green')], dict(square=1, rect=1, triangle=1, circle=3)),
 ('0 0 170 210', [('c', (85, 34, 28), 'yellow'), ('p', 'M50 68h70v70H50z', 'blue'), ('p', 'M56 144h20v56H56z', 'red'), ('p', 'M94 144h20v56H94z', 'red'), ('p', 'M8 74h36v18H8z', 'green'), ('p', 'M126 74h36v18h-36z', 'green')], dict(circle=1, square=1, rect=4)),
 ('0 0 170 210', [('p', 'M85 6L125 56H45z', 'green'), ('p', 'M85 62L140 112H30z', 'green'), ('p', 'M85 118L155 168H15z', 'green'), ('p', 'M74 172h22v36H74z', 'orange')], dict(triangle=3, rect=1)),
 ('0 0 230 130', [('c', (96, 65, 52), 'orange'), ('p', 'M152 65l62-44v88z', 'red'), ('c', (76, 50, 9), 'blue')], dict(circle=2, triangle=1)),
 ('0 0 220 170', [('p', 'M60 100h110v24H60z', 'orange'), ('p', 'M112 14v80H44z', 'blue'), ('p', 'M120 34v60h56z', 'red'), ('c', (196, 28, 18), 'yellow')], dict(triangle=2, rect=1, circle=1)),
]
def q_figcount(r):
    v, d, c = r.choice(FIGS); s = r.choice(list(c))
    return padq(('Có mấy %s?' % SH[s][0], 'How many %ss are there?' % SH[s][1]), PUZ(v, d), c[s], ('Em chỉ vào từng hình và đếm.', 'Point to each shape and count.'))
SO = {'cube': ('khối lập phương', 'cube'), 'cuboid': ('khối hộp chữ nhật', 'cuboid')}
def q_solid(r):
    s = r.choice(list(SO)); cu = SOLID('cube', r.choice(CL), z=r.choice([.8, 1])); co = [SOLID(x, r.choice(CL), z=r.choice([.8, .95])) for x in ('cuboid', 'tall')]
    if s == 'cube': return pickq(r, ('Đâu là khối lập phương?', 'Which one is a cube?'), None, [cu] + co, cu, ('Khối lập phương có các mặt là hình vuông.', 'All faces of a cube are squares.'))
    right = r.choice(co); return pickq(r, ('Đâu là khối hộp chữ nhật?', 'Which one is a cuboid?'), None, [cu, right, OB('soccer-ball')], right, ('Khối hộp chữ nhật giống hộp bánh, viên gạch.', 'A cuboid looks like a box or a brick.'))
def q_solidcount(r):
    a, b = r.randint(1, 4), r.randint(1, 3); s = r.choice(list(SO)); o = [SOLID('cube', r.choice(CL), z=.62) for _ in range(a)] + [SOLID(r.choice(['cuboid', 'tall']), r.choice(CL), z=.62) for _ in range(b)]; r.shuffle(o)
    return padq(('Có mấy %s?' % SO[s][0], 'How many %ss are there?' % SO[s][1]), ROW(*o), a if s == 'cube' else b, ('Em nhìn kĩ các mặt của từng khối.', 'Look at the faces of each solid.'))
THG = ['soccer-ball', 'closed-book', 'backpack', 'teddy-bear', 'umbrella', 'red-apple', 'key', 't-shirt']
OBJ.update({'key': ('cái chìa khóa', 'key', 'keys'), 't-shirt': ('cái áo', 'T-shirt', 'T-shirts'), 'chair': ('cái ghế', 'chair', 'chairs')})
def q_table(r):
    a, b = r.sample(['cat', 'dog', 'soccer-ball', 'teddy-bear', 'backpack', 'red-apple', 'closed-book', 'rabbit'], 2); up = r.random() < .5
    return pickq(r, ('Ở %s bàn có gì?' % ('trên' if up else 'dưới'), 'What is %s the table?' % ('on' if up else 'under')), TABLE(a, b), [OB(a), OB(b)], OB(a if up else b), ('Em chỉ tay vào %s bàn.' % ('trên' if up else 'dưới'), 'Point %s the table.' % ('on top of' if up else 'under')))
def q_side(r):
    a = r.sample(THG, 3); w = r.choice(['mid', 'left', 'right'])
    if w == 'mid': return pickq(r, ('Vật nào ở giữa?', 'Which one is in the middle?'), LINE(*a), [OB(x) for x in a], OB(a[1]))
    right = a[0] if w == 'left' else a[2]
    return pickq(r, ('Vật nào ở bên %s %s?' % ('trái' if w == 'left' else 'phải', vi(a[1])), 'Which one is to the %s of the %s?' % (w, en(a[1], 1))), LINE(*a), [OB(x) for x in a], OB(right), ('Em giơ tay %s lên để nhớ nhé.' % ('trái' if w == 'left' else 'phải'), 'Raise your %s hand.' % w))
def q_queue(r):
    a = r.sample(['duck', 'elephant', 'pig', 'cow', 'mouse', 'rooster', 'cat', 'dog', 'rabbit'], 3); w = r.choice([0, 2])       # mọi con vật trong bộ hình đều quay mặt sang trái
    return pickq(r, ('Các bạn đi sang trái. Ai đi %s %s?' % ('trước' if w == 0 else 'sau', noun(a[1])), 'They walk to the left. Who is %s the %s?' % ('in front of' if w == 0 else 'behind', en(a[1], 1))), COL(EX('←'), LINE(*a)), [OB(x) for x in a], OB(a[w]), ('Bạn đi trước ở gần đầu mũi tên.', 'The first one is near the arrow tip.'))

# ---------------------------------------------------------------- Thẻ nhớ dùng chung
def C_NUM(n, k='tangerine'): return CARD('num-%d' % n, HOW(k), MAT(k, n), str(n), (NVI[n], NEN[n]))
def C_ADD(a, b): return CARD('add-%d-%d' % (a, b), ('Bằng mấy?', 'How much is it?'), EX('%d + %d' % (a, b)), COL(TEN(a, b), str(a + b)))
def C_SUB(a, b): return CARD('sub-%d-%d' % (a, b), ('Bằng mấy?', 'How much is it?'), EX('%d - %d' % (a, b)), COL(MAT('star', a, x=b), str(a - b)))
def C_BOND(n, a): return CARD('bond-%d-%d' % (n, a), ('%d gồm %d và mấy?' % (n, a), '%d is %d and what?' % (n, a)), BOND(n, a, '?'), BOND(n, a, n - a))
def C_SHAPE(s, c='blue'): return CARD('shape-' + s, ('Đây là hình gì?', 'What shape is this?'), SHAPE(s, c, w=150), None, SH[s])
def C_SOLID(s, c='blue'): return CARD('solid-' + s, ('Đây là khối gì?', 'What solid is this?'), SOLID(s, c, z=1.3), None, SO[s])
def C_SIGN(a, b): s = '<' if a < b else '>' if a > b else '='; return CARD('sign-%d-%d' % (a, b), ('Dấu gì ở giữa?', 'Which sign goes here?'), EX('%d ? %d' % (a, b)), EX('%d [%s] %d' % (a, s, b)), ('%d %s %d' % (a, {'<': 'bé hơn', '>': 'lớn hơn', '=': 'bằng'}[s], b), '%d is %s %d' % (a, {'<': 'less than', '>': 'greater than', '=': 'equal to'}[s], b)))

# ---------------------------------------------------------------- Dựng trang
def begin(lid): _cur.clear(); _cur['id'] = lid
def kid_lesson(lid, no, title, topic, path, can, steps, desc, tags, minutes=12, prereq=(), vocab=()):
    grade = mb_model.grade_of(lid); assert _cur.get('id') == lid, 'gọi begin(%r) trước khi khai báo bài' % lid
    d = dict(id=lid, no=no, grade=grade, title=list(title), topic=list(topic), can=list(can), steps=steps)
    miss = {k for k in re.findall(r'"(?:k2?|w|top|under)": "([a-z0-9-]+)"', json.dumps(d)) if not os.path.exists(os.path.join(ROOT, 'img', 'kid', k + '.svg'))} - {'warm', 'see', 'name', 'play', 'test', 'home', 'note', 'card', 'pick', 'pad', 'multi', 'order'}
    assert not miss, ('thiếu hình', miss)
    if vocab: ensure_vocab([('g%d-%s' % (grade, i), e, v, topic[0], x, '') for i, e, v, x in vocab])
    rel = 'lessons/grade%d/%s.html' % (grade, path); up = '../' * rel.count('/')
    data = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    head = 'Bài %d. %s – Toán và Tiếng Anh' % (no, title[0])
    html = ('<!DOCTYPE html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
            '<meta name="description" content="%s">\n<link rel="icon" href="%simg/favicon.svg" type="image/svg+xml">\n<link rel="stylesheet" href="%s%s">\n</head>\n'
            '<body data-lesson-id="%s" data-level="1">\n<main class="kk" id="kk"></main>\n<script type="application/json" id="kid-data">%s</script>\n<script src="%s%s"></script>\n<script src="%s%s"></script>\n</body>\n</html>\n') % (
            _attr(head), _attr(desc), up, up, _ver('css/kid-kit.css'), lid, data, up, _ver('js/progress.js'), up, _ver('js/kid-kit.js'))
    out = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(out), exist_ok=True); open(out, 'w', encoding='utf-8').write(html)
    e = dict(id=lid, grade=grade, category=topic[0], title=title[0], description=desc, level='Basic', estimatedMinutes=minutes, prerequisites=list(prereq), path=rel, tags=list(tags))
    mb_model.REGISTRY.append((no * 10, e)); print('written', rel, len(html))
    return e
