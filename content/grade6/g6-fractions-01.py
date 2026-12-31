# -*- coding: utf-8 -*-
"""Nội dung bài g6-fractions-01 = Toán 6 KNTT, Bài 23: Mở rộng phân số. Phân số bằng nhau – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 6 – Lesson 23."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import fig_g6 as F
import sp_g6e

LID = 'g6-fractions-01'
CH = 'Phân số'
TOPIC = ('Fractions', CH)
ensure_vocab([
 ('g6-equiv-frac', 'equivalent fractions', 'phân số bằng nhau', CH, '1/2 and 2/4 are equivalent fractions.', ''),
 ('g6-cross-prod', 'cross products', 'tích chéo', CH, 'Two fractions are equivalent if their cross products are equal.', ''),
 ('g6-neg-frac', 'negative fraction', 'phân số âm', CH, '−3/4 is a negative fraction.', ''),
])
load_vocab()

F_BARS = F.frac_bars([(2, 1, '\\dfrac{1}{2}'), (4, 2, '\\dfrac{2}{4}'), (8, 4, '\\dfrac{4}{8}')], cap=('Equivalent fractions: \\(\\dfrac{1}{2}=\\dfrac{2}{4}=\\dfrac{4}{8}\\).', 'Các phân số bằng nhau: \\(\\dfrac{1}{2}=\\dfrac{2}{4}=\\dfrac{4}{8}\\).'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Integers (Chapter 3); GCF (Lesson 11)', 'Số nguyên (Chương 3); ƯCLN (Bài 11)'))
goals = [
 (r'recognize fractions \(\dfrac{a}{b}\) with integers \(a, b\) (\(b\ne 0\)); name the numerator and the denominator;', r'nhận biết [[phân số]] \(\dfrac{a}{b}\) với \(a, b\) là số nguyên (\(b\ne 0\)); chỉ ra [[tử số]], [[mẫu số]];'),
 (r'decide whether two fractions are equivalent (cross products);', r'nhận biết hai [[phân số bằng nhau]] (dùng [[tích chéo]]);'),
 (r'use the basic property of fractions to simplify and to write equivalent fractions.', r'dùng tính chất cơ bản của phân số để [[rút gọn]] và viết các phân số bằng nhau.')]
vocab = [
 (r'<b>fraction</b>, <b>numerator</b>, <b>denominator</b>, <b>negative fraction</b>.', r'[[Phân số]], [[tử số]], [[mẫu số]], [[phân số âm]].'),
 (r'<b>equivalent fractions</b>, <b>cross products</b>.', r'[[Phân số bằng nhau]], [[tích chéo]].'),
 (r'<b>simplify</b>, <b>simplest form</b>; \(\dfrac{a}{b}\) is read “\(a\) over \(b\)”.', r'[[Rút gọn]], [[phân số tối giản]]; \(\dfrac{a}{b}\) đọc là “\(a\) phần \(b\)”.')]
phrases = [
 (r'<b>Multiply the numerator and the denominator by the same non-zero integer.</b>', r'Nhân cả tử và mẫu với cùng một số nguyên khác 0.'),
 (r'<b>Divide the numerator and the denominator by a common divisor.</b>', r'Chia cả tử và mẫu cho một ước chung.'),
 (r'<b>Are these two fractions equivalent?</b>', r'Hai phân số này có bằng nhau không?')]
review = T(r'<b>Lesson 11.</b> GCF and simplest form of fractions with natural numbers.', r'<b>Bài 11.</b> ƯCLN và phân số tối giản với tử, mẫu là số tự nhiên.')

theory = '<h3>23.1 %s</h3>' % TI('Fractions with integers', 'Mở rộng khái niệm phân số')
theory += BOX('blue', ('Fractions', 'Phân số'),
  T(r'A <b>fraction</b> is \(\dfrac{a}{b}\) where \(a, b\) are integers and \(b\ne 0\); \(a\) is the <b>numerator</b>, \(b\) the <b>denominator</b>. \(\dfrac{a}{b}\) is the result of \(a\div b\): \((-3)\div 4=\dfrac{-3}{4}\).', r'<b>Phân số</b> có dạng \(\dfrac{a}{b}\), trong đó \(a, b\) là số nguyên, \(b\ne 0\); \(a\) là <b>tử số</b>, \(b\) là <b>mẫu số</b>. \(\dfrac{a}{b}\) là kết quả của phép chia \(a:b\): \((-3):4=\dfrac{-3}{4}\).'),
  T(r'Every integer \(n\) is a fraction \(\dfrac{n}{1}\). \(\dfrac{-3}{4}=\dfrac{3}{-4}=-\dfrac{3}{4}\) is a <b>negative fraction</b>.', r'Mọi số nguyên \(n\) đều viết được dưới dạng phân số \(\dfrac{n}{1}\). \(\dfrac{-3}{4}=\dfrac{3}{-4}=-\dfrac{3}{4}\) là một <b>phân số âm</b>.'))
theory += '<h3>23.2 %s</h3>' % TI('Equivalent fractions', 'Phân số bằng nhau')
theory += BOX('mint', ('Cross products and basic property', 'Tích chéo và tính chất cơ bản'), F_BARS,
  T(r'\(\dfrac{a}{b}=\dfrac{c}{d}\) if \(a\cdot d=b\cdot c\) (equal <b>cross products</b>).', r'\(\dfrac{a}{b}=\dfrac{c}{d}\) nếu \(a\cdot d=b\cdot c\) (hai <b>tích chéo</b> bằng nhau).'),
  T(r'<b>Basic property:</b> \(\dfrac{a}{b}=\dfrac{a\cdot m}{b\cdot m}\) (\(m\ne 0\)); \(\dfrac{a}{b}=\dfrac{a\div n}{b\div n}\) (\(n\) a common divisor). Every fraction can be written with a positive denominator.', r'<b>Tính chất cơ bản:</b> \(\dfrac{a}{b}=\dfrac{a\cdot m}{b\cdot m}\) (\(m\ne 0\)); \(\dfrac{a}{b}=\dfrac{a:n}{b:n}\) (\(n\) là ước chung). Mọi phân số đều viết được dưới dạng phân số có mẫu dương.'),
  T(r'To <b>simplify</b> fully, divide by the GCF of the numerator and the denominator (ignoring signs); the result is in <b>simplest form</b>.', r'Muốn <b>rút gọn</b> về phân số tối giản, chia cả tử và mẫu cho ƯCLN của chúng (không kể dấu).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Numerator and denominator', 'Tử số và mẫu số'),
  T(r'a) Write the quotients \((-3)\div 5\) and \(7\div(-9)\) as fractions. b) Name the numerator and the denominator of \(\dfrac{-12}{25}\). c) Write \(-6\) as a fraction.', r'a) Viết các thương \((-3):5\) và \(7:(-9)\) dưới dạng phân số. b) Chỉ ra tử số và mẫu số của \(\dfrac{-12}{25}\). c) Viết \(-6\) dưới dạng phân số.'),
  ('\\(a\\div b=\\dfrac{a}{b}\\).', '\\(a:b=\\dfrac{a}{b}\\).'),
  [T(r'a) \(\dfrac{-3}{5}\); \(\dfrac{7}{-9}=\dfrac{-7}{9}\). b) Numerator \(-12\), denominator 25.', r'a) \(\dfrac{-3}{5}\); \(\dfrac{7}{-9}=\dfrac{-7}{9}\). b) Tử số \(-12\), mẫu số 25.'),
   T(r'c) \(-6=\dfrac{-6}{1}\).', r'c) \(-6=\dfrac{-6}{1}\).')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Cross products', 'Tích chéo'),
  T(r'Are \(\dfrac{-4}{6}\) and \(\dfrac{10}{-15}\) equivalent?', r'Hai phân số \(\dfrac{-4}{6}\) và \(\dfrac{10}{-15}\) có bằng nhau không?'),
  ('Compare \\(a\\cdot d\\) and \\(b\\cdot c\\).', 'So sánh \\(a\\cdot d\\) và \\(b\\cdot c\\).'),
  [T(r'\((-4)\cdot(-15)=60\); \(6\cdot 10=60\).', r'\((-4)\cdot(-15)=60\); \(6\cdot 10=60\).'),
   T(r'The cross products are equal, so the fractions are equivalent.', r'Hai tích chéo bằng nhau nên hai phân số bằng nhau.')],
  T(r'Yes.', r'Có.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Simplest form', 'Rút gọn'),
  T(r'Write each fraction in its simplest form; which are equivalent? \(-\dfrac{18}{24}\); \(\dfrac{15}{20}\); \(\dfrac{-27}{36}\).', r'Rút gọn các phân số sau; những phân số nào bằng nhau? \(-\dfrac{18}{24}\); \(\dfrac{15}{20}\); \(\dfrac{-27}{36}\).'),
  ('Divide by the GCF.', 'Chia cho ƯCLN.'),
  [T(r'\(-\dfrac{18}{24}=-\dfrac{18\div 6}{24\div 6}=-\dfrac{3}{4}\); \(\dfrac{15}{20}=\dfrac{3}{4}\); \(\dfrac{-27}{36}=\dfrac{-3}{4}\).', r'\(-\dfrac{18}{24}=-\dfrac{18:6}{24:6}=-\dfrac{3}{4}\); \(\dfrac{15}{20}=\dfrac{3}{4}\); \(\dfrac{-27}{36}=\dfrac{-3}{4}\).'),
   T(r'\(-\dfrac{18}{24}\) and \(\dfrac{-27}{36}\) are equivalent (both equal \(-\dfrac{3}{4}\)).', r'\(-\dfrac{18}{24}\) và \(\dfrac{-27}{36}\) bằng nhau (cùng bằng \(-\dfrac{3}{4}\)).')],
  T(r'\(-\dfrac{3}{4}\), \(\dfrac{3}{4}\), \(-\dfrac{3}{4}\).', r'\(-\dfrac{3}{4}\), \(\dfrac{3}{4}\), \(-\dfrac{3}{4}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Find x', 'Tìm x'),
  T(r'Find the integer \(x\): a) \(\dfrac{x}{8}=\dfrac{1}{2}\); b) \(\dfrac{-12}{18}=\dfrac{18}{x}\).', r'Tìm số nguyên \(x\), biết: a) \(\dfrac{x}{8}=\dfrac{1}{2}\); b) \(\dfrac{-12}{18}=\dfrac{18}{x}\).'),
  ('Use cross products.', 'Dùng tích chéo.'),
  [T(r'a) \(2x=8\), so \(x=4\).', r'a) \(2x=8\) nên \(x=4\).'),
   T(r'b) \((-12)\cdot x=18\cdot 18=324\), so \(x=324\div(-12)=-27\).', r'b) \((-12)\cdot x=18\cdot 18=324\) nên \(x=324:(-12)=-27\).')],
  T(r'\(x=4\); \(x=-27\).', r'\(x=4\); \(x=-27\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('The librarian', 'Cô thủ thư'),
  T(r'A school library has 120 math books and 80 science books. The librarian says that the science books are \(\dfrac{2}{5}\) of these books. a) Is she right? b) Mai thinks of a fraction equivalent to \(\dfrac{3}{8}\) whose numerator is greater than 20 and denominator is less than 60. Which fraction is it?', r'Thư viện trường có 120 quyển sách toán và 80 quyển sách khoa học. Cô thủ thư nói số sách khoa học bằng \(\dfrac{2}{5}\) số sách đó. a) Cô nói đúng không? b) Bạn Mai nghĩ một phân số bằng \(\dfrac{3}{8}\), có tử lớn hơn 20 và mẫu nhỏ hơn 60. Đó là phân số nào?'),
  ('Write the fraction “part over whole”, then simplify.', 'Viết phân số “phần trên toàn bộ” rồi rút gọn.'),
  [T(r'a) \(\dfrac{80}{120+80}=\dfrac{80}{200}=\dfrac{2}{5}\): she is right.', r'a) \(\dfrac{80}{120+80}=\dfrac{80}{200}=\dfrac{2}{5}\): cô nói đúng.'),
   T(r'b) \(\dfrac{3k}{8k}\) with \(3k\gt 20\) and \(8k\lt 60\): \(k=7\), the fraction \(\dfrac{21}{56}\).', r'b) \(\dfrac{3k}{8k}\) với \(3k\gt 20\) và \(8k\lt 60\): \(k=7\), phân số \(\dfrac{21}{56}\).')],
  T(r'Right; \(\dfrac{21}{56}\).', r'Đúng; \(\dfrac{21}{56}\).'))

_SETS = sp_g6e.BANK(sp_g6e.L23_GROUPS, start=1, seeds=(6231, 6232, 6233))
practice = LEVEL_PRACTICE(sp_g6e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Denominator 0:</b> \(\dfrac{5}{0}\) is not a fraction.', r'<b>Mẫu bằng 0:</b> \(\dfrac{5}{0}\) không phải là phân số.'),
 (r'<b>Adding the same number:</b> \(\dfrac{1}{2}\ne\dfrac{1+1}{2+1}\); we multiply or divide, not add.', r'<b>Cộng cùng một số vào tử và mẫu:</b> \(\dfrac{1}{2}\ne\dfrac{1+1}{2+1}\); chỉ được nhân hoặc chia.'),
 (r'<b>Stopping too early:</b> \(\dfrac{18}{24}=\dfrac{9}{12}\) is not yet in simplest form; divide by the GCF 6: \(\dfrac{3}{4}\).', r'<b>Rút gọn chưa hết:</b> \(\dfrac{18}{24}=\dfrac{9}{12}\) chưa tối giản; chia cho ƯCLN là 6: \(\dfrac{3}{4}\).')]
summary = [
 (r'\(\dfrac{a}{b}\) with \(a, b\in\mathbb{Z}\), \(b\ne 0\); \(a\div b=\dfrac{a}{b}\).', r'\(\dfrac{a}{b}\) với \(a, b\in\mathbb{Z}\), \(b\ne 0\); \(a:b=\dfrac{a}{b}\).'),
 (r'\(\dfrac{a}{b}=\dfrac{c}{d}\) if \(ad=bc\).', r'\(\dfrac{a}{b}=\dfrac{c}{d}\) nếu \(ad=bc\).'),
 (r'Multiply or divide the numerator and the denominator by the same non-zero number; simplest form: divide by the GCF.', r'Nhân hoặc chia cả tử và mẫu với cùng một số khác 0; rút gọn về tối giản: chia cho ƯCLN.'),
 (r'Key English: fraction, numerator, denominator, equivalent fractions, cross products, simplify, simplest form.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[phân số]], [[tử số]], [[mẫu số]], [[phân số bằng nhau]], [[tích chéo]], [[rút gọn]], [[phân số tối giản]].')]
checks = [
 (r'I can write a quotient of integers as a fraction.', r'Em viết được thương của hai số nguyên dưới dạng phân số.'),
 (r'I can decide whether two fractions are equivalent.', r'Em nhận biết được hai phân số bằng nhau.'),
 (r'I can simplify a fraction.', r'Em rút gọn được phân số.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Fractions. Equivalent Fractions', title_vi='Mở rộng phân số. Phân số bằng nhau', topic=TOPIC,
       folder='fractions', file='equivalent-fractions', catalog_title_vi='Mở rộng phân số. Phân số bằng nhau',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Fractions with integer numerators and denominators; equivalent fractions; cross products; simplifying.', level='Basic', minutes=90,
       description_vi='Bài 23 – Phân số với tử, mẫu là số nguyên; phân số bằng nhau; tích chéo; tính chất cơ bản, rút gọn.',
       tags_vi=['phân số', 'phân số bằng nhau'], prerequisites=['g6-symmetry-02'], tags=['fraction', 'equivalent fractions'], order=230)
