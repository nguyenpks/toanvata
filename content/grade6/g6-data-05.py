# -*- coding: utf-8 -*-
"""Nội dung bài g6-data-05 = Toán 6 KNTT, Bài 42: Kết quả có thể và sự kiện trong trò chơi, thí nghiệm – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 9 – Lesson 42. Đồng xu: Mức 1 N (ngửa) / S (sấp); Mức 2–3 H (heads) / T (tails)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g6h
import fig_g6 as F
from fig_g7 import TBL

LID = 'g6-data-05'
CH = 'Dữ liệu và xác suất thực nghiệm'
TOPIC = ('Data and experimental probability', CH)
ensure_vocab([
 ('g6-experiment', 'experiment', 'thí nghiệm', CH, 'Tossing a coin is a simple experiment.', ''),
 ('g6-event', 'event', 'sự kiện', CH, 'Getting an even number is an event.', ''),
 ('g6-coin-toss', 'toss a coin', 'tung đồng xu', CH, 'A coin toss can result in heads or tails.', ''),
 ('g6-roll-die', 'roll a die', 'gieo xúc xắc', CH, 'Roll a die and record the number shown.', ''),
 ('g6-spinner', 'spinner', 'vòng quay (may mắn)', CH, 'The spinner has four labelled sections.', ''),
])
load_vocab()

F_SPIN = F.spinner(['A', 'B', 'C', 'D'], cap=('A spinner with four equal sections A, B, C, D.', 'Vòng quay có bốn phần bằng nhau A, B, C, D.'))
T_TWO = TBL([('Coin 1', 'Đồng xu 1'), ('Coin 2', 'Đồng xu 2'), ('Outcome', 'Kết quả')],
  [[('H', 'N'), ('H', 'N'), ('HH', 'NN')], [('H', 'N'), ('T', 'S'), ('HT', 'NS')], [('T', 'S'), ('H', 'N'), ('TH', 'SN')], [('T', 'S'), ('T', 'S'), ('TT', 'SS')]],
  cap=('Tossing two coins: 4 possible outcomes (H: heads, T: tails)', 'Tung hai đồng xu: 4 kết quả có thể (N: mặt ngửa, S: mặt sấp)'))

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes (1 period)', '45 phút (1 tiết)'), before=('Data (Lessons 38–41)', 'Dữ liệu (Bài 38–41)'))
goals = [
 (r'list all possible outcomes of a simple game or experiment;', r'liệt kê các [[kết quả có thể]] của một trò chơi, [[thí nghiệm]] đơn giản;'),
 (r'decide which outcomes make an event occur;', r'chỉ ra các kết quả làm cho một [[sự kiện]] xảy ra;'),
 (r'tell whether an event can occur, may occur or always occurs.', r'nhận biết sự kiện không thể xảy ra, có thể xảy ra, chắc chắn xảy ra.')]
vocab = [
 (r'<b>experiment</b>, <b>game</b>, <b>outcome</b>, <b>possible outcome</b>.', r'[[Thí nghiệm]], trò chơi, kết quả, [[kết quả có thể]].'),
 (r'<b>event</b>, <b>occur</b>, <b>toss a coin</b> (heads, tails), <b>roll a die</b>, <b>spinner</b>.', r'[[Sự kiện]], xảy ra, [[tung đồng xu]] (mặt ngửa, mặt sấp), [[gieo xúc xắc]], [[vòng quay|vòng quay (may mắn)]].')]
phrases = [
 (r'<b>The possible outcomes are 1, 2, 3, 4, 5 and 6.</b>', r'Các kết quả có thể là 1; 2; 3; 4; 5; 6.'),
 (r'<b>Let A be the event “the number shown is greater than 4”.</b>', r'Gọi A là sự kiện “số chấm xuất hiện lớn hơn 4”.'),
 (r'<b>The event occurs when the outcome is 5 or 6.</b>', r'Sự kiện xảy ra khi kết quả là 5 hoặc 6.')]
review = T(r'<b>Lesson 38.</b> We record data from observations and experiments.', r'<b>Bài 38.</b> Dữ liệu có thể thu được từ quan sát, thí nghiệm.')

theory = '<h3>42.1 %s</h3>' % TI('Possible outcomes', 'Kết quả có thể')
theory += BOX('blue', ('Outcomes', 'Kết quả có thể'),
  T(r'When we toss a coin, roll a die or spin a spinner, we cannot know the result in advance. The results that can happen are the <b>possible outcomes</b>.', r'Khi tung đồng xu, gieo xúc xắc, quay vòng quay…, ta không biết trước kết quả. Những kết quả có thể xảy ra gọi là <b>kết quả có thể</b>.'),
  T(r'Coin: 2 outcomes, heads (H) and tails (T). Six-sided die: 6 outcomes 1, 2, 3, 4, 5, 6. Spinner with sections A, B, C, D: 4 outcomes.', r'Đồng xu: 2 kết quả, mặt ngửa (N) và mặt sấp (S). Xúc xắc sáu mặt: 6 kết quả 1; 2; 3; 4; 5; 6. Vòng quay có các phần A, B, C, D: 4 kết quả.'))
theory += F_SPIN
theory += T_TWO
theory += '<h3>42.2 %s</h3>' % TI('Events', 'Sự kiện')
theory += BOX('mint', ('Event', 'Sự kiện'),
  T(r'An <b>event</b> is a statement about the outcome, e.g. “the die shows an even number”. The event <b>occurs</b> if the outcome is one of the outcomes that make it true: here 2, 4 or 6.', r'<b>Sự kiện</b> là một mệnh đề về kết quả, chẳng hạn “xúc xắc xuất hiện mặt có số chấm chẵn”. Sự kiện <b>xảy ra</b> nếu kết quả là một trong các kết quả làm nó đúng: ở đây là 2; 4; 6.'),
  T(r'An event may occur or may not occur (getting 4 on a die); it can be impossible (getting 7) or certain (getting a number less than 10).', r'Một sự kiện có thể xảy ra hoặc không (gieo được mặt 4); có sự kiện không thể xảy ra (gieo được mặt 7), có sự kiện chắc chắn xảy ra (gieo được số chấm nhỏ hơn 10).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Rolling a die', 'Gieo xúc xắc'),
  T(r'A six-sided die is rolled once. List all the possible outcomes. Let A be the event “the number shown is greater than 4”. Which outcomes make A occur?', r'Gieo một con xúc xắc sáu mặt. Liệt kê các kết quả có thể. Gọi A là sự kiện “số chấm xuất hiện lớn hơn 4”. Những kết quả nào làm cho A xảy ra?'),
  ('Check each number from 1 to 6.', 'Xét từng số từ 1 đến 6.'),
  [T(r'Possible outcomes: 1, 2, 3, 4, 5, 6. Numbers greater than 4: 5 and 6.', r'Các kết quả có thể: 1; 2; 3; 4; 5; 6. Các số lớn hơn 4: 5 và 6.')],
  T(r'5 and 6.', r'5 và 6.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Tossing two coins', 'Tung hai đồng xu'),
  T(r'Two coins are tossed. List the possible outcomes (H for heads, T for tails). Let B be the event “exactly one head occurs”. Which outcomes make B occur?', r'Tung hai đồng xu. Liệt kê các kết quả có thể (N: mặt ngửa, S: mặt sấp). Gọi B là sự kiện “có đúng một mặt ngửa”. Những kết quả nào làm cho B xảy ra?'),
  ('Use the table in 42.1.', 'Dùng bảng ở mục 42.1.'),
  [T(r'Outcomes: HH, HT, TH, TT. Exactly one head: HT and TH.', r'Các kết quả: NN, NS, SN, SS. Có đúng một mặt ngửa: NS và SN.')],
  T(r'HT and TH.', r'NS và SN.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Spinner', 'Vòng quay'),
  T(r'The spinner in 42.1 has four equal sections A, B, C, D. List all possible outcomes. Which outcomes belong to the event “the letter is a vowel”?', r'Vòng quay ở mục 42.1 có bốn phần bằng nhau A, B, C, D. Liệt kê các kết quả có thể. Những kết quả nào làm cho sự kiện “mũi tên chỉ vào một nguyên âm” xảy ra?'),
  ('Vowels: A, E, I, O, U.', 'Nguyên âm: A, E, I, O, U.'),
  [T(r'Outcomes: A, B, C, D. Only A is a vowel.', r'Các kết quả: A, B, C, D. Chỉ có A là nguyên âm.')],
  T(r'Only A.', r'Chỉ có A.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Drawing cards', 'Rút thẻ'),
  T(r'A bag contains cards numbered 1, 2, 3, 4, 5. One card is drawn. Describe the event “an even number is drawn” by listing its outcomes. Is the event “a number less than 10 is drawn” possible, impossible or certain?', r'Một túi có các thẻ ghi số 1; 2; 3; 4; 5. Rút một thẻ. Liệt kê các kết quả làm cho sự kiện “rút được thẻ ghi số chẵn” xảy ra. Sự kiện “rút được thẻ ghi số nhỏ hơn 10” là không thể, có thể hay chắc chắn xảy ra?'),
  ('Compare with all outcomes 1–5.', 'So sánh với các kết quả 1 đến 5.'),
  [T(r'Even numbers: 2 and 4. Every card is less than 10, so that event always occurs.', r'Số chẵn: 2 và 4. Mọi thẻ đều ghi số nhỏ hơn 10 nên sự kiện đó chắc chắn xảy ra.')],
  T(r'2, 4; certain.', r'2; 4; chắc chắn xảy ra.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Designing a game', 'Thiết kế trò chơi'),
  T(r'Lan and Minh play: a die is rolled; Lan wins if the number is a multiple of 3, Minh wins if the number is 1 or 2. List the outcomes for each player. Is there an outcome where nobody wins?', r'Lan và Minh chơi gieo xúc xắc: Lan thắng nếu số chấm là bội của 3, Minh thắng nếu số chấm là 1 hoặc 2. Liệt kê các kết quả làm mỗi bạn thắng. Có kết quả nào không ai thắng không?'),
  ('Multiples of 3 up to 6.', 'Bội của 3 không vượt quá 6.'),
  [T(r'Lan: 3, 6. Minh: 1, 2. The outcomes 4 and 5 give no winner.', r'Lan: 3; 6. Minh: 1; 2. Các kết quả 4 và 5 không ai thắng.')],
  T(r'Lan 3, 6; Minh 1, 2; nobody wins with 4 or 5.', r'Lan: 3; 6; Minh: 1; 2; không ai thắng khi ra 4 hoặc 5.'))

_SETS = sp_g6h.BANK(sp_g6h.L42_GROUPS, start=1, seeds=(6421, 6422, 6423))
practice = LEVEL_PRACTICE(sp_g6h.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Forgetting an outcome:</b> two coins have 4 outcomes, because HT and TH are different.', r'<b>Bỏ sót kết quả:</b> tung hai đồng xu có 4 kết quả vì NS và SN là khác nhau.'),
 (r'<b>Confusing an outcome with an event:</b> “getting 5” is one outcome; “getting an odd number” is an event with outcomes 1, 3, 5.', r'<b>Nhầm kết quả với sự kiện:</b> “được mặt 5” là một kết quả; “được số lẻ” là sự kiện gồm các kết quả 1; 3; 5.'),
 (r'<b>Impossible outcomes:</b> a die cannot show 0 or 7.', r'<b>Kết quả không thể có:</b> xúc xắc không thể ra mặt 0 hay 7.')]
summary = [
 (r'Possible outcomes: all results that can happen (coin 2, die 6, two coins 4).', r'Kết quả có thể: mọi kết quả có thể xảy ra (đồng xu 2, xúc xắc 6, hai đồng xu 4).'),
 (r'An event occurs when the outcome is one that makes it true.', r'Sự kiện xảy ra khi kết quả là một trong các kết quả làm nó đúng.'),
 (r'Key English: outcome, event, occur, toss a coin, roll a die, spinner.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[kết quả có thể]], [[sự kiện]], [[tung đồng xu]], [[gieo xúc xắc]], [[thí nghiệm]].')]
checks = [
 (r'I can list all possible outcomes.', r'Em liệt kê được các kết quả có thể.'),
 (r'I can find the outcomes that make an event occur.', r'Em chỉ ra được các kết quả làm cho sự kiện xảy ra.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Possible Outcomes and Events in Games and Experiments', title_vi='Kết quả có thể và sự kiện trong trò chơi, thí nghiệm', topic=TOPIC,
       folder='data-probability', file='outcomes-events', catalog_title_vi='Kết quả có thể và sự kiện trong trò chơi, thí nghiệm',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Possible outcomes of games and experiments; events and the outcomes that make them occur.', level='Basic', minutes=45,
       description_vi='Bài 42 – Kết quả có thể của trò chơi, thí nghiệm; sự kiện và các kết quả làm sự kiện xảy ra.',
       tags_vi=['kết quả có thể', 'sự kiện'], prerequisites=['g6-data-04'], tags=['outcome', 'event'], order=420)
