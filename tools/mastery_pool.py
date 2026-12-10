# -*- coding: utf-8 -*-
"""Sinh NGÂN HÀNG ĐỀ KIỂM TRA QUA BÀI (10/12/2026) cho các bài lớp 10–12 đang mở.

Ý tưởng: phần Luyện tập của mỗi bài được sinh bằng bộ sinh câu với hạt giống (seed) cố định. Chạy lại tệp nội dung với
hạt giống lệch đi K lần cho ra K biến thể của CÙNG một dạng câu ở CÙNG một vị trí (cùng mức độ, khác số liệu).
Mỗi vị trí ("slot") được gắn mức độ Nhận biết / Thông hiểu / Vận dụng (NB/TH/VD); đề kiểm tra 20 câu = 8 NB + 8 TH + 4 VD,
mỗi lần làm lại rút biến thể mới cùng dạng nên đề tương đương đề cũ.

Chạy:  python tools/mastery_pool.py [số biến thể, mặc định 6] [mã bài ...]
Kết quả: data/mastery/<mã bài>.json   (không đụng lessons/, lessons.json, data/question-bank)
Gắn mức độ: tự động theo vị trí (xem tag_levels); giáo viên có thể ghi đè trong data/mastery/_levels.json.
"""
import os, re, sys, json, random, runpy, hashlib, io, contextlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mb_model, mb_quick

OUT = os.path.join(ROOT, 'data', 'mastery')
ITEM = re.compile(r'<div class="mbl-item" data-type="(\w+)"(?: data-kind="(\w+)")? data-answer="([^"]*)">(.*?)<div class="mbl-explain" hidden>(.*)</div></div>$', re.S)

def parse_item(h):
    m = ITEM.match(h.strip())
    if not m: return None
    typ, kind, ans, body, expl = m.groups()
    body = re.sub(r'^<div class="mbl-qtext"><b>\d+\.</b></div>', '', body)
    body = re.sub(r'<div class="mbl-actions">.*$', '', body, flags=re.S)
    q = {'type': typ, 'answer': ans, 'explain': expl}
    if kind: q['kind'] = kind
    if typ == 'mcq':
        i = body.find('<div class="mbl-opts">')
        q['q'] = body[:i]
        q['options'] = re.findall(r'<input type="radio" name="\w+" value="\w+"><span>(.*?)</span></label>', body[i:], re.S)
        if len(q['options']) != 4: return None
    elif typ == 'tf':
        q['q'] = body[:body.find('<div class="mbl-opts')]
    elif typ == 'short':
        i = body.find('<p><input class="mbl-input"')
        pre = body[:i]
        # đề + gợi ý định dạng: hai khối .tx liên tiếp; khối cuối là gợi ý
        blocks = [mm.start() for mm in re.finditer(r'<div class="tx">', pre)]
        if len(blocks) >= 2: q['q'], q['hint'] = pre[:blocks[-1]], pre[blocks[-1]:]
        else: q['q'], q['hint'] = pre, ''
    else:
        return None
    q['images'] = sorted(set(re.findall(r'img/[\w-]+/[0-9a-f]+\.(?:svg|png)', h)))
    return q

_R0 = random.Random
_OFF = [0]
class _R(_R0):
    """random.Random có hạt giống lệch theo _OFF[0] (biến thể k). Cài một lần cho mọi mô-đun."""
    def __init__(self, x=None):
        super().__init__(x if (x is None or not _OFF[0]) else '%r|mastery|%d' % (x, _OFF[0]))
    def seed(self, a=None, *k, **kw):
        return super().seed(a if (a is None or not _OFF[0]) else '%r|mastery|%d' % (a, _OFF[0]), *k, **kw)
random.Random = _R

def capture(path, offset):
    cap = {}
    def fake(**c): cap[c.get('id')] = c
    mb_model.lesson = fake; mb_quick.lesson = fake
    for m in list(sys.modules.values()):            # các bài gọi lesson() đã import trực tiếp
        if m and getattr(m, 'lesson', None) is not None and getattr(m, '__name__', '').startswith(('mb_', 'sp_')) and callable(getattr(m, 'lesson')):
            try: setattr(m, 'lesson', fake)
            except Exception: pass
    _OFF[0] = offset
    if offset: os.environ['MB_NO_TEX'] = '1'
    else: os.environ.pop('MB_NO_TEX', None)
    st = random.getstate(); random.seed(10007 * offset + 1)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            runpy.run_path(path, run_name='__main__')
    finally:
        _OFF[0] = 0; os.environ.pop('MB_NO_TEX', None); random.setstate(st)
    return cap

def slots_of(practice):
    """practice: [(nhãn nhóm, [html…], mức?)…] → danh sách (mức ngôn ngữ, chỉ số, nhóm, câu)."""
    out, cnt = [], {}
    for grp in practice:
        lab, items = grp[0], grp[1]
        lvs = grp[2] if len(grp) > 2 else (1, 2, 3)
        if isinstance(lvs, int): lvs = (lvs,)
        if isinstance(lvs, str): lvs = tuple(int(c) for c in lvs if c.isdigit())
        key = tuple(lvs)
        for h in items:
            q = parse_item(h)
            i = cnt.get(key, 0); cnt[key] = i + 1
            out.append((key, i, lab[1] if isinstance(lab, tuple) else str(lab), q))
    return out

