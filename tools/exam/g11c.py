# -*- coding: utf-8 -*-
"""Đề kiểm tra theo bài – Toán 11 HK1, Chương IV: Quan hệ song song trong không gian (Bài 10–14).
Dạng câu bám đề cương ôn tập HK1. Câu khái niệm được sinh từ kho mệnh đề đúng/sai (mỗi mệnh đề có bản đúng và bản sai),
câu tính toán có số liệu do máy tự sinh."""
from fractions import Fraction as F
import math
from core import num, m, mcq, tf, short, pick, nz, fit4
from g12 import lesson

TF = lambda r: r.random() < .5


def sa(q, v, sol, lv):
    a, w = fit4(float(v))
    if abs(float(v) - float(a.replace(',', '.'))) > 1e-9:
        q = q.rstrip('.?') + ' (làm tròn kết quả đến %s)%s' % (w, '?' if q.rstrip().endswith('?') else '.')
    return short(q, a, sol, lv)


def C(n, k):
    return math.comb(n, k)


# ---------------------------------------------------------------- bối cảnh hình và kho mệnh đề
NAMES = [('M', 'N', 'P'), ('E', 'F', 'K'), ('I', 'J', 'K'), ('M', 'N', 'Q')]


def ctx_pyr(r):
    """Hình chóp S.ABCD đáy hình bình hành tâm O; M, N, P lần lượt là trung điểm SA, SB, SC."""
    M, N, P = pick(r, NAMES)
    intro = ('Cho hình chóp \\(S.ABCD\\) có đáy \\(ABCD\\) là hình bình hành tâm \\(O\\). Gọi \\(%s, %s, %s\\) lần lượt là trung điểm của \\(SA, SB, SC\\).' % (M, N, P))
    f = [  # (mức, mệnh đề đúng, mệnh đề sai)
        ('NB', '\\(%s%s\\parallel AB\\)' % (M, N), '\\(%s%s\\parallel BC\\)' % (M, N)),
        ('NB', '\\(%s%s\\parallel AC\\)' % (M, P), '\\(%s%s\\parallel BD\\)' % (M, P)),
        ('NB', 'Hai đường thẳng \\(SA\\) và \\(CD\\) chéo nhau', 'Hai đường thẳng \\(SA\\) và \\(CD\\) cắt nhau'),
        ('NB', 'Hai đường thẳng \\(AB\\) và \\(CD\\) song song', 'Hai đường thẳng \\(AB\\) và \\(CD\\) chéo nhau'),
        ('NB', 'Giao tuyến của hai mặt phẳng \\((SAC)\\) và \\((SBD)\\) là đường thẳng \\(SO\\)', 'Giao tuyến của hai mặt phẳng \\((SAC)\\) và \\((SBD)\\) là đường thẳng \\(SA\\)'),
        ('NB', '\\(%s%s=\\dfrac12 AB\\)' % (M, N), '\\(%s%s=AB\\)' % (M, N)),
        ('TH', 'Đường thẳng \\(%s%s\\) song song với mặt phẳng \\((ABCD)\\)' % (M, N), 'Đường thẳng \\(%s%s\\) cắt mặt phẳng \\((ABCD)\\)' % (M, N)),
        ('TH', 'Đường thẳng \\(%s%s\\) song song với mặt phẳng \\((SCD)\\)' % (M, N), 'Đường thẳng \\(%s%s\\) cắt mặt phẳng \\((SCD)\\)' % (M, N)),
        ('TH', 'Giao tuyến của \\((SAB)\\) và \\((SCD)\\) là đường thẳng đi qua \\(S\\) và song song với \\(AB\\)', 'Giao tuyến của \\((SAB)\\) và \\((SCD)\\) là đường thẳng đi qua \\(S\\) và song song với \\(AD\\)'),
        ('TH', 'Giao tuyến của \\((SAD)\\) và \\((SBC)\\) là đường thẳng đi qua \\(S\\) và song song với \\(AD\\)', 'Giao tuyến của \\((SAD)\\) và \\((SBC)\\) là đường thẳng \\(SO\\)'),
        ('TH', '\\(O%s\\parallel SC\\)' % M, '\\(O%s\\parallel SB\\)' % M),
        ('TH', '\\(O%s\\parallel SD\\)' % N, '\\(O%s\\parallel SA\\)' % N),
        ('VD', 'Mặt phẳng \\((%s%s%s)\\) song song với mặt phẳng \\((ABCD)\\)' % (M, N, P), 'Mặt phẳng \\((%s%s%s)\\) cắt mặt phẳng \\((ABCD)\\)' % (M, N, P)),
        ('VD', 'Đường thẳng \\(O%s\\) song song với mặt phẳng \\((SCD)\\)' % M, 'Đường thẳng \\(O%s\\) cắt mặt phẳng \\((SCD)\\)' % M),
        ('VD', 'Mặt phẳng \\((O%s%s)\\) song song với mặt phẳng \\((SCD)\\)' % (M, N), 'Mặt phẳng \\((O%s%s)\\) song song với mặt phẳng \\((SAB)\\)' % (M, N)),
        ('VD', 'Mặt phẳng \\((%s%s%s)\\) cắt đoạn thẳng \\(SD\\) tại trung điểm của \\(SD\\)' % (M, N, P), 'Mặt phẳng \\((%s%s%s)\\) đi qua điểm \\(D\\)' % (M, N, P)),
        ('NB', 'Đường thẳng \\(%s%s\\) nằm trong mặt phẳng \\((SAB)\\)' % (M, N), 'Đường thẳng \\(%s%s\\) nằm trong mặt phẳng \\((SBC)\\)' % (M, N)),
        ('NB', 'Giao tuyến của hai mặt phẳng \\((SAB)\\) và \\((SBC)\\) là đường thẳng \\(SB\\)', 'Giao tuyến của hai mặt phẳng \\((SAB)\\) và \\((SBC)\\) là đường thẳng \\(AC\\)'),
        ('NB', 'Điểm \\(O\\) thuộc mặt phẳng \\((SBD)\\)', 'Điểm \\(O\\) thuộc mặt phẳng \\((SAB)\\)'),
        ('TH', 'Giao tuyến của \\((%sBD)\\) và \\((SAC)\\) là đường thẳng \\(%sO\\)' % (M, M), 'Giao tuyến của \\((%sBD)\\) và \\((SAC)\\) là đường thẳng \\(SO\\)' % M),
        ('TH', 'Đường thẳng \\(%s%s\\) cắt \\(SO\\) tại trung điểm của \\(SO\\)' % (M, P), 'Đường thẳng \\(%s%s\\) cắt \\(SO\\) tại trọng tâm tam giác \\(SAC\\)' % (M, P)),
        ('TH', 'Giao điểm của đường thẳng \\(A%s\\) và mặt phẳng \\((SBD)\\) là trọng tâm tam giác \\(SAC\\)' % P, 'Giao điểm của đường thẳng \\(A%s\\) và mặt phẳng \\((SBD)\\) là điểm \\(O\\)' % P),
        ('VD', 'Đường thẳng \\(D%s\\) cắt mặt phẳng \\((SAC)\\) tại trọng tâm tam giác \\(SAC\\)' % N, 'Đường thẳng \\(D%s\\) cắt mặt phẳng \\((SAC)\\) tại trung điểm của \\(SO\\)' % N),
        ('VD', 'Ba đường thẳng \\(A%s, C%s, SO\\) cùng đi qua một điểm' % (P, M), 'Ba đường thẳng \\(A%s, C%s, SO\\) không cùng đi qua một điểm' % (P, M)),
        ('VD', 'Giao tuyến của \\((%sCD)\\) và \\((SAB)\\) là đường thẳng đi qua \\(%s\\) và song song với \\(AB\\)' % (M, M), 'Giao tuyến của \\((%sCD)\\) và \\((SAB)\\) là đường thẳng \\(%sB\\)' % (M, M)),
        ('VD', 'Gọi \\(T\\) là trung điểm của \\(SD\\); tứ giác \\(%s%s%sT\\) là hình bình hành' % (M, N, P), 'Gọi \\(T\\) là trung điểm của \\(SD\\); hai đường thẳng \\(%s%s\\) và \\(%sT\\) chéo nhau' % (M, N, P)),
    ]
    return intro, f


def ctx_tet(r):
    """Tứ diện ABCD; M, N trung điểm AB, AC; G1, G2 trọng tâm các tam giác ABC, ABD."""
    M, N = pick(r, [('M', 'N'), ('E', 'F'), ('I', 'J'), ('P', 'Q')])
    intro = 'Cho tứ diện \\(ABCD\\). Gọi \\(%s, %s\\) lần lượt là trung điểm của \\(AB, AC\\); \\(G_1, G_2\\) lần lượt là trọng tâm các tam giác \\(ABC, ABD\\).' % (M, N)
    f = [
        ('NB', '\\(%s%s\\parallel BC\\)' % (M, N), '\\(%s%s\\parallel AD\\)' % (M, N)),
        ('NB', 'Hai đường thẳng \\(AB\\) và \\(CD\\) chéo nhau', 'Hai đường thẳng \\(AB\\) và \\(CD\\) cắt nhau'),
        ('NB', 'Tứ diện \\(ABCD\\) có \\(6\\) cạnh', 'Tứ diện \\(ABCD\\) có \\(4\\) cạnh'),
        ('NB', 'Bốn điểm \\(A, B, C, D\\) không cùng thuộc một mặt phẳng', 'Bốn điểm \\(A, B, C, D\\) cùng thuộc một mặt phẳng'),
        ('NB', '\\(%s%s=\\dfrac12 BC\\)' % (M, N), '\\(%s%s=\\dfrac13 BC\\)' % (M, N)),
        ('TH', 'Đường thẳng \\(%s%s\\) song song với mặt phẳng \\((BCD)\\)' % (M, N), 'Đường thẳng \\(%s%s\\) nằm trong mặt phẳng \\((BCD)\\)' % (M, N)),
        ('TH', 'Giao tuyến của \\((%s%sD)\\) và \\((BCD)\\) là đường thẳng đi qua \\(D\\) và song song với \\(BC\\)' % (M, N), 'Giao tuyến của \\((%s%sD)\\) và \\((BCD)\\) là đường thẳng \\(CD\\)' % (M, N)),
        ('TH', 'Giao tuyến của hai mặt phẳng \\((ACD)\\) và \\((BCD)\\) là \\(CD\\)', 'Giao tuyến của hai mặt phẳng \\((ACD)\\) và \\((BCD)\\) là \\(AB\\)'),
        ('TH', 'Đường thẳng \\(D%s\\) cắt mặt phẳng \\((ABC)\\) tại \\(%s\\)' % (N, N), 'Đường thẳng \\(D%s\\) song song với mặt phẳng \\((ABC)\\)' % N),
        ('VD', '\\(G_1G_2\\parallel CD\\)', '\\(G_1G_2\\parallel AB\\)'),
        ('VD', '\\(G_1G_2=\\dfrac13 CD\\)', '\\(G_1G_2=\\dfrac12 CD\\)'),
        ('VD', 'Đường thẳng \\(G_1G_2\\) song song với mặt phẳng \\((BCD)\\)', 'Đường thẳng \\(G_1G_2\\) cắt mặt phẳng \\((BCD)\\)'),
        ('VD', 'Mặt phẳng đi qua \\(%s\\), song song với \\(BC\\) và \\(AD\\) cắt các mặt của tứ diện theo bốn giao tuyến tạo thành hình bình hành' % M, 'Mặt phẳng đi qua \\(%s\\), song song với \\(BC\\) và \\(AD\\) chỉ cắt ba mặt của tứ diện' % M),
        ('NB', 'Điểm \\(%s\\) thuộc mặt phẳng \\((ABD)\\)' % M, 'Điểm \\(%s\\) thuộc mặt phẳng \\((BCD)\\)' % M),
        ('NB', 'Hai đường thẳng \\(AB\\) và \\(CD\\) không cùng nằm trong một mặt phẳng', 'Hai đường thẳng \\(AB\\) và \\(CD\\) cùng nằm trong một mặt phẳng'),
        ('TH', 'Giao tuyến của \\((%sCD)\\) và \\((ABC)\\) là đường thẳng \\(%sC\\)' % (M, M), 'Giao tuyến của \\((%sCD)\\) và \\((ABC)\\) là đường thẳng \\(CD\\)' % M),
        ('VD', 'Giao tuyến của \\((%sCD)\\) và \\((%sBD)\\) là đường thẳng \\(DG_1\\)' % (M, N), 'Giao tuyến của \\((%sCD)\\) và \\((%sBD)\\) là đường thẳng \\(%s%s\\)' % (M, N, M, N)),
        ('VD', 'Đường thẳng \\(G_1G_2\\) nằm trong mặt phẳng \\((%sCD)\\)' % M, 'Đường thẳng \\(G_1G_2\\) nằm trong mặt phẳng \\((ABC)\\)'),
        ('VD', 'Hai đường thẳng \\(CG_2\\) và \\(DG_1\\) cắt nhau', 'Hai đường thẳng \\(CG_2\\) và \\(DG_1\\) không có điểm chung'),
    ]
    return intro, f


