-- Nâng cấp cơ sở dữ liệu D1 đang chạy cho module kiểm thử bot (chạy MỘT lần trước khi đưa worker mới lên):
--   python3 server/cloudflare/cf.py sql "$(cat server/cloudflare/migrate-2026-12-17-bots.sql)"
ALTER TABLE students ADD COLUMN is_test_account INTEGER DEFAULT 0;
ALTER TABLE teachers ADD COLUMN is_test_account INTEGER DEFAULT 0;
ALTER TABLE acts ADD COLUMN src TEXT;
ALTER TABLE exams ADD COLUMN src TEXT;
CREATE TABLE IF NOT EXISTS bot_runs (id TEXT PRIMARY KEY, at INTEGER, by TEXT, target TEXT, cfg TEXT, summary TEXT);
