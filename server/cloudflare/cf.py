#!/usr/bin/env python3
"""Công cụ triển khai máy chủ Toán và Tiếng Anh lên Cloudflare (Workers + D1) qua API, không cần wrangler.
Mã truy cập (API token) đọc từ biến CF_API_TOKEN hoặc tệp ~/.cf_token – KHÔNG lưu vào kho mã.

  python3 server/cloudflare/cf.py setup            # tạo cơ sở dữ liệu D1 (nếu chưa có) + bảng
  python3 server/cloudflare/cf.py deploy           # đưa worker.js lên, gắn D1 và SECRET, bật địa chỉ *.workers.dev
  python3 server/cloudflare/cf.py banks [mã bài…]  # tải ngân hàng đề (exam-bank/*.json, CÓ ĐÁP ÁN) vào D1
  python3 server/cloudflare/cf.py sql "SELECT …"   # chạy một câu lệnh SQL
"""
import json, os, sys, urllib.request, urllib.error, uuid, glob, time

API = 'https://api.cloudflare.com/client/v4'
NAME = 'toanvata'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STATE = os.path.expanduser('~/.cf_toanvata.json')       # lưu id tài khoản, id D1, SECRET (ngoài kho mã)


def token():
    t = os.environ.get('CF_API_TOKEN') or open(os.path.expanduser('~/.cf_token')).read().strip()
    return t


def state():
    return json.load(open(STATE)) if os.path.exists(STATE) else {}


