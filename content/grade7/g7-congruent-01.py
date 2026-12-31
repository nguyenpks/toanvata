# -*- coding: utf-8 -*-
"""Nội dung bài g7-congruent-01 = Toán 7 KNTT, Bài 12: Tổng các góc trong một tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 4 – Lesson 12 (tr. 43–45)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-congruent-01'
CH = 'Tam giác bằng nhau'
TOPIC = ('Congruent Triangles', CH)
ensure_vocab([
 ('g7-angle-sum', 'triangle angle-sum theorem', 'định lí tổng ba góc của tam giác', CH, 'The angles of a triangle add up to 180°.', ''),
 ('g7-acute-tri', 'acute triangle', 'tam giác nhọn', CH, 'All three angles of an acute triangle are acute.', ''),
 ('g7-obtuse-tri', 'obtuse triangle', 'tam giác tù', CH, 'An obtuse triangle has one obtuse angle.', ''),
 ('g7-right-tri', 'right triangle', 'tam giác vuông (lớp 7)', CH, 'A right triangle has a 90° angle.', ''),
 ('g7-complementary', 'complementary angles', 'hai góc phụ nhau', CH, 'The acute angles of a right triangle are complementary.', ''),
 ('g7-exterior', 'exterior angle (of a triangle)', 'góc ngoài của tam giác', CH, 'An exterior angle equals the sum of the two remote interior angles.', ''),
])
load_vocab()

FIG = GEO({'view': [-0.5, 6.4, -0.6, 3.1], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 3.8, 0, off=[2, -12]), pt('A', 1.3, 2.7, off=[0, 10]), hid('x', 6.1, 0),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), seg('C', 'x', dash=2),
  ang('C', 'B', 'A', label='64^{\\circ}', radius=0.5), ang('A', 'C', 'B', label='47^{\\circ}', radius=0.5), ang('B', 'A', 'C', label='69^{\\circ}', radius=0.45), ang('x', 'C', 'A', label='133^{\\circ}', radius=0.7),
  txt(6.15, 0.25, '$x$')]},
  cap=('\\(\\widehat{A}+\\widehat{B}+\\widehat{C}=180^\\circ\\); exterior angle \\(\\widehat{ACx}=\\widehat{A}+\\widehat{B}\\).', '\\(\\widehat{A}+\\widehat{B}+\\widehat{C}=180^\\circ\\); góc ngoài \\(\\widehat{ACx}=\\widehat{A}+\\widehat{B}\\).'),
  alt=('Triangle ABC with exterior angle at C', ''), height=280)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 8–10', 'Bài 8–10'))
goals = [
 (r'state and use the angle-sum theorem;', r'phát biểu và vận dụng [[định lí tổng ba góc của tam giác]];'),
 (r'classify triangles by their angles; use complementary acute angles of a right triangle;', r'phân loại [[tam giác nhọn]], [[tam giác vuông|tam giác vuông (lớp 7)]], [[tam giác tù]]; dùng [[hai góc phụ nhau]] trong tam giác vuông;'),
 (r'use exterior angles of a triangle.', r'vận dụng [[góc ngoài|góc ngoài của tam giác]] của tam giác.')]
vocab = [
 (r'<b>triangle angle-sum theorem</b> – \(\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\).', r'[[Định lí tổng ba góc của tam giác]] – \(\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\).'),
 (r'<b>acute / right / obtuse triangle</b>.', r'[[Tam giác nhọn]], [[tam giác vuông|tam giác vuông (lớp 7)]], [[tam giác tù]].'),
 (r'<b>complementary angles</b> – sum \(90^\circ\).', r'[[Hai góc phụ nhau]] – tổng \(90^\circ\).'),
 (r'<b>exterior angle</b> – formed by one side and the extension of another side.', r'[[Góc ngoài|góc ngoài của tam giác]] – góc kề bù với một góc của tam giác.')]
phrases = [
 (r'<b>The three angles of a triangle add up to \(180^\circ\).</b>', r'Tổng ba góc của một tam giác bằng \(180^\circ\).'),
 (r'<b>The two acute angles of a right triangle are complementary.</b>', r'Hai góc nhọn của tam giác vuông phụ nhau.'),
 (r'<b>An exterior angle equals the sum of the two remote interior angles.</b>', r'Góc ngoài bằng tổng hai góc trong không kề với nó.')]
review = (T(r'<b>Lesson 10.</b> Parallel lines: alternate interior angles are equal.', r'<b>Bài 10.</b> Hai đường thẳng song song: hai góc so le trong bằng nhau.'))

theory = '<h3>12.1 %s</h3>' % TI('The angle-sum theorem', 'Định lí tổng ba góc')
theory += BOX('blue', ('Theorem', 'Định lí'), FIG,
  T(r'In any triangle \(ABC\): \(\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\). (Proof: draw through \(A\) a line parallel to \(BC\) and use alternate interior angles.)', r'Trong mọi tam giác \(ABC\): \(\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\). (Chứng minh: qua \(A\) kẻ đường thẳng song song với \(BC\) rồi dùng các góc so le trong.)'),
  T(r'A triangle has at most one right or obtuse angle. Acute triangle: three acute angles; right triangle: one right angle; obtuse triangle: one obtuse angle. In a right triangle, the acute angles are complementary.', r'Một tam giác có nhiều nhất một góc vuông hoặc góc tù. Tam giác nhọn: ba góc nhọn; tam giác vuông: một góc vuông; tam giác tù: một góc tù. Trong tam giác vuông, hai góc nhọn phụ nhau.'))
theory += '<h3>12.2 %s</h3>' % TI('Exterior angles', 'Góc ngoài của tam giác')
theory += BOX('mint', ('Property', 'Tính chất'),
  T(r'An exterior angle of a triangle equals the sum of the two interior angles not adjacent to it: \(\widehat{ACx}=\widehat{A}+\widehat{B}\). So it is greater than each of them.', r'Mỗi góc ngoài của tam giác bằng tổng hai góc trong không kề với nó: \(\widehat{ACx}=\widehat{A}+\widehat{B}\). Do đó góc ngoài lớn hơn mỗi góc trong không kề với nó.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('The third angle', 'Góc thứ ba'),
  T(r'\(\triangle ABC\) has \(\widehat{A}=65^\circ\), \(\widehat{B}=48^\circ\). Find \(\widehat{C}\) and classify the triangle.', r'Tam giác \(ABC\) có \(\widehat{A}=65^\circ\), \(\widehat{B}=48^\circ\). Tính \(\widehat{C}\) và phân loại tam giác.'),
  ('Sum \\(180^\\circ\\).', 'Tổng \\(180^\\circ\\).'),
  [T(r'\(\widehat{C}=180^\circ-65^\circ-48^\circ=67^\circ\); all angles acute: acute triangle.', r'\(\widehat{C}=180^\circ-65^\circ-48^\circ=67^\circ\); ba góc đều nhọn: tam giác nhọn.')], T(r'\(67^\circ\); acute.', r'\(67^\circ\); tam giác nhọn.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Right triangle', 'Tam giác vuông'),
  T(r'\(\triangle MNP\) is right-angled at \(M\) and \(\widehat{N}=36^\circ\). Find \(\widehat{P}\).', r'Tam giác \(MNP\) vuông tại \(M\), \(\widehat{N}=36^\circ\). Tính \(\widehat{P}\).'),
  ('Complementary acute angles.', 'Hai góc nhọn phụ nhau.'),
  [T(r'\(\widehat{P}=90^\circ-36^\circ=54^\circ\).', r'\(\widehat{P}=90^\circ-36^\circ=54^\circ\).')], T(r'\(54^\circ\).', r'\(54^\circ\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Exterior angle', 'Góc ngoài'),
  T(r'In \(\triangle ABC\), \(\widehat{A}=70^\circ\), \(\widehat{B}=45^\circ\). Find the exterior angle at \(C\).', r'Tam giác \(ABC\) có \(\widehat{A}=70^\circ\), \(\widehat{B}=45^\circ\). Tính góc ngoài tại đỉnh \(C\).'),
  ('Sum of the two remote angles.', 'Tổng hai góc trong không kề.'),
  [T(r'\(70^\circ+45^\circ=115^\circ\).', r'\(70^\circ+45^\circ=115^\circ\).')], T(r'\(115^\circ\).', r'\(115^\circ\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Angles in a ratio', 'Góc tỉ lệ'),
  T(r'The angles of a triangle are in the ratio \(2:3:4\). Find them.', r'Ba góc của một tam giác tỉ lệ với \(2:3:4\). Tính các góc.'),
  ('\\(2+3+4=9\\) parts.', '\\(2+3+4=9\\) phần.'),
  [T(r'One part \(=180^\circ:9=20^\circ\): \(40^\circ, 60^\circ, 80^\circ\).', r'Mỗi phần \(=180^\circ:9=20^\circ\): \(40^\circ, 60^\circ, 80^\circ\).')], T(r'\(40^\circ, 60^\circ, 80^\circ\).', r'\(40^\circ, 60^\circ, 80^\circ\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A roof truss', 'Vì kèo mái nhà'),
  T(r'A roof truss is a triangle with two bottom angles of \(32^\circ\) and \(32^\circ\). Find the angle at the top. Is the truss an obtuse triangle?', r'Một vì kèo mái nhà có dạng tam giác với hai góc ở đáy cùng bằng \(32^\circ\). Tính góc ở đỉnh. Vì kèo có dạng tam giác tù không?'),
  ('Sum \\(180^\\circ\\).', 'Tổng \\(180^\\circ\\).'),
  [T(r'\(180^\circ-2\cdot 32^\circ=116^\circ>90^\circ\): obtuse.', r'\(180^\circ-2\cdot 32^\circ=116^\circ>90^\circ\): tam giác tù.')], T(r'\(116^\circ\); yes.', r'\(116^\circ\); có.'))

_SETS = sp_g7b.BANK(sp_g7b.L12_GROUPS, start=1, seeds=(7121, 7122, 7123))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Two obtuse angles</b> in one triangle are impossible.', r'<b>Hai góc tù</b> trong một tam giác là không thể.'),
 (r'<b>Exterior angle ≠ \(180^\circ\) minus the remote angles.</b> It equals their sum.', r'<b>Góc ngoài không bằng \(180^\circ\) trừ hai góc không kề.</b> Nó bằng tổng của chúng.'),
 (r'<b>Classifying by one angle only:</b> check the largest angle.', r'<b>Phân loại chỉ dựa vào một góc:</b> phải xét góc lớn nhất.')]
summary = [
 (r'\(\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\); right triangle: acute angles complementary.', r'\(\widehat{A}+\widehat{B}+\widehat{C}=180^\circ\); tam giác vuông: hai góc nhọn phụ nhau.'),
 (r'Exterior angle = sum of the two remote interior angles.', r'Góc ngoài = tổng hai góc trong không kề.'),
 (r'Key English: angle-sum theorem, acute / right / obtuse triangle, complementary angles, exterior angle.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[định lí tổng ba góc của tam giác]], [[tam giác nhọn]], [[tam giác vuông|tam giác vuông (lớp 7)]], [[tam giác tù]], [[hai góc phụ nhau]], [[góc ngoài|góc ngoài của tam giác]].')]
checks = [
 (r'I can find the third angle of a triangle.', r'Em tính được góc thứ ba của tam giác.'),
 (r'I can classify triangles by angles.', r'Em phân loại được tam giác theo góc.'),
 (r'I can use exterior angles.', r'Em vận dụng được góc ngoài của tam giác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Angle Sum of a Triangle', title_vi='Tổng các góc trong một tam giác', topic=TOPIC,
       folder='congruent-triangles', file='angle-sum', catalog_title_vi='Tổng các góc trong một tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The angle-sum theorem; classifying triangles; exterior angles.', level='Basic', minutes=45,
       description_vi='Bài 12 – Định lí tổng ba góc của tam giác; tam giác nhọn, vuông, tù; góc ngoài.',
       tags_vi=['tổng ba góc', 'tam giác'],
       prerequisites=['g7-parallel-03'], tags=['angle sum', 'triangles'], order=120)
