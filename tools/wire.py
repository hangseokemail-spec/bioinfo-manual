"""#01~#05 매뉴얼의 모든 단계에 영상 또는 시뮬레이터를 붙인다.

build_*.py 가 만든 JSON 을 읽어 sim/video 를 채운 뒤 다시 저장한다.
"""
import json, pathlib, tours

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIMJS = ['assets/sims/common.js', 'assets/sims/tour.js']


def tour(d, title, hint):
    return {"id": "page-tour", "title": title, "hint": hint,
            "opts": {"w": d["w"], "h": d["h"], "title": d["title"], "bg": d["bg"], "steps": d["steps"]}}


def load(mid):
    return json.load(open(ROOT / 'data' / 'manuals' / (mid + '.json'), encoding='utf-8'))


def save(mid, m):
    scripts = list(dict.fromkeys(m.get('scripts', []) + SIMJS))
    m['scripts'] = scripts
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
    return s


def seq_align_sim(title, hint, opts):
    return {"id": "seq-align", "title": title, "hint": hint, "opts": opts}


# =============================================================== #01 인슐린
m = load('insulin')
S = steps(m)
put(m, 'search', tour(tours.GENE,
    '먼저 보기: NCBI 검색 결과 화면은 이렇게 생겼습니다',
    '번호를 눌러 각 부분이 무엇인지 보세요. 아래 그림은 ABO 유전자 예시지만, 어느 유전자든 화면 구성은 같습니다. 단백질(Protein) 검색도 Summary·서열 목록 구성이 비슷합니다.'))
put(m, 'seqs', tour(tours.FASTA,
    'FASTA 형식 뜯어보기',
    '복사 버튼으로 받은 서열이 왜 이렇게 생겼는지, 어디에 이름표가 필요한지 확인하세요.'))
put(m, 'align', video={"name": "insulin-clustal", "title": "Clustal Omega로 단백질 서열 정렬하기",
                       "note": "실제로 세 인슐린을 넣고 정렬한 화면입니다. PROTEIN을 고르는 것이 핵심입니다."})
aln = S['align']['sim']['opts']
mature = dict(aln)
mature['highlight'] = [54, 97, 99]
mature['intro'] = ('호르몬으로 일하는 구간만 봅니다. <b>B사슬 25~54번</b>, <b>A사슬 90~110번</b>(사람 번호)이고, '
                   '그 사이 57~87번은 잘려 나가는 C-펩타이드입니다. 노란 칸 3곳이 성숙 인슐린에서 다른 자리입니다.')
put(m, 'mature', seq_align_sim('성숙 인슐린에서 다른 자리 세기',
    '‘다음 차이 ▶’를 눌러 가며 A·B사슬 구간(25~54, 90~110) 안에 있는 차이만 세어 보세요. 그 밖의 차이는 잘려 나가는 부분입니다.', mature))
put(m, 'conclude', {"id": "sorter", "title": "결론 점검: 서열이 뒷받침하는 설명 고르기",
    "hint": "각 문장이 오늘 본 자료로 뒷받침되는지 판단해 보세요.",
    "opts": {"cats": ["자료로 뒷받침됨", "자료로는 알 수 없음", "자료와 어긋남"], "items": [
        {"text": "돼지 인슐린은 성숙 인슐린 51개 중 1개만 사람과 다르다", "answer": "자료로 뒷받침됨",
         "why": "정렬에서 B30 한 자리만 다른 것을 직접 확인했습니다."},
        {"text": "C-펩타이드는 A·B사슬보다 변이가 많이 쌓였다", "answer": "자료로 뒷받침됨",
         "why": "차이와 빈칸(-)이 모두 C-펩타이드 구간에 몰려 있었습니다."},
        {"text": "돼지 인슐린은 사람에게 아무 부작용도 일으키지 않는다", "answer": "자료로는 알 수 없음",
         "why": "서열 비교만으로는 면역 반응 여부를 알 수 없습니다. 실제로는 일부 환자에게 항체가 생겼습니다."},
        {"text": "서열이 비슷하므로 소 인슐린이 돼지보다 사람과 더 가깝다", "answer": "자료와 어긋남",
         "why": "소는 3곳, 돼지는 1곳이 다릅니다. 돼지가 더 가깝습니다."},
        {"text": "C-펩타이드는 몸에서 아무 역할도 하지 않는다", "answer": "자료로는 알 수 없음",
         "why": "변이가 많다는 것은 제약이 적다는 뜻일 뿐입니다. C-펩타이드의 기능은 따로 연구되고 있습니다."}]}})
save('insulin', m)

# =============================================================== #02 BLAST
m = load('blast')
put(m, 'first', tour(tours.BLAST_FORM, '먼저 보기: BLAST 입력 화면',
    '번호를 눌러 각 칸이 무엇인지 익히세요. 실제 화면에서 찾아야 할 영어 단어가 그대로 적혀 있습니다.'),
    video={"name": "blast-search", "title": "BLAST 검색, 처음부터 결과까지",
           "note": "시료 1을 실제로 검색한 화면입니다. 검색에 걸리는 시간은 영상에서 건너뛰었습니다."})
