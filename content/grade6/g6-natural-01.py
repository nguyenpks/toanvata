# -*- coding: utf-8 -*-
"""Nội dung bài g6-natural-01 = Toán 6 KNTT, Bài 1: Tập hợp – CHỈ NỘI DUNG.
Tiếng Anh: TLTA Toán 6 (2026), Chapter 1 – Lesson 1 (Part I và giáo án Part II)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
from mb_pgf import texsvg, img
import sp_g6

LID = 'g6-natural-01'
CH = 'Tập hợp các số tự nhiên'
TOPIC = ('Set of Natural Numbers', CH)
ensure_vocab([
 ('g6-belong', 'belong to (∈)', 'thuộc', CH, '3 ∈ A: 3 belongs to A.', '∈'),
 ('g6-not-belong', 'not belong to (∉)', 'không thuộc', CH, '7 ∉ A: 7 does not belong to A.', '∉'),
 ('g6-venn', 'Venn diagram', 'sơ đồ Ven', CH, 'A set can be shown by a Venn diagram.', ''),
])
load_vocab()

def venn(name, elems):
    xs = [(-0.9, 0.35), (0.0, 0.55), (0.9, 0.3), (-0.5, -0.4), (0.45, -0.45), (1.3, -0.15)]
    o = ['\\begin{tikzpicture}[x=1cm,y=1cm]', '\\draw[ink, line width=0.9pt] (0.1,0) ellipse (2.1cm and 1.15cm);', '\\node[text=ink] at (-2.35,0.95) {$%s$};' % name]
    for (x, y), e in zip(xs, elems):
        o.append('\\fill[ink] (%s,%s) circle (1.5pt); \\node[right=1pt, text=ink] at (%s,%s) {$%s$};' % (x, y, x, y, e))
    o.append('\\fill[ink] (2.7,0.1) circle (1.5pt); \\node[right=1pt, text=ink] at (2.7,0.1) {$7$};')
    o.append('\\end{tikzpicture}')
    return img(texsvg('\n'.join(o)), 'Venn diagram', 300, TI('Venn diagram of the set A = {0; 1; 2; 3; 4}; 7 is outside A.', 'Sơ đồ Ven của tập hợp A = {0; 1; 2; 3; 4}; số 7 nằm ngoài A.'))
F_VENN = venn('A', ['0', '1', '2', '3', '4'])

meta = dict(level=('Basic', 'Cơ bản'), time=('about 45 minutes', '45 phút'), before=('Natural numbers from primary school', 'Số tự nhiên ở Tiểu học'))
goals = [
 (r'use the symbols \(\in\) and \(\notin\) to show whether an object is an element of a set;', r'sử dụng kí hiệu \(\in\), \(\notin\) để chỉ một đối tượng [[thuộc]] hay [[không thuộc]] một [[tập hợp]];'),
 (r'describe a set by listing its elements or by stating a characteristic property;', r'mô tả tập hợp bằng cách [[liệt kê]] các phần tử hoặc [[nêu tính chất đặc trưng]];'),
 (r'count the elements of a set.', r'đếm [[số phần tử]] của một tập hợp.')]
vocab = [
 (r'<b>set</b>, <b>element</b> – \(A=\{0; 1; 2; 3; 4\}\): 0, 1, 2, 3, 4 are the elements of \(A\).', r'[[Tập hợp]], [[phần tử]] – \(A=\{0; 1; 2; 3; 4\}\): 0; 1; 2; 3; 4 là các phần tử của \(A\).'),
 (r'<b>belong to</b> \(\in\), <b>not belong to</b> \(\notin\): \(3\in A\), \(7\notin A\).', r'[[thuộc]] \(\in\), [[không thuộc]] \(\notin\): \(3\in A\), \(7\notin A\).'),
 (r'<b>listing method</b>, <b>set-builder notation</b> (characteristic property), <b>Venn diagram</b>.', r'[[Liệt kê]] các phần tử, [[nêu tính chất đặc trưng]], [[sơ đồ Ven]].')]
phrases = [
 (r'<b>“\(3\in A\)” is read “3 belongs to \(A\)” or “3 is an element of \(A\)”.</b>', r'“\(3\in A\)” đọc là “3 thuộc \(A\)” hoặc “3 là phần tử của \(A\)”.'),
 (r'<b>\(A=\{x\in\mathbb{N}\mid x\lt 5\}\) is read “\(A\) is the set of natural numbers \(x\) such that \(x\) is less than 5”.</b>', r'\(A=\{x\in\mathbb{N}\mid x\lt 5\}\) đọc là “\(A\) là tập hợp các số tự nhiên \(x\) sao cho \(x\) nhỏ hơn 5”.'),
 (r'<b>The set \(A\) has 5 elements.</b>', r'Tập hợp \(A\) có 5 phần tử.')]
review = T(r'<b>Primary school.</b> Natural numbers \(0, 1, 2, 3, \ldots\); comparing two natural numbers.', r'<b>Tiểu học.</b> Các số tự nhiên \(0, 1, 2, 3, \ldots\); so sánh hai số tự nhiên.')

theory = '<h3>1.1 %s</h3>' % TI('Sets and elements', 'Tập hợp và phần tử')
theory += BOX('blue', ('Sets', 'Tập hợp'),
  T(r'A <b>set</b> is a collection of objects; each object is an <b>element</b> of the set. We name sets with capital letters \(A, B, C, \ldots\)', r'Một nhóm đối tượng xác định gọi là một <b>tập hợp</b>; mỗi đối tượng là một <b>phần tử</b> của tập hợp. Tên tập hợp thường kí hiệu bằng chữ cái in hoa \(A, B, C, \ldots\)'),
  T(r'\(a\in A\): \(a\) <b>belongs to</b> \(A\); \(b\notin A\): \(b\) <b>does not belong to</b> \(A\).', r'\(a\in A\): \(a\) <b>thuộc</b> \(A\); \(b\notin A\): \(b\) <b>không thuộc</b> \(A\).'),
  T(r'A set can be shown by a closed curve (a <b>Venn diagram</b>): elements inside, other objects outside.', r'Có thể minh họa tập hợp bằng một vòng kín (<b>sơ đồ Ven</b>): phần tử ở trong, đối tượng khác ở ngoài.'), F_VENN)
theory += '<h3>1.2 %s</h3>' % TI('Describing a set', 'Cách mô tả một tập hợp')
theory += BOX('mint', ('Two ways', 'Hai cách'),
  T(r'<b>Listing the elements</b> between braces \(\{\ \}\), separated by semicolons; each element is written once, in any order: \(A=\{0; 1; 2; 3; 4\}\).', r'<b>Liệt kê các phần tử</b> trong dấu ngoặc nhọn \(\{\ \}\), cách nhau bởi dấu chấm phẩy; mỗi phần tử viết một lần, theo thứ tự tùy ý: \(A=\{0; 1; 2; 3; 4\}\).'),
  T(r'<b>Stating a characteristic property</b> of the elements: \(A=\{x\in\mathbb{N}\mid x\lt 5\}\).', r'<b>Chỉ ra tính chất đặc trưng</b> cho các phần tử: \(A=\{x\in\mathbb{N}\mid x\lt 5\}\).'),
  T(r'\(\mathbb{N}=\{0; 1; 2; 3; \ldots\}\) is the set of natural numbers; \(\mathbb{N}^*=\{1; 2; 3; \ldots\}\) is the set of non-zero natural numbers.', r'\(\mathbb{N}=\{0; 1; 2; 3; \ldots\}\) là tập hợp các số tự nhiên; \(\mathbb{N}^*=\{1; 2; 3; \ldots\}\) là tập hợp các số tự nhiên khác 0.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('∈ or ∉?', 'Thuộc hay không thuộc?'),
  T(r'Let \(P=\{0; 1; 2; 3; 4; 5\}\). Fill in \(\in\) or \(\notin\): a) \(3\ \square\ P\); b) \(7\ \square\ P\); c) \(0\ \square\ P\).', r'Cho \(P=\{0; 1; 2; 3; 4; 5\}\). Điền kí hiệu \(\in\) hoặc \(\notin\): a) \(3\ \square\ P\); b) \(7\ \square\ P\); c) \(0\ \square\ P\).'),
  ('Look for the number inside the braces.', 'Tìm xem số đó có trong dấu ngoặc nhọn không.'),
  [T(r'3 and 0 are listed in \(P\); 7 is not.', r'3 và 0 có trong \(P\); 7 thì không.')],
  T(r'a) \(3\in P\); b) \(7\notin P\); c) \(0\in P\).', r'a) \(3\in P\); b) \(7\notin P\); c) \(0\in P\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('From a property to a list', 'Từ tính chất đến liệt kê'),
  T(r'Write by listing the elements: a) \(A=\{x\in\mathbb{N}\mid x\lt 5\}\); b) \(B=\{x\in\mathbb{N}^*\mid x\le 4\}\); c) \(C=\{x\in\mathbb{N}\mid 10\lt x\lt 15\}\).', r'Viết các tập hợp sau bằng cách liệt kê các phần tử: a) \(A=\{x\in\mathbb{N}\mid x\lt 5\}\); b) \(B=\{x\in\mathbb{N}^*\mid x\le 4\}\); c) \(C=\{x\in\mathbb{N}\mid 10\lt x\lt 15\}\).'),
  ('\\(\\mathbb{N}\\) contains 0, \\(\\mathbb{N}^*\\) does not.', '\\(\\mathbb{N}\\) có số 0, \\(\\mathbb{N}^*\\) không có số 0.'),
  [T(r'a) \(A=\{0; 1; 2; 3; 4\}\); b) \(B=\{1; 2; 3; 4\}\);', r'a) \(A=\{0; 1; 2; 3; 4\}\); b) \(B=\{1; 2; 3; 4\}\);'),
   T(r'c) \(C=\{11; 12; 13; 14\}\) (10 and 15 are not included).', r'c) \(C=\{11; 12; 13; 14\}\) (không lấy 10 và 15).')],
  T(r'\(\{0; 1; 2; 3; 4\}\); \(\{1; 2; 3; 4\}\); \(\{11; 12; 13; 14\}\).', r'\(\{0; 1; 2; 3; 4\}\); \(\{1; 2; 3; 4\}\); \(\{11; 12; 13; 14\}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('From a list to a property', 'Từ liệt kê đến tính chất'),
  T(r'Describe each set by a characteristic property: a) \(D=\{0; 2; 4; 6; 8\}\); b) \(E=\{1; 3; 5; 7; 9; 11\}\).', r'Viết các tập hợp sau bằng cách chỉ ra tính chất đặc trưng: a) \(D=\{0; 2; 4; 6; 8\}\); b) \(E=\{1; 3; 5; 7; 9; 11\}\).'),
  ('Even numbers? Odd numbers? Up to which number?', 'Số chẵn hay số lẻ? Đến số nào?'),
  [T(r'a) the even natural numbers less than 10: \(D=\{x\in\mathbb{N}\mid x \text{ is even}, x\lt 10\}\).', r'a) các số tự nhiên chẵn nhỏ hơn 10: \(D=\{x\in\mathbb{N}\mid x \text{ chẵn}, x\lt 10\}\).'),
   T(r'b) the odd natural numbers less than 12: \(E=\{x\in\mathbb{N}\mid x \text{ is odd}, x\lt 12\}\).', r'b) các số tự nhiên lẻ nhỏ hơn 12: \(E=\{x\in\mathbb{N}\mid x \text{ lẻ}, x\lt 12\}\).')],
  T(r'There can be several correct ways, e.g. \(x\lt 10\) or \(x\le 8\) in a).', r'Có thể có nhiều cách viết đúng, chẳng hạn \(x\lt 10\) hoặc \(x\le 8\) ở câu a).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Counting elements', 'Đếm số phần tử'),
  T(r'a) Let \(M\) be the set of the letters in the word “NHA TRANG”. List \(M\) and count its elements. b) How many elements does \(K=\{x\in\mathbb{N}\mid 12\le x\le 40\}\) have?', r'a) Gọi \(M\) là tập hợp các chữ cái trong từ “NHA TRANG”. Liệt kê \(M\) và cho biết \(M\) có bao nhiêu phần tử. b) Tập hợp \(K=\{x\in\mathbb{N}\mid 12\le x\le 40\}\) có bao nhiêu phần tử?'),
  ('Each letter is written only once. From \\(a\\) to \\(b\\) there are \\(b-a+1\\) numbers.', 'Mỗi chữ cái chỉ viết một lần. Từ \\(a\\) đến \\(b\\) có \\(b-a+1\\) số.'),
  [T(r'a) \(M=\{N; H; A; T; R; G\}\): 6 elements (N and A are repeated in the word).', r'a) \(M=\{N; H; A; T; R; G\}\): 6 phần tử (chữ N, A lặp lại trong từ).'),
   T(r'b) \(K=\{12; 13; \ldots; 40\}\) has \(40-12+1=29\) elements.', r'b) \(K=\{12; 13; \ldots; 40\}\) có \(40-12+1=29\) phần tử.')],
  T(r'6 elements; 29 elements.', r'6 phần tử; 29 phần tử.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Sets around us', 'Tập hợp quanh ta'),
  T(r'In class 6A, students with birthdays in August are An, Binh, Chi and Dung; students wearing glasses are Binh, Dung and Hoa. Let \(T\) be the set of students born in August and \(K\) the set of students wearing glasses. a) List \(T\) and \(K\). b) Who belongs to both sets? c) Fill in: \(\text{Hoa}\ \square\ T\), \(\text{Hoa}\ \square\ K\).', r'Ở lớp 6A, các bạn sinh tháng Tám là An, Bình, Chi, Dũng; các bạn đeo kính là Bình, Dũng, Hoa. Gọi \(T\) là tập hợp các bạn sinh tháng Tám, \(K\) là tập hợp các bạn đeo kính. a) Liệt kê \(T\) và \(K\). b) Những bạn nào thuộc cả hai tập hợp? c) Điền kí hiệu: \(\text{Hoa}\ \square\ T\), \(\text{Hoa}\ \square\ K\).'),
  ('Compare the two lists.', 'So sánh hai danh sách.'),
  [T(r'a) \(T=\{\text{An}; \text{Binh}; \text{Chi}; \text{Dung}\}\), \(K=\{\text{Binh}; \text{Dung}; \text{Hoa}\}\).', r'a) \(T=\{\text{An}; \text{Bình}; \text{Chi}; \text{Dũng}\}\), \(K=\{\text{Bình}; \text{Dũng}; \text{Hoa}\}\).'),
   T(r'b) Binh and Dung. c) \(\text{Hoa}\notin T\), \(\text{Hoa}\in K\).', r'b) Bình và Dũng. c) \(\text{Hoa}\notin T\), \(\text{Hoa}\in K\).')],
  T(r'Binh and Dung belong to both sets.', r'Bình và Dũng thuộc cả hai tập hợp.'))

_SETS = sp_g6.BANK(sp_g6.L1_GROUPS, start=1, seeds=(6011, 6012, 6013))
practice = LEVEL_PRACTICE(sp_g6.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Writing an element twice:</b> the letters of “BANANA” form \(\{B; A; N\}\), not \(\{B; A; N; A; N; A\}\).', r'<b>Viết một phần tử hai lần:</b> các chữ cái của “BANANA” là \(\{B; A; N\}\), không phải \(\{B; A; N; A; N; A\}\).'),
 (r'<b>Forgetting 0:</b> \(\{x\in\mathbb{N}\mid x\lt 3\}=\{0; 1; 2\}\); but \(0\notin\mathbb{N}^*\).', r'<b>Quên số 0:</b> \(\{x\in\mathbb{N}\mid x\lt 3\}=\{0; 1; 2\}\); nhưng \(0\notin\mathbb{N}^*\).'),
 (r'<b>Mixing up \(\lt\) and \(\le\):</b> \(x\lt 5\) excludes 5, \(x\le 5\) includes 5.', r'<b>Nhầm \(\lt\) và \(\le\):</b> \(x\lt 5\) không lấy số 5, \(x\le 5\) có lấy số 5.')]
summary = [
 (r'\(a\in A\): \(a\) is an element of \(A\); \(a\notin A\): \(a\) is not.', r'\(a\in A\): \(a\) là phần tử của \(A\); \(a\notin A\): \(a\) không là phần tử của \(A\).'),
 (r'Two ways to describe a set: listing the elements, or stating a characteristic property.', r'Hai cách mô tả tập hợp: liệt kê các phần tử hoặc chỉ ra tính chất đặc trưng.'),
 (r'\(\mathbb{N}=\{0; 1; 2; \ldots\}\), \(\mathbb{N}^*=\{1; 2; 3; \ldots\}\).', r'\(\mathbb{N}=\{0; 1; 2; \ldots\}\), \(\mathbb{N}^*=\{1; 2; 3; \ldots\}\).'),
 (r'Key English: set, element, belong to, listing, characteristic property, number of elements.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tập hợp]], [[phần tử]], [[thuộc]], [[liệt kê]], [[nêu tính chất đặc trưng]], [[số phần tử]].')]
checks = [
 (r'I can use \(\in\) and \(\notin\) correctly.', r'Em sử dụng đúng kí hiệu \(\in\), \(\notin\).'),
 (r'I can describe a set in two ways.', r'Em mô tả được một tập hợp theo hai cách.'),
 (r'I can count the elements of a set.', r'Em đếm được số phần tử của một tập hợp.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='Sets', title_vi='Tập hợp', topic=TOPIC,
       folder='natural-numbers', file='sets', catalog_title_vi='Tập hợp',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Sets and elements; the symbols ∈ and ∉; listing the elements and stating a characteristic property; counting elements.', level='Basic', minutes=45,
       description_vi='Bài 1 – Tập hợp, phần tử, kí hiệu ∈, ∉; liệt kê phần tử, chỉ ra tính chất đặc trưng; số phần tử.',
       tags_vi=['tập hợp', 'phần tử'], prerequisites=[], tags=['set', 'element'], order=10)
