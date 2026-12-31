# -*- coding: utf-8 -*-
"""Ngân hàng câu hỏi Toán 6 (KNTT) – Chương 5. Tính đối xứng của hình phẳng trong tự nhiên (Bài 21–22).
Bám theo TLTA Toán 6 (2026), Lesson 21–22. Tiếng Anh kiểu Mỹ: center (không dùng centre), line of symmetry, center of symmetry, half-turn."""
from sp_g9 import tx, BANK, ABCD_TITLES
from sp_g8b import PICK
from sp_g7 import NAMES, Q4, _en_dot
from sp_g7b import TFQ

# (en, vi, số trục đối xứng, có tâm đối xứng)
SHAPES = {
 'eqtri': ('an equilateral triangle', 'tam giác đều', 3, False),
 'isotri': ('an isosceles triangle (not equilateral)', 'tam giác cân (không đều)', 1, False),
 'sq': ('a square', 'hình vuông', 4, True),
 'rect': ('a rectangle (not a square)', 'hình chữ nhật (không phải hình vuông)', 2, True),
 'rhom': ('a rhombus (not a square)', 'hình thoi (không phải hình vuông)', 2, True),
 'para': ('a parallelogram (not a rectangle, not a rhombus)', 'hình bình hành (không phải hình chữ nhật, hình thoi)', 0, True),
 'trap': ('an isosceles trapezoid', 'hình thang cân', 1, False),
 'hex': ('a regular hexagon', 'lục giác đều', 6, True),
 'pent': ('a regular pentagon', 'ngũ giác đều', 5, False),
 'oct': ('a regular octagon', 'bát giác đều', 8, True),
 'seg': ('a line segment', 'đoạn thẳng', 2, True),
}
def sn(k, lang): return SHAPES[k][lang]
def cap(s): return s[0].upper() + s[1:]
def noart(s): return s.split(' ', 1)[1] if s.split(' ', 1)[0] in ('a', 'an') else s

# Chữ cái in hoa: (trục đứng, trục ngang, tâm)
LET = {'A': (1, 0, 0), 'B': (0, 1, 0), 'C': (0, 1, 0), 'D': (0, 1, 0), 'E': (0, 1, 0), 'H': (1, 1, 1), 'I': (1, 1, 1), 'K': (0, 1, 0), 'M': (1, 0, 0), 'N': (0, 0, 1),
       'O': (1, 1, 1), 'S': (0, 0, 1), 'T': (1, 0, 0), 'U': (1, 0, 0), 'V': (1, 0, 0), 'W': (1, 0, 0), 'X': (1, 1, 1), 'Y': (1, 0, 0), 'Z': (0, 0, 1),
       'F': (0, 0, 0), 'G': (0, 0, 0), 'L': (0, 0, 0), 'P': (0, 0, 0), 'R': (0, 0, 0), 'J': (0, 0, 0), 'Q': (0, 0, 0)}
def nlines(c): return LET[c][0] + LET[c][1]

# =====================================================================================================
# BÀI 21. HÌNH CÓ TRỤC ĐỐI XỨNG
# =====================================================================================================
def b21_count(r, lv):
    k = PICK(r, [x for x in SHAPES if x != 'seg']); n = SHAPES[k][2]
    return Q4('How many lines of symmetry does %s have?' % noart(sn(k, 0)) if False else 'How many lines of symmetry does %s have?' % sn(k, 0), '%s có bao nhiêu trục đối xứng?' % cap(sn(k, 1)),
              str(n), [str(x) for x in [n + 1, n - 1 if n else 2, 2 * n if n else 4, n + 2] if x != n and x >= 0][:3],
              '%s has %d line%s of symmetry.' % (cap(sn(k, 0)), n, '' if n == 1 else 's'), '%s có %d trục đối xứng.' % (cap(sn(k, 1)), n))

