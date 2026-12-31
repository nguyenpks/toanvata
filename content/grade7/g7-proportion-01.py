# -*- coding: utf-8 -*-
"""Nội dung bài g7-proportion-01 = Toán 7 KNTT, Bài 20: Tỉ lệ thức – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 6 – Lesson 20 (tr. 74–75)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7c
from fractions import Fraction as F

LID = 'g7-proportion-01'
CH = 'Tỉ lệ thức và đại lượng tỉ lệ'
TOPIC = ('Proportions and Proportional Quantities', CH)
ensure_vocab([
 ('g7-proportion', 'proportion', 'tỉ lệ thức', CH, '4/6 = 10/15 is a proportion.', '\\(\\dfrac{a}{b}=\\dfrac{c}{d}\\)'),
 ('g7-extremes', 'extremes (of a proportion)', 'ngoại tỉ', CH, 'In a/b = c/d, a and d are the extremes.', ''),
 ('g7-means', 'means (of a proportion)', 'trung tỉ', CH, 'In a/b = c/d, b and c are the means.', ''),
 ('g7-equiv-ratio', 'equivalent ratios', 'tỉ số bằng nhau', CH, '2:3 and 4:6 are equivalent ratios.', ''),
])
load_vocab()
assert F(4, 6) == F(10, 15) and 4 * 15 == 6 * 10 and F(120 * 8, 3) == 320 and 3 * 500000 == 1500000

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Ratios in grade 6', 'Tỉ số lớp 6'))
goals = [
 (r'recognize a proportion, its extremes and its means;', r'nhận biết [[tỉ lệ thức]], các [[ngoại tỉ]] và [[trung tỉ]];'),
 (r'use the property of proportions (cross products are equal) and form proportions from an equality \(ad=bc\);', r'vận dụng tính chất của tỉ lệ thức ([[tích chéo|tích chéo (tỉ lệ thức)]] bằng nhau) và lập tỉ lệ thức từ đẳng thức \(ad=bc\);'),
 (r'find an unknown term and solve real-life ratio problems.', r'tìm số hạng chưa biết của tỉ lệ thức và giải bài toán thực tế về [[tỉ số]].')]
vocab = [
 (r'<b>ratio</b> \(a:b=\dfrac{a}{b}\); <b>equivalent ratios</b>.', r'[[Tỉ số]] \(a:b=\dfrac{a}{b}\); [[tỉ số bằng nhau]].'),
 (r'<b>proportion</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) (also written \(a:b=c:d\)).', r'[[Tỉ lệ thức]] \(\dfrac{a}{b}=\dfrac{c}{d}\) (còn viết \(a:b=c:d\)).'),
 (r'<b>extremes</b> \(a, d\); <b>means</b> \(b, c\); <b>cross products</b> \(ad\), \(bc\).', r'[[Ngoại tỉ]] \(a, d\); [[trung tỉ]] \(b, c\); [[tích chéo|tích chéo (tỉ lệ thức)]] \(ad\), \(bc\).')]
phrases = [
 (r'<b>4 is to 6 as 10 is to 15.</b>', r'4 so với 6 bằng 10 so với 15 (\(4:6=10:15\)).'),
 (r'<b>The cross products are equal, so the ratios form a proportion.</b>', r'Tích chéo bằng nhau nên hai tỉ số lập thành tỉ lệ thức.'),
 (r'<b>Solve for \(x\) by cross-multiplying.</b>', r'Tìm \(x\) bằng cách nhân chéo.')]
review = T(r'<b>Grade 6.</b> Equal fractions: \(\dfrac{a}{b}=\dfrac{c}{d}\) if \(ad=bc\).', r'<b>Lớp 6.</b> Hai phân số bằng nhau: \(\dfrac{a}{b}=\dfrac{c}{d}\) nếu \(ad=bc\).')

theory = '<h3>20.1 %s</h3>' % TI('Proportions', 'Tỉ lệ thức')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'A <b>proportion</b> is an equation stating that two ratios are equal: \(\dfrac{a}{b}=\dfrac{c}{d}\) (\(b, d\ne 0\)), also written \(a:b=c:d\).', r'<b>Tỉ lệ thức</b> là đẳng thức của hai tỉ số: \(\dfrac{a}{b}=\dfrac{c}{d}\) (\(b, d\ne 0\)), còn viết \(a:b=c:d\).'),
  T(r'\(a\) and \(d\) are the <b>extremes</b>; \(b\) and \(c\) are the <b>means</b>.', r'\(a\) và \(d\) là các <b>ngoại tỉ</b>; \(b\) và \(c\) là các <b>trung tỉ</b>.'))
theory += '<h3>20.2 %s</h3>' % TI('Properties of proportions', 'Tính chất của tỉ lệ thức')
theory += BOX('mint', ('Property 1', 'Tính chất 1'),
  T(r'If \(\dfrac{a}{b}=\dfrac{c}{d}\) then \(ad=bc\): the product of the extremes equals the product of the means (the <b>cross products</b> are equal).', r'Nếu \(\dfrac{a}{b}=\dfrac{c}{d}\) thì \(ad=bc\): tích hai ngoại tỉ bằng tích hai trung tỉ (<b>tích chéo</b> bằng nhau).'),
  T(r'Consequence: \(x=\dfrac{bc}{d}\) if \(\dfrac{x}{b}=\dfrac{c}{d}\); \(x=\dfrac{ad}{c}\) if \(\dfrac{a}{x}=\dfrac{c}{d}\).', r'Hệ quả: nếu \(\dfrac{x}{b}=\dfrac{c}{d}\) thì \(x=\dfrac{bc}{d}\); nếu \(\dfrac{a}{x}=\dfrac{c}{d}\) thì \(x=\dfrac{ad}{c}\).'))
theory += BOX('yellow', ('Property 2', 'Tính chất 2'),
  T(r'If \(ad=bc\) with \(a, b, c, d\ne 0\), we can form four proportions: \(\dfrac{a}{b}=\dfrac{c}{d}\), \(\dfrac{a}{c}=\dfrac{b}{d}\), \(\dfrac{d}{b}=\dfrac{c}{a}\), \(\dfrac{d}{c}=\dfrac{b}{a}\).', r'Nếu \(ad=bc\) với \(a, b, c, d\ne 0\) thì ta có bốn tỉ lệ thức: \(\dfrac{a}{b}=\dfrac{c}{d}\), \(\dfrac{a}{c}=\dfrac{b}{d}\), \(\dfrac{d}{b}=\dfrac{c}{a}\), \(\dfrac{d}{c}=\dfrac{b}{a}\).'),
  T(r'Tip: the two extremes must stay on a diagonal, the two means on the other diagonal.', r'Mẹo: hai ngoại tỉ luôn nằm trên một đường chéo, hai trung tỉ nằm trên đường chéo còn lại.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Is it a proportion?', 'Có lập thành tỉ lệ thức không?'),
  T(r'Do \(\dfrac{4}{6}\) and \(\dfrac{10}{15}\) form a proportion? What about \(4:5\) and \(12:16\)? Name the extremes and the means of the proportion.', r'\(\dfrac{4}{6}\) và \(\dfrac{10}{15}\) có lập thành tỉ lệ thức không? Còn \(4:5\) và \(12:16\)? Chỉ ra ngoại tỉ, trung tỉ của tỉ lệ thức.'),
  ('Compare cross products.', 'So sánh tích chéo.'),
  [T(r'\(4\cdot 15=60\), \(6\cdot 10=60\): equal, so \(\dfrac{4}{6}=\dfrac{10}{15}\). Extremes 4 and 15; means 6 and 10.', r'\(4\cdot 15=60\), \(6\cdot 10=60\): bằng nhau nên \(\dfrac{4}{6}=\dfrac{10}{15}\). Ngoại tỉ 4 và 15; trung tỉ 6 và 10.'),
   T(r'\(4\cdot 16=64\ne 5\cdot 12=60\): \(4:5\) and \(12:16\) do not form a proportion.', r'\(4\cdot 16=64\ne 5\cdot 12=60\): \(4:5\) và \(12:16\) không lập thành tỉ lệ thức.')],
  T(r'Yes; no.', r'Có; không.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Find the unknown term', 'Tìm số hạng chưa biết'),
  T(r'Find \(x\): a) \(\dfrac{x}{4}=\dfrac{15}{12}\); b) \(\dfrac{-6}{x}=\dfrac{9}{1.5}\).', r'Tìm \(x\): a) \(\dfrac{x}{4}=\dfrac{15}{12}\); b) \(\dfrac{-6}{x}=\dfrac{9}{1{,}5}\).'),
  ('Cross-multiply.', 'Nhân chéo.'),
  [T(r'a) \(12x=4\cdot 15=60\Rightarrow x=5\).', r'a) \(12x=4\cdot 15=60\Rightarrow x=5\).'),
   T(r'b) \(9x=-6\cdot 1.5=-9\Rightarrow x=-1\).', r'b) \(9x=-6\cdot 1{,}5=-9\Rightarrow x=-1\).')],
  T(r'a) \(x=5\); b) \(x=-1\).', r'a) \(x=5\); b) \(x=-1\).'))
assert F(4 * 15, 12) == 5 and F(-6) * F(3, 2) / 9 == -1
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Forming proportions', 'Lập tỉ lệ thức'),
  T(r'From the equality \(2\cdot 15=5\cdot 6\), write all the proportions.', r'Từ đẳng thức \(2\cdot 15=5\cdot 6\), hãy lập tất cả các tỉ lệ thức.'),
  ('Extremes 2, 15; means 5, 6.', 'Ngoại tỉ 2, 15; trung tỉ 5, 6.'),
  [T(r'\(\dfrac{2}{5}=\dfrac{6}{15}\); \(\dfrac{2}{6}=\dfrac{5}{15}\); \(\dfrac{15}{5}=\dfrac{6}{2}\); \(\dfrac{15}{6}=\dfrac{5}{2}\).', r'\(\dfrac{2}{5}=\dfrac{6}{15}\); \(\dfrac{2}{6}=\dfrac{5}{15}\); \(\dfrac{15}{5}=\dfrac{6}{2}\); \(\dfrac{15}{6}=\dfrac{5}{2}\).')],
  T(r'Four proportions.', r'Bốn tỉ lệ thức.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('A road trip', 'Chuyến đi'),
  T(r'Before lunch a family drove 120 km, which is \(\dfrac{3}{8}\) of their trip. How long is the whole trip?', r'Trước bữa trưa, một gia đình đi được 120 km, bằng \(\dfrac{3}{8}\) quãng đường. Cả quãng đường dài bao nhiêu ki-lô-mét?'),
  ('Let \\(x\\) be the whole trip.', 'Gọi \\(x\\) là cả quãng đường.'),
  [T(r'\(\dfrac{120}{x}=\dfrac{3}{8}\Rightarrow 3x=120\cdot 8=960\Rightarrow x=320\).', r'\(\dfrac{120}{x}=\dfrac{3}{8}\Rightarrow 3x=120\cdot 8=960\Rightarrow x=320\).')],
  T(r'320 km.', r'320 km.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Map scale and lemonade', 'Tỉ lệ bản đồ, pha nước chanh'),
  T(r'a) On a map with scale \(1:500\,000\), two towns are 3 cm apart. What is the real distance? b) A lemonade recipe uses 2 parts lemon juice to 5 parts water. How much water goes with 300 ml of lemon juice?',
    r'a) Trên bản đồ tỉ lệ \(1:500\,000\), hai thị trấn cách nhau 3 cm. Khoảng cách thực tế là bao nhiêu? b) Pha nước chanh theo tỉ lệ 2 phần nước cốt chanh với 5 phần nước. Với 300 ml nước cốt chanh cần bao nhiêu nước?'),
  ('Write a proportion for each.', 'Lập tỉ lệ thức cho mỗi câu.'),
  [T(r'a) \(\dfrac{1}{500\,000}=\dfrac{3}{x}\Rightarrow x=1\,500\,000\) cm \(=15\) km.', r'a) \(\dfrac{1}{500\,000}=\dfrac{3}{x}\Rightarrow x=1\,500\,000\) cm \(=15\) km.'),
   T(r'b) \(\dfrac{2}{5}=\dfrac{300}{x}\Rightarrow x=\dfrac{5\cdot 300}{2}=750\) ml.', r'b) \(\dfrac{2}{5}=\dfrac{300}{x}\Rightarrow x=\dfrac{5\cdot 300}{2}=750\) ml.')],
  T(r'15 km; 750 ml.', r'15 km; 750 ml.'))
assert 5 * 300 // 2 == 750 and 1500000 // 100000 == 15

_SETS = sp_g7c.BANK(sp_g7c.L20_GROUPS, start=1, seeds=(7201, 7202, 7203))
practice = LEVEL_PRACTICE(sp_g7c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Multiplying straight across</b> (\(a\cdot c\) and \(b\cdot d\)) instead of crosswise (\(a\cdot d\) and \(b\cdot c\)).', r'<b>Nhân thẳng hàng</b> (\(a\cdot c\) và \(b\cdot d\)) thay vì nhân chéo (\(a\cdot d\) và \(b\cdot c\)).'),
 (r'<b>Wrong proportion from \(ad=bc\):</b> \(\dfrac{a}{b}=\dfrac{d}{c}\) is not correct – the extremes must be on one diagonal.', r'<b>Lập sai tỉ lệ thức từ \(ad=bc\):</b> \(\dfrac{a}{b}=\dfrac{d}{c}\) là sai – hai ngoại tỉ phải nằm trên một đường chéo.'),
 (r'<b>Mixing units</b> in a ratio problem (cm on the map, km in reality).', r'<b>Không đổi cùng đơn vị</b> trong bài toán tỉ số (cm trên bản đồ, km thực tế).')]
summary = [
 (r'Proportion: \(\dfrac{a}{b}=\dfrac{c}{d}\); extremes \(a, d\); means \(b, c\).', r'Tỉ lệ thức: \(\dfrac{a}{b}=\dfrac{c}{d}\); ngoại tỉ \(a, d\); trung tỉ \(b, c\).'),
 (r'\(\dfrac{a}{b}=\dfrac{c}{d}\Rightarrow ad=bc\); from \(ad=bc\) we get four proportions.', r'\(\dfrac{a}{b}=\dfrac{c}{d}\Rightarrow ad=bc\); từ \(ad=bc\) lập được bốn tỉ lệ thức.'),
 (r'Unknown term: cross-multiply and divide.', r'Tìm số hạng chưa biết: nhân chéo rồi chia.'),
 (r'Key English: ratio, proportion, equivalent ratios, extremes, means, cross products.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tỉ số]], [[tỉ lệ thức]], [[tỉ số bằng nhau]], [[ngoại tỉ]], [[trung tỉ]], [[tích chéo|tích chéo (tỉ lệ thức)]].')]
checks = [
 (r'I can check whether two ratios form a proportion.', r'Em kiểm tra được hai tỉ số có lập thành tỉ lệ thức không.'),
 (r'I can find an unknown term of a proportion.', r'Em tìm được số hạng chưa biết của tỉ lệ thức.'),
 (r'I can form proportions from \(ad=bc\) and solve ratio problems.', r'Em lập được tỉ lệ thức từ \(ad=bc\) và giải được bài toán tỉ số.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Proportions', title_vi='Tỉ lệ thức', topic=TOPIC,
       folder='proportions', file='proportions', catalog_title_vi='Tỉ lệ thức',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Proportions, extremes and means; cross products; finding an unknown term; ratio problems.', level='Basic', minutes=45,
       description_vi='Bài 20 – Tỉ lệ thức, ngoại tỉ, trung tỉ; tính chất tích chéo; tìm số hạng chưa biết; bài toán tỉ số.',
       tags_vi=['tỉ lệ thức', 'tỉ số'],
       prerequisites=['g7-data-03'], tags=['proportion', 'ratio'], order=200)
