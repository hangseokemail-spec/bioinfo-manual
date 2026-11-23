"""ABO 매뉴얼 화면 녹화 대본.

원칙
- 완성 영상은 90초 이내. 자막은 짧게, 한 화면에 한 가지만.
- 서버가 계산하는 동안처럼 화면이 멈춰 있는 구간은 r.dead() 로 감싸 잘라낸다.
"""
import json, pathlib
from record import script

ROOT = pathlib.Path(__file__).resolve().parent.parent
M = json.load(open(ROOT / 'data' / 'manuals' / 'abo.json', encoding='utf-8'))
A, O = M['data']['A'], M['data']['O']
FA3 = next(c['text'] for s in M['parts'][0]['steps'] for c in s.get('copy', []) if c['label'].startswith('세 서열'))


@script('abo-clustal')
async def abo_clustal(page, r):
    await r.dead(page.goto('https://www.ebi.ac.uk/jdispatcher/msa/clustalo', wait_until='domcontentloaded'))
    await r.dead(2500)
    for t in ('I agree, dismiss this banner', 'Accept all cookies', 'Accept'):
        try:
            await page.get_by_role('button', name=t).click(timeout=2000)
            break
        except Exception:
            pass
    await r.say('Clustal Omega — 서열을 나란히 놓는 사이트입니다', 2400, '시작')
    await r.say('① 서열 종류를 DNA로', 1800, '① DNA 고르기')
    await r.focus_on('label[for="_dna"]', 1200)
    await page.click('label[for="_dna"]')
    await r.wait(900)
    await r.say('② 큰 칸에 세 서열을 붙여 넣기 (Ctrl+V)', 2200, '② 붙여 넣기')
    await r.type_in('textarea#sequence', FA3, 1200)
    await r.wait(1200)
    await r.say('③ 맨 아래 Submit', 1800, '③ Submit')
    await r.click('button:has-text("Submit")', 1500)
    await r.dead(page.wait_for_function("() => document.body.innerText.includes('ABO_A1')", timeout=180000),
                 '결과가 나올 때까지 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(2500)
    await r.say('④ Alignments 탭에 정렬 결과가 나옵니다', 2600, '④ 결과 보기')
    try:
        await r.click('a:has-text("Alignments"), button:has-text("Alignments")', 1400)
    except Exception:
        pass
    await r.dead(2000)
    await r.say('맨 아래 줄에 * 가 빠진 칸 = 서로 다른 자리', 3000, '⑤ 다른 자리 찾기')
    await page.mouse.wheel(0, 400)
    await r.wait(2800)


@script('abo-expasy')
async def abo_expasy(page, r):
    await r.dead(page.goto('https://web.expasy.org/translate/', wait_until='domcontentloaded'))
    await r.dead(1800)
    await r.say('ExPASy Translate — 염기를 아미노산으로 번역합니다', 2600, '시작')
    await r.say('① A1 대립유전자의 염기를 붙여 넣기', 2200, '① A1 붙여 넣기')
    await r.type_in('textarea#dna_sequence', A, 1200)
    await r.wait(1000)
    await r.say('② Compact 가 찍혀 있는지 확인 (기본값)', 2400, '② Compact 확인')
    await r.check('input[name="output_format"][value="compact"]', 1400)
    await r.say('③ TRANSLATE! 누르기', 1800, '③ 번역')
    await r.click('input[name="translate_button"]', 1400)
    await r.dead(2000)
    await page.mouse.wheel(0, 300)
    await r.say("Frame 1에 빨간 ORF가 끝까지 이어집니다 — 정상 A형 효소", 3400, '④ A1 결과')
    await r.wait(1500)
    await r.say('④ 같은 칸을 O 서열로 바꿔 다시 번역', 2400, '⑤ O 번역')
    await page.mouse.wheel(0, -600)
    await r.wait(800)
    await r.type_in('textarea#dna_sequence', O, 1100)
    await r.click('input[name="translate_button"]', 1300)
    await r.dead(2000)
    await page.mouse.wheel(0, 300)
    await r.say('O는 118번째에서 - 가 나와 번역이 멈춥니다', 3600, '⑥ O 결과')
    await r.wait(1800)


@script('abo-pdb')
async def abo_pdb(page, r):
    await r.dead(page.goto('https://www.rcsb.org/structure/1LZI', wait_until='domcontentloaded'))
    await r.dead(3000)
    await r.say('RCSB PDB — 실제로 측정한 단백질 구조가 모인 곳', 2800, '시작')
    await r.say('① 1LZI = A형 효소 + UDP + H 항원', 2600, '① 구조 확인')
    await r.wait(1200)
    await r.say('② 3D View 탭 누르기', 2000, '② 3D View')
    await r.focus_on('a:has-text("3D View")', 1400)
    await r.dead(page.goto('https://www.rcsb.org/3d-view/1LZI', wait_until='domcontentloaded'),
                 '뷰어가 뜨기를 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(page.wait_for_selector('canvas', timeout=90000))
    await r.dead(6000)
    await r.say('③ 왼쪽 드래그로 회전, 휠로 확대', 2600, '③ 돌려 보기')
    for dx in (160, -170):
        await page.mouse.move(640, 420)
        await page.mouse.down()
        await page.mouse.move(640 + dx, 420 + dx // 3, steps=18)
        await page.mouse.up()
        await r.wait(700)
    await page.mouse.wheel(0, -350)
    await r.wait(900)
    await r.say('④ 위쪽 서열 막대에서 266번 L, 268번 G를 찾습니다', 3400, '④ 266·268번')
    await r.wait(1800)