def b21_which(r, lv):
    k = PICK(r, ['none', 'most', 'one'])
    if k == 'none':
        g = 'para'; bads = r.sample(['eqtri', 'sq', 'rect', 'trap', 'hex', 'isotri'], 3); q = ('Which shape has no line of symmetry?', 'Hình nào không có trục đối xứng?')
    elif k == 'one':
        g = PICK(r, ['isotri', 'trap']); bads = r.sample(['sq', 'rect', 'eqtri', 'hex', 'para', 'rhom'], 3); q = ('Which shape has exactly one line of symmetry?', 'Hình nào có đúng một trục đối xứng?')
    else:
        opts = r.sample([x for x in SHAPES if x != 'seg'], 4); g = max(opts, key=lambda x: SHAPES[x][2]); bads = [x for x in opts if x != g]
        if sorted(SHAPES[x][2] for x in opts).count(SHAPES[g][2]) > 1: raise AssertionError
        q = ('Which of these shapes has the greatest number of lines of symmetry?', 'Hình nào sau đây có nhiều trục đối xứng nhất?')
    return Q4(q[0], q[1], tx(cap(sn(g, 0)), cap(sn(g, 1))), [tx(cap(sn(b, 0)), cap(sn(b, 1))) for b in bads],
              '%s: %d line%s of symmetry.' % (cap(sn(g, 0)), SHAPES[g][2], '' if SHAPES[g][2] == 1 else 's'), '%s: %d trục đối xứng.' % (cap(sn(g, 1)), SHAPES[g][2]))

def b21_letter(r, lv):
    k = PICK(r, ['vert', 'horiz', 'none'])
    if k == 'vert': good = PICK(r, [c for c in LET if LET[c][0]]); bads = r.sample([c for c in LET if not LET[c][0]], 3); q = ('has a vertical line of symmetry', 'có trục đối xứng thẳng đứng')
    elif k == 'horiz': good = PICK(r, [c for c in LET if LET[c][1]]); bads = r.sample([c for c in LET if not LET[c][1]], 3); q = ('has a horizontal line of symmetry', 'có trục đối xứng nằm ngang')
    else: good = PICK(r, [c for c in LET if not nlines(c)]); bads = r.sample([c for c in LET if nlines(c)], 3); q = ('has no line of symmetry', 'không có trục đối xứng')
    return Q4('Which capital letter %s?' % q[0], 'Chữ cái in hoa nào %s?' % q[1], tx(good, good), [tx(b, b) for b in bads],
              'Fold the letter along the line: the two halves must overlap exactly.', 'Gấp chữ theo đường thẳng đó: hai nửa phải chồng khít lên nhau.')

def b21_word(r, lv):
    W = [('MOM', 'v'), ('TOT', 'v'), ('WOW', 'v'), ('YAY', 'v'), ('AHA', 'v'), ('TOOT', 'v'), ('BOX', 'h'), ('CODE', 'h'), ('HIDE', 'h'), ('DECIDE', 'h'), ('BED', 'h'), ('KICK', 'h'), ('DICE', 'h'), ('ECHO', 'h')]
    good, k = PICK(r, W); bads = [w for w, kk in W if kk != k]
    bads = r.sample(bads, 2) + [PICK(r, ['LAMP', 'FROG', 'PEN', 'GIRL', 'JUMP'])]
    q = ('vertical', 'thẳng đứng') if k == 'v' else ('horizontal', 'nằm ngang')
    return Q4('Written in capital letters, which word has a %s line of symmetry?' % q[0], 'Viết bằng chữ in hoa, từ nào có trục đối xứng %s?' % q[1], tx(good, good), [tx(b, b) for b in bads],
              '%s: every letter is symmetrical about the same %s line.' % (good, q[0]) if k == 'h' else '%s reads the same in a mirror placed on its vertical axis.' % good,
              '%s: mọi chữ cái đều đối xứng qua cùng một đường %s.' % (good, q[1]) if k == 'h' else 'Từ %s đối xứng qua đường thẳng đứng ở giữa.' % good)

