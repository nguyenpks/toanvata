# DÀN Ý KHỐI LỚP 6 – Website "Toán và Tiếng Anh"

> **Trạng thái: GV đã duyệt Q1–Q12, Q14 (04/12/2026); Q13: làm theo SGK. Q15–Q19 (Chương 5–6, 9) đang theo đề xuất, chờ GV.** Đã soạn: **Bài 1–43 (Chương 1–9) – xong toàn bộ lớp 6**.
> Tài liệu chuyên ngành: *Tài liệu hướng dẫn triển khai dạy học cấp THCS bằng tiếng Anh – Môn Toán – Khối 6* (Bộ GD&ĐT, 2026), gọi tắt **TLTA**. Số trang theo mục lục TLTA.
> Sách giáo khoa: **Toán 6 – Kết nối tri thức với cuộc sống (KNTT)**, 2 tập. Thứ tự **43 bài, 9 chương** của TLTA **trùng khớp** KNTT.

---

## 0. Quy ước chung (kế thừa lớp 7, 8)

- Mã bài `g6-<chủ-đề>-<số>`; tệp `content/grade6/<mã-bài>.py`; trang `lessons/grade6/<thư-mục>/<tệp>.html`.
- Mỗi bài: Từ vựng – Cụm từ tiếng Anh – Lý thuyết – 5 ví dụ (NB / TH ×2 / VT / V) – Tự luyện 3 mức ngôn ngữ: A (3), B đúng/sai (2), C trả lời ngắn (2), D1–D4 (3 câu mỗi mức) = 19 câu mỗi mức.
- TLTA mỗi bài: *Key vocabulary – Useful mathematical expressions – Worked examples – Worksheet* → Từ vựng, Cụm từ, Ví dụ, dạng bài (đổi số liệu). Part II (giáo án Bài 1, Bài 38), Part III (đoạn giáo án Bài 23, 31), Part IV (5 dự án nhỏ) → tình huống mức V.
- Tiếng Anh Mỹ (factorization, center…); số có nhiều chữ số tách nhóm 3 chữ số bằng dấu cách (32 019); số thập phân Mức 1 dấu phẩy, Mức 2–3 dấu chấm; tiền: đồng (VND); tên người không dấu.
- **Phép chia:** Mức 1 “:”, Mức 2–3 “÷” (TLTA dùng ÷).
- Hình, bảng, biểu đồ **tĩnh**; mọi đáp án do máy tính lại.

---

## 1. Đối chiếu TLTA – SGK KNTT 6

| Ch. | SGK KNTT 6 | TLTA (tr.) | Bài | Mã bài / thư mục |
|---|---|---|---|---|
| 1 | Tập hợp các số tự nhiên | Set of Natural Numbers (4–27) | 1–7 | `g6-natural-01..07` / `natural-numbers` |
| 2 | Tính chia hết trong tập hợp các số tự nhiên | Divisibility in the Set of Natural Numbers (28–44) | 8–12 | `g6-divisibility-01..05` / `divisibility` |
| 3 | Số nguyên | Integers (45–60) | 13–17 | `g6-integers-01..05` / `integers` |
| 4 | Một số hình phẳng trong thực tiễn | Plane Shapes in Everyday Life (61–71) | 18–20 | `g6-shapes-01..03` / `plane-shapes` |
| 5 | Tính đối xứng của hình phẳng trong tự nhiên | Symmetry of Plane Shapes in Nature (72–80) | 21–22 | `g6-symmetry-01..02` / `symmetry` |
| 6 | Phân số | Fractions (81–96) | 23–27 | `g6-fractions-01..05` / `fractions` |
| 7 | Số thập phân | Decimals (97–112) | 28–31 | `g6-decimals-01..04` / `decimals` |
| 8 | Những hình hình học cơ bản | Basic Geometry Shapes (113–134) | 32–37 | `g6-geometry-01..06` / `basic-geometry` |
| 9 | Dữ liệu và xác suất thực nghiệm | Data & Experimental Probability (135–150) | 38–43 | `g6-data-01..06` / `data-probability` |

Thứ tự trên trang: `lessonOrder` = 10 × số bài, `lessonNo` = số bài. *Luyện tập chung*, *Bài tập cuối chương*, *Hoạt động trải nghiệm* đưa vào mức VT, V.

---

## 2. Các điểm cần GV quyết định (đang làm theo đề xuất)

