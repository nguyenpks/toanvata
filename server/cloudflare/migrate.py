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


DAY = 86400000; VNMS = 7 * 3600000


def vnday(at): return (at + VNMS) // DAY


def empty_prog(): return {'completed': {}, 'history': [], 'lastLesson': None, 'quiz': {}, 'opened': {}, 'qn': 0, 'qsum': 0, 'kt': 0, 'last': None, 'weeks': {}, 'seen': []}


def iso(at): return datetime.datetime.utcfromtimestamp(at / 1000).strftime('%Y-%m-%dT%H:%M:%S.') + '%03dZ' % (at % 1000)


def apply(d, ev):
    """Giống applyEvent() trong worker.js"""
    at = iso(ev['at']); day = vnday(ev['at']); key = str(day - (day + 3) % 7)
    w = d['weeks'].setdefault(key, {'days': {}, 'done': {}, 'q': [], 'ex': []}); w['days'][str(day)] = 1
    for k in sorted(d['weeks'], key=int, reverse=True)[14:]: del d['weeks'][k]
    d['last'] = max(d['last'] or 0, ev['at'])
    t = ev['type']
    if t == 'complete':
        d['completed'].setdefault(ev['id'], {'completedAt': at}); d['history'].insert(0, {'id': ev['id'], 'type': 'complete', 'at': at}); w['done'][ev['id']] = 1
    elif t == 'view':
        d['history'].insert(0, {'id': ev['id'], 'type': 'view', 'at': at}); d['lastLesson'] = ev['id']; d['opened'][ev['id']] = 1
    elif t == 'quiz':
        k = ev['id'] + '|' + ev['level']; qd = d['quiz'].setdefault(k, {'id': ev['id'], 'level': ev['level'], 'attempts': 0, 'best': 0, 'last': 0, 'lastAt': at})
        p = ev['pct'] or 0; qd['attempts'] += 1; qd['last'] = p; qd['best'] = max(qd['best'], p); qd['lastAt'] = at
        if ev['level'] == 'KT': d['kt'] += 1
        else: d['qn'] += 1; d['qsum'] += p
        if ev['pct'] is not None: w['q'].append(round(ev['pct']) / 10)
    elif t == 'exam':
        w['ex'].append(ev['score'])
    if len(d['history']) > 100:
        d['history'].sort(key=lambda h: h['at'], reverse=True); d['history'] = d['history'][:100]
    d['seen'] = (d['seen'] + [ev['uid']])[-300:]


def merge_prog(evs_by):
    """Cộng các sự kiện CHƯA có vào dòng tổng hợp prog của từng học sinh (chạy lại không cộng trùng)."""
    E = cf.esc; cnt = 0
    for k, evs in evs_by.items():
        st = cf.sql('SELECT lopk FROM students WHERE k=?', [k])[0]['results']
        if not st: continue
        cur = cf.sql('SELECT data, ver FROM prog WHERE k=?', [k])[0]['results']
        d = dict(empty_prog(), **(json.loads(cur[0]['data']) if cur else {}))
        seen = set(d['seen']); mig = d.get('migAt') or 0
        new = [e for e in sorted(evs.values(), key=lambda e: (e['at'] or 0)) if e['uid'] not in seen and e['at'] and e['at'] > mig]
        if not new: continue
        for e in new: apply(d, e)
        d['migAt'] = max(mig, max(e['at'] for e in new))
        data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if cur: cf.sql('UPDATE prog SET data=?, ver=ver+1 WHERE k=? AND ver=?', [data, k, cur[0]['ver']])
        else: cf.sql('INSERT OR IGNORE INTO prog(k,lop,data,ver) VALUES(?,?,?,1)', [k, st[0]['lopk'], data])
        cnt += 1
    return cnt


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
    evs_by = {}
    for i, r in enumerate(rows(wb, 'HoatDong')):
        t = TYPE.get(s(r[5]))
        tk = s(r[2])
        if not t or not tk: continue
        uid = s(r[13]) or 'mig-' + hashlib.md5(json.dumps([s(x) for x in r[:13]], ensure_ascii=False).encode()).hexdigest()[:16]
        quiz = t == 'quiz'; at = ms(r[0]) or ms(r[1])
        evs_by.setdefault(tk.lower(), {})[uid] = {'uid': uid, 'type': t, 'id': s(r[6]), 'level': s(r[8]), 'pct': num(r[12]) if quiz else None, 'at': at, 'lop': lopk(r[4])}
        if t == 'view': continue
        q.append('INSERT OR IGNORE INTO acts(uid,at,at_dev,k,tk,ten,lop,type,lid,title,level,rgt,tot,done,pct) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)' % (
            E(uid), E(at), E(ms(r[1])), E(tk.lower()), E(tk), E(s(r[3])), E(lopk(r[4])), E(t), E(s(r[6])), E(s(r[7])), E(s(r[8])),
            E(num(r[9]) if quiz else None), E(num(r[10]) if quiz else None), E(num(r[11]) if quiz else None), E(num(r[12]) if quiz else None)))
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
        if ms(r[7]) is not None and num(r[11]) is not None:
            uid = 'exam-' + aid
            evs_by.setdefault(tk.lower(), {})[uid] = {'uid': uid, 'type': 'exam', 'score': num(r[11]), 'at': ms(r[7]), 'lop': lopk(r[3])}
    cf.run_many(q)
    n['prog'] = merge_prog(evs_by)
    print('Đã chuyển:', json.dumps(n, ensure_ascii=False))
    for t in ('students', 'teachers', 'acts', 'prog', 'assigns', 'exams'):
        print('  D1', t, cf.sql('SELECT COUNT(*) n FROM ' + t)[0]['results'][0]['n'])


if __name__ == '__main__':
    main()
