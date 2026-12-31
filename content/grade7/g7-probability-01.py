# -*- coding: utf-8 -*-
"""Nội dung bài g7-probability-01 = Toán 7 KNTT, Bài 29: Làm quen với biến cố – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 7 (2026), Chapter 8 – Lesson 29 (tr. 105–107), Part 3 (tr. 154)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g7e

LID = 'g7-probability-01'
CH = 'Làm quen với biến cố và xác suất của biến cố'
TOPIC = ('Events and Probability', CH)
ensure_vocab([
 ('g7-event', 'event', 'biến cố', CH, '“The die shows 6” is an event.', ''),
 ('g7-certain', 'certain event', 'biến cố chắc chắn', CH, '“The number shown is less than 7” is a certain event.', ''),
 ('g7-impossible', 'impossible event', 'biến cố không thể', CH, '“The number shown is 7” is an impossible event.', ''),
 ('g7-random-event', 'random event', 'biến cố ngẫu nhiên', CH, '“The number shown is even” is a random event.', ''),
 ('g7-outcome', 'outcome', 'kết quả (của phép thử)', CH, 'Rolling a die has six possible outcomes.', ''),
 ('g7-fair-game', 'fair game', 'trò chơi công bằng', CH, 'A game is fair when both players have the same chance of winning.', ''),
])
load_vocab()
S2 = [a + b for a in range(1, 7) for b in range(1, 7)]
assert min(S2) == 2 and max(S2) == 12 and 7 in S2

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Probability experiments in grade 6', 'Xác suất thực nghiệm lớp 6'))
goals = [
 (r'recognize certain, impossible and random events;', r'nhận biết [[biến cố chắc chắn]], [[biến cố không thể]], [[biến cố ngẫu nhiên]];'),
 (r'list the outcomes that make an event occur;', r'liệt kê được các [[kết quả|kết quả (của phép thử)]] làm cho một [[biến cố]] xảy ra;'),
 (r'decide whether a simple game is fair.', r'nhận xét được một [[trò chơi công bằng]] hay không.')]
vocab = [
 (r'<b>event</b>, <b>outcome</b>; roll a die, toss a coin, draw a card.', r'[[Biến cố]], [[kết quả|kết quả (của phép thử)]]; gieo xúc xắc, tung đồng xu, rút thẻ.'),
 (r'<b>certain event</b> – always occurs; <b>impossible event</b> – never occurs.', r'[[Biến cố chắc chắn]] – luôn xảy ra; [[biến cố không thể]] – không bao giờ xảy ra.'),
 (r'<b>random event</b> – may or may not occur.', r'[[Biến cố ngẫu nhiên]] – có thể xảy ra, có thể không.')]
phrases = [
 (r'<b>Event A is certain because every possible outcome makes it occur.</b>', r'Biến cố A chắc chắn vì mọi kết quả có thể đều làm A xảy ra.'),
 (r'<b>Event B is random: it occurs if card 2 is drawn, but not if card 6 is drawn.</b>', r'Biến cố B ngẫu nhiên: xảy ra nếu rút được thẻ 2, không xảy ra nếu rút được thẻ 6.'),
 (r'<b>The game is fair because both players have three winning outcomes.</b>', r'Trò chơi công bằng vì mỗi bạn có ba kết quả thắng.')]
review = T(r'<b>Grade 6.</b> Possible outcomes of tossing a coin (heads, tails) and rolling a die (1 to 6).', r'<b>Lớp 6.</b> Các kết quả có thể khi tung đồng xu (sấp, ngửa) và gieo xúc xắc (1 đến 6 chấm).')

theory = '<h3>29.1 %s</h3>' % TI('Events', 'Biến cố')
theory += BOX('blue', ('Three kinds of events', 'Ba loại biến cố'),
  T(r'An <b>event</b> is something that may or may not happen in an experiment (e.g. “the die shows an even number”).', r'<b>Biến cố</b> là sự kiện có thể xảy ra hoặc không xảy ra trong một phép thử (ví dụ “xúc xắc ra số chẵn”).'),
  T(r'A <b>certain event</b> always occurs; an <b>impossible event</b> never occurs; a <b>random event</b> may or may not occur – we cannot know in advance.', r'<b>Biến cố chắc chắn</b> luôn xảy ra; <b>biến cố không thể</b> không bao giờ xảy ra; <b>biến cố ngẫu nhiên</b> có thể xảy ra hoặc không – không biết trước được.'),
  T(r'To classify an event, list all possible outcomes and check which of them make the event occur: all → certain; none → impossible; some → random.', r'Để phân loại, liệt kê mọi kết quả có thể và kiểm tra kết quả nào làm biến cố xảy ra: tất cả → chắc chắn; không có → không thể; một số → ngẫu nhiên.'))
theory += BOX('mint', ('Fair games', 'Trò chơi công bằng'),
  T(r'A game is <b>fair</b> when every player has the same chance of winning, e.g. the same number of winning outcomes among equally likely outcomes.', r'Trò chơi <b>công bằng</b> khi mọi người chơi có khả năng thắng như nhau, chẳng hạn số kết quả thắng bằng nhau (các kết quả đồng khả năng).'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Two dice', 'Gieo hai xúc xắc'),
  T(r'Two dice are rolled. Classify: A “the sum is greater than 1”; B “the sum is 7”; C “the sum is 13”.', r'Gieo hai con xúc xắc. Phân loại các biến cố: A “tổng số chấm lớn hơn 1”; B “tổng số chấm bằng 7”; C “tổng số chấm bằng 13”.'),
  ('The sum is between 2 and 12.', 'Tổng nằm trong khoảng từ 2 đến 12.'),
  [T(r'A is certain (smallest sum \(1+1=2\gt 1\)). B is random (e.g. \(1+6\), \(3+4\), but not always). C is impossible (greatest sum \(6+6=12\)).', r'A chắc chắn (tổng nhỏ nhất \(1+1=2\gt 1\)). B ngẫu nhiên (ví dụ \(1+6\), \(3+4\), nhưng không phải lúc nào cũng vậy). C không thể (tổng lớn nhất \(6+6=12\)).')],
  T(r'A certain, B random, C impossible.', r'A chắc chắn, B ngẫu nhiên, C không thể.'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Numbered cards', 'Rút thẻ'),
  T(r'A box contains four cards numbered 1, 2, 3, 6. One card is drawn at random. Classify: A “the number is prime”; B “the number is less than 7”; C “the number is greater than 10”.', r'Một hộp có bốn thẻ ghi số 1; 2; 3; 6. Rút ngẫu nhiên một thẻ. Phân loại: A “số rút được là số nguyên tố”; B “số rút được nhỏ hơn 7”; C “số rút được lớn hơn 10”.'),
  ('Check each card.', 'Kiểm tra từng thẻ.'),
  [T(r'A is random: it occurs for cards 2 and 3, not for 1 and 6.', r'A ngẫu nhiên: xảy ra khi rút thẻ 2 hoặc 3, không xảy ra khi rút thẻ 1 hoặc 6.'),
   T(r'B is certain; C is impossible.', r'B chắc chắn; C không thể.')],
  T(r'A random, B certain, C impossible.', r'A ngẫu nhiên, B chắc chắn, C không thể.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Lucky wheel', 'Vòng quay may mắn'),
  T(r'A lucky wheel has sectors 100, 200, 300, 400, 500 and 1 000 points. Classify: A “the score is greater than 500”; B “the score is less than 100”; C “the score is at least 100”.', r'Vòng quay có các ô 100, 200, 300, 400, 500 và 1 000 điểm. Phân loại: A “số điểm lớn hơn 500”; B “số điểm nhỏ hơn 100”; C “số điểm ít nhất là 100”.'),
  ('“At least 100” means ≥ 100.', '“Ít nhất 100” nghĩa là ≥ 100.'),
  [T(r'A is random (only 1 000 makes it occur); B is impossible; C is certain.', r'A ngẫu nhiên (chỉ ô 1 000 làm A xảy ra); B không thể; C chắc chắn.')],
  T(r'A random, B impossible, C certain.', r'A ngẫu nhiên, B không thể, C chắc chắn.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Outcomes of an event', 'Kết quả làm biến cố xảy ra'),
  T(r'A number is chosen at random from \(\{2, 3, 5, 6, 7, 8, 10\}\). Which outcomes make each event occur? A “the number is prime”; D “the number is even”; E “the number is greater than 1”.', r'Chọn ngẫu nhiên một số trong tập \(\{2; 3; 5; 6; 7; 8; 10\}\). Những kết quả nào làm mỗi biến cố xảy ra? A “số được chọn là số nguyên tố”; D “số được chọn là số chẵn”; E “số được chọn lớn hơn 1”.'),
  ('Go through the seven numbers.', 'Xét lần lượt bảy số.'),
  [T(r'A: 2, 3, 5, 7 (random). D: 2, 6, 8, 10 (random). E: all seven numbers (certain).', r'A: 2; 3; 5; 7 (ngẫu nhiên). D: 2; 6; 8; 10 (ngẫu nhiên). E: cả bảy số (chắc chắn).')],
  T(r'See above.', r'Xem lời giải.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Is the game fair?', 'Trò chơi có công bằng không?'),
  T(r'An and Binh roll a die. Game 1: An wins if the number is even, Binh if it is odd. Game 2: An wins if the number is greater than 4, otherwise Binh wins. Which game is fair?', r'An và Bình gieo một con xúc xắc. Trò 1: An thắng nếu ra số chẵn, Bình thắng nếu ra số lẻ. Trò 2: An thắng nếu ra số lớn hơn 4, ngược lại Bình thắng. Trò chơi nào công bằng?'),
  ('Count the winning outcomes of each player.', 'Đếm số kết quả thắng của mỗi bạn.'),
  [T(r'Game 1: An 2, 4, 6; Binh 1, 3, 5 – three each: fair.', r'Trò 1: An có 2; 4; 6, Bình có 1; 3; 5 – mỗi bạn ba kết quả: công bằng.'),
   T(r'Game 2: An 5, 6 (two outcomes); Binh 1, 2, 3, 4 (four outcomes): not fair.', r'Trò 2: An có 5; 6 (hai kết quả), Bình có 1; 2; 3; 4 (bốn kết quả): không công bằng.')],
  T(r'Game 1.', r'Trò 1.'))

_SETS = sp_g7e.BANK(sp_g7e.L29_GROUPS, start=1, seeds=(7291, 7292, 7293))
practice = LEVEL_PRACTICE(sp_g7e.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Calling an event impossible because it is unlikely:</b> a sum of 12 with two dice is rare but random, not impossible.', r'<b>Cho rằng biến cố khó xảy ra là không thể:</b> tổng 12 khi gieo hai xúc xắc hiếm khi xảy ra nhưng vẫn là biến cố ngẫu nhiên.'),
 (r'<b>Forgetting outcomes:</b> always list all possible outcomes before classifying.', r'<b>Bỏ sót kết quả:</b> luôn liệt kê đủ các kết quả có thể trước khi phân loại.'),
 (r'<b>“At least 100”</b> includes 100 itself.', r'<b>“Ít nhất 100”</b> bao gồm cả 100.')]
summary = [
 (r'Certain event: always occurs. Impossible event: never occurs. Random event: may or may not occur.', r'Biến cố chắc chắn: luôn xảy ra. Biến cố không thể: không bao giờ xảy ra. Biến cố ngẫu nhiên: có thể xảy ra hoặc không.'),
 (r'Classify by checking every possible outcome.', r'Phân loại bằng cách kiểm tra mọi kết quả có thể.'),
 (r'A game is fair when the players have equal chances of winning.', r'Trò chơi công bằng khi các người chơi có khả năng thắng như nhau.'),
 (r'Key English: event, outcome, certain, impossible, random event, fair game.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[biến cố]], [[kết quả|kết quả (của phép thử)]], [[biến cố chắc chắn]], [[biến cố không thể]], [[biến cố ngẫu nhiên]], [[trò chơi công bằng]].')]
checks = [
 (r'I can classify an event as certain, impossible or random.', r'Em phân loại được biến cố chắc chắn, không thể, ngẫu nhiên.'),
 (r'I can list the outcomes that make an event occur.', r'Em liệt kê được các kết quả làm biến cố xảy ra.'),
 (r'I can decide whether a game is fair.', r'Em nhận xét được trò chơi có công bằng không.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Getting to Know Events', title_vi='Làm quen với biến cố', topic=TOPIC,
       folder='probability', file='events', catalog_title_vi='Làm quen với biến cố',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Certain, impossible and random events; outcomes that make an event occur; fair games.', level='Basic', minutes=45,
       description_vi='Bài 29 – Biến cố chắc chắn, không thể, ngẫu nhiên; kết quả làm biến cố xảy ra; trò chơi công bằng.',
       tags_vi=['biến cố'], prerequisites=['g7-polynomials-05'], tags=['event', 'random event'], order=290)
