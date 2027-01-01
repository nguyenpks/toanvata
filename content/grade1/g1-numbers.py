# -*- coding: utf-8 -*-
"""Toán 1 KNTT – Chủ đề 1. Các số từ 0 đến 10 (Bài 1–6). Chỉ nội dung; khung: tools/mb_kid.py, js/kid-kit.js."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_kid import *

TOPIC = ('Các số từ 0 đến 10', 'Numbers 0 to 10'); F = 'numbers-0-10/'
SAME = ('Ghép khay hình với số đúng.', 'Match each tray with its number.')
def pairs(ns, k): return [[SET(k, n, c=3), str(n)] for n in ns]

# ------------------------------------------------------------------ Bài 1
begin('g1-numbers-01')
kid_lesson('g1-numbers-01', 1, ('Các số 0, 1, 2, 3, 4, 5', 'Numbers 0 to 5'), TOPIC, F + 'numbers-0-5',
  ('Em đếm, đọc và viết được các số từ 0 đến 5.', 'You can count, read and write numbers 0 to 5.'), [
  ST('warm', SL((('Em lấy 3 cái bút chì đặt lên bàn.', 'Put 3 pencils on your desk.'), MAT('pencil', 3)), (('Em giơ 5 ngón tay. Mỗi ngón tay là một chấm.', 'Hold up 5 fingers. Each finger is one dot.'), TEN(5)))),
  ST('see', dict(t='count', r=[CNT('red-apple', 1), CNT('tropical-fish', 2), CNT('tulip', 3), CNT('duck', 4), CNT('balloon', 5), CNT('egg', 0, q=['Khay này có mấy quả trứng?', 'How many eggs are on this tray?'])])),
  ST('name', WORDS(*[(MAT('star', n), 'số ' + NVI[n], NEN[n]) for n in (1, 2, 3, 4, 5)], n=4), dict(t='write', n=[1, 2, 3, 4, 5, 0])),
  ST('play', TAKE(('strawberry', 3), ('soccer-ball', 5), ('candy', 2)), dict(t='match', q=list(SAME), sets=[pairs((1, 3, 5), 'butterfly'), pairs((2, 4, 5), 'cookie')], n=3)),
  ST('test', TEST([q_count(1, 5), q_num(0, 5), q_which(1, 5), q_count(2, 5), q_miss(0, 5), q_order(0, 5)])),
  ST('home', HOME(('Đếm bát, đũa, thìa trong bữa cơm.', 'Count bowls, chopsticks and spoons at dinner.'), MAT('spoon', 4), ('Em nói: “Có 4 cái thìa.”', 'Say: “There are 4 spoons.”')))],
  'Bài 1 – Đếm, đọc, viết các số từ 0 đến 5.', ['số', 'đếm'])

# ------------------------------------------------------------------ Bài 2
begin('g1-numbers-02')
kid_lesson('g1-numbers-02', 2, ('Các số 6, 7, 8, 9, 10', 'Numbers 6 to 10'), TOPIC, F + 'numbers-6-10',
  ('Em đếm, đọc và viết được các số từ 6 đến 10.', 'You can count, read and write numbers 6 to 10.'), [
  ST('warm', FLASH(C_NUM(4, 'duck'), C_NUM(5, 'balloon'))),
  ST('see', dict(t='count', r=[CNT('tangerine', 6), CNT('lady-beetle', 7), CNT('star', 8), CNT('front-facing-baby-chick', 9), CNT('strawberry', 10)]),
     SL((('5 và thêm 1 là 6.', '5 and 1 more is 6.'), COL(TEN(5, 1), '6')), (('5 và thêm 3 là 8.', '5 and 3 more is 8.'), COL(TEN(5, 3), '8')), (('Đầy khung là 10.', 'A full frame is 10.'), COL(TEN(5, 5), '10')))),
  ST('name', WORDS(*[(TEN(5, n - 5), 'số ' + NVI[n], NEN[n]) for n in (6, 7, 8, 9, 10)], n=4), dict(t='write', n=[6, 7, 8, 9, 10])),
  ST('play', TAKE(('carrot', 6), ('tulip', 8), ('cookie', 9)), dict(t='match', q=list(SAME), sets=[[[TEN(5, n - 5), str(n)] for n in (6, 8, 10)], [[TEN(5, n - 5), str(n)] for n in (7, 9, 10)]], n=3)),
  ST('test', TEST([q_count(6, 10), q_num(5, 10), q_which(5, 9), q_count(6, 10), q_miss(4, 10), q_order(4, 10)])),
  ST('home', HOME(('Lên cầu thang, em đếm từng bậc đến 10.', 'Count the steps up to 10.'), TEN(5, 5), ('Rồi đếm ngược từ 10 về 0.', 'Then count back from 10 to 0.')))],
  'Bài 2 – Đếm, đọc, viết các số từ 6 đến 10.', ['số', 'đếm'], prereq=['g1-numbers-01'])

# ------------------------------------------------------------------ Bài 3
begin('g1-numbers-03')
MORE = lambda x, a, y, b: dict(k=x, a=a, k2=y, b=b, q=['Mỗi %s nối với một %s.' % (vi(x), vi(y)), 'Join each %s to one %s.' % (en(x, 1), en(y, 1))], ask=['Số %s so với số %s thì thế nào?' % (noun(x), noun(y)), 'Compare the %s and the %s.' % (en(x), en(y))],
  o=[['Nhiều hơn', 'More'], ['Bằng nhau', 'The same'], ['Ít hơn', 'Fewer']], x=0 if a > b else 1 if a == b else 2,
  t=['Số %s %s số %s.' % (noun(x), 'nhiều hơn' if a > b else 'bằng' if a == b else 'ít hơn', noun(y)), ('There are %s %s than %s.' % ('more' if a > b else 'fewer', en(x), en(y))) if a != b else 'There are as many %s as %s.' % (en(x), en(y))])
kid_lesson('g1-numbers-03', 3, ('Nhiều hơn, ít hơn, bằng nhau', 'More, fewer, the same'), TOPIC, F + 'more-fewer-same',
  ('Em nối từng đôi để biết nhiều hơn, ít hơn, bằng nhau.', 'You can match one by one to compare.'), [
  ST('warm', FLASH(C_NUM(6, 'tangerine'), C_NUM(7, 'lady-beetle'))),
  ST('see', dict(t='pair', r=[MORE('rabbit', 4, 'carrot', 3), MORE('butterfly', 3, 'tulip', 5), MORE('front-facing-baby-chick', 4, 'egg', 4)])),
  ST('name', SL((('Thỏ thừa ra 1 con. Số thỏ nhiều hơn số cà rốt.', 'One rabbit is left over. There are more rabbits than carrots.'), CMP('rabbit', 4, 'carrot', 3)), (('Số cà rốt ít hơn số thỏ.', 'There are fewer carrots than rabbits.'), CMP('carrot', 3, 'rabbit', 4)), (('Không bên nào thừa. Hai bên bằng nhau.', 'None left over. They are the same.'), CMP('duck', 4, 'tropical-fish', 4)))),
  ST('play', dict(t='match', q=['Ghép hai khay có số lượng bằng nhau.', 'Match trays with the same number.'], n=3, sets=[[[SET('rabbit', n, c=3), SET('carrot', n, c=3)] for n in (2, 4, 5)], [[SET('butterfly', n, c=3), SET('tulip', n, c=3)] for n in (3, 5, 6)]])),
  ST('test', TEST([q_more(1, 5), q_same(2, 5), q_more(2, 6), q_same(3, 6), q_more(3, 7), q_more(4, 8)])),
  ST('home', HOME(('Xếp mỗi người một cái bát.', 'Give each person one bowl.'), CMP('girl', 3, 'spoon', 4), ('Bát thừa, thiếu hay vừa đủ?', 'Too many, too few, or just enough?')))],
  'Bài 3 – So sánh số lượng bằng cách nối từng đôi: nhiều hơn, ít hơn, bằng nhau.', ['so sánh', 'nhiều hơn', 'ít hơn'], prereq=['g1-numbers-02'])

# ------------------------------------------------------------------ Bài 4
begin('g1-numbers-04')
kid_lesson('g1-numbers-04', 4, ('So sánh số', 'Comparing numbers'), TOPIC, F + 'comparing-numbers',
  ('Em so sánh hai số và dùng đúng dấu >, <, =.', 'You can compare numbers and use >, <, =.'), [
  ST('warm', FLASH(C_NUM(8, 'star'), C_NUM(9, 'front-facing-baby-chick'))),
  ST('see', dict(t='pair', r=[MORE('duck', 4, 'tropical-fish', 3), MORE('candy', 2, 'cupcake', 5)]),
     SL((('4 lớn hơn 3. Ta viết 4 > 3.', '4 is greater than 3. Write 4 > 3.'), COL(CMP('duck', 4, 'tropical-fish', 3), EX('4 [>] 3'))), (('2 bé hơn 5. Ta viết 2 < 5.', '2 is less than 5. Write 2 < 5.'), COL(CMP('candy', 2, 'cupcake', 5), EX('2 [<] 5'))), (('4 bằng 4. Ta viết 4 = 4.', '4 is equal to 4. Write 4 = 4.'), COL(CMP('butterfly', 4, 'tulip', 4), EX('4 [=] 4'))))),
  ST('name', WORDS((EX('5 [>] 2'), 'lớn hơn', 'greater than'), (EX('2 [<] 5'), 'bé hơn', 'less than'), (EX('3 [=] 3'), 'bằng', 'equal to'), n=3),
     SL((('Đầu nhọn của dấu luôn chỉ vào số bé hơn.', 'The point always faces the smaller number.'), COL(EX('6 [>] 2'), EX('2 [<] 6'))))),
  ST('play', dict(t='match', q=['Ghép mỗi cặp số với dấu đúng.', 'Match each pair with its sign.'], n=3, sets=[[[EX(a), dict(t='num', s=b)] for a, b in x] for x in ([('5 ? 1', '&gt;'), ('2 ? 4', '&lt;'), ('3 ? 3', '=')], [('6 ? 8', '&lt;'), ('7 ? 7', '='), ('9 ? 5', '&gt;')])])),
  ST('test', TEST([q_sign(0, 5), q_ext(0, 6), q_sign(2, 8), q_order(0, 8), q_sign(4, 10), q_ext(3, 10, 4)])),
  ST('home', HOME(('Rút hai lá bài số. Ai có số lớn hơn thì thắng.', 'Draw two number cards. The greater number wins.'), ROW('7', '4'), ('Em nói: “7 lớn hơn 4.”', 'Say: “7 is greater than 4.”')))],
  'Bài 4 – So sánh các số trong phạm vi 10; dấu >, <, =; số lớn nhất, số bé nhất.', ['so sánh số', 'dấu lớn', 'dấu bé'], prereq=['g1-numbers-03'])

# ------------------------------------------------------------------ Bài 5
begin('g1-numbers-05')
SP = lambda k, n: dict(k=k, n=n, q=['Chạm để chia %s ra hai khay.' % nv(n, k), 'Tap to split %s onto two trays.' % ne(n, k)])
kid_lesson('g1-numbers-05', 5, ('Mấy và mấy', 'Parts of a number'), TOPIC, F + 'number-parts',
  ('Em tách được một số thành hai phần.', 'You can split a number into two parts.'), [
  ST('warm', FLASH(C_SIGN(4, 3), C_SIGN(2, 5))),
  ST('see', dict(t='split', r=[SP('tangerine', 4), SP('tropical-fish', 6)])),
  ST('name', SL((('5 gồm 3 và 2.', '5 is 3 and 2.'), COL(TWO('strawberry', 3, 2), BOND(5, 3, 2))), (('3 và 2 gộp lại được 5.', '3 and 2 make 5.'), COL(TEN(3, 2), BOND(5, 3, 2))), (('10 gồm 6 và 4.', '10 is 6 and 4.'), COL(TEN(6, 4), BOND(10, 6, 4))))),
  ST('play', dict(t='make', k='tangerine', lo=4, hi=9, times=4)),
  ST('test', TEST([q_split(3, 5), q_bond(3, 5), q_split(5, 8), q_bond(5, 8), q_bond(6, 10), q_bond(8, 10)])),
  ST('home', HOME(('Lấy 7 hạt ngô, chia ra hai tay.', 'Take 7 corn kernels. Split them between two hands.'), BOND(7, '?', '?'), ('Đố bạn: mỗi tay có mấy hạt?', 'Ask: how many in each hand?')))],
  'Bài 5 – Tách và gộp các số trong phạm vi 10 (mấy và mấy).', ['tách số', 'gộp số'], prereq=['g1-numbers-04'])

# ------------------------------------------------------------------ Bài 6
begin('g1-numbers-06')
kid_lesson('g1-numbers-06', 6, ('Luyện tập chung: Các số từ 0 đến 10', 'Practice: Numbers 0 to 10'), TOPIC, F + 'practice',
  ('Em nắm chắc các số từ 0 đến 10.', 'You know numbers 0 to 10 well.'), [
  ST('note', SL((('Đếm từ 0 đến 10.', 'Count from 0 to 10.'), COL(EX('0 1 2 3 4 5'), EX('6 7 8 9 10'))), (('Số đứng sau lớn hơn số đứng trước.', 'Each number is greater than the one before it.'), EX('6 [<] 7')), (('Một số tách được thành hai phần.', 'A number can be split into two parts.'), BOND(8, 5, 3)))),
  ST('card', FLASH(C_NUM(6, 'tangerine'), C_NUM(9, 'front-facing-baby-chick'), C_SIGN(7, 5), C_SIGN(3, 8), C_BOND(6, 4), C_BOND(10, 7))),
  ST('play', dict(t='match', q=list(SAME), sets=[pairs((4, 6, 7), 'mango'), [[BOND(n, a, '?', w=150), str(n - a)] for n, a in ((5, 1), (7, 5), (9, 6))]], n=3), dict(t='make', k='candy', lo=5, hi=10, times=2)),
  ST('test', TEST([q_count(5, 10), q_which(4, 9), q_miss(0, 10), q_more(3, 8), q_sign(0, 10), q_order(0, 10), q_bond(5, 10), q_ext(0, 10, 4)]))],
  'Bài 6 – Luyện tập đếm, so sánh, tách gộp các số từ 0 đến 10.', ['luyện tập', 'số'], prereq=['g1-numbers-05'])
