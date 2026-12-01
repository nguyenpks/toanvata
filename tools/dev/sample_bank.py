# -*- coding: utf-8 -*-
"""Thử nhanh một bộ sinh câu hỏi (tools/sp_g*.py) mà không vẽ hình: chạy mỗi hàm sinh 300 lần, báo hàm hay lỗi assert,
hàm ít đề khác nhau, MCQ có phương án trùng; rồi in số câu mỗi mức và (tuỳ chọn) đề của một mức.

    MOD=sp_g8b python tools/dev/sample_bank.py <TÊN_NHÓM> <seed,seed,...> [mức]
    ví dụ: MOD=sp_g8b python tools/dev/sample_bank.py L13_GROUPS 1,2,3 2"""
import sys, os, random, importlib, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mb_pgf
mb_pgf.texsvg = lambda body, pre=None: 'stub.svg'
import fig2d; fig2d.texsvg = mb_pgf.texsvg
mod = importlib.import_module(os.environ.get('MOD', 'sp_g8'))
if hasattr(mod, 'texsvg'): mod.texsvg = mb_pgf.texsvg
from sp_g9 import BANK
G = getattr(mod, sys.argv[1])
for g in G:
    for k, b in g:
        bad = 0; stems = set()
        for s in range(300):
            r = random.Random(s)
            try: q = b(r, s % 3 + 1)
            except AssertionError: bad += 1; continue
            stems.add(q['en'])
            if k == 'mcq': assert len(set(q['opts'])) == 4, (b.__name__, q['opts'])
            if k == 'tf': assert q['ans'] in (True, False)
        if bad > 60: print('many asserts', b.__name__, bad)
        if len(stems) < 6: print('few stems', b.__name__, len(stems))
S = BANK(G, seeds=tuple(int(x) for x in sys.argv[2].split(',')))
print({k: [len(x) for x in v] for k, v in S.items()})
if len(sys.argv) > 3:
    for grp in S[int(sys.argv[3])]:
        for it in grp:
            m = re.search(r'class="en"[^>]*>(.*?)</', it, re.S); print('-', re.sub('<[^>]+>', '', m.group(1))[:300] if m else it[:200])
