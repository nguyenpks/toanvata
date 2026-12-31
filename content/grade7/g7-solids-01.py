# -*- coding: utf-8 -*-
"""Nội dung bài g7-solids-01 = Toán 7 KNTT, Bài 36: Hình hộp chữ nhật và hình lập phương – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 10 – Lesson 36 (tr. 128–130), dự án Smart Packaging (tr. 183)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7g
from mb_solids import FILL

LID = 'g7-solids-01'
CH = 'Một số hình khối trong thực tiễn'
TOPIC = ('Solid Shapes in Everyday Life', CH)
ensure_vocab([
 ('g7-cuboid', 'cuboid (rectangular box)', 'hình hộp chữ nhật', CH, 'A shoe box has the shape of a cuboid.', ''),
 ('g7-cube', 'cube', 'hình lập phương', CH, 'All six faces of a cube are squares.', ''),
 ('g7-vertex3d', 'vertex, edge, face (of a solid)', 'đỉnh, cạnh, mặt (hình khối)', CH, 'A cuboid has 8 vertices, 12 edges and 6 faces.', ''),
 ('g7-diag3d', 'diagonal (of a cuboid)', 'đường chéo (hình hộp)', CH, "AC' is a diagonal of the cuboid.", ''),
 ('g7-lat-area', 'lateral area', 'diện tích xung quanh', CH, 'The lateral area of a cuboid is 2(a + b)h.', '\\(S_{xq}\\)'),
 ('g7-volume', 'volume', 'thể tích (lớp 7)', CH, 'The volume of a cube with edge a is a³.', '\\(V\\)'),
])
load_vocab()

P = {'A': (0, 0, 0), 'B': (5, 0, 0), 'C': (5, 3, 0), 'D': (0, 3, 0), "A'": (0, 0, 2.6), "B'": (5, 0, 2.6), "C'": (5, 3, 2.6), "D'": (0, 3, 2.6)}
CFG = {'solid': list(P), 'points': P, 'segments': [['A', "C'", {'color': '#c2410c', 'width': 3.0}]], 'polygons': [FILL(['A', 'B', 'C', 'D'], '#86e0bd', .3)], 'px': 340}
FIG1 = GEO3D(CFG, cap=("Cuboid \\(ABCD.A'B'C'D'\\): length \\(AB\\), width \\(BC\\), height \\(AA'\\); \\(AC'\\) is a diagonal.", "Hình hộp chữ nhật \\(ABCD.A'B'C'D'\\): chiều dài \\(AB\\), chiều rộng \\(BC\\), chiều cao \\(AA'\\); \\(AC'\\) là một đường chéo."),
             alt=("Cuboid ABCD.A'B'C'D' with diagonal AC'", ''), height=300)
Q = {'A': (0, 0, 0), 'B': (3, 0, 0), 'C': (3, 3, 0), 'D': (0, 3, 0), "A'": (0, 0, 3), "B'": (3, 0, 3), "C'": (3, 3, 3), "D'": (0, 3, 3)}
FIG2 = GEO3D({'solid': list(Q), 'points': Q, 'segments': [], 'polygons': [FILL(["A'", "B'", "C'", "D'"], '#fde68a', .4)], 'px': 260},
             cap=('Cube: all 12 edges are equal, all 6 faces are squares.', 'Hình lập phương: 12 cạnh bằng nhau, 6 mặt là hình vuông.'), alt=('Cube', ''), height=260)
assert 2 * (5 + 4) * 3 == 54 and 5 * 4 * 3 == 60 and 4 * 6 * 6 == 144 and 6 ** 3 == 216 and 2 * (5 + 4) * 3 * 1 - 5 == 49

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Area and volume in primary school', 'Diện tích, thể tích ở tiểu học'))
goals = [
 (r'describe vertices, edges, faces and diagonals of cuboids and cubes;', r'mô tả [[đỉnh, cạnh, mặt|đỉnh, cạnh, mặt (hình khối)]], [[đường chéo|đường chéo (hình hộp)]] của [[hình hộp chữ nhật]], [[hình lập phương]];'),
 (r'compute the lateral area and the volume;', r'tính [[diện tích xung quanh]] và [[thể tích|thể tích (lớp 7)]];'),
 (r'solve practical problems: painting, tanks, boxes.', r'giải bài toán thực tế: sơn tường, bể nước, hộp quà.')]
vocab = [
 (r'<b>cuboid</b>, <b>cube</b>; <b>vertex</b>, <b>edge</b>, <b>face</b>, <b>diagonal</b>.', r'[[Hình hộp chữ nhật]], [[hình lập phương]]; [[đỉnh, cạnh, mặt|đỉnh, cạnh, mặt (hình khối)]], [[đường chéo|đường chéo (hình hộp)]].'),
 (r'<b>lateral area</b> \(S_{xq}\); <b>volume</b> \(V\); <b>net</b>.', r'[[Diện tích xung quanh]] \(S_{xq}\); [[thể tích|thể tích (lớp 7)]] \(V\); [[hình khai triển|hình khai triển (mặt xung quanh)]].')]
phrases = [
 (r'<b>The lateral area is the total area of the four side faces.</b>', r'Diện tích xung quanh là tổng diện tích bốn mặt bên.'),
 (r'<b>The volume is length × width × height.</b>', r'Thể tích bằng chiều dài × chiều rộng × chiều cao.'),
 (r'<b>1 m³ = 1 000 liters; 1 dm³ = 1 liter.</b>', r'1 m³ = 1 000 lít; 1 dm³ = 1 lít.')]
review = T(r'<b>Primary school.</b> Area of a rectangle, volume of a box, units cm³, dm³, m³.', r'<b>Tiểu học.</b> Diện tích hình chữ nhật, thể tích hình hộp, đơn vị cm³, dm³, m³.')

theory = '<h3>36.1 %s</h3>' % TI('Cuboids and cubes', 'Hình hộp chữ nhật và hình lập phương')
theory += BOX('blue', ('Elements', 'Các yếu tố'),
  T(r"A cuboid \(ABCD.A'B'C'D'\) has 8 <b>vertices</b>, 12 <b>edges</b> and 6 rectangular <b>faces</b>. Opposite faces are equal; the 4 edges \(AA', BB', CC', DD'\) are equal (the height). It has 4 <b>diagonals</b> \(AC', BD', CA', DB'\), which meet at one point.", r"Hình hộp chữ nhật \(ABCD.A'B'C'D'\) có 8 <b>đỉnh</b>, 12 <b>cạnh</b>, 6 <b>mặt</b> là hình chữ nhật. Các mặt đối diện bằng nhau; 4 cạnh \(AA', BB', CC', DD'\) bằng nhau (chiều cao). Có 4 <b>đường chéo</b> \(AC', BD', CA', DB'\) cùng đi qua một điểm."),
  T(r'A <b>cube</b> is a cuboid whose 12 edges are equal; its 6 faces are squares.', r'<b>Hình lập phương</b> là hình hộp chữ nhật có 12 cạnh bằng nhau; 6 mặt là hình vuông.'))
theory += FIG1 + FIG2
theory += '<h3>36.2 %s</h3>' % TI('Lateral area and volume', 'Diện tích xung quanh và thể tích')
theory += BOX('mint', ('Formulas', 'Công thức'),
  T(r'Cuboid with length \(a\), width \(b\), height \(c\): \(S_{xq}=2(a+b)c\), \(V=abc\). Total area (six faces): \(S_{xq}+2ab\).', r'Hình hộp chữ nhật dài \(a\), rộng \(b\), cao \(c\): \(S_{xq}=2(a+b)c\), \(V=abc\). Diện tích toàn phần (sáu mặt): \(S_{xq}+2ab\).'),
  T(r'Cube with edge \(a\): \(S_{xq}=4a^2\), \(V=a^3\).', r'Hình lập phương cạnh \(a\): \(S_{xq}=4a^2\), \(V=a^3\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Elements', 'Các yếu tố'),
  T(r"For the cuboid \(ABCD.A'B'C'D'\) in the figure, name the edges equal to \(AA'\), the face opposite \(ABCD\) and the four diagonals.", r"Với hình hộp chữ nhật \(ABCD.A'B'C'D'\) trong hình, kể tên các cạnh bằng \(AA'\), mặt đối diện mặt \(ABCD\) và bốn đường chéo."),
  ('Look at parallel edges.', 'Nhìn các cạnh song song.'),
  [T(r"\(BB'=CC'=DD'=AA'\); the face opposite \(ABCD\) is \(A'B'C'D'\); diagonals \(AC', BD', CA', DB'\).", r"\(BB'=CC'=DD'=AA'\); mặt đối diện \(ABCD\) là \(A'B'C'D'\); các đường chéo \(AC', BD', CA', DB'\).")],
  T(r'See above.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Area and volume', 'Diện tích và thể tích'),
  T(r'A cuboid is 5 cm long, 4 cm wide and 3 cm high. Find its lateral area and volume. Find also the lateral area and the volume of a cube with edge 6 cm.', r'Hình hộp chữ nhật dài 5 cm, rộng 4 cm, cao 3 cm. Tính diện tích xung quanh và thể tích. Tính diện tích xung quanh và thể tích của hình lập phương cạnh 6 cm.'),
  ('Use the formulas.', 'Dùng công thức.'),
  [T(r'Cuboid: \(S_{xq}=2(5+4)\cdot 3=54\) cm², \(V=5\cdot 4\cdot 3=60\) cm³.', r'Hình hộp: \(S_{xq}=2(5+4)\cdot 3=54\) cm², \(V=5\cdot 4\cdot 3=60\) cm³.'),
   T(r'Cube: \(S_{xq}=4\cdot 6^2=144\) cm², \(V=6^3=216\) cm³.', r'Hình lập phương: \(S_{xq}=4\cdot 6^2=144\) cm², \(V=6^3=216\) cm³.')],
  T(r'54 cm², 60 cm³; 144 cm², 216 cm³.', r'54 cm², 60 cm³; 144 cm², 216 cm³.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Finding a dimension', 'Tìm một kích thước'),
  T(r'A cuboid has volume 120 cm³, length 6 cm and width 4 cm. Find its height. A cube has volume 125 cm³; find its edge.', r'Hình hộp chữ nhật có thể tích 120 cm³, dài 6 cm, rộng 4 cm. Tính chiều cao. Hình lập phương có thể tích 125 cm³; tính cạnh.'),
  ('\\(c=V:(ab)\\).', '\\(c=V:(ab)\\).'),
  [T(r'\(c=\dfrac{120}{6\cdot 4}=5\) cm. \(5^3=125\), so the edge is 5 cm.', r'\(c=\dfrac{120}{6\cdot 4}=5\) cm. \(5^3=125\) nên cạnh dài 5 cm.')],
  T(r'5 cm; 5 cm.', r'5 cm; 5 cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Painting a room', 'Sơn phòng'),
  T(r'A room is 5 m long, 4 m wide and 3 m high. The door and windows cover 5 m². Painting costs 25 thousand VND per m². How much does it cost to paint the four walls?', r'Một căn phòng dài 5 m, rộng 4 m, cao 3 m. Cửa ra vào và cửa sổ chiếm 5 m². Tiền sơn 25 nghìn đồng mỗi mét vuông. Sơn bốn bức tường hết bao nhiêu tiền?'),
  ('Walls = lateral area minus openings.', 'Tường = diện tích xung quanh trừ phần cửa.'),
  [T(r'\(S_{xq}=2(5+4)\cdot 3=54\) m²; area to paint \(54-5=49\) m².', r'\(S_{xq}=2(5+4)\cdot 3=54\) m²; diện tích cần sơn \(54-5=49\) m².'),
   T(r'Cost: \(49\cdot 25=1\,225\) thousand VND.', r'Tiền sơn: \(49\cdot 25=1\,225\) nghìn đồng.')],
  T(r'1 225 thousand VND.', r'1 225 nghìn đồng.'))
assert 49 * 25 == 1225
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A water tank', 'Bể nước'),
  T(r'A tank (cuboid) is 2 m long, 1.5 m wide and 1.2 m deep. How many liters does it hold? If it contains 2 700 L, how high is the water?', r'Một bể nước dạng hình hộp chữ nhật dài 2 m, rộng 1,5 m, sâu 1,2 m. Bể chứa được bao nhiêu lít? Nếu trong bể có 2 700 lít nước thì mực nước cao bao nhiêu?'),
  ('1 m³ = 1 000 L.', '1 m³ = 1 000 lít.'),
  [T(r'\(V=2\cdot 1.5\cdot 1.2=3.6\) m³ \(=3\,600\) L.', r'\(V=2\cdot 1{,}5\cdot 1{,}2=3{,}6\) m³ \(=3\,600\) lít.'),
   T(r'2 700 L \(=2.7\) m³; height \(=\dfrac{2.7}{2\cdot 1.5}=0.9\) m.', r'2 700 lít \(=2{,}7\) m³; chiều cao \(=\dfrac{2{,}7}{2\cdot 1{,}5}=0{,}9\) m.')],
  T(r'3 600 L; 0.9 m.', r'3 600 lít; 0,9 m.'))
assert abs(2 * 1.5 * 1.2 - 3.6) < 1e-9 and abs(2.7 / 3 - 0.9) < 1e-9

_SETS = sp_g7g.BANK(sp_g7g.L36_GROUPS, start=1, seeds=(7361, 7362, 7363))
practice = LEVEL_PRACTICE(sp_g7g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Lateral area vs total area:</b> the lateral area does not include the top and the bottom.', r'<b>Diện tích xung quanh và diện tích toàn phần:</b> diện tích xung quanh không gồm hai mặt đáy.'),
 (r'<b>Mixing units:</b> convert all lengths to the same unit before calculating.', r'<b>Không đổi cùng đơn vị:</b> đổi các độ dài về cùng đơn vị trước khi tính.'),
 (r'<b>Cube volume:</b> \(a^3\), not \(3a\); lateral area \(4a^2\), not \(6a^2\).', r'<b>Thể tích hình lập phương:</b> \(a^3\), không phải \(3a\); diện tích xung quanh \(4a^2\), không phải \(6a^2\).')]
summary = [
 (r'Cuboid: 8 vertices, 12 edges, 6 faces, 4 diagonals; cube: all edges equal.', r'Hình hộp chữ nhật: 8 đỉnh, 12 cạnh, 6 mặt, 4 đường chéo; hình lập phương: các cạnh bằng nhau.'),
 (r'\(S_{xq}=2(a+b)c\), \(V=abc\); cube \(S_{xq}=4a^2\), \(V=a^3\).', r'\(S_{xq}=2(a+b)c\), \(V=abc\); hình lập phương \(S_{xq}=4a^2\), \(V=a^3\).'),
 (r'Key English: cuboid, cube, vertex, edge, face, diagonal, lateral area, volume.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hình hộp chữ nhật]], [[hình lập phương]], [[đỉnh, cạnh, mặt|đỉnh, cạnh, mặt (hình khối)]], [[đường chéo|đường chéo (hình hộp)]], [[diện tích xung quanh]], [[thể tích|thể tích (lớp 7)]].')]
checks = [
 (r'I can name the elements of a cuboid and a cube.', r'Em gọi tên được các yếu tố của hình hộp chữ nhật, hình lập phương.'),
 (r'I can compute lateral areas and volumes.', r'Em tính được diện tích xung quanh và thể tích.'),
 (r'I can solve practical problems with cuboids.', r'Em giải được bài toán thực tế với hình hộp chữ nhật.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Cuboids and Cubes', title_vi='Hình hộp chữ nhật và hình lập phương', topic=TOPIC,
       folder='solids', file='cuboids-cubes', catalog_title_vi='Hình hộp chữ nhật và hình lập phương',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Vertices, edges, faces and diagonals of cuboids and cubes; lateral area and volume; practical problems.', level='Basic', minutes=45,
       description_vi='Bài 36 – Đỉnh, cạnh, mặt, đường chéo của hình hộp chữ nhật, hình lập phương; diện tích xung quanh, thể tích; bài toán thực tế.',
       tags_vi=['hình hộp chữ nhật', 'hình lập phương'], prerequisites=['g7-triangles-05'], tags=['cuboid', 'cube'], order=360)