def ctx_prism(r):
    intro = 'Cho hình lăng trụ tam giác \\(ABC.A\'B\'C\'\\).'
    f = [
        ('NB', 'Hai mặt phẳng \\((ABC)\\) và \\((A\'B\'C\')\\) song song', 'Hai mặt phẳng \\((ABC)\\) và \\((A\'B\'C\')\\) cắt nhau'),
        ('NB', '\\(AA\'\\parallel CC\'\\)', '\\(AA\'\\) và \\(CC\'\\) chéo nhau'),
        ('NB', 'Các mặt bên của hình lăng trụ là hình bình hành', 'Các mặt bên của hình lăng trụ là tam giác'),
        ('NB', 'Hình lăng trụ có \\(9\\) cạnh', 'Hình lăng trụ có \\(6\\) cạnh'),
        ('TH', 'Đường thẳng \\(BC\\) song song với mặt phẳng \\((A\'B\'C\')\\)', 'Đường thẳng \\(BC\\) cắt mặt phẳng \\((A\'B\'C\')\\)'),
        ('TH', 'Đường thẳng \\(AA\'\\) song song với mặt phẳng \\((BCC\'B\')\\)', 'Đường thẳng \\(AA\'\\) cắt mặt phẳng \\((BCC\'B\')\\)'),
        ('TH', 'Hai đường thẳng \\(AB\'\\) và \\(A\'B\\) cắt nhau tại trung điểm của mỗi đường', 'Hai đường thẳng \\(AB\'\\) và \\(A\'B\\) chéo nhau'),
        ('VD', 'Đường thẳng \\(A\'B\\) cắt mặt phẳng \\((ACC\'A\')\\)', 'Đường thẳng \\(A\'B\\) song song với mặt phẳng \\((ACC\'A\')\\)'),
        ('VD', 'Gọi \\(G, G\'\\) là trọng tâm hai đáy \\(ABC, A\'B\'C\'\\); khi đó \\(GG\'\\parallel AA\'\\)', 'Gọi \\(G, G\'\\) là trọng tâm hai đáy \\(ABC, A\'B\'C\'\\); khi đó \\(GG\'\\) cắt \\(AA\'\\)'),
        ('NB', '\\(BC\\parallel B\'C\'\\)', '\\(BC\\) và \\(B\'C\'\\) chéo nhau'),
        ('NB', '\\(AB\\) và \\(CC\'\\) chéo nhau', '\\(AB\\) và \\(CC\'\\) cắt nhau'),
        ('TH', 'Giao tuyến của \\((A\'BC)\\) và \\((A\'B\'C\')\\) là đường thẳng đi qua \\(A\'\\) và song song với \\(BC\\)', 'Giao tuyến của \\((A\'BC)\\) và \\((A\'B\'C\')\\) là đường thẳng \\(B\'C\'\\)'),
        ('VD', 'Giao tuyến của \\((AB\'C\')\\) và \\((A\'BC)\\) song song với \\(BC\\)', 'Giao tuyến của \\((AB\'C\')\\) và \\((A\'BC)\\) song song với \\(AA\'\\)'),
    ]
    return intro, f


def ctx_box12(r):
    _, f = ctx_box(r)
    return 'Cho hình hộp chữ nhật \\(ABCD.A\'B\'C\'D\'\\).', [tuple(s.replace('hình hộp đều là hình bình hành', 'hình hộp chữ nhật đều là hình chữ nhật').replace('hình hộp đều là hình vuông', 'hình hộp chữ nhật luôn là hình vuông').replace('Hình hộp có', 'Hình hộp chữ nhật có') for s in x) for x in f]


def ctx_box(r):
    intro = 'Cho hình hộp \\(ABCD.A\'B\'C\'D\'\\).'
    f = [
        ('NB', 'Hai mặt phẳng \\((ABB\'A\')\\) và \\((DCC\'D\')\\) song song', 'Hai mặt phẳng \\((ABB\'A\')\\) và \\((BCC\'B\')\\) song song'),
        ('NB', 'Các mặt của hình hộp đều là hình bình hành', 'Các mặt của hình hộp đều là hình vuông'),
        ('NB', 'Hình hộp có \\(12\\) cạnh', 'Hình hộp có \\(8\\) cạnh'),
        ('NB', 'Hai mặt phẳng \\((ABCD)\\) và \\((A\'B\'C\'D\')\\) song song', 'Hai mặt phẳng \\((ABCD)\\) và \\((A\'B\'C\'D\')\\) cắt nhau'),
        ('TH', 'Bốn đường chéo \\(AC\', BD\', CA\', DB\'\\) cắt nhau tại trung điểm của mỗi đường', 'Hai đường chéo \\(AC\'\\) và \\(BD\'\\) chéo nhau'),
        ('TH', 'Đường thẳng \\(A\'C\'\\) song song với mặt phẳng \\((ABCD)\\)', 'Đường thẳng \\(A\'C\'\\) cắt mặt phẳng \\((ABCD)\\)'),
        ('TH', 'Tứ giác \\(ACC\'A\'\\) là hình bình hành', 'Tứ giác \\(ACC\'A\'\\) là hình thang không phải hình bình hành'),
        ('VD', 'Mặt phẳng \\((A\'BD)\\) song song với mặt phẳng \\((CB\'D\')\\)', 'Mặt phẳng \\((A\'BD)\\) song song với mặt phẳng \\((A\'B\'C\'D\')\\)'),
        ('VD', 'Đường thẳng \\(BD\\) song song với mặt phẳng \\((CB\'D\')\\)', 'Đường thẳng \\(BD\\) cắt mặt phẳng \\((CB\'D\')\\)'),
        ('NB', 'Đường thẳng \\(AB\\) song song với mặt phẳng \\((A\'B\'C\'D\')\\)', 'Đường thẳng \\(AB\\) cắt mặt phẳng \\((A\'B\'C\'D\')\\)'),
        ('NB', 'Đường thẳng \\(AA\'\\) song song với mặt phẳng \\((BCC\'B\')\\)', 'Đường thẳng \\(AA\'\\) nằm trong mặt phẳng \\((BCC\'B\')\\)'),
        ('VD', 'Đường thẳng \\(A\'B\\) song song với mặt phẳng \\((CDD\'C\')\\)', 'Đường thẳng \\(A\'B\\) cắt mặt phẳng \\((CDD\'C\')\\)'),
    ]
    return intro, f


def need(t):
    """bài đầu tiên (10–13) mà học sinh đủ kiến thức để xét mệnh đề t"""
    if t.startswith('Hai mặt phẳng') and ('song song' in t or 'cắt nhau' in t) or (t.startswith('Mặt phẳng') and 'song song với mặt phẳng' in t):
        return 13
    if ('song song với' in t and ('mặt phẳng' in t or t.startswith('Mặt phẳng'))) or ('Đường thẳng' in t and 'cắt mặt phẳng \\((ABCD)' in t):
        return 11 if t.startswith('Giao tuyến') else 12
    if 'parallel' in t or 'chéo nhau' in t or 'song song' in t or 'hình bình hành' in t:
        return 11
    return 10


def at(b, ctx):
    """kho mệnh đề của bối cảnh ctx, chỉ giữ mệnh đề không vượt quá nội dung Bài b"""
    def g(r):
        intro, f = ctx(r)
        return intro, [x for x in f if max(need(x[1]), need(x[2])) <= b]
    return g


def pick_lv(r, f, lv):
    c = [x for x in f if x[0] == lv]
    return pick(r, c) if c else pick(r, f)


def mcq_fact(r, ctx, lv, want_true=None):
    """câu trắc nghiệm 'khẳng định nào đúng/sai' từ kho mệnh đề"""
    intro, f = ctx(r)
    want_true = TF(r) if want_true is None else want_true
    pool = [x for x in f if x[0] == lv] or f
    key = pick(r, pool)
    others = r.sample([x for x in f if x is not key], 3)
    if want_true:
        return mcq(r, intro + ' Khẳng định nào sau đây đúng?', key[1] + '.', [o[2] + '.' for o in others], key[1] + '. Các khẳng định còn lại sai.', lv)
    return mcq(r, intro + ' Khẳng định nào sau đây sai?', key[2] + '.', [o[1] + '.' for o in others], 'Khẳng định sai: ' + key[2] + '. Các khẳng định còn lại đúng.', lv)


def tf_fact(r, ctx):
    intro, f = ctx(r)
    chosen = []
    for lv in ('NB', 'NB', 'TH', 'VD'):
        c = [x for x in f if x[0] == lv and x not in chosen] or [x for x in f if x not in chosen]
        chosen.append(pick(r, c))
    items, sol = [], []
    for (lv, t, fl), want in zip(chosen, ('NB', 'NB', 'TH', 'VD')):
        ok = TF(r)
        items.append(((t if ok else fl) + '.', ok, lv))
        sol.append(t)
    return tf(intro, items, 'Các khẳng định đúng: ' + '; '.join(sol) + '.')


# =====================================================================
# Bài 10. Đường thẳng và mặt phẳng trong không gian
# =====================================================================
AXIOM = [  # (mệnh đề đúng, mệnh đề sai)
    ('Qua ba điểm phân biệt không thẳng hàng có một và chỉ một mặt phẳng', 'Qua ba điểm phân biệt bất kì có một và chỉ một mặt phẳng'),
    ('Nếu một đường thẳng có hai điểm phân biệt thuộc một mặt phẳng thì mọi điểm của đường thẳng đều thuộc mặt phẳng đó', 'Nếu một đường thẳng có một điểm thuộc một mặt phẳng thì mọi điểm của đường thẳng đều thuộc mặt phẳng đó'),
    ('Nếu hai mặt phẳng phân biệt có một điểm chung thì chúng còn có một điểm chung khác nữa', 'Hai mặt phẳng phân biệt có thể có đúng một điểm chung'),
    ('Có ít nhất bốn điểm không cùng thuộc một mặt phẳng', 'Mọi bộ bốn điểm đều cùng thuộc một mặt phẳng'),
    ('Một mặt phẳng hoàn toàn xác định khi biết một đường thẳng và một điểm không thuộc đường thẳng đó', 'Một mặt phẳng hoàn toàn xác định khi biết hai điểm phân biệt'),
    ('Một mặt phẳng hoàn toàn xác định khi biết hai đường thẳng cắt nhau', 'Một mặt phẳng hoàn toàn xác định khi biết hai đường thẳng chéo nhau'),
    ('Hai mặt phẳng phân biệt có điểm chung thì giao của chúng là một đường thẳng', 'Hai mặt phẳng phân biệt có điểm chung thì giao của chúng là một đoạn thẳng'),
]


