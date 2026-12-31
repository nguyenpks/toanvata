# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-07 = Toán 6 KNTT, Bài 7: Thứ tự thực hiện các phép tính – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 7."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6

LID = 'g6-natural-07'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-expression', 'expression', 'biểu thức', CH, '5 + 3 · 2 is an expression.', ''),
])
load_vocab()
assert (1 + 2 * (5 * 3 - 2 ** 3)) * 7 == 105 and 14 * 3 + 9 * 2 == 60 and 80 - 4 * 5 ** 2 // 10 == 70 and 2 * 15 + 3 * 7 - 15 * 7 // 35 == 48
assert 36 // 4 * 3 + 2 * 5 == 37 and 200 - (4 * 15000 + 3 * 25000) // 1000 == 65

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Powers (Lesson 6)', 'Lũy thừa (Bài 6)'))
goals = [
 (r'evaluate expressions without brackets in the correct order;', r'tính giá trị [[biểu thức]] không có ngoặc theo đúng [[thứ tự thực hiện các phép tính]];'),
 (r'evaluate expressions with round, square and curly brackets;', r'tính giá trị biểu thức có [[dấu ngoặc]] tròn, vuông, nhọn;'),
 (r'write and evaluate an expression for a real-life situation.', r'viết và [[tính giá trị]] biểu thức cho một tình huống thực tế.')]
vocab = [
 (r'<b>expression</b>, <b>evaluate</b>, <b>order of operations</b>.', r'[[Biểu thức]], [[tính giá trị]], [[thứ tự thực hiện các phép tính]].'),
 (r'<b>brackets</b>: round \(( )\), square \([ ]\), curly \(\{ \}\).', r'[[Dấu ngoặc]]: ngoặc tròn \(( )\), ngoặc vuông \([ ]\), ngoặc nhọn \(\{ \}\).'),
 (r'<b>from left to right</b>, <b>innermost brackets first</b>.', r'Từ trái sang phải; tính trong ngoặc trong cùng trước.')]
phrases = [
 (r'<b>Powers first, then multiplication and division, then addition and subtraction.</b>', r'Lũy thừa trước, rồi đến nhân và chia, cuối cùng đến cộng và trừ.'),
 (r'<b>Work out the round brackets first, then the square brackets, then the curly brackets.</b>', r'Thực hiện trong ngoặc tròn trước, rồi ngoặc vuông, cuối cùng ngoặc nhọn.'),
 (r'<b>The total distance is \(14\cdot 3+9\cdot 2=60\) km.</b>', r'Tổng quãng đường là \(14\cdot 3+9\cdot 2=60\) km.')]
review = T(r'<b>Lessons 4–6.</b> The four operations and powers of natural numbers.', r'<b>Bài 4–6.</b> Bốn phép tính và lũy thừa của số tự nhiên.')

theory = '<h3>7.1 %s</h3>' % TI('Expressions without brackets', 'Biểu thức không có dấu ngoặc')
theory += BOX('blue', ('Order of operations', 'Thứ tự thực hiện các phép tính'),
  T(r'Only \(+\) and \(-\), or only \(\cdot\) and \(\div\): calculate <b>from left to right</b>: \(20-8+2=14\); \(36\div 4\cdot 3=27\).', r'Chỉ có cộng, trừ hoặc chỉ có nhân, chia: thực hiện <b>từ trái sang phải</b>: \(20-8+2=14\); \(36:4\cdot 3=27\).'),
  T(r'Several kinds of operations: <b>powers → multiplication and division → addition and subtraction</b>: \(80-4\cdot 5^2\div 10=80-4\cdot 25\div 10=80-10=70\).', r'Có nhiều loại phép tính: <b>lũy thừa → nhân và chia → cộng và trừ</b>: \(80-4\cdot 5^2:10=80-4\cdot 25:10=80-10=70\).'))
