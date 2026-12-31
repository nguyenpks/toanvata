# -*- coding: utf-8 -*-
"""Nội dung bài g6-divisibility-03 = Toán 6 KNTT, Bài 10: Số nguyên tố – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 2 – Lesson 10."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from mb_pgf import texsvg, img
from fig_g7 import TBL
import sp_g6

LID = 'g6-divisibility-03'
CH = 'Tính chia hết trong tập hợp các số tự nhiên'
TOPIC = ('Divisibility in the Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-prime', 'prime number', 'số nguyên tố', CH, '29 is a prime number.', ''),
 ('g6-composite', 'composite number', 'hợp số', CH, '15 is a composite number.', ''),
 ('g6-prime-fact', 'prime factorization', 'phân tích ra thừa số nguyên tố', CH, '120 = 2³ · 3 · 5.', ''),
 ('g6-factor-tree', 'factor tree', 'sơ đồ cây (phân tích ra thừa số)', CH, 'Use a factor tree to factorize 120.', ''),
 ('g6-prime-factor', 'prime factor', 'ước nguyên tố', CH, 'The prime factors of 120 are 2, 3 and 5.', ''),
])
load_vocab()
assert 120 == 2 ** 3 * 3 * 5 and 300 == 2 ** 2 * 3 * 5 ** 2 and all(29 % d for d in range(2, 29)) and 51 == 3 * 17

def tree():
    o = ['\\begin{tikzpicture}[x=1cm,y=1cm, every node/.style={text=ink}]']
    nodes = [('120', 0, 0), ('2', -1, -1), ('60', 1, -1), ('2', 0, -2), ('30', 2, -2), ('2', 1, -3), ('15', 3, -3), ('3', 2, -4), ('5', 4, -4)]
    prime = {1, 3, 5, 7, 8}
    for i, (t, x, y) in enumerate(nodes):
        if i in prime: o.append('\\node[draw=ink, circle, inner sep=1.5pt, minimum size=6mm] (n%d) at (%s,%s) {$%s$};' % (i, x, y, t))
        else: o.append('\\node (n%d) at (%s,%s) {$%s$};' % (i, x, y, t))
    for a, b in [(0, 1), (0, 2), (2, 3), (2, 4), (4, 5), (4, 6), (6, 7), (6, 8)]:
        o.append('\\draw[ink, line width=0.7pt] (n%d) -- (n%d);' % (a, b))
    o.append('\\end{tikzpicture}')
    return img(texsvg('\n'.join(o)), 'Factor tree of 120', 260, TI('Factor tree: \\(120=2\\cdot 2\\cdot 2\\cdot 3\\cdot 5=2^3\\cdot 3\\cdot 5\\) (primes are circled).', 'Sơ đồ cây: \\(120=2\\cdot 2\\cdot 2\\cdot 3\\cdot 5=2^3\\cdot 3\\cdot 5\\) (các số nguyên tố được khoanh tròn).'))
F_TREE = tree()
F_COL = TBL([('Number', 'Số'), ('Smallest prime factor', 'Ước nguyên tố nhỏ nhất')], [['\\(300\\)', '\\(2\\)'], ['\\(150\\)', '\\(2\\)'], ['\\(75\\)', '\\(3\\)'], ['\\(25\\)', '\\(5\\)'], ['\\(5\\)', '\\(5\\)'], ['\\(1\\)', '']],
            ('Column method: \\(300=2^2\\cdot 3\\cdot 5^2\\)', 'Phân tích theo cột dọc: \\(300=2^2\\cdot 3\\cdot 5^2\\)'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Divisibility rules (Lesson 9)', 'Dấu hiệu chia hết (Bài 9)'))
goals = [
 (r'recognize prime numbers and composite numbers;', r'nhận biết [[số nguyên tố]], [[hợp số]];'),
 (r'write a number as a product of prime factors (column method or factor tree);', r'[[phân tích ra thừa số nguyên tố]] (theo cột dọc hoặc [[sơ đồ cây|sơ đồ cây (phân tích ra thừa số)]]);'),
 (r'use prime factorization in simple problems.', r'vận dụng phân tích ra thừa số nguyên tố trong bài toán đơn giản.')]
vocab = [
 (r'<b>prime number</b>: exactly two factors, 1 and itself; <b>composite number</b>: more than two factors.', r'[[Số nguyên tố]]: chỉ có hai ước là 1 và chính nó; [[hợp số]]: có nhiều hơn hai ước.'),
 (r'<b>prime factorization</b>, <b>factor tree</b>, <b>prime factor</b>.', r'[[Phân tích ra thừa số nguyên tố]], [[sơ đồ cây|sơ đồ cây (phân tích ra thừa số)]], [[ước nguyên tố]].'),
 (r'The primes less than 30: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.', r'Các số nguyên tố nhỏ hơn 30: 2; 3; 5; 7; 11; 13; 17; 19; 23; 29.')]
phrases = [
 (r'<b>29 is a prime number because its only factors are 1 and 29.</b>', r'29 là số nguyên tố vì nó chỉ có hai ước là 1 và 29.'),
 (r'<b>51 is a composite number because it is divisible by 3.</b>', r'51 là hợp số vì nó chia hết cho 3.'),
 (r'<b>The prime factorization of 120 is \(2^3\cdot 3\cdot 5\).</b>', r'Phân tích 120 ra thừa số nguyên tố được \(2^3\cdot 3\cdot 5\).')]
review = T(r'<b>Lessons 8–9.</b> Factors of a number; divisibility rules for 2, 3, 5, 9.', r'<b>Bài 8–9.</b> Ước của một số; dấu hiệu chia hết cho 2, 3, 5, 9.')

theory = '<h3>10.1 %s</h3>' % TI('Prime and composite numbers', 'Số nguyên tố và hợp số')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'A <b>prime number</b> is a natural number greater than 1 whose only factors are 1 and itself. A <b>composite number</b> is a natural number greater than 1 with more than two factors.', r'<b>Số nguyên tố</b> là số tự nhiên lớn hơn 1, chỉ có hai ước là 1 và chính nó. <b>Hợp số</b> là số tự nhiên lớn hơn 1, có nhiều hơn hai ước.'),
  T(r'0 and 1 are neither prime nor composite. 2 is the only even prime.', r'Số 0 và số 1 không là số nguyên tố, cũng không là hợp số. 2 là số nguyên tố chẵn duy nhất.'),
  T(r'To show that \(n\) is composite, find one factor between 1 and \(n\): \(51=3\cdot 17\).', r'Muốn chứng tỏ \(n\) là hợp số, chỉ cần tìm một ước khác 1 và khác \(n\): \(51=3\cdot 17\).'))
theory += '<h3>10.2 %s</h3>' % TI('Prime factorization', 'Phân tích một số ra thừa số nguyên tố')
theory += BOX('mint', ('Two methods', 'Hai cách'),
  T(r'Every composite number can be written as a product of primes, in only one way (apart from the order). Write equal factors as powers.', r'Mọi hợp số đều phân tích được ra thừa số nguyên tố, và chỉ có một kết quả (không kể thứ tự các thừa số). Các thừa số bằng nhau viết gọn dưới dạng lũy thừa.'),
  T(r'<b>Factor tree:</b>', r'<b>Sơ đồ cây:</b>'), F_TREE,
  T(r'<b>Column method:</b> divide repeatedly by the smallest prime that works.', r'<b>Theo cột dọc:</b> chia liên tiếp cho ước nguyên tố nhỏ nhất.'), F_COL)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Prime or composite?', 'Số nguyên tố hay hợp số?'),
  T(r'Which of 29, 51, 1, 97, 91 are prime and which are composite?', r'Trong các số 29; 51; 1; 97; 91, số nào là số nguyên tố, số nào là hợp số?'),
  ('Try the primes 2, 3, 5, 7.', 'Thử chia cho các số nguyên tố 2; 3; 5; 7.'),
  [T(r'29 and 97: no factor other than 1 and themselves → prime.', r'29 và 97 không có ước nào khác 1 và chính nó → số nguyên tố.'),
   T(r'\(51=3\cdot 17\), \(91=7\cdot 13\) → composite. 1 is neither.', r'\(51=3\cdot 17\), \(91=7\cdot 13\) → hợp số. Số 1 không là số nguyên tố, cũng không là hợp số.')],
  T(r'Prime: 29, 97. Composite: 51, 91.', r'Số nguyên tố: 29; 97. Hợp số: 51; 91.'))
assert all(97 % d for d in range(2, 97)) and 91 == 7 * 13
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Factor tree', 'Sơ đồ cây'),
  T(r'Factorize 120 using a factor tree.', r'Phân tích 120 ra thừa số nguyên tố bằng sơ đồ cây.'),
  ('Split until every branch ends with a prime.', 'Tách đến khi mỗi nhánh kết thúc bằng số nguyên tố.'),
  [T(r'\(120=2\cdot 60=2\cdot 2\cdot 30=2\cdot 2\cdot 2\cdot 15=2\cdot 2\cdot 2\cdot 3\cdot 5\).', r'\(120=2\cdot 60=2\cdot 2\cdot 30=2\cdot 2\cdot 2\cdot 15=2\cdot 2\cdot 2\cdot 3\cdot 5\).')],
  T(r'\(120=2^3\cdot 3\cdot 5\).', r'\(120=2^3\cdot 3\cdot 5\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Column method', 'Cột dọc'),
  T(r'Factorize 300 and 1764 by the column method.', r'Phân tích 300 và 1764 ra thừa số nguyên tố theo cột dọc.'),
  ('Divide by 2 while possible, then by 3, 5, 7, …', 'Chia cho 2 khi còn chia hết, rồi đến 3; 5; 7; …'),
  [T(r'\(300\to 150\to 75\to 25\to 5\to 1\) (divisors 2, 2, 3, 5, 5): \(300=2^2\cdot 3\cdot 5^2\).', r'\(300\to 150\to 75\to 25\to 5\to 1\) (lần lượt chia cho 2; 2; 3; 5; 5): \(300=2^2\cdot 3\cdot 5^2\).'),
   T(r'\(1764\to 882\to 441\to 147\to 49\to 7\to 1\) (2, 2, 3, 3, 7, 7): \(1764=2^2\cdot 3^2\cdot 7^2\).', r'\(1764\to 882\to 441\to 147\to 49\to 7\to 1\) (2; 2; 3; 3; 7; 7): \(1764=2^2\cdot 3^2\cdot 7^2\).')],
  T(r'\(2^2\cdot 3\cdot 5^2\); \(2^2\cdot 3^2\cdot 7^2\).', r'\(2^2\cdot 3\cdot 5^2\); \(2^2\cdot 3^2\cdot 7^2\).'))
assert 1764 == 4 * 9 * 49
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Prime factors', 'Ước nguyên tố'),
  T(r'a) What are the prime factors of 300? b) Is \(2\cdot 3\cdot 5\cdot 7+1\) prime? (Hint: \(211\) is not divisible by 2, 3, 5, 7, 11, 13.)', r'a) Các ước nguyên tố của 300 là những số nào? b) Số \(2\cdot 3\cdot 5\cdot 7+1\) có là số nguyên tố không? (Gợi ý: \(211\) không chia hết cho 2; 3; 5; 7; 11; 13.)'),
  ('Read the prime factors from the factorization.', 'Đọc các ước nguyên tố từ kết quả phân tích.'),
  [T(r'a) \(300=2^2\cdot 3\cdot 5^2\): the prime factors are 2, 3, 5.', r'a) \(300=2^2\cdot 3\cdot 5^2\): các ước nguyên tố là 2; 3; 5.'),
   T(r'b) \(2\cdot 3\cdot 5\cdot 7+1=211\). Since \(15^2=225\gt 211\), we only test primes up to 13; none divides 211, so 211 is prime.', r'b) \(2\cdot 3\cdot 5\cdot 7+1=211\). Vì \(15^2=225\gt 211\) nên chỉ cần thử các số nguyên tố đến 13; không số nào là ước của 211 nên 211 là số nguyên tố.')],
  T(r'2, 3, 5; yes, 211 is prime.', r'2; 3; 5; có, 211 là số nguyên tố.'))
assert all(211 % p for p in [2, 3, 5, 7, 11, 13])
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Arranging chairs', 'Xếp ghế'),
  T(r'For a school meeting, Nam wants to arrange the chairs in a rectangle with at least 2 rows and at least 2 chairs in each row. Can he do it with 37 chairs? With 36 chairs? Give all the ways for 36 chairs.', r'Để chuẩn bị buổi họp, bạn Nam muốn xếp ghế thành hình chữ nhật có ít nhất 2 hàng, mỗi hàng ít nhất 2 ghế. Có xếp được với 37 ghế không? Với 36 ghế? Nêu mọi cách xếp 36 ghế.'),
  ('A rectangle of \\(m\\) rows and \\(k\\) chairs needs \\(n=m\\cdot k\\).', 'Hình chữ nhật \\(m\\) hàng, mỗi hàng \\(k\\) ghế thì \\(n=m\\cdot k\\).'),
  [T(r'37 is prime: only \(1\cdot 37\) – impossible.', r'37 là số nguyên tố: chỉ có \(1\cdot 37\) – không xếp được.'),
   T(r'36 is composite: \(2\cdot 18\), \(3\cdot 12\), \(4\cdot 9\), \(6\cdot 6\), \(9\cdot 4\), \(12\cdot 3\), \(18\cdot 2\) (rows · chairs per row).', r'36 là hợp số: \(2\cdot 18\), \(3\cdot 12\), \(4\cdot 9\), \(6\cdot 6\), \(9\cdot 4\), \(12\cdot 3\), \(18\cdot 2\) (số hàng · số ghế mỗi hàng).')],
  T(r'37 chairs: no; 36 chairs: 7 ways.', r'37 ghế: không; 36 ghế: 7 cách.'))

_SETS = sp_g6.BANK(sp_g6.L10_GROUPS, start=1, seeds=(6101, 6102, 6103))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>1 is not prime:</b> it has only one factor.', r'<b>Số 1 không phải số nguyên tố:</b> nó chỉ có một ước.'),
 (r'<b>Not every odd number is prime:</b> \(9=3\cdot 3\), \(91=7\cdot 13\).', r'<b>Không phải số lẻ nào cũng là số nguyên tố:</b> \(9=3\cdot 3\), \(91=7\cdot 13\).'),
 (r'<b>Stopping too early:</b> \(120=4\cdot 30\) is not a prime factorization; 4 and 30 are composite.', r'<b>Dừng lại quá sớm:</b> \(120=4\cdot 30\) chưa phải là phân tích ra thừa số nguyên tố vì 4 và 30 là hợp số.')]
summary = [
 (r'Prime: exactly two factors. Composite: more than two factors. 0 and 1: neither.', r'Số nguyên tố: đúng hai ước. Hợp số: nhiều hơn hai ước. 0 và 1: không là cả hai.'),
 (r'Every composite number has a unique prime factorization (factor tree or column method).', r'Mọi hợp số đều phân tích được ra thừa số nguyên tố theo một cách duy nhất (sơ đồ cây hoặc cột dọc).'),
 (r'Write equal prime factors as powers: \(120=2^3\cdot 3\cdot 5\).', r'Các thừa số nguyên tố bằng nhau viết dưới dạng lũy thừa: \(120=2^3\cdot 3\cdot 5\).'),
 (r'Key English: prime number, composite number, prime factorization, factor tree, prime factor.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số nguyên tố]], [[hợp số]], [[phân tích ra thừa số nguyên tố]], [[ước nguyên tố]].')]
checks = [
 (r'I can tell prime numbers from composite numbers.', r'Em phân biệt được số nguyên tố và hợp số.'),
 (r'I can write the prime factorization of a number.', r'Em phân tích được một số ra thừa số nguyên tố.'),
 (r'I can use prime factorization in simple problems.', r'Em vận dụng được phân tích ra thừa số nguyên tố.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Prime Numbers', title_vi='Số nguyên tố', topic=TOPIC,
       folder='divisibility', file='prime-numbers', catalog_title_vi='Số nguyên tố',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Prime and composite numbers; prime factorization by a factor tree or the column method.', level='Basic', minutes=45,
       description_vi='Bài 10 – Số nguyên tố, hợp số; phân tích một số ra thừa số nguyên tố (sơ đồ cây, cột dọc).',
       tags_vi=['số nguyên tố', 'hợp số'], prerequisites=['g6-divisibility-02'], tags=['prime', 'prime factorization'], order=100)