- **Q1.** Liệt kê phần tử: SGK và TLTA đều dùng dấu chấm phẩy \(\{0; 1; 2\}\). *Đề xuất:* dùng dấu chấm phẩy ở cả 3 mức (tránh nhầm với dấu phẩy thập phân).
- **Q2.** “Ước” – TLTA dùng *factor* (có nơi *divisor*). *Đề xuất:* *factor*, giới thiệu thêm *divisor* trong từ vựng; “bội” – *multiple*.
- **Q3.** ƯCLN, BCNN: *Đề xuất:* Mức 1 viết \(\text{ƯCLN}(a, b)\), \(\text{BCNN}(a, b)\); Mức 2–3 viết \(\text{GCF}(a, b)\), \(\text{LCM}(a, b)\) như TLTA. Tập ước, tập bội: Mức 1 \(\text{Ư}(a)\), \(\text{B}(a)\); Mức 2–3 \(F(a)\), \(M(a)\) kèm giải thích.
- **Q4.** Kí hiệu chia hết \(a\ \vdots\ b\) (SGK) – TLTA cũng dùng ⋮. *Đề xuất:* dùng ở cả 3 mức, kèm cách đọc *a is divisible by b*.
- **Q5.** Tập số tự nhiên \(\mathbb{N}\), \(\mathbb{N}^*\): dùng chữ in đậm kép ở cả 3 mức.
- **Q6.** Số La Mã: chỉ đến 30 như SGK (I, V, X).
- **Q7.** Phép chia có dư: Mức 1 viết \(a=b\cdot q+r\); Mức 2–3 *a ÷ b = q remainder r* như TLTA.
- **Q8.** Biểu đồ tranh, biểu đồ cột, cột kép (Ch. 9) vẽ bằng bộ vẽ biểu đồ lớp 8.
- **Q9.** Hình thang cân, hình bình hành, lục giác đều (Ch. 4–5): hình tĩnh, có lưới ô vuông khi cần đếm/đo.
- **Q10.** Số nguyên: tập \(\mathbb{Z}\); số âm đứng sau dấu phép tính đặt trong ngoặc: \(5+(-3)\), \((-2)\cdot(-4)\); tiếng Anh đọc −3 là *negative three*.
- **Q11.** Ước của số nguyên (Bài 17): *divisor*, *positive/negative divisor* như TLTA, ghi chú *divisor* = *factor*; kí hiệu giữ như Q3.
- **Q12.** Đơn vị tiếng Anh kiểu Mỹ (*meter, centimeter*); nhiệt độ −8 °C; độ cao *above/below sea level*.
- **Q13.** ~~Chỉ nhận biết góc ở Chương 4~~ — **GV không chấp nhận** (chương trình THCS học hình và đại xen kẽ): Chương 4 dùng góc, số đo góc, đo góc bằng thước đo góc như SGK, không giới hạn.
- **Q14.** Vẽ hình bằng thước, compa, ê ke: các bước kèm hình tĩnh; tự luyện hỏi thứ tự bước, tính chất. Bài 20: \(S=a\cdot h\) (hình bình hành), \(S=\tfrac12 d_1d_2\) (hình thoi), \(S=\tfrac12(a+b)h\) (hình thang cân).

- **Q15.** (Chương 5) Tiếng Anh viết kiểu Mỹ: *center of symmetry* (TLTA viết *centre*), *line of symmetry*, *half-turn*. Hình đối xứng vẽ tĩnh (hình học, chữ cái in hoa không chân, bông hoa, biểu tượng trên lưới ô vuông); không dùng ảnh chụp. Tính đối xứng của chữ cái theo kiểu chữ in hoa không chân (A, M, T, U, V, W, Y: trục đứng; B, C, D, E, K: trục ngang; H, I, O, X: cả hai và có tâm; N, S, Z: chỉ có tâm).
- **Q16.** (Chương 6) Phân số âm viết \(\dfrac{-3}{4}\) hoặc \(-\dfrac{3}{4}\) (cả hai đều đúng); đáp án cuối ở dạng tối giản, mẫu dương; phân số âm đứng sau dấu phép tính đặt trong ngoặc: \(\dfrac{1}{2}+\left(-\dfrac{3}{4}\right)\). Hỗn số chỉ dùng hỗn số dương như SGK.
- **Q17.** (Chương 6) Bài toán tiền của TLTA ($) đổi sang VND; tên nhân vật nước ngoài (Ashley, Linda, Mark…) đổi sang tên Việt không dấu.

