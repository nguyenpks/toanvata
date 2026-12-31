# -*- coding: utf-8 -*-
"""Nội dung bài g8-probability-02 = Toán 8 KNTT, Bài 31: Cách tính xác suất của biến cố bằng tỉ số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 8 – Lesson 31 (tr. 116–117)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8g
from sp_g9p import spinner_svg
from fig2d import img

LID = 'g8-probability-02'
CH = 'Mở đầu về tính xác suất của biến cố'
TOPIC = ('Probability', CH)
ensure_vocab([
 ('g8-probability', 'probability', 'xác suất (lớp 8)', CH, 'The probability of rolling a 6 is 1/6.', '\\(P(A)\\)'),
 ('g8-total-out', 'total number of outcomes', 'tổng số kết quả có thể', CH, 'The total number of outcomes is 12.', ''),
 ('g8-spinner', 'spinner', 'vòng quay', CH, 'The spinner has 12 equal sectors.', ''),
 ('g8-prime-num', 'prime number', 'số nguyên tố (lớp 8)', CH, '2, 3, 5, 7, 11 are prime numbers.', ''),
 ('g8-perfect-sq', 'perfect square', 'số chính phương', CH, '16 is a perfect square.', ''),
])
load_vocab()

FN = spinner_svg([str(k) for k in range(1, 13)])
F_SP = '<figure class="mbl-fig mbl-figtex">%s<figcaption>%s</figcaption></figure>' % (img(FN, 'Spinner with 12 sectors', 240), TI('Spinner with 12 equal sectors.', 'Vòng quay 12 hình quạt bằng nhau.'))
from fractions import Fraction as F
assert len([k for k in range(10, 25) if int(k ** .5) ** 2 == k]) == 1

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 30', 'Bài 30'))
goals = [
 (r'compute the probability of an event as a ratio when outcomes are equally likely;', r'tính được [[xác suất|xác suất (lớp 8)]] của biến cố bằng tỉ số khi các kết quả đồng khả năng;'),
 (r'solve problems with dice, cards, bags of balls and spinners;', r'giải bài toán với xúc xắc, thẻ số, túi bóng, [[vòng quay]];'),
 (r'find unknown quantities from a given probability and spot wrong reasoning.', r'tìm số lượng chưa biết từ xác suất cho trước và phát hiện lập luận sai.')]
vocab = [
 (r'<b>probability</b> \(P(A)\) – a number from 0 to 1 that measures how likely \(A\) is.', r'[[Xác suất|xác suất (lớp 8)]] \(P(A)\) – số từ 0 đến 1 đo khả năng xảy ra của \(A\).'),
 (r'<b>total number of outcomes</b>, <b>ratio</b> – \(P(A)=\dfrac{\text{favorable}}{\text{total}}\).', r'[[Tổng số kết quả có thể]]; tỉ số \(P(A)=\dfrac{\text{thuận lợi}}{\text{có thể}}\).'),
 (r'<b>spinner</b> – a wheel divided into sectors.', r'[[Vòng quay]] – hình tròn chia thành các hình quạt.'),
 (r'<b>prime number</b>, <b>perfect square</b>.', r'[[Số nguyên tố|số nguyên tố (lớp 8)]], [[số chính phương]].')]
phrases = [
 (r'<b>The probability of rolling an even number is \(\dfrac{1}{2}\).</b>', r'Xác suất gieo được số chấm chẵn là \(\dfrac{1}{2}\).'),
 (r'<b>There are 3 favorable outcomes out of 12 possible outcomes.</b>', r'Có 3 kết quả thuận lợi trong 12 kết quả có thể.'),
 (r'<b>Since the outcomes are equally likely, …</b>', r'Vì các kết quả đồng khả năng nên …'),
 (r'<b>The colors are not equally likely.</b>', r'Các màu không đồng khả năng.')]
review = (T(r'<b>Lesson 30.</b> Rolling a die: 6 possible outcomes; 3 of them (2, 4, 6) are favorable for “an even number”.', r'<b>Bài 30.</b> Gieo xúc xắc: 6 kết quả có thể; 3 kết quả (2, 4, 6) thuận lợi cho “số chẵn”.'))

theory = '<h3>31.1 %s</h3>' % TI('Probability as a ratio', 'Xác suất bằng tỉ số')
theory += BOX('mint', ('Formula', 'Công thức'),
  T(r'If the possible outcomes are equally likely, \(P(A)=\dfrac{\text{number of outcomes favorable for } A}{\text{number of possible outcomes}}\).', r'Nếu các kết quả có thể là đồng khả năng thì \(P(A)=\dfrac{\text{số kết quả thuận lợi cho } A}{\text{số kết quả có thể}}\).'),
  T(r'\(0\le P(A)\le 1\); a certain event has probability 1, an impossible event 0.', r'\(0\le P(A)\le 1\); biến cố chắc chắn có xác suất 1, biến cố không thể có xác suất 0.'))
theory += BOX('blue', ('Example: a spinner', 'Ví dụ: vòng quay'),
  F_SP, T(r'\(P(\text{prime})=\dfrac{5}{12}\) (2, 3, 5, 7, 11); \(P(\text{multiple of 4})=\dfrac{3}{12}=\dfrac{1}{4}\).', r'\(P(\text{số nguyên tố})=\dfrac{5}{12}\) (2, 3, 5, 7, 11); \(P(\text{bội của 4})=\dfrac{3}{12}=\dfrac{1}{4}\).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'Use the ratio only when the outcomes are equally likely. A bag with 5 red and 1 blue ball has 6 equally likely outcomes (the balls), not 2 (the colors).', r'Chỉ dùng tỉ số khi các kết quả đồng khả năng. Túi có 5 bóng đỏ và 1 bóng xanh có 6 kết quả đồng khả năng (các quả bóng), không phải 2 (các màu).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('A die', 'Xúc xắc'),
  T(r'A fair die is rolled. Find the probability of getting a number greater than 4.', r'Gieo một con xúc xắc cân đối. Tính xác suất ra số chấm lớn hơn 4.'),
  ('Favorable: 5, 6.', 'Thuận lợi: 5, 6.'),
  [T(r'\(P=\dfrac{2}{6}=\dfrac{1}{3}\).', r'\(P=\dfrac{2}{6}=\dfrac{1}{3}\).')], T(r'\(\dfrac{1}{3}\).', r'\(\dfrac{1}{3}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('A bag of balls', 'Túi bóng'),
  T(r'A bag has 5 red, 3 blue and 2 green balls. One ball is taken at random. Find the probability that it is red; that it is not green.', r'Túi có 5 bóng đỏ, 3 bóng xanh, 2 bóng xanh lá. Lấy ngẫu nhiên một quả. Tính xác suất được bóng đỏ; được bóng không phải màu xanh lá.'),
  ('10 balls, equally likely.', '10 quả bóng, đồng khả năng.'),
  [T(r'\(P(\text{red})=\dfrac{5}{10}=\dfrac{1}{2}\); \(P(\text{not green})=\dfrac{8}{10}=\dfrac{4}{5}\).', r'\(P(\text{đỏ})=\dfrac{5}{10}=\dfrac{1}{2}\); \(P(\text{không xanh lá})=\dfrac{8}{10}=\dfrac{4}{5}\).')],
  T(r'\(\dfrac{1}{2}\); \(\dfrac{4}{5}\).', r'\(\dfrac{1}{2}\); \(\dfrac{4}{5}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Cards 10 to 24', 'Thẻ số 10 đến 24'),
  T(r'Cards numbered 10, 11, …, 24 are in a box. One is drawn at random. Find the probability that the number is a perfect square; a prime number.', r'Một hộp có các thẻ đánh số 10, 11, …, 24. Rút ngẫu nhiên một thẻ. Tính xác suất số trên thẻ là số chính phương; số nguyên tố.'),
  (r'There are \(24-10+1=15\) cards.', r'Có \(24-10+1=15\) thẻ.'),
  [T(r'Perfect squares: only \(16\) (since \(3^2=9<10\) and \(5^2=25>24\)) → \(P=\dfrac{1}{15}\).',r'Số chính phương: \(16\) (vì \(3^2=9<10\), \(5^2=25>24\)) → \(P=\dfrac{1}{15}\).'),
   T(r'Primes: 11, 13, 17, 19, 23 → \(P=\dfrac{5}{15}=\dfrac{1}{3}\).', r'Số nguyên tố: 11, 13, 17, 19, 23 → \(P=\dfrac{5}{15}=\dfrac{1}{3}\).')],
  T(r'\(\dfrac{1}{15}\); \(\dfrac{1}{3}\).', r'\(\dfrac{1}{15}\); \(\dfrac{1}{3}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Finding a number', 'Tìm số lượng'),
  T(r'A shelf has some books, 4 of them comics. After 2 more comics are added, the probability of taking a comic at random is \(\dfrac{1}{3}\). How many books were there at first?', r'Một giá sách có một số cuốn, trong đó 4 cuốn truyện tranh. Thêm 2 cuốn truyện tranh thì xác suất lấy ngẫu nhiên được truyện tranh là \(\dfrac{1}{3}\). Lúc đầu có bao nhiêu cuốn?'),
  (r'Let \(x\) be the first number of books.', r'Gọi số sách lúc đầu là \(x\).'),
  [T(r'\(\dfrac{6}{x+2}=\dfrac{1}{3}\Leftrightarrow x+2=18\Leftrightarrow x=16\).', r'\(\dfrac{6}{x+2}=\dfrac{1}{3}\Leftrightarrow x+2=18\Leftrightarrow x=16\).')],
  T(r'16 books.', r'16 cuốn.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Find the mistake', 'Tìm lỗi lập luận'),
  T(r'A bag has 6 red, 3 yellow and 1 white ball. Hoa says: “There are 3 colors, so \(P(\text{red})=\dfrac{1}{3}\).” Is she right?', r'Một túi có 6 bóng đỏ, 3 bóng vàng và 1 bóng trắng. Hoa nói: “Có 3 màu nên \(P(\text{đỏ})=\dfrac{1}{3}\).” Hoa nói đúng không?'),
  ('Are the colors equally likely?', 'Các màu có đồng khả năng không?'),
  [T(r'No: the 10 balls are the equally likely outcomes; red has 6 of them.', r'Không: 10 quả bóng mới là các kết quả đồng khả năng; có 6 quả đỏ.'), T(r'\(P(\text{red})=\dfrac{6}{10}=\dfrac{3}{5}\).', r'\(P(\text{đỏ})=\dfrac{6}{10}=\dfrac{3}{5}\).')],
  T(r'Hoa is wrong; \(P=\dfrac{3}{5}\).', r'Hoa sai; \(P=\dfrac{3}{5}\).'))

_SETS = sp_g8g.BANK(sp_g8g.L31_GROUPS, start=1, seeds=(8311, 8312, 8313))
practice = LEVEL_PRACTICE(sp_g8g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Counting colors instead of balls.</b> The outcomes must be equally likely.', r'<b>Đếm màu thay vì đếm bóng.</b> Các kết quả phải đồng khả năng.'),
 (r'<b>Wrong total for cards \(10\) to \(24\):</b> there are 15 cards, not 14.', r'<b>Sai tổng số thẻ từ 10 đến 24:</b> có 15 thẻ, không phải 14.'),
 (r'<b>Probability greater than 1</b> means the ratio is upside down.', r'<b>Xác suất lớn hơn 1</b> nghĩa là đã lập tỉ số ngược.'),
 (r'<b>Not simplifying</b> \(\dfrac{3}{12}=\dfrac{1}{4}\).', r'<b>Không rút gọn</b> \(\dfrac{3}{12}=\dfrac{1}{4}\).')]
summary = [
 (r'\(P(A)=\dfrac{\text{favorable outcomes}}{\text{possible outcomes}}\) (equally likely outcomes).', r'\(P(A)=\dfrac{\text{số kết quả thuận lợi}}{\text{số kết quả có thể}}\) (các kết quả đồng khả năng).'),
 (r'\(0\le P(A)\le 1\).', r'\(0\le P(A)\le 1\).'),
 (r'Check that the outcomes are equally likely before using the ratio.', r'Kiểm tra các kết quả có đồng khả năng trước khi dùng tỉ số.'),
 (r'Key English: probability, total number of outcomes, spinner, prime number, perfect square.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[xác suất|xác suất (lớp 8)]], [[tổng số kết quả có thể]], [[vòng quay]], [[số nguyên tố|số nguyên tố (lớp 8)]], [[số chính phương]].')]
checks = [
 (r'I can compute the probability of an event as a ratio.', r'Em tính được xác suất của biến cố bằng tỉ số.'),
 (r'I can work with dice, cards, balls and spinners.', r'Em làm được bài với xúc xắc, thẻ, bóng, vòng quay.'),
 (r'I can find an unknown number from a probability.', r'Em tìm được số lượng chưa biết từ xác suất.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Calculating the Probability of an Event Using a Ratio', title_vi='Cách tính xác suất của biến cố bằng tỉ số', topic=TOPIC,
       folder='probability', file='probability-ratio', catalog_title_vi='Cách tính xác suất của biến cố bằng tỉ số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='The probability of an event as a ratio of favorable to possible outcomes.', level='Basic', minutes=45,
       description_vi='Bài 31 – Xác suất của biến cố bằng tỉ số giữa số kết quả thuận lợi và số kết quả có thể.',
       tags_vi=['xác suất', 'tỉ số'],
       prerequisites=['g8-probability-01'], tags=['probability', 'ratio'], order=310)
