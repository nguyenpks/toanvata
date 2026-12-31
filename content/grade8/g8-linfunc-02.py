# -*- coding: utf-8 -*-
"""Nội dung bài g8-linfunc-02 = Toán 8 KNTT, Bài 28: Hàm số bậc nhất và đồ thị của hàm số bậc nhất – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 7 – Lesson 28 (tr. 105–107). Hình tĩnh (Q8); tiền tệ VND."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8f
from coord_g8 import PLANE

LID = 'g8-linfunc-02'
CH = 'Phương trình bậc nhất và hàm số bậc nhất'
TOPIC = ('Linear Equations and Linear Functions', CH)
ensure_vocab([
 ('g8-lin-func', 'linear function', 'hàm số bậc nhất', CH, 'y = 2x + 1 is a linear function.', '\\(y=ax+b\\ (a\\ne 0)\\)'),
 ('g8-straight-line', 'straight line', 'đường thẳng (lớp 8)', CH, 'The graph of a linear function is a straight line.', ''),
 ('g8-y-int', 'y-intercept', 'tung độ gốc', CH, 'The y-intercept of y = 2x + 1 is 1.', ''),
 ('g8-pass-through', 'pass through', 'đi qua', CH, 'The line passes through the point (1; 3).', ''),
])
load_vocab()

F_G = PLANE(dict(xr=(-4, 5), yr=(-3, 6), lines=[(2, 1, 'y=2x+1'), (-1, 3, 'y=-x+3')], pts=[(0, 1, ''), (1, 3, ''), (0, 3, ''), (3, 0, '')]), px=340,
            cap=('\\(y=2x+1\\) through \\((0;\\ 1)\\) and \\((1;\\ 3)\\); \\(y=-x+3\\) through \\((0;\\ 3)\\) and \\((3;\\ 0)\\).', '\\(y=2x+1\\) đi qua \\((0;\\ 1)\\), \\((1;\\ 3)\\); \\(y=-x+3\\) đi qua \\((0;\\ 3)\\), \\((3;\\ 0)\\).'))

assert 300 * 6 + 200 == 2000 and 0.04 * 500 + 15 == 35

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 27', 'Bài 27'))
goals = [
 (r'recognize a linear function \(y=ax+b\) (\(a\ne 0\)) and its coefficients;', r'nhận biết [[hàm số bậc nhất]] \(y=ax+b\) (\(a\ne 0\)) và các hệ số;'),
 (r'draw its graph, a straight line, through two points;', r'vẽ đồ thị – một [[đường thẳng|đường thẳng (lớp 8)]] – qua hai điểm;'),
 (r'find a parameter and use linear functions in real situations.', r'tìm tham số và vận dụng hàm số bậc nhất vào thực tế.')]
vocab = [
 (r'<b>linear function</b> – \(y=ax+b\), \(a\ne 0\).', r'[[Hàm số bậc nhất]] – \(y=ax+b\), \(a\ne 0\).'),
 (r'<b>straight line</b> – the graph of a linear function.', r'[[Đường thẳng|đường thẳng (lớp 8)]] – đồ thị của hàm số bậc nhất.'),
 (r'<b>y-intercept</b> \(b\): the line meets \(Oy\) at \((0;\ b)\); <b>x-intercept</b>: where the line meets \(Ox\).', r'[[Tung độ gốc]] \(b\): đồ thị cắt trục tung tại \((0;\ b)\); giao với trục hoành tại \(\left(-\dfrac{b}{a};\ 0\right)\).'),
 (r'<b>pass through</b> – the coordinates of the point satisfy the formula.', r'[[Đi qua]] – tọa độ của điểm thỏa mãn công thức hàm số.')]
phrases = [
 (r'<b>The graph of \(y=2x+1\) is a straight line.</b>', r'Đồ thị của hàm số \(y=2x+1\) là một đường thẳng.'),
 (r'<b>The line crosses the \(y\)-axis at \((0;\ 1)\).</b>', r'Đường thẳng cắt trục tung tại điểm \((0;\ 1)\).'),
 (r'<b>Two points are enough to draw a straight line.</b>', r'Chỉ cần hai điểm để vẽ một đường thẳng.'),
 (r'<b>Find \(m\) so that the graph passes through \(A(2;\ 7)\).</b>', r'Tìm \(m\) để đồ thị đi qua điểm \(A(2;\ 7)\).')]
review = (T(r'<b>Lesson 27.</b> The graph of \(y=f(x)\) is the set of points \((x;\ f(x))\).', r'<b>Bài 27.</b> Đồ thị của \(y=f(x)\) là tập hợp các điểm \((x;\ f(x))\).'))

theory = '<h3>28.1 %s</h3>' % TI('Linear functions', 'Hàm số bậc nhất')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'A <b>linear function</b> is a function given by \(y=ax+b\), where \(a, b\) are given numbers and \(a\ne 0\).', r'<b>Hàm số bậc nhất</b> là hàm số cho bởi công thức \(y=ax+b\), trong đó \(a, b\) là các số cho trước và \(a\ne 0\).'),
  T(r'Examples: \(y=2x+1\), \(y=3-x\) (\(a=-1, b=3\)), \(y=\dfrac{1}{2}x\) (\(b=0\)). Not linear: \(y=3\), \(y=x^2\).', r'Ví dụ: \(y=2x+1\), \(y=3-x\) (\(a=-1, b=3\)), \(y=\dfrac{1}{2}x\) (\(b=0\)). Không phải: \(y=3\), \(y=x^2\).'))
theory += '<h3>28.2 %s</h3>' % TI('The graph', 'Đồ thị của hàm số bậc nhất')
theory += BOX('mint', ('A straight line', 'Một đường thẳng'),
  T(r'The graph of \(y=ax+b\) (\(a\ne 0\)) is a straight line through \((0;\ b)\) and \(\left(-\dfrac{b}{a};\ 0\right)\). If \(b=0\), it passes through the origin.', r'Đồ thị của hàm số \(y=ax+b\) (\(a\ne 0\)) là một đường thẳng đi qua \((0;\ b)\) và \(\left(-\dfrac{b}{a};\ 0\right)\). Nếu \(b=0\), đồ thị đi qua gốc tọa độ.'),
  T(r'To draw it, find two points (usually where it meets the axes) and draw the line through them.', r'Muốn vẽ, xác định hai điểm (thường là giao điểm với hai trục) rồi kẻ đường thẳng qua hai điểm đó.'),
  F_G)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Coefficients', 'Hệ số'),
  T(r'Which are linear functions? Give \(a\) and \(b\): \(y=3-2x\); \(y=\dfrac{x}{2}\); \(y=0x+4\).', r'Hàm số nào là hàm số bậc nhất? Chỉ ra \(a, b\): \(y=3-2x\); \(y=\dfrac{x}{2}\); \(y=0x+4\).'),
  (r'Need \(a\ne 0\).', r'Cần \(a\ne 0\).'),
  [T(r'\(y=3-2x\): \(a=-2, b=3\). \(y=\dfrac{x}{2}\): \(a=\dfrac{1}{2}, b=0\). \(y=0x+4\) is not linear.', r'\(y=3-2x\): \(a=-2, b=3\). \(y=\dfrac{x}{2}\): \(a=\dfrac{1}{2}, b=0\). \(y=0x+4\) không phải hàm số bậc nhất.')],
  T(r'The first two.', r'Hai hàm số đầu.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Drawing a graph', 'Vẽ đồ thị'),
  T(r'Draw the graph of \(y=-x+3\).', r'Vẽ đồ thị hàm số \(y=-x+3\).'),
  ('Find where it meets the axes.', 'Tìm giao điểm với hai trục.'),
  [T(r'\(x=0\Rightarrow y=3\): \((0;\ 3)\). \(y=0\Rightarrow x=3\): \((3;\ 0)\). Draw the line through them (see the figure).', r'\(x=0\Rightarrow y=3\): \((0;\ 3)\). \(y=0\Rightarrow x=3\): \((3;\ 0)\). Kẻ đường thẳng qua hai điểm (xem hình).')],
  T(r'The line through \((0;\ 3)\) and \((3;\ 0)\).', r'Đường thẳng đi qua \((0;\ 3)\) và \((3;\ 0)\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Is it on the graph?', 'Điểm có thuộc đồ thị?'),
  T(r'Do \(A(1;\ 3)\) and \(B(-2;\ 1)\) lie on the graph of \(y=2x+1\)?', r'Các điểm \(A(1;\ 3)\), \(B(-2;\ 1)\) có thuộc đồ thị hàm số \(y=2x+1\) không?'),
  (r'Substitute the \(x\)-coordinate.', r'Thay hoành độ vào công thức.'),
  [T(r'\(x=1\Rightarrow y=3\): \(A\) is on the graph. \(x=-2\Rightarrow y=-3\ne 1\): \(B\) is not.', r'\(x=1\Rightarrow y=3\): \(A\) thuộc đồ thị. \(x=-2\Rightarrow y=-3\ne 1\): \(B\) không thuộc.')],
  T(r'\(A\) yes, \(B\) no.', r'\(A\) có, \(B\) không.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Finding a parameter', 'Tìm tham số'),
  T(r'Find \(m\) so that \(y=(m-1)x+3\) is a linear function whose graph passes through \(A(2;\ 7)\).', r'Tìm \(m\) để \(y=(m-1)x+3\) là hàm số bậc nhất có đồ thị đi qua điểm \(A(2;\ 7)\).'),
  ('Substitute, then check \\(a\\ne 0\\).', 'Thay tọa độ rồi kiểm tra a ≠ 0.'),
  [T(r'\(7=(m-1)\cdot 2+3\Leftrightarrow 2m=6\Leftrightarrow m=3\).', r'\(7=(m-1)\cdot 2+3\Leftrightarrow 2m=6\Leftrightarrow m=3\).'),
   T(r'Then \(a=m-1=2\ne 0\). ✓', r'Khi đó \(a=m-1=2\ne 0\). ✓')],
  T(r'\(m=3\).', r'\(m=3\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A gym membership', 'Phí phòng tập'),
  T(r'A gym charges a 200 thousand dong registration fee plus 300 thousand dong a month. Write the total cost \(y\) (thousand dong) for \(x\) months. After how many months is the total 2 million dong?', r'Một phòng tập thu phí đăng kí 200 nghìn đồng và 300 nghìn đồng mỗi tháng. Viết tổng chi phí \(y\) (nghìn đồng) cho \(x\) tháng. Sau bao nhiêu tháng thì tổng chi phí là 2 triệu đồng?'),
  ('Fee + monthly cost.', 'Phí đăng kí + phí hằng tháng.'),
  [T(r'\(y=300x+200\) – a linear function.', r'\(y=300x+200\) – hàm số bậc nhất.'), T(r'\(300x+200=2000\Leftrightarrow x=6\).', r'\(300x+200=2000\Leftrightarrow x=6\).')],
  T(r'6 months.', r'6 tháng.'))

_SETS = sp_g8f.BANK(sp_g8f.L28_GROUPS, start=1, seeds=(8281, 8282, 8283))
practice = LEVEL_PRACTICE(sp_g8f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting \(a\ne 0\).</b> \(y=0x+4=4\) is not a linear function.', r'<b>Quên điều kiện \(a\ne 0\).</b> \(y=0x+4=4\) không phải hàm số bậc nhất.'),
 (r'<b>Reading \(a\) and \(b\) in the wrong order.</b> In \(y=3-2x\), \(a=-2\) and \(b=3\).', r'<b>Đọc nhầm \(a\), \(b\).</b> Trong \(y=3-2x\) thì \(a=-2\), \(b=3\).'),
 (r'<b>Swapping the intercepts.</b> The line meets \(Oy\) at \((0;\ b)\), not \((b;\ 0)\).', r'<b>Nhầm giao điểm.</b> Đồ thị cắt trục tung tại \((0;\ b)\), không phải \((b;\ 0)\).'),
 (r'<b>Not checking the condition</b> after finding \(m\).', r'<b>Không đối chiếu điều kiện</b> sau khi tìm \(m\).')]
summary = [
 (r'Linear function: \(y=ax+b\), \(a\ne 0\).', r'Hàm số bậc nhất: \(y=ax+b\), \(a\ne 0\).'),
 (r'Graph: a straight line through \((0;\ b)\) and \(\left(-\dfrac{b}{a};\ 0\right)\).', r'Đồ thị: đường thẳng đi qua \((0;\ b)\) và \(\left(-\dfrac{b}{a};\ 0\right)\).'),
 (r'A point is on the graph if its coordinates satisfy \(y=ax+b\).', r'Điểm thuộc đồ thị khi tọa độ thỏa mãn \(y=ax+b\).'),
 (r'Key English: linear function, straight line, y-intercept, x-intercept, pass through.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hàm số bậc nhất]], [[đường thẳng|đường thẳng (lớp 8)]], [[tung độ gốc]], [[đi qua]].')]
checks = [
 (r'I can recognize linear functions and their coefficients.', r'Em nhận biết được hàm số bậc nhất và các hệ số.'),
 (r'I can draw the graph through two points.', r'Em vẽ được đồ thị qua hai điểm.'),
 (r'I can find a parameter and use linear functions in real life.', r'Em tìm được tham số và vận dụng vào thực tế.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Linear Function and Its Graph', title_vi='Hàm số bậc nhất và đồ thị của hàm số bậc nhất', topic=TOPIC,
       folder='linear-functions', file='linear-function-graph', catalog_title_vi='Hàm số bậc nhất và đồ thị của hàm số bậc nhất',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Linear functions y = ax + b and their straight-line graphs.', level='Intermediate', minutes=45,
       description_vi='Bài 28 – Hàm số bậc nhất y = ax + b; đồ thị là đường thẳng; tìm tham số; ứng dụng thực tế.',
       tags_vi=['hàm số bậc nhất', 'đồ thị'],
       prerequisites=['g8-linfunc-01'], tags=['linear function', 'graph'], order=280)
