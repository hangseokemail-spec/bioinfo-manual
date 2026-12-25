"""#06~#20 매뉴얼의 남은 모든 단계에 영상 또는 시뮬레이터를 붙인다."""
import json, pathlib, tours, tours2

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIMJS = ['assets/sims/common.js', 'assets/sims/tour.js', 'assets/sims/more.js']
D = {k: json.load(open('/tmp/' + k + '.json', encoding='utf-8'))
     for k in ('coi', '16s_mat', 'lct', 'cftr', 'string', 'am', 'cytb_seg', 'cox_aln')}


def tour(d, title, hint):
    return {"id": "page-tour", "title": title, "hint": hint,
            "opts": {"w": d["w"], "h": d["h"], "title": d["title"], "bg": d["bg"], "steps": d["steps"]}}


def load(mid):
    return json.load(open(ROOT / 'data' / 'manuals' / (mid + '.json'), encoding='utf-8'))


def save(mid, m):
    m['scripts'] = list(dict.fromkeys(m.get('scripts', []) + SIMJS))
    (ROOT / 'data' / 'manuals' / (mid + '.json')).write_text(
        json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')


def steps(m):
    return {s['id']: s for p in m['parts'] for s in p['steps']}


def put(m, sid, sim=None, video=None):
    s = steps(m)[sid]
    if sim:
        s['sim'] = sim
    if video:
        s['video'] = video


def sim(sid, title, hint, opts):
    return {"id": sid, "title": title, "hint": hint, "opts": opts}


def vid(name, title, note):
    return {"name": name, "title": title, "note": note}


# =============================================================== #06 바코드
m = load('barcode')
A, B = D['coi']['A'], D['coi']['B']
put(m, 'story', sim('seq-align', '두 시료를 나란히 놓고 보기',
    '시료 A(식당의 ‘흰다랑어’)와 시료 B(확인된 황다랑어)의 COI를 정렬한 결과입니다. '
    '같은 종이라면 보통 1~2%만 다릅니다. 노란 칸이 다른 자리입니다 — 세어 보세요.',
    {"seqs": [{"name": "시료 A", "seq": A[:60]}, {"name": "시료 B", "seq": B[:60]}],
     "start": [1, 1], "width": 60,
     "highlight": [i + 1 for i in range(60) if A[i] != B[i]],
     "intro": ('전체 664칸을 맞춰 보면 <b>557칸이 같고 107칸이 다릅니다(동일성 83.9%)</b>. '
               '같은 종끼리는 보통 98% 이상 같으므로, 이 둘은 <b>다른 종</b>입니다. '
               '아래는 그중 앞 60칸입니다.'),
     "notes": {str(i + 1): '여기가 다릅니다' for i in range(60) if A[i] != B[i]}}))
put(m, 'bold',
    sim('page-tour', '먼저 보기: BOLD 화면은 이렇게 생겼습니다',
        '번호를 눌러 각 부분이 무엇인지 확인하세요.', tour(tours2.BOLD, '', '')['opts']),
    vid('barcode-bold', 'BOLD ID Engine으로 종 동정하기',
        '실제로 시료 A 서열을 넣고 동정한 화면입니다. 라이브러리를 먼저 고르는 것이 핵심입니다.'))
put(m, 'report', sim('sorter', '보고서 문장 가려내기: 결과인가 해석인가',
    '조사 보고서에서 가장 많이 틀리는 지점입니다. 각 문장을 끌어다 분류해 보세요.',
    {"cats": ["결과(자료가 그대로 말해 주는 것)", "해석(자료 밖의 판단이 섞인 것)"],
     "items": [
         {"text": "시료 A와 B의 COI는 664칸 중 107칸이 다르다.", "answer": "결과(자료가 그대로 말해 주는 것)",
          "why": "정렬 결과를 센 숫자입니다. 누가 세어도 같습니다."},
         {"text": "시료 A는 BOLD에서 Lepidocybium flavobrunneum과 100% 일치했다.", "answer": "결과(자료가 그대로 말해 주는 것)",
          "why": "검색 결과 화면에 그대로 적혀 있는 값입니다."},
         {"text": "따라서 시료 A는 황다랑어가 아니다.", "answer": "해석(자료 밖의 판단이 섞인 것)",
          "why": "‘98% 이상이면 같은 종’이라는 기준을 적용한 판단입니다. 기준을 밝혀야 주장이 섭니다."},
         {"text": "식당이 손님을 속이려고 표시를 바꿨다.", "answer": "해석(자료 밖의 판단이 섞인 것)",
          "why": "의도는 DNA로 알 수 없습니다. 유통 과정의 착오일 수도 있습니다 — 자료가 말해 주지 않는 영역입니다."},
         {"text": "이 종은 기름치로, 많이 먹으면 설사를 일으킬 수 있다.", "answer": "해석(자료 밖의 판단이 섞인 것)",
          "why": "바코드 결과가 아니라 다른 문헌에서 가져온 지식입니다. 출처를 따로 밝혀야 합니다."},
         {"text": "두 시료의 염기 서열 길이는 각각 678염기와 655염기였다.", "answer": "결과(자료가 그대로 말해 주는 것)",
          "why": "파일에서 바로 확인되는 사실입니다."}]}))
save('barcode', m)
print('#06 barcode 완료')

# =============================================================== #07 16S
m = load('rrna16s')
put(m, 'sample', sim('seq-find', '16S 안에서 ‘변하지 않는 구간’ 찾기',
    '16S가 세균 동정의 표준이 된 이유가 여기 있습니다. 거의 모든 세균이 공유하는 구간(보존 구간)과 '
    '종마다 다른 구간(가변 구간)이 한 유전자 안에 섞여 있습니다. 아래 버튼을 눌러 보존 구간을 찾아보세요.',
    {"seq": json.load(open('/tmp/16s.json'))['Bacillus velezensis'], "motif": "GGATTAGATACCC",
     "name": "Bacillus velezensis 16S rRNA", "presets": ["GGATTAGATACCC", "AGAGTTTGATC", "GTGCCAGCAGCCGCGGTAA", "ATTAGATACCCTGGTAGTCC"],
     "notes": {"GGATTAGATACCC": "거의 모든 세균이 공유하는 보존 구간입니다. 그래서 <b>어떤 세균이든 붙는 프라이머</b>를 만들 수 있습니다 — 미지의 균주를 증폭할 수 있는 비결입니다.",
               "AGAGTTTGATC": "16S 증폭에 가장 널리 쓰이는 <b>27F 프라이머</b>가 붙는 자리입니다.",
               "GTGCCAGCAGCCGCGGTAA": "<b>515F 프라이머</b> 자리로, 마이크로바이옴 연구에서 V4 구간을 읽을 때 씁니다.",
               "ATTAGATACCCTGGTAGTCC": "보존 구간 안쪽입니다 — 조금 늘려도 여전히 찾아집니다."}}))
put(m, 'blast16s', video=vid('rrna-blast', '16S 전용 데이터베이스로 BLAST 돌리기',
    '일반 nr이 아니라 16S 전용 DB를 고르는 것이 이 단계의 핵심입니다. 그 선택 화면까지 담았습니다.'))
put(m, 'next', sim('sorter', '어느 마커로 어디까지 알 수 있나',
    '“종까지 가려면?”에 대한 답입니다. 각 방법을 끌어다 분류해 보세요.',
    {"cats": ["속(genus)까지만", "종(species)까지"],
     "items": [
         {"text": "16S rRNA 서열 비교", "answer": "속(genus)까지만",
          "why": "가까운 종끼리는 99% 넘게 같아 구별되지 않습니다. 이 실습의 B. velezensis와 B. subtilis가 바로 그 예(99.68% 동일)입니다."},
         {"text": "gyrB·rpoB 같은 단일 유전자 추가 분석", "answer": "종(species)까지",
          "why": "16S보다 훨씬 빨리 변하는 유전자라 가까운 종도 구별됩니다. 실제 균주 동정에서 보조 마커로 널리 씁니다."},
         {"text": "전장 유전체 평균 뉴클레오타이드 동일성(ANI)", "answer": "종(species)까지",
          "why": "현재 세균 종 구분의 사실상 표준입니다. <b>ANI 95~96% 이상이면 같은 종</b>으로 봅니다."},
         {"text": "MALDI-TOF 질량분석", "answer": "종(species)까지",
          "why": "단백질 구성의 지문을 보는 방법으로, 병원 검사실에서 빠른 종 동정에 씁니다."},
         {"text": "그람 염색과 현미경 관찰", "answer": "속(genus)까지만",
          "why": "모양과 염색성은 큰 분류군을 좁혀 주지만, 생김새가 같은 종이 많아 종까지는 가릴 수 없습니다."},
         {"text": "16S의 V4 구간만 짧게 읽기(마이크로바이옴 방식)", "answer": "속(genus)까지만",
          "why": "전체 16S보다 더 짧아 해상도가 낮습니다. 보통 속 수준까지만 보고합니다."}]}))
mat = D['16s_mat']
put(m, 'tree', sim('upgma', '실제 16S 거리로 계통수 만들기',
    'NR_ 기준 서열 6종을 직접 정렬해 계산한 실제 거리입니다(단위 %). '
    '버튼을 눌러 가장 가까운 둘부터 묶어 보세요. 묶이는 순서가 분류 체계와 어떻게 맞는지 보세요.',
    {"taxa": mat['taxa'], "matrix": mat['matrix']}))
hits = [{"t": "B. velezensis (1위)", "v": 100.0, "d": "우리 균주와 완전히 같습니다."},
        {"t": "B. subtilis (2위)", "v": 99.7, "d": "2위인데도 99.7%입니다. <b>종 구분 기준(98.7%)을 훨씬 넘으므로 16S만으로는 1위와 가릴 수 없습니다.</b>"},
        {"t": "B. licheniformis", "v": 98.1, "d": "기준선 98.7% 바로 아래입니다 — 다른 종으로 볼 수 있습니다."},
        {"t": "B. cereus", "v": 93.8, "d": "같은 Bacillus 속이지만 명확히 다른 종 그룹입니다."},
        {"t": "P. fluorescens", "v": 80.9, "d": "속이 다릅니다. 20% 가까이 차이 납니다."},
        {"t": "E. coli", "v": 78.8, "d": "과(family)가 다릅니다."}]
put(m, 'present', sim('bars', '보고서에 쓸 숫자: 1위와 2위가 얼마나 붙어 있나',
    '우리 균주와 각 후보의 16S 동일성입니다(실제 계산값). 막대를 눌러 보세요. '
    '발표에서 “1위가 정답”이라고 말하기 어려운 이유가 첫 두 막대에 있습니다.',
    {"max": 100, "unit": "%", "items": hits,
     "intro": "기준선으로 삼을 값: <b>동일성 98.7% 이상이면 같은 종일 수 있다</b>는 것이 16S의 통상 기준입니다."}))
save('rrna16s', m)
print('#07 rrna16s 완료')

# =============================================================== #08 계통수
m = load('phylo')
cy = D['cytb_seg']
put(m, 'ncbi', sim('page-tour', '먼저 보기: GenBank 화면에서 유전자 하나만 떼어내기',
    '번호를 눌러 보세요. 미토콘드리아 유전체 전체(16,569염기) 안에서 cytb 구간만 가져오는 방법을 보여 줍니다.',
    tour(tours.GENBANK, '', '')['opts']))
put(m, 'seqs', sim('seq-align', '6종 cytb를 나란히 놓고 보기',
    '실제 cytb 서열 앞 60염기입니다. 노란 칸이 종마다 다른 자리입니다. '
    '다른 자리가 코돈의 몇 번째에 몰려 있는지 세어 보세요 — 규칙이 보입니다.',
    {"seqs": cy['rows'], "start": [1] * 6, "width": 60, "highlight": cy['cols'],
     "intro": ('전체 1,141염기 중 <b>373곳</b>이 종마다 다릅니다. 그런데 그 분포가 고르지 않습니다: '
               f"코돈 <b>1번 자리 {cy['codonpos']['1']}곳 · 2번 자리 {cy['codonpos']['2']}곳 · "
               f"3번 자리 {cy['codonpos']['3']}곳</b>으로, <b>3번 자리에 63%가 몰려 있습니다</b>. "
               '3번 자리는 바뀌어도 아미노산이 그대로인 경우가 많아(침묵 돌연변이) 자연선택의 제약을 덜 받기 때문입니다. '
               '그래서 cytb는 종 사이 비교에 쓸 만큼 빨리 변하면서도, 단백질은 보존됩니다.'),
     "notes": {str(c): ('코돈 ' + str((c - 1) % 3 + 1) + '번 자리') for c in cy['cols']}}))
put(m, 'caveat', sim('sorter', '거리 행렬로 알 수 있는 것과 알 수 없는 것',
    '같은 거리 행렬이라도 말할 수 있는 것과 없는 것이 있습니다. 끌어다 분류해 보세요.',
    {"cats": ["이 자료로 말할 수 있다", "이 자료로는 말할 수 없다"],
     "items": [
         {"text": "사람과 침팬지 사이가 사람과 붉은털원숭이 사이보다 가깝다.", "answer": "이 자료로 말할 수 있다",
          "why": "11.6% 대 21.1%로 차이가 크고, 부트스트랩도 높게 나옵니다."},
         {"text": "침팬지와 보노보가 가장 최근에 갈라졌다.", "answer": "이 자료로 말할 수 있다",
          "why": "5.2%로 6종 중 가장 가깝습니다. 둘이 먼저 묶이는 것이 계통수에서 바로 보입니다."},
         {"text": "사람과 침팬지는 약 600만 년 전에 갈라졌다.", "answer": "이 자료로는 말할 수 없다",
          "why": "연대를 말하려면 <b>분자시계 보정</b>(화석이나 알려진 분기 연대)이 따로 필요합니다. 거리만으로는 ‘순서’만 알 수 있습니다."},
         {"text": "사람이 침팬지보다 더 진화한 종이다.", "answer": "이 자료로는 말할 수 없다",
          "why": "계통수에는 ‘더 진화함’이라는 축이 없습니다. 두 종은 공통 조상에서 <b>같은 시간만큼</b> 따로 진화해 왔습니다."},
         {"text": "cytb가 많이 다르므로 두 종의 호흡 기능도 많이 다르다.", "answer": "이 자료로는 말할 수 없다",
          "why": "차이의 63%가 코돈 3번 자리, 즉 아미노산이 안 바뀌는 자리입니다. 염기 차이가 곧 기능 차이는 아닙니다."},
         {"text": "오랑우탄은 아프리카 유인원 3종 모두와 비슷한 거리(14.5~14.8%)에 있다.", "answer": "이 자료로 말할 수 있다",
          "why": "행렬을 읽으면 그대로 나옵니다. 오랑우탄이 세 종이 갈라지기 전에 먼저 갈라졌다는 것과 들어맞습니다."}]}))
put(m, 'mega-align', sim('page-tour', 'MEGA 화면 미리 보기 ①: 정렬까지',
    '설치형 프로그램은 화면이 낯섭니다. 번호를 눌러 어느 메뉴를 어떤 순서로 누르는지 먼저 익히세요.',
    tour(tours2.MEGA_ALIGN, '', '')['opts']))
put(m, 'mega-tree', sim('page-tour', 'MEGA 화면 미리 보기 ②: 계통수와 부트스트랩',
    '설정 창에서 바꿔야 할 칸이 딱 두 개입니다. 번호를 눌러 확인하세요.',
    tour(tours2.MEGA_TREE, '', '')['opts']))
put(m, 'web', video=vid('phylo-clustal', '설치 없이: Clustal Omega로 정렬하고 계통수 보기',
    'MEGA 설치가 막히는 교실을 위한 방법입니다. 정렬 후 Phylogenetic Tree 탭까지 실제로 눌러 봤습니다.'))
save('phylo', m)
print('#08 phylo 완료')

# =============================================================== #09 코로나
m = load('covid')
rbd = json.load(open('/tmp/rbd.json', encoding='utf-8'))
put(m, 'nextstrain', sim('page-tour', '먼저 보기: Nextstrain 화면 구성',
    'Nextstrain은 화면이 꽉 차서 처음엔 어디를 봐야 할지 모릅니다. 번호를 눌러 네 곳만 익히세요.',
    tour(tours2.NEXTSTRAIN, '', '')['opts']),
    vid('covid-nextstrain', 'Nextstrain 계통수 열고 Color By 바꾸기',
        '실제 전 세계 계통수를 열어 왼쪽 Color By 메뉴를 찾는 과정입니다.'))
put(m, 'genotype', sim('translator', '501번 자리에서 염기 하나가 바뀌면',
    'SARS-CoV-2 스파이크 유전자의 <b>496~510번 아미노산</b> 구간(45염기)입니다. '
    '이 창에서 <b>6번째 코돈이 바로 501번 아미노산</b>입니다(AAT = Asn, N). '
    '아래 버튼을 눌러 염기 하나만 바꿔 보세요 — N501Y가 실제로 어떤 변화인지 보입니다.',
    {"seq": rbd['seg'], "reverse": False, "mutate": True,
     "presets": [{"label": "N501Y 만들기 (16번 염기 A→T)", "pos": 16, "base": "T"},
                 {"label": "침묵 돌연변이 (18번 염기 T→C)", "pos": 18, "base": "C"}]}))
put(m, 'notation', sim('sorter', '같은 변이, 네 가지 이름',
    '뉴스·논문·Nextstrain이 서로 다른 표기를 씁니다. 각 표기가 무엇을 가리키는지 분류해 보세요.',
    {"cats": ["아미노산 수준 표기", "염기(DNA/RNA) 수준 표기", "계보·변이주 이름"],
     "items": [
         {"text": "S:N501Y", "answer": "아미노산 수준 표기",
          "why": "<b>유전자:원래아미노산-번호-바뀐아미노산</b>. S 유전자의 501번 Asn이 Tyr로 바뀌었다는 뜻입니다. Nextstrain의 Genotype 색칠에서 쓰는 형식입니다."},
         {"text": "p.Asn501Tyr", "answer": "아미노산 수준 표기",
          "why": "같은 내용의 정식(HGVS) 표기입니다. <b>p.</b>는 protein, 세 글자 약자를 씁니다."},
         {"text": "g.23063A>T", "answer": "염기(DNA/RNA) 수준 표기",
          "why": "<b>참조 유전체의 23,063번 염기</b>가 A에서 T로 바뀌었다는 뜻입니다. g.는 genomic. 가장 정확하지만 사람이 읽기 어렵습니다."},
         {"text": "c.1501A>T", "answer": "염기(DNA/RNA) 수준 표기",
          "why": "<b>S 유전자 안에서</b> 1,501번째 염기입니다. (501−1)×3+1 = 1501 — 코돈 번호와 바로 연결됩니다."},
         {"text": "21K (Omicron)", "answer": "계보·변이주 이름",
          "why": "Nextstrain이 붙이는 <b>clade 이름</b>입니다. 변이 하나가 아니라 변이 묶음을 공유하는 가지 전체를 가리킵니다."},
         {"text": "B.1.1.7 / BA.1", "answer": "계보·변이주 이름",
          "why": "Pango 계보 이름입니다. 역시 가지 이름이며, 특정 변이 하나를 뜻하지 않습니다."}]}))
put(m, 'discuss', sim('page-tour', '읽는 법: 변이주 빈도 그래프',
    '“다음 변이는 어디서 나올까”를 토의하기 전에, 지난 변이주 교체가 그래프에 어떻게 나타났는지 읽는 법을 익힙니다. 번호를 눌러 보세요.',
    tour(tours2.NEXTSTRAIN_FREQ, '', '')['opts']))
save('covid', m)
print('#09 covid 완료')

# =============================================================== #10 프라이머
m = load('primer')
P = json.load(open('/tmp/primer.json', encoding='utf-8'))
put(m, 'rc', sim('translator', '역상보를 직접 만들어 보기',
    'R 프라이머를 만든 자리의 <b>원본(+) 가닥</b> 22염기입니다. 아래 ‘3′→5′ 읽기틀’ 줄이 바로 반대 가닥입니다. '
    'R 프라이머가 이 서열을 거꾸로 뒤집고 상보 염기로 바꾼 것(역상보)인지 눈으로 맞춰 보세요.',
    {"seq": P['rseg'], "reverse": True, "mutate": False}))
put(m, 'design', sim('seq-find', '내 프라이머가 GFP 안에서 어디에 붙는지 찾기',
    'GFP CDS 717염기 전체입니다. 아래 버튼으로 프라이머 서열을 넣으면 <b>붙는 자리와 위치 번호</b>가 나옵니다. '
    'F는 그대로 찾히지만 R은 그대로는 안 찾힙니다 — 왜 그런지 생각해 보세요(바로 앞 단계의 역상보).',
    {"seq": P['cds'], "motif": P['F'], "name": "GFP CDS (M62653)",
     "presets": [P['F'], P['rseg'], P['R'], "ATGAGTAAAGGAGAAGAACTT"],
     "notes": {P['F']: f"F 프라이머입니다. <b>{P['fpos']}번</b>에서 시작합니다. 한 곳에서만 찾히므로 특이적입니다.",
               P['rseg']: f"R 프라이머의 <b>역상보, 즉 원본 가닥에서의 모습</b>입니다. <b>{P['rpos'] - len(P['R']) + 1}~{P['rpos']}번</b>에 있습니다.",
               P['R']: "R 프라이머를 그대로 넣으면 <b>찾히지 않습니다.</b> R은 반대 가닥에 붙기 때문입니다 — 이것이 역상보를 이해했는지 확인하는 시험입니다.",
               "ATGAGTAAAGGAGAAGAACTT": "CDS의 맨 앞(시작 코돈 ATG부터)입니다. 1번에서 찾힙니다."}}))
put(m, 'pblast', sim('page-tour', '먼저 보기: Primer-BLAST 화면',
    '칸이 많아 보이지만 실제로 손댈 곳은 네 군데입니다. 번호를 눌러 확인하세요.',
    tour(tours2.PRIMERBLAST, '', '')['opts']))
put(m, 'check', sim('primer-check', '자동 설계 결과를 내 손으로 검산하기',
    f"Primer-BLAST가 내놓은 1위 쌍이 이미 들어 있습니다. [검사] 결과를 읽어 보세요 — "
    f"F는 Tm {P['tf']}°C·GC 54.5%, R은 Tm {P['tr']}°C·GC 54.5%로 <b>Tm 차이가 0.2°C</b>뿐이고 "
    f"둘 다 3′ 끝이 G/C이며, 산물은 <b>{P['prod']}bp</b>입니다. "
    f"값을 일부러 망쳐 보세요: R의 뒤쪽 10글자를 지우면 Tm이 뚝 떨어지고, "
    f"F를 AAAATTTAAATTTAAATTTAAA로 바꾸면 GC가 0%가 되어 경고가 뜹니다. "
    f"자동 설계를 믿더라도 <b>왜 통과했는지는 설명할 수 있어야</b> 합니다.",
    {"template": P['cds'], "fwd": P['F'], "rev": P['R']}))
save('primer', m)
print('#10 primer 완료')

# =============================================================== #11 제한효소
m = load('restriction')
put(m, 'nebcutter', video=vid('restriction-neb', 'NEBcutter로 pUC19 절단 지도 그리기',
    '플라스미드이므로 <b>원형(circular)</b>에 체크하는 것이 핵심입니다. 그 부분까지 담았습니다.'))
put(m, 'design', sim('sorter', '실험 설계: 어느 효소를 골라야 하나',
    '목적에 맞는 효소 선택을 분류해 보세요. pUC19의 실제 절단 자리를 기준으로 합니다.',
    {"cats": ["이 목적에 쓸 수 있다", "이 목적에는 쓸 수 없다"],
     "items": [
         {"text": "삽입 유전자를 넣기 위해 EcoRI + HindIII로 이중 절단한다.", "answer": "이 목적에 쓸 수 있다",
          "why": "둘 다 pUC19의 다중 클로닝 부위(MCS) 안에서 <b>한 번만</b> 자릅니다. 서로 다른 말단이 생겨 삽입 방향도 정해집니다."},
         {"text": "같은 효소 EcoRI로만 양쪽을 자른다.", "answer": "이 목적에는 쓸 수 없다",
          "why": "양 말단이 같아져서 삽입 조각이 <b>뒤집혀 들어갈 수 있고</b>, 벡터가 스스로 다시 붙기도 쉽습니다."},
         {"text": "전기영동으로 절단 여부를 확인하려고 PvuII로 자른다.", "answer": "이 목적에 쓸 수 있다",
          "why": "pUC19에서 두 곳을 잘라 길이가 뚜렷이 다른 두 조각이 나옵니다 — 겔에서 확인하기 좋습니다."},
         {"text": "MCS 안의 삽입 유전자만 떼어내려고 플라스미드 전체에서 20곳을 자르는 효소를 쓴다.", "answer": "이 목적에는 쓸 수 없다",
          "why": "원하는 조각까지 토막 나 버립니다. <b>절단 자리 수를 먼저 확인</b>해야 하는 이유입니다."},
         {"text": "삽입 유전자 내부에도 자리가 있는 효소를 양쪽 말단용으로 고른다.", "answer": "이 목적에는 쓸 수 없다",
          "why": "넣으려는 유전자가 잘립니다. NEBcutter로 <b>벡터와 삽입 조각 양쪽 모두</b>를 검사해야 합니다."},
         {"text": "삽입 성공 여부를 lacZ 색 변화로 보려고 MCS 안의 효소를 쓴다.", "answer": "이 목적에 쓸 수 있다",
          "why": "pUC19의 MCS는 lacZ 유전자 안에 있어, 삽입되면 lacZ가 깨져 흰 콜로니가 됩니다(청백 선별)."}]}))
save('restriction', m)
print('#11 restriction 완료')

# =============================================================== #12 크리스퍼
m = load('crispr')
put(m, 'offtarget', sim('mismatch', '불일치를 직접 넣어 보기: 어디가 치명적인가',
    '가이드 RNA 20염기 중 어느 자리가 어긋나는지가 결과를 가릅니다. 글자를 눌러 어긋나게 만들어 보세요.',
    {"guide": "GTCATCCTCATCCTGATAAA", "pam": "NGG"}))
put(m, 'design', sim('sorter', '네 후보 중 어느 가이드를 쓸까',
    'CHOPCHOP 결과에서 뽑은 네 후보입니다(값은 설명용으로 단순화). 각 후보를 분류해 보세요.',
    {"cats": ["쓸 수 있다", "탈락"],
     "items": [
         {"text": "효율 0.68 · GC 40% · MM0 = 0, MM1 = 0, MM2 = 0", "answer": "쓸 수 있다",
          "why": "유전체에 비슷한 자리가 사실상 없습니다. 효율도 충분합니다 — 1순위 후보입니다."},
         {"text": "효율 0.81 · GC 45% · MM0 = 0, MM1 = 2", "answer": "탈락",
          "why": "효율이 가장 높지만, <b>한 글자만 어긋난 자리가 2곳</b> 있습니다. 거기도 잘릴 위험이 큽니다. 효율만 보고 고르면 안 되는 이유입니다."},
         {"text": "효율 0.64 · GC 35% · MM0 = 0, MM1 = 0, MM2 = 1", "answer": "쓸 수 있다",
          "why": "두 글자 어긋난 자리 1곳은 보통 허용 범위로 봅니다. 효율도 쓸 만합니다 — 2순위."},
         {"text": "효율 0.72 · GC 80% · MM0 = 0, MM1 = 0", "answer": "탈락",
          "why": "off-target은 괜찮지만 <b>GC가 80%</b>로 너무 높습니다. 가이드가 엉뚱하게 접히거나 비특이적으로 붙기 쉬워, 보통 40~60%를 권합니다."},
         {"text": "효율 0.70 · GC 50% · MM0 = 1", "answer": "탈락",
          "why": "<b>완전히 같은 자리가 표적 말고 또 하나 있습니다.</b> 가장 위험한 경우로, 무조건 탈락입니다."},
         {"text": "효율 0.21 · GC 50% · MM0 = 0, MM1 = 0, MM2 = 0", "answer": "탈락",
          "why": "안전하지만 효율이 너무 낮아 실험이 거의 안 됩니다. 안전성과 효율 <b>둘 다</b> 봐야 합니다."}]}))
put(m, 'chopchop', sim('page-tour', '먼저 보기: CHOPCHOP 결과 표 읽는 법',
    'MM0~MM3 열이 무엇인지 모르면 결과를 쓸 수 없습니다. 번호를 눌러 확인하세요.',
    tour(tours2.CHOPCHOP, '', '')['opts']),
    vid('crispr-chopchop', 'CHOPCHOP으로 가이드 RNA 설계하기',
        'CCR5를 표적으로 설정하고 결과 표까지 받는 과정입니다. 설계에 1분쯤 걸리는 부분은 잘라냈습니다.'))
put(m, 'ethics', sim('sorter', '먼저 구분하기: 체세포 편집인가 생식세포 편집인가',
    '“어디까지 편집해도 될까”를 토론하기 전에, 사례마다 무엇이 다른지 가려야 합니다. '
    '가장 중요한 기준은 <b>다음 세대에 전달되는지</b>입니다.',
    {"cats": ["체세포 편집 (당사자에게만)", "생식세포·배아 편집 (자손에게 전달)"],
     "items": [
         {"text": "환자의 골수 줄기세포를 꺼내 BCL11A를 편집한 뒤 되돌려 넣는 겸상적혈구병 치료(카스게비)", "answer": "체세포 편집 (당사자에게만)",
          "why": "2023년 승인된 실제 치료법입니다. 편집된 세포는 혈액을 만들지만 <b>정자·난자는 아니므로</b> 자손에게 가지 않습니다."},
         {"text": "환자의 T세포를 꺼내 암을 공격하도록 편집하는 CAR-T 치료", "answer": "체세포 편집 (당사자에게만)",
          "why": "면역세포만 바꿉니다. 역시 자손에게 전달되지 않습니다."},
         {"text": "2018년 중국에서 수정란의 CCR5를 편집해 아기를 태어나게 한 사건", "answer": "생식세포·배아 편집 (자손에게 전달)",
          "why": "허젠쿠이 사건입니다. 전 세계 과학계가 강하게 비판했고 연구자는 처벌받았습니다. 변경이 <b>그 아이의 모든 세포와 그 자손</b>에 남습니다."},
         {"text": "실험실에서 쥐 배아를 편집해 유전 질환 모델 동물을 만드는 연구", "answer": "생식세포·배아 편집 (자손에게 전달)",
          "why": "동물에서는 널리 쓰이는 연구 방법입니다. 사람에게 같은 일을 하는 것이 쟁점입니다."},
         {"text": "눈 안쪽 망막 세포에 직접 주사해 유전성 실명을 치료하는 시도", "answer": "체세포 편집 (당사자에게만)",
          "why": "해당 조직에만 작용합니다. 다만 몸 안에서 직접 편집하므로 되돌리기 어렵다는 별도의 위험이 있습니다."},
         {"text": "키나 지능을 높이려고 수정란을 편집하는 가상의 시나리오", "answer": "생식세포·배아 편집 (자손에게 전달)",
          "why": "치료가 아닌 <b>능력 향상</b>이고 자손에게 전달됩니다. 두 가지 쟁점이 겹치는 가장 논쟁적인 경우입니다."}]}))
save('crispr', m)
print('#12 crispr 완료')

# =============================================================== #13 PDB
m = load('pdb')
put(m, 'open', video=vid('pdb-entry', 'PDB 항목 페이지에서 무엇을 읽을까',
    '4HHB 페이지에서 해상도·사슬·리간드를 어디서 보는지 실제로 짚었습니다.'))
put(m, 'heme', sim('mol3d', '헴과 산소 결합 자리를 직접 찾아보기',
    '실제 4HHB 구조입니다. 버튼으로 시점을 옮겨 보세요. 헴(빨강)은 단백질 속 주머니에 박혀 있고, '
    '그 가운데 철(주황 공)이 있습니다. 철 아래쪽을 붙잡고 있는 히스티딘(His F8, β사슬 92번)이 '
    '헴을 제자리에 고정합니다. 산소는 철의 <b>반대쪽 빈자리</b>에 붙습니다.',
    {"file": "data/structures/4HHB_HbA.txt",
     "base": {"cartoon": {"color": "#c9d4d2", "opacity": 0.75}},
     "styles": [{"sel": {"resn": "HEM"}, "style": {"stick": {"radius": 0.22, "colorscheme": "redCarbon"}}},
                {"sel": {"resn": "HEM", "elem": "FE"}, "style": {"sphere": {"radius": 0.9, "color": "#f76707"}}},
                {"sel": {"chain": "B", "resi": 92}, "style": {"stick": {"radius": 0.22, "colorscheme": "blueCarbon"}}},
                {"sel": {"chain": "B", "resi": 63}, "style": {"stick": {"radius": 0.18, "colorscheme": "cyanCarbon"}}}],
     "views": [{"label": "헴 전체(4개)", "sel": {"resn": "HEM"}, "zoom": 0.75},
               {"label": "β사슬 헴 주머니", "sel": {"chain": "B", "resn": "HEM"}, "zoom": 1.4},
               {"label": "His F8 (β92)", "sel": {"chain": "B", "resi": 92}, "zoom": 1.8}],
     "labels": [{"sel": {"chain": "B", "resn": "HEM", "elem": "FE"}, "text": "Fe (산소가 붙는 철)"},
                {"sel": {"chain": "B", "resi": 92, "atom": "NE2"}, "text": "His F8 — 철을 아래에서 붙잡음"},
                {"sel": {"chain": "B", "resi": 63, "atom": "NE2"}, "text": "His E7 — 산소 쪽 문지기"}],
     "legend": [{"color": "#c9d4d2", "text": "단백질 뼈대(α2β2, 네 사슬)"},
                {"color": "#e03131", "text": "헴 (철을 품은 고리)"},
                {"color": "#f76707", "text": "철 Fe — 산소 결합 자리"},
                {"color": "#1971c2", "text": "His F8 (β92) — 철 고정"},
                {"color": "#0c8599", "text": "His E7 (β63) — 산소 통로"}]}))
put(m, 'explore', sim('page-tour', '먼저 보기: PDB 검색 화면과 필터',
    '구조가 수백 개 나올 때 무엇을 기준으로 고를지가 이 단계의 전부입니다. 번호를 눌러 보세요.',
    tour(tours2.RCSB_SEARCH, '', '')['opts']))
save('pdb', m)
print('#13 pdb 완료')

# =============================================================== #14 AlphaFold DB
m = load('afdb')
put(m, 'find', sim('page-tour', '먼저 보기: AlphaFold DB 항목 페이지',
    'pLDDT 색과 PAE 그래프가 어디에 있는지 먼저 익히면 헤매지 않습니다. 번호를 눌러 보세요.',
    tour(tours2.AFDB, '', '')['opts']),
    vid('afdb-plddt', 'AlphaFold DB에서 p53 구조와 신뢰도 보기',
        '실제 p53 항목을 열어 pLDDT 색 범례와 PAE 그래프까지 내려가 봤습니다.'))
put(m, 'pae', sim('sorter', 'pLDDT와 PAE는 서로 다른 질문에 답합니다',
    '둘을 섞어 쓰는 실수가 가장 많습니다. 각 질문에 어느 지표로 답할 수 있는지 분류해 보세요.',
    {"cats": ["pLDDT (자리마다의 신뢰도)", "PAE (두 자리 사이 배치의 신뢰도)"],
     "items": [
         {"text": "이 아미노산의 위치를 믿을 수 있나?", "answer": "pLDDT (자리마다의 신뢰도)",
          "why": "pLDDT는 <b>잔기 하나하나</b>에 0~100 점수를 줍니다. 구조 그림의 색이 바로 이 값입니다."},
         {"text": "이 도메인과 저 도메인이 서로 어떻게 놓여 있는지 믿을 수 있나?", "answer": "PAE (두 자리 사이 배치의 신뢰도)",
          "why": "PAE는 <b>두 잔기의 상대적 배치</b>를 묻습니다. 각 도메인은 파랗게(pLDDT 높게) 나와도 둘 사이 PAE는 밝을 수 있습니다."},
         {"text": "이 구간이 원래 흐물흐물한 영역인가?", "answer": "pLDDT (자리마다의 신뢰도)",
          "why": "pLDDT가 50 미만으로 길게 이어지면 예측 실패가 아니라 <b>본래 고정된 모양이 없는 영역</b>일 가능성이 큽니다. p53의 N말단이 그렇습니다."},
         {"text": "이 단백질이 몇 개의 단단한 덩어리로 되어 있나?", "answer": "PAE (두 자리 사이 배치의 신뢰도)",
          "why": "대각선 위의 <b>짙은 정사각형 개수</b>가 덩어리(도메인) 개수를 알려 줍니다."},
         {"text": "전체 구조를 한 숫자로 요약하면?", "answer": "pLDDT (자리마다의 신뢰도)",
          "why": "Global pLDDT가 전체 평균입니다. 다만 평균 하나로는 ‘잘 접힌 부분 + 흐물흐물한 부분’이 섞인 것을 구분할 수 없습니다."},
         {"text": "예측한 두 사슬이 정말 붙어 있다고 볼 수 있나?", "answer": "PAE (두 자리 사이 배치의 신뢰도)",
          "why": "복합체에서는 사슬 사이 PAE와 ipTM을 봅니다. #15에서 직접 확인합니다."}]}))
put(m, 'compare', sim('mol3d', '실험으로 푼 p53 구조와 비교하기',
    '1TUP은 p53의 <b>DNA 결합 도메인이 실제로 DNA를 잡고 있는</b> 실험 구조입니다(X선, 2.2 Å). '
    'AlphaFold 예측에서 파랗게(신뢰 높게) 나온 구간이 바로 이 부분입니다. '
    '예측에서 주황색이던 양 끝은 이 결정 구조에는 <b>아예 들어 있지 않습니다</b> — 흐물흐물해서 결정화되지 않았기 때문입니다.',
    {"file": "data/structures/1TUP_p53_DNA.txt",
     "base": {"cartoon": {"color": "#1971c2"}},
     "styles": [{"sel": {"resn": ["DA", "DT", "DG", "DC"]}, "style": {"cartoon": {"color": "#f59f00"}, "stick": {"radius": 0.14}}},
                {"sel": {"resn": "ZN"}, "style": {"sphere": {"radius": 0.9, "color": "#868e96"}}},
                {"sel": {"chain": "B", "resi": 248}, "style": {"stick": {"radius": 0.2, "colorscheme": "magentaCarbon"}}},
                {"sel": {"chain": "B", "resi": 175}, "style": {"stick": {"radius": 0.2, "colorscheme": "greenCarbon"}}}],
     "views": [{"label": "전체 (단백질 + DNA)", "sel": {}, "zoom": 0.85},
               {"label": "DNA만", "sel": {"resn": ["DA", "DT", "DG", "DC"]}, "zoom": 1.1},
               {"label": "Arg248 (최다 돌연변이 자리)", "sel": {"chain": "B", "resi": 248}, "zoom": 1.9},
               {"label": "Arg175", "sel": {"chain": "B", "resi": 175}, "zoom": 1.9}],
     "labels": [{"sel": {"chain": "B", "resi": 248, "atom": "CZ"}, "text": "Arg248 — DNA에 직접 닿음"},
                {"sel": {"chain": "B", "resi": 175, "atom": "CZ"}, "text": "Arg175 — 구조 유지"},
                {"sel": {"resn": "ZN", "chain": "B"}, "text": "Zn²⁺"}],
     "legend": [{"color": "#1971c2", "text": "p53 DNA 결합 도메인"},
                {"color": "#f59f00", "text": "DNA 이중나선"},
                {"color": "#868e96", "text": "아연 이온 (구조 유지에 필수)"},
                {"color": "#d6336c", "text": "Arg248 — 암에서 가장 자주 바뀌는 자리"},
                {"color": "#2b8a3e", "text": "Arg175 — #16에서 다시 만납니다"}]}))
save('afdb', m)
print('#14 afdb 완료')

# =============================================================== #15 AlphaFold Server
m = load('afserver')
INS = {"A": "GIVEQCCTSICSLYQLENYCN", "B": "FVNQHLCGSHLVEALYLVCGERGFFYTPKT"}
put(m, 'login', sim('page-tour', '먼저 보기: AlphaFold Server 화면',
    '로그인 뒤 화면 구성과 하루 사용 한도를 먼저 확인하세요. 번호를 눌러 보세요.',
    tour(tours2.AFSERVER, '', '')['opts']))
put(m, 'single', sim('seq-find', 'A사슬에서 시스테인(C) 찾기',
    '사람 인슐린 A사슬 21개입니다. 버튼으로 <b>C</b>를 찾아보세요. 네 개가 나옵니다 — '
    '시스테인끼리는 짝을 지어 <b>이황화 결합</b>을 만듭니다. 이 네 개가 누구와 짝이 되는지가 오늘의 핵심 질문입니다.',
    {"seq": INS['A'], "motif": "C", "name": "인슐린 A사슬", "presets": ["C", "CC", "GIVEQ"],
     "notes": {"C": "6 · 7 · 11 · 20번입니다. 실험 구조(3I40)를 보면 <b>6번과 11번은 A사슬 안에서 서로</b> 짝을 짓고, "
                    "<b>7번과 20번은 B사슬로 건너갑니다.</b> 즉 A사슬만 예측하면 7번과 20번은 짝지을 상대가 없습니다.",
               "CC": "6번과 7번이 나란히 붙어 있습니다. 바로 옆인데도 서로 짝을 짓지 않습니다 — 하나는 안쪽, 하나는 B사슬로 갑니다.",
               "GIVEQ": "A사슬의 시작 부분입니다."}}))
put(m, 'single2', sim('seq-find', 'B사슬에서도 시스테인(C) 찾기',
    'B사슬 30개입니다. 같은 방법으로 <b>C</b>를 찾아보세요. 이번엔 두 개뿐입니다. '
    'A사슬에서 짝이 없던 두 개와 숫자가 맞는지 확인해 보세요.',
    {"seq": INS['B'], "motif": "C", "name": "인슐린 B사슬", "presets": ["C", "FVNQHL", "YTPKT"],
     "notes": {"C": "7번과 19번입니다. 실험 구조에서 <b>B7 ↔ A7</b>, <b>B19 ↔ A20</b>으로 짝을 짓습니다. "
                    "결국 이황화 결합 3개 중 <b>2개가 두 사슬을 잇는 역할</b>입니다 — 사슬을 따로 예측하면 "
                    "이 2개는 원리적으로 찾을 수 없습니다.",
               "FVNQHL": "B사슬의 시작 부분입니다.",
               "YTPKT": "B사슬의 끝부분입니다. 인슐린 유사체(리스프로 등)가 이 부근을 바꿔 작용 속도를 조절합니다."}}))
put(m, 'complex', sim('sorter', '따로 예측 vs 함께 예측: 무엇이 달라지나',
    '같은 서열을 두 번 보내는 것과 한 번에 보내는 것의 차이입니다. 각 항목을 분류해 보세요.',
    {"cats": ["따로 예측해도 알 수 있다", "함께 예측해야 알 수 있다"],
     "items": [
         {"text": "A사슬이 두 개의 나선으로 접힌다", "answer": "따로 예측해도 알 수 있다",
          "why": "사슬 하나 안에서의 접힘입니다. 혼자 예측해도 나옵니다."},
         {"text": "A6과 A11이 이황화 결합을 만든다", "answer": "따로 예측해도 알 수 있다",
          "why": "같은 사슬 안의 짝이므로 A사슬만 예측해도 가까이 놓입니다."},
         {"text": "A7과 B7이 이황화 결합을 만든다", "answer": "함께 예측해야 알 수 있다",
          "why": "서로 다른 사슬 사이입니다. 따로 예측하면 상대가 아예 화면에 없습니다."},
         {"text": "두 사슬이 어떤 각도로 맞물리는가", "answer": "함께 예측해야 알 수 있다",
          "why": "바로 ipTM이 평가하는 항목입니다. 각 사슬의 pLDDT가 높아도 이것은 따로 봐야 합니다."},
         {"text": "B사슬 중앙의 나선 길이", "answer": "따로 예측해도 알 수 있다",
          "why": "사슬 내부 구조입니다."},
         {"text": "완성된 인슐린 분자의 전체 모양", "answer": "함께 예측해야 알 수 있다",
          "why": "두 사슬이 이황화 결합으로 이어져 하나의 덩어리가 된 것이 인슐린입니다. 조각을 따로 보면 알 수 없습니다."}]}))
put(m, 'verify', sim('mol3d', '실험 구조로 채점하기: 이황화 결합 3개 찾기',
    '사람 인슐린 결정 구조(3I40)입니다. <b>A사슬 파랑, B사슬 초록</b>, 시스테인은 노란 막대입니다. '
    '버튼으로 세 결합을 차례로 보세요. 두 개가 사슬 사이를 잇고 있는 것이 눈으로 확인됩니다. '
    '내 예측 결과와 겹쳐 보며 ipTM 숫자가 타당했는지 판단하세요.',
    {"file": "data/structures/3I40_insulin.txt",
     "base": {"cartoon": {"color": "#1971c2"}},
     "styles": [{"sel": {"chain": "B"}, "style": {"cartoon": {"color": "#2b8a3e"}}},
                {"sel": {"resn": "CYS"}, "style": {"stick": {"radius": 0.25, "colorscheme": "yellowCarbon"}}},
                {"sel": {"resn": "CYS", "elem": "S"}, "style": {"sphere": {"radius": 0.55, "color": "#f59f00"}}}],
     "views": [{"label": "전체 (A+B)", "sel": {}, "zoom": 0.9},
               {"label": "A6–A11 (사슬 안쪽)", "sel": {"chain": "A", "resi": [6, 11]}, "zoom": 1.8},
               {"label": "A7–B7 (사슬 사이)", "sel": {"resi": [7]}, "zoom": 1.7},
               {"label": "A20–B19 (사슬 사이)", "sel": {"chain": ["A", "B"], "resi": [20, 19]}, "zoom": 1.7}],
     "labels": [{"sel": {"chain": "A", "resi": 7, "atom": "SG"}, "text": "A7"},
                {"sel": {"chain": "B", "resi": 7, "atom": "SG"}, "text": "B7"},
                {"sel": {"chain": "A", "resi": 20, "atom": "SG"}, "text": "A20"},
                {"sel": {"chain": "B", "resi": 19, "atom": "SG"}, "text": "B19"}],
     "legend": [{"color": "#1971c2", "text": "A사슬 (21개)"},
                {"color": "#2b8a3e", "text": "B사슬 (30개)"},
                {"color": "#f59f00", "text": "시스테인의 황(S) — 이황화 결합을 만드는 원자"}]}))
put(m, 'extend', sim('page-tour', '다른 복합체로 확장하기: Entity 추가 화면',
    '복합체 예측을 가르는 것은 ‘Add entity’ 버튼 하나입니다. 번호를 눌러 설정과 ipTM 읽는 법을 확인하세요.',
    tour(tours2.AFSERVER_MULTI, '', '')['opts']))
save('afserver', m)
print('#15 afserver 완료')

# =============================================================== #16 ClinVar / AlphaMissense
m = load('clinvar')
C = D['cftr']
AM = {r['name']: r for r in D['am']}
put(m, 'known', sim('page-tour', '먼저 보기: ClinVar 결과 화면 읽는 법',
    '열 이름을 모르면 결과를 쓸 수 없습니다. 특히 ‘별’의 뜻을 꼭 확인하세요. 번호를 눌러 보세요.',
    tour(tours2.CLINVAR, '', '')['opts']))
put(m, 'cftr', sim('bars', 'CFTR 한 유전자에 등록된 판정 분포',
    f"ClinVar에 실제로 등록된 CFTR 변이 <b>{C['전체']:,}건</b>의 판정 분포입니다(조회값). "
    '막대를 눌러 보세요. 어느 칸이 가장 큰지 보고, 그것이 무엇을 뜻하는지 생각해 보세요.',
    {"max": 3000, "unit": "건",
     "items": [{"t": "Pathogenic", "v": C['Pathogenic'],
                "d": "병원성이 확정된 변이입니다. 낭성섬유증을 일으킨다고 말할 수 있습니다."},
               {"t": "Likely pathogenic", "v": C['Likely pathogenic'],
                "d": "병원성일 가능성이 높지만 확정은 아닙니다. 임상에서는 보통 병원성으로 취급합니다."},
               {"t": "Uncertain significance", "v": C['Uncertain significance'],
                "d": "<b>가장 큰 칸입니다.</b> VUS — 병을 일으키는지 <b>모른다</b>는 뜻입니다. "
                     "“검사했는데 모르겠다”는 결과를 환자에게 전해야 하는 상황이 이만큼 많습니다. "
                     "유전자 검사의 현실적인 한계를 보여 주는 숫자입니다."},
               {"t": "Likely benign", "v": C['Likely benign'],
                "d": "해롭지 않을 가능성이 높습니다."},
               {"t": "Benign", "v": C['Benign'],
                "d": "해롭지 않다고 확정된 변이입니다. 확정 양성이 의외로 적은 것에 주목하세요 — "
                     "‘해롭지 않음’을 증명하는 일도 쉽지 않습니다."}],
     "intro": "VUS가 가장 많다는 사실이 이 단계의 결론입니다. AI 예측이 왜 필요한지도 여기서 나옵니다."}))
put(m, 'am', sim('bars', 'AlphaMissense 점수와 ClinVar 판정 맞대어 보기',
    'Ensembl VEP로 실제 조회한 AlphaMissense 점수입니다(0~1, 높을수록 병원성 예측). '
    '막대를 눌러 ClinVar 판정과 비교해 보세요. <b>세 개는 맞고 두 개는 틀립니다.</b>',
    {"max": 1.0, "unit": "",
     "items": [{"t": "CFTR G551D", "v": AM['CFTR G551D']['am'],
                "d": "ClinVar <b>Pathogenic</b> · AlphaMissense <b>likely_pathogenic</b> → <b>일치.</b> "
                     "CFTR 단백질의 ATP 결합 자리가 망가지는 전형적인 기능 상실 변이입니다."},
               {"t": "TP53 R175H", "v": AM['TP53 R175H']['am'],
                "d": "ClinVar <b>Pathogenic</b> · AlphaMissense <b>likely_pathogenic</b> → <b>일치.</b> "
                     "#14에서 구조로 본 Arg175가 바로 이 자리입니다."},
               {"t": "BRCA1 M1775R", "v": AM['BRCA1 M1775R']['am'],
                "d": "ClinVar <b>Pathogenic</b> · AlphaMissense <b>likely_pathogenic</b> → <b>일치.</b>"},
               {"t": "HBB E7K (헤모글로빈 C)", "v": AM['HBB E7K']['am'],
                "d": "ClinVar <b>Pathogenic</b> · AlphaMissense <b>likely_benign</b> → <b>불일치!</b>"},
               {"t": "HBB E7V (겸상적혈구)", "v": AM['HBB E7V']['am'],
                "d": "ClinVar <b>Pathogenic</b>(별 4개, 수천 명의 환자로 확립) · "
                     "AlphaMissense <b>likely_benign</b> → <b>크게 틀렸습니다.</b> "
                     "왜일까요? 겸상적혈구의 문제는 단백질이 <b>망가지는</b> 것이 아니라, "
                     "멀쩡한 단백질끼리 <b>서로 엉겨 붙는</b> 것입니다. "
                     "AlphaMissense는 ‘이 단백질이 제 기능을 잃을까’를 묻도록 학습되었기 때문에, "
                     "이런 종류의 병을 놓칩니다."}],
     "intro": ("기준선으로 삼을 값: 보통 <b>0.564 이상</b>을 likely_pathogenic, "
               "<b>0.34 이하</b>를 likely_benign으로 분류합니다.")}))
put(m, 'compare', sim('sorter', 'AI 예측이 잘하는 일과 못하는 일',
    '앞의 다섯 사례에서 배운 것을 정리합니다. 각 상황을 분류해 보세요.',
    {"cats": ["AI 예측이 비교적 잘 맞는 경우", "AI 예측이 놓치기 쉬운 경우"],
     "items": [
         {"text": "효소의 활성 부위 아미노산이 바뀌어 기능을 잃는 변이", "answer": "AI 예측이 비교적 잘 맞는 경우",
          "why": "‘기능을 잃는가’가 바로 AlphaMissense가 학습한 질문입니다. CFTR G551D가 이 경우입니다."},
         {"text": "단백질이 서로 엉겨 붙어 병이 생기는 변이", "answer": "AI 예측이 놓치기 쉬운 경우",
          "why": "겸상적혈구가 바로 이 경우입니다. 개별 단백질은 정상 기능을 하므로 ‘기능 상실’ 기준으로는 안 걸립니다."},
         {"text": "진화적으로 매우 잘 보존된 자리가 바뀌는 변이", "answer": "AI 예측이 비교적 잘 맞는 경우",
          "why": "여러 종에서 한 번도 안 바뀐 자리라면 중요하다는 강한 신호입니다. AI가 가장 잘 쓰는 정보입니다."},
         {"text": "아미노산은 그대로인데 스플라이싱이 깨지는 변이", "answer": "AI 예측이 놓치기 쉬운 경우",
          "why": "AlphaMissense는 <b>미스센스 변이만</b> 다룹니다. 침묵 변이나 인트론 변이는 아예 점수가 없습니다."},
         {"text": "아미노산 3개가 통째로 빠지는 변이(CFTR F508del)", "answer": "AI 예측이 놓치기 쉬운 경우",
          "why": "실제로 조회해 보면 <b>점수가 아예 나오지 않습니다</b>(inframe_deletion). 가장 흔한 낭성섬유증 변이인데도 그렇습니다."},
         {"text": "환경이나 다른 유전자와의 상호작용으로 발현되는 변이", "answer": "AI 예측이 놓치기 쉬운 경우",
          "why": "단백질 서열 하나만 보는 모델이 알 수 없는 영역입니다."}]}))
put(m, 'limit', sim('sorter', '보고서에 쓸 수 있는 문장 가려내기',
    'AI 예측 결과를 글로 옮길 때가 가장 위험합니다. 각 문장을 분류해 보세요.',
    {"cats": ["이렇게 쓸 수 있다", "이렇게 쓰면 안 된다"],
     "items": [
         {"text": "AlphaMissense는 HBB E7V에 0.22점을 주어 likely_benign으로 분류했다.", "answer": "이렇게 쓸 수 있다",
          "why": "조회한 값을 그대로 적은 사실 진술입니다."},
         {"text": "AlphaMissense에 따르면 겸상적혈구 변이는 해롭지 않다.", "answer": "이렇게 쓰면 안 된다",
          "why": "모델의 출력을 <b>사실로 바꿔 쓴</b> 문장입니다. ClinVar 별 4개로 병원성이 확립된 변이입니다."},
         {"text": "이 사례는 AlphaMissense가 응집성 질환을 놓칠 수 있음을 보여 준다.", "answer": "이렇게 쓸 수 있다",
          "why": "관찰에서 끌어낸 타당한 해석이며, 근거(점수와 실제 판정)를 함께 제시할 수 있습니다."},
         {"text": "AI 예측 점수가 0.9 이상이므로 이 환자는 치료가 필요하다.", "answer": "이렇게 쓰면 안 된다",
          "why": "예측 점수는 <b>진단이 아닙니다.</b> 임상 판단은 가족력·증상·확인 검사를 함께 봅니다."},
         {"text": "VUS로 분류된 변이는 병원성 여부가 아직 확인되지 않았다.", "answer": "이렇게 쓸 수 있다",
          "why": "VUS의 정의 그대로입니다."},
         {"text": "VUS는 해롭지 않다는 뜻이다.", "answer": "이렇게 쓰면 안 된다",
          "why": "가장 흔한 오해입니다. ‘모른다’와 ‘해롭지 않다’는 완전히 다릅니다."}]}))
save('clinvar', m)
print('#16 clinvar 완료')

# =============================================================== #17 도킹
m = load('docking')
CS = json.load(open('/tmp/cox_seg.json', encoding='utf-8'))
put(m, 'selectivity', sim('seq-align', '선택성을 만드는 아미노산 두 개 찾기',
    '사람 COX-1과 COX-2의 단백질 서열을 정렬한 결과 중, 약이 들어가는 주머니 입구 부근 31칸입니다. '
    '노란 칸이 다른 자리입니다. 그중 <b>11번째 칸과 21번째 칸</b>이 COX-2 선택성 약을 만들 수 있게 해 준 자리입니다.',
    {"seqs": [{"name": "COX-1", "seq": CS['A']}, {"name": "COX-2", "seq": CS['B']}],
     "start": [1, 1], "width": 31, "highlight": CS['diff'],
     "intro": ('COX-1과 COX-2는 전체적으로 많이 닮았지만, 약이 들어가는 주머니에서 딱 두 자리가 다릅니다. '
               '<b>고전 번호로 513번</b>: COX-1은 His(H), COX-2는 Arg(R) — 더 크고 양전하를 띱니다. '
               '<b>523번</b>: COX-1은 Ile(I), COX-2는 Val(V) — Val이 더 작습니다. '
               '523번이 작아져 COX-2에는 <b>옆으로 난 곁주머니</b>가 열리고, 513번 Arg가 그 안에서 붙잡아 줍니다. '
               '셀레콕시브 같은 COX-2 선택성 약은 바로 이 곁주머니에 들어가는 돌출부를 달고 있어서, '
               '곁주머니가 없는 COX-1에는 잘 안 들어갑니다. 이부프로펜은 그런 돌출부가 없어 양쪽을 다 막습니다.'),
     "notes": {str(CS['p513']): 'COX-1 His513 → COX-2 <b>Arg513</b>. 곁주머니 안에서 약을 붙잡는 양전하 곁사슬입니다.',
               str(CS['p523']): 'COX-1 Ile523 → COX-2 <b>Val523</b>. 한 탄소만큼 작아져 곁주머니 입구가 열립니다.'}}))
put(m, 'run', sim('page-tour', '먼저 보기: SwissDock 화면과 ‘원래 약 제거’ 체크',
    '체크 하나를 빠뜨리면 실습 전체가 의미를 잃습니다. 번호를 눌러 꼭 확인하세요.',
    tour(tours2.SWISSDOCK, '', '')['opts']))
save('docking', m)
print('#17 docking 완료')

# =============================================================== #18 유당 분해
m = load('lactase')
LCT = D['lct']
zero = [('중국 한족(CHB)', 0.0), ('일본 도쿄(JPT)', 0.0), ('베트남 킨족(KHV)', 0.0),
        ('나이지리아 요루바(YRI)', 0.0), ('케냐 루히아(LWK)', 0.0)]
items = [{"t": n, "v": v, "d": ""} for n, v in LCT] + [{"t": n, "v": v, "d": ""} for n, v in zero]
notes = {
    '유럽계 미국인(CEU)': '가장 높습니다. 북유럽 낙농 전통과 함께 퍼진 것으로 봅니다.',
    '영국(GBR)': 'CEU와 거의 같습니다. 두 표본이 같은 집단을 대표합니다.',
    '핀란드(FIN)': '높지만 영국보다 낮습니다. 유럽 안에서도 차이가 큽니다.',
    '스페인(IBS)': '유럽인데 46%입니다 — ‘유럽인은 다 소화한다’가 아님을 보여 줍니다.',
    '파키스탄 펀자브(PJL)': '남아시아에도 상당히 있습니다. 다만 이 지역에는 <b>다른 변이</b>로 유당을 소화하는 사람도 있어, 이 한 자리만으로는 과소평가됩니다.',
    '멕시코계(MXL)': '유럽계 조상이 섞인 결과로 봅니다.',
    '인도 구자라트(GIH)': '같은 남아시아인데 펀자브보다 훨씬 낮습니다.',
    '페루(PEL)': '아메리카 원주민 조상 비율이 높을수록 낮아집니다.',
    '이탈리아 토스카나(TSI)': '<b>유럽인데 9%입니다.</b> CEU의 74%와 비교해 보세요 — 같은 대륙 안의 차이가 대륙 간 차이만큼 큽니다.',
    '중국 한족(CHB)': '표본에서 이 대립유전자가 <b>하나도 없습니다</b>(G 100%).',
    '일본 도쿄(JPT)': '역시 0%입니다.',
    '베트남 킨족(KHV)': '역시 0%입니다.',
    '나이지리아 요루바(YRI)': '0%입니다. 그런데 <b>동아프리카 목축민에게는 유당 분해 지속이 흔합니다</b> — 그들은 이 변이가 아니라 <b>다른 변이</b>(rs145946881 등)로 같은 형질을 얻었습니다. 같은 형질이 서로 다른 변이로 여러 번 생긴 <b>수렴 진화</b>의 교과서적 사례입니다.',
    '케냐 루히아(LWK)': '0%입니다. 바로 위 요루바 설명과 같은 이유로, 이 숫자를 ‘우유를 못 마신다’로 읽으면 틀립니다.'}
for it in items:
    it['d'] = notes.get(it['t'], '')
put(m, 'find', sim('page-tour', '먼저 보기: dbSNP 변이 페이지',
    'rs 번호로 조회했을 때 어디를 봐야 하는지 익힙니다. 번호를 눌러 보세요.',
    tour(tours.DBSNP, '', '')['opts']))
put(m, 'freq', sim('bars', '집단별 유당 분해 지속 대립유전자 빈도 (실제 조회값)',
    'Ensembl에서 조회한 1000 Genomes 실제 빈도입니다. 막대를 눌러 설명을 보세요. '
    '맨 아래 0%인 집단들의 설명을 꼭 읽어 보세요 — 가장 중요한 함정이 거기 있습니다.',
    {"max": 100, "unit": "%", "items": items,
     "intro": "세계 전체 평균은 16.1%입니다. 그 하나의 숫자가 아래의 차이를 얼마나 가려 버리는지 보세요."}),
    vid('lactase-ensembl', 'Ensembl에서 집단별 빈도 표 찾기',
        '실제 rs4988235 페이지를 열어 1000 Genomes 표까지 내려가 봤습니다.'))
put(m, 'selection', sim('sorter', '자연선택의 증거인가, 아닌가',
    '“이 변이가 자연선택을 받았다”는 주장의 근거를 가려 봅니다. 각 항목을 분류해 보세요.',
    {"cats": ["자연선택의 증거가 된다", "증거가 되지 못한다"],
     "items": [
         {"text": "변이 주변의 긴 DNA 구간이 집단 안에서 거의 똑같다(긴 하플로타입)", "answer": "자연선택의 증거가 된다",
          "why": "유리한 변이가 <b>빨리</b> 퍼지면 주변 구간이 섞일 시간이 없어 함께 끌려갑니다. 선택의 가장 강력한 흔적입니다."},
         {"text": "같은 형질이 서로 다른 변이로 여러 집단에서 독립적으로 생겼다", "answer": "자연선택의 증거가 된다",
          "why": "유럽은 rs4988235, 동아프리카는 다른 변이입니다. 우연이 같은 결과를 여러 번 낼 가능성은 낮습니다 — 수렴 진화."},
         {"text": "낙농이 시작된 시기와 변이가 퍼진 시기가 겹친다", "answer": "자연선택의 증거가 된다",
          "why": "고대 DNA 연구로 확인된 내용입니다. 선택압(우유를 쓸 수 있는 환경)과 시기가 맞습니다."},
         {"text": "이 변이의 빈도가 집단마다 다르다", "answer": "증거가 되지 못한다",
          "why": "빈도 차이 자체는 <b>유전적 부동</b>이나 집단의 이동만으로도 생깁니다. 차이가 있다는 사실만으로는 부족합니다."},
         {"text": "유럽에서 빈도가 높다", "answer": "증거가 되지 못한다",
          "why": "높다는 것은 결과일 뿐입니다. ‘어떻게 높아졌는지’를 따로 보여야 합니다."},
         {"text": "우유를 마시는 사람이 더 건강해 보인다", "answer": "증거가 되지 못한다",
          "why": "현재의 관찰이고, 교란 요인이 많습니다. 유전자 빈도의 역사와는 다른 이야기입니다."}]}))
put(m, 'careful', sim('page-tour', '표를 잘못 읽는 세 가지 방법',
    'Ensembl 빈도 표에서 실제로 자주 나오는 오독입니다. 번호를 눌러 확인하세요.',
    tour(tours2.ENSEMBL_POP, '', '')['opts']))
put(m, 'report', sim('sorter', '보고서 문장 점검',
    '집단 유전학은 말을 조금만 잘못 써도 틀린 주장이 됩니다. 각 문장을 분류해 보세요.',
    {"cats": ["쓸 수 있다", "고쳐야 한다"],
     "items": [
         {"text": "CEU 표본에서 A 대립유전자 빈도는 73.7%였다.", "answer": "쓸 수 있다",
          "why": "조회값을 그대로, 표본을 밝혀 적었습니다."},
         {"text": "유럽인은 우유를 소화할 수 있다.", "answer": "고쳐야 한다",
          "why": "토스카나(TSI)는 9%입니다. ‘유럽인’이라는 묶음 자체가 너무 큽니다."},
         {"text": "중국인은 유당 분해 지속 유전자가 없다.", "answer": "고쳐야 한다",
          "why": "<b>이 변이(rs4988235)가</b> 표본에서 관찰되지 않았다고 써야 합니다. 다른 변이의 가능성과 ‘표본’이라는 한정이 모두 빠졌습니다."},
         {"text": "아프리카 집단에서는 이 변이가 관찰되지 않았으나, 동아프리카 목축민은 다른 변이로 같은 형질을 가진다.", "answer": "쓸 수 있다",
          "why": "관찰 범위를 정확히 한정하고, 알려진 다른 경로를 함께 밝혔습니다."},
         {"text": "이 변이가 있으면 우유를 마셔도 탈이 나지 않는다.", "answer": "고쳐야 한다",
          "why": "유전자형과 실제 증상은 100% 대응하지 않습니다. 장내 미생물이나 섭취량도 영향을 줍니다 — ‘경향이 있다’로 써야 합니다."},
         {"text": "집단 이름(CEU, YRI 등)은 인종이 아니라 특정 지역에서 모집한 표본의 이름이다.", "answer": "쓸 수 있다",
          "why": "1000 Genomes 집단 코드의 정확한 뜻입니다. 보고서 앞머리에 한 줄 밝혀 두면 좋습니다."}]}))
save('lactase', m)
print('#18 lactase 완료')

# =============================================================== #19 STRING
m = load('string')
import math
ST = D['string']


def top(cat, n):
    rows = [e for e in ST['enrich'] if e['category'] == cat]
    rows.sort(key=lambda e: float(e['fdr']))
    return rows[:n]


bars = []
for e in top('Process', 4) + top('KEGG', 3):
    bars.append({"t": e['description'][:34], "v": round(-math.log10(float(e['fdr'])), 1),
                 "d": (f"내 목록의 유전자 <b>{e['number_of_genes']}개</b>가 이 묶음에 들어 있습니다. "
                       f"사람 전체 유전자 중 이 묶음에 속한 것은 {e['number_of_genes_in_background']:,}개입니다. "
                       f"FDR = {e['fdr']} — 우연히 이만큼 몰릴 확률입니다. "
                       f"({'GO 생물학적 과정' if e['category'] == 'Process' else 'KEGG 경로'})")})
put(m, 'net', sim('page-tour', '먼저 보기: STRING 화면과 가장 흔한 실수',
    'Organism을 비워 두는 실수가 가장 많습니다. 번호를 눌러 확인하세요.',
    tour(tours2.STRING, '', '')['opts']),
    vid('string-tp53', 'STRING에서 TP53 네트워크 만들기',
        '실제로 TP53과 Homo sapiens를 넣고 네트워크를 받는 과정입니다.'))
put(m, 'enrich', sim('bars', '실제 농축 분석 결과 (TP53 네트워크 16개 유전자)',
    f"STRING API로 실제 조회한 결과입니다. 분석에 넣은 유전자는 {len(ST['members'])}개"
    f"({', '.join(ST['members'][:6])} 등)입니다. "
    '막대 길이는 <b>−log₁₀(FDR)</b>로, 길수록 우연일 확률이 낮습니다. 막대를 눌러 숫자의 뜻을 보세요.',
    {"max": 10, "unit": "", "items": bars,
     "intro": ('농축 분석이 묻는 것은 하나입니다: <b>“내 유전자 목록에 특정 기능의 유전자가 우연보다 많이 들어 있나?”</b> '
               '보통 <b>FDR &lt; 0.05</b>(−log₁₀ 기준 1.3 이상)만 의미 있다고 봅니다. '
               '아래 항목은 모두 7 이상이므로 매우 강한 결과입니다. '
               '다만 주의: TP53으로 검색해서 얻은 목록이니 ‘p53 관련 기능’이 나오는 것은 <b>당연합니다</b>. '
               '농축 분석이 정말 쓸모 있는 때는 실험으로 얻은 <b>예상 밖의 유전자 목록</b>을 다룰 때입니다.')}))
save('string', m)
print('#19 string 완료')

# =============================================================== #20 HIV 도킹
m = load('hiv-dock')
HIV = None
for p in m['parts']:
    for s in p['steps']:
        for c in s.get('copy', []):
            if '단백질분해효소' in c['label']:
                HIV = ''.join(l for l in c['text'].split('\n') if not l.startswith('>'))
put(m, 'seq', sim('seq-find', '서열에서 촉매 자리 찾기',
    'HIV-1 단백질분해효소 99개 아미노산입니다. 버튼으로 <b>DTG</b>를 찾아보세요. '
    '이 세 글자가 이 효소의 심장입니다 — 약이 노리는 바로 그 자리입니다.',
    {"seq": HIV, "motif": "DTG", "name": "HIV-1 단백질분해효소", "numberFrom": 1,
     "presets": ["DTG", "GRWKPKMIGGIGG", "D", "PQITLWQRP"],
     "notes": {"DTG": "<b>25번에서 시작합니다</b>(Asp25-Thr26-Gly27). 여기의 <b>Asp25</b>가 물 분자를 활성화해 단백질 사슬을 끊습니다. "
                      "이 효소는 똑같은 사슬 두 개가 마주 보는 <b>이중체</b>라서, 두 사슬의 Asp25가 가운데서 만나 한 쌍의 가위를 이룹니다. "
                      "모든 HIV 단백질분해효소 억제제는 이 두 Asp 사이에 끼어들도록 설계되었습니다.",
               "GRWKPKMIGGIGG": "효소의 ‘덮개(flap)’ 부근입니다. 기질이 들어오면 이 부분이 닫혀 붙잡습니다.",
               "D": "아스파트산이 여러 개 있습니다 — 그중 <b>25번</b>만 촉매 자리입니다. "
                    "서열만 보고는 어느 D가 중요한지 알 수 없다는 점이 중요합니다. 구조를 봐야 알 수 있습니다.",
               "PQITLWQRP": "N말단 시작 부분입니다. 이중체를 만들 때 두 사슬의 끝이 서로 맞물립니다."}}))
put(m, 'model', sim('page-tour', '먼저 보기: SWISS-MODEL 화면과 품질 점수',
    '서열만 넣으면 끝이지만, 결과의 <b>품질 점수를 읽는 법</b>이 이 단계의 핵심입니다. 번호를 눌러 보세요.',
    tour(tours2.SWISSMODEL, '', '')['opts']))
put(m, 'dock', sim('page-tour', '먼저 보기: 내가 만든 모델을 SwissDock에 올리기',
    'PDB ID 대신 <b>파일 업로드</b>를 쓰는 것이 #17과 다른 점입니다. 번호를 눌러 확인하세요.',
    tour(tours2.SWISSDOCK_UPLOAD, '', '')['opts']))
put(m, 'wrapup', sim('sorter', '네 단계 파이프라인, 각 단계에서 생긴 불확실성',
    '서열 → 모델 → 도킹 → 해석. 각 단계마다 다른 종류의 오차가 끼어듭니다. '
    '각 항목이 어느 단계에서 생긴 불확실성인지 분류해 보세요. '
    '이것이 이 매뉴얼 20개를 통틀어 가장 중요한 훈련입니다.',
    {"cats": ["구조 모델링에서 생긴 불확실성", "도킹에서 생긴 불확실성", "해석에서 생긴 불확실성"],
     "items": [
         {"text": "주형과 내 서열의 일치율이 낮아 곁사슬 방향이 틀렸다", "answer": "구조 모델링에서 생긴 불확실성",
          "why": "SWISS-MODEL은 비슷한 구조를 베껴 옵니다. 일치율이 낮으면 베낄 근거가 약해집니다. GMQE·QMEANDisCo가 이것을 알려 줍니다."},
         {"text": "단백질을 딱딱한 물체로 보고 계산해서, 실제로는 움직이는 덮개를 고려하지 못했다", "answer": "도킹에서 생긴 불확실성",
          "why": "대부분의 도킹 프로그램은 표적을 거의 고정해 둡니다. HIV 단백질분해효소의 덮개는 실제로 크게 움직이므로 중요한 한계입니다."},
         {"text": "결합 에너지가 −9 kcal/mol이므로 이 약이 실제로 효과가 있을 것이라고 결론지었다", "answer": "해석에서 생긴 불확실성",
          "why": "점수는 <b>순위를 매기는 도구</b>일 뿐 실제 친화도도, 약효도 아닙니다. 흡수·대사·독성은 아예 계산에 없습니다."},
         {"text": "흐물흐물한 구간이 모델에서는 멀쩡한 나선으로 나왔다", "answer": "구조 모델링에서 생긴 불확실성",
          "why": "주형에 그 구간이 있으면 베껴 오지만, 실제로는 고정된 모양이 없을 수 있습니다."},
         {"text": "1위 자세의 점수와 2위 자세의 점수가 0.2밖에 차이 나지 않았다", "answer": "도킹에서 생긴 불확실성",
          "why": "점수 차이가 작으면 어느 자세가 맞는지 프로그램도 모릅니다. 그때는 <b>1위를 정답처럼 다루면 안 됩니다.</b>"},
         {"text": "실험 구조(1HSG)와 비교하지 않고 내 결과만 보고 성공이라고 했다", "answer": "해석에서 생긴 불확실성",
          "why": "채점 기준 없이 내린 판단입니다. 이 주제에서는 1HSG가 정답지 역할을 하므로 반드시 겹쳐 보아야 합니다."},
         {"text": "물 분자를 모두 지우고 계산했는데, 실제로는 물이 결합을 매개한다", "answer": "도킹에서 생긴 불확실성",
          "why": "HIV 단백질분해효소에는 덮개와 약 사이를 잇는 유명한 ‘구조 물 분자’가 있습니다. 지우면 그 기여가 사라집니다."}]}))
save('hiv-dock', m)
print('#20 hiv-dock 완료')
