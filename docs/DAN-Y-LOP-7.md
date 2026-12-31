# DÀN Ý KHỐI LỚP 7 – Website "Toán và Tiếng Anh"

> **Trạng thái: GV đã duyệt Q1–Q7 theo đề xuất (03/12/2026); Q8: GV yêu cầu đa dạng tình huống.** Đã soạn: **toàn bộ Bài 1–37 (Chương I–X)**.
> Tài liệu chuyên ngành: *Tài liệu hướng dẫn triển khai dạy học cấp THCS bằng tiếng Anh – Môn Toán – Khối 7* (Bộ GD&ĐT, Hà Nội 2026), gọi tắt **TLTA**. Số trang ghi theo mục lục TLTA.
> Sách giáo khoa: **Toán 7 – Kết nối tri thức với cuộc sống (KNTT)**, 2 tập. Thứ tự **37 bài, 10 chương** của TLTA **trùng khớp** với KNTT (đã đối chiếu tên từng bài, xem mục 1).

---

## 0. Quy ước chung (kế thừa lớp 8, lớp 9)

- Mã bài `g7-<chủ-đề>-<số>`; tệp `content/grade7/<mã-bài>.py`; trang `lessons/grade7/<thư-mục>/<tệp>.html`.
- Mỗi bài: Từ vựng – Cụm từ tiếng Anh – Lý thuyết – 5 ví dụ (NB / TH ×2 / VT / V) – Tự luyện 3 mức ngôn ngữ: A (3), B đúng/sai (2), C trả lời ngắn (2), D1–D4 (3 câu mỗi mức) = 19 câu mỗi mức.
- Viết tắt: **NB** Nhận biết, **TH** Thông hiểu, **VT** Vận dụng thấp, **V** Vận dụng.
- Mỗi bài TLTA có *1. Key Vocabulary – 2. Useful Mathematical Expressions – 3. Worked Examples – 4. Worksheet*: mục 1 → **Từ vựng Toán học**; mục 2 → **Cụm từ tiếng Anh**; mục 3–4 → dạng bài, tình huống (đổi số liệu, không chép nguyên).
- Ngoài phần 1, TLTA còn có: **Part 2** – 6 đoạn giáo án (tr. 134–145: chuyển vế, căn bậc hai số học, hai góc đối đỉnh, tính chất đường trung trực, dữ liệu là số – không là số, đại lượng tỉ lệ thuận) → dùng cho phần Lý thuyết; **Part 3** – giáo án Bài 1 (tr. 147), Bài 29 (tr. 154); **Part 4** – 8 dự án nhỏ (tr. 159–185) → tình huống mức **V**.
- Tiếng Anh **Anh–Mỹ** (incenter, circumcenter, trapezoid…), cặp số/tọa độ dùng dấu chấm phẩy; **số thập phân:** Mức 1 dấu phẩy, Mức 2–3 dấu chấm; **tiền tệ:** đổi đô la của TLTA sang **đồng (VND)**; tên người trong câu hỏi không dấu.
- **Phép chia:** Mức 1 viết “:”, Mức 2–3 viết “÷” (như lớp 8).
- **Hình vẽ:** hình/bảng/biểu đồ **tĩnh**; tên điểm không bị đè; góc vuông vẽ ô vuông; hình khối vẽ nét khuất bằng nét đứt.
- Mọi đáp án trên web đều tính lại bằng máy (TLTA không có đáp án Ch. VII–IX).

---

## 1. Đối chiếu TLTA – SGK KNTT 7

| Ch. | SGK KNTT 7 | TLTA (tr.) | Bài | Khớp |
|---|---|---|---|---|
| I | Số hữu tỉ | Rational Numbers (6–18) | 1–4 | ✓ |
| II | Số thực | Real Numbers (19–26) | 5–7 | ✓ |
| III | Góc và đường thẳng song song | Angles and Parallel Lines (27–41) | 8–11 | ✓ |
| IV | Tam giác bằng nhau | Congruent Triangles (42–61) | 12–16 | ✓ |
| V | Thu thập và biểu diễn dữ liệu | Collecting and Representing Data (62–72) | 17–19 | ✓ |
| VI | Tỉ lệ thức và đại lượng tỉ lệ | Proportion and Proportional Quantities (73–82) | 20–23 | ✓ |
| VII | Biểu thức đại số và đa thức một biến | Algebraic Expressions and Polynomials in One Variable (83–103) | 24–28 | ✓ |
| VIII | Làm quen với biến cố và xác suất của biến cố | Getting to Know Events and Probability of an Event (104–109) | 29–30 | ✓ |
| IX | Quan hệ giữa các yếu tố trong một tam giác | Relationships among the Elements of a Triangle (110–126) | 31–35 | ✓ |
| X | Một số hình khối trong thực tiễn | Solid Shapes in Everyday Life (127–133) | 36–37 | ✓ (xem Q1) |

- *Luyện tập chung*, *Bài tập cuối chương* không thành bài riêng; dạng bài đưa vào mức VT, V.
- *Hoạt động thực hành trải nghiệm* (tính chỉ số BMI, thực hành đo góc, tung đồng xu…) đưa vào tình huống mức V của bài liên quan.

---

## 2. Các điểm cần GV quyết định (đang làm theo đề xuất)

