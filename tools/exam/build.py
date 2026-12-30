# -*- coding: utf-8 -*-
"""Sinh ngân hàng đề kiểm tra theo bài (CÓ ĐÁP ÁN) – không đưa lên GitHub.
  python tools/exam/build.py [số biến thể mỗi ô = 30] [mã bài ...]
Ra: exam-bank/<mã bài>.json (thư mục ngoài website, đã có trong .gitignore) và data/exam/index.json (công khai, không đáp án).
Tải các tệp exam-bank/*.json lên thư mục Drive "Ngân hàng đề kiểm tra" để máy chủ Apps Script dùng."""
import sys, os, json, random, hashlib, traceback, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core, g12, g12b, g12c, g12d, g12e, g12f, g12g, g10bank, g10x, g10ct, g11, g11b, g11c, g11d, g11e, g11f, g11g
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SETS = {}
SETS.update(g12.LESSONS)   # g12b, g12c… tự đăng kí vào g12.LESSONS qua @lesson


MATH = re.compile(r'\\\((.*?)\\\)', re.S)
NUM = r'(?:\\dfrac\{[^{}]*\}\{[^{}]*\}|\d+(?:\{,\}\d+)?)'
def tidy(t):
    """1n → n, 1\\sin x → \\sin x, \\sqrt[2]{a} → \\sqrt{a}, a+-b → a+(-b), a\\cdot-b → a\\cdot(-b)"""
    t = re.sub(r'(?<![\d,}._c^])1(?=(?:n|x|y|z|t|m|\\pi|\\ln|\\sin|\\cos|\\sqrt)(?![a-z]))', '', t).replace('\\sqrt[2]{', '\\sqrt{')
    t = re.sub(r'(?<==)\(x\)(?=\+)', 'x', t)
    t = re.sub(r'\\cdot\s*\((\d+(?:\{,\}\d+)?)\)', r'\\cdot \1', t)               # a·(5) → a·5
    t = re.sub(r'(?<=\d)-\((\d+)\)', r'-\1', t)                                    # 36-(0) → 36-0
    t = re.sub(r'\+\\dfrac\{-(\d+)\}', r'-\\dfrac{\1}', t)                      # +(-4)/(x+1) → -4/(x+1)
    return re.sub(r'(\+|(?<!\{)-|\\cdot)\s*(-' + NUM + r'(?:[nxt](?:\^\{?\d\}?)?)?)', r'\1(\2)', t)
def clean(x):
    """Trong công thức \\( \\): đổi < > thành \\lt \\gt để không bị trình duyệt hiểu nhầm là thẻ HTML."""
    if isinstance(x, str):
        x = re.sub(r'\(([xt])[+-]0\)', r'\1', x)          # (x+0) → x
        return MATH.sub(lambda mm: '\\(' + tidy(mm.group(1).replace('<', '\\lt ').replace('>', '\\gt ')) + '\\)', x)
    if isinstance(x, list):
        return [clean(y) for y in x]
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    return x


def build(lid, gens, K):
    assert len(gens) == len(core.PLAN), (lid, len(gens))
    slots, problems = [], []
    for si, (g, (part, lv)) in enumerate(zip(gens, core.PLAN)):
        seen, vs, tries = set(), [], 0
        while len(vs) < K and tries < K * 8:
            tries += 1
            r = random.Random('%s|%d|%d' % (lid, si, tries))
            try:
                it = g(r)
            except (ValueError, AssertionError, IndexError, ZeroDivisionError, RecursionError):
                continue
            it = clean(it)
            exp = {'I': 1, 'II': 2, 'III': 3}[part]
            if it['part'] != exp:
                problems.append('%s ô %d: sai phần' % (lid, si + 1)); break
            key = json.dumps(it, ensure_ascii=False, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            it['id'] = hashlib.md5(key.encode()).hexdigest()[:10]
            vs.append(it)
        if len(vs) < max(3, K // 3):
            problems.append('%s ô %d (%s %s): chỉ có %d biến thể' % (lid, si + 1, part, lv, len(vs)))
        slots.append({'slot': si + 1, 'part': part, 'lv': lv, 'variants': vs})
    return slots, problems


G10 = {}


def build_g10(lid, K):
    """Toán 10: dựng ô từ ngân hàng câu hỏi của giáo viên (g10bank) + hàm sinh bù (g10x)."""
    if 'B' not in G10:
        G10['B'] = g10bank.load()
    raw, probs = g10bank.build_lesson(lid, G10['B'], g10x.X, K)
    slots = []
    for si, (part, lv, items) in enumerate(raw):
        vs, seen = [], set()
        for it in items:
            it = g10ct.fix(lid, clean(it))
            key = json.dumps(it, ensure_ascii=False, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            it['id'] = hashlib.md5(key.encode()).hexdigest()[:10]
            vs.append(it)
        slots.append({'slot': si + 1, 'part': part, 'lv': lv, 'variants': vs})
    return slots, probs


def main():
    a = sys.argv[1:]
    K = int(a[0]) if a and a[0].isdigit() else 30
    ids = [x for x in a if not x.isdigit()] or list(SETS)
    if ids == ['g10']:
        ids = list(g10bank.LESSONS)
    if ids == ['g12']:              # 30/12/2026: g12-stats-02 đã có học sinh làm bài → không sinh lại
        ids = [x for x in SETS if x.startswith('g12-') and x != 'g12-stats-02']
    if ids == ['g11']:
        ids = [x for x in SETS if x.startswith('g11-')]
    L = {l['id']: l for l in json.load(open(os.path.join(ROOT, 'lessons.json'), encoding='utf-8'))}
    no = json.load(open(os.path.join(ROOT, 'config', 'model.json'), encoding='utf-8')).get('lessonNo', {})
    outd = os.path.join(ROOT, 'exam-bank'); os.makedirs(outd, exist_ok=True)
    idxp = os.path.join(ROOT, 'data', 'exam', 'index.json'); os.makedirs(os.path.dirname(idxp), exist_ok=True)
    idx = json.load(open(idxp, encoding='utf-8')) if os.path.exists(idxp) else {}
    allp = []
    for lid in ids:
        slots, probs = build_g10(lid, K) if lid in g10bank.LESSONS else build(lid, SETS[lid], K)
        allp += probs
        bank = {'id': lid, 'grade': L[lid]['grade'], 'no': no.get(lid), 'title': L[lid]['title'], 'plan': 'I:12(8NB+4TH) II:4x4 III:6(4TH+2VD)', 'source': 'ngân hàng GV + sinh bù' if lid in g10bank.LESSONS else 'sinh', 'slots': slots}
        json.dump(bank, open(os.path.join(outd, lid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        idx[lid] = {'grade': L[lid]['grade'], 'no': no.get(lid), 'title': L[lid]['title'], 'variants': sum(len(s['variants']) for s in slots)}
        print('%-18s %5d biến thể' % (lid, idx[lid]['variants']))
    json.dump(idx, open(idxp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in allp: print('  !', p)


if __name__ == '__main__':
    main()
