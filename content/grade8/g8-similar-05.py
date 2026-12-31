# -*- coding: utf-8 -*-
"""Nội dung bài g8-similar-05 = Toán 8 KNTT, Bài 37: Hình đồng dạng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 9 – Lesson 37 (tr. 136–138)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8h
from sp_g8b import FIGT

LID = 'g8-similar-05'
CH = 'Tam giác đồng dạng'
TOPIC = ('Similar Triangles', CH)
ensure_vocab([
 ('g8-similar-fig', 'similar figures', 'hình đồng dạng', CH, 'A map and the real region are similar figures.', ''),
 ('g8-homothetic', 'homothetic figures', 'hình đồng dạng phối cảnh (hình vị tự)', CH, 'The two triangles are homothetic with center O.', ''),
 ('g8-center-dil', 'center of dilation', 'tâm vị tự', CH, 'O is the center of dilation.', ''),
 ('g8-enlargement', 'enlargement', 'phóng to', CH, 'A scale factor greater than 1 gives an enlargement.', ''),
 ('g8-reduction', 'reduction', 'thu nhỏ', CH, 'A scale factor less than 1 gives a reduction.', ''),
 ('g8-corr-lengths', 'corresponding lengths', 'độ dài tương ứng', CH, 'Corresponding lengths are multiplied by k.', ''),
])
load_vocab()

O = (0, 0); A, B, C = (1.2, 1.4), (1.8, 0.4), (0.6, 0.6); k = 1.5
T1 = FIGT({'O': O, 'A': A, 'B': B, 'C': C, 'A1': (A[0] * k, A[1] * k), 'B1': (B[0] * k, B[1] * k), 'C1': (C[0] * k, C[1] * k)},
          segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('A1', 'B1'), ('B1', 'C1'), ('C1', 'A1')], dash=[('O', 'A1'), ('O', 'B1'), ('O', 'C1')], px=300,
          cap=('\\(\\triangle A^{\\prime}B^{\\prime}C^{\\prime}\\) is the image of \\(\\triangle ABC\\): center \\(O\\), scale factor \\(\\dfrac{3}{2}\\).', '\\(\\triangle A^{\\prime}B^{\\prime}C^{\\prime}\\) là ảnh của \\(\\triangle ABC\\) qua phép vị tự tâm \\(O\\), tỉ số \\(\\dfrac{3}{2}\\).'))
assert 21 / 12 * 8 == 14 and 1.5 * 4 == 6

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 33–36', 'Bài 33–36'))
goals = [
 (r'recognize homothetic figures (center, scale factor) and similar figures;', r'nhận biết [[hình đồng dạng phối cảnh|hình đồng dạng phối cảnh (hình vị tự)]] (tâm, tỉ số) và [[hình đồng dạng]];'),
 (r'find image points: \(OA^{\prime}=k\cdot OA\);', r'xác định ảnh của điểm: \(OA^{\prime}=k\cdot OA\);'),
 (r'enlarge or reduce figures; use scales of maps and models.', r'[[phóng to]], [[thu nhỏ]] hình; dùng tỉ lệ bản đồ, mô hình.')]
vocab = [
 (r'<b>homothetic figures</b> – \(A^{\prime}\) on ray \(OA\) with \(OA^{\prime}=k\cdot OA\) for every point.', r'[[Hình đồng dạng phối cảnh|hình đồng dạng phối cảnh (hình vị tự)]] – mỗi điểm \(A\) có ảnh \(A^{\prime}\) trên tia \(OA\) với \(OA^{\prime}=k\cdot OA\).'),
 (r'<b>center of dilation</b> \(O\); <b>scale factor</b> \(k\).', r'[[Tâm vị tự]] \(O\); tỉ số \(k\).'),
 (r'<b>enlargement</b> (\(k>1\)), <b>reduction</b> (\(k<1\)).', r'[[Phóng to]] (\(k>1\)), [[thu nhỏ]] (\(k<1\)).'),
 (r'<b>similar figures</b> – one is congruent to a homothetic image of the other.', r'[[Hình đồng dạng]] – hình này bằng một hình phối cảnh của hình kia.'),
 (r'<b>corresponding lengths</b> – multiplied by \(k\); areas by \(k^2\).', r'[[Độ dài tương ứng]] – nhân với \(k\); diện tích nhân với \(k^2\).')]
phrases = [
 (r'<b>Enlarge the triangle with center \(O\) and scale factor \(\dfrac{3}{2}\).</b>', r'Phóng to tam giác với tâm \(O\), tỉ số \(\dfrac{3}{2}\).'),
 (r'<b>The two figures are similar with scale factor 2.</b>', r'Hai hình đồng dạng với tỉ số 2.'),
 (r'<b>On the map, 1 cm represents 250 m.</b>', r'Trên bản đồ, 1 cm biểu diễn 250 m.')]
review = (T(r'<b>Lesson 33.</b> Similar triangles: corresponding sides in ratio \(k\).', r'<b>Bài 33.</b> Tam giác đồng dạng: các cạnh tương ứng tỉ lệ \(k\).'))

theory = '<h3>37.1 %s</h3>' % TI('Homothetic figures', 'Hình đồng dạng phối cảnh')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'Given a point \(O\) and \(k>0\). The image of a point \(A\) is \(A^{\prime}\) on ray \(OA\) with \(OA^{\prime}=k\cdot OA\). Applying this to every point of a figure gives a homothetic figure; \(O\) is the center, \(k\) the scale factor.', r'Cho điểm \(O\) và số \(k>0\). Ảnh của điểm \(A\) là điểm \(A^{\prime}\) trên tia \(OA\) sao cho \(OA^{\prime}=k\cdot OA\). Làm như vậy với mọi điểm của một hình ta được hình đồng dạng phối cảnh; \(O\) là tâm, \(k\) là tỉ số.'), T1,
  T(r'\(k>1\): enlargement; \(k<1\): reduction.', r'\(k>1\): phóng to; \(k<1\): thu nhỏ.'))
theory += '<h3>37.2 %s</h3>' % TI('Similar figures', 'Hình đồng dạng')
theory += BOX('mint', ('Similar figures in real life', 'Hình đồng dạng trong thực tế'),
  T(r'Two figures are similar if one is congruent to a homothetic image of the other. Lengths are multiplied by \(k\), areas by \(k^2\). Maps, models and enlarged photos are similar figures.', r'Hai hình gọi là đồng dạng nếu hình này bằng một hình đồng dạng phối cảnh của hình kia. Độ dài nhân với \(k\), diện tích nhân với \(k^2\). Bản đồ, mô hình, ảnh phóng to là các hình đồng dạng.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Enlargement or reduction?', 'Phóng to hay thu nhỏ?'),
  T(r'Is a dilation with scale factor \(\dfrac{2}{3}\) an enlargement or a reduction? And with scale factor \(\dfrac{5}{2}\)?', r'Phép vị tự tỉ số \(\dfrac{2}{3}\) là phóng to hay thu nhỏ? Còn tỉ số \(\dfrac{5}{2}\)?'),
  (r'Compare \(k\) with 1.', r'So sánh \(k\) với 1.'),
  [T(r'\(\dfrac{2}{3}<1\): reduction. \(\dfrac{5}{2}>1\): enlargement.', r'\(\dfrac{2}{3}<1\): thu nhỏ. \(\dfrac{5}{2}>1\): phóng to.')], T(r'Reduction; enlargement.', r'Thu nhỏ; phóng to.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Image points', 'Ảnh của các điểm'),
  T(r'With center \(O\) and scale factor \(\dfrac{3}{2}\), \(OA=4\) cm, \(OB=2\) cm, \(OC=3\) cm. Find \(OA^{\prime}\), \(OB^{\prime}\), \(OC^{\prime}\).', r'Với tâm \(O\), tỉ số \(\dfrac{3}{2}\), \(OA=4\) cm, \(OB=2\) cm, \(OC=3\) cm. Tính \(OA^{\prime}\), \(OB^{\prime}\), \(OC^{\prime}\).'),
  (r'Multiply by \(\dfrac{3}{2}\).', r'Nhân với \(\dfrac{3}{2}\).'),
  [T(r'\(OA^{\prime}=6\), \(OB^{\prime}=3\), \(OC^{\prime}=4.5\) (cm).', r'\(OA^{\prime}=6\), \(OB^{\prime}=3\), \(OC^{\prime}=4{,}5\) (cm).')], T(r'6 cm, 3 cm, 4.5 cm.', r'6 cm, 3 cm, 4,5 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Are they similar?', 'Có đồng dạng không?'),
  T(r'Are any two squares similar? Any two rectangles?', r'Hai hình vuông bất kì có đồng dạng không? Hai hình chữ nhật bất kì thì sao?'),
  ('Compare the ratios of sides.', 'So sánh tỉ số các cạnh.'),
  [T(r'Two squares: all sides in the same ratio – similar. Rectangles 2 × 1 and 3 × 3: ratios \(\dfrac{3}{2}\ne 3\) – not similar.', r'Hai hình vuông: mọi cạnh cùng tỉ số – đồng dạng. Hình chữ nhật 2 × 1 và 3 × 3: tỉ số \(\dfrac{3}{2}\ne 3\) – không đồng dạng.')],
  T(r'Squares: yes; rectangles: not always.', r'Hình vuông: có; hình chữ nhật: không phải lúc nào cũng vậy.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Enlarging a label', 'Phóng to nhãn'),
  T(r'A label 12 cm × 8 cm is enlarged so that its length becomes 21 cm. Find its new width.', r'Một nhãn trang trí 12 cm × 8 cm được phóng to để chiều dài thành 21 cm. Tính chiều rộng mới.'),
  ('Find the scale factor.', 'Tìm tỉ số.'),
  [T(r'\(k=\dfrac{21}{12}=\dfrac{7}{4}\); width \(8\cdot\dfrac{7}{4}=14\) cm.', r'\(k=\dfrac{21}{12}=\dfrac{7}{4}\); chiều rộng \(8\cdot\dfrac{7}{4}=14\) cm.')], T(r'14 cm.', r'14 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A map', 'Bản đồ'),
  T(r'On a map with scale 1 : 25 000, the school and the library are 6 cm apart, and a park has area 4 cm². Find the real distance and the real area of the park.', r'Trên bản đồ tỉ lệ 1 : 25 000, trường và thư viện cách nhau 6 cm, một công viên có diện tích 4 cm². Tính khoảng cách thực và diện tích thực của công viên.'),
  ('Lengths × 25 000, areas × 25 000².', 'Độ dài nhân 25 000, diện tích nhân 25 000².'),
  [T(r'Distance: \(6\cdot 25\,000=150\,000\) cm \(=1.5\) km.', r'Khoảng cách: \(6\cdot 25\,000=150\,000\) cm \(=1{,}5\) km.'),
   T(r'1 cm on the map = 250 m, so 1 cm² = 62 500 m²; area \(=4\cdot 62\,500=250\,000\) m² \(=25\) ha.', r'1 cm trên bản đồ ứng với 250 m nên 1 cm² ứng với 62 500 m²; diện tích \(=4\cdot 62\,500=250\,000\) m² \(=25\) ha.')],
  T(r'1.5 km; 250 000 m².', r'1,5 km; 250 000 m².'))

_SETS = sp_g8h.BANK(sp_g8h.L37_GROUPS, start=1, seeds=(8371, 8372, 8373))
practice = LEVEL_PRACTICE(sp_g8h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Areas scale by \(k^2\),</b> not by \(k\).', r'<b>Diện tích thay đổi theo \(k^2\),</b> không phải \(k\).'),
 (r'<b>Image on the wrong side.</b> With \(k>0\), \(A^{\prime}\) lies on ray \(OA\).', r'<b>Ảnh nằm sai phía.</b> Với \(k>0\), \(A^{\prime}\) nằm trên tia \(OA\).'),
 (r'<b>Changing only one dimension</b> when enlarging: all lengths must be multiplied by \(k\).', r'<b>Chỉ đổi một kích thước</b> khi phóng to: mọi độ dài phải nhân với \(k\).'),
 (r'<b>Unit errors with map scales:</b> 1 : 25 000 means 1 cm ↔ 25 000 cm = 250 m.', r'<b>Sai đơn vị với tỉ lệ bản đồ:</b> 1 : 25 000 nghĩa là 1 cm ↔ 25 000 cm = 250 m.')]
summary = [
 (r'Dilation: \(A^{\prime}\) on ray \(OA\), \(OA^{\prime}=k\cdot OA\); \(k>1\) enlargement, \(k<1\) reduction.', r'Phép vị tự: \(A^{\prime}\) trên tia \(OA\), \(OA^{\prime}=k\cdot OA\); \(k>1\) phóng to, \(k<1\) thu nhỏ.'),
 (r'Similar figures: lengths × \(k\), areas × \(k^2\).', r'Hình đồng dạng: độ dài nhân \(k\), diện tích nhân \(k^2\).'),
 (r'Maps and models are similar figures.', r'Bản đồ, mô hình là các hình đồng dạng.'),
 (r'Key English: similar figures, homothetic figures, center of dilation, scale factor, enlargement, reduction.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hình đồng dạng]], [[hình đồng dạng phối cảnh|hình đồng dạng phối cảnh (hình vị tự)]], [[tâm vị tự]], [[phóng to]], [[thu nhỏ]], [[độ dài tương ứng]].')]
checks = [
 (r'I can find image points of a dilation.', r'Em xác định được ảnh của điểm qua phép vị tự.'),
 (r'I can tell enlargements from reductions.', r'Em phân biệt được phóng to và thu nhỏ.'),
 (r'I can use scales of maps and models.', r'Em dùng được tỉ lệ bản đồ, mô hình.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Similar Figures', title_vi='Hình đồng dạng', topic=TOPIC,
       folder='similar-triangles', file='similar-figures', catalog_title_vi='Hình đồng dạng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Homothetic and similar figures; enlargements, reductions, maps and models.', level='Basic', minutes=45,
       description_vi='Bài 37 – Hình đồng dạng phối cảnh (tâm, tỉ số); hình đồng dạng; phóng to, thu nhỏ; bản đồ, mô hình.',
       tags_vi=['hình đồng dạng', 'phóng to', 'thu nhỏ'],
       prerequisites=['g8-similar-01'], tags=['similar figures', 'dilation'], order=370)
