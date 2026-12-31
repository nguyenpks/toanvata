# -*- coding: utf-8 -*-
"""Nội dung bài g6-data-06 = Toán 6 KNTT, Bài 43: Xác suất thực nghiệm – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 9 – Lesson 43."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6h
from fig_g7 import TBL

LID = 'g6-data-06'
CH = 'Dữ liệu và xác suất thực nghiệm'
TOPIC = ('Data and experimental probability', CH)
ensure_vocab([
 ('g6-exp-prob', 'experimental probability', 'xác suất thực nghiệm', CH, 'Experimental probability is based on observed results.', ''),
 ('g6-trial', 'trial', 'lần thực hiện (phép thử)', CH, 'We repeat the trial 50 times.', ''),
])
load_vocab()
assert 200 * 30 // 80 == 75 and 32 * 75 // 50 == 48

T_SPIN = TBL([('Color', 'Màu'), ('Red', 'Đỏ'), ('Blue', 'Xanh dương'), ('Green', 'Xanh lá'), ('Yellow', 'Vàng'), ('Total', 'Tổng')],
  [[('Number of times', 'Số lần'), 18, 30, 20, 12, 80]], cap=('Results of 80 spins', 'Kết quả 80 lần quay'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 90 minutes (2 periods)', '90 phút (2 tiết)'), before=('Outcomes and events (Lesson 42); fractions, decimals', 'Kết quả có thể và sự kiện (Bài 42); phân số, số thập phân'))
goals = [
 (r'record the results of repeated trials;', r'ghi lại kết quả khi lặp lại thí nghiệm nhiều lần;'),
 (r'calculate the experimental probability of an event;', r'tính [[xác suất thực nghiệm]] của một sự kiện;'),
 (r'use experimental probability to estimate and compare.', r'dùng xác suất thực nghiệm để ước lượng, so sánh.')]
vocab = [
 (r'<b>experimental probability</b>, <b>trial</b>, <b>number of trials</b>.', r'[[Xác suất thực nghiệm]], [[lần thực hiện|lần thực hiện (phép thử)]], số lần thực hiện.'),
 (r'<b>repeat</b>, <b>record</b>, <b>estimate</b>.', r'Lặp lại, ghi lại, [[ước lượng]].')]
phrases = [
 (r'<b>The event occurred 28 times out of 50 trials.</b>', r'Sự kiện xảy ra 28 lần trong 50 lần thực hiện.'),
 (r'<b>The experimental probability of heads is \(\dfrac{14}{25}\).</b>', r'Xác suất thực nghiệm xuất hiện mặt ngửa là \(\dfrac{14}{25}\).'),
 (r'<b>As the number of trials increases, the estimate becomes more reliable.</b>', r'Số lần thực hiện càng nhiều thì ước lượng càng đáng tin cậy.')]
review = T(r'<b>Lesson 42.</b> An event occurs when the outcome is one that makes it true.', r'<b>Bài 42.</b> Sự kiện xảy ra khi kết quả là một trong các kết quả làm nó đúng.')

theory = '<h3>43.1 %s</h3>' % TI('Experimental probability', 'Xác suất thực nghiệm')
theory += BOX('blue', ('Definition', 'Định nghĩa'),
  T(r'Repeat an experiment \(n\) times and count how many times an event A occurs, say \(k\) times. The <b>experimental probability</b> of A is \(\dfrac{k}{n}\), that is (number of times A occurs) ÷ (total number of trials).', r'Thực hiện lặp lại một thí nghiệm \(n\) lần, sự kiện A xảy ra \(k\) lần. <b>Xác suất thực nghiệm</b> của sự kiện A là \(\dfrac{k}{n}\), tức là (số lần sự kiện A xảy ra) : (tổng số lần thực hiện).'),
  T(r'Example: a coin is tossed 50 times and heads occurs 28 times; the experimental probability of heads is \(\dfrac{28}{50}=\dfrac{14}{25}\) (that is 0.56).', r'Ví dụ: tung đồng xu 50 lần, mặt ngửa xuất hiện 28 lần; xác suất thực nghiệm xuất hiện mặt ngửa là \(\dfrac{28}{50}=\dfrac{14}{25}\) (tức \(0{,}56\)).'))
theory += '<h3>43.2 %s</h3>' % TI('Using experimental probability', 'Sử dụng xác suất thực nghiệm')
theory += BOX('mint', ('Estimating', 'Ước lượng'),
  T(r'Experimental probability is between 0 and 1. It can change from one experiment to another; the more trials, the more reliable the estimate.', r'Xác suất thực nghiệm là một số từ 0 đến 1. Nó có thể thay đổi ở các lần thí nghiệm khác nhau; số lần thực hiện càng nhiều thì kết quả càng đáng tin cậy.'),
  T(r'To estimate how many times an event may occur in \(N\) future trials, multiply \(N\) by the experimental probability.', r'Để ước lượng số lần sự kiện có thể xảy ra trong \(N\) lần thực hiện tiếp theo, nhân \(N\) với xác suất thực nghiệm.'))
theory += T_SPIN

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Coin-toss experiment', 'Tung đồng xu'),
  T(r'A coin is tossed 50 times and heads occurs 28 times. Find the experimental probabilities of heads and of tails.', r'Tung một đồng xu 50 lần, mặt ngửa xuất hiện 28 lần. Tính xác suất thực nghiệm xuất hiện mặt ngửa và mặt sấp.'),
  ('Tails occurred \\(50-28\\) times.', 'Mặt sấp xuất hiện \\(50-28\\) lần.'),
  [T(r'Heads: \(\dfrac{28}{50}=\dfrac{14}{25}\). Tails: \(50-28=22\) times, \(\dfrac{22}{50}=\dfrac{11}{25}\).', r'Mặt ngửa: \(\dfrac{28}{50}=\dfrac{14}{25}\). Mặt sấp: \(50-28=22\) lần, \(\dfrac{22}{50}=\dfrac{11}{25}\).'),
   T(r'Check: \(\dfrac{14}{25}+\dfrac{11}{25}=1\).', r'Kiểm tra: \(\dfrac{14}{25}+\dfrac{11}{25}=1\).')],
  T(r'\(\dfrac{14}{25}\) and \(\dfrac{11}{25}\).', r'\(\dfrac{14}{25}\) và \(\dfrac{11}{25}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Rolling a die', 'Gieo xúc xắc'),
  T(r'A die is rolled 60 times. The number 6 appears 8 times. Find the experimental probability of rolling a 6.', r'Gieo một con xúc xắc 60 lần, mặt 6 chấm xuất hiện 8 lần. Tính xác suất thực nghiệm xuất hiện mặt 6 chấm.'),
  ('\\(\\dfrac{k}{n}\\), then simplify.', '\\(\\dfrac{k}{n}\\) rồi rút gọn.'),
  [T(r'\(\dfrac{8}{60}=\dfrac{2}{15}\).', r'\(\dfrac{8}{60}=\dfrac{2}{15}\).')],
  T(r'\(\dfrac{2}{15}\).', r'\(\dfrac{2}{15}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Spinner experiment', 'Quay vòng quay'),
  T(r'A spinner is spun 80 times; the results are in the table in 43.2. Find the experimental probability of landing on blue and on yellow.', r'Quay một vòng quay 80 lần, kết quả cho ở bảng trong mục 43.2. Tính xác suất thực nghiệm mũi tên chỉ vào màu xanh dương, màu vàng.'),
  ('Divide by 80.', 'Chia cho 80.'),
  [T(r'Blue: \(\dfrac{30}{80}=\dfrac{3}{8}\). Yellow: \(\dfrac{12}{80}=\dfrac{3}{20}\).', r'Xanh dương: \(\dfrac{30}{80}=\dfrac{3}{8}\). Vàng: \(\dfrac{12}{80}=\dfrac{3}{20}\).')],
  T(r'\(\dfrac{3}{8}\); \(\dfrac{3}{20}\).', r'\(\dfrac{3}{8}\); \(\dfrac{3}{20}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Estimating', 'Ước lượng'),
  T(r'Using the spinner results above, estimate how many times the spinner will land on blue in 200 future spins.', r'Dùng kết quả quay ở trên, hãy ước lượng số lần mũi tên chỉ vào màu xanh dương trong 200 lần quay tiếp theo.'),
  ('Multiply 200 by the experimental probability.', 'Nhân 200 với xác suất thực nghiệm.'),
  [T(r'\(200\cdot\dfrac{3}{8}=75\). This is only an estimate; the actual result may be different.', r'\(200\cdot\dfrac{3}{8}=75\). Đây chỉ là ước lượng; kết quả thực tế có thể khác.')],
  T(r'About 75 times.', r'Khoảng 75 lần.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Which result to trust?', 'Tin kết quả nào hơn?'),
  T(r'Group A gets 12 heads in 20 tosses; group B gets 51 heads in 100 tosses of the same kind of coin. Compare the experimental probabilities of heads. Which result is the better estimate?', r'Nhóm A tung đồng xu 20 lần được 12 lần mặt ngửa; nhóm B tung 100 lần được 51 lần mặt ngửa (cùng loại đồng xu). So sánh xác suất thực nghiệm xuất hiện mặt ngửa của hai nhóm. Kết quả nào đáng tin cậy hơn?'),
  ('More trials ⇒ more reliable.', 'Nhiều lần thử hơn thì đáng tin cậy hơn.'),
  [T(r'A: \(\dfrac{12}{20}=\dfrac{3}{5}=0.6\); B: \(\dfrac{51}{100}=0.51\). So A’s value is greater.', r'Nhóm A: \(\dfrac{12}{20}=\dfrac{3}{5}=0{,}6\); nhóm B: \(\dfrac{51}{100}=0{,}51\). Vậy kết quả của nhóm A lớn hơn.'),
   T(r'Group B made many more trials, so its result is the better estimate.', r'Nhóm B thực hiện nhiều lần hơn nên kết quả của nhóm B đáng tin cậy hơn.')],
  T(r'\(0.6\gt 0.51\); trust group B more.', r'\(0{,}6\gt 0{,}51\); kết quả nhóm B đáng tin cậy hơn.'))

_SETS = sp_g6h.BANK(sp_g6h.L43_GROUPS, start=1, seeds=(6431, 6432, 6433))
practice = LEVEL_PRACTICE(sp_g6h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Inverting the fraction:</b> it is (times the event occurs) ÷ (total trials), not the other way round.', r'<b>Viết ngược phân số:</b> lấy số lần sự kiện xảy ra chia cho tổng số lần thực hiện, không ngược lại.'),
 (r'<b>Dividing by the wrong number:</b> divide by the total number of trials, not by the number of times another event occurred.', r'<b>Chia nhầm:</b> chia cho tổng số lần thực hiện, không chia cho số lần của sự kiện khác.'),
 (r'<b>An estimate is not a certainty:</b> the actual number in future trials may differ.', r'<b>Ước lượng không phải là chắc chắn:</b> số lần thực tế về sau có thể khác.')]
summary = [
 (r'Experimental probability of A = number of times A occurs ÷ total number of trials.', r'Xác suất thực nghiệm của sự kiện A = số lần A xảy ra : tổng số lần thực hiện.'),
 (r'It is between 0 and 1; more trials give a more reliable estimate.', r'Nó là số từ 0 đến 1; số lần thực hiện càng nhiều thì càng đáng tin cậy.'),
 (r'Estimate: number of future trials · experimental probability.', r'Ước lượng: số lần thực hiện tiếp theo · xác suất thực nghiệm.'),
 (r'Key English: experimental probability, trial, record, estimate.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[xác suất thực nghiệm]], [[lần thực hiện|lần thực hiện (phép thử)]], [[ước lượng]].')]
checks = [
 (r'I can calculate experimental probability.', r'Em tính được xác suất thực nghiệm.'),
 (r'I can use it to estimate.', r'Em dùng được xác suất thực nghiệm để ước lượng.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Experimental Probability', title_vi='Xác suất thực nghiệm', topic=TOPIC,
       folder='data-probability', file='experimental-probability', catalog_title_vi='Xác suất thực nghiệm',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Experimental probability of an event; using it to estimate and compare.', level='Basic', minutes=90,
       description_vi='Bài 43 – Xác suất thực nghiệm của một sự kiện; dùng để ước lượng, so sánh.',
       tags_vi=['xác suất thực nghiệm'], prerequisites=['g6-data-05'], tags=['experimental probability'], order=430)
