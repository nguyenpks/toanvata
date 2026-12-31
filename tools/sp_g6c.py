# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 4. Một số hình phẳng trong thực tiễn (Bài 18–20).
Bám theo TLTA Toán 6 (2026), Lesson 18–20 và SGK KNTT 6. Q13: dùng góc, số đo góc như SGK; Q14: các bước vẽ hình; công thức diện tích."""
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ
from sp_g6 import G, P

SH = {'tri': ('equilateral triangle', 'tam giác đều', 3, 60), 'sq': ('square', 'hình vuông', 4, 90), 'hex': ('regular hexagon', 'lục giác đều', 6, 120)}
def sh(k, i): return SH[k][i]
def CTX(f):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); c = '6' + PICK(r, 'ABCDEGH'); n = r.randint(1, 9)
        q['en'] = 'Task %d for %s (class %s): ' % (n, nm, c) + q['en']; q['vi'] = 'Nhiệm vụ %d của bạn %s (lớp %s): ' % (n, nm, c) + q['vi']; return q
    g.__name__ = f.__name__; return g
def U(x, u='cm'): return '%s\\text{ %s}' % (G(x), u)
def U2(x, u='cm'): return '%s\\text{ %s}^2' % (G(x), u)

# =====================================================================================================
# BÀI 18. HÌNH TAM GIÁC ĐỀU. HÌNH VUÔNG. HÌNH LỤC GIÁC ĐỀU
# =====================================================================================================
PROPS18 = [  # (en, vi, shape đúng)
 ('has three equal sides and three angles of 60°', 'có ba cạnh bằng nhau và ba góc bằng 60°', 'tri'),
 ('has four equal sides and four right angles', 'có bốn cạnh bằng nhau và bốn góc vuông', 'sq'),
 ('has six equal sides and six angles of 120°', 'có sáu cạnh bằng nhau và sáu góc bằng 120°', 'hex'),
 ('has two equal diagonals that are perpendicular to each other', 'có hai đường chéo bằng nhau và vuông góc với nhau', 'sq'),
 ('can be divided into six equilateral triangles', 'có thể chia thành sáu tam giác đều', 'hex'),
 ('has three equal main diagonals', 'có ba đường chéo chính bằng nhau', 'hex'),
 ('has no diagonals', 'không có đường chéo nào', 'tri')]
def b18_which(r, lv):
    en, vi, k = PICK(r, PROPS18); bads = [x for x in SH if x != k]
    alt = [('rectangle that is not a square', 'hình chữ nhật không phải hình vuông'), ('rhombus that is not a square', 'hình thoi không phải hình vuông'), ('pentagon', 'ngũ giác')]
    return Q4('Which shape %s?' % en, 'Hình nào %s?' % vi, tx(sh(k, 0), sh(k, 1)), [tx(sh(x, 0), sh(x, 1)) for x in bads] + [tx(*PICK(r, alt))],
              'A%s %s %s.' % ('n' if k == 'tri' else '', sh(k, 0), en), '%s %s.' % (sh(k, 1)[0].upper() + sh(k, 1)[1:], vi))

def b18_perim(r, lv):
    k = PICK(r, list(SH)); a = r.randint(2, 25); n = sh(k, 2); w = PICK(r, ['P', 'side'])
    nm = PICK(r, [('a tile', 'một viên gạch', 'cm'), ('a sticker', 'một miếng dán', 'cm'), ('a flower bed', 'một bồn hoa', 'm'), ('a table top', 'một mặt bàn', 'dm')]); u = nm[2]
    if w == 'P':
        return Q4('%s has the shape of a%s %s with side %d %s. What is its perimeter?' % (nm[0][0].upper() + nm[0][1:], 'n' if k == 'tri' else '', sh(k, 0), a, u), '%s có dạng %s cạnh %d %s. Chu vi của nó là bao nhiêu?' % (nm[1][0].upper() + nm[1][1:], sh(k, 1), a, u),
                  U(n * a, u), [U(x, u) for x in [a * a, (n - 1) * a, (n + 1) * a, 2 * a] if x != n * a][:3], '%d equal sides: \\(%d\\cdot %d=%d\\) %s.' % (n, n, a, n * a, u), '%d cạnh bằng nhau: \\(%d\\cdot %d=%d\\) %s.' % (n, n, a, n * a, u))
    p = n * a
    return Q4('A%s %s has perimeter %d cm. How long is each side?' % ('n' if k == 'tri' else '', sh(k, 0), p), 'Một %s có chu vi %d cm. Mỗi cạnh dài bao nhiêu?' % (sh(k, 1), p),
              U(a), [U(x) for x in [p // 2 if p // 2 != a else a + 1, a + 1, a * 2 if a * 2 != p else a + 2] if x != a], '\\(%d\\div %d=%d\\) cm.' % (p, n, a), '\\(%d:%d=%d\\) cm.' % (p, n, a))

def b18_angle(r, lv):
    k = PICK(r, ['tri', 'sq', 'hex', 'center', 'hexdiag'])
    if k in SH:
        v = sh(k, 3)
        return Q4('What is the measure of each angle of a%s %s?' % ('n' if k == 'tri' else '', sh(k, 0)), 'Mỗi góc của %s có số đo bằng bao nhiêu?' % sh(k, 1), '%d^{\\circ}' % v, ['%d^{\\circ}' % x for x in [60, 90, 120, 180, 100] if x != v][:3],
                  'Each angle of a%s %s is \\(%d^{\\circ}\\).' % ('n' if k == 'tri' else '', sh(k, 0), v), 'Mỗi góc của %s bằng \\(%d^{\\circ}\\).' % (sh(k, 1), v))
    if k == 'center':
        return Q4('Regular hexagon \\(ABCDEF\\) has center \\(O\\). What is the measure of \\(\\widehat{AOB}\\)?', 'Lục giác đều \\(ABCDEF\\) có tâm \\(O\\). Số đo góc \\(\\widehat{AOB}\\) là', '60^{\\circ}', ['120^{\\circ}', '90^{\\circ}', '30^{\\circ}'],
                  'Triangle \\(OAB\\) is equilateral, so \\(\\widehat{AOB}=60^{\\circ}\\).', 'Tam giác \\(OAB\\) đều nên \\(\\widehat{AOB}=60^{\\circ}\\).')
    return Q4('Square \\(ABCD\\) has diagonals \\(AC\\) and \\(BD\\) meeting at \\(O\\). What is the measure of \\(\\widehat{AOB}\\)?', 'Hình vuông \\(ABCD\\) có hai đường chéo \\(AC, BD\\) cắt nhau tại \\(O\\). Số đo góc \\(\\widehat{AOB}\\) là', '90^{\\circ}', ['60^{\\circ}', '45^{\\circ}', '120^{\\circ}'],
              'The diagonals of a square are perpendicular.', 'Hai đường chéo của hình vuông vuông góc với nhau.')

def b18_hex(r, lv):
    a = r.randint(2, 12); k = PICK(r, ['P', 'diag', 'all', 'tri'])
    if k == 'P':
        return Q4('A regular hexagon is made of six equilateral triangles with side %d cm. What is the perimeter of the hexagon?' % a, 'Một lục giác đều được ghép từ sáu tam giác đều cạnh %d cm. Chu vi lục giác đều là bao nhiêu?' % a,
                  U(6 * a), [U(x) for x in [18 * a, 3 * a, 12 * a]], 'The hexagon has 6 sides, each %d cm.' % a, 'Lục giác đều có 6 cạnh, mỗi cạnh %d cm.' % a)
    if k == 'diag':
        return Q4('A regular hexagon has side %d cm. How long is each main diagonal (such as \\(AD\\))?' % a, 'Một lục giác đều có cạnh %d cm. Mỗi đường chéo chính (như \\(AD\\)) dài bao nhiêu?' % a,
                  U(2 * a), [U(x) for x in [a, 3 * a, 6 * a]], 'A main diagonal is made of two sides of the equilateral triangles: \\(2\\cdot %d\\).' % a, 'Đường chéo chính gồm hai cạnh của các tam giác đều: \\(2\\cdot %d\\).' % a)
    if k == 'all':
        return Q4('A regular hexagon with side %d cm is divided into six equilateral triangles by its three main diagonals. What is the total length of all the lines drawn (sides and main diagonals)?' % a,
                  'Một lục giác đều cạnh %d cm được chia thành sáu tam giác đều bởi ba đường chéo chính. Tổng độ dài các đoạn thẳng đã vẽ (các cạnh và ba đường chéo chính) là bao nhiêu?' % a,
                  U(12 * a), [U(x) for x in [6 * a, 9 * a, 18 * a]], '6 sides of %d cm and 3 diagonals of %d cm: \\(6\\cdot %d+3\\cdot %d=%d\\).' % (a, 2 * a, a, 2 * a, 12 * a), '6 cạnh dài %d cm và 3 đường chéo dài %d cm: \\(6\\cdot %d+3\\cdot %d=%d\\).' % (a, 2 * a, a, 2 * a, 12 * a))
    return Q4('How many equilateral triangles are formed when the three main diagonals of a regular hexagon are drawn?', 'Vẽ ba đường chéo chính của một lục giác đều. Có bao nhiêu tam giác đều nhỏ được tạo thành?',
              '6', ['3', '4', '12'], 'The center joins to the six vertices: 6 equilateral triangles.', 'Tâm nối với sáu đỉnh: 6 tam giác đều.')

def b18_count(r, lv):
    k = PICK(r, ['sqdiag', 'hexdiag', 'righttri', 'vert'])
    if k == 'sqdiag': return Q4('How many diagonals does a square have?', 'Hình vuông có bao nhiêu đường chéo?', '2', ['1', '4', '0'], '\\(AC\\) and \\(BD\\).', '\\(AC\\) và \\(BD\\).')
    if k == 'hexdiag': return Q4('How many main diagonals (through the center) does a regular hexagon \\(ABCDEF\\) have?', 'Lục giác đều \\(ABCDEF\\) có bao nhiêu đường chéo chính (đi qua tâm)?', '3', ['6', '2', '9'], '\\(AD, BE, CF\\).', '\\(AD, BE, CF\\).')
    if k == 'righttri': return Q4('Square \\(ABCD\\): how many right triangles have their three vertices among \\(A, B, C, D\\)?', 'Hình vuông \\(ABCD\\): có bao nhiêu tam giác vuông có ba đỉnh là ba trong bốn điểm \\(A, B, C, D\\)?', '4', ['2', '3', '6'],
                                  '\\(ABC, BCD, CDA, DAB\\).', '\\(ABC, BCD, CDA, DAB\\).')
    return Q4('How many vertices does a regular hexagon have?', 'Lục giác đều có bao nhiêu đỉnh?', '6', ['5', '8', '12'], 'A hexagon has 6 vertices and 6 sides.', 'Lục giác có 6 đỉnh và 6 cạnh.')

def b18_wire(r, lv):
    k = PICK(r, list(SH)); n = sh(k, 2); a = r.randint(3, 20); L = n * a; nm = PICK(r, NAMES)
    return Q4('%s bends a wire of length %d cm into a%s %s, using all the wire. How long is each side?' % (nm, L, 'n' if k == 'tri' else '', sh(k, 0)), 'Bạn %s uốn một đoạn dây thép dài %d cm thành một %s (dùng hết dây). Mỗi cạnh dài bao nhiêu?' % (nm, L, sh(k, 1)),
              U(a), [U(x) for x in [L // 2 if L // 2 != a else a + 2, a + 1, a - 1] if x > 0 and x != a], '\\(%d\\div %d=%d\\) cm.' % (L, n, a), '\\(%d:%d=%d\\) cm.' % (L, n, a))

def b18_steps(r, lv):
    k = PICK(r, ['tri', 'sq', 'hex'])
    if k == 'tri':
        return Q4('To construct an equilateral triangle \\(ABC\\) with side 5 cm using a ruler and a protractor, after drawing \\(AB=5\\) cm we next…', 'Để vẽ tam giác đều \\(ABC\\) cạnh 5 cm bằng thước thẳng và thước đo góc, sau khi vẽ \\(AB=5\\) cm, bước tiếp theo là',
                  tx('draw a ray \\(Ax\\) with \\(\\widehat{BAx}=60^{\\circ}\\)', 'vẽ tia \\(Ax\\) sao cho \\(\\widehat{BAx}=60^{\\circ}\\)'), [tx('draw a ray \\(Ax\\) with \\(\\widehat{BAx}=90^{\\circ}\\)', 'vẽ tia \\(Ax\\) sao cho \\(\\widehat{BAx}=90^{\\circ}\\)'), tx('draw a ray \\(Ax\\) with \\(\\widehat{BAx}=120^{\\circ}\\)', 'vẽ tia \\(Ax\\) sao cho \\(\\widehat{BAx}=120^{\\circ}\\)'), tx('draw \\(BC=10\\) cm', 'vẽ \\(BC=10\\) cm')],
                  'Each angle of an equilateral triangle is \\(60^{\\circ}\\).', 'Mỗi góc của tam giác đều bằng \\(60^{\\circ}\\).')
    if k == 'sq':
        return Q4('To construct a square \\(ABCD\\) with side 4 cm using a ruler and a set square, after drawing \\(AB=4\\) cm we next…', 'Để vẽ hình vuông \\(ABCD\\) cạnh 4 cm bằng thước thẳng và ê ke, sau khi vẽ \\(AB=4\\) cm, bước tiếp theo là',
                  tx('draw a line through \\(A\\) perpendicular to \\(AB\\) and mark \\(AD=4\\) cm', 'vẽ đường thẳng qua \\(A\\) vuông góc với \\(AB\\), lấy \\(AD=4\\) cm'), [tx('draw \\(AD=4\\) cm at an angle of \\(60^{\\circ}\\)', 'vẽ \\(AD=4\\) cm tạo với \\(AB\\) góc \\(60^{\\circ}\\)'), tx('draw the diagonal \\(AC=4\\) cm', 'vẽ đường chéo \\(AC=4\\) cm'), tx('draw \\(AD=8\\) cm perpendicular to \\(AB\\)', 'vẽ \\(AD=8\\) cm vuông góc với \\(AB\\)')],
                  'A square has four right angles and four equal sides.', 'Hình vuông có bốn góc vuông và bốn cạnh bằng nhau.')
    return Q4('A regular hexagon can be drawn by placing six equilateral triangles around a common vertex \\(O\\). What do the angles at \\(O\\) add up to?', 'Có thể vẽ lục giác đều bằng cách ghép sáu tam giác đều chung đỉnh \\(O\\). Tổng các góc tại \\(O\\) bằng bao nhiêu?',
              '360^{\\circ}', ['180^{\\circ}', '120^{\\circ}', '720^{\\circ}'], '\\(6\\cdot 60^{\\circ}=360^{\\circ}\\).', '\\(6\\cdot 60^{\\circ}=360^{\\circ}\\).')

def b18_tiling(r, lv):
    n = r.randint(2, 12); k = PICK(r, ['tri', 'sq'])
    if k == 'tri':
        return Q4('How many equilateral triangles of side 1 cm are needed to make an equilateral triangle of side %d cm (by tiling)?' % n, 'Cần bao nhiêu tam giác đều cạnh 1 cm để ghép kín thành một tam giác đều cạnh %d cm?' % n,
                  str(n * n), [str(x) for x in [3 * n, n * (n + 1) // 2, 2 * n * n]], 'Rows of 1, 3, 5, …, \\(2\\cdot %d-1\\) small triangles: \\(%d^2=%d\\).' % (n, n, n * n), 'Các hàng có 1; 3; 5; …; \\(2\\cdot %d-1\\) tam giác nhỏ: \\(%d^2=%d\\).' % (n, n, n * n))
    return Q4('How many squares of side 1 cm are needed to make a square of side %d cm?' % n, 'Cần bao nhiêu hình vuông cạnh 1 cm để ghép thành một hình vuông cạnh %d cm?' % n,
              str(n * n), [str(x) for x in [4 * n, 2 * n, n * n + n]], '\\(%d\\) rows of \\(%d\\): \\(%d\\).' % (n, n, n * n), '\\(%d\\) hàng, mỗi hàng \\(%d\\) hình: \\(%d\\).' % (n, n, n * n))

TF18 = [('All the angles of an equilateral triangle are equal to \\(60^{\\circ}\\).', 'Các góc của tam giác đều bằng nhau và bằng \\(60^{\\circ}\\).', True), ('The two diagonals of a square are equal.', 'Hai đường chéo của hình vuông bằng nhau.', True),
        ('Each angle of a regular hexagon is \\(90^{\\circ}\\).', 'Mỗi góc của lục giác đều bằng \\(90^{\\circ}\\).', False), ('A regular hexagon has six equal sides.', 'Lục giác đều có sáu cạnh bằng nhau.', True),
        ('The diagonals of a square are not perpendicular.', 'Hai đường chéo của hình vuông không vuông góc với nhau.', False), ('The three main diagonals of a regular hexagon are equal.', 'Ba đường chéo chính của lục giác đều bằng nhau.', True)]

def b18_tf_calc(r, lv):
    k = PICK(r, list(SH)); a = r.randint(2, 20); ok = r.random() < .5; p = sh(k, 2) * a if ok else (sh(k, 2) + 1) * a
    return dict(en='A%s %s with side %d cm has perimeter %d cm.' % ('n' if k == 'tri' else '', sh(k, 0), a, p), vi='Một %s cạnh %d cm có chu vi %d cm.' % (sh(k, 1), a, p), ans=ok,
                ee='\\(%d\\cdot %d=%d\\).' % (sh(k, 2), a, sh(k, 2) * a), ev='\\(%d\\cdot %d=%d\\).' % (sh(k, 2), a, sh(k, 2) * a))

def b18_short(r, lv):
    q = b18_wire(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (đơn vị cm)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

def b18_short2(r, lv):
    q = b18_tiling(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

L18_GROUPS = [[('mcq', b18_which), ('mcq', b18_count), ('mcq', b18_angle)], [('tf', TFQ(TF18)), ('tf', b18_tf_calc)], [('short', b18_short), ('short', b18_short2)],
              [('mcq', b18_which), ('mcq', b18_angle), ('mcq', b18_perim)], [('mcq', b18_perim), ('mcq', b18_count), ('mcq', b18_steps)],
              [('mcq', b18_hex), ('mcq', b18_wire), ('mcq', b18_steps)], [('mcq', b18_hex), ('mcq', b18_tiling), ('mcq', b18_wire)]]

# =====================================================================================================
# BÀI 19. HÌNH CHỮ NHẬT. HÌNH THOI. HÌNH BÌNH HÀNH. HÌNH THANG CÂN
# =====================================================================================================
Q = {'rect': ('rectangle', 'hình chữ nhật'), 'rhom': ('rhombus', 'hình thoi'), 'para': ('parallelogram', 'hình bình hành'), 'trap': ('isosceles trapezoid', 'hình thang cân')}
PROPS19 = [
 ('has four right angles', 'có bốn góc vuông', 'rect', ['rhom', 'para', 'trap']),
 ('has four equal sides', 'có bốn cạnh bằng nhau', 'rhom', ['rect', 'para', 'trap']),
 ('has two perpendicular diagonals (and is not a square)', 'có hai đường chéo vuông góc với nhau (và không phải hình vuông)', 'rhom', ['rect', 'para', 'trap']),
 ('has exactly one pair of parallel sides and two equal legs', 'có đúng một cặp cạnh đối song song và hai cạnh bên bằng nhau', 'trap', ['rect', 'rhom', 'para']),
 ('has equal base angles (angles adjacent to the same base)', 'có hai góc kề một đáy bằng nhau', 'trap', ['rhom', 'para']),
 ('has opposite sides that are parallel and equal, but its angles are not right angles and its sides are not all equal', 'có các cạnh đối song song và bằng nhau, nhưng không có góc vuông và các cạnh không bằng nhau hết', 'para', ['rect', 'rhom', 'trap']),
 ('has equal diagonals (and is not a square or a rectangle)', 'có hai đường chéo bằng nhau (và không phải hình vuông, hình chữ nhật)', 'trap', ['rhom', 'para'])]
def b19_which(r, lv):
    en, vi, k, bad = PICK(r, PROPS19); bads = [tx(*Q[x]) for x in bad] + [tx('pentagon', 'ngũ giác')]
    return Q4('Which quadrilateral %s?' % en, 'Tứ giác nào %s?' % vi, tx(*Q[k]), bads, 'A%s %s %s.' % ('n' if k == 'trap' else '', Q[k][0], en.split(' (')[0]), '%s %s.' % (Q[k][1][0].upper() + Q[k][1][1:], vi.split(' (')[0]))

def b19_side(r, lv):
    k = PICK(r, ['rect', 'para', 'rhom', 'trap']); a, b = r.sample(range(3, 15), 2); L = PICK(r, ['ABCD', 'MNPQ', 'EFGH'])
    A, B, C, D = L
    if k == 'rect':
        w = PICK(r, ['CD', 'AD', 'BD'])
        if w == 'CD': g, e = a, '%s%s=%s%s' % (C, D, A, B)
        elif w == 'AD': g, e = b, '%s%s=%s%s' % (A, D, B, C)
        else: d = PICK(r, [5, 10, 13, 15, 17]); a, b = {5: (3, 4), 10: (6, 8), 13: (5, 12), 15: (9, 12), 17: (8, 15)}[d]; g, e = d, ''
        if w == 'BD':
            return Q4('Rectangle \\(%s\\) has \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm and diagonal \\(%s%s=%d\\) cm. How long is \\(%s%s\\)?' % (L, A, B, a, B, C, b, A, C, d, B, D), 'Hình chữ nhật \\(%s\\) có \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm, đường chéo \\(%s%s=%d\\) cm. Độ dài \\(%s%s\\) là' % (L, A, B, a, B, C, b, A, C, d, B, D),
                      U(d), [U(x) for x in [a + b, a, b]], 'The diagonals of a rectangle are equal.', 'Hai đường chéo của hình chữ nhật bằng nhau.')
        return Q4('Rectangle \\(%s\\) has \\(%s%s=%d\\) cm and \\(%s%s=%d\\) cm. How long is \\(%s\\)?' % (L, A, B, a, B, C, b, w[0] + w[1] if True else w), 'Hình chữ nhật \\(%s\\) có \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Độ dài \\(%s\\) là' % (L, A, B, a, B, C, b, w),
                  U(g), [U(x) for x in [a + b, b if g == a else a, 2 * g]], 'Opposite sides of a rectangle are equal: \\(%s\\).' % e, 'Các cạnh đối của hình chữ nhật bằng nhau: \\(%s\\).' % e)
    if k == 'para':
        x = r.randint(50, 85) if r.random() < .5 else r.randint(95, 130); w = PICK(r, ['C', 'side'])
        if w == 'C':
            return Q4('Parallelogram \\(%s\\) has \\(\\widehat{%s}=%d^{\\circ}\\). What is \\(\\widehat{%s}\\)?' % (L, A, x, C), 'Hình bình hành \\(%s\\) có \\(\\widehat{%s}=%d^{\\circ}\\). Số đo \\(\\widehat{%s}\\) là' % (L, A, x, C),
                      '%d^{\\circ}' % x, ['%d^{\\circ}' % v for v in [180 - x, 90, 360 - x]], 'Opposite angles of a parallelogram are equal.', 'Các góc đối của hình bình hành bằng nhau.')
        return Q4('Parallelogram \\(%s\\) has \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. What is its perimeter?' % (L, A, B, a, B, C, b), 'Hình bình hành \\(%s\\) có \\(%s%s=%d\\) cm, \\(%s%s=%d\\) cm. Chu vi của nó là' % (L, A, B, a, B, C, b),
                  U(2 * (a + b)), [U(v) for v in [a + b, a * b, 4 * a]], '\\(2\\cdot(%d+%d)=%d\\) cm.' % (a, b, 2 * (a + b)), '\\(2\\cdot(%d+%d)=%d\\) cm.' % (a, b, 2 * (a + b)))
    if k == 'rhom':
        return Q4('Rhombus \\(%s\\) has side %d cm. What is its perimeter?' % (L, a), 'Hình thoi \\(%s\\) có cạnh %d cm. Chu vi của nó là' % (L, a), U(4 * a), [U(v) for v in [2 * a, a * a, 3 * a]],
                  'Four equal sides: \\(4\\cdot %d\\).' % a, 'Bốn cạnh bằng nhau: \\(4\\cdot %d\\).' % a)
    x = r.randint(50, 80)
    return Q4('Isosceles trapezoid \\(%s\\) has bases \\(%s%s\\) and \\(%s%s\\), and \\(\\widehat{%s}=%d^{\\circ}\\). What is \\(\\widehat{%s}\\)?' % (L, A, B, C, D, D, x, C), 'Hình thang cân \\(%s\\) có hai đáy \\(%s%s\\) và \\(%s%s\\), \\(\\widehat{%s}=%d^{\\circ}\\). Số đo \\(\\widehat{%s}\\) là' % (L, A, B, C, D, D, x, C),
              '%d^{\\circ}' % x, ['%d^{\\circ}' % v for v in [180 - x, 90, 2 * x]], 'The two angles adjacent to base \\(%s%s\\) are equal.' % (C, D), 'Hai góc kề đáy \\(%s%s\\) bằng nhau.' % (C, D))

def b19_hexagon(r, lv):
    k = PICK(r, ['trap', 'rect', 'rhom'])
    if k == 'trap': return Q4('In a regular hexagon \\(ABCDEF\\), how many isosceles trapezoids have four consecutive vertices of the hexagon (like \\(ABCD\\))?', 'Trong lục giác đều \\(ABCDEF\\), có bao nhiêu hình thang cân có bốn đỉnh là bốn đỉnh liên tiếp của lục giác (như \\(ABCD\\))?',
                              '6', ['3', '4', '12'], '\\(ABCD, BCDE, CDEF, DEFA, EFAB, FABC\\).', '\\(ABCD, BCDE, CDEF, DEFA, EFAB, FABC\\).')
    if k == 'rect': return Q4('In a regular hexagon \\(ABCDEF\\), how many rectangles have their vertices among the vertices of the hexagon?', 'Trong lục giác đều \\(ABCDEF\\), có bao nhiêu hình chữ nhật có các đỉnh là đỉnh của lục giác?',
                              '3', ['2', '6', '1'], '\\(ABDE, BCEF, CDFA\\).', '\\(ABDE, BCEF, CDFA\\).')
    return Q4('Regular hexagon \\(ABCDEF\\) has center \\(O\\). What kind of quadrilateral is \\(ABCO\\)?', 'Lục giác đều \\(ABCDEF\\) có tâm \\(O\\). Tứ giác \\(ABCO\\) là hình gì?',
              tx('a rhombus', 'hình thoi'), [tx('a rectangle', 'hình chữ nhật'), tx('a square', 'hình vuông'), tx('an isosceles trapezoid', 'hình thang cân')], '\\(OA=AB=BC=CO\\): four equal sides.', '\\(OA=AB=BC=CO\\): bốn cạnh bằng nhau.')

def b19_steps(r, lv):
    k = PICK(r, ['para', 'rect', 'fold', 'rhom'])
    if k == 'para':
        return Q4('Construct parallelogram \\(ABCD\\): draw \\(AB=6\\) cm, then \\(BC=8\\) cm. What is the next step?', 'Vẽ hình bình hành \\(ABCD\\): vẽ \\(AB=6\\) cm, rồi \\(BC=8\\) cm. Bước tiếp theo là',
                  tx('draw a line through \\(A\\) parallel to \\(BC\\)', 'qua \\(A\\) vẽ đường thẳng song song với \\(BC\\)'), [tx('draw a line through \\(A\\) perpendicular to \\(AB\\)', 'qua \\(A\\) vẽ đường thẳng vuông góc với \\(AB\\)'), tx('draw \\(AC=6\\) cm', 'vẽ \\(AC=6\\) cm'), tx('draw a circle with center \\(B\\)', 'vẽ đường tròn tâm \\(B\\)')],
                  'Then through \\(C\\) draw a line parallel to \\(AB\\); the lines meet at \\(D\\).', 'Sau đó qua \\(C\\) vẽ đường thẳng song song với \\(AB\\); hai đường thẳng cắt nhau tại \\(D\\).')
    if k == 'rect':
        return Q4('Which tools are used to construct a rectangle \\(ABCD\\) with \\(AB=3\\) cm and \\(BC=5\\) cm?', 'Để vẽ hình chữ nhật \\(ABCD\\) có \\(AB=3\\) cm, \\(BC=5\\) cm, ta dùng những dụng cụ nào?',
                  tx('a ruler and a set square', 'thước thẳng và ê ke'), [tx('only a compass', 'chỉ compa'), tx('only a protractor', 'chỉ thước đo góc'), tx('no tools', 'không cần dụng cụ')], 'The set square draws right angles; the ruler measures lengths.', 'Ê ke để vẽ góc vuông, thước thẳng để đo độ dài.')
    if k == 'fold':
        return Q4('Fold a rectangular sheet of paper in half, cut along a straight line joining the two edges that do not contain the fold, then unfold. Which shape do you get?', 'Gấp đôi tờ giấy hình chữ nhật, cắt theo một đoạn thẳng nối hai mép không chứa nếp gấp rồi mở ra. Ta được hình gì?',
                  tx('an isosceles trapezoid', 'hình thang cân'), [tx('a square', 'hình vuông'), tx('a parallelogram that is not a rectangle', 'hình bình hành không phải hình chữ nhật'), tx('a regular hexagon', 'lục giác đều')], 'The fold is an axis of symmetry: the two legs are equal.', 'Nếp gấp là trục đối xứng nên hai cạnh bên bằng nhau.')
    return Q4('A rhombus is cut along its two diagonals. Which statement about the four pieces is correct?', 'Cắt một hình thoi theo hai đường chéo. Khẳng định nào về bốn mảnh là đúng?',
              tx('They are four equal right triangles', 'Đó là bốn tam giác vuông bằng nhau'), [tx('They are four equilateral triangles', 'Đó là bốn tam giác đều'), tx('They are four squares', 'Đó là bốn hình vuông'), tx('They all have different sizes', 'Chúng có kích thước khác nhau')],
              'The diagonals of a rhombus are perpendicular and bisect each other.', 'Hai đường chéo của hình thoi vuông góc với nhau và cắt nhau tại trung điểm mỗi đường.')

def b19_measure(r, lv):
    k = PICK(r, ['para', 'rect'])
    if k == 'para':
        return Q4('A quadrilateral \\(ABCD\\) has \\(AB=CD\\), \\(AD=BC\\), \\(\\widehat{A}=\\widehat{C}\\), \\(\\widehat{B}=\\widehat{D}\\), but \\(\\widehat{A}\\ne 90^{\\circ}\\) and \\(AB\\ne BC\\). What kind of quadrilateral is it?', 'Tứ giác \\(ABCD\\) có \\(AB=CD\\), \\(AD=BC\\), \\(\\widehat{A}=\\widehat{C}\\), \\(\\widehat{B}=\\widehat{D}\\), nhưng \\(\\widehat{A}\\ne 90^{\\circ}\\) và \\(AB\\ne BC\\). Tứ giác đó là hình gì?',
                  tx('a parallelogram', 'hình bình hành'), [tx('a rectangle', 'hình chữ nhật'), tx('a rhombus', 'hình thoi'), tx('an isosceles trapezoid', 'hình thang cân')], 'Opposite sides and opposite angles equal, no right angle, not all sides equal.', 'Cạnh đối, góc đối bằng nhau; không có góc vuông, các cạnh không bằng nhau hết.')
    a, b = r.sample(range(2, 12), 2)
    return Q4('Rectangle \\(ABCD\\) has diagonals meeting at \\(O\\) and \\(AC=%d\\) cm. How long is \\(OB\\)?' % (2 * a), 'Hình chữ nhật \\(ABCD\\) có hai đường chéo cắt nhau tại \\(O\\), \\(AC=%d\\) cm. Độ dài \\(OB\\) là' % (2 * a),
              U(a), [U(x) for x in [2 * a, 4 * a, a + 1]], 'Diagonals are equal and meet at their midpoints: \\(OB=\\dfrac{BD}{2}=\\dfrac{AC}{2}\\).', 'Hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường: \\(OB=\\dfrac{BD}{2}=\\dfrac{AC}{2}\\).')

TF19 = [('The opposite sides of a parallelogram are equal.', 'Hình bình hành có các cạnh đối bằng nhau.', True), ('The two diagonals of a rhombus are always equal.', 'Hai đường chéo của hình thoi luôn bằng nhau.', False),
        ('The two diagonals of a rectangle are equal.', 'Hai đường chéo của hình chữ nhật bằng nhau.', True), ('An isosceles trapezoid has two equal legs.', 'Hình thang cân có hai cạnh bên bằng nhau.', True),
        ('The diagonals of a rhombus are perpendicular.', 'Hai đường chéo của hình thoi vuông góc với nhau.', True), ('The opposite angles of a parallelogram are always right angles.', 'Các góc đối của hình bình hành luôn là góc vuông.', False)]

def b19_tf_calc(r, lv):
    a, b = r.sample(range(3, 20), 2); ok = r.random() < .5; p = 2 * (a + b) if ok else a + b
    return dict(en='A rectangle %d cm long and %d cm wide has perimeter %d cm.' % (max(a, b), min(a, b), p), vi='Hình chữ nhật dài %d cm, rộng %d cm có chu vi %d cm.' % (max(a, b), min(a, b), p), ans=ok,
                ee='\\(2\\cdot(%d+%d)=%d\\).' % (max(a, b), min(a, b), 2 * (a + b)), ev='\\(2\\cdot(%d+%d)=%d\\).' % (max(a, b), min(a, b), 2 * (a + b)))

def b19_short(r, lv):
    a = r.randint(3, 25); L = PICK(r, ['ABCD', 'MNPQ', 'EFGH'])
    return dict(en='Rhombus \\(%s\\) has perimeter %d cm. How long is each side (in cm)?' % (L, 4 * a), vi='Hình thoi \\(%s\\) có chu vi %d cm. Mỗi cạnh dài bao nhiêu xăng-ti-mét?' % (L, 4 * a), key=str(a),
                ee='\\(%d\\div 4=%d\\).' % (4 * a, a), ev='\\(%d:4=%d\\).' % (4 * a, a))

def b19_short2(r, lv):
    x = r.randint(45, 135); L = PICK(r, ['ABCD', 'MNPQ', 'EFGH'])
    return dict(en='Parallelogram \\(%s\\) has \\(\\widehat{%s}=%d^{\\circ}\\). Find \\(\\widehat{%s}\\) in degrees.' % (L, L[1], x, L[3]), vi='Hình bình hành \\(%s\\) có \\(\\widehat{%s}=%d^{\\circ}\\). Tìm số đo \\(\\widehat{%s}\\) (đơn vị độ).' % (L, L[1], x, L[3]), key=str(x),
                ee='Opposite angles are equal.', ev='Hai góc đối bằng nhau.')

L19_GROUPS = [[('mcq', b19_which), ('mcq', b19_side), ('mcq', b19_which)], [('tf', TFQ(TF19)), ('tf', b19_tf_calc)], [('short', b19_short), ('short', b19_short2)],
              [('mcq', b19_which), ('mcq', b19_side), ('mcq', b19_steps)], [('mcq', b19_side), ('mcq', b19_measure), ('mcq', b19_steps)],
              [('mcq', b19_side), ('mcq', b19_hexagon), ('mcq', b19_measure)], [('mcq', b19_hexagon), ('mcq', b19_steps), ('mcq', b19_side)]]

# =====================================================================================================
# BÀI 20. CHU VI VÀ DIỆN TÍCH CỦA MỘT SỐ TỨ GIÁC ĐÃ HỌC
# =====================================================================================================
def b20_basic(r, lv):
    k = PICK(r, ['rect', 'sq', 'para', 'rhom', 'trap']); u = PICK(r, ['cm', 'm', 'dm'])
    if k == 'rect':
        a, b = r.sample(range(3, 30), 2); a, b = max(a, b), min(a, b); S = a * b
        return Q4('Find the area of a rectangle %d %s long and %d %s wide.' % (a, u, b, u), 'Tính diện tích hình chữ nhật có chiều dài %d %s, chiều rộng %d %s.' % (a, u, b, u), U2(S, u), [U2(x, u) for x in [2 * (a + b), a + b, S // 2 if S % 2 == 0 else S + a]],
                  '\\(S=ab=%d\\cdot %d=%d\\).' % (a, b, S), '\\(S=ab=%d\\cdot %d=%d\\).' % (a, b, S))
    if k == 'sq':
        a = r.randint(3, 30); S = a * a
        return Q4('Find the area of a square with side %d %s.' % (a, u), 'Tính diện tích hình vuông cạnh %d %s.' % (a, u), U2(S, u), [U2(x, u) for x in [4 * a, 2 * a, S + a]], '\\(S=a^2=%d^2=%d\\).' % (a, S), '\\(S=a^2=%d^2=%d\\).' % (a, S))
    if k == 'para':
        a, h = r.randint(4, 30), r.randint(3, 20); S = a * h
        return Q4('A parallelogram has a side of %d %s and the corresponding height %d %s. What is its area?' % (a, u, h, u), 'Hình bình hành có một cạnh dài %d %s, chiều cao tương ứng %d %s. Diện tích của nó là' % (a, u, h, u),
                  U2(S, u), [U2(x, u) for x in [S // 2 if S % 2 == 0 else S + h, 2 * (a + h), a + h]], '\\(S=a\\cdot h=%d\\cdot %d=%d\\).' % (a, h, S), '\\(S=a\\cdot h=%d\\cdot %d=%d\\).' % (a, h, S))
    if k == 'rhom':
        d1, d2 = 2 * r.randint(2, 15), r.randint(3, 25); S = d1 * d2 // 2
        return Q4('A rhombus has diagonals of %d %s and %d %s. What is its area?' % (d1, u, d2, u), 'Hình thoi có hai đường chéo dài %d %s và %d %s. Diện tích của nó là' % (d1, u, d2, u),
                  U2(S, u), [U2(x, u) for x in [d1 * d2, d1 + d2, 2 * (d1 + d2)]], '\\(S=\\dfrac{1}{2}d_1d_2=\\dfrac{1}{2}\\cdot %d\\cdot %d=%d\\).' % (d1, d2, S), '\\(S=\\dfrac{1}{2}d_1d_2=\\dfrac{1}{2}\\cdot %d\\cdot %d=%d\\).' % (d1, d2, S))
    a, b = r.sample(range(4, 30), 2); h = 2 * r.randint(2, 10); S = (a + b) * h // 2
    return Q4('An isosceles trapezoid has bases %d %s and %d %s and height %d %s. What is its area?' % (a, u, b, u, h, u), 'Hình thang cân có hai đáy %d %s và %d %s, chiều cao %d %s. Diện tích của nó là' % (a, u, b, u, h, u),
              U2(S, u), [U2(x, u) for x in [(a + b) * h, a * b * h // 2 if a * b * h % 2 == 0 else S + h, (a + b + h)]], '\\(S=\\dfrac{1}{2}(a+b)h=\\dfrac{1}{2}\\cdot(%d+%d)\\cdot %d=%d\\).' % (a, b, h, S), '\\(S=\\dfrac{1}{2}(a+b)h=\\dfrac{1}{2}\\cdot(%d+%d)\\cdot %d=%d\\).' % (a, b, h, S))

def b20_perim(r, lv):
    k = PICK(r, ['rect', 'sq', 'para', 'rhom', 'trap'])
    if k == 'rect': a, b = r.sample(range(3, 40), 2); p = 2 * (a + b); s = ('a rectangle %d m long and %d m wide' % (max(a, b), min(a, b)), 'hình chữ nhật dài %d m, rộng %d m' % (max(a, b), min(a, b))); h = '2\\cdot(%d+%d)' % (max(a, b), min(a, b))
    elif k == 'sq': a = r.randint(3, 40); p = 4 * a; s = ('a square with side %d m' % a, 'hình vuông cạnh %d m' % a); h = '4\\cdot %d' % a
    elif k == 'para': a, b = r.sample(range(3, 30), 2); p = 2 * (a + b); s = ('a parallelogram with adjacent sides %d m and %d m' % (a, b), 'hình bình hành có hai cạnh kề dài %d m và %d m' % (a, b)); h = '2\\cdot(%d+%d)' % (a, b)
    elif k == 'rhom': a = r.randint(3, 40); p = 4 * a; s = ('a rhombus with side %d m' % a, 'hình thoi cạnh %d m' % a); h = '4\\cdot %d' % a
    else:
        a, b = r.sample(range(6, 30), 2); c = r.randint(abs(a - b) // 2 + 2, 20); p = a + b + 2 * c; s = ('an isosceles trapezoid with bases %d m, %d m and legs %d m' % (a, b, c), 'hình thang cân có hai đáy %d m, %d m và cạnh bên %d m' % (a, b, c)); h = '%d+%d+2\\cdot %d' % (a, b, c)
    nm = PICK(r, [('A farmer fences', 'Một bác nông dân rào'), ('A school fences', 'Nhà trường rào'), ('A family fences', 'Một gia đình rào')])
    return Q4('%s a garden in the shape of %s. How many meters of fence are needed?' % (nm[0], s[0]), '%s một mảnh vườn có dạng %s. Cần bao nhiêu mét hàng rào?' % (nm[1], s[1]), U(p, 'm'), [U(x, 'm') for x in [p // 2, p + 10, 2 * p]],
              'Perimeter: \\(%s=%d\\) m.' % (h, p), 'Chu vi: \\(%s=%d\\) m.' % (h, p))

def b20_tiles(r, lv):
    t = PICK(r, [20, 25, 40, 50, 60]); a = t * r.randint(8, 20); b = t * r.randint(5, 15); n = (a // t) * (b // t)
    return Q4('A rectangular room is %s cm by %s cm. It is covered with square tiles of side %d cm. How many tiles are needed?' % (G(a), G(b), t),
              'Một căn phòng hình chữ nhật kích thước %s cm × %s cm. Người ta lát nền bằng gạch hình vuông cạnh %d cm. Cần bao nhiêu viên gạch?' % (G(a), G(b), t),
              G(n), [G(x) for x in [2 * (a // t + b // t), n * 2, n + a // t]], '\\((%s\\div %d)\\cdot(%s\\div %d)=%d\\cdot %d=%s\\).' % (G(a), t, G(b), t, a // t, b // t, G(n)), '\\((%s:%d)\\cdot(%s:%d)=%d\\cdot %d=%s\\).' % (G(a), t, G(b), t, a // t, b // t, G(n)))

def b20_compound(r, lv):
    a, b = r.randint(12, 30), r.randint(8, 20); c, d = r.randint(3, a - 4), r.randint(3, b - 3); k = PICK(r, ['cut', 'path'])
    if k == 'cut':
        S = a * b - c * d
        return Q4('A rectangular garden %d m by %d m has a rectangular pond %d m by %d m inside it. What is the area of the garden without the pond?' % (a, b, c, d), 'Một mảnh vườn hình chữ nhật %d m × %d m, bên trong có một cái ao hình chữ nhật %d m × %d m. Diện tích phần vườn không kể ao là' % (a, b, c, d),
                  U2(S, 'm'), [U2(x, 'm') for x in [a * b, (a - c) * (b - d), a * b + c * d]], '\\(%d\\cdot %d-%d\\cdot %d=%d\\).' % (a, b, c, d, S), '\\(%d\\cdot %d-%d\\cdot %d=%d\\).' % (a, b, c, d, S))
    w = PICK(r, [1, 2]); S = (a - w) * (b - w)
    return Q4('A rectangular field %d m by %d m has a path %d m wide running along its whole length and another %d m wide along its whole width (the two paths cross). What area is left for planting?' % (a, b, w, w),
              'Một mảnh đất hình chữ nhật %d m × %d m có một lối đi rộng %d m chạy dọc theo chiều dài và một lối đi rộng %d m chạy dọc theo chiều rộng (hai lối đi cắt nhau). Diện tích còn lại để trồng cây là' % (a, b, w, w),
              U2(S, 'm'), [U2(x, 'm') for x in [a * b - w * a - w * b, a * b - 2 * w, (a - 2 * w) * (b - 2 * w)] if x != S] + [U2(S + w * w, 'm')],
              'Move the paths to the edges: \\((%d-%d)\\cdot(%d-%d)=%d\\).' % (a, w, b, w, S), 'Dời các lối đi ra sát mép: \\((%d-%d)\\cdot(%d-%d)=%d\\).' % (a, w, b, w, S))

def b20_cost(r, lv):
    a, b = r.randint(10, 40), r.randint(5, 25); a, b = max(a, b), min(a, b); k = PICK(r, ['fence', 'grass'])
    if k == 'fence':
        p = 1000 * r.randint(20, 80); T = 2 * (a + b) * p
        return Q4('A rectangular yard is %d m long and %d m wide. Fencing costs %s VND per meter. How much does fencing the whole yard cost?' % (a, b, P(p)), 'Một sân hình chữ nhật dài %d m, rộng %d m. Làm hàng rào giá %s đồng mỗi mét. Rào quanh sân hết bao nhiêu tiền?' % (a, b, P(p)),
                  tx('%s VND' % P(T), '%s đồng' % P(T)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [a * b * p, (a + b) * p, 4 * a * p]], 'Perimeter \\(2\\cdot(%d+%d)=%d\\) m; cost \\(%d\\cdot %s=%s\\).' % (a, b, 2 * (a + b), 2 * (a + b), G(p), G(T)), 'Chu vi \\(2\\cdot(%d+%d)=%d\\) m; số tiền \\(%d\\cdot %s=%s\\).' % (a, b, 2 * (a + b), 2 * (a + b), G(p), G(T)))
    p = 1000 * r.randint(10, 60); T = a * b * p
    return Q4('A rectangular lawn is %d m long and %d m wide. Planting grass costs %s VND per square meter. What is the total cost?' % (a, b, P(p)), 'Một bãi cỏ hình chữ nhật dài %d m, rộng %d m. Trồng cỏ giá %s đồng mỗi mét vuông. Tổng chi phí là' % (a, b, P(p)),
              tx('%s VND' % P(T), '%s đồng' % P(T)), [tx('%s VND' % P(x), '%s đồng' % P(x)) for x in [2 * (a + b) * p, (a + b) * p, T // 2 if T % 2 == 0 else T + p]], 'Area \\(%d\\cdot %d=%d\\) m²; cost \\(%d\\cdot %s=%s\\).' % (a, b, a * b, a * b, G(p), G(T)), 'Diện tích \\(%d\\cdot %d=%d\\) m²; chi phí \\(%d\\cdot %s=%s\\).' % (a, b, a * b, a * b, G(p), G(T)))

def b20_find(r, lv):
    k = PICK(r, ['rectw', 'parah', 'sqside', 'rhomd'])
    if k == 'rectw':
        a, b = r.randint(5, 30), r.randint(3, 20); S = a * b
        return Q4('A rectangle has area %d cm² and length %d cm. What is its width?' % (S, a), 'Hình chữ nhật có diện tích %d cm², chiều dài %d cm. Chiều rộng của nó là' % (S, a), U(b), [U(x) for x in [S - a, b + 1, S // 2 if S // 2 != b else b + 2]],
                  '\\(%d\\div %d=%d\\).' % (S, a, b), '\\(%d:%d=%d\\).' % (S, a, b))
    if k == 'parah':
        a, h = r.randint(5, 25), r.randint(3, 20); S = a * h
        return Q4('A parallelogram has area %d cm² and a side of %d cm. What is the height corresponding to that side?' % (S, a), 'Hình bình hành có diện tích %d cm², một cạnh dài %d cm. Chiều cao tương ứng với cạnh đó là' % (S, a), U(h), [U(x) for x in [2 * h, h + 1, S - a]],
                  '\\(h=S\\div a=%d\\div %d=%d\\).' % (S, a, h), '\\(h=S:a=%d:%d=%d\\).' % (S, a, h))
    if k == 'sqside':
        a = r.randint(3, 20); p = 4 * a
        return Q4('A square has perimeter %d cm. What is its area?' % p, 'Một hình vuông có chu vi %d cm. Diện tích của nó là' % p, U2(a * a), [U2(x) for x in [p * p, p, 2 * a * a]], 'Side \\(%d\\div 4=%d\\) cm; area \\(%d^2=%d\\).' % (p, a, a, a * a), 'Cạnh \\(%d:4=%d\\) cm; diện tích \\(%d^2=%d\\).' % (p, a, a, a * a))
    d1, d2 = r.randint(3, 20), 2 * r.randint(2, 12); S = d1 * d2 // 2
    return Q4('A rhombus has area %d cm² and one diagonal of %d cm. How long is the other diagonal?' % (S, d2), 'Hình thoi có diện tích %d cm², một đường chéo dài %d cm. Đường chéo còn lại dài' % (S, d2), U(d1), [U(x) for x in [d1 * 2, S // d2 if S // d2 not in (d1, 0) else d1 + 1, S - d2 if S - d2 > 0 and S - d2 != d1 else d1 + 3]],
              '\\(d_1=2S\\div d_2=%d\\div %d=%d\\).' % (2 * S, d2, d1), '\\(d_1=2S:d_2=%d:%d=%d\\).' % (2 * S, d2, d1))

TF20 = [('The area of a parallelogram equals a side times the corresponding height.', 'Diện tích hình bình hành bằng tích một cạnh với chiều cao tương ứng.', True),
        ('The area of a rhombus equals the product of its two diagonals.', 'Diện tích hình thoi bằng tích hai đường chéo.', False),
        ('The perimeter of a rectangle with length \\(a\\) and width \\(b\\) is \\(2(a+b)\\).', 'Chu vi hình chữ nhật có chiều dài \\(a\\), chiều rộng \\(b\\) là \\(2(a+b)\\).', True),
        ('The area of a trapezoid is \\((a+b)h\\).', 'Diện tích hình thang là \\((a+b)h\\).', False), ('Area is measured in square units such as \\(\\text{cm}^2\\), \\(\\text{m}^2\\).', 'Diện tích được đo bằng đơn vị vuông như \\(\\text{cm}^2\\), \\(\\text{m}^2\\).', True)]

def b20_tf_calc(r, lv):
    d1, d2 = r.randint(3, 20), 2 * r.randint(2, 10); ok = r.random() < .5; S = d1 * d2 // 2 if ok else d1 * d2
    return dict(en='A rhombus with diagonals %d cm and %d cm has area %d cm².' % (d1, d2, S), vi='Hình thoi có hai đường chéo %d cm và %d cm thì có diện tích %d cm².' % (d1, d2, S), ans=ok,
                ee='\\(\\dfrac{1}{2}\\cdot %d\\cdot %d=%d\\).' % (d1, d2, d1 * d2 // 2), ev='\\(\\dfrac{1}{2}\\cdot %d\\cdot %d=%d\\).' % (d1, d2, d1 * d2 // 2))

def b20_short(r, lv):
    q = b20_tiles(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0].replace('\\,', ''), ee=q['ee'], ev=q['ev'])

def b20_short2(r, lv):
    q = b20_find(r, lv); return dict(en=q['en'] + ' (enter the number only)', vi=q['vi'] + ' (chỉ nhập số)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L20_GROUPS = [[('mcq', b20_basic), ('mcq', b20_perim), ('mcq', b20_basic)], [('tf', TFQ(TF20)), ('tf', b20_tf_calc)], [('short', b20_short), ('short', b20_short2)],
              [('mcq', b20_basic), ('mcq', b20_perim), ('mcq', b20_basic)], [('mcq', b20_find), ('mcq', b20_basic), ('mcq', b20_find)],
              [('mcq', b20_tiles), ('mcq', b20_compound), ('mcq', b20_cost)], [('mcq', b20_compound), ('mcq', b20_cost), ('mcq', b20_tiles)]]

for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g):
            if _b.__name__ in ('b18_count', 'b18_steps', 'b18_which', 'b19_hexagon', 'b19_steps', 'b19_measure', 'b19_which', 'b18_angle', 'b18_tiling'): _g[_i] = (_k, CTX(_b))
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
