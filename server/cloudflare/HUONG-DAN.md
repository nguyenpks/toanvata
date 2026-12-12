# Máy chủ tài khoản trên Cloudflare (từ 12/12/2026)

Website gọi máy chủ tại `https://toanvata.toanvata.workers.dev/` (khai báo trong `js/progress.js`).
Máy chủ thay cho Google Apps Script (`server/apps-script/Code.gs`, giữ lại để tham khảo), dùng cùng giao thức nên trang web không đổi.

## Thành phần
- `worker.js`: mã máy chủ (Cloudflare Workers). Chức năng giống hệt Code.gs: đăng nhập, lưu tiến độ, giao bài, đề kiểm tra theo bài, bảng điểm, xếp hạng tuần.
- `schema.sql`: các bảng trong cơ sở dữ liệu D1 `toanvata`.
- `cf.py`: công cụ triển khai qua API Cloudflare (không cần wrangler). Mã truy cập đọc từ `~/.cf_token` hoặc biến `CF_API_TOKEN`; id cơ sở dữ liệu và SECRET lưu ở `~/.cf_toanvata.json`. **Không** đưa hai tệp này vào kho mã.
- `migrate.py`: chuyển dữ liệu từ bảng tính Google Sheets (tải về dạng .xlsx) sang D1.
- `tests/worker-sim.js`: chạy worker.js trong Node với D1 giả lập (node:sqlite) để kiểm thử.

## Việc thường làm
| Việc | Lệnh |
|---|---|
| Sửa máy chủ rồi đưa lên | `python3 server/cloudflare/cf.py deploy` |
| Thêm/sửa ngân hàng đề kiểm tra | `python3 tools/exam/build.py …` rồi `python3 server/cloudflare/cf.py banks <mã bài>` |
| Xem số liệu | `python3 server/cloudflare/cf.py sql "SELECT lopk, COUNT(*) FROM students GROUP BY lopk"` |

Ngân hàng đề có đáp án chỉ nằm trong D1 (và bản dự phòng trên Google Drive), không đưa lên GitHub.

## Hạn mức miễn phí (Workers Free) – cần giữ
100.000 yêu cầu/ngày; D1: 5 GB, 5 triệu dòng đọc/ngày, **100.000 dòng ghi/ngày** (mỗi chỉ mục cũng tính một dòng ghi). Hết hạn mức thì đến 7 giờ sáng (0 giờ UTC) mới ghi lại được.
- 12/12/2026: tải ngân hàng đề hai lần (36.207 câu × chỉ mục) làm hết hạn mức ghi trong ngày → phải tạm quay lại Apps Script. **Chỉ tải lại ngân hàng của bài vừa sửa**, không tải cả 77 bài.
- Thiết kế tiết kiệm: mỗi học sinh một dòng tổng hợp `prog` (đăng nhập/đồng bộ đọc 1 dòng); bảng `acts` chỉ lưu "hoàn thành bài" và "luyện tập", không lưu "mở bài", mỗi sự kiện tốn 2 dòng ghi; xếp hạng tuần đọc 1 dòng/học sinh.
- Ước tính 755 học sinh, mỗi em 15 sự kiện/ngày: khoảng 15.000–25.000 dòng ghi/ngày.

## Kiểm thử (12/12/2026)
- `tests/worker-sim.js` + kịch bản chức năng: 25/25 đạt; đề kiểm tra 4 phương án: 180/180 phép thử (trừ Toán 10 Bài 1 phương án 17 câu lệch mức độ, giống bản cũ); kịch bản đề kiểm tra (hết giờ, hạn nộp, quyền giáo viên): 22/22.
- Dữ liệu chuyển sang: 756 học sinh, 9 giáo viên, 6 lần giao bài, 10 bài thi – chấm lại cả 10 bài thi trên máy chủ mới trùng điểm bảng tính.
- Thử tải: 45 học sinh cùng đăng nhập – lưu tiến độ – bắt đầu – lưu – nộp đề kiểm tra: 0 lỗi, mỗi yêu cầu 0,3–0,7 giây.