def b21_grid(r, lv):
    d = r.randint(1, 7); up = r.randint(0, 5); side = PICK(r, [('left', 'trái', 'right', 'phải'), ('right', 'phải', 'left', 'trái')])
    nm = PICK(r, [('a bench', 'một chiếc ghế đá'), ('a lamp', 'một cột đèn'), ('a tree', 'một cái cây'), ('a flower pot', 'một chậu hoa')])
    return Q4('A park plan is symmetrical about a straight path \\(d\\). There is %s %d m to the %s of the path. Where must the matching object be placed?' % (nm[0], d, side[0]),
              'Sơ đồ một công viên đối xứng qua lối đi thẳng \\(d\\). Có %s cách lối đi %d m về bên %s. Vật tương ứng phải đặt ở đâu?' % (nm[1], d, side[1]),
              tx('%d m to the %s of \\(d\\), directly opposite' % (d, side[2]), 'cách \\(d\\) %d m về bên %s, đối diện vật ban đầu' % (d, side[3])),
              [tx('%d m to the %s of \\(d\\)' % (2 * d, side[2]), 'cách \\(d\\) %d m về bên %s' % (2 * d, side[3])), tx('%d m to the %s of \\(d\\)' % (d, side[0]), 'cách \\(d\\) %d m về bên %s' % (d, side[1])), tx('on the path \\(d\\)', 'ngay trên lối đi \\(d\\)')],
              'Matching points are on opposite sides of the line of symmetry, at the same distance.', 'Hai điểm tương ứng nằm về hai phía của trục đối xứng và cách trục như nhau.')

def b21_fold(r, lv):
    k = PICK(r, ['fold', 'heart', 'circle'])
    if k == 'fold':
        return Q4('How can you check that a paper shape has a line of symmetry?', 'Làm thế nào để kiểm tra một hình cắt bằng giấy có trục đối xứng?',
                  tx('Fold it along the line and check that the two halves overlap exactly', 'Gấp hình theo đường thẳng đó và kiểm tra hai nửa chồng khít lên nhau'),
                  [tx('Measure its perimeter', 'Đo chu vi của hình'), tx('Turn it a half-turn', 'Quay hình nửa vòng'), tx('Count its vertices', 'Đếm số đỉnh của hình')],
                  'Folding along a line of symmetry makes the two halves overlap exactly.', 'Gấp theo trục đối xứng thì hai nửa chồng khít lên nhau.')
    if k == 'circle':
        return Q4('How many lines of symmetry does a circle have?', 'Đường tròn có bao nhiêu trục đối xứng?', tx('infinitely many', 'vô số'), [tx('1', '1'), tx('2', '2'), tx('4', '4')],
                  'Every line through the center is a line of symmetry.', 'Mọi đường thẳng đi qua tâm đều là trục đối xứng.')
    return Q4('Fold a sheet of paper in half, cut half of a heart along the fold, then unfold it. Which line is a line of symmetry of the heart?', 'Gấp đôi tờ giấy, cắt nửa hình trái tim sát nếp gấp rồi mở ra. Đường nào là trục đối xứng của hình trái tim?',
              tx('the fold', 'nếp gấp'), [tx('the edge of the paper', 'mép tờ giấy'), tx('any line through the heart', 'mọi đường thẳng cắt hình'), tx('there is none', 'không có')], 'The two halves were cut together along the fold.', 'Hai nửa được cắt cùng lúc nên đối xứng qua nếp gấp.')

