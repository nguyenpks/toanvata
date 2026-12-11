# Cập nhật máy chủ tài khoản: thêm giáo viên, giao bài, bảng điểm

Máy chủ của website là dự án Apps Script **"MathBridge Tai khoan"**, gắn với bảng tính **"MathBridge – Tài khoản và tiến độ học sinh"**. Mã mới nằm trong tệp `server/apps-script/Code.gs`. Mã này dùng được với dữ liệu cũ: học sinh đang đăng nhập không bị đăng xuất, tiến độ học giữ nguyên.

## Các bước (khoảng 5 phút)

1. Mở https://script.google.com và chọn dự án **MathBridge Tai khoan**.
   Trên điện thoại: mở bằng Chrome, bấm ⋮ rồi chọn **Trang web cho máy tính**.
2. Bấm tệp **Code.gs** ở cột trái. Chọn hết nội dung (Ctrl+A) rồi xoá.
3. Mở tệp `Code.gs` mới, chép toàn bộ nội dung và dán vào. Bấm **Lưu** (biểu tượng đĩa mềm).
4. Ở ô chọn hàm trên thanh công cụ, chọn **nangCap** rồi bấm **Chạy**.
   Trang GiaoVien và GiaoBai đã được tạo sẵn, nên bước này chỉ để kiểm tra. Nếu Google hỏi quyền, bấm **Cho phép**.
5. Bấm **Triển khai**, chọn **Quản lý các lần triển khai**, rồi bấm biểu tượng ✏️ (Chỉnh sửa) ở bản đang chạy.
   Ở ô **Phiên bản**, chọn **Phiên bản mới**, rồi bấm **Triển khai**.
   - Phải **sửa bản triển khai cũ**, không tạo bản mới. Làm vậy thì địa chỉ `…/exec` giữ nguyên và website không phải sửa gì.

## Thêm giáo viên

Nhập giáo viên vào trang **GiaoVien** của bảng tính, mỗi giáo viên một dòng:

| STT | Họ và tên | Tên đăng nhập | Mật khẩu | Các lớp | Trạng thái |
|---|---|---|---|---|---|
| 2 | Trần Thị B | gvB | 6 số tuỳ ý | 10A1, 11B1 | Hoạt động |

- **Các lớp**: các lớp cách nhau bằng dấu phẩy, viết đúng như cột Lớp ở trang HocSinh.
  Ghi **Tất cả** nếu là tài khoản quản trị được xem mọi lớp.
- Giáo viên đăng nhập trên website ở cùng ô đăng nhập với học sinh. Đăng nhập xong sẽ vào thẳng trang **Giáo viên**.
- Sau khi giáo viên đổi mật khẩu trên website, ô Mật khẩu chỉ còn dạng mã hoá (`sha256$…`). Đây là điều bình thường.

## Giáo viên làm được gì

- **Lớp của tôi**: xem danh sách học sinh, số bài đã hoàn thành, điểm trung bình luyện tập và lần học gần nhất của từng em.
  Có nút **Cấp lại mật khẩu** khi học sinh quên.
- **Giao bài mới**: chọn lớp, loại bài, các bài học (tối đa 10), hạn nộp và lời dặn. Có ba loại bài:
  - **Kiểm tra qua bài**: lấy điểm cao nhất của bài kiểm tra 20 câu; đạt từ 90%.
  - **Luyện tập**: lấy điểm phần Luyện tập trong bài.
  - **Học bài**: tính xong khi bài học được ghi hoàn thành.
- **Bảng điểm**: điểm thang 10 và %, số lượt làm, trạng thái (Chưa làm / Đang làm / Đã xong / Nộp muộn), phân bố điểm.
  Có nút **Tải bảng điểm (Excel)**.
- Học sinh thấy khung **Bài được giao** ở trang chủ, ở trang Tổng quan học tập và ở đầu bài học được giao.

## Phân quyền

Ở mọi yêu cầu, máy chủ đều kiểm tra cột **Các lớp** của giáo viên. Giáo viên chỉ xem được học sinh, điểm và bài giao của các lớp mình phụ trách, kể cả khi cố ý gửi yêu cầu với tên lớp khác. Chỉ người giao bài, hoặc tài khoản "Tất cả", mới xoá được lần giao bài đó.

## Kiểm thử không cần Google

Lệnh `node tests/apps-script-sim.js 8799` chạy chính tệp `Code.gs` với bảng tính giả (dữ liệu giả).

## Đề kiểm tra theo bài (bản 10/12/2026 tối)

- Ngân hàng đề **có đáp án** nằm trong thư mục Drive **"Ngân hàng đề kiểm tra – Toán và Tiếng Anh (KHÔNG CHIA SẺ)"**, mỗi bài một tệp `<mã bài>.json`. Các tệp này sinh bằng `python tools/exam/build.py` và **không đưa lên GitHub** (thư mục `exam-bank/` đã có trong `.gitignore`).
- Website chỉ nhận đề **không kèm đáp án**. Máy chủ chấm bài, ghi kết quả vào trang **BaiThi**, mỗi học sinh làm đúng một lần.
- Sau khi dán mã mới, cần chạy hàm **kiemTraNganHang** một lần để cấp quyền đọc Drive (bấm Cho phép), rồi triển khai **phiên bản mới**.
- Cấu trúc đề: Phần I gồm 12 câu (3 điểm), Phần II gồm 4 câu đúng/sai (4 điểm), Phần III gồm 6 câu trả lời ngắn (3 điểm). Tỉ lệ mức độ: Nhận biết 40%, Thông hiểu 40%, Vận dụng 20%. Đạt từ 7 điểm.
- Đáp án và lời giải chỉ hiện cho học sinh sau hạn nộp. Giáo viên xem được ngay qua nút "Xem bài" và "xem đề mẫu".