put(m, 'groups', tour(tours.BLAST_RESULT, '결과표의 각 열이 무슨 뜻인가',
    '결과를 받고 나서 어디를 봐야 하는지 익히세요. 숫자는 사람 HBB를 검색한 예시입니다.'))
put(m, 'report', {"id": "sorter", "title": "감정서 쓰기 전 점검",
    "hint": "각 판정이 근거로 충분한지 골라 보세요.",
    "opts": {"cats": ["충분함", "부족함"], "items": [
        {"text": "일치율 100%, Query Cover 100%, E value 0 → 같은 종이라고 판정", "answer": "충분함",
         "why": "세 숫자가 모두 좋으면 같은 서열로 볼 수 있습니다."},
        {"text": "E value가 1e-120으로 아주 작으니 같은 종이라고 판정", "answer": "부족함",
         "why": "E value는 ‘우연이 아니다’라는 것만 알려 줍니다. 일치율을 함께 봐야 합니다."},
        {"text": "일치율 99%지만 Query Cover가 35% → 같은 종이라고 판정", "answer": "부족함",
         "why": "서열의 3분의 1만 맞춰졌습니다. 일부 구간만 닮았을 수 있습니다."},
        {"text": "1위와 2위의 일치율이 100%와 99.8%로 거의 같을 때, 1위 종으로 단정", "answer": "부족함",
         "why": "두 종을 구별할 수 없다는 뜻입니다. 속 수준으로 쓰거나 다른 유전자를 더 봐야 합니다."}]}})
save('blast', m)

# =============================================================== #03 센트럴 도그마
m = load('central-dogma')
put(m, 'hand', {"id": "codon-table", "title": "유전 암호표 직접 써 보기",
    "hint": "손으로 번역한 결과를 여기서 확인하세요. 표의 칸을 눌러도 됩니다.", "opts": {"start": "ATG"}})
put(m, 'orffinder', tour(tours.ORFFINDER, '먼저 보기: ORFfinder 화면',
    '번호를 눌러 어디를 보고 무엇을 적어야 하는지 익히세요.'))
put(m, 'expasy', video={"name": "dogma-expasy", "title": "ExPASy로 6개 읽기틀 한 번에 보기",
    "note": "GFP mRNA를 실제로 번역한 화면입니다. 어느 틀에 긴 ORF가 있는지 보세요."})
put(m, 'wrap', {"id": "sorter", "title": "컴퓨터가 유전자를 찾는 규칙 점검",
    "hint": "각 설명이 맞는지 판단해 보세요.",
    "opts": {"cats": ["맞음", "틀림"], "items": [
        {"text": "ORF는 시작 코돈 ATG에서 시작해 종결 코돈에서 끝난다", "answer": "맞음", "why": "ORF의 정의 그대로입니다."},
        {"text": "가장 긴 ORF가 항상 진짜 유전자다", "answer": "틀림",
         "why": "가능성이 높을 뿐입니다. 짧은 유전자도 있고, 사람 유전체는 인트론 때문에 ORF가 끊겨 보입니다."},
        {"text": "반대 가닥에도 유전자가 있을 수 있어서 읽기틀을 6개 본다", "answer": "맞음",
         "why": "정방향 3개 + 반대 가닥 3개 = 6개입니다."},
        {"text": "읽기틀을 한 칸 밀어도 같은 단백질이 나온다", "answer": "틀림",
         "why": "코돈이 전부 달라져 완전히 다른 아미노산 서열이 됩니다."},
        {"text": "mRNA 맨 앞 염기가 항상 번역 시작점이다", "answer": "틀림",
         "width": 0, "why": "앞쪽에 번역되지 않는 5' UTR이 있습니다. GFP는 26번째부터 시작했습니다."}]}})
save('central-dogma', m)

# =============================================================== #04 겸형적혈구
m = load('sickle')
put(m, 'gene', tour(tours.GENBANK, '먼저 보기: GenBank 기록 읽는 법',
    'HBB 기록을 열기 전에 어디를 봐야 하는지 익히세요. 그림의 숫자는 ABO 예시이지만 화면 구성은 같습니다.'))
put(m, 'dbsnp', tour(tours.DBSNP, '먼저 보기: dbSNP 변이 페이지',
    'rs334 화면을 예시로 그렸습니다. 특히 2번(가닥 때문에 T>A로 보이는 이유)을 꼭 보세요.'))
put(m, 'hydro', {"id": "aa-props", "title": "Glu와 Val, 무엇이 다른가",
    "hint": "곁사슬 모양과 성질을 나란히 비교해 보세요.",
    "opts": {"a": "E", "b": "V",
             "msg": "글루탐산은 <b>음전하를 띤 긴 곁사슬</b>이라 물과 잘 어울립니다. 그래서 단백질 <b>표면</b>에 있어도 아무 문제가 없습니다. "
                    "발린은 <b>전하가 없고 기름 같은 짧은 곁사슬</b>이라 물을 피합니다. 표면에 나와 있으면 다른 분자의 기름진 부분과 달라붙으려 합니다. "
                    "β사슬 6번은 단백질 <b>표면</b>입니다 — 그래서 이 한 글자의 교체가 헤모글로빈끼리 들러붙는 ‘끈끈한 자리’를 만듭니다."}})
