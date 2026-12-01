# -*- coding: utf-8 -*-
"""Nội dung bài g8-thales-02 = Toán 8 KNTT, Bài 16: Đường trung bình của tam giác – CHỈ NỘI DUNG.
Tiếng Anh chuyên ngành: TLTA Toán 8 (2026), Chapter 4 – Lesson 16, tr. 62–66; Part 3 "The Triangle Midsegment Theorem" (tr. 168).
Thuật ngữ: midsegment (also called midline) – GV chốt Q1 (27/11/2026): để cả hai tên."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8c
from sp_g8b import FIGT

LID = 'g8-thales-02'
CH = 'Định lí Thalès'
TOPIC = ("Thales' Theorem", CH)
ensure_vocab([
 ('g8-midsegment', 'midsegment (midline) of a triangle', 'đường trung bình (lớp 8)', CH, 'MN joins the midpoints of AB and AC, so MN is a midsegment of triangle ABC.', ''),
 ('g8-midseg-thm', 'Triangle Midsegment Theorem', 'định lí đường trung bình', CH, 'By the Triangle Midsegment Theorem, MN is parallel to BC and MN = BC/2.', '\\(MN=\\dfrac{1}{2}BC\\)'),
 ('g8-half-length', 'half the length', 'bằng nửa (độ dài)', CH, 'The midsegment is half the length of the third side.', ''),
 ('g8-perimeter', 'perimeter', 'chu vi', CH, 'The perimeter of a triangle is the sum of its three sides.', ''),
])
load_vocab()

_A, _B, _C = (1.6, 3.0), (0.0, 0.0), (5.0, 0.0)
T1 = FIGT({'A': _A, 'B': _B, 'C': _C, 'M': (0.8, 1.5), 'N': (3.3, 1.5)}, segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('M', 'N')],
          cap=('\\(M\\), \\(N\\) are the midpoints of \\(AB\\), \\(AC\\): \\(MN\\) is a midsegment.', '\\(M\\), \\(N\\) là trung điểm của \\(AB\\), \\(AC\\): \\(MN\\) là đường trung bình.'))
T2 = FIGT({'O': (2.2, 3.2), 'P': (0.0, 0.0), 'Q': (5.0, 0.4), 'M': (1.1, 1.6), 'N': (3.6, 1.8)}, segs=[('O', 'P'), ('O', 'Q'), ('M', 'N')], dash=[('P', 'Q')],
          cap=('\\(PQ\\) across the lake: \\(M\\), \\(N\\) are the midpoints of \\(OP\\), \\(OQ\\).', 'Khoảng cách \\(PQ\\) qua hồ: \\(M\\), \\(N\\) là trung điểm của \\(OP\\), \\(OQ\\).'))

# ---------- kiểm tra số liệu ----------
from fractions import Fraction as F
assert F(9, 2) == F(9, 2)                                          # Ví dụ 2: MN = 4,5
assert F(10, 2) == 5 and F(12, 2) == 6                             # Ví dụ 3
assert 2 * (2 * 4 + 3) == 6 * 4 - 2 == 22                          # Ví dụ 4: x = 4, MN = 11, BC = 22
assert 2 * 38 == 76                                                # Ví dụ 5

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'),
            before=('Thales’ theorem (Lesson 15); parallelograms (Lesson 12)', 'định lí Thalès (Bài 15); hình bình hành (Bài 12)'))
goals = [
 (r'recognize the midsegments of a triangle;', r'nhận biết được [[đường trung bình|đường trung bình (lớp 8)]] của tam giác;'),
 (r'use the Triangle Midsegment Theorem to find lengths and to prove parallel lines;', r'dùng [[định lí đường trung bình]] để tính độ dài, chứng minh hai đường thẳng song song;'),
 (r'solve practical problems such as measuring a distance across a lake.', r'giải bài toán thực tế như đo khoảng cách giữa hai điểm ở hai bờ hồ.')]
vocab = [
 (r'<b>midsegment (midline) of a triangle</b> – a segment joining the midpoints of two sides.', r'[[Đường trung bình|đường trung bình (lớp 8)]] của tam giác – đoạn thẳng nối trung điểm hai cạnh.'),
 (r'<b>endpoint</b> – each end of a segment; the endpoints of a midsegment are midpoints of two sides.', r'[[Đầu mút]] – mỗi đầu của đoạn thẳng; hai đầu mút của đường trung bình là trung điểm của hai cạnh.'),
 (r'<b>Triangle Midsegment Theorem</b> – a midsegment is parallel to the third side and half as long.', r'[[Định lí đường trung bình]] – đường trung bình song song với cạnh thứ ba và bằng nửa cạnh ấy.'),
 (r'<b>half the length</b> – \(MN=\dfrac{1}{2}BC\).', r'[[Bằng nửa|bằng nửa (độ dài)]] – \(MN=\dfrac{1}{2}BC\).'),
 (r'<b>midpoint</b> – the point dividing a segment into two equal parts.', r'[[Trung điểm]] – điểm chia đoạn thẳng thành hai phần bằng nhau.')]
phrases = [
 (r'<b>Identify the midsegment of triangle \(ABC\).</b>', r'Chỉ ra đường trung bình của tam giác \(ABC\).'),
 (r'<b>Name the endpoints of midsegment \(MN\).</b>', r'Kể tên hai đầu mút của đường trung bình \(MN\).'),
 (r'<b>Points \(M\) and \(N\) are the midpoints of \(AB\) and \(AC\), respectively.</b>', r'\(M\), \(N\) lần lượt là trung điểm của \(AB\), \(AC\).'),
 (r'<b>By the Triangle Midsegment Theorem, \(MN\parallel BC\) and \(MN=\dfrac{1}{2}BC\).</b>', r'Theo định lí đường trung bình, \(MN\parallel BC\) và \(MN=\dfrac{1}{2}BC\).'),
 (r'<b>The line through midpoint \(M\) that is parallel to \(BC\) meets \(AC\) at its midpoint.</b>', r'Đường thẳng qua trung điểm \(M\) và song song với \(BC\) cắt \(AC\) tại trung điểm của \(AC\).')]
review = (T(r'<b>Thales’ theorem (Lesson 15).</b> If \(MN\parallel BC\) (\(M\in AB\), \(N\in AC\)), then \(\dfrac{AM}{MB}=\dfrac{AN}{NC}\).', r'<b>Định lí Thalès (Bài 15).</b> Nếu \(MN\parallel BC\) (\(M\in AB\), \(N\in AC\)) thì \(\dfrac{AM}{MB}=\dfrac{AN}{NC}\).'))

theory = '<h3>16.1 %s</h3>' % TI('Midsegments of a triangle', 'Đường trung bình của tam giác')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'A <b>midsegment</b> (also called a <b>midline</b>) of a triangle is a segment joining the midpoints of two sides. Every triangle has three midsegments.', r'[[Đường trung bình|đường trung bình (lớp 8)]] của tam giác là đoạn thẳng nối trung điểm hai cạnh của tam giác. Mỗi tam giác có ba đường trung bình.'),
  T1)
theory += '<h3>16.2 %s</h3>' % TI('The Triangle Midsegment Theorem', 'Tính chất đường trung bình')
theory += BOX('mint', ('Theorem', 'Định lí'),
  T(r'The midsegment of a triangle is parallel to the third side and is half as long as that side: \(M\), \(N\) midpoints of \(AB\), \(AC\) \(\Rightarrow MN\parallel BC,\ MN=\dfrac{1}{2}BC\).', r'Đường trung bình của tam giác thì song song với cạnh thứ ba và bằng nửa cạnh đó: \(M\), \(N\) là trung điểm của \(AB\), \(AC\) \(\Rightarrow MN\parallel BC,\ MN=\dfrac{1}{2}BC\).'))
theory += BOX('blue', ('Remark', 'Nhận xét'),
  T(r'The line through the midpoint of one side, parallel to a second side, passes through the midpoint of the third side (by Thales’ theorem: \(\dfrac{AN}{NC}=\dfrac{AM}{MB}=1\)).', r'Đường thẳng đi qua trung điểm một cạnh và song song với cạnh thứ hai thì đi qua trung điểm của cạnh thứ ba (theo định lí Thalès: \(\dfrac{AN}{NC}=\dfrac{AM}{MB}=1\)).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'A segment from a vertex to the midpoint of the opposite side is a <b>median</b>, not a midsegment. A midsegment has both endpoints at midpoints.', r'Đoạn nối một đỉnh với trung điểm cạnh đối diện là đường trung tuyến, không phải đường trung bình. Đường trung bình có cả hai đầu mút là trung điểm.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Naming midsegments', 'Gọi tên đường trung bình'),
  T(r'In triangle \(ABC\), \(M\), \(N\), \(P\) are the midpoints of \(AB\), \(BC\), \(CA\). Name the three midsegments and the one parallel to \(AC\).', r'Tam giác \(ABC\) có \(M\), \(N\), \(P\) lần lượt là trung điểm của \(AB\), \(BC\), \(CA\). Kể tên ba đường trung bình và chỉ ra đường song song với \(AC\).'),
  ('Join midpoints two at a time.', 'Nối từng cặp trung điểm.'),
  [T(r'The midsegments are \(MN\), \(NP\), \(PM\).', r'Ba đường trung bình: \(MN\), \(NP\), \(PM\).'),
   T(r'\(MN\) joins the midpoints of \(AB\) and \(BC\), so \(MN\parallel AC\).', r'\(MN\) nối trung điểm của \(AB\) và \(BC\) nên \(MN\parallel AC\).')],
  T(r'\(MN, NP, PM\); \(MN\parallel AC\).', r'\(MN, NP, PM\); \(MN\parallel AC\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Length of a midsegment', 'Độ dài đường trung bình'),
  T(r'In triangle \(ABC\), \(M\), \(N\) are the midpoints of \(AB\), \(AC\), and \(BC=9\) cm. Find \(MN\).', r'Tam giác \(ABC\) có \(M\), \(N\) lần lượt là trung điểm của \(AB\), \(AC\) và \(BC=9\) cm. Tính \(MN\).'),
  ('Half of the third side.', 'Bằng nửa cạnh thứ ba.'),
  [T(r'\(MN\) is a midsegment, so \(MN=\dfrac{1}{2}BC=\dfrac{9}{2}=4.5\) cm.', r'\(MN\) là đường trung bình nên \(MN=\dfrac{1}{2}BC=\dfrac{9}{2}=4{,}5\) cm.')],
  T(r'\(MN=4.5\) cm.', r'\(MN=4{,}5\) cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('A line through a midpoint', 'Đường thẳng qua trung điểm'),
  T(r'In triangle \(ABC\), \(M\) is the midpoint of \(AB\). The line through \(M\) parallel to \(BC\) meets \(AC\) at \(N\). Given \(AC=10\) cm and \(BC=12\) cm, find \(AN\) and \(MN\).', r'Tam giác \(ABC\) có \(M\) là trung điểm của \(AB\). Đường thẳng qua \(M\) song song với \(BC\) cắt \(AC\) tại \(N\). Biết \(AC=10\) cm, \(BC=12\) cm. Tính \(AN\) và \(MN\).'),
  (r'First show \(N\) is a midpoint.', r'Trước hết chứng tỏ \(N\) là trung điểm.'),
  [T(r'The line through the midpoint \(M\) parallel to \(BC\) passes through the midpoint of \(AC\): \(AN=5\) cm.', r'Đường thẳng qua trung điểm \(M\) và song song với \(BC\) đi qua trung điểm của \(AC\): \(AN=5\) cm.'),
   T(r'\(MN\) is a midsegment: \(MN=\dfrac{12}{2}=6\) cm.', r'\(MN\) là đường trung bình: \(MN=\dfrac{12}{2}=6\) cm.')],
  T(r'\(AN=5\) cm, \(MN=6\) cm.', r'\(AN=5\) cm, \(MN=6\) cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('An equation with a midsegment', 'Lập phương trình với đường trung bình'),
  T(r'In triangle \(ABC\), \(M\), \(N\) are the midpoints of \(AB\), \(AC\); \(MN=2x+3\) and \(BC=6x-2\) (cm). Find \(x\), \(MN\) and \(BC\).', r'Tam giác \(ABC\) có \(M\), \(N\) lần lượt là trung điểm của \(AB\), \(AC\); \(MN=2x+3\), \(BC=6x-2\) (cm). Tìm \(x\), \(MN\) và \(BC\).'),
  ('\\(BC=2MN\\).', '\\(BC=2MN\\).'),
  [T(r'By the Triangle Midsegment Theorem, \(BC=2MN\): \(6x-2=2(2x+3)=4x+6\).', r'Theo định lí đường trung bình, \(BC=2MN\): \(6x-2=2(2x+3)=4x+6\).'),
   T(r'\(2x=8\Rightarrow x=4\); \(MN=2\cdot 4+3=11\) cm, \(BC=6\cdot 4-2=22\) cm.', r'\(2x=8\Rightarrow x=4\); \(MN=2\cdot 4+3=11\) cm, \(BC=6\cdot 4-2=22\) cm.')],
  T(r'\(x=4\), \(MN=11\) cm, \(BC=22\) cm.', r'\(x=4\), \(MN=11\) cm, \(BC=22\) cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Distance across a lake', 'Khoảng cách qua hồ'),
  T(r'A surveyor needs the distance \(PQ\) across a lake. From a point \(O\) she marks the midpoints \(M\) of \(OP\) and \(N\) of \(OQ\) (figure), then measures \(MN=38\) m. Find \(PQ\).', r'Cần đo khoảng cách \(PQ\) giữa hai điểm ở hai bờ hồ. Từ một điểm \(O\), người ta xác định trung điểm \(M\) của \(OP\), \(N\) của \(OQ\) (hình vẽ) rồi đo được \(MN=38\) m. Tính \(PQ\).'),
  (r'\(MN\) is a midsegment of triangle \(OPQ\).', r'\(MN\) là đường trung bình của tam giác \(OPQ\).'),
  [T2,
   T(r'In triangle \(OPQ\), \(MN\) joins the midpoints of \(OP\) and \(OQ\), so \(PQ=2MN=2\cdot 38=76\) m.', r'Trong tam giác \(OPQ\), \(MN\) nối trung điểm của \(OP\) và \(OQ\) nên \(PQ=2MN=2\cdot 38=76\) m.')],
  T(r'\(PQ=76\) m.', r'\(PQ=76\) m.'))

_SETS = sp_g8c.BANK(sp_g8c.L16_GROUPS, start=1, seeds=(8161, 8162, 8163))
practice = LEVEL_PRACTICE(sp_g8c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Median or midsegment?</b> A median joins a vertex to a midpoint; a midsegment joins two midpoints.', r'<b>Nhầm trung tuyến với đường trung bình.</b> Trung tuyến nối đỉnh với trung điểm; đường trung bình nối hai trung điểm.'),
 (r'<b>Doubling instead of halving.</b> \(MN=\dfrac{1}{2}BC\), so \(BC=2MN\), not the other way round.', r'<b>Nhân đôi thay vì chia đôi.</b> \(MN=\dfrac{1}{2}BC\) nên \(BC=2MN\), không phải ngược lại.'),
 (r'<b>Wrong parallel side.</b> \(MN\) (midpoints of \(AB\), \(AC\)) is parallel to \(BC\), the side it does not touch.', r'<b>Chọn sai cạnh song song.</b> \(MN\) (trung điểm \(AB\), \(AC\)) song song với \(BC\) – cạnh mà nó không có đầu mút.'),
 (r'<b>Using the theorem without two midpoints.</b> If only \(M\) is a midpoint, first use \(MN\parallel BC\) to show that \(N\) is a midpoint.', r'<b>Dùng định lí khi mới có một trung điểm.</b> Nếu chỉ biết \(M\) là trung điểm, hãy dùng \(MN\parallel BC\) để chứng tỏ \(N\) là trung điểm trước.')]
summary = [
 (r'Midsegment (midline): joins the midpoints of two sides; a triangle has three.', r'Đường trung bình: nối trung điểm hai cạnh; mỗi tam giác có ba đường trung bình.'),
 (r'Theorem: \(MN\parallel BC\), \(MN=\dfrac{1}{2}BC\).', r'Định lí: \(MN\parallel BC\), \(MN=\dfrac{1}{2}BC\).'),
 (r'A line through a midpoint parallel to a second side bisects the third side.', r'Đường thẳng qua trung điểm một cạnh, song song với cạnh thứ hai thì đi qua trung điểm cạnh thứ ba.'),
 (r'Key English: midsegment (midline), endpoint, midpoint, half the length, Triangle Midsegment Theorem.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đường trung bình|đường trung bình (lớp 8)]], [[đầu mút]], [[trung điểm]], [[bằng nửa|bằng nửa (độ dài)]], [[định lí đường trung bình]].')]
checks = [
 (r'I can identify the midsegments of a triangle.', r'Em nhận biết được các đường trung bình của tam giác.'),
 (r'I can use the Triangle Midsegment Theorem to find lengths and angles.', r'Em dùng được định lí đường trung bình để tính độ dài, số đo góc.'),
 (r'I can solve practical problems with midsegments.', r'Em giải được bài toán thực tế dùng đường trung bình.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Midsegments of Triangles', title_vi='Đường trung bình của tam giác', topic=TOPIC,
       folder='thales', file='triangle-midsegments', catalog_title_vi='Đường trung bình của tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Midsegments of a triangle and the Triangle Midsegment Theorem.', level='Intermediate', minutes=45,
       description_vi='Bài 16 – Đường trung bình của tam giác: định nghĩa, tính chất (song song và bằng nửa cạnh thứ ba); đo khoảng cách qua hồ.',
       tags_vi=['đường trung bình', 'trung điểm', 'định lí Thalès'],
       prerequisites=['g8-thales-01'], tags=['midsegment', 'midline', 'triangle midsegment theorem'], order=160)
