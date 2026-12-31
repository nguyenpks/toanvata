# -*- coding: utf-8 -*-
"""Nội dung bài g8-linfunc-01 = Toán 8 KNTT, Bài 27: Khái niệm hàm số và đồ thị của hàm số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 7 – Lesson 27 (tr. 102–104). Tọa độ: dấu chấm phẩy (−1; 2). Hình tĩnh (Q8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8f
from coord_g8 import PLANE

LID = 'g8-linfunc-01'
CH = 'Phương trình bậc nhất và hàm số bậc nhất'
TOPIC = ('Linear Equations and Linear Functions', CH)
ensure_vocab([
 ('g8-function', 'function', 'hàm số (lớp 8)', CH, 'y is a function of x if each x gives exactly one y.', ''),
 ('g8-indep-variable', 'independent variable', 'biến độc lập', CH, 'x is the independent variable.', ''),
 ('g8-dep-var', 'dependent variable', 'biến phụ thuộc', CH, 'y is the dependent variable.', ''),
 ('g8-coord-plane', 'coordinate plane', 'mặt phẳng tọa độ', CH, 'Plot the point A(−1; 2) on the coordinate plane.', ''),
 ('g8-origin', 'origin', 'gốc tọa độ', CH, 'The axes meet at the origin O.', ''),
 ('g8-quadrant', 'quadrant', 'góc phần tư', CH, 'A(−1; 2) lies in quadrant II.', ''),
 ('g8-abscissa', 'x-coordinate (abscissa)', 'hoành độ', CH, 'The x-coordinate of A(−1; 2) is −1.', ''),
 ('g8-ordinate', 'y-coordinate (ordinate)', 'tung độ', CH, 'The y-coordinate of A(−1; 2) is 2.', ''),
 ('g8-graph-func', 'graph of a function', 'đồ thị của hàm số', CH, 'The graph of y = f(x) is the set of points (x; f(x)).', ''),
])
load_vocab()

F_PLANE = PLANE(dict(xr=(-5, 5), yr=(-5, 5), pts=[(-1, 2, 'A'), (3, 4, 'B'), (-3, -2, 'C'), (2, -3, 'D'), (4, 0, 'E')]), px=360,
                cap=('\\(A(-1;\\ 2)\\) in quadrant II, \\(B(3;\\ 4)\\) in I, \\(C(-3;\\ -2)\\) in III, \\(D(2;\\ -3)\\) in IV, \\(E(4;\\ 0)\\) on the \\(x\\)-axis.',
                     '\\(A(-1;\\ 2)\\) thuộc góc II, \\(B(3;\\ 4)\\) góc I, \\(C(-3;\\ -2)\\) góc III, \\(D(2;\\ -3)\\) góc IV, \\(E(4;\\ 0)\\) nằm trên trục hoành.'))
F_TAB = PLANE(dict(xr=(-3, 3), yr=(-4, 6), pts=[(-2, -3, ''), (-1, -1, ''), (0, 1, ''), (1, 3, ''), (2, 5, '')], u=0.42), px=260,
              cap=('Graph of the function given by the table in Example 4.', 'Đồ thị của hàm số cho bằng bảng ở Ví dụ 4.'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('the coordinate plane (grade 7)', 'mặt phẳng tọa độ (lớp 7)'))
goals = [
 (r'understand functions given by a table or a formula; independent and dependent variables;', r'hiểu khái niệm [[hàm số|hàm số (lớp 8)]] cho bằng bảng, bằng công thức; [[biến độc lập]], [[biến phụ thuộc]];'),
 (r'compute \(f(x)\); read and plot points on the coordinate plane;', r'tính \(f(x)\); đọc và biểu diễn điểm trên [[mặt phẳng tọa độ]];'),
 (r'draw the graph of a function given by a table and read real-life graphs.', r'vẽ [[đồ thị của hàm số]] cho bằng bảng; đọc đồ thị thực tế.')]
vocab = [
 (r'<b>function</b> – each value of \(x\) gives exactly one value of \(y\): \(y=f(x)\).', r'[[Hàm số|hàm số (lớp 8)]] – mỗi giá trị của \(x\) cho đúng một giá trị của \(y\): \(y=f(x)\).'),
 (r'<b>independent variable</b> \(x\), <b>dependent variable</b> \(y\).', r'[[Biến độc lập]] \(x\), [[biến phụ thuộc]] \(y\).'),
 (r'<b>coordinate plane</b> \(Oxy\): \(x\)-axis, \(y\)-axis, <b>origin</b> \(O\), four <b>quadrants</b>.', r'[[Mặt phẳng tọa độ]] \(Oxy\): trục hoành, trục tung, [[gốc tọa độ]] \(O\), bốn [[góc phần tư]].'),
 (r'<b>x-coordinate (abscissa)</b> and <b>y-coordinate (ordinate)</b> of \(M(x_0;\ y_0)\).', r'[[Hoành độ]] và [[tung độ]] của điểm \(M(x_0;\ y_0)\).'),
 (r'<b>graph of a function</b> – all points \((x;\ f(x))\).', r'[[Đồ thị của hàm số]] – tập hợp các điểm \((x;\ f(x))\).')]
phrases = [
 (r'<b>\(y\) is a function of \(x\).</b>', r'\(y\) là hàm số của \(x\).'),
 (r'<b>Find \(f(2)\)</b> – read “\(f\) of 2”.', r'Tính \(f(2)\) – đọc là “\(f\) của 2”.'),
 (r'<b>Plot the point \(A(-1;\ 2)\).</b>', r'Biểu diễn điểm \(A(-1;\ 2)\).'),
 (r'<b>Point \(A\) lies in the second quadrant.</b>', r'Điểm \(A\) nằm ở góc phần tư thứ II.'),
 (r'<b>The graph passes through the point \((1;\ 3)\).</b>', r'Đồ thị đi qua điểm \((1;\ 3)\).')]
review = (T(r'<b>Grade 7.</b> In the coordinate plane, \(M(x_0;\ y_0)\) is found by going \(x_0\) units along \(Ox\) and \(y_0\) units along \(Oy\).', r'<b>Lớp 7.</b> Trên mặt phẳng tọa độ, điểm \(M(x_0;\ y_0)\) có hoành độ \(x_0\), tung độ \(y_0\).'))

theory = '<h3>27.1 %s</h3>' % TI('Functions', 'Khái niệm hàm số')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'If a quantity \(y\) depends on a changing quantity \(x\) so that each value of \(x\) gives <b>exactly one</b> value of \(y\), then \(y\) is a <b>function</b> of \(x\); \(x\) is the independent variable. We write \(y=f(x)\).', r'Nếu đại lượng \(y\) phụ thuộc vào đại lượng thay đổi \(x\) sao cho với mỗi giá trị của \(x\) ta luôn xác định được <b>chỉ một</b> giá trị tương ứng của \(y\) thì \(y\) là <b>hàm số</b> của \(x\), \(x\) là biến số. Kí hiệu \(y=f(x)\).'),
  T(r'A function can be given by a table or by a formula, e.g. \(f(x)=2x+1\): \(f(3)=7\).', r'Hàm số có thể cho bằng bảng hoặc bằng công thức, ví dụ \(f(x)=2x+1\): \(f(3)=7\).'))
theory += '<h3>27.2 %s</h3>' % TI('Coordinate plane and graphs', 'Mặt phẳng tọa độ, đồ thị hàm số')
theory += BOX('mint', ('Coordinates', 'Tọa độ của điểm'),
  T(r'The axes \(Ox\) (horizontal) and \(Oy\) (vertical) meet at the origin \(O\) and divide the plane into four quadrants I, II, III, IV (counterclockwise).', r'Hai trục \(Ox\) (trục hoành) và \(Oy\) (trục tung) cắt nhau tại gốc \(O\), chia mặt phẳng thành bốn góc phần tư I, II, III, IV (ngược chiều kim đồng hồ).'),
  F_PLANE,
  T(r'The <b>graph</b> of \(y=f(x)\) is the set of all points \((x;\ f(x))\).', r'<b>Đồ thị</b> của hàm số \(y=f(x)\) là tập hợp tất cả các điểm \((x;\ f(x))\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Is it a function?', 'Có phải hàm số không?'),
  T(r'A table gives \(x\): 1, 2, 2, 3 and \(y\): 4, 5, 6, 7. Is \(y\) a function of \(x\)?', r'Bảng cho \(x\): 1, 2, 2, 3 và \(y\): 4, 5, 6, 7. \(y\) có là hàm số của \(x\) không?'),
  (r'Look at \(x=2\).', r'Xét \(x=2\).'),
  [T(r'\(x=2\) gives two values \(y=5\) and \(y=6\).', r'Với \(x=2\) có hai giá trị \(y=5\) và \(y=6\).')],
  T(r'No.', r'Không.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Values of a function', 'Giá trị của hàm số'),
  T(r'Given \(f(x)=3x-2\). Find \(f(0)\), \(f(-1)\), \(f\left(\dfrac{1}{3}\right)\).', r'Cho \(f(x)=3x-2\). Tính \(f(0)\), \(f(-1)\), \(f\left(\dfrac{1}{3}\right)\).'),
  ('Substitute.', 'Thay giá trị vào.'),
  [T(r'\(f(0)=-2\); \(f(-1)=-5\); \(f\left(\dfrac{1}{3}\right)=-1\).', r'\(f(0)=-2\); \(f(-1)=-5\); \(f\left(\dfrac{1}{3}\right)=-1\).')],
  T(r'\(-2\); \(-5\); \(-1\).', r'\(-2\); \(-5\); \(-1\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Quadrants', 'Góc phần tư'),
  T(r'In which quadrant or on which axis do \(A(-1;\ 2)\), \(D(2;\ -3)\), \(E(4;\ 0)\) lie?', r'Các điểm \(A(-1;\ 2)\), \(D(2;\ -3)\), \(E(4;\ 0)\) nằm ở góc phần tư nào hay trên trục nào?'),
  ('Look at the signs.', 'Xét dấu hai tọa độ.'),
  [T(r'\(A\): \(x<0, y>0\) – quadrant II. \(D\): \(x>0, y<0\) – quadrant IV. \(E\): \(y=0\) – on the \(x\)-axis.', r'\(A\): \(x<0, y>0\) – góc II. \(D\): \(x>0, y<0\) – góc IV. \(E\): \(y=0\) – trên trục hoành.')],
  T(r'II; IV; \(x\)-axis.', r'Góc II; góc IV; trục hoành.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Graph from a table', 'Đồ thị hàm số cho bằng bảng'),
  T(r'Draw the graph of the function given by the table \(x\): \(-2, -1, 0, 1, 2\); \(y\): \(-3, -1, 1, 3, 5\).', r'Vẽ đồ thị hàm số cho bởi bảng \(x\): \(-2, -1, 0, 1, 2\); \(y\): \(-3, -1, 1, 3, 5\).'),
  ('Plot each pair.', 'Biểu diễn từng cặp số.'),
  [T(r'The graph is the five points \((-2;\ -3), (-1;\ -1), (0;\ 1), (1;\ 3), (2;\ 5)\).', r'Đồ thị là năm điểm \((-2;\ -3), (-1;\ -1), (0;\ 1), (1;\ 3), (2;\ 5)\).'), F_TAB],
  T(r'Five points (they lie on a straight line).', r'Năm điểm (cùng nằm trên một đường thẳng).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Taxi fare', 'Cước taxi'),
  T(r'A taxi charges 12 thousand dong for the first km and 15 thousand dong for each further km. Write the fare \(y\) (thousand dong) for \(x\) km (\(x\ge 1\)) and find the fare for 10 km.', r'Một hãng taxi tính 12 nghìn đồng cho kilômét đầu và 15 nghìn đồng cho mỗi kilômét tiếp theo. Viết giá cước \(y\) (nghìn đồng) khi đi \(x\) km (\(x\ge 1\)) và tính giá cước khi đi 10 km.'),
  ('First km + the rest.', 'Kilômét đầu + phần còn lại.'),
  [T(r'\(y=12+15(x-1)=15x-3\).', r'\(y=12+15(x-1)=15x-3\).'), T(r'\(x=10\): \(y=147\).', r'\(x=10\): \(y=147\).')],
  T(r'147 thousand dong.', r'147 nghìn đồng.'))

_SETS = sp_g8f.BANK(sp_g8f.L27_GROUPS, start=1, seeds=(8271, 8272, 8273))
practice = LEVEL_PRACTICE(sp_g8f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Swapping coordinates.</b> In \(M(x_0;\ y_0)\) the first number is the \(x\)-coordinate.', r'<b>Đổi chỗ hai tọa độ.</b> Trong \(M(x_0;\ y_0)\), số đứng trước là hoành độ.'),
 (r'<b>Points on an axis are in no quadrant.</b> \((4;\ 0)\) lies on the \(x\)-axis.', r'<b>Điểm trên trục không thuộc góc phần tư nào.</b> \((4;\ 0)\) nằm trên trục hoành.'),
 (r'<b>Not a function:</b> one \(x\) with two values of \(y\).', r'<b>Không phải hàm số</b> khi một giá trị \(x\) ứng với hai giá trị \(y\).'),
 (r'<b>Sign errors</b> when substituting negative numbers: use brackets, \(f(-1)=3(-1)-2\).', r'<b>Sai dấu</b> khi thay số âm: dùng ngoặc, \(f(-1)=3(-1)-2\).')]
summary = [
 (r'\(y\) is a function of \(x\): each \(x\) gives exactly one \(y\); \(y=f(x)\).', r'\(y\) là hàm số của \(x\): mỗi \(x\) cho đúng một \(y\); \(y=f(x)\).'),
 (r'Coordinate plane: origin, axes, quadrants I–IV; \(M(x_0;\ y_0)\).', r'Mặt phẳng tọa độ: gốc, hai trục, các góc phần tư I–IV; \(M(x_0;\ y_0)\).'),
 (r'Graph of \(y=f(x)\): all points \((x;\ f(x))\).', r'Đồ thị của \(y=f(x)\): tập hợp các điểm \((x;\ f(x))\).'),
 (r'Key English: function, independent / dependent variable, coordinate plane, origin, quadrant, x-coordinate, y-coordinate, graph.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hàm số|hàm số (lớp 8)]], [[biến độc lập]], [[biến phụ thuộc]], [[mặt phẳng tọa độ]], [[gốc tọa độ]], [[góc phần tư]], [[hoành độ]], [[tung độ]], [[đồ thị của hàm số]].')]
checks = [
 (r'I can decide whether \(y\) is a function of \(x\) and compute \(f(x)\).', r'Em nhận biết được hàm số và tính được \(f(x)\).'),
 (r'I can read and plot points; I know the quadrants.', r'Em đọc và biểu diễn được điểm; biết các góc phần tư.'),
 (r'I can draw the graph of a function given by a table.', r'Em vẽ được đồ thị hàm số cho bằng bảng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Function and Graph of a Function', title_vi='Khái niệm hàm số và đồ thị của hàm số', topic=TOPIC,
       folder='linear-functions', file='functions-graphs', catalog_title_vi='Khái niệm hàm số và đồ thị của hàm số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Functions given by tables and formulas; the coordinate plane; graphs.', level='Basic', minutes=45,
       description_vi='Bài 27 – Khái niệm hàm số, giá trị của hàm số; mặt phẳng tọa độ, góc phần tư; đồ thị hàm số.',
       tags_vi=['hàm số', 'mặt phẳng tọa độ', 'đồ thị'],
       prerequisites=[], tags=['function', 'coordinate plane', 'graph'], order=270)
