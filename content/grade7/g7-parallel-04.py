# -*- coding: utf-8 -*-
"""Nội dung bài g7-parallel-04 = Toán 7 KNTT, Bài 11: Định lí và chứng minh định lí – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 3 – Lesson 11 (tr. 38–40)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7b

LID = 'g7-parallel-04'
CH = 'Góc và đường thẳng song song'
TOPIC = ('Angles and Parallel Lines', CH)
ensure_vocab([
 ('g7-theorem', 'theorem', 'định lí', CH, 'A theorem is a statement proved to be true.', ''),
 ('g7-hypothesis', 'hypothesis', 'giả thiết', CH, 'The hypothesis comes after “If”.', 'GT'),
 ('g7-conclusion', 'conclusion', 'kết luận', CH, 'The conclusion comes after “then”.', 'KL'),
 ('g7-proof', 'proof', 'chứng minh (định lí)', CH, 'A proof is a chain of logical reasoning.', ''),
 ('g7-ifthen', 'if-then statement', 'mệnh đề dạng “Nếu … thì …”', CH, 'If two angles are vertical angles, then they are equal.', ''),
 ('g7-counterex', 'counterexample', 'phản ví dụ', CH, 'One counterexample shows that a statement is false.', ''),
])
load_vocab()

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 8–10', 'Bài 8–10'))
goals = [
 (r'recognize a theorem, its hypothesis and conclusion;', r'nhận biết [[định lí]], [[giả thiết]], [[kết luận]];'),
 (r'write a theorem in “If … then …” form and with symbols;', r'phát biểu định lí dưới dạng [[“Nếu … thì …”|mệnh đề dạng “Nếu … thì …”]] và viết giả thiết, kết luận bằng kí hiệu;'),
 (r'follow and arrange the steps of a simple proof; use counterexamples.', r'hiểu, sắp xếp các bước [[chứng minh|chứng minh (định lí)]] đơn giản; dùng [[phản ví dụ]].')]
vocab = [
 (r'<b>theorem</b> – a statement proved to be true from known facts.', r'[[Định lí]] – khẳng định đúng được suy ra từ những khẳng định đúng đã biết.'),
 (r'<b>hypothesis</b> (after “If”) and <b>conclusion</b> (after “then”).', r'[[Giả thiết]] (sau “Nếu”) và [[kết luận]] (sau “thì”).'),
 (r'<b>proof</b> – a chain of reasoning from the hypothesis to the conclusion.', r'[[Chứng minh|chứng minh (định lí)]] – dùng lập luận để từ giả thiết suy ra kết luận.'),
 (r'<b>counterexample</b> – an example showing that a statement is false.', r'[[Phản ví dụ]] – ví dụ cho thấy một khẳng định là sai.')]
phrases = [
 (r'<b>If two angles are vertical angles, then they are equal.</b>', r'Nếu hai góc đối đỉnh thì chúng bằng nhau.'),
 (r'<b>What is given? What must be proved?</b>', r'Giả thiết là gì? Cần chứng minh điều gì?'),
 (r'<b>This counterexample shows the statement is false.</b>', r'Phản ví dụ này chứng tỏ khẳng định là sai.')]
review = (T(r'<b>Lessons 8–10.</b> Vertical angles are equal; signs and properties of parallel lines.', r'<b>Bài 8–10.</b> Hai góc đối đỉnh bằng nhau; dấu hiệu và tính chất hai đường thẳng song song.'))

theory = '<h3>11.1 %s</h3>' % TI('Theorems', 'Định lí')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'A <b>theorem</b> is a true statement deduced from known true statements. It is usually written “If \(A\) then \(B\)”: \(A\) is the <b>hypothesis</b>, \(B\) the <b>conclusion</b>.', r'<b>Định lí</b> là một khẳng định đúng được suy ra từ những khẳng định đúng đã biết. Định lí thường phát biểu dạng “Nếu \(A\) thì \(B\)”: \(A\) là <b>giả thiết</b>, \(B\) là <b>kết luận</b>.'),
  T(r'Example: “If two lines are cut by a transversal and the alternate interior angles are equal, then the lines are parallel.”', r'Ví dụ: “Nếu một đường thẳng cắt hai đường thẳng và tạo thành một cặp góc so le trong bằng nhau thì hai đường thẳng đó song song.”'))
theory += '<h3>11.2 %s</h3>' % TI('Proving a theorem', 'Chứng minh định lí')
theory += BOX('mint', ('Proof', 'Chứng minh'),
  T(r'A proof uses reasoning, step by step, from the hypothesis to the conclusion, each step justified by a definition, a postulate or a known theorem. To show that a statement is false, one <b>counterexample</b> is enough.', r'Chứng minh định lí là dùng lập luận, từng bước, để từ giả thiết suy ra kết luận; mỗi bước dựa trên định nghĩa, tiên đề hoặc định lí đã biết. Để chứng tỏ một khẳng định sai, chỉ cần một <b>phản ví dụ</b>.'),
  T(r'<b>Proof that vertical angles are equal:</b> \(\widehat{O_1}+\widehat{O_2}=180^\circ\), \(\widehat{O_3}+\widehat{O_2}=180^\circ\) (linear pairs) \(\Rightarrow\widehat{O_1}=\widehat{O_3}\).', r'<b>Chứng minh hai góc đối đỉnh bằng nhau:</b> \(\widehat{O_1}+\widehat{O_2}=180^\circ\), \(\widehat{O_3}+\widehat{O_2}=180^\circ\) (kề bù) \(\Rightarrow\widehat{O_1}=\widehat{O_3}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Hypothesis and conclusion', 'Giả thiết và kết luận'),
  T(r'Find the hypothesis and conclusion: “If two distinct lines are perpendicular to the same line, then they are parallel.”', r'Tìm giả thiết, kết luận: “Nếu hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thì chúng song song với nhau.”'),
  ('After “If” / after “then”.', 'Sau “Nếu” / sau “thì”.'),
  [T(r'Hypothesis: \(a\perp c\), \(b\perp c\). Conclusion: \(a\parallel b\).', r'GT: \(a\perp c\), \(b\perp c\). KL: \(a\parallel b\).')], T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('If–then form', 'Dạng “Nếu … thì …”'),
  T(r'Rewrite “Two angles forming a linear pair add up to \(180^\circ\)” in “If … then …” form.', r'Viết lại “Hai góc kề bù có tổng số đo bằng \(180^\circ\)” dưới dạng “Nếu … thì …”.'),
  ('Find the condition and the result.', 'Tìm điều kiện và kết quả.'),
  [T(r'If two angles form a linear pair, then their sum is \(180^\circ\).', r'Nếu hai góc kề bù thì tổng số đo của chúng bằng \(180^\circ\).')], T(r'See above.', r'Như trên.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Counterexample', 'Phản ví dụ'),
  T(r'Is “If two angles are equal, then they are vertical angles” true?', r'Khẳng định “Nếu hai góc bằng nhau thì chúng đối đỉnh” có đúng không?'),
  ('Look for equal angles that are not vertical.', 'Tìm hai góc bằng nhau nhưng không đối đỉnh.'),
  [T(r'False: the two base angles of an isosceles triangle are equal but not vertical.', r'Sai: hai góc ở đáy của tam giác cân bằng nhau nhưng không đối đỉnh.')], T(r'False.', r'Sai.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Arranging a proof', 'Sắp xếp chứng minh'),
  T(r'Prove: if \(a\perp c\) and \(b\perp c\) then \(a\parallel b\). Arrange: (1) so \(a\parallel b\); (2) the corresponding angles are both \(90^\circ\); (3) \(c\) cuts \(a\) and \(b\).', r'Chứng minh: nếu \(a\perp c\) và \(b\perp c\) thì \(a\parallel b\). Sắp xếp: (1) nên \(a\parallel b\); (2) hai góc đồng vị cùng bằng \(90^\circ\); (3) \(c\) cắt \(a\) và \(b\).'),
  ('Hypothesis first, conclusion last.', 'Giả thiết trước, kết luận sau cùng.'),
  [T(r'(3) → (2) → (1).', r'(3) → (2) → (1).')], T(r'(3), (2), (1).', r'(3), (2), (1).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Writing a short proof', 'Viết một chứng minh ngắn'),
  T(r'\(Ot\) bisects \(\widehat{xOy}\); \(Ot^{\prime}\) is the opposite ray of \(Ot\). Prove that \(\widehat{xOt^{\prime}}=\widehat{yOt^{\prime}}\).', r'\(Ot\) là tia phân giác của \(\widehat{xOy}\); \(Ot^{\prime}\) là tia đối của tia \(Ot\). Chứng minh \(\widehat{xOt^{\prime}}=\widehat{yOt^{\prime}}\).'),
  ('Linear pairs with \\(\\widehat{xOt}\\), \\(\\widehat{yOt}\\).', 'Kề bù với \\(\\widehat{xOt}\\), \\(\\widehat{yOt}\\).'),
  [T(r'\(\widehat{xOt^{\prime}}=180^\circ-\widehat{xOt}\), \(\widehat{yOt^{\prime}}=180^\circ-\widehat{yOt}\) (linear pairs), and \(\widehat{xOt}=\widehat{yOt}\) (bisector), so \(\widehat{xOt^{\prime}}=\widehat{yOt^{\prime}}\).', r'\(\widehat{xOt^{\prime}}=180^\circ-\widehat{xOt}\), \(\widehat{yOt^{\prime}}=180^\circ-\widehat{yOt}\) (kề bù), mà \(\widehat{xOt}=\widehat{yOt}\) (tia phân giác) nên \(\widehat{xOt^{\prime}}=\widehat{yOt^{\prime}}\).')],
  T(r'Proved.', r'Đã chứng minh.'))

_SETS = sp_g7b.BANK(sp_g7b.L11_GROUPS, start=1, seeds=(7111, 7112, 7113))
practice = LEVEL_PRACTICE(sp_g7b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Swapping hypothesis and conclusion.</b>', r'<b>Đảo ngược giả thiết và kết luận.</b>'),
 (r'<b>Checking a few cases is not a proof.</b>', r'<b>Kiểm tra vài trường hợp chưa phải là chứng minh.</b>'),
 (r'<b>Using the conclusion inside the proof.</b>', r'<b>Dùng chính kết luận trong khi chứng minh.</b>')]
summary = [
 (r'Theorem “If A then B”: A hypothesis, B conclusion.', r'Định lí “Nếu A thì B”: A là giả thiết, B là kết luận.'),
 (r'Proof: reasoning from hypothesis to conclusion; one counterexample shows a statement is false.', r'Chứng minh: lập luận từ giả thiết đến kết luận; một phản ví dụ đủ chứng tỏ khẳng định sai.'),
 (r'Key English: theorem, hypothesis, conclusion, proof, if-then statement, counterexample.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[định lí]], [[giả thiết]], [[kết luận]], [[chứng minh|chứng minh (định lí)]], [[mệnh đề dạng “Nếu … thì …”]], [[phản ví dụ]].')]
checks = [
 (r'I can identify the hypothesis and conclusion.', r'Em chỉ ra được giả thiết, kết luận.'),
 (r'I can write a theorem in if–then form.', r'Em viết được định lí dạng “Nếu … thì …”.'),
 (r'I can arrange proof steps and find counterexamples.', r'Em sắp xếp được các bước chứng minh và tìm được phản ví dụ.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Theorems and Proofs', title_vi='Định lí và chứng minh định lí', topic=TOPIC,
       folder='angles-parallel-lines', file='theorems-proofs', catalog_title_vi='Định lí và chứng minh định lí',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Theorems, hypotheses, conclusions; proofs and counterexamples.', level='Basic', minutes=45,
       description_vi='Bài 11 – Định lí, giả thiết, kết luận; chứng minh định lí; phản ví dụ.',
       tags_vi=['định lí', 'chứng minh'],
       prerequisites=['g7-parallel-03'], tags=['theorem', 'proof'], order=110)
