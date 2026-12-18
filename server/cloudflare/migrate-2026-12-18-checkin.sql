-- 18/12/2026: điểm danh hằng ngày và điểm thưởng tháng
CREATE TABLE IF NOT EXISTS checkin (k TEXT, day INTEGER, at INTEGER, PRIMARY KEY (k, day)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS checkin_bonus (k TEXT, ym TEXT, pts INTEGER, day INTEGER, at INTEGER, PRIMARY KEY (k, ym)) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS checkin_bonus_day ON checkin_bonus(day);
