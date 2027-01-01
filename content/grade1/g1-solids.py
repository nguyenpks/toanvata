# -*- coding: utf-8 -*-
"""Toán 1 KNTT – Chủ đề 4. Làm quen với một số hình khối (Bài 14–16)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_kid import *

TOPIC = ('Làm quen với một số hình khối', 'Solid shapes and positions'); F = 'solid-shapes/'
GR = ('Ghép hai khối cùng loại.', 'Match solids of the same kind.')

begin('g1-solids-01')
kid_lesson('g1-solids-01', 14, ('Khối lập phương, khối hộp chữ nhật', 'Cubes and cuboids'), TOPIC, F + 'cubes-cuboids',
  ('Em nhận ra khối lập phương và khối hộp chữ nhật.', 'You can tell cubes from cuboids.'), [
  ST('warm', FLASH(C_SHAPE('square', 'purple'), C_SHAPE('rect', 'green'))),
  ST('see', SL((('Xúc xắc có dạng khối lập phương.', 'A die is a cube.'), ROW(OB('game-die', w=110), SOLID('cube', 'purple', z=1.2))), (('Viên đá cũng có dạng khối lập phương.', 'An ice cube is a cube too.'), ROW(OB('ice', w=110), SOLID('cube', 'blue', z=1.2))), (('Khối hộp chữ nhật giống hộp sữa, viên gạch.', 'A cuboid looks like a milk box or a brick.'), ROW(SOLID('tall', 'green', z=1.2), SOLID('cuboid', 'orange', z=1.2))), (('Đặt đứng hay nằm vẫn là khối hộp chữ nhật.', 'Standing or lying, it is still a cuboid.'), ROW(SOLID('tall', 'red', z=1.2), SOLID('cuboid', 'red', z=1.2)))),
     TEST([q_solid, q_solid], n=2, free=True)),
  ST('name', WORDS((SOLID('cube', 'blue', z=1.3), *SO['cube']), (SOLID('cuboid', 'orange', z=1.3), *SO['cuboid']))),
  ST('play', dict(t='match', q=list(GR), n=2, sets=[[[OB('game-die'), SOLID('cube', 'green')], [SOLID('tall', 'red', z=.8), SOLID('cuboid', 'yellow', z=.8)]], [[OB('ice'), SOLID('cube', 'red')], [SOLID('cuboid', 'purple', z=.8), SOLID('tall', 'orange', z=.8)]]])),
  ST('test', TEST([q_solid, q_solidcount, q_solid, q_solidcount, q_solid, q_solidcount], n=2)),
  ST('home', HOME(('Tìm trong bếp ba vật có dạng khối hộp chữ nhật.', 'Find three cuboids in the kitchen.'), ROW(SOLID('tall', 'green'), SOLID('cuboid', 'orange')), ('Hộp sữa, hộp diêm, hộp bánh…', 'A milk box, a matchbox, a cookie box…')))],
  'Bài 14 – Nhận dạng khối lập phương, khối hộp chữ nhật.', ['khối lập phương', 'khối hộp chữ nhật'], prereq=['g1-shapes-01'])

begin('g1-solids-02')
kid_lesson('g1-solids-02', 15, ('Vị trí, định hướng trong không gian', 'Positions'), TOPIC, F + 'positions',
  ('Em nói đúng trên, dưới, trái, phải, trước, sau, ở giữa.', 'You can use position words.'), [
  ST('warm', SL((('Em giơ tay phải. Rồi giơ tay trái.', 'Raise your right hand. Then your left hand.'), ROW(COL(EX('←'), TXT('trái', 'left')), COL(EX('→'), TXT('phải', 'right')))))),
  ST('see', SL((('Con mèo ở trên bàn. Quả bóng ở dưới bàn.', 'The cat is on the table. The ball is under it.'), TABLE('cat', 'soccer-ball')), (('Quyển sách ở giữa.', 'The book is in the middle.'), LINE('soccer-ball', 'closed-book', 'backpack')), (('Quả bóng ở bên trái quyển sách.', 'The ball is to the left of the book.'), LINE('soccer-ball', 'closed-book')), (('Cái cặp ở bên phải quyển sách.', 'The backpack is to the right of the book.'), LINE('closed-book', 'backpack')), (('Các bạn đi sang trái. Vịt đi trước, lợn đi sau.', 'They walk to the left. The duck is first. The pig is last.'), COL(EX('←'), LINE('duck', 'cow', 'pig')))),
     TEST([q_table, q_side], n=2, free=True)),
  ST('name', WORDS((TABLE('cat', None), 'trên bàn', 'on the table'), (TABLE(None, 'cat'), 'dưới bàn', 'under the table'), n=2),
     SL((('Bên trái, ở giữa, bên phải.', 'Left, middle, right.'), ROW(TXT('trái', 'left'), TXT('giữa', 'middle'), TXT('phải', 'right'))))),
  ST('play', TEST([q_side, q_queue, q_table], n=2, free=True)),
  ST('test', TEST([q_table, q_side, q_queue, q_table, q_side, q_queue])),
  ST('home', HOME(('Đặt đồ chơi lên bàn. Đố bạn vật nào ở giữa.', 'Line up your toys. Ask: which is in the middle?'), LINE('teddy-bear', 'soccer-ball', 'automobile')))],
  'Bài 15 – Trên, dưới, trái, phải, trước, sau, ở giữa.', ['vị trí', 'trái phải', 'trên dưới'], prereq=['g1-solids-01'])

begin('g1-solids-03')
kid_lesson('g1-solids-03', 16, ('Luyện tập chung: Hình khối và vị trí', 'Practice: Solids and positions'), TOPIC, F + 'practice',
  ('Em nhận ra hình khối và nói đúng vị trí.', 'You know solids and positions.'), [
  ST('note', SL((('Hai khối em đã học.', 'Two solids you know.'), ROW(COL(SOLID('cube'), TXT(*SO['cube'])), COL(SOLID('cuboid', 'orange'), TXT(*SO['cuboid'])))), (('Trái, giữa, phải.', 'Left, middle, right.'), LINE('red-apple', 'umbrella', 'key')))),
  ST('card', FLASH(C_SOLID('cube'), C_SOLID('cuboid', 'orange'), C_SHAPE('triangle'), C_SHAPE('circle', 'red'))),
  ST('play', dict(t='match', q=list(GR), n=2, sets=[[[OB('ice'), SOLID('cube', 'yellow')], [SOLID('tall', 'blue', z=.8), SOLID('cuboid', 'green', z=.8)]]]), TEST([q_queue, q_side], n=2, free=True)),
  ST('test', TEST([q_solid, q_table, q_solidcount, q_side, q_queue, q_solidcount, q_table, q_side]))],
  'Bài 16 – Luyện tập hình khối và vị trí.', ['luyện tập', 'hình khối', 'vị trí'], prereq=['g1-solids-02'])
