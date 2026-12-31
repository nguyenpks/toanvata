# -*- coding: utf-8 -*-
"""Nội dung bài g6-symmetry-02 = Toán 6 KNTT, Bài 22: Hình có tâm đối xứng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 5 – Lesson 22 (viết kiểu Mỹ: center of symmetry)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import fig_g6 as F
import sp_g6d

LID = 'g6-symmetry-02'
CH = 'Tính đối xứng của hình phẳng trong tự nhiên'
TOPIC = ('Symmetry of Plane Shapes in Nature', CH)
ensure_vocab([
 ('g6-center-sym', 'center of symmetry', 'tâm đối xứng', CH, 'Point O is the center of symmetry of the rectangle.', ''),
 ('g6-point-sym', 'point symmetry', 'đối xứng tâm', CH, 'The design has point symmetry.', ''),
 ('g6-half-turn', 'half-turn', 'phép quay nửa vòng', CH, 'A half-turn is a rotation of 180°.', ''),
 ('g6-rotate', 'rotate', 'quay', CH, 'Rotate the shape 180° about point O.', ''),
 ('g6-coincide', 'coincide', 'trùng khít', CH, 'After a half-turn, the shape coincides with itself.', ''),
])
load_vocab()

F_HT = F.halfturn(cap=('After a half-turn about its center, the letter N coincides with itself.', 'Quay nửa vòng quanh tâm, chữ N trùng khít với chính nó.'))
F_PARA = F.center_para(cap=('Parallelogram \\(ABCD\\): \\(O\\) is the center of symmetry; \\(M\\) and \\(M\'\\) are matching points (\\(O\\) is the midpoint of \\(MM\'\\)).', 'Hình bình hành \\(ABCD\\): \\(O\\) là tâm đối xứng; \\(M\\) và \\(M\'\\) là hai điểm tương ứng (\\(O\\) là trung điểm của \\(MM\'\\)).'))
F_FLOWER = F.sym_flower(center=True, cap=('A four-petal flower with center of symmetry \\(O\\).', 'Bông hoa bốn cánh có tâm đối xứng \\(O\\).'))
F_GRID = F.grid_half('point', cap=('Part of a logo on squared paper; complete it so that \\(O\\) is the center of symmetry.', 'Một phần của biểu tượng trên giấy kẻ ô vuông; hãy vẽ hoàn thiện để \\(O\\) là tâm đối xứng.'))
F_TAB = TBL([('Shape', 'Hình'), ('Lines of symmetry', 'Số trục đối xứng'), ('Center of symmetry', 'Tâm đối xứng')],
            [[('equilateral triangle', 'tam giác đều'), '3', ('no', 'không có')], [('square', 'hình vuông'), '4', ('yes', 'có')], [('rectangle', 'hình chữ nhật'), '2', ('yes', 'có')],
             [('rhombus', 'hình thoi'), '2', ('yes', 'có')], [('parallelogram', 'hình bình hành'), '0', ('yes', 'có')], [('isosceles trapezoid', 'hình thang cân'), '1', ('no', 'không có')],
             [('regular hexagon', 'lục giác đều'), '6', ('yes', 'có')], [('circle', 'đường tròn'), ('infinitely many', 'vô số'), ('yes (its center)', 'có (tâm đường tròn)')]],
            ('Symmetry of familiar shapes', 'Tính đối xứng của các hình quen thuộc'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Lines of symmetry (Lesson 21)', 'Hình có trục đối xứng (Bài 21)'))
goals = [
 (r'recognize shapes that have a center of symmetry and locate the center;', r'nhận biết hình có [[tâm đối xứng]], xác định tâm đối xứng;'),
 (r'use a half-turn to check point symmetry; complete a drawing with a given center of symmetry;', r'dùng [[phép quay nửa vòng]] để kiểm tra; vẽ hoàn thiện hình có tâm đối xứng cho trước;'),
 (r'compare line symmetry and point symmetry of familiar shapes and objects.', r'so sánh trục đối xứng và tâm đối xứng của các hình, đồ vật quen thuộc.')]
vocab = [
 (r'<b>center of symmetry</b>, <b>point symmetry</b>.', r'[[Tâm đối xứng]], [[đối xứng tâm]].'),
 (r'<b>half-turn</b> (a rotation of \(180^{\circ}\)), <b>rotate</b>, <b>coincide</b>.', r'[[Phép quay nửa vòng]] (quay \(180^{\circ}\)), [[quay]], [[trùng khít]].'),
 (r'<b>midpoint</b>, <b>opposite</b> points.', r'[[Trung điểm]], hai điểm đối diện.')]
phrases = [
 (r'<b>Rotate the shape \(180^{\circ}\) about point \(O\).</b>', r'Quay hình nửa vòng (\(180^{\circ}\)) quanh điểm \(O\).'),
 (r'<b>After a half-turn, the shape coincides with itself.</b>', r'Sau khi quay nửa vòng, hình trùng khít với chính nó.'),
 (r'<b>Point \(O\) is the center of symmetry of the parallelogram.</b>', r'Điểm \(O\) là tâm đối xứng của hình bình hành.')]
review = T(r'<b>Lesson 21.</b> A line of symmetry divides a shape into two halves that overlap exactly when folded.', r'<b>Bài 21.</b> Trục đối xứng chia hình thành hai nửa chồng khít lên nhau khi gấp.')

theory = '<h3>22.1 %s</h3>' % TI('Center of symmetry', 'Tâm đối xứng')
theory += BOX('blue', ('Definition', 'Khái niệm'),
  T(r'A shape has a <b>center of symmetry</b> \(O\) if, after a <b>half-turn</b> (a rotation of \(180^{\circ}\)) about \(O\), it coincides with itself. Then each point \(M\) of the shape has a matching point \(M\'\) of the shape such that \(O\) is the midpoint of \(MM\'\).', r'Một hình có <b>tâm đối xứng</b> \(O\) nếu khi quay hình nửa vòng (\(180^{\circ}\)) quanh \(O\) thì hình trùng khít với chính nó. Khi đó mỗi điểm \(M\) của hình có một điểm \(M\'\) của hình sao cho \(O\) là trung điểm của \(MM\'\).'), F_HT, F_PARA)
theory += '<h3>22.2 %s</h3>' % TI('Familiar shapes', 'Các hình quen thuộc')
theory += BOX('mint', ('Which shapes have a center of symmetry?', 'Hình nào có tâm đối xứng?'),
  T(r'Square, rectangle, rhombus, parallelogram: the intersection of the diagonals. Regular hexagon: the intersection of the main diagonals. Circle: its center. A line segment: its midpoint. Equilateral triangle and isosceles trapezoid: none.', r'Hình vuông, hình chữ nhật, hình thoi, hình bình hành: giao điểm hai đường chéo. Lục giác đều: giao điểm ba đường chéo chính. Đường tròn: tâm của nó. Đoạn thẳng: trung điểm. Tam giác đều, hình thang cân: không có tâm đối xứng.'), F_TAB, F_FLOWER)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Half-turn', 'Quay nửa vòng'),
  T(r'A rectangle is rotated \(180^{\circ}\) about the intersection \(O\) of its diagonals. Is \(O\) a center of symmetry? Which other point would be a center of symmetry of a circle, of a line segment?', r'Quay hình chữ nhật nửa vòng quanh giao điểm \(O\) của hai đường chéo. \(O\) có phải tâm đối xứng không? Tâm đối xứng của đường tròn, của đoạn thẳng là điểm nào?'),
  ('Does the shape coincide with itself?', 'Hình có trùng khít với chính nó không?'),
  [T(r'Yes: after the half-turn, \(A\) goes to \(C\), \(B\) to \(D\); the rectangle coincides with itself.', r'Có: sau khi quay nửa vòng, \(A\) đến vị trí \(C\), \(B\) đến vị trí \(D\); hình chữ nhật trùng khít với chính nó.'),
   T(r'Circle: its center. Segment: its midpoint.', r'Đường tròn: tâm của nó. Đoạn thẳng: trung điểm.')],
  T(r'\(O\) is the center of symmetry.', r'\(O\) là tâm đối xứng.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Which shapes?', 'Hình nào có tâm đối xứng?'),
  T(r'Which of these have a center of symmetry: a square, a parallelogram, an equilateral triangle, a circle, the letters N, A, S?', r'Hình nào sau đây có tâm đối xứng: hình vuông, hình bình hành, tam giác đều, đường tròn, các chữ N, A, S?'),
  ('Turn each one upside down.', 'Xoay ngược từng hình.'),
  [T(r'Yes: square, parallelogram (intersection of the diagonals), circle (its center), N, S.', r'Có: hình vuông, hình bình hành (giao điểm hai đường chéo), đường tròn (tâm), chữ N, chữ S.'),
   T(r'No: equilateral triangle (after a half-turn it points the other way), A.', r'Không: tam giác đều (sau khi quay nửa vòng thì “mũi” quay ngược lại), chữ A.')],
  T(r'Square, parallelogram, circle, N, S.', r'Hình vuông, hình bình hành, đường tròn, chữ N, chữ S.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Lines and centers', 'Trục và tâm'),
  T(r'Give an example of: a) a shape with a line of symmetry but no center of symmetry; b) a shape with a center of symmetry but no line of symmetry; c) a shape with both.', r'Cho ví dụ: a) hình có trục đối xứng nhưng không có tâm đối xứng; b) hình có tâm đối xứng nhưng không có trục đối xứng; c) hình có cả hai.'),
  ('Use the table in 22.2.', 'Dùng bảng ở mục 22.2.'),
  [T(r'a) Equilateral triangle, isosceles trapezoid, letter A.', r'a) Tam giác đều, hình thang cân, chữ A.'),
   T(r'b) Parallelogram, letters N, S, Z. c) Square, rectangle, regular hexagon, letters H, O, X.', r'b) Hình bình hành, chữ N, S, Z. c) Hình vuông, hình chữ nhật, lục giác đều, chữ H, O, X.')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Complete the logo', 'Vẽ hoàn thiện biểu tượng'),
  T(r'Complete the logo so that \(O\) is its center of symmetry. How can you check your drawing?', r'Vẽ hoàn thiện biểu tượng sao cho \(O\) là tâm đối xứng. Kiểm tra hình vẽ bằng cách nào?') + F_GRID,
  ('For each vertex \\(M\\), \\(O\\) is the midpoint of \\(MM\'\\).', 'Với mỗi đỉnh \\(M\\), \\(O\\) là trung điểm của \\(MM\'\\).'),
  [T(r'From each vertex, count the squares to \(O\) (left/right and up/down), then go the same number of squares past \(O\) in the opposite directions to get the matching vertex.', r'Từ mỗi đỉnh, đếm số ô đến \(O\) (sang trái/phải, lên/xuống), rồi đi tiếp đúng số ô đó theo hướng ngược lại qua \(O\) để được đỉnh tương ứng.'),
   T(r'Join the new vertices in order. Check: trace the logo, turn the tracing \(180^{\circ}\) about \(O\); it must coincide with the logo.', r'Nối các đỉnh mới theo thứ tự. Kiểm tra: can hình ra giấy can, quay nửa vòng quanh \(O\); hình phải trùng khít.')],
  T(r'The completed logo has center of symmetry \(O\).', r'Biểu tượng hoàn chỉnh có tâm đối xứng \(O\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A park with point symmetry', 'Công viên có tâm đối xứng'),
  T(r'A park is designed to have point symmetry about the fountain \(O\). A lamp is placed 3 m to the left of and 2 m above \(O\) on the plan. a) Where must the matching lamp be placed? b) An says: “Every shape with a line of symmetry also has a center of symmetry.” Is An right?', r'Một công viên được thiết kế có tâm đối xứng là đài phun nước \(O\). Trên sơ đồ, một cột đèn đặt ở vị trí 3 m về bên trái và 2 m về phía trên điểm \(O\). a) Cột đèn tương ứng phải đặt ở đâu? b) An nói: “Mọi hình có trục đối xứng đều có tâm đối xứng.” An đúng không?'),
  ('Matching points: opposite directions, same distances.', 'Hai điểm tương ứng: ngược hướng, cùng khoảng cách.'),
  [T(r'a) 3 m to the right of and 2 m below \(O\).', r'a) 3 m về bên phải và 2 m về phía dưới điểm \(O\).'),
   T(r'b) No: an equilateral triangle has 3 lines of symmetry but no center of symmetry.', r'b) Không: tam giác đều có 3 trục đối xứng nhưng không có tâm đối xứng.')],
  T(r'3 m right, 2 m below \(O\); An is wrong.', r'3 m bên phải, 2 m phía dưới \(O\); An sai.'))

_SETS = sp_g6d.BANK(sp_g6d.L22_GROUPS, start=1, seeds=(6221, 6222, 6223))
practice = LEVEL_PRACTICE(sp_g6d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Quarter-turn instead of half-turn:</b> point symmetry uses a rotation of \(180^{\circ}\), not \(90^{\circ}\).', r'<b>Quay một phần tư vòng thay vì nửa vòng:</b> tâm đối xứng ứng với phép quay \(180^{\circ}\), không phải \(90^{\circ}\).'),
 (r'<b>Line symmetry ≠ point symmetry:</b> the equilateral triangle has lines of symmetry but no center of symmetry.', r'<b>Có trục đối xứng chưa chắc có tâm đối xứng:</b> tam giác đều có trục đối xứng nhưng không có tâm đối xứng.'),
 (r'<b>Matching point on the same side:</b> \(M\'\) is on the other side of \(O\), with \(OM\'=OM\).', r'<b>Lấy điểm tương ứng cùng phía:</b> \(M\'\) nằm ở phía bên kia của \(O\) và \(OM\'=OM\).')]
summary = [
 (r'Center of symmetry \(O\): a half-turn about \(O\) maps the shape onto itself.', r'Tâm đối xứng \(O\): quay hình nửa vòng quanh \(O\) thì hình trùng khít với chính nó.'),
 (r'Parallelogram, rectangle, rhombus, square: intersection of diagonals; circle: center; segment: midpoint.', r'Hình bình hành, hình chữ nhật, hình thoi, hình vuông: giao điểm hai đường chéo; đường tròn: tâm; đoạn thẳng: trung điểm.'),
 (r'Equilateral triangle and isosceles trapezoid have no center of symmetry.', r'Tam giác đều, hình thang cân không có tâm đối xứng.'),
 (r'Key English: center of symmetry, point symmetry, half-turn, rotate, coincide.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tâm đối xứng]], [[đối xứng tâm]], [[phép quay nửa vòng]], [[quay]], [[trùng khít]].')]
checks = [
 (r'I can decide whether a shape has a center of symmetry.', r'Em nhận biết được hình có tâm đối xứng.'),
 (r'I can locate the center of symmetry.', r'Em xác định được tâm đối xứng.'),
 (r'I can complete a drawing with a given center of symmetry.', r'Em vẽ hoàn thiện được hình có tâm đối xứng cho trước.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Shapes with a Center of Symmetry', title_vi='Hình có tâm đối xứng', topic=TOPIC,
       folder='symmetry', file='point-symmetry', catalog_title_vi='Hình có tâm đối xứng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Center of symmetry; half-turns; familiar shapes and letters with point symmetry; completing drawings.', level='Basic', minutes=90,
       description_vi='Bài 22 – Tâm đối xứng; phép quay nửa vòng; các hình, chữ cái có tâm đối xứng; vẽ hoàn thiện hình.',
       tags_vi=['tâm đối xứng'], prerequisites=['g6-symmetry-01'], tags=['center of symmetry'], order=220)