- **Q1.** TLTA Lesson 37 tên *Right Triangular Prisms* nhưng từ vựng có cả *right quadrilateral prism*; SGK Bài 37 gồm lăng trụ đứng tam giác **và** tứ giác. *Đề xuất:* soạn cả hai, tên bài theo SGK.
- **Q2.** Kí hiệu số thập phân vô hạn tuần hoàn: SGK viết \(0,(3)\); TLTA viết *0.333…*. *Đề xuất:* Mức 1 \(0,(3)\); Mức 2–3 \(0.(3)\) và giới thiệu thêm cách viết *0.333…*.
- **Q3.** Tên các trường hợp bằng nhau: TLTA dùng *SSS/SAS/ASA Postulate*, tam giác vuông *LL, LA, HA, HL*. *Đề xuất:* Mức 1 c.c.c, c.g.c, g.c.g; cạnh huyền – cạnh góc vuông…; Mức 2–3 theo TLTA.
- **Q4.** Kí hiệu hai tam giác bằng nhau: \(\triangle ABC=\triangle DEF\) (SGK) – TLTA dùng \(\cong\). *Đề xuất:* Mức 1 dấu “=”, Mức 2–3 dấu \(\cong\).
- **Q5.** Căn bậc hai: dùng máy tính cầm tay → câu hỏi cho sẵn kết quả làm tròn, không yêu cầu bấm máy.
- **Q6.** Biểu đồ hình quạt tròn, biểu đồ đoạn thẳng: vẽ bằng bộ vẽ biểu đồ đã dùng cho lớp 8.
- **Q7.** Trapezium/trapezoid (TLTA Bài 24 viết *trapezium (US: trapezoid)*). *Đề xuất:* dùng *trapezoid*.
- **Q8.** Xác suất (Ch. VIII) chỉ dùng các trò chơi đồng khả năng đơn giản (gieo xúc xắc, tung đồng xu, rút thẻ, rút bóng) như SGK.
  *GV (03/12/2026):* đa dạng tình huống. Đã bổ sung: vòng quay, đồng hồ, tháng sinh, số ghế, thẻ chữ cái, ngày trong tuần, tháng trong năm, tung hai đồng xu, đoán trắc nghiệm, bốc thăm thứ tự, hộp bút nhiều màu, dự báo mưa, biến cố trong đời sống – vẫn trong phạm vi lớp 7 (xác suất 0, 1, \(\dfrac{1}{k}\)).
- *GV duyệt Q1–Q7 theo đề xuất (03/12/2026).*

---

## CHƯƠNG I. SỐ HỮU TỈ
*Rational Numbers* · TLTA tr. 6–18 (đáp án tr. 18) · Part 2: chuyển vế (tr. 135) · Part 3: giáo án Bài 1 (tr. 147) · Dự án *Extremes of the Earth* (tr. 160)

### Bài 1. Tập hợp các số hữu tỉ — `g7-rational-01`
*The Set of Rational Numbers*
- **NB:** nhận biết số hữu tỉ, tập \(\mathbb{Q}\); số đối.
- **TH:** biểu diễn số hữu tỉ trên trục số; viết số thập phân dưới dạng phân số.
- **VT:** so sánh, sắp xếp số hữu tỉ (phân số, số thập phân).
- **V:** nhiệt độ, độ cao so với mực nước biển (dự án *Extremes of the Earth*).
- **TLTA:** Lesson 1, tr. 7–9; Part 3 (tr. 147). **Thuật ngữ:** rational number, fraction, integer, decimal, set, opposite number, compare, number line, origin.
- **Hình:** trục số có điểm biểu diễn.

### Bài 2. Cộng, trừ, nhân, chia số hữu tỉ — `g7-rational-02`
*Operations on Rational Numbers*
- **NB:** quy tắc cộng, trừ, nhân, chia số hữu tỉ.
- **TH:** tính giá trị biểu thức; dùng tính chất giao hoán, kết hợp, phân phối.
- **VT:** quy tắc dấu ngoặc; tính nhanh.
- **V:** bài toán thực tế (giá cả, chiều dài, khối lượng) với số hữu tỉ.
- **TLTA:** Lesson 2, tr. 10–12. **Thuật ngữ:** operation, add, subtract, multiply, divide, brackets, commutative/associative/distributive property.

### Bài 3. Lũy thừa với số mũ tự nhiên của một số hữu tỉ — `g7-rational-03`
*Natural-Number Exponents with Rational Bases*
- **NB:** cơ số, số mũ; \(x^n\), \(x^0=1\).
- **TH:** tích, thương hai lũy thừa cùng cơ số; lũy thừa của lũy thừa.
- **VT:** tính, so sánh biểu thức lũy thừa; tìm \(x\) đơn giản.
- **V:** kí hiệu khoa học (khoảng cách thiên văn, kích thước vi khuẩn).
- **TLTA:** Lesson 3, tr. 13–14. **Thuật ngữ:** exponent, base, power, natural number, evaluate, scientific notation.

### Bài 4. Thứ tự thực hiện các phép tính. Quy tắc chuyển vế — `g7-rational-04`
*Order of Operations. Transposition*
- **NB:** thứ tự thực hiện phép tính; quy tắc chuyển vế.
- **TH:** tính giá trị biểu thức nhiều phép tính, có ngoặc.
- **VT:** tìm \(x\) bằng chuyển vế.
- **V:** bài toán thực tế dẫn đến tìm \(x\).
- **TLTA:** Lesson 4, tr. 15–17; Part 2 (tr. 135). **Thuật ngữ:** order of operations, isolate, sign, value, perform, transpose.

