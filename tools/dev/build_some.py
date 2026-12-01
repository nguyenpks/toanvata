# -*- coding: utf-8 -*-
"""Dựng lại MỘT SỐ bài (nhanh hơn build_all.py) mà không xáo trộn thứ tự các lớp khác trong lessons.json.

    python tools/dev/build_some.py content/grade8/g8-quadrilaterals-01.py content/grade8/g8-quadrilaterals-02.py

Sau khi dựng: kiểm tra mục của các lớp khác trong lessons.json giữ nguyên, các bài của lớp vừa dựng
được xếp ngay trước lớp kế tiếp."""
import sys, os, runpy, json, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools')); os.chdir(ROOT)
import mb_model

files = sys.argv[1:]
if not files: sys.exit(__doc__)
grades = {int(re.search(r'grade(\d+)', f).group(1)) for f in files}
assert len(grades) == 1, 'mỗi lần chỉ dựng bài của một lớp'
G = grades.pop(); pre = 'g%d-' % G
LJ = os.path.join(ROOT, 'lessons.json')
a = json.load(open(LJ, encoding='utf-8'))
for f in files: runpy.run_path(f)
mb_model.sync_lessons_json()
b = json.load(open(LJ, encoding='utf-8'))
mine = [x for x in b if x['id'].startswith(pre)]
bm = {x['id']: x for x in b}
old = [bm.get(x['id'], x) for x in a if not x['id'].startswith(pre)]
i = next((k for k, x in enumerate(old) if x['grade'] > G), len(old))
res = old[:i] + mine + old[i:]
json.dump(res, open(LJ, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('lớp %d:' % G, [x['id'] for x in mine])
print('các lớp khác giữ nguyên:', [x for x in res if not x['id'].startswith(pre)] == [x for x in a if not x['id'].startswith(pre)])
