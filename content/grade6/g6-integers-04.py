# -*- coding: utf-8 -*-
"""Nội dung bài g6-integers-04 = Toán 6 KNTT, Bài 16: Phép nhân số nguyên – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 3 – Lesson 16."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from fig_g7 import TBL
import sp_g6b

LID = 'g6-integers-04'
CH = 'Số nguyên'
TOPIC = ('Integers', CH)
ensure_vocab([
 ('g6-sign', 'sign (of a number)', 'dấu (của số)', CH, 'The sign of −5 is negative.', ''),
])
load_vocab()
assert (-18) * 7 == -126 and 5 * (-12) == -60 and (-25) * (-17) * 4 == 1700 and 4 * (1930 + 2019) + 4 * (-2019) == 7720 and (-3) * (-17) + 3 * (120 - 17) == 360
assert 6 * (-35000) + 3 * 120000 == 150000

F_SIGN = TBL(['\\(\\times\\)', '\\(+\\)', '\\(-\\)'], [['\\(+\\)', '\\(+\\)', '\\(-\\)'], ['\\(-\\)', '\\(-\\)', '\\(+\\)']], ('Sign of a product', 'Dấu của tích'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Adding and subtracting integers (Lesson 14)', 'Cộng, trừ số nguyên (Bài 14)'))
goals = [
 (r'multiply two integers and decide the sign of a product;', r'nhân hai số nguyên; xác định [[dấu|dấu (của số)]] của tích;'),
 (r'use the properties of multiplication to calculate quickly;', r'vận dụng tính chất của phép nhân để tính nhanh;'),
 (r'solve real problems: scores, depths, temperatures, profit and loss.', r'giải bài toán thực tế: điểm số, độ sâu, nhiệt độ, lãi lỗ.')]
vocab = [
 (r'<b>factor</b>, <b>product</b>, <b>sign</b>.', r'[[Thừa số]], [[tích|tích (của phép nhân)]], [[dấu|dấu (của số)]].'),
 (r'<b>same signs</b> → positive product; <b>different signs</b> → negative product.', r'[[Cùng dấu]] → tích dương; [[khác dấu]] → tích âm.'),
 (r'\(6\cdot(-8)\): “six times negative eight”.', r'\(6\cdot(-8)\): đọc là “sáu nhân âm tám”.')]
phrases = [
 (r'<b>The product of two integers with different signs is negative.</b>', r'Tích của hai số nguyên khác dấu là số nguyên âm.'),
 (r'<b>A product with an even number of negative factors is positive.</b>', r'Tích có một số chẵn thừa số âm thì mang dấu dương.'),
 (r'<b>Which factors can we group together?</b>', r'Những thừa số nào có thể nhóm với nhau?')]
review = T(r'<b>Lesson 5.</b> Properties of multiplication of natural numbers; \(a(b+c)=ab+ac\).', r'<b>Bài 5.</b> Tính chất của phép nhân số tự nhiên; \(a(b+c)=ab+ac\).')

theory = '<h3>16.1 %s</h3>' % TI('Multiplying two integers', 'Nhân hai số nguyên')
theory += BOX('blue', ('Sign rules', 'Quy tắc dấu'),
  T(r'<b>Different signs:</b> multiply the numbers without signs and put “−” in front: \((-18)\cdot 7=-(18\cdot 7)=-126\).', r'<b>Khác dấu:</b> nhân hai phần số tự nhiên rồi đặt dấu “−” trước kết quả: \((-18)\cdot 7=-(18\cdot 7)=-126\).'),
  T(r'<b>Same signs:</b> multiply the numbers without signs; the product is positive: \((-6)\cdot(-5)=30\).', r'<b>Cùng dấu:</b> nhân hai phần số tự nhiên; tích là số dương: \((-6)\cdot(-5)=30\).'), F_SIGN,
  T(r'\(a\cdot 0=0\). A product of several non-zero factors is positive if the number of negative factors is even, negative if it is odd.', r'\(a\cdot 0=0\). Tích của nhiều thừa số khác 0 mang dấu dương nếu số thừa số âm là chẵn, mang dấu âm nếu số thừa số âm là lẻ.'))
theory += '<h3>16.2 %s</h3>' % TI('Properties', 'Tính chất của phép nhân')
theory += BOX('mint', ('Properties', 'Tính chất'),
  T(r'Commutative \(ab=ba\); associative \((ab)c=a(bc)\); \(a\cdot 1=a\); \(a\cdot(-1)=-a\); distributive \(a(b+c)=ab+ac\), \(a(b-c)=ab-ac\).', r'Giao hoán \(ab=ba\); kết hợp \((ab)c=a(bc)\); \(a\cdot 1=a\); \(a\cdot(-1)=-a\); phân phối \(a(b+c)=ab+ac\), \(a(b-c)=ab-ac\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Products', 'Tính tích'),
  T(r'Calculate: a) \((-18)\cdot 7\); b) \((-12)\cdot(-15)\); c) \(0\cdot(-2025)\).', r'Tính: a) \((-18)\cdot 7\); b) \((-12)\cdot(-15)\); c) \(0\cdot(-2025)\).'),
  ('Decide the sign first.', 'Xác định dấu trước.'),
  [T(r'a) Different signs: \(-126\). b) Same signs: \(180\).', r'a) Khác dấu: \(-126\). b) Cùng dấu: \(180\).'),
   T(r'c) Any number times 0 is 0.', r'c) Mọi số nhân với 0 đều bằng 0.')],
  T(r'\(-126\); \(180\); \(0\).', r'\(-126\); \(180\); \(0\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Sign of a product', 'Dấu của tích'),
  T(r'A product has six non-zero integer factors: four are negative, two are positive. a) Is the product positive or negative? b) If exactly one factor changes sign, what happens?', r'Một tích có sáu thừa số nguyên khác 0: bốn thừa số âm, hai thừa số dương. a) Tích mang dấu gì? b) Nếu đổi dấu đúng một thừa số thì dấu của tích thay đổi thế nào?'),
  ('Count the negative factors.', 'Đếm số thừa số âm.'),
  [T(r'a) Four negative factors (even): positive.', r'a) Bốn thừa số âm (số chẵn): tích dương.'),
   T(r'b) Then there are 3 or 5 negative factors (odd): the product becomes negative.', r'b) Khi đó có 3 hoặc 5 thừa số âm (số lẻ): tích đổi thành âm.')],
  T(r'Positive; it becomes negative.', r'Dương; tích đổi dấu thành âm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Calculate quickly', 'Tính nhanh'),
  T(r'Calculate quickly: a) \((-25)\cdot(-17)\cdot 4\); b) \(4\cdot(1930+2019)+4\cdot(-2019)\); c) \((-3)\cdot(-17)+3\cdot(120-17)\).', r'Tính nhanh: a) \((-25)\cdot(-17)\cdot 4\); b) \(4\cdot(1930+2019)+4\cdot(-2019)\); c) \((-3)\cdot(-17)+3\cdot(120-17)\).'),
  ('Group \\((-25)\\cdot 4\\); use the distributive property.', 'Nhóm \\((-25)\\cdot 4\\); dùng tính chất phân phối.'),
  [T(r'a) \([(-25)\cdot 4]\cdot(-17)=(-100)\cdot(-17)=1700\).', r'a) \([(-25)\cdot 4]\cdot(-17)=(-100)\cdot(-17)=1700\).'),
   T(r'b) \(4\cdot(1930+2019-2019)=4\cdot 1930=7720\). c) \(3\cdot 17+3\cdot(120-17)=3\cdot(17+120-17)=360\).', r'b) \(4\cdot(1930+2019-2019)=4\cdot 1930=7720\). c) \(3\cdot 17+3\cdot(120-17)=3\cdot(17+120-17)=360\).')],
  T(r'1700; 7720; 360.', r'1700; 7720; 360.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Going down', 'Lặn xuống'),
  T(r'A submarine descends 12 m each minute for 5 minutes. A game deducts 8 points for each wrong answer and Minh gives 6 wrong answers. Write each change as a product of integers.', r'Một tàu ngầm lặn xuống 12 m mỗi phút trong 5 phút. Một trò chơi trừ 8 điểm cho mỗi câu sai, Minh trả lời sai 6 câu. Viết mỗi sự thay đổi dưới dạng tích các số nguyên.'),
  ('A descent or a deduction is negative.', 'Lặn xuống, bị trừ điểm: dùng số âm.'),
  [T(r'Change in depth: \(5\cdot(-12)=-60\) m.', r'Thay đổi độ cao: \(5\cdot(-12)=-60\) m.'),
   T(r'Change in Minh’s score: \(6\cdot(-8)=-48\) points.', r'Thay đổi điểm của Minh: \(6\cdot(-8)=-48\) điểm.')],
  T(r'\(-60\) m; \(-48\) points.', r'\(-60\) m; \(-48\) điểm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('The club’s money', 'Quỹ câu lạc bộ'),
  T(r'On Monday each of 6 groups of a school club spent \(35\,000\) VND on materials. On Tuesday the club received \(120\,000\) VND from each of 3 sponsors. a) Write one multiplication for each day. b) Find the overall change after the two days.', r'Thứ Hai, mỗi nhóm trong 6 nhóm của câu lạc bộ chi \(35\,000\) đồng mua vật liệu. Thứ Ba, câu lạc bộ nhận \(120\,000\) đồng từ mỗi nhà tài trợ trong 3 nhà tài trợ. a) Viết một phép nhân cho mỗi ngày. b) Tìm tổng thay đổi sau hai ngày.'),
  ('Spending: negative; receiving: positive.', 'Chi: âm; nhận: dương.'),
  [T(r'a) Monday: \(6\cdot(-35\,000)=-210\,000\); Tuesday: \(3\cdot 120\,000=360\,000\).', r'a) Thứ Hai: \(6\cdot(-35\,000)=-210\,000\); Thứ Ba: \(3\cdot 120\,000=360\,000\).'),
   T(r'b) \(-210\,000+360\,000=150\,000\) VND (an increase).', r'b) \(-210\,000+360\,000=150\,000\) đồng (tăng).')],
  T(r'\(150\,000\) VND.', r'\(150\,000\) đồng.'))

_SETS = sp_g6b.BANK(sp_g6b.L16_GROUPS, start=1, seeds=(6161, 6162, 6163))
practice = LEVEL_PRACTICE(sp_g6b.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Same sign rule for addition used in multiplication:</b> \((-3)\cdot(-4)=12\), not \(-12\).', r'<b>Nhầm quy tắc cộng với quy tắc nhân:</b> \((-3)\cdot(-4)=12\), không phải \(-12\).'),
 (r'<b>Counting all factors instead of negative ones:</b> only the number of negative factors decides the sign.', r'<b>Đếm tất cả thừa số thay vì thừa số âm:</b> chỉ số thừa số âm quyết định dấu của tích.'),
 (r'<b>Forgetting brackets:</b> write \(6\cdot(-8)\), not \(6\cdot -8\).', r'<b>Quên dấu ngoặc:</b> viết \(6\cdot(-8)\), không viết \(6\cdot -8\).')]
summary = [
 (r'Same signs → positive product; different signs → negative product; \(a\cdot 0=0\).', r'Cùng dấu → tích dương; khác dấu → tích âm; \(a\cdot 0=0\).'),
 (r'Even number of negative factors → positive; odd → negative.', r'Số thừa số âm chẵn → tích dương; lẻ → tích âm.'),
 (r'Commutative, associative, distributive properties still hold in \(\mathbb{Z}\).', r'Các tính chất giao hoán, kết hợp, phân phối vẫn đúng trong \(\mathbb{Z}\).'),
 (r'Key English: factor, product, sign, same signs, different signs.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[thừa số]], [[tích|tích (của phép nhân)]], [[dấu|dấu (của số)]], [[cùng dấu]], [[khác dấu]].')]
checks = [
 (r'I can multiply integers.', r'Em nhân được hai số nguyên.'),
 (r'I can decide the sign of a product.', r'Em xác định được dấu của một tích.'),
 (r'I can use multiplication of integers in real problems.', r'Em vận dụng được phép nhân số nguyên vào bài toán thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Multiplication of Integers', title_vi='Phép nhân số nguyên', topic=TOPIC,
       folder='integers', file='multiply-integers', catalog_title_vi='Phép nhân số nguyên',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Multiplying integers; sign rules; properties of multiplication; real problems.', level='Basic', minutes=90,
       description_vi='Bài 16 – Nhân hai số nguyên, quy tắc dấu, tính chất của phép nhân; bài toán thực tế.',
       tags_vi=['nhân số nguyên'], prerequisites=['g6-integers-03'], tags=['multiply integers'], order=160)
