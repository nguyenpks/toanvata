# CLAUDE.md — website "Toán và Tiếng Anh" (toanvata)

Tệp này dành cho Claude Code: quy ước và quy trình làm việc trong dự án. Người dùng là giáo viên Toán (thầy Nguyện); **trả lời bằng tiếng Việt**, ngắn gọn, không dùng thuật ngữ lập trình khi không cần.

## Quy định bắt buộc
- **Không tự `git commit` / `git push`.** Thầy tự đẩy lên GitHub (repo `nguyenpks/toanvata`, trang chạy tại https://nguyenpks.github.io/toanvata/). Chỉ sửa tệp trong thư mục dự án, cuối việc liệt kê các tệp đã đổi.
- **Không sửa tay** `lessons/**/*.html` và `lessons.json` — chúng do bộ dựng sinh ra từ `content/`. Sửa nội dung ở `content/grade<lớp>/*.py` rồi dựng lại.
- Soạn bài mới **chỉ khi giáo viên đã duyệt dàn ý** (xem trạng thái trong `docs/DAN-Y-LOP-<lớp>.md`).

## Đọc trước khi soạn hoặc sửa bài
- `docs/HUONG-DAN-SOAN-BAI.md` — cấu trúc tệp nội dung, `T('EN','VI')`, MCQ/TF/SHORT, từ vựng.
- `docs/PROMPT_SOAN_BAI_TOAN_VA_TIENG_ANH_L6-9.md` — yêu cầu soạn bài THCS (3 mức: Mức 1 chỉ tiếng Việt, Mức 2 song ngữ, Mức 3 chỉ tiếng Anh).
- `docs/KY-HIEU-HINH-HOC.md` — ký hiệu hình học thống nhất.
- `docs/DAN-Y-LOP-8.md`, `docs/DAN-Y-LOP-9.md` — dàn ý theo SGK Kết nối tri thức, trạng thái đã soạn và kết quả từng đợt.
- `docs/MODEL.md`, `docs/GRAPH.md` — mô hình trang chung, đồ thị/hình vẽ.

## Tiểu học (từ 01/01/2027) – khung riêng, không dùng `mb_model.lesson`
- Bài tiểu học chỉ khai báo dữ liệu: `content/grade1/*.py` gọi `begin(mã)` rồi `kid_lesson(...)` (`tools/mb_kid.py`). Hình và hoạt động do `js/kid-kit.js`, `css/kid-kit.css` vẽ. Hình đồ vật: `img/kid/` (Fluent Emoji, MIT).
- **Trước khi thêm hình, đọc `docs/CHUAN-HINH-TIEU-HOC.md`;** thầy góp ý gì về hình thì ghi vào sổ rút kinh nghiệm ở tệp đó.
- Dựng: `python tools/dev/build_some.py content/grade1/*.py`. Kiểm thử: `python tests/test-kid.py 1` (không dùng test-lessons-g11.py).
- Thêm dạng câu hỏi mới thì thêm cách giải lại trong hàm `answer()` của `tests/test-kid.py`.
- Lớp 1: `docs/DAN-Y-LOP-1.md`, đã soạn Bài 1–20. Thứ tự thầy chọn: lớp 1, lớp 2 trước.

## Tiến độ (cập nhật 04/12/2026)
- Lớp 6: dàn ý `docs/DAN-Y-LOP-6.md` (43 bài, 9 chương; GV đã duyệt Q1–Q12, Q14; Q13 theo SGK – Chương 4 dùng góc bình thường); đã soạn xong **Bài 1–43 (Chương 1–9)**; Q15–Q19 (Ch. 5–6, 9) đang theo đề xuất. Bộ sinh câu hỏi: `tools/sp_g6.py` (Bài 1–12), `sp_g6b.py` (13–17), `sp_g6c.py` (18–20), `sp_g6d.py` (21–22), `sp_g6e.py` (23–27), `sp_g6f.py` (28–31), `sp_g6g.py` (32–37), `sp_g6h.py` (38–43, biểu đồ bằng `chart_g8.py`); hình: `tools/fig_g6.py` (tứ giác, đối xứng, thanh phân số, điểm – tia – góc, thước đo góc, đồng hồ, vòng quay).
- Lớp 7: dàn ý `docs/DAN-Y-LOP-7.md`; đã soạn xong **Bài 1–37 (Chương I–X)**; GV đã duyệt Q1–Q7, Q8 (xác suất) đa dạng tình huống. Bộ sinh câu hỏi: `tools/sp_g7.py` (Ch. I–II), `sp_g7b.py` (III–IV), `sp_g7c.py` (V–VI), `sp_g7d.py` (VII), `sp_g7e.py` (VIII), `sp_g7f.py` (IX), `sp_g7g.py` (X); hình: `tools/fig_g7.py` (trục số, viết gọn GEO, bảng `TBL`).
- Lớp 8: đã soạn xong **Bài 1–39 (Chương I–X)**. Các điểm Q3–Q11 trong `docs/DAN-Y-LOP-8.md` đang theo đề xuất, chờ GV xác nhận.
- Bộ sinh câu hỏi lớp 8: `tools/sp_g8.py` (Chương I–II), `sp_g8b.py` (III), `sp_g8c.py` (IV), `sp_g8d.py` (V), `sp_g8e.py` (VI), `sp_g8f.py` (VII), `sp_g8g.py` (VIII), `sp_g8h.py` (IX), `sp_g8i.py` (X). Biểu đồ/mặt phẳng tọa độ: `tools/chart_g8.py`, `tools/coord_g8.py`. Lớp 9: `tools/sp_g9*.py`.
- Kiểm thử báo "mất cân bằng ngoặc" với `\leftrightarrow` (nhầm với `\left`): dùng `\longleftrightarrow`.
- Bài mới phải thêm thứ tự vào `config/model.json` (`lessonOrder`, `lessonNo`) trước khi dựng.

## Quy trình một đợt soạn bài
1. Viết/sửa `content/grade8/g8-<chủ-đề>-NN.py` (và bộ sinh câu hỏi trong `tools/sp_g8*.py` nếu có).
2. Thử bộ sinh câu hỏi (không vẽ hình, nhanh):
   `MOD=sp_g8b python tools/dev/sample_bank.py L13_GROUPS 1,2,3 2`
   (báo hàm hay lỗi, hàm ít đề khác nhau, MCQ có phương án trùng; "few stems" là bình thường với câu lý thuyết có ít mẫu.)
3. Dựng các bài vừa sửa (giữ nguyên thứ tự lớp khác trong `lessons.json`):
   `python tools/dev/build_some.py content/grade8/g8-quadrilaterals-01.py ...`
   Dựng cả một lớp: `python tools/build_all.py 8`.
4. Kiểm tra:
   - Kiểm thử trang: `ONLY=g8-quadrilaterals-01,g8-quadrilaterals-02 python tests/test-lessons-g11.py 8` (bỏ `ONLY` để chạy cả lớp; khá lâu).
   - Lẫn ngôn ngữ giữa các mức: `python tools/dev/check_purity.py lessons/grade8/quadrilaterals/*.html`
   - Rà đáp án bằng mắt: `python tools/dev/dump_questions.py lessons/grade8/quadrilaterals/*.html` — tự tính lại đáp án, tìm phương án nhiễu trùng đáp án đúng, lỗi ngữ pháp tiếng Anh.
   - Tràn màn hình điện thoại (375 px) và lỗi MathJax (cần Internet): `python tools/dev/check_mobile.py lessons/grade8/**/*.html`
5. Cập nhật ngân hàng câu hỏi: `python tools/question_bank.py`. Lệnh này quét lại **mọi lớp**; sau khi chạy, xem `git status data/question-bank/` và hoàn tác thay đổi ngoài ý muốn ở lớp khác bằng `git checkout -- data/question-bank/grade<lớp>/`.
6. Ghi "Kết quả soạn Bài …" và dòng trạng thái vào `docs/DAN-Y-LOP-<lớp>.md`.
7. Báo thầy: đã làm gì, kiểm tra ra sao, danh sách tệp đổi; nhắc thầy tự đẩy lên GitHub.

## Lưu ý kỹ thuật
- Công cụ cần có: Python 3 + `pip install playwright` và `python -m playwright install chromium` (kiểm thử); Node.js (đồ thị, `tools/graph_eval.js`); **xelatex** và **pdftocairo** (Poppler) để vẽ hình TikZ — hình lưu đệm theo mã băm trong `img/tex/`, nên chỉ hình mới/sửa mới cần biên dịch.
- Xem site cục bộ: `python -m http.server 8000` rồi mở http://localhost:8000 (không mở trực tiếp index.html).
- `js/mathjax-config.js` có `mbSplitMath`: trước khi MathJax vẽ, tự chia công thức nội dòng dài tại `=`, `⇒`, `+`, `−`, `:`, `×`, dấu phẩy… để xuống dòng trên điện thoại. Công thức dùng `&`, `\\`, `\over`, `\color`… thì không chia. Khi viết công thức dài, **tránh `\over`/`\atop`**, dùng `\dfrac`; viết `{b^{\prime}}^2` chứ không `b^{\prime}^2` (lỗi "Double exponent").
- `js/lesson-kit-v2.js`: `wrapWide()` đo lại độ rộng khi đổi Mức, mở lời giải, xoay màn hình. Bảng/công thức hiển thị rộng được bọc cuộn ngang.
- `tools/dev/` là các công cụ phụ trợ của quá trình soạn (không phải phần của website).

## Ứng dụng cài trên máy (02/01/2027)
- Gồm `manifest.webmanifest`, `sw.js`, `offline.html`, `js/pwa.js`, `img/app/`. `sw.js` luôn lấy bản mới từ mạng trước, chỉ dùng bản lưu khi mất mạng (hoặc chờ quá 8 giây); không lưu đăng nhập, đề kiểm tra, điểm danh.
- Thêm tệp JS/CSS vào `index.html` thì thêm vào danh sách `CORE` trong `sw.js`. Đổi cách lưu thì tăng `V`. Cách gỡ ghi ở đầu `sw.js`.
- Kiểm thử: `python tests/test-app.py`.
