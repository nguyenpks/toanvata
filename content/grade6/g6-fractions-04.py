# -*- coding: utf-8 -*-
"""Nội dung bài g6-fractions-04 = Toán 6 KNTT, Bài 26: Phép nhân và phép chia phân số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 6 – Lesson 26."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6e

LID = 'g6-fractions-04'
CH = 'Phân số'
TOPIC = ('Fractions', CH)
ensure_vocab([
 ('g6-cancel', 'cancel (common factors)', 'rút gọn chéo (trước khi nhân)', CH, 'Cancel 3 and 9 by 3 before multiplying.', ''),
])
load_vocab()
from fractions import Fraction as Fr
assert Fr(4, 5) * Fr(15, 16) == Fr(3, 4) and Fr(3, 4) / Fr(-9, 10) == Fr(-5, 6) and Fr(-5, 28) * Fr(7, 10) == Fr(-1, 8) and Fr(2, 9) * Fr(4, -7) + Fr(2, 9) * Fr(-3, 7) == Fr(-2, 9)
assert Fr(21, 10) / Fr(7, 2) == Fr(3, 5) and Fr(3, 5) * Fr(3, 4) == Fr(9, 20)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Adding fractions (Lesson 25)', 'Cộng, trừ phân số (Bài 25)'))
goals = [
 (r'multiply fractions (cancelling common factors first);', r'nhân hai phân số (rút gọn trước khi nhân);'),
 (r'find the reciprocal of a non-zero fraction and divide fractions;', r'tìm [[số nghịch đảo]] của phân số khác 0; chia hai phân số;'),
 (r'use the properties of multiplication and solve real problems.', r'vận dụng tính chất của phép nhân; giải bài toán thực tế.')]
vocab = [
 (r'<b>product</b>, <b>quotient</b>, <b>reciprocal</b>.', r'[[Tích|tích (của phép nhân)]], [[thương]], [[số nghịch đảo]].'),
 (r'<b>cancel</b> common factors, <b>common factor</b>.', r'[[Rút gọn chéo|rút gọn chéo (trước khi nhân)]], ước chung.'),
 (r'<b>distributive property</b>.', r'[[Tính chất phân phối]].')]
phrases = [
 (r'<b>To multiply fractions, multiply the numerators together and multiply the denominators together.</b>', r'Muốn nhân hai phân số, ta nhân các tử với nhau và nhân các mẫu với nhau.'),
 (r'<b>To divide by a fraction, multiply by its reciprocal.</b>', r'Muốn chia cho một phân số, ta nhân với số nghịch đảo của nó.'),
 (r'<b>Before multiplying, look for common factors to cancel.</b>', r'Trước khi nhân, tìm các ước chung để rút gọn.')]
review = T(r'<b>Lesson 16.</b> Sign rules for products of integers. <b>Lesson 23.</b> Simplifying fractions.', r'<b>Bài 16.</b> Quy tắc dấu của tích các số nguyên. <b>Bài 23.</b> Rút gọn phân số.')

theory = '<h3>26.1 %s</h3>' % TI('Multiplying fractions', 'Phép nhân phân số')
theory += BOX('blue', ('Rule and properties', 'Quy tắc và tính chất'),
  T(r'\(\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}\). Cancel common factors before multiplying: \(\dfrac{4}{5}\cdot\dfrac{15}{16}=\dfrac{1}{1}\cdot\dfrac{3}{4}=\dfrac{3}{4}\).', r'\(\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}\). Nên rút gọn trước khi nhân: \(\dfrac{4}{5}\cdot\dfrac{15}{16}=\dfrac{1}{1}\cdot\dfrac{3}{4}=\dfrac{3}{4}\).'),
  T(r'Multiplication of fractions is commutative and associative; \(\dfrac{a}{b}\cdot 1=\dfrac{a}{b}\); distributive: \(\dfrac{a}{b}\cdot\left(\dfrac{c}{d}+\dfrac{e}{f}\right)=\dfrac{a}{b}\cdot\dfrac{c}{d}+\dfrac{a}{b}\cdot\dfrac{e}{f}\).', r'Phép nhân phân số có tính chất giao hoán, kết hợp; \(\dfrac{a}{b}\cdot 1=\dfrac{a}{b}\); tính chất phân phối: \(\dfrac{a}{b}\cdot\left(\dfrac{c}{d}+\dfrac{e}{f}\right)=\dfrac{a}{b}\cdot\dfrac{c}{d}+\dfrac{a}{b}\cdot\dfrac{e}{f}\).'))
theory += '<h3>26.2 %s</h3>' % TI('Reciprocals and division', 'Số nghịch đảo. Phép chia phân số')
theory += BOX('mint', ('Divide = multiply by the reciprocal', 'Chia là nhân với số nghịch đảo'),
  T(r'Two numbers are <b>reciprocals</b> if their product is 1. The reciprocal of \(\dfrac{a}{b}\) (\(a, b\ne 0\)) is \(\dfrac{b}{a}\); 0 has no reciprocal.', r'Hai số gọi là <b>nghịch đảo</b> của nhau nếu tích của chúng bằng 1. Số nghịch đảo của \(\dfrac{a}{b}\) (\(a, b\ne 0\)) là \(\dfrac{b}{a}\); số 0 không có số nghịch đảo.'),
  T(r'\(\dfrac{a}{b}\div\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\) (\(c\ne 0\)): \(\dfrac{3}{4}\div\dfrac{-9}{10}=\dfrac{3}{4}\cdot\dfrac{10}{-9}=-\dfrac{5}{6}\).', r'\(\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\) (\(c\ne 0\)): \(\dfrac{3}{4}:\dfrac{-9}{10}=\dfrac{3}{4}\cdot\dfrac{10}{-9}=-\dfrac{5}{6}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Multiply', 'Nhân phân số'),
  T(r'Calculate: a) \(\dfrac{4}{5}\cdot\dfrac{15}{16}\); b) \(\dfrac{-5}{28}\cdot\dfrac{7}{10}\).', r'Tính: a) \(\dfrac{4}{5}\cdot\dfrac{15}{16}\); b) \(\dfrac{-5}{28}\cdot\dfrac{7}{10}\).'),
  ('Cancel first.', 'Rút gọn trước.'),
  [T(r'a) Cancel 4 with 16 (by 4) and 15 with 5 (by 5): \(\dfrac{1}{1}\cdot\dfrac{3}{4}=\dfrac{3}{4}\).', r'a) Rút gọn 4 với 16 (cho 4), 15 với 5 (cho 5): \(\dfrac{1}{1}\cdot\dfrac{3}{4}=\dfrac{3}{4}\).'),
   T(r'b) Cancel 5 with 10 and 7 with 28: \(\dfrac{-1}{4}\cdot\dfrac{1}{2}=\dfrac{-1}{8}\).', r'b) Rút gọn 5 với 10, 7 với 28: \(\dfrac{-1}{4}\cdot\dfrac{1}{2}=\dfrac{-1}{8}\).')],
  T(r'\(\dfrac{3}{4}\); \(-\dfrac{1}{8}\).', r'\(\dfrac{3}{4}\); \(-\dfrac{1}{8}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Divide', 'Chia phân số'),
  T(r'a) Find the reciprocals of \(\dfrac{3}{5}\), \(-7\), \(1\dfrac{1}{2}\). b) Calculate \(\dfrac{3}{4}\div\dfrac{-9}{10}\).', r'a) Tìm số nghịch đảo của \(\dfrac{3}{5}\), \(-7\), \(1\dfrac{1}{2}\). b) Tính \(\dfrac{3}{4}:\dfrac{-9}{10}\).'),
  ('Turn the fraction upside down.', 'Đổi chỗ tử và mẫu.'),
  [T(r'a) \(\dfrac{5}{3}\); \(-\dfrac{1}{7}\); \(1\dfrac{1}{2}=\dfrac{3}{2}\), reciprocal \(\dfrac{2}{3}\).', r'a) \(\dfrac{5}{3}\); \(-\dfrac{1}{7}\); \(1\dfrac{1}{2}=\dfrac{3}{2}\) nên số nghịch đảo là \(\dfrac{2}{3}\).'),
   T(r'b) \(\dfrac{3}{4}\cdot\dfrac{10}{-9}=\dfrac{1}{2}\cdot\dfrac{5}{-3}=-\dfrac{5}{6}\).', r'b) \(\dfrac{3}{4}\cdot\dfrac{10}{-9}=\dfrac{1}{2}\cdot\dfrac{5}{-3}=-\dfrac{5}{6}\).')],
  T(r'\(-\dfrac{5}{6}\).', r'\(-\dfrac{5}{6}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Distributive property', 'Tính chất phân phối'),
  T(r'Calculate quickly: \(\dfrac{2}{9}\cdot\dfrac{4}{-7}+\dfrac{2}{9}\cdot\dfrac{-3}{7}\).', r'Tính nhanh: \(\dfrac{2}{9}\cdot\dfrac{4}{-7}+\dfrac{2}{9}\cdot\dfrac{-3}{7}\).'),
  ('Take out the common factor \\(\\dfrac{2}{9}\\).', 'Đặt thừa số chung \\(\\dfrac{2}{9}\\) ra ngoài.'),
  [T(r'\(=\dfrac{2}{9}\cdot\left(\dfrac{-4}{7}+\dfrac{-3}{7}\right)=\dfrac{2}{9}\cdot(-1)\).', r'\(=\dfrac{2}{9}\cdot\left(\dfrac{-4}{7}+\dfrac{-3}{7}\right)=\dfrac{2}{9}\cdot(-1)\).'),
   T(r'\(=-\dfrac{2}{9}\).', r'\(=-\dfrac{2}{9}\).')],
  T(r'\(-\dfrac{2}{9}\).', r'\(-\dfrac{2}{9}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Garden width', 'Chiều rộng mảnh vườn'),
  T(r'A rectangular garden has area \(\dfrac{21}{10}\) m² and length \(\dfrac{7}{2}\) m. Find its width.', r'Một mảnh vườn hình chữ nhật có diện tích \(\dfrac{21}{10}\) m², chiều dài \(\dfrac{7}{2}\) m. Tính chiều rộng.'),
  ('width = area ÷ length.', 'chiều rộng = diện tích : chiều dài.'),
  [T(r'\(\dfrac{21}{10}\div\dfrac{7}{2}=\dfrac{21}{10}\cdot\dfrac{2}{7}=\dfrac{3}{5}\) m.', r'\(\dfrac{21}{10}:\dfrac{7}{2}=\dfrac{21}{10}\cdot\dfrac{2}{7}=\dfrac{3}{5}\) m.')],
  T(r'\(\dfrac{3}{5}\) m.', r'\(\dfrac{3}{5}\) m.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('At the cinema', 'Ở rạp chiếu phim'),
  T(r'In a cinema, \(\dfrac{3}{5}\) of the audience are children; \(\dfrac{3}{4}\) of the children are girls. a) What fraction of the audience are girls? b) Boys? c) Xuan says: “Multiplying a fraction by itself always gives a bigger number.” True or false?', r'Trong rạp chiếu phim, \(\dfrac{3}{5}\) số khán giả là trẻ em; \(\dfrac{3}{4}\) số trẻ em là bé gái. a) Số bé gái chiếm bao nhiêu phần số khán giả? b) Số bé trai? c) Xuân nói: “Nhân một phân số với chính nó luôn được số lớn hơn.” Đúng hay sai?'),
  ('“\\(\\dfrac{3}{4}\\) of” means multiply by \\(\\dfrac{3}{4}\\).', '“\\(\\dfrac{3}{4}\\) của” nghĩa là nhân với \\(\\dfrac{3}{4}\\).'),
  [T(r'a) \(\dfrac{3}{5}\cdot\dfrac{3}{4}=\dfrac{9}{20}\). b) \(\dfrac{3}{5}\cdot\dfrac{1}{4}=\dfrac{3}{20}\).', r'a) \(\dfrac{3}{5}\cdot\dfrac{3}{4}=\dfrac{9}{20}\). b) \(\dfrac{3}{5}\cdot\dfrac{1}{4}=\dfrac{3}{20}\).'),
   T(r'c) False: \(\dfrac{1}{2}\cdot\dfrac{1}{2}=\dfrac{1}{4}\lt\dfrac{1}{2}\).', r'c) Sai: \(\dfrac{1}{2}\cdot\dfrac{1}{2}=\dfrac{1}{4}\lt\dfrac{1}{2}\).')],
  T(r'\(\dfrac{9}{20}\); \(\dfrac{3}{20}\); false.', r'\(\dfrac{9}{20}\); \(\dfrac{3}{20}\); sai.'))

_SETS = sp_g6e.BANK(sp_g6e.L26_GROUPS, start=1, seeds=(6261, 6262, 6263))
practice = LEVEL_PRACTICE(sp_g6e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Common denominator for multiplication?</b> Not needed: multiply numerators and denominators directly.', r'<b>Quy đồng mẫu khi nhân?</b> Không cần: nhân tử với tử, mẫu với mẫu.'),
 (r'<b>Reciprocal of the first fraction:</b> in \(\dfrac{a}{b}\div\dfrac{c}{d}\), turn over only the second fraction.', r'<b>Nghịch đảo nhầm phân số thứ nhất:</b> trong \(\dfrac{a}{b}:\dfrac{c}{d}\), chỉ nghịch đảo phân số thứ hai.'),
 (r'<b>Sign errors:</b> use the sign rules of integers: \(\dfrac{-2}{3}\cdot\dfrac{-3}{4}=\dfrac{1}{2}\gt 0\).', r'<b>Sai dấu:</b> dùng quy tắc dấu của số nguyên: \(\dfrac{-2}{3}\cdot\dfrac{-3}{4}=\dfrac{1}{2}\gt 0\).')]
summary = [
 (r'\(\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{ac}{bd}\); cancel common factors first.', r'\(\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{ac}{bd}\); rút gọn trước khi nhân.'),
 (r'Reciprocal of \(\dfrac{a}{b}\): \(\dfrac{b}{a}\); \(\dfrac{a}{b}\div\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\).', r'Số nghịch đảo của \(\dfrac{a}{b}\) là \(\dfrac{b}{a}\); \(\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\).'),
 (r'Commutative, associative and distributive properties hold for fractions.', r'Các tính chất giao hoán, kết hợp, phân phối đúng với phân số.'),
 (r'Key English: product, quotient, reciprocal, cancel, distributive property.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tích|tích (của phép nhân)]], [[thương]], [[số nghịch đảo]], [[tính chất phân phối]].')]
checks = [
 (r'I can multiply fractions.', r'Em nhân được hai phân số.'),
 (r'I can find reciprocals and divide fractions.', r'Em tìm được số nghịch đảo và chia được phân số.'),
 (r'I can solve real problems with multiplication and division of fractions.', r'Em giải được bài toán thực tế với phép nhân, chia phân số.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Multiplication and Division of Fractions', title_vi='Phép nhân và phép chia phân số', topic=TOPIC,
       folder='fractions', file='multiply-divide-fractions', catalog_title_vi='Phép nhân và phép chia phân số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Multiplying fractions; reciprocals; dividing fractions; properties of multiplication; real problems.', level='Basic', minutes=90,
       description_vi='Bài 26 – Nhân phân số; số nghịch đảo; chia phân số; tính chất của phép nhân; bài toán thực tế.',
       tags_vi=['nhân phân số', 'chia phân số'], prerequisites=['g6-fractions-03'], tags=['multiply fractions', 'divide fractions'], order=260)
