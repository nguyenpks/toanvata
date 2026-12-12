#!/usr/bin/env python3
"""Chuyển dữ liệu từ bảng tính Google Sheets (bản Apps Script) sang D1 của Cloudflare.
  python3 server/cloudflare/migrate.py <tệp .xlsx tải từ Google Sheets> [--full]
--full  : lần chuyển đầu – ghi đè tài khoản (mật khẩu chữ thường được băm sha256$muối$mã).
mặc định: chuyển bổ sung – chỉ thêm tài khoản/hoạt động/bài giao/bài thi CHƯA có (không ghi đè mật khẩu đã đổi trên máy chủ mới).
Chạy lại nhiều lần không sinh dữ liệu trùng (hoạt động khóa theo mã sự kiện)."""
import sys, os, hashlib, uuid, json, datetime
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cf

VN = datetime.timedelta(hours=7)
TYPE = {'Mở bài': 'view', 'Hoàn thành bài': 'complete', 'Luyện tập': 'quiz'}
KIND = {'Đề kiểm tra': 'exam', 'Kiểm tra qua bài': 'test', 'Luyện tập': 'practice', 'Học bài': 'learn'}


def s(v):
    if v is None: return ''
    if isinstance(v, float) and v.is_integer(): v = int(v)
    return str(v).strip()


def ms(v):
    if isinstance(v, datetime.datetime):
        return int(((v - VN) - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)
    if isinstance(v, str) and v.strip():
        for f in ('%d/%m/%Y %H:%M:%S', '%d/%m/%Y %H:%M'):
            try: return ms(datetime.datetime.strptime(v.strip(), f))
            except ValueError: pass
    return None


def num(v):
    try: return None if v in (None, '') else float(v)
    except (TypeError, ValueError): return None


def lopk(x): return s(x).upper().replace(' ', '')


def hpass(p):
    p = s(p)
    if not p or p.startswith('sha256$'): return p
    salt = uuid.uuid4().hex[:8]
    return 'sha256$%s$%s' % (salt, hashlib.sha256((salt + '|' + p).encode()).hexdigest())


def rows(wb, name):
    if name not in wb.sheetnames: return []
    out = list(wb[name].iter_rows(values_only=True))[1:]
    return [list(r) + [None] * 16 for r in out if any(v not in (None, '') for v in r)]


def main():
    path = sys.argv[1]; full = '--full' in sys.argv
    wb = load_workbook(path, data_only=True)
    E, q = cf.esc, []
    verb = 'INSERT OR REPLACE' if full else 'INSERT OR IGNORE'
    n = {}
    for r in rows(wb, 'HocSinh'):
        tk = s(r[4])
        if not tk: continue
        q.append('%s INTO students(k,tk,stt,lop,lopk,ten,ma,mk,active) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%d)' % (
            verb, E(tk.lower()), E(tk), E(s(r[0])), E(s(r[1])), E(lopk(r[1])), E(s(r[2])), E(s(r[3])), E(hpass(r[5])), 0 if s(r[6]).lower().startswith('kh') else 1))
        n['students'] = n.get('students', 0) + 1
    for r in rows(wb, 'GiaoVien'):
        tk = s(r[2])
        if not tk: continue
        raw = s(r[4]); allc = raw.lower() in ('tất cả', 'tat ca', '*')
        lops = '' if allc else ','.join(x for x in (lopk(y) for y in raw.replace(';', ',').split(',')) if x)
        q.append('%s INTO teachers(k,tk,stt,ten,mk,lops,allc,active) VALUES(%s,%s,%s,%s,%s,%s,%d,%d)' % (
            verb, E(tk.lower()), E(tk), E(s(r[0])), E(s(r[1])), E(hpass(r[3])), E(lops), 1 if allc else 0, 0 if s(r[5]).lower().startswith('kh') else 1))
        n['teachers'] = n.get('teachers', 0) + 1
    for i, r in enumerate(rows(wb, 'HoatDong')):
        t = TYPE.get(s(r[5]))
        tk = s(r[2])
        if not t or not tk: continue
        uid = s(r[13]) or 'mig-' + hashlib.md5(json.dumps([s(x) for x in r[:13]], ensure_ascii=False).encode()).hexdigest()[:16]
        quiz = t == 'quiz'
        q.append('INSERT OR IGNORE INTO acts(at,at_dev,k,tk,ten,lop,type,lid,title,level,rgt,tot,done,pct,uid) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)' % (
            E(ms(r[0]) or ms(r[1])), E(ms(r[1])), E(tk.lower()), E(tk), E(s(r[3])), E(lopk(r[4])), E(t), E(s(r[6])), E(s(r[7])), E(s(r[8])),
            E(num(r[9]) if quiz else None), E(num(r[10]) if quiz else None), E(num(r[11]) if quiz else None), E(num(r[12]) if quiz else None), E(uid)))
        n['acts'] = n.get('acts', 0) + 1
    for r in rows(wb, 'GiaoBai'):
        aid = s(r[0])
        if not aid: continue
        kind = KIND.get(s(r[4]), 'practice')
        removed = 1 if ('xoá' in s(r[9]).lower() or 'xóa' in s(r[9]).lower()) else 0
        q.append('INSERT OR IGNORE INTO assigns(id,created,by,lop,kind,lessons,titles,due,note,removed,lim,fmt) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%d,%d,%s)' % (
            E(aid), E(ms(r[1])), E(s(r[2])), E(lopk(r[3])), E(kind), E(s(r[5])), E(s(r[6])), E(ms(r[7])), E(s(r[8])), removed,
            int(num(r[10]) or 0), E(int(num(r[11])) if num(r[11]) else (1 if kind == 'exam' else None))))
        n['assigns'] = n.get('assigns', 0) + 1
    for r in rows(wb, 'BaiThi'):
        aid, tk = s(r[0]), s(r[1])
        if not aid or not tk: continue
        vals = (E(aid), E(tk.lower()), E(tk), E(s(r[2])), E(lopk(r[3])), E(s(r[4])), E(ms(r[5])), E(ms(r[6])), E(ms(r[7])),
                E(num(r[8])), E(num(r[9])), E(num(r[10])), E(num(r[11])), E(s(r[12])), E(s(r[13])), E(s(r[14]) or '{}'))
        # có bản ghi rồi: chỉ cập nhật khi bảng tính đã nộp mà máy chủ mới chưa nộp
        q.append('INSERT INTO exams(aid,k,tk,ten,lop,lesson,start,ends,submitted,p1,p2,p3,score,status,ids,answers) VALUES(%s) '
                 'ON CONFLICT(aid,k) DO UPDATE SET submitted=excluded.submitted,p1=excluded.p1,p2=excluded.p2,p3=excluded.p3,score=excluded.score,'
                 'status=excluded.status,answers=excluded.answers WHERE exams.submitted IS NULL AND excluded.submitted IS NOT NULL' % ','.join(vals))
        n['exams'] = n.get('exams', 0) + 1
    cf.run_many(q)
    print('Đã chuyển:', json.dumps(n, ensure_ascii=False))
    for t in ('students', 'teachers', 'acts', 'assigns', 'exams'):
        print('  D1', t, cf.sql('SELECT COUNT(*) n FROM ' + t)[0]['results'][0]['n'])


if __name__ == '__main__':
    main()