## CHƯƠNG II. SỐ THỰC
*Real Numbers* · TLTA tr. 19–26 (đáp án tr. 26) · Part 2: căn bậc hai số học (tr. 137) · Dự án *Traffic Safety Investigators* (tr. 163, công thức \(S=\sqrt{150d}\))

### Bài 5. Làm quen với số thập phân vô hạn tuần hoàn — `g7-real-01`
*Repeating Decimals*
- **NB:** số thập phân hữu hạn, vô hạn tuần hoàn; chu kì.
- **TH:** viết phân số dưới dạng số thập phân; nhận biết hữu hạn hay vô hạn tuần hoàn.
- **VT:** làm tròn theo độ chính xác cho trước (0,5; 0,05…).
- **V:** chia đều tiền, khối lượng; làm tròn trong thực tế.
- **TLTA:** Lesson 5, tr. 20–21. **Thuật ngữ:** terminating decimal, repeating decimal, period, convert, round, approximately, degree of accuracy.

### Bài 6. Số vô tỉ. Căn bậc hai số học — `g7-real-02`
*Irrational Numbers and Square Roots*
- **NB:** số vô tỉ; căn bậc hai số học \(\sqrt{a}\).
- **TH:** tính căn bậc hai của số chính phương; nhận biết số vô tỉ.
- **VT:** so sánh, ước lượng căn; dùng kết quả máy tính đã làm tròn.
- **V:** cạnh hình vuông biết diện tích; vận tốc xe từ vết phanh \(S=\sqrt{150d}\).
- **TLTA:** Lesson 6, tr. 22–23; Part 2 (tr. 137). **Thuật ngữ:** irrational number, non-repeating, non-terminating, principal square root, perfect square, calculator.

### Bài 7. Tập hợp các số thực — `g7-real-03`
*The Set of Real Numbers*
- **NB:** số thực, tập \(\mathbb{R}\); quan hệ \(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\).
- **TH:** số đối, giá trị tuyệt đối; so sánh số thực.
- **VT:** tính với giá trị tuyệt đối; tìm \(x\) với \(|x|=a\).
- **V:** khoảng cách trên trục số; sắp xếp số đo thực tế.
- **TLTA:** Lesson 7, tr. 24–25. **Thuật ngữ:** real number, opposite number, absolute value, distance, classify.

## CHƯƠNG III. GÓC VÀ ĐƯỜNG THẲNG SONG SONG
*Angles and Parallel Lines* · TLTA tr. 27–41 (đáp án tr. 41) · Part 2: hai góc đối đỉnh (tr. 138) · Dự án *Parallel-Line Certification Lab* (tr. 166)

### Bài 8. Góc ở vị trí đặc biệt. Tia phân giác của một góc — `g7-parallel-01`
*Special Angle Pairs and Angle Bisectors*
- **NB:** hai góc kề bù, hai góc đối đỉnh; tia phân giác.
- **TH:** tính góc kề bù, đối đỉnh.
- **VT:** tính góc khi biết tia phân giác; kết hợp nhiều góc.
- **V:** góc tạo bởi kéo, thanh chắn, đường giao nhau.
- **TLTA:** Lesson 8, tr. 28–30; Part 2 (tr. 138). **Thuật ngữ:** angle, vertex, ray, opposite rays, adjacent angles, supplementary angles, linear pair, vertical angles, angle bisector, perpendicular lines.

### Bài 9. Hai đường thẳng song song và dấu hiệu nhận biết — `g7-parallel-02`
*Parallel Lines and Proving Lines Parallel*
- **NB:** góc so le trong, đồng vị, trong cùng phía.
- **TH:** dấu hiệu nhận biết hai đường thẳng song song.
- **VT:** chứng tỏ hai đường thẳng song song từ số đo góc.
- **V:** kiểm tra kệ, đường ray, vạch kẻ song song (dự án *Certification Lab*).
- **TLTA:** Lesson 9, tr. 31–33. **Thuật ngữ:** parallel lines, transversal, corresponding angles, alternate interior angles, same-side interior angles.

### Bài 10. Tiên đề Euclid. Tính chất của hai đường thẳng song song — `g7-parallel-03`
*Euclid's Parallel Postulate*
- **NB:** tiên đề Euclid.
- **TH:** tính chất hai đường thẳng song song (góc so le, đồng vị bằng nhau).
- **VT:** tính góc; quan hệ vuông góc – song song.
- **V:** tính góc trong hình thực tế (cầu thang, mái nhà).
- **TLTA:** Lesson 10, tr. 34–37. **Thuật ngữ:** postulate, Euclid's parallel postulate, unique, intersect.

### Bài 11. Định lí và chứng minh định lí — `g7-parallel-04`
*Theorems and Proofs*
- **NB:** định lí, giả thiết, kết luận; dạng “nếu … thì …”.
- **TH:** viết giả thiết – kết luận bằng kí hiệu; phản ví dụ.
- **VT:** sắp xếp các bước chứng minh.
- **V:** chứng minh ngắn về góc và đường thẳng song song.
- **TLTA:** Lesson 11, tr. 38–40. **Thuật ngữ:** theorem, statement, hypothesis, conclusion, proof, prove, if-then statement, reasoning, counterexample.