## Đề kiểm tra Toán 10 (bản 11/12/2026)

- Dựng từ ngân hàng câu hỏi Toán 10 HK1, HK2 của giáo viên (tệp gốc để ở `exam-bank/src/`, không đưa lên GitHub) bằng `python tools/exam/build.py 30 g10`.
- Có đề cho 25 bài: Bài 1–6, 10–27 và bài Đếm bằng biểu đồ Venn. Chưa có đề cho Bài 7–9 (vectơ không dùng tọa độ) và bài Làm quen với đại số, vì ngân hàng chưa có câu phù hợp.
- Ô thiếu câu trong ngân hàng được bù bằng hàm sinh trong `tools/exam/g10x.py`. Phần lớn là các câu đúng/sai của bài không có câu đúng/sai trong ngân hàng.
- Tải các tệp `exam-bank/g10-*.json` lên cùng thư mục Drive với ngân hàng đề lớp 12. Không cần sửa mã máy chủ.

## Đề kiểm tra Toán 11 học kì 1 (bản 11/12/2026)

- Bộ sinh câu theo đề cương ôn tập HK1 (17 chủ đề), dựng bằng `python tools/exam/build.py 30 g11`:
  - `tools/exam/g11.py`: Chương I – Hàm số lượng giác và phương trình lượng giác (Bài 1–4).
  - `tools/exam/g11b.py`: Chương II – Dãy số, cấp số cộng, cấp số nhân; Chương III – Mẫu số liệu ghép nhóm (Bài 5–9).
  - `tools/exam/g11c.py`: Chương IV – Quan hệ song song trong không gian (Bài 10–14).
  - `tools/exam/g11d.py`: Chương V – Giới hạn, hàm số liên tục (Bài 15–17).
- Câu do máy tự sinh (không chép câu của đề cương); mỗi ô có khoảng 30 biến thể, đáp án tính lại bằng máy.
- Tải các tệp `exam-bank/g11-*.json` lên cùng thư mục Drive với ngân hàng đề lớp 12. Không cần sửa mã máy chủ.

## Đề kiểm tra Toán 11 học kì 2 (bản 11/12/2026)

- 16 bài theo SGK Kết nối tri thức, dựng chung lệnh `python tools/exam/build.py 30 g11`:
  - `tools/exam/g11e.py`: Chương VI – Lũy thừa, lôgarit, hàm số mũ và lôgarit, phương trình và bất phương trình mũ, lôgarit (Bài 18–21).
  - `tools/exam/g11f.py`: Chương VII – Quan hệ vuông góc: hai đường thẳng vuông góc, đường thẳng vuông góc với mặt phẳng, góc, hai mặt phẳng vuông góc, khoảng cách, thể tích (Bài 22–27).
  - `tools/exam/g11g.py`: Chương VIII – Biến cố hợp, giao, độc lập; công thức cộng, công thức nhân xác suất (Bài 28–30) và Chương IX – Đạo hàm, quy tắc tính đạo hàm, đạo hàm cấp hai (Bài 31–33).
- Câu do máy tự sinh số liệu; mỗi ô khoảng 30 biến thể. Tải các tệp `exam-bank/g11-exp-*`, `g11-perp-*`, `g11-prob-*`, `g11-deriv-*` lên thư mục Drive ngân hàng đề.

## Chọn số câu của đề kiểm tra (bản 11/12/2026)

Khi giao "Đề kiểm tra", giáo viên chọn một trong 4 phương án (tổng 10 điểm):

| Phương án | Cấu trúc | Phần I | Phần II | Phần III |
|---|---|---|---|---|
| 22 câu | 12 – 4 – 6 | 0,25 đ/câu (3 đ) | 1 đ/câu (4 đ) | 0,5 đ/câu (3 đ) |
| 11 câu | 6 – 2 – 3 | 0,5 đ/câu (3 đ) | 2 đ/câu (4 đ) | 1 đ/câu (3 đ) |
| 19 câu | 12 – 4 – 3 | 0,25 đ/câu (3 đ) | 1 đ/câu (4 đ) | 1 đ/câu (3 đ) |
| 17 câu | 14 – 3 – 0 | 0,5 đ/câu (7 đ) | 1 đ/câu (3 đ) | – |

- Phần II chấm theo số ý đúng: 1 ý 10%, 2 ý 25%, 3 ý 50%, 4 ý 100% điểm của câu.
- Giữ cân đối mức độ: Phần I khoảng 2 câu nhận biết : 1 câu thông hiểu; Phần III luôn có câu vận dụng. Đề 17 câu lấy thêm 2 câu thông hiểu (cùng dạng, khác số liệu).
- Cần cập nhật mã máy chủ: dán `Code.gs` mới vào Apps Script, chạy `nangCap` một lần (thêm cột "Phương án đề" ở trang GiaoBai), rồi Triển khai → Quản lý bản triển khai → sửa → Phiên bản mới. Các đề đã giao trước đó vẫn là 22 câu.
