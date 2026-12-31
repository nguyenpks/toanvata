# -*- coding: utf-8 -*-
"""Nội dung bài g6-fractions-03 = Toán 6 KNTT, Bài 25: Phép cộng và phép trừ phân số – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 6 – Lesson 25."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6e

LID = 'g6-fractions-03'
CH = 'Phân số'
TOPIC = ('Fractions', CH)
load_vocab()

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Comparing fractions (Lesson 24)', 'So sánh phân số (Bài 24)'))
goals = [
 (r'add and subtract fractions with the same or different denominators;', r'cộng, trừ hai phân số cùng mẫu, khác mẫu;'),
 (r'find the opposite number of a fraction; use the properties of addition to calculate quickly;', r'tìm [[số đối]] của một phân số; dùng [[tính chất giao hoán]], [[tính chất kết hợp]] để tính nhanh;'),
 (r'solve real problems with fractions (garden areas, lengths).', r'giải bài toán thực tế với phân số (diện tích vườn, độ dài).')]
vocab = [
 (r'<b>sum</b>, <b>difference</b>, <b>common denominator</b>.', r'[[Tổng]], [[hiệu]], [[mẫu chung]].'),
 (r'<b>opposite number</b>: \(-\dfrac{a}{b}\) is the opposite of \(\dfrac{a}{b}\).', r'[[Số đối]]: \(-\dfrac{a}{b}\) là số đối của \(\dfrac{a}{b}\).'),
 (r'<b>commutative</b>, <b>associative</b> properties; <b>parentheses</b>.', r'[[Tính chất giao hoán]], [[tính chất kết hợp]]; [[dấu ngoặc]].')]
phrases = [
 (r'<b>To add fractions with the same denominator, add the numerators and keep the denominator.</b>', r'Muốn cộng hai phân số cùng mẫu, ta cộng các tử và giữ nguyên mẫu.'),
 (r'<b>To add fractions with different denominators, first write them with a common denominator.</b>', r'Muốn cộng hai phân số khác mẫu, trước hết ta quy đồng mẫu.'),
 (r'<b>Two opposite fractions add up to 0.</b>', r'Tổng của hai phân số đối nhau bằng 0.')]
review = T(r'<b>Lesson 24.</b> Writing fractions with a common denominator. <b>Lesson 14.</b> Adding integers.', r'<b>Bài 24.</b> Quy đồng mẫu phân số. <b>Bài 14.</b> Cộng số nguyên.')

theory = '<h3>25.1 %s</h3>' % TI('Adding fractions', 'Phép cộng phân số')
theory += BOX('blue', ('Rules', 'Quy tắc'),
  T(r'<b>Same denominator:</b> \(\dfrac{a}{m}+\dfrac{b}{m}=\dfrac{a+b}{m}\). <b>Different denominators:</b> write them with a common denominator first: \(\dfrac{-1}{4}+\dfrac{5}{7}=\dfrac{-7}{28}+\dfrac{20}{28}=\dfrac{13}{28}\).', r'<b>Cùng mẫu:</b> \(\dfrac{a}{m}+\dfrac{b}{m}=\dfrac{a+b}{m}\). <b>Khác mẫu:</b> quy đồng mẫu rồi cộng: \(\dfrac{-1}{4}+\dfrac{5}{7}=\dfrac{-7}{28}+\dfrac{20}{28}=\dfrac{13}{28}\).'),
  T(r'Addition of fractions is commutative and associative; \(\dfrac{a}{b}+0=\dfrac{a}{b}\). Always give the answer in simplest form.', r'Phép cộng phân số có tính chất giao hoán, kết hợp; \(\dfrac{a}{b}+0=\dfrac{a}{b}\). Kết quả nên viết ở dạng tối giản.'))
theory += '<h3>25.2 %s</h3>' % TI('Opposite numbers and subtraction', 'Số đối. Phép trừ phân số')
theory += BOX('mint', ('Subtract = add the opposite', 'Trừ là cộng với số đối'),
  T(r'Two fractions are <b>opposite</b> if their sum is 0: the opposite of \(\dfrac{a}{b}\) is \(-\dfrac{a}{b}=\dfrac{-a}{b}=\dfrac{a}{-b}\).', r'Hai phân số gọi là <b>đối nhau</b> nếu tổng của chúng bằng 0: số đối của \(\dfrac{a}{b}\) là \(-\dfrac{a}{b}=\dfrac{-a}{b}=\dfrac{a}{-b}\).'),
  T(r'\(\dfrac{a}{b}-\dfrac{c}{d}=\dfrac{a}{b}+\left(-\dfrac{c}{d}\right)\). The bracket rules of integers also hold for fractions.', r'\(\dfrac{a}{b}-\dfrac{c}{d}=\dfrac{a}{b}+\left(-\dfrac{c}{d}\right)\). Quy tắc dấu ngoặc của số nguyên cũng đúng với phân số.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Add and subtract', 'Cộng, trừ'),
  T(r'Calculate (simplest form): a) \(\dfrac{-1}{15}+\dfrac{4}{15}\); b) \(\dfrac{-1}{4}-\dfrac{5}{7}\).', r'Tính (kết quả tối giản): a) \(\dfrac{-1}{15}+\dfrac{4}{15}\); b) \(\dfrac{-1}{4}-\dfrac{5}{7}\).'),
  ('Same denominator? Otherwise use the LCM.', 'Cùng mẫu chưa? Nếu chưa, dùng BCNN.'),
  [T(r'a) \(\dfrac{-1+4}{15}=\dfrac{3}{15}=\dfrac{1}{5}\).', r'a) \(\dfrac{-1+4}{15}=\dfrac{3}{15}=\dfrac{1}{5}\).'),
   T(r'b) \(\dfrac{-7}{28}-\dfrac{20}{28}=\dfrac{-27}{28}\).', r'b) \(\dfrac{-7}{28}-\dfrac{20}{28}=\dfrac{-27}{28}\).')],
  T(r'\(\dfrac{1}{5}\); \(\dfrac{-27}{28}\).', r'\(\dfrac{1}{5}\); \(\dfrac{-27}{28}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Opposite numbers', 'Số đối'),
  T(r'Write the opposite numbers of \(\dfrac{1}{5}\); \(-\dfrac{3}{7}\); \(\dfrac{23}{-5}\); 0.', r'Tìm số đối của các số \(\dfrac{1}{5}\); \(-\dfrac{3}{7}\); \(\dfrac{23}{-5}\); 0.'),
  ('Their sum must be 0.', 'Tổng của chúng phải bằng 0.'),
  [T(r'\(-\dfrac{1}{5}\); \(\dfrac{3}{7}\); \(\dfrac{23}{5}\) (because \(\dfrac{23}{-5}=-\dfrac{23}{5}\)); 0.', r'\(-\dfrac{1}{5}\); \(\dfrac{3}{7}\); \(\dfrac{23}{5}\) (vì \(\dfrac{23}{-5}=-\dfrac{23}{5}\)); 0.')],
  T(r'See the steps.', r'Xem lời giải.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Calculate quickly', 'Tính nhanh'),
  T(r'Calculate quickly: a) \(\dfrac{-3}{11}+\dfrac{10}{7}-\dfrac{8}{11}\); b) \(\dfrac{2}{5}+\dfrac{3}{7}-\dfrac{2}{5}+\dfrac{-10}{7}\).', r'Tính nhanh: a) \(\dfrac{-3}{11}+\dfrac{10}{7}-\dfrac{8}{11}\); b) \(\dfrac{2}{5}+\dfrac{3}{7}-\dfrac{2}{5}+\dfrac{-10}{7}\).'),
  ('Group fractions with the same denominator.', 'Nhóm các phân số cùng mẫu.'),
  [T(r'a) \(\left(\dfrac{-3}{11}-\dfrac{8}{11}\right)+\dfrac{10}{7}=-1+\dfrac{10}{7}=\dfrac{3}{7}\).', r'a) \(\left(\dfrac{-3}{11}-\dfrac{8}{11}\right)+\dfrac{10}{7}=-1+\dfrac{10}{7}=\dfrac{3}{7}\).'),
   T(r'b) \(\left(\dfrac{2}{5}-\dfrac{2}{5}\right)+\left(\dfrac{3}{7}+\dfrac{-10}{7}\right)=0+(-1)=-1\).', r'b) \(\left(\dfrac{2}{5}-\dfrac{2}{5}\right)+\left(\dfrac{3}{7}+\dfrac{-10}{7}\right)=0+(-1)=-1\).')],
  T(r'\(\dfrac{3}{7}\); \(-1\).', r'\(\dfrac{3}{7}\); \(-1\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('School garden', 'Vườn trường'),
  T(r'Students use \(\dfrac{1}{4}\) of the school garden for tomatoes and \(\dfrac{3}{8}\) for carrots. a) What fraction of the garden is used for these vegetables? b) What fraction is left?', r'Học sinh dùng \(\dfrac{1}{4}\) diện tích vườn trường để trồng cà chua và \(\dfrac{3}{8}\) diện tích để trồng cà rốt. a) Hai loại rau đó chiếm bao nhiêu phần diện tích vườn? b) Phần còn lại chiếm bao nhiêu?'),
  ('The whole garden is 1.', 'Cả khu vườn ứng với 1.'),
  [T(r'a) \(\dfrac{1}{4}+\dfrac{3}{8}=\dfrac{2}{8}+\dfrac{3}{8}=\dfrac{5}{8}\).', r'a) \(\dfrac{1}{4}+\dfrac{3}{8}=\dfrac{2}{8}+\dfrac{3}{8}=\dfrac{5}{8}\).'),
   T(r'b) \(1-\dfrac{5}{8}=\dfrac{3}{8}\).', r'b) \(1-\dfrac{5}{8}=\dfrac{3}{8}\).')],
  T(r'\(\dfrac{5}{8}\); \(\dfrac{3}{8}\).', r'\(\dfrac{5}{8}\); \(\dfrac{3}{8}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('A piece of wood', 'Thanh gỗ'),
  T(r'Khoa has a 5 m piece of wood. He cuts off two pieces: \(\dfrac{3}{8}\) m and \(\dfrac{7}{5}\) m long. How long is the piece left?', r'Bạn Khoa có một thanh gỗ dài 5 m. Bạn cắt đi hai đoạn dài \(\dfrac{3}{8}\) m và \(\dfrac{7}{5}\) m. Đoạn còn lại dài bao nhiêu mét?'),
  ('Subtract both pieces; common denominator 40.', 'Trừ cả hai đoạn; mẫu chung 40.'),
  [T(r'\(5-\dfrac{3}{8}-\dfrac{7}{5}=\dfrac{200}{40}-\dfrac{15}{40}-\dfrac{56}{40}=\dfrac{129}{40}\) m.', r'\(5-\dfrac{3}{8}-\dfrac{7}{5}=\dfrac{200}{40}-\dfrac{15}{40}-\dfrac{56}{40}=\dfrac{129}{40}\) m.'),
   T(r'\(\dfrac{129}{40}=3\dfrac{9}{40}\) m.', r'\(\dfrac{129}{40}=3\dfrac{9}{40}\) m.')],
  T(r'\(3\dfrac{9}{40}\) m.', r'\(3\dfrac{9}{40}\) m.'))

_SETS = sp_g6e.BANK(sp_g6e.L25_GROUPS, start=1, seeds=(6251, 6252, 6253))
practice = LEVEL_PRACTICE(sp_g6e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Adding the denominators:</b> \(\dfrac{1}{2}+\dfrac{1}{3}\ne\dfrac{2}{5}\); correct: \(\dfrac{3}{6}+\dfrac{2}{6}=\dfrac{5}{6}\).', r'<b>Cộng cả mẫu:</b> \(\dfrac{1}{2}+\dfrac{1}{3}\ne\dfrac{2}{5}\); đúng là \(\dfrac{3}{6}+\dfrac{2}{6}=\dfrac{5}{6}\).'),
 (r'<b>Opposite vs reciprocal:</b> the opposite of \(\dfrac{3}{7}\) is \(-\dfrac{3}{7}\), not \(\dfrac{7}{3}\).', r'<b>Nhầm số đối với số nghịch đảo:</b> số đối của \(\dfrac{3}{7}\) là \(-\dfrac{3}{7}\), không phải \(\dfrac{7}{3}\).'),
 (r'<b>Forgetting to simplify:</b> \(\dfrac{3}{15}\) should be written \(\dfrac{1}{5}\).', r'<b>Quên rút gọn:</b> \(\dfrac{3}{15}\) cần viết thành \(\dfrac{1}{5}\).')]
summary = [
 (r'\(\dfrac{a}{m}\pm\dfrac{b}{m}=\dfrac{a\pm b}{m}\); different denominators: common denominator first.', r'\(\dfrac{a}{m}\pm\dfrac{b}{m}=\dfrac{a\pm b}{m}\); khác mẫu thì quy đồng trước.'),
 (r'Opposite of \(\dfrac{a}{b}\): \(-\dfrac{a}{b}\); \(\dfrac{a}{b}-\dfrac{c}{d}=\dfrac{a}{b}+\left(-\dfrac{c}{d}\right)\).', r'Số đối của \(\dfrac{a}{b}\) là \(-\dfrac{a}{b}\); \(\dfrac{a}{b}-\dfrac{c}{d}=\dfrac{a}{b}+\left(-\dfrac{c}{d}\right)\).'),
 (r'Group fractions with the same denominator to calculate quickly.', r'Nhóm các phân số cùng mẫu để tính nhanh.'),
 (r'Key English: sum, difference, common denominator, opposite number, commutative, associative.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tổng]], [[hiệu]], [[mẫu chung]], [[số đối]], [[tính chất giao hoán]], [[tính chất kết hợp]].')]
checks = [
 (r'I can add and subtract fractions.', r'Em cộng, trừ được phân số.'),
 (r'I can find the opposite of a fraction.', r'Em tìm được số đối của phân số.'),
 (r'I can calculate quickly by grouping.', r'Em tính nhanh được bằng cách nhóm các số hạng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Addition and Subtraction of Fractions', title_vi='Phép cộng và phép trừ phân số', topic=TOPIC,
       folder='fractions', file='add-subtract-fractions', catalog_title_vi='Phép cộng và phép trừ phân số',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Adding and subtracting fractions; opposite numbers; properties of addition; real problems.', level='Basic', minutes=90,
       description_vi='Bài 25 – Cộng, trừ phân số; số đối; tính chất của phép cộng; bài toán thực tế.',
       tags_vi=['cộng phân số', 'trừ phân số'], prerequisites=['g6-fractions-02'], tags=['add fractions', 'subtract fractions'], order=250)
