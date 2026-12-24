"""물어보기 기능을 실제 브라우저로 시험한다. api.anthropic.com 은 가짜 응답으로 가로챈다."""
import asyncio, json, subprocess, sys, time, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = 8733
FAKE_KEY = 'sk-ant-api03-TEST-0000-NOT-A-REAL-KEY-abcd'

MODELS = {"data": [
    {"id": "claude-haiku-5-5", "display_name": "Claude Haiku 5.5", "line": "haiku", "lifecycle": "active"},
    {"id": "claude-sonnet-5-6", "display_name": "Claude Sonnet 5.6", "line": "sonnet", "lifecycle": "active"},
    {"id": "claude-opus-5-6", "display_name": "Claude Opus 5.6", "line": "opus", "lifecycle": "active"},
    {"id": "claude-fable-5-2", "display_name": "Claude Fable 5.2", "line": "fable", "lifecycle": "active"},
]}

SSE = (
    'event: message_start\ndata: {"type":"message_start","message":{"usage":{"input_tokens":4210,"output_tokens":1}}}\n\n'
    'event: content_block_delta\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":"**ABO 유전자**는 "}}\n\n'
    'event: content_block_delta\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":"당을 붙이는 효소를 만듭니다.\\n\\n- A형: `GalNAc`\\n- B형: 갈락토스\\n"}}\n\n'
    'event: content_block_delta\ndata: {"type":"content_block_delta","delta":{"type":"text_delta","text":"\\n자세한 것은 3단계를 보세요."}}\n\n'
    'event: message_delta\ndata: {"type":"message_delta","usage":{"output_tokens":188}}\n\n'
    'event: message_stop\ndata: {"type":"message_stop"}\n\n'
)

RESULTS = []


async def shut(pg):
    """패널이 열려 있으면 닫는다 (패널은 화면 오른쪽을 덮는다)."""
    if await pg.locator('.ask-dlg').is_visible():
        await pg.locator('.ask-dlg [data-a=cancel]').click()
        await pg.wait_for_timeout(300)
    if await pg.locator('.ask-panel').is_visible():
        await pg.locator('.ask-panel [data-a=close]').click()
        await pg.wait_for_timeout(400)


async def reopen(pg):
    """패널이 열려 있으면 닫고 다시 연다 (단추는 패널 아래에 깔리므로)."""
    await shut(pg)
    await pg.click('.ask-fab')
    await pg.wait_for_timeout(500)


def ok(name, cond, extra=''):
    RESULTS.append((name, bool(cond), extra))
    print(('  ✓ ' if cond else '  ✗ ') + name + (('  — ' + str(extra)) if extra and not cond else ''))