## CHƯƠNG IV. TAM GIÁC BẰNG NHAU
*Congruent Triangles* · TLTA tr. 42–61 (đáp án tr. 60) · Part 2: tính chất đường trung trực (tr. 139) · Dự án *Designing a Triangular Structure* (tr. 170)

### Bài 12. Tổng các góc trong một tam giác — `g7-congruent-01`
*Angle Sum of a Triangle*
- **NB:** tổng ba góc bằng \(180^\circ\); tam giác nhọn, vuông, tù.
- **TH:** tính góc còn lại; hai góc nhọn của tam giác vuông phụ nhau.
- **VT:** góc ngoài bằng tổng hai góc trong không kề.
- **V:** góc trong khung, giàn mái tam giác.
- **TLTA:** Lesson 12, tr. 43–45. **Thuật ngữ:** triangle angle-sum theorem, interior angle, acute/obtuse/right triangle, complementary angles, exterior angle, remote interior angles.

### Bài 13. Hai tam giác bằng nhau. Trường hợp bằng nhau thứ nhất của tam giác — `g7-congruent-02`
*Congruent Triangles and the SSS Postulate*
- **NB:** định nghĩa hai tam giác bằng nhau; đỉnh, cạnh, góc tương ứng.
- **TH:** viết kí hiệu bằng nhau đúng thứ tự; trường hợp c.c.c.
- **VT:** chứng minh bằng nhau (c.c.c) rồi suy ra góc bằng nhau.
- **V:** độ cứng của giàn tam giác.
- **TLTA:** Lesson 13, tr. 46–49. **Thuật ngữ:** congruent, congruent triangles, corresponding vertices/sides/angles, common side, SSS postulate.

### Bài 14. Trường hợp bằng nhau thứ hai và thứ ba của tam giác — `g7-congruent-03`
*The SAS and ASA Postulates*
- **NB:** trường hợp c.g.c, g.c.g; góc xen giữa, cạnh xen giữa.
- **TH:** chọn trường hợp phù hợp.
- **VT:** chứng minh hai tam giác bằng nhau, suy ra cạnh/góc bằng nhau.
- **V:** đo khoảng cách không đến được (qua sông, ao).
- **TLTA:** Lesson 14, tr. 50–53. **Thuật ngữ:** included angle, included side, SAS postulate, ASA postulate, congruence statement.

### Bài 15. Các trường hợp bằng nhau của tam giác vuông — `g7-congruent-04`
*Congruence in Right Triangles*
- **NB:** hai cạnh góc vuông; cạnh góc vuông – góc nhọn kề; cạnh huyền – góc nhọn; cạnh huyền – cạnh góc vuông.
- **TH:** chọn trường hợp phù hợp.
- **VT:** chứng minh, suy ra đoạn thẳng bằng nhau.
- **V:** thang dựa tường, cột chống.
- **TLTA:** Lesson 15, tr. 54–56. **Thuật ngữ:** leg, hypotenuse, LL, LA, HA, HL.

### Bài 16. Tam giác cân. Đường trung trực của đoạn thẳng — `g7-congruent-05`
*Isosceles Triangles and Perpendicular Bisectors*
- **NB:** tam giác cân, tam giác đều; đường trung trực.
- **TH:** hai góc ở đáy bằng nhau; tính góc.
- **VT:** tính chất điểm nằm trên đường trung trực.
- **V:** chọn vị trí cách đều hai điểm (trạm nước, cột điện).
- **TLTA:** Lesson 16, tr. 57–59; Part 2 (tr. 139). **Thuật ngữ:** isosceles triangle, leg, base, vertex angle, base angle, equilateral triangle, perpendicular bisector, midpoint, equidistant.

## CHƯƠNG V. THU THẬP VÀ BIỂU DIỄN DỮ LIỆU
*Collecting and Representing Data* · TLTA tr. 62–72 (đáp án tr. 72) · Part 2: dữ liệu là số – không là số (tr. 142) · Dự án *Tell the Story behind the Data* (tr. 174)

### Bài 17. Thu thập và phân loại dữ liệu — `g7-data-01`
*Data Collection and Classification*
- **NB:** dữ liệu là số, không là số; dữ liệu định tính, định lượng.
- **TH:** phương pháp thu thập (quan sát, phỏng vấn, phiếu hỏi).
- **VT:** tính đại diện của dữ liệu; phát hiện dữ liệu không hợp lí.
- **V:** thiết kế phiếu khảo sát lớp học.
- **TLTA:** Lesson 17, tr. 63–64; Part 2 (tr. 142). **Thuật ngữ:** collect data, classify, numerical/quantitative data, non-numerical/qualitative data, survey, questionnaire, representative.

### Bài 18. Biểu đồ hình quạt tròn — `g7-data-02`
*Pie Charts*
- **NB:** đọc biểu đồ hình quạt tròn.
- **TH:** tính số lượng từ tỉ lệ phần trăm.
- **VT:** hoàn thiện bảng, biểu đồ; so sánh các phần.
- **V:** chi tiêu gia đình, phân loại rác.
- **TLTA:** Lesson 18, tr. 65–67. **Thuật ngữ:** pie chart, sector, percentage, statistical table, represent.
- **Hình:** biểu đồ hình quạt tròn.