- **Q18.** (Chương 9) Đồng xu: Mức 1 ghi mặt ngửa (N), mặt sấp (S) như SGK; Mức 2–3 ghi *heads* (H), *tails* (T) như TLTA. Biểu đồ dùng tên *bar chart*, *double bar chart* như TLTA (thuật ngữ đã có trên trang lớp 8 là *double column chart*, vẫn liên kết chung mục “biểu đồ cột kép”). Biểu đồ tranh dùng một biểu tượng tròn, cho phép nửa biểu tượng.
- **Q19.** (Chương 9) Xác suất thực nghiệm ghi phân số tối giản \(\dfrac{k}{n}\) (có thể kèm số thập phân); câu trả lời ngắn yêu cầu viết số thập phân thì chấp nhận dấu phẩy hoặc dấu chấm. Bài 42 có thêm nhận biết sự kiện không thể / có thể / chắc chắn xảy ra (TLTA Exercise 6) ở mức nhận biết.

**GV đã duyệt (04/12/2026):** Q1–Q12, Q14 theo đề xuất; Q13 làm theo SGK (xem trên).

---

## CHƯƠNG 1. TẬP HỢP CÁC SỐ TỰ NHIÊN · *Set of Natural Numbers* · TLTA tr. 4–27 · Part II: giáo án Bài 1

| Bài | Nội dung (NB / TH / VT / V) | Thuật ngữ chính |
|---|---|---|
| 1. Tập hợp (`g6-natural-01`, `sets`) | NB: phần tử, ∈, ∉. TH: liệt kê ↔ chỉ ra tính chất đặc trưng. VT: số phần tử. V: tập hợp trong lớp học (đeo kính, sinh tháng 8…), nước có chung biên giới. | set, element, belong to, cardinality |
| 2. Cách ghi số tự nhiên (`g6-natural-02`, `natural-numbers`) | NB: đọc, viết số; hàng, giá trị chữ số. TH: dạng khai triển. VT: số La Mã đến 30. V: lập số từ các chữ số, que diêm. | digit, place value, expanded form, Roman numeral |
| 3. Thứ tự trong tập hợp số tự nhiên (`g6-natural-03`, `ordering`) | NB: so sánh, tia số. TH: liền trước, liền sau, số tự nhiên liên tiếp. VT: sắp xếp, tính chất bắc cầu. V: xếp hàng, tìm bộ ba số. | number line, predecessor, successor, consecutive |
| 4. Phép cộng và phép trừ số tự nhiên (`g6-natural-04`, `add-subtract`) | NB: số hạng, tổng, số bị trừ, số trừ, hiệu. TH: tính chất giao hoán, kết hợp; tính nhẩm. VT: tìm x. V: bài toán tiền, quãng đường. | addend, sum, minuend, subtrahend, difference |
| 5. Phép nhân và phép chia số tự nhiên (`g6-natural-05`, `multiply-divide`) | NB: thừa số, tích, số bị chia, số chia, thương, số dư. TH: tính chất phân phối; tính nhẩm. VT: phép chia có dư. V: số xe tối thiểu, chia quà. | factor, product, dividend, divisor, quotient, remainder |
| 6. Lũy thừa với số mũ tự nhiên (`g6-natural-06`, `powers`) | NB: cơ số, số mũ, bình phương, lập phương. TH: nhân, chia hai lũy thừa cùng cơ số. VT: so sánh, lũy thừa của 10. V: vi khuẩn nhân đôi, bảng đèn. | power, base, exponent, squared, cubed |
| 7. Thứ tự thực hiện các phép tính (`g6-natural-07`, `order-of-operations`) | NB: biểu thức không ngoặc. TH: ngoặc tròn, vuông, nhọn. VT: tính giá trị biểu thức chữ. V: quãng đường, tiền hàng. | expression, order of operations, brackets, evaluate |

## CHƯƠNG 2. TÍNH CHIA HẾT TRONG TẬP HỢP CÁC SỐ TỰ NHIÊN · *Divisibility* · TLTA tr. 28–44