theory += '<h3>7.2 %s</h3>' % TI('Expressions with brackets', 'Biểu thức có dấu ngoặc')
theory += BOX('mint', ('Brackets', 'Dấu ngoặc'),
  T(r'Work from the innermost brackets outwards: \(( )\to[\ ]\to\{\ \}\). Inside each pair of brackets, use the order above.', r'Thực hiện từ trong ra ngoài: \(( )\to[\ ]\to\{\ \}\). Trong mỗi ngoặc, làm theo thứ tự ở trên.'),
  T(r'Example: \([1+2\cdot(5\cdot 3-2^3)]\cdot 7=[1+2\cdot(15-8)]\cdot 7=[1+14]\cdot 7=105\).', r'Ví dụ: \([1+2\cdot(5\cdot 3-2^3)]\cdot 7=[1+2\cdot(15-8)]\cdot 7=[1+14]\cdot 7=105\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('No brackets', 'Không có ngoặc'),
  T(r'Evaluate: a) \(36\div 4\cdot 3+2\cdot 5\); b) \(80-4\cdot 5^2\div 10\).', r'Tính: a) \(36:4\cdot 3+2\cdot 5\); b) \(80-4\cdot 5^2:10\).'),
  ('Powers, then multiplication and division from left to right.', 'Lũy thừa, rồi nhân chia từ trái sang phải.'),
  [T(r'a) \(9\cdot 3+10=27+10=37\).', r'a) \(9\cdot 3+10=27+10=37\).'),
   T(r'b) \(80-4\cdot 25\div 10=80-100\div 10=80-10=70\).', r'b) \(80-4\cdot 25:10=80-100:10=80-10=70\).')],
  T(r'37; 70.', r'37; 70.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('With brackets', 'Có ngoặc'),
  T(r'Evaluate \([1+2\cdot(5\cdot 3-2^3)]\cdot 7\).', r'Tính \([1+2\cdot(5\cdot 3-2^3)]\cdot 7\).'),
  ('Round brackets first.', 'Ngoặc tròn trước.'),
  [T(r'\(5\cdot 3-2^3=15-8=7\).', r'\(5\cdot 3-2^3=15-8=7\).'),
   T(r'\([1+2\cdot 7]\cdot 7=15\cdot 7=105\).', r'\([1+2\cdot 7]\cdot 7=15\cdot 7=105\).')],
  T(r'105.', r'105.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Curly brackets', 'Ngoặc nhọn'),
  T(r'Evaluate \(2\cdot\{50-[3\cdot(12-4)+2^2]\}\).', r'Tính \(2\cdot\{50-[3\cdot(12-4)+2^2]\}\).'),
  ('\\(( )\\to[\\ ]\\to\\{\\ \\}\\).', '\\(( )\\to[\\ ]\\to\\{\\ \\}\\).'),
  [T(r'\((12-4)=8\); \([3\cdot 8+4]=28\).', r'\((12-4)=8\); \([3\cdot 8+4]=28\).'),
   T(r'\(\{50-28\}=22\); \(2\cdot 22=44\).', r'\(\{50-28\}=22\); \(2\cdot 22=44\).')],
  T(r'44.', r'44.'))
assert 2 * (50 - (3 * (12 - 4) + 2 ** 2)) == 44
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Evaluating with letters', 'Thay chữ bằng số'),
  T(r'Evaluate \(2a+3b-\dfrac{ab}{35}\) when \(a=15\), \(b=7\).', r'Tính giá trị của biểu thức \(2a+3b-\dfrac{ab}{35}\) khi \(a=15\), \(b=7\).'),
  ('\\(\\dfrac{ab}{35}\\) means \\(ab\\div 35\\).', '\\(\\dfrac{ab}{35}\\) nghĩa là \\(ab:35\\).'),
  [T(r'\(2\cdot 15+3\cdot 7-15\cdot 7\div 35=30+21-105\div 35\).', r'\(2\cdot 15+3\cdot 7-15\cdot 7:35=30+21-105:35\).'),
   T(r'\(=30+21-3=48\).', r'\(=30+21-3=48\).')],
  T(r'48.', r'48.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A bike ride', 'Đạp xe'),
  T(r'A cyclist rides for 3 hours at 14 km/h and then for 2 hours at 9 km/h. a) Write an expression for the total distance and evaluate it. b) After the ride he buys 4 bottles of water at \(15\,000\) VND and 3 sandwiches at \(25\,000\) VND from his \(200\,000\) VND. How much is left?', r'Một người đi xe đạp trong 3 giờ với vận tốc 14 km/h, sau đó đi tiếp 2 giờ với vận tốc 9 km/h. a) Viết biểu thức tính tổng quãng đường và tính giá trị. b) Sau đó người ấy mua 4 chai nước giá \(15\,000\) đồng và 3 chiếc bánh mì giá \(25\,000\) đồng, trả bằng \(200\,000\) đồng. Còn lại bao nhiêu tiền?'),
  ('distance = speed · time.', 'quãng đường = vận tốc · thời gian.'),
  [T(r'a) \(14\cdot 3+9\cdot 2=42+18=60\) km.', r'a) \(14\cdot 3+9\cdot 2=42+18=60\) km.'),
   T(r'b) \(200\,000-(4\cdot 15\,000+3\cdot 25\,000)=200\,000-135\,000=65\,000\) VND.', r'b) \(200\,000-(4\cdot 15\,000+3\cdot 25\,000)=200\,000-135\,000=65\,000\) đồng.')],
  T(r'60 km; \(65\,000\) VND.', r'60 km; \(65\,000\) đồng.'))

_SETS = sp_g6.BANK(sp_g6.L7_GROUPS, start=1, seeds=(6071, 6072, 6073))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Adding before multiplying:</b> \(2+3\cdot 4=2+12=14\), not \(5\cdot 4=20\).', r'<b>Cộng trước khi nhân:</b> \(2+3\cdot 4=2+12=14\), không phải \(5\cdot 4=20\).'),
 (r'<b>Subtracting from the right:</b> \(20-8+2=12+2=14\), not \(20-10=10\).', r'<b>Trừ từ phải sang:</b> \(20-8+2=12+2=14\), không phải \(20-10=10\).'),
 (r'<b>Multiplying before the power:</b> \(3\cdot 2^2=3\cdot 4=12\), not \(6^2=36\).', r'<b>Nhân trước lũy thừa:</b> \(3\cdot 2^2=3\cdot 4=12\), không phải \(6^2=36\).')]