def save_state(s):
    fd = os.open(STATE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as f:
        json.dump(s, f)


def call(method, path, body=None, raw=None, ctype='application/json', tries=4):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    for i in range(tries):
        req = urllib.request.Request(API + path, data=data, method=method,
                                     headers={'Authorization': 'Bearer ' + token(), 'Content-Type': ctype})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            txt = e.read().decode('utf8', 'replace')
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(2 * (i + 1)); continue
            try:
                return json.loads(txt)
            except Exception:
                raise SystemExit('HTTP %s: %s' % (e.code, txt[:500]))
        except (urllib.error.URLError, TimeoutError) as e:
            if i < tries - 1:
                time.sleep(2 * (i + 1)); continue
            raise


def ok(r, what):
    if not r.get('success'):
        raise SystemExit('%s thất bại: %s' % (what, json.dumps(r.get('errors'), ensure_ascii=False)))
    return r.get('result')


def account():
    s = state()
    if not s.get('account'):
        res = ok(call('GET', '/accounts'), 'Lấy tài khoản')
        s['account'] = res[0]['id']; save_state(s)
    return s['account']


def sql(q, params=None):
    s = state()
    r = call('POST', '/accounts/%s/d1/database/%s/query' % (account(), s['db']), {'sql': q, 'params': params or []})
    return ok(r, 'SQL')


def setup():
    s = state(); acc = account()
    if not s.get('db'):
        dbs = ok(call('GET', '/accounts/%s/d1/database?name=%s' % (acc, NAME)), 'Liệt kê D1')
        found = [d for d in dbs if d['name'] == NAME]
        db = found[0] if found else ok(call('POST', '/accounts/%s/d1/database' % acc, {'name': NAME}), 'Tạo D1')
        s['db'] = db['uuid']; save_state(s)
    if not s.get('secret'):
        s['secret'] = uuid.uuid4().hex + uuid.uuid4().hex; save_state(s)
    schema = open(os.path.join(HERE, 'schema.sql'), encoding='utf8').read()
    stmts = [x.strip() for x in schema.split(';') if x.strip() and not x.strip().startswith('--') or ('CREATE' in x)]
    for st in stmts:
        st = '\n'.join(l for l in st.split('\n') if not l.strip().startswith('--')).strip()
        if st:
            sql(st)
    print('D1:', s['db'], '– đã tạo bảng.')


def deploy():
    s = state(); acc = account()
    code = open(os.path.join(HERE, 'worker.js'), 'rb').read()
    meta = {'main_module': 'worker.js', 'compatibility_date': '2026-11-01',
            # không có SECRET trong tệp trạng thái (máy làm việc mới) → giữ nguyên SECRET đang có trên Cloudflare để phiên đăng nhập không bị huỷ
            'bindings': [{'type': 'd1', 'name': 'DB', 'id': s['db']}] + ([{'type': 'secret_text', 'name': 'SECRET', 'text': s['secret']}] if s.get('secret') else [])
                        + ([{'type': 'plain_text', 'name': 'MAINT', 'text': '1'}] if os.environ.get('MAINT') == '1' else []),
            'observability': {'enabled': True},
            **({} if s.get('secret') else {'keep_bindings': ['secret_text']}),
            # 14/12/2026: chạy worker ngay cạnh cơ sở dữ liệu D1 (đặt ở Bắc Mỹ) – mỗi lần gọi chỉ 1 chặng xa thay vì mỗi truy vấn 1 chặng
            'placement': {'mode': 'smart'}}
    b = 'mbFormBoundary' + uuid.uuid4().hex
    parts = [
        ('--%s\r\nContent-Disposition: form-data; name="metadata"; filename="metadata.json"\r\nContent-Type: application/json\r\n\r\n' % b).encode() + json.dumps(meta).encode() + b'\r\n',
        ('--%s\r\nContent-Disposition: form-data; name="worker.js"; filename="worker.js"\r\nContent-Type: application/javascript+module\r\n\r\n' % b).encode() + code + b'\r\n',
        ('--%s--\r\n' % b).encode()]
    ok(call('PUT', '/accounts/%s/workers/scripts/%s' % (acc, NAME), raw=b''.join(parts), ctype='multipart/form-data; boundary=' + b), 'Tải worker')
    sub = call('GET', '/accounts/%s/workers/subdomain' % acc)
    name = (sub.get('result') or {}).get('subdomain')
    if not name:
        for cand in ('toanvata', 'toanvata-pk', 'toanvata-' + uuid.uuid4().hex[:6]):
            r = call('PUT', '/accounts/%s/workers/subdomain' % acc, {'subdomain': cand})
            if r.get('success'):
                name = cand; break
        if not name:
            raise SystemExit('Không tạo được tên miền con workers.dev: %s' % r.get('errors'))
    ok(call('POST', '/accounts/%s/workers/scripts/%s/subdomain' % (acc, NAME), {'enabled': True, 'previews_enabled': False}), 'Bật workers.dev')
    s['url'] = 'https://%s.%s.workers.dev' % (NAME, name); save_state(s)
    print('Đã triển khai:', s['url'])


def esc(x):
    return 'NULL' if x is None else ("'" + str(x).replace("'", "''") + "'") if isinstance(x, str) else str(x)


def run_many(rows_sql, limit=90000):
    """Gộp nhiều câu INSERT thành các lô < 90 KB (giới hạn độ dài một câu lệnh của D1 là 100 KB)."""
    buf, n = [], 0
    for q in rows_sql:
        if n + len(q.encode()) > limit and buf:
            sql(';\n'.join(buf)); buf, n = [], 0
        buf.append(q); n += len(q.encode()) + 2
    if buf:
        sql(';\n'.join(buf))


def banks(only=None):
    files = sorted(glob.glob(os.path.join(ROOT, 'exam-bank', '*.json')))
    if only:
        files = [f for f in files if os.path.basename(f)[:-5] in only]
    total = 0
    for f in files:
        b = json.load(open(f, encoding='utf8')); lid = b.get('id') or os.path.basename(f)[:-5]
        qs, ni = ['DELETE FROM bank_items WHERE lid=%s' % esc(lid)], 0
        for si, sl in enumerate(b['slots']):
            for v in sl['variants']:
                qs.append('INSERT OR REPLACE INTO bank_items(vid,lid,slot,body) VALUES(%s,%s,%d,%s)' % (esc(v['id']), esc(lid), si, esc(json.dumps(v, ensure_ascii=False, separators=(',', ':')))))
                ni += 1
        qs.append('INSERT OR REPLACE INTO banks(lid,title,nslots,nitems,updated) VALUES(%s,%s,%d,%d,%d)' % (esc(lid), esc(b.get('title') or lid), len(b['slots']), ni, int(time.time() * 1000)))
        run_many(qs); total += ni
        print('  %-16s %5d câu' % (lid, ni), flush=True)
    print('Đã tải %d ngân hàng, %d câu.' % (len(files), total))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'setup': setup()
    elif cmd == 'deploy': deploy()
    elif cmd == 'banks': banks(sys.argv[2:] or None)
    elif cmd == 'sql': print(json.dumps(sql(sys.argv[2]), ensure_ascii=False, indent=1))
    else: print(__doc__)