### Bài 19. Biểu đồ đoạn thẳng — `g7-data-03`
*Line Graphs*
- **NB:** đọc biểu đồ đoạn thẳng.
- **TH:** tìm giá trị lớn nhất, nhỏ nhất, xu hướng.
- **VT:** tính mức tăng, giảm; vẽ từ bảng.
- **V:** nhiệt độ, lượng mưa, doanh thu theo tháng.
- **TLTA:** Lesson 19, tr. 68–71. **Thuật ngữ:** line graph, horizontal axis, vertical axis, trend, increase, decrease.
- **Hình:** biểu đồ đoạn thẳng.

## CHƯƠNG VI. TỈ LỆ THỨC VÀ ĐẠI LƯỢNG TỈ LỆ
*Proportion and Proportional Quantities* · TLTA tr. 73–82 (đáp án tr. 82) · Part 2: đại lượng tỉ lệ thuận (tr. 144) · Dự án *From Ratios to Reality* (tr. 177)

### Bài 20. Tỉ lệ thức — `g7-proportion-01`
*Proportions*
- **NB:** tỉ lệ thức; ngoại tỉ, trung tỉ.
- **TH:** tính chất \(ad=bc\); lập tỉ lệ thức từ đẳng thức tích.
- **VT:** tìm số hạng chưa biết.
- **V:** pha nước chanh, bản đồ, công thức nấu ăn.
- **TLTA:** Lesson 20, tr. 74–75. **Thuật ngữ:** ratio, proportion, equivalent, cross product, properties of proportions.

### Bài 21. Tính chất của dãy tỉ số bằng nhau — `g7-proportion-02`
*Sequences of Equivalent Ratios*
- **NB:** tính chất dãy tỉ số bằng nhau.
- **TH:** tìm hai số biết tổng/hiệu và tỉ số.
- **VT:** chia theo tỉ lệ ba phần; “tỉ lệ với”.
- **V:** chia tiền thưởng, số cây theo số học sinh.
- **TLTA:** Lesson 21, tr. 76–77. **Thuật ngữ:** sequence of equivalent ratios, proportional to, respectively.

### Bài 22. Đại lượng tỉ lệ thuận — `g7-proportion-03`
*Direct Proportions*
- **NB:** \(y=kx\); hệ số tỉ lệ.
- **TH:** tìm hệ số, tính giá trị tương ứng; bảng giá trị.
- **VT:** bài toán tỉ lệ thuận; chia theo tỉ lệ thuận.
- **V:** giá tiền – số lượng, quãng đường – thời gian.
- **TLTA:** Lesson 22, tr. 78–79; Part 2 (tr. 144). **Thuật ngữ:** direct proportion, quantity, constant of proportionality, corresponding.

### Bài 23. Đại lượng tỉ lệ nghịch — `g7-proportion-04`
*Inverse Proportions*
- **NB:** \(y=\dfrac{a}{x}\); \(xy=a\).
- **TH:** tìm hệ số, tính giá trị tương ứng.
- **VT:** bài toán tỉ lệ nghịch (số người – thời gian).
- **V:** chia theo tỉ lệ nghịch; vận tốc – thời gian.
- **TLTA:** Lesson 23, tr. 80–81. **Thuật ngữ:** inverse proportion, constant, double, halve.

## CHƯƠNG VII. BIỂU THỨC ĐẠI SỐ VÀ ĐA THỨC MỘT BIẾN
*Algebraic Expressions and Polynomials in One Variable* · TLTA tr. 83–103 (không có đáp án)

### Bài 24. Biểu thức đại số — `g7-polynomials-01`
*Algebraic Expressions*
- **NB:** biểu thức số, biểu thức đại số, biến.
- **TH:** viết biểu thức từ lời; tính giá trị.
- **VT:** biểu thức chu vi, diện tích (hình chữ nhật, hình thang).
- **V:** tiền điện, tiền taxi theo công thức.
- **TLTA:** Lesson 24, tr. 84–87. **Thuật ngữ:** expression, numerical expression, algebraic expression, variable, value of an expression, substitute, evaluate.

### Bài 25. Đa thức một biến — `g7-polynomials-02`
*Polynomials in One Variable*
- **NB:** đơn thức, đa thức một biến; bậc, hệ số cao nhất, hệ số tự do.
- **TH:** thu gọn, sắp xếp; tính giá trị.
- **VT:** nghiệm của đa thức (kiểm tra; tìm nghiệm đa thức bậc nhất).
- **V:** đa thức biểu diễn diện tích, quãng đường.
- **TLTA:** Lesson 25, tr. 88–91. **Thuật ngữ:** monomial, polynomial in one variable, zero polynomial, like terms, coefficient, degree, leading coefficient, constant term, root.

### Bài 26. Phép cộng và phép trừ đa thức một biến — `g7-polynomials-03`
*Adding and Subtracting Polynomials in One Variable*
- **NB:** cộng, trừ theo hàng ngang và theo cột.
- **TH:** tính \(P+Q\), \(P-Q\).
- **VT:** tìm đa thức thỏa đẳng thức.
- **V:** tổng chi phí, chu vi, diện tích phần còn lại.
- **TLTA:** Lesson 26, tr. 92–95. **Thuật ngữ:** sum, difference, remove the brackets, group like terms, set out in columns, missing term.

### Bài 27. Phép nhân đa thức một biến — `g7-polynomials-04`
*Multiplying Polynomials in One Variable*
- **NB:** nhân đơn thức với đa thức.
- **TH:** nhân đa thức với đa thức.
- **VT:** rút gọn, tính giá trị biểu thức.
- **V:** diện tích, thể tích hộp chữ nhật theo \(x\).
- **TLTA:** Lesson 27, tr. 96–99. **Thuật ngữ:** product, multiply, factor, expand, distributive property, add the exponents.