| Bài | Nội dung | Thuật ngữ chính |
|---|---|---|
| 8. Quan hệ chia hết và tính chất (`g6-divisibility-01`, `divisibility`) | NB: ước, bội, ⋮. TH: tìm ước, bội. VT: tính chất chia hết của tổng, hiệu. V: chia đội thành nhóm bằng nhau. | divisible by, factor, multiple |
| 9. Dấu hiệu chia hết (`g6-divisibility-02`, `divisibility-rules`) | NB: dấu hiệu chia hết cho 2, 5, 3, 9. TH: điền chữ số. VT: chia hết cho nhiều số. V: chia đều quà, vé. | divisibility rule, last digit, sum of digits |
| 10. Số nguyên tố (`g6-divisibility-03`, `prime-numbers`) | NB: số nguyên tố, hợp số. TH: phân tích ra thừa số nguyên tố (cột dọc, sơ đồ cây). VT: số ước. V: xếp đồ vật thành hình chữ nhật. | prime, composite, prime factorization, factor tree |
| 11. Ước chung. Ước chung lớn nhất (`g6-divisibility-04`, `gcf`) | NB: ước chung. TH: ƯCLN bằng phân tích. VT: phân số tối giản, hai số nguyên tố cùng nhau. V: chia phần quà đều, cắt hình vuông lớn nhất. | common factor, GCF, coprime, simplest form |
| 12. Bội chung. Bội chung nhỏ nhất (`g6-divisibility-05`, `lcm`) | NB: bội chung. TH: BCNN bằng phân tích. VT: quy đồng mẫu. V: lịch trực, xe buýt cùng xuất phát. | common multiple, LCM, common denominator |

## CHƯƠNG 3. SỐ NGUYÊN · *Integers* · TLTA tr. 45–60

| Bài | Nội dung |
|---|---|
| 13. Tập hợp các số nguyên | số nguyên âm, trục số, số đối, so sánh; nhiệt độ, độ cao so với mực nước biển |
| 14. Phép cộng và phép trừ số nguyên | cộng cùng dấu, khác dấu, tính chất, trừ là cộng số đối |
| 15. Quy tắc dấu ngoặc | bỏ ngoặc, đổi dấu; tính nhanh |
| 16. Phép nhân số nguyên | quy tắc dấu, tính chất; lãi lỗ |
| 17. Phép chia hết. Ước và bội của một số nguyên | ước, bội số nguyên; phép chia hết |

## CHƯƠNG 4. MỘT SỐ HÌNH PHẲNG TRONG THỰC TIỄN · TLTA tr. 61–71 · dự án *Shapes That Tile the World*

| 18. Tam giác đều, hình vuông, lục giác đều | 19. Hình chữ nhật, hình thoi, hình bình hành, hình thang cân | 20. Chu vi và diện tích của một số tứ giác đã học |
|---|---|---|

## CHƯƠNG 5. TÍNH ĐỐI XỨNG CỦA HÌNH PHẲNG TRONG TỰ NHIÊN · TLTA tr. 72–80

| 21. Hình có trục đối xứng | 22. Hình có tâm đối xứng |
|---|---|

## CHƯƠNG 6. PHÂN SỐ · TLTA tr. 81–96 · Part III: đoạn giáo án Bài 23 · dự án *The Great Bake Sale*

| 23. Mở rộng phân số. Phân số bằng nhau | 24. So sánh phân số. Hỗn số dương | 25. Phép cộng và phép trừ phân số | 26. Phép nhân và phép chia phân số | 27. Hai bài toán về phân số |
|---|---|---|---|---|

## CHƯƠNG 7. SỐ THẬP PHÂN · TLTA tr. 97–112 · Part III: đoạn giáo án Bài 31 · dự án *Back-to-School Shopping Cart*

| 28. Số thập phân | 29. Tính toán với số thập phân | 30. Làm tròn và ước lượng | 31. Một số bài toán về tỉ số và tỉ số phần trăm |
|---|---|---|---|

## CHƯƠNG 8. NHỮNG HÌNH HÌNH HỌC CƠ BẢN · TLTA tr. 113–134 · dự án *Angles That Matter*

| 32. Điểm và đường thẳng | 33. Điểm nằm giữa hai điểm. Tia | 34. Đoạn thẳng. Độ dài đoạn thẳng | 35. Trung điểm của đoạn thẳng | 36. Góc | 37. Số đo góc |
|---|---|---|---|---|---|

## CHƯƠNG 9. DỮ LIỆU VÀ XÁC SUẤT THỰC NGHIỆM · TLTA tr. 135–150 · Part II: giáo án Bài 38 · dự án *Our School in Data and Chance*

