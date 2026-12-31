# -*- coding: utf-8 -*-
"""Nội dung bài g8-similar-02 = Toán 8 KNTT, Bài 34: Ba trường hợp đồng dạng của hai tam giác – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 9 – Lesson 34 (tr. 126–129); Part 3 "Angle-Angle Similarity" (tr. 174)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8h
from sp_g8b import FIGT

LID = 'g8-similar-02'
CH = 'Tam giác đồng dạng'
TOPIC = ('Similar Triangles', CH)
ensure_vocab([
 ('g8-sss-sim', 'SSS similarity', 'trường hợp đồng dạng cạnh – cạnh – cạnh', CH, 'Three pairs of proportional sides: SSS similarity.', ''),
 ('g8-sas-sim', 'SAS similarity', 'trường hợp đồng dạng cạnh – góc – cạnh', CH, 'Two proportional sides and the included angle: SAS similarity.', ''),
 ('g8-aa-sim', 'AA similarity', 'trường hợp đồng dạng góc – góc', CH, 'Two pairs of equal angles: AA similarity.', ''),
 ('g8-included-angle', 'included angle', 'góc xen giữa', CH, 'Angle B is the included angle between AB and BC.', ''),
])
load_vocab()

MIR = FIGT({'E': (0, 1.3), 'F': (0, 0), 'M': (1.6, 0), 'B': (5.2, 0), 'T': (5.2, 3.3)}, segs=[('E', 'F'), ('F', 'B'), ('B', 'T'), ('E', 'M'), ('M', 'T')], right=[('E', 'F', 'M'), ('M', 'B', 'T')], px=320,
           cap=('Mirror \\(M\\): eye \\(E\\), top of the cliff \\(T\\); \\(\\widehat{EMF}=\\widehat{TMB}\\).', 'Gương \\(M\\): mắt \\(E\\), đỉnh vách đá \\(T\\); \\(\\widehat{EMF}=\\widehat{TMB}\\).'))
from fractions import Fraction as F
assert F(10, 8) == F(15, 12) and F(16, 10) * 12 == F(96, 5) and F(3, 2) * 20 / 2 == 15

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 33', 'Bài 33'))
goals = [
 (r'state the three cases: SSS, SAS and AA;', r'phát biểu được ba trường hợp đồng dạng: [[c.c.c|trường hợp đồng dạng cạnh – cạnh – cạnh]], [[c.g.c|trường hợp đồng dạng cạnh – góc – cạnh]], [[g.g|trường hợp đồng dạng góc – góc]];'),
 (r'choose a suitable case and write the similarity statement;', r'chọn trường hợp phù hợp và viết đúng kí hiệu đồng dạng;'),
 (r'prove similarity and compute lengths, including heights measured with a mirror.', r'chứng minh đồng dạng rồi tính độ dài, kể cả đo chiều cao bằng gương.')]
vocab = [
 (r'<b>SSS similarity</b> – three pairs of corresponding sides proportional.', r'[[Trường hợp c.c.c|trường hợp đồng dạng cạnh – cạnh – cạnh]] – ba cặp cạnh tương ứng tỉ lệ.'),
 (r'<b>SAS similarity</b> – two pairs of sides proportional and the <b>included angles</b> equal.', r'[[Trường hợp c.g.c|trường hợp đồng dạng cạnh – góc – cạnh]] – hai cặp cạnh tỉ lệ và hai [[góc xen giữa]] bằng nhau.'),
 (r'<b>AA similarity</b> – two pairs of angles equal.', r'[[Trường hợp g.g|trường hợp đồng dạng góc – góc]] – hai cặp góc bằng nhau.')]
phrases = [
 (r'<b>The sides are proportional, so the triangles are similar (SSS).</b>', r'Các cạnh tương ứng tỉ lệ nên hai tam giác đồng dạng (c.c.c).'),
 (r'<b>\(\widehat{B}\) is the included angle between \(AB\) and \(BC\).</b>', r'\(\widehat{B}\) là góc xen giữa hai cạnh \(AB\) và \(BC\).'),
 (r'<b>Two pairs of angles are equal, so \(\triangle ABC\backsim\triangle DEF\) (AA).</b>', r'Có hai cặp góc bằng nhau nên \(\triangle ABC\backsim\triangle DEF\) (g.g).'),
 (r'<b>The angle of incidence equals the angle of reflection.</b>', r'Góc tới bằng góc phản xạ.')]
review = (T(r'<b>Lesson 33.</b> \(\triangle ABC\backsim\triangle DEF\): equal angles, proportional sides.', r'<b>Bài 33.</b> \(\triangle ABC\backsim\triangle DEF\): các góc bằng nhau, các cạnh tỉ lệ.'))

theory = '<h3>34.1 %s</h3>' % TI('Three cases', 'Ba trường hợp đồng dạng')
theory += BOX('mint', ('Theorems', 'Định lí'),
  T(r'<b>SSS:</b> if \(\dfrac{A^{\prime}B^{\prime}}{AB}=\dfrac{B^{\prime}C^{\prime}}{BC}=\dfrac{C^{\prime}A^{\prime}}{CA}\), then \(\triangle A^{\prime}B^{\prime}C^{\prime}\backsim\triangle ABC\).', r'<b>c.c.c:</b> nếu \(\dfrac{A^{\prime}B^{\prime}}{AB}=\dfrac{B^{\prime}C^{\prime}}{BC}=\dfrac{C^{\prime}A^{\prime}}{CA}\) thì \(\triangle A^{\prime}B^{\prime}C^{\prime}\backsim\triangle ABC\).'),
  T(r'<b>SAS:</b> if \(\dfrac{A^{\prime}B^{\prime}}{AB}=\dfrac{A^{\prime}C^{\prime}}{AC}\) and \(\widehat{A^{\prime}}=\widehat{A}\), then \(\triangle A^{\prime}B^{\prime}C^{\prime}\backsim\triangle ABC\).', r'<b>c.g.c:</b> nếu \(\dfrac{A^{\prime}B^{\prime}}{AB}=\dfrac{A^{\prime}C^{\prime}}{AC}\) và \(\widehat{A^{\prime}}=\widehat{A}\) thì \(\triangle A^{\prime}B^{\prime}C^{\prime}\backsim\triangle ABC\).'),
  T(r'<b>AA:</b> if \(\widehat{A^{\prime}}=\widehat{A}\) and \(\widehat{B^{\prime}}=\widehat{B}\), then \(\triangle A^{\prime}B^{\prime}C^{\prime}\backsim\triangle ABC\).', r'<b>g.g:</b> nếu \(\widehat{A^{\prime}}=\widehat{A}\) và \(\widehat{B^{\prime}}=\widehat{B}\) thì \(\triangle A^{\prime}B^{\prime}C^{\prime}\backsim\triangle ABC\).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'In SAS the equal angles must be between the proportional sides. Two pairs of proportional sides alone are not enough.', r'Trong trường hợp c.g.c, góc bằng nhau phải xen giữa hai cặp cạnh tỉ lệ. Chỉ có hai cặp cạnh tỉ lệ thì chưa đủ.'))
theory += '<h3>34.2 %s</h3>' % TI('Application: measuring with a mirror', 'Ứng dụng: đo chiều cao bằng gương')
theory += BOX('blue', ('Mirror method', 'Dùng gương'), MIR,
  T(r'\(\triangle EFM\backsim\triangle TBM\) (AA: right angles and equal angles at the mirror), so \(\dfrac{TB}{EF}=\dfrac{MB}{MF}\).', r'\(\triangle EFM\backsim\triangle TBM\) (g.g: góc vuông và hai góc tại gương bằng nhau) nên \(\dfrac{TB}{EF}=\dfrac{MB}{MF}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which case?', 'Trường hợp nào?'),
  T(r'\(\triangle ABC\): \(\widehat{A}=50^\circ, \widehat{B}=70^\circ\); \(\triangle DEF\): \(\widehat{D}=50^\circ, \widehat{F}=60^\circ\). Are they similar?', r'\(\triangle ABC\): \(\widehat{A}=50^\circ, \widehat{B}=70^\circ\); \(\triangle DEF\): \(\widehat{D}=50^\circ, \widehat{F}=60^\circ\). Hai tam giác có đồng dạng không?'),
  ('Find the third angles.', 'Tính góc còn lại.'),
  [T(r'\(\widehat{C}=60^\circ=\widehat{F}\) and \(\widehat{A}=\widehat{D}\): AA.', r'\(\widehat{C}=60^\circ=\widehat{F}\) và \(\widehat{A}=\widehat{D}\): g.g.')],
  T(r'\(\triangle ABC\backsim\triangle DEF\) (AA).', r'\(\triangle ABC\backsim\triangle DEF\) (g.g).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('SSS', 'Trường hợp c.c.c'),
  T(r'\(\triangle ABC\) has sides 4, 6, 8 cm; \(\triangle MNP\) has sides 6, 9, 12 cm. Are they similar?', r'\(\triangle ABC\) có các cạnh 4, 6, 8 cm; \(\triangle MNP\) có các cạnh 6, 9, 12 cm. Hai tam giác có đồng dạng không?'),
  ('Compare the ratios of matching sides (smallest with smallest…).', 'So sánh tỉ số các cạnh (nhỏ với nhỏ…).'),
  [T(r'\(\dfrac{6}{4}=\dfrac{9}{6}=\dfrac{12}{8}=\dfrac{3}{2}\): SSS.', r'\(\dfrac{6}{4}=\dfrac{9}{6}=\dfrac{12}{8}=\dfrac{3}{2}\): c.c.c.')],
  T(r'Yes, with scale factor \(\dfrac{3}{2}\).', r'Có, tỉ số \(\dfrac{3}{2}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('SAS', 'Trường hợp c.g.c'),
  T(r'\(\triangle HJK\) and \(\triangle LMN\): \(\widehat{H}=\widehat{L}\), \(HJ=8\), \(HK=12\), \(LM=10\), \(LN=15\) (cm). Are they similar?', r'\(\triangle HJK\) và \(\triangle LMN\) có \(\widehat{H}=\widehat{L}\), \(HJ=8\), \(HK=12\), \(LM=10\), \(LN=15\) (cm). Hai tam giác có đồng dạng không?'),
  ('Check the sides around the equal angle.', 'Xét hai cặp cạnh kề góc bằng nhau.'),
  [T(r'\(\dfrac{LM}{HJ}=\dfrac{10}{8}=\dfrac{5}{4}\), \(\dfrac{LN}{HK}=\dfrac{15}{12}=\dfrac{5}{4}\), included angles equal: SAS.', r'\(\dfrac{LM}{HJ}=\dfrac{10}{8}=\dfrac{5}{4}\), \(\dfrac{LN}{HK}=\dfrac{15}{12}=\dfrac{5}{4}\), góc xen giữa bằng nhau: c.g.c.')],
  T(r'\(\triangle LMN\backsim\triangle HJK\).', r'\(\triangle LMN\backsim\triangle HJK\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Prove, then compute', 'Chứng minh rồi tính'),
  T(r'In Example 3, \(JK=12\) cm. Find \(MN\).', r'Ở Ví dụ 3, \(JK=12\) cm. Tính \(MN\).'),
  ('Use the scale factor.', 'Dùng tỉ số đồng dạng.'),
  [T(r'\(MN=\dfrac{5}{4}\cdot 12=15\) cm.', r'\(MN=\dfrac{5}{4}\cdot 12=15\) cm.')], T(r'15 cm.', r'15 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Height of a cliff', 'Chiều cao vách đá'),
  T(r'A mirror is 20 m from the foot of a cliff. A student 2 m from the mirror sees the top of the cliff in it; her eyes are 1.5 m high. How high is the cliff?', r'Đặt gương cách chân vách đá 20 m. Một bạn đứng cách gương 2 m thì nhìn thấy đỉnh vách đá trong gương; mắt bạn cao 1,5 m. Vách đá cao bao nhiêu?'),
  ('Similar right triangles (AA).', 'Hai tam giác vuông đồng dạng (g.g).'),
  [T(r'\(\dfrac{TB}{1.5}=\dfrac{20}{2}\Rightarrow TB=15\) m.', r'\(\dfrac{TB}{1{,}5}=\dfrac{20}{2}\Rightarrow TB=15\) m.')], T(r'15 m.', r'15 m.'))

_SETS = sp_g8h.BANK(sp_g8h.L34_GROUPS, start=1, seeds=(8341, 8342, 8343))
practice = LEVEL_PRACTICE(sp_g8h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong pairing of sides.</b> Match the smallest with the smallest, the largest with the largest.', r'<b>Ghép sai cặp cạnh.</b> Ghép cạnh nhỏ nhất với cạnh nhỏ nhất, lớn nhất với lớn nhất.'),
 (r'<b>Angle not included</b> in the SAS case.', r'<b>Góc không xen giữa</b> trong trường hợp c.g.c.'),
 (r'<b>Wrong order in the statement.</b> Equal angles must be at corresponding positions.', r'<b>Sai thứ tự trong kí hiệu.</b> Các góc bằng nhau phải ở vị trí tương ứng.'),
 (r'<b>Isosceles triangles are not always similar.</b>', r'<b>Hai tam giác cân không phải lúc nào cũng đồng dạng.</b>')]
summary = [
 (r'SSS: three ratios equal. SAS: two ratios equal + included angles equal. AA: two pairs of equal angles.', r'c.c.c: ba tỉ số bằng nhau. c.g.c: hai tỉ số bằng nhau + góc xen giữa bằng nhau. g.g: hai cặp góc bằng nhau.'),
 (r'After proving similarity, use the scale factor to find lengths.', r'Sau khi chứng minh đồng dạng, dùng tỉ số đồng dạng để tính độ dài.'),
 (r'Mirror and shadow methods use AA similarity.', r'Phương pháp dùng gương, bóng nắng dựa trên trường hợp g.g.'),
 (r'Key English: SSS, SAS, AA similarity, included angle.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[c.c.c|trường hợp đồng dạng cạnh – cạnh – cạnh]], [[c.g.c|trường hợp đồng dạng cạnh – góc – cạnh]], [[g.g|trường hợp đồng dạng góc – góc]], [[góc xen giữa]].')]
checks = [
 (r'I can state the three cases.', r'Em phát biểu được ba trường hợp đồng dạng.'),
 (r'I can choose the right case and write the statement.', r'Em chọn đúng trường hợp và viết đúng kí hiệu.'),
 (r'I can compute lengths after proving similarity.', r'Em tính được độ dài sau khi chứng minh đồng dạng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Proving Triangles Similar', title_vi='Ba trường hợp đồng dạng của hai tam giác', topic=TOPIC,
       folder='similar-triangles', file='similarity-criteria', catalog_title_vi='Ba trường hợp đồng dạng của hai tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='SSS, SAS and AA similarity; measuring heights with a mirror.', level='Intermediate', minutes=45,
       description_vi='Bài 34 – Ba trường hợp đồng dạng c.c.c, c.g.c, g.g; đo chiều cao bằng gương.',
       tags_vi=['tam giác đồng dạng', 'c.c.c', 'c.g.c', 'g.g'],
       prerequisites=['g8-similar-01'], tags=['SSS', 'SAS', 'AA'], order=340)