### Bài 28. Phép chia đa thức một biến — `g7-polynomials-05`
*Dividing Polynomials in One Variable*
- **NB:** chia đơn thức cho đơn thức; chia hết.
- **TH:** chia đa thức cho đơn thức.
- **VT:** chia đa thức cho đa thức (đặt tính), phép chia có dư.
- **V:** tìm kích thước khi biết diện tích, chiều dài.
- **TLTA:** Lesson 28, tr. 100–103. **Thuật ngữ:** dividend, divisor, quotient, remainder, exact division, long division, divisible by.

## CHƯƠNG VIII. LÀM QUEN VỚI BIẾN CỐ VÀ XÁC SUẤT CỦA BIẾN CỐ
*Getting to Know Events and Probability of an Event* · TLTA tr. 104–109 · Part 3: giáo án Bài 29 (tr. 154) · Dự án *Is This Game Really Fair?* (tr. 180)

### Bài 29. Làm quen với biến cố — `g7-probability-01`
*Getting to Know Events*
- **NB:** biến cố chắc chắn, không thể, ngẫu nhiên.
- **TH:** phân loại biến cố trong trò chơi.
- **VT:** nêu kết quả làm biến cố xảy ra.
- **V:** xét tính công bằng của trò chơi.
- **TLTA:** Lesson 29, tr. 105–107; Part 3 (tr. 154). **Thuật ngữ:** event, random event, certain event, impossible event, outcome, roll a die, draw a card.

### Bài 30. Làm quen với xác suất của biến cố — `g7-probability-02`
*Getting to Know the Probability of an Event*
- **NB:** xác suất biến cố chắc chắn là 1, không thể là 0.
- **TH:** xác suất các kết quả đồng khả năng.
- **VT:** tính xác suất đơn giản (xúc xắc, đồng xu, thẻ, bóng).
- **V:** so sánh khả năng; trò chơi công bằng.
- **TLTA:** Lesson 30, tr. 108–109. **Thuật ngữ:** probability, likelihood, equally likely, fair coin, fair die.

## CHƯƠNG IX. QUAN HỆ GIỮA CÁC YẾU TỐ TRONG MỘT TAM GIÁC
*Relationships among the Elements of a Triangle* · TLTA tr. 110–126

### Bài 31. Quan hệ giữa góc và cạnh đối diện trong một tam giác — `g7-triangles-01`
*Angles and Opposite Sides in a Triangle*
- **NB:** góc đối diện cạnh lớn hơn là góc lớn hơn (và ngược lại).
- **TH:** so sánh góc khi biết cạnh, so sánh cạnh khi biết góc.
- **VT:** cạnh lớn nhất trong tam giác vuông, tù.
- **V:** chọn đường đi, so sánh khoảng cách.
- **TLTA:** Lesson 31, tr. 111–113. **Thuật ngữ:** opposite side, opposite angle, greater angle, longer side, compare, order.

### Bài 32. Quan hệ giữa đường vuông góc và đường xiên — `g7-triangles-02`
*Perpendicular and Oblique Segments*
- **NB:** đường vuông góc, đường xiên, chân đường vuông góc; khoảng cách từ điểm đến đường thẳng.
- **TH:** đường vuông góc ngắn nhất.
- **VT:** so sánh các đường xiên.
- **V:** đường ngắn nhất từ nhà ra bờ sông, ra đường.
- **TLTA:** Lesson 32, tr. 114–116. **Thuật ngữ:** perpendicular segment, oblique segment, foot of the perpendicular, distance from a point to a line, shortest distance.

### Bài 33. Quan hệ giữa ba cạnh của một tam giác — `g7-triangles-03`
*Relationships among the Three Sides of a Triangle*
- **NB:** bất đẳng thức tam giác.
- **TH:** kiểm tra ba độ dài có lập thành tam giác.
- **VT:** tìm khoảng giá trị của cạnh thứ ba; tam giác cân biết hai cạnh.
- **V:** đặt trạm phát sóng, khoảng cách giữa các địa điểm.
- **TLTA:** Lesson 33, tr. 117–119. **Thuật ngữ:** triangle inequality, possible triangle, longest side, perimeter, range of values.

### Bài 34. Sự đồng quy của ba đường trung tuyến, ba đường phân giác trong một tam giác — `g7-triangles-04`
*Concurrency of Medians and Angle Bisectors*
- **NB:** đường trung tuyến, trọng tâm; đường phân giác.
- **TH:** \(AG=\dfrac{2}{3}AM\); giao điểm ba đường phân giác cách đều ba cạnh.
- **VT:** tính độ dài trên trung tuyến; tính góc với phân giác.
- **V:** điểm cân bằng của tấm bìa tam giác; vị trí cách đều ba con đường.
- **TLTA:** Lesson 34, tr. 120–122. **Thuật ngữ:** median, centroid, concurrent, point of concurrency, angle bisector, incenter, equidistant.

### Bài 35. Sự đồng quy của ba đường trung trực, ba đường cao trong một tam giác — `g7-triangles-05`
*Concurrency of Perpendicular Bisectors and Altitudes*
- **NB:** đường trung trực, đường cao; giao điểm.
- **TH:** giao điểm ba đường trung trực cách đều ba đỉnh; trực tâm.
- **VT:** vị trí các điểm đặc biệt trong tam giác nhọn, vuông, tù.
- **V:** đặt giếng nước cách đều ba nhà.
- **TLTA:** Lesson 35, tr. 123–126. **Thuật ngữ:** perpendicular bisector, circumcenter, circumcircle, altitude, orthocenter.

