# -*- coding: utf-8 -*-
"""Nội dung bài g8-thales-03 = Toán 8 KNTT, Bài 17: Tính chất đường phân giác của tam giác – CHỈ NỘI DUNG.
Tiếng Anh chuyên ngành: TLTA Toán 8 (2026), Chapter 4 – Lesson 17, tr. 67–70 (angle bisector of a triangle, adjacent sides,
divide in the ratio, auxiliary line, perimeter; Triangle-Angle-Bisector Theorem)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8c
from sp_g8b import FIGT

LID = 'g8-thales-03'
CH = 'Định lí Thalès'
TOPIC = ("Thales' Theorem", CH)
ensure_vocab([
 ('g8-tri-bisector', 'angle bisector of a triangle', 'đường phân giác của tam giác', CH, 'AD is the angle bisector of triangle ABC from vertex A (D on BC).', ''),
 ('g8-bisector-thm', 'Triangle-Angle-Bisector Theorem', 'tính chất đường phân giác', CH, 'By the Triangle-Angle-Bisector Theorem, DB/DC = AB/AC.', '\\(\\dfrac{DB}{DC}=\\dfrac{AB}{AC}\\)'),
 ('g8-adj-sides-tri', 'adjacent sides (of an angle)', 'hai cạnh kề (của góc)', CH, 'AB and AC are the sides adjacent to angle A.', ''),
 ('g8-divide-ratio', 'divide in the ratio', 'chia theo tỉ số', CH, 'Point D divides BC in the ratio 2 : 3.', ''),
 ('g8-aux-line', 'auxiliary line', 'đường kẻ phụ', CH, 'Draw an auxiliary line through B parallel to AD.', ''),
])
load_vocab()

_A, _B, _C = (1.2, 2.8), (0.0, 0.0), (5.0, 0.0)
_c = ((_A[0] - _B[0]) ** 2 + (_A[1] - _B[1]) ** 2) ** .5; _b = ((_A[0] - _C[0]) ** 2 + (_A[1] - _C[1]) ** 2) ** .5
_D = (5.0 * _c / (_b + _c), 0.0)
T1 = FIGT({'A': _A, 'B': _B, 'C': _C, 'D': _D}, segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('A', 'D')],
          cap=('\\(AD\\) bisects \\(\\widehat{BAC}\\): \\(\\dfrac{DB}{DC}=\\dfrac{AB}{AC}\\).', '\\(AD\\) là đường phân giác của \\(\\widehat{BAC}\\): \\(\\dfrac{DB}{DC}=\\dfrac{AB}{AC}\\).'))

# ---------- kiểm tra số liệu ----------
from fractions import Fraction as F
assert F(6, 9) == F(2, 3) and F(4 * 9, 6) == 6                     # Ví dụ 2
assert F(8, 12) == F(2, 3)                                          # Ví dụ 3
assert F(20 * 12, 30) == 8 and 20 - 8 == 12                         # Ví dụ 4
assert 70 - (12 + 18) == 40 and F(40 * 2, 5) == 16 and 40 - 16 == 24 and 16 + 24 > 30   # Ví dụ 5

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'),
            before=('Thales’ theorem (Lesson 15); angle bisectors (grade 7)', 'định lí Thalès (Bài 15); tia phân giác của góc (lớp 7)'))
goals = [
 (r'state the Triangle-Angle-Bisector Theorem;', r'phát biểu được [[tính chất đường phân giác]] của tam giác;'),
 (r'write the proportion given by an angle bisector and find ratios and lengths;', r'viết được tỉ lệ thức từ [[đường phân giác của tam giác]], tính được tỉ số và độ dài đoạn thẳng;'),
 (r'solve problems such as dividing a side in a given ratio or a triangular lot with a given perimeter.', r'giải bài toán [[chia|chia theo tỉ số]] một cạnh theo tỉ số, bài toán mảnh đất tam giác biết chu vi.')]
vocab = [
 (r'<b>angle bisector of a triangle</b> – the segment from a vertex to the opposite side that bisects the angle at that vertex.', r'[[Đường phân giác của tam giác]] – đoạn thẳng từ một đỉnh đến cạnh đối diện, chia góc ở đỉnh đó thành hai góc bằng nhau.'),
 (r'<b>adjacent sides</b> – the two sides that form the angle: \(AB\) and \(AC\) for angle \(A\).', r'[[Hai cạnh kề|hai cạnh kề (của góc)]] – hai cạnh tạo nên góc: \(AB\) và \(AC\) đối với góc \(A\).'),
 (r'<b>Triangle-Angle-Bisector Theorem</b> – \(\dfrac{DB}{DC}=\dfrac{AB}{AC}\).', r'[[Tính chất đường phân giác]] – \(\dfrac{DB}{DC}=\dfrac{AB}{AC}\).'),
 (r'<b>divide in the ratio</b> – \(D\) divides \(BC\) in the ratio \(2:3\) if \(\dfrac{DB}{DC}=\dfrac{2}{3}\).', r'[[Chia theo tỉ số]] – \(D\) chia \(BC\) theo tỉ số \(2:3\) nếu \(\dfrac{DB}{DC}=\dfrac{2}{3}\).'),
 (r'<b>auxiliary line</b> – an extra line drawn to help a proof.', r'[[Đường kẻ phụ]] – đường thẳng vẽ thêm để chứng minh.'),
 (r'<b>perimeter</b> – the sum of the side lengths.', r'[[Chu vi]] – tổng độ dài các cạnh.')]
phrases = [
 (r'<b>Segment \(AD\) bisects \(\widehat{BAC}\).</b>', r'Đoạn \(AD\) là đường phân giác của \(\widehat{BAC}\).'),
 (r'<b>Name the side opposite \(\widehat{A}\).</b>', r'Kể tên cạnh đối diện với góc \(A\).'),
 (r'<b>By the Triangle-Angle-Bisector Theorem, \(\dfrac{DB}{DC}=\dfrac{AB}{AC}\).</b>', r'Theo tính chất đường phân giác, \(\dfrac{DB}{DC}=\dfrac{AB}{AC}\).'),
 (r'<b>Using cross products, we obtain \(DB\cdot AC=DC\cdot AB\).</b>', r'Nhân chéo, ta được \(DB\cdot AC=DC\cdot AB\).'),
 (r'<b>Determine whether \(AD\) bisects \(\widehat{BAC}\).</b>', r'Xác định xem \(AD\) có là đường phân giác của \(\widehat{BAC}\) không.')]
review = (T(r'<b>Angle bisector (grade 7).</b> Ray \(AD\) bisects \(\widehat{BAC}\) if \(\widehat{BAD}=\widehat{DAC}=\dfrac{1}{2}\widehat{BAC}\).', r'<b>Tia phân giác (lớp 7).</b> Tia \(AD\) là tia phân giác của \(\widehat{BAC}\) nếu \(\widehat{BAD}=\widehat{DAC}=\dfrac{1}{2}\widehat{BAC}\).'))

theory = '<h3>17.1 %s</h3>' % TI('The Triangle-Angle-Bisector Theorem', 'Tính chất đường phân giác của tam giác')
theory += BOX('mint', ('Theorem', 'Định lí'),
  T(r'In a triangle, the bisector of an angle divides the opposite side into two segments proportional to the two adjacent sides.', r'Trong tam giác, đường phân giác của một góc chia cạnh đối diện thành hai đoạn thẳng tỉ lệ với hai cạnh kề hai đoạn ấy.'),
  T(r'\(AD\) bisects \(\widehat{BAC}\) (\(D\in BC\)) \(\Rightarrow \dfrac{DB}{DC}=\dfrac{AB}{AC}\) (equivalently \(\dfrac{DB}{AB}=\dfrac{DC}{AC}\)).', r'\(AD\) là đường phân giác của \(\widehat{BAC}\) (\(D\in BC\)) \(\Rightarrow \dfrac{DB}{DC}=\dfrac{AB}{AC}\) (hay \(\dfrac{DB}{AB}=\dfrac{DC}{AC}\)).'),
  T1)
theory += BOX('blue', ('Why is it true?', 'Vì sao đúng?'),
  T(r'Draw an auxiliary line through \(B\) parallel to \(AD\), meeting line \(AC\) at \(E\). Then \(\widehat{ABE}=\widehat{BAD}=\widehat{DAC}=\widehat{AEB}\), so \(AE=AB\). By Thales’ theorem in triangle \(CBE\): \(\dfrac{DB}{DC}=\dfrac{AE}{AC}=\dfrac{AB}{AC}\).', r'Qua \(B\) kẻ [[đường kẻ phụ|đường kẻ phụ]] song song với \(AD\), cắt đường thẳng \(AC\) tại \(E\). Khi đó \(\widehat{ABE}=\widehat{BAD}=\widehat{DAC}=\widehat{AEB}\) nên \(AE=AB\). Theo định lí Thalès trong tam giác \(CBE\): \(\dfrac{DB}{DC}=\dfrac{AE}{AC}=\dfrac{AB}{AC}\).'))
theory += '<h3>17.2 %s</h3>' % TI('Finding the two segments', 'Tính hai đoạn thẳng')
theory += BOX('blue', ('Method', 'Cách làm'),
  T(r'If \(AB=c\), \(AC=b\), \(BC=a\): \(\dfrac{DB}{c}=\dfrac{DC}{b}=\dfrac{DB+DC}{b+c}=\dfrac{a}{b+c}\), so \(DB=\dfrac{ac}{b+c}\), \(DC=\dfrac{ab}{b+c}\).', r'Nếu \(AB=c\), \(AC=b\), \(BC=a\): \(\dfrac{DB}{c}=\dfrac{DC}{b}=\dfrac{DB+DC}{b+c}=\dfrac{a}{b+c}\), nên \(DB=\dfrac{ac}{b+c}\), \(DC=\dfrac{ab}{b+c}\).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'Each segment goes with the side next to it: \(DB\) with \(AB\), \(DC\) with \(AC\). The bisector does not cut \(BC\) at its midpoint unless \(AB=AC\).', r'Mỗi đoạn đi với cạnh kề nó: \(DB\) với \(AB\), \(DC\) với \(AC\). Đường phân giác không cắt \(BC\) tại trung điểm, trừ khi \(AB=AC\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Writing the proportion', 'Viết tỉ lệ thức'),
  T(r'In triangle \(MNP\), \(MK\) bisects \(\widehat{NMP}\) (\(K\in NP\)). Write the proportion given by the Triangle-Angle-Bisector Theorem.', r'Tam giác \(MNP\) có \(MK\) là đường phân giác của \(\widehat{NMP}\) (\(K\in NP\)). Viết tỉ lệ thức suy ra từ tính chất đường phân giác.'),
  ('Each segment with its adjacent side.', 'Mỗi đoạn đi với cạnh kề nó.'),
  [T(r'\(K\) divides \(NP\) into \(KN\) (next to \(MN\)) and \(KP\) (next to \(MP\)).', r'\(K\) chia \(NP\) thành \(KN\) (kề \(MN\)) và \(KP\) (kề \(MP\)).'),
   T(r'\(\dfrac{KN}{KP}=\dfrac{MN}{MP}\).', r'\(\dfrac{KN}{KP}=\dfrac{MN}{MP}\).')],
  T(r'\(\dfrac{KN}{KP}=\dfrac{MN}{MP}\).', r'\(\dfrac{KN}{KP}=\dfrac{MN}{MP}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Ratio and length', 'Tỉ số và độ dài'),
  T(r'Triangle \(ABC\) has \(AB=6\) cm, \(AC=9\) cm; \(AD\) bisects angle \(A\) (\(D\in BC\)) and \(DB=4\) cm. Find \(\dfrac{DB}{DC}\) and \(DC\).', r'Tam giác \(ABC\) có \(AB=6\) cm, \(AC=9\) cm; \(AD\) là đường phân giác của góc \(A\) (\(D\in BC\)) và \(DB=4\) cm. Tính \(\dfrac{DB}{DC}\) và \(DC\).'),
  ('Use the theorem, then cross products.', 'Dùng tính chất rồi nhân chéo.'),
  [T(r'\(\dfrac{DB}{DC}=\dfrac{AB}{AC}=\dfrac{6}{9}=\dfrac{2}{3}\).', r'\(\dfrac{DB}{DC}=\dfrac{AB}{AC}=\dfrac{6}{9}=\dfrac{2}{3}\).'),
   T(r'\(\dfrac{4}{DC}=\dfrac{2}{3}\Rightarrow DC=\dfrac{4\cdot 3}{2}=6\) cm.', r'\(\dfrac{4}{DC}=\dfrac{2}{3}\Rightarrow DC=\dfrac{4\cdot 3}{2}=6\) cm.')],
  T(r'\(\dfrac{DB}{DC}=\dfrac{2}{3}\), \(DC=6\) cm.', r'\(\dfrac{DB}{DC}=\dfrac{2}{3}\), \(DC=6\) cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('A bisector from another vertex', 'Phân giác xuất phát từ đỉnh khác'),
  T(r'Triangle \(ABC\) has \(AB=8\) cm, \(BC=12\) cm. The bisector of angle \(B\) meets \(AC\) at \(E\). Find \(\dfrac{EA}{EC}\).', r'Tam giác \(ABC\) có \(AB=8\) cm, \(BC=12\) cm. Đường phân giác của góc \(B\) cắt \(AC\) tại \(E\). Tính \(\dfrac{EA}{EC}\).'),
  (r'The adjacent sides of angle \(B\) are \(BA\) and \(BC\).', r'Hai cạnh kề của góc \(B\) là \(BA\) và \(BC\).'),
  [T(r'\(\dfrac{EA}{EC}=\dfrac{BA}{BC}=\dfrac{8}{12}=\dfrac{2}{3}\).', r'\(\dfrac{EA}{EC}=\dfrac{BA}{BC}=\dfrac{8}{12}=\dfrac{2}{3}\).')],
  T(r'\(\dfrac{EA}{EC}=\dfrac{2}{3}\).', r'\(\dfrac{EA}{EC}=\dfrac{2}{3}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Dividing a side', 'Chia một cạnh theo tỉ số'),
  T(r'Triangle \(ABC\) has \(AB=12\) cm, \(AC=18\) cm, \(BC=20\) cm. The bisector of angle \(A\) meets \(BC\) at \(D\). Find \(DB\) and \(DC\).', r'Tam giác \(ABC\) có \(AB=12\) cm, \(AC=18\) cm, \(BC=20\) cm. Đường phân giác của góc \(A\) cắt \(BC\) tại \(D\). Tính \(DB\) và \(DC\).'),
  ('Use the property of equal ratios.', 'Dùng tính chất dãy tỉ số bằng nhau.'),
  [T(r'\(\dfrac{DB}{12}=\dfrac{DC}{18}=\dfrac{DB+DC}{12+18}=\dfrac{20}{30}=\dfrac{2}{3}\).', r'\(\dfrac{DB}{12}=\dfrac{DC}{18}=\dfrac{DB+DC}{12+18}=\dfrac{20}{30}=\dfrac{2}{3}\).'),
   T(r'\(DB=12\cdot\dfrac{2}{3}=8\) cm, \(DC=18\cdot\dfrac{2}{3}=12\) cm.', r'\(DB=12\cdot\dfrac{2}{3}=8\) cm, \(DC=18\cdot\dfrac{2}{3}=12\) cm.')],
  T(r'\(DB=8\) cm, \(DC=12\) cm.', r'\(DB=8\) cm, \(DC=12\) cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A triangular lot', 'Mảnh đất hình tam giác'),
  T(r'A triangular community lot \(ABC\) has a perimeter of \(70\) m. A tape stretched from \(A\) along the bisector of angle \(A\) divides \(BC\) into \(BD=12\) m and \(DC=18\) m. Find \(AB\) and \(AC\).', r'Một mảnh đất sinh hoạt cộng đồng hình tam giác \(ABC\) có chu vi \(70\) m. Căng thước dây từ \(A\) theo đường phân giác của góc \(A\), dây chia \(BC\) thành \(BD=12\) m và \(DC=18\) m. Tính \(AB\) và \(AC\).'),
  (r'Use the perimeter for \(AB+AC\), the theorem for \(AB:AC\).', r'Chu vi cho \(AB+AC\), tính chất cho tỉ số \(AB:AC\).'),
  [T(r'\(BC=12+18=30\) m, so \(AB+AC=70-30=40\) m.', r'\(BC=12+18=30\) m nên \(AB+AC=70-30=40\) m.'),
   T(r'\(\dfrac{AB}{AC}=\dfrac{DB}{DC}=\dfrac{12}{18}=\dfrac{2}{3}\Rightarrow \dfrac{AB}{2}=\dfrac{AC}{3}=\dfrac{40}{5}=8\).', r'\(\dfrac{AB}{AC}=\dfrac{DB}{DC}=\dfrac{12}{18}=\dfrac{2}{3}\Rightarrow \dfrac{AB}{2}=\dfrac{AC}{3}=\dfrac{40}{5}=8\).'),
   T(r'\(AB=16\) m, \(AC=24\) m.', r'\(AB=16\) m, \(AC=24\) m.')],
  T(r'\(AB=16\) m, \(AC=24\) m.', r'\(AB=16\) m, \(AC=24\) m.'))

_SETS = sp_g8c.BANK(sp_g8c.L17_GROUPS, start=1, seeds=(8171, 8172, 8173))
practice = LEVEL_PRACTICE(sp_g8c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Pairing a segment with the wrong side.</b> \(\dfrac{DB}{DC}=\dfrac{AC}{AB}\) is wrong; \(DB\) goes with \(AB\).', r'<b>Ghép sai đoạn với cạnh.</b> Viết \(\dfrac{DB}{DC}=\dfrac{AC}{AB}\) là sai; \(DB\) đi với \(AB\).'),
 (r'<b>Assuming \(D\) is the midpoint.</b> That is true only when \(AB=AC\).', r'<b>Cho rằng \(D\) là trung điểm.</b> Điều đó chỉ đúng khi \(AB=AC\).'),
 (r'<b>Using the wrong vertex.</b> The bisector of angle \(B\) divides \(AC\) in the ratio \(BA:BC\).', r'<b>Nhầm đỉnh.</b> Phân giác của góc \(B\) chia \(AC\) theo tỉ số \(BA:BC\).'),
 (r'<b>Forgetting \(BC=DB+DC\).</b> When \(BC\) is given, add the two ratios: \(\dfrac{DB}{AB}=\dfrac{DC}{AC}=\dfrac{BC}{AB+AC}\).', r'<b>Quên \(BC=DB+DC\).</b> Khi biết \(BC\), dùng dãy tỉ số bằng nhau: \(\dfrac{DB}{AB}=\dfrac{DC}{AC}=\dfrac{BC}{AB+AC}\).')]
summary = [
 (r'Triangle-Angle-Bisector Theorem: \(AD\) bisects \(\widehat{A}\Rightarrow \dfrac{DB}{DC}=\dfrac{AB}{AC}\).', r'Tính chất đường phân giác: \(AD\) là phân giác của \(\widehat{A}\Rightarrow \dfrac{DB}{DC}=\dfrac{AB}{AC}\).'),
 (r'\(DB=\dfrac{BC\cdot AB}{AB+AC}\), \(DC=\dfrac{BC\cdot AC}{AB+AC}\).', r'\(DB=\dfrac{BC\cdot AB}{AB+AC}\), \(DC=\dfrac{BC\cdot AC}{AB+AC}\).'),
 (r'The proof uses an auxiliary line parallel to the bisector and Thales’ theorem.', r'Chứng minh dùng đường kẻ phụ song song với đường phân giác và định lí Thalès.'),
 (r'Key English: angle bisector, adjacent sides, divide in the ratio, auxiliary line, perimeter.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đường phân giác của tam giác]], [[hai cạnh kề|hai cạnh kề (của góc)]], [[chia theo tỉ số]], [[đường kẻ phụ]], [[chu vi]], [[tính chất đường phân giác]].')]
checks = [
 (r'I can write the proportion given by an angle bisector.', r'Em viết được tỉ lệ thức từ đường phân giác của tam giác.'),
 (r'I can find the two segments on the opposite side.', r'Em tính được hai đoạn thẳng trên cạnh đối diện.'),
 (r'I can solve problems with perimeters and bisectors.', r'Em giải được bài toán về chu vi và đường phân giác.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Triangle-Angle-Bisector Theorem', title_vi='Tính chất đường phân giác của tam giác', topic=TOPIC,
       folder='thales', file='angle-bisector-theorem', catalog_title_vi='Tính chất đường phân giác của tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The angle bisector of a triangle divides the opposite side in the ratio of the adjacent sides.', level='Intermediate', minutes=45,
       description_vi='Bài 17 – Tính chất đường phân giác của tam giác: chia cạnh đối diện thành hai đoạn tỉ lệ với hai cạnh kề; bài toán chu vi.',
       tags_vi=['đường phân giác', 'tỉ số', 'định lí Thalès'],
       prerequisites=['g8-thales-01'], tags=['angle bisector', 'triangle-angle-bisector theorem', 'ratio'], order=170)
