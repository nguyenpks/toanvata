# -*- coding: utf-8 -*-
"""Nội dung bài g7-parallel-01 = Toán 7 KNTT, Bài 8: Góc ở vị trí đặc biệt. Tia phân giác của một góc – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 3 – Lesson 8 (tr. 28–30); Part 2 – đoạn giáo án "Vertical angles" (tr. 138)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-parallel-01'
CH = 'Góc và đường thẳng song song'
TOPIC = ('Angles and Parallel Lines', CH)
ensure_vocab([
 ('g7-adjacent', 'adjacent angles', 'hai góc kề nhau', CH, 'Adjacent angles share a vertex and a side.', ''),
 ('g7-linear-pair', 'linear pair (adjacent supplementary angles)', 'hai góc kề bù', CH, 'A linear pair adds up to 180°.', ''),
 ('g7-supp', 'supplementary angles', 'hai góc bù nhau', CH, 'Two supplementary angles add up to 180°.', ''),
 ('g7-vertical', 'vertical angles', 'hai góc đối đỉnh', CH, 'Vertical angles are equal.', ''),
 ('g7-opp-rays', 'opposite rays', 'hai tia đối nhau', CH, 'Ox and Ox′ are opposite rays.', ''),
 ('g7-bisector', 'angle bisector', 'tia phân giác của một góc', CH, 'Ot is the bisector of angle xOy.', ''),
])
load_vocab()

FIG1 = GEO({'view': [-3.2, 3.2, -2.0, 2.0], 'steps': [
  pt('O', 0, 0, off=[12, -8]), hid('x', 2.8, 1.0), hid('x1', -2.8, -1.0), hid('y', -1.3, 1.8), hid('y1', 1.3, -1.8),
  line('x', 'x1'), line('y', 'y1'), ang('x', 'O', 'y', label='1', radius=0.55), ang('x1', 'O', 'y1', label='3', radius=0.55), ang('y', 'O', 'x1', label='2', radius=0.45),
  txt(2.95, 1.25, '$x$'), txt(-2.95, -1.25, "$x'$"), txt(-1.5, 1.85, '$y$'), txt(1.55, -1.85, "$y'$")]},
  cap=('\\(\\widehat{O_1}\\) and \\(\\widehat{O_3}\\) are vertical angles; \\(\\widehat{O_1}\\) and \\(\\widehat{O_2}\\) form a linear pair.', '\\(\\widehat{O_1}\\) và \\(\\widehat{O_3}\\) là hai góc đối đỉnh; \\(\\widehat{O_1}\\) và \\(\\widehat{O_2}\\) là hai góc kề bù.'),
  alt=('Two intersecting lines and the angles they form', ''), height=300)
FIG2 = GEO({'view': [-0.4, 4.2, -0.4, 3.2], 'steps': [
  pt('O', 0, 0, off=[-8, -8]), hid('x', 4.0, 0), hid('y', 1.5, 2.9), hid('t', 3.6, 1.65),
  seg('O', 'x'), seg('O', 'y'), seg('O', 't', strokeColor='#c2410c'), ang('x', 'O', 't', label=False, radius=0.9), ang('t', 'O', 'y', label=False, radius=1.1),
  txt(4.1, -0.25, '$x$'), txt(1.55, 3.05, '$y$'), txt(3.75, 1.9, '$t$')]},
  cap=('\\(Ot\\) is the bisector of \\(\\widehat{xOy}\\): \\(\\widehat{xOt}=\\widehat{tOy}=\\dfrac{1}{2}\\widehat{xOy}\\).', '\\(Ot\\) là tia phân giác của \\(\\widehat{xOy}\\): \\(\\widehat{xOt}=\\widehat{tOy}=\\dfrac{1}{2}\\widehat{xOy}\\).'),
  alt=('The bisector Ot of angle xOy', ''), height=260)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('angles (grade 6)', 'góc (lớp 6)'))
goals = [
 (r'recognize adjacent angles, linear pairs (adjacent supplementary angles) and vertical angles;', r'nhận biết [[hai góc kề nhau]], [[hai góc kề bù]], [[hai góc đối đỉnh]];'),
 (r'use: a linear pair adds up to \(180^\circ\); vertical angles are equal;', r'vận dụng: hai góc kề bù có tổng \(180^\circ\); hai góc đối đỉnh bằng nhau;'),
 (r'recognize and use the bisector of an angle.', r'nhận biết và vận dụng [[tia phân giác của một góc]].')]
vocab = [
 (r'<b>adjacent angles</b> – a common vertex and a common side, on opposite sides of it.', r'[[Hai góc kề nhau]] – chung đỉnh, chung một cạnh, nằm về hai phía của cạnh chung.'),
 (r'<b>linear pair</b> – adjacent angles whose other sides are <b>opposite rays</b>; they are <b>supplementary</b>.', r'[[Hai góc kề bù]] – hai góc kề nhau có hai cạnh còn lại là [[hai tia đối nhau]]; chúng là [[hai góc bù nhau]].'),
 (r'<b>vertical angles</b> – each side of one angle is the opposite ray of a side of the other.', r'[[Hai góc đối đỉnh]] – mỗi cạnh của góc này là tia đối của một cạnh của góc kia.'),
 (r'<b>angle bisector</b> – the ray that divides an angle into two equal angles.', r'[[Tia phân giác của một góc]] – tia chia góc thành hai góc bằng nhau.')]
phrases = [
 (r'<b>\(\widehat{O_1}\) and \(\widehat{O_2}\) form a linear pair, so they add up to \(180^\circ\).</b>', r'\(\widehat{O_1}\) và \(\widehat{O_2}\) là hai góc kề bù nên có tổng \(180^\circ\).'),
 (r'<b>Vertical angles are equal.</b>', r'Hai góc đối đỉnh thì bằng nhau.'),
 (r'<b>\(Ot\) bisects \(\widehat{xOy}\).</b>', r'\(Ot\) là tia phân giác của \(\widehat{xOy}\).')]
review = (T(r'<b>Grade 6.</b> Straight angle \(180^\circ\), right angle \(90^\circ\); acute and obtuse angles.', r'<b>Lớp 6.</b> Góc bẹt \(180^\circ\), góc vuông \(90^\circ\); góc nhọn, góc tù.'))

theory = '<h3>8.1 %s</h3>' % TI('Special angle pairs', 'Hai góc kề bù. Hai góc đối đỉnh')
theory += BOX('blue', ('Definitions and properties', 'Định nghĩa và tính chất'), FIG1,
  T(r'Two angles that form a <b>linear pair</b> add up to \(180^\circ\): \(\widehat{O_1}+\widehat{O_2}=180^\circ\).', r'Hai góc <b>kề bù</b> có tổng số đo bằng \(180^\circ\): \(\widehat{O_1}+\widehat{O_2}=180^\circ\).'),
  T(r'<b>Vertical angles are equal:</b> \(\widehat{O_1}=\widehat{O_3}\) (both are supplementary to \(\widehat{O_2}\)).', r'<b>Hai góc đối đỉnh thì bằng nhau:</b> \(\widehat{O_1}=\widehat{O_3}\) (cùng bù với \(\widehat{O_2}\)).'))
theory += '<h3>8.2 %s</h3>' % TI('Angle bisectors', 'Tia phân giác của một góc')
theory += BOX('mint', ('Definition', 'Định nghĩa'), FIG2,
  T(r'The bisector of \(\widehat{xOy}\) is a ray \(Ot\) inside the angle with \(\widehat{xOt}=\widehat{tOy}\). The line containing it is the angle’s bisector line.', r'Tia phân giác của \(\widehat{xOy}\) là tia \(Ot\) nằm giữa hai cạnh \(Ox, Oy\) và \(\widehat{xOt}=\widehat{tOy}\). Đường thẳng chứa tia phân giác là đường phân giác của góc.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Name the pairs', 'Gọi tên các cặp góc'),
  T(r'In the figure of 8.1, name two pairs of vertical angles and two linear pairs.', r'Trong hình ở mục 8.1, kể tên hai cặp góc đối đỉnh và hai cặp góc kề bù.'),
  ('Look at opposite rays.', 'Quan sát các tia đối nhau.'),
  [T(r'Vertical: \(\widehat{xOy}\) and \(\widehat{x^{\prime}Oy^{\prime}}\); \(\widehat{yOx^{\prime}}\) and \(\widehat{y^{\prime}Ox}\). Linear pairs: \(\widehat{xOy}\) and \(\widehat{yOx^{\prime}}\); \(\widehat{yOx^{\prime}}\) and \(\widehat{x^{\prime}Oy^{\prime}}\).', r'Đối đỉnh: \(\widehat{xOy}\) và \(\widehat{x^{\prime}Oy^{\prime}}\); \(\widehat{yOx^{\prime}}\) và \(\widehat{y^{\prime}Ox}\). Kề bù: \(\widehat{xOy}\) và \(\widehat{yOx^{\prime}}\); \(\widehat{yOx^{\prime}}\) và \(\widehat{x^{\prime}Oy^{\prime}}\).')],
  T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Four angles', 'Bốn góc'),
  T(r'Lines \(xx^{\prime}\) and \(yy^{\prime}\) intersect at \(O\) and \(\widehat{xOy}=48^\circ\). Find the other three angles.', r'Hai đường thẳng \(xx^{\prime}\), \(yy^{\prime}\) cắt nhau tại \(O\), \(\widehat{xOy}=48^\circ\). Tính ba góc còn lại.'),
  ('Linear pair, then vertical angles.', 'Dùng kề bù rồi đối đỉnh.'),
  [T(r'\(\widehat{yOx^{\prime}}=180^\circ-48^\circ=132^\circ\); \(\widehat{x^{\prime}Oy^{\prime}}=48^\circ\), \(\widehat{y^{\prime}Ox}=132^\circ\) (vertical angles).', r'\(\widehat{yOx^{\prime}}=180^\circ-48^\circ=132^\circ\); \(\widehat{x^{\prime}Oy^{\prime}}=48^\circ\), \(\widehat{y^{\prime}Ox}=132^\circ\) (đối đỉnh).')],
  T(r'\(132^\circ, 48^\circ, 132^\circ\).', r'\(132^\circ, 48^\circ, 132^\circ\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Bisector', 'Tia phân giác'),
  T(r'\(Ot\) is the bisector of \(\widehat{xOy}=110^\circ\). Find \(\widehat{xOt}\).', r'\(Ot\) là tia phân giác của \(\widehat{xOy}=110^\circ\). Tính \(\widehat{xOt}\).'),
  ('Half of the angle.', 'Một nửa số đo góc.'),
  [T(r'\(\widehat{xOt}=110^\circ:2=55^\circ\).', r'\(\widehat{xOt}=110^\circ:2=55^\circ\).')], T(r'\(55^\circ\).', r'\(55^\circ\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Bisector and linear pair', 'Phân giác và kề bù'),
  T(r'\(\widehat{xOy}=80^\circ\) and \(\widehat{yOz}\) form a linear pair; \(Om\) bisects \(\widehat{xOy}\). Find \(\widehat{mOz}\).', r'\(\widehat{xOy}=80^\circ\) và \(\widehat{yOz}\) là hai góc kề bù; \(Om\) là tia phân giác của \(\widehat{xOy}\). Tính \(\widehat{mOz}\).'),
  ('\\(\\widehat{mOz}=\\widehat{mOy}+\\widehat{yOz}\\).', '\\(\\widehat{mOz}=\\widehat{mOy}+\\widehat{yOz}\\).'),
  [T(r'\(\widehat{yOz}=100^\circ\), \(\widehat{mOy}=40^\circ\), so \(\widehat{mOz}=140^\circ\).', r'\(\widehat{yOz}=100^\circ\), \(\widehat{mOy}=40^\circ\) nên \(\widehat{mOz}=140^\circ\).')], T(r'\(140^\circ\).', r'\(140^\circ\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Scissors', 'Chiếc kéo'),
  T(r'When a pair of scissors is open, the angle between the blades is \(35^\circ\). Find the angle between the handles and the angle between a blade and the adjacent handle.', r'Khi mở kéo, góc giữa hai lưỡi kéo là \(35^\circ\). Tính góc giữa hai tay cầm và góc giữa một lưỡi kéo với tay cầm kề nó.'),
  ('The blades and handles lie on two intersecting lines.', 'Lưỡi và tay cầm nằm trên hai đường thẳng cắt nhau.'),
  [T(r'Vertical angles: \(35^\circ\). Linear pair: \(180^\circ-35^\circ=145^\circ\).', r'Đối đỉnh: \(35^\circ\). Kề bù: \(180^\circ-35^\circ=145^\circ\).')], T(r'\(35^\circ\); \(145^\circ\).', r'\(35^\circ\); \(145^\circ\).'))

_SETS = sp_g7b.BANK(sp_g7b.L8_GROUPS, start=1, seeds=(7081, 7082, 7083))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Equal angles are not necessarily vertical.</b> Vertical angles need opposite rays.', r'<b>Hai góc bằng nhau chưa chắc đối đỉnh.</b> Hai góc đối đỉnh cần các tia đối nhau.'),
 (r'<b>Supplementary ≠ linear pair:</b> a linear pair must also be adjacent.', r'<b>Bù nhau khác kề bù:</b> hai góc kề bù còn phải kề nhau.'),
 (r'<b>A bisector must lie inside the angle.</b>', r'<b>Tia phân giác phải nằm giữa hai cạnh của góc.</b>')]
summary = [
 (r'Linear pair: sum \(180^\circ\). Vertical angles: equal.', r'Hai góc kề bù: tổng \(180^\circ\). Hai góc đối đỉnh: bằng nhau.'),
 (r'Bisector \(Ot\): \(\widehat{xOt}=\widehat{tOy}=\dfrac{1}{2}\widehat{xOy}\).', r'Tia phân giác \(Ot\): \(\widehat{xOt}=\widehat{tOy}=\dfrac{1}{2}\widehat{xOy}\).'),
 (r'Key English: adjacent angles, linear pair, supplementary angles, vertical angles, opposite rays, angle bisector.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hai góc kề nhau]], [[hai góc kề bù]], [[hai góc bù nhau]], [[hai góc đối đỉnh]], [[hai tia đối nhau]], [[tia phân giác của một góc]].')]
checks = [
 (r'I can recognize linear pairs and vertical angles.', r'Em nhận biết được hai góc kề bù, hai góc đối đỉnh.'),
 (r'I can calculate angles using these properties.', r'Em tính được số đo góc nhờ các tính chất này.'),
 (r'I can use an angle bisector.', r'Em vận dụng được tia phân giác của một góc.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Special Angle Pairs and Angle Bisectors', title_vi='Góc ở vị trí đặc biệt. Tia phân giác của một góc', topic=TOPIC,
       folder='angles-parallel-lines', file='special-angles', catalog_title_vi='Góc ở vị trí đặc biệt. Tia phân giác của một góc',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Linear pairs, vertical angles, angle bisectors.', level='Basic', minutes=45,
       description_vi='Bài 8 – Hai góc kề bù, hai góc đối đỉnh, tia phân giác của một góc.',
       tags_vi=['góc kề bù', 'góc đối đỉnh', 'tia phân giác'],
       prerequisites=[], tags=['vertical angles', 'angle bisector'], order=80)