summary = [
 (r'No brackets: powers → multiplication and division → addition and subtraction (left to right).', r'Không có ngoặc: lũy thừa → nhân và chia → cộng và trừ (từ trái sang phải).'),
 (r'With brackets: \(( )\to[\ ]\to\{\ \}\).', r'Có ngoặc: \(( )\to[\ ]\to\{\ \}\).'),
 (r'Write one expression for a real problem, then evaluate it.', r'Với bài toán thực tế, viết một biểu thức rồi tính giá trị.'),
 (r'Key English: expression, evaluate, order of operations, brackets.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biểu thức]], [[tính giá trị]], [[thứ tự thực hiện các phép tính]], [[dấu ngoặc]].')]
checks = [
 (r'I can evaluate expressions without brackets.', r'Em tính được giá trị biểu thức không có ngoặc.'),
 (r'I can evaluate expressions with brackets.', r'Em tính được giá trị biểu thức có ngoặc.'),
 (r'I can write an expression for a real situation.', r'Em viết được biểu thức cho tình huống thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Order of Operations', title_vi='Thứ tự thực hiện các phép tính', topic=TOPIC,
       folder='natural-numbers', file='order-of-operations', catalog_title_vi='Thứ tự thực hiện các phép tính',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Order of operations in expressions with and without brackets; evaluating expressions; word problems.', level='Basic', minutes=45,
       description_vi='Bài 7 – Thứ tự thực hiện các phép tính trong biểu thức không có và có dấu ngoặc; bài toán thực tế.',
       tags_vi=['thứ tự thực hiện phép tính', 'biểu thức'], prerequisites=['g6-natural-06'], tags=['order of operations', 'expression'], order=70)
