# -*- coding: utf-8 -*-
"""Nội dung bài g8-probability-03 = Toán 8 KNTT, Bài 32: Mối liên hệ giữa xác suất thực nghiệm với xác suất và ứng dụng – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 8 – Lesson 32 (tr. 118–119); Mini project "Build, Test and Improve a Probability Game" (tr. 199)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8g

LID = 'g8-probability-03'
CH = 'Mở đầu về tính xác suất của biến cố'
TOPIC = ('Probability', CH)
ensure_vocab([
 ('g8-exp-prob', 'experimental probability', 'xác suất thực nghiệm (lớp 8)', CH, 'The experimental probability of heads is 27/50.', ''),
 ('g8-trial', 'trial', 'lần thử', CH, 'We tossed the coin in 50 trials.', ''),
 ('g8-estimate', 'estimate', 'ước lượng', CH, 'Estimate the number of defective products.', ''),
 ('g8-predict', 'predict', 'dự đoán', CH, 'Predict the number of sixes in 300 rolls.', ''),
 ('g8-defective', 'defective (product)', 'sản phẩm lỗi', CH, 'There are 3 defective products in the sample.', ''),
])
load_vocab()

TAB = '<div class="mbl-tablewrap"><table class="mbl-table"><thead><tr><th>%s</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead><tbody><tr><th>%s</th><td>9</td><td>11</td><td>8</td><td>12</td><td>10</td><td>10</td></tr></tbody></table></div>' % (TI('Face', 'Mặt'), TI('Times', 'Số lần'))
assert 9 + 11 + 8 + 12 + 10 + 10 == 60 and 3 * 5000 // 200 == 75 and 120 * 18 // 100 == 21

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 31; experimental probability (grade 7)', 'Bài 31; xác suất thực nghiệm (lớp 7)'))
goals = [
 (r'compute experimental probabilities from data;', r'tính được [[xác suất thực nghiệm|xác suất thực nghiệm (lớp 8)]] từ số liệu;'),
 (r'understand that with many trials the experimental probability is close to the probability;', r'hiểu rằng khi số [[lần thử]] lớn, xác suất thực nghiệm gần với xác suất;'),
 (r'use experimental probability to estimate and predict (defective products, traffic jams, games).', r'dùng xác suất thực nghiệm để [[ước lượng]], [[dự đoán]] (sản phẩm lỗi, tắc đường, trò chơi).')]
vocab = [
 (r'<b>experimental probability</b> = number of times the event occurs ÷ number of trials.', r'[[Xác suất thực nghiệm|xác suất thực nghiệm (lớp 8)]] = số lần biến cố xảy ra : số lần thử.'),
 (r'<b>trial</b> – one repetition of an experiment.', r'[[Lần thử]] – một lần thực hiện hành động.'),
 (r'<b>estimate</b>, <b>predict</b> – use the data to guess an unknown number.', r'[[Ước lượng]], [[dự đoán]] – dùng số liệu để đoán số lượng chưa biết.'),
 (r'<b>defective</b> – not working properly.', r'[[Sản phẩm lỗi]] – sản phẩm không đạt yêu cầu.')]
phrases = [
 (r'<b>The experimental probability of getting a six is \(\dfrac{10}{60}=\dfrac{1}{6}\).</b>', r'Xác suất thực nghiệm của biến cố ra mặt 6 là \(\dfrac{10}{60}=\dfrac{1}{6}\).'),
 (r'<b>As the number of trials increases, the experimental probability gets closer to the probability.</b>', r'Khi số lần thử tăng, xác suất thực nghiệm càng gần xác suất.'),
 (r'<b>We estimate that about 75 products are defective.</b>', r'Ta ước lượng có khoảng 75 sản phẩm lỗi.'),
 (r'<b>Based on the experiment, we predict …</b>', r'Dựa vào thử nghiệm, ta dự đoán …')]
review = (T(r'<b>Lesson 31.</b> For a fair die, \(P(\text{six})=\dfrac{1}{6}\).', r'<b>Bài 31.</b> Với xúc xắc cân đối, \(P(\text{mặt 6})=\dfrac{1}{6}\).'))

theory = '<h3>32.1 %s</h3>' % TI('Experimental probability and probability', 'Xác suất thực nghiệm và xác suất')
theory += BOX('mint', ('Relationship', 'Mối liên hệ'),
  T(r'If an experiment is repeated \(n\) times and event \(A\) occurs \(k\) times, the experimental probability of \(A\) is \(\dfrac{k}{n}\).', r'Thực hiện một hành động \(n\) lần, biến cố \(A\) xảy ra \(k\) lần thì xác suất thực nghiệm của \(A\) là \(\dfrac{k}{n}\).'),
  T(r'When \(n\) is large, \(\dfrac{k}{n}\approx P(A)\). So we can use \(\dfrac{k}{n}\) to estimate \(P(A)\) when it cannot be computed by a ratio.', r'Khi \(n\) đủ lớn, \(\dfrac{k}{n}\approx P(A)\). Vì vậy có thể dùng \(\dfrac{k}{n}\) để ước lượng \(P(A)\) khi không tính được bằng tỉ số.'),
  TAB, T(r'Rolling a die 60 times: experimental probability of a six \(=\dfrac{10}{60}=\dfrac{1}{6}\).', r'Gieo xúc xắc 60 lần: xác suất thực nghiệm ra mặt 6 \(=\dfrac{10}{60}=\dfrac{1}{6}\).'))
theory += '<h3>32.2 %s</h3>' % TI('Applications', 'Ứng dụng')
theory += BOX('blue', ('Estimating', 'Ước lượng'),
  T(r'Expected number of times \(A\) occurs in \(N\) trials \(\approx N\cdot P(A)\) (or \(N\cdot\dfrac{k}{n}\)).', r'Số lần \(A\) xảy ra trong \(N\) lần thử \(\approx N\cdot P(A)\) (hoặc \(N\cdot\dfrac{k}{n}\)).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Experimental probability', 'Xác suất thực nghiệm'),
  T(r'Lan tossed a coin 50 times and got heads 27 times. Find the experimental probability of heads.', r'Lan tung đồng xu 50 lần, có 27 lần mặt ngửa. Tính xác suất thực nghiệm của mặt ngửa.'),
  ('Times ÷ trials.', 'Số lần xảy ra : số lần thử.'),
  [T(r'\(\dfrac{27}{50}=0.54\).', r'\(\dfrac{27}{50}=0{,}54\).')], T(r'\(0.54\).', r'\(0{,}54\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Close to the probability', 'Gần với xác suất'),
  T(r'Use the table in 32.1. Find the experimental probability of an even number and compare it with the probability.', r'Dùng bảng ở mục 32.1. Tính xác suất thực nghiệm của biến cố ra số chẵn và so sánh với xác suất.'),
  ('Even: 2, 4, 6.', 'Chẵn: 2, 4, 6.'),
  [T(r'\(\dfrac{11+12+10}{60}=\dfrac{33}{60}=0.55\); \(P=\dfrac{1}{2}=0.5\). They are close.', r'\(\dfrac{11+12+10}{60}=\dfrac{33}{60}=0{,}55\); \(P=\dfrac{1}{2}=0{,}5\). Hai số gần nhau.')],
  T(r'0.55, close to 0.5.', r'0,55 – gần với 0,5.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('More trials', 'Nhiều lần thử hơn'),
  T(r'An tossed a coin 20 times, Binh 2000 times. Whose experimental probability of heads is more likely to be close to \(\dfrac{1}{2}\)?', r'An tung đồng xu 20 lần, Bình tung 2000 lần. Xác suất thực nghiệm mặt ngửa của ai nhiều khả năng gần \(\dfrac{1}{2}\) hơn?'),
  ('Compare the numbers of trials.', 'So sánh số lần thử.'),
  [T(r'With more trials the experimental probability is usually closer to the probability.', r'Số lần thử càng nhiều thì xác suất thực nghiệm thường càng gần xác suất.')],
  T(r'Binh’s.', r'Của Bình.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Defective products', 'Sản phẩm lỗi'),
  T(r'In a sample of 200 bulbs, 3 are defective. Estimate the number of defective bulbs in a batch of 5000.', r'Kiểm tra 200 bóng đèn thấy 3 bóng lỗi. Ước lượng số bóng lỗi trong lô 5000 bóng.'),
  (r'Use the ratio \(\dfrac{3}{200}\).', r'Dùng tỉ lệ \(\dfrac{3}{200}\).'),
  [T(r'\(5000\cdot\dfrac{3}{200}=75\).', r'\(5000\cdot\dfrac{3}{200}=75\).')], T(r'About 75 bulbs.', r'Khoảng 75 bóng.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Two dice', 'Hai con xúc xắc'),
  T(r'Two dice were rolled 100 times; a sum of 7 appeared 18 times. Predict the number of sums of 7 in the next 120 rolls. Compare with the probability \(\dfrac{6}{36}\).', r'Gieo hai con xúc xắc 100 lần thấy tổng bằng 7 xuất hiện 18 lần. Dự đoán số lần tổng bằng 7 trong 120 lần gieo tiếp theo. So sánh với xác suất \(\dfrac{6}{36}\).'),
  ('Multiply by the experimental probability.', 'Nhân với xác suất thực nghiệm.'),
  [T(r'\(120\cdot\dfrac{18}{100}=21.6\approx 22\) times.', r'\(120\cdot\dfrac{18}{100}=21{,}6\approx 22\) lần.'),
   T(r'\(\dfrac{18}{100}=0.18\) and \(\dfrac{6}{36}\approx 0.17\): close.', r'\(\dfrac{18}{100}=0{,}18\) và \(\dfrac{6}{36}\approx 0{,}17\): gần nhau.')],
  T(r'About 22 times.', r'Khoảng 22 lần.'))

_SETS = sp_g8g.BANK(sp_g8g.L32_GROUPS, start=1, seeds=(8321, 8322, 8323))
practice = LEVEL_PRACTICE(sp_g8g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Dividing by the wrong number.</b> Divide by the number of trials, not by the number of outcomes.', r'<b>Chia nhầm.</b> Chia cho số lần thử, không phải số kết quả có thể.'),
 (r'<b>Treating an estimate as exact.</b> 75 defective bulbs is an estimate.', r'<b>Coi ước lượng là chính xác.</b> 75 bóng lỗi chỉ là con số ước lượng.'),
 (r'<b>Few trials.</b> With 10 trials the experimental probability can be far from the probability.', r'<b>Ít lần thử.</b> Với 10 lần thử, xác suất thực nghiệm có thể khác xa xác suất.'),
 (r'<b>Using a different sample size</b> without scaling: multiply by \(\dfrac{N}{n}\).', r'<b>Không quy đổi theo cỡ mẫu</b>: phải nhân với \(\dfrac{N}{n}\).')]
summary = [
 (r'Experimental probability \(=\dfrac{k}{n}\) (\(k\) occurrences in \(n\) trials).', r'Xác suất thực nghiệm \(=\dfrac{k}{n}\) (\(k\) lần xảy ra trong \(n\) lần thử).'),
 (r'Large \(n\): \(\dfrac{k}{n}\approx P(A)\).', r'\(n\) lớn: \(\dfrac{k}{n}\approx P(A)\).'),
 (r'Estimate: number in \(N\) trials \(\approx N\cdot\dfrac{k}{n}\).', r'Ước lượng: số lần trong \(N\) lần thử \(\approx N\cdot\dfrac{k}{n}\).'),
 (r'Key English: experimental probability, trial, estimate, predict, defective.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[xác suất thực nghiệm|xác suất thực nghiệm (lớp 8)]], [[lần thử]], [[ước lượng]], [[dự đoán]], [[sản phẩm lỗi]].')]
checks = [
 (r'I can compute experimental probabilities.', r'Em tính được xác suất thực nghiệm.'),
 (r'I understand why many trials give a better estimate.', r'Em hiểu vì sao thử nhiều lần cho ước lượng tốt hơn.'),
 (r'I can estimate and predict numbers from data.', r'Em ước lượng, dự đoán được số lượng từ số liệu.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Experimental Probability, Probability and Applications', title_vi='Mối liên hệ giữa xác suất thực nghiệm với xác suất và ứng dụng', topic=TOPIC,
       folder='probability', file='experimental-probability', catalog_title_vi='Mối liên hệ giữa xác suất thực nghiệm với xác suất và ứng dụng',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Experimental probability, its relation to probability, estimation and prediction.', level='Basic', minutes=45,
       description_vi='Bài 32 – Xác suất thực nghiệm; mối liên hệ với xác suất; ước lượng, dự đoán.',
       tags_vi=['xác suất thực nghiệm', 'ước lượng'],
       prerequisites=['g8-probability-02'], tags=['experimental probability', 'estimate'], order=320)