@lesson('g11-space-04')
def _b10():
    def ax_q(r, lv='NB'):
        i = r.randrange(len(AXIOM))
        others = r.sample([x for j, x in enumerate(AXIOM) if j != i], 3)
        if TF(r):
            return mcq(r, 'Khẳng định nào sau đây đúng?', AXIOM[i][0] + '.', [o[1] + '.' for o in others], 'Tính chất thừa nhận / cách xác định mặt phẳng.', lv)
        return mcq(r, 'Khẳng định nào sau đây sai?', AXIOM[i][1] + '.', [o[0] + '.' for o in others], 'Tính chất thừa nhận / cách xác định mặt phẳng.', lv)

    def i1(r):
        return ax_q(r)

    def i2(r):
        return ax_q(r)

    def i3(r):     # đếm cạnh, mặt hình chóp
        n = r.randint(3, 10)
        kind = pick(r, ['cạnh', 'mặt', 'đỉnh'])
        v = {'cạnh': 2 * n, 'mặt': n + 1, 'đỉnh': n + 1}[kind]
        return mcq(r, 'Hình chóp có đáy là đa giác %d cạnh có tất cả bao nhiêu %s?' % (n, kind), m(str(v)), [m(str(x)) for x in (2 * n, n + 1, n, 3 * n, 2 * n + 1) if x != v][:3],
                   'Hình chóp đáy \\(n\\)-giác có \\(2n\\) cạnh, \\(n+1\\) mặt và \\(n+1\\) đỉnh.', 'NB')

    def i4(r):     # giao tuyến SO
        P = pick(r, ['hình bình hành', 'hình chữ nhật', 'hình thoi', 'hình vuông'])
        good = 'SO'
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy \\(ABCD\\) là %s tâm \\(O\\). Giao tuyến của hai mặt phẳng \\((SAC)\\) và \\((SBD)\\) là' % P, m(good), [m(x) for x in ('SA', 'SB', 'AC', 'BD', 'SC')][:3] if False else [m(x) for x in r.sample(['SA', 'SB', 'AC', 'BD', 'SC', 'AB'], 3)],
                   '\\(S\\) và \\(O=AC\\cap BD\\) là hai điểm chung của hai mặt phẳng.', 'NB')

    def i5(r):     # giao tuyến hai mặt có cạnh chung
        f = pick(r, [('(SAB)', '(SBC)', 'SB'), ('(SAD)', '(SCD)', 'SD'), ('(SAB)', '(ABCD)', 'AB'), ('(SBC)', '(ABCD)', 'BC'), ('(SAC)', '(ABCD)', 'AC')])
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là tứ giác \\(ABCD\\). Giao tuyến của hai mặt phẳng \\(%s\\) và \\(%s\\) là' % (f[0], f[1]), m(f[2]),
                   [m(x) for x in r.sample([y for y in ['SA', 'SB', 'SC', 'SD', 'AB', 'BC', 'AC', 'BD'] if y != f[2]], 3)], 'Hai mặt phẳng có hai điểm chung là hai đầu mút của \\(%s\\).' % f[2], 'NB')

    def i6(r):     # điểm thuộc mặt phẳng
        return mcq_fact(r, at(10, ctx_pyr), 'NB', True)

    def i7(r):     # tứ diện
        n = pick(r, [('cạnh', 6), ('mặt', 4), ('đỉnh', 4)])
        return mcq(r, 'Hình tứ diện có bao nhiêu %s?' % n[0], m(str(n[1])), [m(str(x)) for x in (3, 4, 5, 6, 8) if x != n[1]][:3], 'Tứ diện có 4 đỉnh, 6 cạnh và 4 mặt.', 'NB')

    def i8(r):     # số mặt phẳng qua các điểm
        n = r.randint(4, 7)
        v = C(n, 3)
        return mcq(r, 'Cho \\(%d\\) điểm phân biệt trong không gian, không có bốn điểm nào cùng thuộc một mặt phẳng. Có bao nhiêu mặt phẳng đi qua ba trong \\(%d\\) điểm đó?' % (n, n), m(str(v)),
                   [m(str(x)) for x in (C(n, 2), n * (n - 1) * (n - 2), v + 1, n) if x != v][:3], 'Mỗi bộ ba điểm xác định một mặt phẳng: \\(C_{%d}^3=%d\\).' % (n, v), 'NB')

    def i9(r):     # giao điểm của đường thẳng và mặt phẳng
        M = pick(r, ['M', 'E', 'I'])
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy \\(ABCD\\) là hình bình hành tâm \\(O\\); \\(%s\\) là trung điểm của \\(SC\\). Giao điểm của đường thẳng \\(A%s\\) với mặt phẳng \\((SBD)\\) là' % (M, M),
                   'giao điểm của \\(A%s\\) và \\(SO\\)' % M, ['điểm \\(O\\)', 'giao điểm của \\(A%s\\) và \\(BD\\)' % M, 'điểm \\(S\\)'],
                   '\\(A%s\\subset(SAC)\\), \\((SAC)\\cap(SBD)=SO\\); giao điểm cần tìm là \\(A%s\\cap SO\\) (chính là trọng tâm tam giác \\(SAC\\)).' % (M, M), 'TH')

    def i10(r):
        return mcq_fact(r, at(10, ctx_pyr), 'TH')

    def i11(r):    # số mặt phẳng: đỉnh và các điểm đồng phẳng
        n = r.randint(4, 8)
        v = C(n, 2) + 1
        return mcq(r, 'Cho \\(%d\\) điểm phân biệt cùng nằm trên một mặt phẳng \\((P)\\), trong đó không có ba điểm nào thẳng hàng, và một điểm \\(S\\) không thuộc \\((P)\\). Có bao nhiêu mặt phẳng phân biệt đi qua ba trong \\(%d\\) điểm đã cho?' % (n, n + 1), m(str(v)),
                   [m(str(x)) for x in (C(n + 1, 3), C(n, 2), C(n, 3) + 1) if x != v], 'Mặt phẳng \\((P)\\) và \\(C_{%d}^2=%d\\) mặt phẳng chứa \\(S\\): tổng \\(%d\\).' % (n, C(n, 2), v), 'TH')

    def i12(r):    # trọng tâm: tỉ số
        k = pick(r, [(F(2, 3), 'SG', 'SM'), (F(1, 3), 'GM', 'SM'), (F(1, 2), 'GM', 'SG'), (F(2), 'SG', 'GM')])
        return mcq(r, 'Cho hình chóp \\(S.ABC\\); \\(M\\) là trung điểm của \\(BC\\), \\(G\\) là trọng tâm tam giác \\(SBC\\). Tỉ số \\(\\dfrac{%s}{%s}\\) bằng' % (k[1], k[2]), m(num(k[0])),
                   [m(num(x)) for x in (F(2, 3), F(1, 3), F(1, 2), F(2), F(3, 2)) if x != k[0]][:3], '\\(G\\) thuộc \\(SM\\) và \\(SG=\\dfrac23 SM\\).', 'TH')

    def ii1(r):
        return tf_fact(r, at(10, ctx_pyr))

    def ii2(r):
        return tf_fact(r, at(10, ctx_tet))

    def ii3(r):    # đếm
        n = r.randint(4, 9)
        A = (2 * n, TF(r))
        A = (A[0] if A[1] else n + 1, A[1])
        B = TF(r)
        Cc = TF(r)
        v = C(n, 2) + 1
        D = TF(r)
        return tf('Cho hình chóp \\(S.A_1A_2\\dots A_{%d}\\) có đáy là đa giác \\(%d\\) cạnh.' % (n, n),
                  [('Hình chóp có \\(%d\\) cạnh.' % A[0], A[1] or A[0] == 2 * n, 'NB'), ('Hình chóp có \\(%d\\) mặt.' % (n + 1 if B else n + 2), B, 'NB'),
                   ('Hình chóp có \\(%d\\) mặt bên là tam giác.' % (n if Cc else n + 1), Cc, 'TH'),
                   ('Có đúng \\(%d\\) mặt phẳng đi qua ba trong \\(%d\\) đỉnh của hình chóp (biết không có ba đỉnh nào của đáy thẳng hàng).' % (v if D else C(n + 1, 3), n + 1), D or v == C(n + 1, 3), 'VD')],
                  'Hình chóp đáy \\(%d\\)-giác có \\(%d\\) cạnh, \\(%d\\) mặt (gồm \\(%d\\) mặt bên); số mặt phẳng: mặt đáy và \\(C_{%d}^2\\) mặt phẳng chứa \\(S\\), tổng \\(%d\\).' % (n, 2 * n, n + 1, n, n, v))

    def ii4(r):    # giao tuyến, giao điểm
        M = pick(r, ['M', 'E', 'I'])
        items = [('Giao tuyến của \\((SAC)\\) và \\((SBD)\\) là \\(SO\\).', True, 'NB'), ('Giao tuyến của \\((SAB)\\) và \\((ABCD)\\) là \\(AB\\).', True, 'NB'),
                 ('Đường thẳng \\(A%s\\) cắt mặt phẳng \\((SBD)\\) tại giao điểm của \\(A%s\\) và \\(SO\\).' % (M, M), True, 'TH'),
                 ('Giao điểm \\(G\\) của \\(A%s\\) và \\(SO\\) thỏa mãn \\(AG=\\dfrac23 A%s\\).' % (M, M), True, 'VD')]
        alt = [('Giao tuyến của \\((SAC)\\) và \\((SBD)\\) là \\(SA\\).', False, 'NB'), ('Giao tuyến của \\((SAB)\\) và \\((ABCD)\\) là \\(SB\\).', False, 'NB'),
               ('Đường thẳng \\(A%s\\) cắt mặt phẳng \\((SBD)\\) tại \\(O\\).' % M, False, 'TH'), ('Giao điểm \\(G\\) của \\(A%s\\) và \\(SO\\) thỏa mãn \\(AG=\\dfrac12 A%s\\).' % (M, M), False, 'VD')]
        res = [items[i] if TF(r) else alt[i] for i in range(4)]
        return tf('Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành tâm \\(O\\); \\(%s\\) là trung điểm của \\(SC\\).' % M, res,
                  '\\(S, O\\) là hai điểm chung của \\((SAC), (SBD)\\). Trong tam giác \\(SAC\\), \\(A%s\\) và \\(SO\\) là hai đường trung tuyến nên cắt nhau tại trọng tâm \\(G\\), \\(AG=\\dfrac23 A%s\\).' % (M, M))

    def iii1(r):
        n = r.randint(4, 15)
        return short('Cho \\(%d\\) điểm phân biệt trong không gian, không có bốn điểm nào đồng phẳng. Có bao nhiêu mặt phẳng đi qua đúng ba trong các điểm đó?' % n, C(n, 3), '\\(C_{%d}^3=%d\\).' % (n, C(n, 3)), 'TH')

    def iii2(r):
        n = r.randint(3, 20)
        kind = pick(r, ['cạnh', 'mặt'])
        v = 2 * n if kind == 'cạnh' else n + 1
        return short('Một hình chóp có đáy là đa giác \\(%d\\) cạnh. Hình chóp đó có bao nhiêu %s?' % (n, kind), v, 'Hình chóp đáy \\(n\\)-giác có \\(2n\\) cạnh và \\(n+1\\) mặt.', 'TH')

    def iii3(r):
        E = r.randint(8, 40) * 2
        n = E // 2
        return short('Một hình chóp có tất cả \\(%d\\) cạnh. Hỏi hình chóp đó có bao nhiêu mặt?' % E, n + 1, 'Số cạnh \\(2n=%d\\Rightarrow n=%d\\); số mặt \\(n+1=%d\\).' % (E, n, n + 1), 'TH')

    def iii4(r):   # trọng tâm, độ dài
        a = r.randint(3, 30) * 3
        return short('Cho hình chóp \\(S.ABC\\); \\(M\\) là trung điểm \\(BC\\), \\(G\\) là trọng tâm tam giác \\(SBC\\). Biết \\(SM=%d\\) cm. Tính độ dài \\(SG\\) (cm).' % a, a * 2 // 3, '\\(SG=\\dfrac23 SM=%d\\).' % (a * 2 // 3), 'TH')

    def iii5(r):
        n = r.randint(4, 15)
        v = C(n, 2) + 1
        return short('Cho \\(%d\\) điểm phân biệt trên mặt phẳng \\((P)\\), không có ba điểm nào thẳng hàng, và điểm \\(S\\notin(P)\\). Có bao nhiêu mặt phẳng phân biệt đi qua ba trong \\(%d\\) điểm đó?' % (n, n + 1), v,
                     'Mặt phẳng \\((P)\\) và \\(C_{%d}^2=%d\\) mặt phẳng chứa \\(S\\).' % (n, C(n, 2)), 'VD')

    def iii6(r):   # tỉ số giao điểm (trọng tâm)
        if TF(r):
            a = r.randint(2, 30) * 3
            k = pick(r, [('AG', F(2, 3)), ('GM', F(1, 3))])
            return short('Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành tâm \\(O\\), \\(M\\) là trung điểm \\(SC\\), \\(AM=%d\\). Gọi \\(G\\) là giao điểm của \\(AM\\) với mặt phẳng \\((SBD)\\). Tính \\(%s\\).' % (a, k[0]), int(k[1] * a),
                         '\\(G=AM\\cap SO\\) là trọng tâm tam giác \\(SAC\\) nên \\(%s=%s AM=%d\\).' % (k[0], num(k[1]), int(k[1] * a)), 'VD')
        k = pick(r, [(F(2, 3), 'AG', 'AM'), (F(1, 3), 'GM', 'AM'), (F(1, 2), 'GO', 'GS'), (F(2), 'AG', 'GM')])
        return sa('Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành tâm \\(O\\), \\(M\\) là trung điểm \\(SC\\). Gọi \\(G\\) là giao điểm của \\(AM\\) với mặt phẳng \\((SBD)\\). Tính tỉ số \\(\\dfrac{%s}{%s}\\).' % (k[1], k[2]), k[0],
                  '\\(G=AM\\cap SO\\) là trọng tâm tam giác \\(SAC\\): \\(AG=\\dfrac23 AM\\), \\(GO=\\dfrac13 SO\\).', 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 11. Hai đường thẳng song song
# =====================================================================
POS = [  # (mệnh đề đúng, mệnh đề sai)
    ('Hai đường thẳng không có điểm chung và không cùng nằm trong một mặt phẳng thì chéo nhau', 'Hai đường thẳng không có điểm chung thì song song'),
    ('Hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì song song với nhau', 'Hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì chéo nhau'),
    ('Qua một điểm nằm ngoài một đường thẳng có đúng một đường thẳng song song với đường thẳng đó', 'Qua một điểm nằm ngoài một đường thẳng có vô số đường thẳng song song với đường thẳng đó'),
    ('Nếu ba mặt phẳng phân biệt đôi một cắt nhau theo ba giao tuyến phân biệt thì ba giao tuyến ấy hoặc đồng quy hoặc đôi một song song', 'Ba mặt phẳng phân biệt đôi một cắt nhau thì ba giao tuyến luôn đôi một song song'),
    ('Hai mặt phẳng phân biệt lần lượt chứa hai đường thẳng song song thì giao tuyến của chúng (nếu có) song song hoặc trùng với một trong hai đường thẳng đó', 'Hai mặt phẳng phân biệt lần lượt chứa hai đường thẳng song song thì giao tuyến của chúng luôn cắt hai đường thẳng đó'),
    ('Hai đường thẳng song song thì cùng nằm trong một mặt phẳng', 'Hai đường thẳng song song có thể không cùng nằm trong một mặt phẳng'),
]


@lesson('g11-space-05')
def _b11():
    def pos_q(r, lv='NB'):
        i = r.randrange(len(POS))
        others = r.sample([x for j, x in enumerate(POS) if j != i], 3)
        if TF(r):
            return mcq(r, 'Khẳng định nào sau đây đúng?', POS[i][0] + '.', [o[1] + '.' for o in others], 'Định nghĩa và tính chất về hai đường thẳng song song, chéo nhau.', lv)
        return mcq(r, 'Khẳng định nào sau đây sai?', POS[i][1] + '.', [o[0] + '.' for o in others], 'Định nghĩa và tính chất về hai đường thẳng song song, chéo nhau.', lv)

    def i1(r):
        return pos_q(r)

    def i2(r):
        return pos_q(r)

    def i3(r):     # vị trí tương đối trong hình chóp
        pairs = [('SA', 'CD', 'chéo nhau'), ('SB', 'AD', 'chéo nhau'), ('AB', 'CD', 'song song'), ('AD', 'BC', 'song song'), ('SA', 'SC', 'cắt nhau'), ('AC', 'BD', 'cắt nhau'), ('SC', 'AB', 'chéo nhau')]
        a, b, rel = pick(r, pairs)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành. Hai đường thẳng \\(%s\\) và \\(%s\\)' % (a, b), rel, [x for x in ('song song', 'cắt nhau', 'chéo nhau', 'trùng nhau') if x != rel],
                   'Xét xem hai đường thẳng có cùng nằm trong một mặt phẳng hay không.', 'NB')

    def i4(r):
        return mcq_fact(r, at(11, ctx_pyr), 'NB')

    def i5(r):
        return mcq_fact(r, at(11, ctx_tet), 'NB')

    def i6(r):     # đường trung bình
        a = r.randint(2, 30) * 2
        x, y = pick(r, [('BC', 'AB, AC'), ('CD', 'AC, AD'), ('BD', 'AB, AD')])
        return mcq(r, 'Cho tứ diện \\(ABCD\\) có \\(%s=%d\\) cm. Gọi \\(M, N\\) lần lượt là trung điểm của \\(%s\\). Độ dài \\(MN\\) bằng' % (x, a, y), m('%d\\text{ cm}' % (a // 2)),
                   [m('%s\\text{ cm}' % num(v)) for v in (a, 2 * a, F(a, 3), F(a, 4))], '\\(MN\\) là đường trung bình: \\(MN=\\dfrac12 %s=%d\\) cm.' % (x, a // 2), 'NB')

    def i7(r):     # giao tuyến song song
        k = pick(r, [('(SAB)', '(SCD)', 'AB'), ('(SAD)', '(SBC)', 'AD')])
        wr = ['đường thẳng \\(SO\\)', 'đường thẳng đi qua \\(S\\) và song song với \\(AC\\)', 'đường thẳng đi qua \\(S\\) và song song với \\(%s\\)' % ('AD' if k[2] == 'AB' else 'AB')]
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành tâm \\(O\\). Giao tuyến của hai mặt phẳng \\(%s\\) và \\(%s\\) là' % (k[0], k[1]),
                   'đường thẳng đi qua \\(S\\) và song song với \\(%s\\)' % k[2], wr, 'Hai mặt phẳng chứa hai đường thẳng song song \\(%s\\) và \\(%s\\) nên giao tuyến đi qua \\(S\\) và song song với chúng.' % (k[2], 'CD' if k[2] == 'AB' else 'BC'), 'NB')

    def i8(r):
        return mcq_fact(r, at(11, ctx_prism), 'NB')

    def i9(r):
        return mcq_fact(r, at(11, ctx_pyr), 'TH')

    def i10(r):    # G1G2
        a = r.randint(2, 20) * 3
        return mcq(r, 'Cho tứ diện \\(ABCD\\) có \\(CD=%d\\). Gọi \\(G_1, G_2\\) lần lượt là trọng tâm các tam giác \\(ABC\\) và \\(ABD\\). Độ dài \\(G_1G_2\\) bằng' % a, m(str(a // 3)),
                   [m(num(x)) for x in (F(a, 2), F(2 * a, 3), F(a, 4), a)], 'Gọi \\(M\\) là trung điểm \\(AB\\): \\(\\dfrac{MG_1}{MC}=\\dfrac{MG_2}{MD}=\\dfrac13\\) nên \\(G_1G_2\\parallel CD\\) và \\(G_1G_2=\\dfrac13 CD=%d\\).' % (a // 3), 'TH')

    def i11(r):
        return mcq_fact(r, at(11, ctx_tet), 'TH')

    def i12(r):    # hình thang đáy, giao tuyến
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy \\(ABCD\\) là hình thang với \\(AD\\parallel BC\\). Giao tuyến của hai mặt phẳng \\((SAD)\\) và \\((SBC)\\) là',
                   'đường thẳng đi qua \\(S\\) và song song với \\(AD\\)', ['đường thẳng \\(SO\\) với \\(O=AC\\cap BD\\)', 'đường thẳng \\(SI\\) với \\(I=AB\\cap CD\\)', 'đường thẳng đi qua \\(S\\) và song song với \\(AB\\)'],
                   '\\(AD\\parallel BC\\), \\(AD\\subset(SAD)\\), \\(BC\\subset(SBC)\\) nên giao tuyến qua \\(S\\) và song song với \\(AD\\).', 'TH')

    def ii1(r):
        return tf_fact(r, at(11, ctx_pyr))

    def ii2(r):
        return tf_fact(r, at(11, ctx_tet))

    def ii3(r):    # độ dài
        a, b = r.randint(2, 15) * 6, r.randint(2, 15) * 6
        A = (a // 2, TF(r))
        B = (b // 2, TF(r))
        Cc = TF(r)
        per = a // 2 + b // 2
        D = TF(r)
        return tf('Cho tứ diện \\(ABCD\\) có \\(AB=%d\\), \\(CD=%d\\). Gọi \\(M, N, P, Q\\) lần lượt là trung điểm của \\(AC, BC, BD, AD\\).' % (a, b),
                  [('\\(MN=%d\\).' % (A[0] if A[1] else a), A[1], 'NB'), ('\\(NP=%d\\).' % (B[0] if B[1] else b), B[1], 'NB'),
                   ('Tứ giác \\(MNPQ\\) là %s.' % ('hình bình hành' if Cc else 'tứ giác có hai cạnh đối không song song'), Cc, 'TH'),
                   ('Chu vi tứ giác \\(MNPQ\\) bằng \\(%d\\).' % (2 * per if D else per), D, 'VD')],
                  '\\(MN\\parallel AB\\parallel QP\\), \\(MN=QP=\\dfrac{AB}{2}=%d\\); \\(NP\\parallel CD\\parallel MQ\\), \\(NP=MQ=\\dfrac{CD}{2}=%d\\); chu vi \\(=%d\\).' % (a // 2, b // 2, a + b))

    def ii4(r):
        return tf_fact(r, at(11, ctx_prism))

    def iii1(r):
        a = r.randint(3, 40) * 2
        return short('Cho tứ diện \\(ABCD\\) có \\(BC=%d\\). Gọi \\(M, N\\) lần lượt là trung điểm \\(AB, AC\\). Tính \\(MN\\).' % a, a // 2, '\\(MN=\\dfrac12 BC=%d\\).' % (a // 2), 'TH')

    def iii2(r):
        a = r.randint(2, 30) * 3
        return short('Cho tứ diện \\(ABCD\\) có \\(CD=%d\\). Gọi \\(G_1, G_2\\) lần lượt là trọng tâm các tam giác \\(ABC, ABD\\). Tính \\(G_1G_2\\).' % a, a // 3, '\\(G_1G_2=\\dfrac13 CD=%d\\).' % (a // 3), 'TH')

    def iii3(r):
        a, b = r.randint(2, 30) * 2, r.randint(2, 30) * 2
        return short('Cho tứ diện \\(ABCD\\) có \\(AB=%d\\), \\(CD=%d\\). Gọi \\(M, N, P, Q\\) lần lượt là trung điểm \\(AC, BC, BD, AD\\). Tính chu vi tứ giác \\(MNPQ\\).' % (a, b), a + b,
                     'Chu vi \\(=2\\left(\\dfrac{AB}{2}+\\dfrac{CD}{2}\\right)=%d\\).' % (a + b), 'TH')

    def iii4(r):   # đường trung bình hình chóp
        a = r.randint(4, 40) * 2
        return short('Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành, \\(CD=%d\\). Gọi \\(M, N\\) lần lượt là trung điểm \\(SA, SB\\). Tính \\(MN\\).' % a, a // 2,
                     '\\(MN=\\dfrac12 AB=\\dfrac12 CD=%d\\).' % (a // 2), 'TH')

    def iii5(r):   # điểm chia tỉ lệ
        p, q = r.sample(range(1, 6), 2)
        a = (p + q) * r.randint(1, 8)
        v = F(p * a, p + q)
        return sa('Cho tứ diện \\(ABCD\\) có \\(CD=%d\\). Trên \\(AC, AD\\) lấy \\(M, N\\) sao cho \\(\\dfrac{AM}{AC}=\\dfrac{AN}{AD}=\\dfrac{%d}{%d}\\). Tính \\(MN\\).' % (a, p, p + q), v,
                  'Theo định lí Thalès đảo \\(MN\\parallel CD\\), \\(MN=\\dfrac{%d}{%d}CD=%s\\).' % (p, p + q, num(v)), 'VD')

    def iii6(r):   # ba đoạn thẳng song song với ba cạnh đáy
        k = pick(r, [F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        a, b, c = [r.randint(1, 5) * k.denominator for _ in range(3)]
        if a + b <= c or b + c <= a or c + a <= b:
            raise ValueError
        v = k * (a + b + c)
        return sa('Cho hình chóp \\(S.ABC\\) có \\(AB=%d\\), \\(BC=%d\\), \\(CA=%d\\). Trên các cạnh \\(SA, SB, SC\\) lần lượt lấy các điểm \\(M, N, P\\) sao cho \\(\\dfrac{SM}{SA}=\\dfrac{SN}{SB}=\\dfrac{SP}{SC}=%s\\). Tính chu vi tam giác \\(MNP\\).' % (a, b, c, num(k)), v,
                  'Theo định lí Thalès đảo \\(MN\\parallel AB\\), \\(NP\\parallel BC\\), \\(PM\\parallel CA\\) và mỗi cạnh của tam giác \\(MNP\\) bằng \\(%s\\) cạnh tương ứng; chu vi \\(=%s\\cdot %d=%s\\).' % (num(k), num(k), a + b + c, num(v)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 12. Đường thẳng và mặt phẳng song song
# =====================================================================
LP = [
    ('Nếu đường thẳng \\(a\\) không nằm trong \\((P)\\) và song song với một đường thẳng nằm trong \\((P)\\) thì \\(a\\parallel(P)\\)', 'Nếu đường thẳng \\(a\\) song song với một đường thẳng nằm trong \\((P)\\) thì \\(a\\parallel(P)\\)'),
    ('Nếu \\(a\\parallel(P)\\) và mặt phẳng \\((Q)\\) chứa \\(a\\) cắt \\((P)\\) theo giao tuyến \\(b\\) thì \\(b\\parallel a\\)', 'Nếu \\(a\\parallel(P)\\) và mặt phẳng \\((Q)\\) chứa \\(a\\) cắt \\((P)\\) theo giao tuyến \\(b\\) thì \\(b\\) cắt \\(a\\)'),
    ('Nếu \\(a\\parallel(P)\\) thì \\(a\\) không có điểm chung với \\((P)\\)', 'Nếu \\(a\\parallel(P)\\) thì \\(a\\) song song với mọi đường thẳng nằm trong \\((P)\\)'),
    ('Hai mặt phẳng cắt nhau cùng song song với một đường thẳng thì giao tuyến của chúng song song (hoặc trùng) với đường thẳng đó', 'Hai mặt phẳng cắt nhau cùng song song với một đường thẳng thì giao tuyến của chúng cắt đường thẳng đó'),
    ('Cho hai đường thẳng chéo nhau; có đúng một mặt phẳng chứa đường thẳng này và song song với đường thẳng kia', 'Cho hai đường thẳng chéo nhau; có vô số mặt phẳng chứa đường thẳng này và song song với đường thẳng kia'),
    ('Đường thẳng \\(a\\) và mặt phẳng \\((P)\\) có ba vị trí tương đối: \\(a\\subset(P)\\), \\(a\\) cắt \\((P)\\), \\(a\\parallel(P)\\)', 'Đường thẳng \\(a\\) và mặt phẳng \\((P)\\) chỉ có hai vị trí tương đối: \\(a\\subset(P)\\) hoặc \\(a\\) cắt \\((P)\\)'),
]


@lesson('g11-space-06')
def _b12():
    def lp_q(r, lv='NB'):
        i = r.randrange(len(LP))
        others = r.sample([x for j, x in enumerate(LP) if j != i], 3)
        if TF(r):
            return mcq(r, 'Khẳng định nào sau đây đúng?', LP[i][0] + '.', [o[1] + '.' for o in others], 'Điều kiện và tính chất của đường thẳng song song với mặt phẳng.', lv)
        return mcq(r, 'Khẳng định nào sau đây sai?', LP[i][1] + '.', [o[0] + '.' for o in others], 'Điều kiện và tính chất của đường thẳng song song với mặt phẳng.', lv)

    def i1(r):
        return lp_q(r)

    def i2(r):
        return lp_q(r)

    def i3(r):     # đường thẳng song song với mặt phẳng nào
        M, N = pick(r, [('M', 'N'), ('E', 'F'), ('I', 'J')])
        good = pick(r, ['(ABCD)', '(SCD)'])
        bad = ['(SAB)', '(SAC)', '(SBD)', '(SBC)', '(SAD)']
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành; \\(%s, %s\\) lần lượt là trung điểm \\(SA, SB\\). Đường thẳng \\(%s%s\\) song song với mặt phẳng nào sau đây?' % (M, N, M, N), m(good),
                   [m(x) for x in r.sample(bad, 3)], '\\(%s%s\\parallel AB\\parallel CD\\), mà \\(AB\\subset(ABCD)\\), \\(CD\\subset(SCD)\\).' % (M, N), 'NB')

    def i4(r):     # OM song song
        M = pick(r, ['M', 'E', 'I'])
        e = pick(r, [('SA', 'SC', ['(SCD)', '(SBC)']), ('SC', 'SA', ['(SAB)', '(SAD)'])])
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành tâm \\(O\\); \\(%s\\) là trung điểm của \\(%s\\). Đường thẳng \\(O%s\\) song song với mặt phẳng nào sau đây?' % (M, e[0], M), m(pick(r, e[2])),
                   [m(x) for x in r.sample(['(SAC)', '(ABCD)', '(SBD)'], 3)], '\\(O%s\\) là đường trung bình của tam giác \\(SAC\\) nên \\(O%s\\parallel %s\\).' % (M, M, e[1]), 'NB')

    def i5(r):
        return mcq_fact(r, at(12, ctx_pyr), 'NB')

    def i6(r):
        return mcq_fact(r, at(12, ctx_tet), 'NB')

    def i7(r):     # vị trí tương đối số điểm chung
        k = pick(r, [('không có điểm chung', 'song song với \\((P)\\)'), ('có đúng một điểm chung', 'cắt \\((P)\\)'), ('có vô số điểm chung', 'nằm trong \\((P)\\)')])
        return mcq(r, 'Đường thẳng \\(a\\) và mặt phẳng \\((P)\\) %s. Khi đó' % k[0], '\\(a\\) ' + k[1], ['\\(a\\) ' + x for x in ('song song với \\((P)\\)', 'cắt \\((P)\\)', 'nằm trong \\((P)\\)', 'vuông góc với \\((P)\\)') if x != k[1]][:3],
                   'Vị trí tương đối của đường thẳng và mặt phẳng theo số điểm chung.', 'NB')

    def i8(r):
        return mcq_fact(r, at(12, ctx_box12), 'NB')

    def i9(r):
        return mcq_fact(r, at(12, ctx_pyr), 'TH')

    def i10(r):    # các giao tuyến tạo thành hình gì
        return mcq(r, 'Cho tứ diện \\(ABCD\\); \\(M\\) là trung điểm \\(AB\\). Mặt phẳng \\((\\alpha)\\) đi qua \\(M\\) và song song với hai đường thẳng \\(AC, BD\\). Các giao tuyến của \\((\\alpha)\\) với các mặt của tứ diện tạo thành',
                   'hình bình hành', ['tam giác', 'hình thang không phải hình bình hành', 'ngũ giác'],
                   '\\((\\alpha)\\) cắt bốn cạnh \\(AB, BC, CD, DA\\) tại các trung điểm; các giao tuyến lần lượt song song với \\(AC\\) hoặc \\(BD\\) nên tạo thành hình bình hành.', 'TH')

    def i11(r):
        return mcq_fact(r, at(12, ctx_tet), 'TH')

    def i12(r):    # giao tuyến khi biết song song
        M = pick(r, ['M', 'E', 'I'])
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành; \\(%s\\) là trung điểm của \\(SA\\). Giao tuyến của mặt phẳng \\((%sCD)\\) với mặt phẳng \\((SAB)\\) là' % (M, M),
                   'đường thẳng đi qua \\(%s\\) và song song với \\(AB\\)' % M, ['đường thẳng \\(%sB\\)' % M, 'đường thẳng đi qua \\(%s\\) và song song với \\(AD\\)' % M, 'đường thẳng \\(S%s\\)' % M if False else 'đường thẳng \\(SC\\)'],
                   '\\(CD\\parallel AB\\subset(SAB)\\) nên \\(CD\\parallel(SAB)\\); giao tuyến đi qua \\(%s\\) và song song với \\(CD\\) (cũng là song song với \\(AB\\)).' % M, 'TH')

    def ii1(r):
        return tf_fact(r, at(12, ctx_pyr))

    def ii2(r):
        return tf_fact(r, at(12, ctx_tet))

    def ii3(r):
        return tf_fact(r, at(12, ctx_box12))

    def ii4(r):    # mặt phẳng song song với hai cạnh đối của tứ diện
        k = pick(r, [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)])
        a, b = r.randint(2, 10) * 12, r.randint(2, 10) * 12
        s1, s2 = k * b, (1 - k) * a   # MN ∥ BD (qua M trên AB): MN = AM/AB·BD... dùng: M ∈ AB, AM/AB = k
        # (α) qua M song song AC và BD: cạnh song song BD dài k·BD... cụ thể: cạnh trên mặt ABD song song BD = k·BD; cạnh trên mặt ABC song song AC = (1−k)·AC
        A = TF(r)
        B = tv_pair(r, k * b, (1 - k) * b)
        Cc = tv_pair(r, (1 - k) * a, k * a)
        per = 2 * (k * b + (1 - k) * a)
        D = tv_pair(r, per, k * b + (1 - k) * a)
        return tf('Cho tứ diện \\(ABCD\\) có \\(AC=%d\\), \\(BD=%d\\). Điểm \\(M\\) thuộc cạnh \\(AB\\) sao cho \\(\\dfrac{AM}{AB}=%s\\). Mặt phẳng \\((\\alpha)\\) đi qua \\(M\\), song song với \\(AC\\) và \\(BD\\), cắt \\(AD, BC, CD\\) lần lượt tại \\(Q, N, P\\).' % (a, b, num(k)),
                  [('Tứ giác \\(MNPQ\\) là %s.' % ('hình bình hành' if A else 'hình thang không phải hình bình hành'), A, 'NB'), ('\\(MQ=%s\\).' % num(B[0]), B[1], 'NB'),
                   ('\\(MN=%s\\).' % num(Cc[0]), Cc[1], 'TH'), ('Chu vi tứ giác \\(MNPQ\\) bằng \\(%s\\).' % num(D[0]), D[1], 'VD')],
                  '\\(MQ\\parallel BD\\), \\(\\dfrac{MQ}{BD}=\\dfrac{AM}{AB}=%s\\); \\(MN\\parallel AC\\), \\(\\dfrac{MN}{AC}=\\dfrac{BM}{BA}=%s\\); chu vi \\(=2(MQ+MN)=%s\\).' % (num(k), num(1 - k), num(per)))

    def iii1(r):   # mặt phẳng qua trung điểm
        a, b = r.randint(2, 30) * 2, r.randint(2, 30) * 2
        return short('Cho tứ diện \\(ABCD\\) có \\(AC=%d\\), \\(BD=%d\\). Mặt phẳng đi qua trung điểm \\(M\\) của \\(AB\\), song song với \\(AC\\) và \\(BD\\), cắt \\(BC, CD, DA\\) lần lượt tại \\(N, P, Q\\). Tính chu vi tứ giác \\(MNPQ\\).' % (a, b), a + b,
                     '\\(MNPQ\\) là hình bình hành có các cạnh \\(\\dfrac{AC}{2}\\) và \\(\\dfrac{BD}{2}\\); chu vi \\(=AC+BD=%d\\).' % (a + b), 'TH')

    def iii2(r):
        k = pick(r, [F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        b = r.randint(2, 20) * 60
        v = k * b
        return sa('Cho tứ diện \\(ABCD\\) có \\(BD=%d\\). Điểm \\(M\\) thuộc \\(AB\\) với \\(\\dfrac{AM}{AB}=%s\\). Mặt phẳng qua \\(M\\) song song với \\(BD\\) và \\(AC\\) cắt \\(AD\\) tại \\(Q\\). Tính \\(MQ\\).' % (b, num(k)), v,
                  '\\(MQ\\parallel BD\\) nên \\(MQ=%s\\cdot BD=%s\\).' % (num(k), num(v)), 'TH')

    def iii3(r):   # hình chóp: mặt phẳng qua trung điểm, song song với AB và AD
        a, b = r.randint(2, 20) * 2, r.randint(2, 20) * 2
        return short('Cho hình chóp \\(S.ABCD\\) có đáy là hình chữ nhật với \\(AB=%d\\), \\(AD=%d\\). Mặt phẳng đi qua trung điểm \\(M\\) của \\(SA\\), song song với \\(AB\\) và \\(AD\\), cắt \\(SB, SC, SD\\) lần lượt tại \\(N, P, Q\\). Tính chu vi tứ giác \\(MNPQ\\).' % (a, b), a + b,
                     '\\(MN\\parallel AB\\), \\(MQ\\parallel AD\\) nên \\(MNPQ\\) là hình chữ nhật có kích thước \\(\\dfrac{AB}{2}, \\dfrac{AD}{2}\\); chu vi \\(=AB+AD=%d\\).' % (a + b), 'TH')

    def iii4(r):
        a = r.randint(4, 40) * 2
        return short('Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành, \\(AD=%d\\). Gọi \\(M\\) là trung điểm \\(SA\\); mặt phẳng \\((MBC)\\) cắt \\(SD\\) tại \\(N\\). Tính \\(MN\\).' % a, a // 2,
                     '\\(BC\\parallel AD\\) nên giao tuyến \\(MN\\) của \\((MBC)\\) và \\((SAD)\\) song song với \\(AD\\); \\(N\\) là trung điểm \\(SD\\), \\(MN=\\dfrac{AD}{2}=%d\\).' % (a // 2), 'TH')

    def iii5(r):   # diện tích hình chữ nhật MNPQ
        k = pick(r, [F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5)])
        a, b = r.randint(2, 15) * 10, r.randint(2, 15) * 10
        v = k * k * a * b
        return sa('Cho hình chóp \\(S.ABCD\\) có đáy là hình chữ nhật, \\(AB=%d\\), \\(AD=%d\\). Điểm \\(M\\) thuộc \\(SA\\) với \\(\\dfrac{SM}{SA}=%s\\). Mặt phẳng qua \\(M\\), song song với \\(AB\\) và \\(AD\\), cắt \\(SB, SC, SD\\) lần lượt tại \\(N, P, Q\\). Tính diện tích tứ giác \\(MNPQ\\).' % (a, b, num(k)), v,
                  '\\(MNPQ\\) là hình chữ nhật có các cạnh bằng \\(%s\\) lần cạnh đáy; diện tích \\(=\\left(%s\\right)^2\\cdot %d\\cdot %d=%s\\).' % (num(k), num(k), a, b, num(v)), 'VD')

    def iii6(r):
        k = pick(r, [F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        a, b = r.randint(2, 10) * 20, r.randint(2, 10) * 20
        per = 2 * (k * b + (1 - k) * a)
        return sa('Cho tứ diện \\(ABCD\\) có \\(AC=%d\\), \\(BD=%d\\). Điểm \\(M\\) thuộc cạnh \\(AB\\) với \\(\\dfrac{AM}{AB}=%s\\). Mặt phẳng qua \\(M\\) song song với \\(AC\\) và \\(BD\\), cắt \\(BC, CD, DA\\) lần lượt tại \\(N, P, Q\\). Tính chu vi tứ giác \\(MNPQ\\).' % (a, b, num(k)), per,
                  '\\(MNPQ\\) là hình bình hành có cạnh \\(%s\\cdot BD\\) và \\(%s\\cdot AC\\); chu vi \\(=%s\\).' % (num(k), num(1 - k), num(per)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


def tv_pair(r, right, wrong):
    s = right if TF(r) else wrong
    return s, s == right


# =====================================================================
# Bài 13. Hai mặt phẳng song song. Hình lăng trụ và hình hộp
# =====================================================================
PP = [
    ('Nếu mặt phẳng \\((P)\\) chứa hai đường thẳng cắt nhau cùng song song với \\((Q)\\) thì \\((P)\\parallel(Q)\\)', 'Nếu mặt phẳng \\((P)\\) chứa hai đường thẳng cùng song song với \\((Q)\\) thì \\((P)\\parallel(Q)\\)'),
    ('Nếu \\((P)\\parallel(Q)\\) thì mọi đường thẳng nằm trong \\((P)\\) đều song song với \\((Q)\\)', 'Nếu \\((P)\\parallel(Q)\\) thì mọi đường thẳng nằm trong \\((P)\\) đều song song với mọi đường thẳng nằm trong \\((Q)\\)'),
    ('Qua một điểm nằm ngoài một mặt phẳng có đúng một mặt phẳng song song với mặt phẳng đó', 'Qua một điểm nằm ngoài một mặt phẳng có vô số mặt phẳng song song với mặt phẳng đó'),
    ('Nếu hai mặt phẳng song song bị cắt bởi mặt phẳng thứ ba thì hai giao tuyến song song với nhau', 'Nếu hai mặt phẳng song song bị cắt bởi mặt phẳng thứ ba thì hai giao tuyến cắt nhau'),
    ('Hai mặt phẳng phân biệt cùng song song với mặt phẳng thứ ba thì song song với nhau', 'Hai mặt phẳng phân biệt cùng song song với mặt phẳng thứ ba thì cắt nhau'),
    ('Ba mặt phẳng đôi một song song chắn trên hai cát tuyến bất kì những đoạn thẳng tương ứng tỉ lệ', 'Ba mặt phẳng đôi một song song chắn trên hai cát tuyến bất kì những đoạn thẳng bằng nhau'),
    ('Các mặt bên của hình lăng trụ là hình bình hành', 'Các mặt bên của hình lăng trụ là hình chữ nhật'),
    ('Các đường chéo của hình hộp cắt nhau tại trung điểm của mỗi đường', 'Các đường chéo của hình hộp có độ dài bằng nhau'),
]


@lesson('g11-space-07')
def _b13():
    def pp_q(r, lv='NB'):
        i = r.randrange(len(PP))
        others = r.sample([x for j, x in enumerate(PP) if j != i], 3)
        if TF(r):
            return mcq(r, 'Khẳng định nào sau đây đúng?', PP[i][0] + '.', [o[1] + '.' for o in others], 'Điều kiện, tính chất của hai mặt phẳng song song; hình lăng trụ, hình hộp.', lv)
        return mcq(r, 'Khẳng định nào sau đây sai?', PP[i][1] + '.', [o[0] + '.' for o in others], 'Điều kiện, tính chất của hai mặt phẳng song song; hình lăng trụ, hình hộp.', lv)

    def i1(r):
        return pp_q(r)

    def i2(r):
        return pp_q(r)

    def i3(r):
        return mcq_fact(r, at(13, ctx_box), 'NB')

    def i4(r):
        return mcq_fact(r, at(13, ctx_prism), 'NB')

    def i5(r):     # đếm lăng trụ
        n = r.randint(3, 10)
        kind = pick(r, ['cạnh', 'mặt', 'đỉnh'])
        v = {'cạnh': 3 * n, 'mặt': n + 2, 'đỉnh': 2 * n}[kind]
        return mcq(r, 'Hình lăng trụ có đáy là đa giác %d cạnh có tất cả bao nhiêu %s?' % (n, kind), m(str(v)), [m(str(x)) for x in (3 * n, n + 2, 2 * n, 2 * n + 2, n + 1) if x != v][:3],
                   'Lăng trụ đáy \\(n\\)-giác có \\(3n\\) cạnh, \\(n+2\\) mặt, \\(2n\\) đỉnh.', 'NB')

    def i6(r):     # mặt song song trong hình hộp
        good, bad = pick(r, [('(ABB\'A\')', ['(BCC\'B\')', '(ADD\'A\')', '(ACC\'A\')']), ('(ADD\'A\')', ['(ABB\'A\')', '(DCC\'D\')', '(BDD\'B\')'])])
        q = '(DCC\'D\')' if good == '(ABB\'A\')' else '(BCC\'B\')'
        return mcq(r, 'Cho hình hộp \\(ABCD.A\'B\'C\'D\'\\). Mặt phẳng \\(%s\\) song song với mặt phẳng nào sau đây?' % q, m(good), [m(x) for x in bad], 'Hai mặt đối diện của hình hộp song song với nhau.', 'NB')

    def i7(r):     # Thalès
        a, b = r.randint(2, 12), r.randint(2, 12)
        k = pick(r, [F(1, 2), F(3, 2), 2, 3, F(2, 3)])
        A1, B1 = a * k, b * k
        return mcq(r, 'Ba mặt phẳng đôi một song song cắt đường thẳng \\(d\\) tại \\(A, B, C\\) và cắt đường thẳng \\(d\'\\) tại \\(A\', B\', C\'\\). Biết \\(AB=%d\\), \\(BC=%d\\), \\(A\'B\'=%s\\). Độ dài \\(B\'C\'\\) bằng' % (a, b, num(A1)), m(num(B1)),
                   [m(num(x)) for x in (F(a * b, 1) / A1 if A1 else 1, b, A1 + b - a if A1 + b - a > 0 else b + 1, B1 + 1) if x != B1], 'Định lí Thalès: \\(\\dfrac{AB}{A\'B\'}=\\dfrac{BC}{B\'C\'}\\Rightarrow B\'C\'=%s\\).' % num(B1), 'NB')

    def i8(r):     # hình hộp có bao nhiêu
        k = pick(r, [('mặt', 6), ('cạnh', 12), ('đỉnh', 8), ('đường chéo', 4)])
        return mcq(r, 'Hình hộp có bao nhiêu %s?' % k[0], m(str(k[1])), [m(str(x)) for x in (4, 6, 8, 12, 10) if x != k[1]][:3], 'Hình hộp có 8 đỉnh, 12 cạnh, 6 mặt và 4 đường chéo.', 'NB')

    def i9(r):
        return mcq_fact(r, at(13, ctx_box), 'TH')

    def i10(r):
        return mcq_fact(r, at(13, ctx_pyr), 'VD')

    def i11(r):    # Thalès ngược
        a, b = r.randint(2, 15), r.randint(2, 15)
        tot = r.randint(2, 6) * (a + b)
        x = F(a * tot, a + b)
        return mcq(r, 'Ba mặt phẳng đôi một song song cắt đường thẳng \\(d\\) tại \\(A, B, C\\) (\\(B\\) nằm giữa \\(A\\) và \\(C\\)) và cắt \\(d\'\\) tại \\(A\', B\', C\'\\). Biết \\(AB=%d\\), \\(BC=%d\\), \\(A\'C\'=%d\\). Độ dài \\(A\'B\'\\) bằng' % (a, b, tot), m(num(x)),
                   [m(num(y)) for y in (F(b * tot, a + b), F(tot, 2), x + 1) if y != x] + [m(num(x + 2))], '\\(\\dfrac{A\'B\'}{A\'C\'}=\\dfrac{AB}{AC}=\\dfrac{%d}{%d}\\Rightarrow A\'B\'=%s\\).' % (a, a + b, num(x)), 'TH')

    def i12(r):    # mặt phẳng song song trong hình chóp
        M, N, P = pick(r, NAMES)
        return mcq(r, 'Cho hình chóp \\(S.ABCD\\) có đáy là hình bình hành; \\(%s, %s, %s\\) lần lượt là trung điểm của \\(SA, SB, SC\\). Mặt phẳng \\((%s%s%s)\\) song song với mặt phẳng nào sau đây?' % (M, N, P, M, N, P),
                   m('(ABCD)'), [m(x) for x in ('(SAB)', '(SCD)', '(SAD)')], '\\(%s%s\\parallel AB\\), \\(%s%s\\parallel BC\\) (hai đường cắt nhau) nên \\((%s%s%s)\\parallel(ABCD)\\).' % (M, N, N, P, M, N, P), 'TH')

    def ii1(r):
        return tf_fact(r, at(13, ctx_box))

    def ii2(r):
        return tf_fact(r, at(13, ctx_prism))

    def ii3(r):
        return tf_fact(r, at(13, ctx_pyr))

    def ii4(r):    # Thalès
        a, b = r.randint(2, 10), r.randint(2, 10)
        k = pick(r, [2, 3, F(3, 2), F(5, 2)])
        A = tv_pair(r, F(a, b), F(b, a) if a != b else F(a + 1, b))
        B = tv_pair(r, k * b, k * a if a != b else k * b + 1)
        Cc = tv_pair(r, k * (a + b), a + b)
        D = TF(r)
        return tf('Ba mặt phẳng đôi một song song \\((P), (Q), (R)\\) cắt đường thẳng \\(d\\) lần lượt tại \\(A, B, C\\) và cắt đường thẳng \\(d\'\\) lần lượt tại \\(A\', B\', C\'\\). Biết \\(AB=%d\\), \\(BC=%d\\), \\(A\'B\'=%s\\).' % (a, b, num(k * a)),
                  [('\\(\\dfrac{AB}{BC}=%s\\).' % num(A[0]), A[1], 'NB'), ('\\(B\'C\'=%s\\).' % num(B[0]), B[1], 'NB'), ('\\(A\'C\'=%s\\).' % num(Cc[0]), Cc[1], 'TH'),
                   ('\\(\\dfrac{A\'B\'}{AB}=\\dfrac{B\'C\'}{BC}=\\dfrac{A\'C\'}{AC}\\).' if D else '\\(\\dfrac{A\'B\'}{AB}=\\dfrac{BC}{B\'C\'}\\).', D or (k == 1), 'VD')],
                  'Định lí Thalès: \\(\\dfrac{AB}{A\'B\'}=\\dfrac{BC}{B\'C\'}=\\dfrac{AC}{A\'C\'}\\); \\(B\'C\'=%s\\), \\(A\'C\'=%s\\).' % (num(k * b), num(k * (a + b))))

    def iii1(r):
        n = r.randint(3, 20)
        kind = pick(r, ['cạnh', 'mặt', 'đỉnh'])
        v = {'cạnh': 3 * n, 'mặt': n + 2, 'đỉnh': 2 * n}[kind]
        return short('Một hình lăng trụ có đáy là đa giác \\(%d\\) cạnh. Hình lăng trụ đó có bao nhiêu %s?' % (n, kind), v, 'Lăng trụ đáy \\(n\\)-giác có \\(3n\\) cạnh, \\(n+2\\) mặt, \\(2n\\) đỉnh.', 'TH')

    def iii2(r):
        a, b = r.randint(2, 20), r.randint(2, 20)
        k = pick(r, [2, 3, F(3, 2), F(1, 2), F(5, 2)])
        return sa('Ba mặt phẳng đôi một song song cắt đường thẳng \\(d\\) tại \\(A, B, C\\) và cắt \\(d\'\\) tại \\(A\', B\', C\'\\). Biết \\(AB=%d\\), \\(BC=%d\\), \\(A\'B\'=%s\\). Tính \\(B\'C\'\\).' % (a, b, num(k * a)), k * b,
                  '\\(B\'C\'=\\dfrac{A\'B\'\\cdot BC}{AB}=%s\\).' % num(k * b), 'TH')

    def iii3(r):
        E = 3 * r.randint(3, 30)
        n = E // 3
        return short('Một hình lăng trụ có \\(%d\\) cạnh. Hình lăng trụ đó có bao nhiêu mặt?' % E, n + 2, '\\(3n=%d\\Rightarrow n=%d\\); số mặt \\(n+2=%d\\).' % (E, n, n + 2), 'TH')

    def iii4(r):   # hình hộp: AC' và A'C cắt nhau tại O
        a = r.randint(3, 40) * 2
        return short('Cho hình hộp \\(ABCD.A\'B\'C\'D\'\\) có \\(AC\'=%d\\). Gọi \\(O\\) là giao điểm của \\(AC\'\\) và \\(A\'C\\). Tính \\(AO\\).' % a, a // 2, 'Các đường chéo hình hộp cắt nhau tại trung điểm mỗi đường: \\(AO=\\dfrac{AC\'}{2}=%d\\).' % (a // 2), 'TH')

    def iii5(r):   # mặt phẳng song song với đáy hình chóp tam giác
        k = pick(r, [F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        a, b, c = r.randint(3, 15) * 5, r.randint(3, 15) * 5, r.randint(3, 15) * 5
        if a + b <= c or b + c <= a or a + c <= b:
            raise ValueError
        v = k * (a + b + c)
        return sa('Cho hình chóp \\(S.ABC\\) có \\(AB=%d\\), \\(BC=%d\\), \\(CA=%d\\). Mặt phẳng \\((\\alpha)\\) song song với \\((ABC)\\) cắt \\(SA, SB, SC\\) lần lượt tại \\(A\', B\', C\'\\) với \\(\\dfrac{SA\'}{SA}=%s\\). Tính chu vi tam giác \\(A\'B\'C\'\\).' % (a, b, c, num(k)), v,
                  'Theo định lí Thalès, \\(A\'B\'=%s AB\\), …; chu vi \\(=%s\\cdot %d=%s\\).' % (num(k), num(k), a + b + c, num(v)), 'VD')

    def iii6(r):   # Thalès 3 đoạn
        a, b = r.randint(2, 15), r.randint(2, 15)
        tot = r.randint(10, 60)
        x = F(b * tot, a + b)
        return sa('Ba mặt phẳng đôi một song song cắt đường thẳng \\(d\\) tại \\(A, B, C\\) (\\(B\\) nằm giữa \\(A, C\\)) và cắt \\(d\'\\) tại \\(A\', B\', C\'\\). Biết \\(AB=%d\\), \\(BC=%d\\), \\(A\'C\'=%d\\). Tính \\(B\'C\'\\).' % (a, b, tot), x,
                  '\\(\\dfrac{B\'C\'}{A\'C\'}=\\dfrac{BC}{AC}=\\dfrac{%d}{%d}\\Rightarrow B\'C\'=%s\\).' % (b, a + b, num(x)), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]


# =====================================================================
# Bài 14. Phép chiếu song song
# =====================================================================
PROJ = [
    ('Phép chiếu song song biến ba điểm thẳng hàng thành ba điểm thẳng hàng và không làm thay đổi thứ tự của chúng', 'Phép chiếu song song có thể biến ba điểm thẳng hàng thành ba điểm không thẳng hàng'),
    ('Phép chiếu song song biến hai đường thẳng song song thành hai đường thẳng song song hoặc trùng nhau', 'Phép chiếu song song luôn biến hai đường thẳng song song thành hai đường thẳng cắt nhau'),
    ('Phép chiếu song song giữ nguyên tỉ số độ dài của hai đoạn thẳng nằm trên hai đường thẳng song song hoặc cùng nằm trên một đường thẳng', 'Phép chiếu song song luôn giữ nguyên độ dài của mọi đoạn thẳng'),
    ('Phép chiếu song song biến trung điểm của đoạn thẳng thành trung điểm của hình chiếu đoạn thẳng đó', 'Phép chiếu song song biến trung điểm của đoạn thẳng thành một điểm chia đoạn hình chiếu theo tỉ số khác 1'),
    ('Hình chiếu song song của một hình vuông có thể là một hình bình hành', 'Hình chiếu song song của một hình vuông luôn là một hình vuông'),
    ('Hình chiếu song song của một tam giác (mặt phẳng chứa nó không song song với phương chiếu) là một tam giác', 'Hình chiếu song song của một tam giác luôn là một tam giác bằng nó'),
    ('Phép chiếu song song không bảo toàn độ lớn của góc', 'Phép chiếu song song luôn bảo toàn độ lớn của góc'),
    ('Hình chiếu song song của trọng tâm tam giác là trọng tâm của tam giác hình chiếu', 'Hình chiếu song song của trọng tâm tam giác là trực tâm của tam giác hình chiếu'),
]


@lesson('g11-space-08')
def _b14():
    def pr_q(r, lv='NB'):
        i = r.randrange(len(PROJ))
        others = r.sample([x for j, x in enumerate(PROJ) if j != i], 3)
        if TF(r):
            return mcq(r, 'Khẳng định nào sau đây đúng?', PROJ[i][0] + '.', [o[1] + '.' for o in others], 'Tính chất của phép chiếu song song.', lv)
        return mcq(r, 'Khẳng định nào sau đây sai?', PROJ[i][1] + '.', [o[0] + '.' for o in others], 'Tính chất của phép chiếu song song.', lv)

    def i1(r):
        return pr_q(r)

    def i2(r):
        return pr_q(r)

    def i3(r):
        return pr_q(r)

    def i4(r):     # hình biểu diễn
        sh = pick(r, [('hình vuông', 'hình bình hành', ['hình thang không phải hình bình hành', 'tam giác', 'ngũ giác']),
                      ('hình chữ nhật', 'hình bình hành', ['tứ giác có hai cạnh đối không song song', 'tam giác', 'đường tròn']),
                      ('hình thang', 'hình thang', ['tam giác', 'ngũ giác', 'tứ giác không có cặp cạnh đối nào song song']),
                      ('tam giác đều', 'tam giác', ['hình bình hành', 'đoạn thẳng không suy biến từ tam giác', 'ngũ giác']),
                      ('hình thoi', 'hình bình hành', ['hình thang không phải hình bình hành', 'tam giác', 'ngũ giác'])])
        return mcq(r, 'Hình biểu diễn của một %s (qua phép chiếu song song, mặt phẳng chứa hình không song song với phương chiếu) có thể là' % sh[0], sh[1], sh[2],
                   'Phép chiếu song song giữ nguyên tính song song của các cạnh, không giữ góc và độ dài.', 'NB')

    def i5(r):     # tỉ số được bảo toàn
        p, q = r.sample(range(1, 6), 2)
        return mcq(r, 'Điểm \\(M\\) thuộc đoạn \\(AB\\) với \\(\\dfrac{AM}{MB}=\\dfrac{%d}{%d}\\). Qua phép chiếu song song, \\(A, B, M\\) có hình chiếu là \\(A\', B\', M\'\\). Tỉ số \\(\\dfrac{A\'M\'}{M\'B\'}\\) bằng' % (p, q), m(num(F(p, q))),
                   [m(num(x)) for x in (F(q, p), F(p, p + q), F(q, p + q)) if x != F(p, q)] + [m(num(F(p, q) + 1))], 'Phép chiếu song song giữ nguyên tỉ số của hai đoạn thẳng cùng nằm trên một đường thẳng.', 'NB')

    def i6(r):     # ảnh của trung điểm, độ dài
        a = r.randint(3, 40) * 2
        return mcq(r, 'Qua một phép chiếu song song, đoạn thẳng \\(AB\\) có hình chiếu là đoạn \\(A\'B\'\\) dài \\(%d\\) cm và trung điểm \\(M\\) của \\(AB\\) có hình chiếu là \\(M\'\\). Độ dài \\(A\'M\'\\) bằng' % a, m('%d\\text{ cm}' % (a // 2)),
                   [m('%s\\text{ cm}' % num(x)) for x in (a, F(a, 3), F(a, 4))], '\\(M\'\\) là trung điểm \\(A\'B\'\\): \\(A\'M\'=\\dfrac{%d}{2}=%d\\) cm.' % (a, a // 2), 'NB')

    def i7(r):     # hình chiếu của hai đường thẳng song song
        return mcq(r, 'Qua phép chiếu song song (phương chiếu không song song với chúng), hình chiếu của hai đường thẳng song song là', 'hai đường thẳng song song hoặc trùng nhau',
                   ['hai đường thẳng cắt nhau', 'hai đường thẳng chéo nhau', 'luôn là hai đường thẳng vuông góc'], 'Tính chất của phép chiếu song song.', 'NB')

    def i8(r):     # trọng tâm
        a = r.randint(3, 30) * 3
        return mcq(r, 'Tam giác \\(ABC\\) có trọng tâm \\(G\\), trung tuyến \\(AM\\). Qua phép chiếu song song, \\(A, M, G\\) có hình chiếu \\(A\', M\', G\'\\) với \\(A\'M\'=%d\\). Độ dài \\(A\'G\'\\) bằng' % a, m(str(2 * a // 3)),
                   [m(num(x)) for x in (F(a, 3), F(a, 2), a)] , '\\(\\dfrac{A\'G\'}{A\'M\'}=\\dfrac{AG}{AM}=\\dfrac23\\Rightarrow A\'G\'=%d\\).' % (2 * a // 3), 'NB')

    def i9(r):     # TH: tỉ số trên hai đoạn song song
        k = pick(r, [2, 3, F(1, 2), F(3, 2)])
        a = r.randint(2, 20)
        return mcq(r, 'Hình thang \\(ABCD\\) có \\(AB\\parallel CD\\), \\(AB=%s\\cdot CD\\). Qua phép chiếu song song, hình thang có hình chiếu là tứ giác \\(A\'B\'C\'D\'\\) với \\(C\'D\'=%d\\). Độ dài \\(A\'B\'\\) bằng' % (num(k), a), m(num(k * a)),
                   [m(num(x)) for x in (a, F(a) / k, k * a + 1) if x != k * a] + [m(num(2 * k * a))], 'Tỉ số độ dài hai đoạn thẳng song song được bảo toàn: \\(A\'B\'=%s\\cdot C\'D\'=%s\\).' % (num(k), num(k * a)), 'TH')

    def i10(r):    # TH: điểm chia đoạn
        p, q = r.sample(range(1, 6), 2)
        L = (p + q) * r.randint(1, 8)
        return mcq(r, 'Điểm \\(M\\) thuộc đoạn \\(AB\\) với \\(\\dfrac{AM}{AB}=\\dfrac{%d}{%d}\\). Qua phép chiếu song song, \\(A\'B\'=%d\\). Độ dài \\(A\'M\'\\) bằng' % (p, p + q, L), m(num(F(p * L, p + q))),
                   [m(num(x)) for x in (F(q * L, p + q), F(L, 2) if F(L, 2) != F(p * L, p + q) else L, F(p * L, q))], '\\(A\'M\'=\\dfrac{%d}{%d}A\'B\'=%s\\).' % (p, p + q, num(F(p * L, p + q))), 'TH')

    def i11(r):    # khẳng định về hình biểu diễn hình hộp / tứ diện
        return mcq(r, 'Khi vẽ hình biểu diễn của một hình không gian, điều nào sau đây phải được giữ nguyên?', 'tính song song của hai đường thẳng',
                   ['độ dài các đoạn thẳng', 'độ lớn các góc', 'tính vuông góc của hai đường thẳng'], 'Phép chiếu song song (dùng để vẽ hình biểu diễn) bảo toàn tính song song.', 'TH')

    def i12(r):
        return pr_q(r, 'TH')

    def ii1(r):
        idx = r.sample(range(len(PROJ)), 4)
        items, sol = [], []
        for j, lv in zip(idx, ('NB', 'NB', 'TH', 'VD')):
            ok = TF(r)
            items.append(((PROJ[j][0] if ok else PROJ[j][1]) + '.', ok, lv))
            sol.append(PROJ[j][0])
        return tf('Xét các khẳng định về phép chiếu song song.', items, 'Khẳng định đúng: ' + '; '.join(sol) + '.')

    def ii2(r):    # tỉ số
        p, q = r.sample(range(1, 6), 2)
        L = (p + q) * r.randint(1, 6)
        A = TF(r)
        B = tv_pair(r, F(p, q), F(q, p))
        Cc = tv_pair(r, F(p * L, p + q), F(q * L, p + q))
        D = tv_pair(r, F(q * L, p + q), F(L, 2) if F(L, 2) != F(q * L, p + q) else F(q * L, p + q) + 1)
        return tf('Điểm \\(M\\) thuộc đoạn \\(AB\\) với \\(\\dfrac{AM}{MB}=\\dfrac{%d}{%d}\\). Qua phép chiếu song song lên mặt phẳng \\((P)\\), \\(A, B, M\\) có hình chiếu \\(A\', B\', M\'\\), với \\(A\'B\'=%d\\).' % (p, q, L),
                  [('\\(M\'\\) %s đoạn thẳng \\(A\'B\'\\).' % ('thuộc' if A else 'không thuộc'), A, 'NB'), ('\\(\\dfrac{A\'M\'}{M\'B\'}=%s\\).' % num(B[0]), B[1], 'NB'),
                   ('\\(A\'M\'=%s\\).' % num(Cc[0]), Cc[1], 'TH'), ('\\(M\'B\'=%s\\).' % num(D[0]), D[1], 'VD')],
                  'Phép chiếu song song giữ thứ tự và tỉ số: \\(\\dfrac{A\'M\'}{M\'B\'}=\\dfrac{%d}{%d}\\), \\(A\'M\'=%s\\), \\(M\'B\'=%s\\).' % (p, q, num(F(p * L, p + q)), num(F(q * L, p + q))))

    def ii3(r):    # hình bình hành
        a, b = r.randint(2, 20), r.randint(2, 20)
        A = TF(r)
        B = tv_pair(r, a, b if a != b else a + 1)
        Cc = TF(r)
        D = tv_pair(r, F(b, 2), b)
        return tf('Hình bình hành \\(ABCD\\) có tâm \\(O\\). Qua phép chiếu song song (mặt phẳng \\(ABCD\\) không song song với phương chiếu), hình chiếu là \\(A\'B\'C\'D\'\\) với \\(A\'B\'=%d\\), \\(B\'C\'=%d\\); \\(O\\) có hình chiếu \\(O\'\\).' % (a, b),
                  [('\\(A\'B\'C\'D\'\\) là %s.' % ('hình bình hành' if A else 'hình chữ nhật trong mọi trường hợp'), A, 'NB'), ('\\(C\'D\'=%d\\).' % B[0], B[1], 'NB'),
                   ('\\(O\'\\) là %s.' % ('giao điểm hai đường chéo của \\(A\'B\'C\'D\'\\)' if Cc else 'trung điểm của \\(A\'B\'\\)'), Cc, 'TH'),
                   ('Gọi \\(M\\) là trung điểm \\(CD\\) và \\(M\'\\) là hình chiếu của \\(M\\); khi đó \\(O\'M\'=%s\\).' % num(D[0]), D[1], 'VD')],
                  'Phép chiếu song song biến hình bình hành thành hình bình hành, trung điểm thành trung điểm; \\(OM\\) là đường trung bình của tam giác \\(ACD\\) nên \\(OM=\\dfrac{AD}{2}\\), \\(O\'M\'=\\dfrac{A\'D\'}{2}=\\dfrac{%d}{2}\\).' % b)

    def ii4(r):    # trọng tâm
        a = r.randint(2, 20) * 3
        A = TF(r)
        B = tv_pair(r, F(2 * a, 3), F(a, 3))
        Cc = tv_pair(r, F(a, 3), F(a, 2))
        D = TF(r)
        return tf('Tam giác \\(ABC\\) có trọng tâm \\(G\\) và trung tuyến \\(AM\\). Qua phép chiếu song song, các điểm \\(A, B, C, M, G\\) có hình chiếu \\(A\', B\', C\', M\', G\'\\) và \\(A\'M\'=%d\\).' % a,
                  [('\\(M\'\\) là trung điểm của \\(B\'C\'\\).', True, 'NB') if A else ('\\(M\'\\) là trung điểm của \\(A\'B\'\\).', False, 'NB'),
                   ('\\(A\'G\'=%s\\).' % num(B[0]), B[1], 'NB'), ('\\(G\'M\'=%s\\).' % num(Cc[0]), Cc[1], 'TH'),
                   ('\\(G\'\\) là trọng tâm của tam giác \\(A\'B\'C\'\\).' if D else '\\(G\'\\) là tâm đường tròn ngoại tiếp tam giác \\(A\'B\'C\'\\) trong mọi trường hợp.', D, 'VD')],
                  'Trung điểm biến thành trung điểm, tỉ số trên một đường thẳng được giữ: \\(A\'G\'=\\dfrac23 A\'M\'=%s\\), \\(G\'M\'=%s\\); \\(G\'\\) là trọng tâm tam giác \\(A\'B\'C\'\\).' % (num(F(2 * a, 3)), num(F(a, 3))))

    def iii1(r):
        p, q = r.sample(range(1, 7), 2)
        L = (p + q) * r.randint(1, 9)
        return short('Điểm \\(M\\) thuộc đoạn \\(AB\\) với \\(\\dfrac{AM}{MB}=\\dfrac{%d}{%d}\\). Qua phép chiếu song song, \\(A\'B\'=%d\\). Tính \\(A\'M\'\\).' % (p, q, L), p * L // (p + q),
                     '\\(A\'M\'=\\dfrac{%d}{%d}\\cdot %d=%d\\).' % (p, p + q, L, p * L // (p + q)), 'TH')

    def iii2(r):
        a = r.randint(2, 30) * 3
        return short('Tam giác \\(ABC\\) có trọng tâm \\(G\\), trung tuyến \\(AM\\). Qua phép chiếu song song, \\(A\'M\'=%d\\). Tính \\(A\'G\'\\).' % a, 2 * a // 3, '\\(A\'G\'=\\dfrac23 A\'M\'=%d\\).' % (2 * a // 3), 'TH')

    def iii3(r):
        k = pick(r, [2, 3, 4, F(3, 2), F(5, 2)])
        a = r.randint(2, 20) * 2
        return sa('Hình thang \\(ABCD\\) có \\(AB\\parallel CD\\) và \\(AB=%s\\cdot CD\\). Hình chiếu song song của nó là \\(A\'B\'C\'D\'\\) với \\(C\'D\'=%d\\). Tính \\(A\'B\'\\).' % (num(k), a), k * a,
                  '\\(A\'B\'=%s\\cdot C\'D\'=%s\\).' % (num(k), num(k * a)), 'TH')

    def iii4(r):
        a = r.randint(3, 40) * 2
        return short('Qua phép chiếu song song, đoạn \\(AB\\) có hình chiếu \\(A\'B\'=%d\\); \\(M\\) là trung điểm \\(AB\\) có hình chiếu \\(M\'\\). Tính \\(A\'M\'\\).' % a, a // 2, '\\(M\'\\) là trung điểm \\(A\'B\'\\).', 'TH')

    def iii5(r):   # điểm chia và tổng
        p, q = r.sample(range(1, 6), 2)
        L = (p + q) * r.randint(2, 8)
        AM = F(p * L, p + q)
        MB = L - AM
        v = MB - AM if MB > AM else AM - MB
        return sa('Điểm \\(M\\) thuộc đoạn \\(AB\\) với \\(\\dfrac{AM}{MB}=\\dfrac{%d}{%d}\\). Qua phép chiếu song song, \\(A\'B\'=%d\\). Tính hiệu độ dài \\(|A\'M\'-M\'B\'|\\).' % (p, q, L), v,
                  '\\(A\'M\'=%s\\), \\(M\'B\'=%s\\); hiệu bằng \\(%s\\).' % (num(AM), num(MB), num(v)), 'VD')

    def iii6(r):   # trọng tâm và trung điểm
        a = r.randint(2, 20) * 6
        return short('Tam giác \\(ABC\\) có trọng tâm \\(G\\), \\(M\\) là trung điểm \\(BC\\). Qua phép chiếu song song, \\(A\'M\'=%d\\). Gọi \\(N\\) là trung điểm của \\(AG\\), \\(N\'\\) là hình chiếu của \\(N\\). Tính \\(N\'M\'\\).' % a, 2 * a // 3,
                     '\\(AN=NG=GM=\\dfrac{AM}{3}\\) nên \\(NM=\\dfrac23 AM\\); tỉ số được giữ nên \\(N\'M\'=\\dfrac23 A\'M\'=%d\\).' % (2 * a // 3), 'VD')

    return [i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, ii1, ii2, ii3, ii4, iii1, iii2, iii3, iii4, iii5, iii6]
