# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 10 (KNTT), dựng từ NGÂN HÀNG CÂU HỎI của giáo viên.

Nguồn (có đáp án, KHÔNG đưa lên GitHub): exam-bank/src/Toan10_HK1.md, exam-bank/src/Toan10_HK2.md
  – mỗi tệp gồm nhiều đề ôn theo chương; mỗi câu có mã, mức độ (NB/TH/VD) và "dạng toán".
Cách dựng đề của một bài:
  1. Mỗi dạng toán được gán cho một bài học (bảng M bên dưới, theo thứ tự SGK).
  2. Gom câu của bài theo ô của đề (core.PLAN: 8 NB + 4 TH trắc nghiệm, 4 đúng/sai, 4 TH + 2 VD trả lời ngắn).
     Câu trắc nghiệm có đáp số là số (và câu hỏi không nhắc tới "phương án nào…") dùng được làm câu trả lời ngắn.
  3. Bài thiếu câu thì lấy thêm câu của các bài TRƯỚC trong cùng chương (kiến thức đã học);
     thiếu câu đúng/sai thì ghép 4 câu của bài thành một câu đúng/sai "bài toán – đáp số";
     vài ô còn trống được bù bằng hàm sinh trong g10x.py.
  4. Mỗi ô nhận các câu cùng dạng (khác số liệu) làm biến thể; mỗi đề lấy ngẫu nhiên một biến thể ở mỗi ô.