put(m, 'hba', video={"name": "sickle-pdb", "title": "4HHB 구조를 열고 돌려 보기",
    "note": "RCSB PDB에서 헤모글로빈 구조를 열어 Mol*로 보는 과정입니다."})
put(m, 'explain', {"id": "sorter", "title": "인과 사슬 점검",
    "hint": "각 설명이 오늘 확인한 내용과 맞는지 판단해 보세요.",
    "opts": {"cats": ["맞음", "틀림"], "items": [
        {"text": "염기 하나(c.20 A→T)가 코돈 GAG를 GTG로 바꾼다", "answer": "맞음", "why": "번역기에서 직접 확인했습니다."},
        {"text": "변이로 헤모글로빈이 아예 만들어지지 않는다", "answer": "틀림",
         "why": "미스센스 변이라 단백질은 정상 길이로 만들어집니다. 표면 성질만 달라집니다."},
        {"text": "산소가 적을 때 HbS끼리 달라붙어 섬유를 만든다", "answer": "맞음",
         "why": "2HBS 구조에서 한 분자의 Val6이 옆 분자의 소수성 주머니에 끼어든 것을 보았습니다."},
        {"text": "변이를 하나만 가진 사람(보인자)도 심한 빈혈을 겪는다", "answer": "틀림",
         "why": "보인자는 대개 증상이 거의 없고, 말라리아에 저항성이 있습니다."},
        {"text": "Val6이 단백질 안쪽에 묻혀 있어서 문제가 생긴다", "answer": "틀림",
         "why": "6번은 표면입니다. 표면에 소수성 자리가 생긴 것이 문제입니다."}]}})
save('sickle', m)

# =============================================================== #05 ABO
m = load('abo')
S = steps(m)
put(m, 'gene', tour(tours.GENE, '먼저 보기: NCBI Gene 화면',
    '실제로 열기 전에 어디를 봐야 하는지 익히세요. 아래 그림이 바로 ABO 유전자 화면입니다.'))
put(m, 'refseq', tour(tours.GENBANK, '먼저 보기: GenBank 기록 읽는 법',
    'CDS 줄과 ORIGIN 줄만 찾으면 됩니다. 3번을 눌러 1,065염기 계산을 확인하세요.'))
put(m, 'alleles', tour(tours.FASTA, 'FASTA 형식 뜯어보기',
    '복사한 서열이 왜 이렇게 생겼는지, 왜 Clustal에는 이름표가 필요하고 ExPASy에는 필요 없는지 확인하세요.'))
pA = ''.join(c for c in S['protein']['copy'][0]['text'].split('>')[1].split('\n', 1)[1] if c.isalpha())
pB = ''.join(c for c in S['protein']['copy'][0]['text'].split('>')[2].split('\n', 1)[1] if c.isalpha())
assert len(pA) == len(pB) == 354, (len(pA), len(pB))
put(m, 'protein', seq_align_sim('A형 효소와 B형 효소 비교',
    '‘다음 차이 ▶’를 누르면 다른 자리로 이동합니다. 4곳뿐입니다. 염기는 7곳이 달랐는데 왜 4곳일까요?',
    {"type": "protein", "seqs": [{"name": "GTA (A형)", "seq": pA}, {"name": "GTB (B형)", "seq": pB}],
     "notes": {"176": "176번 Arg→Gly. 활성 부위에서 떨어져 있습니다.",
               "235": "235번 Gly→Ser. 받개(H 항원) 쪽입니다.",
               "266": "266번 Leu→Met. <b>기증자 당이 들어가는 주머니</b>를 이룹니다.",
               "268": "268번 Gly→Ala. 역시 <b>주머니</b>를 이룹니다. 266번과 함께 어떤 당을 붙일지 결정합니다."},
     "intro": "염기 7곳이 달랐는데 아미노산은 몇 곳이 다를까요? 직접 세어 보세요."}))
put(m, 'fut1', {"id": "abo-genotype", "title": "H 유전자를 고장 내 보기",
    "hint": "아래쪽 <b>H 유전자 FUT1</b> 줄만 바꿔 보세요. ABO는 그대로 두고 h를 하나만 넣을 때와 둘 다 넣을 때를 비교하면, 왜 hh일 때만 봄베이 O형이 되는지 보입니다."})
save('abo', m)

print('완료')
for mid in ('insulin', 'blast', 'central-dogma', 'sickle', 'abo'):
    mm = load(mid)
    ss = [s for p in mm['parts'] for s in p['steps']]
    miss = [s['id'] for s in ss if not s.get('sim') and not s.get('video')]
    print(f"  #{mm['no']:02d} {mid:14s} {len(ss)}단계  영상 {sum(1 for s in ss if s.get('video'))}  "
          f"시뮬 {sum(1 for s in ss if s.get('sim'))}  빠진 곳 {miss or '없음'}")
