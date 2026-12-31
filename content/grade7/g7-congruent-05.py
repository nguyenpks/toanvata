# -*- coding: utf-8 -*-
"""Nội dung bài g7-congruent-05 = Toán 7 KNTT, Bài 16: Tam giác cân. Đường trung trực của đoạn thẳng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 4 – Lesson 16 (tr. 57–59); Part 2 – đoạn giáo án "Perpendicular bisector" (tr. 139)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-congruent-05'
CH = 'Tam giác bằng nhau'
TOPIC = ('Congruent Triangles', CH)
ensure_vocab([
 ('g7-isosceles', 'isosceles triangle', 'tam giác cân (lớp 7)', CH, 'An isosceles triangle has two equal sides.', ''),
 ('g7-base-angle', 'base angle', 'góc ở đáy', CH, 'The base angles of an isosceles triangle are equal.', ''),
 ('g7-vertex-angle', 'vertex angle', 'góc ở đỉnh (tam giác cân)', CH, 'The vertex angle is opposite the base.', ''),
 ('g7-equilateral', 'equilateral triangle', 'tam giác đều (lớp 7)', CH, 'Each angle of an equilateral triangle is 60°.', ''),
 ('g7-perp-bis', 'perpendicular bisector', 'đường trung trực của đoạn thẳng', CH, 'The perpendicular bisector passes through the midpoint at a right angle.', ''),
 ('g7-equidistant', 'equidistant', 'cách đều', CH, 'M is equidistant from A and B.', ''),
])
load_vocab()

FIG1 = GEO({'view': [-0.5, 4.9, -0.7, 3.4], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 4.4, 0, off=[8, -8]), pt('A', 2.2, 3.1, off=[0, 10]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), ang('C', 'B', 'A', label=False, radius=0.55), ang('A', 'C', 'B', label=False, radius=0.55)]},
  cap=('Isosceles triangle at \\(A\\): legs \\(AB=AC\\), base \\(BC\\), \\(\\widehat{B}=\\widehat{C}\\).', 'Tam giác \\(ABC\\) cân tại \\(A\\): cạnh bên \\(AB=AC\\), cạnh đáy \\(BC\\), \\(\\widehat{B}=\\widehat{C}\\).'),
  alt=('Isosceles triangle ABC', ''), height=240)
FIG2 = GEO({'view': [-0.6, 4.6, -1.3, 3.1], 'steps': [
  pt('A', 0, 0, off=[-10, -8]), pt('B', 4.0, 0, off=[8, -8]), pt('I', 2.0, 0, off=[8, -12]), pt('M', 2.0, 2.4, off=[10, 6]), hid('d1', 2.0, -1.2), hid('d2', 2.0, 3.0),
  seg('A', 'B'), line('d1', 'd2', strokeColor='#c2410c'), seg('M', 'A', dash=2), seg('M', 'B', dash=2), ang('B', 'I', 'M', radius=0.3), txt(2.25, 2.9, '$d$')]},
  cap=('\\(d\\) is the perpendicular bisector of \\(AB\\); \\(M\\in d\\Rightarrow MA=MB\\).', '\\(d\\) là đường trung trực của \\(AB\\); \\(M\\in d\\Rightarrow MA=MB\\).'),
  alt=('Perpendicular bisector of AB', ''), height=260)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 12–15', 'Bài 12–15'))
goals = [
 (r'recognize isosceles and equilateral triangles; use equal base angles;', r'nhận biết [[tam giác cân|tam giác cân (lớp 7)]], [[tam giác đều|tam giác đều (lớp 7)]]; dùng tính chất hai [[góc ở đáy]] bằng nhau;'),
 (r'recognize the perpendicular bisector of a segment;', r'nhận biết [[đường trung trực của đoạn thẳng]];'),
 (r'use: points on the perpendicular bisector are equidistant from the endpoints.', r'vận dụng: điểm thuộc đường trung trực thì [[cách đều]] hai đầu mút.')]
vocab = [
 (r'<b>isosceles triangle</b> – two equal sides (legs); <b>base</b>, <b>vertex angle</b>, <b>base angles</b>.', r'[[Tam giác cân|tam giác cân (lớp 7)]] – hai cạnh bên bằng nhau; cạnh đáy, [[góc ở đỉnh|góc ở đỉnh (tam giác cân)]], [[góc ở đáy]].'),
 (r'<b>equilateral triangle</b> – three equal sides, three \(60^\circ\) angles.', r'[[Tam giác đều|tam giác đều (lớp 7)]] – ba cạnh bằng nhau, ba góc \(60^\circ\).'),
 (r'<b>perpendicular bisector</b> – the line perpendicular to a segment at its midpoint.', r'[[Đường trung trực của đoạn thẳng]] – đường thẳng vuông góc với đoạn thẳng tại trung điểm.'),
 (r'<b>equidistant</b> – at the same distance.', r'[[Cách đều]].')]
phrases = [
 (r'<b>The base angles of an isosceles triangle are equal.</b>', r'Hai góc ở đáy của tam giác cân bằng nhau.'),
 (r'<b>Any point on the perpendicular bisector is equidistant from the endpoints.</b>', r'Mọi điểm trên đường trung trực đều cách đều hai đầu mút.')]
review = (T(r'<b>Lesson 15.</b> HL: right triangles with equal hypotenuses and a pair of equal legs are congruent.', r'<b>Bài 15.</b> Hai tam giác vuông có cạnh huyền và một cạnh góc vuông bằng nhau thì bằng nhau.'))

theory = '<h3>16.1 %s</h3>' % TI('Isosceles triangles', 'Tam giác cân')
theory += BOX('blue', ('Definition and properties', 'Định nghĩa và tính chất'), FIG1,
  T(r'An isosceles triangle has two equal sides. In an isosceles triangle the two base angles are equal; conversely, a triangle with two equal angles is isosceles. An equilateral triangle has three equal sides and three \(60^\circ\) angles.', r'Tam giác cân là tam giác có hai cạnh bằng nhau. Trong tam giác cân, hai góc ở đáy bằng nhau; ngược lại, tam giác có hai góc bằng nhau là tam giác cân. Tam giác đều có ba cạnh bằng nhau và ba góc bằng \(60^\circ\).'))
theory += '<h3>16.2 %s</h3>' % TI('Perpendicular bisectors', 'Đường trung trực của đoạn thẳng')
theory += BOX('mint', ('Definition and property', 'Định nghĩa và tính chất'), FIG2,
  T(r'The perpendicular bisector of \(AB\) is the line perpendicular to \(AB\) at its midpoint. A point on it is equidistant from \(A\) and \(B\); conversely, a point equidistant from \(A\) and \(B\) lies on it.', r'Đường trung trực của đoạn \(AB\) là đường thẳng vuông góc với \(AB\) tại trung điểm của nó. Điểm nằm trên đường trung trực thì cách đều \(A\) và \(B\); ngược lại, điểm cách đều \(A\) và \(B\) thì nằm trên đường trung trực.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Base angles', 'Góc ở đáy'),
  T(r'\(\triangle ABC\) is isosceles at \(A\) with \(\widehat{A}=40^\circ\). Find \(\widehat{B}\) and \(\widehat{C}\).', r'Tam giác \(ABC\) cân tại \(A\), \(\widehat{A}=40^\circ\). Tính \(\widehat{B}\), \(\widehat{C}\).'),
  ('Equal base angles.', 'Hai góc ở đáy bằng nhau.'),
  [T(r'\(\widehat{B}=\widehat{C}=(180^\circ-40^\circ):2=70^\circ\).', r'\(\widehat{B}=\widehat{C}=(180^\circ-40^\circ):2=70^\circ\).')], T(r'\(70^\circ\).', r'\(70^\circ\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Vertex angle', 'Góc ở đỉnh'),
  T(r'An isosceles triangle has base angles of \(65^\circ\). Find its vertex angle.', r'Tam giác cân có góc ở đáy bằng \(65^\circ\). Tính góc ở đỉnh.'),
  ('\\(180^\\circ-2\\cdot 65^\\circ\\).', '\\(180^\\circ-2\\cdot 65^\\circ\\).'),
  [T(r'\(180^\circ-130^\circ=50^\circ\).', r'\(180^\circ-130^\circ=50^\circ\).')], T(r'\(50^\circ\).', r'\(50^\circ\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Is it isosceles?', 'Có là tam giác cân?'),
  T(r'\(\triangle MNP\) has \(\widehat{N}=50^\circ\), \(\widehat{P}=80^\circ\). Is it isosceles?', r'Tam giác \(MNP\) có \(\widehat{N}=50^\circ\), \(\widehat{P}=80^\circ\). Có là tam giác cân không?'),
  ('Find \\(\\widehat{M}\\).', 'Tính \\(\\widehat{M}\\).'),
  [T(r'\(\widehat{M}=50^\circ=\widehat{N}\): isosceles at \(P\) (\(PM=PN\)).', r'\(\widehat{M}=50^\circ=\widehat{N}\): tam giác cân tại \(P\) (\(PM=PN\)).')], T(r'Yes.', r'Có.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Perpendicular bisector', 'Đường trung trực'),
  T(r'\(d\) is the perpendicular bisector of \(AB=8\) cm, cutting \(AB\) at \(I\). \(M\in d\), \(MA=5\) cm. Find \(IA\) and \(MB\).', r'\(d\) là đường trung trực của đoạn \(AB=8\) cm, cắt \(AB\) tại \(I\). \(M\in d\), \(MA=5\) cm. Tính \(IA\) và \(MB\).'),
  ('Midpoint; equidistant.', 'Trung điểm; cách đều.'),
  [T(r'\(IA=4\) cm; \(MB=MA=5\) cm.', r'\(IA=4\) cm; \(MB=MA=5\) cm.')], T(r'4 cm; 5 cm.', r'4 cm; 5 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A water tank', 'Đặt bể nước'),
  T(r'Two houses \(A\) and \(B\) are on the same side of a straight road. Where on the road should a water tank be placed so that it is equidistant from both houses?', r'Hai nhà \(A\) và \(B\) nằm cùng phía một con đường thẳng. Đặt bể nước ở đâu trên đường để cách đều hai nhà?'),
  ('Equidistant ⇒ perpendicular bisector.', 'Cách đều ⇒ đường trung trực.'),
  [T(r'At the point where the perpendicular bisector of \(AB\) meets the road.', r'Tại giao điểm của đường trung trực của \(AB\) với con đường.')], T(r'See above.', r'Như trên.'))

_SETS = sp_g7b.BANK(sp_g7b.L16_GROUPS, start=1, seeds=(7161, 7162, 7163))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong base angles:</b> the base angles are at the ends of the base, not at the vertex.', r'<b>Nhầm góc ở đáy:</b> góc ở đáy nằm ở hai đầu cạnh đáy, không phải ở đỉnh.'),
 (r'<b>A perpendicular line not through the midpoint</b> is not the perpendicular bisector.', r'<b>Đường vuông góc không đi qua trung điểm</b> thì không phải đường trung trực.'),
 (r'<b>Isosceles ≠ equilateral</b> in general.', r'<b>Tam giác cân chưa chắc là tam giác đều.</b>')]
summary = [
 (r'Isosceles: base angles equal; \(\widehat{B}=\widehat{C}=\dfrac{180^\circ-\widehat{A}}{2}\). Equilateral: three \(60^\circ\) angles.', r'Tam giác cân: hai góc ở đáy bằng nhau; \(\widehat{B}=\widehat{C}=\dfrac{180^\circ-\widehat{A}}{2}\). Tam giác đều: ba góc \(60^\circ\).'),
 (r'Perpendicular bisector: \(\perp\) at the midpoint; its points are equidistant from the endpoints.', r'Đường trung trực: vuông góc tại trung điểm; mọi điểm trên đó cách đều hai đầu mút.'),
 (r'Key English: isosceles, equilateral, base angle, vertex angle, perpendicular bisector, equidistant.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tam giác cân|tam giác cân (lớp 7)]], [[tam giác đều|tam giác đều (lớp 7)]], [[góc ở đáy]], [[góc ở đỉnh|góc ở đỉnh (tam giác cân)]], [[đường trung trực của đoạn thẳng]], [[cách đều]].')]
checks = [
 (r'I can calculate angles in isosceles triangles.', r'Em tính được góc trong tam giác cân.'),
 (r'I can recognize the perpendicular bisector.', r'Em nhận biết được đường trung trực của đoạn thẳng.'),
 (r'I can use the equidistance property.', r'Em vận dụng được tính chất cách đều.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Isosceles Triangles. Perpendicular Bisectors', title_vi='Tam giác cân. Đường trung trực của đoạn thẳng', topic=TOPIC,
       folder='congruent-triangles', file='isosceles-perpendicular-bisector', catalog_title_vi='Tam giác cân. Đường trung trực của đoạn thẳng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Isosceles and equilateral triangles; perpendicular bisector of a segment.', level='Basic', minutes=45,
       description_vi='Bài 16 – Tam giác cân, tam giác đều; đường trung trực của đoạn thẳng.',
       tags_vi=['tam giác cân', 'đường trung trực'],
       prerequisites=['g7-congruent-04'], tags=['isosceles', 'perpendicular bisector'], order=160)
