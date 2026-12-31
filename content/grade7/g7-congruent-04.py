# -*- coding: utf-8 -*-
"""Nội dung bài g7-congruent-04 = Toán 7 KNTT, Bài 15: Các trường hợp bằng nhau của tam giác vuông – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 4 – Lesson 15 (tr. 54–56). Q3: Mức 2–3 dùng LL, LA, HA, HL."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b
from fig_g7 import pt, hid, seg, line, ang, txt

LID = 'g7-congruent-04'
CH = 'Tam giác bằng nhau'
TOPIC = ('Congruent Triangles', CH)
ensure_vocab([
 ('g7-hyp', 'hypotenuse', 'cạnh huyền (lớp 7)', CH, 'The hypotenuse is opposite the right angle.', ''),
 ('g7-leg', 'leg (of a right triangle, grade 7)', 'cạnh góc vuông (lớp 7)', CH, 'AB and AC are the legs.', ''),
 ('g7-hl', 'HL (hypotenuse–leg)', 'trường hợp cạnh huyền – cạnh góc vuông', CH, 'Equal hypotenuses and a pair of equal legs: HL.', ''),
 ('g7-ha', 'HA (hypotenuse–acute angle)', 'trường hợp cạnh huyền – góc nhọn', CH, 'Equal hypotenuses and a pair of equal acute angles: HA.', ''),
])
load_vocab()

FIG = GEO({'view': [-0.5, 5.0, -0.7, 3.3], 'steps': [
  pt('B', 0, 0, off=[-10, -8]), pt('C', 4.4, 0, off=[8, -8]), pt('A', 2.2, 3.0, off=[0, 10]),
  seg('A', 'B'), seg('B', 'C'), seg('C', 'A'), {'type': 'altitude', 'from': 'A', 'to': ['B', 'C'], 'foot': 'H', 'footName': 'H'}]},
  cap=('\\(AB=AC\\), \\(AH\\perp BC\\): \\(\\triangle AHB\\cong\\triangle AHC\\) (HL) \\(\\Rightarrow HB=HC\\).', '\\(AB=AC\\), \\(AH\\perp BC\\): \\(\\triangle AHB=\\triangle AHC\\) (cạnh huyền – cạnh góc vuông) \\(\\Rightarrow HB=HC\\).'),
  alt=('Isosceles triangle with altitude AH', ''), height=260)

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lessons 13–14', 'Bài 13, 14'))
goals = [
 (r'state the cases of congruence for right triangles;', r'phát biểu các trường hợp bằng nhau của tam giác vuông;'),
 (r'use the hypotenuse–leg case;', r'vận dụng [[trường hợp cạnh huyền – cạnh góc vuông]];'),
 (r'solve problems with isosceles triangles, ladders and bisectors.', r'giải bài toán về tam giác cân, thang dựa tường, tia phân giác.')]
vocab = [
 (r'<b>hypotenuse</b> – opposite the right angle; <b>legs</b> – the two sides of the right angle.', r'[[Cạnh huyền|cạnh huyền (lớp 7)]] – đối diện góc vuông; [[cạnh góc vuông|cạnh góc vuông (lớp 7)]] – hai cạnh kề góc vuông.'),
 (r'<b>LL</b> (two legs), <b>LA</b> (leg and adjacent acute angle), <b>HA</b> (hypotenuse and acute angle), <b>HL</b> (hypotenuse and leg).', r'Hai cạnh góc vuông; cạnh góc vuông – góc nhọn kề; [[cạnh huyền – góc nhọn|trường hợp cạnh huyền – góc nhọn]]; [[cạnh huyền – cạnh góc vuông|trường hợp cạnh huyền – cạnh góc vuông]].')]
phrases = [
 (r'<b>The two right triangles have equal hypotenuses and a pair of equal legs.</b>', r'Hai tam giác vuông có cạnh huyền bằng nhau và một cặp cạnh góc vuông bằng nhau.'),
 (r'<b>\(AH\) is a common leg.</b>', r'\(AH\) là cạnh góc vuông chung.')]
review = (T(r'<b>Lessons 13–14.</b> SSS, SAS, ASA.', r'<b>Bài 13, 14.</b> c.c.c, c.g.c, g.c.g.'))

theory = '<h3>15.1 %s</h3>' % TI('Cases from SAS and ASA', 'Các trường hợp suy ra từ c.g.c, g.c.g')
theory += BOX('blue', ('Right triangles are congruent if', 'Hai tam giác vuông bằng nhau nếu'),
  T(r'(1) the two legs are equal (LL); (2) a leg and the adjacent acute angle are equal (LA); (3) the hypotenuse and an acute angle are equal (HA).', r'(1) hai cạnh góc vuông bằng nhau; (2) một cạnh góc vuông và một góc nhọn kề cạnh ấy bằng nhau; (3) cạnh huyền và một góc nhọn bằng nhau.'))
theory += '<h3>15.2 %s</h3>' % TI('Hypotenuse–leg', 'Cạnh huyền – cạnh góc vuông')
theory += BOX('mint', ('HL', 'Cạnh huyền – cạnh góc vuông'), FIG,
  T(r'If the hypotenuse and a leg of one right triangle are equal to the hypotenuse and a leg of another right triangle, then the triangles are congruent.', r'Nếu cạnh huyền và một cạnh góc vuông của tam giác vuông này bằng cạnh huyền và một cạnh góc vuông của tam giác vuông kia thì hai tam giác vuông đó bằng nhau.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which case?', 'Trường hợp nào?'),
  T(r'Right triangles \(ABC\) (\(\widehat{A}=90^\circ\)) and \(DEF\) (\(\widehat{D}=90^\circ\)) have \(BC=EF\), \(\widehat{B}=\widehat{E}\). Are they congruent?', r'Hai tam giác \(ABC\) vuông tại \(A\) và \(DEF\) vuông tại \(D\) có \(BC=EF\), \(\widehat{B}=\widehat{E}\). Chúng có bằng nhau không?'),
  ('\\(BC\\), \\(EF\\) are hypotenuses.', '\\(BC\\), \\(EF\\) là cạnh huyền.'),
  [T(r'Yes, by HA.', r'Có, theo trường hợp cạnh huyền – góc nhọn.')], T(r'Yes.', r'Có.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Isosceles triangle', 'Tam giác cân'),
  T(r'\(AB=AC\), \(AH\perp BC\) (\(H\in BC\)), \(BC=10\) cm. Find \(HB\).', r'\(AB=AC\), \(AH\perp BC\) (\(H\in BC\)), \(BC=10\) cm. Tính \(HB\).'),
  ('HL with common leg \\(AH\\).', 'Cạnh huyền – cạnh góc vuông, \\(AH\\) chung.'),
  [T(r'\(\triangle AHB\cong\triangle AHC\) (HL) \(\Rightarrow HB=HC=5\) cm.', r'\(\triangle AHB=\triangle AHC\) (cạnh huyền – cạnh góc vuông) \(\Rightarrow HB=HC=5\) cm.')], T(r'5 cm.', r'5 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('The missing condition', 'Điều kiện còn thiếu'),
  T(r'Right triangles \(ABC\) (right angle at \(A\)) and \(DEF\) (right angle at \(D\)) have \(BC=EF\). What else is needed for HL?', r'Tam giác \(ABC\) vuông tại \(A\), \(DEF\) vuông tại \(D\) có \(BC=EF\). Cần thêm điều kiện gì để bằng nhau theo cạnh huyền – cạnh góc vuông?'),
  ('A pair of legs.', 'Một cặp cạnh góc vuông.'),
  [T(r'\(AB=DE\) (or \(AC=DF\)).', r'\(AB=DE\) (hoặc \(AC=DF\)).')], T(r'\(AB=DE\).', r'\(AB=DE\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Bisector distances', 'Khoảng cách đến hai cạnh'),
  T(r'\(M\) lies on the bisector of \(\widehat{xOy}\); \(MA\perp Ox\), \(MB\perp Oy\). Prove \(MA=MB\).', r'\(M\) nằm trên tia phân giác của \(\widehat{xOy}\); \(MA\perp Ox\), \(MB\perp Oy\). Chứng minh \(MA=MB\).'),
  ('Common hypotenuse \\(OM\\).', 'Cạnh huyền chung \\(OM\\).'),
  [T(r'\(\triangle OAM\cong\triangle OBM\) (HA: \(OM\) common, \(\widehat{AOM}=\widehat{BOM}\)) \(\Rightarrow MA=MB\).', r'\(\triangle OAM=\triangle OBM\) (cạnh huyền – góc nhọn: \(OM\) chung, \(\widehat{AOM}=\widehat{BOM}\)) \(\Rightarrow MA=MB\).')], T(r'Proved.', r'Đã chứng minh.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Two ladders', 'Hai chiếc thang'),
  T(r'Two equal ladders lean against a vertical wall with their feet 1.5 m from the wall. The first reaches 4 m high. How high does the second reach?', r'Hai chiếc thang dài bằng nhau dựa vào tường thẳng đứng, chân thang cách tường 1,5 m. Thang thứ nhất cao tới 4 m. Thang thứ hai cao tới bao nhiêu?'),
  ('HL.', 'Cạnh huyền – cạnh góc vuông.'),
  [T(r'Equal hypotenuses (ladders), equal legs on the ground \(\Rightarrow\) congruent \(\Rightarrow\) 4 m.', r'Cạnh huyền (thang) bằng nhau, cạnh góc vuông trên mặt đất bằng nhau \(\Rightarrow\) hai tam giác bằng nhau \(\Rightarrow\) 4 m.')], T(r'4 m.', r'4 m.'))

_SETS = sp_g7b.BANK(sp_g7b.L15_GROUPS, start=1, seeds=(7151, 7152, 7153))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Confusing the hypotenuse with a leg.</b> The hypotenuse is opposite the right angle.', r'<b>Nhầm cạnh huyền với cạnh góc vuông.</b> Cạnh huyền đối diện góc vuông.'),
 (r'<b>Only one pair of equal acute angles</b> is not enough: a side is also needed.', r'<b>Chỉ có một cặp góc nhọn bằng nhau</b> thì chưa đủ: cần thêm một cạnh.'),
 (r'<b>Forgetting to state the right angles.</b>', r'<b>Quên nêu các góc vuông.</b>')]
summary = [
 (r'Right triangles: LL, LA, HA, HL.', r'Tam giác vuông: hai cạnh góc vuông; cạnh góc vuông – góc nhọn kề; cạnh huyền – góc nhọn; cạnh huyền – cạnh góc vuông.'),
 (r'Isosceles \(ABC\), \(AH\perp BC\Rightarrow HB=HC\).', r'Tam giác cân \(ABC\), \(AH\perp BC\Rightarrow HB=HC\).'),
 (r'Key English: hypotenuse, leg, HL, HA.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[cạnh huyền|cạnh huyền (lớp 7)]], [[cạnh góc vuông|cạnh góc vuông (lớp 7)]], [[trường hợp cạnh huyền – cạnh góc vuông]], [[trường hợp cạnh huyền – góc nhọn]].')]
checks = [
 (r'I can state the cases for right triangles.', r'Em phát biểu được các trường hợp bằng nhau của tam giác vuông.'),
 (r'I can use the hypotenuse–leg case.', r'Em vận dụng được trường hợp cạnh huyền – cạnh góc vuông.'),
 (r'I can solve real problems with right triangles.', r'Em giải được bài toán thực tế với tam giác vuông.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Congruence of Right Triangles', title_vi='Các trường hợp bằng nhau của tam giác vuông', topic=TOPIC,
       folder='congruent-triangles', file='right-triangles', catalog_title_vi='Các trường hợp bằng nhau của tam giác vuông',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Congruence cases for right triangles; hypotenuse–leg.', level='Intermediate', minutes=45,
       description_vi='Bài 15 – Các trường hợp bằng nhau của tam giác vuông; cạnh huyền – cạnh góc vuông.',
       tags_vi=['tam giác vuông', 'tam giác bằng nhau'],
       prerequisites=['g7-congruent-03'], tags=['right triangles', 'HL'], order=150)
