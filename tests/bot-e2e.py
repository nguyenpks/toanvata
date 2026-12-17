"""Kiểm thử giao diện module bot (Playwright). Chạy:
   node tests/worker-sim.js 8799 &   python3 -m http.server 8765 &   python3 tests/bot-e2e.py
   Máy chủ chính (workers.dev) được chuyển hướng sang máy chủ mô phỏng 8799 – không chạm máy chủ thật."""
import json, os, sys, time, urllib.request
from playwright.sync_api import sync_playwright

SITE, SIM, MAIN = 'http://localhost:8765/', 'http://localhost:8799/', 'https://toanvata.toanvata.workers.dev/'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/bot-e2e'
os.makedirs(OUT, exist_ok=True)
P = F = 0
def ok(c, m):
    global P, F
    P, F = P + bool(c), F + (not c)
    print(('ĐẠT  ' if c else 'LỖI  ') + m, flush=True)
def sim(body):
    return json.loads(urllib.request.urlopen(urllib.request.Request(SIM, data=json.dumps(body).encode(), method='POST'), timeout=30).read())

mode = {'delay': 0, 'fail': 0}
def forward(route):
    req = route.request
    if mode['delay']: time.sleep(mode['delay'])
    if mode['fail'] and req.post_data and 'bot_' in req.post_data:
        route.fulfill(status=500, body='{"ok":false,"error":"giả lập quá tải"}', headers={'content-type': 'application/json', 'access-control-allow-origin': '*'}); return
    r = route.fetch(url=SIM)
    route.fulfill(response=r)

def setcfg(pg, **kv):
    ids = {'stu': 'bStu', 'tea': 'bTea', 'logins': 'bLogins', 'conc': 'bConc', 'rps': 'bRps', 'think': 'bThink', 'bad': 'bBad', 'maxErr': 'bMaxErr', 'maxMs': 'bMaxMs'}
    for k, v in kv.items(): pg.fill('#' + ids[k], str(v))

def wait_done(pg, timeout=120):
    t = time.time()
    while time.time() - t < timeout:
        if not pg.evaluate('BotLab.state().running'): return True
        time.sleep(0.5)
    return False

