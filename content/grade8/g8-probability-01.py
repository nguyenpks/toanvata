# -*- coding: utf-8 -*-
"""Nội dung bài g8-probability-01 = Toán 8 KNTT, Bài 30: Kết quả có thể và kết quả thuận lợi – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 8 – Lesson 30 (tr. 114–115)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8g

LID = 'g8-probability-01'
CH = 'Mở đầu về tính xác suất của biến cố'
TOPIC = ('Probability', CH)
ensure_vocab([
 ('g8-possible-out', 'possible outcome', 'kết quả có thể', CH, 'Rolling a die has 6 possible outcomes.', ''),
 ('g8-favorable-out', 'favorable outcome', 'kết quả thuận lợi', CH, 'The outcomes 2, 4, 6 are favorable for “an even number”.', ''),
 ('g8-experiment', 'experiment (action)', 'hành động, thực nghiệm', CH, 'Rolling a die is an experiment.', ''),
 ('g8-event', 'event', 'biến cố (lớp 8)', CH, '“The number is even” is an event.', ''),
 ('g8-at-random', 'at random', 'ngẫu nhiên', CH, 'Choose a card at random.', ''),
 ('g8-equally-likely', 'equally likely', 'đồng khả năng', CH, 'The six outcomes of a fair die are equally likely.', ''),
])
load_vocab()

DT = '<div class="mbl-tablewrap"><table class="mbl-table"><thead><tr><th>%s</th>%s</tr></thead><tbody>%s</tbody></table></div>' % (
    TI('1st \\ 2nd', 'Thứ nhất \\ thứ hai'), ''.join('<th>%d</th>' % b for b in range(1, 7)),
    ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join('<td>(%d; %d)</td>' % (a, b) for b in range(1, 7))) for a in range(1, 7)))
assert sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 7) == 6

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('random events (grade 7)', 'biến cố ngẫu nhiên (lớp 7)'))
goals = [
 (r'list the possible outcomes of an experiment and recognize equally likely outcomes;', r'liệt kê được các [[kết quả có thể]] của một hành động, nhận biết các kết quả [[đồng khả năng]];'),
 (r'list the outcomes favorable for an event;', r'liệt kê được các [[kết quả thuận lợi]] cho một [[biến cố|biến cố (lớp 8)]];'),
 (r'count outcomes with two coins or two dice.', r'đếm kết quả khi tung hai đồng xu, gieo hai con xúc xắc.')]
vocab = [
 (r'<b>experiment</b> – an action whose result we cannot know in advance (roll a die, draw a card).', r'[[Hành động, thực nghiệm]] – việc làm mà ta không biết trước kết quả (gieo xúc xắc, rút thẻ).'),
 (r'<b>possible outcome</b> – a result that can happen.', r'[[Kết quả có thể]] – kết quả có thể xảy ra.'),
 (r'<b>event</b> – a statement about the outcome; <b>favorable outcome</b> – an outcome that makes the event happen.', r'[[Biến cố|biến cố (lớp 8)]] – sự kiện liên quan tới kết quả; [[kết quả thuận lợi]] – kết quả làm cho biến cố xảy ra.'),
 (r'<b>at random</b>; <b>equally likely</b> – each outcome has the same chance.', r'[[Ngẫu nhiên]]; [[đồng khả năng]] – mọi kết quả có khả năng xảy ra như nhau.')]
phrases = [
 (r'<b>List all the possible outcomes.</b>', r'Liệt kê tất cả các kết quả có thể.'),
 (r'<b>The outcomes are equally likely because the die is fair.</b>', r'Các kết quả đồng khả năng vì xúc xắc cân đối.'),
 (r'<b>Which outcomes are favorable for the event?</b>', r'Những kết quả nào thuận lợi cho biến cố?'),
 (r'<b>The event occurs if the number shown is even.</b>', r'Biến cố xảy ra nếu số chấm xuất hiện là số chẵn.')]
review = (T(r'<b>Grade 7.</b> Events can be certain, impossible or random.', r'<b>Lớp 7.</b> Biến cố có thể là chắc chắn, không thể hoặc ngẫu nhiên.'))

theory = '<h3>30.1 %s</h3>' % TI('Possible outcomes', 'Kết quả có thể')
theory += BOX('blue', ('Equally likely outcomes', 'Các kết quả đồng khả năng'),
  T(r'Rolling a fair die has 6 possible outcomes 1, 2, 3, 4, 5, 6; they are <b>equally likely</b>. Tossing a coin: H (heads), T (tails).', r'Gieo xúc xắc cân đối có 6 kết quả có thể 1, 2, 3, 4, 5, 6; chúng <b>đồng khả năng</b>. Tung đồng xu: N (ngửa), S (sấp).'),
  T(r'Rolling two dice: each outcome is an ordered pair; there are \(6\cdot 6=36\) outcomes.', r'Gieo hai con xúc xắc: mỗi kết quả là một cặp có thứ tự; có \(6\cdot 6=36\) kết quả.'), DT)
theory += '<h3>30.2 %s</h3>' % TI('Favorable outcomes', 'Kết quả thuận lợi')
theory += BOX('mint', ('Definition', 'Định nghĩa'),
  T(r'An outcome is <b>favorable</b> for an event \(A\) if \(A\) occurs when that outcome happens. Example: for “the die shows an even number”, the favorable outcomes are 2, 4, 6.', r'Một kết quả gọi là <b>thuận lợi</b> cho biến cố \(A\) nếu \(A\) xảy ra khi kết quả đó xảy ra. Ví dụ: với biến cố “số chấm là số chẵn”, các kết quả thuận lợi là 2, 4, 6.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Possible outcomes', 'Kết quả có thể'),
  T(r'A card is drawn at random from 12 cards numbered 1 to 12. List the possible outcomes. Are they equally likely?', r'Rút ngẫu nhiên một thẻ từ 12 thẻ đánh số 1 đến 12. Liệt kê các kết quả có thể. Chúng có đồng khả năng không?'),
  ('Each card is one outcome.', 'Mỗi thẻ là một kết quả.'),
  [T(r'Outcomes: 1, 2, …, 12 (12 outcomes); the cards are alike, so they are equally likely.', r'Các kết quả: 1, 2, …, 12 (12 kết quả); các thẻ giống nhau nên đồng khả năng.')],
  T(r'12 equally likely outcomes.', r'12 kết quả đồng khả năng.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Favorable outcomes', 'Kết quả thuận lợi'),
  T(r'For the cards of Example 1, list the outcomes favorable for \(A\): “the number is prime” and \(B\): “the number is a multiple of 4”.', r'Với các thẻ ở Ví dụ 1, liệt kê các kết quả thuận lợi cho \(A\): “số trên thẻ là số nguyên tố” và \(B\): “số trên thẻ chia hết cho 4”.'),
  ('Check each number.', 'Xét từng số.'),
  [T(r'\(A\): 2, 3, 5, 7, 11. \(B\): 4, 8, 12.', r'\(A\): 2, 3, 5, 7, 11. \(B\): 4, 8, 12.')],
  T(r'5 outcomes for \(A\), 3 for \(B\).', r'5 kết quả thuận lợi cho \(A\), 3 cho \(B\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Letters of a word', 'Chữ cái trong một từ'),
  T(r'A letter is chosen at random from the 11 letters of MATHEMATICS. How many outcomes are favorable for “the letter is M”? For “the letter is a vowel”?', r'Chọn ngẫu nhiên một chữ cái trong 11 chữ cái của từ MATHEMATICS. Có bao nhiêu kết quả thuận lợi cho biến cố “chữ M”? Cho biến cố “chữ cái là nguyên âm”?'),
  ('Each of the 11 positions is one outcome.', 'Mỗi vị trí trong 11 vị trí là một kết quả.'),
  [T(r'M appears 2 times: 2 outcomes. Vowels A, E, A, I: 4 outcomes.', r'Chữ M xuất hiện 2 lần: 2 kết quả. Nguyên âm A, E, A, I: 4 kết quả.')],
  T(r'2 and 4.', r'2 và 4.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Two coins', 'Hai đồng xu'),
  T(r'Toss two coins. List the possible outcomes and the outcomes favorable for “exactly one head”.', r'Tung hai đồng xu. Liệt kê các kết quả có thể và các kết quả thuận lợi cho biến cố “có đúng một mặt ngửa”.'),
  ('Ordered pairs.', 'Các cặp có thứ tự.'),
  [T(r'Possible: HH, HT, TH, TT (4 outcomes).', r'Có thể: NN, NS, SN, SS (4 kết quả).'), T(r'Favorable: HT, TH.', r'Thuận lợi: NS, SN.')],
  T(r'4 possible, 2 favorable.', r'4 kết quả có thể, 2 kết quả thuận lợi.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Two dice', 'Hai con xúc xắc'),
  T(r'Roll two dice. Use the table to count the outcomes with a sum of 7.', r'Gieo hai con xúc xắc. Dùng bảng để đếm số kết quả có tổng số chấm bằng 7.'),
  ('Look at the diagonal of the table.', 'Xem đường chéo của bảng.'),
  [T(r'\((1; 6), (2; 5), (3; 4), (4; 3), (5; 2), (6; 1)\).', r'\((1; 6), (2; 5), (3; 4), (4; 3), (5; 2), (6; 1)\).')],
  T(r'6 outcomes out of 36.', r'6 trong 36 kết quả.'))

_SETS = sp_g8g.BANK(sp_g8g.L30_GROUPS, start=1, seeds=(8301, 8302, 8303))
practice = LEVEL_PRACTICE(sp_g8g.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Counting HT and TH as one outcome.</b> With two coins they are different outcomes.', r'<b>Coi NS và SN là một kết quả.</b> Với hai đồng xu, đó là hai kết quả khác nhau.'),
 (r'<b>Forgetting repeated letters.</b> In MATHEMATICS each position is one outcome.', r'<b>Bỏ sót chữ lặp lại.</b> Trong từ MATHEMATICS, mỗi vị trí là một kết quả.'),
 (r'<b>1 is not a prime number.</b>', r'<b>1 không phải là số nguyên tố.</b>'),
 (r'<b>Outcomes that are not equally likely</b> (e.g. a spinner with unequal sectors) must be treated carefully.', r'<b>Các kết quả không đồng khả năng</b> (ví dụ vòng quay chia không đều) cần xét cẩn thận.')]
summary = [
 (r'Possible outcomes: all results of an experiment; a fair die, coin or card gives equally likely outcomes.', r'Kết quả có thể: mọi kết quả của hành động; xúc xắc, đồng xu, thẻ cân đối cho các kết quả đồng khả năng.'),
 (r'Favorable outcomes for \(A\): the outcomes that make \(A\) occur.', r'Kết quả thuận lợi cho \(A\): các kết quả làm cho \(A\) xảy ra.'),
 (r'Two coins: 4 outcomes; two dice: 36 outcomes (ordered pairs).', r'Hai đồng xu: 4 kết quả; hai xúc xắc: 36 kết quả (cặp có thứ tự).'),
 (r'Key English: experiment, possible outcome, favorable outcome, event, at random, equally likely.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[hành động, thực nghiệm]], [[kết quả có thể]], [[kết quả thuận lợi]], [[biến cố|biến cố (lớp 8)]], [[ngẫu nhiên]], [[đồng khả năng]].')]
checks = [
 (r'I can list possible outcomes.', r'Em liệt kê được các kết quả có thể.'),
 (r'I can list favorable outcomes for an event.', r'Em liệt kê được các kết quả thuận lợi cho biến cố.'),
 (r'I can count outcomes with two coins or two dice.', r'Em đếm được kết quả khi tung hai đồng xu, gieo hai xúc xắc.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Possible Outcomes and Favorable Outcomes', title_vi='Kết quả có thể và kết quả thuận lợi', topic=TOPIC,
       folder='probability', file='outcomes', catalog_title_vi='Kết quả có thể và kết quả thuận lợi',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Possible and favorable outcomes; equally likely outcomes.', level='Basic', minutes=45,
       description_vi='Bài 30 – Kết quả có thể, kết quả đồng khả năng; kết quả thuận lợi cho một biến cố.',
       tags_vi=['kết quả có thể', 'kết quả thuận lợi'],
       prerequisites=[], tags=['outcomes', 'events'], order=300)
