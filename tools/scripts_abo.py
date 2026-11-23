"""ABO 매뉴얼 화면 녹화 대본."""
import json, pathlib
from record import script

ROOT = pathlib.Path(__file__).resolve().parent.parent
M = json.load(open(ROOT / 'data' / 'manuals' / 'abo.json', encoding='utf-8'))
A, O = M['data']['A'], M['data']['O']
FA3 = next(c['text'] for s in M['parts'][0]['steps'] for c in s.get('copy', []) if c['label'].startswith('세 서열'))


@script('abo-clustal')
async def abo_clustal(page, r):
    await page.goto('https://www.ebi.ac.uk/jdispatcher/msa/clustalo', wait_until='domcontentloaded')
    await r.wait(4000)
    for t in ('Accept all cookies', 'Accept', 'I agree'):
        try:
            await page.get_by_role('button', name=t).click(timeout=2500)
            break
        except Exception:
            pass
    await r.say('Clustal Omega로 A·B·O 세 서열을 나란히 놓겠습니다', 2800, 'STEP 05 시작')
    await r.say('STEP 1에서 서열 종류를 DNA로 고릅니다', 2600, '1 · DNA 고르기')
    await r.focus_on('label[for="_dna"]', 1800)
    await page.click('label[for="_dna"]')
    await r.wait(1000)
    await r.say('큰 입력창에 세 서열을 붙여 넣습니다 (Ctrl+V)', 2600, '2 · 서열 붙여 넣기')
    await r.type_in('textarea#sequence', FA3, 1600)
    await r.wait(1800)
    await r.say('맨 아래 Submit을 누릅니다', 2400, '3 · Submit')
    await r.click('button:has-text("Submit")', 2000)
    await r.say('결과가 나올 때까지 기다립니다', 3000, '4 · 기다리기')
    try:
        await page.wait_for_selector('text=Alignments', timeout=150000)
    except Exception:
        pass
    await r.wait(3500)
    await r.say('Alignments 탭에 정렬 결과가 나옵니다', 2800, '5 · Alignments 탭')
    try:
        await r.click('a:has-text("Alignments"), button:has-text("Alignments")', 1800)
    except Exception:
        pass
    await r.wait(3000)
    await r.say('맨 아래 * 가 빠진 칸이 서로 다른 자리입니다', 3600, '6 · 다른 자리 찾기')
    await page.mouse.wheel(0, 400)
    await r.wait(3600)


@script('abo-expasy')
async def abo_expasy(page, r):
    await page.goto('https://web.expasy.org/translate/', wait_until='domcontentloaded')
    await r.wait(2200)
    await r.say('ExPASy Translate로 A와 O를 번역해 비교하겠습니다', 2800, 'STEP 06 시작')
    await r.say('A1 대립유전자의 염기만 입력창에 붙여 넣습니다', 2600, '1 · A1 붙여 넣기')
    await r.type_in('textarea#dna_sequence', A, 1400)
    await r.wait(1400)
    await r.say('출력 형식은 Compact가 기본값입니다. 종결 코돈이 - 로 표시됩니다', 3200, '2 · Compact 확인')
    await r.check('input[name="output_format"][value="compact"]', 1800)
    await r.say('유전 암호는 Standard 그대로 둡니다', 2200, '3 · 유전 암호 확인')
    await r.focus_on('select[name="genetic_code"]', 1800)
    await r.say('TRANSLATE! 를 누릅니다', 2200, '4 · 번역 실행')
    await r.click('input[name="translate_button"]', 1800)
    await r.wait(2600)
    await r.say("5'3' Frame 1에 빨간 ORF가 길게 이어집니다 — 정상 A형 효소", 3600, "5 · A1 결과")
    await page.mouse.wheel(0, 300)
    await r.wait(3200)
    await r.say('이제 같은 자리에 O 대립유전자를 넣어 봅니다', 2600, '6 · O 번역하기')
    await page.mouse.wheel(0, -600)
    await r.wait(1200)
    await r.type_in('textarea#dna_sequence', O, 1400)
    await r.click('input[name="translate_button"]', 1600)
    await r.wait(2800)
    await r.say('O는 118번째에서 - 가 나와 번역이 멈춥니다', 3800, '7 · O 결과 비교')
    await page.mouse.wheel(0, 300)
    await r.wait(3400)


@script('abo-pdb')
async def abo_pdb(page, r):
    await page.goto('https://www.rcsb.org/structure/1LZI', wait_until='domcontentloaded')
    await r.wait(3000)
    await r.say('RCSB PDB에서 A형 효소의 실제 구조 1LZI를 엽니다', 2800, 'STEP 08 시작')
    await r.say('제목이 Glycosyltransferase A + UDP + H antigen acceptor 입니다', 3000, 'STEP 1 · 구조 확인')
    try:
        await r.focus_on('h5, h4, .structure-title', 1800)
    except Exception:
        pass
    await r.wait(1500)
    await r.say('3D View 탭을 눌러 Mol* 뷰어를 엽니다', 2400, 'STEP 2 · 3D View 열기')
    try:
        await r.click('a:has-text("3D View")', 1800)
        await r.wait(5000)
    except Exception:
        await page.goto('https://www.rcsb.org/3d-view/1LZI', wait_until='domcontentloaded')
        await r.wait(6000)
    await r.say('구조가 나타나면 마우스로 돌려 봅니다', 2600, 'STEP 3 · 구조 둘러보기')
    for dx in (160, -160, 90):
        await page.mouse.move(640, 420)
        await page.mouse.down()
        await page.mouse.move(640 + dx, 420 + dx // 3, steps=22)
        await page.mouse.up()
        await r.wait(900)
    await r.say('위쪽 서열 막대에서 266번 L과 268번 G를 찾습니다', 3200, 'STEP 4 · 266·268번 찾기')
    await r.wait(2600)