## CHƯƠNG X. MỘT SỐ HÌNH KHỐI TRONG THỰC TIỄN
*Solid Shapes in Everyday Life* · TLTA tr. 127–133 (đáp án tr. 133) · Dự án *Smart Packaging – Designing with 3D Shapes* (tr. 183)

### Bài 36. Hình hộp chữ nhật và hình lập phương — `g7-solids-01`
*Cuboids and Cubes*
- **NB:** đỉnh, cạnh, mặt, đường chéo.
- **TH:** diện tích xung quanh, thể tích.
- **VT:** diện tích toàn phần; tìm một kích thước.
- **V:** sơn phòng, bể nước, hộp quà (dự án *Smart Packaging*).
- **TLTA:** Lesson 36, tr. 128–130. **Thuật ngữ:** cuboid, cube, face, vertex, edge, diagonal, net, lateral area, volume.
- **Hình:** hình hộp, hình lập phương (nét khuất đứt).

### Bài 37. Hình lăng trụ đứng tam giác, hình lăng trụ đứng tứ giác — `g7-solids-02`
*Right Triangular and Quadrilateral Prisms*
- **NB:** đáy, mặt bên, cạnh bên, chiều cao.
- **TH:** \(S_{xq}=C\cdot h\), \(V=S\cdot h\).
- **VT:** lăng trụ có đáy là tam giác vuông, hình thang.
- **V:** lều, máng nước, khối bê tông.
- **TLTA:** Lesson 37, tr. 131–132. **Thuật ngữ:** prism, right prism, right triangular prism, right quadrilateral prism, base, lateral face, lateral edge, height, perimeter of the base, area of the base.
- **Hình:** lăng trụ đứng tam giác, tứ giác.

---

## Kết quả soạn Bài 1–7 (03/12/2026) – Chương I–II

| Bài | Mã bài | Trang | Hình | Kiểm thử |
|---|---|---|---|---|
| 1 | `g7-rational-01` | `lessons/grade7/rational-numbers/set-of-rational-numbers.html` | trục số biểu diễn \(\frac43\), \(-\frac23\) | đạt |
| 2 | `g7-rational-02` | `.../operations.html` | – | đạt |
| 3 | `g7-rational-03` | `.../powers.html` | – | đạt |
| 4 | `g7-rational-04` | `.../order-of-operations.html` | – | đạt |
| 5 | `g7-real-01` | `lessons/grade7/real-numbers/repeating-decimals.html` | – | đạt |
| 6 | `g7-real-02` | `.../irrational-numbers.html` | – | đạt |
| 7 | `g7-real-03` | `.../set-of-real-numbers.html` | trục số có \(\pm 2{,}5\), \(\sqrt2\) | đạt |

- Mỗi bài 5 ví dụ, tự luyện 19 câu mỗi mức; không lẫn ngôn ngữ giữa các mức; công thức chia dòng được trên điện thoại.
- Đã đọc lại câu tự luyện; sửa: dấu của số âm trong đề tìm \(x\), ngoặc cho cơ số là phân số, đáp án dạng thập phân khi đề toàn số thập phân, đề chu kì quá dài.
- Tiền tệ: đồng (VND); tên người không dấu. Thứ tự bài: `lessonOrder` 10–70, `lessonNo` 1–7.

## Kết quả soạn Bài 8–16 (03/12/2026) – Chương III–IV

| Bài | Mã bài | Trang | Hình | Kiểm thử |
|---|---|---|---|---|
| 8 | `g7-parallel-01` | `lessons/grade7/angles-parallel-lines/special-angles.html` | hai đường thẳng cắt nhau; tia phân giác | đạt |
| 9 | `g7-parallel-02` | `.../parallel-lines.html` | cát tuyến cắt hai đường thẳng, các góc \(A_1, B_1, B_2, B_3\) | đạt |
| 10 | `g7-parallel-03` | `.../euclid-postulate.html` | hai đường thẳng song song, góc \(68^\circ\), \(112^\circ\) | đạt |
| 11 | `g7-parallel-04` | `.../theorems-proofs.html` | – | đạt |
| 12 | `g7-congruent-01` | `lessons/grade7/congruent-triangles/angle-sum.html` | tam giác và góc ngoài | đạt |
| 13 | `g7-congruent-02` | `.../congruent-sss.html` | hai tam giác bằng nhau | đạt |
| 14 | `g7-congruent-03` | `.../sas-asa.html` | c.g.c (tô hai cạnh, đánh dấu góc xen giữa) | đạt |
| 15 | `g7-congruent-04` | `.../right-triangles.html` | tam giác cân với đường cao \(AH\) | đạt |
| 16 | `g7-congruent-05` | `.../isosceles-perpendicular-bisector.html` | tam giác cân; đường trung trực | đạt |

- Q3, Q4 đang theo đề xuất: Mức 1 c.c.c, c.g.c, g.c.g và dấu “=”; Mức 2–3 SSS, SAS, ASA (tam giác vuông LL, LA, HA, HL) và dấu \(\cong\).
- Câu hỏi hình học chủ yếu mô tả bằng lời (không kèm hình) để học sinh tự vẽ; hình vẽ ở phần lý thuyết.
- Thứ tự bài: `lessonOrder` 80–160, `lessonNo` 8–16.