def b21_claim(r, lv):
    C = [('Every rectangle has 4 lines of symmetry.', 'Mọi hình chữ nhật đều có 4 trục đối xứng.', False), ('A square has more lines of symmetry than a rectangle that is not a square.', 'Hình vuông có nhiều trục đối xứng hơn hình chữ nhật không phải hình vuông.', True),
         ('A circle has infinitely many lines of symmetry.', 'Đường tròn có vô số trục đối xứng.', True), ('A parallelogram that is not a rectangle and not a rhombus has 2 lines of symmetry.', 'Hình bình hành không phải hình chữ nhật, không phải hình thoi có 2 trục đối xứng.', False),
         ('An isosceles trapezoid has exactly one line of symmetry.', 'Hình thang cân có đúng một trục đối xứng.', True), ('An equilateral triangle has 3 lines of symmetry.', 'Tam giác đều có 3 trục đối xứng.', True),
         ('A regular hexagon has 3 lines of symmetry.', 'Lục giác đều có 3 trục đối xứng.', False)]
    ns = r.sample(NAMES, 3); cs = r.sample(C, 3)
    if sum(1 for c in cs if c[2]) != 1: raise AssertionError
    who = [n for n, c in zip(ns, cs) if c[2]][0]
    return Q4('%s: “%s” %s: “%s” %s: “%s” Who is correct?' % (ns[0], cs[0][0], ns[1], cs[1][0], ns[2], cs[2][0]), '%s: “%s” %s: “%s” %s: “%s” Bạn nào nói đúng?' % (ns[0], cs[0][1], ns[1], cs[1][1], ns[2], cs[2][1]),
              tx(who, who), [tx(n, n) for n in ns if n != who] + [tx('Nobody', 'Không bạn nào')], 'Only %s’s statement is true.' % who, 'Chỉ có bạn %s nói đúng.' % who)

TF21 = [('A square has 4 lines of symmetry.', 'Hình vuông có 4 trục đối xứng.', True), ('A rectangle (not a square) has 4 lines of symmetry.', 'Hình chữ nhật (không phải hình vuông) có 4 trục đối xứng.', False),
        ('The letter H has two lines of symmetry.', 'Chữ H có hai trục đối xứng.', True), ('The letter N has a line of symmetry.', 'Chữ N có trục đối xứng.', False),
        ('A regular hexagon has 6 lines of symmetry.', 'Lục giác đều có 6 trục đối xứng.', True), ('A parallelogram (not a rectangle, not a rhombus) has no line of symmetry.', 'Hình bình hành (không phải hình chữ nhật, hình thoi) không có trục đối xứng.', True)]

def b21_tf_calc(r, lv):
    k = PICK(r, [x for x in SHAPES if x != 'seg']); n = SHAPES[k][2]; ok = r.random() < .5; c = n if ok else PICK(r, [n + 1, n + 2, max(0, n - 1) if n else 2])
    if (c == n) != ok: raise AssertionError
    return dict(en='%s has %d line%s of symmetry.' % (cap(sn(k, 0)), c, '' if c == 1 else 's'), vi='%s có %d trục đối xứng.' % (cap(sn(k, 1)), c), ans=ok,
                ee='It has %d.' % n, ev='Có %d trục đối xứng.' % n)

def b21_short(r, lv):
    q = b21_count(r, lv); return dict(en=q['en'], vi=q['vi'], key=q['opts'][0], ee=q['ee'], ev=q['ev'])

def b21_short2(r, lv):
    w = ''.join(r.sample([c for c in LET], 5)); n = sum(1 for c in w if nlines(c))
    return dict(en='How many of the capital letters %s have at least one line of symmetry?' % ', '.join(w), vi='Trong các chữ cái in hoa %s, có bao nhiêu chữ có ít nhất một trục đối xứng?' % ', '.join(w), key=str(n),
                ee='Letters with a line of symmetry: %s.' % (', '.join(c for c in w if nlines(c)) or 'none'), ev='Các chữ có trục đối xứng: %s.' % (', '.join(c for c in w if nlines(c)) or 'không có'))

