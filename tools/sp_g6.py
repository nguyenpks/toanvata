# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 1. Tập hợp các số tự nhiên (Bài 1–7),
Chương 2. Tính chia hết trong tập hợp các số tự nhiên (Bài 8–12).
Bám theo TLTA Toán 6 (2026), Lesson 1–12 (Worked Examples, Worksheet) và SGK KNTT 6.
Quy ước: phép chia Mức 1 “:”, Mức 2–3 “÷”; ƯCLN/BCNN (Mức 1) – GCF/LCM (Mức 2–3); liệt kê phần tử bằng dấu chấm phẩy."""
import math
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ

def G(n):
    """Số có tách nhóm 3 chữ số (TeX)."""
    s = str(n); out = []
    while len(s) > 3: out.insert(0, s[-3:]); s = s[:-3]
    out.insert(0, s); return '\\,'.join(out) if n >= 10000 else str(n)
def P(n):
    """Số có tách nhóm (văn bản thường)."""
    s = str(n); out = []
    while len(s) > 3: out.insert(0, s[-3:]); s = s[:-3]
    out.insert(0, s); return ' '.join(out) if n >= 10000 else str(n)
def SET(xs): return '\\{%s\\}' % '; '.join(map(str, xs))
DE, DV = '\\div ', ':'
def facs(n): return [d for d in range(1, n + 1) if n % d == 0]
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
def pf(n):
    out = {}; d = 2
    while n > 1:
        while n % d == 0: out[d] = out.get(d, 0) + 1; n //= d
        d += 1
    return out
def pfs(f): return '\\cdot '.join(('%d^{%d}' % (p, e) if e > 1 else str(p)) for p, e in sorted(f.items()))
def gcf_t(lv): return ('GCF', 'ƯCLN')
def lcm(a, b): return a * b // math.gcd(a, b)

# =====================================================================================================
# BÀI 1. TẬP HỢP
# =====================================================================================================
def b1_member(r, lv):
    k = PICK(r, ['ev', 'od', 'lt', 'mul']); n = r.randint(6, 15)
    if k == 'ev': S = [x for x in range(0, 2 * n) if x % 2 == 0][:r.randint(4, 6)]; nm = ('even natural numbers', 'số tự nhiên chẵn')
    elif k == 'od': S = [x for x in range(1, 2 * n) if x % 2][:r.randint(4, 6)]; nm = ('odd natural numbers', 'số tự nhiên lẻ')
    elif k == 'lt': S = list(range(n - 5, n)); nm = None
    else: m = r.randint(3, 7); S = [m * i for i in range(0, r.randint(4, 6))]; nm = None
    L = PICK(r, 'ABCDEMPQ'); out = [x for x in range(0, max(S) + 3) if x not in S]
    a, b = PICK(r, S), PICK(r, out)
    good = PICK(r, ['%d\\in %s' % (a, L), '%d\\notin %s' % (b, L)])
    bads = ['%d\\notin %s' % (a, L), '%d\\in %s' % (b, L), '%s\\in %d' % (L, a), '\\{%d\\}\\in %s' % (a, L)]
    return Q4('Let \\(%s=%s\\). Which statement is correct?' % (L, SET(S)), 'Cho \\(%s=%s\\). Khẳng định nào đúng?' % (L, SET(S)), good, [x for x in bads if x != good][:3],
              '\\(%d\\) is an element of \\(%s\\); \\(%d\\) is not.' % (a, L, b), '\\(%d\\) là một phần tử của \\(%s\\); \\(%d\\) thì không.' % (a, L, b))

def b1_list(r, lv):
    a = r.randint(0, 15); b = a + r.randint(4, 7); k = PICK(r, ['lt', 'le', 'ge'])
    L = PICK(r, 'ABCDEMPQ')
    if k == 'lt': prop = 'x\\in\\mathbb{N}\\mid %d\\lt x\\lt %d' % (a, b); S = list(range(a + 1, b)); bads = [list(range(a, b + 1)), list(range(a, b)), list(range(a + 1, b + 1))]
    elif k == 'le': prop = 'x\\in\\mathbb{N}\\mid %d\\le x\\le %d' % (a, b); S = list(range(a, b + 1)); bads = [list(range(a + 1, b)), list(range(a, b)), list(range(a + 1, b + 1))]
    else: prop = 'x\\in\\mathbb{N}\\mid %d\\le x\\lt %d' % (a, b); S = list(range(a, b)); bads = [list(range(a + 1, b)), list(range(a, b + 1)), list(range(a + 1, b + 1))]
    return Q4('Write the set \\(%s=\\{%s\\}\\) by listing its elements.' % (L, prop), 'Viết tập hợp \\(%s=\\{%s\\}\\) bằng cách liệt kê các phần tử.' % (L, prop),
              '%s=%s' % (L, SET(S)), ['%s=%s' % (L, SET(x)) for x in bads], 'Read the conditions carefully: “\\(\\lt\\)” excludes the end, “\\(\\le\\)” includes it.',
              'Đọc kĩ điều kiện: “\\(\\lt\\)” không lấy đầu mút, “\\(\\le\\)” có lấy đầu mút.')

def b1_prop(r, lv):
    k = PICK(r, ['lt', 'mul', 'range']); L = PICK(r, 'ABCDEMPQ')
    if k == 'lt':
        n = r.randint(4, 9); S = list(range(n)); good = 'x\\in\\mathbb{N}\\mid x\\lt %d' % n; bads = ['x\\in\\mathbb{N}\\mid x\\le %d' % n, 'x\\in\\mathbb{N}^*\\mid x\\lt %d' % n, 'x\\in\\mathbb{N}\\mid x\\lt %d' % (n - 1)]
    elif k == 'mul':
        m = r.randint(3, 6); c = r.randint(4, 6); S = [m * i for i in range(c)]; good = 'x\\in\\mathbb{N}\\mid x\\ \\vdots\\ %d,\\ x\\lt %d' % (m, m * c); bads = ['x\\in\\mathbb{N}\\mid x\\ \\vdots\\ %d,\\ x\\le %d' % (m, m * c), 'x\\in\\mathbb{N}^*\\mid x\\ \\vdots\\ %d,\\ x\\lt %d' % (m, m * c), 'x\\in\\mathbb{N}\\mid x\\lt %d' % (m * c)]
    else:
        a = r.randint(2, 20); b = a + r.randint(3, 5); S = list(range(a, b + 1)); good = 'x\\in\\mathbb{N}\\mid %d\\le x\\le %d' % (a, b); bads = ['x\\in\\mathbb{N}\\mid %d\\lt x\\lt %d' % (a, b), 'x\\in\\mathbb{N}\\mid %d\\le x\\lt %d' % (a, b), 'x\\in\\mathbb{N}\\mid %d\\lt x\\le %d' % (a, b)]
    return Q4('Which description by a characteristic property gives \\(%s=%s\\)?' % (L, SET(S)), 'Cách viết nào chỉ ra tính chất đặc trưng của tập hợp \\(%s=%s\\)?' % (L, SET(S)),
              '%s=\\{%s\\}' % (L, good), ['%s=\\{%s\\}' % (L, b) for b in bads], 'Check the smallest and the largest element.', 'Kiểm tra phần tử nhỏ nhất và lớn nhất.')

WORDS = [('TOANHOC', 'TOÁN HỌC'), ('HOCSINH', 'HỌC SINH'), ('VIETNAM', 'VIỆT NAM'), ('NHATRANG', 'NHA TRANG'), ('QUANGNGAI', 'QUẢNG NGÃI'), ('MATHEMATICS', 'MATHEMATICS'), ('BANANA', 'BANANA'), ('SCHOOL', 'SCHOOL'),
         ('HANOI', 'HÀ NỘI'), ('DANANG', 'ĐÀ NẴNG'), ('NUMBER', 'NUMBER'), ('ELEMENT', 'ELEMENT'), ('TAPHOP', 'TẬP HỢP'), ('PHANSO', 'PHÂN SỐ'), ('GEOMETRY', 'GEOMETRY'), ('CHIAHET', 'CHIA HẾT')]
def b1_letters(r, lv):
    w, shown = PICK(r, WORDS); L = []; Lt = PICK(r, 'ABCDEMPQ')
    for c in w:
        if c not in L: L.append(c)
    n = len(L)
    import unicodedata
    plain = ''.join(c for c in unicodedata.normalize('NFD', shown.replace('Đ', 'D')) if unicodedata.category(c) != 'Mn')
    return Q4('Let \\(%s\\) be the set of the letters in the word “%s”. How many elements does \\(%s\\) have?' % (Lt, plain, Lt), 'Gọi \\(%s\\) là tập hợp các chữ cái (không dấu) trong từ “%s”. Tập hợp \\(%s\\) có bao nhiêu phần tử?' % (Lt, shown, Lt),
              str(n), [str(x) for x in [len(w) if len(w) != n else n + 2, n + 1, n - 1]], '\\(%s=%s\\): each letter is written once.' % (Lt, SET(L)), '\\(%s=%s\\): mỗi chữ cái chỉ viết một lần.' % (Lt, SET(L)))

def b1_count(r, lv):
    a = r.randint(0, 30); b = a + r.randint(5, 40); k = PICK(r, ['lt', 'le', 'ge']); L = PICK(r, 'ABCDEMPQ')
    if k == 'lt': prop = '%d\\lt x\\lt %d' % (a, b); n = b - a - 1
    elif k == 'le': prop = '%d\\le x\\le %d' % (a, b); n = b - a + 1
    else: prop = '%d\\le x\\lt %d' % (a, b); n = b - a
    return Q4('How many elements does \\(%s=\\{x\\in\\mathbb{N}\\mid %s\\}\\) have?' % (L, prop), 'Tập hợp \\(%s=\\{x\\in\\mathbb{N}\\mid %s\\}\\) có bao nhiêu phần tử?' % (L, prop),
              str(n), [str(x) for x in [n + 1, n - 1, n + 2, b - a] if x != n and x > 0], 'Count from the smallest to the largest element: %d elements.' % n, 'Đếm từ phần tử nhỏ nhất đến lớn nhất: %d phần tử.' % n)

def _b1_real(r, lv):
    k = PICK(r, ['border', 'month', 'week', 'ocean'])
    if k == 'border':
        g = PICK(r, [('China', 'Trung Quốc'), ('Laos', 'Lào'), ('Cambodia', 'Campuchia')]); bads = [('Thailand', 'Thái Lan'), ('Japan', 'Nhật Bản'), ('Singapore', 'Xin-ga-po'), ('Malaysia', 'Ma-lai-xi-a')]
        return Q4('Let \\(X\\) be the set of countries sharing a land border with Viet Nam. Which country belongs to \\(X\\)?', 'Gọi \\(X\\) là tập hợp các quốc gia có chung đường biên giới trên đất liền với Việt Nam. Quốc gia nào thuộc \\(X\\)?',
                  tx(*g), [tx(*b) for b in r.sample(bads, 3)], 'Viet Nam borders China, Laos and Cambodia on land.', 'Việt Nam có chung biên giới đất liền với Trung Quốc, Lào, Campuchia.')
    if k == 'month':
        g = PICK(r, [('January', 'tháng Một'), ('March', 'tháng Ba'), ('July', 'tháng Bảy'), ('December', 'tháng Mười Hai')]); bads = [('April', 'tháng Tư'), ('June', 'tháng Sáu'), ('September', 'tháng Chín'), ('February', 'tháng Hai')]
        return Q4('Let \\(M\\) be the set of months with 31 days. Which month belongs to \\(M\\)?', 'Gọi \\(M\\) là tập hợp các tháng có 31 ngày. Tháng nào thuộc \\(M\\)?',
                  tx(*g), [tx(*b) for b in r.sample(bads, 3)], 'April, June, September, November have 30 days; February has 28 or 29.', 'Tháng Tư, Sáu, Chín, Mười Một có 30 ngày; tháng Hai có 28 hoặc 29 ngày.')
    if k == 'week':
        return Q4('Let \\(W\\) be the set of days of the week. How many elements does \\(W\\) have?', 'Gọi \\(W\\) là tập hợp các ngày trong tuần. \\(W\\) có bao nhiêu phần tử?', '7', ['5', '6', '30'],
                  'Monday to Sunday: 7 days.', 'Từ thứ Hai đến Chủ nhật: 7 ngày.')
    return Q4('Let \\(V\\) be the set of the vowels A, E, I, O, U. Which statement is correct?', 'Gọi \\(V\\) là tập hợp các nguyên âm A, E, I, O, U. Khẳng định nào đúng?',
              tx('\\(E\\in V\\)', '\\(E\\in V\\)'), [tx('\\(B\\in V\\)', '\\(B\\in V\\)'), tx('\\(U\\notin V\\)', '\\(U\\notin V\\)'), tx('\\(V\\) has 6 elements', '\\(V\\) có 6 phần tử')], '\\(V=\\{A; E; I; O; U\\}\\).', '\\(V=\\{A; E; I; O; U\\}\\).')

def b1_real(r, lv):
    q = _b1_real(r, lv); nm = PICK(r, NAMES); c = '6' + PICK(r, 'ABCDE')
    q['en'] = '%s (class %s) makes a set for a project. ' % (nm, c) + q['en']; q['vi'] = 'Bạn %s (lớp %s) lập một tập hợp cho dự án. ' % (nm, c) + q['vi']; return q

TF1 = [('\\(0\\in\\mathbb{N}\\).', '\\(0\\in\\mathbb{N}\\).', True), ('\\(0\\in\\mathbb{N}^*\\).', '\\(0\\in\\mathbb{N}^*\\).', False),
       ('Each element of a set is listed only once.', 'Mỗi phần tử của một tập hợp chỉ được liệt kê một lần.', True),
       ('The order in which the elements are listed matters.', 'Thứ tự liệt kê các phần tử là quan trọng (đổi thứ tự thì được tập hợp khác).', False),
       ('\\(\\{x\\in\\mathbb{N}\\mid x\\lt 4\\}=\\{0; 1; 2; 3\\}\\).', '\\(\\{x\\in\\mathbb{N}\\mid x\\lt 4\\}=\\{0; 1; 2; 3\\}\\).', True),
       ('\\(\\{x\\in\\mathbb{N}^*\\mid x\\lt 4\\}=\\{0; 1; 2; 3\\}\\).', '\\(\\{x\\in\\mathbb{N}^*\\mid x\\lt 4\\}=\\{0; 1; 2; 3\\}\\).', False)]

def b1_tf_calc(r, lv):
    S = sorted(r.sample(range(0, 30), 5)); x = PICK(r, S + [y for y in range(30) if y not in S][:5]); ok = r.random() < .5; sym = ('\\in' if x in S else '\\notin') if ok else ('\\notin' if x in S else '\\in')
    return dict(en='If \\(A=%s\\) then \\(%d%s A\\).' % (SET(S), x, sym), vi='Nếu \\(A=%s\\) thì \\(%d%s A\\).' % (SET(S), x, sym), ans=ok,
                ee='\\(%d\\) %s an element of \\(A\\).' % (x, 'is' if x in S else 'is not'), ev='\\(%d\\) %s phần tử của \\(A\\).' % (x, 'là' if x in S else 'không là'))

def b1_short(r, lv):
    q = b1_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b1_short2(r, lv):
    q = b1_letters(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L1_GROUPS = [[('mcq', b1_member), ('mcq', b1_list), ('mcq', b1_member)], [('tf', TFQ(TF1)), ('tf', b1_tf_calc)], [('short', b1_short), ('short', b1_short2)],
             [('mcq', b1_member), ('mcq', b1_real), ('mcq', b1_list)], [('mcq', b1_list), ('mcq', b1_prop), ('mcq', b1_letters)],
             [('mcq', b1_prop), ('mcq', b1_count), ('mcq', b1_real)], [('mcq', b1_count), ('mcq', b1_prop), ('mcq', b1_letters)]]

# =====================================================================================================
# BÀI 2. TẬP HỢP CÁC SỐ TỰ NHIÊN
# =====================================================================================================
PLACES = [('ones', 'đơn vị'), ('tens', 'chục'), ('hundreds', 'trăm'), ('thousands', 'nghìn'), ('ten thousands', 'chục nghìn'), ('hundred thousands', 'trăm nghìn'), ('millions', 'triệu')]
def _num(r, d):
    while True:
        n = r.randint(10 ** (d - 1), 10 ** d - 1); ds = str(n)
        if len(set(ds)) >= d - 1: return n

def b2_place(r, lv):
    n = _num(r, r.randint(4, 7)); s = str(n)[::-1]; i = r.randrange(len(s)); dg = s[i]
    if s.count(dg) > 1: raise AssertionError
    return Q4('In the number \\(%s\\), in which place is the digit %s?' % (G(n), dg), 'Trong số \\(%s\\), chữ số %s thuộc hàng nào?' % (G(n), dg),
              tx('the %s place' % PLACES[i][0], 'hàng %s' % PLACES[i][1]), [tx('the %s place' % PLACES[j][0], 'hàng %s' % PLACES[j][1]) for j in range(len(PLACES)) if j != i and abs(j - i) <= 2][:3],
              'Count the places from the right: ones, tens, hundreds, …', 'Đếm hàng từ phải sang trái: đơn vị, chục, trăm, …')

def b2_value(r, lv):
    n = _num(r, r.randint(4, 7)); s = str(n)[::-1]; i = r.randint(1, len(s) - 1); dg = int(s[i])
    if s.count(s[i]) > 1 or dg == 0: raise AssertionError
    v = dg * 10 ** i
    return Q4('What is the value of the digit %d in the number \\(%s\\)?' % (dg, G(n)), 'Giá trị của chữ số %d trong số \\(%s\\) là bao nhiêu?' % (dg, G(n)),
              G(v), [G(x) for x in [dg, v * 10, v // 10, dg * (i + 1)] if x != v], 'The digit %d is in the %s place: its value is \\(%s\\).' % (dg, PLACES[i][0], G(v)), 'Chữ số %d ở hàng %s: giá trị là \\(%s\\).' % (dg, PLACES[i][1], G(v)))

def b2_expand(r, lv):
    n = _num(r, r.randint(4, 6)); s = str(n); L = len(s)
    parts = [int(c) * 10 ** (L - 1 - k) for k, c in enumerate(s) if c != '0']
    good = '%s=%s' % (G(n), '+'.join(G(p) for p in parts))
    bad1 = '%s=%s' % (G(n), '+'.join(G(int(c) * 10 ** (L - 2 - k)) if L - 2 - k >= 0 else c for k, c in enumerate(s) if c != '0'))
    bad2 = '%s=%s' % (G(n), '+'.join(c for c in s if c != '0'))
    bad3 = '%s=%s' % (G(n), '+'.join(G(int(c) * 10 ** k) for k, c in enumerate(s) if c != '0'))
    return Q4('Which is the expanded form of \\(%s\\)?' % G(n), 'Viết số \\(%s\\) dưới dạng tổng giá trị các chữ số của nó (dạng khai triển). Cách viết nào đúng?' % G(n), good, [bad1, bad2, bad3],
              'Each digit times its place value.', 'Mỗi chữ số nhân với giá trị hàng của nó.')

def roman(n):
    out = ''
    for v, s in [(10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]:
        while n >= v: out += s; n -= v
    return out
def b2_roman(r, lv):
    n = r.randint(4, 30); k = PICK(r, ['to', 'from'])
    wrong = {4: 'IIII', 9: 'VIIII', 14: 'XIIII', 19: 'XVIIII', 24: 'XXIIII', 29: 'XXVIIII'}
    if k == 'to':
        alt = [roman(n + 1), roman(n - 1), wrong.get(n, roman(n + 10) if n + 10 <= 39 else roman(n - 2))]
        if n in (4, 9, 14, 19, 24, 29): alt[2] = roman(n).replace('IV', 'VI').replace('IX', 'XI')
        return Q4('Write %d in Roman numerals.' % n, 'Viết số %d bằng số La Mã.' % n, '\\text{%s}' % roman(n), ['\\text{%s}' % a for a in alt],
                  '%d = %s.' % (n, roman(n)), '%d = %s.' % (n, roman(n)))
    return Q4('Which number does the Roman numeral %s represent?' % roman(n), 'Số La Mã %s biểu diễn số nào?' % roman(n), str(n), [str(x) for x in [n + 2, n - 2 if n > 6 else n + 4, int(str(n)[::-1]) if n > 10 and str(n)[::-1] != str(n) else n + 10]],
              'X = 10, V = 5, I = 1; I before V or X is subtracted.', 'X = 10, V = 5, I = 1; I đứng trước V hoặc X thì bị trừ.')

def b2_form(r, lv):
    ds = r.sample(range(0, 10), 4); k = PICK(r, ['max', 'min'])
    s = sorted(ds, reverse=True) if k == 'max' else sorted(ds)
    if k == 'min' and s[0] == 0: s[0], s[1] = s[1], s[0]
    n = int(''.join(map(str, s)))
    alt = sorted(ds) if k == 'max' else sorted(ds, reverse=True)
    bads = [int(''.join(map(str, alt))) if alt[0] != 0 else int(''.join(map(str, alt[1:] + [0]))), int(''.join(map(str, sorted(ds)))) if k == 'min' else n - 9, n + 9]
    return Q4('Using each of the digits %s exactly once, what is the %s four-digit number?' % (', '.join(map(str, ds)), 'largest' if k == 'max' else 'smallest'),
              'Dùng mỗi chữ số %s đúng một lần, số có bốn chữ số %s là số nào?' % (', '.join(map(str, ds)), 'lớn nhất' if k == 'max' else 'nhỏ nhất'),
              G(n), [G(b) for b in bads if b != n and len(str(b)) == 4 and sorted(str(b)) == sorted(str(n))] + [G(n + 90)], 'Put the %s digits first%s.' % ('largest' if k == 'max' else 'smallest', '' if k == 'max' else ', but the first digit cannot be 0'),
              'Xếp các chữ số %s lên trước%s.' % ('lớn' if k == 'max' else 'nhỏ', '' if k == 'max' else ', nhưng chữ số đầu tiên phải khác 0'))

def b2_tens(r, lv):
    n = _num(r, r.randint(4, 6)); k = PICK(r, [('tens', 'chục', 10), ('hundreds', 'trăm', 100)])
    v = n // k[2]
    return Q4('The number \\(%s\\) has how many %s altogether?' % (G(n), k[0]), 'Số \\(%s\\) có tất cả bao nhiêu %s?' % (G(n), k[1]), G(v), [G(x) for x in [int(str(n)[-2 if k[2] == 10 else -3]), v * 10, v // 10 if v // 10 else v + 1]],
              'Remove the last %s digit%s: \\(%s\\).' % ('one' if k[2] == 10 else 'two', '' if k[2] == 10 else 's', G(v)), 'Bỏ đi %s chữ số cuối: \\(%s\\).' % ('một' if k[2] == 10 else 'hai', G(v)))

TF2 = [('There is no Roman numeral for zero.', 'Không có số La Mã biểu diễn số 0.', True), ('In the decimal system, ten units of one place make one unit of the next place to the left.', 'Trong hệ thập phân, cứ 10 đơn vị ở một hàng thì làm thành 1 đơn vị ở hàng liền trước nó.', True),
       ('\\(\\text{XIV}=16\\).', '\\(\\text{XIV}=16\\).', False), ('In \\(4\\,082\\), the digit 0 is in the hundreds place.', 'Trong số \\(4\\,082\\), chữ số 0 thuộc hàng trăm.', True),
       ('The value of the digit 5 in \\(35\\,128\\) is 5.', 'Giá trị của chữ số 5 trong số \\(35\\,128\\) là 5.', False), ('In the Roman system, a symbol may be repeated at most three times in a row.', 'Trong hệ La Mã, một kí tự được viết liền nhau không quá ba lần.', True)]

def b2_tf_calc(r, lv):
    n = r.randint(1, 30); ok = r.random() < .5; s = roman(n) if ok else PICK(r, [roman(n + 1), roman(max(1, n - 1)), roman(n) + 'I'])
    if (s == roman(n)) != ok: raise AssertionError
    return dict(en='The number %d is written \\(\\text{%s}\\) in Roman numerals.' % (n, s), vi='Số %d viết bằng số La Mã là \\(\\text{%s}\\).' % (n, s), ans=ok, ee='%d = %s.' % (n, roman(n)), ev='%d = %s.' % (n, roman(n)))

def b2_short(r, lv):
    n = r.randint(4, 30)
    return dict(en='Which natural number does the Roman numeral %s represent?' % roman(n), vi='Số La Mã %s biểu diễn số tự nhiên nào?' % roman(n), key=str(n), ee='%s = %d.' % (roman(n), n), ev='%s = %d.' % (roman(n), n))

def b2_short2(r, lv):
    q = b2_value(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('\\,', ''), ee=q['ee'], ev=q['ev'], hint=('Enter a whole number without spaces.', 'Nhập số tự nhiên, không có dấu cách.'))

L2_GROUPS = [[('mcq', b2_place), ('mcq', b2_value), ('mcq', b2_roman)], [('tf', TFQ(TF2)), ('tf', b2_tf_calc)], [('short', b2_short), ('short', b2_short2)],
             [('mcq', b2_place), ('mcq', b2_roman), ('mcq', b2_value)], [('mcq', b2_expand), ('mcq', b2_tens), ('mcq', b2_roman)],
             [('mcq', b2_expand), ('mcq', b2_form), ('mcq', b2_tens)], [('mcq', b2_form), ('mcq', b2_expand), ('mcq', b2_roman)]]

# =====================================================================================================
# BÀI 3. THỨ TỰ TRONG TẬP HỢP CÁC SỐ TỰ NHIÊN
# =====================================================================================================
def b3_compare(r, lv):
    a = r.randint(10000, 99999); s = list(str(a)); i = r.randint(1, 4); s[i] = str((int(s[i]) + r.randint(1, 8)) % 10); b = int(''.join(s))
    if a == b: raise AssertionError
    x, y = ('m', 'n')
    good = '%s%s%s' % (x, '\\gt ' if a > b else '\\lt ', y)
    return Q4('Let \\(m=%s\\) and \\(n=%s\\). Which statement is correct?' % (G(a), G(b)), 'Cho \\(m=%s\\) và \\(n=%s\\). Khẳng định nào đúng?' % (G(a), G(b)),
              good, ['m%sn' % ('\\lt ' if a > b else '\\gt '), 'm=n', ('m\\le n' if a > b else 'm\\ge n')],
              'Same number of digits: compare from left to right; the first different digit is in the %s place.' % PLACES[4 - i][0], 'Cùng số chữ số: so sánh từ trái sang phải; chữ số khác nhau đầu tiên ở hàng %s.' % PLACES[4 - i][1])

def b3_order(r, lv):
    base = r.randint(1000, 9000); xs = sorted(set([base + r.choice([0, 1, 10, 100, 9, 90]) * r.randint(1, 9) for _ in range(6)]))
    if len(xs) < 4: raise AssertionError
    xs = r.sample(xs, 4); k = PICK(r, ['asc', 'desc']); o = sorted(xs, reverse=(k == 'desc'))
    f = lambda L: '; '.join(G(v) for v in L)
    bads = [sorted(xs, reverse=(k != 'desc')), [o[1], o[0], o[2], o[3]], [o[0], o[2], o[1], o[3]]]
    return Q4('Arrange %s in %s order.' % (', '.join(G(v) for v in xs), 'ascending' if k == 'asc' else 'descending'), 'Sắp xếp các số %s theo thứ tự %s.' % ('; '.join(G(v) for v in xs), 'tăng dần' if k == 'asc' else 'giảm dần'),
              f(o), [f(b) for b in bads], 'Compare the digits from left to right.', 'So sánh các chữ số từ trái sang phải.')

def b3_prevnext(r, lv):
    n = PICK(r, [r.randint(100, 99999), 10 ** r.randint(3, 5), 10 ** r.randint(3, 5) - 1]); k = PICK(r, ['pred', 'succ'])
    v = n - 1 if k == 'pred' else n + 1
    return Q4('What is the %s of \\(%s\\)?' % ('predecessor' if k == 'pred' else 'successor', G(n)), 'Số liền %s của \\(%s\\) là số nào?' % ('trước' if k == 'pred' else 'sau', G(n)),
              G(v), [G(x) for x in [n + 1 if k == 'pred' else n - 1, n - 10 if k == 'pred' else n + 10, n]], '%s 1: \\(%s\\).' % ('Subtract' if k == 'pred' else 'Add', G(v)), '%s 1: \\(%s\\).' % ('Bớt' if k == 'pred' else 'Thêm', G(v)))

def b3_consec(r, lv):
    m = r.randint(5, 500); k = PICK(r, ['three', 'sum'])
    if k == 'three':
        return Q4('Which are three consecutive natural numbers with \\(%s\\) in the middle?' % G(m), 'Ba số tự nhiên liên tiếp có số ở giữa là \\(%s\\) là' % G(m),
                  '%s; %s; %s' % (G(m - 1), G(m), G(m + 1)), ['%s; %s; %s' % (G(m - 2), G(m), G(m + 2)), '%s; %s; %s' % (G(m), G(m + 1), G(m + 2)), '%s; %s; %s' % (G(m - 1), G(m + 1), G(m + 2))],
                  'Consecutive numbers differ by 1.', 'Hai số tự nhiên liên tiếp hơn kém nhau 1 đơn vị.')
    S = 3 * m
    return Q4('The sum of three consecutive natural numbers is %d. What is the largest of them?' % S, 'Tổng của ba số tự nhiên liên tiếp là %d. Số lớn nhất trong ba số đó là' % S,
              str(m + 1), [str(x) for x in [m, m + 2, m - 1]], 'The middle number is \\(%d\\div 3=%d\\); the numbers are %d, %d, %d.' % (S, m, m - 1, m, m + 1), 'Số ở giữa là \\(%d:3=%d\\); ba số là %d; %d; %d.' % (S, m, m - 1, m, m + 1))

def b3_between(r, lv):
    a = r.randint(0, 200); b = a + r.randint(5, 60); k = PICK(r, ['lt', 'le'])
    n = b - a - 1 if k == 'lt' else b - a + 1
    return Q4('How many natural numbers \\(x\\) satisfy \\(%d%s x%s %d\\)?' % (a, '\\lt ' if k == 'lt' else '\\le ', '\\lt ' if k == 'lt' else '\\le ', b), 'Có bao nhiêu số tự nhiên \\(x\\) thỏa mãn \\(%d%s x%s %d\\)?' % (a, '\\lt ' if k == 'lt' else '\\le ', '\\lt ' if k == 'lt' else '\\le ', b),
              str(n), [str(x) for x in [b - a, n + 2 if k == 'lt' else n - 2, n + 1 if k == 'le' else n - 1]], 'From %d to %d: %d numbers.' % (a + 1 if k == 'lt' else a, b - 1 if k == 'lt' else b, n), 'Từ %d đến %d: %d số.' % (a + 1 if k == 'lt' else a, b - 1 if k == 'lt' else b, n))

def b3_queue(r, lv):
    ns = r.sample(NAMES, 4); a, b, c, d = ns  # thứ tự đúng: d, a, b, c
    return Q4('Four students wait in a queue. %s is in front of %s, %s is behind %s, and %s is in front of %s. Who is at the front?' % (a, b, c, b, d, a),
              'Bốn bạn xếp hàng. Bạn %s đứng trước bạn %s, bạn %s đứng sau bạn %s, bạn %s đứng trước bạn %s. Ai đứng đầu hàng?' % (a, b, c, b, d, a),
              tx(d, d), [tx(a, a), tx(b, b), tx(c, c)], 'Order: %s, %s, %s, %s (transitive property).' % (d, a, b, c), 'Thứ tự: %s, %s, %s, %s (tính chất bắc cầu).' % (d, a, b, c))

TF3 = [('Zero is the smallest natural number.', 'Số 0 là số tự nhiên nhỏ nhất.', True), ('Every natural number has a predecessor.', 'Mọi số tự nhiên đều có số liền trước.', False),
       ('Every natural number has exactly one successor.', 'Mỗi số tự nhiên có đúng một số liền sau.', True), ('There is a largest natural number.', 'Có số tự nhiên lớn nhất.', False),
       ('If \\(a\\lt b\\) and \\(b\\lt c\\) then \\(a\\lt c\\).', 'Nếu \\(a\\lt b\\) và \\(b\\lt c\\) thì \\(a\\lt c\\).', True), ('On a horizontal number line, the smaller number is to the right.', 'Trên tia số nằm ngang, số nhỏ hơn nằm bên phải.', False)]

def b3_tf_calc(r, lv):
    n = r.randint(100, 9999); ok = r.random() < .5; c = n + 1 if ok else n - 1
    return dict(en='The successor of \\(%s\\) is \\(%s\\).' % (G(n), G(c)), vi='Số liền sau của \\(%s\\) là \\(%s\\).' % (G(n), G(c)), ans=ok, ee='It is \\(%s\\).' % G(n + 1), ev='Đó là \\(%s\\).' % G(n + 1))

def b3_short(r, lv):
    q = b3_between(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b3_short2(r, lv):
    n = r.randint(100, 99999)
    return dict(en='Write the predecessor of \\(%s\\) (without spaces).' % G(n), vi='Viết số liền trước của \\(%s\\) (không có dấu cách).' % G(n), key=str(n - 1), ee='\\(%s\\).' % G(n - 1), ev='\\(%s\\).' % G(n - 1))

L3_GROUPS = [[('mcq', b3_compare), ('mcq', b3_prevnext), ('mcq', b3_compare)], [('tf', TFQ(TF3)), ('tf', b3_tf_calc)], [('short', b3_short), ('short', b3_short2)],
             [('mcq', b3_prevnext), ('mcq', b3_compare), ('mcq', b3_order)], [('mcq', b3_order), ('mcq', b3_consec), ('mcq', b3_prevnext)],
             [('mcq', b3_between), ('mcq', b3_consec), ('mcq', b3_order)], [('mcq', b3_queue), ('mcq', b3_between), ('mcq', b3_consec)]]

# =====================================================================================================
# BÀI 4. PHÉP CỘNG VÀ PHÉP TRỪ SỐ TỰ NHIÊN
# =====================================================================================================
def b4_names(r, lv):
    a, b = r.randint(20, 999), r.randint(10, 500); k = PICK(r, ['addend', 'sum', 'minuend', 'subtrahend', 'difference'])
    if k in ('addend', 'sum'):
        eq = '%s+%s=%s' % (G(a), G(b), G(a + b)); g = G(a) if k == 'addend' else G(a + b); bads = [G(a + b) if k == 'addend' else G(a), G(a + 2 * b), G(a - b) if a > b else G(b - a)]
    else:
        c = a + b; eq = '%s-%s=%s' % (G(c), G(b), G(a)); g = {'minuend': G(c), 'subtrahend': G(b), 'difference': G(a)}[k]; bads = [x for x in [G(c), G(b), G(a), G(c + b)] if x != g]
    nm = dict(addend=('an addend', 'một số hạng'), sum=('the sum', 'tổng'), minuend=('the minuend', 'số bị trừ'), subtrahend=('the subtrahend', 'số trừ'), difference=('the difference', 'hiệu'))[k]
    return Q4('In \\(%s\\), which number is %s?' % (eq, nm[0]), 'Trong phép tính \\(%s\\), số nào là %s?' % (eq, nm[1]), g, bads[:3],
              'Addend + addend = sum; minuend − subtrahend = difference.', 'Số hạng + số hạng = tổng; số bị trừ − số trừ = hiệu.')

def b4_quick(r, lv):
    k = PICK(r, ['pair', 'round'])
    if k == 'pair':
        a, b = r.randint(101, 499), r.randint(101, 499); c = 100 * r.randint(2, 6) - a; d = 100 * r.randint(2, 6) - b
        if c <= 0 or d <= 0: raise AssertionError
        xs = [a, b, c, d]; r.shuffle(xs); v = sum(xs)
        return Q4('Calculate quickly: \\(%s\\).' % '+'.join(map(str, xs)), 'Tính nhanh: \\(%s\\).' % '+'.join(map(str, xs)), G(v), [G(x) for x in [v + 10, v - 100, v + 100]],
                  'Group numbers that make round hundreds: \\((%d+%d)+(%d+%d)=%s\\).' % (a, c, b, d, G(v)), 'Nhóm các số có tổng tròn trăm: \\((%d+%d)+(%d+%d)=%s\\).' % (a, c, b, d, G(v)))
    a = r.randint(100, 999); b = 100 * r.randint(1, 9) - r.randint(1, 3); v = a + b; d = 100 * ((b + 50) // 100) - b
    return Q4('Calculate quickly: \\(%d+%d\\).' % (a, b), 'Tính nhẩm: \\(%d+%d\\).' % (a, b), G(v), [G(x) for x in [v + d, v - d, v + 10]],
              '\\(%d+%d=%d+%d-%d=%s\\).' % (a, b, a, b + d, d, G(v)), '\\(%d+%d=%d+%d-%d=%s\\).' % (a, b, a, b + d, d, G(v)))

def b4_findx(r, lv):
    a, x = r.randint(20, 999), r.randint(20, 999); k = PICK(r, ['plus', 'minus', 'subfrom'])
    if k == 'plus': eq = 'x+%d=%d' % (a, x + a); bads = [x + 2 * a, a, x + a]
    elif k == 'minus': eq = 'x-%d=%d' % (a, x); x, bads = x + a, [x, x - a if x > a else x + 2 * a, x + 2 * a]
    else:
        c = x + a; eq = '%d-x=%d' % (c, a); bads = [c + a, a, x + 1]
    return Q4('Find the natural number \\(x\\): \\(%s\\).' % eq, 'Tìm số tự nhiên \\(x\\), biết \\(%s\\).' % eq, 'x=%d' % x, ['x=%d' % b for b in bads if b != x and b >= 0],
              'Use the relation between the numbers: the answer is \\(x=%d\\); check by substituting.' % x, 'Dùng quan hệ giữa các thành phần của phép tính: \\(x=%d\\); thử lại bằng cách thay vào.' % x)

def b4_prop(r, lv):
    a, b, c = r.randint(10, 99), r.randint(10, 99), r.randint(10, 99); k = PICK(r, ['comm', 'assoc', 'zero'])
    if k == 'comm': eq = '%d+%d=%d+%d' % (a, b, b, a)
    elif k == 'assoc': eq = '(%d+%d)+%d=%d+(%d+%d)' % (a, b, c, a, b, c)
    else: eq = '%d+0=%d' % (a, a)
    nm = dict(comm=('commutative property', 'tính chất giao hoán'), assoc=('associative property', 'tính chất kết hợp'), zero=('adding zero', 'cộng với số 0'))
    return Q4('Which property of addition is shown by \\(%s\\)?' % eq, 'Đẳng thức \\(%s\\) thể hiện tính chất nào của phép cộng?' % eq, tx(*nm[k]), [tx(*nm[x]) for x in nm if x != k] + [tx('distributive property', 'tính chất phân phối')],
              'Commutative: change the order; associative: change the grouping.', 'Giao hoán: đổi chỗ các số hạng; kết hợp: đổi cách nhóm các số hạng.')

def b4_word(r, lv):
    k = PICK(r, ['money', 'trip', 'books']); nm = PICK(r, NAMES)
    if k == 'money':
        have = 1000 * r.randint(150, 500); p1, p2 = 1000 * r.randint(20, 80), 1000 * r.randint(15, 60); v = have - p1 - p2
        return Q4('%s has %s VND, buys a book for %s VND and a pen for %s VND. How much money is left?' % (nm, P(have), P(p1), P(p2)), 'Bạn %s có %s đồng, mua một quyển sách giá %s đồng và một cây bút giá %s đồng. Bạn còn lại bao nhiêu tiền?' % (nm, P(have), P(p1), P(p2)),
                  tx('%s VND' % P(v), '%s đồng' % P(v)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [have - p1 + p2, p1 + p2, v + 10000]],
                  '\\(%s-%s-%s=%s\\).' % (G(have), G(p1), G(p2), G(v)), '\\(%s-%s-%s=%s\\).' % (G(have), G(p1), G(p2), G(v)))
    if k == 'trip':
        a, b = r.randint(30, 200), r.randint(30, 200); T = a + b + r.randint(20, 150); c = T - a - b
        return Q4('A trip of %d km is made in three stages. The first stage is %d km and the second %d km. How long is the third stage?' % (T, a, b), 'Một chuyến đi dài %d km gồm ba chặng. Chặng thứ nhất dài %d km, chặng thứ hai dài %d km. Chặng thứ ba dài bao nhiêu ki-lô-mét?' % (T, a, b),
                  '%d\\text{ km}' % c, ['%d\\text{ km}' % x for x in [a + b, T - a, T + a - b if T + a - b != c else c + 10]], '\\(%d-%d-%d=%d\\).' % (T, a, b, c), '\\(%d-%d-%d=%d\\).' % (T, a, b, c))
    a, b = r.randint(150, 900), r.randint(50, 400)
    return Q4('A library has %d storybooks and %d more science books than storybooks. How many books are there in these two kinds altogether?' % (a, b), 'Thư viện có %d quyển truyện; số sách khoa học nhiều hơn số truyện %d quyển. Hai loại sách có tất cả bao nhiêu quyển?' % (a, b),
              G(2 * a + b), [G(x) for x in [a + b, 2 * a - b, 2 * (a + b)]], 'Science books: \\(%d+%d=%d\\); total \\(%d+%d=%s\\).' % (a, b, a + b, a, a + b, G(2 * a + b)), 'Sách khoa học: \\(%d+%d=%d\\); tổng \\(%d+%d=%s\\).' % (a, b, a + b, a, a + b, G(2 * a + b)))

TF4 = [('\\(a+b=b+a\\) for all natural numbers \\(a, b\\).', '\\(a+b=b+a\\) với mọi số tự nhiên \\(a, b\\).', True), ('\\(a-b\\) is a natural number for all natural numbers \\(a, b\\).', '\\(a-b\\) là số tự nhiên với mọi số tự nhiên \\(a, b\\).', False),
       ('In \\(15-7=8\\), 15 is the minuend.', 'Trong phép tính \\(15-7=8\\), 15 là số bị trừ.', True), ('\\(a-0=0\\).', '\\(a-0=0\\).', False), ('\\(a+0=a\\).', '\\(a+0=a\\).', True)]

def b4_tf_calc(r, lv):
    a, b = r.randint(100, 9999), r.randint(100, 9999); ok = r.random() < .5; c = a + b if ok else a + b + PICK(r, [10, -10, 100])
    return dict(en='\\(%s+%s=%s\\).' % (G(a), G(b), G(c)), vi='\\(%s+%s=%s\\).' % (G(a), G(b), G(c)), ans=ok, ee='The sum is \\(%s\\).' % G(a + b), ev='Tổng bằng \\(%s\\).' % G(a + b))

def b4_short(r, lv):
    q = b4_findx(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('=')[1], ee=q['ee'], ev=q['ev'])

def b4_short2(r, lv):
    q = b4_quick(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('\\,', ''), ee=q['ee'], ev=q['ev'])

L4_GROUPS = [[('mcq', b4_names), ('mcq', b4_prop), ('mcq', b4_names)], [('tf', TFQ(TF4)), ('tf', b4_tf_calc)], [('short', b4_short), ('short', b4_short2)],
             [('mcq', b4_prop), ('mcq', b4_names), ('mcq', b4_quick)], [('mcq', b4_quick), ('mcq', b4_findx), ('mcq', b4_quick)],
             [('mcq', b4_findx), ('mcq', b4_word), ('mcq', b4_findx)], [('mcq', b4_word), ('mcq', b4_quick), ('mcq', b4_word)]]

# =====================================================================================================
# BÀI 5. PHÉP NHÂN VÀ PHÉP CHIA SỐ TỰ NHIÊN
# =====================================================================================================
def b5_names(r, lv):
    b = r.randint(7, 60); q = r.randint(10, 300); rr = r.randint(1, b - 1); a = b * q + rr; k = PICK(r, ['dividend', 'divisor', 'quotient', 'remainder'])
    g = {'dividend': a, 'divisor': b, 'quotient': q, 'remainder': rr}[k]; nm = dict(dividend=('dividend', 'số bị chia'), divisor=('divisor', 'số chia'), quotient=('quotient', 'thương'), remainder=('remainder', 'số dư'))[k]
    return Q4('In the division \\(%s\\div %d\\) the quotient is %d and the remainder is %d. What is the %s?' % (G(a), b, q, rr, nm[0]) if k not in ('quotient', 'remainder') else
              'We have \\(%s=%d\\cdot %d+%d\\). In the division of \\(%s\\) by \\(%d\\), what is the %s?' % (G(a), b, q, rr, G(a), b, nm[0]),
              ('Phép chia \\(%s:%d\\) có thương là %d, số dư là %d. %s là số nào?' % (G(a), b, q, rr, nm[1][0].upper() + nm[1][1:])) if k not in ('quotient', 'remainder') else
              'Ta có \\(%s=%d\\cdot %d+%d\\). Trong phép chia \\(%s\\) cho \\(%d\\), %s là số nào?' % (G(a), b, q, rr, G(a), b, nm[1]),
              G(g), [G(x) for x in [a, b, q, rr] if x != g], '\\(%s=%d\\cdot %d+%d\\) with \\(%d\\lt %d\\).' % (G(a), b, q, rr, rr, b), '\\(%s=%d\\cdot %d+%d\\) với \\(%d\\lt %d\\).' % (G(a), b, q, rr, rr, b))

def b5_quick(r, lv):
    k = PICK(r, ['4x25', '8x125', 'dist', 'dist2'])
    if k == '4x25': a = r.randint(12, 99); v = a * 100; e = '4\\cdot %d\\cdot 25' % a; h = '(4\\cdot 25)\\cdot %d=100\\cdot %d' % (a, a)
    elif k == '8x125': a = r.randint(12, 99); v = a * 1000; e = '125\\cdot %d\\cdot 8' % a; h = '(125\\cdot 8)\\cdot %d=1000\\cdot %d' % (a, a)
    elif k == 'dist': a = r.randint(12, 99); m = PICK(r, [101, 99, 11, 1001]); v = a * m; e = '%d\\cdot %d' % (a, m); h = '%d\\cdot %s' % (a, {101: '(100+1)', 99: '(100-1)', 11: '(10+1)', 1001: '(1000+1)'}[m])
    else: a, b, c = r.randint(12, 99), r.randint(12, 60), None; c = 100 - b; v = a * 100; e = '%d\\cdot %d+%d\\cdot %d' % (a, b, a, c); h = '%d\\cdot(%d+%d)=%d\\cdot 100' % (a, b, c, a)
    return Q4('Calculate quickly: \\(%s\\).' % e, 'Tính nhanh: \\(%s\\).' % e, G(v), [G(x) for x in [v + 100, v - a, v + a, v // 10] if x != v],
              '\\(%s=%s\\).' % (h, G(v)), '\\(%s=%s\\).' % (h, G(v)))

def b5_divrem(r, lv):
    b = r.randint(11, 160); q = r.randint(11, 60); rr = r.randint(1, b - 1); a = b * q + rr
    good = tx('quotient %d, remainder %d' % (q, rr), 'thương %d, dư %d' % (q, rr))
    bads = [tx('quotient %d, remainder %d' % (q + 1, rr), 'thương %d, dư %d' % (q + 1, rr)), tx('quotient %d, remainder %d' % (q, rr + b if rr + b < 2 * b else rr - 1), 'thương %d, dư %d' % (q, rr + b if rr + b < 2 * b else rr - 1)),
            tx('quotient %d, remainder %d' % (q - 1, rr + b), 'thương %d, dư %d' % (q - 1, rr + b))]
    return Q4('Find the quotient and the remainder of \\(%s\\div %d\\).' % (G(a), b), 'Tìm thương và số dư của phép chia \\(%s:%d\\).' % (G(a), b), good, bads,
              '\\(%s=%d\\cdot %d+%d\\) and \\(%d\\lt %d\\).' % (G(a), b, q, rr, rr, b), '\\(%s=%d\\cdot %d+%d\\) và \\(%d\\lt %d\\).' % (G(a), b, q, rr, rr, b))

def b5_findx(r, lv):
    a, x = r.randint(3, 40), r.randint(5, 250); k = PICK(r, ['mul', 'div', 'mix'])
    if k == 'mul': e = ('%d\\cdot x=%s' % (a, G(a * x)), '%d\\cdot x=%s' % (a, G(a * x))); bads = [a * x - a, a * x // 2 if a * x % 2 == 0 else x + 1, x + a]
    elif k == 'div': e = ('x\\div %d=%d' % (a, x), 'x:%d=%d' % (a, x)); xx = x * a; bads = [x // a if x // a else x + a, x + a, xx + a]; x = xx
    else:
        c = r.randint(5, 99); e = ('%d\\cdot x-%d=%s' % (a, c, G(a * x - c)), '%d\\cdot x-%d=%s' % (a, c, G(a * x - c))); bads = [x + 1, (a * x - 2 * c) // a if (a * x - 2 * c) % a == 0 else x - 1, x * 2]
    return Q4('Find the natural number \\(x\\): \\(%s\\).' % e[0], 'Tìm số tự nhiên \\(x\\), biết \\(%s\\).' % e[1], 'x=%s' % G(x), ['x=%s' % G(b) for b in bads if b != x and b >= 0],
              'Use the relation between factors, product, dividend, divisor, quotient: \\(x=%s\\).' % G(x), 'Dùng quan hệ giữa thừa số, tích, số bị chia, số chia, thương: \\(x=%s\\).' % G(x))

def b5_bus(r, lv):
    s = PICK(r, [16, 29, 35, 45]); n = r.randint(100, 900); q, rr = divmod(n, s)
    if rr == 0: raise AssertionError
    ob = PICK(r, [('supporters', 'cổ động viên', '%d-seat buses' % s, 'xe %d chỗ' % s), ('students', 'học sinh', '%d-seat buses' % s, 'xe %d chỗ' % s)])
    return Q4('At least how many %s are needed to carry %d %s?' % (ob[2], n, ob[0]), 'Cần ít nhất bao nhiêu %s để chở %d %s?' % (ob[3], n, ob[1]),
              str(q + 1), [str(x) for x in [q, q + 2, rr]], '\\(%d=%d\\cdot %d+%d\\): %d buses carry %d, the remaining %d need one more bus.' % (n, s, q, rr, q, s * q, rr),
              '\\(%d=%d\\cdot %d+%d\\): %d xe chở được %d người, còn %d người cần thêm một xe.' % (n, s, q, rr, q, s * q, rr))

def b5_pack(r, lv):
    s = PICK(r, [6, 8, 10, 12, 24]); n = r.randint(100, 600); q, rr = divmod(n, s)
    if rr == 0: raise AssertionError
    ob = PICK(r, [('eggs', 'quả trứng', 'boxes of %d' % s, 'hộp, mỗi hộp %d quả' % s), ('cakes', 'chiếc bánh', 'boxes of %d' % s, 'hộp, mỗi hộp %d chiếc' % s)])
    return Q4('%d %s are packed into %s. How many full boxes are there, and how many %s are left over?' % (n, ob[0], ob[2], ob[0]), 'Xếp %d %s vào các %s. Được bao nhiêu hộp đầy và thừa bao nhiêu %s?' % (n, ob[1], ob[3], ob[1]),
              tx('%d full boxes, %d left over' % (q, rr), '%d hộp, thừa %d' % (q, rr)), [tx('%d full boxes, %d left over' % (q + 1, rr), '%d hộp, thừa %d' % (q + 1, rr)), tx('%d full boxes, %d left over' % (q, s - rr), '%d hộp, thừa %d' % (q, s - rr)), tx('%d full boxes, 0 left over' % (q + 1), '%d hộp, thừa 0' % (q + 1))],
              '\\(%d=%d\\cdot %d+%d\\).' % (n, s, q, rr), '\\(%d=%d\\cdot %d+%d\\).' % (n, s, q, rr))

def b5_cost(r, lv):
    nm = PICK(r, NAMES); a, pa, b, pb = r.randint(2, 12), 1000 * r.randint(5, 30), r.randint(2, 10), 1000 * r.randint(3, 20); T = a * pa + b * pb
    return Q4('%s buys %d notebooks at %s VND each and %d pens at %s VND each. How much does %s pay?' % (nm, a, P(pa), b, P(pb), nm), 'Bạn %s mua %d quyển vở, mỗi quyển %s đồng và %d cây bút, mỗi cây %s đồng. Bạn %s phải trả bao nhiêu tiền?' % (nm, a, P(pa), b, P(pb), nm),
              tx('%s VND' % P(T), '%s đồng' % P(T)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [(a + b) * (pa + pb), a * pb + b * pa, (a + b) * pa]],
              '\\(%d\\cdot %s+%d\\cdot %s=%s\\).' % (a, G(pa), b, G(pb), G(T)), '\\(%d\\cdot %s+%d\\cdot %s=%s\\).' % (a, G(pa), b, G(pb), G(T)))

TF5 = [('\\(a(b+c)=ab+ac\\) is the distributive property.', '\\(a(b+c)=ab+ac\\) là tính chất phân phối của phép nhân đối với phép cộng.', True), ('In a division with remainder, the remainder is smaller than the divisor.', 'Trong phép chia có dư, số dư nhỏ hơn số chia.', True),
       ('We can divide a natural number by 0.', 'Có thể chia một số tự nhiên cho 0.', False), ('\\(a\\cdot 1=a\\) and \\(a\\cdot 0=0\\).', '\\(a\\cdot 1=a\\) và \\(a\\cdot 0=0\\).', True), ('If the remainder is 0 the division is called exact.', 'Nếu số dư bằng 0 thì ta có phép chia hết.', True),
       ('\\(17=5\\cdot 2+7\\), so dividing 17 by 5 gives remainder 7.', '\\(17=5\\cdot 2+7\\) nên 17 chia cho 5 dư 7.', False)]

def b5_tf_calc(r, lv):
    b = r.randint(7, 30); q = r.randint(5, 40); rr = r.randint(0, b - 1); a = b * q + rr; ok = r.random() < .5; c = rr if ok else (rr + b if r.random() < .5 else (rr + 1) % b)
    if (c == rr) != ok: raise AssertionError
    return dict(en='Dividing \\(%s\\) by \\(%d\\) gives remainder \\(%d\\).' % (G(a), b, c), vi='\\(%s\\) chia cho \\(%d\\) có số dư là \\(%d\\).' % (G(a), b, c), ans=ok, ee='\\(%s=%d\\cdot %d+%d\\).' % (G(a), b, q, rr), ev='\\(%s=%d\\cdot %d+%d\\).' % (G(a), b, q, rr))

def b5_short(r, lv):
    q = b5_bus(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b5_short2(r, lv):
    b = r.randint(11, 90); q = r.randint(11, 99); rr = r.randint(1, b - 1); a = b * q + rr
    return dict(en='Find the remainder of \\(%s\\div %d\\).' % (G(a), b), vi='Tìm số dư của phép chia \\(%s:%d\\).' % (G(a), b), key=str(rr), ee='\\(%s=%d\\cdot %d+%d\\).' % (G(a), b, q, rr), ev='\\(%s=%d\\cdot %d+%d\\).' % (G(a), b, q, rr))

L5_GROUPS = [[('mcq', b5_names), ('mcq', b5_quick), ('mcq', b5_names)], [('tf', TFQ(TF5)), ('tf', b5_tf_calc)], [('short', b5_short), ('short', b5_short2)],
             [('mcq', b5_quick), ('mcq', b5_divrem), ('mcq', b5_quick)], [('mcq', b5_divrem), ('mcq', b5_findx), ('mcq', b5_divrem)],
             [('mcq', b5_findx), ('mcq', b5_bus), ('mcq', b5_pack)], [('mcq', b5_cost), ('mcq', b5_pack), ('mcq', b5_bus)]]

# =====================================================================================================
# BÀI 6. LŨY THỪA VỚI SỐ MŨ TỰ NHIÊN
# =====================================================================================================
def b6_write(r, lv):
    a, n = r.randint(2, 12), r.randint(3, 6); e = '\\cdot '.join([str(a)] * n)
    return Q4('Write \\(%s\\) as a power.' % e, 'Viết tích \\(%s\\) dưới dạng lũy thừa.' % e, '%d^{%d}' % (a, n), ['%d^{%d}' % (n, a), '%d\\cdot %d' % (a, n), '%d^{%d}' % (a, n + 1)],
              '%d equal factors of %d: base %d, exponent %d.' % (n, a, a, n), '%d thừa số bằng %d: cơ số %d, số mũ %d.' % (n, a, a, n))

def b6_value(r, lv):
    a, n = PICK(r, [(2, 5), (2, 6), (2, 7), (3, 3), (3, 4), (4, 3), (5, 3), (10, 4), (11, 2), (12, 2), (15, 2), (6, 3), (7, 2), (2, 10), (9, 2), (20, 2)]); v = a ** n
    return Q4('Calculate \\(%d^{%d}\\).' % (a, n), 'Tính \\(%d^{%d}\\).' % (a, n), G(v), [G(x) for x in [a * n, n ** a if n ** a != v and n ** a < 10 * v else v + a, a ** (n - 1)] if x != v] + [G(v * a)],
              '\\(%d^{%d}=%s=%s\\).' % (a, n, '\\cdot '.join([str(a)] * n) if n <= 6 else '\\ldots', G(v)), '\\(%d^{%d}=%s=%s\\).' % (a, n, '\\cdot '.join([str(a)] * n) if n <= 6 else '\\ldots', G(v)))

def b6_rules(r, lv):
    a, m, n = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9); k = PICK(r, ['mul', 'div'])
    if k == 'mul': e = ('%d^{%d}\\cdot %d^{%d}' % (a, m, a, n),) * 2; g = '%d^{%d}' % (a, m + n); bads = ['%d^{%d}' % (a, m * n), '%d^{%d}' % (a * a, m + n), '%d^{%d}' % (2 * a, m + n)]
    else:
        if m <= n: m, n = n + r.randint(1, 4), m
        e = ('%d^{%d}\\div %d^{%d}' % (a, m, a, n), '%d^{%d}:%d^{%d}' % (a, m, a, n)); g = '%d^{%d}' % (a, m - n); bads = ['%d^{%d}' % (a, m // n if m // n != m - n else m + n), '1^{%d}' % (m - n), '%d^{%d}' % (a, m + n)]
    return Q4('Write as a single power: \\(%s\\).' % e[0], 'Viết kết quả dưới dạng một lũy thừa: \\(%s\\).' % e[1], g, bads,
              '\\(a^m\\cdot a^n=a^{m+n}\\); \\(a^m\\div a^n=a^{m-n}\\) (\\(a\\ne 0\\), \\(m\\ge n\\)).', '\\(a^m\\cdot a^n=a^{m+n}\\); \\(a^m:a^n=a^{m-n}\\) (\\(a\\ne 0\\), \\(m\\ge n\\)).')

def b6_compare(r, lv):
    (a, m), (b, n) = PICK(r, [((2, 3), (3, 2)), ((2, 5), (5, 2)), ((3, 4), (4, 3)), ((2, 4), (4, 2)), ((5, 3), (3, 5)), ((2, 10), (10, 3)), ((2, 6), (6, 2)), ((3, 5), (5, 3))])
    u, v = a ** m, b ** n; sym = '\\gt ' if u > v else ('\\lt ' if u < v else '=')
    return Q4('Compare \\(%d^{%d}\\) and \\(%d^{%d}\\).' % (a, m, b, n), 'So sánh \\(%d^{%d}\\) và \\(%d^{%d}\\).' % (a, m, b, n), '%d^{%d}%s%d^{%d}' % (a, m, sym, b, n),
              ['%d^{%d}%s%d^{%d}' % (a, m, s, b, n) for s in ['\\gt ', '\\lt ', '='] if s != sym] + ['%d^{%d}\\le %d^{%d}' % (a, m, b, n) if sym == '\\gt ' else ('%d^{%d}\\ge %d^{%d}' % (a, m, b, n) if sym == '\\lt ' else '%d^{%d}\\ne %d^{%d}' % (a, m, b, n))],
              '\\(%d^{%d}=%s\\), \\(%d^{%d}=%s\\).' % (a, m, G(u), b, n, G(v)), '\\(%d^{%d}=%s\\), \\(%d^{%d}=%s\\).' % (a, m, G(u), b, n, G(v)))

def b6_find(r, lv):
    a = PICK(r, [2, 3, 4, 5, 10]); n = r.randint(2, 7 if a <= 3 else 4); v = a ** n
    return Q4('Find the natural number \\(n\\) such that \\(%d^n=%s\\).' % (a, G(v)), 'Tìm số tự nhiên \\(n\\), biết \\(%d^n=%s\\).' % (a, G(v)), 'n=%d' % n, ['n=%d' % x for x in [n + 1, n - 1, v // a if v // a != n else n + 2]],
              '\\(%s=%d^{%d}\\).' % (G(v), a, n), '\\(%s=%d^{%d}\\).' % (G(v), a, n))

def b6_bact(r, lv):
    k = PICK(r, [2, 3]); h = r.randint(4, 9 if k == 2 else 6); v = k ** h
    return Q4('A colony starts with 1 bacterium and the number of bacteria %s every hour. How many bacteria are there after %d hours?' % ('doubles' if k == 2 else 'triples', h),
              'Ban đầu có 1 con vi khuẩn, cứ mỗi giờ số vi khuẩn tăng gấp %s. Sau %d giờ có bao nhiêu con vi khuẩn?' % ('đôi' if k == 2 else 'ba', h),
              tx('\\(%d^{%d}=%s\\)' % (k, h, G(v)), '\\(%d^{%d}=%s\\)' % (k, h, G(v))), [tx('\\(%d\\cdot %d=%d\\)' % (k, h, k * h), '\\(%d\\cdot %d=%d\\)' % (k, h, k * h)), tx('\\(%d^{%d}=%s\\)' % (h, k, G(h ** k)), '\\(%d^{%d}=%s\\)' % (h, k, G(h ** k))), tx('\\(%d^{%d}=%s\\)' % (k, h - 1, G(k ** (h - 1))), '\\(%d^{%d}=%s\\)' % (k, h - 1, G(k ** (h - 1))))],
              'After each hour multiply by %d: \\(%d^{%d}\\).' % (k, k, h), 'Mỗi giờ nhân thêm %d: \\(%d^{%d}\\).' % (k, k, h))

def b6_pow10(r, lv):
    n = r.randint(3, 9); k = PICK(r, ['to', 'from'])
    if k == 'to': return Q4('Write \\(%s\\) as a power of 10.' % G(10 ** n), 'Viết số \\(%s\\) dưới dạng lũy thừa của 10.' % G(10 ** n), '10^{%d}' % n, ['10^{%d}' % x for x in [n + 1, n - 1]] + ['%d^{10}' % n], 'The exponent equals the number of zeros: %d.' % n, 'Số mũ bằng số chữ số 0: %d.' % n)
    return Q4('How many zeros does \\(10^{%d}\\) have when written out?' % n, 'Khi viết ra, số \\(10^{%d}\\) có bao nhiêu chữ số 0?' % n, str(n), [str(x) for x in [n + 1, n - 1, 10 * n]], '\\(10^{%d}\\) is 1 followed by %d zeros.' % (n, n), '\\(10^{%d}\\) là chữ số 1 và theo sau là %d chữ số 0.' % (n, n))

def b6_square(r, lv):
    k = PICK(r, ['sq', 'cube']); s_ = r.randint(4, 30) if k == 'sq' else r.randint(2, 9); n = s_ ** (2 if k == 'sq' else 3)
    ctx = PICK(r, [('a square garden has area %d m² and side \\(x\\) m' % n, 'một mảnh vườn hình vuông có diện tích %d m² và cạnh \\(x\\) m' % n) if k == 'sq' else ('a cube-shaped box has volume %d dm³ and edge \\(x\\) dm' % n, 'một chiếc hộp hình lập phương có thể tích %d dm³ và cạnh \\(x\\) dm' % n),
                   ('\\(x^{%d}=%s\\)' % (2 if k == 'sq' else 3, G(n)), '\\(x^{%d}=%s\\)' % (2 if k == 'sq' else 3, G(n)))])
    return Q4('Find the natural number \\(x\\) if %s.' % ctx[0], 'Tìm số tự nhiên \\(x\\), biết %s.' % ctx[1], 'x=%d' % s_, ['x=%d' % v for v in [n // 2 if n // 2 != s_ else s_ + 1, s_ + 1, s_ - 1, n // 3] if v != s_ and v > 0][:3],
              '\\(%d^{%d}=%s\\).' % (s_, 2 if k == 'sq' else 3, G(n)), '\\(%d^{%d}=%s\\).' % (s_, 2 if k == 'sq' else 3, G(n)))

TF6 = [('\\(a^1=a\\).', '\\(a^1=a\\).', True), ('\\(a^0=1\\) for \\(a\\ne 0\\).', '\\(a^0=1\\) với \\(a\\ne 0\\).', True), ('\\(2^3=6\\).', '\\(2^3=6\\).', False), ('\\(3^2\\) is read “three squared”.', '\\(3^2\\) đọc là “ba bình phương”.', True),
       ('\\(5^3\\cdot 5^2=5^6\\).', '\\(5^3\\cdot 5^2=5^6\\).', False), ('In \\(7^4\\), 7 is the base and 4 is the exponent.', 'Trong \\(7^4\\), 7 là cơ số, 4 là số mũ.', True)]

def b6_tf_calc(r, lv):
    a, n = r.randint(2, 9), r.randint(2, 4); ok = r.random() < .5; c = a ** n if ok else a * n
    if (c == a ** n) != ok: raise AssertionError
    return dict(en='\\(%d^{%d}=%d\\).' % (a, n, c), vi='\\(%d^{%d}=%d\\).' % (a, n, c), ans=ok, ee='\\(%d^{%d}=%d\\).' % (a, n, a ** n), ev='\\(%d^{%d}=%d\\).' % (a, n, a ** n))

def b6_short(r, lv):
    q = b6_value(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('\\,', ''), ee=q['ee'], ev=q['ev'])

def b6_short2(r, lv):
    q = b6_find(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].split('=')[1], ee=q['ee'], ev=q['ev'])

L6_GROUPS = [[('mcq', b6_write), ('mcq', b6_value), ('mcq', b6_write)], [('tf', TFQ(TF6)), ('tf', b6_tf_calc)], [('short', b6_short), ('short', b6_short2)],
             [('mcq', b6_value), ('mcq', b6_pow10), ('mcq', b6_rules)], [('mcq', b6_rules), ('mcq', b6_value), ('mcq', b6_rules)],
             [('mcq', b6_compare), ('mcq', b6_find), ('mcq', b6_square)], [('mcq', b6_bact), ('mcq', b6_find), ('mcq', b6_compare)]]

# =====================================================================================================
# BÀI 7. THỨ TỰ THỰC HIỆN CÁC PHÉP TÍNH
# =====================================================================================================
def b7_noparen(r, lv):
    a, b, c, d = r.randint(10, 90), r.randint(2, 9), r.randint(2, 12), r.randint(2, 9)
    k = PICK(r, ['amd', 'adm', 'pow'])
    if k == 'amd':
        cc = c * d; e = ('%d+%d\\div %d\\cdot %d' % (a, cc, d, b), '%d+%d:%d\\cdot %d' % (a, cc, d, b)); v = a + cc // d * b; bads = [(a + cc) // d * b if (a + cc) % d == 0 else v + 1, a + cc // (d * b) if cc % (d * b) == 0 else v - 2, (a + cc // d) * b]
    elif k == 'adm': e = ('%d-%d\\cdot %d+%d' % (a + b * c, b, c, d),) * 2; v = a + d; bads = [(a + b * c - b) * c + d, a + b * c - b * (c + d), v + 2 * d]
    else: e = ('%d+%d\\cdot %d^2' % (a, b, d),) * 2; v = a + b * d * d; bads = [(a + b) * d * d, a + (b * d) ** 2, a + b * 2 * d]
    return Q4('Evaluate \\(%s\\).' % e[0], 'Tính giá trị của biểu thức \\(%s\\).' % e[1], G(v), [G(x) for x in bads if x != v and x >= 0],
              'Powers first, then multiplication and division from left to right, then addition and subtraction.', 'Lũy thừa trước, rồi nhân chia từ trái sang phải, cuối cùng cộng trừ.')

def b7_paren(r, lv):
    a, b, c, d = r.randint(2, 9), r.randint(5, 15), r.randint(2, 4), r.randint(1, 9); k = PICK(r, ['round', 'square', 'curly'])
    if k == 'round': e = '%d\\cdot(%d-%d^{%d})+%d' % (a, b + c ** 2 + 1, c, 2, d); v = a * (b + 1) + d; bads = [a * (b + c ** 2 + 1) - c ** 2 + d, a * (b + c ** 2 + 1 - 2 * c) + d, v + a]
    elif k == 'square':
        e = '[%d+%d\\cdot(%d\\cdot %d-%d^3)]\\cdot %d' % (d, a, c + 3, 3, 2, c); inner = (c + 3) * 3 - 8
        if inner <= 0: raise AssertionError
        v = (d + a * inner) * c; bads = [((d + a) * inner) * c, (d + a * ((c + 3) * 3 - 6)) * c, d + a * inner * c]
    else:
        e = '%d\\cdot\\{%d+[%d-(%d-%d)]\\}' % (a, d, b + 10, b, c); v = a * (d + 10 + c); bads = [a * (d + 10 - c), a * d + 10 + c, a * (d + b + 10 - b - c)]
    return Q4('Evaluate \\(%s\\).' % e, 'Tính giá trị của biểu thức \\(%s\\).' % e, G(v), [G(x) for x in bads if x != v and x >= 0] + [G(v + 1)],
              'Work from the innermost brackets outwards: \\(( )\\to[ ]\\to\\{ \\}\\). The value is \\(%s\\).' % G(v), 'Tính trong ngoặc tròn, rồi ngoặc vuông, rồi ngoặc nhọn. Giá trị là \\(%s\\).' % G(v))

def b7_sub(r, lv):
    a, b = r.randint(2, 30), r.randint(2, 20); k = PICK(r, ['1', '2'])
    if k == '1': e = '2a+3b-a\\cdot b' if a * b < 2 * a + 3 * b else '4a+b'; v = 2 * a + 3 * b - a * b if '2a' in e else 4 * a + b
    else: e = 'a^2+2b'; v = a * a + 2 * b
    return Q4('Evaluate \\(%s\\) when \\(a=%d\\) and \\(b=%d\\).' % (e, a, b), 'Tính giá trị của biểu thức \\(%s\\) khi \\(a=%d\\), \\(b=%d\\).' % (e, a, b), G(v), [G(x) for x in [v + a, v + b, abs(v - 2 * b) if v != 2 * b else v + 3] if x != v],
              'Substitute and follow the order of operations.', 'Thay số rồi làm theo thứ tự thực hiện phép tính.')

def b7_word(r, lv):
    k = PICK(r, ['cycle', 'shop', 'garden']); nm = PICK(r, NAMES)
    if k == 'cycle':
        t1, v1, t2, v2 = r.randint(2, 4), r.randint(10, 16), r.randint(1, 3), r.randint(6, 12); D = t1 * v1 + t2 * v2
        return Q4('A cyclist rides for %d hours at %d km/h and then for %d hours at %d km/h. Which expression gives the total distance, and what is it?' % (t1, v1, t2, v2), 'Một người đi xe đạp %d giờ với vận tốc %d km/h, rồi %d giờ với vận tốc %d km/h. Biểu thức nào cho tổng quãng đường và quãng đường đó là bao nhiêu?' % (t1, v1, t2, v2),
                  tx('\\(%d\\cdot %d+%d\\cdot %d=%d\\) km' % (v1, t1, v2, t2, D), '\\(%d\\cdot %d+%d\\cdot %d=%d\\) km' % (v1, t1, v2, t2, D)), [tx('\\((%d+%d)\\cdot(%d+%d)=%d\\) km' % (v1, v2, t1, t2, (v1 + v2) * (t1 + t2)), '\\((%d+%d)\\cdot(%d+%d)=%d\\) km' % (v1, v2, t1, t2, (v1 + v2) * (t1 + t2))),
                  tx('\\(%d\\cdot %d+%d\\cdot %d=%d\\) km' % (v1, t2, v2, t1, v1 * t2 + v2 * t1), '\\(%d\\cdot %d+%d\\cdot %d=%d\\) km' % (v1, t2, v2, t1, v1 * t2 + v2 * t1)), tx('\\(%d+%d+%d+%d=%d\\) km' % (v1, t1, v2, t2, v1 + t1 + v2 + t2), '\\(%d+%d+%d+%d=%d\\) km' % (v1, t1, v2, t2, v1 + t1 + v2 + t2))],
                  'distance = speed · time for each part.', 'quãng đường = vận tốc · thời gian cho từng chặng.')
    if k == 'shop':
        have = 1000 * r.randint(100, 300); a, pa = r.randint(2, 6), 1000 * r.randint(8, 20); b, pb = r.randint(2, 5), 1000 * r.randint(5, 12); v = have - (a * pa + b * pb)
        if v < 0: raise AssertionError
        return Q4('%s has %s VND and buys %d books at %s VND each and %d pens at %s VND each. How much money is left?' % (nm, P(have), a, P(pa), b, P(pb)), 'Bạn %s có %s đồng, mua %d quyển sách giá %s đồng mỗi quyển và %d cây bút giá %s đồng mỗi cây. Bạn còn bao nhiêu tiền?' % (nm, P(have), a, P(pa), b, P(pb)),
                  tx('%s VND' % P(v), '%s đồng' % P(v)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [have - a * pa + b * pb, a * pa + b * pb, v + 10000]],
                  '\\(%s-(%d\\cdot %s+%d\\cdot %s)=%s\\).' % (G(have), a, G(pa), b, G(pb), G(v)), '\\(%s-(%d\\cdot %s+%d\\cdot %s)=%s\\).' % (G(have), a, G(pa), b, G(pb), G(v)))
    L, W, s = r.randint(12, 40), r.randint(8, 25), r.randint(2, 5); A = L * W - s * s
    return Q4('A rectangular garden is %d m long and %d m wide. A square pond of side %d m is dug in it. What area of the garden is left?' % (L, W, s), 'Một mảnh vườn hình chữ nhật dài %d m, rộng %d m. Người ta đào một ao hình vuông cạnh %d m trong vườn. Diện tích còn lại là bao nhiêu?' % (L, W, s),
              '%d\\text{ m}^2' % A, ['%d\\text{ m}^2' % x for x in [L * W - 4 * s, (L - s) * (W - s), L * W]], '\\(%d\\cdot %d-%d^2=%d\\).' % (L, W, s, A), '\\(%d\\cdot %d-%d^2=%d\\).' % (L, W, s, A))

TF7 = [('In an expression with only addition and subtraction, we calculate from left to right.', 'Biểu thức chỉ có cộng và trừ thì tính từ trái sang phải.', True),
       ('\\(20-8+2=10\\).', '\\(20-8+2=10\\).', False), ('Powers are calculated before multiplication.', 'Lũy thừa được tính trước phép nhân.', True),
       ('\\(2+3\\cdot 4=20\\).', '\\(2+3\\cdot 4=20\\).', False), ('With brackets, we calculate \\(( )\\), then \\([ ]\\), then \\(\\{ \\}\\).', 'Với biểu thức có ngoặc, ta tính trong ngoặc tròn, rồi ngoặc vuông, rồi ngoặc nhọn.', True)]

def b7_tf_calc(r, lv):
    a, b, c = r.randint(5, 30), r.randint(2, 9), r.randint(2, 9); ok = r.random() < .5; v = a + b * c; w = v if ok else (a + b) * c
    if (w == v) != ok: raise AssertionError
    return dict(en='\\(%d+%d\\cdot %d=%d\\).' % (a, b, c, w), vi='\\(%d+%d\\cdot %d=%d\\).' % (a, b, c, w), ans=ok, ee='Multiplication first: \\(%d+%d=%d\\).' % (a, b * c, v), ev='Nhân trước: \\(%d+%d=%d\\).' % (a, b * c, v))

def b7_short(r, lv):
    q = b7_noparen(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('\\,', ''), ee=q['ee'], ev=q['ev'])

def b7_short2(r, lv):
    q = b7_paren(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('\\,', ''), ee=q['ee'], ev=q['ev'])

L7_GROUPS = [[('mcq', b7_noparen), ('mcq', b7_paren), ('mcq', b7_noparen)], [('tf', TFQ(TF7)), ('tf', b7_tf_calc)], [('short', b7_short), ('short', b7_short2)],
             [('mcq', b7_noparen), ('mcq', b7_sub), ('mcq', b7_noparen)], [('mcq', b7_paren), ('mcq', b7_noparen), ('mcq', b7_paren)],
             [('mcq', b7_paren), ('mcq', b7_sub), ('mcq', b7_word)], [('mcq', b7_word), ('mcq', b7_paren), ('mcq', b7_word)]]

# =====================================================================================================
# BÀI 8. QUAN HỆ CHIA HẾT VÀ TÍNH CHẤT
# =====================================================================================================
def FL(xs): return '; '.join(map(str, xs))

def b8_factors(r, lv):
    n = PICK(r, [12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 60, 63, 72]); F = facs(n)
    bads = [F[1:], F[:-1], sorted(set(F) | {n // 2 + 1}) if (n // 2 + 1) not in F else F[:-2]]
    return Q4('Which list gives all the factors of \\(%d\\)?' % n, 'Tập hợp các ước của \\(%d\\) là' % n, '\\{%s\\}' % FL(F), ['\\{%s\\}' % FL(b) for b in bads],
              'Write \\(%d\\) as products of two numbers: %s.' % (n, ', '.join('\\(%d\\cdot %d\\)' % (d, n // d) for d in F if d * d <= n)), 'Viết \\(%d\\) thành tích hai số: %s.' % (n, ', '.join('\\(%d\\cdot %d\\)' % (d, n // d) for d in F if d * d <= n)))

def b8_multiples(r, lv):
    m = r.randint(3, 15); lim = m * r.randint(4, 7) + r.randint(1, m - 1); M = list(range(0, lim, m))
    return Q4('Which list gives all the multiples of \\(%d\\) that are less than \\(%d\\)?' % (m, lim), 'Các bội của \\(%d\\) nhỏ hơn \\(%d\\) là' % (m, lim), FL(M), [FL(M[1:]), FL(M[:-1]), FL(M + [M[-1] + m])],
              'Multiply %d by 0, 1, 2, … and stop before %d. Do not forget 0.' % (m, lim), 'Nhân %d lần lượt với 0; 1; 2; … đến khi được số lớn hơn hoặc bằng %d. Đừng quên số 0.' % (m, lim))

def b8_which(r, lv):
    m = r.randint(3, 13); k = PICK(r, ['mult', 'fac'])
    if k == 'mult':
        g = m * r.randint(5, 30); bads = [g + r.randint(1, m - 1) for _ in range(5)]
        return Q4('Which number is a multiple of %d?' % m, 'Số nào là bội của %d?' % m, str(g), [str(b) for b in bads if b % m], '\\(%d=%d\\cdot %d\\).' % (g, m, g // m), '\\(%d=%d\\cdot %d\\).' % (g, m, g // m))
    n = m * r.randint(4, 12); F = facs(n); g = PICK(r, [d for d in F if 1 < d < n]); bads = [x for x in range(2, n) if n % x][:20]
    return Q4('Which number is a factor of %d?' % n, 'Số nào là ước của %d?' % n, str(g), [str(b) for b in r.sample(bads, 3)], '\\(%d=%d\\cdot %d\\).' % (n, g, n // g), '\\(%d=%d\\cdot %d\\).' % (n, g, n // g))

def b8_sum(r, lv):
    k = r.randint(3, 12); a, b = k * r.randint(3, 40), k * r.randint(3, 40); c = PICK(r, [k * r.randint(3, 40), k * r.randint(3, 40) + r.randint(1, k - 1)])
    op = PICK(r, ['+', '-']); ok = c % k == 0
    if op == '-' and a + b <= c: op = '+'
    expr = '%d+%d%s%d' % (a, b, op, c)
    good = tx('Divisible by %d' % k, 'Chia hết cho %d' % k) if ok else tx('Not divisible by %d' % k, 'Không chia hết cho %d' % k)
    return Q4('Without calculating, decide whether \\(%s\\) is divisible by %d.' % (expr, k), 'Không tính giá trị, cho biết \\(%s\\) có chia hết cho %d không.' % (expr, k),
              good, [tx('Not divisible by %d' % k, 'Không chia hết cho %d' % k) if ok else tx('Divisible by %d' % k, 'Chia hết cho %d' % k), tx('It cannot be decided without calculating', 'Không thể biết nếu không tính'), tx('Divisible by %d only if the result is even' % k, 'Chỉ chia hết cho %d nếu kết quả là số chẵn' % k)],
              '%d and %d are divisible by %d; %d %s.' % (a, b, k, c, 'is too, so the result is divisible' if ok else 'is not, so the result is not divisible'),
              '%d và %d chia hết cho %d; %d %s.' % (a, b, k, c, 'cũng chia hết nên kết quả chia hết' if ok else 'không chia hết nên kết quả không chia hết'))

def b8_groups(r, lv):
    n = PICK(r, [24, 30, 36, 40, 42, 45, 48, 60]); lo, hi = PICK(r, [(2, 10), (3, 12), (4, 15)]); ok = [d for d in facs(n) if lo <= d <= hi]
    g = PICK(r, ok); bads = [d for d in range(lo, hi + 1) if n % d][:3] + [hi + 1 if n % (hi + 1) == 0 else n]
    return Q4('A coach divides %d students into equal groups with %d to %d students in each group. Which group size is possible?' % (n, lo, hi), 'Huấn luyện viên chia %d học sinh thành các nhóm bằng nhau, mỗi nhóm từ %d đến %d bạn. Mỗi nhóm có thể có bao nhiêu bạn?' % (n, lo, hi),
              str(g), [str(b) for b in bads if str(b) != str(g)], 'The group size must be a factor of %d between %d and %d: %s.' % (n, lo, hi, ', '.join(map(str, ok))), 'Số bạn mỗi nhóm phải là ước của %d trong khoảng từ %d đến %d: %s.' % (n, lo, hi, '; '.join(map(str, ok))))

def b8_count(r, lv):
    n = PICK(r, [12, 18, 20, 24, 28, 30, 36, 40, 45, 48, 50, 60, 64, 72, 80, 100]); c = len(facs(n))
    return Q4('How many factors does %d have?' % n, 'Số %d có bao nhiêu ước?' % n, str(c), [str(x) for x in [c - 1, c + 1, c - 2]], 'Factors: %s.' % ', '.join(map(str, facs(n))), 'Các ước: %s.' % '; '.join(map(str, facs(n))))

TF8 = [('0 is a multiple of every non-zero natural number.', 'Số 0 là bội của mọi số tự nhiên khác 0.', True), ('1 is a factor of every natural number.', 'Số 1 là ước của mọi số tự nhiên.', True),
       ('If \\(a\\ \\vdots\\ m\\) and \\(b\\ \\vdots\\ m\\) then \\((a+b)\\ \\vdots\\ m\\).', 'Nếu \\(a\\ \\vdots\\ m\\) và \\(b\\ \\vdots\\ m\\) thì \\((a+b)\\ \\vdots\\ m\\).', True),
       ('If \\(a\\) is not divisible by \\(m\\) and \\(b\\) is not divisible by \\(m\\), then \\(a+b\\) is not divisible by \\(m\\).', 'Nếu \\(a\\) và \\(b\\) đều không chia hết cho \\(m\\) thì \\(a+b\\) không chia hết cho \\(m\\).', False),
       ('Every non-zero natural number has infinitely many factors.', 'Mọi số tự nhiên khác 0 đều có vô số ước.', False), ('Every non-zero natural number has infinitely many multiples.', 'Mọi số tự nhiên khác 0 đều có vô số bội.', True)]

def b8_tf_calc(r, lv):
    k = r.randint(3, 12); n = k * r.randint(3, 50) + (0 if r.random() < .5 else r.randint(1, k - 1)); ok = r.random() < .5
    claim = (n % k == 0) == ok
    return dict(en='%d %s a multiple of %d.' % (n, 'is' if claim else 'is not', k), vi='%d %s bội của %d.' % (n, 'là' if claim else 'không là', k), ans=ok,
                ee='\\(%d=%d\\cdot %d+%d\\).' % (n, k, n // k, n % k), ev='\\(%d=%d\\cdot %d+%d\\).' % (n, k, n // k, n % k))

def b8_short(r, lv):
    q = b8_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b8_short2(r, lv):
    m = r.randint(3, 15); lim = r.randint(40, 150); n = (lim - 1) // m + 1
    return dict(en='How many multiples of %d are less than %d? (count 0 too)' % (m, lim), vi='Có bao nhiêu bội của %d nhỏ hơn %d? (kể cả số 0)' % (m, lim), key=str(n),
                ee='\\(0, %d, \\ldots, %d\\): %d numbers.' % (m, m * (n - 1), n), ev='\\(0; %d; \\ldots; %d\\): %d số.' % (m, m * (n - 1), n))

L8_GROUPS = [[('mcq', b8_which), ('mcq', b8_factors), ('mcq', b8_which)], [('tf', TFQ(TF8)), ('tf', b8_tf_calc)], [('short', b8_short), ('short', b8_short2)],
             [('mcq', b8_factors), ('mcq', b8_multiples), ('mcq', b8_which)], [('mcq', b8_multiples), ('mcq', b8_count), ('mcq', b8_factors)],
             [('mcq', b8_sum), ('mcq', b8_count), ('mcq', b8_sum)], [('mcq', b8_groups), ('mcq', b8_sum), ('mcq', b8_groups)]]

# =====================================================================================================
# BÀI 9. DẤU HIỆU CHIA HẾT
# =====================================================================================================
def _b9_test(r, lv):
    k = PICK(r, [2, 3, 5, 9]); g = None
    while g is None:
        x = r.randint(1000, 99999)
        if x % k == 0 and (k not in (3, 9) or x % 2): g = x
    bads = []
    while len(bads) < 3:
        x = r.randint(1000, 99999)
        if x % k and (k != 9 or x % 3 == 0 or len(bads) < 2): bads.append(x)
    rule = {2: ('the last digit is even', 'chữ số tận cùng là chữ số chẵn'), 5: ('the last digit is 0 or 5', 'chữ số tận cùng là 0 hoặc 5'), 3: ('the sum of the digits is divisible by 3', 'tổng các chữ số chia hết cho 3'), 9: ('the sum of the digits is divisible by 9', 'tổng các chữ số chia hết cho 9')}[k]
    return Q4('Which number is divisible by %d?' % k, 'Số nào chia hết cho %d?' % k, G(g), [G(b) for b in bads], 'A number is divisible by %d when %s.' % (k, rule[0]), 'Một số chia hết cho %d khi %s.' % (k, rule[1]))

def b9_digit(r, lv, uniq=False):
    k = PICK(r, [9, 'both'] if uniq else [3, 9, 'both', 2, 5])
    for _ in range(200):
        s_ = list(str(r.randint(1000, 9999))); i = r.randint(1, 2) if k in (3, 9) else 3; s_[i] = '*'
        val_ = lambda d: int(''.join(str(d) if c == '*' else c for c in s_))
        m = 45 if k == 'both' else k
        ok = [d for d in range(10) if val_(d) % m == 0]
        if ok and (len(ok) == 1 or not uniq) and len(ok) <= 6: break
    else: raise AssertionError
    num = '\\overline{%s}' % ''.join(s_); d = PICK(r, ok); kk = {3: ('3', '3'), 9: ('9', '9'), 2: ('2', '2'), 5: ('5', '5'), 'both': ('both 5 and 9', 'cả 5 và 9')}[k]
    alls = ', '.join(map(str, ok)); allv = '; '.join(map(str, ok))
    if uniq:
        return Q4('Replace * with a digit so that \\(%s\\) is divisible by %s.' % (num, kk[0]), 'Thay * bởi chữ số thích hợp để \\(%s\\) chia hết cho %s.' % (num, kk[1]), '*=%d' % d,
                  ['*=%d' % x for x in r.sample([y for y in range(10) if y != d], 3)], 'The only digit that works is %d: \\(%s\\).' % (d, G(val_(d))), 'Chỉ có chữ số %d thỏa mãn: \\(%s\\).' % (d, G(val_(d))))
    return Q4('Which digit can replace * so that \\(%s\\) is divisible by %s?' % (num, kk[0]), 'Chữ số nào có thể thay cho * để \\(%s\\) chia hết cho %s?' % (num, kk[1]), '*=%d' % d,
              ['*=%d' % x for x in r.sample([y for y in range(10) if y not in ok], 3)], 'The digits that work: %s.' % alls, 'Các chữ số thỏa mãn: %s.' % allv)

def _b9_multi(r, lv):
    k = PICK(r, [(2, 5, 10, 'the last digit is 0', 'chữ số tận cùng là 0'), (3, 5, 15, 'the last digit is 0 or 5 and the digit sum is divisible by 3', 'tận cùng là 0 hoặc 5 và tổng các chữ số chia hết cho 3'),
                 (2, 9, 18, 'the last digit is even and the digit sum is divisible by 9', 'tận cùng là chữ số chẵn và tổng các chữ số chia hết cho 9'), (2, 3, 6, 'the last digit is even and the digit sum is divisible by 3', 'tận cùng là chữ số chẵn và tổng các chữ số chia hết cho 3')])
    a, b, m = k[0], k[1], k[2]
    g = m * r.randint(60, 600); bads = []
    while len(bads) < 3:
        x = r.randint(300, 9999)
        if (x % a == 0) != (x % b == 0): bads.append(x)
    return Q4('Which number is divisible by both %d and %d?' % (a, b), 'Số nào chia hết cho cả %d và %d?' % (a, b), G(g), [G(x) for x in bads], 'It must satisfy both rules: %s.' % k[3], 'Phải thỏa mãn cả hai dấu hiệu: %s.' % k[4])

def b9_share(r, lv):
    k = PICK(r, [3, 9, 2, 5]); n = r.randint(300, 5000); ok = n % k == 0; ob = PICK(r, [('stickers', 'nhãn dán', 'prize packs', 'túi quà'), ('notebooks', 'quyển vở', 'classes', 'lớp'), ('candies', 'chiếc kẹo', 'groups', 'nhóm')])
    s = sum(map(int, str(n)))
    return Q4('Can %s %s be shared equally among %d %s without cutting? (decide without dividing)' % (P(n), ob[0], k, ob[2]), 'Có thể chia đều %s %s cho %d %s không? (không thực hiện phép chia)' % (P(n), ob[1], k, ob[3]),
              tx('Yes' if ok else 'No', 'Có' if ok else 'Không'), [tx('No' if ok else 'Yes', 'Không' if ok else 'Có'), tx('Only if %s is even' % P(n), 'Chỉ khi %s là số chẵn' % P(n)), tx('It cannot be decided without dividing', 'Không thể biết nếu không chia')],
              ('Digit sum %d' % s if k in (3, 9) else 'Last digit %d' % (n % 10)) + (' – divisible.' if ok else ' – not divisible.'), ('Tổng các chữ số %d' % s if k in (3, 9) else 'Chữ số tận cùng %d' % (n % 10)) + (' – chia hết.' if ok else ' – không chia hết.'))

def b9_last(r, lv):
    k = PICK(r, [2, 5, 10]); n = r.randint(1000, 9999); rr = n % k
    return Q4('What is the remainder when \\(%s\\) is divided by %d?' % (G(n), k), 'Số dư khi chia \\(%s\\) cho %d là bao nhiêu?' % (G(n), k), str(rr), [str(x) for x in r.sample([y for y in range(0, 10) if y != rr], 3)],
              'Only the last digit matters: \\(%d\\) gives remainder \\(%d\\).' % (n % 10, rr), 'Chỉ cần xét chữ số tận cùng: \\(%d\\) chia %d dư \\(%d\\).' % (n % 10, k, rr))

def _board(f, what=('four numbers', 'bốn số')):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); c = '6' + PICK(r, 'ABCDEGH')
        q['en'] = '%s (class %s) writes %s on the board. ' % (nm, c, what[0]) + q['en']; q['vi'] = 'Bạn %s (lớp %s) viết %s lên bảng. ' % (nm, c, what[1]) + q['vi']; return q
    g.__name__ = f.__name__[1:]; return g
b9_test = _board(_b9_test); b9_multi = _board(_b9_multi)

TF9 = [('A number ending in 0 is divisible by both 2 and 5.', 'Số có chữ số tận cùng là 0 thì chia hết cho cả 2 và 5.', True), ('Every number divisible by 3 is divisible by 9.', 'Mọi số chia hết cho 3 đều chia hết cho 9.', False),
       ('Every number divisible by 9 is divisible by 3.', 'Mọi số chia hết cho 9 đều chia hết cho 3.', True), ('A number is divisible by 2 when the sum of its digits is even.', 'Một số chia hết cho 2 khi tổng các chữ số của nó là số chẵn.', False),
       ('An odd number is never divisible by 2.', 'Số lẻ không bao giờ chia hết cho 2.', True), ('\\(1\\,233\\) is divisible by 9.', '\\(1\\,233\\) chia hết cho 9.', True)]

def b9_tf_calc(r, lv):
    k = PICK(r, [3, 9]); n = r.randint(1000, 99999); ok = r.random() < .5; claim = (n % k == 0) == ok
    return dict(en='\\(%s\\) %s divisible by %d.' % (G(n), 'is' if claim else 'is not', k), vi='\\(%s\\) %s chia hết cho %d.' % (G(n), '' if claim else 'không', k), ans=ok,
                ee='Digit sum \\(%d\\).' % sum(map(int, str(n))), ev='Tổng các chữ số là \\(%d\\).' % sum(map(int, str(n))))

def b9_short(r, lv):
    q = b9_digit(r, lv, True); return dict(en=q['en'] + ' (enter the digit)', vi=q['vi'] + ' (nhập chữ số)', key=q['opts'][0].split('=')[1], ee=q['ee'], ev=q['ev'])

def b9_short2(r, lv):
    q = b9_last(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L9_GROUPS = [[('mcq', b9_test), ('mcq', b9_last), ('mcq', b9_test)], [('tf', TFQ(TF9)), ('tf', b9_tf_calc)], [('short', b9_short), ('short', b9_short2)],
             [('mcq', b9_test), ('mcq', b9_multi), ('mcq', b9_test)], [('mcq', b9_digit), ('mcq', b9_multi), ('mcq', b9_digit)],
             [('mcq', b9_multi), ('mcq', b9_digit), ('mcq', b9_share)], [('mcq', b9_share), ('mcq', b9_digit), ('mcq', b9_share)]]

# =====================================================================================================
# BÀI 10. SỐ NGUYÊN TỐ
# =====================================================================================================
def _b10_prime(r, lv):
    k = PICK(r, ['prime', 'comp']); lo, hi = PICK(r, [(10, 60), (20, 100), (50, 150)])
    P_ = [x for x in range(lo, hi) if isprime(x)]; C = [x for x in range(lo, hi) if not isprime(x) and x % 2 and x % 5]
    if k == 'prime': g = PICK(r, P_); bads = r.sample(C, 3)
    else: g = PICK(r, C); bads = r.sample(P_, 3)
    return Q4('Which number is a %s number?' % ('prime' if k == 'prime' else 'composite'), 'Số nào là %s?' % ('số nguyên tố' if k == 'prime' else 'hợp số'), str(g), [str(b) for b in bads],
              ('%d has exactly two factors.' % g) if k == 'prime' else ('\\(%d=%s\\) has more than two factors.' % (g, pfs(pf(g)))), ('%d chỉ có hai ước.' % g) if k == 'prime' else ('\\(%d=%s\\) có nhiều hơn hai ước.' % (g, pfs(pf(g)))))

def b10_factorize(r, lv):
    while True:
        n = PICK(r, [r.randint(24, 400), r.randint(400, 1500)]); f = pf(n)
        if len(f) >= 2 and sum(f.values()) >= 3: break
    good = pfs(f); bad1 = None
    ps = sorted(f); bads = []
    # lỗi: để lại hợp số
    p0 = ps[0]
    if f[p0] >= 2: g2 = dict(f); g2[p0] -= 2; g2 = {k: v for k, v in g2.items() if v}; bads.append(str(p0 * p0) + '\\cdot ' + pfs(g2) if g2 else str(p0 * p0))
    bads.append(pfs({p: e + (1 if p == ps[-1] else 0) for p, e in f.items()}))
    bads.append(pfs({p: (e - 1 if p == ps[0] else e) for p, e in f.items() if not (p == ps[0] and e == 1)}) if f[ps[0]] > 1 else pfs({p: e + (1 if p == ps[0] else 0) for p, e in f.items()}))
    if len(ps) >= 2:
        g3 = dict(f); g3[ps[0]] -= 1; g3[ps[1]] -= 1; g3 = {k: v for k, v in g3.items() if v}
        bads.append(str(ps[0] * ps[1]) + ('\\cdot ' + pfs(g3) if g3 else ''))
    return Q4('Write \\(%d\\) as a product of prime factors.' % n, 'Phân tích \\(%d\\) ra thừa số nguyên tố.' % n, '%d=%s' % (n, good), ['%d=%s' % (n, b) for b in bads if b != good],
              'Divide repeatedly by the smallest prime: \\(%d=%s\\).' % (n, good), 'Chia liên tiếp cho các số nguyên tố từ nhỏ đến lớn: \\(%d=%s\\).' % (n, good))

def b10_rect(r, lv):
    n = PICK(r, [x for x in range(20, 80)]); comp = not isprime(n)
    nm = PICK(r, NAMES); ob = PICK(r, [('square tiles', 'viên gạch vuông'), ('chairs', 'chiếc ghế'), ('photos', 'bức ảnh')])
    good = tx('Yes, because %d is a composite number' % n, 'Có, vì %d là hợp số' % n) if comp else tx('No, because %d is a prime number' % n, 'Không, vì %d là số nguyên tố' % n)
    alt = tx('No, because %d is a prime number' % n, 'Không, vì %d là số nguyên tố' % n) if comp else tx('Yes, because %d is a composite number' % n, 'Có, vì %d là hợp số' % n)
    d = next((x for x in range(2, n) if n % x == 0), None)
    return Q4('%s wants to arrange %d %s in a rectangle with at least 2 rows and at least 2 in each row. Is it possible?' % (nm, n, ob[0]), 'Bạn %s muốn xếp %d %s thành hình chữ nhật có ít nhất 2 hàng, mỗi hàng ít nhất 2 chiếc. Có xếp được không?' % (nm, n, ob[1]),
              good, [alt, tx('Yes, always', 'Có, luôn xếp được'), tx('Only if %d is even' % n, 'Chỉ khi %d là số chẵn' % n)],
              ('\\(%d=%d\\cdot %d\\).' % (n, d, n // d)) if comp else '%d has only the factors 1 and %d.' % (n, n), ('\\(%d=%d\\cdot %d\\).' % (n, d, n // d)) if comp else '%d chỉ có hai ước là 1 và %d.' % (n, n))

def b10_primefac(r, lv):
    n = PICK(r, [r.randint(30, 500) for _ in range(5)]); f = pf(n)
    if len(f) < 2: raise AssertionError
    ps = sorted(f); bads = [ps + [ps[-1] + 2 if isprime(ps[-1] + 2) else 7 if 7 not in ps else 11], ps[:-1] if len(ps) > 1 else ps + [2], sorted(set(facs(n)) - {1, n})[:len(ps) + 1]]
    return Q4('What are the prime factors of %d?' % n, 'Các ước nguyên tố của %d là' % n, FL(ps), [FL(b) for b in bads if b != ps], '\\(%d=%s\\).' % (n, pfs(f)), '\\(%d=%s\\).' % (n, pfs(f)))

b10_prime = _board(_b10_prime)

TF10 = [('2 is the only even prime number.', '2 là số nguyên tố chẵn duy nhất.', True), ('1 is a prime number.', '1 là số nguyên tố.', False), ('0 and 1 are neither prime nor composite.', 'Số 0 và số 1 không là số nguyên tố, cũng không là hợp số.', True),
        ('Every odd number is prime.', 'Mọi số lẻ đều là số nguyên tố.', False), ('A composite number has more than two factors.', 'Hợp số có nhiều hơn hai ước.', True), ('\\(60=2^2\\cdot 3\\cdot 5\\).', '\\(60=2^2\\cdot 3\\cdot 5\\).', True)]

def b10_tf_calc(r, lv):
    n = r.randint(20, 120); ok = r.random() < .5; claim = isprime(n) == ok
    return dict(en='%d is a %s number.' % (n, 'prime' if claim else 'composite'), vi='%d là %s.' % (n, 'số nguyên tố' if claim else 'hợp số'), ans=ok,
                ee=('%d has exactly two factors.' % n) if isprime(n) else '\\(%d=%s\\).' % (n, pfs(pf(n))), ev=('%d chỉ có hai ước.' % n) if isprime(n) else '\\(%d=%s\\).' % (n, pfs(pf(n))))

def b10_short(r, lv):
    a = r.randint(1, 60); b = a + r.randint(10, 30); n = sum(1 for x in range(a, b + 1) if isprime(x))
    return dict(en='How many prime numbers are there from %d to %d (inclusive)?' % (a, b), vi='Có bao nhiêu số nguyên tố từ %d đến %d (kể cả hai số đó)?' % (a, b), key=str(n),
                ee='Primes: %s.' % ', '.join(str(x) for x in range(a, b + 1) if isprime(x)), ev='Các số nguyên tố: %s.' % '; '.join(str(x) for x in range(a, b + 1) if isprime(x)))

def b10_short2(r, lv):
    n = r.randint(30, 400); f = pf(n); p = max(f)
    if len(f) < 2: raise AssertionError
    return dict(en='What is the largest prime factor of %d?' % n, vi='Ước nguyên tố lớn nhất của %d là số nào?' % n, key=str(p), ee='\\(%d=%s\\).' % (n, pfs(f)), ev='\\(%d=%s\\).' % (n, pfs(f)))

L10_GROUPS = [[('mcq', b10_prime), ('mcq', b10_factorize), ('mcq', b10_prime)], [('tf', TFQ(TF10)), ('tf', b10_tf_calc)], [('short', b10_short), ('short', b10_short2)],
              [('mcq', b10_prime), ('mcq', b10_primefac), ('mcq', b10_prime)], [('mcq', b10_factorize), ('mcq', b10_primefac), ('mcq', b10_factorize)],
              [('mcq', b10_factorize), ('mcq', b10_rect), ('mcq', b10_primefac)], [('mcq', b10_rect), ('mcq', b10_factorize), ('mcq', b10_rect)]]

# =====================================================================================================
# BÀI 11. ƯỚC CHUNG. ƯỚC CHUNG LỚN NHẤT
# =====================================================================================================
def gcf_s(args, lang): return ('\\text{GCF}(%s)' if lang == 0 else '\\text{ƯCLN}(%s)') % ', '.join(map(str, args))

def _pair(r, lo=2, hi=12):
    while True:
        g = r.randint(lo, hi); a, b = g * r.randint(2, 12), g * r.randint(2, 12)
        if math.gcd(a, b) == g and a != b and a < 400 and b < 400: return a, b, g

def b11_common(r, lv):
    a, b, g = _pair(r); C = facs(g); Fa = facs(a)
    bads = [Fa, C[:-1] if len(C) > 1 else C + [a], sorted(set(C) | {min(a, b)}) if min(a, b) not in C else C + [a]]
    return Q4('Which list gives all the common factors of %d and %d?' % (a, b), 'Tập hợp các ước chung của %d và %d là' % (a, b), '\\{%s\\}' % FL(C), ['\\{%s\\}' % FL(x) for x in bads if x != C],
              'The common factors are the factors of the GCF \\(%d\\).' % g, 'Các ước chung là các ước của ƯCLN bằng \\(%d\\).' % g)

def b11_gcf(r, lv):
    a, b, g = _pair(r); three = r.random() < .3
    if three:
        c = g * r.randint(2, 12)
        if math.gcd(math.gcd(a, b), c) != g: raise AssertionError
        args = [a, b, c]
    else: args = [a, b]
    L = lcm(a, b)
    return Q4('Find \\(%s\\).' % gcf_s(args, 0), 'Tìm \\(%s\\).' % gcf_s(args, 1), str(g), [str(x) for x in [L if L < 2000 else g * 2, g * 2 if a % (2 * g) == 0 and b % (2 * g) == 0 else (g // 2 if g % 2 == 0 and g > 2 else g + 1), min(args) if min(args) != g else g * 3]],
              'Factorize: %s; take the common primes with the smallest exponents: \\(%d\\).' % (', '.join('\\(%d=%s\\)' % (x, pfs(pf(x))) for x in args), g),
              'Phân tích: %s; lấy các thừa số chung với số mũ nhỏ nhất: \\(%d\\).' % (', '.join('\\(%d=%s\\)' % (x, pfs(pf(x))) for x in args), g))

def _b11_coprime(r, lv):
    while True:
        a, b = r.randint(8, 60), r.randint(8, 60)
        if math.gcd(a, b) == 1 and a != b and not isprime(a) and not isprime(b): break
    bads = []
    while len(bads) < 3:
        x, y = r.randint(6, 60), r.randint(6, 60)
        if math.gcd(x, y) > 1 and x != y: bads.append((x, y))
    f = lambda p: tx('%d and %d' % p, '%d và %d' % p)
    return Q4('Which pair of numbers is coprime?', 'Cặp số nào là hai số nguyên tố cùng nhau?', f((a, b)), [f(p) for p in bads], '\\(%s=1\\).' % gcf_s([a, b], 0), '\\(%s=1\\).' % gcf_s([a, b], 1))

def b11_simplify(r, lv):
    while True:
        p, q = r.randint(1, 15), r.randint(2, 16)
        if math.gcd(p, q) == 1 and p != q: break
    g = r.randint(2, 12); a, b = p * g, q * g; small = next(d for d in range(2, g + 1) if g % d == 0)
    bads = ['\\dfrac{%d}{%d}' % (a // small, b // small) if small != g else '\\dfrac{%d}{%d}' % (q, p), '\\dfrac{%d}{%d}' % (q, p), '\\dfrac{%d}{%d}' % (p + 1, q) if math.gcd(p + 1, q) == 1 else '\\dfrac{%d}{%d}' % (p, q + 1)]
    return Q4('Simplify \\(\\dfrac{%d}{%d}\\) to its simplest form.' % (a, b), 'Rút gọn phân số \\(\\dfrac{%d}{%d}\\) về phân số tối giản.' % (a, b), '\\dfrac{%d}{%d}' % (p, q), bads,
              'Divide the numerator and denominator by \\(%s=%d\\).' % (gcf_s([a, b], 0), g), 'Chia cả tử và mẫu cho \\(%s=%d\\).' % (gcf_s([a, b], 1), g))

def b11_share(r, lv):
    a, b, g = _pair(r, 4, 15); ob = PICK(r, [('notebooks', 'quyển vở', 'pens', 'cây bút'), ('apples', 'quả táo', 'oranges', 'quả cam'), ('red balloons', 'bóng bay đỏ', 'blue balloons', 'bóng bay xanh')])
    return Q4('%d %s and %d %s are packed into identical gift bags with no items left over. What is the greatest number of gift bags?' % (a, ob[0], b, ob[2]), 'Có %d %s và %d %s, chia đều vào các túi quà như nhau, không thừa. Có thể chia được nhiều nhất bao nhiêu túi?' % (a, ob[1], b, ob[3]),
              str(g), [str(x) for x in [g // 2 if g % 2 == 0 else g + 2, a // g + b // g, lcm(a, b) if lcm(a, b) < 999 else g * 2]], 'The number of bags is \\(%s=%d\\); each bag has %d %s and %d %s.' % (gcf_s([a, b], 0), g, a // g, ob[0], b // g, ob[2]),
              'Số túi nhiều nhất là \\(%s=%d\\); mỗi túi có %d %s và %d %s.' % (gcf_s([a, b], 1), g, a // g, ob[1], b // g, ob[3]))

def b11_square(r, lv):
    a, b, g = _pair(r, 3, 20)
    return Q4('A rectangular floor is %d dm by %d dm. It is covered with identical square tiles with no cutting. What is the largest possible side of a tile?' % (a, b), 'Một nền nhà hình chữ nhật kích thước %d dm × %d dm được lát kín bằng các viên gạch hình vuông như nhau, không phải cắt. Cạnh viên gạch lớn nhất là bao nhiêu?' % (a, b),
              '%d\\text{ dm}' % g, ['%d\\text{ dm}' % x for x in [g // 2 if g % 2 == 0 else g + 1, min(a, b), lcm(a, b) if lcm(a, b) < 999 else g * 2]],
              'The side must be a common factor of %d and %d; the largest is \\(%d\\).' % (a, b, g), 'Cạnh viên gạch là ước chung của %d và %d; lớn nhất là \\(%d\\).' % (a, b, g))

b11_coprime = _board(_b11_coprime, ('four pairs of numbers', 'bốn cặp số'))

TF11 = [('Two consecutive natural numbers are always coprime.', 'Hai số tự nhiên liên tiếp luôn nguyên tố cùng nhau.', True), ('The GCF of two numbers is always one of the numbers.', 'ƯCLN của hai số luôn bằng một trong hai số đó.', False),
        ('If \\(a\\ \\vdots\\ b\\) then the GCF of \\(a\\) and \\(b\\) is \\(b\\).', 'Nếu \\(a\\ \\vdots\\ b\\) thì ƯCLN của \\(a\\) và \\(b\\) là \\(b\\).', True), ('A fraction is in simplest form when the GCF of the numerator and the denominator is 1.', 'Phân số tối giản khi ƯCLN của tử và mẫu bằng 1.', True),
        ('All common factors of two numbers are factors of their GCF.', 'Mọi ước chung của hai số đều là ước của ƯCLN của chúng.', True), ('Two even numbers can be coprime.', 'Hai số chẵn có thể nguyên tố cùng nhau.', False)]

def b11_tf_calc(r, lv):
    a, b, g = _pair(r); ok = r.random() < .5; c = g if ok else PICK(r, [g * 2, g // 2 if g > 2 and g % 2 == 0 else g + 1, min(a, b)])
    if (c == g) != ok: raise AssertionError
    return dict(en='The GCF of %d and %d is %d.' % (a, b, c), vi='ƯCLN của %d và %d là %d.' % (a, b, c), ans=ok, ee='\\(%s=%d\\).' % (gcf_s([a, b], 0), g), ev='\\(%s=%d\\).' % (gcf_s([a, b], 1), g))

def b11_short(r, lv):
    q = b11_gcf(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b11_short2(r, lv):
    q = b11_share(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L11_GROUPS = [[('mcq', b11_common), ('mcq', b11_gcf), ('mcq', b11_common)], [('tf', TFQ(TF11)), ('tf', b11_tf_calc)], [('short', b11_short), ('short', b11_short2)],
              [('mcq', b11_gcf), ('mcq', b11_common), ('mcq', b11_coprime)], [('mcq', b11_gcf), ('mcq', b11_simplify), ('mcq', b11_gcf)],
              [('mcq', b11_simplify), ('mcq', b11_coprime), ('mcq', b11_share)], [('mcq', b11_share), ('mcq', b11_square), ('mcq', b11_simplify)]]

# =====================================================================================================
# BÀI 12. BỘI CHUNG. BỘI CHUNG NHỎ NHẤT
# =====================================================================================================
def lcm_s(args, lang): return ('\\text{LCM}(%s)' if lang == 0 else '\\text{BCNN}(%s)') % ', '.join(map(str, args))

def _lpair(r):
    while True:
        a, b = r.randint(3, 30), r.randint(3, 30)
        if a != b and math.gcd(a, b) > 1 and lcm(a, b) not in (a, b) and lcm(a, b) <= 300: return a, b, lcm(a, b)

def b12_lcm(r, lv):
    a, b, L = _lpair(r); three = r.random() < .3
    args = [a, b]
    if three:
        c = r.randint(3, 20); L3 = lcm(L, c)
        if L3 > 600 or c in (a, b): raise AssertionError
        args, L = [a, b, c], L3
    P_ = math.prod(args)
    return Q4('Find \\(%s\\).' % lcm_s(args, 0), 'Tìm \\(%s\\).' % lcm_s(args, 1), str(L), [str(x) for x in [P_ if P_ != L else L * 2, L + max(args), math.gcd(a, b), L * 2]],
              'Factorize and take every prime with its largest exponent: \\(%d\\).' % L, 'Phân tích ra thừa số nguyên tố, lấy mọi thừa số với số mũ lớn nhất: \\(%d\\).' % L)

def b12_common(r, lv):
    a, b, L = _lpair(r); lim = L * r.randint(3, 5) + r.randint(1, L - 1); C = list(range(0, lim, L))
    return Q4('Which list gives all the common multiples of %d and %d that are less than %d?' % (a, b, lim), 'Các bội chung của %d và %d nhỏ hơn %d là' % (a, b, lim), FL(C), [FL(C[1:]), FL(C[:-1]), FL(list(range(0, lim, a * b))) if a * b != L else FL(C + [C[-1] + L])],
              'Common multiples are the multiples of \\(%s=%d\\).' % (lcm_s([a, b], 0), L), 'Các bội chung là bội của \\(%s=%d\\).' % (lcm_s([a, b], 1), L))

def b12_lcd(r, lv):
    while True:
        p, a, q, b = r.randint(1, 9), r.randint(3, 18), r.randint(1, 9), r.randint(3, 18)
        if a != b and math.gcd(p, a) == 1 and math.gcd(q, b) == 1 and p < a and q < b and math.gcd(a, b) > 1: break
    L = lcm(a, b)
    return Q4('What is the least common denominator of \\(\\dfrac{%d}{%d}\\) and \\(\\dfrac{%d}{%d}\\)?' % (p, a, q, b), 'Mẫu chung nhỏ nhất của hai phân số \\(\\dfrac{%d}{%d}\\) và \\(\\dfrac{%d}{%d}\\) là' % (p, a, q, b),
              str(L), [str(x) for x in [a * b if a * b != L else L * 2, math.gcd(a, b), a + b]], 'It is \\(%s=%d\\).' % (lcm_s([a, b], 0), L), 'Đó là \\(%s=%d\\).' % (lcm_s([a, b], 1), L))

def b12_bus(r, lv):
    a, b, L = _lpair(r); h = r.randint(6, 8); ob = PICK(r, [('Bus line A leaves the station every %d minutes and bus line B every %d minutes. Both leave together at %d:00. After how many minutes do they next leave together?', 'Xe buýt tuyến A cứ %d phút xuất bến một lần, tuyến B cứ %d phút một lần. Lúc %d giờ hai xe cùng xuất bến. Sau ít nhất bao nhiêu phút hai xe lại cùng xuất bến?'),
                                                           ('Two lighthouses flash every %d seconds and every %d seconds. They flash together at %d o’clock exactly. After how many seconds do they next flash together?', 'Hai ngọn hải đăng cứ %d giây và %d giây lại chớp sáng một lần. Đúng %d giờ hai ngọn cùng chớp. Sau ít nhất bao nhiêu giây chúng lại cùng chớp?')])
    return Q4(ob[0] % (a, b, h), ob[1] % (a, b, h), str(L), [str(x) for x in [a * b if a * b != L else L * 2, a + b, math.gcd(a, b)]],
              'The answer is \\(%s=%d\\).' % (lcm_s([a, b], 0), L), 'Đáp số là \\(%s=%d\\).' % (lcm_s([a, b], 1), L))

def b12_rows(r, lv):
    a, b, c = PICK(r, [(12, 15, 18), (10, 12, 15), (8, 10, 12), (6, 8, 10), (9, 12, 15)]); L = lcm(lcm(a, b), c); lo = L * r.randint(2, 4) - r.randint(1, L - 1); hi = lo + L - 1
    n = next(x for x in range(lo, hi + 1) if x % L == 0)
    return Q4('The number of students of a school is between %d and %d. When they line up in rows of %d, %d or %d, there is no one left over. How many students are there?' % (lo, hi, a, b, c),
              'Số học sinh của một trường trong khoảng từ %d đến %d. Khi xếp hàng %d, hàng %d, hàng %d đều vừa đủ. Trường có bao nhiêu học sinh?' % (lo, hi, a, b, c),
              str(n), [str(x) for x in [n - L if n - L >= lo else n + a, n + b * 2, a * b * c if a * b * c != n else n + 1] if x != n],
              'The number is a multiple of \\(%s=%d\\) between %d and %d.' % (lcm_s([a, b, c], 0), L, lo, hi), 'Số học sinh là bội của \\(%s=%d\\) trong khoảng từ %d đến %d.' % (lcm_s([a, b, c], 1), L, lo, hi))

TF12 = [('0 is a common multiple of any two non-zero numbers.', 'Số 0 là bội chung của hai số khác 0 bất kì.', True), ('The LCM of two coprime numbers is their product.', 'BCNN của hai số nguyên tố cùng nhau bằng tích của chúng.', True),
        ('If \\(a\\ \\vdots\\ b\\) then the LCM of \\(a\\) and \\(b\\) is \\(a\\).', 'Nếu \\(a\\ \\vdots\\ b\\) thì BCNN của \\(a\\) và \\(b\\) là \\(a\\).', True), ('The LCM of two numbers is always their product.', 'BCNN của hai số luôn bằng tích của chúng.', False),
        ('Every common multiple of two numbers is a multiple of their LCM.', 'Mọi bội chung của hai số đều là bội của BCNN của chúng.', True), ('The LCM of 4 and 6 is 24.', 'BCNN của 4 và 6 là 24.', False)]

def b12_tf_calc(r, lv):
    a, b, L = _lpair(r); ok = r.random() < .5; c = L if ok else a * b
    return dict(en='The LCM of %d and %d is %d.' % (a, b, c), vi='BCNN của %d và %d là %d.' % (a, b, c), ans=ok, ee='\\(%s=%d\\).' % (lcm_s([a, b], 0), L), ev='\\(%s=%d\\).' % (lcm_s([a, b], 1), L))

def b12_short(r, lv):
    a, b, L = _lpair(r)
    return dict(en='Find \\(%s\\).' % lcm_s([a, b], 0), vi='Tìm \\(%s\\).' % lcm_s([a, b], 1), key=str(L), ee='\\(%d\\).' % L, ev='\\(%d\\).' % L)

def b12_short2(r, lv):
    q = b12_bus(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L12_GROUPS = [[('mcq', b12_lcm), ('mcq', b12_common), ('mcq', b12_lcm)], [('tf', TFQ(TF12)), ('tf', b12_tf_calc)], [('short', b12_short), ('short', b12_short2)],
              [('mcq', b12_common), ('mcq', b12_lcm), ('mcq', b12_common)], [('mcq', b12_lcm), ('mcq', b12_lcd), ('mcq', b12_lcm)],
              [('mcq', b12_lcd), ('mcq', b12_bus), ('mcq', b12_rows)], [('mcq', b12_bus), ('mcq', b12_rows), ('mcq', b12_lcd)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
