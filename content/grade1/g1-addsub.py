# -*- coding: utf-8 -*-
"""Toán 1 KNTT – Chủ đề 3. Phép cộng, phép trừ trong phạm vi 10 (Bài 10–13)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_kid import *

TOPIC = ('Phép cộng, phép trừ trong phạm vi 10', 'Adding and subtracting to 10'); F = 'add-subtract-10/'
AD = lambda k, a, b, q=None: dict(k=k, a=a, b=b, q=list(q or ('Gộp %s và %s.' % (nv(a, k), nv(b, k)), 'Put %s and %s together.' % (ne(a, k), ne(b, k)))))
SB = lambda k, a, b, q: dict(k=k, a=a, b=b, q=list(q))
EQ = ('Ghép phép tính với kết quả đúng.', 'Match each problem with its answer.')
def mt(*e): return [[EX(x), str(eval(x))] for x in e]

begin('g1-addsub-01')
kid_lesson('g1-addsub-01', 10, ('Phép cộng trong phạm vi 10', 'Addition to 10'), TOPIC, F + 'addition-10',
  ('Em gộp hai nhóm và viết được phép cộng.', 'You can put groups together and add.'), [
  ST('warm', FLASH(C_BOND(5, 3), C_BOND(6, 4))),
  ST('see', dict(t='add', r=[AD('tangerine', 3, 2), AD('duck', 4, 2, ('Có 4 con vịt. Thêm 2 con nữa.', 'There are 4 ducks. 2 more come.')), AD('cupcake', 5, 3), AD('egg', 4, 0, ('Khay xanh có 4 quả trứng. Khay cam có 0 quả.', 'The blue tray has 4 eggs. The orange tray has 0.'))])),
  ST('name', SL((('Gộp lại thì làm phép cộng. Dấu + đọc là “cộng”.', 'We add to put together. Read + as “plus”.'), COL(TWO('strawberry', 3, 2), EX('3 + 2 = [5]'))), (('3 cộng 2 bằng 5.', '3 plus 2 equals 5.'), COL(TEN(3, 2), EX('3 + 2 = [5]'))), (('Đổi chỗ hai số, kết quả không đổi.', 'Switch the numbers. The answer is the same.'), COL(TEN(2, 3), EX('2 + 3 = [5]'))), (('Số nào cộng với 0 cũng bằng chính nó.', 'Any number plus 0 stays the same.'), EX('4 + 0 = [4]'))),
     SL((('Nam có 4 quả bóng.', 'Nam has 4 balls.'), WHO('boy', MAT('soccer-ball', 4, c=3))), (('Mai cho Nam thêm 1 quả.', 'Mai gives Nam 1 more.'), COL(WHO('boy', MAT('soccer-ball', 4, c=3)), WHO('girl', MAT('soccer-ball', 1, m='b')))), (('Nam có tất cả 5 quả bóng.', 'Nam has 5 balls in all.'), COL(WHO('boy', MAT('soccer-ball', 5, c=3)), EX('4 + 1 = [5]'))))),
  ST('play', dict(t='make', k='mango', lo=5, hi=10, times=4, plus=1)),
  ST('test', TEST([q_add(3, 6), q_addx(3, 6), q_addpic(4, 7), q_add(6, 9), q_addx(6, 10), q_addstory(5, 9)])),
  ST('home', HOME(('Gộp hai nhóm thìa rồi nói phép cộng.', 'Put two groups of spoons together. Say the sum.'), COL(TWO('spoon', 3, 2), EX('3 + 2 = [5]'))))],
  'Bài 10 – Ý nghĩa gộp lại, thêm vào của phép cộng; cộng trong phạm vi 10; cộng với 0.', ['phép cộng', 'cộng trong phạm vi 10'], minutes=15, prereq=['g1-numbers-05'])

begin('g1-addsub-02')
kid_lesson('g1-addsub-02', 11, ('Phép trừ trong phạm vi 10', 'Subtraction to 10'), TOPIC, F + 'subtraction-10',
  ('Em bớt đi một nhóm và viết được phép trừ.', 'You can take away and subtract.'), [
  ST('warm', FLASH(C_ADD(3, 2), C_BOND(7, 5))),
  ST('see', dict(t='sub', r=[SB('balloon', 5, 2, ('Có 5 quả bóng bay. 2 quả bay mất.', 'There are 5 balloons. 2 fly away.')), SB('cookie', 6, 1, ('Có 6 cái bánh. Em ăn 1 cái.', 'There are 6 cookies. You eat 1.')), SB('candy', 3, 3, ('Có 3 cái kẹo. Em cho bạn cả 3 cái.', 'There are 3 candies. You give away all 3.')), SB('star', 4, 0, ('Có 4 ngôi sao. Em không bớt ngôi sao nào.', 'There are 4 stars. Take none away.'))])),
  ST('name', SL((('Bớt đi thì làm phép trừ. Dấu − đọc là “trừ”.', 'We subtract to take away. Read − as “minus”.'), COL(MAT('red-apple', 5, x=2), EX('5 - 2 = [3]'))), (('5 trừ 2 bằng 3.', '5 minus 2 equals 3.'), COL(BOND(5, 2, 3), EX('5 - 2 = [3]'))), (('Bớt hết thì còn 0.', 'Take all away. 0 is left.'), COL(MAT('candy', 3, x=3), EX('3 - 3 = [0]'))), (('Trừ đi 0 thì số không đổi.', 'Minus 0 stays the same.'), COL(MAT('star', 4), EX('4 - 0 = [4]')))),
     SL((('Lan có 6 quả dâu.', 'Lan has 6 strawberries.'), WHO('girl', MAT('strawberry', 6, c=3))), (('Lan ăn 2 quả.', 'Lan eats 2.'), WHO('girl', MAT('strawberry', 6, c=3, x=2))), (('Lan còn 4 quả dâu.', 'Lan has 4 strawberries left.'), COL(WHO('girl', MAT('strawberry', 4, c=3)), EX('6 - 2 = [4]'))))),
  ST('play', dict(t='match', q=['Ghép hình với phép trừ đúng.', 'Match each picture with its subtraction.'], n=3, sets=[[[SET('tangerine', a, x=b), EX('%d - %d' % (a, b))] for a, b in ((3, 1), (5, 2), (6, 4))], [[SET('tropical-fish', a, x=b), EX('%d - %d' % (a, b))] for a, b in ((4, 1), (6, 3), (5, 4))]])),
  ST('test', TEST([q_sub(3, 6), q_subx(3, 6), q_subpic(4, 8), q_sub(6, 10), q_subx(6, 10), q_substory(5, 9)])),
  ST('home', HOME(('Đặt 6 hạt lạc. Bớt vài hạt rồi nói phép trừ.', 'Put out 6 peanuts. Take some away. Say it.'), COL(MAT('star', 6, x=2), EX('6 - 2 = [4]'))))],
  'Bài 11 – Ý nghĩa bớt đi, tách ra của phép trừ; trừ trong phạm vi 10; trừ với 0.', ['phép trừ', 'trừ trong phạm vi 10'], minutes=15, prereq=['g1-addsub-01'])

begin('g1-addsub-03')
kid_lesson('g1-addsub-03', 12, ('Bảng cộng, bảng trừ trong phạm vi 10', 'Addition and subtraction facts to 10'), TOPIC, F + 'facts-10',
  ('Em nhớ dần bảng cộng, bảng trừ trong phạm vi 10.', 'You are learning your facts to 10.'), [
  ST('warm', FLASH(C_ADD(4, 2), C_SUB(5, 2))),
  ST('see', SL((('Các phép cộng bằng 5.', 'Sums that make 5.'), ROW(COL(TEN(1, 4), TEN(2, 3), TEN(3, 2), TEN(4, 1), g=8), COL(EX('1 + 4'), EX('2 + 3'), EX('3 + 2'), EX('4 + 1'), g=34))), (('Một hình, hai phép cộng.', 'One picture, two sums.'), COL(TWO('mango', 4, 3), EX('4 + 3 = [7]'), EX('3 + 4 = [7]'))), (('Từ 7 bớt 3 còn 4. Từ 7 bớt 4 còn 3.', '7 minus 3 is 4. 7 minus 4 is 3.'), COL(BOND(7, 4, 3), EX('7 - 3 = [4]'), EX('7 - 4 = [3]'))), (('Các cặp số có tổng bằng 10.', 'Pairs that make 10.'), COL(TEN(7, 3), EX('9 + 1'), EX('8 + 2'), EX('7 + 3'), EX('6 + 4'), EX('5 + 5'), g=6)))),
  ST('name', WORDS((EX('3 + 2'), 'phép cộng', 'addition'), (EX('5 - 2'), 'phép trừ', 'subtraction'), (EX('3 [=] 3'), 'bằng', 'equals'), n=3)),
  ST('play', dict(t='match', q=list(EQ), n=3, sets=[mt('2 + 2', '3 + 3', '4 + 5'), mt('7 - 2', '9 - 1', '6 - 4'), mt('8 + 2', '10 - 3', '5 - 5')]), dict(t='make', k='star', lo=10, hi=10, times=2, plus=1)),
  ST('test', TEST([q_addx(4, 8), q_subx(4, 8), q_eqn(4, 9), q_part(4, 8), q_eqn(5, 9), q_part(7, 10)])),
  ST('home', HOME(('Mỗi tối lật 5 thẻ phép tính cùng bố mẹ.', 'Flip 5 fact cards each evening.'), ROW(EX('6 + 3'), EX('8 - 5'))))],
  'Bài 12 – Bảng cộng, bảng trừ trong phạm vi 10; quan hệ giữa phép cộng và phép trừ.', ['bảng cộng', 'bảng trừ'], minutes=15, prereq=['g1-addsub-02'])

begin('g1-addsub-04')
kid_lesson('g1-addsub-04', 13, ('Luyện tập chung: Cộng, trừ trong phạm vi 10', 'Practice: Add and subtract to 10'), TOPIC, F + 'practice',
  ('Em cộng, trừ thành thạo trong phạm vi 10.', 'You can add and subtract to 10.'), [
  ST('note', SL((('Gộp lại, thêm vào: phép cộng.', 'Put together: add.'), COL(TWO('tangerine', 4, 2), EX('4 + 2 = [6]'))), (('Bớt đi, còn lại: phép trừ.', 'Take away: subtract.'), COL(MAT('tangerine', 6, x=2), EX('6 - 2 = [4]'))))),
  ST('card', FLASH(C_ADD(4, 3), C_ADD(5, 5), C_ADD(6, 2), C_SUB(7, 3), C_SUB(9, 4), C_SUB(10, 5), C_BOND(8, 6), C_BOND(9, 5))),
  ST('play', dict(t='match', q=list(EQ), n=3, sets=[mt('3 + 4', '9 - 3', '2 + 8'), mt('5 + 3', '10 - 6', '8 - 7')]), dict(t='make', k='strawberry', lo=6, hi=10, times=2, plus=1)),
  ST('test', TEST([q_addx(5, 10), q_subx(5, 10), q_addpic(5, 9), q_subpic(5, 9), q_part(5, 10), q_eqn(4, 9), q_addstory(6, 10), q_substory(6, 10)]))],
  'Bài 13 – Luyện tập cộng, trừ trong phạm vi 10 và bài toán gộp, thêm, bớt.', ['luyện tập', 'phép cộng', 'phép trừ'], minutes=15, prereq=['g1-addsub-03'])
