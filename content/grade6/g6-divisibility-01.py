# -*- coding: utf-8 -*-
"""Nội dung bài g6-divisibility-01 = Toán 6 KNTT, Bài 8: Quan hệ chia hết và tính chất – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 2 – Lesson 8. Tập ước, tập bội: Mức 1 Ư(a), B(a); Mức 2–3 F(a), M(a)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6

LID = 'g6-divisibility-01'
CH = 'Tính chia hết trong tập hợp các số tự nhiên'
TOPIC = ('Divisibility in the Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-divisible', 'divisible by (⋮)', 'chia hết cho', CH, '24 ⋮ 6: 24 is divisible by 6.', '⋮'),
 ('g6-factor', 'factor (divisor)', 'ước', CH, '6 is a factor of 24.', ''),
 ('g6-multiple', 'multiple', 'bội', CH, '24 is a multiple of 6.', ''),
])
load_vocab()
assert [d for d in range(1, 25) if 24 % d == 0] == [1, 2, 3, 4, 6, 8, 12, 24] and (36 + 84 + 120) % 6 == 0 and (35 + 49 + 16) % 7 != 0

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Division (Lesson 5)', 'Phép chia (Bài 5)'))
goals = [
 (r'recognize the relation “is divisible by” and use the symbol \(\vdots\);', r'nhận biết quan hệ [[chia hết cho]], sử dụng kí hiệu \(\vdots\);'),
 (r'find the factors and the multiples of a number;', r'tìm các [[ước]] và các [[bội]] của một số;'),
 (r'use the divisibility properties of a sum and a difference.', r'vận dụng tính chất chia hết của một tổng, một hiệu.')]
vocab = [
 (r'<b>divisible by</b>: \(a\ \vdots\ b\); <b>not divisible by</b>: \(a\ \not\vdots\ b\).', r'[[Chia hết cho]]: \(a\ \vdots\ b\); không chia hết cho: \(a\ \not\vdots\ b\).'),
 (r'<b>factor</b> (also <b>divisor</b>), <b>multiple</b>.', r'[[Ước]], [[bội]].'),
 (r'\(F(a)\): the set of factors of \(a\); \(M(a)\): the set of multiples of \(a\).', r'\(\text{Ư}(a)\): tập hợp các ước của \(a\); \(\text{B}(a)\): tập hợp các bội của \(a\).')]
phrases = [
 (r'<b>“\(24\ \vdots\ 6\)” is read “24 is divisible by 6”.</b>', r'“\(24\ \vdots\ 6\)” đọc là “24 chia hết cho 6”.'),
 (r'<b>6 is a factor of 24, and 24 is a multiple of 6.</b>', r'6 là ước của 24, còn 24 là bội của 6.'),
 (r'<b>Each term of the sum is divisible by 6, so the sum is divisible by 6.</b>', r'Mỗi số hạng của tổng đều chia hết cho 6 nên tổng chia hết cho 6.')]
review = T(r'<b>Lesson 5.</b> \(a=b\cdot q+r\), \(0\le r\lt b\); \(r=0\): exact division.', r'<b>Bài 5.</b> \(a=b\cdot q+r\), \(0\le r\lt b\); \(r=0\): phép chia hết.')

theory = '<h3>8.1 %s</h3>' % TI('Divisibility, factors and multiples', 'Quan hệ chia hết, ước và bội')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'For \(b\ne 0\): if there is a natural number \(k\) with \(a=k\cdot b\), we say \(a\) is <b>divisible by</b> \(b\) and write \(a\ \vdots\ b\). Then \(b\) is a <b>factor</b> of \(a\) and \(a\) is a <b>multiple</b> of \(b\).', r'Với \(b\ne 0\): nếu có số tự nhiên \(k\) sao cho \(a=k\cdot b\) thì ta nói \(a\) <b>chia hết cho</b> \(b\), kí hiệu \(a\ \vdots\ b\). Khi đó \(b\) là <b>ước</b> của \(a\), \(a\) là <b>bội</b> của \(b\).'),
  T(r'<b>Finding factors of \(a\):</b> divide \(a\) by \(1, 2, 3, \ldots, a\); keep the divisors that give no remainder. \(F(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\).', r'<b>Tìm ước của \(a\):</b> lần lượt chia \(a\) cho \(1; 2; 3; \ldots; a\); các số chia hết là ước. \(\text{Ư}(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\).'),
  T(r'<b>Finding multiples of \(b\):</b> multiply \(b\) by \(0, 1, 2, 3, \ldots\) \(M(8)=\{0; 8; 16; 24; 32; \ldots\}\).', r'<b>Tìm bội của \(b\):</b> nhân \(b\) lần lượt với \(0; 1; 2; 3; \ldots\) \(\text{B}(8)=\{0; 8; 16; 24; 32; \ldots\}\).'),
  T(r'1 is a factor of every number; 0 is a multiple of every non-zero number.', r'Số 1 là ước của mọi số; số 0 là bội của mọi số khác 0.'))
theory += '<h3>8.2 %s</h3>' % TI('Divisibility of a sum and a difference', 'Tính chất chia hết của một tổng, một hiệu')
theory += BOX('mint', ('Properties', 'Tính chất'),
  T(r'If every term is divisible by \(m\), the sum (difference) is divisible by \(m\): \(a\ \vdots\ m,\ b\ \vdots\ m\Rightarrow (a+b)\ \vdots\ m\).', r'Nếu tất cả các số hạng đều chia hết cho \(m\) thì tổng (hiệu) chia hết cho \(m\): \(a\ \vdots\ m,\ b\ \vdots\ m\Rightarrow (a+b)\ \vdots\ m\).'),
  T(r'If exactly one term is not divisible by \(m\) and all the others are, the sum (difference) is not divisible by \(m\).', r'Nếu có đúng một số hạng không chia hết cho \(m\), các số hạng còn lại đều chia hết cho \(m\) thì tổng (hiệu) không chia hết cho \(m\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Factor or multiple?', 'Ước hay bội?'),
  T(r'Fill in “factor” or “multiple”: a) 6 is a … of 24; b) 45 is a … of 9; c) is \(35\ \vdots\ 7\)? is \(35\ \vdots\ 4\)?', r'Điền “ước” hoặc “bội”: a) 6 là … của 24; b) 45 là … của 9; c) \(35\) có chia hết cho \(7\) không? cho \(4\) không?'),
  ('\\(a=k\\cdot b\\): \\(b\\) is a factor, \\(a\\) is a multiple.', '\\(a=k\\cdot b\\): \\(b\\) là ước, \\(a\\) là bội.'),
  [T(r'a) \(24=4\cdot 6\): 6 is a factor of 24. b) \(45=5\cdot 9\): 45 is a multiple of 9.', r'a) \(24=4\cdot 6\): 6 là ước của 24. b) \(45=5\cdot 9\): 45 là bội của 9.'),
   T(r'c) \(35=5\cdot 7\), so \(35\ \vdots\ 7\); \(35=4\cdot 8+3\), so \(35\ \not\vdots\ 4\).', r'c) \(35=5\cdot 7\) nên \(35\ \vdots\ 7\); \(35=4\cdot 8+3\) nên \(35\ \not\vdots\ 4\).')],
  T(r'factor; multiple; yes; no.', r'ước; bội; có; không.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('All factors', 'Tìm tất cả các ước'),
  T(r'Find \(F(24)\) and \(F(36)\).', r'Tìm \(\text{Ư}(24)\) và \(\text{Ư}(36)\).'),
  ('Write the number as a product of two numbers in all ways.', 'Viết số đó thành tích hai số theo mọi cách.'),
  [T(r'\(24=1\cdot 24=2\cdot 12=3\cdot 8=4\cdot 6\): \(F(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\).', r'\(24=1\cdot 24=2\cdot 12=3\cdot 8=4\cdot 6\): \(\text{Ư}(24)=\{1; 2; 3; 4; 6; 8; 12; 24\}\).'),
   T(r'\(36=1\cdot 36=2\cdot 18=3\cdot 12=4\cdot 9=6\cdot 6\): \(F(36)=\{1; 2; 3; 4; 6; 9; 12; 18; 36\}\).', r'\(36=1\cdot 36=2\cdot 18=3\cdot 12=4\cdot 9=6\cdot 6\): \(\text{Ư}(36)=\{1; 2; 3; 4; 6; 9; 12; 18; 36\}\).')],
  T(r'24 has 8 factors, 36 has 9 factors.', r'24 có 8 ước, 36 có 9 ước.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Multiples', 'Tìm bội'),
  T(r'Write the multiples of 8 that are less than 50.', r'Viết các bội của 8 nhỏ hơn 50.'),
  ('Do not forget 0.', 'Đừng quên số 0.'),
  [T(r'\(8\cdot 0, 8\cdot 1, \ldots, 8\cdot 6\): \(0; 8; 16; 24; 32; 40; 48\); \(8\cdot 7=56\gt 50\).', r'\(8\cdot 0; 8\cdot 1; \ldots; 8\cdot 6\): \(0; 8; 16; 24; 32; 40; 48\); \(8\cdot 7=56\gt 50\).')],
  T(r'\(\{0; 8; 16; 24; 32; 40; 48\}\).', r'\(\{0; 8; 16; 24; 32; 40; 48\}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Without calculating', 'Không cần tính'),
  T(r'Without calculating the result, decide: a) is \(36+84+120\) divisible by 6? b) is \(35+49+16\) divisible by 7? c) is \(120-48\) divisible by 12?', r'Không tính kết quả, hãy cho biết: a) \(36+84+120\) có chia hết cho 6 không? b) \(35+49+16\) có chia hết cho 7 không? c) \(120-48\) có chia hết cho 12 không?'),
  ('Check each term.', 'Xét từng số hạng.'),
  [T(r'a) 36, 84, 120 are all divisible by 6, so the sum is. b) 35 and 49 are divisible by 7, 16 is not, so the sum is not.', r'a) 36, 84, 120 đều chia hết cho 6 nên tổng chia hết cho 6. b) 35, 49 chia hết cho 7, còn 16 thì không nên tổng không chia hết cho 7.'),
   T(r'c) \(120\ \vdots\ 12\) and \(48\ \vdots\ 12\), so \((120-48)\ \vdots\ 12\).', r'c) \(120\ \vdots\ 12\) và \(48\ \vdots\ 12\) nên \((120-48)\ \vdots\ 12\).')],
  T(r'Yes; no; yes.', r'Có; không; có.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Equal groups', 'Chia nhóm bằng nhau'),
  T(r'Class 6C has 45 students. The teacher wants to divide them into groups with the same number of students, at least 3 and at most 10 in each group. What are the possible group sizes and the numbers of groups?', r'Lớp 6C có 45 học sinh. Cô giáo muốn chia lớp thành các nhóm có số bạn bằng nhau, mỗi nhóm ít nhất 3 bạn và nhiều nhất 10 bạn. Có những cách chia nào?'),
  ('The group size is a factor of 45.', 'Số bạn mỗi nhóm là ước của 45.'),
  [T(r'\(F(45)=\{1; 3; 5; 9; 15; 45\}\); between 3 and 10: 3, 5, 9.', r'\(\text{Ư}(45)=\{1; 3; 5; 9; 15; 45\}\); từ 3 đến 10: 3; 5; 9.'),
   T(r'3 students → 15 groups; 5 students → 9 groups; 9 students → 5 groups.', r'3 bạn → 15 nhóm; 5 bạn → 9 nhóm; 9 bạn → 5 nhóm.')],
  T(r'Groups of 3, 5 or 9 students.', r'Nhóm 3 bạn, 5 bạn hoặc 9 bạn.'))

_SETS = sp_g6.BANK(sp_g6.L8_GROUPS, start=1, seeds=(6081, 6082, 6083))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting 1 and the number itself:</b> both are factors of the number.', r'<b>Quên ước 1 và chính số đó:</b> cả hai đều là ước của số đó.'),
 (r'<b>Forgetting 0 among the multiples:</b> \(0\in M(8)\).', r'<b>Quên số 0 trong các bội:</b> \(0\in\text{B}(8)\).'),
 (r'<b>Two terms not divisible:</b> \(5\ \not\vdots\ 3\), \(7\ \not\vdots\ 3\), but \(5+7=12\ \vdots\ 3\). The property needs exactly one term not divisible.', r'<b>Hai số hạng không chia hết:</b> \(5\ \not\vdots\ 3\), \(7\ \not\vdots\ 3\) nhưng \(5+7=12\ \vdots\ 3\). Tính chất chỉ áp dụng khi có đúng một số hạng không chia hết.')]
summary = [
 (r'\(a\ \vdots\ b\) (\(b\ne 0\)) when \(a=k\cdot b\): \(b\) is a factor of \(a\), \(a\) is a multiple of \(b\).', r'\(a\ \vdots\ b\) (\(b\ne 0\)) khi \(a=k\cdot b\): \(b\) là ước của \(a\), \(a\) là bội của \(b\).'),
 (r'Factors: divide by \(1, 2, \ldots, a\). Multiples: multiply by \(0, 1, 2, \ldots\)', r'Tìm ước: chia cho \(1; 2; \ldots; a\). Tìm bội: nhân với \(0; 1; 2; \ldots\)'),
 (r'All terms divisible by \(m\) ⇒ sum divisible; exactly one term not divisible ⇒ sum not divisible.', r'Mọi số hạng chia hết cho \(m\) ⇒ tổng chia hết; đúng một số hạng không chia hết ⇒ tổng không chia hết.'),
 (r'Key English: divisible by, factor, multiple.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[chia hết cho]], [[ước]], [[bội]].')]
checks = [
 (r'I can use the symbol \(\vdots\).', r'Em sử dụng được kí hiệu \(\vdots\).'),
 (r'I can find factors and multiples.', r'Em tìm được ước và bội của một số.'),
 (r'I can decide whether a sum is divisible without calculating.', r'Em xét được một tổng có chia hết hay không mà không cần tính.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Divisibility and Its Properties', title_vi='Quan hệ chia hết và tính chất', topic=TOPIC,
       folder='divisibility', file='divisibility', catalog_title_vi='Quan hệ chia hết và tính chất',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Divisibility; factors and multiples; divisibility of a sum and a difference.', level='Basic', minutes=45,
       description_vi='Bài 8 – Quan hệ chia hết, ước và bội; tính chất chia hết của một tổng, một hiệu.',
       tags_vi=['ước', 'bội', 'chia hết'], prerequisites=['g6-natural-07'], tags=['divisible', 'factor', 'multiple'], order=80)
