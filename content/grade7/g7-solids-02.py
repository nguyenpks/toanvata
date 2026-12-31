# -*- coding: utf-8 -*-
"""Nội dung bài g7-solids-02 = Toán 7 KNTT, Bài 37: Hình lăng trụ đứng tam giác, hình lăng trụ đứng tứ giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 10 – Lesson 37 (tr. 131–132)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7g
from mb_solids import FILL

LID = 'g7-solids-02'
CH = 'Một số hình khối trong thực tiễn'
TOPIC = ('Solid Shapes in Everyday Life', CH)
ensure_vocab([
 ('g7-right-prism', 'right prism', 'hình lăng trụ đứng', CH, 'A right prism has rectangular lateral faces.', ''),
 ('g7-tri-prism', 'right triangular prism', 'hình lăng trụ đứng tam giác', CH, 'A tent has the shape of a right triangular prism.', ''),
 ('g7-quad-prism', 'right quadrilateral prism', 'hình lăng trụ đứng tứ giác', CH, 'A cuboid is a right quadrilateral prism.', ''),
 ('g7-lat-face', 'lateral face (of a prism)', 'mặt bên (hình lăng trụ)', CH, 'Each lateral face of a right prism is a rectangle.', ''),
 ('g7-lat-edge', 'lateral edge (of a prism)', 'cạnh bên (hình lăng trụ)', CH, "AA' is a lateral edge.", ''),
 ('g7-prism-base', 'base (of a prism)', 'mặt đáy (hình lăng trụ)', CH, 'The two bases of a prism are equal and parallel.', ''),
])
load_vocab()

P = {'A': (0, 0, 0), 'B': (4.2, 0, 0), 'C': (1.4, 2.8, 0), "A'": (0, 0, 3.2), "B'": (4.2, 0, 3.2), "C'": (1.4, 2.8, 3.2)}
FIG1 = GEO3D({'solid': list(P), 'points': P, 'segments': [], 'polygons': [FILL(['A', 'B', 'C'], '#86e0bd', .35), FILL(["A'", "B'", "C'"], '#86e0bd', .35)], 'px': 300},
             cap=("Right triangular prism \\(ABC.A'B'C'\\): bases \\(ABC\\), \\(A'B'C'\\); lateral edges \\(AA', BB', CC'\\) (height).", "Hình lăng trụ đứng tam giác \\(ABC.A'B'C'\\): hai đáy \\(ABC\\), \\(A'B'C'\\); các cạnh bên \\(AA', BB', CC'\\) (chiều cao)."),
             alt=("Right triangular prism ABC.A'B'C'", ''), height=290)
Q = {'A': (0, 0, 0), 'B': (5.2, 0, 0), 'C': (3.4, 2.8, 0), 'D': (0.8, 2.8, 0), "A'": (0, 0, 2.8), "B'": (5.2, 0, 2.8), "C'": (3.4, 2.8, 2.8), "D'": (0.8, 2.8, 2.8)}
FIG2 = GEO3D({'solid': list(Q), 'points': Q, 'segments': [], 'polygons': [FILL(['A', 'B', 'C', 'D'], '#fde68a', .4)], 'px': 320},
             cap=("Right quadrilateral prism \\(ABCD.A'B'C'D'\\) with trapezoid bases.", "Hình lăng trụ đứng tứ giác \\(ABCD.A'B'C'D'\\) có đáy là hình thang."),
             alt=("Right quadrilateral prism with trapezoid base", ''), height=280)
assert (3 + 4 + 5) * 6 == 72 and 3 * 4 // 2 * 6 == 36 and (6 + 4) * 3 // 2 * 10 == 150 and 2.4 * 1.8 / 2 * 4 == 8.64

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 36', 'Bài 36'))
goals = [
 (r'describe right triangular and quadrilateral prisms: bases, lateral faces, lateral edges, height;', r'mô tả [[hình lăng trụ đứng tam giác]], [[hình lăng trụ đứng tứ giác]]: [[mặt đáy|mặt đáy (hình lăng trụ)]], [[mặt bên|mặt bên (hình lăng trụ)]], [[cạnh bên|cạnh bên (hình lăng trụ)]], chiều cao;'),
 (r'compute the lateral area \(S_{xq}=C\cdot h\) and the volume \(V=S\cdot h\);', r'tính [[diện tích xung quanh]] \(S_{xq}=C\cdot h\) và [[thể tích|thể tích (lớp 7)]] \(V=S\cdot h\);'),
 (r'solve practical problems: tents, troughs, concrete blocks.', r'giải bài toán thực tế: lều, máng nước, khối bê tông.')]
vocab = [
 (r'<b>right prism</b>: <b>bases</b>, <b>lateral faces</b>, <b>lateral edges</b>, <b>height</b>.', r'[[Hình lăng trụ đứng]]: [[mặt đáy|mặt đáy (hình lăng trụ)]], [[mặt bên|mặt bên (hình lăng trụ)]], [[cạnh bên|cạnh bên (hình lăng trụ)]], chiều cao.'),
 (r'<b>perimeter of the base</b> \(C\), <b>area of the base</b> \(S\).', r'Chu vi đáy \(C\), [[diện tích đáy]] \(S\).')]
phrases = [
 (r'<b>The lateral area is the perimeter of the base times the height.</b>', r'Diện tích xung quanh bằng chu vi đáy nhân với chiều cao.'),
 (r'<b>The volume is the area of the base times the height.</b>', r'Thể tích bằng diện tích đáy nhân với chiều cao.'),
 (r'<b>A cuboid is a special right quadrilateral prism.</b>', r'Hình hộp chữ nhật là một hình lăng trụ đứng tứ giác đặc biệt.')]
review = T(r'<b>Lesson 36.</b> \(S_{xq}=2(a+b)c\), \(V=abc\). <b>Primary school.</b> Areas of triangles and trapezoids.', r'<b>Bài 36.</b> \(S_{xq}=2(a+b)c\), \(V=abc\). <b>Tiểu học.</b> Diện tích tam giác, hình thang.')

theory = '<h3>37.1 %s</h3>' % TI('Right prisms', 'Hình lăng trụ đứng')
theory += BOX('blue', ('Elements', 'Các yếu tố'),
  T(r"In the right triangular prism \(ABC.A'B'C'\): the two <b>bases</b> \(ABC\), \(A'B'C'\) are equal triangles in parallel planes; the <b>lateral faces</b> \(ABB'A'\), \(BCC'B'\), \(CAA'C'\) are rectangles; the <b>lateral edges</b> \(AA', BB', CC'\) are equal, parallel and perpendicular to the bases – their length is the <b>height</b>.", r"Trong hình lăng trụ đứng tam giác \(ABC.A'B'C'\): hai <b>mặt đáy</b> \(ABC\), \(A'B'C'\) là hai tam giác bằng nhau nằm trong hai mặt phẳng song song; các <b>mặt bên</b> \(ABB'A'\), \(BCC'B'\), \(CAA'C'\) là hình chữ nhật; các <b>cạnh bên</b> \(AA', BB', CC'\) bằng nhau, song song và vuông góc với đáy – độ dài cạnh bên là <b>chiều cao</b>."),
  T(r'A right triangular prism has 6 vertices, 9 edges, 5 faces; a right quadrilateral prism has 8 vertices, 12 edges, 6 faces. Cuboids and cubes are right quadrilateral prisms.', r'Lăng trụ đứng tam giác có 6 đỉnh, 9 cạnh, 5 mặt; lăng trụ đứng tứ giác có 8 đỉnh, 12 cạnh, 6 mặt. Hình hộp chữ nhật, hình lập phương là các hình lăng trụ đứng tứ giác.'))
theory += FIG1 + FIG2
theory += '<h3>37.2 %s</h3>' % TI('Lateral area and volume', 'Diện tích xung quanh và thể tích')
theory += BOX('mint', ('Formulas', 'Công thức'),
  T(r'\(S_{xq}=C\cdot h\) (\(C\): perimeter of the base, \(h\): height). \(V=S\cdot h\) (\(S\): area of the base).', r'\(S_{xq}=C\cdot h\) (\(C\): chu vi đáy, \(h\): chiều cao). \(V=S\cdot h\) (\(S\): diện tích đáy).'),
  T(r'Base areas: triangle \(\dfrac{1}{2}\cdot\text{side}\cdot\text{height}\); right triangle \(\dfrac{1}{2}\cdot\) leg \(\cdot\) leg; trapezoid \(\dfrac{(a+b)\cdot h}{2}\).', r'Diện tích đáy: tam giác \(\dfrac{1}{2}\cdot\) cạnh \(\cdot\) chiều cao; tam giác vuông \(\dfrac{1}{2}\cdot\) tích hai cạnh góc vuông; hình thang \(\dfrac{(a+b)\cdot h}{2}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Elements', 'Các yếu tố'),
  T(r"For the prism \(ABC.A'B'C'\), name the bases, the lateral faces and the lateral edges. How many vertices, edges and faces does it have?", r"Với hình lăng trụ \(ABC.A'B'C'\), kể tên hai mặt đáy, các mặt bên và các cạnh bên. Hình có bao nhiêu đỉnh, cạnh, mặt?"),
  ('Bases are the two triangles.', 'Hai đáy là hai tam giác.'),
  [T(r"Bases \(ABC\), \(A'B'C'\); lateral faces \(ABB'A'\), \(BCC'B'\), \(CAA'C'\); lateral edges \(AA', BB', CC'\). 6 vertices, 9 edges, 5 faces.", r"Hai đáy \(ABC\), \(A'B'C'\); mặt bên \(ABB'A'\), \(BCC'B'\), \(CAA'C'\); cạnh bên \(AA', BB', CC'\). 6 đỉnh, 9 cạnh, 5 mặt.")],
  T(r'6, 9, 5.', r'6, 9, 5.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Lateral area and volume', 'Diện tích xung quanh, thể tích'),
  T(r'A right prism has a right-triangle base with sides 3 cm, 4 cm, 5 cm (legs 3 cm and 4 cm) and height 6 cm. Find its lateral area and volume.', r'Một hình lăng trụ đứng có đáy là tam giác vuông với các cạnh 3 cm, 4 cm, 5 cm (hai cạnh góc vuông 3 cm, 4 cm), chiều cao 6 cm. Tính diện tích xung quanh và thể tích.'),
  ('\\(C=3+4+5\\); \\(S=\\dfrac{3\\cdot 4}{2}\\).', '\\(C=3+4+5\\); \\(S=\\dfrac{3\\cdot 4}{2}\\).'),
  [T(r'\(S_{xq}=(3+4+5)\cdot 6=72\) cm².', r'\(S_{xq}=(3+4+5)\cdot 6=72\) cm².'),
   T(r'\(S=\dfrac{3\cdot 4}{2}=6\) cm², \(V=6\cdot 6=36\) cm³.', r'\(S=\dfrac{3\cdot 4}{2}=6\) cm², \(V=6\cdot 6=36\) cm³.')],
  T(r'72 cm²; 36 cm³.', r'72 cm²; 36 cm³.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Trapezoid base', 'Đáy hình thang'),
  T(r'A right quadrilateral prism has a trapezoid base with parallel sides 6 cm and 4 cm and height 3 cm; the prism is 10 cm high. Find its volume.', r'Hình lăng trụ đứng tứ giác có đáy là hình thang với hai đáy 6 cm, 4 cm, chiều cao hình thang 3 cm; chiều cao lăng trụ 10 cm. Tính thể tích.'),
  ('Two different heights!', 'Có hai chiều cao khác nhau!'),
  [T(r'Base area \(S=\dfrac{(6+4)\cdot 3}{2}=15\) cm²; \(V=15\cdot 10=150\) cm³.', r'Diện tích đáy \(S=\dfrac{(6+4)\cdot 3}{2}=15\) cm²; \(V=15\cdot 10=150\) cm³.')],
  T(r'150 cm³.', r'150 cm³.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A camping tent', 'Lều cắm trại'),
  T(r'A tent is a right triangular prism. Its triangular end has base 2.4 m and height 1.8 m; the tent is 4 m long. Find the space inside the tent.', r'Một chiếc lều có dạng hình lăng trụ đứng tam giác. Mặt trước hình tam giác có cạnh đáy 2,4 m, chiều cao 1,8 m; lều dài 4 m. Tính thể tích khoảng không bên trong lều.'),
  ('The prism lies on a lateral face; its height is the length 4 m.', 'Lăng trụ đặt nằm trên một mặt bên; chiều cao lăng trụ là chiều dài 4 m.'),
  [T(r'\(S=\dfrac{2.4\cdot 1.8}{2}=2.16\) m²; \(V=2.16\cdot 4=8.64\) m³.', r'\(S=\dfrac{2{,}4\cdot 1{,}8}{2}=2{,}16\) m²; \(V=2{,}16\cdot 4=8{,}64\) m³.')],
  T(r'8.64 m³.', r'8,64 m³.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Concrete block', 'Khối bê tông'),
  T(r'A concrete block is a right prism whose base is a right triangle with legs 0.5 m and 0.8 m; the block is 2 m long. Find its volume. How many such blocks can be made from 6 m³ of concrete?', r'Một khối bê tông có dạng hình lăng trụ đứng, đáy là tam giác vuông với hai cạnh góc vuông 0,5 m và 0,8 m; khối dài 2 m. Tính thể tích khối. Với 6 m³ bê tông đúc được bao nhiêu khối như vậy?'),
  ('\\(V=\\dfrac{0.5\\cdot 0.8}{2}\\cdot 2\\).', '\\(V=\\dfrac{0{,}5\\cdot 0{,}8}{2}\\cdot 2\\).'),
  [T(r'\(V=\dfrac{0.5\cdot 0.8}{2}\cdot 2=0.4\) m³.', r'\(V=\dfrac{0{,}5\cdot 0{,}8}{2}\cdot 2=0{,}4\) m³.'),
   T(r'\(6:0.4=15\) blocks.', r'\(6:0{,}4=15\) khối.')],
  T(r'0.4 m³; 15 blocks.', r'0,4 m³; 15 khối.'))
assert abs(0.5 * 0.8 / 2 * 2 - 0.4) < 1e-9 and abs(6 / 0.4 - 15) < 1e-9

_SETS = sp_g7g.BANK(sp_g7g.L37_GROUPS, start=1, seeds=(7371, 7372, 7373))
practice = LEVEL_PRACTICE(sp_g7g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Two different heights:</b> the height of a triangular/trapezoid base is not the height of the prism.', r'<b>Hai loại chiều cao:</b> chiều cao của tam giác/hình thang đáy khác chiều cao của lăng trụ.'),
 (r'<b>Forgetting \(\dfrac{1}{2}\)</b> in the area of a triangle base.', r'<b>Quên \(\dfrac{1}{2}\)</b> khi tính diện tích đáy tam giác.'),
 (r'<b>Lateral area uses the perimeter, volume uses the area</b> of the base – do not swap them.', r'<b>Diện tích xung quanh dùng chu vi đáy, thể tích dùng diện tích đáy</b> – không nhầm lẫn.')]
summary = [
 (r'Right prism: two equal parallel bases, rectangular lateral faces, lateral edges = height.', r'Lăng trụ đứng: hai đáy bằng nhau, song song; mặt bên là hình chữ nhật; cạnh bên = chiều cao.'),
 (r'\(S_{xq}=C\cdot h\); \(V=S\cdot h\).', r'\(S_{xq}=C\cdot h\); \(V=S\cdot h\).'),
 (r'Key English: right prism, base, lateral face, lateral edge, height, perimeter of the base, area of the base.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hình lăng trụ đứng]], [[mặt đáy|mặt đáy (hình lăng trụ)]], [[mặt bên|mặt bên (hình lăng trụ)]], [[cạnh bên|cạnh bên (hình lăng trụ)]], [[diện tích đáy]].')]
checks = [
 (r'I can name the parts of a right prism.', r'Em gọi tên được các yếu tố của hình lăng trụ đứng.'),
 (r'I can compute the lateral area and volume of a right prism.', r'Em tính được diện tích xung quanh và thể tích của hình lăng trụ đứng.'),
 (r'I can solve practical problems with prisms.', r'Em giải được bài toán thực tế với hình lăng trụ.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Right Triangular and Quadrilateral Prisms', title_vi='Hình lăng trụ đứng tam giác, hình lăng trụ đứng tứ giác', topic=TOPIC,
       folder='solids', file='right-prisms', catalog_title_vi='Hình lăng trụ đứng tam giác, tứ giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Right triangular and quadrilateral prisms: bases, lateral faces and edges; lateral area C·h and volume S·h; tents, troughs, blocks.', level='Basic', minutes=45,
       description_vi='Bài 37 – Hình lăng trụ đứng tam giác, tứ giác: đáy, mặt bên, cạnh bên; diện tích xung quanh C·h, thể tích S·h; lều, máng, khối bê tông.',
       tags_vi=['hình lăng trụ đứng'], prerequisites=['g7-solids-01'], tags=['right prism'], order=370)