| 38. Dữ liệu và thu thập dữ liệu | 39. Bảng thống kê và biểu đồ tranh | 40. Biểu đồ cột | 41. Biểu đồ cột kép | 42. Kết quả có thể và sự kiện trong trò chơi, thí nghiệm | 43. Xác suất thực nghiệm |
|---|---|---|---|---|---|

(Mỗi bài có 5 ví dụ NB / TH ×2 / VT / V; xem các mục “Kết quả soạn” ở cuối.)

---

## Kết quả soạn Bài 1–12 (Chương 1–2) – 04/12/2026

- **Nội dung:** 12 bài `content/grade6/g6-natural-01..07.py`, `g6-divisibility-01..05.py`; mỗi bài 5 ví dụ (NB / TH ×2 / VT / V) lấy số liệu TLTA (P = {0; 1; 2; 3; 4; 5}; 32 019; XVI, XXII, XXIX; 12 045 và 12 036; 4 847 : 131; 5 580 : 157; 487 cổ động viên – xe 45 chỗ; 3⁵; vi khuẩn 2⁸; [1 + 2·(5·3 − 2³)]·7; người đi xe đạp 14·3 + 9·2; Ư(24); bội của 8 nhỏ hơn 50; 36 + 84 + 120; 45 học sinh chia nhóm; 4 365; \(\overline{27*5}\); 1 458 nhãn dán; 29 là số nguyên tố…).
- **Hình:** sơ đồ Ven (Bài 1), tia số (Bài 3), sơ đồ cây phân tích 120 (Bài 10); bảng hàng – giá trị (Bài 2), bảng số La Mã, bảng lũy thừa (Bài 6), bảng dấu hiệu chia hết (Bài 9), bảng cột dọc phân tích 300 (Bài 10).
- **Ngân hàng câu hỏi:** `tools/sp_g6.py` (L1_GROUPS … L12_GROUPS), 19 câu/mức, 3 mức; mọi đáp án do máy tính lại. Đã sửa khi rà: phương án nhiễu “2⁴ ≥ 4²” (đúng khi hai lũy thừa bằng nhau), phương án “3·7·7” (vẫn là phân tích đúng), dấu “+” làm phương án, từ có dấu trong câu tiếng Anh (Mức 3).
- **Kiểm tra:** kiểm thử trang 12 bài; không lẫn ngôn ngữ giữa các mức; không lỗi chia công thức; rà đáp án bằng `dump_questions.py`.
- **Lưu ý cho GV:** Bài 2 đặt tên theo SGK KNTT “Cách ghi số tự nhiên”. Bài 12 có phần quy đồng mẫu (mẫu chung nhỏ nhất) như SGK, chỉ dùng phân số đơn giản.

---

## Kết quả soạn Bài 13–20 (Chương 3–4) – 04/12/2026

- **Nội dung:** `content/grade6/g6-integers-01..05.py` (thư mục `integers`), `g6-shapes-01..03.py` (thư mục `plane-shapes`); mỗi bài 5 ví dụ (NB / TH ×2 / VT / V) theo TLTA: nhiệt độ các thành phố, thợ lặn – trực thăng, thang máy, Huy so sánh −8 và −5; 25 + (−18), nhiệt độ −7 °C giảm 8 °C, tàu ngầm −120 m, tài khoản của Lan; 232 − (581 + 132 − 331), nhiệt độ trong ngày, 35 − (x − 12) = 20; (−18)·7, tàu ngầm lặn 12 m/phút, quỹ câu lạc bộ; (−84) : (−7), ước của −18, bội của 6, nhiệt độ trung bình ở Sa Pa; lục giác đều cạnh 3 cm, vẽ tam giác đều cạnh 5 cm; vẽ hình bình hành 6 cm – 8 cm, gấp giấy được hình thang cân, các hình trong lục giác đều; lát nền 8 m × 6 m bằng gạch 40 cm, vườn trường có lối đi.
- **Hình:** trục số có số âm (Bài 13, 14); bảng dấu của tích (Bài 16); tam giác đều, hình vuông, lục giác đều, cách vẽ tam giác đều bằng compa (Bài 18); hình chữ nhật, hình thoi, hình bình hành, hình thang cân, bảng tính chất (Bài 19); hình bình hành, hình thoi, hình thang cân có đường cao, bảng công thức (Bài 20). Bộ vẽ: `tools/fig_g6.py`.
- **Ngân hàng câu hỏi:** `tools/sp_g6b.py` (L13–L17), `tools/sp_g6c.py` (L18–L20), 19 câu/mức. Q13: có câu hỏi về số đo góc (góc tam giác đều, lục giác đều, góc đối hình bình hành, góc kề đáy hình thang cân).
- **Kiểm tra:** kiểm thử trang 8 bài đạt 19/19 ở cả 3 mức; không lẫn ngôn ngữ; không lỗi chia công thức; rà đáp án (đã sửa: nhiệt độ âm ở Hà Nội, “1 of them are”, “−1 points”, x : 1, đơn vị luống hoa).