def tag_levels(slots):
    """Gắn NB/TH/VD theo vị trí trong từng bộ (mỗi mức ngôn ngữ một bộ): câu trả lời ngắn → VD;
    trắc nghiệm/đúng-sai: 40% đầu NB, 40% tiếp TH, 20% cuối VD (bộ câu được soạn từ dễ đến khó)."""
    by = {}
    for s in slots: by.setdefault(s['set'], []).append(s)
    for lst in by.values():
        lst.sort(key=lambda s: s['pos'])
        objective = [s for s in lst if s['type'] != 'short']
        n = len(objective)
        for j, s in enumerate(objective):
            s['diff'] = 'NB' if j < round(0.4 * n) else ('TH' if j < round(0.8 * n) else 'VD')
        for s in lst:
            if s['type'] == 'short': s['diff'] = 'VD'

def vid(q): return hashlib.md5((q['type'] + q['q'] + '|'.join(q.get('options', [])) + q['answer']).encode()).hexdigest()[:10]

_CACHE = {}
def build_one(entry, K):
    src = entry['src']
    variants = {}
    meta = {}
    for k in range(0, K + 1):
        if (src, k) not in _CACHE:
            try: _CACHE[(src, k)] = capture(src, k)
            except Exception as e:
                print('  ! biến thể', k, 'lỗi:', type(e).__name__, str(e)[:80]); _CACHE[(src, k)] = {}
        pr = (_CACHE[(src, k)].get(entry['id']) or {}).get('practice')
        if not pr: continue
        for key, i, lab, q in slots_of(pr):
            if q is None: continue
            sid = '%s-%d' % (''.join(map(str, key)), i)
            if k > 0 and q['images']: continue                 # biến thể mới cần vẽ hình mới: chỉ giữ bản gốc
            meta.setdefault(sid, dict(set=''.join(map(str, key)), pos=i, group=lab, type=q['type']))
            if meta[sid]['type'] != q['type']: continue           # vị trí đổi dạng (hiếm): bỏ biến thể lệch
            v = variants.setdefault(sid, {})
            q['id'] = vid(q)
            v.setdefault(q['id'], q)
    slots = []
    for sid, m in meta.items():
        vs = list(variants.get(sid, {}).values())
        if not vs: continue
        slots.append(dict(m, id=sid, variants=vs))
    tag_levels(slots)
    return slots

def lessons_to_build(ids):
    L = json.load(open(os.path.join(ROOT, 'lessons.json'), encoding='utf-8'))
    L = L if isinstance(L, list) else L['lessons']
    srcmap = {}
    for g in (10, 11, 12):
        d = os.path.join(ROOT, 'content', 'grade%d' % g)
        for f in sorted(os.listdir(d)):
            if not f.endswith('.py') or f.startswith('_'): continue
            t = open(os.path.join(d, f), encoding='utf-8').read()
            for m in re.finditer(r"(?:LL|build)\(\s*'([\w-]+)'|\bid\s*=\s*'([\w-]+)'|^LID\s*=\s*'([\w-]+)'", t, re.M):
                srcmap.setdefault(m.group(1) or m.group(2) or m.group(3), os.path.join(d, f))
    out = []
    for l in L:
        if l.get('grade') in (10, 11, 12) and not l.get('locked') and (not ids or l['id'] in ids) and l['id'] in srcmap:
            out.append(dict(id=l['id'], title=l['title'], grade=l['grade'], no=l.get('no'), src=srcmap[l['id']]))
    missing = [l['id'] for l in L if l.get('grade') in (10, 11, 12) and not l.get('locked') and l['id'] not in srcmap]
    return out, missing

def main():
    args = sys.argv[1:]
    K = int(args[0]) if args and args[0].isdigit() else 6
    ids = set(a for a in args if not a.isdigit())
    todo, missing = lessons_to_build(ids)
    if missing: print('Không tìm thấy tệp nội dung cho:', missing)
    os.makedirs(OUT, exist_ok=True)
    over = {}
    p = os.path.join(OUT, '_levels.json')
    if os.path.exists(p): over = json.load(open(p, encoding='utf-8'))
    summary = []
    vocab = os.path.join(ROOT, 'data', 'vocab.json'); vocab_before = open(vocab, encoding='utf-8').read()
    for e in todo:
        slots = build_one(e, K)
        for s in slots:
            o = over.get(e['id'], {}).get(s['id'])
            if o in ('NB', 'TH', 'VD'): s['diff'] = o
        c = {d: sum(1 for s in slots if s['diff'] == d) for d in ('NB', 'TH', 'VD')}
        nv = sum(len(s['variants']) for s in slots)
        json.dump(dict(id=e['id'], grade=e['grade'], no=e['no'], title=e['title'], plan=dict(NB=8, TH=8, VD=4), slots=slots),
                  open(os.path.join(OUT, e['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        ok = c['NB'] >= 8 and c['TH'] >= 8 and c['VD'] >= 4
        summary.append((e['id'], len(slots), c, nv, ok))
        print('%-16s dạng %3d | NB %2d TH %2d VD %2d | biến thể %4d %s' % (e['id'], len(slots), c['NB'], c['TH'], c['VD'], nv, '' if ok else '  <-- thiếu dạng'))
    if open(vocab, encoding='utf-8').read() != vocab_before: open(vocab, 'w', encoding='utf-8').write(vocab_before)
    json.dump({s[0]: dict(slots=s[1], NB=s[2]['NB'], TH=s[2]['TH'], VD=s[2]['VD'], variants=s[3]) for s in summary},
              open(os.path.join(OUT, '_index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
