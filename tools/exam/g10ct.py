# -*- coding: utf-8 -*-
"""Chuẩn hoá ngân hàng đề kiểm tra Toán 10 theo yêu cầu cần đạt CT GDPT 2018 (rà soát 30/12/2026).

fix(lid, câu, i) trả về câu đã sửa (hoặc chính câu đó nếu không cần sửa). Dùng ở hai nơi:
  – build.py gọi khi dựng ngân hàng mới;
  – python tools/exam/g10ct.py  sửa ngay ngân hàng đang chạy trên máy chủ (chỉ các câu bị ảnh hưởng, có lưu bản cũ).
Các việc đã làm: bỏ độ dài trục của elip/hypebol, tổng hệ số, ba tập hợp, đường đi trên lưới ở Bài 23 (cần tổ hợp – Bài 24);
bài toán tối ưu có miền nghiệm là miền đa giác; bỏ từ "độc lập" (lớp 11); sửa cách viết 1x, 1t, IQR."""
import re, copy, random, math

CONJ = [(1, 2), (2, 3), (3, 2), (1, 3), (2, 5), (3, 5), (1, 5), (2, 7), (3, 7), (1, 6)]
OVER = [(40, 27, 22), (45, 30, 24), (50, 34, 29), (36, 25, 19), (42, 31, 20), (48, 33, 26), (38, 24, 23), (44, 35, 18), (52, 37, 28), (35, 26, 17)]
ROADS = [(4, 5, 2), (3, 6, 1), (5, 3, 4), (6, 4, 3)]
CNT = {}


def _n(key):
    CNT[key] = CNT.get(key, -1) + 1
    return CNT[key]


def _mcq(it, q, right, wrongs, sol):
    opts = ['\\(%s\\)' % x for x in [right] + [w for w in dict.fromkeys(wrongs) if w != right][:3]]
    assert len(set(opts)) == 4
    r = random.Random(q); good = opts[0]; r.shuffle(opts)
    return dict(it, q=q, opts=opts, ans=opts.index(good), sol='Đáp án %s. %s' % (good, sol))


def _short(it, q, right, sol): return dict(it, q=q, ans=str(right), sol='%s Đáp số: \\(%s\\).' % (sol, right))


def _new(it, q, right, wrongs, sol): return _mcq(it, q, right, wrongs, sol) if it['part'] == 1 else _short(it, q, right, sol)


def _walk(x, f):
    if isinstance(x, str): return f(x)
    if isinstance(x, list): return [_walk(y, f) for y in x]
    if isinstance(x, dict): return {k: (y if k in ('id', 'src', 'lv') else _walk(y, f)) for k, y in x.items()}
    return x


