# -*- coding: utf-8 -*-
"""Nội dung bài g8-similar-04 = Toán 8 KNTT, Bài 36: Các trường hợp đồng dạng của hai tam giác vuông – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 9 – Lesson 36 (tr. 133–135); Mini project "Campus Height Survey" (tr. 202)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8h
from sp_g8b import FIGT

LID = 'g8-similar-04'
CH = 'Tam giác đồng dạng'
TOPIC = ('Similar Triangles', CH)
ensure_vocab([
 ('g8-sim-criterion', 'similarity criterion', 'trường hợp đồng dạng', CH, 'Use a similarity criterion for right triangles.', ''),
 ('g8-altitude', 'altitude', 'đường cao (lớp 8)', CH, 'AH is the altitude to the hypotenuse.', ''),
 ('g8-hl-crit', 'hypotenuse–leg criterion', 'trường hợp cạnh huyền – cạnh góc vuông', CH, 'Hypotenuse and a leg proportional: the right triangles are similar.', ''),
 ('g8-shadow', 'shadow', 'bóng (nắng)', CH, 'The flagpole casts a 9 m shadow.', ''),
])
load_vocab()

T1 = FIGT({'A': (1.5, 2.0), 'B': (0, 0), 'C': (4.17, 0), 'H': (1.5, 0)}, segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('A', 'H')], right=[('B', 'A', 'C'), ('A', 'H', 'C')],
          cap=('\\(\\triangle HBA\\backsim\\triangle ABC\\backsim\\triangle HAC\\).', '\\(\\triangle HBA\\backsim\\triangle ABC\\backsim\\triangle HAC\\).'))
T2 = FIGT({'P': (3.8, 3.0), 'Q': (3.8, 0), 'S': (0, 0), 'K': (0.9, 0.71), 'L': (0.9, 0)}, segs=[('P', 'Q'), ('Q', 'S'), ('S', 'P'), ('K', 'L')], right=[('P', 'Q', 'S'), ('K', 'L', 'S')], px=300,
          cap=('Flagpole \\(PQ\\), stick \\(KL\\), shadows \\(SQ\\), \\(SL\\).', 'Cột cờ \\(PQ\\), cọc \\(KL\\), bóng \\(SQ\\), \\(SL\\).'))
assert 4 * 9 == 36 and 9 * 13 == 117 and 2 * 9 / 1.5 == 12

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lessons 34–35', 'Bài 34, 35'))
goals = [
 (r'state the criteria for similar right triangles;', r'nêu được các [[trường hợp đồng dạng]] của hai tam giác vuông;'),
 (r'use the altitude to the hypotenuse: \(AB^2=BH\cdot BC\), \(AH^2=BH\cdot CH\);', r'dùng [[đường cao|đường cao (lớp 8)]] ứng với cạnh huyền: \(AB^2=BH\cdot BC\), \(AH^2=BH\cdot CH\);'),
 (r'measure heights with shadows.', r'đo chiều cao nhờ [[bóng|bóng (nắng)]] nắng.')]
vocab = [
 (r'<b>similarity criterion</b> for right triangles: an equal acute angle; proportional legs; proportional hypotenuse and leg.', r'[[Trường hợp đồng dạng]] của tam giác vuông: một góc nhọn bằng nhau; hai cạnh góc vuông tỉ lệ; cạnh huyền và cạnh góc vuông tỉ lệ.'),
 (r'<b>altitude</b> – the perpendicular from a vertex to the opposite side.', r'[[Đường cao|đường cao (lớp 8)]] – đoạn vuông góc kẻ từ một đỉnh đến cạnh đối diện.'),
 (r'<b>hypotenuse–leg criterion</b>.', r'[[Trường hợp cạnh huyền – cạnh góc vuông]].'),
 (r'<b>shadow</b> – the dark area behind an object in sunlight.', r'[[Bóng|bóng (nắng)]] – vùng tối sau vật khi có nắng.')]
phrases = [
 (r'<b>The two right triangles share an acute angle, so they are similar.</b>', r'Hai tam giác vuông có chung một góc nhọn nên đồng dạng.'),
 (r'<b>\(AH\) is the altitude to the hypotenuse \(BC\).</b>', r'\(AH\) là đường cao ứng với cạnh huyền \(BC\).'),
 (r'<b>At the same time of day, the sun’s rays make equal angles with the ground.</b>', r'Cùng một thời điểm, các tia nắng tạo với mặt đất những góc bằng nhau.')]
review = (T(r'<b>Lesson 34.</b> AA similarity: two pairs of equal angles.', r'<b>Bài 34.</b> Trường hợp g.g: hai cặp góc bằng nhau.'))

theory = '<h3>36.1 %s</h3>' % TI('Criteria for right triangles', 'Các trường hợp đồng dạng của tam giác vuông')
theory += BOX('mint', ('Two right triangles are similar if', 'Hai tam giác vuông đồng dạng nếu'),
  T(r'(1) an acute angle of one equals an acute angle of the other; or (2) the two legs are proportional; or (3) the hypotenuse and a leg are proportional to the hypotenuse and a leg of the other.', r'(1) có một góc nhọn bằng nhau; hoặc (2) hai cạnh góc vuông tỉ lệ; hoặc (3) cạnh huyền và một cạnh góc vuông tỉ lệ với cạnh huyền và một cạnh góc vuông của tam giác kia.'))
theory += '<h3>36.2 %s</h3>' % TI('Altitude to the hypotenuse', 'Đường cao ứng với cạnh huyền')
theory += BOX('blue', ('Relations', 'Hệ thức'), T1,
  T(r'\(\triangle HBA\backsim\triangle ABC\) (common angle \(B\)) \(\Rightarrow AB^2=BH\cdot BC\). Similarly \(AC^2=CH\cdot BC\) and \(AH^2=BH\cdot CH\).', r'\(\triangle HBA\backsim\triangle ABC\) (chung góc \(B\)) \(\Rightarrow AB^2=BH\cdot BC\). Tương tự \(AC^2=CH\cdot BC\) và \(AH^2=BH\cdot CH\).'))
theory += '<h3>36.3 %s</h3>' % TI('Measuring with shadows', 'Đo chiều cao nhờ bóng nắng')
theory += BOX('blue', ('Campus Height Survey', 'Khảo sát chiều cao trong trường'), T2,
  T(r'\(\triangle SKL\backsim\triangle SPQ\) (common acute angle \(S\)): \(\dfrac{PQ}{KL}=\dfrac{SQ}{SL}\).', r'\(\triangle SKL\backsim\triangle SPQ\) (chung góc nhọn \(S\)): \(\dfrac{PQ}{KL}=\dfrac{SQ}{SL}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Which criterion?', 'Trường hợp nào?'),
  T(r'Right triangles \(ABC\) (\(\widehat{A}=90^\circ\)) and \(DEF\) (\(\widehat{D}=90^\circ\)) have \(\widehat{B}=\widehat{E}=40^\circ\). Are they similar?', r'Hai tam giác \(ABC\) vuông tại \(A\), \(DEF\) vuông tại \(D\) có \(\widehat{B}=\widehat{E}=40^\circ\). Chúng có đồng dạng không?'),
  ('An equal acute angle.', 'Một góc nhọn bằng nhau.'),
  [T(r'Yes: \(\triangle ABC\backsim\triangle DEF\) (equal acute angle).', r'Có: \(\triangle ABC\backsim\triangle DEF\) (góc nhọn bằng nhau).')], T(r'Yes.', r'Có.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Proportional legs', 'Hai cạnh góc vuông tỉ lệ'),
  T(r'Right triangles with legs 3, 4 cm and 6, 8 cm. Are they similar? The first hypotenuse is 5 cm; find the second.', r'Hai tam giác vuông có các cạnh góc vuông 3, 4 cm và 6, 8 cm. Chúng có đồng dạng không? Cạnh huyền tam giác thứ nhất là 5 cm; tính cạnh huyền tam giác thứ hai.'),
  ('Ratio of legs.', 'Tỉ số các cạnh góc vuông.'),
  [T(r'\(\dfrac{6}{3}=\dfrac{8}{4}=2\): similar; hypotenuse \(2\cdot 5=10\) cm.', r'\(\dfrac{6}{3}=\dfrac{8}{4}=2\): đồng dạng; cạnh huyền \(2\cdot 5=10\) cm.')], T(r'Yes; 10 cm.', r'Có; 10 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Altitude', 'Đường cao'),
  T(r'Right triangle \(ABC\) (\(\widehat{A}=90^\circ\)), altitude \(AH\), \(BH=4\) cm, \(CH=9\) cm. Find \(AH\).', r'Tam giác \(ABC\) vuông tại \(A\), đường cao \(AH\), \(BH=4\) cm, \(CH=9\) cm. Tính \(AH\).'),
  (r'\(\triangle HBA\backsim\triangle HAC\).', r'\(\triangle HBA\backsim\triangle HAC\).'),
  [T(r'\(\dfrac{AH}{CH}=\dfrac{BH}{AH}\Rightarrow AH^2=4\cdot 9=36\Rightarrow AH=6\) cm.', r'\(\dfrac{AH}{CH}=\dfrac{BH}{AH}\Rightarrow AH^2=4\cdot 9=36\Rightarrow AH=6\) cm.')], T(r'6 cm.', r'6 cm.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('\\(AB^2=BH\\cdot BC\\)', '\\(AB^2=BH\\cdot BC\\)'),
  T(r'With the data of Example 3, find \(AB\) and \(AC\).', r'Với số liệu ở Ví dụ 3, tính \(AB\) và \(AC\).'),
  (r'\(BC=13\).', r'\(BC=13\).'),
  [T(r'\(AB^2=4\cdot 13=52\), \(AC^2=9\cdot 13=117\); check \(52+117=169=13^2\).', r'\(AB^2=4\cdot 13=52\), \(AC^2=9\cdot 13=117\); kiểm tra \(52+117=169=13^2\).'),
   T(r'So \(AB=\sqrt{52}\approx 7.2\) cm, \(AC=\sqrt{117}\approx 10.8\) cm.', r'Vậy \(AB=\sqrt{52}\approx 7{,}2\) cm, \(AC=\sqrt{117}\approx 10{,}8\) cm.')],
  T(r'\(AB\approx 7.2\) cm, \(AC\approx 10.8\) cm.', r'\(AB\approx 7{,}2\) cm, \(AC\approx 10{,}8\) cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Height of a flagpole', 'Chiều cao cột cờ'),
  T(r'At the same moment, a 2 m stick casts a 1.5 m shadow and the school flagpole casts a 9 m shadow. How tall is the flagpole?', r'Cùng một thời điểm, cây cọc cao 2 m có bóng dài 1,5 m, còn cột cờ của trường có bóng dài 9 m. Cột cờ cao bao nhiêu mét?'),
  ('Similar right triangles.', 'Hai tam giác vuông đồng dạng.'),
  [T(r'\(\dfrac{PQ}{2}=\dfrac{9}{1.5}\Rightarrow PQ=12\) m.', r'\(\dfrac{PQ}{2}=\dfrac{9}{1{,}5}\Rightarrow PQ=12\) m.')], T(r'12 m.', r'12 m.'))

_SETS = sp_g8h.BANK(sp_g8h.L36_GROUPS, start=1, seeds=(8361, 8362, 8363))
practice = LEVEL_PRACTICE(sp_g8h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Two right triangles are not always similar.</b> One more condition is needed.', r'<b>Hai tam giác vuông không phải lúc nào cũng đồng dạng.</b> Cần thêm một điều kiện.'),
 (r'<b>Mixing up segments.</b> \(AB^2=BH\cdot BC\) uses the segment next to \(B\).', r'<b>Nhầm đoạn thẳng.</b> \(AB^2=BH\cdot BC\) dùng đoạn kề với \(B\).'),
 (r'<b>Measuring shadows at different times.</b> Both shadows must be measured at the same moment.', r'<b>Đo bóng ở hai thời điểm khác nhau.</b> Phải đo cùng một lúc.'),
 (r'<b>Wrong ratio:</b> height over height = shadow over shadow.', r'<b>Lập sai tỉ số:</b> chiều cao : chiều cao = bóng : bóng.')]
summary = [
 (r'Right triangles are similar if: an acute angle is equal; or legs proportional; or hypotenuse and leg proportional.', r'Hai tam giác vuông đồng dạng nếu: một góc nhọn bằng nhau; hoặc hai cạnh góc vuông tỉ lệ; hoặc cạnh huyền và cạnh góc vuông tỉ lệ.'),
 (r'\(AB^2=BH\cdot BC\), \(AC^2=CH\cdot BC\), \(AH^2=BH\cdot CH\).', r'\(AB^2=BH\cdot BC\), \(AC^2=CH\cdot BC\), \(AH^2=BH\cdot CH\).'),
 (r'Shadows: \(\dfrac{\text{height}_1}{\text{height}_2}=\dfrac{\text{shadow}_1}{\text{shadow}_2}\).', r'Bóng nắng: \(\dfrac{\text{cao}_1}{\text{cao}_2}=\dfrac{\text{bóng}_1}{\text{bóng}_2}\).'),
 (r'Key English: similarity criterion, altitude, hypotenuse–leg criterion, shadow.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[trường hợp đồng dạng]], [[đường cao|đường cao (lớp 8)]], [[trường hợp cạnh huyền – cạnh góc vuông]], [[bóng|bóng (nắng)]].')]
checks = [
 (r'I can use the criteria for right triangles.', r'Em dùng được các trường hợp đồng dạng của tam giác vuông.'),
 (r'I can use the altitude relations.', r'Em dùng được các hệ thức với đường cao.'),
 (r'I can measure heights with shadows.', r'Em đo được chiều cao nhờ bóng nắng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Similarity Criteria for Right Triangles', title_vi='Các trường hợp đồng dạng của hai tam giác vuông', topic=TOPIC,
       folder='similar-triangles', file='right-triangles', catalog_title_vi='Các trường hợp đồng dạng của hai tam giác vuông',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Similarity criteria for right triangles; altitude relations; shadows.', level='Intermediate', minutes=45,
       description_vi='Bài 36 – Các trường hợp đồng dạng của tam giác vuông; hệ thức với đường cao; đo chiều cao nhờ bóng nắng.',
       tags_vi=['tam giác vuông', 'đồng dạng'],
       prerequisites=['g8-similar-02', 'g8-similar-03'], tags=['right triangles', 'altitude'], order=360)
