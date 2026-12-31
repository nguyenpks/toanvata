# -*- coding: utf-8 -*-
"""Nội dung bài g8-pyramids-02 = Toán 8 KNTT, Bài 39: Hình chóp tứ giác đều – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 10 – Lesson 39 (tr. 145–146); Mini project "Pyramid Design Challenge" (tr. 177).
Q11: regular quadrilateral pyramid (regular square pyramid)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8i
from sp_g8b import FIGT
from mb_solids import FILL

LID = 'g8-pyramids-02'
CH = 'Một số hình khối trong thực tiễn'
TOPIC = ('Solid Shapes in Everyday Life', CH)
ensure_vocab([
 ('g8-reg-quad-pyr', 'regular quadrilateral pyramid (regular square pyramid)', 'hình chóp tứ giác đều', CH, 'S.ABCD is a regular quadrilateral pyramid.', ''),
 ('g8-square-base', 'square base', 'đáy hình vuông', CH, 'The pyramid has a square base.', ''),
 ('g8-total-area', 'total surface area', 'diện tích toàn phần (hình chóp)', CH, 'Total surface area = lateral area + base area.', '\\(S_{tp}\\)'),
 ('g8-net-pyr', 'net (of a pyramid)', 'hình khai triển (hình chóp)', CH, 'The net of a square pyramid is a square with four triangles.', ''),
])
load_vocab()

P4 = {'A': (-2.0, -2.0, 0.0), 'B': (2.0, -2.0, 0.0), 'C': (2.0, 2.0, 0.0), 'D': (-2.0, 2.0, 0.0), 'S': (0.0, 0.0, 3.6), 'O': (0.0, 0.0, 0.0), 'M': (2.0, 0.0, 0.0)}
CFG = {'solid': ['S', 'A', 'B', 'C', 'D'], 'points': P4, 'segments': [['A', 'C'], ['B', 'D'], ['S', 'O'], ['O', 'M'], ['S', 'M', {'color': '#c2410c', 'width': 3.6}]],
       'polygons': [FILL('ABCD', '#86e0bd', .35)], 'right': [['S', 'O', 'M'], ['S', 'M', 'C']], 'px': 320}
FIG1 = GEO3D(CFG, cap=('Regular quadrilateral pyramid \\(S.ABCD\\): height \\(SO\\), slant height \\(SM\\) (\\(M\\) is the midpoint of \\(BC\\)).', 'Hình chóp tứ giác đều \\(S.ABCD\\): đường cao \\(SO\\), trung đoạn \\(SM\\) (\\(M\\) là trung điểm \\(BC\\)).'),
             alt=('Regular quadrilateral pyramid S.ABCD with height SO and slant height SM', ''), height=320)
NET = FIGT({'A': (0, 0), 'B': (2, 0), 'C': (2, 2), 'D': (0, 2), 'E': (1, -1.6), 'F': (3.6, 1), 'G': (1, 3.6), 'H': (-1.6, 1)},
           segs=[('A', 'E'), ('E', 'B'), ('B', 'F'), ('F', 'C'), ('C', 'G'), ('G', 'D'), ('D', 'H'), ('H', 'A')], dash=[('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')], px=260,
           cap=('Net: fold along the sides of the square \\(ABCD\\); \\(E, F, G, H\\) meet at the apex.', 'Hình khai triển: gấp theo các cạnh của hình vuông \\(ABCD\\); \\(E, F, G, H\\) chập lại thành đỉnh.'))
assert 96 // (2 * 8) == 6 and 96 + 64 == 160 and 6 * 6 * 4 // 3 == 48 and 8 * 8 * 6 // 3 == 128 and 3 ** 2 + 4 ** 2 == 5 ** 2

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 38', 'Bài 38'))
goals = [
 (r'recognize the parts of a regular quadrilateral pyramid (square base);', r'nhận biết các yếu tố của [[hình chóp tứ giác đều]] ([[đáy hình vuông]]);'),
 (r'compute \(S_{xq}\), \(S_{tp}\) and \(V\);', r'tính \(S_{xq}\), [[diện tích toàn phần|diện tích toàn phần (hình chóp)]] \(S_{tp}\) và \(V\);'),
 (r'compare designs of pyramid-shaped boxes and real objects.', r'so sánh các phương án thiết kế hộp hình chóp và vật thể thực tế.')]
vocab = [
 (r'<b>regular quadrilateral pyramid (regular square pyramid)</b> – square base, equal lateral edges.', r'[[Hình chóp tứ giác đều]] – [[đáy hình vuông]], các cạnh bên bằng nhau.'),
 (r'<b>height</b> \(SO\): \(O\) is the intersection of the diagonals of the base; <b>slant height</b> \(SM\).', r'[[Đường cao|đường cao (hình chóp)]] \(SO\): \(O\) là giao điểm hai đường chéo của đáy; [[trung đoạn|trung đoạn (hình chóp đều)]] \(SM\).'),
 (r'<b>total surface area</b> = lateral area + base area.', r'[[Diện tích toàn phần|diện tích toàn phần (hình chóp)]] = diện tích xung quanh + diện tích đáy.'),
 (r'<b>net</b> – a square with four congruent isosceles triangles.', r'[[Hình khai triển|hình khai triển (hình chóp)]] – một hình vuông và bốn tam giác cân bằng nhau.')]
phrases = [
 (r'<b>The base of the pyramid is a square with side 8 cm.</b>', r'Đáy của hình chóp là hình vuông cạnh 8 cm.'),
 (r'<b>Find the total surface area of the pyramid.</b>', r'Tính diện tích toàn phần của hình chóp.'),
 (r'<b>Which design uses less material?</b>', r'Phương án nào tốn ít vật liệu hơn?')]
review = (T(r'<b>Lesson 38.</b> \(S_{xq}=p\cdot d\), \(V=\dfrac{1}{3}S\cdot h\).', r'<b>Bài 38.</b> \(S_{xq}=p\cdot d\), \(V=\dfrac{1}{3}S\cdot h\).'))

theory = '<h3>39.1 %s</h3>' % TI('Regular quadrilateral pyramids', 'Hình chóp tứ giác đều')
theory += BOX('blue', ('Elements', 'Các yếu tố'),
  T(r'A regular quadrilateral pyramid \(S.ABCD\) has a square base \(ABCD\) and equal lateral edges. Its four lateral faces are congruent isosceles triangles.', r'Hình chóp tứ giác đều \(S.ABCD\) có đáy \(ABCD\) là hình vuông, các cạnh bên bằng nhau. Bốn mặt bên là các tam giác cân bằng nhau.'), FIG1,
  T(r'\(SO\) is the height (\(O\) is the intersection of the diagonals). It has 5 vertices, 8 edges and 5 faces.', r'\(SO\) là đường cao (\(O\) là giao điểm hai đường chéo của đáy). Hình chóp có 5 đỉnh, 8 cạnh, 5 mặt.'), NET)
theory += '<h3>39.2 %s</h3>' % TI('Area and volume', 'Diện tích và thể tích')
theory += BOX('mint', ('Formulas (base edge \\(a\\))', 'Công thức (cạnh đáy \\(a\\))'),
  T(r'\(S_{xq}=p\cdot d=2a\cdot d\); \(S_{tp}=S_{xq}+a^2\); \(V=\dfrac{1}{3}a^2\cdot h\).', r'\(S_{xq}=p\cdot d=2a\cdot d\); \(S_{tp}=S_{xq}+a^2\); \(V=\dfrac{1}{3}a^2\cdot h\).'),
  T(r'\(SO\), \(OM=\dfrac{a}{2}\) and \(SM\) form a right triangle: \(d^2=h^2+\left(\dfrac{a}{2}\right)^2\).', r'\(SO\), \(OM=\dfrac{a}{2}\) và \(SM\) tạo thành tam giác vuông: \(d^2=h^2+\left(\dfrac{a}{2}\right)^2\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Counting', 'Đếm các yếu tố'),
  T(r'How many vertices, edges, faces and lateral faces does a regular quadrilateral pyramid have?', r'Hình chóp tứ giác đều có bao nhiêu đỉnh, cạnh, mặt, mặt bên?'),
  ('Look at the figure.', 'Quan sát hình vẽ.'),
  [T(r'5 vertices, 8 edges, 5 faces, 4 lateral faces.', r'5 đỉnh, 8 cạnh, 5 mặt, 4 mặt bên.')], T(r'5; 8; 5; 4.', r'5; 8; 5; 4.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Volume', 'Thể tích'),
  T(r'A regular quadrilateral pyramid has base edge 8 cm and height 6 cm. Find its volume.', r'Hình chóp tứ giác đều có cạnh đáy 8 cm, chiều cao 6 cm. Tính thể tích.'),
  (r'Base area \(a^2\).', r'Diện tích đáy \(a^2\).'),
  [T(r'\(V=\dfrac{1}{3}\cdot 8^2\cdot 6=128\) cm³.', r'\(V=\dfrac{1}{3}\cdot 8^2\cdot 6=128\) cm³.')], T(r'128 cm³.', r'128 cm³.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Slant height from the area', 'Tìm trung đoạn'),
  T(r'A regular quadrilateral pyramid has lateral area 96 cm² and base edge 8 cm. Find its slant height and total surface area.', r'Hình chóp tứ giác đều có diện tích xung quanh 96 cm², cạnh đáy 8 cm. Tính trung đoạn và diện tích toàn phần.'),
  (r'\(p=2a\).', r'\(p=2a\).'),
  [T(r'\(p=16\) cm; \(d=96:16=6\) cm; \(S_{tp}=96+64=160\) cm².', r'\(p=16\) cm; \(d=96:16=6\) cm; \(S_{tp}=96+64=160\) cm².')], T(r'6 cm; 160 cm².', r'6 cm; 160 cm².'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('From height to slant height', 'Từ chiều cao tính trung đoạn'),
  T(r'A regular quadrilateral pyramid has base edge 6 cm and height 4 cm. Find its slant height and lateral area.', r'Hình chóp tứ giác đều có cạnh đáy 6 cm, chiều cao 4 cm. Tính trung đoạn và diện tích xung quanh.'),
  (r'Right triangle \(SOM\) with \(OM=3\).', r'Tam giác vuông \(SOM\) có \(OM=3\).'),
  [T(r'\(d^2=4^2+3^2=25\Rightarrow d=5\) cm; \(S_{xq}=2\cdot 6\cdot 5=60\) cm².', r'\(d^2=4^2+3^2=25\Rightarrow d=5\) cm; \(S_{xq}=2\cdot 6\cdot 5=60\) cm².')], T(r'5 cm; 60 cm².', r'5 cm; 60 cm².'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Pyramid Design Challenge', 'Thiết kế hộp quà hình chóp'),
  T(r'Two gift boxes are regular square pyramids. Design A: base edge 6 cm, height 4 cm (slant height 5 cm). Design B: base edge 8 cm, height 3 cm (slant height 5 cm). Compare their volumes and the card needed (total surface area).', r'Hai hộp quà có dạng hình chóp tứ giác đều. Phương án A: cạnh đáy 6 cm, cao 4 cm (trung đoạn 5 cm). Phương án B: cạnh đáy 8 cm, cao 3 cm (trung đoạn 5 cm). So sánh thể tích và lượng bìa cần dùng (diện tích toàn phần).'),
  ('Compute both, then compare.', 'Tính cho cả hai rồi so sánh.'),
  [T(r'\(V_A=\dfrac{1}{3}\cdot 36\cdot 4=48\), \(V_B=\dfrac{1}{3}\cdot 64\cdot 3=64\) (cm³).', r'\(V_A=\dfrac{1}{3}\cdot 36\cdot 4=48\), \(V_B=\dfrac{1}{3}\cdot 64\cdot 3=64\) (cm³).'),
   T(r'\(S_A=2\cdot 6\cdot 5+36=96\), \(S_B=2\cdot 8\cdot 5+64=144\) (cm²).', r'\(S_A=2\cdot 6\cdot 5+36=96\), \(S_B=2\cdot 8\cdot 5+64=144\) (cm²).')],
  T(r'B holds more (64 cm³ > 48 cm³) but needs more card (144 cm² > 96 cm²).', r'B chứa được nhiều hơn (64 cm³ > 48 cm³) nhưng tốn bìa hơn (144 cm² > 96 cm²).'))

_SETS = sp_g8i.BANK(sp_g8i.L39_GROUPS, start=1, seeds=(8391, 8392, 8393))
practice = LEVEL_PRACTICE(sp_g8i.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>\(S_{xq}=4a\cdot d\)</b> is wrong: use the semiperimeter \(2a\).', r'<b>\(S_{xq}=4a\cdot d\)</b> là sai: phải dùng nửa chu vi \(2a\).'),
 (r'<b>Forgetting the base</b> in the total surface area.', r'<b>Quên mặt đáy</b> khi tính diện tích toàn phần.'),
 (r'<b>Using the full base edge</b> in \(d^2=h^2+\left(\dfrac{a}{2}\right)^2\).', r'<b>Dùng nguyên cạnh đáy</b> trong \(d^2=h^2+\left(\dfrac{a}{2}\right)^2\).'),
 (r'<b>Doubling \(a\) and \(h\)</b> multiplies the volume by 8, not by 2.', r'<b>Gấp đôi \(a\) và \(h\)</b> thì thể tích tăng 8 lần, không phải 2 lần.')]
summary = [
 (r'Regular quadrilateral pyramid: square base, equal lateral edges; 5 vertices, 8 edges, 5 faces.', r'Hình chóp tứ giác đều: đáy hình vuông, các cạnh bên bằng nhau; 5 đỉnh, 8 cạnh, 5 mặt.'),
 (r'\(S_{xq}=2a\cdot d\); \(S_{tp}=2a\cdot d+a^2\); \(V=\dfrac{1}{3}a^2 h\).', r'\(S_{xq}=2a\cdot d\); \(S_{tp}=2a\cdot d+a^2\); \(V=\dfrac{1}{3}a^2 h\).'),
 (r'\(d^2=h^2+\left(\dfrac{a}{2}\right)^2\).', r'\(d^2=h^2+\left(\dfrac{a}{2}\right)^2\).'),
 (r'Key English: regular quadrilateral pyramid (regular square pyramid), square base, total surface area, net.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hình chóp tứ giác đều]], [[đáy hình vuông]], [[diện tích toàn phần|diện tích toàn phần (hình chóp)]], [[hình khai triển|hình khai triển (hình chóp)]].')]
checks = [
 (r'I can name the parts of a regular quadrilateral pyramid.', r'Em gọi tên được các yếu tố của hình chóp tứ giác đều.'),
 (r'I can compute \(S_{xq}\), \(S_{tp}\) and \(V\).', r'Em tính được \(S_{xq}\), \(S_{tp}\) và \(V\).'),
 (r'I can compare pyramid designs.', r'Em so sánh được các phương án thiết kế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Regular Quadrilateral Pyramids', title_vi='Hình chóp tứ giác đều', topic=TOPIC,
       folder='pyramids', file='square-pyramids', catalog_title_vi='Hình chóp tứ giác đều',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Regular quadrilateral (square) pyramids: parts, lateral and total area, volume; design challenge.', level='Basic', minutes=45,
       description_vi='Bài 39 – Hình chóp tứ giác đều: các yếu tố, diện tích xung quanh, toàn phần, thể tích; thiết kế hộp quà.',
       tags_vi=['hình chóp tứ giác đều', 'thể tích'],
       prerequisites=['g8-pyramids-01'], tags=['square pyramid', 'surface area', 'volume'], order=390)
