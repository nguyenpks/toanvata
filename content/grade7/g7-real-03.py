# -*- coding: utf-8 -*-
"""Nội dung bài g7-real-03 = Toán 7 KNTT, Bài 7: Tập hợp các số thực – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 2 – Lesson 7 (tr. 24–25)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7
from fig_g7 import NUMLINE
from fractions import Fraction as F

LID = 'g7-real-03'
CH = 'Số thực'
TOPIC = ('Real Numbers', CH)
ensure_vocab([
 ('g7-set-r', 'the set of real numbers', 'tập hợp các số thực', CH, 'The set of real numbers is denoted by R.', '\\(\\mathbb{R}\\)'),
 ('g7-classify', 'classify', 'phân loại', CH, 'Classify each number as rational or irrational.', ''),
 ('g7-distance', 'distance (on a number line)', 'khoảng cách (trên trục số)', CH, 'The distance from −3 to 0 is 3.', ''),
])
load_vocab()

NL = NUMLINE(-3, 3, 1, pts=[(F(-5, 2), '-2{,}5'.replace('{,}', '.')), (F(1414, 1000), '\\sqrt{2}'), (F(5, 2), '2{,}5'.replace('{,}', '.'))],
             cap=('\\(-2.5\\) and \\(2.5\\) are opposite numbers: \\(|-2.5|=|2.5|=2.5\\).', '\\(-2{,}5\\) và \\(2{,}5\\) là hai số đối nhau: \\(|-2{,}5|=|2{,}5|=2{,}5\\).'))
assert abs(F('-3')) + abs(F('1.5')) - abs(F('-0.9')) == F('3.6')

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lessons 5–6', 'Bài 5, 6'))
goals = [
 (r'recognize real numbers and the set \(\mathbb{R}\); classify numbers;', r'nhận biết [[số thực]], [[tập hợp các số thực]] \(\mathbb{R}\); [[phân loại]] các số;'),
 (r'find the opposite and the absolute value of a real number;', r'tìm số đối, [[giá trị tuyệt đối]] của một số thực;'),
 (r'compare and order real numbers; find distances on the number line.', r'so sánh, sắp xếp số thực; tính [[khoảng cách|khoảng cách (trên trục số)]] trên trục số.')]
vocab = [
 (r'<b>real number</b> – rational or irrational; <b>the set of real numbers</b> \(\mathbb{R}\).', r'[[Số thực]] – số hữu tỉ hoặc số vô tỉ; [[tập hợp các số thực]] \(\mathbb{R}\).'),
 (r'<b>absolute value</b> \(|x|\) – the distance from \(x\) to \(0\).', r'[[Giá trị tuyệt đối]] \(|x|\) – khoảng cách từ điểm \(x\) đến điểm \(0\).'),
 (r'<b>classify</b>; <b>distance</b> between two points on the number line.', r'[[Phân loại]]; [[khoảng cách|khoảng cách (trên trục số)]] giữa hai điểm trên trục số.')]
phrases = [
 (r'<b>The absolute value of \(-2.5\) is \(2.5\).</b>', r'Giá trị tuyệt đối của \(-2{,}5\) là \(2{,}5\).'),
 (r'<b>Classify each number as rational or irrational.</b>', r'Phân loại mỗi số là số hữu tỉ hay số vô tỉ.'),
 (r'<b>Every real number is represented by a point on the number line.</b>', r'Mỗi số thực được biểu diễn bởi một điểm trên trục số.')]
review = (T(r'<b>Lessons 1, 6.</b> \(\mathbb{Q}\): rational numbers; \(\sqrt{2}\): irrational.', r'<b>Bài 1, 6.</b> \(\mathbb{Q}\): số hữu tỉ; \(\sqrt{2}\): số vô tỉ.'))

theory = '<h3>7.1 %s</h3>' % TI('Real numbers', 'Số thực')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'Rational and irrational numbers together form the <b>real numbers</b>; the set is \(\mathbb{R}\). \(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\). Each real number is represented by exactly one point on the number line, and each point represents one real number.', r'Số hữu tỉ và số vô tỉ được gọi chung là <b>số thực</b>; tập hợp các số thực kí hiệu là \(\mathbb{R}\). \(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\). Mỗi số thực được biểu diễn bởi đúng một điểm trên trục số và mỗi điểm biểu diễn một số thực.'), NL,
  T(r'Real numbers are compared like decimals; the smaller number lies to the left.', r'So sánh số thực như so sánh số thập phân; số nhỏ hơn nằm bên trái.'))
theory += '<h3>7.2 %s</h3>' % TI('Opposite numbers and absolute value', 'Số đối. Giá trị tuyệt đối')
theory += BOX('mint', ('Absolute value', 'Giá trị tuyệt đối'),
  T(r'\(|x|\) is the distance from \(x\) to \(0\): \(|x|=x\) if \(x\ge 0\); \(|x|=-x\) if \(x\lt 0\). Always \(|x|\ge 0\) and \(|-x|=|x|\). The distance between the points \(a\) and \(b\) is \(|a-b|\).', r'\(|x|\) là khoảng cách từ điểm \(x\) đến điểm \(0\): \(|x|=x\) nếu \(x\ge 0\); \(|x|=-x\) nếu \(x\lt 0\). Luôn có \(|x|\ge 0\) và \(|-x|=|x|\). Khoảng cách giữa hai điểm \(a\) và \(b\) là \(|a-b|\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Classifying', 'Phân loại'),
  T(r'Classify: \(-7\), \(0.(4)\), \(\sqrt{5}\), \(\dfrac{3}{8}\), \(\pi\).', r'Phân loại: \(-7\), \(0{,}(4)\), \(\sqrt{5}\), \(\dfrac{3}{8}\), \(\pi\).'),
  ('Rational: fraction form.', 'Số hữu tỉ: viết được dạng phân số.'),
  [T(r'Rational: \(-7\), \(0.(4)=\dfrac{4}{9}\), \(\dfrac{3}{8}\). Irrational: \(\sqrt{5}\), \(\pi\). All are real numbers.', r'Số hữu tỉ: \(-7\), \(0{,}(4)=\dfrac{4}{9}\), \(\dfrac{3}{8}\). Số vô tỉ: \(\sqrt{5}\), \(\pi\). Tất cả đều là số thực.')],
  T(r'See above.', r'Như trên.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Absolute values', 'Giá trị tuyệt đối'),
  T(r'Calculate \(|-3|+|1.5|-|-0.9|\) and \(|-\sqrt{7}|\).', r'Tính \(|-3|+|1{,}5|-|-0{,}9|\) và \(|-\sqrt{7}|\).'),
  ('Absolute values are non-negative.', 'Giá trị tuyệt đối không âm.'),
  [T(r'\(3+1.5-0.9=3.6\); \(|-\sqrt{7}|=\sqrt{7}\).', r'\(3+1{,}5-0{,}9=3{,}6\); \(|-\sqrt{7}|=\sqrt{7}\).')], T(r'\(3.6\); \(\sqrt{7}\).', r'\(3{,}6\); \(\sqrt{7}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Solving \\(|x|=a\\)', 'Tìm \\(x\\) biết \\(|x|=a\\)'),
  T(r'Find \(x\): (a) \(|x|=2.5\); (b) \(|x|=-1\).', r'Tìm \(x\): (a) \(|x|=2{,}5\); (b) \(|x|=-1\).'),
  ('Distance 2.5 from 0.', 'Cách điểm 0 một khoảng 2,5.'),
  [T(r'(a) \(x=2.5\) or \(x=-2.5\). (b) No \(x\), because \(|x|\ge 0\).', r'(a) \(x=2{,}5\) hoặc \(x=-2{,}5\). (b) Không có \(x\), vì \(|x|\ge 0\).')], T(r'(a) \(\pm 2.5\); (b) none.', r'(a) \(\pm 2{,}5\); (b) không có.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Ordering', 'Sắp xếp'),
  T(r'Arrange in ascending order: \(\sqrt{6}\), \(-2.4\), \(\dfrac{3}{4}\), \(-1.8\). (\(\sqrt{6}\approx 2.45\))', r'Sắp xếp tăng dần: \(\sqrt{6}\), \(-2{,}4\), \(\dfrac{3}{4}\), \(-1{,}8\). (\(\sqrt{6}\approx 2{,}45\))'),
  ('Negatives first.', 'Số âm trước.'),
  [T(r'\(-2.4<-1.8<\dfrac{3}{4}<\sqrt{6}\).', r'\(-2{,}4<-1{,}8<\dfrac{3}{4}<\sqrt{6}\).')], T(r'\(-2.4;\ -1.8;\ \dfrac{3}{4};\ \sqrt{6}\).', r'\(-2{,}4;\ -1{,}8;\ \dfrac{3}{4};\ \sqrt{6}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Distance on a number line', 'Khoảng cách trên trục số'),
  T(r'At 6 a.m. the temperature in Sa Pa was \(-2.5^\circ\)C and at noon it was \(7.5^\circ\)C. By how many degrees did it rise?', r'Lúc 6 giờ sáng nhiệt độ ở Sa Pa là \(-2{,}5^\circ\)C, buổi trưa là \(7{,}5^\circ\)C. Nhiệt độ đã tăng bao nhiêu độ?'),
  ('Distance between \\(-2.5\\) and \\(7.5\\).', 'Khoảng cách giữa \\(-2{,}5\\) và \\(7{,}5\\).'),
  [T(r'\(|7.5-(-2.5)|=10\).', r'\(|7{,}5-(-2{,}5)|=10\).')], T(r'\(10^\circ\)C.', r'\(10^\circ\)C.'))

_SETS = sp_g7.BANK(sp_g7.L7_GROUPS, start=1, seeds=(7071, 7072, 7073))
practice = LEVEL_PRACTICE(sp_g7.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>\(|x|=-x\) means \(|x|\) is negative?</b> No: if \(x\lt 0\) then \(-x>0\).', r'<b>\(|x|=-x\) nghĩa là \(|x|\) âm?</b> Không: nếu \(x\lt 0\) thì \(-x>0\).'),
 (r'<b>Forgetting the negative solution</b> of \(|x|=a\) (\(a>0\)).', r'<b>Quên nghiệm âm</b> khi giải \(|x|=a\) (\(a>0\)).'),
 (r'<b>Thinking \(\mathbb{R}\subset\mathbb{Q}\).</b> It is the other way round.', r'<b>Nghĩ rằng \(\mathbb{R}\subset\mathbb{Q}\).</b> Ngược lại mới đúng.')]
summary = [
 (r'\(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\); real = rational or irrational.', r'\(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\); số thực gồm số hữu tỉ và số vô tỉ.'),
 (r'\(|x|=x\) (\(x\ge 0\)), \(|x|=-x\) (\(x\lt 0\)); \(|x|\ge 0\).', r'\(|x|=x\) (\(x\ge 0\)), \(|x|=-x\) (\(x\lt 0\)); \(|x|\ge 0\).'),
 (r'Distance between \(a\) and \(b\): \(|a-b|\).', r'Khoảng cách giữa \(a\) và \(b\): \(|a-b|\).'),
 (r'Key English: real number, the set of real numbers, absolute value, classify, distance.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[số thực]], [[tập hợp các số thực]], [[giá trị tuyệt đối]], [[phân loại]], [[khoảng cách|khoảng cách (trên trục số)]].')]
checks = [
 (r'I can classify real numbers.', r'Em phân loại được các số thực.'),
 (r'I can find absolute values and solve \(|x|=a\).', r'Em tính được giá trị tuyệt đối và tìm \(x\) biết \(|x|=a\).'),
 (r'I can compare and order real numbers.', r'Em so sánh, sắp xếp được các số thực.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Set of Real Numbers', title_vi='Tập hợp các số thực', topic=TOPIC,
       folder='real-numbers', file='set-of-real-numbers', catalog_title_vi='Tập hợp các số thực',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Real numbers, the set R, absolute value, comparing real numbers.', level='Basic', minutes=45,
       description_vi='Bài 7 – Số thực, tập hợp R, số đối, giá trị tuyệt đối, so sánh số thực.',
       tags_vi=['số thực', 'giá trị tuyệt đối'],
       prerequisites=['g7-real-02'], tags=['real numbers', 'absolute value'], order=70)
