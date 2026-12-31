# -*- coding: utf-8 -*-
"""Nội dung bài g7-congruent-03 = Toán 7 KNTT, Bài 14: Trường hợp bằng nhau thứ hai và thứ ba của tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 4 – Lesson 14 (tr. 50–53). Q3/Q4: Mức 1 c.g.c, g.c.g, dấu “=”; Mức 2–3 SAS, ASA, dấu ≅."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-congruent-03'
CH = 'Tam giác bằng nhau'
TOPIC = ('Congruent Triangles', CH)
ensure_vocab([
 ('g7-included-angle', 'included angle (between two sides)', 'góc xen giữa hai cạnh', CH, 'Angle B is the included angle between AB and BC.', ''),
 ('g7-included-side', 'included side (between two angles)', 'cạnh xen giữa hai góc', CH, 'BC is the included side between angles B and C.', ''),
 ('g7-sas', 'SAS (side–angle–side)', 'trường hợp cạnh – góc – cạnh (c.g.c)', CH, 'Two sides and the included angle: SAS.', ''),
 ('g7-asa', 'ASA (angle–side–angle)', 'trường hợp góc – cạnh – góc (g.c.g)', CH, 'Two angles and the included side: ASA.', ''),
])
load_vocab()

FIG = GEO({'view': [-0.4, 9.2, -0.7, 3.0], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 3.6, 0, off=[4, -10]), pt('A', 1.1, 2.5, off=[0, 10]),
  pt('E', 5.0, 0, off=[-10, -8]), pt('F', 8.6, 0, off=[4, -10]), pt('D', 6.1, 2.5, off=[0, 10]),
  seg('A', 'B', strokeColor='#c2410c', strokeWidth=3), seg('B', 'C', strokeColor='#c2410c', strokeWidth=3), seg('C', 'A'),
  seg('D', 'E', strokeColor='#c2410c', strokeWidth=3), seg('E', 'F', strokeColor='#c2410c', strokeWidth=3), seg('F', 'D'),
  ang('C', 'B', 'A', label=False, radius=0.5), ang('F', 'E', 'D', label=False, radius=0.5)]},
  cap=('SAS: \\(AB=DE\\), \\(\\widehat{B}=\\widehat{E}\\), \\(BC=EF\\Rightarrow\\triangle ABC\\cong\\triangle DEF\\).', 'c.g.c: \\(AB=DE\\), \\(\\widehat{B}=\\widehat{E}\\), \\(BC=EF\\Rightarrow\\triangle ABC=\\triangle DEF\\).'),
  alt=('Two triangles with two equal sides and the included angle', ''), height=240)

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 13', 'Bài 13'))
goals = [
 (r'state the SAS and ASA cases;', r'phát biểu được trường hợp [[c.g.c|trường hợp cạnh – góc – cạnh (c.g.c)]] và [[g.c.g|trường hợp góc – cạnh – góc (g.c.g)]];'),
 (r'choose the right case and the missing condition;', r'chọn đúng trường hợp, tìm điều kiện còn thiếu;'),
 (r'prove congruence and deduce equal segments or angles; measure inaccessible distances.', r'chứng minh hai tam giác bằng nhau, suy ra đoạn thẳng, góc bằng nhau; đo khoảng cách không đến được.')]
vocab = [
 (r'<b>included angle</b> – the angle between two sides; <b>included side</b> – the side between two angles.', r'[[Góc xen giữa hai cạnh]]; [[cạnh xen giữa hai góc]].'),
 (r'<b>SAS</b> – two sides and the included angle.', r'[[c.g.c|trường hợp cạnh – góc – cạnh (c.g.c)]] – hai cạnh và góc xen giữa.'),
 (r'<b>ASA</b> – two angles and the included side.', r'[[g.c.g|trường hợp góc – cạnh – góc (g.c.g)]] – hai góc và cạnh xen giữa.')]
phrases = [
 (r'<b>\(\widehat{B}\) is the angle included between \(AB\) and \(BC\).</b>', r'\(\widehat{B}\) là góc xen giữa hai cạnh \(AB\) và \(BC\).'),
 (r'<b>We need one more condition: \(BC=EF\).</b>', r'Cần thêm một điều kiện: \(BC=EF\).'),
 (r'<b>The vertical angles at \(O\) are equal.</b>', r'Hai góc đối đỉnh tại \(O\) bằng nhau.')]
review = (T(r'<b>Lesson 13.</b> SSS: three pairs of equal sides.', r'<b>Bài 13.</b> c.c.c: ba cặp cạnh bằng nhau.'))

theory = '<h3>14.1 %s</h3>' % TI('The SAS case', 'Trường hợp cạnh – góc – cạnh')
theory += BOX('blue', ('SAS', 'c.g.c'), FIG,
  T(r'If two sides and the included angle of one triangle are equal to two sides and the included angle of another triangle, then the triangles are congruent.', r'Nếu hai cạnh và góc xen giữa của tam giác này bằng hai cạnh và góc xen giữa của tam giác kia thì hai tam giác đó bằng nhau.'))
theory += '<h3>14.2 %s</h3>' % TI('The ASA case', 'Trường hợp góc – cạnh – góc')
theory += BOX('mint', ('ASA', 'g.c.g'),
  T(r'If one side and the two adjacent angles of one triangle are equal to one side and the two adjacent angles of another triangle, then the triangles are congruent.', r'Nếu một cạnh và hai góc kề cạnh ấy của tam giác này bằng một cạnh và hai góc kề cạnh ấy của tam giác kia thì hai tam giác đó bằng nhau.'),
  T(r'<b>Watch out:</b> two sides and a non-included angle are not enough.', r'<b>Chú ý:</b> hai cạnh và một góc không xen giữa thì chưa đủ.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which case?', 'Trường hợp nào?'),
  T(r'\(\triangle ABC\), \(\triangle DEF\) have \(\widehat{B}=\widehat{E}\), \(BC=EF\), \(\widehat{C}=\widehat{F}\). Which case applies?', r'\(\triangle ABC\), \(\triangle DEF\) có \(\widehat{B}=\widehat{E}\), \(BC=EF\), \(\widehat{C}=\widehat{F}\). Áp dụng trường hợp nào?'),
  ('The side is between the two angles.', 'Cạnh xen giữa hai góc.'),
  [T(r'ASA: \(\triangle ABC\cong\triangle DEF\).', r'g.c.g: \(\triangle ABC=\triangle DEF\).')], T(r'ASA.', r'g.c.g.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('The missing condition', 'Điều kiện còn thiếu'),
  T(r'\(AB=DE\), \(\widehat{B}=\widehat{E}\). What else is needed for SAS?', r'\(AB=DE\), \(\widehat{B}=\widehat{E}\). Cần thêm điều kiện gì để hai tam giác bằng nhau theo c.g.c?'),
  ('The other side of angle \\(B\\).', 'Cạnh kia của góc \\(B\\).'),
  [T(r'\(BC=EF\).', r'\(BC=EF\).')], T(r'\(BC=EF\).', r'\(BC=EF\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Common midpoint', 'Trung điểm chung'),
  T(r'\(AB\) and \(CD\) cut at their common midpoint \(O\). Prove \(AC=BD\).', r'Hai đoạn \(AB\) và \(CD\) cắt nhau tại trung điểm \(O\) của mỗi đoạn. Chứng minh \(AC=BD\).'),
  ('Vertical angles at \\(O\\).', 'Hai góc đối đỉnh tại \\(O\\).'),
  [T(r'\(OA=OB\), \(\widehat{AOC}=\widehat{BOD}\), \(OC=OD\) \(\Rightarrow\triangle OAC\cong\triangle OBD\) (SAS) \(\Rightarrow AC=BD\).', r'\(OA=OB\), \(\widehat{AOC}=\widehat{BOD}\), \(OC=OD\) \(\Rightarrow\triangle OAC=\triangle OBD\) (c.g.c) \(\Rightarrow AC=BD\).')], T(r'Proved.', r'Đã chứng minh.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Points on a bisector', 'Điểm trên tia phân giác'),
  T(r'\(Ot\) bisects \(\widehat{xOy}\); \(A\in Ox\), \(B\in Oy\), \(OA=OB\); \(M\in Ot\). Prove \(MA=MB\).', r'\(Ot\) là tia phân giác của \(\widehat{xOy}\); \(A\in Ox\), \(B\in Oy\), \(OA=OB\); \(M\in Ot\). Chứng minh \(MA=MB\).'),
  ('Common side \\(OM\\).', 'Cạnh chung \\(OM\\).'),
  [T(r'\(OA=OB\), \(\widehat{AOM}=\widehat{BOM}\), \(OM\) common \(\Rightarrow\triangle OAM\cong\triangle OBM\) (SAS) \(\Rightarrow MA=MB\).', r'\(OA=OB\), \(\widehat{AOM}=\widehat{BOM}\), \(OM\) chung \(\Rightarrow\triangle OAM=\triangle OBM\) (c.g.c) \(\Rightarrow MA=MB\).')], T(r'Proved.', r'Đã chứng minh.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Width of a pond', 'Đo khoảng cách qua ao'),
  T(r'To find the distance \(AB\) across a pond, choose \(O\) outside the pond, extend \(AO\) to \(C\) with \(OC=OA\) and \(BO\) to \(D\) with \(OD=OB\). If \(CD=36\) m, find \(AB\).', r'Để đo khoảng cách \(AB\) qua một cái ao, chọn điểm \(O\) ngoài ao, kéo dài \(AO\) đến \(C\) sao cho \(OC=OA\), kéo dài \(BO\) đến \(D\) sao cho \(OD=OB\). Nếu \(CD=36\) m thì \(AB\) bằng bao nhiêu?'),
  ('SAS with vertical angles.', 'c.g.c với hai góc đối đỉnh.'),
  [T(r'\(\triangle OAB\cong\triangle OCD\) (SAS) \(\Rightarrow AB=CD=36\) m.', r'\(\triangle OAB=\triangle OCD\) (c.g.c) \(\Rightarrow AB=CD=36\) m.')], T(r'36 m.', r'36 m.'))

_SETS = sp_g7b.BANK(sp_g7b.L14_GROUPS, start=1, seeds=(7141, 7142, 7143))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Using a non-included angle</b> for SAS.', r'<b>Dùng góc không xen giữa</b> cho trường hợp c.g.c.'),
 (r'<b>Using a non-included side</b> for ASA.', r'<b>Dùng cạnh không xen giữa</b> cho trường hợp g.c.g.'),
 (r'<b>Forgetting to name the reason</b> (vertical angles, common side, bisector…).', r'<b>Quên nêu lí do</b> (đối đỉnh, cạnh chung, tia phân giác…).')]
summary = [
 (r'SAS: two sides + included angle. ASA: two angles + included side.', r'c.g.c: hai cạnh + góc xen giữa. g.c.g: hai góc + cạnh xen giữa.'),
 (r'After proving congruence, deduce equal corresponding parts.', r'Sau khi chứng minh hai tam giác bằng nhau, suy ra các yếu tố tương ứng bằng nhau.'),
 (r'Key English: included angle, included side, SAS, ASA.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[góc xen giữa hai cạnh]], [[cạnh xen giữa hai góc]], [[c.g.c|trường hợp cạnh – góc – cạnh (c.g.c)]], [[g.c.g|trường hợp góc – cạnh – góc (g.c.g)]].')]
checks = [
 (r'I can state SAS and ASA.', r'Em phát biểu được c.g.c và g.c.g.'),
 (r'I can find the missing condition.', r'Em tìm được điều kiện còn thiếu.'),
 (r'I can use congruence to find lengths.', r'Em dùng được tam giác bằng nhau để tính độ dài.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The SAS and ASA Cases', title_vi='Trường hợp bằng nhau thứ hai và thứ ba của tam giác', topic=TOPIC,
       folder='congruent-triangles', file='sas-asa', catalog_title_vi='Trường hợp bằng nhau thứ hai và thứ ba của tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The SAS and ASA cases of congruent triangles.', level='Intermediate', minutes=45,
       description_vi='Bài 14 – Trường hợp cạnh – góc – cạnh và góc – cạnh – góc.',
       tags_vi=['tam giác bằng nhau', 'c.g.c', 'g.c.g'],
       prerequisites=['g7-congruent-02'], tags=['SAS', 'ASA'], order=140)
