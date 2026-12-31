# -*- coding: utf-8 -*-
"""Nội dung bài g6-shapes-03 = Toán 6 KNTT, Bài 20: Chu vi và diện tích của một số tứ giác đã học – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 4 – Lesson 20. Q14: S = a·h; S = ½·d₁·d₂; S = ½·(a + b)·h."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import fig_g6 as F
import sp_g6c

LID = 'g6-shapes-03'
CH = 'Một số hình phẳng trong thực tiễn'
TOPIC = ('Plane Shapes in Real Life', CH)
ensure_vocab([
 ('g6-area', 'area', 'diện tích', CH, 'The area of the parallelogram is 24 cm².', ''),
 ('g6-length', 'length', 'chiều dài', CH, 'The rectangle has a length of 8 cm.', ''),
 ('g6-width', 'width', 'chiều rộng', CH, 'The rectangle has a width of 5 cm.', ''),
 ('g6-corr-height', 'corresponding height', 'chiều cao tương ứng', CH, 'The corresponding height to the base is 4 cm.', ''),
 ('g6-square-unit', 'square unit', 'đơn vị vuông', CH, 'Area is measured in square units.', ''),
 ('g6-compound', 'compound shape', 'hình ghép', CH, 'Find the perimeter of the compound shape.', ''),
 ('g6-rearrange', 'rearrange', 'sắp xếp lại, ghép lại', CH, 'Rearrange the pieces to form a rectangle.', ''),
])
load_vocab()
assert 8 * 6 * 10000 // (40 * 40) == 300 and 6 * 4 == 24 and 6 * 8 // 2 == 24 and (10 + 6) * 4 // 2 == 32

F_PH = F.quad('para', diags=False, height_seg=True, cap=('Parallelogram: \\(S=a\\cdot h\\) with \\(a=AB\\), \\(h=DH\\). Cutting off triangle \\(ADH\\) and moving it to the right gives a rectangle.', 'Hình bình hành: \\(S=a\\cdot h\\) với \\(a=AB\\), \\(h=DH\\). Cắt tam giác \\(ADH\\) ghép sang bên phải được một hình chữ nhật.'), height=210)
F_RH = F.quad('rhom', cap=('Rhombus: \\(S=\\dfrac{1}{2}d_1d_2\\) with \\(d_1=AC\\), \\(d_2=BD\\).', 'Hình thoi: \\(S=\\dfrac{1}{2}d_1d_2\\) với \\(d_1=AC\\), \\(d_2=BD\\).'), height=200)
F_TR = F.quad('trap', diags=False, height_seg=True, cap=('Isosceles trapezoid: \\(S=\\dfrac{1}{2}(a+b)h\\) with bases \\(a=AB\\), \\(b=CD\\), height \\(h=DH\\).', 'Hình thang cân: \\(S=\\dfrac{1}{2}(a+b)h\\) với hai đáy \\(a=AB\\), \\(b=CD\\), chiều cao \\(h=DH\\).'), height=210)
F_TAB = TBL([('Shape', 'Hình'), ('Perimeter', 'Chu vi'), ('Area', 'Diện tích')],
            [[('square, side \\(a\\)', 'hình vuông cạnh \\(a\\)'), '\\(P=4a\\)', '\\(S=a^2\\)'],
             [('rectangle \\(a\\times b\\)', 'hình chữ nhật \\(a\\times b\\)'), '\\(P=2(a+b)\\)', '\\(S=ab\\)'],
             [('parallelogram', 'hình bình hành'), ('\\(P=2(a+b)\\) (adjacent sides \\(a, b\\))', '\\(P=2(a+b)\\) (hai cạnh kề \\(a, b\\))'), '\\(S=a\\cdot h\\)'],
             [('rhombus, side \\(a\\)', 'hình thoi cạnh \\(a\\)'), '\\(P=4a\\)', '\\(S=\\dfrac{1}{2}d_1d_2\\)'],
             [('isosceles trapezoid', 'hình thang cân'), ('sum of the four sides', 'tổng độ dài bốn cạnh'), '\\(S=\\dfrac{1}{2}(a+b)h\\)']],
            ('Formulas', 'Công thức'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Quadrilaterals (Lesson 19)', 'Các tứ giác (Bài 19)'))
goals = [
 (r'calculate the perimeter and the area of squares, rectangles, parallelograms, rhombuses and isosceles trapezoids;', r'tính [[chu vi]] và [[diện tích]] hình vuông, hình chữ nhật, hình bình hành, hình thoi, hình thang cân;'),
 (r'find a missing length from the area or the perimeter;', r'tìm một độ dài chưa biết khi biết diện tích hoặc chu vi;'),
 (r'solve real problems: tiling, fencing, gardens, compound shapes.', r'giải bài toán thực tế: lát nền, làm hàng rào, mảnh vườn, [[hình ghép]].')]
vocab = [
 (r'<b>perimeter</b>, <b>area</b>, <b>square unit</b> (\(\text{cm}^2, \text{m}^2\)).', r'[[Chu vi]], [[diện tích]], [[đơn vị vuông]] (\(\text{cm}^2, \text{m}^2\)).'),
 (r'<b>length</b>, <b>width</b>, <b>height</b>, <b>corresponding height</b>.', r'[[Chiều dài]], [[chiều rộng]], [[chiều cao]], [[chiều cao tương ứng]].'),
 (r'<b>compound shape</b>, <b>rearrange</b>, <b>graph paper</b>.', r'[[Hình ghép]], [[sắp xếp lại|sắp xếp lại, ghép lại]], giấy kẻ ô vuông.')]
phrases = [
 (r'<b>To find the area of a parallelogram, multiply the length of one side by the corresponding height.</b>', r'Muốn tính diện tích hình bình hành, ta nhân độ dài một cạnh với chiều cao tương ứng.'),
 (r'<b>The area of a rhombus is half the product of the lengths of its diagonals.</b>', r'Diện tích hình thoi bằng một nửa tích độ dài hai đường chéo.'),
 (r'<b>\(S=\dfrac{1}{2}(a+b)h\): “S equals one half times the quantity a plus b, times h”.</b>', r'\(S=\dfrac{1}{2}(a+b)h\): “S bằng một phần hai nhân tổng a cộng b, nhân h”.')]
review = T(r'<b>Primary school.</b> Area of a square \(a^2\), a rectangle \(ab\); perimeter of a rectangle \(2(a+b)\).', r'<b>Tiểu học.</b> Diện tích hình vuông \(a^2\), hình chữ nhật \(ab\); chu vi hình chữ nhật \(2(a+b)\).')

theory = '<h3>20.1 %s</h3>' % TI('Perimeter and area', 'Chu vi và diện tích')
theory += BOX('blue', ('Formulas', 'Công thức'), F_TAB,
  T(r'Perimeter is a length (cm, m); area is measured in square units (\(\text{cm}^2\), \(\text{m}^2\)). Before calculating, make sure all lengths use the same unit.', r'Chu vi là độ dài (cm, m); diện tích đo bằng đơn vị vuông (\(\text{cm}^2\), \(\text{m}^2\)). Trước khi tính, đưa các độ dài về cùng một đơn vị.'))
theory += '<h3>20.2 %s</h3>' % TI('Where the formulas come from', 'Vì sao có các công thức này')
theory += BOX('mint', ('Cut and rearrange', 'Cắt và ghép hình'), F_PH,
  T(r'Cutting a rhombus along its diagonals and rearranging gives a rectangle \(d_1\times\dfrac{d_2}{2}\).', r'Cắt hình thoi theo đường chéo rồi ghép lại được hình chữ nhật kích thước \(d_1\times\dfrac{d_2}{2}\).'), F_RH,
  T(r'Two copies of a trapezoid, one turned upside down, make a parallelogram with side \(a+b\) and height \(h\).', r'Ghép hai hình thang bằng nhau (một hình xoay ngược) được hình bình hành có cạnh \(a+b\), chiều cao \(h\).'), F_TR)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Using formulas', 'Áp dụng công thức'),
  T(r'Find the area of: a) a parallelogram with side 6 cm and corresponding height 4 cm; b) a rhombus with diagonals 6 cm and 8 cm; c) an isosceles trapezoid with bases 10 cm, 6 cm and height 4 cm.', r'Tính diện tích: a) hình bình hành có một cạnh 6 cm, chiều cao tương ứng 4 cm; b) hình thoi có hai đường chéo 6 cm và 8 cm; c) hình thang cân có hai đáy 10 cm, 6 cm và chiều cao 4 cm.'),
  ('Substitute into the formulas.', 'Thay số vào công thức.'),
  [T(r'a) \(S=6\cdot 4=24\ \text{cm}^2\). b) \(S=\dfrac{1}{2}\cdot 6\cdot 8=24\ \text{cm}^2\).', r'a) \(S=6\cdot 4=24\ \text{cm}^2\). b) \(S=\dfrac{1}{2}\cdot 6\cdot 8=24\ \text{cm}^2\).'),
   T(r'c) \(S=\dfrac{1}{2}\cdot(10+6)\cdot 4=32\ \text{cm}^2\).', r'c) \(S=\dfrac{1}{2}\cdot(10+6)\cdot 4=32\ \text{cm}^2\).')],
  T(r'\(24\ \text{cm}^2\); \(24\ \text{cm}^2\); \(32\ \text{cm}^2\).', r'\(24\ \text{cm}^2\); \(24\ \text{cm}^2\); \(32\ \text{cm}^2\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Perimeters', 'Chu vi'),
  T(r'Find the perimeter of: a) a rectangle 8 cm long and 5 cm wide; b) a rhombus with side 7 cm; c) an isosceles trapezoid with bases 12 cm, 6 cm and legs 5 cm.', r'Tính chu vi: a) hình chữ nhật dài 8 cm, rộng 5 cm; b) hình thoi cạnh 7 cm; c) hình thang cân có hai đáy 12 cm, 6 cm và cạnh bên 5 cm.'),
  ('Perimeter = sum of the sides.', 'Chu vi bằng tổng độ dài các cạnh.'),
  [T(r'a) \(2\cdot(8+5)=26\) cm. b) \(4\cdot 7=28\) cm.', r'a) \(2\cdot(8+5)=26\) cm. b) \(4\cdot 7=28\) cm.'),
   T(r'c) \(12+6+5+5=28\) cm.', r'c) \(12+6+5+5=28\) cm.')],
  T(r'26 cm; 28 cm; 28 cm.', r'26 cm; 28 cm; 28 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Missing lengths', 'Tìm độ dài chưa biết'),
  T(r'a) A rectangle has area \(96\ \text{cm}^2\) and length 12 cm. Find its width and perimeter. b) A parallelogram has area \(45\ \text{cm}^2\) and a side of 9 cm. Find the corresponding height.', r'a) Hình chữ nhật có diện tích \(96\ \text{cm}^2\), chiều dài 12 cm. Tính chiều rộng và chu vi. b) Hình bình hành có diện tích \(45\ \text{cm}^2\), một cạnh 9 cm. Tính chiều cao tương ứng.'),
  ('Divide the area by the known length.', 'Lấy diện tích chia cho độ dài đã biết.'),
  [T(r'a) Width \(96\div 12=8\) cm; perimeter \(2\cdot(12+8)=40\) cm.', r'a) Chiều rộng \(96:12=8\) cm; chu vi \(2\cdot(12+8)=40\) cm.'),
   T(r'b) \(h=45\div 9=5\) cm.', r'b) \(h=45:9=5\) cm.')],
  T(r'8 cm, 40 cm; 5 cm.', r'8 cm, 40 cm; 5 cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Tiling a floor', 'Lát nền'),
  T(r'A rectangular room is 8 m long and 6 m wide. The floor is covered with square tiles of side 40 cm. How many tiles are needed?', r'Một căn phòng hình chữ nhật dài 8 m, rộng 6 m. Người ta lát nền bằng gạch hình vuông cạnh 40 cm. Cần bao nhiêu viên gạch?'),
  ('Use the same unit: 8 m = 800 cm, 6 m = 600 cm.', 'Đổi về cùng đơn vị: 8 m = 800 cm, 6 m = 600 cm.'),
  [T(r'Along the length: \(800\div 40=20\) tiles; along the width: \(600\div 40=15\) tiles.', r'Theo chiều dài: \(800:40=20\) viên; theo chiều rộng: \(600:40=15\) viên.'),
   T(r'Number of tiles: \(20\cdot 15=300\). (Or: floor \(480\,000\ \text{cm}^2\), tile \(1600\ \text{cm}^2\), \(480\,000\div 1600=300\).)', r'Số viên gạch: \(20\cdot 15=300\). (Hoặc: nền \(480\,000\ \text{cm}^2\), mỗi viên \(1600\ \text{cm}^2\), \(480\,000:1600=300\).)')],
  T(r'300 tiles.', r'300 viên.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A school garden', 'Vườn trường'),
  T(r'A rectangular school garden is 25 m long and 16 m wide. Two paths 2 m wide cross it, one along the length and one along the width. a) Find the planting area. b) Fencing costs \(50\,000\) VND per meter. How much does fencing the garden cost?', r'Vườn trường hình chữ nhật dài 25 m, rộng 16 m. Có hai lối đi rộng 2 m cắt nhau, một lối dọc theo chiều dài, một lối dọc theo chiều rộng. a) Tính diện tích trồng cây. b) Làm hàng rào giá \(50\,000\) đồng mỗi mét. Rào quanh vườn hết bao nhiêu tiền?'),
  ('Move the paths to the edges of the garden.', 'Dời các lối đi ra sát mép vườn.'),
  [T(r'a) The planting area forms a rectangle \((25-2)\times(16-2)\): \(23\cdot 14=322\ \text{m}^2\).', r'a) Phần trồng cây ghép lại thành hình chữ nhật \((25-2)\times(16-2)\): \(23\cdot 14=322\ \text{m}^2\).'),
   T(r'b) Perimeter \(2\cdot(25+16)=82\) m; cost \(82\cdot 50\,000=4\,100\,000\) VND.', r'b) Chu vi \(2\cdot(25+16)=82\) m; số tiền \(82\cdot 50\,000=4\,100\,000\) đồng.')],
  T(r'\(322\ \text{m}^2\); \(4\,100\,000\) VND.', r'\(322\ \text{m}^2\); \(4\,100\,000\) đồng.'))
assert 23 * 14 == 322 and 82 * 50000 == 4100000

_SETS = sp_g6c.BANK(sp_g6c.L20_GROUPS, start=1, seeds=(6201, 6202, 6203))
practice = LEVEL_PRACTICE(sp_g6c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Using a side instead of the height:</b> for a parallelogram, \(S=a\cdot h\), not \(a\cdot b\).', r'<b>Dùng cạnh bên thay cho chiều cao:</b> hình bình hành có \(S=a\cdot h\), không phải \(a\cdot b\).'),
 (r'<b>Forgetting \(\dfrac{1}{2}\):</b> rhombus \(S=\dfrac{1}{2}d_1d_2\); trapezoid \(S=\dfrac{1}{2}(a+b)h\).', r'<b>Quên \(\dfrac{1}{2}\):</b> hình thoi \(S=\dfrac{1}{2}d_1d_2\); hình thang \(S=\dfrac{1}{2}(a+b)h\).'),
 (r'<b>Mixing units:</b> 8 m and 40 cm must be changed to the same unit first.', r'<b>Không đổi đơn vị:</b> 8 m và 40 cm phải đổi về cùng một đơn vị trước khi tính.')]
summary = [
 (r'Square \(S=a^2\); rectangle \(S=ab\); parallelogram \(S=a\cdot h\).', r'Hình vuông \(S=a^2\); hình chữ nhật \(S=ab\); hình bình hành \(S=a\cdot h\).'),
 (r'Rhombus \(S=\dfrac{1}{2}d_1d_2\); isosceles trapezoid \(S=\dfrac{1}{2}(a+b)h\).', r'Hình thoi \(S=\dfrac{1}{2}d_1d_2\); hình thang cân \(S=\dfrac{1}{2}(a+b)h\).'),
 (r'Perimeter = sum of the sides; areas in square units; compound shapes: add or subtract areas.', r'Chu vi = tổng độ dài các cạnh; diện tích dùng đơn vị vuông; hình ghép: cộng hoặc trừ diện tích.'),
 (r'Key English: perimeter, area, length, width, corresponding height, square unit, compound shape.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[chu vi]], [[diện tích]], [[chiều dài]], [[chiều rộng]], [[chiều cao tương ứng]], [[đơn vị vuông]], [[hình ghép]].')]
checks = [
 (r'I can use the perimeter and area formulas.', r'Em sử dụng được công thức chu vi, diện tích.'),
 (r'I can find a missing length.', r'Em tìm được độ dài chưa biết.'),
 (r'I can solve tiling and garden problems.', r'Em giải được bài toán lát nền, mảnh vườn.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Perimeter and Area of Quadrilaterals', title_vi='Chu vi và diện tích của một số tứ giác đã học', topic=TOPIC,
       folder='plane-shapes', file='perimeter-area', catalog_title_vi='Chu vi và diện tích của một số tứ giác đã học',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Perimeter and area of squares, rectangles, parallelograms, rhombuses and isosceles trapezoids; real problems.', level='Basic', minutes=90,
       description_vi='Bài 20 – Chu vi, diện tích hình vuông, hình chữ nhật, hình bình hành, hình thoi, hình thang cân; bài toán thực tế.',
       tags_vi=['chu vi', 'diện tích'], prerequisites=['g6-shapes-02'], tags=['perimeter', 'area'], order=200)
