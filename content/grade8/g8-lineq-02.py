# -*- coding: utf-8 -*-
"""Nội dung bài g8-lineq-02 = Toán 8 KNTT, Bài 26: Giải bài toán bằng cách lập phương trình – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 8 (2026), Chapter 7 – Lesson 26 (tr. 100–101)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8f

LID = 'g8-lineq-02'
CH = 'Phương trình bậc nhất và hàm số bậc nhất'
TOPIC = ('Linear Equations and Linear Functions', CH)
ensure_vocab([
 ('g8-unknown', 'unknown', 'ẩn (số)', CH, 'Let x be the unknown number of shirts.', ''),
 ('g8-cond-unknown', 'condition (of the unknown)', 'điều kiện của ẩn', CH, 'Condition: x is a natural number.', ''),
 ('g8-represent', 'represent (in terms of the unknown)', 'biểu diễn (theo ẩn)', CH, 'Represent the length in terms of x.', ''),
 ('g8-setup-eq', 'set up an equation', 'lập phương trình', CH, 'Set up an equation from the perimeter.', ''),
 ('g8-check-ans', 'check the answer', 'kiểm tra (đối chiếu) nghiệm', CH, 'Check the answer against the condition.', ''),
])
load_vocab()

assert 2 * (12 + 16) == 56 and 40 * 3 == 60 * 2 and 30 * 6 == 180 and (180 + 20) / 40 == 5 and 0.6 * 200 + 0.3 * 100 == 150

TAB = ('<div class="mbl-tablewrap"><table class="mbl-table"><thead><tr><th></th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>'
       '<tr><th>%s</th><td>40</td><td>\\(x+1\\)</td><td>\\(40(x+1)\\)</td></tr><tr><th>%s</th><td>60</td><td>\\(x\\)</td><td>\\(60x\\)</td></tr></tbody></table></div>') % (
    TI('Speed (km/h)', 'Vận tốc (km/h)'), TI('Time (h)', 'Thời gian (giờ)'), TI('Distance (km)', 'Quãng đường (km)'), TI('Truck', 'Xe tải'), TI('Coach', 'Xe khách'))

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'), before=('Lesson 25', 'Bài 25'))
goals = [
 (r'know the steps of solving a word problem by setting up an equation;', r'nắm được các bước giải bài toán bằng cách [[lập phương trình]];'),
 (r'choose the unknown, state its condition and represent other quantities;', r'chọn [[ẩn|ẩn (số)]], đặt [[điều kiện của ẩn]], [[biểu diễn|biểu diễn (theo ẩn)]] các đại lượng khác;'),
 (r'solve problems about numbers, geometry, motion, productivity and mixtures.', r'giải bài toán về số, hình học, chuyển động, năng suất, pha trộn.')]
vocab = [
 (r'<b>unknown</b> – the quantity we call \(x\).', r'[[Ẩn|ẩn (số)]] – đại lượng gọi là \(x\).'),
 (r'<b>condition</b> – e.g. \(x\) is a natural number, \(x>0\).', r'[[Điều kiện của ẩn]] – ví dụ \(x\) là số tự nhiên, \(x>0\).'),
 (r'<b>represent</b> – write other quantities in terms of \(x\).', r'[[Biểu diễn|biểu diễn (theo ẩn)]] – viết các đại lượng khác theo \(x\).'),
 (r'<b>set up an equation</b> – write the relation between the quantities.', r'[[Lập phương trình]] – viết mối liên hệ giữa các đại lượng.'),
 (r'<b>check the answer</b> – compare the solution with the condition.', r'[[Kiểm tra|kiểm tra (đối chiếu) nghiệm]] – đối chiếu nghiệm với điều kiện.')]
phrases = [
 (r'<b>Let \(x\) (cm) be the width, \(x>0\).</b>', r'Gọi chiều rộng là \(x\) (cm), \(x>0\).'),
 (r'<b>Then the length is \(x+4\) cm.</b>', r'Khi đó chiều dài là \(x+4\) (cm).'),
 (r'<b>According to the problem, we have the equation …</b>', r'Theo đề bài, ta có phương trình …'),
 (r'<b>This value satisfies the condition, so …</b>', r'Giá trị này thỏa mãn điều kiện, vậy …')]
review = (T(r'<b>Lesson 25.</b> \(2(2x+4)=56\Leftrightarrow 4x=48\Leftrightarrow x=12\).', r'<b>Bài 25.</b> \(2(2x+4)=56\Leftrightarrow 4x=48\Leftrightarrow x=12\).'))

theory = '<h3>26.1 %s</h3>' % TI('Steps', 'Các bước giải')
theory += BOX('mint', ('Three steps', 'Ba bước'),
  T(r'<b>Step 1. Set up the equation:</b> choose the unknown and its condition; represent the other quantities in terms of the unknown; write the equation.', r'<b>Bước 1. Lập phương trình:</b> chọn ẩn và đặt điều kiện; biểu diễn các đại lượng chưa biết theo ẩn và các đại lượng đã biết; lập phương trình.'),
  T(r'<b>Step 2. Solve the equation.</b>', r'<b>Bước 2. Giải phương trình.</b>'),
  T(r'<b>Step 3. Answer:</b> check which solutions satisfy the condition, then conclude.', r'<b>Bước 3. Trả lời:</b> kiểm tra nghiệm nào thỏa mãn điều kiện rồi kết luận.'))
theory += BOX('blue', ('Useful relations', 'Một số quan hệ thường dùng'),
  T(r'distance = speed × time; work = productivity × time; amount of substance = concentration × mass of solution; perimeter of a rectangle = 2(length + width).', r'quãng đường = vận tốc · thời gian; khối lượng công việc = năng suất · thời gian; lượng chất tan = nồng độ · khối lượng dung dịch; chu vi hình chữ nhật = 2(dài + rộng).'),
  T(r'A table helps in motion problems:', r'Lập bảng giúp giải bài toán chuyển động:'), TAB)

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Choosing the unknown', 'Chọn ẩn'),
  T(r'Lan is \(x\) years old; her mother is 3 times as old. Write the mother\'s age now and Lan\'s age in 5 years.'.replace("\\'", "’"), r'Lan \(x\) tuổi, tuổi mẹ gấp 3 lần tuổi Lan. Viết tuổi mẹ hiện nay và tuổi Lan sau 5 năm nữa.'),
  (r'Represent in terms of \(x\).', r'Biểu diễn theo \(x\).'),
  [T(r'Mother: \(3x\) years; Lan in 5 years: \(x+5\) years (\(x\) a positive integer).', r'Tuổi mẹ: \(3x\); tuổi Lan sau 5 năm: \(x+5\) (\(x\) nguyên dương).')],
  T(r'\(3x\) and \(x+5\).', r'\(3x\) và \(x+5\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('A rectangle', 'Hình chữ nhật'),
  T(r'A rectangle has perimeter 56 cm and its length is 4 cm more than its width. Find its dimensions.', r'Hình chữ nhật có chu vi 56 cm, chiều dài hơn chiều rộng 4 cm. Tính các kích thước.'),
  (r'Let the width be \(x\).', r'Gọi chiều rộng là \(x\).'),
  [T(r'Width \(x\) cm (\(x>0\)), length \(x+4\) cm: \(2(x+x+4)=56\).', r'Chiều rộng \(x\) cm (\(x>0\)), chiều dài \(x+4\) cm: \(2(x+x+4)=56\).'),
   T(r'\(4x+8=56\Leftrightarrow x=12\) (satisfies \(x>0\)).', r'\(4x+8=56\Leftrightarrow x=12\) (thỏa mãn).')],
  T(r'Width 12 cm, length 16 cm.', r'Chiều rộng 12 cm, chiều dài 16 cm.'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Motion', 'Chuyển động'),
  T(r'A truck leaves A at 40 km/h. One hour later a coach leaves A on the same road at 60 km/h. After how long does the coach catch up?', r'Một xe tải đi từ A với vận tốc 40 km/h. Sau 1 giờ, một xe khách đi từ A cùng đường với vận tốc 60 km/h. Sau bao lâu xe khách đuổi kịp xe tải?'),
  (r'Same distance when they meet.', r'Khi gặp nhau, hai xe đi cùng quãng đường.'),
  [TAB, T(r'Let \(x\) (h) be the coach\'s time, \(x>0\): \(60x=40(x+1)\Leftrightarrow 20x=40\Leftrightarrow x=2\).'.replace("\\'", "’"), r'Gọi thời gian xe khách đi là \(x\) giờ (\(x>0\)): \(60x=40(x+1)\Leftrightarrow 20x=40\Leftrightarrow x=2\).')],
  T(r'2 hours after the coach leaves.', r'Sau 2 giờ kể từ lúc xe khách xuất phát.'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Productivity', 'Năng suất'),
  T(r'A sewing team planned to make 30 shirts a day. It actually made 40 a day, finished 1 day early and made 20 more shirts than planned. How many shirts did it plan to make?', r'Một tổ may dự định mỗi ngày may 30 áo. Thực tế mỗi ngày may 40 áo nên hoàn thành sớm 1 ngày và may thêm được 20 áo. Theo kế hoạch tổ phải may bao nhiêu áo?'),
  (r'Planned time − actual time = 1.', r'Thời gian dự định − thời gian thực tế = 1.'),
  [T(r'Let \(x\) be the planned number (\(x\in\mathbb{N}^*\)): \(\dfrac{x}{30}-\dfrac{x+20}{40}=1\).', r'Gọi số áo dự định là \(x\) (\(x\in\mathbb{N}^*\)): \(\dfrac{x}{30}-\dfrac{x+20}{40}=1\).'),
   T(r'\(4x-3(x+20)=120\Leftrightarrow x=180\).', r'\(4x-3(x+20)=120\Leftrightarrow x=180\).')],
  T(r'180 shirts.', r'180 áo.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Mixing solutions', 'Pha dung dịch'),
  T(r'How many grams of a 60% salt solution and a 30% salt solution must be mixed to get 300 g of a 50% solution?', r'Cần trộn bao nhiêu gam dung dịch muối 60% với dung dịch muối 30% để được 300 g dung dịch muối 50%?'),
  (r'Salt before = salt after.', r'Lượng muối trước = lượng muối sau.'),
  [T(r'Let \(x\) g be the 60% solution (\(0<x<300\)): \(0.6x+0.3(300-x)=0.5\cdot 300\).', r'Gọi khối lượng dung dịch 60% là \(x\) gam (\(0<x<300\)): \(0{,}6x+0{,}3(300-x)=0{,}5\cdot 300\).'),
   T(r'\(0.3x+90=150\Leftrightarrow x=200\).', r'\(0{,}3x+90=150\Leftrightarrow x=200\).')],
  T(r'200 g of the 60% solution and 100 g of the 30% solution.', r'200 g dung dịch 60% và 100 g dung dịch 30%.'))

_SETS = sp_g8f.BANK(sp_g8f.L26_GROUPS, start=1, seeds=(8261, 8262, 8263))
practice = LEVEL_PRACTICE(sp_g8f.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>No condition for the unknown.</b> A number of people must be a natural number; a length must be positive.', r'<b>Không đặt điều kiện cho ẩn.</b> Số người phải là số tự nhiên; độ dài phải dương.'),
 (r'<b>Mixing units</b> (minutes and hours, grams and kilograms).', r'<b>Không thống nhất đơn vị</b> (phút và giờ, gam và kilôgam).'),
 (r'<b>Wrong relation in motion problems.</b> Use a table: speed, time, distance.', r'<b>Sai quan hệ trong bài chuyển động.</b> Lập bảng: vận tốc, thời gian, quãng đường.'),
 (r'<b>Not answering the question.</b> If \(x\) is the width, the length still has to be found.', r'<b>Không trả lời đúng câu hỏi.</b> Nếu \(x\) là chiều rộng thì vẫn phải tính chiều dài.')]
summary = [
 (r'Step 1: unknown + condition, represent, equation. Step 2: solve. Step 3: check and answer.', r'Bước 1: chọn ẩn, đặt điều kiện, biểu diễn, lập phương trình. Bước 2: giải. Bước 3: kiểm tra, trả lời.'),
 (r'distance = speed × time; work = productivity × time.', r'quãng đường = vận tốc · thời gian; công việc = năng suất · thời gian.'),
 (r'Mixtures: the amount of the substance is unchanged.', r'Pha trộn: lượng chất tan không đổi.'),
 (r'Key English: unknown, condition, represent, set up an equation, check the answer.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[ẩn|ẩn (số)]], [[điều kiện của ẩn]], [[biểu diễn|biểu diễn (theo ẩn)]], [[lập phương trình]], [[kiểm tra|kiểm tra (đối chiếu) nghiệm]].')]
checks = [
 (r'I know the three steps.', r'Em nắm được ba bước giải.'),
 (r'I can represent quantities in terms of the unknown.', r'Em biểu diễn được các đại lượng theo ẩn.'),
 (r'I can solve number, geometry, motion, productivity and mixture problems.', r'Em giải được bài toán về số, hình học, chuyển động, năng suất, pha trộn.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Solving Word Problems Using Equations', title_vi='Giải bài toán bằng cách lập phương trình', topic=TOPIC,
       folder='linear-equations', file='word-problems', catalog_title_vi='Giải bài toán bằng cách lập phương trình',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Setting up and solving equations for word problems.', level='Intermediate', minutes=45,
       description_vi='Bài 26 – Các bước giải bài toán bằng cách lập phương trình; bài toán số, hình học, chuyển động, năng suất, pha trộn.',
       tags_vi=['lập phương trình', 'bài toán thực tế'],
       prerequisites=['g8-lineq-01'], tags=['word problems', 'set up an equation'], order=260)
