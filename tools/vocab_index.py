# -*- coding: utf-8 -*-
"""Lập chỉ mục TỪ VỰNG → BÀI HỌC cho trang Từ vựng (10/12/2026).
Quét các trang bài học đã dựng (lessons/**.html), ghi nhận thuật ngữ nào xuất hiện ở bài nào (thẻ mbl-term, data-en).
Kết quả: data/vocab-index.json = {"<id từ vựng>": ["<mã bài>", ...]}. Trang Từ vựng dùng để lọc theo lớp và theo bài.
Chạy lại sau khi dựng bài:  python tools/vocab_index.py"""
import os, re, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open(os.path.join(ROOT, 'data', 'vocab.json'), encoding='utf-8'))
L = json.load(open(os.path.join(ROOT, 'lessons.json'), encoding='utf-8'))
by_term, by_vi = {}, {}
for v in V:
    by_term.setdefault(v['term'].lower(), []).append(v['id'])
    by_vi.setdefault(v['vi'].lower(), []).append(v['id'])
TERM = re.compile(r'<b class="mbl-term"[^>]*data-en="([^"]*)"[^>]*>(.*?)</b>', re.S)
idx = {}
for l in L:
    if l.get('locked'): continue
    p = os.path.join(ROOT, l['path'])
    if not os.path.exists(p): continue
    t = open(p, encoding='utf-8').read()
    for en, shown in TERM.findall(t):
        ids = by_vi.get(html.unescape(re.sub(r'<[^>]+>', '', shown)).strip().lower()) or by_term.get(html.unescape(en).lower()) or []
        for i in ids:
            if l['id'] not in idx.setdefault(i, []): idx[i].append(l['id'])
json.dump(idx, open(os.path.join(ROOT, 'data', 'vocab-index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('Từ vựng có gắn bài: %d / %d' % (len(idx), len(V)))
