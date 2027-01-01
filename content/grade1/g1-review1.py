# -*- coding: utf-8 -*-
"""Toán 1 KNTT – Chủ đề 5. Ôn tập học kì 1 (Bài 17–20)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_kid import *

TOPIC = ('Ôn tập học kì 1', 'Semester 1 review'); F = 'review-1/'
def mt(*e): return [[EX(x), str(eval(x))] for x in e]
EQ = ['Ghép phép tính với kết quả đúng.', 'Match each problem with its answer.']

begin('g1-review1-01')
kid_lesson('g1-review1-01', 17, ('Ôn tập các số trong phạm vi 10', 'Review: Numbers to 10'), TOPIC, F + 'numbers-10',
  ('Em đếm, so sánh, tách gộp số trong phạm vi 10.', 'You can count, compare and split numbers to 10.'), [
  ST('note', SL((('Đếm xuôi rồi đếm ngược.', 'Count up, then count back.'), COL(EX('0 1 2 3 4 5'), EX('6 7 8 9 10'))), (('Đầu nhọn của dấu chỉ vào số bé hơn.', 'The point faces the smaller number.'), EX('3 [<] 7')))),
  ST('card', FLASH(C_NUM(7, 'duck'), C_NUM(8, 'star'), C_NUM(10, 'strawberry'), C_SIGN(9, 6), C_SIGN(4, 4), C_BOND(7, 3), C_BOND(9, 7), C_BOND(10, 5))),
  ST('play', TAKE(('lady-beetle', 7), ('mango', 10)), dict(t='make', k='cupcake', lo=6, hi=10, times=3)),
  ST('test', TEST([q_count(6, 10), q_num(4, 10), q_miss(0, 10), q_sign(0, 10), q_more(3, 7), q_order(0, 10, 4), q_bond(6, 10), q_ext(0, 10, 4)]))],
  'Bài 17 – Ôn tập đọc, viết, đếm, so sánh các số trong phạm vi 10.', ['ôn tập', 'số trong phạm vi 10'], prereq=['g1-numbers-06'])

begin('g1-review1-02')
kid_lesson('g1-review1-02', 18, ('Ôn tập phép cộng, phép trừ trong phạm vi 10', 'Review: Add and subtract to 10'), TOPIC, F + 'add-subtract-10',
  ('Em cộng, trừ nhanh trong phạm vi 10.', 'You can add and subtract to 10 quickly.'), [
  ST('note', SL((('Một hình cho bốn phép tính.', 'One picture, four facts.'), COL(BOND(8, 5, 3, w=190), EX('5 + 3 = 8'), EX('3 + 5 = 8'), EX('8 - 3 = 5'), EX('8 - 5 = 3'), g=6)))),
  ST('card', FLASH(C_ADD(2, 5), C_ADD(4, 4), C_ADD(3, 6), C_ADD(7, 3), C_SUB(6, 3), C_SUB(8, 2), C_SUB(9, 6), C_SUB(10, 4))),
  ST('play', dict(t='match', q=EQ, n=3, sets=[mt('4 + 4', '7 - 4', '1 + 6'), mt('10 - 1', '3 + 2', '8 - 8'), mt('6 + 4', '9 - 5', '2 + 4')])),
  ST('test', TEST([q_addx(4, 10), q_subx(4, 10), q_part(4, 9), q_eqn(4, 9), q_addstory(5, 10), q_substory(5, 10), q_part(6, 10), q_subpic(6, 10)]))],
  'Bài 18 – Ôn tập cộng, trừ trong phạm vi 10.', ['ôn tập', 'phép cộng', 'phép trừ'], minutes=15, prereq=['g1-addsub-04'])

begin('g1-review1-03')
kid_lesson('g1-review1-03', 19, ('Ôn tập hình học', 'Review: Shapes'), TOPIC, F + 'shapes',
  ('Em nhận ra hình phẳng, hình khối và vị trí.', 'You know plane shapes, solids and positions.'), [
  ST('note', SL((('Hình phẳng: vuông, tròn, tam giác, chữ nhật.', 'Plane shapes: square, circle, triangle, rectangle.'), ROW(SHAPE('square', 'purple'), SHAPE('circle', 'red'), SHAPE('triangle'), SHAPE('rect', 'green'))), (('Hình khối: khối lập phương, khối hộp chữ nhật.', 'Solids: cube and cuboid.'), ROW(SOLID('cube'), SOLID('cuboid', 'orange'))))),
  ST('card', FLASH(C_SHAPE('square', 'orange'), C_SHAPE('circle', 'blue'), C_SHAPE('triangle', 'green'), C_SHAPE('rect', 'red'), C_SOLID('cube', 'purple'), C_SOLID('cuboid', 'yellow'))),
  ST('play', dict(t='match', q=['Ghép đồ vật với hình giống nó.', 'Match each object with its shape.'], n=3, sets=[[[OB('game-die'), SOLID('cube', 'green')], [OB('two-oclock'), SHAPE('circle', 'red')], [OB('door'), SHAPE('rect', 'blue', 90)]]]), TEST([q_figcount, q_figcount], n=2, free=True)),
  ST('test', TEST([q_shape, q_shapeall, q_figcount, q_solid, q_solidcount, q_side, q_queue, q_thing]))],
  'Bài 19 – Ôn tập hình phẳng, hình khối, vị trí.', ['ôn tập', 'hình học'], prereq=['g1-shapes-03', 'g1-solids-03'])

begin('g1-review1-04')
kid_lesson('g1-review1-04', 20, ('Ôn tập chung', 'Mixed review'), TOPIC, F + 'mixed-review',
  ('Em đã học xong học kì 1 lớp 1!', 'You finished semester 1 of grade 1!'), [
  ST('note', SL((('Học kì này em biết đếm, so sánh, cộng và trừ.', 'You can count, compare, add and subtract.'), COL(EX('7 [>] 5'), EX('4 + 3 = [7]'), EX('7 - 3 = [4]'))))),
  ST('card', FLASH(C_NUM(9, 'butterfly'), C_SIGN(8, 10), C_BOND(8, 4), C_ADD(6, 3), C_SUB(10, 7), C_SHAPE('triangle', 'purple'), C_SOLID('cube', 'red'))),
  ST('play', dict(t='make', k='tropical-fish', lo=6, hi=10, times=3, plus=1), dict(t='match', q=EQ, n=3, sets=[mt('5 + 4', '10 - 8', '3 + 3')])),
  ST('test', TEST([q_count(6, 10), q_sign(0, 10), q_order(0, 10, 4), q_addx(5, 10), q_subx(5, 10), q_figcount, q_solidcount, q_addstory(5, 10), q_substory(5, 10), q_part(5, 10)]))],
  'Bài 20 – Ôn tập chung học kì 1.', ['ôn tập', 'học kì 1'], minutes=15, prereq=['g1-review1-01', 'g1-review1-02', 'g1-review1-03'])