adm = sim({'action': 'login', 'user': 'admin', 'pass': '444444'})['token']
stats0 = sim({'action': 'a_stats', 'token': adm})

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}, accept_downloads=True)
    ctx.route(MAIN + '**', forward)
    ctx.route('**/cdn.jsdelivr.net/**', lambda r: r.abort())
    pg = ctx.new_page(); pg.on('dialog', lambda d: d.accept())
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(SITE + '#/login'); pg.wait_for_timeout(1200)
    pg.fill('#loginForm input[name=user]', 'admin'); pg.fill('#loginForm input[name=pass]', '444444')
    pg.click('#loginForm button[type=submit]'); pg.wait_for_timeout(1500)
    pg.goto(SITE + '#/teacher/admin'); pg.wait_for_timeout(1500)
    ok(pg.locator('a[href="#/teacher/bots"]').count() == 1, 'trang Quản lý tài khoản có nút vào module bot')
    pg.goto(SITE + '#/teacher/bots'); pg.wait_for_timeout(1500)
    ok(pg.locator('#bLive').count() == 1 and pg.locator('[data-bot=start]').count() == 1, 'mở được trang kiểm thử bot (quản trị)')
    for t in ['Tổng số bot', 'Bot đang hoạt động', 'Tổng lượt đăng nhập thử nghiệm', 'Thành công · Thất bại', 'Phản hồi trung bình']:
        ok(t in pg.inner_text('#bLive'), 'có ô chỉ số: ' + t)
    for t in ['▶ Bắt đầu', '⏸ Tạm dừng', '⛔ Dừng khẩn cấp', '🗑 Xoá dữ liệu thử nghiệm', '⬇ CSV', '⬇ Excel']:
        ok(pg.locator('.bbar', has_text=t).count() == 1, 'có nút: ' + t)

    # 1) chưa xác nhận máy chủ chính → không chạy
    pg.click('[data-bot=start]'); pg.wait_for_timeout(300)
    ok('xác nhận' in pg.inner_text('#bMsg'), 'máy chủ chính: phải đánh dấu xác nhận mới chạy')
    # giới hạn an toàn của máy chủ chính
    setcfg(pg, stu=500, conc=999, rps=999, logins=99999); pg.check('#bConfirm')
    cfg = pg.evaluate("(()=>{document.querySelector('[data-bot=prepare]');return null})()")
    # 2) chạy kịch bản đầy đủ
    setcfg(pg, stu=20, tea=2, logins=60, conc=10, rps=10, think=50, bad=10)
    t0 = time.time(); pg.click('[data-bot=start]')
    pg.wait_for_timeout(2500); pg.screenshot(path=OUT + '/1-dang-chay.png', full_page=True)
    ok(pg.evaluate('BotLab.state().active') > 0, 'đang chạy có bot hoạt động đồng thời')
    ok(wait_done(pg), 'chạy xong 60 lượt (%.1f giây)' % (time.time() - t0))
    s = pg.evaluate('BotLab.summary()')
    print('   tóm tắt:', json.dumps({k: s[k] for k in ['bots', 'sessions', 'logins', 'loginOk', 'loginFail', 'loginBad', 'loginUnexpected', 'requests', 'errors', 'avgMs', 'p95Ms', 'rps']}, ensure_ascii=False))
    ok(s['bots'] == 22 and s['sessions'] == 60, '22 bot (20 HS + 2 GV), 60 phiên')
    ok(s['loginOk'] == 60 and s['loginUnexpected'] == 0, 'đăng nhập đúng: 60/60 thành công')
    ok(s['errors'] == 0, 'không có yêu cầu lỗi (đăng nhập sai cố ý đều bị từ chối đúng: %d lượt)' % s['loginBad'])
    names = {x['step'] for x in s['steps']}
    for st in ['Đăng nhập', 'Xem danh mục bài học', 'Xem nội dung lý thuyết', 'Làm bài tập mẫu', 'Nộp bài', 'Đăng xuất', 'GV: tổng quan', 'GV: danh sách lớp', 'GV: bảng điểm']:
        ok(st in names, 'kịch bản có bước: ' + st)
    sec = pg.evaluate("(()=>{const t=BotLab.state().req.filter(r=>r.step!=='logout').map(r=>Date.parse(r.t)).sort((a,b)=>a-b);let m=0,j=0;for(let i=0;i<t.length;i++){while(t[i]-t[j]>=1000)j++;m=Math.max(m,i-j+1);}return m})()")
    ok(sec <= 10, 'giới hạn tốc độ: nhiều nhất %d yêu cầu bắt đầu trong 1 giây bất kỳ (giới hạn 10)' % sec)
    ok('100%' in pg.inner_text('.bprog'), 'thanh tiến trình đạt 100%')
    ok(pg.evaluate("document.getElementById('bChart').width") > 0, 'biểu đồ hoạt động được vẽ')
    pg.screenshot(path=OUT + '/2-ket-qua.png', full_page=True)
    # dữ liệu thật không đổi
    stats1 = sim({'action': 'a_stats', 'token': adm})
    ok(stats1['logins'] == stats0['logins'] + 1 and stats1['students'] == stats0['students'] and stats1['exams'] == stats0['exams'],
       'thống kê thật không đổi (chỉ +1 lượt đăng nhập của quản trị viên trên trình duyệt)')
    st = sim({'action': 'bot_status', 'token': adm})
    ok(st['counts']['students'] == 20 and st['counts']['exams'] == 20 and len(st['runs']) == 1, 'máy chủ: 20 HS bot, 20 bài làm bot, đã lưu báo cáo lần chạy')
    # 3) xuất báo cáo
    with pg.expect_download() as d: pg.click('[data-bot=csv]')
    path = OUT + '/bao-cao.csv'; d.value.save_as(path); txt = open(path, encoding='utf-8-sig').read()
    ok('BÁO CÁO KIỂM THỬ' in txt and 'Đăng nhập thành công,60' in txt and txt.count('\n') > 100, 'xuất CSV (%d dòng)' % txt.count('\n'))
    with pg.expect_download() as d: pg.click('[data-bot=xls]')
    path = OUT + '/bao-cao.xls'; d.value.save_as(path); x = open(path, encoding='utf-8').read()
    ok('<Worksheet ss:Name="Tổng hợp">' in x and 'Nhật ký' in x, 'xuất Excel (3 trang tính)')

    # 4) tạm dừng / tiếp tục / dừng khẩn cấp
    setcfg(pg, logins=400, conc=10, rps=10, think=200, bad=0)
    pg.click('[data-bot=start]'); pg.wait_for_timeout(2500)
    pg.click('[data-bot=pause]'); pg.wait_for_timeout(2500)
    d1 = pg.evaluate('BotLab.state().done'); pg.wait_for_timeout(2000); d2 = pg.evaluate('BotLab.state().done')
    ok(d1 == d2 and pg.evaluate('BotLab.state().active') == 0, 'tạm dừng: không bắt đầu phiên mới (%d → %d)' % (d1, d2))
    pg.click('[data-bot=pause]'); pg.wait_for_timeout(7000)
    ok(pg.evaluate('BotLab.state().done') > d2, 'tiếp tục chạy sau khi bấm Tiếp tục')
    t = time.time(); pg.click('[data-bot=stop]'); stopped = wait_done(pg, 10)
    ok(stopped and time.time() - t < 3, 'dừng khẩn cấp: dừng hẳn sau %.2f giây' % (time.time() - t))
    ok(pg.evaluate('BotLab.state().done') < 400, 'dừng khẩn cấp trước khi đủ 400 lượt (%d)' % pg.evaluate('BotLab.state().done'))

    # 5) tự dừng khi máy chủ chậm (giả lập độ trễ 0,6 giây, ngưỡng 400 ms)
    mode['delay'] = 0.6
    setcfg(pg, logins=200, conc=5, rps=10, think=0, maxMs=400)
    pg.click('[data-bot=start]'); wait_done(pg, 90); mode['delay'] = 0
    r = pg.evaluate('BotLab.state().stopReason')
    ok('phản hồi' in r, 'tự dừng khi phản hồi chậm: ' + r)
    # 6) tự dừng khi lỗi nhiều (giả lập máy chủ trả lỗi 500)
    mode['fail'] = 1
    setcfg(pg, logins=200, conc=5, rps=10, think=0, maxMs=4000, maxErr=20)
    pg.click('[data-bot=start]'); wait_done(pg, 60); mode['fail'] = 0
    r = pg.evaluate('BotLab.state().stopReason')
    ok('tỉ lệ lỗi' in r, 'tự dừng khi tỉ lệ lỗi cao: ' + r)
    pg.screenshot(path=OUT + '/3-tu-dung.png', full_page=True)

    # 7) xoá dữ liệu thử nghiệm
    pg.click('[data-bot=clear]'); pg.wait_for_timeout(1500)
    st = sim({'action': 'bot_status', 'token': adm})
    ok(all(v == 0 for v in st['counts'].values()), 'xoá dữ liệu thử nghiệm: còn 0 bot, 0 hoạt động, 0 bài làm')
    ok(sim({'action': 'login', 'user': 'hs00', 'pass': '111111'})['ok'], 'tài khoản học sinh thật vẫn đăng nhập được')

    # 8) máy chủ thử nghiệm riêng (nhập địa chỉ + đăng nhập quản trị)
    pg.check('input[name=bTarget][value=test]'); pg.fill('#bUrl', SIM)
    pg.fill('#bAU', 'admin'); pg.fill('#bAP', '444444'); pg.click('[data-bot=alogin]'); pg.wait_for_timeout(1000)
    ok('Đã đăng nhập' in pg.inner_text('#bAOk'), 'đăng nhập quản trị máy chủ thử nghiệm')
    pg.fill('#bAU', 'gv1'); pg.fill('#bAP', '222222')
    setcfg(pg, stu=10, tea=1, logins=20, conc=5, rps=20, think=0, maxMs=4000, bad=0)
    pg.click('[data-bot=start]'); wait_done(pg, 60)
    s = pg.evaluate('BotLab.summary()')
    ok(s['sessions'] == 20 and s['errors'] == 0, 'chạy trên máy chủ thử nghiệm: 20 phiên, 0 lỗi')

    # 9) quyền: giáo viên thường không vào được
    pg.evaluate("localStorage.clear()"); pg.goto(SITE + '#/login'); pg.wait_for_timeout(800)
    pg.fill('#loginForm input[name=user]', 'gv1'); pg.fill('#loginForm input[name=pass]', '222222'); pg.click('#loginForm button[type=submit]'); pg.wait_for_timeout(1200)
    pg.goto(SITE + '#/teacher/bots'); pg.wait_for_timeout(800)
    ok(pg.locator('#bLive').count() == 0 and 'quản trị' in pg.inner_text('#view'), 'giáo viên thường không mở được trang bot')
    ok(not errs, 'không có lỗi JavaScript trên trang' + (': ' + errs[0] if errs else ''))

    # 10) giao diện điện thoại
    m = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True)
    m.route(MAIN + '**', forward); m.route('**/cdn.jsdelivr.net/**', lambda r: r.abort())
    mp = m.new_page(); mp.goto(SITE + '#/login'); mp.wait_for_timeout(800)
    mp.fill('#loginForm input[name=user]', 'admin'); mp.fill('#loginForm input[name=pass]', '444444'); mp.click('#loginForm button[type=submit]'); mp.wait_for_timeout(1200)
    mp.goto(SITE + '#/teacher/bots'); mp.wait_for_timeout(1200)
    ow = mp.evaluate('document.documentElement.scrollWidth')
    ok(ow <= 392, 'điện thoại 390 px: không tràn ngang (%d px)' % ow)
    mp.screenshot(path=OUT + '/4-dien-thoai.png', full_page=True)
    b.close()
print('\nKết quả: %d đạt, %d lỗi' % (P, F))
sys.exit(1 if F else 0)
