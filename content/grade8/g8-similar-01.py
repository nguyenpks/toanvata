# -*- coding: utf-8 -*-
"""Nội dung bài g8-similar-01 = Toán 8 KNTT, Bài 33: Hai tam giác đồng dạng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 9 – Lesson 33 (tr. 122–125); Part 2 – giáo án mẫu Bài 33 (tr. 155)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8h
from sp_g8b import FIGT

LID = 'g8-similar-01'
CH = 'Tam giác đồng dạng'
TOPIC = ('Similar Triangles', CH)
ensure_vocab([
 ('g8-similar-tri', 'similar triangles', 'hai tam giác đồng dạng', CH, 'Triangle ABC is similar to triangle DEF.', '\\(\\triangle ABC\\backsim\\triangle DEF\\)'),
 ('g8-corr-vertices', 'corresponding vertices', 'đỉnh tương ứng', CH, 'A and D are corresponding vertices.', ''),
 ('g8-corr-angles', 'corresponding angles', 'góc tương ứng (tam giác đồng dạng)', CH, 'Corresponding angles of similar triangles are equal.', ''),
 ('g8-corr-sides', 'corresponding sides', 'cạnh tương ứng', CH, 'Corresponding sides are proportional.', ''),
 ('g8-scale-factor', 'scale factor (ratio of similarity)', 'tỉ số đồng dạng', CH, 'The scale factor is DE/AB = 2.', '\\(k\\)'),
 ('g8-sim-statement', 'similarity statement', 'kí hiệu đồng dạng', CH, 'Write the similarity statement with the vertices in order.', ''),
])
load_vocab()

T1 = FIGT({'A': (1.0, 1.6), 'B': (0, 0), 'C': (2.0, 0), 'D': (4.5, 2.4), 'E': (3.0, 0), 'F': (6.0, 0)}, segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('D', 'E'), ('E', 'F'), ('F', 'D')], px=320,
          cap=('\\(\\triangle ABC\\backsim\\triangle DEF\\) with scale factor \\(k=\\dfrac{3}{2}\\).', '\\(\\triangle ABC\\backsim\\triangle DEF\\) theo tỉ số \\(k=\\dfrac{3}{2}\\).'))
T2 = FIGT({'K': (1.4, 2.8), 'L': (0, 0), 'M': (3.6, 0), 'N': (0.7, 1.4), 'P': (2.5, 1.4)}, segs=[('K', 'L'), ('L', 'M'), ('M', 'K'), ('N', 'P')],
          cap=('\\(NP\\parallel LM\\Rightarrow\\triangle KNP\\backsim\\triangle KLM\\).', '\\(NP\\parallel LM\\Rightarrow\\triangle KNP\\backsim\\triangle KLM\\).'))
from fractions import Fraction as F
assert F(6 * 9, 4) == F(27, 2) and 18 * F(3, 2) == 27 and F(4, 10) * 15 == 6

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Thales’ theorem (Lesson 15)', 'định lí Thalès (Bài 15)'))
goals = [
 (r'state the definition of similar triangles and write a similarity statement;', r'nêu được định nghĩa [[hai tam giác đồng dạng]] và viết đúng [[kí hiệu đồng dạng]];'),
 (r'find the scale factor and use it for sides and perimeters;', r'xác định [[tỉ số đồng dạng]], dùng để tính cạnh và chu vi;'),
 (r'use the theorem: a line parallel to a side cuts off a similar triangle.', r'dùng định lí: đường thẳng song song với một cạnh tạo ra tam giác đồng dạng.')]
vocab = [
 (r'<b>similar triangles</b> – corresponding angles equal and corresponding sides proportional.', r'[[Hai tam giác đồng dạng]] – các góc tương ứng bằng nhau, các cạnh tương ứng tỉ lệ.'),
 (r'<b>corresponding vertices / angles / sides</b> – written in the same order in the statement.', r'[[Đỉnh tương ứng]], [[góc tương ứng|góc tương ứng (tam giác đồng dạng)]], [[cạnh tương ứng]] – viết theo cùng thứ tự trong kí hiệu.'),
 (r'<b>scale factor</b> \(k\) – the common ratio of corresponding sides.', r'[[Tỉ số đồng dạng]] \(k\) – tỉ số chung của các cạnh tương ứng.'),
 (r'<b>similarity statement</b> – \(\triangle ABC\backsim\triangle DEF\).', r'[[Kí hiệu đồng dạng]] – \(\triangle ABC\backsim\triangle DEF\).')]
phrases = [
 (r'<b>Triangle \(ABC\) is similar to triangle \(DEF\).</b>', r'Tam giác \(ABC\) đồng dạng với tam giác \(DEF\).'),
 (r'<b>The scale factor is \(\dfrac{3}{2}\).</b>', r'Tỉ số đồng dạng là \(\dfrac{3}{2}\).'),
 (r'<b>Corresponding sides are proportional.</b>', r'Các cạnh tương ứng tỉ lệ.'),
 (r'<b>List the corresponding angles.</b>', r'Kể tên các cặp góc tương ứng.')]
review = (T(r'<b>Lesson 15.</b> If \(NP\parallel LM\) then \(\dfrac{KN}{KL}=\dfrac{KP}{KM}\).', r'<b>Bài 15.</b> Nếu \(NP\parallel LM\) thì \(\dfrac{KN}{KL}=\dfrac{KP}{KM}\).'))

theory = '<h3>33.1 %s</h3>' % TI('Similar triangles', 'Hai tam giác đồng dạng')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'\(\triangle ABC\backsim\triangle DEF\) if \(\widehat{A}=\widehat{D}\), \(\widehat{B}=\widehat{E}\), \(\widehat{C}=\widehat{F}\) and \(\dfrac{DE}{AB}=\dfrac{EF}{BC}=\dfrac{FD}{CA}=k\). \(k\) is the scale factor.', r'\(\triangle ABC\backsim\triangle DEF\) nếu \(\widehat{A}=\widehat{D}\), \(\widehat{B}=\widehat{E}\), \(\widehat{C}=\widehat{F}\) và \(\dfrac{DE}{AB}=\dfrac{EF}{BC}=\dfrac{FD}{CA}=k\). \(k\) là tỉ số đồng dạng.'),
  T1,
  T(r'Properties: every triangle is similar to itself; if \(\triangle DEF\backsim\triangle ABC\) with ratio \(k\), then \(\triangle ABC\backsim\triangle DEF\) with ratio \(\dfrac{1}{k}\); similarity is transitive. The ratio of perimeters equals \(k\).', r'Tính chất: mỗi tam giác đồng dạng với chính nó; nếu \(\triangle DEF\backsim\triangle ABC\) theo tỉ số \(k\) thì \(\triangle ABC\backsim\triangle DEF\) theo tỉ số \(\dfrac{1}{k}\); có tính bắc cầu. Tỉ số chu vi bằng \(k\).'))
theory += '<h3>33.2 %s</h3>' % TI('A parallel line gives similar triangles', 'Định lí')
theory += BOX('mint', ('Theorem', 'Định lí'),
  T(r'A line parallel to one side of a triangle and meeting the other two sides cuts off a triangle similar to the given triangle.', r'Một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại thì tạo thành một tam giác mới đồng dạng với tam giác đã cho.'), T2)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Corresponding parts', 'Các yếu tố tương ứng'),
  T(r'Given \(\triangle MNP\backsim\triangle HIK\). List the equal angles and the proportional sides.', r'Cho \(\triangle MNP\backsim\triangle HIK\). Viết các góc bằng nhau và các cạnh tỉ lệ.'),
  ('Same order of letters.', 'Theo đúng thứ tự các chữ cái.'),
  [T(r'\(\widehat{M}=\widehat{H}\), \(\widehat{N}=\widehat{I}\), \(\widehat{P}=\widehat{K}\); \(\dfrac{HI}{MN}=\dfrac{IK}{NP}=\dfrac{KH}{PM}\).', r'\(\widehat{M}=\widehat{H}\), \(\widehat{N}=\widehat{I}\), \(\widehat{P}=\widehat{K}\); \(\dfrac{HI}{MN}=\dfrac{IK}{NP}=\dfrac{KH}{PM}\).')],
  T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Finding a side', 'Tính cạnh'),
  T(r'\(\triangle ABC\backsim\triangle DEF\), \(AB=4\), \(BC=6\), \(DE=9\) (cm). Find the scale factor and \(EF\).', r'\(\triangle ABC\backsim\triangle DEF\), \(AB=4\), \(BC=6\), \(DE=9\) (cm). Tìm tỉ số đồng dạng và \(EF\).'),
  (r'\(k=\dfrac{DE}{AB}\).', r'\(k=\dfrac{DE}{AB}\).'),
  [T(r'\(k=\dfrac{9}{4}\); \(EF=k\cdot BC=\dfrac{9}{4}\cdot 6=13.5\) cm.', r'\(k=\dfrac{9}{4}\); \(EF=k\cdot BC=\dfrac{9}{4}\cdot 6=13{,}5\) cm.')],
  T(r'\(k=\dfrac{9}{4}\), \(EF=13.5\) cm.', r'\(k=\dfrac{9}{4}\), \(EF=13{,}5\) cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Perimeters', 'Chu vi'),
  T(r'\(\triangle DEF\backsim\triangle ABC\) with scale factor \(\dfrac{3}{2}\). The perimeter of \(\triangle ABC\) is 18 cm. Find the perimeter of \(\triangle DEF\).', r'\(\triangle DEF\backsim\triangle ABC\) theo tỉ số \(\dfrac{3}{2}\). Chu vi \(\triangle ABC\) là 18 cm. Tính chu vi \(\triangle DEF\).'),
  ('Perimeters have the same ratio.', 'Tỉ số chu vi bằng tỉ số đồng dạng.'),
  [T(r'\(18\cdot\dfrac{3}{2}=27\) cm.', r'\(18\cdot\dfrac{3}{2}=27\) cm.')], T(r'27 cm.', r'27 cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A parallel line', 'Đường thẳng song song'),
  T(r'In \(\triangle KLM\), \(NP\parallel LM\) (\(N\in KL\), \(P\in KM\)), \(KN=4\), \(NL=6\), \(LM=15\) (cm). Find \(NP\).', r'Trong \(\triangle KLM\), \(NP\parallel LM\) (\(N\in KL\), \(P\in KM\)), \(KN=4\), \(NL=6\), \(LM=15\) (cm). Tính \(NP\).'),
  (r'\(\triangle KNP\backsim\triangle KLM\).', r'\(\triangle KNP\backsim\triangle KLM\).'),
  [T(r'\(\dfrac{NP}{LM}=\dfrac{KN}{KL}=\dfrac{4}{10}\Rightarrow NP=\dfrac{4}{10}\cdot 15=6\) cm.', r'\(\dfrac{NP}{LM}=\dfrac{KN}{KL}=\dfrac{4}{10}\Rightarrow NP=\dfrac{4}{10}\cdot 15=6\) cm.')],
  T(r'6 cm.', r'6 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Two parallel lines', 'Hai đường song song'),
  T(r'In \(\triangle ABC\), \(AB=12\) cm, \(BC=18\) cm. Points \(M_1, M_2\) on \(AB\) with \(AM_1=4\), \(AM_2=8\); lines through them parallel to \(BC\) meet \(AC\). Find the lengths of the two parallel segments.', r'Trong \(\triangle ABC\), \(AB=12\) cm, \(BC=18\) cm. Trên \(AB\) lấy \(M_1, M_2\) với \(AM_1=4\), \(AM_2=8\); các đường thẳng qua chúng song song với \(BC\) cắt \(AC\). Tính độ dài hai đoạn song song đó.'),
  ('Each cuts off a similar triangle.', 'Mỗi đường tạo ra một tam giác đồng dạng.'),
  [T(r'Ratios \(\dfrac{4}{12}=\dfrac{1}{3}\) and \(\dfrac{8}{12}=\dfrac{2}{3}\): lengths \(18\cdot\dfrac{1}{3}=6\) cm and \(18\cdot\dfrac{2}{3}=12\) cm.', r'Tỉ số \(\dfrac{4}{12}=\dfrac{1}{3}\) và \(\dfrac{8}{12}=\dfrac{2}{3}\): độ dài \(18\cdot\dfrac{1}{3}=6\) cm và \(18\cdot\dfrac{2}{3}=12\) cm.')],
  T(r'6 cm and 12 cm.', r'6 cm và 12 cm.'))

_SETS = sp_g8h.BANK(sp_g8h.L33_GROUPS, start=1, seeds=(8331, 8332, 8333))
practice = LEVEL_PRACTICE(sp_g8h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Wrong order of vertices.</b> In \(\triangle ABC\backsim\triangle DEF\), \(A\longleftrightarrow D\), \(B\longleftrightarrow E\), \(C\longleftrightarrow F\).', r'<b>Sai thứ tự đỉnh.</b> Trong \(\triangle ABC\backsim\triangle DEF\): \(A\longleftrightarrow D\), \(B\longleftrightarrow E\), \(C\longleftrightarrow F\).'),
 (r'<b>Inverting the scale factor.</b> The ratio of \(\triangle DEF\) to \(\triangle ABC\) is \(\dfrac{DE}{AB}\).', r'<b>Lấy ngược tỉ số.</b> Tỉ số đồng dạng của \(\triangle DEF\) với \(\triangle ABC\) là \(\dfrac{DE}{AB}\).'),
 (r'<b>Using \(\dfrac{KN}{NL}\) for \(\dfrac{NP}{LM}\).</b> Use \(\dfrac{KN}{KL}\) (part over whole side).', r'<b>Dùng \(\dfrac{KN}{NL}\) cho \(\dfrac{NP}{LM}\).</b> Phải dùng \(\dfrac{KN}{KL}\).'),
 (r'<b>Similar is not congruent.</b> Similar triangles may have different sizes.', r'<b>Đồng dạng không phải bằng nhau.</b> Hai tam giác đồng dạng có thể khác kích thước.')]
summary = [
 (r'\(\triangle ABC\backsim\triangle DEF\): equal corresponding angles, proportional corresponding sides with ratio \(k\).', r'\(\triangle ABC\backsim\triangle DEF\): góc tương ứng bằng nhau, cạnh tương ứng tỉ lệ với tỉ số \(k\).'),
 (r'Ratio of perimeters \(=k\).', r'Tỉ số chu vi \(=k\).'),
 (r'A line parallel to a side cuts off a similar triangle.', r'Đường thẳng song song với một cạnh tạo ra tam giác đồng dạng.'),
 (r'Key English: similar triangles, corresponding vertices / angles / sides, scale factor, similarity statement.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hai tam giác đồng dạng]], [[đỉnh tương ứng]], [[góc tương ứng|góc tương ứng (tam giác đồng dạng)]], [[cạnh tương ứng]], [[tỉ số đồng dạng]], [[kí hiệu đồng dạng]].')]
checks = [
 (r'I can write a similarity statement correctly.', r'Em viết đúng kí hiệu đồng dạng.'),
 (r'I can find the scale factor, sides and perimeters.', r'Em tính được tỉ số đồng dạng, cạnh và chu vi.'),
 (r'I can use a parallel line to find similar triangles.', r'Em dùng được đường thẳng song song để có tam giác đồng dạng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Similar Triangles', title_vi='Hai tam giác đồng dạng', topic=TOPIC,
       folder='similar-triangles', file='similar-triangles', catalog_title_vi='Hai tam giác đồng dạng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Definition of similar triangles; scale factor; a parallel line cuts off a similar triangle.', level='Intermediate', minutes=45,
       description_vi='Bài 33 – Định nghĩa hai tam giác đồng dạng, tỉ số đồng dạng; định lí về đường thẳng song song với một cạnh.',
       tags_vi=['tam giác đồng dạng', 'tỉ số đồng dạng'],
       prerequisites=['g8-thales-01'], tags=['similar triangles', 'scale factor'], order=330)