L21_GROUPS = [[('mcq', b21_count), ('mcq', b21_letter), ('mcq', b21_count)], [('tf', TFQ(TF21)), ('tf', b21_tf_calc)], [('short', b21_short), ('short', b21_short2)],
              [('mcq', b21_count), ('mcq', b21_which), ('mcq', b21_letter)], [('mcq', b21_which), ('mcq', b21_letter), ('mcq', b21_fold)],
              [('mcq', b21_word), ('mcq', b21_grid), ('mcq', b21_which)], [('mcq', b21_grid), ('mcq', b21_claim), ('mcq', b21_word)]]

# =====================================================================================================
# BÀI 22. HÌNH CÓ TÂM ĐỐI XỨNG
# =====================================================================================================
def b22_has(r, lv):
    k = PICK(r, ['yes', 'no'])
    if k == 'yes': g = PICK(r, [x for x in SHAPES if SHAPES[x][3]]); bads = r.sample([x for x in SHAPES if not SHAPES[x][3]], 3); q = ('has a center of symmetry', 'có tâm đối xứng')
    else: g = PICK(r, [x for x in SHAPES if not SHAPES[x][3]]); bads = r.sample([x for x in SHAPES if SHAPES[x][3]], 3); q = ('does not have a center of symmetry', 'không có tâm đối xứng')
    return Q4('Which shape %s?' % q[0], 'Hình nào %s?' % q[1], tx(cap(sn(g, 0)), cap(sn(g, 1))), [tx(cap(sn(b, 0)), cap(sn(b, 1))) for b in bads],
              'After a half-turn (180°) about its center, %s %s.' % (sn(g, 0), 'coincides with itself' if SHAPES[g][3] else 'does not coincide with itself'),
              'Quay nửa vòng (180°) quanh tâm, %s %s.' % (sn(g, 1), 'trùng khít với chính nó' if SHAPES[g][3] else 'không trùng khít với chính nó'))

def b22_where(r, lv):
    k = PICK(r, ['sq', 'rect', 'para', 'rhom', 'hex', 'seg', 'circle'])
    if k == 'circle': g = ('its center', 'tâm của đường tròn')
    elif k == 'seg': g = ('its midpoint', 'trung điểm của đoạn thẳng')
    elif k == 'hex': g = ('the point where its main diagonals meet', 'giao điểm của ba đường chéo chính')
    else: g = ('the point where its diagonals meet', 'giao điểm của hai đường chéo')
    nm = ('a circle', 'đường tròn') if k == 'circle' else (sn(k, 0), sn(k, 1))
    alts = [('one of its vertices', 'một đỉnh của hình'), ('the midpoint of one side', 'trung điểm của một cạnh'), ('any point inside the shape', 'một điểm bất kì bên trong hình'), ('it has no center of symmetry', 'hình không có tâm đối xứng')]
    if k == 'seg': alts = [('one of its endpoints', 'một đầu mút'), ('any point of the segment', 'một điểm bất kì trên đoạn thẳng'), ('it has no center of symmetry', 'không có tâm đối xứng')]
    if k == 'circle': alts = [('any point on the circle', 'một điểm bất kì trên đường tròn'), ('it has no center of symmetry', 'không có tâm đối xứng'), ('any point inside the circle', 'một điểm bất kì bên trong đường tròn')]
    return Q4('Where is the center of symmetry of %s?' % nm[0], 'Tâm đối xứng của %s là' % nm[1], tx(*g), [tx(*a) for a in r.sample(alts, 3)],
              'A half-turn about this point maps the shape onto itself.', 'Quay hình nửa vòng quanh điểm đó thì hình trùng khít với chính nó.')

