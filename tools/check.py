"""모든 매뉴얼을 실제 브라우저로 열어 콘솔 오류와 시뮬레이터 렌더링을 확인한다."""
import asyncio, json, pathlib, subprocess, sys, time
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = 8711


async def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    topics = json.load(open(ROOT / 'data' / 'topics.json', encoding='utf-8'))
    ids = [t['id'] for t in (topics['topics'] if isinstance(topics, dict) else topics)]
    man = ROOT / 'data' / 'manuals'
    PENDING = set()
    for f in man.glob('*.json'):
        t = f.read_text(encoding='utf-8')
        m = json.loads(t)
        for part in m['parts']:
            for st in part['steps']:
                v = st.get('video')
                if v and not (ROOT / 'data' / 'screencasts' / (v['name'] + '.mp4')).exists():
                    PENDING.add(m['id'])
    if PENDING:
        print('아직 녹화되지 않은 영상이 있는 주제:', sorted(PENDING))
    fails = []
    try:
        async with async_playwright() as pw:
            br = await pw.chromium.launch(args=['--no-sandbox'])
            pg = await br.new_page(viewport={'width': 1280, 'height': 900})
            errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
            # 홈
            errs.clear()
            await pg.goto(f'http://localhost:{PORT}/', wait_until='networkidle')
            # 갈래를 하나씩 눌러 켜진 주제를 더하면 20개, 그림은 하나도 빠지지 않아야 한다
            btns = pg.locator('.home-filter button')
            cats = len(topics['categories'])
            shown = []
            for i in range(cats + 1):
                await btns.nth(i).click()
                await pg.wait_for_timeout(300)
                shown.append(await pg.locator('.pick:not(.off)').count())
            await btns.nth(0).click()
            total = sum(shown[1:])
            nopic = await pg.evaluate("""() => [...document.querySelectorAll('.pick')].filter((e) => {
                const g = e.querySelector('.pick-pic > img'); return g ? !g.naturalWidth : !e.querySelector('.pick-pic > svg'); }).map((e) => e.hash)""")
            good = not errs and total == 20 and shown[0] == 20 and all(shown) and not nopic
            print(f'홈: 전체 {shown[0]}개, 갈래별 {shown[1:]}, 그림 없는 주제 {nopic}' + ('  ✓' if good else f'  ⚠ {errs}'))
            if not good:
                fails.append(('home', errs, shown, nopic))
            for tid in ids:
                errs.clear()
                await pg.goto(f'http://localhost:{PORT}/#{tid}', wait_until='networkidle')
                await pg.wait_for_timeout(300)
                # 모든 시뮬레이터가 보이도록 끝까지 스크롤 (IntersectionObserver 발동)
                for _ in range(14):
                    await pg.mouse.wheel(0, 1400)
                    await pg.wait_for_timeout(110)
                await pg.wait_for_timeout(1200)
                nsim = await pg.locator('.sim').count()
                empty = await pg.locator('.sim .sim-body:empty').count()
                nvid = await pg.locator('.cast video').count()
                badge = await pg.locator('.vid-badge').count()
                ph = await pg.locator('.ph').all_inner_texts()
                ph = [x for x in ph if '불러오지 못' in x or '오류' in x]
                if tid in PENDING:   # 아직 녹화 안 된 영상의 404 는 제외
                    errs[:] = [e for e in errs if '404' not in e]
                ok = not errs and not empty and not ph
                print(f'  #{tid:14s} 시뮬 {nsim:2d} 영상 {nvid} 표시 {badge} '
                      + ('✓' if ok else '⚠ ' + str((errs[:2], empty, ph[:1]))))
                if not ok:
                    fails.append((tid, errs[:3], empty, ph[:1]))
            # 수업 모드 한 번 열어 보기
            errs.clear()
            await pg.goto(f'http://localhost:{PORT}/#abo', wait_until='networkidle')
            await pg.click('[data-a="classmode"], button:has-text("수업 모드")')
            await pg.wait_for_timeout(700)
            vis = await pg.locator('#classmode').is_visible()
            await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(400)
            await pg.keyboard.press('Escape')
            print(f'수업 모드: {"열림 ✓" if vis else "안 열림 ⚠"}' + (f' {errs[:2]}' if errs else ''))
            if not vis or errs:
                fails.append(('classmode', errs[:3]))
            await br.close()
    finally:
        srv.terminate()
    print('\n' + ('모두 통과' if not fails else f'문제 {len(fails)}건'))
    for f in fails:
        print('  ', f)
    return 1 if fails else 0


sys.exit(asyncio.run(main()))