async def try_server(br):
    """seoks.app 주소로 연 것처럼 꾸며(파일은 이 폴더 것) 열쇠 없이 묻는 길을 시험한다."""
    pg = await br.new_page(viewport={'width': 1280, 'height': 900})
    sent, direct, errs, reply = [], [], [], {}
    pg.on('pageerror', lambda e: errs.append(str(e)))

    async def files(route):
        path = route.request.url.split('?')[0].split('#')[0].replace('https://seoks.app/bioinfo-manual/', '')
        f = ROOT / (path or 'index.html')
        await (route.fulfill(path=str(f)) if f.is_file() else route.fulfill(status=404, body=''))

    async def ask(route):
        sent.append(json.loads(route.request.post_data or '{}'))
        await route.fulfill(status=reply.get('status', 200), content_type='application/json', body=json.dumps(reply.get('body') or {
            'model': 'claude-sonnet-5-6', 'content': [{'type': 'text', 'text': '**ABO 유전자**는 당을 붙입니다.'}],
            'usage': {'input_tokens': 4000, 'output_tokens': 100}, '_via': 'server'}))

    async def anthropic(route):
        direct.append(route.request.url)
        await route.abort()

    await pg.route('https://seoks.app/bioinfo-manual/**', files)
    await pg.route('https://seoks.app/api/ai/claude', ask)
    await pg.route('https://api.anthropic.com/**', anthropic)
    await pg.goto('https://seoks.app/bioinfo-manual/#abo', wait_until='networkidle')
    await pg.wait_for_timeout(600)
    await pg.click('.ask-fab'); await pg.wait_for_timeout(500)
    ok('서버 길: 열쇠 창이 안 뜸', not await pg.locator('.ask-dlg').is_visible())
    ok('서버 길: 보기 질문이 바로 보임', await pg.locator('.ask-chips button').count() >= 3)
    ok('서버 길: 열쇠 안내 없음', '열쇠' not in await pg.locator('.ask-panel').inner_text())
    await pg.fill('.ask-ta', 'ABO 유전자가 뭐예요?'); await pg.click('.ask-send'); await pg.wait_for_timeout(700)
    ok('서버 길: 앱 이름과 매뉴얼을 실어 보냄', len(sent) == 1 and sent[0].get('app') == 'bioinfo' and 'ABO' in sent[0].get('system', ''))
    ok('서버 길: 열쇠·모델은 보내지 않음', sent and set(sent[0]) == {'app', 'system', 'messages', 'max_tokens'})
    ok('서버 길: 답이 보임', await pg.locator('.ask-msg.ai strong').count() == 1)
    for i in range(6):
        await pg.fill('.ask-ta', f'이어서 {i}'); await pg.click('.ask-send'); await pg.wait_for_timeout(300)
    m = sent[-1]['messages']
    ok('서버 길: 앞 대화는 최근 것만, 질문부터', len(m) == 9 and m[0]['role'] == 'user' and m[-1]['content'] == '이어서 5', len(m))
    reply.update(status=429, body={'ok': False, 'error': '오늘 이 앱 공용 몫(100회)을 다 씀 — 내일 다시', 'fallback': True})
    await pg.fill('.ask-ta', '상한 시험'); await pg.click('.ask-send'); await pg.wait_for_timeout(500)
    ok('서버 길: 상한 안내를 그대로 보여 줌', '내일 다시' in await pg.locator('.ask-msg.err').last.inner_text())
    await pg.click('.ask-panel [data-a=cfg]'); await pg.wait_for_timeout(300)
    ok('서버 길: 설정에 열쇠·모델 칸 없음', await pg.locator('#ask-key').count() == 0 and await pg.locator('#ask-model').count() == 0)
    await pg.select_option('#ask-max', '3000'); await pg.click('.ask-dlg [data-a=save]'); await pg.wait_for_timeout(300)
    ok('서버 길: 답변 길이는 저장됨', not await pg.locator('.ask-dlg').is_visible()
       and json.loads(await pg.evaluate("() => localStorage.getItem('bim:ask:cfg')"))['maxTokens'] == 3000)
    ok('서버 길: api.anthropic.com 으로 직접 안 감', not direct, direct[:2])
    ok('서버 길: 화면 오류 없음', not errs, errs[:3])
    await pg.close()


