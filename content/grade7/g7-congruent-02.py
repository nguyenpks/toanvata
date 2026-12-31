# -*- coding: utf-8 -*-
"""Nội dung bài g7-congruent-02 = Toán 7 KNTT, Bài 13: Hai tam giác bằng nhau. Trường hợp bằng nhau thứ nhất – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 4 – Lesson 13 (tr. 46–49); dự án Designing a Triangular Structure (tr. 170).
Q3/Q4: Mức 1 dấu “=”, c.c.c; Mức 2–3 dấu ≅, SSS."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-congruent-02'
CH = 'Tam giác bằng nhau'
TOPIC = ('Congruent Triangles', CH)
ensure_vocab([
 ('g7-congruent', 'congruent', 'bằng nhau (hai hình)', CH, 'Congruent figures have the same shape and size.', '\\(\\cong\\)'),
 ('g7-cong-tri', 'congruent triangles', 'hai tam giác bằng nhau', CH, 'Triangle ABC is congruent to triangle DEF.', '\\(\\triangle ABC\\cong\\triangle DEF\\)'),
 ('g7-corr-parts', 'corresponding parts', 'các yếu tố tương ứng', CH, 'Corresponding parts of congruent triangles are equal.', ''),
 ('g7-sss', 'SSS (side–side–side)', 'trường hợp cạnh – cạnh – cạnh (c.c.c)', CH, 'Three pairs of equal sides: SSS.', ''),
 ('g7-common-side', 'common side', 'cạnh chung', CH, 'AC is a common side of the two triangles.', ''),
])
load_vocab()

FIG = GEO({'view': [-0.4, 9.2, -0.6, 3.0], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 3.6, 0, off=[4, -10]), pt('A', 1.1, 2.5, off=[0, 10]),
  pt('E', 5.0, 0, off=[-10, -8]), pt('F', 8.6, 0, off=[4, -10]), pt('D', 6.1, 2.5, off=[0, 10]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), seg('D', 'E'), seg('E', 'F'), seg('F', 'D')]},
  cap=('\\(\\triangle ABC\\cong\\triangle DEF\\): \\(AB=DE\\), \\(BC=EF\\), \\(CA=FD\\), \\(\\widehat{A}=\\widehat{D}\\), \\(\\widehat{B}=\\widehat{E}\\), \\(\\widehat{C}=\\widehat{F}\\).', '\\(\\triangle ABC=\\triangle DEF\\): \\(AB=DE\\), \\(BC=EF\\), \\(CA=FD\\), \\(\\widehat{A}=\\widehat{D}\\), \\(\\widehat{B}=\\widehat{E}\\), \\(\\widehat{C}=\\widehat{F}\\).'),
  alt=('Two congruent triangles ABC and DEF', ''), height=240)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 12', 'Bài 12'))
goals = [
 (r'understand congruent triangles and write a congruence statement in the right order;', r'hiểu [[hai tam giác bằng nhau]], viết kí hiệu đúng thứ tự đỉnh;'),
 (r'use the SSS case to prove that two triangles are congruent;', r'dùng [[trường hợp c.c.c|trường hợp cạnh – cạnh – cạnh (c.c.c)]] để chứng minh hai tam giác bằng nhau;'),
 (r'deduce equal angles from congruent triangles.', r'suy ra các góc bằng nhau từ hai tam giác bằng nhau.')]
vocab = [
 (r'<b>congruent triangles</b> – equal corresponding sides and equal corresponding angles; written \(\triangle ABC\cong\triangle DEF\).', r'[[Hai tam giác bằng nhau]] – các cạnh tương ứng và các góc tương ứng bằng nhau; kí hiệu \(\triangle ABC=\triangle DEF\).'),
 (r'<b>corresponding parts</b> – vertices written in the same order.', r'[[Các yếu tố tương ứng]] – các đỉnh viết theo cùng thứ tự.'),
 (r'<b>SSS</b> – three pairs of equal sides; <b>common side</b>.', r'[[c.c.c|trường hợp cạnh – cạnh – cạnh (c.c.c)]] – ba cặp cạnh bằng nhau; [[cạnh chung]].')]
phrases = [
 (r'<b>Triangle \(ABC\) is congruent to triangle \(DEF\).</b>', r'Tam giác \(ABC\) bằng tam giác \(DEF\).'),
 (r'<b>\(AC\) is a common side.</b>', r'\(AC\) là cạnh chung.'),
 (r'<b>Therefore the corresponding angles are equal.</b>', r'Do đó các góc tương ứng bằng nhau.')]
review = (T(r'<b>Lesson 12.</b> The angles of a triangle add up to \(180^\circ\).', r'<b>Bài 12.</b> Tổng ba góc của một tam giác bằng \(180^\circ\).'))

theory = '<h3>13.1 %s</h3>' % TI('Congruent triangles', 'Hai tam giác bằng nhau')
theory += BOX('blue', ('Definition', 'Định nghĩa'), FIG,
  T(r'\(\triangle ABC\cong\triangle DEF\) means \(AB=DE\), \(BC=EF\), \(CA=FD\) and \(\widehat{A}=\widehat{D}\), \(\widehat{B}=\widehat{E}\), \(\widehat{C}=\widehat{F}\). Corresponding vertices are written in the same order.', r'\(\triangle ABC=\triangle DEF\) nghĩa là \(AB=DE\), \(BC=EF\), \(CA=FD\) và \(\widehat{A}=\widehat{D}\), \(\widehat{B}=\widehat{E}\), \(\widehat{C}=\widehat{F}\). Các đỉnh tương ứng viết theo cùng thứ tự.'))
theory += '<h3>13.2 %s</h3>' % TI('The SSS case', 'Trường hợp cạnh – cạnh – cạnh')
theory += BOX('mint', ('SSS', 'c.c.c'),
  T(r'If three sides of one triangle are equal to three sides of another triangle, then the two triangles are congruent (SSS).', r'Nếu ba cạnh của tam giác này bằng ba cạnh của tam giác kia thì hai tam giác đó bằng nhau (c.c.c).'),
  T(r'So a triangle with fixed side lengths cannot change its shape: triangular frames are rigid.', r'Vì vậy tam giác có ba cạnh cố định thì không thay đổi hình dạng: khung hình tam giác rất vững chắc.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Corresponding parts', 'Các yếu tố tương ứng'),
  T(r'\(\triangle MNP\cong\triangle HIK\). Write the equal sides and equal angles.', r'\(\triangle MNP=\triangle HIK\). Viết các cạnh bằng nhau và các góc bằng nhau.'),
  ('Same order.', 'Cùng thứ tự.'),
  [T(r'\(MN=HI\), \(NP=IK\), \(PM=KH\); \(\widehat{M}=\widehat{H}\), \(\widehat{N}=\widehat{I}\), \(\widehat{P}=\widehat{K}\).', r'\(MN=HI\), \(NP=IK\), \(PM=KH\); \(\widehat{M}=\widehat{H}\), \(\widehat{N}=\widehat{I}\), \(\widehat{P}=\widehat{K}\).')],
  T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Finding parts', 'Tính các yếu tố'),
  T(r'\(\triangle ABC\cong\triangle DEF\), \(AB=5\) cm, \(\widehat{A}=60^\circ\), \(\widehat{E}=70^\circ\). Find \(DE\) and \(\widehat{F}\).', r'\(\triangle ABC=\triangle DEF\), \(AB=5\) cm, \(\widehat{A}=60^\circ\), \(\widehat{E}=70^\circ\). Tính \(DE\) và \(\widehat{F}\).'),
  ('\\(\\widehat{D}=\\widehat{A}\\).', '\\(\\widehat{D}=\\widehat{A}\\).'),
  [T(r'\(DE=AB=5\) cm; \(\widehat{D}=60^\circ\), \(\widehat{F}=180^\circ-60^\circ-70^\circ=50^\circ\).', r'\(DE=AB=5\) cm; \(\widehat{D}=60^\circ\), \(\widehat{F}=180^\circ-60^\circ-70^\circ=50^\circ\).')], T(r'5 cm; \(50^\circ\).', r'5 cm; \(50^\circ\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Using SSS', 'Dùng c.c.c'),
  T(r'\(AB=DE=4\), \(BC=EF=6\), \(CA=FD=5\) (cm). Are the triangles congruent? Write the statement.', r'\(AB=DE=4\), \(BC=EF=6\), \(CA=FD=5\) (cm). Hai tam giác có bằng nhau không? Viết kí hiệu.'),
  ('Three pairs of equal sides.', 'Ba cặp cạnh bằng nhau.'),
  [T(r'Yes: \(\triangle ABC\cong\triangle DEF\) (SSS).', r'Có: \(\triangle ABC=\triangle DEF\) (c.c.c).')], T(r'\(\triangle ABC\cong\triangle DEF\).', r'\(\triangle ABC=\triangle DEF\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A kite shape', 'Tứ giác hình cánh diều'),
  T(r'Quadrilateral \(ABCD\) has \(AB=AD\), \(CB=CD\). Prove that \(\widehat{BAC}=\widehat{DAC}\).', r'Tứ giác \(ABCD\) có \(AB=AD\), \(CB=CD\). Chứng minh \(\widehat{BAC}=\widehat{DAC}\).'),
  ('Common side \\(AC\\).', 'Cạnh chung \\(AC\\).'),
  [T(r'\(\triangle ABC\) and \(\triangle ADC\): \(AB=AD\), \(CB=CD\), \(AC\) common \(\Rightarrow\triangle ABC\cong\triangle ADC\) (SSS) \(\Rightarrow\widehat{BAC}=\widehat{DAC}\).', r'\(\triangle ABC\) và \(\triangle ADC\): \(AB=AD\), \(CB=CD\), \(AC\) chung \(\Rightarrow\triangle ABC=\triangle ADC\) (c.c.c) \(\Rightarrow\widehat{BAC}=\widehat{DAC}\).')],
  T(r'Proved.', r'Đã chứng minh.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Designing a triangular structure', 'Thiết kế khung tam giác'),
  T(r'A gate made of a rectangle of bars sags over time. Explain why adding one diagonal bar keeps its shape.', r'Một cánh cổng làm từ khung chữ nhật bị xệ dần. Giải thích vì sao thêm một thanh chéo thì cổng giữ được hình dạng.'),
  ('SSS.', 'c.c.c.'),
  [T(r'The diagonal splits the frame into two triangles with fixed sides. By SSS each triangle cannot change shape, so the frame is rigid.', r'Thanh chéo chia khung thành hai tam giác có các cạnh cố định. Theo c.c.c mỗi tam giác không thay đổi hình dạng nên khung cứng vững.')],
  T(r'Triangles are rigid.', r'Tam giác là hình cứng vững.'))

_SETS = sp_g7b.BANK(sp_g7b.L13_GROUPS, start=1, seeds=(7131, 7132, 7133))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong vertex order</b> in the congruence statement.', r'<b>Sai thứ tự đỉnh</b> khi viết kí hiệu hai tam giác bằng nhau.'),
 (r'<b>Equal angles alone do not give congruent triangles.</b>', r'<b>Chỉ có các góc bằng nhau thì chưa đủ để hai tam giác bằng nhau.</b>'),
 (r'<b>Forgetting the common side</b> when it is one of the three pairs.', r'<b>Quên cạnh chung</b> khi nó là một trong ba cặp cạnh.')]
summary = [
 (r'Congruent triangles: corresponding sides and angles are equal; write vertices in order.', r'Hai tam giác bằng nhau: các cạnh, các góc tương ứng bằng nhau; viết đỉnh đúng thứ tự.'),
 (r'SSS: three pairs of equal sides \(\Rightarrow\) congruent.', r'c.c.c: ba cặp cạnh bằng nhau \(\Rightarrow\) hai tam giác bằng nhau.'),
 (r'Key English: congruent triangles, corresponding parts, SSS, common side.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hai tam giác bằng nhau]], [[bằng nhau|bằng nhau (hai hình)]], [[các yếu tố tương ứng]], [[c.c.c|trường hợp cạnh – cạnh – cạnh (c.c.c)]], [[cạnh chung]].')]
checks = [
 (r'I can write a congruence statement correctly.', r'Em viết đúng kí hiệu hai tam giác bằng nhau.'),
 (r'I can prove congruence by SSS.', r'Em chứng minh được hai tam giác bằng nhau theo c.c.c.'),
 (r'I can deduce equal angles from congruence.', r'Em suy ra được các góc bằng nhau.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Congruent Triangles and the SSS Case', title_vi='Hai tam giác bằng nhau. Trường hợp bằng nhau thứ nhất của tam giác', topic=TOPIC,
       folder='congruent-triangles', file='congruent-sss', catalog_title_vi='Hai tam giác bằng nhau. Trường hợp bằng nhau thứ nhất của tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Congruent triangles; the SSS case.', level='Basic', minutes=45,
       description_vi='Bài 13 – Hai tam giác bằng nhau; trường hợp cạnh – cạnh – cạnh.',
       tags_vi=['tam giác bằng nhau', 'c.c.c'],
       prerequisites=['g7-congruent-01'], tags=['congruent triangles', 'SSS'], order=130)
