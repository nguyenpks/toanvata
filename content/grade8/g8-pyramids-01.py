# -*- coding: utf-8 -*-
"""Nội dung bài g8-pyramids-01 = Toán 8 KNTT, Bài 38: Hình chóp tam giác đều – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 10 – Lesson 38 (tr. 142–144). Q4: "trung đoạn (hình chóp đều)" = slant height (of a pyramid).
Q7: không dùng căn – diện tích đáy tam giác đều cho sẵn (làm tròn)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8i
from sp_g8b import FIGT
from mb_solids import FILL

LID = 'g8-pyramids-01'
CH = 'Một số hình khối trong thực tiễn'
TOPIC = ('Solid Shapes in Everyday Life', CH)
ensure_vocab([
 ('g8-reg-tri-pyr', 'regular triangular pyramid', 'hình chóp tam giác đều', CH, 'S.ABC is a regular triangular pyramid.', ''),
 ('g8-apex', 'apex', 'đỉnh (hình chóp)', CH, 'S is the apex of the pyramid.', ''),
 ('g8-base-edge', 'base edge', 'cạnh đáy (hình chóp)', CH, 'AB, BC and CA are base edges.', ''),
 ('g8-lat-edge', 'lateral edge', 'cạnh bên (hình chóp)', CH, 'SA, SB and SC are lateral edges.', ''),
 ('g8-lat-face', 'lateral face', 'mặt bên (hình chóp)', CH, 'SAB is a lateral face.', ''),
 ('g8-pyr-height', 'height (of a pyramid)', 'đường cao (hình chóp)', CH, 'SH is the height of the pyramid.', ''),
 ('g8-slant', 'slant height (of a pyramid)', 'trung đoạn (hình chóp đều)', CH, 'SM is a slant height.', '\\(d\\)'),
 ('g8-lat-area', 'lateral area', 'diện tích xung quanh (hình chóp)', CH, 'The lateral area is the semiperimeter of the base times the slant height.', '\\(S_{xq}=p\\cdot d\\)'),
 ('g8-base-area', 'base area', 'diện tích đáy', CH, 'The base area is 15.6 cm².', '\\(S\\)'),
 ('g8-pyr-volume', 'volume (of a pyramid)', 'thể tích (hình chóp)', CH, 'The volume is one third of the base area times the height.', '\\(V=\\dfrac{1}{3}S\\cdot h\\)'),
])
load_vocab()

P3 = {'A': (-2.49, 0.218, 0.0), 'B': (1.057, -2.266, 0.0), 'C': (1.434, 2.048, 0.0), 'S': (0.0, 0.0, 3.6), 'H': (0.0, 0.0, 0.0), 'M': (1.2455, -0.109, 0.0)}
CFG = {'solid': ['S', 'A', 'B', 'C'], 'points': P3, 'segments': [['S', 'H'], ['S', 'M', {'color': '#c2410c', 'width': 3.6}], ['H', 'M']],
       'polygons': [FILL('ABC', '#86e0bd', .35)], 'right': [['S', 'H', 'M'], ['S', 'M', 'C']], 'px': 320}
FIG1 = GEO3D(CFG, cap=('Regular triangular pyramid \\(S.ABC\\): height \\(SH\\) (\\(H\\) is the centroid of \\(ABC\\)), slant height \\(SM\\) (\\(M\\) is the midpoint of \\(BC\\)).', 'Hình chóp tam giác đều \\(S.ABC\\): đường cao \\(SH\\) (\\(H\\) là trọng tâm tam giác \\(ABC\\)), trung đoạn \\(SM\\) (\\(M\\) là trung điểm \\(BC\\)).'),
             alt=('Regular triangular pyramid S.ABC with height SH and slant height SM', ''), height=320)
NET = FIGT({'D': (0, 0), 'E': (4, 0), 'F': (2, 3.464), 'A': (2, 0), 'B': (3, 1.732), 'C': (1, 1.732)},
           segs=[('D', 'E'), ('E', 'F'), ('F', 'D')], dash=[('A', 'B'), ('B', 'C'), ('C', 'A')], px=260,
           cap=('Net: fold along the midlines \\(AB, BC, CA\\); \\(D, E, F\\) meet at the apex.', 'Hình khai triển: gấp theo các đường trung bình \\(AB, BC, CA\\); \\(D, E, F\\) chập lại thành đỉnh.'))
from fractions import Fraction as F
assert F(3 * 10, 2) * 12 == 180 and F(43.3 * 12 / 3).limit_denominator(10) == F(1732, 10) and 13 ** 2 - 5 ** 2 == 12 ** 2

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Pythagorean theorem (Lesson 35); prisms (grade 7)', 'định lí Pythagore (Bài 35); hình lăng trụ đứng (lớp 7)'))
goals = [
 (r'recognize the apex, base, edges, lateral faces, height and slant height of a regular triangular pyramid;', r'nhận biết [[đỉnh|đỉnh (hình chóp)]], đáy, [[cạnh đáy|cạnh đáy (hình chóp)]], [[cạnh bên|cạnh bên (hình chóp)]], [[mặt bên|mặt bên (hình chóp)]], [[đường cao|đường cao (hình chóp)]], [[trung đoạn|trung đoạn (hình chóp đều)]] của [[hình chóp tam giác đều]];'),
 (r'compute the lateral area \(S_{xq}=p\cdot d\) and the volume \(V=\dfrac{1}{3}S\cdot h\);', r'tính [[diện tích xung quanh|diện tích xung quanh (hình chóp)]] \(S_{xq}=p\cdot d\) và [[thể tích|thể tích (hình chóp)]] \(V=\dfrac{1}{3}S\cdot h\);'),
 (r'solve real problems: folding paper pyramids, lamps, paperweights.', r'giải bài toán thực tế: gấp hình chóp bằng giấy, đèn trang trí, chặn giấy.')]
vocab = [
 (r'<b>regular triangular pyramid</b> – the base is an equilateral triangle, the lateral edges are equal.', r'[[Hình chóp tam giác đều]] – đáy là tam giác đều, các cạnh bên bằng nhau.'),
 (r'<b>apex</b> \(S\); <b>base edges</b> \(AB, BC, CA\); <b>lateral edges</b> \(SA, SB, SC\); <b>lateral faces</b> \(SAB, SBC, SCA\).', r'[[Đỉnh|đỉnh (hình chóp)]] \(S\); [[cạnh đáy|cạnh đáy (hình chóp)]] \(AB, BC, CA\); [[cạnh bên|cạnh bên (hình chóp)]] \(SA, SB, SC\); [[mặt bên|mặt bên (hình chóp)]] \(SAB, SBC, SCA\).'),
 (r'<b>height</b> \(SH\) – \(H\) is the centroid of the base; <b>slant height</b> \(d\) – the altitude of a lateral face from the apex.', r'[[Đường cao|đường cao (hình chóp)]] \(SH\) – \(H\) là trọng tâm đáy; [[trung đoạn|trung đoạn (hình chóp đều)]] \(d\) – đường cao kẻ từ đỉnh của mặt bên.'),
 (r'<b>lateral area</b>, <b>base area</b>, <b>volume</b>, <b>semiperimeter</b> \(p\).', r'[[Diện tích xung quanh|diện tích xung quanh (hình chóp)]], [[diện tích đáy]], [[thể tích|thể tích (hình chóp)]], [[nửa chu vi]] \(p\).')]
phrases = [
 (r'<b>The lateral area equals the semiperimeter of the base times the slant height.</b>', r'Diện tích xung quanh bằng nửa chu vi đáy nhân với trung đoạn.'),
 (r'<b>The volume of a pyramid is one third of the base area times the height.</b>', r'Thể tích hình chóp bằng một phần ba diện tích đáy nhân với chiều cao.'),
 (r'<b>The lateral faces are congruent isosceles triangles.</b>', r'Các mặt bên là những tam giác cân bằng nhau.')]
review = (T(r'<b>Grade 7.</b> Prism: \(S_{xq}=C\cdot h\), \(V=S\cdot h\). <b>Lesson 35.</b> In a right triangle, \(c^2=a^2+b^2\).', r'<b>Lớp 7.</b> Lăng trụ đứng: \(S_{xq}=C\cdot h\), \(V=S\cdot h\). <b>Bài 35.</b> Trong tam giác vuông, \(c^2=a^2+b^2\).'))

theory = '<h3>38.1 %s</h3>' % TI('Regular triangular pyramids', 'Hình chóp tam giác đều')
theory += BOX('blue', ('Elements', 'Các yếu tố'),
  T(r'A regular triangular pyramid \(S.ABC\) has an equilateral base \(ABC\) and equal lateral edges \(SA=SB=SC\). Its three lateral faces are congruent isosceles triangles.', r'Hình chóp tam giác đều \(S.ABC\) có đáy \(ABC\) là tam giác đều, các cạnh bên bằng nhau \(SA=SB=SC\). Ba mặt bên là các tam giác cân bằng nhau.'), FIG1,
  T(r'\(SH\) is the height (\(H\) is the centroid of the base). \(M\) is the midpoint of \(BC\); \(SM\perp BC\) and \(SM\) is the slant height. A regular triangular pyramid has 4 vertices, 6 edges and 4 faces.', r'\(SH\) là đường cao (\(H\) là trọng tâm đáy). \(M\) là trung điểm \(BC\); \(SM\perp BC\), \(SM\) là trung đoạn. Hình chóp tam giác đều có 4 đỉnh, 6 cạnh, 4 mặt.'), NET)
theory += '<h3>38.2 %s</h3>' % TI('Lateral area and volume', 'Diện tích xung quanh và thể tích')
theory += BOX('mint', ('Formulas', 'Công thức'),
  T(r'\(S_{xq}=p\cdot d\) (\(p\): semiperimeter of the base, \(d\): slant height). \(S_{tp}=S_{xq}+S_{\text{base}}\).', r'\(S_{xq}=p\cdot d\) (\(p\): nửa chu vi đáy, \(d\): trung đoạn). \(S_{tp}=S_{xq}+S_{\text{đáy}}\).'),
  T(r'\(V=\dfrac{1}{3}S\cdot h\) (\(S\): base area, \(h\): height).', r'\(V=\dfrac{1}{3}S\cdot h\) (\(S\): diện tích đáy, \(h\): chiều cao).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Name the parts', 'Gọi tên các yếu tố'),
  T(r'For the pyramid \(S.ABC\) in the figure, name the apex, the base, the lateral edges, the height and a slant height.', r'Với hình chóp \(S.ABC\) trong hình, hãy nêu đỉnh, mặt đáy, các cạnh bên, đường cao và một trung đoạn.'),
  ('Look at the figure in 38.1.', 'Xem hình ở mục 38.1.'),
  [T(r'Apex \(S\); base \(ABC\); lateral edges \(SA, SB, SC\); height \(SH\); slant height \(SM\).', r'Đỉnh \(S\); đáy \(ABC\); cạnh bên \(SA, SB, SC\); đường cao \(SH\); trung đoạn \(SM\).')],
  T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Lateral area', 'Diện tích xung quanh'),
  T(r'A regular triangular pyramid has base edge 10 cm and slant height 12 cm. Find its lateral area.', r'Hình chóp tam giác đều có cạnh đáy 10 cm, trung đoạn 12 cm. Tính diện tích xung quanh.'),
  ('Semiperimeter first.', 'Tính nửa chu vi đáy trước.'),
  [T(r'\(p=\dfrac{3\cdot 10}{2}=15\) cm; \(S_{xq}=15\cdot 12=180\) cm².', r'\(p=\dfrac{3\cdot 10}{2}=15\) cm; \(S_{xq}=15\cdot 12=180\) cm².')], T(r'180 cm².', r'180 cm².'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Volume', 'Thể tích'),
  T(r'A regular triangular pyramid has height 12 cm and base area about 43.3 cm². Find its volume.', r'Hình chóp tam giác đều có chiều cao 12 cm, diện tích đáy khoảng 43,3 cm². Tính thể tích.'),
  (r'\(V=\dfrac{1}{3}S\cdot h\).', r'\(V=\dfrac{1}{3}S\cdot h\).'),
  [T(r'\(V\approx\dfrac{1}{3}\cdot 43.3\cdot 12=173.2\) cm³.', r'\(V\approx\dfrac{1}{3}\cdot 43{,}3\cdot 12=173{,}2\) cm³.')], T(r'About 173.2 cm³.', r'Khoảng 173,2 cm³.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Slant height from the lateral edge', 'Tính trung đoạn từ cạnh bên'),
  T(r'A regular triangular pyramid has base edge 10 cm and lateral edge 13 cm. Find the slant height and the lateral area.', r'Hình chóp tam giác đều có cạnh đáy 10 cm, cạnh bên 13 cm. Tính trung đoạn và diện tích xung quanh.'),
  ('The slant height halves the base edge of the isosceles face.', 'Trung đoạn chia đôi cạnh đáy của mặt bên cân.'),
  [T(r'\(d^2=13^2-5^2=144\Rightarrow d=12\) cm.', r'\(d^2=13^2-5^2=144\Rightarrow d=12\) cm.'), T(r'\(S_{xq}=15\cdot 12=180\) cm².', r'\(S_{xq}=15\cdot 12=180\) cm².')],
  T(r'\(d=12\) cm, \(S_{xq}=180\) cm².', r'\(d=12\) cm, \(S_{xq}=180\) cm².'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A paper pyramid', 'Gấp hình chóp bằng giấy'),
  T(r'An equilateral paper triangle with side 20 cm is folded along its three midlines (see the net). Find the edges of the pyramid obtained. Its slant height is about 8.7 cm; find the lateral area.', r'Một tờ giấy hình tam giác đều cạnh 20 cm được gấp theo ba đường trung bình (xem hình khai triển). Tính các cạnh của hình chóp thu được. Trung đoạn khoảng 8,7 cm; tính diện tích xung quanh.'),
  ('Each midline is half a side.', 'Mỗi đường trung bình bằng nửa cạnh.'),
  [T(r'Every edge is 10 cm; \(p=15\) cm; \(S_{xq}\approx 15\cdot 8.7=130.5\) cm².', r'Mọi cạnh dài 10 cm; \(p=15\) cm; \(S_{xq}\approx 15\cdot 8{,}7=130{,}5\) cm².')],
  T(r'10 cm; about 130.5 cm².', r'10 cm; khoảng 130,5 cm².'))

_SETS = sp_g8i.BANK(sp_g8i.L38_GROUPS, start=1, seeds=(8381, 8382, 8383))
practice = LEVEL_PRACTICE(sp_g8i.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Using the perimeter instead of the semiperimeter:</b> \(S_{xq}=p\cdot d\) with \(p=\dfrac{\text{perimeter}}{2}\).', r'<b>Dùng chu vi thay cho nửa chu vi:</b> \(S_{xq}=p\cdot d\) với \(p=\dfrac{\text{chu vi}}{2}\).'),
 (r'<b>Forgetting \(\dfrac{1}{3}\)</b> in the volume formula.', r'<b>Quên \(\dfrac{1}{3}\)</b> trong công thức thể tích.'),
 (r'<b>Mixing up the height and the slant height:</b> \(SH\) is perpendicular to the base, \(SM\) to a base edge.', r'<b>Nhầm đường cao và trung đoạn:</b> \(SH\) vuông góc với đáy, \(SM\) vuông góc với cạnh đáy.'),
 (r'<b>Lateral faces are isosceles,</b> not necessarily equilateral.', r'<b>Mặt bên là tam giác cân,</b> không nhất thiết là tam giác đều.')]
summary = [
 (r'Regular triangular pyramid: equilateral base, equal lateral edges, 4 vertices, 6 edges, 4 faces.', r'Hình chóp tam giác đều: đáy tam giác đều, các cạnh bên bằng nhau; 4 đỉnh, 6 cạnh, 4 mặt.'),
 (r'\(S_{xq}=p\cdot d\); \(S_{tp}=S_{xq}+S_{\text{base}}\); \(V=\dfrac{1}{3}S\cdot h\).', r'\(S_{xq}=p\cdot d\); \(S_{tp}=S_{xq}+S_{\text{đáy}}\); \(V=\dfrac{1}{3}S\cdot h\).'),
 (r'Slant height from a lateral edge \(b\) and base edge \(a\): \(d^2=b^2-\left(\dfrac{a}{2}\right)^2\).', r'Trung đoạn từ cạnh bên \(b\) và cạnh đáy \(a\): \(d^2=b^2-\left(\dfrac{a}{2}\right)^2\).'),
 (r'Key English: regular triangular pyramid, apex, base edge, lateral edge, lateral face, height, slant height, lateral area, volume.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hình chóp tam giác đều]], [[đỉnh|đỉnh (hình chóp)]], [[cạnh đáy|cạnh đáy (hình chóp)]], [[cạnh bên|cạnh bên (hình chóp)]], [[mặt bên|mặt bên (hình chóp)]], [[trung đoạn|trung đoạn (hình chóp đều)]], [[diện tích xung quanh|diện tích xung quanh (hình chóp)]], [[thể tích|thể tích (hình chóp)]].')]
checks = [
 (r'I can name the parts of a regular triangular pyramid.', r'Em gọi tên được các yếu tố của hình chóp tam giác đều.'),
 (r'I can compute the lateral area and the volume.', r'Em tính được diện tích xung quanh và thể tích.'),
 (r'I can find the slant height with the Pythagorean theorem.', r'Em tính được trung đoạn bằng định lí Pythagore.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Regular Triangular Pyramids', title_vi='Hình chóp tam giác đều', topic=TOPIC,
       folder='pyramids', file='triangular-pyramids', catalog_title_vi='Hình chóp tam giác đều',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Regular triangular pyramids: parts, lateral area, volume.', level='Basic', minutes=45,
       description_vi='Bài 38 – Hình chóp tam giác đều: các yếu tố, diện tích xung quanh, thể tích.',
       tags_vi=['hình chóp tam giác đều', 'thể tích'],
       prerequisites=['g8-similar-03'], tags=['pyramid', 'lateral area', 'volume'], order=380)
