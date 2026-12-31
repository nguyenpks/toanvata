# -*- coding: utf-8 -*-
"""Nội dung bài g6-geometry-06 = Toán 6 KNTT, Bài 37: Số đo góc – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 8 – Lesson 37."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6g
import fig_g6 as F

LID = 'g6-geometry-06'
CH = 'Những hình hình học cơ bản'
TOPIC = ('Basic geometric figures', CH)
ensure_vocab([
 ('g6-acute', 'acute angle', 'góc nhọn', CH, 'An angle of 48° is an acute angle.', ''),
 ('g6-angle-measure', 'angle measure', 'số đo góc', CH, 'The measure of angle xOy is 60°.', '°'),
])
load_vocab()

F_PRO = F.protractor(60, cap=('The center of the protractor is on \\(O\\), \\(Ox\\) passes through 0 of the inner scale; \\(Oy\\) passes through 60: \\(\\widehat{xOy}=60^{\\circ}\\).', 'Tâm thước trùng \\(O\\), tia \\(Ox\\) đi qua vạch 0 của thang đo phía trong; tia \\(Oy\\) đi qua vạch 60: \\(\\widehat{xOy}=60^{\\circ}\\).'))
F_KIND = F.angle_kinds(cap=('Acute, right, obtuse and straight angles.', 'Góc nhọn, góc vuông, góc tù, góc bẹt.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Angles (Lesson 36)', 'Góc (Bài 36)'))
goals = [
 (r'measure an angle with a protractor; compare two angles;', r'đo góc bằng [[thước đo góc]]; so sánh hai góc;'),
 (r'recognise acute, right, obtuse and straight angles;', r'nhận biết [[góc nhọn]], [[góc vuông]], [[góc tù]], [[góc bẹt]];'),
 (r'find the angle between the clock hands at whole hours.', r'tính góc tạo bởi hai kim đồng hồ lúc giờ đúng.')]
vocab = [
 (r'<b>angle measure</b>, <b>degree</b> (\(^{\circ}\)), <b>protractor</b>.', r'[[Số đo góc]], [[độ]] (\(^{\circ}\)), [[thước đo góc]].'),
 (r'<b>acute</b>, <b>right</b>, <b>obtuse</b>, <b>straight</b> angle.', r'[[Góc nhọn]], [[góc vuông]], [[góc tù]], [[góc bẹt]].')]
phrases = [
 (r'<b>The measure of angle \(xOy\) is \(60^{\circ}\)</b>; we write \(\widehat{xOy}=60^{\circ}\).', r'Số đo của góc \(xOy\) là \(60^{\circ}\); viết \(\widehat{xOy}=60^{\circ}\).'),
 (r'<b>An obtuse angle is greater than \(90^{\circ}\) and less than \(180^{\circ}\).</b>', r'Góc tù lớn hơn \(90^{\circ}\) và nhỏ hơn \(180^{\circ}\).')]
review = T(r'<b>Lesson 36.</b> An angle has a vertex and two sides; a straight angle has opposite rays as sides.', r'<b>Bài 36.</b> Góc có một đỉnh và hai cạnh; góc bẹt có hai cạnh là hai tia đối nhau.')

theory = '<h3>37.1 %s</h3>' % TI('Measuring angles', 'Đo góc')
theory += BOX('blue', ('Using a protractor', 'Dùng thước đo góc'),
  T(r'Each angle has a <b>measure</b> in <b>degrees</b>. A straight angle measures \(180^{\circ}\); every other angle measures less than \(180^{\circ}\).', r'Mỗi góc có một <b>số đo</b>, đơn vị là <b>độ</b>. Góc bẹt có số đo \(180^{\circ}\); các góc khác có số đo nhỏ hơn \(180^{\circ}\).'),
  T(r'To measure \(\widehat{xOy}\): put the center of the protractor on \(O\), let \(Ox\) pass through the 0 mark; read the mark of the <b>same scale</b> where \(Oy\) passes.', r'Đo \(\widehat{xOy}\): đặt tâm thước trùng đỉnh \(O\), tia \(Ox\) đi qua vạch 0; đọc vạch của <b>cùng thang đo</b> mà tia \(Oy\) đi qua.'),
  T(r'Two angles are compared by their measures: equal angles have equal measures.', r'So sánh hai góc bằng cách so sánh số đo: hai góc bằng nhau có số đo bằng nhau.'))
theory += F_PRO
theory += '<h3>37.2 %s</h3>' % TI('Special angles', 'Các góc đặc biệt')
theory += BOX('mint', ('Classifying angles', 'Phân loại góc'),
  T(r'<b>Acute</b>: less than \(90^{\circ}\); <b>right</b>: \(90^{\circ}\); <b>obtuse</b>: greater than \(90^{\circ}\) and less than \(180^{\circ}\); <b>straight</b>: \(180^{\circ}\).', r'<b>Góc nhọn</b>: nhỏ hơn \(90^{\circ}\); <b>góc vuông</b>: bằng \(90^{\circ}\); <b>góc tù</b>: lớn hơn \(90^{\circ}\) và nhỏ hơn \(180^{\circ}\); <b>góc bẹt</b>: bằng \(180^{\circ}\).'),
  T(r'On a clock, two consecutive numbers are \(360^{\circ}\div 12=30^{\circ}\) apart. At 3 o’clock the hands form \(3\cdot 30^{\circ}=90^{\circ}\).', r'Trên mặt đồng hồ, hai số liên tiếp cách nhau \(360^{\circ}:12=30^{\circ}\). Lúc 3 giờ hai kim tạo thành góc \(3\cdot 30^{\circ}=90^{\circ}\).'))
theory += F_KIND

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Classifying', 'Phân loại góc'),
  T(r'\(\widehat{A}=48^{\circ}\), \(\widehat{B}=96^{\circ}\), \(\widehat{C}=135^{\circ}\), \(\widehat{D}=170^{\circ}\). Which angles are acute and which are obtuse?', r'Cho \(\widehat{A}=48^{\circ}\), \(\widehat{B}=96^{\circ}\), \(\widehat{C}=135^{\circ}\), \(\widehat{D}=170^{\circ}\). Góc nào là góc nhọn, góc nào là góc tù?'),
  ('Compare with \\(90^{\\circ}\\) and \\(180^{\\circ}\\).', 'So sánh với \\(90^{\\circ}\\) và \\(180^{\\circ}\\).'),
  [T(r'\(48^{\circ}\lt 90^{\circ}\): acute. \(90^{\circ}\lt 96^{\circ}\lt 135^{\circ}\lt 170^{\circ}\lt 180^{\circ}\): obtuse.', r'\(48^{\circ}\lt 90^{\circ}\): góc nhọn. \(90^{\circ}\lt 96^{\circ}\lt 135^{\circ}\lt 170^{\circ}\lt 180^{\circ}\): góc tù.')],
  T(r'Acute: \(\widehat{A}\); obtuse: \(\widehat{B}, \widehat{C}, \widehat{D}\).', r'Góc nhọn: \(\widehat{A}\); góc tù: \(\widehat{B}, \widehat{C}, \widehat{D}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Reading a protractor', 'Đọc thước đo góc'),
  T(r'In the figure in 37.1, \(Oy\) passes through 60 on the inner scale and 120 on the outer scale. What is \(\widehat{xOy}\)? Is it acute?', r'Trong hình ở mục 37.1, tia \(Oy\) đi qua vạch 60 của thang trong và vạch 120 của thang ngoài. \(\widehat{xOy}\) bằng bao nhiêu? Đó có phải góc nhọn không?'),
  ('Use the scale whose 0 is on \\(Ox\\).', 'Dùng thang đo có vạch 0 nằm trên \\(Ox\\).'),
  [T(r'\(Ox\) passes through 0 of the inner scale, so read 60: \(\widehat{xOy}=60^{\circ}\lt 90^{\circ}\).', r'\(Ox\) đi qua vạch 0 của thang trong nên đọc vạch 60: \(\widehat{xOy}=60^{\circ}\lt 90^{\circ}\).')],
  T(r'\(60^{\circ}\); yes, acute.', r'\(60^{\circ}\); là góc nhọn.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Comparing angles', 'So sánh góc'),
  T(r'\(\widehat{xOy}=75^{\circ}\), \(\widehat{mAn}=105^{\circ}\), \(\widehat{uBv}=75^{\circ}\). Compare the angles.', r'Cho \(\widehat{xOy}=75^{\circ}\), \(\widehat{mAn}=105^{\circ}\), \(\widehat{uBv}=75^{\circ}\). So sánh các góc.'),
  ('Compare the measures.', 'So sánh số đo.'),
  [T(r'\(\widehat{xOy}=\widehat{uBv}\) (both \(75^{\circ}\)); \(\widehat{xOy}\lt\widehat{mAn}\) since \(75\lt 105\).', r'\(\widehat{xOy}=\widehat{uBv}\) (cùng bằng \(75^{\circ}\)); \(\widehat{xOy}\lt\widehat{mAn}\) vì \(75\lt 105\).')],
  T(r'\(\widehat{xOy}=\widehat{uBv}\lt\widehat{mAn}\).', r'\(\widehat{xOy}=\widehat{uBv}\lt\widehat{mAn}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Clock angles', 'Góc trên đồng hồ'),
  T(r'Give one whole-hour time when the clock hands form: a) an acute angle; b) a right angle; c) an obtuse angle; d) a straight angle.', r'Nêu một thời điểm (giờ đúng) mà hai kim đồng hồ tạo thành: a) góc nhọn; b) góc vuông; c) góc tù; d) góc bẹt.'),
  ('Each hour mark is \\(30^{\\circ}\\).', 'Mỗi khoảng giữa hai số là \\(30^{\\circ}\\).'),
  [T(r'a) 1 o’clock: \(30^{\circ}\). b) 3 o’clock: \(90^{\circ}\). c) 4 o’clock: \(120^{\circ}\). d) 6 o’clock: \(180^{\circ}\).', r'a) 1 giờ: \(30^{\circ}\). b) 3 giờ: \(90^{\circ}\). c) 4 giờ: \(120^{\circ}\). d) 6 giờ: \(180^{\circ}\).')],
  T(r'For example 1:00, 3:00, 4:00, 6:00.', r'Chẳng hạn 1 giờ, 3 giờ, 4 giờ, 6 giờ.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Clock at 8', 'Đồng hồ lúc 8 giờ'),
  T(r'What is the smaller angle between the clock hands at 8 o’clock? What kind of angle is it?', r'Lúc 8 giờ, góc nhỏ hơn tạo bởi hai kim đồng hồ bằng bao nhiêu? Đó là góc gì?'),
  ('From 8 to 12 the short way: 4 spaces.', 'Từ số 8 đến số 12 theo đường ngắn hơn: 4 khoảng.'),
  [T(r'\(4\cdot 30^{\circ}=120^{\circ}\); \(90^{\circ}\lt 120^{\circ}\lt 180^{\circ}\).', r'\(4\cdot 30^{\circ}=120^{\circ}\); \(90^{\circ}\lt 120^{\circ}\lt 180^{\circ}\).')],
  T(r'\(120^{\circ}\), an obtuse angle.', r'\(120^{\circ}\), góc tù.'))

_SETS = sp_g6g.BANK(sp_g6g.L37_GROUPS, start=1, seeds=(6371, 6372, 6373))
practice = LEVEL_PRACTICE(sp_g6g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Reading the wrong scale:</b> read the scale whose 0 mark lies on the first side (\(60^{\circ}\), not \(120^{\circ}\)).', r'<b>Đọc nhầm thang đo:</b> đọc thang có vạch 0 nằm trên cạnh thứ nhất (\(60^{\circ}\), không phải \(120^{\circ}\)).'),
 (r'<b>“A \(90^{\circ}\) angle is obtuse”:</b> \(90^{\circ}\) is a right angle; obtuse angles are greater than \(90^{\circ}\).', r'<b>“Góc \(90^{\circ}\) là góc tù”:</b> \(90^{\circ}\) là góc vuông; góc tù lớn hơn \(90^{\circ}\).'),
 (r'<b>Clock at 8:</b> \(8\cdot 30^{\circ}=240^{\circ}\) is the larger angle; the smaller one is \(120^{\circ}\).', r'<b>Đồng hồ lúc 8 giờ:</b> \(8\cdot 30^{\circ}=240^{\circ}\) là góc lớn; góc nhỏ hơn là \(120^{\circ}\).')]
summary = [
 (r'Angles are measured in degrees with a protractor; a straight angle is \(180^{\circ}\).', r'Đo góc bằng thước đo góc, đơn vị độ; góc bẹt bằng \(180^{\circ}\).'),
 (r'Acute \(\lt 90^{\circ}\); right \(=90^{\circ}\); obtuse between \(90^{\circ}\) and \(180^{\circ}\); straight \(=180^{\circ}\).', r'Góc nhọn \(\lt 90^{\circ}\); góc vuông \(=90^{\circ}\); góc tù lớn hơn \(90^{\circ}\), nhỏ hơn \(180^{\circ}\); góc bẹt \(=180^{\circ}\).'),
 (r'Clock: \(30^{\circ}\) between consecutive numbers.', r'Đồng hồ: hai số liên tiếp cách nhau \(30^{\circ}\).'),
 (r'Key English: degree, protractor, acute, right, obtuse, straight angle.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số đo góc]], [[độ]], [[thước đo góc]], [[góc nhọn]], [[góc vuông]], [[góc tù]], [[góc bẹt]].')]
checks = [
 (r'I can measure an angle with a protractor.', r'Em đo được góc bằng thước đo góc.'),
 (r'I can classify an angle from its measure.', r'Em phân loại được góc theo số đo.'),
 (r'I can find the angle between clock hands at whole hours.', r'Em tính được góc giữa hai kim đồng hồ lúc giờ đúng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Angle Measure', title_vi='Số đo góc', topic=TOPIC,
       folder='basic-geometry', file='angle-measure', catalog_title_vi='Số đo góc',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Measuring angles with a protractor; acute, right, obtuse and straight angles; clock angles.', level='Basic', minutes=90,
       description_vi='Bài 37 – Đo góc bằng thước đo góc; góc nhọn, góc vuông, góc tù, góc bẹt; góc trên đồng hồ.',
       tags_vi=['số đo góc'], prerequisites=['g6-geometry-05'], tags=['angle measure'], order=370)