async def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    seen = {'messages': [], 'models': 0}
    try:
        async with async_playwright() as pw:
            br = await pw.chromium.launch(args=['--no-sandbox'])
            pg = await br.new_page(viewport={'width': 1280, 'height': 900})
            errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))

            async def route_models(route):
                seen['models'] += 1
                h = route.request.headers
                await route.fulfill(status=200, content_type='application/json',
                                    headers={'access-control-allow-origin': '*'},
                                    body=json.dumps(MODELS))

            async def route_msg(route):
                seen['messages'].append({
                    'headers': route.request.headers,
                    'body': json.loads(route.request.post_data or '{}'),
                })
                await route.fulfill(status=200, content_type='text/event-stream',
                                    headers={'access-control-allow-origin': '*'}, body=SSE)

            await pg.route('https://api.anthropic.com/v1/models*', route_models)
            await pg.route('https://api.anthropic.com/v1/messages', route_msg)

            # ---------- 1. 매뉴얼 화면에서 단추가 보이나
            await pg.goto(f'http://localhost:{PORT}/#abo', wait_until='networkidle')
            await pg.wait_for_timeout(600)
            ok('매뉴얼 화면에 물어보기 단추', await pg.locator('.ask-fab').is_visible())

            # ---------- 2. 열쇠가 없으면 설정 창이 먼저 뜨나
            await pg.click('.ask-fab')
            await pg.wait_for_timeout(500)
            ok('패널 열림', await pg.locator('.ask-panel').is_visible())
            ok('열쇠 없으면 설정 창 자동', await pg.locator('.ask-dlg').is_visible())
            ok('열쇠 칸이 password 형식',
               await pg.locator('#ask-key').get_attribute('type') == 'password')
            ok('패널 열린 동안 단추 숨김', not await pg.locator('.ask-fab').is_visible())

            # ---------- 3. 빈 열쇠로 저장 → 거부
            await pg.click('[data-a=save]')
            await pg.wait_for_timeout(300)
            ok('빈 열쇠 저장 거부', '열쇠를 넣어' in (await pg.locator('.ask-err').inner_text()))

            # ---------- 4. 열쇠 저장 (암호 문구 없이) → /v1/models 로 검증
            await pg.fill('#ask-key', FAKE_KEY)
            await pg.select_option('#ask-model', 'claude-haiku-5-5')
            await pg.click('[data-a=save]')
            await pg.wait_for_timeout(1200)
            ok('저장 시 모델 목록으로 열쇠 검증', seen['models'] >= 1)
            ok('설정 창 닫힘', not await pg.locator('.ask-dlg').is_visible())

            blob = await pg.evaluate("() => localStorage.getItem('bim:ask:key')")
            ok('localStorage 에 열쇠가 평문으로 없음', FAKE_KEY not in (blob or ''), blob)
            ok('암호문으로 저장됨', blob and json.loads(blob).get('ct'))
            ok('뒤 4자리만 따로 보관', json.loads(blob).get('tail') == FAKE_KEY[-4:])
            all_ls = await pg.evaluate(
                "() => Object.keys(localStorage).map(k => k + '=' + localStorage.getItem(k)).join('\\n')")
            ok('localStorage 어디에도 평문 열쇠 없음', FAKE_KEY not in all_ls)
            page_html = await pg.content()
            ok('화면 HTML 에도 평문 열쇠 없음', FAKE_KEY not in page_html)

            # ---------- 5. 질문 보내기 (스트리밍)
            await pg.fill('.ask-ta', 'ABO 유전자가 무슨 일을 하나요?')
            await pg.click('.ask-send')
            await pg.wait_for_timeout(1800)
            ok('요청 1건 나감', len(seen['messages']) == 1, len(seen['messages']))
            if seen['messages']:
                rq = seen['messages'][0]
                hd, bd = rq['headers'], rq['body']
                ok('x-api-key 헤더', hd.get('x-api-key') == FAKE_KEY)
                ok('anthropic-version 헤더', hd.get('anthropic-version') == '2026-10-21', hd.get('anthropic-version'))
                ok('브라우저 직접 호출 헤더',
                   hd.get('anthropic-dangerous-direct-browser-access') == 'true')
                ok('고른 모델이 실제로 전달', bd.get('model') == 'claude-haiku-5-5', bd.get('model'))
                ok('스트리밍 켜짐', bd.get('stream') is True)
                sysp = bd.get('system', '')
                ok('현재 매뉴얼이 맥락에 들어감', 'ABO' in sysp and '혈액형' in sysp)
                ok('단계 목록이 맥락에 들어감', '## 단계 목록' in sysp)
                ok('분류 퀴즈 정답은 안 들어감',
                   '받침대' not in sysp or 'answer' not in sysp.lower())
                ok('맥락 길이 적당 (2천~2만자)', 2000 < len(sysp) < 20000, len(sysp))
            txt = await pg.locator('.ask-msg.ai').last.inner_text()
            ok('답이 화면에 렌더링', 'ABO 유전자' in txt and 'GalNAc' in txt, txt[:60])
            ok('마크다운 굵게 처리', await pg.locator('.ask-msg.ai strong').count() >= 1)
            ok('마크다운 목록 처리', await pg.locator('.ask-msg.ai li').count() >= 2)
            meta = await pg.locator('.ask-meta').last.inner_text()
            ok('토큰·비용 표시', '4,210' in meta and '188' in meta and '$' in meta, meta)

            # ---------- 6. 새로고침해도 열쇠가 살아 있나
            await pg.reload(wait_until='networkidle')
            await pg.wait_for_timeout(500)
            await pg.click('.ask-fab')
            await pg.wait_for_timeout(500)
            ok('새로고침 후 설정 창이 안 뜸 (열쇠 유지)', not await pg.locator('.ask-dlg').is_visible())
            await pg.fill('.ask-ta', '두 번째 질문입니다')
            await pg.click('.ask-send')
            await pg.wait_for_timeout(1500)
            ok('새로고침 후에도 질문 전송', len(seen['messages']) == 2, len(seen['messages']))

            # ---------- 7. 화면을 옮기면 대화를 새로 시작하나
            await pg.goto(f'http://localhost:{PORT}/#crispr', wait_until='networkidle')
            await pg.wait_for_timeout(600)
            await reopen(pg)
            sub = await pg.locator('.ask-head .sub').inner_text()
            ok('패널 부제가 현재 주제', 'CRISPR' in sub or '크리스퍼' in sub or '가이드' in sub, sub)
            ok('주제 바뀌면 대화 초기화', await pg.locator('.ask-msg').count() == 0)
            await pg.fill('.ask-ta', '세 번째')
            await pg.click('.ask-send')
            await pg.wait_for_timeout(1500)
            if len(seen['messages']) >= 3:
                ok('새 주제 맥락으로 교체', 'CRISPR' in seen['messages'][2]['body'].get('system', ''))

            # ---------- 8. 오류 메시지를 그대로 보여 주나
            await pg.unroute('https://api.anthropic.com/v1/messages')

            async def route_401(route):
                await route.fulfill(status=401, content_type='application/json',
                                    headers={'access-control-allow-origin': '*'},
                                    body=json.dumps({"type": "error", "error": {
                                        "type": "authentication_error", "message": "invalid x-api-key"}}))
            await pg.route('https://api.anthropic.com/v1/messages', route_401)
            await pg.fill('.ask-ta', '오류 시험')
            await pg.click('.ask-send')
            await pg.wait_for_timeout(1500)
            e = await pg.locator('.ask-msg.err').last.inner_text()
            ok('401 메시지를 그대로 보여 줌', 'invalid x-api-key' in e, e[:80])
            ok('401 에 해결 안내 붙음', '다시 넣어' in e, e[:120])

            # ---------- 9. 암호 문구 모드
            await pg.evaluate("() => { localStorage.removeItem('bim:ask:key'); }")
            await pg.reload(wait_until='networkidle')
            await pg.wait_for_timeout(500)
            await pg.click('.ask-fab'); await pg.wait_for_timeout(500)
            await pg.fill('#ask-key', FAKE_KEY)
            await pg.check('#ask-usepass')
            await pg.wait_for_timeout(200)
            ok('암호 문구 칸이 나타남', await pg.locator('#ask-pass').is_visible())
            await pg.fill('#ask-pass', 'ab')
            await pg.click('[data-a=save]'); await pg.wait_for_timeout(400)
            ok('짧은 암호 문구 거부', '4자' in await pg.locator('.ask-err').inner_text())
            await pg.fill('#ask-pass', '수업시간비밀')
            await pg.click('[data-a=save]'); await pg.wait_for_timeout(1500)
            ok('암호 문구로 저장됨', json.loads(await pg.evaluate(
                "() => localStorage.getItem('bim:ask:key')")).get('pass') is True)

            await pg.reload(wait_until='networkidle')
            await pg.wait_for_timeout(500)
            await pg.click('.ask-fab'); await pg.wait_for_timeout(600)
            ok('새 방문에서 잠금 화면', await pg.locator('#ask-pass-unlock').is_visible())
            await pg.fill('#ask-pass-unlock', '틀린암호')
            await pg.click('[data-a=unlock]'); await pg.wait_for_timeout(1200)
            ok('틀린 암호 문구 거부', '맞지 않' in await pg.locator('.ask-err').inner_text())
            await pg.fill('#ask-pass-unlock', '수업시간비밀')
            await pg.click('[data-a=unlock]'); await pg.wait_for_timeout(1200)
            ok('맞는 암호 문구로 열림', not await pg.locator('.ask-dlg').is_visible())

            # ---------- 10. 수업 모드에서 단추 숨김
            await pg.goto(f'http://localhost:{PORT}/#abo', wait_until='networkidle')
            await pg.wait_for_timeout(600)
            await shut(pg)
            await pg.click('button:has-text("수업 모드")')
            await pg.wait_for_timeout(700)
            ok('수업 모드에서 단추 숨김', not await pg.locator('.ask-fab').is_visible())
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(600)
            ok('수업 모드 끝나면 다시 보임', await pg.locator('.ask-fab').is_visible())

            # ---------- 11. 열쇠 지우기
            await reopen(pg)
            await pg.click('[data-a=cfg]'); await pg.wait_for_timeout(400)
            await pg.click('[data-a=forget]'); await pg.wait_for_timeout(500)
            ok('열쇠 지워짐', await pg.evaluate("() => localStorage.getItem('bim:ask:key')") is None)

            # ---------- 12. 휴대폰 크기
            await shut(pg)
            await pg.set_viewport_size({'width': 390, 'height': 780})
            await pg.goto(f'http://localhost:{PORT}/#abo', wait_until='networkidle')
            await pg.wait_for_timeout(600)
            ok('휴대폰에서 단추 보임', await pg.locator('.ask-fab').is_visible())
            box = await pg.locator('.ask-fab').bounding_box()
            ok('휴대폰 단추가 화면 안', box and box['x'] + box['width'] <= 391, box)
            await reopen(pg)
            pb = await pg.locator('.ask-panel').bounding_box()
            ok('휴대폰 패널이 화면 폭 안', pb and pb['width'] <= 391, pb)

            real = [e for e in errs if '401' not in e]   # 8번에서 일부러 낸 401 은 제외
            ok('콘솔 오류 없음', not real, real[:3])
            # ---------- 13. seoks.app — 열쇠 없이 서버 공용 키 길로
            await try_server(br)
            await br.close()
    finally:
        srv.terminate()

    bad = [r for r in RESULTS if not r[1]]
    print(f'\n{len(RESULTS) - len(bad)}/{len(RESULTS)} 통과')
    for n, _, x in bad:
        print('  실패:', n, '—', x)
    return 1 if bad else 0


sys.exit(asyncio.run(main()))
