# -*- coding: utf-8 -*-
"""Nội dung bài g8-similar-03 = Toán 8 KNTT, Bài 35: Định lí Pythagore và ứng dụng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 9 – Lesson 35 (tr. 130–132). Q7: không rút gọn căn – số liệu chọn bộ ba Pythagore."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8h
from sp_g8b import FIGT

LID = 'g8-similar-03'
CH = 'Tam giác đồng dạng'
TOPIC = ('Similar Triangles', CH)
ensure_vocab([
 ('g8-pyth', 'Pythagorean theorem', 'định lí Pythagore', CH, 'By the Pythagorean theorem, BC² = AB² + AC².', '\\(BC^2=AB^2+AC^2\\)'),
 ('g8-pyth-conv', 'converse of the Pythagorean theorem', 'định lí Pythagore đảo', CH, 'Since 5² = 3² + 4², the triangle is right.', ''),
 ('g8-hypotenuse', 'hypotenuse', 'cạnh huyền (lớp 8)', CH, 'The hypotenuse is opposite the right angle.', ''),
 ('g8-leg-rt', 'leg (of a right triangle)', 'cạnh góc vuông', CH, 'AB and AC are the legs.', ''),
 ('g8-sqrt', 'square root', 'căn bậc hai (lớp 8)', CH, 'BC is the square root of 25, so BC = 5.', ''),
])
load_vocab()

T1 = FIGT({'A': (0, 0), 'B': (0, 2.1), 'C': (2.8, 0)}, segs=[('A', 'B'), ('B', 'C'), ('C', 'A')], right=[('B', 'A', 'C')],
          cap=('Right triangle: \\(BC^2=AB^2+AC^2\\).', 'Tam giác vuông: \\(BC^2=AB^2+AC^2\\).'))
T2 = FIGT({'A': (0, 0), 'B': (4.0, 0), 'C': (4.0, 3.0), 'D': (0, 3.0)}, segs=[('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')], dash=[('A', 'C')], px=280,
          cap=('Plaza \\(120\\text{ m}\\times 90\\text{ m}\\): walking along \\(AC\\).', 'Quảng trường \\(120\\text{ m}\\times 90\\text{ m}\\): đi theo đường chéo \\(AC\\).'))
assert 120 ** 2 + 90 ** 2 == 150 ** 2 and 6 ** 2 + 8 ** 2 == 10 ** 2 and 13 ** 2 - 5 ** 2 == 12 ** 2 and 5 ** 2 == 3 ** 2 + 4 ** 2

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('square roots (grade 7)', 'căn bậc hai số học (lớp 7)'))
goals = [
 (r'state the Pythagorean theorem and its converse;', r'phát biểu được [[định lí Pythagore]] và [[định lí đảo|định lí Pythagore đảo]];'),
 (r'compute the hypotenuse or a leg; check whether a triangle is right;', r'tính [[cạnh huyền|cạnh huyền (lớp 8)]] hoặc [[cạnh góc vuông]]; kiểm tra một tam giác có vuông không;'),
 (r'solve problems with rhombuses, rectangles, isosceles triangles and shortcuts.', r'giải bài toán về hình thoi, hình chữ nhật, tam giác cân, đường đi tắt.')]
vocab = [
 (r'<b>hypotenuse</b> – the side opposite the right angle, the longest side; <b>legs</b> – the other two sides.', r'[[Cạnh huyền|cạnh huyền (lớp 8)]] – cạnh đối diện góc vuông, dài nhất; [[cạnh góc vuông]] – hai cạnh còn lại.'),
 (r'<b>Pythagorean theorem</b> – \(BC^2=AB^2+AC^2\).', r'[[Định lí Pythagore]] – \(BC^2=AB^2+AC^2\).'),
 (r'<b>converse</b> – if \(BC^2=AB^2+AC^2\) then \(\widehat{A}=90^\circ\).', r'[[Định lí Pythagore đảo]] – nếu \(BC^2=AB^2+AC^2\) thì \(\widehat{A}=90^\circ\).'),
 (r'<b>square root</b> – \(BC=\sqrt{25}=5\).', r'[[Căn bậc hai|căn bậc hai (lớp 8)]] – \(BC=\sqrt{25}=5\).')]
phrases = [
 (r'<b>In a right triangle, the square of the hypotenuse equals the sum of the squares of the legs.</b>', r'Trong tam giác vuông, bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông.'),
 (r'<b>Since \(13^2=5^2+12^2\), the triangle is right-angled.</b>', r'Vì \(13^2=5^2+12^2\) nên tam giác vuông.'),
 (r'<b>Take the square root of both sides.</b>', r'Lấy căn bậc hai hai vế.')]
review = (T(r'<b>Grade 7.</b> \(\sqrt{25}=5\), \(\sqrt{144}=12\), \(\sqrt{0.25}=0.5\).', r'<b>Lớp 7.</b> \(\sqrt{25}=5\), \(\sqrt{144}=12\), \(\sqrt{0{,}25}=0{,}5\).'))

theory = '<h3>35.1 %s</h3>' % TI('The Pythagorean theorem', 'Định lí Pythagore')
theory += BOX('mint', ('Theorem and converse', 'Định lí và định lí đảo'),
  T(r'In triangle \(ABC\) right-angled at \(A\): \(BC^2=AB^2+AC^2\).', r'Trong tam giác \(ABC\) vuông tại \(A\): \(BC^2=AB^2+AC^2\).'), T1,
  T(r'<b>Converse:</b> if \(BC^2=AB^2+AC^2\), then triangle \(ABC\) is right-angled at \(A\).', r'<b>Định lí đảo:</b> nếu \(BC^2=AB^2+AC^2\) thì tam giác \(ABC\) vuông tại \(A\).'))
theory += '<h3>35.2 %s</h3>' % TI('Applications', 'Ứng dụng')
theory += BOX('blue', ('Common uses', 'Thường gặp'),
  T(r'Diagonal of a rectangle \(a\times b\): \(\sqrt{a^2+b^2}\). Side of a rhombus with diagonals \(d_1, d_2\): \(\sqrt{\left(\dfrac{d_1}{2}\right)^2+\left(\dfrac{d_2}{2}\right)^2}\). Height of an isosceles triangle: \(\sqrt{\text{leg}^2-\left(\dfrac{\text{base}}{2}\right)^2}\).', r'Đường chéo hình chữ nhật \(a\times b\): \(\sqrt{a^2+b^2}\). Cạnh hình thoi có hai đường chéo \(d_1, d_2\): \(\sqrt{\left(\dfrac{d_1}{2}\right)^2+\left(\dfrac{d_2}{2}\right)^2}\). Đường cao tam giác cân: \(\sqrt{\text{cạnh bên}^2-\left(\dfrac{\text{đáy}}{2}\right)^2}\).'), T2)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Hypotenuse', 'Tính cạnh huyền'),
  T(r'Triangle \(ABC\) is right-angled at \(A\), \(AB=6\) cm, \(AC=8\) cm. Find \(BC\).', r'Tam giác \(ABC\) vuông tại \(A\), \(AB=6\) cm, \(AC=8\) cm. Tính \(BC\).'),
  ('Square, add, take the square root.', 'Bình phương, cộng, lấy căn.'),
  [T(r'\(BC^2=36+64=100\Rightarrow BC=10\) cm.', r'\(BC^2=36+64=100\Rightarrow BC=10\) cm.')], T(r'10 cm.', r'10 cm.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('A leg', 'Tính cạnh góc vuông'),
  T(r'Triangle \(MNP\) is right-angled at \(M\), \(NP=13\) cm, \(MN=5\) cm. Find \(MP\).', r'Tam giác \(MNP\) vuông tại \(M\), \(NP=13\) cm, \(MN=5\) cm. Tính \(MP\).'),
  ('Subtract the squares.', 'Lấy hiệu các bình phương.'),
  [T(r'\(MP^2=169-25=144\Rightarrow MP=12\) cm.', r'\(MP^2=169-25=144\Rightarrow MP=12\) cm.')], T(r'12 cm.', r'12 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Is it a right triangle?', 'Có phải tam giác vuông?'),
  T(r'Which triples are side lengths of a right triangle: (a) 9, 12, 15; (b) 4, 5, 6?', r'Bộ ba nào là độ dài ba cạnh của tam giác vuông: (a) 9, 12, 15; (b) 4, 5, 6?'),
  ('Compare the square of the longest side with the sum of the other squares.', 'So sánh bình phương cạnh lớn nhất với tổng bình phương hai cạnh kia.'),
  [T(r'(a) \(81+144=225=15^2\): right. (b) \(16+25=41\ne 36\): not right.', r'(a) \(81+144=225=15^2\): vuông. (b) \(16+25=41\ne 36\): không vuông.')],
  T(r'(a) only.', r'Chỉ (a).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Side of a rhombus', 'Cạnh hình thoi'),
  T(r'A rhombus has diagonals 16 cm and 30 cm. Find its side.', r'Hình thoi có hai đường chéo 16 cm và 30 cm. Tính cạnh hình thoi.'),
  ('The diagonals bisect each other at right angles.', 'Hai đường chéo vuông góc tại trung điểm mỗi đường.'),
  [T(r'Side \(=\sqrt{8^2+15^2}=\sqrt{289}=17\) cm.', r'Cạnh \(=\sqrt{8^2+15^2}=\sqrt{289}=17\) cm.')], T(r'17 cm.', r'17 cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A shortcut', 'Đường đi tắt'),
  T(r'A plaza is a rectangle 120 m × 90 m. How much shorter is walking along the diagonal than along two sides?', r'Một quảng trường hình chữ nhật 120 m × 90 m. Đi theo đường chéo ngắn hơn đi theo hai cạnh bao nhiêu mét?'),
  ('Diagonal first.', 'Tính đường chéo trước.'),
  [T(r'\(AC=\sqrt{120^2+90^2}=150\) m; \(120+90-150=60\) m.', r'\(AC=\sqrt{120^2+90^2}=150\) m; \(120+90-150=60\) m.')], T(r'60 m shorter.', r'Ngắn hơn 60 m.'))

_SETS = sp_g8h.BANK(sp_g8h.L35_GROUPS, start=1, seeds=(8351, 8352, 8353))
practice = LEVEL_PRACTICE(sp_g8h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Adding instead of subtracting</b> when the hypotenuse is known: \(\text{leg}^2=\text{hyp}^2-\text{leg}^2\).', r'<b>Cộng thay vì trừ</b> khi đã biết cạnh huyền: \(\text{cạnh góc vuông}^2=\text{huyền}^2-\text{cạnh kia}^2\).'),
 (r'<b>\(\sqrt{a^2+b^2}\ne a+b\).</b>', r'<b>\(\sqrt{a^2+b^2}\ne a+b\).</b>'),
 (r'<b>Wrong right angle.</b> The right angle is opposite the longest side.', r'<b>Nhầm đỉnh góc vuông.</b> Góc vuông đối diện cạnh lớn nhất.'),
 (r'<b>Using full diagonals</b> for the rhombus side: use half of each diagonal.', r'<b>Dùng nguyên đường chéo</b> khi tính cạnh hình thoi: phải dùng nửa đường chéo.')]
summary = [
 (r'\(\widehat{A}=90^\circ\Leftrightarrow BC^2=AB^2+AC^2\).', r'\(\widehat{A}=90^\circ\Leftrightarrow BC^2=AB^2+AC^2\).'),
 (r'Hypotenuse \(=\sqrt{\text{leg}_1^2+\text{leg}_2^2}\); leg \(=\sqrt{\text{hyp}^2-\text{leg}^2}\).', r'Cạnh huyền \(=\sqrt{a^2+b^2}\); cạnh góc vuông \(=\sqrt{c^2-a^2}\).'),
 (r'Common triples: 3–4–5, 5–12–13, 8–15–17, 7–24–25.', r'Các bộ ba thường gặp: 3–4–5, 5–12–13, 8–15–17, 7–24–25.'),
 (r'Key English: Pythagorean theorem, converse, hypotenuse, leg, square root.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[định lí Pythagore]], [[định lí Pythagore đảo]], [[cạnh huyền|cạnh huyền (lớp 8)]], [[cạnh góc vuông]], [[căn bậc hai|căn bậc hai (lớp 8)]].')]
checks = [
 (r'I can find the hypotenuse or a leg.', r'Em tính được cạnh huyền hoặc cạnh góc vuông.'),
 (r'I can decide whether a triangle is right.', r'Em kiểm tra được tam giác có vuông không.'),
 (r'I can use the theorem in figures and real situations.', r'Em vận dụng được định lí trong hình học và thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Pythagorean Theorem and Its Applications', title_vi='Định lí Pythagore và ứng dụng', topic=TOPIC,
       folder='similar-triangles', file='pythagorean-theorem', catalog_title_vi='Định lí Pythagore và ứng dụng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The Pythagorean theorem, its converse and applications.', level='Intermediate', minutes=45,
       description_vi='Bài 35 – Định lí Pythagore, định lí đảo; tính cạnh; ứng dụng trong hình học và thực tế.',
       tags_vi=['định lí Pythagore', 'tam giác vuông'],
       prerequisites=[], tags=['Pythagorean theorem', 'right triangle'], order=350)
