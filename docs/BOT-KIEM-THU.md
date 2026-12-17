# Module kiểm thử đăng nhập và hoạt động người dùng (bot)

Cập nhật 17/12/2026. Trang: **Giáo viên → Quản lý tài khoản → 🤖 Kiểm thử đăng nhập và hoạt động (bot)** (`#/teacher/bots`). Chỉ tài khoản quản trị (giáo viên "Tất cả") mở được.

## 1. Bot là gì, tách khỏi dữ liệu thật thế nào

| Thành phần | Quy ước |
|---|---|
| Tài khoản thử nghiệm | `is_test_account = 1`; tên đăng nhập `bot_hs_001…`, `bot_gv_001…`; lớp `10BOT`, `11BOT`, `12BOT` |
| Hoạt động mô phỏng | `acts.src = 'bot'`, `exams.src = 'bot'` |
| Đề kiểm tra thử nghiệm | tự tạo cho lớp `…BOT` từ ngân hàng đề của khối, hạn nộp 7 ngày |
| Mật khẩu bot | sinh ngẫu nhiên mỗi lần "Chuẩn bị tài khoản", chỉ trả về một lần cho trang quản trị (bộ nhớ trình duyệt), máy chủ lưu dạng băm SHA-256 có muối |
| Lịch sử chạy | bảng `bot_runs` (tóm tắt mỗi lần chạy) |

Không cộng vào dữ liệu thật: lượt đăng nhập và lượt truy cập; thống kê ở trang quản trị; danh sách lớp, giáo viên ở trang Quản lý tài khoản; trang giáo viên; xếp hạng lớp thật. Máy chủ chặn tạo tài khoản thật tên `bot_…` hoặc lớp `…BOT`. Giáo viên bot chỉ thấy lớp `…BOT`, không có quyền quản trị.

## 2. Kịch bản

- **Học sinh:** (đăng nhập sai cố ý, nếu bật) → đăng nhập → xem danh mục bài học (`lessons.json`) → xem nội dung lý thuyết (trang bài) → làm bài tập mẫu (gửi kết quả luyện tập) → nộp bài (lần đầu: làm và nộp đề kiểm tra thử nghiệm; các lần sau: nộp Kiểm tra qua bài) → đăng xuất.
- **Giáo viên:** đăng nhập → tổng quan → danh sách lớp thử nghiệm → bảng điểm đề thử nghiệm → đăng xuất.
- Đăng xuất trên website chỉ xoá phiên ở máy, không gọi máy chủ (bot ghi nhận bước này với thời gian 0 ms).

## 3. An toàn

| Lớp bảo vệ | Mức |
|---|---|
| Quyền | chỉ quản trị; mọi chức năng `bot_*` kiểm tra quyền trên máy chủ |
| Máy chủ chính | phải đánh dấu xác nhận; tối đa 20 bot đồng thời, 10 yêu cầu/giây, 1.000 lượt/lần, 200 học sinh + 5 giáo viên bot |
| Máy chủ thử nghiệm riêng | tối đa 100 bot đồng thời, 20 yêu cầu/giây, 5.000 lượt; phải đăng nhập quản trị của máy chủ đó |
| Giới hạn tốc độ phía máy chủ | 30 yêu cầu/giây cho tài khoản `bot_…` (mỗi phiên bản máy chủ); vượt thì trả mã 429 và trang tự dừng |
| Tự dừng | tỉ lệ lỗi trên 40 yêu cầu gần nhất vượt ngưỡng (mặc định 20%); thời gian phản hồi TB 20 yêu cầu gần nhất vượt ngưỡng (mặc định 4.000 ms); máy chủ báo bảo trì hoặc vượt tốc độ |
| Cơ chế bảo mật | bot đăng nhập đúng quy trình như người dùng; không bỏ qua khoá đăng nhập sai 5 lần; website không có CAPTCHA và bot không vượt bất kỳ cơ chế nào |
| Rời trang | đang chạy mà chuyển trang thì tự dừng; đóng tab sẽ được hỏi lại |

## 4. Cách dùng

1. Chọn máy chủ: **Máy chủ chính** (đánh dấu xác nhận; nên chạy ngoài giờ học sinh làm bài) hoặc **Máy chủ thử nghiệm riêng** (nhập địa chỉ, đăng nhập quản trị).
2. Đặt số tài khoản học sinh/giáo viên bot, khối lớp, số lượt đăng nhập, số người dùng đồng thời, giới hạn yêu cầu/giây, thời gian nghỉ giữa các bước, tỉ lệ đăng nhập sai cố ý, ngưỡng tự dừng; chọn các bước kịch bản.
3. Bấm **▶ Bắt đầu** (tự chuẩn bị tài khoản nếu chưa có). Theo dõi: tổng số bot, bot đang hoạt động, lượt đăng nhập, thành công/thất bại, thời gian phản hồi TB và P95, biểu đồ theo giây, thanh tiến trình, bảng kết quả theo bước, nhật ký.
4. **⏸ Tạm dừng / ▶ Tiếp tục**: không bắt đầu yêu cầu mới, các yêu cầu đang chạy được hoàn tất. **⛔ Dừng khẩn cấp**: huỷ ngay mọi yêu cầu.
5. **⬇ CSV / ⬇ Excel**: báo cáo gồm tổng hợp, kết quả theo bước, số liệu theo giây và nhật ký từng yêu cầu (tối đa 20.000 dòng). Tóm tắt mỗi lần chạy cũng được lưu trên máy chủ.
6. **🗑 Xoá dữ liệu thử nghiệm**: xoá mọi tài khoản bot, hoạt động, bài làm, đề thử nghiệm (tuỳ chọn xoá cả lịch sử chạy). Tài khoản và kết quả học sinh thật không bị chạm.

## 5. Đưa lên máy chủ Cloudflare (một lần)

```bash
python3 server/cloudflare/cf.py sql "$(cat server/cloudflare/migrate-2026-12-17-bots.sql)"   # thêm cột is_test_account, src, bảng bot_runs
python3 server/cloudflare/cf.py deploy
```
Phải chạy nâng cấp cơ sở dữ liệu **trước** khi đưa worker mới lên. Trước khi nâng cấp, trang bot báo "Máy chủ này chưa được nâng cấp cho module bot".

## 6. Kiểm thử

- `node tests/bot-server-test.js` – 34 kịch bản máy chủ (quyền, tách dữ liệu, giới hạn tốc độ, xoá dữ liệu).
- `node tests/worker-sim.js 8799 & python3 -m http.server 8765 & python3 tests/bot-e2e.py` – 48 kiểm tra giao diện (chạy, tạm dừng, dừng khẩn cấp, tự dừng khi chậm/lỗi, xuất báo cáo, quyền, điện thoại 390 px).
- Cần một ngân hàng đề trong `exam-bank/` (không đưa lên GitHub) để có đề kiểm tra thử nghiệm.