---

## Kết quả soạn Bài 21–27 (Chương 5–6) – 04/12/2026

- **Nội dung:** `content/grade6/g6-symmetry-01..02.py` (thư mục `symmetry`), `g6-fractions-01..05.py` (thư mục `fractions`); mỗi bài 5 ví dụ (NB / TH ×2 / VT / V) theo TLTA: số trục đối xứng của hình vuông, hình chữ nhật, lục giác đều; chữ cái TOAN HOC; gấp giấy cắt trái tim; hoàn thiện huy hiệu trên lưới; Minh – Chi – Huy; hình chữ nhật quay nửa vòng; hoàn thiện biểu tượng có tâm O; công viên có tâm đối xứng (cột đèn 3 m trái, 2 m trên); \(\dfrac{-4}{6}\) và \(\dfrac{10}{-15}\); \(-\dfrac{18}{24}\), \(\dfrac{15}{20}\), \(\dfrac{-27}{36}\); thư viện 120 sách toán – 80 sách khoa học; \(\dfrac{8}{9}\) và \(\dfrac{28}{15}\) (hai cách); \(\dfrac{23}{5}=4\dfrac{3}{5}\); bánh sinh nhật, tấm thảm; \(\dfrac{-3}{11}+\dfrac{10}{7}-\dfrac{8}{11}\); vườn trường, thanh gỗ 5 m; \(\dfrac{4}{5}\cdot\dfrac{15}{16}\), \(\dfrac{3}{4}:\dfrac{-9}{10}\), mảnh vườn \(\dfrac{21}{10}\) m², rạp chiếu phim; tàu hỏa 150 km/h, tiền tiết kiệm, sân Mỹ Đình 40 000 khán giả, bán táo.
- **Hình:** các trục đối xứng của 4 hình; chữ A, B, H, N, S; bông hoa 5 cánh và 4 cánh; nửa huy hiệu, một phần biểu tượng trên lưới ô vuông; chữ N quay nửa vòng; hình bình hành có tâm O; bảng tính đối xứng các hình quen thuộc; thanh phân số (Bài 23, 24). Bộ vẽ: `tools/fig_g6.py`.
- **Ngân hàng câu hỏi:** `tools/sp_g6d.py` (L21–L22), `tools/sp_g6e.py` (L23–L27), 19 câu/mức; phân số tính bằng máy (Fraction), mọi đáp án tối giản.
- **Kiểm tra:** kiểm thử trang 7 bài đạt 19/19 ở cả 3 mức; không lẫn ngôn ngữ; không lỗi chia công thức; rà đáp án (đã sửa: từ HOH vừa có trục đứng vừa có trục ngang, hỗn số \(8\dfrac{4}{12}\) chưa tối giản, phương án tiền lẻ 1 666 đồng, phép cộng \(+-\dfrac{3}{7}\) thiếu ngoặc, mảnh vườn diện tích quá nhỏ, số khán giả quá lớn).

---

## Kết quả soạn Bài 28–37 (Chương 7–8) – 04/12/2026

