# -*- coding: utf-8 -*-
"""Nội dung bài g7-polynomials-01 = Toán 7 KNTT, Bài 24: Biểu thức đại số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 7 – Lesson 24 (tr. 84–87)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7d

LID = 'g7-polynomials-01'
CH = 'Biểu thức đại số và đa thức một biến'
TOPIC = ('Algebraic Expressions and Polynomials in One Variable', CH)
ensure_vocab([
 ('g7-num-expr', 'numerical expression', 'biểu thức số', CH, '23 + 8 × 9 is a numerical expression.', ''),
])
load_vocab()
assert 40 * 2.5 + 15 == 115 and 2 * (5 + 5 + 3) == 26 and 4 * 5.8 + 3 == 26.2 and 2 ** 2 - 2 * 2 + 1 == 1 and 40 * 2.5 + 5 * 0.5 == 102.5 and 15 + 12 * 9 == 123

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Order of operations (Lesson 4)', 'Thứ tự thực hiện phép tính (Bài 4)'))
goals = [
 (r'tell numerical expressions from algebraic expressions and name the variables;', r'phân biệt [[biểu thức số]] và [[biểu thức đại số]], chỉ ra các [[biến|biến số]];'),
 (r'write an algebraic expression from a description in words;', r'viết được biểu thức đại số từ một mô tả bằng lời;'),
 (r'evaluate an algebraic expression for given values of the variables.', r'[[tính giá trị]] của biểu thức đại số khi biết giá trị của các biến.')]
vocab = [
 (r'<b>numerical expression</b> – only numbers: \(23+8\cdot 9\).', r'[[Biểu thức số]] – chỉ gồm các số: \(23+8\cdot 9\).'),
 (r'<b>algebraic expression</b> – contains letters: \(3a+7\); the letters are <b>variables</b>.', r'[[Biểu thức đại số]] – có chứa chữ: \(3a+7\); các chữ là [[biến|biến số]].'),
 (r'<b>substitute</b> 2.5 for \(x\); <b>evaluate</b> an expression.', r'[[Thay|thay vào]] \(x=2{,}5\); [[tính giá trị]] của biểu thức.')]
phrases = [
 (r'<b>Let \(x\) be the number of kilograms of oranges.</b>', r'Gọi \(x\) là số ki-lô-gam cam.'),
 (r'<b>Substituting 2.5 for \(x\), we obtain …</b>', r'Thay \(x=2{,}5\) vào biểu thức, ta được …'),
 (r'<b>“\(3x^2-1\)” is read “three x squared minus one”.</b>', r'“\(3x^2-1\)” đọc là “ba x bình phương trừ một”.')]
review = T(r'<b>Lesson 4.</b> Order of operations: brackets, powers, multiplication and division, then addition and subtraction.', r'<b>Bài 4.</b> Thứ tự thực hiện phép tính: ngoặc, lũy thừa, nhân chia, rồi cộng trừ.')

theory = '<h3>24.1 %s</h3>' % TI('Algebraic expressions', 'Biểu thức đại số')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'A <b>numerical expression</b> is made of numbers joined by operations, e.g. \(23+8\cdot 9\), \(\dfrac{3^4-5}{8}\).', r'<b>Biểu thức số</b> gồm các số nối với nhau bởi dấu các phép tính, ví dụ \(23+8\cdot 9\), \(\dfrac{3^4-5}{8}\).'),
  T(r'An <b>algebraic expression</b> also contains letters standing for numbers, e.g. \(3a+7\), \(3x^2-1\), \(\dfrac{3}{x}-y^2+2\). The letters are called <b>variables</b>.', r'<b>Biểu thức đại số</b> có chứa cả các chữ đại diện cho số, ví dụ \(3a+7\), \(3x^2-1\), \(\dfrac{3}{x}-y^2+2\). Các chữ đó gọi là <b>biến</b>.'),
  T(r'Conventions: we omit the multiplication sign between a number and a letter or between letters (\(2\cdot a=2a\), \(a\cdot b=ab\)) and write the number first; \(1x\) is written \(x\), \(-1x\) is \(-x\).', r'Quy ước: không viết dấu nhân giữa số và chữ, giữa các chữ (\(2\cdot a=2a\), \(a\cdot b=ab\)), số viết trước chữ; \(1x\) viết là \(x\), \(-1x\) viết là \(-x\).'))
theory += '<h3>24.2 %s</h3>' % TI('Value of an algebraic expression', 'Giá trị của một biểu thức đại số')
theory += BOX('mint', ('How to evaluate', 'Cách tính giá trị'),
  T(r'To <b>evaluate</b> an algebraic expression, <b>substitute</b> the given values for the variables, then calculate (follow the order of operations). Put negative numbers in brackets.', r'Muốn <b>tính giá trị</b> của biểu thức đại số tại những giá trị cho trước của biến, ta <b>thay</b> các giá trị đó vào biểu thức rồi thực hiện phép tính (theo thứ tự thực hiện phép tính). Số âm phải đặt trong ngoặc.'),
  T(r'Example: \(A=3p-q\) at \(p=5\), \(q=7\): \(A=3\cdot 5-7=8\).', r'Ví dụ: \(A=3p-q\) tại \(p=5\), \(q=7\): \(A=3\cdot 5-7=8\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Numerical or algebraic?', 'Biểu thức số hay biểu thức đại số?'),
  T(r'Which expressions are numerical and which are algebraic? Name the variables. a) \(23+8\cdot 9\); b) \(3a+7\); c) \(\dfrac{3^4-5}{8}\); d) \(\dfrac{3}{x}-y^2+2\).', r'Biểu thức nào là biểu thức số, biểu thức nào là biểu thức đại số? Chỉ ra các biến. a) \(23+8\cdot 9\); b) \(3a+7\); c) \(\dfrac{3^4-5}{8}\); d) \(\dfrac{3}{x}-y^2+2\).'),
  ('Look for letters.', 'Tìm xem có chữ hay không.'),
  [T(r'a), c) contain only numbers: numerical expressions.', r'a), c) chỉ gồm các số: biểu thức số.'),
   T(r'b) algebraic, variable \(a\); d) algebraic, variables \(x\) and \(y\).', r'b) biểu thức đại số, biến \(a\); d) biểu thức đại số, biến \(x\) và \(y\).')],
  T(r'Numerical: a), c). Algebraic: b), d).', r'Biểu thức số: a), c). Biểu thức đại số: b), d).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('From words to an expression', 'Từ lời đến biểu thức'),
  T(r'A rectangle is \(x\) cm wide and its length is 3 cm greater than its width. Write an expression for its perimeter and evaluate it at \(x=5\).', r'Một hình chữ nhật có chiều rộng \(x\) cm, chiều dài hơn chiều rộng 3 cm. Viết biểu thức biểu thị chu vi và tính giá trị khi \(x=5\).'),
  ('Length \\(=x+3\\).', 'Chiều dài \\(=x+3\\).'),
  [T(r'Perimeter: \(2\big(x+(x+3)\big)=2(2x+3)\) cm.', r'Chu vi: \(2\big(x+(x+3)\big)=2(2x+3)\) cm.'),
   T(r'At \(x=5\): \(2\cdot(5+5+3)=26\) cm.', r'Khi \(x=5\): \(2\cdot(5+5+3)=26\) cm.')],
  T(r'\(2(2x+3)\); 26 cm.', r'\(2(2x+3)\); 26 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Evaluating', 'Tính giá trị'),
  T(r'Evaluate a) \(4x+3\) at \(x=5.8\); b) \(y^2-2y+1\) at \(y=2\); c) \(2x^2-x\) at \(x=-3\).', r'Tính giá trị của a) \(4x+3\) tại \(x=5{,}8\); b) \(y^2-2y+1\) tại \(y=2\); c) \(2x^2-x\) tại \(x=-3\).'),
  ('Substitute, then calculate.', 'Thay số rồi tính.'),
  [T(r'a) \(4\cdot 5.8+3=26.2\); b) \(2^2-2\cdot 2+1=1\).', r'a) \(4\cdot 5{,}8+3=26{,}2\); b) \(2^2-2\cdot 2+1=1\).'),
   T(r'c) \(2\cdot(-3)^2-(-3)=18+3=21\). Note the brackets around \(-3\).', r'c) \(2\cdot(-3)^2-(-3)=18+3=21\). Chú ý đặt \(-3\) trong ngoặc.')],
  T(r'26.2; 1; 21.', r'26,2; 1; 21.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Shopping', 'Đi chợ'),
  T(r'Mrs Hoa buys \(x\) kg of oranges at 40 thousand VND per kilogram and a bag of vegetables for 15 thousand VND. Write an expression for the total cost and find it when \(x=2.5\).', r'Cô Hoa mua \(x\) kg cam giá 40 nghìn đồng mỗi ki-lô-gam và một túi rau giá 15 nghìn đồng. Viết biểu thức biểu thị tổng số tiền và tính số tiền khi \(x=2{,}5\).'),
  ('Let \\(x\\) be the number of kilograms of oranges.', 'Gọi \\(x\\) là số ki-lô-gam cam.'),
  [T(r'Oranges: \(40x\); total: \(40x+15\) (thousand VND).', r'Tiền cam: \(40x\); tổng: \(40x+15\) (nghìn đồng).'),
   T(r'Substituting 2.5 for \(x\): \(40\cdot 2.5+15=115\). Check: 2 kg cost 95 and 3 kg cost 135, so 115 is reasonable.', r'Thay \(x=2{,}5\): \(40\cdot 2{,}5+15=115\). Kiểm tra: 2 kg là 95, 3 kg là 135 nên 115 là hợp lí.')],
  T(r'115 thousand VND.', r'115 nghìn đồng.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Taxi fare', 'Tiền taxi'),
  T(r'A taxi charges 15 thousand VND for the first kilometer and 12 thousand VND for each further kilometer. Write an expression for the fare for \(x\) km (\(x\gt 1\)) and find the fare for 10 km.', r'Một hãng taxi tính 15 nghìn đồng cho ki-lô-mét đầu tiên và 12 nghìn đồng cho mỗi ki-lô-mét tiếp theo. Viết biểu thức biểu thị số tiền khi đi \(x\) km (\(x\gt 1\)) và tính số tiền khi đi 10 km.'),
  ('After the first km there are \\(x-1\\) km.', 'Sau ki-lô-mét đầu còn \\(x-1\\) km.'),
  [T(r'Fare: \(15+12(x-1)\) (thousand VND).', r'Số tiền: \(15+12(x-1)\) (nghìn đồng).'),
   T(r'At \(x=10\): \(15+12\cdot 9=123\).', r'Khi \(x=10\): \(15+12\cdot 9=123\).')],
  T(r'123 thousand VND.', r'123 nghìn đồng.'))

_SETS = sp_g7d.BANK(sp_g7d.L24_GROUPS, start=1, seeds=(7241, 7242, 7243))
practice = LEVEL_PRACTICE(sp_g7d.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting brackets around a negative value:</b> \(x^2\) at \(x=-3\) is \((-3)^2=9\), not \(-9\).', r'<b>Quên ngoặc khi thay số âm:</b> \(x^2\) tại \(x=-3\) là \((-3)^2=9\), không phải \(-9\).'),
 (r'<b>“Half of the sum of \(x\) and \(y\)”</b> is \(\dfrac{x+y}{2}\), not \(x+\dfrac{y}{2}\).', r'<b>“Nửa tổng của \(x\) và \(y\)”</b> là \(\dfrac{x+y}{2}\), không phải \(x+\dfrac{y}{2}\).'),
 (r'<b>\(2x\) means \(2\cdot x\)</b>: at \(x=5\), \(2x=10\), not 25.', r'<b>\(2x\) nghĩa là \(2\cdot x\)</b>: tại \(x=5\) thì \(2x=10\), không phải 25.')]
summary = [
 (r'Numerical expression: only numbers. Algebraic expression: contains variables.', r'Biểu thức số: chỉ gồm số. Biểu thức đại số: có chứa biến.'),
 (r'To evaluate: substitute the values (negative numbers in brackets) and follow the order of operations.', r'Tính giá trị: thay số (số âm đặt trong ngoặc) rồi làm theo thứ tự thực hiện phép tính.'),
 (r'Many real situations (cost, perimeter, fares) are described by algebraic expressions.', r'Nhiều tình huống thực tế (tiền hàng, chu vi, cước taxi) được mô tả bằng biểu thức đại số.'),
 (r'Key English: numerical / algebraic expression, variable, substitute, evaluate.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biểu thức số]], [[biểu thức đại số]], [[biến|biến số]], [[thay|thay vào]], [[tính giá trị]].')]
checks = [
 (r'I can tell numerical from algebraic expressions.', r'Em phân biệt được biểu thức số và biểu thức đại số.'),
 (r'I can write an algebraic expression from words.', r'Em viết được biểu thức đại số từ lời mô tả.'),
 (r'I can evaluate an algebraic expression.', r'Em tính được giá trị của biểu thức đại số.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Algebraic Expressions', title_vi='Biểu thức đại số', topic=TOPIC,
       folder='polynomials', file='algebraic-expressions', catalog_title_vi='Biểu thức đại số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Numerical and algebraic expressions; variables; writing expressions from words; evaluating expressions.', level='Basic', minutes=45,
       description_vi='Bài 24 – Biểu thức số, biểu thức đại số, biến; viết biểu thức từ lời; tính giá trị của biểu thức đại số.',
       tags_vi=['biểu thức đại số', 'giá trị biểu thức'],
       prerequisites=['g7-rational-04'], tags=['algebraic expression', 'evaluate'], order=240)
