# -*- coding: utf-8 -*-
"""Nội dung bài g7-parallel-02 = Toán 7 KNTT, Bài 9: Hai đường thẳng song song và dấu hiệu nhận biết – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 3 – Lesson 9 (tr. 31–33); dự án Parallel-Line Certification Lab (tr. 166)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-parallel-02'
CH = 'Góc và đường thẳng song song'
TOPIC = ('Angles and Parallel Lines', CH)
ensure_vocab([
 ('g7-transversal', 'transversal', 'cát tuyến (đường thẳng cắt hai đường thẳng)', CH, 'Line c is a transversal of lines a and b.', ''),
 ('g7-alt-int', 'alternate interior angles', 'hai góc so le trong', CH, 'Equal alternate interior angles show that the lines are parallel.', ''),
 ('g7-corr-ang', 'corresponding angles (parallel lines)', 'hai góc đồng vị', CH, 'Equal corresponding angles show that the lines are parallel.', ''),
 ('g7-same-side', 'same-side interior angles', 'hai góc trong cùng phía', CH, 'Same-side interior angles of parallel lines are supplementary.', ''),
 ('g7-parallel', 'parallel lines', 'hai đường thẳng song song (lớp 7)', CH, 'a ∥ b: the lines a and b are parallel.', '\\(a\\parallel b\\)'),
])
load_vocab()

def TRANS(labels, cap):
    return GEO({'view': [-0.6, 4.6, -1.4, 3.3], 'steps': [
      hid('a1', -0.5, 2), hid('a2', 4.5, 2), hid('b1', -0.5, 0), hid('b2', 4.5, 0), pt('A', 1.6, 2, off=[-12, 8]), pt('B', 2.4, 0, off=[-12, -10]),
      hid('Ar', 3.6, 2), hid('Bl', 0.6, 0), hid('Br', 3.8, 0), hid('Bd', 2.8, -1), hid('Au', 1.2, 3),
      line('a1', 'a2'), line('b1', 'b2'), line('A', 'B', strokeColor='#c2410c'),
      ang('Ar', 'A', 'B', label=labels[0], radius=0.42), ang('Br', 'B', 'Bd', label=labels[1], radius=0.42), ang('Bl', 'B', 'A', label=labels[2], radius=0.42), ang('Br', 'B', 'A', label=labels[3], radius=0.6),
      txt(4.35, 2.25, '$a$'), txt(4.35, 0.25, '$b$'), txt(1.05, 3.1, '$c$')]}, cap=cap, alt=('Two lines cut by a transversal', ''), height=300)

FIG = TRANS(['A_1', 'B_1', 'B_2', 'B_3'], ('\\(\\widehat{A_1}, \\widehat{B_2}\\): alternate interior; \\(\\widehat{A_1}, \\widehat{B_1}\\): corresponding; \\(\\widehat{A_1}, \\widehat{B_3}\\): same-side interior.',
                                           '\\(\\widehat{A_1}, \\widehat{B_2}\\): so le trong; \\(\\widehat{A_1}, \\widehat{B_1}\\): đồng vị; \\(\\widehat{A_1}, \\widehat{B_3}\\): trong cùng phía.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 8', 'Bài 8'))
goals = [
 (r'recognize alternate interior, corresponding and same-side interior angles;', r'nhận biết [[hai góc so le trong]], [[hai góc đồng vị]], [[hai góc trong cùng phía]];'),
 (r'use the signs to prove that two lines are parallel;', r'dùng dấu hiệu nhận biết để chứng tỏ [[hai đường thẳng song song|hai đường thẳng song song (lớp 7)]];'),
 (r'check parallel lines in real objects.', r'kiểm tra tính song song trong thực tế.')]
vocab = [
 (r'<b>transversal</b> – a line cutting two lines.', r'[[Cát tuyến|cát tuyến (đường thẳng cắt hai đường thẳng)]] – đường thẳng cắt hai đường thẳng.'),
 (r'<b>alternate interior</b>, <b>corresponding</b>, <b>same-side interior angles</b>.', r'[[Hai góc so le trong]], [[hai góc đồng vị]], [[hai góc trong cùng phía]].'),
 (r'<b>parallel lines</b> \(a\parallel b\) – lines with no common point.', r'[[Hai đường thẳng song song|hai đường thẳng song song (lớp 7)]] \(a\parallel b\) – không có điểm chung.')]
phrases = [
 (r'<b>\(\widehat{A_1}\) and \(\widehat{B_2}\) are alternate interior angles.</b>', r'\(\widehat{A_1}\) và \(\widehat{B_2}\) là hai góc so le trong.'),
 (r'<b>Since the corresponding angles are equal, \(a\parallel b\).</b>', r'Vì có một cặp góc đồng vị bằng nhau nên \(a\parallel b\).'),
 (r'<b>Two lines perpendicular to the same line are parallel.</b>', r'Hai đường thẳng cùng vuông góc với một đường thẳng thì song song.')]
review = (T(r'<b>Lesson 8.</b> Linear pair: sum \(180^\circ\); vertical angles are equal.', r'<b>Bài 8.</b> Hai góc kề bù: tổng \(180^\circ\); hai góc đối đỉnh bằng nhau.'))

theory = '<h3>9.1 %s</h3>' % TI('Angles made by a transversal', 'Các góc tạo bởi một đường thẳng cắt hai đường thẳng')
theory += BOX('blue', ('Names', 'Tên gọi'), FIG,
  T(r'Line \(c\) cuts \(a\) at \(A\) and \(b\) at \(B\). Angles between \(a\) and \(b\) are <b>interior</b>. Alternate interior: on opposite sides of \(c\); same-side interior: on the same side; corresponding: in the same position at \(A\) and at \(B\).', r'Đường thẳng \(c\) cắt \(a\) tại \(A\), cắt \(b\) tại \(B\). Các góc nằm giữa \(a\) và \(b\) gọi là góc <b>trong</b>. So le trong: ở hai phía của \(c\); trong cùng phía: cùng một phía; đồng vị: có vị trí như nhau tại \(A\) và tại \(B\).'))
theory += '<h3>9.2 %s</h3>' % TI('Signs of parallel lines', 'Dấu hiệu nhận biết hai đường thẳng song song')
theory += BOX('mint', ('Signs', 'Dấu hiệu'),
  T(r'If a line \(c\) cuts \(a\) and \(b\) and among the angles formed there is a pair of <b>equal alternate interior angles</b> (or <b>equal corresponding angles</b>, or <b>same-side interior angles adding up to \(180^\circ\)</b>), then \(a\parallel b\).', r'Nếu đường thẳng \(c\) cắt hai đường thẳng \(a, b\) và trong các góc tạo thành có một cặp <b>góc so le trong bằng nhau</b> (hoặc <b>góc đồng vị bằng nhau</b>, hoặc <b>hai góc trong cùng phía bù nhau</b>) thì \(a\parallel b\).'),
  T(r'Consequence: two distinct lines perpendicular to the same line are parallel.', r'Hệ quả: hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thì song song.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Naming pairs', 'Gọi tên cặp góc'),
  T(r'In the figure, name the pair of corresponding angles, alternate interior angles and same-side interior angles that contain \(\widehat{A_1}\).', r'Trong hình, kể tên cặp góc đồng vị, so le trong, trong cùng phía có chứa \(\widehat{A_1}\).'),
  ('Look at the position of each angle.', 'Quan sát vị trí từng góc.'),
  [T(r'Corresponding: \(\widehat{A_1}, \widehat{B_1}\). Alternate interior: \(\widehat{A_1}, \widehat{B_2}\). Same-side interior: \(\widehat{A_1}, \widehat{B_3}\).', r'Đồng vị: \(\widehat{A_1}, \widehat{B_1}\). So le trong: \(\widehat{A_1}, \widehat{B_2}\). Trong cùng phía: \(\widehat{A_1}, \widehat{B_3}\).')],
  T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Are they parallel?', 'Có song song không?'),
  T(r'\(\widehat{A_1}=68^\circ\) and \(\widehat{B_2}=68^\circ\). Are \(a\) and \(b\) parallel?', r'\(\widehat{A_1}=68^\circ\), \(\widehat{B_2}=68^\circ\). Hai đường thẳng \(a\) và \(b\) có song song không?'),
  ('Alternate interior angles.', 'Hai góc so le trong.'),
  [T(r'A pair of equal alternate interior angles, so \(a\parallel b\).', r'Có một cặp góc so le trong bằng nhau nên \(a\parallel b\).')], T(r'Yes.', r'Có.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Same-side interior', 'Trong cùng phía'),
  T(r'\(\widehat{A_1}=70^\circ\) and \(\widehat{B_3}=115^\circ\). Are \(a\) and \(b\) parallel?', r'\(\widehat{A_1}=70^\circ\), \(\widehat{B_3}=115^\circ\). Hai đường thẳng \(a\), \(b\) có song song không?'),
  ('Check the sum.', 'Kiểm tra tổng.'),
  [T(r'\(70^\circ+115^\circ=185^\circ\ne 180^\circ\): not parallel.', r'\(70^\circ+115^\circ=185^\circ\ne 180^\circ\): không song song.')], T(r'No.', r'Không.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Find \\(x\\)', 'Tìm \\(x\\)'),
  T(r'\(\widehat{A_1}=(3x)^\circ\) and \(\widehat{B_1}=75^\circ\). For which \(x\) is \(a\parallel b\)?', r'\(\widehat{A_1}=(3x)^\circ\), \(\widehat{B_1}=75^\circ\). Với \(x\) bằng bao nhiêu thì \(a\parallel b\)?'),
  ('Corresponding angles must be equal.', 'Hai góc đồng vị phải bằng nhau.'),
  [T(r'\(3x=75\Rightarrow x=25\).', r'\(3x=75\Rightarrow x=25\).')], T(r'\(x=25\).', r'\(x=25\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Certification lab', 'Kiểm tra song song'),
  T(r'Two shelves are fixed to a wall; a slanted support meets them. An inspector measures two same-side interior angles: \(72^\circ\) and \(108^\circ\). Are the shelves parallel? Another pair measures \(64^\circ\) and \(118^\circ\). What about these?', r'Hai giá sách gắn trên tường, một thanh đỡ xiên cắt cả hai. Người kiểm tra đo được hai góc trong cùng phía \(72^\circ\) và \(108^\circ\). Hai giá có song song không? Một cặp giá khác đo được \(64^\circ\) và \(118^\circ\) thì sao?'),
  ('Sum must be \\(180^\\circ\\).', 'Tổng phải bằng \\(180^\\circ\\).'),
  [T(r'\(72^\circ+108^\circ=180^\circ\): parallel. \(64^\circ+118^\circ=182^\circ\): not parallel.', r'\(72^\circ+108^\circ=180^\circ\): song song. \(64^\circ+118^\circ=182^\circ\): không song song.')],
  T(r'First pair: yes; second pair: no.', r'Cặp thứ nhất: có; cặp thứ hai: không.'))

_SETS = sp_g7b.BANK(sp_g7b.L9_GROUPS, start=1, seeds=(7091, 7092, 7093))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>“Looks parallel” is not a proof.</b> Use a pair of angles.', r'<b>“Nhìn thấy song song” không phải là chứng minh.</b> Phải dùng một cặp góc.'),
 (r'<b>Same-side interior angles</b> must be supplementary, not equal.', r'<b>Hai góc trong cùng phía</b> phải bù nhau, không phải bằng nhau.'),
 (r'<b>Mixing up the pairs</b> – check the position relative to \(c\) and between \(a, b\).', r'<b>Nhầm tên cặp góc</b> – xét vị trí so với \(c\) và so với hai đường thẳng \(a, b\).')]
summary = [
 (r'Equal alternate interior (or corresponding) angles, or supplementary same-side interior angles \(\Rightarrow a\parallel b\).', r'Một cặp góc so le trong (hoặc đồng vị) bằng nhau, hoặc hai góc trong cùng phía bù nhau \(\Rightarrow a\parallel b\).'),
 (r'\(a\perp c\), \(b\perp c\) \(\Rightarrow a\parallel b\).', r'\(a\perp c\), \(b\perp c\) \(\Rightarrow a\parallel b\).'),
 (r'Key English: transversal, alternate interior, corresponding, same-side interior angles, parallel lines.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[cát tuyến|cát tuyến (đường thẳng cắt hai đường thẳng)]], [[hai góc so le trong]], [[hai góc đồng vị]], [[hai góc trong cùng phía]], [[hai đường thẳng song song|hai đường thẳng song song (lớp 7)]].')]
checks = [
 (r'I can name the angle pairs formed by a transversal.', r'Em gọi tên được các cặp góc tạo bởi một cát tuyến.'),
 (r'I can prove that two lines are parallel.', r'Em chứng tỏ được hai đường thẳng song song.'),
 (r'I can check parallel lines in real life.', r'Em kiểm tra được tính song song trong thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Parallel Lines and How to Recognize Them', title_vi='Hai đường thẳng song song và dấu hiệu nhận biết', topic=TOPIC,
       folder='angles-parallel-lines', file='parallel-lines', catalog_title_vi='Hai đường thẳng song song và dấu hiệu nhận biết',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Angles formed by a transversal; signs of parallel lines.', level='Basic', minutes=45,
       description_vi='Bài 9 – Góc so le trong, đồng vị, trong cùng phía; dấu hiệu nhận biết hai đường thẳng song song.',
       tags_vi=['đường thẳng song song', 'góc so le trong'],
       prerequisites=['g7-parallel-01'], tags=['parallel lines', 'transversal'], order=90)
