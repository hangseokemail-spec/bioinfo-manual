"""#01~#04 매뉴얼 화면 녹화 대본. 완성 영상 1분 이내가 목표."""
import json, pathlib
from record import script

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _copy(mid, startswith):
    m = json.load(open(ROOT / 'data' / 'manuals' / (mid + '.json'), encoding='utf-8'))
    for p in m['parts']:
        for s in p['steps']:
            for c in s.get('copy', []):
                if c['label'].startswith(startswith):
                    return c['text']
    raise KeyError(startswith)


@script('insulin-clustal')
async def insulin_clustal(page, r):
    fa = _copy('insulin', '세 동물 한꺼번에')
    await r.dead(page.goto('https://www.ebi.ac.uk/jdispatcher/msa/clustalo', wait_until='domcontentloaded'))
    await r.dead(2500)
    for t in ('I agree, dismiss this banner', 'Accept all cookies', 'Accept'):
        try:
            await page.get_by_role('button', name=t).click(timeout=2000)
            break
        except Exception:
            pass
    await r.say('단백질 서열 세 개를 나란히 놓아 보겠습니다', 2400, '시작')
    await r.say('① 서열 종류를 PROTEIN 으로', 2000, '① PROTEIN 고르기')
    await r.focus_on('label[for="_protein"]', 1200)
    await page.click('label[for="_protein"]')
    await r.wait(900)
    await r.say('② 사람·소·돼지 인슐린을 붙여 넣기', 2200, '② 붙여 넣기')
    await r.type_in('textarea#sequence', fa, 1200)
    await r.wait(1000)
    await r.say('③ Submit', 1600, '③ Submit')
    await r.click('button:has-text("Submit")', 1400)
    await r.dead(page.wait_for_function("() => document.body.innerText.includes('Human')", timeout=180000),
                 '결과를 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(2500)
    await r.say('④ 맨 아래 * 줄이 끊긴 곳이 서로 다른 자리', 3000, '④ 결과 읽기')
    await page.mouse.wheel(0, 380)
    await r.wait(2600)


@script('blast-search')
async def blast_search(page, r):
    seq = _copy('blast', '시료 1')
    await r.dead(page.goto('https://blast.ncbi.nlm.nih.gov/Blast.cgi?PROGRAM=blastn&PAGE_TYPE=BlastSearch',
                           wait_until='domcontentloaded'))
    await r.dead(4000)
    await r.say('BLAST — 서열의 주인을 찾아 주는 검색 엔진', 2600, '시작')
    await r.say('① 큰 칸에 정체불명 서열을 붙여 넣기', 2400, '① 서열 넣기')
    await r.type_in('textarea#seq', seq, 1400)
    await r.wait(1000)
    await r.say('② Database 는 기본값 그대로 (core_nt)', 2400, '② 설정 확인')
    await r.focus_on('select#DATABASE', 1600)
    await r.say('③ 맨 아래 파란 BLAST 버튼', 2000, '③ 검색 실행')
    await r.click('input.blastbutton, button.blastbutton, input[value="BLAST"]', 1500)
    await r.dead(page.wait_for_function("() => document.body.innerText.includes('Query Cover')", timeout=240000),
                 '검색에 30초~1분 걸립니다 — 영상에서는 건너뜁니다')
    await r.dead(2500)
    await r.say('④ 맨 위 결과의 이름과 세 숫자를 읽습니다', 3200, '④ 결과 읽기')
    await page.mouse.wheel(0, 420)
    await r.wait(2800)


@script('dogma-expasy')
async def dogma_expasy(page, r):
    gm = json.load(open(ROOT / 'data' / 'manuals' / 'central-dogma.json', encoding='utf-8'))
    seq = None
    for p in gm['parts']:
        for s in p['steps']:
            if s.get('sim', {}).get('id') == 'translator' and s['id'] == 'expasy':
                seq = s['sim']['opts']['seq']
    await r.dead(page.goto('https://web.expasy.org/translate/', wait_until='domcontentloaded'))
    await r.dead(1800)
    await r.say('ExPASy Translate — 6가지 읽기틀을 한 번에 보여 줍니다', 2800, '시작')
    await r.say('① GFP mRNA 서열을 붙여 넣기', 2200, '① 서열 넣기')
    await r.type_in('textarea#dna_sequence', seq, 1200)
    await r.wait(900)
    await r.say('② Compact 가 찍혀 있는지 확인', 2200, '② Compact')
    await r.check('input[name="output_format"][value="compact"]', 1300)
    await r.say('③ TRANSLATE!', 1600, '③ 번역')
    await r.click('input[name="translate_button"]', 1400)
    await r.dead(2000)
    await page.mouse.wheel(0, 320)
    await r.say('④ 6개 틀 중 빨간 ORF가 긴 것이 진짜 유전자', 3400, '④ 결과 읽기')
    await r.wait(1600)
    await page.mouse.wheel(0, 300)
    await r.say('Frame 2 에 238개짜리 ORF가 보입니다', 3000, '⑤ ORF 확인')
    await r.wait(1800)


@script('sickle-pdb')
async def sickle_pdb(page, r):
    await r.dead(page.goto('https://www.rcsb.org/structure/4HHB', wait_until='domcontentloaded'))
    await r.dead(3000)
    await r.say('RCSB PDB — 4HHB 는 사람 헤모글로빈 구조입니다', 2800, '시작')
    await r.say('① 사슬 4개(α2β2)와 헴 4개를 확인', 2600, '① 구조 정보')
    await r.wait(1200)
    await r.focus_on('a:has-text("3D View")', 1400)
    await r.dead(page.goto('https://www.rcsb.org/3d-view/4HHB', wait_until='domcontentloaded'),
                 '뷰어가 뜨기를 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(page.wait_for_selector('canvas', timeout=90000))
    await r.dead(6000)
    await r.say('② 왼쪽 드래그로 회전, 휠로 확대', 2600, '② 돌려 보기')
    for dx in (170, -180):
        await page.mouse.move(640, 420)
        await page.mouse.down()
        await page.mouse.move(640 + dx, 420 + dx // 3, steps=16)
        await page.mouse.up()
        await r.wait(600)
    await page.mouse.wheel(0, -320)
    await r.wait(800)
    await r.say('③ 사슬 4개가 맞물린 4차 구조입니다', 3000, '③ 4차 구조')
    await r.wait(1600)
