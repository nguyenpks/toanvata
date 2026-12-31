# -*- coding: utf-8 -*-
"""Nội dung bài g7-probability-02 = Toán 7 KNTT, Bài 30: Làm quen với xác suất của biến cố – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 8 – Lesson 30 (tr. 108–109)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7e

LID = 'g7-probability-02'
CH = 'Làm quen với biến cố và xác suất của biến cố'
TOPIC = ('Events and Probability', CH)
ensure_vocab([
 ('g7-probability', 'probability (of an event)', 'xác suất của biến cố', CH, 'The probability that a fair die shows 5 is 1/6.', ''),
 ('g7-equally-likely', 'equally likely', 'đồng khả năng', CH, 'Heads and tails are equally likely.', ''),
 ('g7-likelihood', 'likelihood (chance)', 'khả năng xảy ra', CH, 'A larger probability means a greater likelihood.', ''),
])
load_vocab()

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Lesson 29', 'Bài 29'))
goals = [
 (r'know that the probability of an event is a number from 0 to 1 measuring how likely it is;', r'biết [[xác suất của biến cố]] là số từ 0 đến 1 đo [[khả năng xảy ra]] của biến cố;'),
 (r'state the probabilities of certain and impossible events;', r'biết xác suất của biến cố chắc chắn là 1, của biến cố không thể là 0;'),
 (r'find the probability of one of \(k\) equally likely events; compare likelihoods.', r'tính xác suất của một trong \(k\) biến cố [[đồng khả năng]]; so sánh khả năng xảy ra.')]
vocab = [
 (r'<b>probability</b> – a number from 0 to 1.', r'[[Xác suất của biến cố]] – một số từ 0 đến 1.'),
 (r'<b>equally likely</b> events; <b>fair</b> coin, <b>fair</b> die.', r'Các biến cố [[đồng khả năng]]; đồng xu, xúc xắc [[cân đối|cân đối và đồng chất (đồng xu, xúc xắc)]].'),
 (r'<b>likelihood</b> (chance) of an event.', r'[[Khả năng xảy ra]] của biến cố.')]
phrases = [
 (r'<b>The probability of winning is \(\dfrac{1}{10}=0.1=10\%\).</b>', r'Xác suất thắng là \(\dfrac{1}{10}=0{,}1=10\%\).'),
 (r'<b>Heads and tails are equally likely, so each has probability \(\dfrac{1}{2}\).</b>', r'Mặt sấp và mặt ngửa đồng khả năng nên mỗi mặt có xác suất \(\dfrac{1}{2}\).'),
 (r'<b>Team A has the greater chance of winning.</b>', r'Đội A có khả năng thắng cao hơn.')]
review = T(r'<b>Lesson 29.</b> Certain, impossible and random events.', r'<b>Bài 29.</b> Biến cố chắc chắn, không thể, ngẫu nhiên.')

theory = '<h3>30.1 %s</h3>' % TI('Probability of an event', 'Xác suất của biến cố')
theory += BOX('blue', ('Meaning', 'Ý nghĩa'),
  T(r'The <b>probability</b> of an event is a number from 0 to 1 that measures how likely the event is. A larger probability means the event is more likely.', r'<b>Xác suất</b> của một biến cố là một số từ 0 đến 1 dùng để đo khả năng xảy ra của biến cố đó. Xác suất càng lớn thì biến cố càng dễ xảy ra.'),
  T(r'A certain event has probability 1; an impossible event has probability 0. Probabilities are often written as fractions, decimals or percentages: \(\dfrac{1}{4}=0.25=25\%\).', r'Biến cố chắc chắn có xác suất bằng 1; biến cố không thể có xác suất bằng 0. Xác suất thường viết dạng phân số, số thập phân hoặc phần trăm: \(\dfrac{1}{4}=0{,}25=25\%\).'))
theory += '<h3>30.2 %s</h3>' % TI('Equally likely events', 'Các biến cố đồng khả năng')
theory += BOX('mint', ('Rule', 'Quy tắc'),
  T(r'If there are \(k\) <b>equally likely</b> events and exactly one of them always occurs, then each has probability \(\dfrac{1}{k}\).', r'Nếu có \(k\) biến cố <b>đồng khả năng</b> và luôn xảy ra đúng một trong các biến cố đó thì xác suất của mỗi biến cố bằng \(\dfrac{1}{k}\).'),
  T(r'Examples: a fair coin: heads \(\dfrac{1}{2}\); a fair die: each face \(\dfrac{1}{6}\); 10 identical slips: each slip \(\dfrac{1}{10}\).', r'Ví dụ: đồng xu cân đối: mặt sấp \(\dfrac{1}{2}\); xúc xắc cân đối: mỗi mặt \(\dfrac{1}{6}\); 10 lá phiếu giống nhau: mỗi phiếu \(\dfrac{1}{10}\).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Certain and impossible', 'Chắc chắn và không thể'),
  T(r'Give the probabilities: a) “Tomorrow the Sun rises in the west”; b) “March has fewer than 32 days”; c) “two fair dice show a sum of 13”.', r'Cho biết xác suất của các biến cố: a) “Ngày mai Mặt Trời mọc ở hướng tây”; b) “Tháng Ba có ít hơn 32 ngày”; c) “gieo hai xúc xắc được tổng bằng 13”.'),
  ('Certain → 1, impossible → 0.', 'Chắc chắn → 1, không thể → 0.'),
  [T(r'a) impossible: 0; b) certain (March has 31 days): 1; c) impossible: 0.', r'a) không thể: 0; b) chắc chắn (tháng Ba có 31 ngày): 1; c) không thể: 0.')],
  T(r'0; 1; 0.', r'0; 1; 0.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Drawing a slip', 'Rút phiếu'),
  T(r'Ten identical slips numbered 1 to 10 are in a box. One slip is drawn at random. A prize is won if slip 5 is drawn. Find the probability of winning.', r'Có 10 lá phiếu giống nhau đánh số từ 1 đến 10 trong một hộp. Rút ngẫu nhiên một phiếu; rút được phiếu số 5 thì trúng thưởng. Tính xác suất trúng thưởng.'),
  ('The 10 slips are equally likely.', '10 lá phiếu đồng khả năng.'),
  [T(r'Exactly one of 10 equally likely outcomes wins, so the probability is \(\dfrac{1}{10}=0.1=10\%\).', r'Chỉ một trong 10 kết quả đồng khả năng là trúng thưởng nên xác suất bằng \(\dfrac{1}{10}=0{,}1=10\%\).')],
  T(r'\(\dfrac{1}{10}\).', r'\(\dfrac{1}{10}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Coin and die', 'Đồng xu và xúc xắc'),
  T(r'a) A fair coin is tossed. Why are heads and tails equally likely? Give their probabilities. b) A fair die is rolled. Find the probability that it shows 2.', r'a) Tung một đồng xu cân đối. Vì sao mặt sấp và mặt ngửa đồng khả năng? Tính xác suất của chúng. b) Gieo một xúc xắc cân đối. Tính xác suất xuất hiện mặt 2 chấm.'),
  ('Fair = balanced and uniform.', 'Cân đối = cân đối và đồng chất.'),
  [T(r'a) The coin is balanced, so neither face is favored: each has probability \(\dfrac{1}{2}\).', r'a) Đồng xu cân đối nên không mặt nào được ưu tiên: mỗi mặt có xác suất \(\dfrac{1}{2}\).'),
   T(r'b) Six equally likely faces: \(\dfrac{1}{6}\).', r'b) Sáu mặt đồng khả năng: \(\dfrac{1}{6}\).')],
  T(r'\(\dfrac{1}{2}\); \(\dfrac{1}{6}\).', r'\(\dfrac{1}{2}\); \(\dfrac{1}{6}\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Boys and girls', 'Nam và nữ'),
  T(r'A class has 5 boys and 5 girls. The teacher picks one student at random. Find the probability that the student is a girl.', r'Một nhóm có 5 bạn nam và 5 bạn nữ. Cô giáo chọn ngẫu nhiên một bạn. Tính xác suất bạn được chọn là nữ.'),
  ('Equal numbers of boys and girls.', 'Số nam bằng số nữ.'),
  [T(r'“A boy is picked” and “a girl is picked” are equally likely and one of them always occurs, so each has probability \(\dfrac{1}{2}\).', r'Hai biến cố “chọn được bạn nam” và “chọn được bạn nữ” đồng khả năng, luôn có một biến cố xảy ra, nên mỗi biến cố có xác suất \(\dfrac{1}{2}\).')],
  T(r'\(\dfrac{1}{2}\).', r'\(\dfrac{1}{2}\).'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Comparing chances', 'So sánh khả năng'),
  T(r'Before a match between Team A and Team B, experts estimate Team A has a 60% chance of winning, 5% of a draw and 35% of losing. Which team has the greater chance of winning?', r'Trước trận đấu giữa đội A và đội B, các chuyên gia dự đoán đội A có 60% khả năng thắng, 5% hòa và 35% thua. Đội nào có khả năng thắng cao hơn?'),
  ('If A loses, B wins.', 'Đội A thua thì đội B thắng.'),
  [T(r'Team B wins with probability 35%; Team A with 60%. Since \(60\%\gt 35\%\), Team A is more likely to win.', r'Đội B thắng với xác suất 35%; đội A thắng với xác suất 60%. Vì \(60\%\gt 35\%\) nên đội A có khả năng thắng cao hơn.')],
  T(r'Team A.', r'Đội A.'))

_SETS = sp_g7e.BANK(sp_g7e.L30_GROUPS, start=1, seeds=(7301, 7302, 7303))
practice = LEVEL_PRACTICE(sp_g7e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>A probability greater than 1</b> (or negative) is always wrong.', r'<b>Xác suất lớn hơn 1</b> (hoặc âm) là luôn sai.'),
 (r'<b>The rule \(\dfrac{1}{k}\)</b> only works when the \(k\) events are equally likely: a bag with 7 white and 2 black balls does not give \(\dfrac{1}{2}\) for white.', r'<b>Quy tắc \(\dfrac{1}{k}\)</b> chỉ dùng khi \(k\) biến cố đồng khả năng: túi 7 bóng trắng, 2 bóng đen thì xác suất lấy bóng trắng không phải \(\dfrac{1}{2}\).'),
 (r'<b>Writing the number of outcomes instead of the probability</b>: a die has 6 faces, the probability of one face is \(\dfrac{1}{6}\), not 6.', r'<b>Viết số kết quả thay cho xác suất</b>: xúc xắc có 6 mặt, xác suất một mặt là \(\dfrac{1}{6}\), không phải 6.')]
summary = [
 (r'Probability: a number from 0 to 1; certain event 1, impossible event 0.', r'Xác suất: số từ 0 đến 1; biến cố chắc chắn 1, biến cố không thể 0.'),
 (r'\(k\) equally likely events (one always occurs): each has probability \(\dfrac{1}{k}\).', r'\(k\) biến cố đồng khả năng (luôn có một biến cố xảy ra): mỗi biến cố có xác suất \(\dfrac{1}{k}\).'),
 (r'Larger probability ⇒ more likely.', r'Xác suất lớn hơn ⇒ khả năng xảy ra cao hơn.'),
 (r'Key English: probability, equally likely, likelihood, fair coin, fair die.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[xác suất của biến cố]], [[đồng khả năng]], [[khả năng xảy ra]].')]
checks = [
 (r'I know the probabilities of certain and impossible events.', r'Em biết xác suất của biến cố chắc chắn và biến cố không thể.'),
 (r'I can find the probability of one of \(k\) equally likely events.', r'Em tính được xác suất của một trong \(k\) biến cố đồng khả năng.'),
 (r'I can compare the likelihood of events.', r'Em so sánh được khả năng xảy ra của các biến cố.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Getting to Know Probability', title_vi='Làm quen với xác suất của biến cố', topic=TOPIC,
       folder='probability', file='probability', catalog_title_vi='Làm quen với xác suất của biến cố',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Probability as a number from 0 to 1; certain and impossible events; equally likely events; comparing chances.', level='Basic', minutes=45,
       description_vi='Bài 30 – Xác suất là số từ 0 đến 1; xác suất của biến cố chắc chắn, không thể; các biến cố đồng khả năng; so sánh khả năng.',
       tags_vi=['xác suất'], prerequisites=['g7-probability-01'], tags=['probability', 'equally likely'], order=300)