## Kết quả soạn Bài 17–23 (03/12/2026) – Chương V–VI

| Bài | Mã bài | Trang | Hình | Kiểm thử |
|---|---|---|---|---|
| 17 | `g7-data-01` | `lessons/grade7/data/data-collection.html` | bảng số liệu (vật nuôi, chiều cao) | đạt |
| 18 | `g7-data-02` | `.../pie-charts.html` | 3 biểu đồ hình quạt tròn; bảng thư viện | đạt |
| 19 | `g7-data-03` | `.../line-graphs.html` | 3 biểu đồ đoạn thẳng (nhiệt độ Hà Nội, số sách, ô tô đồ chơi) | đạt |
| 20 | `g7-proportion-01` | `lessons/grade7/proportions/proportions.html` | – | đạt |
| 21 | `g7-proportion-02` | `.../equivalent-ratios.html` | – | đạt |
| 22 | `g7-proportion-03` | `.../direct-proportion.html` | bảng giá trị | đạt |
| 23 | `g7-proportion-04` | `.../inverse-proportion.html` | bảng giá trị | đạt |

- Bộ sinh câu hỏi `tools/sp_g7c.py`; câu hỏi biểu đồ có hình riêng cho từng đề (bản nhãn Anh/Việt).
- Ví dụ bám TLTA: 200 học sinh – xe đạp 20%; thư viện 400 cuốn; lỗi tổng 115%; nhiệt độ Hà Nội 25–33 °C; \(\dfrac{x}{4}=\dfrac{y}{7}\), \(x+y=44\); 120 km bằng \(\dfrac{3}{8}\) quãng đường; 12 người × 5 giờ; trại hè 40 học sinh × 18 ngày.
- Rà soát kỹ hơn: số liệu thực tế (giá gạo, quãng đường, nhiệt độ tăng rồi giảm trong ngày), phương án nhiễu là các lỗi hay gặp (nhầm tỉ lệ thuận/nghịch, nhầm tỉ lệ với số lượng, cộng thay vì nhân), mỗi ví dụ có lệnh kiểm tra số liệu.
- Thứ tự bài: `lessonOrder` 170–230, `lessonNo` 17–23.

## Kết quả soạn Bài 24–37 (03/12/2026) – Chương VII–X

| Bài | Mã bài | Trang | Hình | Kiểm thử |
|---|---|---|---|---|
| 24 | `g7-polynomials-01` | `lessons/grade7/polynomials/algebraic-expressions.html` | – | đạt |
| 25 | `g7-polynomials-02` | `.../polynomials-one-variable.html` | – | đạt |
| 26 | `g7-polynomials-03` | `.../add-subtract.html` | đặt tính theo cột | đạt |
| 27 | `g7-polynomials-04` | `.../multiplication.html` | – | đạt |
| 28 | `g7-polynomials-05` | `.../division.html` | các bước đặt tính chia | đạt |
| 29 | `g7-probability-01` | `lessons/grade7/probability/events.html` | – | đạt |
| 30 | `g7-probability-02` | `.../probability.html` | – | đạt |
| 31 | `g7-triangles-01` | `lessons/grade7/triangles/angles-opposite-sides.html` | tam giác \(AB\lt AC\lt BC\) | đạt |
| 32 | `g7-triangles-02` | `.../perpendicular-oblique.html` | đường vuông góc, đường xiên | đạt |
| 33 | `g7-triangles-03` | `.../triangle-inequality.html` | tam giác cạnh \(a, b, c\) | đạt |
| 34 | `g7-triangles-04` | `.../medians-bisectors.html` | trọng tâm; giao điểm ba đường phân giác | đạt |
| 35 | `g7-triangles-05` | `.../perpendicular-bisectors-altitudes.html` | ba đường trung trực và đường tròn qua ba đỉnh; trực tâm | đạt |
| 36 | `g7-solids-01` | `lessons/grade7/solids/cuboids-cubes.html` | hình hộp chữ nhật, hình lập phương | đạt |
| 37 | `g7-solids-02` | `.../right-prisms.html` | lăng trụ đứng tam giác, lăng trụ đứng tứ giác đáy hình thang | đạt |

- Bộ sinh câu hỏi: `tools/sp_g7d.py` (Ch. VII, đa thức dạng dict {số mũ: hệ số}), `tools/sp_g7e.py` (Ch. VIII), `tools/sp_g7f.py` (Ch. IX), `tools/sp_g7g.py` (Ch. X).
- Chương VII: phép chia ghi “:” ở Mức 1, “÷” ở Mức 2–3; phương án nhiễu là lỗi hay gặp (chỉ đổi dấu hạng tử đầu khi trừ, nhân số mũ, bỏ sót tích chéo, quên ngoặc khi thay số âm).
- Chương VIII theo đúng phạm vi lớp 7: xác suất 0, 1 và \(\dfrac{1}{k}\) cho \(k\) biến cố đồng khả năng (chưa dùng công thức số kết quả thuận lợi/tổng số kết quả của lớp 8).
- Chương IX, X không dùng định lí Pythagore (học ở lớp 8), dù TLTA có nhắc ở Bài 32, 35.
- Thứ tự bài: `lessonOrder` 240–370, `lessonNo` 24–37.