def b22_letter(r, lv):
    k = PICK(r, ['c', 'cnoline', 'no'])
    if k == 'c': good = PICK(r, [c for c in LET if LET[c][2]]); bads = r.sample([c for c in LET if not LET[c][2]], 3); q = ('has a center of symmetry', 'có tâm đối xứng')
    elif k == 'cnoline': good = PICK(r, ['N', 'S', 'Z']); bads = r.sample(['H', 'O', 'X', 'I', 'A', 'M', 'B'], 3); q = ('has a center of symmetry but no line of symmetry', 'có tâm đối xứng nhưng không có trục đối xứng')
    else: good = PICK(r, [c for c in LET if not LET[c][2] and nlines(c)]); bads = r.sample([c for c in LET if LET[c][2]], 3); q = ('has a line of symmetry but no center of symmetry', 'có trục đối xứng nhưng không có tâm đối xứng')
    return Q4('Which capital letter %s?' % q[0], 'Chữ cái in hoa nào %s?' % q[1], tx(good, good), [tx(b, b) for b in bads],
              'Turn the letter upside down (a half-turn): does it look the same?', 'Xoay ngược chữ cái (quay nửa vòng): chữ có trùng khít với chính nó không?')

def b22_word(r, lv):
    W = ['SOS', 'NOON', 'SWIMS', 'OXO', 'XOX', 'HOH', 'NOS']
    W = ['SOS', 'NOON', 'SWIMS', 'OXO', 'XOX', 'HOH', 'ZOZ', 'SIS']
    good = PICK(r, W); bads = r.sample(['MOM', 'TOT', 'BOX', 'CODE', 'WOW', 'HIDE', 'DAD', 'BED'], 3)
    return Q4('Written in capital letters, which word looks the same after a half-turn (it has a center of symmetry)?', 'Viết bằng chữ in hoa, từ nào trông vẫn như cũ sau khi quay nửa vòng (có tâm đối xứng)?',
              tx(good, good), [tx(b, b) for b in bads], 'Turning %s upside down gives %s again.' % (good, good), 'Xoay ngược từ %s ta vẫn được %s.' % (good, good))

def b22_lamp(r, lv):
    a, b = r.randint(1, 6), r.randint(1, 6); h = PICK(r, [('left', 'trái', 'right', 'phải'), ('right', 'phải', 'left', 'trái')]); v = PICK(r, [('above', 'phía trên', 'below', 'phía dưới'), ('below', 'phía dưới', 'above', 'phía trên')])
    good = tx('%d m to the %s and %d m %s \\(O\\)' % (a, h[2], b, v[2]), '%d m về bên %s và %d m về %s điểm \\(O\\)' % (a, h[3], b, v[3]))
    bads = [tx('%d m to the %s and %d m %s \\(O\\)' % (a, h[2], b, v[0]), '%d m về bên %s và %d m về %s điểm \\(O\\)' % (a, h[3], b, v[1])),
            tx('%d m to the %s and %d m %s \\(O\\)' % (a, h[0], b, v[2]), '%d m về bên %s và %d m về %s điểm \\(O\\)' % (a, h[1], b, v[3])),
            tx('%d m to the %s and %d m %s \\(O\\)' % (2 * a, h[2], 2 * b, v[2]), '%d m về bên %s và %d m về %s điểm \\(O\\)' % (2 * a, h[3], 2 * b, v[3]))]
    return Q4('A park plan has point symmetry about \\(O\\). A lamp stands %d m to the %s and %d m %s \\(O\\). Where must the matching lamp be?' % (a, h[0], b, v[0]),
              'Sơ đồ công viên có tâm đối xứng \\(O\\). Một cột đèn ở %d m về bên %s và %d m về %s điểm \\(O\\). Cột đèn tương ứng phải ở đâu?' % (a, h[1], b, v[1]),
              good, bads, '\\(O\\) is the midpoint of the segment joining the two lamps.', '\\(O\\) là trung điểm của đoạn thẳng nối hai cột đèn.')

