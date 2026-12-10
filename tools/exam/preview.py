# Xem thử một đề (kèm đáp án) để rà soát: python tools/exam/preview.py <mã bài> [hạt giống] > /tmp/de.html
import sys, json, random, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
lid = sys.argv[1]; seed = sys.argv[2] if len(sys.argv) > 2 else '1'
b = json.load(open(os.path.join(ROOT, 'exam-bank', lid + '.json'), encoding='utf-8')); r = random.Random(seed)
h = ['<!doctype html><meta charset=utf-8><link rel=stylesheet href="/css/style.css"><style>body{max-width:820px;margin:20px auto;font:16px system-ui}.ok{color:#080;font-weight:700}.sol{color:#555;font-size:14px;margin:4px 0 14px}.bbt td,.bbt th{border:1px solid #ccc;padding:2px 6px;text-align:center}</style><h2>%s</h2>' % b['title']]
for s in b['slots']:
    v = r.choice(s['variants'])
    h.append('<p><b>%s.%d [%s]</b> %s</p>' % (s['part'], s['slot'], s['lv'], v['q']))
    if v['part'] == 1:
        h.append('<ol type=A>' + ''.join('<li class="%s">%s</li>' % ('ok' if i == v['ans'] else '', o) for i, o in enumerate(v['opts'])) + '</ol>')
    elif v['part'] == 2:
        h.append('<ol type=a>' + ''.join('<li>%s <span class=ok>[%s, %s]</span></li>' % (it['s'], 'Đ' if it['ans'] else 'S', it['lv']) for it in v['items']) + '</ol>')
    else:
        h.append('<p class=ok>Đáp án: %s</p>' % v['ans'])
    h.append('<div class=sol>Lời giải: %s</div>' % v['sol'])
print('\n'.join(h))
