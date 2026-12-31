# -*- coding: utf-8 -*-
"""Nội dung bài g7-parallel-03 = Toán 7 KNTT, Bài 10: Tiên đề Euclid. Tính chất của hai đường thẳng song song – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 3 – Lesson 10 (tr. 34–37)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-parallel-03'
CH = 'Góc và đường thẳng song song'
TOPIC = ('Angles and Parallel Lines', CH)
ensure_vocab([
 ('g7-postulate', 'postulate', 'tiên đề', CH, 'A postulate is accepted without proof.', ''),
 ('g7-euclid', "Euclid's parallel postulate", 'tiên đề Euclid', CH, 'Through a point outside a line there is exactly one parallel line.', ''),
 ('g7-unique', 'unique (exactly one)', 'duy nhất', CH, 'The parallel line through M is unique.', ''),
])
load_vocab()

FIG = GEO({'view': [-0.6, 4.6, -1.4, 3.3], 'steps': [
  hid('a1', -0.5, 2), hid('a2', 4.5, 2), hid('b1', -0.5, 0), hid('b2', 4.5, 0), pt('A', 1.6, 2, off=[-12, 8]), pt('B', 2.4, 0, off=[-12, -10]),
  hid('Ar', 3.6, 2), hid('Bl', 0.6, 0), hid('Br', 3.8, 0), hid('Bd', 2.8, -1),
  line('a1', 'a2'), line('b1', 'b2'), line('A', 'B', strokeColor='#c2410c'),
  ang('Ar', 'A', 'B', label='68^{\\circ}', radius=0.45), ang('Bl', 'B', 'A', label='68^{\\circ}', radius=0.45), ang('Br', 'B', 'A', label='112^{\\circ}', radius=0.6),
  txt(4.35, 2.25, '$a$'), txt(4.35, 0.25, '$b$'), txt(1.05, 3.1, '$c$')]},
  cap=('\\(a\\parallel b\\): alternate interior angles are equal, same-side interior angles add up to \\(180^\\circ\\).', '\\(a\\parallel b\\): hai góc so le trong bằng nhau, hai góc trong cùng phía bù nhau.'),
  alt=('Parallel lines a and b cut by c with angle measures', ''), height=300)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 9', 'Bài 9'))
goals = [
 (r'state Euclid’s parallel postulate;', r'phát biểu được [[tiên đề Euclid]];'),
 (r'use the properties of parallel lines to calculate angles;', r'dùng tính chất hai đường thẳng song song để tính góc;'),
 (r'use: a line perpendicular to one of two parallel lines is perpendicular to the other.', r'vận dụng: một đường thẳng vuông góc với một trong hai đường thẳng song song thì vuông góc với đường thẳng kia.')]
vocab = [
 (r'<b>postulate</b> – a statement accepted without proof.', r'[[Tiên đề]] – khẳng định được thừa nhận, không chứng minh.'),
 (r'<b>Euclid’s parallel postulate</b> – through a point outside a line there is exactly one (<b>unique</b>) line parallel to it.', r'[[Tiên đề Euclid]] – qua một điểm ở ngoài một đường thẳng chỉ có một đường thẳng song song với đường thẳng đó ([[duy nhất]]).')]
phrases = [
 (r'<b>Since \(a\parallel b\), the alternate interior angles are equal.</b>', r'Vì \(a\parallel b\) nên hai góc so le trong bằng nhau.'),
 (r'<b>Draw a line through \(O\) parallel to \(a\).</b>', r'Qua \(O\) kẻ đường thẳng song song với \(a\).')]
review = (T(r'<b>Lesson 9.</b> Signs: equal alternate interior / corresponding angles \(\Rightarrow\) parallel.', r'<b>Bài 9.</b> Dấu hiệu: cặp góc so le trong / đồng vị bằng nhau \(\Rightarrow\) song song.'))

theory = '<h3>10.1 %s</h3>' % TI('Euclid’s parallel postulate', 'Tiên đề Euclid')
theory += BOX('blue', ('Postulate', 'Tiên đề'),
  T(r'Through a point outside a line there is exactly one line parallel to that line.', r'Qua một điểm ở ngoài một đường thẳng chỉ có một đường thẳng song song với đường thẳng đó.'),
  T(r'Consequence: if a line cuts one of two parallel lines, it cuts the other; two lines parallel to a third line are parallel.', r'Hệ quả: nếu một đường thẳng cắt một trong hai đường thẳng song song thì nó cắt đường thẳng kia; hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì song song với nhau.'))
theory += '<h3>10.2 %s</h3>' % TI('Properties of parallel lines', 'Tính chất của hai đường thẳng song song')
theory += BOX('mint', ('Property', 'Tính chất'), FIG,
  T(r'If a line cuts two parallel lines, then the alternate interior angles are equal, the corresponding angles are equal and the same-side interior angles add up to \(180^\circ\). If \(a\parallel b\) and \(c\perp a\) then \(c\perp b\).', r'Nếu một đường thẳng cắt hai đường thẳng song song thì hai góc so le trong bằng nhau, hai góc đồng vị bằng nhau, hai góc trong cùng phía bù nhau. Nếu \(a\parallel b\) và \(c\perp a\) thì \(c\perp b\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Euclid', 'Tiên đề Euclid'),
  T(r'\(M\notin a\). Through \(M\), Lan draws \(b\parallel a\) and Nam draws \(b^{\prime}\parallel a\). What can you say about \(b\) and \(b^{\prime}\)?', r'\(M\notin a\). Qua \(M\), Lan vẽ \(b\parallel a\), Nam vẽ \(b^{\prime}\parallel a\). Có nhận xét gì về \(b\) và \(b^{\prime}\)?'),
  ('Euclid’s postulate.', 'Tiên đề Euclid.'),
  [T(r'There is only one line through \(M\) parallel to \(a\), so \(b\) and \(b^{\prime}\) coincide.', r'Qua \(M\) chỉ có một đường thẳng song song với \(a\) nên \(b\) và \(b^{\prime}\) trùng nhau.')], T(r'They coincide.', r'Chúng trùng nhau.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Calculating angles', 'Tính góc'),
  T(r'\(a\parallel b\), and line \(c\) cuts \(a\) at \(A\) and \(b\) at \(B\). One interior angle at \(A\) is \(68^\circ\). Find its alternate interior angle and its same-side interior angle at \(B\).', r'\(a\parallel b\), đường thẳng \(c\) cắt \(a\) tại \(A\), cắt \(b\) tại \(B\). Một góc trong tại \(A\) bằng \(68^\circ\). Tính góc so le trong và góc trong cùng phía với nó tại \(B\).'),
  ('Equal; supplementary.', 'Bằng nhau; bù nhau.'),
  [T(r'Alternate interior: \(68^\circ\); same-side interior: \(180^\circ-68^\circ=112^\circ\).', r'So le trong: \(68^\circ\); trong cùng phía: \(180^\circ-68^\circ=112^\circ\).')], T(r'\(68^\circ\); \(112^\circ\).', r'\(68^\circ\); \(112^\circ\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Perpendicular', 'Quan hệ vuông góc'),
  T(r'\(a\parallel b\) and \(c\perp a\). What is the angle between \(c\) and \(b\)?', r'\(a\parallel b\) và \(c\perp a\). Góc giữa \(c\) và \(b\) bằng bao nhiêu?'),
  ('Corresponding angles.', 'Hai góc đồng vị.'),
  [T(r'The corresponding angle is \(90^\circ\), so \(c\perp b\).', r'Góc đồng vị bằng \(90^\circ\) nên \(c\perp b\).')], T(r'\(90^\circ\).', r'\(90^\circ\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('The zigzag', 'Đường gấp khúc'),
  T(r'\(Ax\parallel By\) (same direction), \(O\) between them, \(\widehat{xAO}=40^\circ\), \(\widehat{yBO}=50^\circ\). Find \(\widehat{AOB}\).', r'\(Ax\parallel By\) (cùng hướng), \(O\) nằm giữa hai đường thẳng, \(\widehat{xAO}=40^\circ\), \(\widehat{yBO}=50^\circ\). Tính \(\widehat{AOB}\).'),
  ('Draw \\(Oz\\parallel Ax\\).', 'Kẻ \\(Oz\\parallel Ax\\).'),
  [T(r'\(Oz\parallel Ax\parallel By\): \(\widehat{AOz}=40^\circ\), \(\widehat{zOB}=50^\circ\) (alternate interior angles), so \(\widehat{AOB}=90^\circ\).', r'\(Oz\parallel Ax\parallel By\): \(\widehat{AOz}=40^\circ\), \(\widehat{zOB}=50^\circ\) (so le trong) nên \(\widehat{AOB}=90^\circ\).')],
  T(r'\(90^\circ\).', r'\(90^\circ\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A staircase', 'Cầu thang'),
  T(r'A handrail makes an angle of \(38^\circ\) with the floor. The ceiling is parallel to the floor. Find the alternate interior angle the handrail makes with the ceiling and the same-side interior angle.', r'Tay vịn cầu thang tạo với mặt sàn một góc \(38^\circ\). Trần nhà song song với mặt sàn. Tính góc so le trong và góc trong cùng phía mà tay vịn tạo với trần nhà.'),
  ('Parallel lines.', 'Hai đường thẳng song song.'),
  [T(r'Alternate interior: \(38^\circ\); same-side interior: \(142^\circ\).', r'So le trong: \(38^\circ\); trong cùng phía: \(142^\circ\).')], T(r'\(38^\circ\); \(142^\circ\).', r'\(38^\circ\); \(142^\circ\).'))

_SETS = sp_g7b.BANK(sp_g7b.L10_GROUPS, start=1, seeds=(7101, 7102, 7103))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Using the properties without \(a\parallel b\).</b> The angles are equal only when the lines are parallel.', r'<b>Dùng tính chất khi chưa có \(a\parallel b\).</b> Các góc chỉ bằng nhau khi hai đường thẳng song song.'),
 (r'<b>Same-side interior angles are supplementary</b>, not equal.', r'<b>Hai góc trong cùng phía bù nhau</b>, không bằng nhau.'),
 (r'<b>Confusing the sign (Lesson 9) and the property (Lesson 10).</b> Sign: angles \(\Rightarrow\) parallel. Property: parallel \(\Rightarrow\) angles.', r'<b>Nhầm dấu hiệu (Bài 9) với tính chất (Bài 10).</b> Dấu hiệu: góc \(\Rightarrow\) song song. Tính chất: song song \(\Rightarrow\) góc.')]
summary = [
 (r'Euclid: through a point outside a line, exactly one parallel line.', r'Tiên đề Euclid: qua một điểm ngoài đường thẳng có đúng một đường thẳng song song.'),
 (r'\(a\parallel b\Rightarrow\) alternate interior equal, corresponding equal, same-side interior supplementary.', r'\(a\parallel b\Rightarrow\) so le trong bằng nhau, đồng vị bằng nhau, trong cùng phía bù nhau.'),
 (r'\(a\parallel b\), \(c\perp a\Rightarrow c\perp b\).', r'\(a\parallel b\), \(c\perp a\Rightarrow c\perp b\).'),
 (r'Key English: postulate, Euclid’s parallel postulate, unique.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tiên đề]], [[tiên đề Euclid]], [[duy nhất]].')]
checks = [
 (r'I can state Euclid’s parallel postulate.', r'Em phát biểu được tiên đề Euclid.'),
 (r'I can calculate angles formed with parallel lines.', r'Em tính được các góc tạo bởi hai đường thẳng song song.'),
 (r'I can use the perpendicular–parallel property.', r'Em vận dụng được quan hệ vuông góc – song song.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en="Euclid's Parallel Postulate. Properties of Parallel Lines", title_vi='Tiên đề Euclid. Tính chất của hai đường thẳng song song', topic=TOPIC,
       folder='angles-parallel-lines', file='euclid-postulate', catalog_title_vi='Tiên đề Euclid. Tính chất của hai đường thẳng song song',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description="Euclid's parallel postulate; properties of parallel lines.", level='Basic', minutes=45,
       description_vi='Bài 10 – Tiên đề Euclid; tính chất của hai đường thẳng song song.',
       tags_vi=['tiên đề Euclid', 'đường thẳng song song'],
       prerequisites=['g7-parallel-02'], tags=['Euclid', 'parallel lines'], order=100)
