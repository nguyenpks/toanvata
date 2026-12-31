# -*- coding: utf-8 -*-
"""Nội dung bài g8-linfunc-03 = Toán 8 KNTT, Bài 29: Hệ số góc của đường thẳng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 7 – Lesson 29 (tr. 108–110); Mini project "Smart Choice" (tr. 195). Q6: bỏ hai đường thẳng vuông góc."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8f
from coord_g8 import PLANE

LID = 'g8-linfunc-03'
CH = 'Phương trình bậc nhất và hàm số bậc nhất'
TOPIC = ('Linear Equations and Linear Functions', CH)
ensure_vocab([
 ('g8-slope', 'slope', 'hệ số góc', CH, 'The slope of y = 2x + 1 is 2.', ''),
 ('g8-acute', 'acute angle', 'góc nhọn (lớp 8)', CH, 'If a > 0, the line makes an acute angle with Ox.', ''),
 ('g8-obtuse', 'obtuse angle', 'góc tù (lớp 8)', CH, 'If a < 0, the line makes an obtuse angle with Ox.', ''),
 ('g8-rel-pos', 'relative position (of two lines)', 'vị trí tương đối (của hai đường thẳng)', CH, 'Two lines can be parallel, coincident or intersecting.', ''),
 ('g8-coincide', 'coincide', 'trùng nhau', CH, 'y = 2x + 1 and y = 1 + 2x coincide.', ''),
 ('g8-intersect', 'intersect', 'cắt nhau', CH, 'Lines with different slopes intersect.', ''),
])
load_vocab()

KW = dict(xr=(-3, 3), yr=(-3, 4), u=0.42, tick_every=1)
F_PAR = PLANE(dict(KW, lines=[(1, 1, None), (1, -1, None)]), px=200)
F_CUT = PLANE(dict(KW, lines=[(1, 1, None), (-2, 1, None)]), px=200)
F_POS = ('<div style="display:flex;flex-wrap:wrap;gap:6px;justify-content:center">%s%s</div>' % (F_PAR, F_CUT))
assert (100 - 50) / (25 - 15) == 5

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 28', 'Bài 28'))
goals = [
 (r'know the slope \(a\) of the line \(y=ax+b\) and the angle it makes with \(Ox\);', r'biết [[hệ số góc]] \(a\) của đường thẳng \(y=ax+b\) và góc tạo bởi đường thẳng với trục \(Ox\);'),
 (r'decide whether two lines are parallel, coincident or intersecting;', r'xác định [[vị trí tương đối|vị trí tương đối (của hai đường thẳng)]] của hai đường thẳng: song song, [[trùng nhau]], [[cắt nhau]];'),
 (r'find a linear function from its slope and a point; compare two service plans.', r'tìm hàm số bậc nhất biết hệ số góc và một điểm; so sánh hai gói dịch vụ.')]
vocab = [
 (r'<b>slope</b> – the coefficient \(a\) in \(y=ax+b\).', r'[[Hệ số góc]] – hệ số \(a\) trong \(y=ax+b\).'),
 (r'<b>acute angle</b> (\(a>0\)), <b>obtuse angle</b> (\(a<0\)) between the line and \(Ox\).', r'[[Góc nhọn|góc nhọn (lớp 8)]] (\(a>0\)), [[góc tù|góc tù (lớp 8)]] (\(a<0\)) tạo bởi đường thẳng và trục \(Ox\).'),
 (r'<b>parallel</b>, <b>coincide</b>, <b>intersect</b> – the three relative positions.', r'Song song, [[trùng nhau]], [[cắt nhau]] – ba vị trí tương đối.')]
phrases = [
 (r'<b>The slope of the line is 2.</b>', r'Hệ số góc của đường thẳng là 2.'),
 (r'<b>The line makes an acute angle with the \(x\)-axis.</b>', r'Đường thẳng tạo với trục \(Ox\) một góc nhọn.'),
 (r'<b>The two lines are parallel because they have the same slope and different \(y\)-intercepts.</b>', r'Hai đường thẳng song song vì có cùng hệ số góc và tung độ gốc khác nhau.'),
 (r'<b>The lines intersect at \((5;\ 125)\).</b>', r'Hai đường thẳng cắt nhau tại điểm \((5;\ 125)\).')]
review = (T(r'<b>Lesson 28.</b> The graph of \(y=ax+b\) (\(a\ne 0\)) is a straight line through \((0;\ b)\).', r'<b>Bài 28.</b> Đồ thị của \(y=ax+b\) (\(a\ne 0\)) là đường thẳng đi qua \((0;\ b)\).'))

theory = '<h3>29.1 %s</h3>' % TI('Slope', 'Hệ số góc')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'\(a\) is the <b>slope</b> of the line \(y=ax+b\) (\(a\ne 0\)).', r'\(a\) gọi là <b>hệ số góc</b> của đường thẳng \(y=ax+b\) (\(a\ne 0\)).'),
  T(r'If \(a>0\), the line makes an acute angle with \(Ox\); if \(a<0\), an obtuse angle. The larger \(|a|\), the steeper the line.', r'Nếu \(a>0\) thì góc tạo bởi đường thẳng và trục \(Ox\) là góc nhọn; nếu \(a<0\) thì là góc tù.'))
theory += '<h3>29.2 %s</h3>' % TI('Two lines', 'Vị trí tương đối của hai đường thẳng')
theory += BOX('mint', ('For \\(d: y=ax+b\\) and \\(d\': y=a\'x+b\'\\)', 'Với \\(d: y=ax+b\\) và \\(d\': y=a\'x+b\'\\)'),
  T(r'Parallel: \(a=a^{\prime}\) and \(b\ne b^{\prime}\). Coincident: \(a=a^{\prime}\) and \(b=b^{\prime}\). Intersecting: \(a\ne a^{\prime}\).', r'Song song: \(a=a^{\prime}\) và \(b\ne b^{\prime}\). Trùng nhau: \(a=a^{\prime}\) và \(b=b^{\prime}\). Cắt nhau: \(a\ne a^{\prime}\).'),
  F_POS,
  T(r'Left: \(y=x+1\) and \(y=x-1\) are parallel. Right: \(y=x+1\) and \(y=-2x+1\) intersect at \((0;\ 1)\).', r'Trái: \(y=x+1\) và \(y=x-1\) song song. Phải: \(y=x+1\) và \(y=-2x+1\) cắt nhau tại \((0;\ 1)\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Slope and angle', 'Hệ số góc và góc'),
  T(r'Find the slope of \(y=3-2x\). Is its angle with \(Ox\) acute or obtuse?', r'Tìm hệ số góc của đường thẳng \(y=3-2x\). Góc tạo bởi đường thẳng và \(Ox\) là góc nhọn hay góc tù?'),
  (r'\(a\) is the coefficient of \(x\).', r'\(a\) là hệ số của \(x\).'),
  [T(r'\(a=-2<0\), so the angle is obtuse.', r'\(a=-2<0\) nên góc tạo thành là góc tù.')],
  T(r'Slope \(-2\); obtuse.', r'Hệ số góc \(-2\); góc tù.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Relative positions', 'Vị trí tương đối'),
  T(r'Compare the lines \(d_1: y=2x+1\), \(d_2: y=2x-3\), \(d_3: y=-x+1\).', r'Xét vị trí tương đối của các đường thẳng \(d_1: y=2x+1\), \(d_2: y=2x-3\), \(d_3: y=-x+1\).'),
  ('Compare slopes, then intercepts.', 'So sánh hệ số góc rồi tung độ gốc.'),
  [T(r'\(d_1\parallel d_2\) (\(2=2\), \(1\ne -3\)); \(d_1\) and \(d_3\) intersect (\(2\ne -1\)); \(d_2\) and \(d_3\) intersect.', r'\(d_1\parallel d_2\) (\(2=2\), \(1\ne -3\)); \(d_1\) cắt \(d_3\) (\(2\ne -1\)); \(d_2\) cắt \(d_3\).')],
  T(r'\(d_1\parallel d_2\); the others intersect.', r'\(d_1\parallel d_2\); các cặp còn lại cắt nhau.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Finding \\(m\\)', 'Tìm \\(m\\)'),
  T(r'Find \(m\) so that \(y=(m+1)x+2\) is parallel to \(y=3x-1\).', r'Tìm \(m\) để đường thẳng \(y=(m+1)x+2\) song song với đường thẳng \(y=3x-1\).'),
  ('Equal slopes, different intercepts.', 'Hệ số góc bằng nhau, tung độ gốc khác nhau.'),
  [T(r'\(m+1=3\Leftrightarrow m=2\); and \(2\ne -1\). ✓', r'\(m+1=3\Leftrightarrow m=2\); và \(2\ne -1\). ✓')],
  T(r'\(m=2\).', r'\(m=2\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Slope and a point', 'Biết hệ số góc và một điểm'),
  T(r'Find the linear function whose graph has slope \(-3\) and passes through \(M(1;\ 4)\).', r'Tìm hàm số bậc nhất có đồ thị với hệ số góc \(-3\) và đi qua điểm \(M(1;\ 4)\).'),
  (r'Write \(y=-3x+b\), then find \(b\).', r'Viết \(y=-3x+b\) rồi tìm \(b\).'),
  [T(r'\(4=-3\cdot 1+b\Leftrightarrow b=7\).', r'\(4=-3\cdot 1+b\Leftrightarrow b=7\).')],
  T(r'\(y=-3x+7\).', r'\(y=-3x+7\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Smart Choice', 'Lựa chọn thông minh'),
  T(r'Plan A: 50 thousand dong a month plus 25 thousand dong per GB. Plan B: 100 thousand dong a month plus 15 thousand dong per GB. When do they cost the same? Which plan is cheaper for 8 GB?', r'Gói A: 50 nghìn đồng mỗi tháng cộng 25 nghìn đồng mỗi GB. Gói B: 100 nghìn đồng mỗi tháng cộng 15 nghìn đồng mỗi GB. Khi nào hai gói bằng nhau? Dùng 8 GB thì gói nào rẻ hơn?'),
  ('Find the intersection of the two lines.', 'Tìm giao điểm của hai đường thẳng.'),
  [T(r'\(y_A=25x+50\), \(y_B=15x+100\); \(25x+50=15x+100\Leftrightarrow x=5\).', r'\(y_A=25x+50\), \(y_B=15x+100\); \(25x+50=15x+100\Leftrightarrow x=5\).'),
   T(r'For 8 GB: \(y_A=250\), \(y_B=220\); plan B is cheaper.', r'Với 8 GB: \(y_A=250\), \(y_B=220\); gói B rẻ hơn.')],
  T(r'Equal at 5 GB; plan B for 8 GB.', r'Bằng nhau khi dùng 5 GB; dùng 8 GB nên chọn gói B.'))

_SETS = sp_g8f.BANK(sp_g8f.L29_GROUPS, start=1, seeds=(8291, 8292, 8293))
practice = LEVEL_PRACTICE(sp_g8f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Taking \(b\) as the slope.</b> In \(y=3-2x\) the slope is \(-2\).', r'<b>Lấy \(b\) làm hệ số góc.</b> Trong \(y=3-2x\), hệ số góc là \(-2\).'),
 (r'<b>Parallel or coincident?</b> Equal slopes and equal intercepts mean the lines coincide.', r'<b>Song song hay trùng nhau?</b> Cùng hệ số góc và cùng tung độ gốc thì trùng nhau.'),
 (r'<b>Forgetting \(a\ne 0\)</b> when the slope contains \(m\).', r'<b>Quên điều kiện \(a\ne 0\)</b> khi hệ số góc chứa \(m\).'),
 (r'<b>Comparing plans at one value only.</b> The cheaper plan changes at the intersection point.', r'<b>So sánh hai gói tại một giá trị.</b> Gói rẻ hơn thay đổi tại giao điểm.')]
summary = [
 (r'Slope of \(y=ax+b\): \(a\); \(a>0\) acute, \(a<0\) obtuse.', r'Hệ số góc của \(y=ax+b\): \(a\); \(a>0\) góc nhọn, \(a<0\) góc tù.'),
 (r'Parallel: \(a=a^{\prime}\), \(b\ne b^{\prime}\); coincident: \(a=a^{\prime}\), \(b=b^{\prime}\); intersecting: \(a\ne a^{\prime}\).', r'Song song: \(a=a^{\prime}\), \(b\ne b^{\prime}\); trùng nhau: \(a=a^{\prime}\), \(b=b^{\prime}\); cắt nhau: \(a\ne a^{\prime}\).'),
 (r'Line with slope \(a\) through \(M(x_0;\ y_0)\): \(b=y_0-ax_0\).', r'Đường thẳng hệ số góc \(a\) đi qua \(M(x_0;\ y_0)\): \(b=y_0-ax_0\).'),
 (r'Key English: slope, acute / obtuse angle, parallel, coincide, intersect, relative position.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hệ số góc]], [[góc nhọn|góc nhọn (lớp 8)]], [[góc tù|góc tù (lớp 8)]], [[trùng nhau]], [[cắt nhau]], [[vị trí tương đối|vị trí tương đối (của hai đường thẳng)]].')]
checks = [
 (r'I can find the slope and the type of angle with \(Ox\).', r'Em tìm được hệ số góc và loại góc tạo với \(Ox\).'),
 (r'I can decide the relative position of two lines.', r'Em xác định được vị trí tương đối của hai đường thẳng.'),
 (r'I can find a linear function from its slope and a point.', r'Em tìm được hàm số bậc nhất biết hệ số góc và một điểm.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Slope of a Line', title_vi='Hệ số góc của đường thẳng', topic=TOPIC,
       folder='linear-functions', file='slope', catalog_title_vi='Hệ số góc của đường thẳng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Slope of a line; parallel, coincident and intersecting lines.', level='Intermediate', minutes=45,
       description_vi='Bài 29 – Hệ số góc; góc tạo bởi đường thẳng và trục Ox; vị trí tương đối của hai đường thẳng.',
       tags_vi=['hệ số góc', 'vị trí tương đối'],
       prerequisites=['g8-linfunc-02'], tags=['slope', 'parallel lines'], order=290)
