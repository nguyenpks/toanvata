# -*- coding: utf-8 -*-
"""Nội dung bài g7-proportion-02 = Toán 7 KNTT, Bài 21: Tính chất của dãy tỉ số bằng nhau – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 6 – Lesson 21 (tr. 76–77)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c

LID = 'g7-proportion-02'
CH = 'Tỉ lệ thức và đại lượng tỉ lệ'
TOPIC = ('Proportions and Proportional Quantities', CH)
ensure_vocab([
 ('g7-seq-ratio', 'sequence of equivalent ratios', 'dãy tỉ số bằng nhau', CH, 'x/2 = y/3 = z/4 is a sequence of equivalent ratios.', ''),
 ('g7-prop-to', 'proportional to', 'tỉ lệ với', CH, 'x, y, z are proportional to 2, 3, 4.', ''),
])
load_vocab()
# kiểm tra số liệu các ví dụ
assert 44 // (4 + 7) == 4 and (4 * 4, 7 * 4) == (16, 28)
assert -12 // (3 - 5) == 6 and (3 * 6, 5 * 6) == (18, 30) and 18 - 30 == -12
assert 45 // (2 + 3 + 4) == 5 and (10, 15, 20) == (2 * 5, 3 * 5, 4 * 5)
assert 180 // (2 + 3 + 4) == 20 and (40, 60, 80) == (2 * 20, 3 * 20, 4 * 20)

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 20', 'Bài 20'))
goals = [
 (r'state and use the properties of a sequence of equivalent ratios;', r'phát biểu và vận dụng được tính chất của [[dãy tỉ số bằng nhau]];'),
 (r'find two or three numbers when their sum or difference and their ratios are known;', r'tìm được hai, ba số khi biết tổng hoặc hiệu và tỉ số của chúng;'),
 (r'solve problems with quantities “proportional to” given numbers.', r'giải được bài toán chia theo tỉ lệ (các số [[tỉ lệ với]] các số cho trước).')]
vocab = [
 (r'<b>sequence of equivalent ratios</b> \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}\).', r'[[Dãy tỉ số bằng nhau]] \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}\).'),
 (r'\(x, y, z\) are <b>proportional to</b> \(a, b, c\): \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}\), or \(x:y:z=a:b:c\).', r'\(x, y, z\) [[tỉ lệ với]] \(a, b, c\): \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}\), hay \(x:y:z=a:b:c\).'),
 (r'<b>respectively</b> – in the same order.', r'[[Lần lượt]] – theo đúng thứ tự.')]
phrases = [
 (r'<b>By the property of equivalent ratios, …</b>', r'Theo tính chất của dãy tỉ số bằng nhau, …'),
 (r'<b>The shares are proportional to 2, 3 and 4.</b>', r'Các phần tỉ lệ với 2, 3, 4.'),
 (r'<b>The angles are 40°, 60° and 80° respectively.</b>', r'Các góc lần lượt là 40°, 60°, 80°.')]
review = T(r'<b>Lesson 20.</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) if and only if \(ad=bc\).', r'<b>Bài 20.</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) khi và chỉ khi \(ad=bc\).')

theory = '<h3>21.1 %s</h3>' % TI('Property of equivalent ratios', 'Tính chất của dãy tỉ số bằng nhau')
theory += BOX('blue', ('Two ratios', 'Hai tỉ số'),
  T(r'If \(\dfrac{a}{b}=\dfrac{c}{d}\) then \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{a+c}{b+d}=\dfrac{a-c}{b-d}\) (the denominators are not zero).', r'Từ \(\dfrac{a}{b}=\dfrac{c}{d}\) suy ra \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{a+c}{b+d}=\dfrac{a-c}{b-d}\) (các mẫu khác 0).'),
  T(r'Why? Let \(\dfrac{a}{b}=\dfrac{c}{d}=k\). Then \(a=kb\), \(c=kd\), so \(a+c=k(b+d)\) and \(a-c=k(b-d)\).', r'Vì sao? Đặt \(\dfrac{a}{b}=\dfrac{c}{d}=k\). Khi đó \(a=kb\), \(c=kd\) nên \(a+c=k(b+d)\), \(a-c=k(b-d)\).'))
theory += BOX('mint', ('Three ratios', 'Ba tỉ số'),
  T(r'If \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}\) then \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}=\dfrac{a+c+e}{b+d+f}=\dfrac{a-c+e}{b-d+f}\) (the denominators are not zero).', r'Từ \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}\) suy ra \(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}=\dfrac{a+c+e}{b+d+f}=\dfrac{a-c+e}{b-d+f}\) (các mẫu khác 0).'),
  T(r'Rule: do the <b>same operations</b> on the numerators and on the denominators.', r'Quy tắc: làm <b>cùng các phép tính</b> với các tử và với các mẫu.'))
theory += '<h3>21.2 %s</h3>' % TI('Proportional to given numbers', 'Các số tỉ lệ với các số cho trước')
theory += BOX('yellow', ('Meaning', 'Ý nghĩa'),
  T(r'“\(x, y, z\) are proportional to \(a, b, c\)” means \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}\), also written \(x:y:z=a:b:c\).', r'“\(x, y, z\) tỉ lệ với \(a, b, c\)” nghĩa là \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}\), còn viết \(x:y:z=a:b:c\).'),
  T(r'To divide a total in the ratio \(a:b:c\): one part \(=\dfrac{\text{total}}{a+b+c}\); then multiply by \(a, b, c\).', r'Chia một tổng theo tỉ lệ \(a:b:c\): mỗi phần \(=\dfrac{\text{tổng}}{a+b+c}\); rồi nhân với \(a, b, c\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Sum and ratio', 'Biết tổng và tỉ số'),
  T(r'Find \(x\) and \(y\), given \(\dfrac{x}{4}=\dfrac{y}{7}\) and \(x+y=44\).', r'Tìm \(x, y\), biết \(\dfrac{x}{4}=\dfrac{y}{7}\) và \(x+y=44\).'),
  ('Add numerators and denominators.', 'Cộng các tử, cộng các mẫu.'),
  [T(r'\(\dfrac{x}{4}=\dfrac{y}{7}=\dfrac{x+y}{4+7}=\dfrac{44}{11}=4\).', r'\(\dfrac{x}{4}=\dfrac{y}{7}=\dfrac{x+y}{4+7}=\dfrac{44}{11}=4\).'),
   T(r'\(x=4\cdot 4=16\), \(y=7\cdot 4=28\). Check: \(16+28=44\).', r'\(x=4\cdot 4=16\), \(y=7\cdot 4=28\). Thử lại: \(16+28=44\).')],
  T(r'\(x=16\), \(y=28\).', r'\(x=16\), \(y=28\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Difference and ratio', 'Biết hiệu và tỉ số'),
  T(r'Find \(x\) and \(y\), given \(\dfrac{x}{3}=\dfrac{y}{5}\) and \(x-y=-12\).', r'Tìm \(x, y\), biết \(\dfrac{x}{3}=\dfrac{y}{5}\) và \(x-y=-12\).'),
  ('Subtract numerators and denominators.', 'Trừ các tử, trừ các mẫu.'),
  [T(r'\(\dfrac{x}{3}=\dfrac{y}{5}=\dfrac{x-y}{3-5}=\dfrac{-12}{-2}=6\), so \(x=18\), \(y=30\).', r'\(\dfrac{x}{3}=\dfrac{y}{5}=\dfrac{x-y}{3-5}=\dfrac{-12}{-2}=6\) nên \(x=18\), \(y=30\).')],
  T(r'\(x=18\), \(y=30\).', r'\(x=18\), \(y=30\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Sharing a profit', 'Chia tiền lãi'),
  T(r'Three partners share a profit of 45 million VND in the ratio \(2:3:4\). How much does each get?', r'Ba người góp vốn chia 45 triệu đồng tiền lãi theo tỉ lệ \(2:3:4\). Mỗi người nhận bao nhiêu?'),
  ('Let the shares be \\(x, y, z\\).', 'Gọi số tiền ba người nhận là \\(x, y, z\\).'),
  [T(r'\(\dfrac{x}{2}=\dfrac{y}{3}=\dfrac{z}{4}=\dfrac{x+y+z}{2+3+4}=\dfrac{45}{9}=5\).', r'\(\dfrac{x}{2}=\dfrac{y}{3}=\dfrac{z}{4}=\dfrac{x+y+z}{2+3+4}=\dfrac{45}{9}=5\).'),
   T(r'\(x=10\), \(y=15\), \(z=20\) (million VND).', r'\(x=10\), \(y=15\), \(z=20\) (triệu đồng).')],
  T(r'10, 15 and 20 million VND respectively.', r'Lần lượt 10, 15, 20 triệu đồng.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Angles of a triangle', 'Các góc của tam giác'),
  T(r'The angles of a triangle \(ABC\) are proportional to 2, 3 and 4. Find the angles.', r'Các góc của tam giác \(ABC\) tỉ lệ với 2, 3, 4. Tính các góc của tam giác.'),
  ('The angle sum of a triangle is \\(180^{\\circ}\\) (Lesson 9).', 'Tổng ba góc của tam giác bằng \\(180^{\\circ}\\) (Bài 9).'),
  [T(r'\(\dfrac{\widehat{A}}{2}=\dfrac{\widehat{B}}{3}=\dfrac{\widehat{C}}{4}=\dfrac{180^{\circ}}{9}=20^{\circ}\).', r'\(\dfrac{\widehat{A}}{2}=\dfrac{\widehat{B}}{3}=\dfrac{\widehat{C}}{4}=\dfrac{180^{\circ}}{9}=20^{\circ}\).'),
   T(r'\(\widehat{A}=40^{\circ}\), \(\widehat{B}=60^{\circ}\), \(\widehat{C}=80^{\circ}\).', r'\(\widehat{A}=40^{\circ}\), \(\widehat{B}=60^{\circ}\), \(\widehat{C}=80^{\circ}\).')],
  T(r'\(40^{\circ}, 60^{\circ}, 80^{\circ}\).', r'\(40^{\circ}, 60^{\circ}, 80^{\circ}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Planting trees', 'Trồng cây'),
  T(r'Classes 7A, 7B, 7C plant trees in numbers proportional to 4, 5 and 6. Class 7C plants 12 trees more than class 7A. How many trees does each class plant?', r'Ba lớp 7A, 7B, 7C trồng số cây tỉ lệ với 4, 5, 6. Lớp 7C trồng nhiều hơn lớp 7A 12 cây. Mỗi lớp trồng bao nhiêu cây?'),
  ('Use \\(z-x=12\\).', 'Dùng \\(z-x=12\\).'),
  [T(r'\(\dfrac{x}{4}=\dfrac{y}{5}=\dfrac{z}{6}=\dfrac{z-x}{6-4}=\dfrac{12}{2}=6\).', r'\(\dfrac{x}{4}=\dfrac{y}{5}=\dfrac{z}{6}=\dfrac{z-x}{6-4}=\dfrac{12}{2}=6\).'),
   T(r'\(x=24\), \(y=30\), \(z=36\) trees.', r'\(x=24\), \(y=30\), \(z=36\) cây.')],
  T(r'24, 30 and 36 trees.', r'24, 30, 36 cây.'))
assert (24, 30, 36) == (4 * 6, 5 * 6, 6 * 6) and 36 - 24 == 12

_SETS = sp_g7c.BANK(sp_g7c.L21_GROUPS, start=1, seeds=(7211, 7212, 7213))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Different operations on top and bottom:</b> \(\dfrac{x+y}{a-b}\) is wrong; numerators and denominators get the same signs.', r'<b>Làm khác phép tính ở tử và mẫu:</b> \(\dfrac{x+y}{a-b}\) là sai; tử và mẫu phải cùng dấu phép tính.'),
 (r'<b>Multiplying instead of adding:</b> \(\dfrac{x}{3}=\dfrac{y}{4}\) does not give \(\dfrac{x}{3}=\dfrac{x\cdot y}{3\cdot 4}\).', r'<b>Nhân thay vì cộng:</b> từ \(\dfrac{x}{3}=\dfrac{y}{4}\) không suy ra \(\dfrac{x}{3}=\dfrac{x\cdot y}{3\cdot 4}\).'),
 (r'<b>Forgetting the last step:</b> the common value \(k\) is not the answer; compute \(x=ak\), \(y=bk\), ….', r'<b>Quên bước cuối:</b> giá trị chung \(k\) chưa phải đáp số; phải tính \(x=ak\), \(y=bk\), ….')]
summary = [
 (r'\(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}=\dfrac{a+c+e}{b+d+f}=\dfrac{a-c+e}{b-d+f}\).', r'\(\dfrac{a}{b}=\dfrac{c}{d}=\dfrac{e}{f}=\dfrac{a+c+e}{b+d+f}=\dfrac{a-c+e}{b-d+f}\).'),
 (r'\(x, y, z\) proportional to \(a, b, c\): \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}\).', r'\(x, y, z\) tỉ lệ với \(a, b, c\): \(\dfrac{x}{a}=\dfrac{y}{b}=\dfrac{z}{c}\).'),
 (r'Find the common value, then each number; check with the given condition.', r'Tìm giá trị chung, rồi tính từng số; thử lại với điều kiện đề bài.'),
 (r'Key English: sequence of equivalent ratios, proportional to, respectively.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[dãy tỉ số bằng nhau]], [[tỉ lệ với]], [[lần lượt]].')]
checks = [
 (r'I can use the property of equivalent ratios.', r'Em vận dụng được tính chất của dãy tỉ số bằng nhau.'),
 (r'I can find numbers knowing their sum or difference and their ratios.', r'Em tìm được các số khi biết tổng hoặc hiệu và tỉ số.'),
 (r'I can divide a quantity in a given ratio.', r'Em chia được một đại lượng theo tỉ lệ cho trước.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Sequences of Equivalent Ratios', title_vi='Tính chất của dãy tỉ số bằng nhau', topic=TOPIC,
       folder='proportions', file='equivalent-ratios', catalog_title_vi='Tính chất của dãy tỉ số bằng nhau',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Properties of a sequence of equivalent ratios; finding numbers from their sum or difference; dividing in a given ratio.', level='Basic', minutes=45,
       description_vi='Bài 21 – Tính chất dãy tỉ số bằng nhau; tìm các số biết tổng, hiệu và tỉ số; chia theo tỉ lệ.',
       tags_vi=['dãy tỉ số bằng nhau', 'chia tỉ lệ'],
       prerequisites=['g7-proportion-01'], tags=['equivalent ratios', 'proportional to'], order=210)
