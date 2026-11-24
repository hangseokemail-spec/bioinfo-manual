"""#08 계통수 — Clustal Omega로 cytb 정렬 후 계통수 탭까지."""
import json, pathlib
from record import script

ROOT = pathlib.Path(__file__).resolve().parent.parent


def cytb():
    m = json.load(open(ROOT / 'data' / 'manuals' / 'phylo.json', encoding='utf-8'))
    for p in m['parts']:
        for s in p['steps']:
            for c in s.get('copy', []):
                if '영장류' in c['label']:
                    return c['text']


@script('phylo-clustal')
async def phylo_clustal(page, r):
    fa = cytb()
    await r.dead(page.goto('https://www.ebi.ac.uk/jdispatcher/msa/clustalo', wait_until='domcontentloaded'))
    await r.dead(4000)
    try:
        await page.click('button:has-text("I agree, dismiss this banner")', timeout=6000)
    except Exception:
        pass
    await r.say('MEGA 설치가 막힐 때 — Clustal Omega로도 계통수를 봅니다', 3000, '시작')
    await r.say('① DNA 를 고릅니다 (기본값은 단백질)', 2800, '① DNA 고르기')
    try:
        await r.click('label[for="_dna"]', 1600)
    except Exception:
        pass
    await r.say('② 영장류 6종 cytb 서열을 붙여 넣기', 2600, '② 서열 넣기')
    try:
        await r.type_in('textarea#sequence', fa, 1400)
    except Exception:
        await r.type_in('textarea', fa, 1400)
    await r.wait(900)
    await r.say('③ Submit', 1800, '③ 실행')
    try:
        await r.click('input[type=submit], button[type=submit]', 1500)
    except Exception:
        pass
    await r.dead(page.wait_for_function(
        "() => /Alignments|Results for|Phylogenetic/i.test(document.body.innerText)", timeout=240000),
        '정렬을 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(3000)
    await r.say('④ 정렬 결과가 나왔습니다', 2400, '④ 정렬 결과')
    await page.mouse.wheel(0, 350)
    await r.wait(1500)
    await r.say('⑤ Phylogenetic Tree 탭을 누르면 계통수가 나옵니다', 3000, '⑤ 계통수 탭')
    try:
        await r.click('a:has-text("Phylogenetic Tree"), button:has-text("Phylogenetic Tree")', 2000)
        await r.dead(4000)
    except Exception:
        pass
    await r.wait(2600)
