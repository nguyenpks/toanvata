# -*- coding: utf-8 -*-
"""Nội dung bài g6-shapes-01 = Toán 6 KNTT, Bài 18: Hình tam giác đều. Hình vuông. Hình lục giác đều – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 4 – Lesson 18. Q13: dùng góc, số đo góc như SGK; Q14: các bước vẽ kèm hình tĩnh."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import fig_g6 as F
import sp_g6c

LID = 'g6-shapes-01'
CH = 'Một số hình phẳng trong thực tiễn'
TOPIC = ('Plane Shapes in Real Life', CH)
ensure_vocab([
 ('g6-eq-tri', 'equilateral triangle', 'tam giác đều', CH, 'An equilateral triangle has three equal sides.', ''),
 ('g6-square', 'square', 'hình vuông', CH, 'A square has four equal sides and four right angles.', ''),
 ('g6-reg-hex', 'regular hexagon', 'lục giác đều', CH, 'A regular hexagon has six equal sides and six equal angles.', ''),
 ('g6-vertex', 'vertex (plural: vertices)', 'đỉnh', CH, 'A square has four vertices.', ''),
 ('g6-side', 'side', 'cạnh (của hình phẳng)', CH, 'All the sides of an equilateral triangle are equal.', ''),
 ('g6-angle', 'angle', 'góc', CH, 'Each angle of an equilateral triangle measures 60°.', ''),
 ('g6-right-angle', 'right angle', 'góc vuông', CH, 'Each angle of a square is a right angle.', ''),
 ('g6-main-diag', 'main diagonal', 'đường chéo chính', CH, 'AD, BE, CF are the main diagonals of hexagon ABCDEF.', ''),
 ('g6-construct', 'construct', 'vẽ, dựng (hình)', CH, 'Construct a square with a side length of 4 cm.', ''),
 ('g6-protractor', 'protractor', 'thước đo góc', CH, 'Measure the angles using a protractor.', ''),
 ('g6-set-square', 'set square', 'ê ke', CH, 'Use a set square to draw a right angle.', ''),
 ('g6-compass', 'compass (pair of compasses)', 'compa', CH, 'Use a compass to draw an arc.', ''),
])
load_vocab()

F_TRI = F.eq_triangle(cap=('Equilateral triangle \\(ABC\\): \\(AB=BC=CA\\), each angle is \\(60^{\\circ}\\).', 'Tam giác đều \\(ABC\\): \\(AB=BC=CA\\), mỗi góc bằng \\(60^{\\circ}\\).'))
F_SQ = F.square(cap=('Square \\(ABCD\\): four equal sides, four right angles; the diagonals \\(AC=BD\\) are perpendicular at \\(O\\).', 'Hình vuông \\(ABCD\\): bốn cạnh bằng nhau, bốn góc vuông; hai đường chéo \\(AC=BD\\) vuông góc với nhau tại \\(O\\).'))
F_HEX = F.hexagon(cap=('Regular hexagon \\(ABCDEF\\): six equal sides, six angles of \\(120^{\\circ}\\); the main diagonals \\(AD, BE, CF\\) are equal and divide it into six equilateral triangles.', 'Lục giác đều \\(ABCDEF\\): sáu cạnh bằng nhau, sáu góc bằng \\(120^{\\circ}\\); ba đường chéo chính \\(AD, BE, CF\\) bằng nhau và chia hình thành sáu tam giác đều.'))
F_CON = F.eq_construct(cap=('Constructing an equilateral triangle with side \\(AB\\): two arcs of radius \\(AB\\) with centers \\(A\\) and \\(B\\) meet at \\(C\\).', 'Vẽ tam giác đều cạnh \\(AB\\): hai cung tròn bán kính \\(AB\\), tâm \\(A\\) và tâm \\(B\\), cắt nhau tại \\(C\\).'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Shapes from primary school', 'Các hình đã học ở Tiểu học'))
goals = [
 (r'recognize equilateral triangles, squares and regular hexagons and describe their sides, angles and diagonals;', r'nhận biết [[tam giác đều]], [[hình vuông]], [[lục giác đều]]; mô tả [[cạnh|cạnh (của hình phẳng)]], [[góc]], [[đường chéo]];'),
 (r'construct an equilateral triangle and a square with a ruler, a compass, a protractor or a set square;', r'[[vẽ|vẽ, dựng (hình)]] tam giác đều, hình vuông bằng thước thẳng, [[compa]], [[thước đo góc]], [[ê ke]];'),
 (r'solve simple problems about perimeters and tilings with these shapes.', r'giải bài toán đơn giản về chu vi, ghép hình với các hình này.')]
vocab = [
 (r'<b>equilateral triangle</b>, <b>square</b>, <b>regular hexagon</b>.', r'[[Tam giác đều]], [[hình vuông]], [[lục giác đều]].'),
 (r'<b>vertex</b> (vertices), <b>side</b>, <b>angle</b>, <b>right angle</b>, <b>diagonal</b>, <b>main diagonal</b>.', r'[[Đỉnh]], [[cạnh|cạnh (của hình phẳng)]], [[góc]], [[góc vuông]], [[đường chéo]], [[đường chéo chính]].'),
 (r'<b>construct</b>, <b>ruler</b>, <b>compass</b>, <b>protractor</b>, <b>set square</b>.', r'[[Vẽ|vẽ, dựng (hình)]], thước thẳng, [[compa]], [[thước đo góc]], [[ê ke]].')]
phrases = [
 (r'<b>Each angle of an equilateral triangle measures \(60^{\circ}\).</b>', r'Mỗi góc của tam giác đều bằng \(60^{\circ}\).'),
 (r'<b>The diagonals of a square are equal in length.</b>', r'Hai đường chéo của hình vuông bằng nhau.'),
 (r'<b>\(\widehat{ABC}=60^{\circ}\): angle \(ABC\) is sixty degrees.</b>', r'\(\widehat{ABC}=60^{\circ}\): góc \(ABC\) bằng sáu mươi độ.')]
review = T(r'<b>Primary school.</b> Triangles, squares, perimeter; measuring lengths with a ruler.', r'<b>Tiểu học.</b> Hình tam giác, hình vuông, chu vi; đo độ dài bằng thước.')

theory = '<h3>18.1 %s</h3>' % TI('Equilateral triangles', 'Tam giác đều')
theory += BOX('blue', ('Equilateral triangle', 'Tam giác đều'),
  T(r'An <b>equilateral triangle</b> \(ABC\) has three equal sides \(AB=BC=CA\) and three equal angles, each \(60^{\circ}\).', r'<b>Tam giác đều</b> \(ABC\) có ba cạnh bằng nhau \(AB=BC=CA\) và ba góc bằng nhau, mỗi góc bằng \(60^{\circ}\).'), F_TRI)
theory += '<h3>18.2 %s</h3>' % TI('Squares', 'Hình vuông')
theory += BOX('mint', ('Square', 'Hình vuông'),
  T(r'A <b>square</b> \(ABCD\) has four equal sides, four right angles; its two diagonals are equal and perpendicular.', r'<b>Hình vuông</b> \(ABCD\) có bốn cạnh bằng nhau, bốn góc vuông; hai đường chéo bằng nhau và vuông góc với nhau.'), F_SQ)
theory += '<h3>18.3 %s</h3>' % TI('Regular hexagons', 'Lục giác đều')
theory += BOX('blue', ('Regular hexagon', 'Lục giác đều'),
  T(r'A <b>regular hexagon</b> \(ABCDEF\) has six equal sides and six equal angles, each \(120^{\circ}\). Its three <b>main diagonals</b> \(AD, BE, CF\) are equal and meet at the center \(O\), dividing it into six equilateral triangles.', r'<b>Lục giác đều</b> \(ABCDEF\) có sáu cạnh bằng nhau, sáu góc bằng nhau, mỗi góc bằng \(120^{\circ}\). Ba <b>đường chéo chính</b> \(AD, BE, CF\) bằng nhau, cắt nhau tại tâm \(O\) và chia lục giác thành sáu tam giác đều.'), F_HEX)
theory += '<h3>18.4 %s</h3>' % TI('Constructing', 'Vẽ hình')
theory += BOX('yellow', ('Construction steps', 'Các bước vẽ'),
  T(r'<b>Equilateral triangle with side 3 cm (ruler and compass):</b> 1) draw \(AB=3\) cm; 2) draw an arc with center \(A\), radius 3 cm; 3) draw an arc with center \(B\), radius 3 cm; the arcs meet at \(C\); 4) join \(CA\), \(CB\).', r'<b>Tam giác đều cạnh 3 cm (thước thẳng và compa):</b> 1) vẽ đoạn \(AB=3\) cm; 2) vẽ cung tròn tâm \(A\) bán kính 3 cm; 3) vẽ cung tròn tâm \(B\) bán kính 3 cm, hai cung cắt nhau tại \(C\); 4) nối \(CA\), \(CB\).'), F_CON,
  T(r'With a protractor: draw \(AB\), then rays \(Ax\), \(By\) with \(\widehat{BAx}=\widehat{ABy}=60^{\circ}\); they meet at \(C\).', r'Dùng thước đo góc: vẽ \(AB\), rồi vẽ hai tia \(Ax\), \(By\) sao cho \(\widehat{BAx}=\widehat{ABy}=60^{\circ}\); hai tia cắt nhau tại \(C\).'),
  T(r'<b>Square with side 4 cm (ruler and set square):</b> 1) draw \(AB=4\) cm; 2) draw a line through \(A\) perpendicular to \(AB\), mark \(AD=4\) cm; 3) draw a line through \(B\) perpendicular to \(AB\), mark \(BC=4\) cm (on the same side as \(D\)); 4) join \(DC\).', r'<b>Hình vuông cạnh 4 cm (thước thẳng và ê ke):</b> 1) vẽ đoạn \(AB=4\) cm; 2) vẽ đường thẳng qua \(A\) vuông góc với \(AB\), lấy \(AD=4\) cm; 3) vẽ đường thẳng qua \(B\) vuông góc với \(AB\), lấy \(BC=4\) cm (cùng phía với \(D\)); 4) nối \(DC\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Name the parts', 'Gọi tên các yếu tố'),
  T(r'For the regular hexagon \(ABCDEF\) in the figure: a) name its vertices and sides; b) name its main diagonals; c) what is the measure of \(\widehat{ABC}\)?', r'Với lục giác đều \(ABCDEF\) trong hình: a) kể tên các đỉnh, các cạnh; b) kể tên các đường chéo chính; c) góc \(\widehat{ABC}\) có số đo bao nhiêu?'),
  ('Look at the figure of section 18.3.', 'Quan sát hình ở mục 18.3.'),
  [T(r'a) Vertices \(A, B, C, D, E, F\); sides \(AB, BC, CD, DE, EF, FA\).', r'a) Các đỉnh \(A, B, C, D, E, F\); các cạnh \(AB, BC, CD, DE, EF, FA\).'),
   T(r'b) \(AD, BE, CF\). c) \(\widehat{ABC}=120^{\circ}\).', r'b) \(AD, BE, CF\). c) \(\widehat{ABC}=120^{\circ}\).')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Inside a hexagon', 'Bên trong lục giác đều'),
  T(r'A regular hexagon \(ABCDEF\) has side 3 cm. a) Find its perimeter. b) Draw the diagonals \(AC, CE, EA\) and \(BD, DF, FB\); compare their lengths. c) Name two equilateral triangles formed by them.', r'Lục giác đều \(ABCDEF\) có cạnh 3 cm. a) Tính chu vi. b) Vẽ các đường chéo \(AC, CE, EA\) và \(BD, DF, FB\); so sánh độ dài của chúng. c) Kể tên hai tam giác đều tạo bởi các đường chéo đó.'),
  ('Measure with a ruler.', 'Đo bằng thước.'),
  [T(r'a) \(6\cdot 3=18\) cm. b) By measuring: \(AC=BD=CE=DF=EA=FB\).', r'a) \(6\cdot 3=18\) cm. b) Đo được: \(AC=BD=CE=DF=EA=FB\).'),
   T(r'c) \(AC=CE=EA\): triangle \(ACE\) is equilateral; similarly triangle \(BDF\).', r'c) \(AC=CE=EA\) nên tam giác \(ACE\) đều; tương tự tam giác \(BDF\) đều.')],
  T(r'18 cm; triangles \(ACE\) and \(BDF\).', r'18 cm; tam giác \(ACE\) và \(BDF\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Square and its diagonals', 'Hình vuông và đường chéo'),
  T(r'Square \(ABCD\) has side 5 cm and diagonals meeting at \(O\). a) Find its perimeter. b) Name four right triangles whose vertices are among \(A, B, C, D\). c) What is \(\widehat{AOB}\)?', r'Hình vuông \(ABCD\) cạnh 5 cm, hai đường chéo cắt nhau tại \(O\). a) Tính chu vi. b) Kể tên bốn tam giác vuông có đỉnh là ba trong bốn điểm \(A, B, C, D\). c) Góc \(\widehat{AOB}\) bằng bao nhiêu?'),
  ('Each angle of a square is a right angle.', 'Mỗi góc của hình vuông là góc vuông.'),
  [T(r'a) \(4\cdot 5=20\) cm. b) \(ABC\) (right at \(B\)), \(BCD\), \(CDA\), \(DAB\).', r'a) \(4\cdot 5=20\) cm. b) \(ABC\) (vuông tại \(B\)), \(BCD\), \(CDA\), \(DAB\).'),
   T(r'c) The diagonals are perpendicular: \(\widehat{AOB}=90^{\circ}\).', r'c) Hai đường chéo vuông góc: \(\widehat{AOB}=90^{\circ}\).')],
  T(r'20 cm; \(90^{\circ}\).', r'20 cm; \(90^{\circ}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Constructing', 'Vẽ hình'),
  T(r'Construct an equilateral triangle \(ABC\) with side 5 cm using a ruler and a protractor. Then check with the protractor that \(\widehat{C}=60^{\circ}\).', r'Dùng thước thẳng và thước đo góc, vẽ tam giác đều \(ABC\) cạnh 5 cm. Sau đó dùng thước đo góc kiểm tra \(\widehat{C}=60^{\circ}\).'),
  ('Draw \\(AB\\) first.', 'Vẽ \\(AB\\) trước.'),
  [T(r'Step 1: draw \(AB=5\) cm. Step 2: at \(A\) draw ray \(Ax\) with \(\widehat{BAx}=60^{\circ}\). Step 3: at \(B\) draw ray \(By\) with \(\widehat{ABy}=60^{\circ}\); \(Ax\) and \(By\) meet at \(C\).', r'Bước 1: vẽ \(AB=5\) cm. Bước 2: tại \(A\) vẽ tia \(Ax\) sao cho \(\widehat{BAx}=60^{\circ}\). Bước 3: tại \(B\) vẽ tia \(By\) sao cho \(\widehat{ABy}=60^{\circ}\); hai tia cắt nhau tại \(C\).'),
   T(r'Measuring gives \(CA=CB=5\) cm and \(\widehat{C}=60^{\circ}\).', r'Đo được \(CA=CB=5\) cm và \(\widehat{C}=60^{\circ}\).')],
  T(r'Triangle \(ABC\) is equilateral.', r'Tam giác \(ABC\) là tam giác đều.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Shapes that tile the world', 'Ghép hình'),
  T(r'A floor pattern is made of regular hexagonal tiles, each made of six equilateral triangles with side 10 cm. a) What is the perimeter of one tile? b) Why do the hexagons fit together around a point without gaps? c) How many small equilateral triangles of side 10 cm make an equilateral triangle of side 30 cm?', r'Một mẫu lát nền gồm các viên gạch lục giác đều, mỗi viên ghép từ sáu tam giác đều cạnh 10 cm. a) Tính chu vi một viên gạch. b) Vì sao ba viên lục giác đều ghép kín được quanh một điểm? c) Cần bao nhiêu tam giác đều cạnh 10 cm để ghép thành một tam giác đều cạnh 30 cm?'),
  ('Angles around a point add up to \\(360^{\\circ}\\).', 'Các góc quanh một điểm có tổng \\(360^{\\circ}\\).'),
  [T(r'a) \(6\cdot 10=60\) cm. b) Three angles of \(120^{\circ}\) meet at a point: \(3\cdot 120^{\circ}=360^{\circ}\).', r'a) \(6\cdot 10=60\) cm. b) Ba góc \(120^{\circ}\) gặp nhau tại một điểm: \(3\cdot 120^{\circ}=360^{\circ}\).'),
   T(r'c) Rows of 1, 3, 5 small triangles: \(1+3+5=9=3^2\).', r'c) Các hàng có 1; 3; 5 tam giác nhỏ: \(1+3+5=9=3^2\).')],
  T(r'60 cm; \(3\cdot 120^{\circ}=360^{\circ}\); 9 triangles.', r'60 cm; \(3\cdot 120^{\circ}=360^{\circ}\); 9 tam giác.'))

_SETS = sp_g6c.BANK(sp_g6c.L18_GROUPS, start=1, seeds=(6181, 6182, 6183))
practice = LEVEL_PRACTICE(sp_g6c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Angle of a regular hexagon:</b> it is \(120^{\circ}\), not \(60^{\circ}\) (\(60^{\circ}\) is the angle at the center).', r'<b>Góc của lục giác đều:</b> bằng \(120^{\circ}\), không phải \(60^{\circ}\) (\(60^{\circ}\) là góc ở tâm).'),
 (r'<b>Main diagonal = side?</b> In a regular hexagon a main diagonal is twice the side.', r'<b>Đường chéo chính bằng cạnh?</b> Trong lục giác đều, đường chéo chính dài gấp đôi cạnh.'),
 (r'<b>Square: drawing \(AD\) without a right angle.</b> Use the set square at \(A\).', r'<b>Vẽ hình vuông mà không vẽ góc vuông:</b> dùng ê ke tại \(A\).')]
summary = [
 (r'Equilateral triangle: 3 equal sides, angles \(60^{\circ}\).', r'Tam giác đều: 3 cạnh bằng nhau, các góc bằng \(60^{\circ}\).'),
 (r'Square: 4 equal sides, 4 right angles, equal perpendicular diagonals.', r'Hình vuông: 4 cạnh bằng nhau, 4 góc vuông, hai đường chéo bằng nhau và vuông góc.'),
 (r'Regular hexagon: 6 equal sides, angles \(120^{\circ}\), 3 equal main diagonals, 6 equilateral triangles.', r'Lục giác đều: 6 cạnh bằng nhau, các góc bằng \(120^{\circ}\), 3 đường chéo chính bằng nhau, chia thành 6 tam giác đều.'),
 (r'Key English: equilateral triangle, square, regular hexagon, vertex, side, angle, diagonal, construct.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tam giác đều]], [[hình vuông]], [[lục giác đều]], [[đỉnh]], [[góc]], [[đường chéo]].')]
checks = [
 (r'I can describe equilateral triangles, squares and regular hexagons.', r'Em mô tả được tam giác đều, hình vuông, lục giác đều.'),
 (r'I can construct an equilateral triangle and a square.', r'Em vẽ được tam giác đều, hình vuông.'),
 (r'I can find perimeters of these shapes.', r'Em tính được chu vi của các hình này.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Equilateral Triangles, Squares, Regular Hexagons', title_vi='Hình tam giác đều. Hình vuông. Hình lục giác đều', topic=TOPIC,
       folder='plane-shapes', file='triangle-square-hexagon', catalog_title_vi='Hình tam giác đều. Hình vuông. Hình lục giác đều',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Equilateral triangles, squares and regular hexagons: sides, angles, diagonals; constructions; perimeters and tilings.', level='Basic', minutes=90,
       description_vi='Bài 18 – Tam giác đều, hình vuông, lục giác đều: cạnh, góc, đường chéo; vẽ hình; chu vi, ghép hình.',
       tags_vi=['tam giác đều', 'hình vuông', 'lục giác đều'], prerequisites=['g6-integers-05'], tags=['equilateral triangle', 'square', 'regular hexagon'], order=180)