def fix(lid, it):
    it = copy.deepcopy(it); q = it['q']
    if lid == 'g10-coord-04':
        m = re.match(r'(Hypebol|Elip) (\\\(.*?\\\)) có độ dài trục (thực|lớn) bằng bao nhiêu\?$', q)
        if m:
            hy = m[1] == 'Hypebol'
            it['q'] = 'Điểm \\(M\\) thuộc %s %s có hai tiêu điểm \\(F_1\\), \\(F_2\\). Tính \\(%s\\).' % (m[1].lower(), m[2], '|MF_1-MF_2|' if hy else 'MF_1+MF_2')
            s = 'Theo định nghĩa %s: \\(%s=2a\\).' % (m[1].lower(), '|MF_1-MF_2|' if hy else 'MF_1+MF_2')
            it['sol'] = s + it['sol'][it['sol'].index(' Đáp số:'):] if it['part'] == 3 else re.match(r'Đáp án \\\(.*?\\\)\.', it['sol'])[0] + ' ' + s
        if it['part'] == 2 and 'Độ dài trục nhỏ' in str(it['items']):
            it['q'] = q.replace('trục lớn nằm trên Ox', 'hai tiêu điểm nằm trên trục Ox')
            it['items'][0]['s'] = re.sub(r'Độ dài trục nhỏ là (\\\(.*?\\\))\.', r'Hai giao điểm của biên hồ với trục \\(Oy\\) cách nhau \1 m.', it['items'][0]['s'])
            it['sol'] = it['sol'].replace('Trục nhỏ có độ dài \\(2b\\).', 'Elip cắt trục \\(Oy\\) tại \\((0;\\pm b)\\) nên khoảng cách là \\(2b\\).')
    if lid == 'g10-comb-03':
        if 'tổng tất cả hệ số' in q:
            a, m = CONJ[_n('conj')]; v = 2 * (a ** 4 + 6 * a * a * m + m * m)
            it = _new(it, 'Tính giá trị của biểu thức \\((%d+\\sqrt{%d})^4+(%d-\\sqrt{%d})^4\\).' % (a, m, a, m), v, [v // 2, 2 * (a ** 4 + m * m), 2 * (a ** 4 + 4 * a * a * m + m * m), v + 4],
                      'Khai triển hai lũy thừa, các số hạng chứa \\(\\sqrt{%d}\\) triệt tiêu, còn \\(2(a^4+6a^2b^2+b^4)\\) với \\(a=%d\\), \\(b^2=%d\\).' % (m, a, m))
        m = re.search(r'\^\{3\}\\\), có bao nhiêu đơn thức khác nhau', q)
        if m: it = _new(it, q.replace('^{3}', '^{4}'), 5, [4, 6, 8], 'Khai triển \\((a+b)^4\\) có 5 số hạng với số mũ của \\(a\\) giảm từ 4 về 0.')
    if lid == 'g10-sets-02' and 'hoạt động A, B, C' in q:
        N, a, b = OVER[_n('over')]
        it = _new(it, 'Một nhóm có %d người, trong đó %d người tham gia hoạt động A và %d người tham gia hoạt động B. Hỏi có ít nhất bao nhiêu người tham gia cả hai hoạt động?' % (N, a, b), a + b - N, [],
                  'Ta có \\(n(A\\cap B)=n(A)+n(B)-n(A\\cup B)\\) và \\(n(A\\cup B)\\le %d\\) nên \\(n(A\\cap B)\\ge %d+%d-%d=%d\\).' % (N, a, b, N, a + b - N))
    if lid == 'g10-comb-01' and re.search(r'lưới (chữ nhật|tọa độ)', q):
        if it['part'] == 1:
            a, b, c = ROADS[_n('road')]
            it = _new(it, 'Từ A đến B có %d con đường, từ B đến C có %d con đường; ngoài ra có %d con đường đi thẳng từ A đến C không qua B. Có bao nhiêu cách đi từ A đến C?' % (a, b, c), a * b + c, [a + b + c, a * b, a * b * c, a * (b + c)],
                      'Đi qua B có \\(%d\\cdot%d=%d\\) cách (quy tắc nhân), đi thẳng có %d cách; cộng lại (quy tắc cộng).' % (a, b, a * b, c))
        elif 'Bắt buộc qua' in q:
            n = 4 + _n('odd'); o = (n + 1) // 2; v = o * (n - 1) ** 2
            assert v == sum(1 for x in range(100, 1000) if x % 2 and len(set(str(x))) == 3 and max(map(int, str(x))) <= n)
            it = _new(it, 'Từ các chữ số từ 0 đến %d, lập được bao nhiêu số tự nhiên lẻ có 3 chữ số đôi một khác nhau?' % n, v, [],
                      'Chữ số hàng đơn vị lẻ: %d cách; chữ số hàng trăm khác 0 và khác chữ số hàng đơn vị: %d cách; chữ số hàng chục: %d cách.' % (o, n - 1, n - 1))
        else:
            n = 4 + _n('rep'); v = n * (n + 1) ** 2
            it = _new(it, 'Từ các chữ số từ 0 đến %d, lập được bao nhiêu số tự nhiên có 3 chữ số (các chữ số có thể giống nhau)?' % n, v, [],
                      'Chữ số hàng trăm khác 0: %d cách; hai chữ số còn lại, mỗi chữ số %d cách.' % (n, n + 1))
    if lid == 'g10-ineq-sys-01':
        m = re.match(r'Cần đóng ít nhất (\d+) bộ dụng cụ, gồm', q)
        if m:
            N = int(m[1]); it['q'] = q.replace('Cần đóng ít nhất %d bộ dụng cụ, gồm' % N, 'Cần đóng ít nhất %d bộ và nhiều nhất %d bộ dụng cụ, gồm' % (N, N + 8))
            it['sol'] = it['sol'].replace('\\(x+y\\ge %d,' % N, '\\(x\\ge 0,\\ %d\\le x+y\\le %d,' % (N, N + 8))
    if lid in ('g10-prob-01', 'g10-prob-02'):
        def t(s):
            s = re.sub(r'Chọn đều và độc lập hai số nguyên từ (\d+) đến (\d+) \(cho phép trùng\)', r'Chọn ngẫu nhiên lần lượt hai số nguyên từ \1 đến \2 (hai số có thể trùng nhau)', s)
            s = s.replace(', các lần tung độc lập', '').replace(', các lần gieo độc lập', '').replace(' lần độc lập', ' lần')
            return s.replace('Chọn đều ', 'Chọn ngẫu nhiên ')
        it = _walk(it, t)
    if lid == 'g10-stats-03':
        m = re.search(r'đã sắp xếp: ([\d; ]+)\.', q)
        if m and re.search('ngoại lệ|IQR', str(it)):
            xs = [int(x) for x in m[1].split(';')]; h = len(xs) // 2; med = lambda v: (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2
            fm = lambda x: ('%g' % x).replace('.', '{,}'); q1, q3 = med(xs[:h]), med(xs[-h:]); d = q3 - q1; assert xs[-1] > q3 + 1.5 * d >= xs[-2] and xs[0] >= q1 - 1.5 * d
            it = _walk(it, lambda s: s.replace('IQR=', '\\(\\Delta_Q\\)=').replace('quy tắc 1,5 lần IQR', 'quy tắc 1,5 lần khoảng tứ phân vị').replace('giá trị ngoại lệ', 'giá trị bất thường').replace('quy tắc ngoại lệ 1,5 lần khoảng tứ phân vị', 'quy tắc 1,5 lần khoảng tứ phân vị để tìm giá trị bất thường'))
            it['sol'] = it['sol'].replace('Q1=a+b, Q3=a+3b với a,b là hệ số mẫu.', '\\(Q_1=%s\\), \\(Q_3=%s\\), \\(\\Delta_Q=Q_3-Q_1\\).' % (fm(q1), fm(q3)))
            it['sol'] = it['sol'].replace('Cận trên a+6b, chỉ phần tử cuối vượt cận;', '\\(Q_3+1{,}5\\Delta_Q=%s\\), chỉ giá trị %d lớn hơn;' % (fm(q3 + 1.5 * d), xs[-1]))
    if lid in ('g10-coord-01', 'g10-coord-02', 'g10-coord-03', 'g10-ineq2-01'):
        it = _walk(it, lambda s: re.sub(r'(?<![\d.,}\w])1([xyt])(?![\w])', r'\1', s))
    return it


def main():
    """Sửa ngân hàng đang chạy trên máy chủ. Bản cũ lưu ở exam-bank/truoc-30-12-2026.json (không đưa lên GitHub)."""
    import os, sys, json, hashlib
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    write = '--ghi' in sys.argv; sys.argv = ['cf.py']; sys.path.insert(0, os.path.join(root, 'server', 'cloudflare')); import cf
    get = lambda s: cf.sql(s)[0]['results']
    old, qs, out = [], [], {}
    for lid in ('g10-ineq2-01', 'g10-coord-01', 'g10-coord-02', 'g10-coord-03', 'g10-coord-04', 'g10-comb-01', 'g10-comb-03', 'g10-sets-02', 'g10-ineq-sys-01', 'g10-prob-01', 'g10-prob-02', 'g10-stats-03'):
        assert not get("SELECT COUNT(*) n FROM exams WHERE lesson='%s'" % lid)[0]['n'], lid + ' đã có học sinh làm bài: không sửa trực tiếp'
        rows = get("SELECT slot,vid,body FROM bank_items WHERE lid='%s' ORDER BY slot,vid" % lid); have = {(r['slot'], r['vid']) for r in rows}
        for r in rows:
            b = json.loads(r['body']); n = fix(lid, b)
            if n == b: continue
            n.pop('id', None); n['id'] = hashlib.md5(json.dumps(n, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:10]
            assert (r['slot'], n['id']) not in have; have.add((r['slot'], n['id']))
            old.append(dict(lid=lid, **r)); out.setdefault(lid, []).append((r['slot'], b, n))
            qs += ["DELETE FROM bank_items WHERE lid='%s' AND slot=%d AND vid='%s'" % (lid, r['slot'], r['vid']),
                   "INSERT INTO bank_items(vid,lid,slot,body) VALUES(%s,%s,%d,%s)" % (cf.esc(n['id']), cf.esc(lid), r['slot'], cf.esc(json.dumps(n, ensure_ascii=False, separators=(',', ':'))))]
    print({k: len(v) for k, v in out.items()}, len(old))
    json.dump(out, open('/tmp/g10ct.json', 'w'), ensure_ascii=False)
    if write:
        os.makedirs(os.path.join(root, 'exam-bank'), exist_ok=True)
        json.dump(old, open(os.path.join(root, 'exam-bank', 'truoc-30-12-2026-%d.json' % len(old)), 'w'), ensure_ascii=False)
        cf.run_many(qs); print('Đã ghi', len(old), 'câu.')


if __name__ == '__main__': main()