- **Nội dung:** `content/grade6/g6-decimals-01..04.py` (thư mục `decimals`), `g6-geometry-01..06.py` (thư mục `basic-geometry`); mỗi bài 5 ví dụ (NB / TH ×2 / VT / V) theo TLTA: \(-\dfrac{17}{1000}\), so sánh −10,186 và −10,08, nhiệt độ Sa Pa; tàu ngầm −1,85 km, Mai mua 7,1 kg trái cây; làm tròn 24,037 – 7,093 – 885,5 – 479 633, ước lượng, ai làm tròn đúng; tỉ số 18 : 24, 50 cm và 2 m, giảm giá 15%, Phong được 45 phiếu (60%), lãi suất 6%; điểm thuộc/không thuộc đường thẳng, đếm đường thẳng qua 6 điểm; điểm nằm giữa, tia đối nhau, tia qua ba điểm không thẳng hàng; thước bị gãy, đo lớp học bằng bước chân, \(AM+MB=AB\); trung điểm, vòng quay cao 60 m – thấp 4 m, \(PQ=20\); góc, đếm góc tạo bởi 3 và 4 tia, đồng hồ lúc 10 giờ; phân loại góc 48°, 96°, 135°, 170°, đọc thước đo góc, góc trên đồng hồ lúc giờ đúng.
- **Hình:** trục số thập phân, bảng hàng (Bài 28); bảng làm tròn (Bài 30); điểm – đường thẳng, ba điểm thẳng hàng, ba vị trí của hai đường thẳng (Bài 32); hai tia đối nhau (Bài 33); đoạn thẳng có điểm nằm giữa (Bài 34); trung điểm (Bài 35); góc và điểm nằm trong góc, mặt đồng hồ (Bài 36); thước đo góc, bốn loại góc (Bài 37). Bộ vẽ: `tools/fig_g6.py`.
- **Ngân hàng câu hỏi:** `tools/sp_g6f.py` (L28–L31), `tools/sp_g6g.py` (L32–L37), 19 câu/mức; số thập phân tính bằng máy (Decimal, làm tròn “5 trở lên thì tăng”).
- **Kiểm tra:** kiểm thử trang 10 bài đạt 19/19 ở cả 3 mức; không lẫn ngôn ngữ; không lỗi chia công thức; rà đáp án (đã sửa: kết quả làm tròn giữ đủ chữ số – \(295{,}0\), \(67{,}50\); phương án nhiễu trùng nhau khi đếm tia/đoạn thẳng; “1 angles”; phương án “tích hai độ dài” vô nghĩa).

---

## Kết quả soạn Bài 38–43 (Chương 9) – 04/12/2026

- **Nội dung:** `content/grade6/g6-data-01..06.py` (thư mục `data-probability`); mỗi bài 5 ví dụ (NB / TH ×2 / VT / V) theo TLTA: phân loại dữ liệu, chọn cách thu thập (cách đến trường), hoạt động yêu thích sau giờ học, chiều cao không hợp lí 15 cm, thời gian đọc sách; lập bảng 12 bạn chọn quả, biểu đồ tranh số sách (mỗi biểu tượng 2 quyển), số cây có nửa biểu tượng, số biểu tượng xe đạp, chọn chú giải; biểu đồ cột sách mượn thư viện, môn thể thao yêu thích, chọn thang chia, bán nước ép; biểu đồ cột kép sách hai lớp, nam – nữ trong câu lạc bộ, bàn thắng, nhiệt độ hai thành phố; gieo xúc xắc (số lớn hơn 4), tung hai đồng xu, vòng quay A–D, rút thẻ 1–5, trò chơi Lan – Minh; tung đồng xu 50 lần, xúc xắc 60 lần, vòng quay 80 lần, ước lượng 200 lần quay, nhóm A – nhóm B.
- **Hình:** bảng các cách thu thập dữ liệu (Bài 38); bảng thống kê, biểu đồ tranh (Bài 39); biểu đồ cột (Bài 40); biểu đồ cột kép (Bài 41); vòng quay, bảng kết quả tung hai đồng xu (Bài 42); bảng kết quả 80 lần quay (Bài 43). Câu hỏi tự luyện có biểu đồ tranh, biểu đồ cột (không ghi số trên cột, đọc trên trục), biểu đồ cột kép và bảng sinh ngẫu nhiên. Bộ vẽ: `tools/chart_g8.py`, `tools/fig_g6.py` (vòng quay).
- **Ngân hàng câu hỏi:** `tools/sp_g6h.py` (L38–L43), 19 câu/mức; xác suất thực nghiệm tính bằng phân số (Fraction), đáp án tối giản.
- **Kiểm tra:** kiểm thử trang 6 bài đạt 19/19 ở cả 3 mức; không lẫn ngôn ngữ; không lỗi chia công thức (đã bỏ công thức chữ dài ở Bài 43); rà đáp án (đã sửa: “the number is a number greater than 4”, “1 students”, “english” viết thường, thứ tự lớp 6B – 6A – 6D trong biểu đồ tranh, số học sinh một lớp quá lớn trên biểu đồ cột, từ vựng “phiếu hỏi” trùng với lớp 7).