Câu trả lời ngắn: đáp số chính xác được đổi về số thập phân vừa 4 ô (thêm lời dặn làm tròn khi cần)."""
import os, re, json, random, collections, math
from fractions import Fraction as F
from core import PLAN, fit4, num

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = [os.path.join(ROOT, 'exam-bank', 'src', f) for f in ('Toan10_HK1.md', 'Toan10_HK2.md')]

# --------------------------------------------------------------------------- dạng toán → bài
M = {
    'g10-logic-01': ['Phủ định lượng từ', 'Kéo theo và đảo', 'Mệnh đề chứa biến', 'Kiểm tra lượng từ', 'Điều kiện mệnh đề đúng với mọi x', 'Lượng từ và tập nghiệm'],
    'g10-sets-01': ['Giao các khoảng', 'Giao hai tập hữu hạn', 'Hiệu hai tập', 'Khoảng và đoạn', 'Phần bù của hợp', 'Số nguyên trong giao', 'Tham số để chứa đoạn', 'Tham số để hai tập rời nhau', 'Tập hợp con', 'Tập nghiệm và tập số', 'Đếm phần tử từ hai điều kiện', 'Đếm tập con chung', 'Giao chứa đúng một phần tử', 'Khoảng, phép toán tập hợp và tham số'],
    'g10-sets-02': ['Ba tập hợp và bao hàm', 'Bài toán hai tập hợp', 'Sơ đồ Ven và khảo sát'],
    'g10-ineq2-01': ['Nhận diện bất phương trình', 'Kiểm tra nghiệm', 'Đường biên', 'Miền nghiệm nửa mặt phẳng', 'Miền nghiệm và đường biên', 'Giá trị biểu thức tuyến tính', 'Chuyển điều kiện sang bất phương trình', 'Giao điểm đường biên với trục', 'Tham số trong miền nghiệm', 'Tối đa một đại lượng'],
    'g10-ineq-sys-01': ['Hệ và điều kiện đồng thời', 'Giao hai đường biên', 'Diện tích miền nghiệm hình chữ nhật', 'Diện tích miền đa giác', 'Đếm điểm nguyên', 'Miền nghiệm và tối ưu', 'Miền đa giác và diện tích', 'Mô hình hóa thời gian và số lượng', 'Pha trộn theo chi phí', 'Tối thiểu chi phí có ràng buộc', 'Tối ưu nguyên với giới hạn', 'Tối ưu sản xuất hai nguồn lực', 'Tối ưu trên miền đa giác'],
    'g10-trig-01': ['Dấu của lượng giác', 'Giá trị lượng giác góc bù', 'Góc bù và hệ thức lượng giác', 'Liên hệ sin cos', 'Tỉ số lượng giác'],
    'g10-trig-02': ['Bán kính nội tiếp', 'Công thức Heron', 'Diện tích từ hai cạnh và góc', 'Diện tích, sin cos và cạnh', 'Giải tam giác bằng định lí sin', 'Hai tuyến đường', 'Heron và hai bán kính', 'Kết hợp Heron và bán kính ngoại tiếp', 'Nửa chu vi', 'Tam giác và bán kính nội tiếp', 'Tính cos từ ba cạnh', 'Từ diện tích tìm đường cao', 'Từ diện tích và điều kiện góc', 'Đo chiều cao gián tiếp', 'Đo chiều cao qua hai vị trí', 'Đo khoảng cách gián tiếp', 'Định lí cosin', 'Định lí sin'],
    # Ngân hàng chương Vectơ dùng tọa độ ⇒ chỉ dựng đề cho Bài 10 và Bài 11
    'g10-vec-04': ['Tọa độ vectơ', 'Tổng vectơ', 'Nhân vectơ với số', 'Hai vectơ cùng hướng', 'Độ dài vectơ', 'Trung điểm', 'Trọng tâm', 'Tìm đỉnh hình bình hành', 'Tổ hợp vectơ', 'Điều kiện cùng phương', 'Phân tích vectơ theo hai hướng', 'Tìm điểm từ điều kiện vectơ', 'Tâm và tổ hợp vectơ', 'Chia đoạn theo tỉ số', 'Tổng hợp hai dịch chuyển', 'Hình bình hành và phân tích vectơ'],
    'g10-vec-05': ['Tích vô hướng', 'Góc giữa hai vectơ', 'Điều kiện vuông góc', 'Tham số và tích vô hướng', 'Điểm trên trục và vuông góc', 'Tổ hợp hai vectơ vuông góc', 'Vectơ, trọng tâm và tích vô hướng'],
    'g10-stats-01': ['Làm tròn số', 'Sai số tuyệt đối', 'Sai số của chu vi', 'Đánh giá sai số tương đối'],
    'g10-stats-02': ['Số trung bình', 'Trung vị', 'Mốt', 'Trung bình sau khi dịch chuyển', 'Trung bình từ bảng tần số', 'Trung vị từ tần số', 'Sửa số liệu và trung bình', 'Gộp hai mẫu', 'Trung bình có trọng số và hiệu chỉnh'],
    'g10-stats-03': ['Khoảng biến thiên', 'Khoảng tứ phân vị', 'Phương sai', 'Độ lệch chuẩn', 'Độ lệch chuẩn từ mẫu', 'Dữ liệu ngoại lệ theo IQR', 'So sánh độ đồng đều', 'So sánh số trung bình và phương sai', 'Tìm dữ liệu thiếu và phương sai', 'Trung vị, tứ phân vị và ngoại lệ'],
    'g10-func-01': ['Giá trị hàm số', 'Hàm số từng đoạn', 'Tập xác định — phân thức', 'Căn thức bậc hai', 'Mô hình chi phí theo bậc', 'Giao điểm đồ thị'],
    'g10-func-02': ['Đỉnh parabol', 'Trục đối xứng', 'Chiều biến thiên', 'Xác định hệ số parabol', 'Hàm bậc hai, cực trị và giao điểm', 'Mô hình hàm bậc hai', 'Mô hình parabol — vòm', 'Mô hình chuyển động — độ cao', 'Tối ưu diện tích', 'Tối ưu doanh thu', 'Lợi nhuận tối thiểu — mô hình', 'Tham số và đếm số nguyên'],
    'g10-func-03': ['Hệ số của tam thức', 'Nghiệm tam thức', 'Đọc bảng xét dấu', 'Bất phương trình bậc hai', 'Tập xác định — tam thức dưới căn', 'Đếm nghiệm nguyên', 'Điều kiện tham số', 'Điều kiện hai nghiệm cùng khoảng'],
    'g10-func-04': ['Phương trình chứa căn'],
    'g10-coord-01': ['Vectơ pháp tuyến', 'Vectơ chỉ phương', 'Điểm thuộc đường thẳng', 'Phương trình đường thẳng qua điểm', 'Đường thẳng song song'],
    'g10-coord-02': ['Góc giữa hai đường thẳng', 'Khoảng cách điểm — đường thẳng', 'Diện tích tam giác theo tọa độ', 'Tối ưu khoảng cách trên đoạn thẳng'],
    'g10-coord-03': ['Tâm đường tròn', 'Bán kính đường tròn', 'Đường tròn dạng khai triển', 'Đường tròn đường kính', 'Vị trí tương đối đường thẳng và đường tròn', 'Dây cung đường tròn', 'Đường tròn và dây cung', 'Tâm đường tròn ngoại tiếp', 'Vùng phủ — khoảng cách nhỏ nhất'],
    'g10-coord-04': ['Elip — trục lớn', 'Tiêu cự elip', 'Hypebol — trục thực', 'Tiêu cự hypebol', 'Parabol — tiêu điểm', 'Elip và mô hình mặt cắt', 'Mặt cắt elip', 'Hypebol — định vị âm thanh', 'Chóa đèn parabol — mô hình hình học'],
    'g10-comb-01': ['Quy tắc cộng', 'Quy tắc nhân', 'Chữ số có chữ số 0', 'Mật mã chẵn không lặp', 'Số đường đi theo lưới', 'Đường đi qua điểm bắt buộc'],
    'g10-comb-02': ['Hoán vị', 'Chỉnh hợp', 'Tổ hợp', 'Chọn người có phân vai', 'Chọn người không phân vai', 'Chỉnh hợp — chọn mã', 'Hoán vị có khối', 'Sắp xếp có vị trí cố định', 'Sắp xếp xen kẽ', 'Tổ hợp có điều kiện', 'Chọn ít nhất một', 'Chọn người tránh cặp xung đột', 'Chọn nhóm có nhiều ràng buộc', 'Chọn tam giác từ hai đường song song', 'Tổ hợp và phân vai', 'Đếm theo điều kiện hàng ghế'],
    'g10-comb-03': ['Nhị thức Newton — số hạng', 'Hệ số nhị thức Newton', 'Tổng hệ số', 'Hệ số của tích đa thức', 'Nhị thức Newton và hệ số'],
    'g10-prob-01': ['Không gian mẫu', 'Gieo đồng xu — không gian mẫu', 'Biến cố chắc chắn', 'Biến cố không thể', 'Số kết quả thuận lợi', 'Xác suất cổ điển', 'Xác suất chọn một phần tử', 'Biến cố đối', 'Biến cố đối — đồng xu', 'Tổng hai xúc xắc', 'Chia hết cho một trong hai số', 'Tích số chẵn', 'Đúng k mặt ngửa', 'Hai điều kiện trên xúc xắc', 'Xác suất trên không gian mẫu có thứ tự'],
    'g10-prob-02': ['Biến cố ít nhất một', 'Chọn hai vật cùng màu', 'Chọn đúng một từ mỗi loại', 'Chọn nhóm có đủ ba loại', 'Không chọn người đã chỉ định', 'Sắp xếp có hai người không cạnh nhau', 'Số tự nhiên chẵn có chữ số khác nhau', 'Xác suất chọn tam giác', 'Xác suất chọn thẻ', 'Xác suất có đúng một cặp kề nhau', 'Xếp xen kẽ ngẫu nhiên', 'Đề ôn tập và số câu đã luyện'],
}
CHAP = [['g10-logic-01', 'g10-sets-01', 'g10-sets-02'], ['g10-ineq2-01', 'g10-ineq-sys-01'], ['g10-trig-01', 'g10-trig-02'],
        ['g10-vec-04', 'g10-vec-05'], ['g10-stats-01', 'g10-stats-02', 'g10-stats-03'],
        ['g10-func-01', 'g10-func-02', 'g10-func-03', 'g10-func-04'], ['g10-coord-01', 'g10-coord-02', 'g10-coord-03', 'g10-coord-04'],
        ['g10-comb-01', 'g10-comb-02', 'g10-comb-03'], ['g10-prob-01', 'g10-prob-02']]
LESSONS = [l for ch in CHAP for l in ch]
FAM2L = {f: l for l, fs in M.items() for f in fs}
# câu có phương án trùng giá trị (ví dụ 5 và 5.0) – bỏ
DROP = {'T10-HK1-C03-D01-P1-Q04', 'T10-HK1-C03-D07-P1-Q05', 'T10-HK1-C03-D08-P1-Q12'}

# --------------------------------------------------------------------------- đọc ngân hàng
H = re.compile(r'^\*\*Câu (\d+)\.\*\* `([^`]+)` — \*\*\[([^\]]+)\]\*\* — (.*)$')


def parse(path):
    L = open(path, encoding='utf-8').read().split('\n')
    Q, A, cur, mode = {}, {}, None, None
    for l in L:
        if l.startswith('#### ĐÁP ÁN'):
            mode, cur = 'ans', None; continue
        if l.startswith('### Đề'):
            mode, cur = 'q', None; continue
        if l.startswith('#### PHẦN') or l.startswith('## '):
            cur = None; continue
        if mode == 'q':
            mm = H.match(l)
            if mm:
                cur = {'id': mm.group(2), 'lv': mm.group(3).split(':')[0].strip(), 'dang': mm.group(4).strip(), 'body': [], 'opts': [], 'items': []}
                Q[cur['id']] = cur; continue
            if cur is None:
                continue
            mo = re.match(r'^- \*\*([A-D])\.\*\* (.*)$', l)
            mi = re.match(r'^- \*\*([a-d])\) \[(\w+)\]\*\* `([^`]+)` — (.*)$', l)
            if mo:
                cur['opts'].append(mo.group(2))
            elif mi:
                cur['items'].append({'lv': mi.group(2), 'id': mi.group(3), 's': mi.group(4)})
            elif l.strip() and not l.startswith('**Đáp số') and l.strip() != 'Trình bày cách giải.':
                cur['body'].append(l)
        elif mode == 'ans':
            mm = re.match(r'^- `([^`]+)` \[(\w+)\]: \*\*(.*?)\*\*(?: — (.*))?$', l)
            if mm:
                A[mm.group(1)] = {'key': mm.group(3), 'expl': mm.group(4) or ''}
    out = {}
    for k, q in Q.items():
        q['part'] = int(re.search(r'-P(\d)-', k).group(1))
        if q['part'] == 2:
            for it in q['items']:
                it['ans'] = A[it['id']]
        else:
            q['ans'] = A[k]
        q['q'] = '\n'.join(q.pop('body'))
        out[k] = q
    return out


def load():
    B = {}
    for p in SRC:
        B.update(parse(p))
    return {k: q for k, q in B.items() if k not in DROP}


# --------------------------------------------------------------------------- giá trị số của đáp án TeX
def tex2py(s):
    s = s.strip().strip('$').strip()
    if re.search(r'[a-zA-Z]', re.sub(r'\\(dfrac|frac|sqrt|pi|cdot|left|right)', '', s)):
        return None
    s = s.replace('\\left', '').replace('\\right', '').replace('{,}', '.').replace('\\cdot', '*').replace('\\pi', ' pi ')
    for _ in range(6):
        s = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        s = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', s)
    if '\\' in s or '{' in s:
        return None
    s = s.replace(',', '.')
    s = re.sub(r'(\d|\))\s*(sqrt|pi|\()', r'\1*\2', s)
    s = re.sub(r'(pi)\s*(\d|sqrt|\()', r'\1*\2', s)
    return s.replace('^', '**')


def val(s):
    p = tex2py(s)
    if p is None:
        return None
    try:
        return float(eval(p, {'sqrt': math.sqrt, 'pi': math.pi, '__builtins__': {}}))
    except Exception:
        return None


def keyval(q):
    return re.sub(r'^[A-D] — ', '', q['ans']['key'])


# --------------------------------------------------------------------------- chuẩn hoá văn bản → HTML + \( \)
def fix_math(t):
    t = t.replace('--', '+').replace('+-', '-')
    t = re.sub(r'(?<=[xy])\s*[-+]\s*0(?![\d{.,])', '', t)        # x-0 → x
    t = re.sub(r'(?<=\d)\.(?=\d)', '{,}', t)            # 5.0 → 5{,}0
    t = re.sub(r'\{,\}0(?!\d)', '', t)                    # 5{,}0 → 5
    return t


def md(t):
    if not t:
        return ''
    t = t.strip()
    # bảng Markdown → bảng HTML
    lines, out, tab = t.split('\n'), [], []
    for l in lines + ['']:
        if l.startswith('|'):
            if not re.match(r'^\|[-| ]+\|$', l):
                tab.append([c.strip() for c in l.strip('|').split('|')])
            continue
        if tab:
            rows = ''.join('<tr>' + ''.join(('<th>%s</th>' if i == 0 else '<td>%s</td>') % c for i, c in enumerate(r)) + '</tr>' for r in tab)
            out.append('<table class="bbt">%s</table>' % rows); tab = []
        if l.strip():
            out.append(l.strip())
    t = ' '.join(out)
    t = re.sub(r'\$\$(.+?)\$\$', lambda m: '\\[' + fix_math(m.group(1)) + '\\]', t)
    t = re.sub(r'\$(.+?)\$', lambda m: '\\(' + fix_math(m.group(1)) + '\\)', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return t


EXPL_FIX = [('Phần chung từ v đến w, cả hai đầu đều thuộc hai tập.', 'Lấy phần chung của hai tập; mỗi đầu mút được lấy khi nó thuộc cả hai tập.'),
            ('Lấy phần chung; v không thuộc B.', 'Lấy phần chung của hai tập, chú ý đầu mút không thuộc B.')]


def expl(t):
    for a, b in EXPL_FIX:
        t = t.replace(a, b)
    return md(t)


def tf_statement(s):
    mm = re.match(r'^(.*?):\s*(đúng|sai)\.?$', s)
    if not mm:
        return md(s)
    return md(mm.group(1) + '.') if mm.group(2) == 'đúng' else 'Khẳng định “%s” là sai.' % md(mm.group(1))


# --------------------------------------------------------------------------- dựng câu theo định dạng đề
def as_mcq(q):
    k = 'ABCD'.index(q['ans']['key'][0])
    return {'part': 1, 'lv': q['lv'], 'q': md(q['q']), 'opts': [md(o) for o in q['opts']], 'ans': k,
            'sol': 'Đáp án %s. %s' % (md(q['opts'][k]), expl(q['ans']['expl'])), 'src': q['id']}


def short_ok(q):
    """Dùng được làm câu trả lời ngắn (đáp số là số, vừa 4 ô sau khi làm tròn, câu hỏi không dựa vào phương án)?"""
    if q['part'] == 2:
        return False
    v = val(keyval(q))
    if v is None:
        return False
    if q['part'] == 1 and REFOPT.search(q['q']):
        return False
    try:
        fit4(v)
    except ValueError:
        return False
    return True


REFOPT = re.compile(r'nào|sau đây|dưới đây|[Cc]họn|[Kk]hẳng định|[Pp]hương án|[Mm]ô tả|đặc điểm|\|')


def as_short(q):
    kv = keyval(q)
    v = val(kv)
    a, word = fit4(v)
    if abs(float(a.replace(',', '.')) - v) < 1e-9:
        word = ''
    qt = md(q['q'])
    sol = expl(q['ans']['expl'])
    if word:
        qt = qt.rstrip()
        end = qt[-1] if qt[-1] in '.?' else ''
        qt = (qt[:-1] if end else qt) + ' (làm tròn kết quả đến %s)%s' % (word, end or '.')
        sol += ' Kết quả: %s \\(\\approx %s\\).' % (md(kv), a.replace(',', '{,}'))
    else:
        sol += ' Đáp số: %s.' % md(kv)
    return {'part': 3, 'lv': q['lv'], 'q': qt, 'ans': a, 'sol': sol, 'src': q['id']}


def as_tf(q):
    items = [{'s': tf_statement(i['s']), 'ans': i['ans']['key'] == 'Đúng', 'lv': i['lv']} for i in q['items']]
    sol = ' '.join('%s) %s. %s' % ('abcd'[j], i['ans']['key'], expl(i['ans']['expl'])) for j, i in enumerate(q['items']))
    return {'part': 2, 'q': md(q['q']), 'items': items, 'sol': sol, 'src': q['id']}


def perturb(rng, v):
    """Đáp số sai cho câu đúng/sai ghép (chỉ với đáp số nguyên)."""
    d = rng.choice([-3, -2, -1, 1, 2, 3, 4])
    return int(v) + d if abs(v) > 3 else int(v) + abs(d)


def composite_tf(rng, parts):
    """Ghép 4 câu (MCQ hoặc trả lời ngắn số nguyên) thành một câu đúng/sai 'bài toán – đáp số'."""
    items, sols = [], []
    for j, q in enumerate(parts):
        right = keyval(q)
        truth = rng.random() < .5
        if truth:
            shown = right
        elif q['part'] == 1:
            k = 'ABCD'.index(q['ans']['key'][0])
            shown = rng.choice([o for i, o in enumerate(q['opts']) if i != k])
        else:
            shown = '$%d$' % perturb(rng, val(right))
        items.append({'s': '%s Đáp số: %s.' % (md(q['q']).rstrip(), md(shown)), 'ans': truth, 'lv': q['lv']})
        sols.append('%s) %s. %s Đáp số đúng: %s.' % ('abcd'[j], 'Đúng' if truth else 'Sai', expl(q['ans']['expl']), md(right)))
    return {'part': 2, 'q': 'Mỗi ý dưới đây nêu một bài toán kèm một đáp số. Xét tính đúng/sai của đáp số trong từng ý.',
            'items': items, 'sol': ' '.join(sols), 'src': '+'.join(q['id'] for q in parts)}


# --------------------------------------------------------------------------- phân câu vào ô
NEED = collections.OrderedDict([('I-NB', 8), ('I-TH', 4), ('TF', 4), ('III-TH', 4), ('III-VD', 2)])


def spread(items, n):
    """Chia các câu vào n ô: ưu tiên mỗi ô một dạng toán; dạng nhiều câu được tách cho nhiều ô."""
    fams = collections.OrderedDict()
    for q in items:
        fams.setdefault(q.get('_fam', q.get('dang', '?')), []).append(q)
    slots = [[] for _ in range(n)]
    if not fams:
        return slots
    if len(fams) >= n:
        for f, qs in sorted(fams.items(), key=lambda kv: -len(kv[1])):
            i = min(range(n), key=lambda j: len(slots[j]))
            slots[i] += qs
        return slots
    # ít dạng hơn số ô: chia số ô theo kích thước dạng (mỗi dạng ≥ 1 ô)
    sizes = {f: len(qs) for f, qs in fams.items()}
    share = {f: 1 for f in fams}
    for _ in range(n - len(fams)):
        f = max(fams, key=lambda f: sizes[f] / (share[f] + 1) if sizes[f] > share[f] else -1)
        if sizes[f] <= share[f]:
            break
        share[f] += 1
    i = 0
    for f, qs in fams.items():
        for k, q in enumerate(qs):
            slots[i + k % share[f]].append(q)
        i += share[f]
    return slots


def build_lesson(lid, B, extra, K=30):
    """Trả về (slots, problems) theo đúng thứ tự core.PLAN."""
    ch = next(c for c in CHAP if lid in c)
    prev = list(reversed(ch[:ch.index(lid)]))          # bài trước trong chương, gần nhất trước
    rng = random.Random('g10|' + lid)
    by = collections.defaultdict(list)
    for q in B.values():
        by[FAM2L[q['dang']]].append(q)
    for l in by:
        rng.shuffle(by[l])
    used, probs = set(), []

    def pool(l, kind):
        res = []
        for q in by[l]:
            if q['id'] in used:
                continue
            if kind == 'I-NB' and q['part'] == 1 and q['lv'] == 'NB':
                res.append(q)
            elif kind == 'I-TH' and q['part'] == 1 and (q['lv'] == 'TH' or (q['lv'] == 'VD' and not short_ok(q))):
                res.append(q)
            elif kind == 'TF' and q['part'] == 2:
                res.append(q)
            elif kind == 'III-TH' and q['lv'] in ('NB', 'TH') and q['part'] in (3, 4) and short_ok(q):
                res.append(q)
            elif kind == 'III-VD' and q['lv'] == 'VD' and q['part'] in (1, 3, 4) and short_ok(q):
                res.append(q)
        return res

    chosen = {}
    for kind, n in NEED.items():
        if kind == 'TF':
            continue
        got = pool(lid, kind)
        for l in prev:                                   # bổ sung từ bài trước khi còn ít
            if len(got) >= 2 * n:
                break
            got += pool(l, kind)
        for q in got:
            used.add(q['id'])
        chosen[kind] = got
    # trả lời ngắn còn thiếu: lấy câu trắc nghiệm đáp số là số của bài (đổi sang trả lời ngắn)
    for kind, lvs in (('III-TH', ('NB', 'TH')), ('III-VD', ('VD', 'TH'))):
        n = NEED[kind]
        if len(chosen[kind]) < 2 * n:
            spare = [q for q in by[lid] if q['id'] not in used and q['part'] == 1 and q['lv'] in lvs and short_ok(q)]
            keepI = {'I-NB': 2 * NEED['I-NB'], 'I-TH': 2 * NEED['I-TH']}
            for k2 in ('I-TH', 'I-NB'):
                extra_q = chosen[k2][keepI[k2]:]
                spare += [q for q in extra_q if q['lv'] in lvs and short_ok(q)]
            take = spare[:2 * n - len(chosen[kind])]
            for q in take:
                for k2 in ('I-NB', 'I-TH'):
                    if q in chosen[k2]:
                        chosen[k2].remove(q)
                used.add(q['id'])
            chosen[kind] += take
    # đúng/sai
    tfs = pool(lid, 'TF')
    for l in prev:
        if len(tfs) >= 8:
            break
        tfs += pool(l, 'TF')
    tf_items = [as_tf(q) for q in tfs]
    for q in tfs:
        used.add(q['id'])
    tf_fams = [q['dang'] for q in tfs]
    if len(tf_items) < 4 and 'TF' not in extra.get(lid, {}):   # ghép câu đúng/sai từ câu còn dư của bài
        # Phần I giữ khoảng một nửa số câu dư (ít nhất 1 câu/ô), phần còn lại dành cho câu ghép
        keep = {k: NEED[k] + (len(chosen[k]) - NEED[k] + 1) // 2 for k in ('I-NB', 'I-TH')}
        spareI = {k: [q for q in chosen[k][keep[k]:] if q['id'] in {x['id'] for x in by[lid]}] for k in ('I-NB', 'I-TH')}
        sp = {'NB': list(spareI['I-NB']), 'TH': list(spareI['I-TH']),
              'VD': [q for q in by[lid] if q['id'] not in used and q['lv'] == 'VD' and q['part'] in (3, 4) and val(keyval(q)) is not None and float(val(keyval(q))).is_integer() and '|' not in q['q']]}
        sp['TH'] += [q for q in by[lid] if q['id'] not in used and q['lv'] in ('TH', 'NB') and q['part'] in (3, 4) and val(keyval(q)) is not None and float(val(keyval(q))).is_integer() and '|' not in q['q']]
        for k in sp:
            sp[k] = [q for q in sp[k] if '|' not in q['q']]
        made = 0
        while len(tf_items) < 8:
            want = [('NB', 'TH'), ('NB', 'TH'), ('TH', 'NB'), ('VD', 'TH')]
            parts = []
            for w in want:
                src = next((sp[x] for x in w if sp[x]), None)
                if src is None:
                    break
                parts.append(src.pop())
            if len(parts) < 4:
                break
            for q in parts:
                used.add(q['id'])
                for k2 in ('I-NB', 'I-TH'):
                    if q in chosen[k2]:
                        chosen[k2].remove(q)
            tf_items.append(composite_tf(rng, parts)); tf_fams.append('ghép %d' % made); made += 1
    for it, f in zip(tf_items, tf_fams):
        it['_fam'] = f
    # đổi sang định dạng đề
    conv = {'I-NB': as_mcq, 'I-TH': as_mcq, 'III-TH': as_short, 'III-VD': as_short}
    final = {}
    for kind in ('I-NB', 'I-TH', 'III-TH', 'III-VD'):
        lst = []
        for q in chosen[kind]:
            it = conv[kind](q); it['_fam'] = q['dang']; lst.append(it)
        final[kind] = lst
    final['TF'] = tf_items
    # hàm sinh bù (g10x.py)
    for kind, gens in extra.get(lid, {}).items():
        for gi, g in enumerate(gens):
            seen = set()
            for t in range(K * 4):
                if len(seen) >= K // 2:
                    break
                r = random.Random('%s|x|%s|%d|%d' % (lid, kind, gi, t))
                try:
                    it = g(r)
                except (ValueError, AssertionError, ZeroDivisionError, IndexError):
                    continue
                key = json.dumps(it, sort_keys=True, ensure_ascii=False)
                if key in seen:
                    continue
                seen.add(key)
                it['_fam'] = 'sinh:%s:%d' % (kind, gi)
                final[kind].append(it)
    slots = []
    order = [('I-NB', 'I', 'NB'), ('I-TH', 'I', 'TH'), ('TF', 'II', 'NB,NB,TH,VD'), ('III-TH', 'III', 'TH'), ('III-VD', 'III', 'VD')]
    for kind, part, lv in order:
        n = NEED[kind]
        for s in spread(final[kind], n):
            if not s:
                probs.append('%s: ô %s trống' % (lid, kind))
            elif len(s) < 2:
                probs.append('%s: ô %s chỉ có 1 biến thể' % (lid, kind))
            for it in s:
                it.pop('_fam', None)
            slots.append((part, lv, s))
    assert [(p, l) for p, l, _ in slots] == PLAN, lid
    return slots, probs
