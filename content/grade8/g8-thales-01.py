# -*- coding: utf-8 -*-
"""Nội dung bài g8-thales-01 = Toán 8 KNTT, Bài 15: Định lí Thalès trong tam giác – CHỈ NỘI DUNG.
Tiếng Anh chuyên ngành: TLTA Toán 8 (2026), Chapter 4 – Lesson 15, tr. 57–61 (ratio, proportion, proportional segments,
Triangle Proportionality Theorem, converse, cross products). Tên định lí: "Thales' theorem (Triangle Proportionality Theorem)" ở lần đầu (Q2)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from mb_std import *
import sp_g8c
from sp_g8b import FIGT

LID = 'g8-thales-01'
CH = 'Định lí Thalès'
TOPIC = ("Thales' Theorem", CH)
ensure_vocab([
 ('g8-seg-ratio', 'ratio of two segments', 'tỉ số của hai đoạn thẳng', CH, 'The ratio of AB to CD is AB/CD (same unit).', '\\(\\dfrac{AB}{CD}\\)'),
 ('g8-prop-segs', 'proportional segments', 'đoạn thẳng tỉ lệ', CH, 'AB and CD are proportional to EF and GH if AB/CD = EF/GH.', ''),
 ('g8-proportion', 'proportion', 'tỉ lệ thức (lớp 8)', CH, 'AD/DB = AE/EC is a proportion.', ''),
 ('g8-corr-segs', 'corresponding segments', 'đoạn thẳng tương ứng', CH, 'Line DE separates AB and AC into corresponding segments.', ''),
 ('g8-thales', "Thales' theorem (Triangle Proportionality Theorem)", 'định lí Thalès (lớp 8)', CH, 'If DE is parallel to BC, then AD/DB = AE/EC.', ''),
 ('g8-thales-conv', "converse of Thales' theorem", 'định lí Thalès đảo', CH, 'If AD/DB = AE/EC, then DE is parallel to BC.', ''),
 ('g8-cross-prod', 'cross products', 'tích chéo (tỉ lệ thức)', CH, 'In a/b = c/d the cross products are equal: ad = bc.', '\\(ad=bc\\)'),
])
load_vocab()

_A, _B, _C = (1.6, 3.0), (0.0, 0.0), (5.0, 0.0)
T1 = FIGT({'A': _A, 'B': _B, 'C': _C, 'D': (0.96, 1.8), 'E': (2.96, 1.8)}, segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('D', 'E')],
          cap=('Triangle \\(ABC\\) with \\(DE\\parallel BC\\), \\(D\\in AB\\), \\(E\\in AC\\).', 'Tam giác \\(ABC\\) có \\(DE\\parallel BC\\), \\(D\\in AB\\), \\(E\\in AC\\).'))
T2 = FIGT({'O': (0, 0), 'D': (1.6, 1.2), 'B': (4.0, 3.0), 'E': (1.9, 0), 'C': (4.75, 0)}, segs=[('O', 'B'), ('O', 'C'), ('D', 'E'), ('B', 'C')],
          cap=('Measuring the width \\(DB\\) of a river: \\(DE\\parallel BC\\).', 'Đo bề rộng \\(DB\\) của con sông: \\(DE\\parallel BC\\).'))

# ---------- kiểm tra số liệu ----------
from fractions import Fraction as F
assert F(45, 120) == F(3, 8)                                       # Ví dụ 1
assert F(3, 6) == F(4, 8) == F(1, 2)                               # Ví dụ 3
assert F(4 * 15, 2 * 6) == 5 and F(15, 2) + 5 == F(25, 2)          # Ví dụ 4: EC = DB·AE/AD = 4·7,5/6 = 5; AC = 12,5
assert F(20 * 24, 16) == 30                                        # Ví dụ 5

meta = dict(level=('Intermediate', 'Trung bình'), time=('about 45 minutes', '45 phút'),
            before=('proportions (grade 7); isosceles trapezoids (Lesson 11)', 'tỉ lệ thức (lớp 7); hình thang cân (Bài 11)'))
goals = [
 (r'find the ratio of two segments and recognize proportional segments;', r'tính được [[tỉ số của hai đoạn thẳng]], nhận biết [[đoạn thẳng tỉ lệ]];'),
 (r'state Thales’ theorem and its converse, and write proportions from a figure;', r'phát biểu được [[định lí Thalès|định lí Thalès (lớp 8)]] và [[định lí Thalès đảo]]; viết được [[tỉ lệ thức|tỉ lệ thức (lớp 8)]] từ hình vẽ;'),
 (r'use Thales’ theorem to find lengths and to prove that two lines are parallel; solve practical problems (distances that cannot be measured directly).', r'dùng định lí Thalès để tính độ dài, chứng minh hai đường thẳng song song; giải bài toán thực tế (đo khoảng cách không đến được).')]
vocab = [
 (r'<b>ratio of two segments</b> – the ratio of their lengths in the same unit: \(\dfrac{AB}{CD}\).', r'[[Tỉ số của hai đoạn thẳng]] – tỉ số độ dài của chúng (cùng đơn vị đo): \(\dfrac{AB}{CD}\).'),
 (r'<b>proportional segments</b> – \(AB, CD\) are proportional to \(A^{\prime}B^{\prime}, C^{\prime}D^{\prime}\) if \(\dfrac{AB}{CD}=\dfrac{A^{\prime}B^{\prime}}{C^{\prime}D^{\prime}}\).', r'[[Đoạn thẳng tỉ lệ]] – \(AB, CD\) tỉ lệ với \(A^{\prime}B^{\prime}, C^{\prime}D^{\prime}\) nếu \(\dfrac{AB}{CD}=\dfrac{A^{\prime}B^{\prime}}{C^{\prime}D^{\prime}}\).'),
 (r'<b>proportion</b> – an equality of two ratios.', r'[[Tỉ lệ thức|tỉ lệ thức (lớp 8)]] – đẳng thức của hai tỉ số.'),
 (r'<b>corresponding segments</b> – segments on two sides taken in the same order from the vertex.', r'[[Đoạn thẳng tương ứng]] – các đoạn trên hai cạnh lấy theo cùng thứ tự tính từ đỉnh.'),
 (r'<b>Thales’ theorem (Triangle Proportionality Theorem)</b> – a line parallel to one side divides the other two sides proportionally.', r'[[Định lí Thalès|định lí Thalès (lớp 8)]] – đường thẳng song song với một cạnh chia hai cạnh kia thành các đoạn tương ứng tỉ lệ.'),
 (r'<b>converse</b> – the theorem read backward: proportional segments give parallel lines.', r'[[Định lí Thalès đảo]] – các đoạn tương ứng tỉ lệ thì đường thẳng song song.'),
 (r'<b>cross products</b> – in \(\dfrac{a}{b}=\dfrac{c}{d}\): \(ad=bc\).', r'[[Tích chéo|tích chéo (tỉ lệ thức)]] – trong \(\dfrac{a}{b}=\dfrac{c}{d}\) có \(ad=bc\).')]
phrases = [
 (r'<b>Write the ratio of \(AB\) to \(CD\) in simplest form.</b>', r'Viết tỉ số của \(AB\) và \(CD\) dưới dạng tối giản.'),
 (r'<b>Use the diagram to write a proportion involving \(AD\), \(DB\), \(AE\) and \(EC\).</b>', r'Dựa vào hình, viết một tỉ lệ thức gồm \(AD\), \(DB\), \(AE\), \(EC\).'),
 (r'<b>Since \(DE\parallel BC\), Thales’ theorem applies.</b>', r'Vì \(DE\parallel BC\) nên áp dụng được định lí Thalès.'),
 (r'<b>The cross products give \(6\cdot EC=4\cdot 7.5\).</b>', r'Nhân chéo được \(6\cdot EC=4\cdot 7{,}5\).'),
 (r'<b>By the converse of Thales’ theorem, \(DE\parallel BC\).</b>', r'Theo định lí Thalès đảo, \(DE\parallel BC\).'),
 (r'<b>\(\dfrac{AD}{DB}\)</b> is read "the ratio of \(AD\) to \(DB\)" or "\(AD\) over \(DB\)".', r'Cách đọc: \(\dfrac{AD}{DB}\) – tỉ số của \(AD\) và \(DB\).')]
review = (T(r'<b>Proportions (grade 7).</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) means \(ad=bc\); for example \(\dfrac{x}{4}=\dfrac{6}{8}\Rightarrow x=3\).', r'<b>Tỉ lệ thức (lớp 7).</b> \(\dfrac{a}{b}=\dfrac{c}{d}\) thì \(ad=bc\); ví dụ \(\dfrac{x}{4}=\dfrac{6}{8}\Rightarrow x=3\).'))

theory = '<h3>15.1 %s</h3>' % TI('Proportional segments', 'Đoạn thẳng tỉ lệ')
theory += BOX('blue', ('Definitions', 'Định nghĩa'),
  T(r'The <b>ratio of two segments</b> is the ratio of their lengths measured in the same unit. The ratio of \(AB\) to \(CD\) is \(\dfrac{AB}{CD}\).', r'[[Tỉ số của hai đoạn thẳng]] là tỉ số độ dài của chúng theo cùng một đơn vị đo. Tỉ số của \(AB\) và \(CD\) kí hiệu là \(\dfrac{AB}{CD}\).'),
  T(r'Segments \(AB\) and \(CD\) are <b>proportional</b> to segments \(A^{\prime}B^{\prime}\) and \(C^{\prime}D^{\prime}\) if \(\dfrac{AB}{CD}=\dfrac{A^{\prime}B^{\prime}}{C^{\prime}D^{\prime}}\).', r'Hai đoạn thẳng \(AB\) và \(CD\) gọi là [[tỉ lệ|đoạn thẳng tỉ lệ]] với hai đoạn thẳng \(A^{\prime}B^{\prime}\) và \(C^{\prime}D^{\prime}\) nếu \(\dfrac{AB}{CD}=\dfrac{A^{\prime}B^{\prime}}{C^{\prime}D^{\prime}}\).'))
theory += '<h3>15.2 %s</h3>' % TI('Thales’ theorem in a triangle', 'Định lí Thalès trong tam giác')
theory += BOX('mint', ('Thales’ theorem (Triangle Proportionality Theorem)', 'Định lí Thalès'),
  T(r'If a line is parallel to one side of a triangle and intersects the other two sides, then it divides those sides into proportional segments.', r'Nếu một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại thì nó định ra trên hai cạnh đó những đoạn thẳng tương ứng tỉ lệ.'),
  T(r'In triangle \(ABC\), \(DE\parallel BC\) (\(D\in AB\), \(E\in AC\)) \(\Rightarrow \dfrac{AD}{AB}=\dfrac{AE}{AC};\ \dfrac{AD}{DB}=\dfrac{AE}{EC};\ \dfrac{DB}{AB}=\dfrac{EC}{AC}\).', r'Tam giác \(ABC\), \(DE\parallel BC\) (\(D\in AB\), \(E\in AC\)) \(\Rightarrow \dfrac{AD}{AB}=\dfrac{AE}{AC};\ \dfrac{AD}{DB}=\dfrac{AE}{EC};\ \dfrac{DB}{AB}=\dfrac{EC}{AC}\).'),
  T1)
theory += BOX('blue', ('Converse of Thales’ theorem', 'Định lí Thalès đảo'),
  T(r'If a line intersects two sides of a triangle and divides them into proportional segments, then it is parallel to the third side: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow DE\parallel BC\).', r'Nếu một đường thẳng cắt hai cạnh của một tam giác và định ra trên hai cạnh này những đoạn thẳng tương ứng tỉ lệ thì đường thẳng đó song song với cạnh còn lại: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow DE\parallel BC\).'))
theory += BOX('yellow', ('Watch out!', 'Lưu ý'),
  T(r'Take the segments in the same order on both sides: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\) (vertex part over the other part), never \(\dfrac{AD}{DB}=\dfrac{EC}{AE}\). Write all lengths in the same unit.', r'Lấy các đoạn theo cùng thứ tự trên hai cạnh: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\) (đoạn chứa đỉnh trên đoạn còn lại), không viết \(\dfrac{AD}{DB}=\dfrac{EC}{AE}\). Các độ dài phải cùng đơn vị đo.'))

examples = EXAMPLE(1, ('Remembering', 'Nhận biết'), ('Ratio of two segments', 'Tỉ số của hai đoạn thẳng'),
  T(r'Write the ratio of \(AB=45\) cm to \(CD=1.2\) m in simplest form.', r'Viết tỉ số của hai đoạn thẳng \(AB=45\) cm và \(CD=1{,}2\) m dưới dạng tối giản.'),
  ('Change to the same unit first.', 'Đổi về cùng đơn vị đo trước.'),
  [T(r'\(CD=1.2\) m \(=120\) cm.', r'\(CD=1{,}2\) m \(=120\) cm.'),
   T(r'\(\dfrac{AB}{CD}=\dfrac{45}{120}=\dfrac{3}{8}\).', r'\(\dfrac{AB}{CD}=\dfrac{45}{120}=\dfrac{3}{8}\).')],
  T(r'\(\dfrac{AB}{CD}=\dfrac{3}{8}\).', r'\(\dfrac{AB}{CD}=\dfrac{3}{8}\).'))
examples += EXAMPLE(2, ('Understanding', 'Thông hiểu'), ('Writing proportions', 'Viết tỉ lệ thức'),
  T(r'In triangle \(ABC\), \(M\in AB\), \(N\in AC\) and \(MN\parallel BC\). Write three proportions.', r'Tam giác \(ABC\) có \(M\in AB\), \(N\in AC\) và \(MN\parallel BC\). Viết ba tỉ lệ thức.'),
  (r'Same order from the vertex \(A\).', r'Cùng thứ tự tính từ đỉnh \(A\).'),
  [T(r'Since \(MN\parallel BC\), Thales’ theorem applies:', r'Vì \(MN\parallel BC\) nên theo định lí Thalès:'),
   T(r'\(\dfrac{AM}{AB}=\dfrac{AN}{AC};\ \dfrac{AM}{MB}=\dfrac{AN}{NC};\ \dfrac{MB}{AB}=\dfrac{NC}{AC}\).', r'\(\dfrac{AM}{AB}=\dfrac{AN}{AC};\ \dfrac{AM}{MB}=\dfrac{AN}{NC};\ \dfrac{MB}{AB}=\dfrac{NC}{AC}\).')],
  T(r'\(\dfrac{AM}{AB}=\dfrac{AN}{AC}\), \(\dfrac{AM}{MB}=\dfrac{AN}{NC}\), \(\dfrac{MB}{AB}=\dfrac{NC}{AC}\).', r'\(\dfrac{AM}{AB}=\dfrac{AN}{AC}\), \(\dfrac{AM}{MB}=\dfrac{AN}{NC}\), \(\dfrac{MB}{AB}=\dfrac{NC}{AC}\).'))
examples += EXAMPLE(3, ('Understanding', 'Thông hiểu'), ('Using the converse', 'Dùng định lí đảo'),
  T(r'Triangle \(ABC\) has \(D\in AB\), \(E\in AC\) with \(AD=3\) cm, \(DB=6\) cm, \(AE=4\) cm, \(EC=8\) cm. Is \(DE\) parallel to \(BC\)?', r'Tam giác \(ABC\) có \(D\in AB\), \(E\in AC\), \(AD=3\) cm, \(DB=6\) cm, \(AE=4\) cm, \(EC=8\) cm. \(DE\) có song song với \(BC\) không?'),
  (r'Compare \(\dfrac{AD}{DB}\) and \(\dfrac{AE}{EC}\).', r'So sánh \(\dfrac{AD}{DB}\) và \(\dfrac{AE}{EC}\).'),
  [T(r'\(\dfrac{AD}{DB}=\dfrac{3}{6}=\dfrac{1}{2}\), \(\dfrac{AE}{EC}=\dfrac{4}{8}=\dfrac{1}{2}\).', r'\(\dfrac{AD}{DB}=\dfrac{3}{6}=\dfrac{1}{2}\), \(\dfrac{AE}{EC}=\dfrac{4}{8}=\dfrac{1}{2}\).'),
   T(r'The segments are proportional, so by the converse of Thales’ theorem, \(DE\parallel BC\).', r'Các đoạn tương ứng tỉ lệ nên theo định lí Thalès đảo, \(DE\parallel BC\).')],
  T(r'Yes, \(DE\parallel BC\).', r'Có, \(DE\parallel BC\).'))
examples += EXAMPLE(4, ('Basic application', 'Vận dụng thấp'), ('Finding lengths', 'Tính độ dài'),
  T(r'In triangle \(ABC\), \(D\in AB\), \(E\in AC\) and \(DE\parallel BC\). Given \(AD=6\) cm, \(DB=4\) cm, \(AE=7.5\) cm, find \(EC\) and \(AC\).', r'Tam giác \(ABC\) có \(D\in AB\), \(E\in AC\) và \(DE\parallel BC\). Biết \(AD=6\) cm, \(DB=4\) cm, \(AE=7{,}5\) cm. Tính \(EC\) và \(AC\).'),
  ('Write the proportion, then use cross products.', 'Viết tỉ lệ thức rồi nhân chéo.'),
  [T(r'\(\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow \dfrac{6}{4}=\dfrac{7.5}{EC}\).', r'\(\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow \dfrac{6}{4}=\dfrac{7{,}5}{EC}\).'),
   T(r'\(6\cdot EC=4\cdot 7.5=30\Rightarrow EC=5\) cm.', r'\(6\cdot EC=4\cdot 7{,}5=30\Rightarrow EC=5\) cm.'),
   T(r'\(AC=AE+EC=7.5+5=12.5\) cm.', r'\(AC=AE+EC=7{,}5+5=12{,}5\) cm.')],
  T(r'\(EC=5\) cm, \(AC=12.5\) cm.', r'\(EC=5\) cm, \(AC=12{,}5\) cm.'))
examples += EXAMPLE(5, ('Application', 'Vận dụng'), ('Width of a river', 'Bề rộng con sông'),
  T(r'To find the width \(DB\) of a river (\(B\) on the far bank), a group marks \(O, D, B\) on one line and \(O, E, C\) on the near bank with \(DE\parallel BC\) (figure). They measure \(OD=20\) m, \(OE=16\) m, \(EC=24\) m. How wide is the river?', r'Để đo bề rộng \(DB\) của một con sông (\(B\) ở bờ bên kia), một nhóm cắm các điểm \(O, D, B\) thẳng hàng và \(O, E, C\) trên bờ bên này sao cho \(DE\parallel BC\) (hình vẽ). Đo được \(OD=20\) m, \(OE=16\) m, \(EC=24\) m. Con sông rộng bao nhiêu mét?'),
  (r'Apply Thales’ theorem in triangle \(OBC\).', r'Áp dụng định lí Thalès trong tam giác \(OBC\).'),
  [T2,
   T(r'In triangle \(OBC\), \(DE\parallel BC\), so \(\dfrac{OD}{DB}=\dfrac{OE}{EC}\).', r'Trong tam giác \(OBC\), \(DE\parallel BC\) nên \(\dfrac{OD}{DB}=\dfrac{OE}{EC}\).'),
   T(r'\(DB=\dfrac{OD\cdot EC}{OE}=\dfrac{20\cdot 24}{16}=30\) m.', r'\(DB=\dfrac{OD\cdot EC}{OE}=\dfrac{20\cdot 24}{16}=30\) m.')],
  T(r'The river is \(30\) m wide.', r'Con sông rộng \(30\) m.'))

_SETS = sp_g8c.BANK(sp_g8c.L15_GROUPS, start=1, seeds=(8151, 8152, 8153))
practice = LEVEL_PRACTICE(sp_g8c.ABCD_TITLES(), _SETS)

mistakes = [
 (r'<b>Mixing the order.</b> \(\dfrac{AD}{DB}=\dfrac{EC}{AE}\) is wrong; keep the same order on both sides: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\).', r'<b>Đảo thứ tự.</b> Viết \(\dfrac{AD}{DB}=\dfrac{EC}{AE}\) là sai; giữ cùng thứ tự trên hai cạnh: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\).'),
 (r'<b>Different units.</b> \(45\) cm and \(1.2\) m must be changed to the same unit before forming the ratio.', r'<b>Khác đơn vị.</b> \(45\) cm và \(1{,}2\) m phải đổi về cùng đơn vị trước khi lập tỉ số.'),
 (r'<b>Using the theorem without parallel lines.</b> Thales’ theorem needs \(DE\parallel BC\); to prove parallel lines, use the converse.', r'<b>Áp dụng định lí khi chưa có song song.</b> Định lí Thalès cần \(DE\parallel BC\); muốn chứng minh song song thì dùng định lí đảo.'),
 (r'<b>Mixing a whole side with a part.</b> \(\dfrac{AD}{AB}=\dfrac{AE}{EC}\) is wrong: compare part with whole on both sides, or part with part.', r'<b>Lẫn cả cạnh với một phần.</b> \(\dfrac{AD}{AB}=\dfrac{AE}{EC}\) là sai: cùng so đoạn với cả cạnh, hoặc cùng so đoạn với đoạn.')]
summary = [
 (r'Ratio of two segments: \(\dfrac{AB}{CD}\) (same unit); proportional segments: \(\dfrac{AB}{CD}=\dfrac{A^{\prime}B^{\prime}}{C^{\prime}D^{\prime}}\).', r'Tỉ số hai đoạn thẳng: \(\dfrac{AB}{CD}\) (cùng đơn vị); đoạn thẳng tỉ lệ: \(\dfrac{AB}{CD}=\dfrac{A^{\prime}B^{\prime}}{C^{\prime}D^{\prime}}\).'),
 (r'Thales’ theorem: \(DE\parallel BC\Rightarrow \dfrac{AD}{AB}=\dfrac{AE}{AC},\ \dfrac{AD}{DB}=\dfrac{AE}{EC},\ \dfrac{DB}{AB}=\dfrac{EC}{AC}\).', r'Định lí Thalès: \(DE\parallel BC\Rightarrow \dfrac{AD}{AB}=\dfrac{AE}{AC},\ \dfrac{AD}{DB}=\dfrac{AE}{EC},\ \dfrac{DB}{AB}=\dfrac{EC}{AC}\).'),
 (r'Converse: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow DE\parallel BC\).', r'Định lí đảo: \(\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow DE\parallel BC\).'),
 (r'Key English: ratio, proportion, proportional segments, Thales’ theorem, converse, cross products.', r'Thuật ngữ cần nhớ (chạm vào để xem tiếng Anh): [[tỉ số của hai đoạn thẳng]], [[đoạn thẳng tỉ lệ]], [[tỉ lệ thức|tỉ lệ thức (lớp 8)]], [[định lí Thalès|định lí Thalès (lớp 8)]], [[định lí Thalès đảo]], [[tích chéo|tích chéo (tỉ lệ thức)]].')]
checks = [
 (r'I can write the ratio of two segments in simplest form.', r'Em viết được tỉ số của hai đoạn thẳng dưới dạng tối giản.'),
 (r'I can write proportions from a figure with a line parallel to a side.', r'Em viết được tỉ lệ thức từ hình có đường thẳng song song với một cạnh.'),
 (r'I can find lengths and prove parallel lines with Thales’ theorem and its converse.', r'Em tính được độ dài, chứng minh được hai đường thẳng song song bằng định lí Thalès và định lí đảo.'),
 STD_SUMMARY_CHECK_EN()]

lesson(id=LID, title_en='The Triangle Proportionality Theorem (Thales’ Theorem)', title_vi='Định lí Thalès trong tam giác', topic=TOPIC,
       folder='thales', file='triangle-proportionality', catalog_title_vi='Định lí Thalès trong tam giác',
       meta=meta, goals=goals, vocab=vocab, phrases=phrases, review=review, theory=theory, examples=examples,
       practice=practice, mistakes=mistakes, summary=summary, checks=checks,
       description='Ratio of segments, proportional segments, Thales’ theorem and its converse.', level='Intermediate', minutes=45,
       description_vi='Bài 15 – Tỉ số của hai đoạn thẳng, đoạn thẳng tỉ lệ; định lí Thalès và định lí Thalès đảo; đo khoảng cách không đến được.',
       tags_vi=['định lí Thalès', 'đoạn thẳng tỉ lệ', 'tỉ số'],
       prerequisites=['g8-quadrilaterals-02'], tags=['Thales', 'triangle proportionality', 'proportional segments'], order=150)
