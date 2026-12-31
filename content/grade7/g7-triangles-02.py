# -*- coding: utf-8 -*-
"""Nội dung bài g7-triangles-02 = Toán 7 KNTT, Bài 32: Quan hệ giữa đường vuông góc và đường xiên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 9 – Lesson 32 (tr. 114–116). Không dùng định lí Pythagore (lớp 8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7f
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-triangles-02'
CH = 'Quan hệ giữa các yếu tố trong một tam giác'
TOPIC = ('Relationships in a Triangle', CH)
ensure_vocab([
 ('g7-perp-seg', 'perpendicular segment', 'đường vuông góc (kẻ từ một điểm)', CH, 'AH is the perpendicular segment from A to d.', ''),
 ('g7-oblique', 'oblique segment', 'đường xiên', CH, 'AB is an oblique segment from A to d.', ''),
 ('g7-foot', 'foot of the perpendicular', 'chân đường vuông góc', CH, 'H is the foot of the perpendicular from A to d.', ''),
 ('g7-dist-line', 'distance from a point to a line', 'khoảng cách từ một điểm đến một đường thẳng', CH, 'The distance from A to d is AH.', ''),
])
load_vocab()

FIG = GEO({'view': [-0.6, 6.0, -0.7, 2.9], 'steps': [
  pt('A', 1.4, 2.3, off=[-10, 8]), pt('H', 1.4, 0, off=[-10, -12]), pt('B', 3.0, 0, off=[2, -12]), pt('C', 5.0, 0, off=[2, -12]), hid('d1', -0.5, 0), hid('d2', 5.9, 0),
  line('d1', 'd2'), seg('A', 'H', strokeColor='#c2410c'), seg('A', 'B'), seg('A', 'C'), ang('A', 'H', 'B'), txt(5.75, 0.25, '$d$')]},
  cap=('\\(AH\\) perpendicular, \\(AB, AC\\) oblique: \\(AH\\lt AB\\lt AC\\) because \\(HB\\lt HC\\).', '\\(AH\\) là đường vuông góc, \\(AB, AC\\) là đường xiên: \\(AH\\lt AB\\lt AC\\) vì \\(HB\\lt HC\\).'),
  alt=('Perpendicular AH and oblique segments AB, AC', ''), height=250)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 31', 'Bài 31'))
goals = [
 (r'recognize the perpendicular segment, oblique segments and the foot of the perpendicular;', r'nhận biết [[đường vuông góc|đường vuông góc (kẻ từ một điểm)]], [[đường xiên]], [[chân đường vuông góc]];'),
 (r'know that the perpendicular segment is the shortest; use the distance from a point to a line;', r'biết đường vuông góc ngắn nhất; dùng [[khoảng cách từ một điểm đến một đường thẳng]];'),
 (r'compare oblique segments drawn from the same point.', r'so sánh các đường xiên kẻ từ cùng một điểm.')]
vocab = [
 (r'<b>perpendicular segment</b> \(AH\); <b>foot of the perpendicular</b> \(H\).', r'[[Đường vuông góc|đường vuông góc (kẻ từ một điểm)]] \(AH\); [[chân đường vuông góc]] \(H\).'),
 (r'<b>oblique segment</b> \(AB\).', r'[[Đường xiên]] \(AB\).'),
 (r'<b>distance from a point to a line</b>; <b>shortest distance</b>.', r'[[Khoảng cách từ một điểm đến một đường thẳng]]; khoảng cách ngắn nhất.')]
phrases = [
 (r'<b>AH is the perpendicular segment from A to d; H is its foot.</b>', r'\(AH\) là đường vuông góc kẻ từ \(A\) đến \(d\); \(H\) là chân đường vuông góc.'),
 (r'<b>The perpendicular is shorter than any oblique segment.</b>', r'Đường vuông góc ngắn hơn mọi đường xiên.'),
 (r'<b>The farther the foot, the longer the oblique segment.</b>', r'Chân đường xiên càng xa chân đường vuông góc thì đường xiên càng dài.')]
review = T(r'<b>Lesson 31.</b> In a triangle the side opposite the greater angle is longer.', r'<b>Bài 31.</b> Trong tam giác, cạnh đối diện góc lớn hơn là cạnh lớn hơn.')

theory = '<h3>32.1 %s</h3>' % TI('Perpendicular and oblique segments', 'Đường vuông góc và đường xiên')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'Let \(A\) be a point not on line \(d\), \(AH\perp d\) at \(H\), and \(B\) another point of \(d\). \(AH\) is the <b>perpendicular segment</b> from \(A\) to \(d\), \(H\) is the <b>foot of the perpendicular</b>, \(AB\) is an <b>oblique segment</b>.', r'Cho điểm \(A\) không thuộc đường thẳng \(d\), \(AH\perp d\) tại \(H\), \(B\) là một điểm khác của \(d\). \(AH\) là <b>đường vuông góc</b> kẻ từ \(A\) đến \(d\), \(H\) là <b>chân đường vuông góc</b>, \(AB\) là một <b>đường xiên</b>.'),
  T(r'The length \(AH\) is the <b>distance from \(A\) to \(d\)</b>. If \(A\in d\), the distance is 0.', r'Độ dài \(AH\) là <b>khoảng cách từ \(A\) đến đường thẳng \(d\)</b>. Nếu \(A\in d\) thì khoảng cách bằng 0.'))
theory += FIG
theory += BOX('mint', ('Theorems', 'Định lí'),
  T(r'Of the perpendicular and the oblique segments drawn from a point to a line, the perpendicular segment is the <b>shortest</b>. (In triangle \(AHB\), \(\widehat{H}=90^\circ\) is the largest angle, so \(AB\gt AH\).)', r'Trong các đường xiên và đường vuông góc kẻ từ một điểm đến một đường thẳng, đường vuông góc là đường <b>ngắn nhất</b>. (Trong tam giác \(AHB\), \(\widehat{H}=90^\circ\) là góc lớn nhất nên \(AB\gt AH\).)'),
  T(r'Of two oblique segments from the same point, the one whose foot is farther from \(H\) is longer: \(HB\lt HC\Rightarrow AB\lt AC\); \(HB=HC\Rightarrow AB=AC\).', r'Trong hai đường xiên kẻ từ một điểm, đường xiên nào có chân xa chân đường vuông góc hơn thì dài hơn: \(HB\lt HC\Rightarrow AB\lt AC\); \(HB=HC\Rightarrow AB=AC\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Naming', 'Gọi tên'),
  T(r'In the figure, name the perpendicular segment, the oblique segments and the foot of the perpendicular from \(A\) to \(d\). What is the distance from \(A\) to \(d\)?', r'Trong hình, gọi tên đường vuông góc, các đường xiên và chân đường vuông góc kẻ từ \(A\) đến \(d\). Khoảng cách từ \(A\) đến \(d\) là độ dài đoạn nào?'),
  ('Look for the right angle.', 'Tìm góc vuông.'),
  [T(r'Perpendicular \(AH\), foot \(H\); oblique segments \(AB\), \(AC\). The distance is \(AH\).', r'Đường vuông góc \(AH\), chân \(H\); đường xiên \(AB\), \(AC\). Khoảng cách là \(AH\).')],
  T(r'\(AH\); \(AB, AC\); \(H\); \(AH\).', r'\(AH\); \(AB, AC\); \(H\); \(AH\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Shortest segment', 'Đoạn ngắn nhất'),
  T(r'From \(A\), \(AH\perp d\) with \(AH=5\) cm. Can a point \(M\in d\) satisfy \(AM=4\) cm? \(AM=5\) cm?', r'Từ \(A\) kẻ \(AH\perp d\), \(AH=5\) cm. Có điểm \(M\in d\) nào mà \(AM=4\) cm không? \(AM=5\) cm thì sao?'),
  ('Every segment from \\(A\\) to \\(d\\) is at least \\(AH\\).', 'Mọi đoạn từ \\(A\\) đến \\(d\\) đều không nhỏ hơn \\(AH\\).'),
  [T(r'\(AM\ge AH=5\) cm, so \(AM=4\) cm is impossible. \(AM=5\) cm only when \(M=H\).', r'\(AM\ge AH=5\) cm nên không thể có \(AM=4\) cm. \(AM=5\) cm chỉ khi \(M\) trùng \(H\).')],
  T(r'No; only \(M=H\).', r'Không; chỉ khi \(M\equiv H\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Comparing oblique segments', 'So sánh đường xiên'),
  T(r'From \(P\) outside line \(l\), \(PH\perp l\). Points \(A, B\in l\) are on the same side of \(H\) with \(HA=4\) cm and \(HB=7\) cm. Compare \(PA\) and \(PB\).', r'Từ điểm \(P\) nằm ngoài đường thẳng \(l\), kẻ \(PH\perp l\). Hai điểm \(A, B\in l\) cùng phía đối với \(H\), \(HA=4\) cm, \(HB=7\) cm. So sánh \(PA\) và \(PB\).'),
  ('Compare the distances of the feet from \\(H\\).', 'So sánh khoảng cách từ chân đường xiên đến \\(H\\).'),
  [T(r'\(HA\lt HB\), so the oblique segment \(PA\) is shorter: \(PA\lt PB\).', r'\(HA\lt HB\) nên đường xiên \(PA\) ngắn hơn: \(PA\lt PB\).'),
   T(r'Reason: \(\widehat{PAB}\) is obtuse in triangle \(PAB\) (it is the exterior angle of right triangle \(PHA\)), so \(PB\gt PA\).', r'Lí do: trong tam giác \(PAB\), \(\widehat{PAB}\) là góc tù (góc ngoài của tam giác vuông \(PHA\)) nên \(PB\gt PA\).')],
  T(r'\(PA\lt PB\).', r'\(PA\lt PB\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Right triangle', 'Tam giác vuông'),
  T(r'Triangle \(ABC\) is right-angled at \(A\). Explain why \(BC\gt AB\) and \(BC\gt AC\).', r'Tam giác \(ABC\) vuông tại \(A\). Giải thích vì sao \(BC\gt AB\) và \(BC\gt AC\).'),
  ('Use perpendicular and oblique segments from \\(B\\).', 'Dùng đường vuông góc, đường xiên kẻ từ \\(B\\).'),
  [T(r'From \(B\) to line \(AC\): \(BA\) is perpendicular, \(BC\) is oblique, so \(BC\gt BA\). Similarly from \(C\) to line \(AB\): \(BC\gt CA\).', r'Từ \(B\) đến đường thẳng \(AC\): \(BA\) là đường vuông góc, \(BC\) là đường xiên nên \(BC\gt BA\). Tương tự từ \(C\) đến \(AB\): \(BC\gt CA\).')],
  T(r'The hypotenuse is the longest side.', r'Cạnh huyền là cạnh lớn nhất.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Crossing a canal', 'Qua kênh'),
  T(r'A canal has parallel straight banks. From point \(A\) on one bank, \(AB\) is perpendicular to the banks and \(AC\), \(AD\) are oblique, with \(B, C, D\) on the other bank and \(BC\lt BD\). Which crossing is shortest? Which is longest?', r'Một con kênh có hai bờ thẳng song song. Từ điểm \(A\) trên một bờ, \(AB\) vuông góc với hai bờ, \(AC\), \(AD\) là các đường xiên, \(B, C, D\) thuộc bờ bên kia và \(BC\lt BD\). Đường nào ngắn nhất? Đường nào dài nhất?'),
  ('Perpendicular first, then compare the feet.', 'Đường vuông góc trước, rồi so sánh các chân.'),
  [T(r'\(AB\) is the perpendicular: shortest. \(BC\lt BD\Rightarrow AC\lt AD\): \(AD\) is longest.', r'\(AB\) là đường vuông góc nên ngắn nhất. \(BC\lt BD\Rightarrow AC\lt AD\): \(AD\) dài nhất.')],
  T(r'\(AB\) shortest; \(AD\) longest.', r'\(AB\) ngắn nhất; \(AD\) dài nhất.'))

_SETS = sp_g7f.BANK(sp_g7f.L32_GROUPS, start=1, seeds=(7321, 7322, 7323))
practice = LEVEL_PRACTICE(sp_g7f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Measuring the distance along an oblique segment</b> – the distance to a line is the perpendicular length.', r'<b>Lấy độ dài đường xiên làm khoảng cách</b> – khoảng cách đến đường thẳng là độ dài đường vuông góc.'),
 (r'<b>Comparing oblique segments from different points</b> – the rule needs the same starting point.', r'<b>So sánh đường xiên kẻ từ các điểm khác nhau</b> – quy tắc chỉ dùng cho cùng một điểm.'),
 (r'<b>Comparing the feet the wrong way:</b> the foot <i>farther</i> from \(H\) gives the <i>longer</i> segment.', r'<b>So sánh chân ngược chiều:</b> chân <i>xa</i> \(H\) hơn thì đường xiên <i>dài</i> hơn.')]
summary = [
 (r'Perpendicular segment from a point to a line is the shortest; its length is the distance.', r'Đường vuông góc kẻ từ một điểm đến đường thẳng là ngắn nhất; độ dài của nó là khoảng cách.'),
 (r'Oblique segments from the same point: farther foot ⇔ longer segment; equal feet distances ⇔ equal segments.', r'Các đường xiên cùng một điểm: chân xa hơn ⇔ dài hơn; chân cách đều ⇔ bằng nhau.'),
 (r'Key English: perpendicular segment, oblique segment, foot of the perpendicular, distance.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[đường vuông góc|đường vuông góc (kẻ từ một điểm)]], [[đường xiên]], [[chân đường vuông góc]], [[khoảng cách từ một điểm đến một đường thẳng]].')]
checks = [
 (r'I can name perpendicular and oblique segments.', r'Em gọi tên được đường vuông góc, đường xiên.'),
 (r'I know the perpendicular is the shortest.', r'Em biết đường vuông góc là ngắn nhất.'),
 (r'I can compare oblique segments.', r'Em so sánh được các đường xiên.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Perpendicular and Oblique Segments', title_vi='Quan hệ giữa đường vuông góc và đường xiên', topic=TOPIC,
       folder='triangles', file='perpendicular-oblique', catalog_title_vi='Quan hệ giữa đường vuông góc và đường xiên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Perpendicular and oblique segments; the perpendicular is shortest; distance from a point to a line; comparing oblique segments.', level='Basic', minutes=45,
       description_vi='Bài 32 – Đường vuông góc, đường xiên; đường vuông góc ngắn nhất; khoảng cách từ điểm đến đường thẳng; so sánh đường xiên.',
       tags_vi=['đường vuông góc', 'đường xiên'], prerequisites=['g7-triangles-01'], tags=['perpendicular', 'oblique'], order=320)
