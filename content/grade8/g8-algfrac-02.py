# -*- coding: utf-8 -*-
"""Nội dung bài g8-algfrac-02 = Toán 8 KNTT, Bài 22: Tính chất cơ bản của phân thức đại số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 6 – Lesson 22 (tr. 88–90)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8e

LID = 'g8-algfrac-02'
CH = 'Phân thức đại số'
TOPIC = ('Algebraic Fractions', CH)
ensure_vocab([
 ('g8-fund-prop', 'fundamental property (of fractions)', 'tính chất cơ bản (của phân thức)', CH, 'By the fundamental property, A/B = (A·M)/(B·M).', ''),
 ('g8-simplify-frac', 'simplify an algebraic fraction', 'rút gọn phân thức', CH, 'Simplify (x² − 9)/(x² + 3x).', ''),
 ('g8-common-factor-f', 'common factor', 'nhân tử chung (lớp 8)', CH, 'Divide the numerator and the denominator by their common factor.', ''),
 ('g8-additional-factor', 'additional factor', 'nhân tử phụ', CH, 'The additional factor of 1/(x + 3) is x − 3.', ''),
 ('g8-bring-common', 'bring to a common denominator', 'quy đồng mẫu thức', CH, 'Bring the fractions to a common denominator.', ''),
 ('g8-sign-rule', 'sign rule', 'quy tắc đổi dấu', CH, 'A/B = (−A)/(−B).', ''),
])
load_vocab()

from fractions import Fraction as F

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 21; factorization (Lesson 9)', 'Bài 21; phân tích đa thức thành nhân tử (Bài 9)'))
goals = [
 (r'state the fundamental property of fractions and the sign rule;', r'phát biểu được [[tính chất cơ bản|tính chất cơ bản (của phân thức)]] và [[quy tắc đổi dấu]];'),
 (r'simplify algebraic fractions by factorizing;', r'[[rút gọn phân thức]] bằng cách phân tích tử và mẫu thành nhân tử;'),
 (r'bring two or three fractions to a common denominator.', r'[[quy đồng mẫu thức]] hai, ba phân thức.')]
vocab = [
 (r'<b>fundamental property</b> – \(\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}\) (\(M\ne 0\)); \(\dfrac{A}{B}=\dfrac{A:N}{B:N}\) (\(N\) a common factor).', r'[[Tính chất cơ bản|tính chất cơ bản (của phân thức)]] – \(\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}\) (\(M\ne 0\)); \(\dfrac{A}{B}=\dfrac{A:N}{B:N}\) (\(N\) là nhân tử chung).'),
 (r'<b>sign rule</b> – \(\dfrac{A}{B}=\dfrac{-A}{-B}\).', r'[[Quy tắc đổi dấu]] – \(\dfrac{A}{B}=\dfrac{-A}{-B}\).'),
 (r'<b>simplify</b> – divide the numerator and the denominator by a common factor.', r'[[Rút gọn phân thức]] – chia cả tử và mẫu cho một nhân tử chung.'),
 (r'<b>common factor</b> – a factor of both the numerator and the denominator.', r'[[Nhân tử chung|nhân tử chung (lớp 8)]] – nhân tử có mặt ở cả tử và mẫu.'),
 (r'<b>common denominator</b>; <b>additional factor</b> – what each denominator is multiplied by.', r'[[Mẫu thức chung]]; [[nhân tử phụ]] – đa thức nhân thêm vào mỗi mẫu.')]
phrases = [
 (r'<b>Factorize the numerator and the denominator.</b>', r'Phân tích tử và mẫu thành nhân tử.'),
 (r'<b>Cancel the common factor \(x+3\).</b>', r'Chia cả tử và mẫu cho nhân tử chung \(x+3\).'),
 (r'<b>Change the signs of both the numerator and the denominator.</b>', r'Đổi dấu cả tử và mẫu.'),
 (r'<b>Find the common denominator and the additional factors.</b>', r'Tìm mẫu thức chung và nhân tử phụ.'),
 (r'<b>You may only cancel factors, not terms.</b>', r'Chỉ được chia cho nhân tử, không được gạch từng hạng tử.')]
review = (T(r'<b>Factorization (Lesson 9).</b> \(x^2-9=(x-3)(x+3)\); \(x^2+6x+9=(x+3)^2\); \(3x+6=3(x+2)\).', r'<b>Phân tích thành nhân tử (Bài 9).</b> \(x^2-9=(x-3)(x+3)\); \(x^2+6x+9=(x+3)^2\); \(3x+6=3(x+2)\).'))

theory = '<h3>22.1 %s</h3>' % TI('Fundamental property', 'Tính chất cơ bản')
theory += BOX('mint', ('Property', 'Tính chất'),
  T(r'Multiplying (or dividing) both the numerator and the denominator by the same nonzero polynomial (or common factor) gives an equal fraction: \(\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}\), \(\dfrac{A}{B}=\dfrac{A:N}{B:N}\).', r'Nhân (hoặc chia) cả tử và mẫu với cùng một đa thức khác đa thức 0 (hoặc nhân tử chung) thì được phân thức bằng nó: \(\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}\), \(\dfrac{A}{B}=\dfrac{A:N}{B:N}\).'),
  T(r'<b>Sign rule:</b> \(\dfrac{A}{B}=\dfrac{-A}{-B}\); for example \(\dfrac{3-x}{x+1}=-\dfrac{x-3}{x+1}\).', r'<b>Quy tắc đổi dấu:</b> \(\dfrac{A}{B}=\dfrac{-A}{-B}\); ví dụ \(\dfrac{3-x}{x+1}=-\dfrac{x-3}{x+1}\).'))
theory += '<h3>22.2 %s</h3>' % TI('Simplifying', 'Rút gọn phân thức')
theory += BOX('blue', ('Two steps', 'Hai bước'),
  T(r'1. Factorize the numerator and the denominator. 2. Divide both by their common factor.', r'1. Phân tích tử và mẫu thành nhân tử. 2. Chia cả tử và mẫu cho nhân tử chung.'),
  T(r'\(\dfrac{x^2-9}{x^2+3x}=\dfrac{(x-3)(x+3)}{x(x+3)}=\dfrac{x-3}{x}\).', r'\(\dfrac{x^2-9}{x^2+3x}=\dfrac{(x-3)(x+3)}{x(x+3)}=\dfrac{x-3}{x}\).'))
theory += '<h3>22.3 %s</h3>' % TI('Common denominators', 'Quy đồng mẫu thức')
theory += BOX('blue', ('Three steps', 'Ba bước quy đồng'),
  T(r'1. Factorize the denominators and find the common denominator (product of all factors, each with its highest power). 2. Find the additional factor of each fraction. 3. Multiply the numerator and denominator of each fraction by its additional factor.', r'1. Phân tích các mẫu thành nhân tử, tìm mẫu thức chung (tích các nhân tử, mỗi nhân tử lấy lũy thừa cao nhất). 2. Tìm nhân tử phụ của mỗi phân thức. 3. Nhân tử và mẫu của mỗi phân thức với nhân tử phụ tương ứng.'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'Cancel only <b>factors</b>, never terms: \(\dfrac{x+3}{x+5}\ne\dfrac{3}{5}\).', r'Chỉ chia cho <b>nhân tử</b>, không gạch từng hạng tử: \(\dfrac{x+3}{x+5}\ne\dfrac{3}{5}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Sign rule', 'Quy tắc đổi dấu'),
  T(r'Fill in: \(\dfrac{2-x}{x+5}=\dfrac{x-2}{\ldots}\).', r'Điền vào chỗ trống: \(\dfrac{2-x}{x+5}=\dfrac{x-2}{\ldots}\).'),
  ('Change both signs.', 'Đổi dấu cả tử và mẫu.'),
  [T(r'\(x-2=-(2-x)\), so the denominator becomes \(-(x+5)=-x-5\).', r'\(x-2=-(2-x)\) nên mẫu là \(-(x+5)=-x-5\).')],
  T(r'\(-x-5\).', r'\(-x-5\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Simplify a monomial fraction', 'Rút gọn phân thức một hạng tử'),
  T(r'Simplify \(\dfrac{12x^3y^2}{18xy^5}\).', r'Rút gọn \(\dfrac{12x^3y^2}{18xy^5}\).'),
  (r'The common factor is \(6xy^2\).', r'Nhân tử chung là \(6xy^2\).'),
  [T(r'\(\dfrac{12x^3y^2}{18xy^5}=\dfrac{6xy^2\cdot 2x^2}{6xy^2\cdot 3y^3}=\dfrac{2x^2}{3y^3}\).', r'\(\dfrac{12x^3y^2}{18xy^5}=\dfrac{6xy^2\cdot 2x^2}{6xy^2\cdot 3y^3}=\dfrac{2x^2}{3y^3}\).')],
  T(r'\(\dfrac{2x^2}{3y^3}\).', r'\(\dfrac{2x^2}{3y^3}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Simplify by factorizing', 'Rút gọn nhờ phân tích'),
  T(r'Simplify \(\dfrac{x^2+6x+9}{x^2-9}\).', r'Rút gọn \(\dfrac{x^2+6x+9}{x^2-9}\).'),
  ('Use identities.', 'Dùng hằng đẳng thức.'),
  [T(r'\(\dfrac{(x+3)^2}{(x-3)(x+3)}=\dfrac{x+3}{x-3}\).', r'\(\dfrac{(x+3)^2}{(x-3)(x+3)}=\dfrac{x+3}{x-3}\).')],
  T(r'\(\dfrac{x+3}{x-3}\).', r'\(\dfrac{x+3}{x-3}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Common denominator', 'Quy đồng mẫu thức'),
  T(r'Bring \(\dfrac{1}{x^2-4}\) and \(\dfrac{3}{2x+4}\) to a common denominator.', r'Quy đồng mẫu thức hai phân thức \(\dfrac{1}{x^2-4}\) và \(\dfrac{3}{2x+4}\).'),
  ('Factorize the denominators first.', 'Phân tích các mẫu trước.'),
  [T(r'\(x^2-4=(x-2)(x+2)\), \(2x+4=2(x+2)\); common denominator \(2(x-2)(x+2)\).', r'\(x^2-4=(x-2)(x+2)\), \(2x+4=2(x+2)\); mẫu thức chung \(2(x-2)(x+2)\).'),
   T(r'Additional factors: \(2\) and \(x-2\).', r'Nhân tử phụ: \(2\) và \(x-2\).'),
   T(r'\(\dfrac{2}{2(x-2)(x+2)}\), \(\dfrac{3(x-2)}{2(x-2)(x+2)}\).', r'\(\dfrac{2}{2(x-2)(x+2)}\), \(\dfrac{3(x-2)}{2(x-2)(x+2)}\).')],
  T(r'\(\dfrac{2}{2(x-2)(x+2)}\) and \(\dfrac{3x-6}{2(x-2)(x+2)}\).', r'\(\dfrac{2}{2(x-2)(x+2)}\) và \(\dfrac{3x-6}{2(x-2)(x+2)}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Find the mistake', 'Tìm lỗi sai'),
  T(r'A student wrote \(\dfrac{x^2+2x}{3x^3+2x}=\dfrac{1}{3x}\) by crossing out \(x^2\) and \(2x\). Explain the mistake and simplify correctly.', r'Một bạn viết \(\dfrac{x^2+2x}{3x^3+2x}=\dfrac{1}{3x}\) bằng cách gạch \(x^2\) và \(2x\). Giải thích lỗi sai và rút gọn đúng.'),
  ('Terms are not factors.', 'Hạng tử không phải nhân tử.'),
  [T(r'The student cancelled terms, which is not allowed.', r'Bạn đó đã gạch các hạng tử – điều không được phép.'),
   T(r'\(\dfrac{x(x+2)}{x(3x^2+2)}=\dfrac{x+2}{3x^2+2}\).', r'\(\dfrac{x(x+2)}{x(3x^2+2)}=\dfrac{x+2}{3x^2+2}\).')],
  T(r'\(\dfrac{x+2}{3x^2+2}\).', r'\(\dfrac{x+2}{3x^2+2}\).'))

_SETS = sp_g8e.BANK(sp_g8e.L22_GROUPS, start=1, seeds=(8221, 8222, 8223))
practice = LEVEL_PRACTICE(sp_g8e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Cancelling terms.</b> \(\dfrac{x+3}{x+5}\ne\dfrac{3}{5}\).', r'<b>Gạch hạng tử.</b> \(\dfrac{x+3}{x+5}\ne\dfrac{3}{5}\).'),
 (r'<b>Changing only one sign.</b> \(\dfrac{2-x}{3}\ne\dfrac{x-2}{3}\); change both or put a minus sign in front.', r'<b>Chỉ đổi dấu một nơi.</b> \(\dfrac{2-x}{3}\ne\dfrac{x-2}{3}\); phải đổi dấu cả tử và mẫu hoặc thêm dấu trừ trước phân thức.'),
 (r'<b>Not factorizing fully.</b> \(x^2-9\) must be written as \((x-3)(x+3)\) before cancelling.', r'<b>Chưa phân tích hết.</b> Phải viết \(x^2-9=(x-3)(x+3)\) rồi mới rút gọn.'),
 (r'<b>Too big a common denominator.</b> Take each factor once, with its highest power.', r'<b>Mẫu thức chung quá lớn.</b> Mỗi nhân tử chỉ lấy một lần với lũy thừa cao nhất.')]
summary = [
 (r'\(\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}=\dfrac{A:N}{B:N}\); \(\dfrac{A}{B}=\dfrac{-A}{-B}\).', r'\(\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}=\dfrac{A:N}{B:N}\); \(\dfrac{A}{B}=\dfrac{-A}{-B}\).'),
 (r'Simplify: factorize, then cancel common factors.', r'Rút gọn: phân tích thành nhân tử rồi chia cho nhân tử chung.'),
 (r'Common denominator: factorize the denominators, find the common denominator and the additional factors.', r'Quy đồng: phân tích các mẫu, tìm mẫu thức chung và nhân tử phụ.'),
 (r'Key English: fundamental property, sign rule, simplify, common factor, common denominator, additional factor.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tính chất cơ bản|tính chất cơ bản (của phân thức)]], [[quy tắc đổi dấu]], [[rút gọn phân thức]], [[nhân tử chung|nhân tử chung (lớp 8)]], [[mẫu thức chung]], [[nhân tử phụ]], [[quy đồng mẫu thức]].')]
checks = [
 (r'I can use the fundamental property and the sign rule.', r'Em dùng được tính chất cơ bản và quy tắc đổi dấu.'),
 (r'I can simplify fractions by factorizing.', r'Em rút gọn được phân thức nhờ phân tích thành nhân tử.'),
 (r'I can bring fractions to a common denominator.', r'Em quy đồng được mẫu thức các phân thức.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Fundamental Property of Algebraic Fractions', title_vi='Tính chất cơ bản của phân thức đại số', topic=TOPIC,
       folder='algebraic-fractions', file='fundamental-property', catalog_title_vi='Tính chất cơ bản của phân thức đại số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Fundamental property, sign rule, simplifying and common denominators.', level='Intermediate', minutes=45,
       description_vi='Bài 22 – Tính chất cơ bản, quy tắc đổi dấu; rút gọn phân thức; quy đồng mẫu thức.',
       tags_vi=['rút gọn phân thức', 'quy đồng mẫu thức'],
       prerequisites=['g8-algfrac-01', 'g8-identities-04'], tags=['simplify', 'common denominator'], order=220)