def b22_both(r, lv):
    k = PICK(r, ['both', 'lineonly', 'centeronly'])
    if k == 'both': g = PICK(r, ['sq', 'rect', 'rhom', 'hex', 'oct']); bads = r.sample(['para', 'eqtri', 'trap', 'isotri', 'pent'], 3); q = ('has both a line of symmetry and a center of symmetry', 'vừa có trục đối xứng vừa có tâm đối xứng')
    elif k == 'lineonly': g = PICK(r, ['eqtri', 'trap', 'isotri', 'pent']); bads = r.sample(['para', 'sq', 'rect', 'hex', 'rhom'], 3); q = ('has a line of symmetry but no center of symmetry', 'có trục đối xứng nhưng không có tâm đối xứng')
    else: g = 'para'; bads = r.sample(['sq', 'eqtri', 'trap', 'rect', 'hex'], 3); q = ('has a center of symmetry but no line of symmetry', 'có tâm đối xứng nhưng không có trục đối xứng')
    return Q4('Which shape %s?' % q[0], 'Hình nào %s?' % q[1], tx(cap(sn(g, 0)), cap(sn(g, 1))), [tx(cap(sn(b, 0)), cap(sn(b, 1))) for b in bads],
              '%s: %d line%s of symmetry; %s center of symmetry.' % (cap(sn(g, 0)), SHAPES[g][2], '' if SHAPES[g][2] == 1 else 's', 'has a' if SHAPES[g][3] else 'no'),
              '%s: %d trục đối xứng; %s tâm đối xứng.' % (cap(sn(g, 1)), SHAPES[g][2], 'có' if SHAPES[g][3] else 'không có'))

def b22_seg(r, lv):
    a = r.randint(2, 15); L = PICK(r, [('AB', 'O'), ('MN', 'I'), ('PQ', 'K')])
    return Q4('Point \\(%s\\) is the center of symmetry of segment \\(%s\\), and \\(%s%s=%d\\) cm. How long is \\(%s\\)?' % (L[1], L[0], L[0][0], L[1], a, L[0]),
              'Điểm \\(%s\\) là tâm đối xứng của đoạn thẳng \\(%s\\), \\(%s%s=%d\\) cm. Độ dài đoạn \\(%s\\) là' % (L[1], L[0], L[0][0], L[1], a, L[0]),
              '%d\\text{ cm}' % (2 * a), ['%d\\text{ cm}' % x for x in [a, a + 2, 4 * a]], '\\(%s\\) is the midpoint: \\(%s=2\\cdot %d\\).' % (L[1], L[0], a), '\\(%s\\) là trung điểm: \\(%s=2\\cdot %d\\).' % (L[1], L[0], a))

def b22_claim(r, lv):
    C = [('Every shape with a line of symmetry also has a center of symmetry.', 'Mọi hình có trục đối xứng đều có tâm đối xứng.', False), ('Every parallelogram has a center of symmetry.', 'Mọi hình bình hành đều có tâm đối xứng.', True),
         ('The center of a circle is its center of symmetry.', 'Tâm của đường tròn là tâm đối xứng của nó.', True), ('An equilateral triangle has a center of symmetry.', 'Tam giác đều có tâm đối xứng.', False),
         ('A half-turn is a rotation of 90°.', 'Phép quay nửa vòng là quay một góc 90°.', False), ('A regular hexagon has a center of symmetry.', 'Lục giác đều có tâm đối xứng.', True), ('An isosceles trapezoid has a center of symmetry.', 'Hình thang cân có tâm đối xứng.', False)]
    ns = r.sample(NAMES, 3); cs = r.sample(C, 3)
    if sum(1 for c in cs if c[2]) != 1: raise AssertionError
    who = [n for n, c in zip(ns, cs) if c[2]][0]
    return Q4('%s: “%s” %s: “%s” %s: “%s” Who is correct?' % (ns[0], cs[0][0], ns[1], cs[1][0], ns[2], cs[2][0]), '%s: “%s” %s: “%s” %s: “%s” Bạn nào nói đúng?' % (ns[0], cs[0][1], ns[1], cs[1][1], ns[2], cs[2][1]),
              tx(who, who), [tx(n, n) for n in ns if n != who] + [tx('Nobody', 'Không bạn nào')], 'Only %s’s statement is true.' % who, 'Chỉ có bạn %s nói đúng.' % who)

