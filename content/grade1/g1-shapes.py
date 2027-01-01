# -*- coding: utf-8 -*-
"""Toán 1 KNTT – Chủ đề 2. Làm quen với một số hình phẳng (Bài 7–9)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_kid import *
import mb_kid as K

TOPIC = ('Làm quen với một số hình phẳng', 'Plane shapes'); F = 'plane-shapes/'
LOOK = ('Ghép đồ vật với hình giống nó.', 'Match each object with its shape.')
OBJS = [[OB('two-oclock'), SHAPE('circle', 'red')], [OB('warning'), SHAPE('triangle', 'blue')], [OB('door'), SHAPE('rect', 'green', 90)], [OB('framed-picture'), SHAPE('square', 'purple')]]

begin('g1-shapes-01')
kid_lesson('g1-shapes-01', 7, ('Hình vuông, hình tròn, hình tam giác, hình chữ nhật', 'Squares, circles, triangles, rectangles'), TOPIC, F + 'basic-shapes',
  ('Em nhận ra bốn hình, dù to nhỏ hay xoay nghiêng.', 'You can name the four shapes, big or small, turned or not.'), [
  ST('warm', SL((('Em tìm quanh mình một vật có mặt tròn.', 'Find something round near you.'), OB('two-oclock', w=130)), (('Em tìm một vật có mặt là hình chữ nhật.', 'Find something with a rectangle face.'), OB('door', w=130)))),
  ST('see', SL((('Mặt đồng hồ có dạng hình tròn.', 'The clock face is a circle.'), ROW(OB('two-oclock', w=110), SHAPE('circle', 'red', w=120))), (('Biển báo có dạng hình tam giác.', 'The road sign is a triangle.'), ROW(OB('warning', w=110), SHAPE('triangle', 'blue', w=120))), (('Khung tranh có dạng hình vuông.', 'The picture frame is a square.'), ROW(OB('framed-picture', w=110), SHAPE('square', 'purple', w=120))), (('Cánh cửa có dạng hình chữ nhật.', 'The door is a rectangle.'), ROW(OB('door', w=110), SHAPE('rect', 'green', 90, w=120))), (('Xoay nghiêng thì vẫn là hình đó.', 'Turn it. It is still the same shape.'), ROW(SHAPE('square', 'purple'), SHAPE('square', 'purple', 45), SHAPE('triangle', 'blue'), SHAPE('triangle', 'blue', 180)))),
     TEST([q_shapeall, q_shapeall], n=2, free=True)),
  ST('name', WORDS(*[(SHAPE(s, c, w=130), SH[s][0], SH[s][1]) for s, c in (('square', 'purple'), ('circle', 'red'), ('triangle', 'blue'), ('rect', 'green'))], n=4)),
  ST('play', dict(t='match', q=list(LOOK), sets=[OBJS[:3], OBJS[1:]], n=3)),
  ST('test', TEST([q_shape, q_thing, q_shape, q_figcount, q_shapeall, q_figcount])),
  ST('home', HOME(('Tìm trong nhà mỗi loại hình một đồ vật.', 'Find one object for each shape at home.'), ROW(*[SHAPE(s, c, w=70) for s, c in (('square', 'purple'), ('circle', 'red'), ('triangle', 'blue'), ('rect', 'green'))])))],
  'Bài 7 – Nhận dạng hình vuông, hình tròn, hình tam giác, hình chữ nhật.', ['hình vuông', 'hình tròn', 'hình tam giác', 'hình chữ nhật'], prereq=['g1-numbers-02'])

begin('g1-shapes-02')
kid_lesson('g1-shapes-02', 8, ('Thực hành lắp ghép, xếp hình', 'Building with shapes'), TOPIC, F + 'building-with-shapes',
  ('Em ghép được hình mới từ các hình đã biết.', 'You can build new pictures from shapes.'), [
  ST('warm', FLASH(C_SHAPE('triangle'), C_SHAPE('rect', 'green'))),
  ST('see', SL((('Em gấp chéo tờ giấy vuông rồi cắt.', 'Fold a square corner to corner. Then cut.'), PUZ('0 0 120 120', [('p', 'M10 10h100v100H10z', 'yellow')], w=150)), (('Được 2 hình tam giác.', 'You get 2 triangles.'), PUZ('0 0 190 120', [('p', 'M10 10v100h100z', 'yellow'), ('p', 'M80 10h100v100z', 'orange')], w=230)), (('Ghép lại thành một hình tam giác to.', 'Put them together: one big triangle.'), PUZ('0 0 220 120', [('p', 'M110 10v100H10z', 'yellow'), ('p', 'M110 10v100h100z', 'orange')], w=250)), (('Hai hình vuông ghép thành hình chữ nhật.', 'Two squares make a rectangle.'), PUZ('0 0 220 120', [('p', 'M10 10h100v100H10z', 'blue'), ('p', 'M110 10h100v100H110z', 'green')], w=250)))),
  ST('play', TEST([q_figcount, q_figcount, q_figcount, q_figcount], n=2, free=True)),
  ST('home', HOME(('Cắt giấy màu rồi ghép ngôi nhà, đoàn tàu, con cá.', 'Cut colored paper. Build a house, a train, a fish.'), ROW(*[PUZ(K.FIGS[i][0], K.FIGS[i][1], w=130) for i in (0, 1, 4)]), ('Em kể: “Mái nhà là hình tam giác.”', 'Say: “The roof is a triangle.”')))],
  'Bài 8 – Thực hành cắt, ghép, xếp hình.', ['xếp hình', 'lắp ghép'], minutes=20, prereq=['g1-shapes-01'])

begin('g1-shapes-03')
kid_lesson('g1-shapes-03', 9, ('Luyện tập chung: Hình phẳng', 'Practice: Plane shapes'), TOPIC, F + 'practice',
  ('Em nắm chắc bốn hình phẳng.', 'You know the four plane shapes well.'), [
  ST('note', SL((('Bốn hình em đã học.', 'The four shapes you know.'), ROW(*[COL(SHAPE(s, c), TXT(*SH[s]), g=0) for s, c in (('square', 'purple'), ('circle', 'red'), ('triangle', 'blue'), ('rect', 'green'))])))),
  ST('card', FLASH(C_SHAPE('square', 'purple'), C_SHAPE('circle', 'red'), C_SHAPE('triangle'), C_SHAPE('rect', 'green'))),
  ST('play', dict(t='match', q=list(LOOK), sets=[[OBJS[0], OBJS[1], OBJS[3]], [OBJS[0], OBJS[2], OBJS[3]]], n=3)),
  ST('test', TEST([q_shape, q_shapeall, q_thing, q_figcount, q_shape, q_shapeall, q_figcount, q_shapeall]))],
  'Bài 9 – Luyện tập nhận dạng và đếm hình phẳng.', ['luyện tập', 'hình phẳng'], prereq=['g1-shapes-02'])
