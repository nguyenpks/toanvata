# -*- coding: utf-8 -*-
"""Nội dung bài g6-decimals-04 = Toán 6 KNTT, Bài 31: Một số bài toán về tỉ số và tỉ số phần trăm – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 7 – Lesson 31 (đổi $ sang VND)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6f

LID = 'g6-decimals-04'
CH = 'Số thập phân'
TOPIC = ('Decimals', CH)
ensure_vocab([
 ('g6-percentage', 'percentage', 'tỉ số phần trăm', CH, '60% of the students like football.', '%'),
 ('g6-discount', 'discount', 'giảm giá', CH, 'The store offers a 20% discount.', ''),
 ('g6-interest-rate', 'interest rate', 'lãi suất', CH, 'The bank pays an interest rate of 6% per year.', ''),
 ('g6-represent', 'represent (a part)', 'chiếm', CH, 'Oxygen represents about 21% of the air.', ''),
])
load_vocab()
assert 200000 * 15 // 100 == 30000 and 45 * 100 // 60 == 75

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Fractions (Chapter 6); decimals (Lessons 28–30)', 'Phân số (Chương 6); số thập phân (Bài 28–30)'))
goals = [
 (r'find the ratio of two quantities (with the same unit) and write it in simplest form;', r'tìm [[tỉ số]] của hai đại lượng (cùng đơn vị đo) và viết dạng tối giản;'),
 (r'find the percentage of one number in another; find a percentage of a number;', r'tìm [[tỉ số phần trăm]] của hai số; tìm giá trị phần trăm của một số;'),
 (r'find the whole from a percentage; solve problems on discounts and interest.', r'tìm một số biết giá trị phần trăm của nó; giải bài toán về [[giảm giá]], [[lãi suất]].')]
vocab = [
 (r'<b>ratio</b>: the ratio of \(a\) to \(b\) is \(\dfrac{a}{b}\) (or \(a:b\)).', r'[[Tỉ số]] của \(a\) và \(b\) là \(\dfrac{a}{b}\) (hay \(a:b\)).'),
 (r'<b>percentage</b> (\(\%\)), <b>represent</b>, <b>a percent</b>.', r'[[Tỉ số phần trăm]] (\(\%\)), [[chiếm]].'),
 (r'<b>discount</b>, <b>interest rate</b>, <b>original price</b>, <b>sale price</b>.', r'[[Giảm giá]], [[lãi suất]], giá ban đầu, giá sau khi giảm.')]
phrases = [
 (r'<b>To express \(a\) as a percentage of \(b\), calculate \(\dfrac{a}{b}\cdot 100\%\).</b>', r'Tỉ số phần trăm của \(a\) và \(b\) là \(\dfrac{a}{b}\cdot 100\%\).'),
 (r'<b>How do you find 15% of an amount?</b>', r'Làm thế nào để tìm 15% của một số?'),
 (r'<b>If 20% of a number is 40, what is the original number?</b>', r'Nếu 20% của một số là 40 thì số đó bằng bao nhiêu?')]
review = T(r'<b>Lesson 27.</b> \(\dfrac{m}{n}\) of \(a\) is \(a\cdot\dfrac{m}{n}\); the whole is \(b\div\dfrac{m}{n}\).', r'<b>Bài 27.</b> \(\dfrac{m}{n}\) của \(a\) là \(a\cdot\dfrac{m}{n}\); số có \(\dfrac{m}{n}\) bằng \(b\) là \(b:\dfrac{m}{n}\).')

theory = '<h3>31.1 %s</h3>' % TI('Ratios and percentages', 'Tỉ số và tỉ số phần trăm')
theory += BOX('blue', ('Definitions', 'Khái niệm'),
  T(r'The <b>ratio</b> of \(a\) to \(b\) (\(b\ne 0\)) is \(\dfrac{a}{b}\) or \(a:b\). For quantities, use the <b>same unit</b>: the ratio of 50 cm to 2 m is \(\dfrac{50}{200}=\dfrac{1}{4}\).', r'<b>Tỉ số</b> của \(a\) và \(b\) (\(b\ne 0\)) là \(\dfrac{a}{b}\) hay \(a:b\). Với hai đại lượng, phải đổi về <b>cùng đơn vị</b>: tỉ số của 50 cm và 2 m là \(\dfrac{50}{200}=\dfrac{1}{4}\).'),
  T(r'The <b>percentage</b> of \(a\) in \(b\) is \(\dfrac{a}{b}\cdot 100\%\). \(25\%=\dfrac{25}{100}=0.25\).', r'<b>Tỉ số phần trăm</b> của \(a\) và \(b\) là \(\dfrac{a}{b}\cdot 100\%\). \(25\%=\dfrac{25}{100}=0{,}25\).'))
theory += '<h3>31.2 %s</h3>' % TI('Two problems', 'Hai bài toán về tỉ số phần trăm')
theory += BOX('mint', ('Percent of a number; whole from a percent', 'Tìm phần trăm của một số; tìm một số biết phần trăm'),
  T(r'\(m\%\) of \(a\) is \(a\cdot\dfrac{m}{100}\): 15% of \(200\,000\) VND is \(30\,000\) VND.', r'\(m\%\) của \(a\) là \(a\cdot\dfrac{m}{100}\): 15% của \(200\,000\) đồng là \(30\,000\) đồng.'),
  T(r'If \(m\%\) of a number is \(b\), the number is \(b\div\dfrac{m}{100}\): 60% of the votes is 45, so there were \(45\div\dfrac{60}{100}=75\) votes.', r'Nếu \(m\%\) của một số bằng \(b\) thì số đó bằng \(b:\dfrac{m}{100}\): 60% số phiếu là 45 nên có \(45:\dfrac{60}{100}=75\) phiếu.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Ratios', 'Tỉ số'),
  T(r'a) Class 6A has 18 boys and 24 girls. Find the ratio of boys to girls. b) Find the ratio of 50 cm to 2 m. c) Write 25% as a fraction and as a decimal.', r'a) Lớp 6A có 18 bạn nam và 24 bạn nữ. Tìm tỉ số giữa số bạn nam và số bạn nữ. b) Tìm tỉ số giữa 50 cm và 2 m. c) Viết 25% dưới dạng phân số và số thập phân.'),
  ('Same unit; simplest form.', 'Cùng đơn vị; rút gọn.'),
  [T(r'a) \(\dfrac{18}{24}=\dfrac{3}{4}\). b) 2 m = 200 cm; \(\dfrac{50}{200}=\dfrac{1}{4}\).', r'a) \(\dfrac{18}{24}=\dfrac{3}{4}\). b) 2 m = 200 cm; \(\dfrac{50}{200}=\dfrac{1}{4}\).'),
   T(r'c) \(25\%=\dfrac{25}{100}=\dfrac{1}{4}=0.25\).', r'c) \(25\%=\dfrac{25}{100}=\dfrac{1}{4}=0{,}25\).')],
  T(r'\(\dfrac{3}{4}\); \(\dfrac{1}{4}\); \(\dfrac{1}{4}=0.25\).', r'\(\dfrac{3}{4}\); \(\dfrac{1}{4}\); \(\dfrac{1}{4}=0{,}25\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Percentage', 'Tỉ số phần trăm'),
  T(r'In a survey of 40 students, 24 like playing football. What percentage of the students like football?', r'Khảo sát 40 học sinh, có 24 bạn thích chơi bóng đá. Số bạn thích bóng đá chiếm bao nhiêu phần trăm?'),
  ('\\(\\dfrac{a}{b}\\cdot 100\\%\\).', '\\(\\dfrac{a}{b}\\cdot 100\\%\\).'),
  [T(r'\(\dfrac{24}{40}\cdot 100\%=60\%\).', r'\(\dfrac{24}{40}\cdot 100\%=60\%\).')],
  T(r'60%.', r'60%.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Discount', 'Giảm giá'),
  T(r'A bookstore gives a 15% discount on all books. A book originally costs \(200\,000\) VND. a) How much is the discount? b) What is the sale price?', r'Một hiệu sách giảm giá 15% tất cả các quyển sách. Một quyển sách có giá ban đầu \(200\,000\) đồng. a) Số tiền được giảm là bao nhiêu? b) Giá sau khi giảm là bao nhiêu?'),
  ('Find 15% of the price.', 'Tìm 15% của giá ban đầu.'),
  [T(r'a) \(200\,000\cdot\dfrac{15}{100}=30\,000\) VND.', r'a) \(200\,000\cdot\dfrac{15}{100}=30\,000\) đồng.'),
   T(r'b) \(200\,000-30\,000=170\,000\) VND.', r'b) \(200\,000-30\,000=170\,000\) đồng.')],
  T(r'\(30\,000\) VND; \(170\,000\) VND.', r'\(30\,000\) đồng; \(170\,000\) đồng.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Class election', 'Bầu lớp trưởng'),
  T(r'In a school club election, Phong received 45 votes. This represents 60% of the total votes. How many students voted?', r'Trong cuộc bầu chủ nhiệm câu lạc bộ, bạn Phong được 45 phiếu, chiếm 60% tổng số phiếu. Có bao nhiêu học sinh bỏ phiếu?'),
  ('A part is known: divide by the percentage.', 'Đã biết giá trị phần trăm: chia cho tỉ số phần trăm.'),
  [T(r'\(45\div\dfrac{60}{100}=45\cdot\dfrac{100}{60}=75\).', r'\(45:\dfrac{60}{100}=45\cdot\dfrac{100}{60}=75\).')],
  T(r'75 students.', r'75 học sinh.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Savings account', 'Gửi tiết kiệm'),
  T(r'Mr. Nam deposits \(50\,000\,000\) VND at an interest rate of 6% per year. a) How much interest does he receive after one year? b) He then spends 20% of the interest on books. How much is left from the interest?', r'Bác Nam gửi tiết kiệm \(50\,000\,000\) đồng với lãi suất 6% một năm. a) Sau một năm bác nhận được bao nhiêu tiền lãi? b) Bác dùng 20% số tiền lãi để mua sách. Số tiền lãi còn lại là bao nhiêu?'),
  ('Interest = deposit · interest rate.', 'Tiền lãi = số tiền gửi · lãi suất.'),
  [T(r'a) \(50\,000\,000\cdot\dfrac{6}{100}=3\,000\,000\) VND.', r'a) \(50\,000\,000\cdot\dfrac{6}{100}=3\,000\,000\) đồng.'),
   T(r'b) \(3\,000\,000\cdot(100\%-20\%)=3\,000\,000\cdot 0.8=2\,400\,000\) VND.', r'b) \(3\,000\,000\cdot(100\%-20\%)=3\,000\,000\cdot 0{,}8=2\,400\,000\) đồng.')],
  T(r'\(3\,000\,000\) VND; \(2\,400\,000\) VND.', r'\(3\,000\,000\) đồng; \(2\,400\,000\) đồng.'))

_SETS = sp_g6f.BANK(sp_g6f.L31_GROUPS, start=1, seeds=(6311, 6312, 6313))
practice = LEVEL_PRACTICE(sp_g6f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Different units:</b> the ratio of 50 cm to 2 m is not \(\dfrac{50}{2}\); change 2 m to 200 cm first.', r'<b>Khác đơn vị:</b> tỉ số của 50 cm và 2 m không phải \(\dfrac{50}{2}\); đổi 2 m = 200 cm trước.'),
 (r'<b>Multiplying instead of dividing:</b> if 60% of the votes is 45, the total is \(45\div 0.6=75\), not \(45\cdot 0.6\).', r'<b>Nhân thay vì chia:</b> nếu 60% số phiếu là 45 thì tổng số phiếu là \(45:0{,}6=75\), không phải \(45\cdot 0{,}6\).'),
 (r'<b>Sale price vs discount:</b> the sale price is the original price minus the discount.', r'<b>Nhầm giá bán với số tiền giảm:</b> giá sau khi giảm = giá ban đầu − số tiền giảm.')]
summary = [
 (r'Ratio of \(a\) to \(b\): \(\dfrac{a}{b}\) (same units); percentage: \(\dfrac{a}{b}\cdot 100\%\).', r'Tỉ số của \(a\) và \(b\): \(\dfrac{a}{b}\) (cùng đơn vị); tỉ số phần trăm: \(\dfrac{a}{b}\cdot 100\%\).'),
 (r'\(m\%\) of \(a\): \(a\cdot\dfrac{m}{100}\); whole from \(m\%\) equal to \(b\): \(b\div\dfrac{m}{100}\).', r'\(m\%\) của \(a\): \(a\cdot\dfrac{m}{100}\); số có \(m\%\) bằng \(b\): \(b:\dfrac{m}{100}\).'),
 (r'Discount: sale price = original price − discount; interest = deposit · rate.', r'Giảm giá: giá mới = giá cũ − số tiền giảm; tiền lãi = số tiền gửi · lãi suất.'),
 (r'Key English: ratio, percentage, discount, interest rate, represent.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tỉ số]], [[tỉ số phần trăm]], [[giảm giá]], [[lãi suất]], [[chiếm]].')]
checks = [
 (r'I can find the ratio and the percentage of two quantities.', r'Em tìm được tỉ số, tỉ số phần trăm của hai đại lượng.'),
 (r'I can find a percentage of a number.', r'Em tìm được giá trị phần trăm của một số.'),
 (r'I can find the whole from a percentage.', r'Em tìm được một số biết giá trị phần trăm của nó.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Problems on Ratios and Percentages', title_vi='Một số bài toán về tỉ số và tỉ số phần trăm', topic=TOPIC,
       folder='decimals', file='ratios-percentages', catalog_title_vi='Một số bài toán về tỉ số và tỉ số phần trăm',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Ratios and percentages; finding a percentage of a number; finding the whole from a percentage; discounts and interest.', level='Basic', minutes=90,
       description_vi='Bài 31 – Tỉ số, tỉ số phần trăm; tìm giá trị phần trăm của một số; tìm một số biết giá trị phần trăm; giảm giá, lãi suất.',
       tags_vi=['tỉ số', 'tỉ số phần trăm'], prerequisites=['g6-decimals-03'], tags=['ratio', 'percentage'], order=310)