TF22 = [('A half-turn is a rotation of 180°.', 'Phép quay nửa vòng là quay một góc 180°.', True), ('An equilateral triangle has a center of symmetry.', 'Tam giác đều có tâm đối xứng.', False),
        ('The intersection of the diagonals of a parallelogram is its center of symmetry.', 'Giao điểm hai đường chéo của hình bình hành là tâm đối xứng của nó.', True), ('The letter S has a center of symmetry.', 'Chữ S có tâm đối xứng.', True),
        ('The letter A has a center of symmetry.', 'Chữ A có tâm đối xứng.', False), ('A shape can have a center of symmetry but no line of symmetry.', 'Một hình có thể có tâm đối xứng mà không có trục đối xứng.', True)]

def b22_tf_calc(r, lv):
    k = PICK(r, list(SHAPES)); ok = r.random() < .5; claim = SHAPES[k][3] == ok
    return dict(en='%s %s a center of symmetry.' % (cap(sn(k, 0)), 'has' if claim else 'does not have'), vi='%s %s tâm đối xứng.' % (cap(sn(k, 1)), 'có' if claim else 'không có'), ans=ok,
                ee='%s %s a center of symmetry.' % (cap(sn(k, 0)), 'has' if SHAPES[k][3] else 'does not have'), ev='%s %s tâm đối xứng.' % (cap(sn(k, 1)), 'có' if SHAPES[k][3] else 'không có'))

def b22_short(r, lv):
    w = ''.join(r.sample([c for c in LET], 6)); n = sum(1 for c in w if LET[c][2])
    return dict(en='How many of the capital letters %s have a center of symmetry?' % ', '.join(w), vi='Trong các chữ cái in hoa %s, có bao nhiêu chữ có tâm đối xứng?' % ', '.join(w), key=str(n),
                ee='Letters with a center of symmetry: %s.' % (', '.join(c for c in w if LET[c][2]) or 'none'), ev='Các chữ có tâm đối xứng: %s.' % (', '.join(c for c in w if LET[c][2]) or 'không có'))

def b22_short2(r, lv):
    q = b22_seg(r, lv); return dict(en=q['en'] + ' (in cm)', vi=q['vi'] + ' (đơn vị cm)', key=q['opts'][0].split('\\')[0], ee=q['ee'], ev=q['ev'])

L22_GROUPS = [[('mcq', b22_has), ('mcq', b22_where), ('mcq', b22_has)], [('tf', TFQ(TF22)), ('tf', b22_tf_calc)], [('short', b22_short), ('short', b22_short2)],
              [('mcq', b22_has), ('mcq', b22_letter), ('mcq', b22_where)], [('mcq', b22_letter), ('mcq', b22_both), ('mcq', b22_seg)],
              [('mcq', b22_both), ('mcq', b22_word), ('mcq', b22_lamp)], [('mcq', b22_lamp), ('mcq', b22_claim), ('mcq', b22_word)]]

_FEW = ('b21_count', 'b21_which', 'b21_letter', 'b21_word', 'b21_fold', 'b22_has', 'b22_where', 'b22_letter', 'b22_word', 'b22_both')
def _ctx(f):
    def g(r, lv):
        q = f(r, lv); nm = PICK(r, NAMES); c = '6' + PICK(r, 'ABCDEGH'); n = r.randint(1, 12)
        q['en'] = 'Card %d, %s (class %s): ' % (n, nm, c) + q['en']; q['vi'] = 'Thẻ số %d, bạn %s (lớp %s): ' % (n, nm, c) + q['vi']; return q
    g.__name__ = f.__name__; return g
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g):
            if _b.__name__ in _FEW and _k == 'mcq': _g[_i] = (_k, _ctx(_b))
for _G in [v for k, v in list(globals().items()) if k.endswith('_GROUPS')]:
    for _g in _G:
        for _i, (_k, _b) in enumerate(_g): _g[_i] = (_k, _en_dot(_b))
