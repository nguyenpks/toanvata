-- Cơ sở dữ liệu D1 của máy chủ Toán và Tiếng Anh (Cloudflare). Thời điểm lưu dạng mili giây (UTC).
CREATE TABLE IF NOT EXISTS students (k TEXT PRIMARY KEY, tk TEXT NOT NULL, stt TEXT, lop TEXT, lopk TEXT, ten TEXT, ma TEXT, mk TEXT, active INTEGER DEFAULT 1, is_test_account INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS students_lop ON students(lopk);
CREATE TABLE IF NOT EXISTS teachers (k TEXT PRIMARY KEY, tk TEXT NOT NULL, stt TEXT, ten TEXT, mk TEXT, lops TEXT, allc INTEGER DEFAULT 0, active INTEGER DEFAULT 1, is_test_account INTEGER DEFAULT 0);
-- Sự kiện "hoàn thành bài" và "luyện tập" (dùng để chấm bài được giao). WITHOUT ROWID + một chỉ mục: mỗi sự kiện tốn 2 lượt ghi.
CREATE TABLE IF NOT EXISTS acts (uid TEXT PRIMARY KEY, at INTEGER, at_dev INTEGER, k TEXT, tk TEXT, ten TEXT, lop TEXT, type TEXT,
  lid TEXT, title TEXT, level TEXT, rgt REAL, tot REAL, done REAL, pct REAL, src TEXT) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS acts_kl ON acts(k, lid, at);
-- Một dòng tổng hợp cho mỗi học sinh (JSON): bài đã hoàn thành, lịch sử, luyện tập, thống kê theo tuần cho xếp hạng.
CREATE TABLE IF NOT EXISTS prog (k TEXT PRIMARY KEY, lop TEXT, data TEXT, ver INTEGER) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS assigns (id TEXT PRIMARY KEY, created INTEGER, by TEXT, lop TEXT, kind TEXT, lessons TEXT, titles TEXT, due INTEGER, note TEXT,
  removed INTEGER DEFAULT 0, lim INTEGER DEFAULT 0, fmt INTEGER);
CREATE INDEX IF NOT EXISTS assigns_lop ON assigns(lop, created);
CREATE TABLE IF NOT EXISTS exams (aid TEXT, k TEXT, tk TEXT, ten TEXT, lop TEXT, lesson TEXT, start INTEGER, ends INTEGER, submitted INTEGER,
  p1 REAL, p2 REAL, p3 REAL, score REAL, status TEXT, ids TEXT, answers TEXT, attempt INTEGER DEFAULT 1, prev TEXT, src TEXT, PRIMARY KEY (aid, k));
-- 13/12/2026: attempt = lần làm (1 hoặc 2), prev = JSON bài làm lần 1 khi học sinh làm lại (điểm dưới 7, đã học lại bài).
CREATE INDEX IF NOT EXISTS exams_k ON exams(k);
CREATE INDEX IF NOT EXISTS exams_lop ON exams(lop, submitted);
CREATE TABLE IF NOT EXISTS guard (k TEXT PRIMARY KEY, n INTEGER, exp INTEGER);
CREATE TABLE IF NOT EXISTS banks (lid TEXT PRIMARY KEY, title TEXT, nslots INTEGER, nitems INTEGER, updated INTEGER);
CREATE TABLE IF NOT EXISTS bank_items (lid TEXT, slot INTEGER, vid TEXT, body TEXT, PRIMARY KEY (lid, slot, vid)) WITHOUT ROWID;   -- 14/12: bỏ chỉ mục phụ (tra theo lid đã đủ nhanh), đỡ số dòng ghi
-- Lượt truy cập theo ngày (ngày = số ngày giờ Việt Nam kể từ 1/1/1970): mỗi phiên trình duyệt đếm 1 lượt.
CREATE TABLE IF NOT EXISTS hits (day INTEGER PRIMARY KEY, total INTEGER DEFAULT 0, guest INTEGER DEFAULT 0, hs INTEGER DEFAULT 0, gv INTEGER DEFAULT 0, newdev INTEGER DEFAULT 0, logins INTEGER DEFAULT 0) WITHOUT ROWID;
-- 17/12/2026: kiểm thử đăng nhập và hoạt động (bot). is_test_account = 1: tài khoản thử nghiệm; src = 'bot': hoạt động mô phỏng.
CREATE TABLE IF NOT EXISTS bot_runs (id TEXT PRIMARY KEY, at INTEGER, by TEXT, target TEXT, cfg TEXT, summary TEXT);
-- 18/12/2026: điểm danh hằng ngày và điểm thưởng tháng
CREATE TABLE IF NOT EXISTS checkin (k TEXT, day INTEGER, at INTEGER, PRIMARY KEY (k, day)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS checkin_bonus (k TEXT, ym TEXT, pts INTEGER, day INTEGER, at INTEGER, PRIMARY KEY (k, ym)) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS checkin_bonus_day ON checkin_bonus(day);
