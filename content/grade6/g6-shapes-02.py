# -*- coding: utf-8 -*-
"""Nội dung bài g6-shapes-02 = Toán 6 KNTT, Bài 19: Hình chữ nhật. Hình thoi. Hình bình hành. Hình thang cân – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 4 – Lesson 19."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import fig_g6 as F
import sp_g6c

LID = 'g6-shapes-02'
CH = 'Một số hình phẳng trong thực tiễn'
TOPIC = ('Plane Shapes in Real Life', CH)
ensure_vocab([
 ('g6-rectangle', 'rectangle', 'hình chữ nhật', CH, 'A rectangle has four right angles.', ''),
 ('g6-rhombus', 'rhombus (plural: rhombuses, rhombi)', 'hình thoi', CH, 'A rhombus has four equal sides.', ''),
 ('g6-iso-trap', 'isosceles trapezoid', 'hình thang cân', CH, 'An isosceles trapezoid has two equal legs.', ''),
 ('g6-opp-sides', 'opposite sides', 'hai cạnh đối', CH, 'The opposite sides of a rectangle are equal.', ''),
 ('g6-adj-sides', 'adjacent sides', 'hai cạnh kề', CH, 'AB and BC are adjacent sides of rectangle ABCD.', ''),
 ('g6-opp-angles', 'opposite angles', 'hai góc đối', CH, 'The opposite angles of a parallelogram are equal.', ''),
 ('g6-base', 'base (of a trapezoid)', 'đáy (của hình thang)', CH, 'AB and CD are the bases of trapezoid ABCD.', ''),
 ('g6-base-angles', 'base angles', 'hai góc kề một đáy', CH, 'The base angles of an isosceles trapezoid are equal.', ''),
 ('g6-leg', 'leg (of a trapezoid)', 'cạnh bên (của hình thang)', CH, 'The two legs of an isosceles trapezoid are equal.', ''),
])
load_vocab()

F_RECT = F.quad('rect', cap=('Rectangle \\(ABCD\\)', 'Hình chữ nhật \\(ABCD\\)'), height=200)
F_RHOM = F.quad('rhom', cap=('Rhombus \\(ABCD\\)', 'Hình thoi \\(ABCD\\)'), height=200)
F_PARA = F.quad('para', diags=False, cap=('Parallelogram \\(ABCD\\)', 'Hình bình hành \\(ABCD\\)'), height=200)
F_TRAP = F.quad('trap', cap=('Isosceles trapezoid \\(ABCD\\) (bases \\(AB\\), \\(CD\\))', 'Hình thang cân \\(ABCD\\) (hai đáy \\(AB\\), \\(CD\\))'), height=200)
F_TAB = TBL([('Shape', 'Hình'), ('Sides', 'Cạnh'), ('Angles', 'Góc'), ('Diagonals', 'Đường chéo')],
            [[('rectangle', 'hình chữ nhật'), ('opposite sides parallel and equal', 'các cạnh đối song song và bằng nhau'), ('four right angles', 'bốn góc vuông'), ('equal', 'bằng nhau')],
             [('rhombus', 'hình thoi'), ('four equal sides; opposite sides parallel', 'bốn cạnh bằng nhau; các cạnh đối song song'), ('opposite angles equal', 'các góc đối bằng nhau'), ('perpendicular', 'vuông góc với nhau')],
             [('parallelogram', 'hình bình hành'), ('opposite sides parallel and equal', 'các cạnh đối song song và bằng nhau'), ('opposite angles equal', 'các góc đối bằng nhau'), ('meet at their midpoints', 'cắt nhau tại trung điểm mỗi đường')],
             [('isosceles trapezoid', 'hình thang cân'), ('two parallel bases; two equal legs', 'hai đáy song song; hai cạnh bên bằng nhau'), ('base angles equal', 'hai góc kề một đáy bằng nhau'), ('equal', 'bằng nhau')]],
            ('Summary of properties', 'Tóm tắt tính chất'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Squares and regular hexagons (Lesson 18)', 'Hình vuông, lục giác đều (Bài 18)'))
goals = [
 (r'recognize rectangles, rhombuses, parallelograms and isosceles trapezoids and describe their sides, angles and diagonals;', r'nhận biết [[hình chữ nhật]], [[hình thoi]], [[hình bình hành]], [[hình thang cân]]; mô tả cạnh, góc, đường chéo của chúng;'),
 (r'construct a rectangle, a rhombus, a parallelogram with a ruler, a set square and a compass;', r'vẽ hình chữ nhật, hình thoi, hình bình hành bằng thước thẳng, [[ê ke]], [[compa]];'),
 (r'find these shapes in real life and in other shapes (for example in a regular hexagon).', r'nhận ra các hình này trong thực tế và trong các hình khác (chẳng hạn trong lục giác đều).')]
vocab = [
 (r'<b>rectangle</b>, <b>rhombus</b>, <b>parallelogram</b>, <b>isosceles trapezoid</b>.', r'[[Hình chữ nhật]], [[hình thoi]], [[hình bình hành]], [[hình thang cân]].'),
 (r'<b>opposite sides</b>, <b>adjacent sides</b>, <b>opposite angles</b>.', r'[[Hai cạnh đối]], [[hai cạnh kề]], [[hai góc đối]].'),
 (r'<b>base</b>, <b>leg</b>, <b>base angles</b> (of a trapezoid); <b>parallel</b>, <b>perpendicular</b>.', r'[[Đáy|đáy (của hình thang)]], [[cạnh bên|cạnh bên (của hình thang)]], [[hai góc kề một đáy]]; [[song song]], [[vuông góc]].')]
phrases = [
 (r'<b>The opposite sides of a parallelogram are equal and parallel.</b>', r'Hình bình hành có các cạnh đối song song và bằng nhau.'),
 (r'<b>The diagonals of a rhombus are perpendicular.</b>', r'Hai đường chéo của hình thoi vuông góc với nhau.'),
 (r'<b>The base angles of an isosceles trapezoid are equal.</b>', r'Hình thang cân có hai góc kề một đáy bằng nhau.')]
review = T(r'<b>Lesson 18.</b> Square: four equal sides, four right angles, equal perpendicular diagonals.', r'<b>Bài 18.</b> Hình vuông: bốn cạnh bằng nhau, bốn góc vuông, hai đường chéo bằng nhau và vuông góc.')

theory = '<h3>19.1 %s</h3>' % TI('Rectangles and rhombuses', 'Hình chữ nhật, hình thoi')
theory += BOX('blue', ('Rectangle', 'Hình chữ nhật'),
  T(r'A <b>rectangle</b> \(ABCD\) has four right angles; opposite sides are parallel and equal; the two diagonals are equal and meet at their midpoints.', r'<b>Hình chữ nhật</b> \(ABCD\) có bốn góc vuông; các cạnh đối song song và bằng nhau; hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường.'), F_RECT)
theory += BOX('mint', ('Rhombus', 'Hình thoi'),
  T(r'A <b>rhombus</b> \(ABCD\) has four equal sides; opposite sides are parallel; opposite angles are equal; the diagonals are perpendicular and meet at their midpoints.', r'<b>Hình thoi</b> \(ABCD\) có bốn cạnh bằng nhau; các cạnh đối song song; các góc đối bằng nhau; hai đường chéo vuông góc với nhau và cắt nhau tại trung điểm mỗi đường.'), F_RHOM)
theory += '<h3>19.2 %s</h3>' % TI('Parallelograms and isosceles trapezoids', 'Hình bình hành, hình thang cân')
theory += BOX('blue', ('Parallelogram', 'Hình bình hành'),
  T(r'A <b>parallelogram</b> \(ABCD\) has opposite sides parallel and equal; opposite angles equal; the diagonals meet at their midpoints.', r'<b>Hình bình hành</b> \(ABCD\) có các cạnh đối song song và bằng nhau; các góc đối bằng nhau; hai đường chéo cắt nhau tại trung điểm mỗi đường.'), F_PARA)
theory += BOX('mint', ('Isosceles trapezoid', 'Hình thang cân'),
  T(r'An <b>isosceles trapezoid</b> \(ABCD\) has two parallel <b>bases</b> \(AB\), \(CD\) and two equal <b>legs</b> \(AD=BC\); the two angles adjacent to each base are equal; the two diagonals are equal.', r'<b>Hình thang cân</b> \(ABCD\) có hai <b>đáy</b> \(AB\), \(CD\) song song và hai <b>cạnh bên</b> bằng nhau \(AD=BC\); hai góc kề một đáy bằng nhau; hai đường chéo bằng nhau.'), F_TRAP)
theory += F_TAB

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which shape?', 'Hình nào?'),
  T(r'Name the shape: a) four equal sides and perpendicular diagonals; b) four right angles; c) two parallel bases and two equal legs; d) opposite sides parallel and equal (no right angle, sides not all equal).', r'Gọi tên hình: a) bốn cạnh bằng nhau, hai đường chéo vuông góc; b) bốn góc vuông; c) hai đáy song song, hai cạnh bên bằng nhau; d) các cạnh đối song song và bằng nhau (không có góc vuông, các cạnh không bằng nhau hết).'),
  ('Use the table of properties.', 'Dùng bảng tính chất.'),
  [T(r'a) rhombus; b) rectangle;', r'a) hình thoi; b) hình chữ nhật;'), T(r'c) isosceles trapezoid; d) parallelogram.', r'c) hình thang cân; d) hình bình hành.')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Lengths and angles', 'Độ dài và góc'),
  T(r'a) Rectangle \(ABCD\) has \(AB=8\) cm, \(BC=5\) cm, \(AC=9.4\) cm. Find \(CD\), \(AD\), \(BD\). b) Parallelogram \(MNPQ\) has \(\widehat{M}=70^{\circ}\), \(\widehat{N}=110^{\circ}\). Find \(\widehat{P}\) and \(\widehat{Q}\).', r'a) Hình chữ nhật \(ABCD\) có \(AB=8\) cm, \(BC=5\) cm, \(AC=9{,}4\) cm. Tính \(CD\), \(AD\), \(BD\). b) Hình bình hành \(MNPQ\) có \(\widehat{M}=70^{\circ}\), \(\widehat{N}=110^{\circ}\). Tìm \(\widehat{P}\) và \(\widehat{Q}\).'),
  ('Opposite sides / angles are equal; diagonals of a rectangle are equal.', 'Cạnh đối, góc đối bằng nhau; hai đường chéo của hình chữ nhật bằng nhau.'),
  [T(r'a) \(CD=AB=8\) cm, \(AD=BC=5\) cm, \(BD=AC=9.4\) cm.', r'a) \(CD=AB=8\) cm, \(AD=BC=5\) cm, \(BD=AC=9{,}4\) cm.'),
   T(r'b) \(\widehat{P}=\widehat{M}=70^{\circ}\), \(\widehat{Q}=\widehat{N}=110^{\circ}\).', r'b) \(\widehat{P}=\widehat{M}=70^{\circ}\), \(\widehat{Q}=\widehat{N}=110^{\circ}\).')],
  T(r'8 cm, 5 cm, 9.4 cm; \(70^{\circ}\), \(110^{\circ}\).', r'8 cm, 5 cm, 9,4 cm; \(70^{\circ}\), \(110^{\circ}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Constructing a parallelogram', 'Vẽ hình bình hành'),
  T(r'Construct parallelogram \(ABCD\) with adjacent sides \(AB=6\) cm and \(BC=8\) cm.', r'Vẽ hình bình hành \(ABCD\) có hai cạnh kề \(AB=6\) cm, \(BC=8\) cm.'),
  ('Use lines parallel to the sides.', 'Dùng các đường thẳng song song với các cạnh.'),
  [T(r'Step 1: draw \(AB=6\) cm. Step 2: draw a line through \(B\), mark \(C\) with \(BC=8\) cm.', r'Bước 1: vẽ \(AB=6\) cm. Bước 2: vẽ một đường thẳng qua \(B\), lấy điểm \(C\) sao cho \(BC=8\) cm.'),
   T(r'Step 3: through \(A\) draw a line parallel to \(BC\); through \(C\) a line parallel to \(AB\). They meet at \(D\).', r'Bước 3: qua \(A\) vẽ đường thẳng song song với \(BC\); qua \(C\) vẽ đường thẳng song song với \(AB\). Hai đường thẳng cắt nhau tại \(D\).')],
  T(r'\(ABCD\) is the required parallelogram.', r'\(ABCD\) là hình bình hành cần vẽ.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Folding and cutting', 'Gấp và cắt giấy'),
  T(r'a) Fold a rectangular sheet of paper in half, cut along a segment joining the two edges that do not contain the fold, then unfold. What shape do you get? Why? b) Cut a rhombus along its two diagonals: what are the four pieces?', r'a) Gấp đôi tờ giấy hình chữ nhật, cắt theo một đoạn thẳng nối hai mép không chứa nếp gấp rồi mở ra. Ta được hình gì? Vì sao? b) Cắt một hình thoi theo hai đường chéo: bốn mảnh là những hình gì?'),
  ('The fold is a line of symmetry.', 'Nếp gấp là trục đối xứng.'),
  [T(r'a) An isosceles trapezoid: the two legs are cut at the same time, so they are equal; the two bases are parallel edges of the sheet.', r'a) Hình thang cân: hai cạnh bên được cắt cùng một lúc nên bằng nhau; hai đáy là hai mép song song của tờ giấy.'),
   T(r'b) Four equal right triangles (the diagonals are perpendicular and bisect each other).', r'b) Bốn tam giác vuông bằng nhau (hai đường chéo vuông góc và cắt nhau tại trung điểm mỗi đường).')],
  T(r'An isosceles trapezoid; four equal right triangles.', r'Hình thang cân; bốn tam giác vuông bằng nhau.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Shapes in a hexagon', 'Các hình trong lục giác đều'),
  T(r'In the regular hexagon \(ABCDEF\) with center \(O\), name: a) all isosceles trapezoids with four consecutive vertices; b) all rectangles with vertices among \(A, \ldots, F\); c) a rhombus with a vertex at \(O\).', r'Trong lục giác đều \(ABCDEF\) tâm \(O\), hãy kể tên: a) tất cả các hình thang cân có bốn đỉnh là bốn đỉnh liên tiếp; b) tất cả các hình chữ nhật có đỉnh là đỉnh của lục giác; c) một hình thoi có một đỉnh là \(O\).'),
  ('Use the main diagonals.', 'Dùng các đường chéo chính.'),
  [T(r'a) \(ABCD, BCDE, CDEF, DEFA, EFAB, FABC\) (6 trapezoids).', r'a) \(ABCD, BCDE, CDEF, DEFA, EFAB, FABC\) (6 hình thang cân).'),
   T(r'b) \(ABDE, BCEF, CDFA\) (3 rectangles). c) \(ABCO\): \(OA=AB=BC=CO\).', r'b) \(ABDE, BCEF, CDFA\) (3 hình chữ nhật). c) \(ABCO\): \(OA=AB=BC=CO\).')],
  T(r'6 trapezoids, 3 rectangles, rhombus \(ABCO\).', r'6 hình thang cân, 3 hình chữ nhật, hình thoi \(ABCO\).'))

_SETS = sp_g6c.BANK(sp_g6c.L19_GROUPS, start=1, seeds=(6191, 6192, 6193))
practice = LEVEL_PRACTICE(sp_g6c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Diagonals of a rhombus are equal?</b> Not in general – they are perpendicular (equal only for a square).', r'<b>Hai đường chéo hình thoi bằng nhau?</b> Không nhất thiết – chúng vuông góc (chỉ bằng nhau khi là hình vuông).'),
 (r'<b>Any trapezoid has equal legs?</b> Only an isosceles trapezoid does.', r'<b>Hình thang nào cũng có hai cạnh bên bằng nhau?</b> Chỉ hình thang cân mới có.'),
 (r'<b>Opposite angles vs adjacent angles:</b> in a parallelogram \(\widehat{A}=\widehat{C}\), not \(\widehat{A}=\widehat{B}\).', r'<b>Nhầm góc đối và góc kề:</b> trong hình bình hành \(\widehat{A}=\widehat{C}\), không phải \(\widehat{A}=\widehat{B}\).')]
summary = [
 (r'Rectangle: four right angles, equal diagonals. Rhombus: four equal sides, perpendicular diagonals.', r'Hình chữ nhật: bốn góc vuông, hai đường chéo bằng nhau. Hình thoi: bốn cạnh bằng nhau, hai đường chéo vuông góc.'),
 (r'Parallelogram: opposite sides parallel and equal, opposite angles equal.', r'Hình bình hành: các cạnh đối song song và bằng nhau, các góc đối bằng nhau.'),
 (r'Isosceles trapezoid: parallel bases, equal legs, equal base angles, equal diagonals.', r'Hình thang cân: hai đáy song song, hai cạnh bên bằng nhau, hai góc kề một đáy bằng nhau, hai đường chéo bằng nhau.'),
 (r'Key English: rectangle, rhombus, parallelogram, isosceles trapezoid, opposite sides, base, leg.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hình chữ nhật]], [[hình thoi]], [[hình bình hành]], [[hình thang cân]], [[hai cạnh đối]], [[hai góc đối]].')]
checks = [
 (r'I can recognize the four shapes and their properties.', r'Em nhận biết được bốn hình và tính chất của chúng.'),
 (r'I can construct a rectangle and a parallelogram.', r'Em vẽ được hình chữ nhật, hình bình hành.'),
 (r'I can find these shapes in other figures.', r'Em nhận ra được các hình này trong các hình khác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Rectangles, Rhombuses, Parallelograms, Isosceles Trapezoids', title_vi='Hình chữ nhật. Hình thoi. Hình bình hành. Hình thang cân', topic=TOPIC,
       folder='plane-shapes', file='quadrilaterals', catalog_title_vi='Hình chữ nhật. Hình thoi. Hình bình hành. Hình thang cân',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Rectangles, rhombuses, parallelograms and isosceles trapezoids: sides, angles, diagonals; constructions.', level='Basic', minutes=90,
       description_vi='Bài 19 – Hình chữ nhật, hình thoi, hình bình hành, hình thang cân: cạnh, góc, đường chéo; vẽ hình.',
       tags_vi=['hình chữ nhật', 'hình thoi', 'hình bình hành', 'hình thang cân'], prerequisites=['g6-shapes-01'], tags=['rectangle', 'rhombus', 'parallelogram', 'trapezoid'], order=190)
