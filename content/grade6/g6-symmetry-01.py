# -*- coding: utf-8 -*-
"""Nội dung bài g6-symmetry-01 = Toán 6 KNTT, Bài 21: Hình có trục đối xứng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 5 – Lesson 21 (viết kiểu Mỹ: center)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import fig_g6 as F
import sp_g6d

LID = 'g6-symmetry-01'
CH = 'Tính đối xứng của hình phẳng trong tự nhiên'
TOPIC = ('Symmetry of Plane Shapes in Nature', CH)
ensure_vocab([
 ('g6-symmetry', 'symmetry', 'tính đối xứng', CH, 'The butterfly shows symmetry.', ''),
 ('g6-line-sym', 'line of symmetry (axis of symmetry)', 'trục đối xứng', CH, 'The dashed line is a line of symmetry.', ''),
 ('g6-symmetrical', 'symmetrical', 'đối xứng', CH, 'The heart shape is symmetrical.', ''),
 ('g6-fold', 'fold', 'gấp', CH, 'Fold the paper along the line of symmetry.', ''),
 ('g6-overlap', 'overlap exactly', 'chồng khít', CH, 'The two halves overlap exactly.', ''),
 ('g6-half', 'half (plural: halves)', 'một nửa', CH, 'Each half matches the other half.', ''),
])
load_vocab()

F_LINES = F.sym_lines(cap=('Lines of symmetry (dashed): equilateral triangle 3, rectangle 2, square 4, regular hexagon 6.', 'Các trục đối xứng (nét đứt): tam giác đều 3, hình chữ nhật 2, hình vuông 4, lục giác đều 6.'))
F_LET = F.sym_letters(cap=('A: vertical line; B: horizontal line; H: two lines; N and S: no line of symmetry.', 'Chữ A: trục thẳng đứng; chữ B: trục nằm ngang; chữ H: hai trục; chữ N, S: không có trục đối xứng.'))
F_FLOWER = F.sym_flower(cap=('A flower with five equal petals: one of its five lines of symmetry.', 'Bông hoa năm cánh đều: một trong năm trục đối xứng.'))
F_GRID = F.grid_half('line', cap=('Half of a badge on squared paper; \\(d\\) is the line of symmetry.', 'Một nửa chiếc huy hiệu trên giấy kẻ ô vuông; \\(d\\) là trục đối xứng.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Plane shapes (Chapter 4)', 'Các hình phẳng (Chương 4)'))
goals = [
 (r'recognize shapes that have a line of symmetry and find all their lines of symmetry;', r'nhận biết hình có [[trục đối xứng]], tìm tất cả các trục đối xứng của một hình;'),
 (r'check a line of symmetry by folding; complete a symmetrical drawing;', r'kiểm tra trục đối xứng bằng cách [[gấp]] hình; vẽ hoàn thiện một hình [[đối xứng]];'),
 (r'recognize symmetry in nature, art and design.', r'nhận ra [[tính đối xứng]] trong tự nhiên, nghệ thuật, kiến trúc.')]
vocab = [
 (r'<b>symmetry</b>, <b>symmetrical</b>, <b>line of symmetry</b>.', r'[[Tính đối xứng]], [[đối xứng]], [[trục đối xứng]].'),
 (r'<b>fold</b>, <b>overlap exactly</b>, <b>half</b> (halves).', r'[[Gấp]], [[chồng khít]], [[một nửa]].'),
 (r'<b>vertical</b> line, <b>horizontal</b> line.', r'Đường thẳng đứng, đường nằm ngang.')]
phrases = [
 (r'<b>How many lines of symmetry does the shape have?</b>', r'Hình này có bao nhiêu trục đối xứng?'),
 (r'<b>If we fold the shape along this line, the two halves overlap exactly.</b>', r'Nếu gấp hình theo đường thẳng này thì hai nửa chồng khít lên nhau.'),
 (r'<b>Draw all the lines of symmetry.</b>', r'Vẽ tất cả các trục đối xứng.')]
review = T(r'<b>Chapter 4.</b> Equilateral triangle, square, regular hexagon, rectangle, rhombus, parallelogram, isosceles trapezoid.', r'<b>Chương 4.</b> Tam giác đều, hình vuông, lục giác đều, hình chữ nhật, hình thoi, hình bình hành, hình thang cân.')

theory = '<h3>21.1 %s</h3>' % TI('Lines of symmetry', 'Trục đối xứng')
theory += BOX('blue', ('Definition', 'Khái niệm'),
  T(r'A shape has a <b>line of symmetry</b> \(d\) if, when we fold it along \(d\), the two halves overlap exactly. Each point of one half has a matching point on the other half, on the opposite side of \(d\) and at the same distance from \(d\).', r'Một hình có <b>trục đối xứng</b> \(d\) nếu khi gấp hình theo đường thẳng \(d\) thì hai nửa của hình chồng khít lên nhau. Mỗi điểm của nửa này có một điểm tương ứng ở nửa kia, nằm về phía bên kia của \(d\) và cách \(d\) một khoảng như nhau.'),
  T(r'A shape may have no line of symmetry, one, several or infinitely many (a circle: every line through the center).', r'Một hình có thể không có trục đối xứng, có một, nhiều hoặc vô số trục đối xứng (đường tròn: mọi đường thẳng đi qua tâm).'), F_LINES)
theory += '<h3>21.2 %s</h3>' % TI('Symmetry around us', 'Đối xứng quanh ta')
theory += BOX('mint', ('Letters, flowers, designs', 'Chữ cái, bông hoa, thiết kế'), F_LET,
  T(r'Many leaves, flowers, butterflies, buildings and logos are symmetrical. Isosceles triangle and isosceles trapezoid: 1 line; rhombus: 2 lines (its diagonals); parallelogram (not rectangle, not rhombus): none.', r'Nhiều chiếc lá, bông hoa, con bướm, công trình kiến trúc, biểu tượng có trục đối xứng. Tam giác cân, hình thang cân: 1 trục; hình thoi: 2 trục (hai đường chéo); hình bình hành (không phải hình chữ nhật, hình thoi): không có trục đối xứng.'), F_FLOWER)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Count the lines', 'Đếm số trục'),
  T(r'How many lines of symmetry does each shape have: a square, a rectangle (not a square), an equilateral triangle, a regular hexagon?', r'Mỗi hình sau có bao nhiêu trục đối xứng: hình vuông, hình chữ nhật (không phải hình vuông), tam giác đều, lục giác đều?'),
  ('Look at the figure in 21.1.', 'Quan sát hình ở mục 21.1.'),
  [T(r'Square: 4 (two through midpoints of opposite sides, two diagonals). Rectangle: 2.', r'Hình vuông: 4 (hai đường nối trung điểm các cạnh đối, hai đường chéo). Hình chữ nhật: 2.'),
   T(r'Equilateral triangle: 3. Regular hexagon: 6.', r'Tam giác đều: 3. Lục giác đều: 6.')],
  T(r'4; 2; 3; 6. The regular hexagon has the most.', r'4; 2; 3; 6. Lục giác đều có nhiều trục đối xứng nhất.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Letters', 'Chữ cái'),
  T(r'Which letters of the word TOAN HOC (capital letters) have a vertical line of symmetry? Which have a horizontal one?', r'Những chữ cái nào trong cụm từ TOAN HOC (chữ in hoa) có trục đối xứng thẳng đứng? Những chữ nào có trục đối xứng nằm ngang?'),
  ('Imagine a mirror along the line.', 'Tưởng tượng đặt gương dọc theo đường thẳng.'),
  [T(r'Vertical: T, O, A, H. Horizontal: O, H, C.', r'Trục thẳng đứng: T, O, A, H. Trục nằm ngang: O, H, C.'),
   T(r'N has no line of symmetry.', r'Chữ N không có trục đối xứng.')],
  T(r'O and H have both kinds.', r'Chữ O và H có cả hai loại trục.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Folding paper', 'Gấp giấy'),
  T(r'Fold a sheet of paper in half and cut out half of a heart along the fold, then unfold it. a) Which line is the line of symmetry of the heart? b) How can you check it?', r'Gấp đôi tờ giấy, cắt nửa hình trái tim sát nếp gấp rồi mở ra. a) Đường nào là trục đối xứng của hình trái tim? b) Kiểm tra bằng cách nào?'),
  ('The two halves are cut at the same time.', 'Hai nửa được cắt cùng một lúc.'),
  [T(r'a) The fold.', r'a) Nếp gấp.'), T(r'b) Fold the heart again along the fold: the two halves overlap exactly.', r'b) Gấp lại theo nếp gấp: hai nửa chồng khít lên nhau.')],
  T(r'The fold is the line of symmetry.', r'Nếp gấp là trục đối xứng.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Complete the badge', 'Vẽ hoàn thiện huy hiệu'),
  T(r'The figure shows half of a class badge on squared paper; \(d\) is the line of symmetry. Describe how to draw the other half.', r'Hình vẽ cho một nửa huy hiệu của lớp trên giấy kẻ ô vuông; \(d\) là trục đối xứng. Hãy nêu cách vẽ nửa còn lại.') + F_GRID,
  ('Count the squares from each vertex to \\(d\\).', 'Đếm số ô từ mỗi đỉnh đến \\(d\\).'),
  [T(r'For each vertex, count the squares to \(d\) and mark a point the same number of squares on the other side of \(d\), on the same horizontal grid line.', r'Với mỗi đỉnh, đếm số ô đến \(d\) rồi lấy điểm cách \(d\) đúng số ô đó ở phía bên kia, trên cùng một dòng kẻ ngang.'),
   T(r'Join the new points in the same order. Check by folding along \(d\).', r'Nối các điểm mới theo đúng thứ tự. Kiểm tra bằng cách gấp theo \(d\).')],
  T(r'The completed badge is symmetrical about \(d\).', r'Huy hiệu hoàn chỉnh đối xứng qua \(d\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Who is right?', 'Ai đúng?'),
  T(r'Minh: “Every rectangle has 4 lines of symmetry.” Chi: “A square has more lines of symmetry than a rectangle that is not a square.” Huy: “A circle has infinitely many lines of symmetry.” Who is correct? Correct any false statement.', r'Minh: “Mọi hình chữ nhật đều có 4 trục đối xứng.” Chi: “Hình vuông có nhiều trục đối xứng hơn hình chữ nhật không phải hình vuông.” Huy: “Đường tròn có vô số trục đối xứng.” Bạn nào đúng? Sửa lại câu sai.'),
  ('Think of the diagonals of a rectangle.', 'Xét hai đường chéo của hình chữ nhật.'),
  [T(r'Minh is wrong: a rectangle that is not a square has only 2 lines of symmetry (its diagonals are not lines of symmetry).', r'Minh sai: hình chữ nhật không phải hình vuông chỉ có 2 trục đối xứng (hai đường chéo không phải trục đối xứng).'),
   T(r'Chi is right (4 > 2). Huy is right: every line through the center works.', r'Chi đúng (4 > 2). Huy đúng: mọi đường thẳng qua tâm đều là trục đối xứng.')],
  T(r'Chi and Huy are correct.', r'Chi và Huy đúng.'))

_SETS = sp_g6d.BANK(sp_g6d.L21_GROUPS, start=1, seeds=(6211, 6212, 6213))
practice = LEVEL_PRACTICE(sp_g6d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Diagonals of a rectangle are not lines of symmetry</b> (unless it is a square): folding along a diagonal does not make the halves overlap.', r'<b>Đường chéo hình chữ nhật không phải trục đối xứng</b> (trừ hình vuông): gấp theo đường chéo, hai nửa không chồng khít.'),
 (r'<b>A parallelogram has no line of symmetry</b> (unless it is a rectangle or a rhombus).', r'<b>Hình bình hành không có trục đối xứng</b> (trừ khi là hình chữ nhật hoặc hình thoi).'),
 (r'<b>Matching point at the wrong distance:</b> it must be on the other side, at the same distance from the line.', r'<b>Lấy điểm tương ứng sai khoảng cách:</b> điểm đó phải ở phía bên kia và cách trục như nhau.')]
summary = [
 (r'Line of symmetry: folding along it makes the two halves overlap exactly.', r'Trục đối xứng: gấp hình theo trục thì hai nửa chồng khít lên nhau.'),
 (r'Equilateral triangle 3, square 4, rectangle 2, rhombus 2, regular hexagon 6, isosceles trapezoid 1, circle infinitely many.', r'Tam giác đều 3, hình vuông 4, hình chữ nhật 2, hình thoi 2, lục giác đều 6, hình thang cân 1, đường tròn vô số.'),
 (r'Symmetry appears in nature, art and design.', r'Tính đối xứng có trong tự nhiên, nghệ thuật, thiết kế.'),
 (r'Key English: symmetry, line of symmetry, symmetrical, fold, overlap exactly.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tính đối xứng]], [[trục đối xứng]], [[đối xứng]], [[gấp]], [[chồng khít]].')]
checks = [
 (r'I can find the lines of symmetry of a shape.', r'Em tìm được các trục đối xứng của một hình.'),
 (r'I can check a line of symmetry by folding.', r'Em kiểm tra được trục đối xứng bằng cách gấp hình.'),
 (r'I can complete a symmetrical drawing.', r'Em vẽ hoàn thiện được một hình đối xứng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Shapes with Lines of Symmetry', title_vi='Hình có trục đối xứng', topic=TOPIC,
       folder='symmetry', file='line-symmetry', catalog_title_vi='Hình có trục đối xứng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Lines of symmetry of plane shapes, letters and designs; checking by folding; completing symmetrical drawings.', level='Basic', minutes=90,
       description_vi='Bài 21 – Trục đối xứng của các hình phẳng, chữ cái, hình trong tự nhiên; kiểm tra bằng gấp giấy; vẽ hoàn thiện hình đối xứng.',
       tags_vi=['trục đối xứng'], prerequisites=['g6-shapes-03'], tags=['line of symmetry'], order=210)
