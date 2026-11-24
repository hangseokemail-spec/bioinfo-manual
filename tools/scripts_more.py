"""#06~#20 매뉴얼 화면 녹화 대본. 완성 영상 1분 이내가 목표.

사이트 화면은 바뀌므로 각 조작은 실패해도 녹화가 이어지도록 try 로 감싼다.
"""
import json, pathlib
from record import script

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(mid):
    return json.load(open(ROOT / 'data' / 'manuals' / (mid + '.json'), encoding='utf-8'))


def copytext(mid, startswith):
    for p in load(mid)['parts']:
        for s in p['steps']:
            for c in s.get('copy', []):
                if c['label'].startswith(startswith):
                    return c['text']
    raise KeyError(startswith)


async def try_(coro):
    try:
        await coro
        return True
    except Exception:
        return False


# ------------------------------------------------------------- #06 BOLD
@script('barcode-bold')
async def barcode_bold(page, r):
    fa = copytext('barcode', '시료 A')
    await r.dead(page.goto('https://id.boldsystems.org/', wait_until='domcontentloaded'))
    await r.dead(4000)
    await r.say('BOLD — DNA 바코드 전용 종 동정 사이트', 2600, '시작')
    await r.say('① 동물 라이브러리를 고릅니다', 2200, '① 라이브러리')
    await try_(r.focus_on('#database-species', 1400))
    await r.say('② COI 서열을 붙여 넣기', 2200, '② 서열 넣기')
    await try_(r.type_in('textarea#sequence', fa, 1300))
    await r.wait(900)
    await r.say('③ Identify 누르기', 1800, '③ 동정 실행')
    await try_(r.click('button:has-text("Identify")', 1500))
    await r.dead(page.wait_for_function(
        "() => /Lepidocybium|Thunnus|No match|similarity|Species/i.test(document.body.innerText)", timeout=150000),
        '동정 결과를 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(2500)
    await r.say('④ 종 이름과 유사도를 읽습니다', 3200, '④ 결과 읽기')
    await page.mouse.wheel(0, 400)
    await r.wait(2600)


# ------------------------------------------------------------- #07 16S BLAST
@script('rrna-blast')
async def rrna_blast(page, r):
    seq = copytext('rrna16s', '미지 균주')
    await r.dead(page.goto('https://blast.ncbi.nlm.nih.gov/Blast.cgi?PROGRAM=blastn&PAGE_TYPE=BlastSearch',
                           wait_until='domcontentloaded'))
    await r.dead(4000)
    await r.say('16S 서열로 세균 이름 찾기', 2400, '시작')
    await r.say('① 서열을 붙여 넣기', 2000, '① 서열 넣기')
    await try_(r.type_in('textarea#seq', seq, 1300))
    await r.wait(800)
    await r.say('② Database 를 16S 전용으로 바꾸는 것이 핵심', 3000, '② 16S DB 고르기')
    await try_(r.focus_on('input[value="rRNA_typestrains/16S_ribosomal_RNA"], select#DATABASE', 1800))
    await try_(page.check('input[value="rRNA_typestrains/16S_ribosomal_RNA"]'))
    await r.wait(1200)
    await r.say('③ BLAST 실행', 1800, '③ 검색')
    await try_(r.click('input.blastbutton, button.blastbutton, input[value="BLAST"]', 1500))
    await r.dead(page.wait_for_function("() => document.body.innerText.includes('Query Cover')", timeout=240000),
                 '검색 결과를 기다립니다 — 영상에서는 건너뜁니다')
    await r.dead(2500)
    await r.say('④ 1위와 2·3위의 일치율 차이를 봅니다', 3400, '④ 결과 읽기')
    await page.mouse.wheel(0, 420)
    await r.wait(2800)


# ------------------------------------------------------------- #09 Nextstrain
@script('covid-nextstrain')
async def covid_nextstrain(page, r):
    await r.dead(page.goto('https://nextstrain.org/ncov/open/global/6m', wait_until='domcontentloaded'))
    await r.dead(page.wait_for_selector('svg, canvas', timeout=120000), '계통수를 불러옵니다 — 영상에서는 건너뜁니다')
    await r.dead(8000)
    await r.say('Nextstrain — 전 세계 바이러스 유전체 계통수', 2800, '시작')
    await r.say('① 가로축이 날짜입니다. 점 하나 = 유전체 하나', 3000, '① 계통수 읽기')
    await r.wait(1200)
    await r.say('② 왼쪽 Color By 로 색 기준을 바꿉니다', 2800, '② Color By')
    await try_(r.focus_on('text=Color By', 2000))
    await page.mouse.wheel(0, 300)
    await r.wait(1500)
    await r.say('③ Genotype 을 고르고 유전자 S, 위치 501 을 넣으면', 3400, '③ 501번 보기')
    await r.wait(1800)


# ------------------------------------------------------------- #11 NEBcutter
@script('restriction-neb')
async def restriction_neb(page, r):
    fa = copytext('restriction', 'pUC19')
    await r.dead(page.goto('https://nc3.neb.com/NEBcutter/', wait_until='domcontentloaded'))
    await r.dead(5000)
    await r.say('NEBcutter — 제한효소가 어디를 자르는지 알려 줍니다', 2800, '시작')
    await r.say('① 서열을 붙여 넣기', 2200, '① 서열 넣기')
    await try_(r.type_in('textarea#sequence-text', fa, 1400))
    await r.wait(900)
    await r.say('② 원형(circular) 에 체크 — 플라스미드이므로', 2800, '② 원형 설정')
    await try_(r.check('#landing-page-prefs-circular', 1600))
    await r.say('③ 제출', 1800, '③ 제출')
    await try_(r.click('button:has-text("Submit"), button:has-text("Analyze"), button[type=submit]', 1600))
    await r.dead(page.wait_for_function("() => /EcoRI|HindIII|PvuII|enzyme/i.test(document.body.innerText)",
                                        timeout=150000), '절단 지도를 계산합니다 — 영상에서는 건너뜁니다')
    await r.dead(3000)
    await r.say('④ 효소별 절단 위치를 읽습니다', 3200, '④ 절단 지도')
    await page.mouse.wheel(0, 350)
    await r.wait(2600)


# ------------------------------------------------------------- #12 CHOPCHOP
@script('crispr-chopchop')
async def crispr_chopchop(page, r):
    await r.dead(page.goto('https://chopchop.cbu.uib.no/', wait_until='domcontentloaded'))
    await r.dead(4000)
    await r.say('CHOPCHOP — 가이드 RNA를 설계해 순위를 매겨 줍니다', 2800, '시작')
    await r.say('① 표적 유전자 이름을 넣습니다 (CCR5)', 2400, '① 유전자 입력')
    ok = await try_(r.type_in('input#target, input[name="target"], textarea#target', 'CCR5', 1400))
    if not ok:
        await try_(r.focus_on('input[type=text]', 1400))
    await r.wait(900)
    await r.say('② 생물을 Homo sapiens 로, 목적을 knock-out 으로', 3000, '② 설정')
    await try_(r.focus_on('select', 1800))
    await r.say('③ Find Target Sites 누르기', 2200, '③ 설계 실행')
    await try_(r.click('button:has-text("Find Target Sites"), input[value*="Find"]', 1600))
    await r.dead(page.wait_for_function(
        "() => /Rank|Efficiency|MM0|target sites/i.test(document.body.innerText)", timeout=240000),
        '설계에 1분쯤 걸립니다 — 영상에서는 건너뜁니다')
    await r.dead(3000)
    await r.say('④ 순위·효율 점수·off-target(MM) 열을 봅니다', 3400, '④ 결과 읽기')
    await page.mouse.wheel(0, 400)
    await r.wait(2600)


# ------------------------------------------------------------- #13 RCSB 항목 페이지
@script('pdb-entry')
async def pdb_entry(page, r):
    await r.dead(page.goto('https://www.rcsb.org/structure/4HHB', wait_until='domcontentloaded'))
    await r.dead(3500)
    await r.say('PDB 항목 페이지에서 무엇을 읽을까', 2600, '시작')
    await r.say('① 제목과 Experimental Data — 측정 방법과 해상도', 3000, '① 해상도')
    await try_(r.focus_on('text=Resolution', 2000))
    await page.mouse.wheel(0, 450)
    await r.wait(1400)
    await r.say('② Macromolecules — 사슬 개수와 길이', 2800, '② 사슬')
    await try_(r.focus_on('text=Macromolecules', 1800))
    await page.mouse.wheel(0, 400)
    await r.wait(1400)
    await r.say('③ Small Molecules — 헴 같은 부품(리간드)', 2800, '③ 리간드')
    await r.wait(1600)


# ------------------------------------------------------------- #14 AlphaFold DB
@script('afdb-plddt')
async def afdb_plddt(page, r):
    await r.dead(page.goto('https://alphafold.ebi.ac.uk/entry/P04637', wait_until='domcontentloaded'))
    await r.dead(page.wait_for_function("() => /Model Confidence|pLDDT|p53/i.test(document.body.innerText)",
                                        timeout=120000), '구조를 불러옵니다 — 영상에서는 건너뜁니다')
    await r.dead(6000)
    await r.say('AlphaFold DB — AI가 예측한 구조와 그 신뢰도', 2800, '시작')
    await r.say('① 파란 부분 = 신뢰 높음, 주황 = 낮음', 3000, '① pLDDT 색')
    await r.wait(1400)
    await r.say('② 아래로 내리면 PAE 그래프가 있습니다', 2600, '② PAE 찾기')
    await page.mouse.wheel(0, 700)
    await r.wait(1600)
    await try_(r.focus_on('text=Predicted Aligned Error', 2200))
    await r.say('③ 대각선 위 짙은 정사각형 = 하나의 덩어리(도메인)', 3400, '③ PAE 읽기')
    await r.wait(2000)


# ------------------------------------------------------------- #18 Ensembl
@script('lactase-ensembl')
async def lactase_ensembl(page, r):
    await r.dead(page.goto('https://www.ensembl.org/Homo_sapiens/Variation/Population?v=rs4988235',
                           wait_until='domcontentloaded'))
    await r.dead(page.wait_for_function("() => /1000 Genomes|Population|CEU/i.test(document.body.innerText)",
                                        timeout=120000), '표를 불러옵니다 — 영상에서는 건너뜁니다')
    await r.dead(4000)
    await r.say('Ensembl — 변이의 집단별 빈도를 봅니다 (rs4988235)', 3000, '시작')
    await r.say('① 1000 Genomes Project 표를 찾습니다', 2600, '① 표 찾기')
    await page.mouse.wheel(0, 500)
    await r.wait(1500)
    await r.say('② 집단마다 A 대립유전자 빈도가 크게 다릅니다', 3200, '② 빈도 비교')
    await page.mouse.wheel(0, 400)
    await r.wait(1800)
    await r.say('③ 유럽은 높고 동아시아는 0에 가깝습니다', 3200, '③ 차이 확인')
    await r.wait(1800)


# ------------------------------------------------------------- #19 STRING
@script('string-tp53')
async def string_tp53(page, r):
    await r.dead(page.goto('https://string-db.org/', wait_until='domcontentloaded'))
    await r.dead(4500)
    await r.say('STRING — 단백질 상호작용 네트워크', 2600, '시작')
    await r.say('① 단백질 이름에 TP53', 2200, '① 이름 넣기')
    await try_(r.type_in('input#primary_input\\:single_identifier', 'TP53', 1400))
    await r.wait(800)
    await r.say('② 생물은 반드시 Homo sapiens 로', 2800, '② 생물 지정')
    await try_(r.type_in('input#species_text_single_identifier', 'Homo sapiens', 1400))
    await r.wait(1000)
    await r.say('③ SEARCH 누르기', 1800, '③ 검색')
    await try_(r.click('input[type=submit][value*="SEARCH" i], button:has-text("SEARCH")', 1600))
    await r.dead(page.wait_for_function("() => /CONTINUE|network|MDM2|CDKN1A/i.test(document.body.innerText)",
                                        timeout=150000), '네트워크를 그립니다 — 영상에서는 건너뜁니다')
    await r.dead(3000)
    await r.say('④ 후보 확인 후 CONTINUE → 네트워크가 나옵니다', 3400, '④ 결과')
    await page.mouse.wheel(0, 350)
    await r.wait(2600)
