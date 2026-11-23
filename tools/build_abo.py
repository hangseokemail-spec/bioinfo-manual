"""ABO 매뉴얼 JSON 생성기.

서열은 NCBI RefSeq NM_020469.4(ABO*A1.01, MANE Select)의 CDS(13..1077)를 기준으로 하고,
B·O 서열은 국제수혈학회(ISBT) 표준 대립유전자 정의에 따라 만든다.
  ABO*B.01    : c.297A>G, c.526C>G, c.657C>T, c.703G>A, c.796C>A, c.803G>C, c.930G>A
  ABO*O.01.01 : c.261delG
실행: python3 tools/build_abo.py  →  data/manuals/abo.json
"""
import json, pathlib
from mk import ui, kbd

ROOT = pathlib.Path(__file__).resolve().parent.parent
seqs = json.load(open(ROOT / 'tools' / 'abo_seqs.json'))
A, B, O = seqs['A'], seqs['B'], seqs['O']
pA, pB, pO = seqs['pA'].rstrip('*'), seqs['pB'].rstrip('*'), seqs['pO'].rstrip('*')

# sanity checks against the published allele definitions
SUBS = {297: ('A', 'G'), 526: ('C', 'G'), 657: ('C', 'T'), 703: ('G', 'A'), 796: ('C', 'A'), 803: ('G', 'C'), 930: ('G', 'A')}
assert len(A) == 1065 and A[260] == 'G'
for p, (r, a) in SUBS.items():
    assert A[p - 1] == r and B[p - 1] == a
assert O == A[:260] + A[261:]
assert len(pA) == 354 and len(pO) == 117


def fasta(name, s, w=60):
    return '>' + name + '\n' + '\n'.join(s[i:i + w] for i in range(0, len(s), w))


FA_A = fasta('ABO_A1 ABO*A1.01 CDS (NM_020469.4)', A)
FA_B = fasta('ABO_B ABO*B.01 CDS', B)
FA_O = fasta('ABO_O ABO*O.01.01 CDS', O)
FP_A = fasta('GTA_A1 protein (354 aa)', pA)
FP_B = fasta('GTB_B protein (354 aa)', pB)

FIG = '''<svg viewBox="0 0 760 250" role="img" aria-label="H 항원에 A형 효소는 GalNAc를, B형 효소는 Gal을 붙이고 O형은 아무것도 붙이지 않는 과정">
<style>.t{font:14px sans-serif;fill:var(--ink)}.s{font:12px sans-serif;fill:var(--muted)}.b{font:600 15px sans-serif;fill:var(--ink)}</style>
<line x1="20" y1="215" x2="200" y2="215" stroke="#b34d4d" stroke-width="6"/>
<text class="s" x="22" y="238">적혈구 막</text>
<line x1="110" y1="212" x2="110" y2="150" stroke="var(--muted)" stroke-width="2"/>
<text class="s" x="118" y="190">… 당 사슬</text>
<circle cx="110" cy="138" r="12" fill="#FFD400" stroke="#333"/>
<polygon points="136,128 148,150 124,150" fill="#ED1C24" stroke="#333"/>
<line x1="121" y1="140" x2="128" y2="142" stroke="var(--muted)" stroke-width="2"/>
<text class="b" x="62" y="108">H 항원</text>
<text class="s" x="40" y="88">(모든 사람이 가짐)</text>
<g>
<line x1="215" y1="130" x2="430" y2="50" stroke="var(--accent)" stroke-width="2.5" marker-end="url(#ar)"/>
<line x1="215" y1="135" x2="430" y2="128" stroke="var(--accent)" stroke-width="2.5" marker-end="url(#ar)"/>
<line x1="215" y1="140" x2="430" y2="206" stroke="var(--muted)" stroke-width="2" stroke-dasharray="5 5"/>
<text class="t" x="238" y="62">A형 효소 + UDP-GalNAc</text>
<text class="t" x="262" y="122">B형 효소 + UDP-Gal</text>
<text class="t" x="270" y="196">O: 효소 없음</text>
</g>
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--accent)"/></marker></defs>
<circle cx="470" cy="50" r="12" fill="#FFD400" stroke="#333"/><polygon points="496,40 508,62 484,62" fill="#ED1C24" stroke="#333"/>
<line x1="458" y1="50" x2="446" y2="50" stroke="var(--muted)" stroke-width="2"/><rect x="424" y="38" width="24" height="24" fill="#FFD400" stroke="#333"/>
<text class="b" x="530" y="47">A 항원</text><text class="s" x="530" y="66">끝에 GalNAc(네모)가 붙음</text>
<circle cx="470" cy="128" r="12" fill="#FFD400" stroke="#333"/><polygon points="496,118 508,140 484,140" fill="#ED1C24" stroke="#333"/>
<line x1="458" y1="128" x2="446" y2="128" stroke="var(--muted)" stroke-width="2"/><circle cx="436" cy="128" r="12" fill="#FFD400" stroke="#333"/>
<text class="b" x="530" y="125">B 항원</text><text class="s" x="530" y="144">끝에 Gal(동그라미)이 붙음</text>
<circle cx="470" cy="206" r="12" fill="#FFD400" stroke="#333"/><polygon points="496,196 508,218 484,218" fill="#ED1C24" stroke="#333"/>
<text class="b" x="530" y="203">H 항원 그대로</text><text class="s" x="530" y="222">O형: 아무것도 붙지 않음</text>
</svg>'''

manual = {
    "id": "abo",
    "no": 5,
    "title": "ABO 혈액형의 분자적 정체",
    "question": "O형 유전자는 DNA의 무엇이 달라서 효소를 만들지 못할까?",
    "meta": {
        "duration": "50분 × 2차시",
        "level": 2,
        "account": "필요 없음",
        "prep": ["PC·태블릿(크롬 권장)", "인터넷", "활동지 또는 노트"]
    },
    "use": [
        {"t": "분자 혈액형 검사", "d": "혈청 검사로 판정이 애매한 약한 A·B형이나 최근 수혈받은 환자는 ABO 유전자 서열을 읽어 혈액형을 확정합니다."},
        {"t": "개인 유전체 분석", "d": "유전자 검사 서비스는 rs8176719(c.261delG) 같은 SNP 몇 개만 보고 혈액형을 추정합니다."},
        {"t": "질병 연구", "d": "ABO 유전자형과 혈전(정맥 혈전증) 위험, 혈액 응고 인자 수치 사이의 관련성이 연구되고 있습니다."},
        {"t": "어떤 혈액형에도 맞는 혈액", "d": "효소로 A·B 항원 끝의 당을 잘라 내 O형처럼 만드는 연구가 진행 중입니다. 오늘 배울 ‘끝에 붙는 당’이 바로 그 표적입니다."},
        {"t": "진화 연구", "d": "ABO 다형성은 사람뿐 아니라 다른 영장류에도 있어 오래된 자연선택의 흔적으로 연구됩니다."}
    ],
    "learn": [
        "A·B·O 복대립유전자가 실제로는 <b>DNA 1,065글자 중 몇 글자</b>의 차이라는 것",
        "염기 <b>1개 결실 → 틀이동 → 조기 종결</b>이 O형(효소 없음)을 만든다는 것",
        "B의 염기 치환 7개 중 <b>아미노산을 바꾸는 것은 4개뿐</b>(침묵 돌연변이와 비교)",
        "아미노산 4개 중 <b>266·268번 두 개</b>가 효소 주머니 크기를 바꿔 붙일 당을 고른다는 것 (구조 → 기능)",
        "NCBI · Clustal Omega · ExPASy · RCSB PDB 네 가지 도구의 기본 사용법"
    ],
    "concept": {
        "title": "먼저 알고 가기",
        "html": "<p>적혈구 표면에는 짧은 당 사슬이 붙어 있습니다. 모든 사람에게 있는 기본 사슬을 <b>H 항원</b>이라고 합니다. ABO 유전자가 만드는 효소(당 전이효소)는 이 H 항원 끝에 당 하나를 더 붙입니다.</p><p><b>A형 효소</b>는 GalNAc(N-아세틸갈락토사민)를, <b>B형 효소</b>는 Gal(갈락토스)을 붙입니다. <b>O 대립유전자</b>는 효소를 만들지 못해 H 항원이 그대로 남습니다. 그림의 당 기호는 국제 표준(SNFG)을 따랐습니다.</p><p>그런데 그 <b>H 항원 자체를 만드는 유전자는 ABO가 아닙니다.</b> 9번 염색체의 ABO와는 따로, 19번 염색체의 <b>FUT1</b>(H 유전자)이 만든 효소가 당 사슬 끝에 푸코스(Fuc, 빨간 세모)를 붙여 H 항원을 완성합니다. 즉 받침대(H 항원)를 만드는 유전자와 그 위에 장식(A·B 항원)을 붙이는 유전자가 서로 다릅니다. 이 받침대가 없으면 ABO 유전자가 멀쩡해도 A·B 항원이 생기지 않습니다 — 2차시 마지막 단계에서 그런 사람을 만납니다.</p>",
        "figure": FIG
    },
    "parts": [
        {
            "title": "1차시 · 유전자를 찾고 세 대립유전자를 나란히 놓기",
            "short": "1차시",
            "time": "50분",
            "steps": [
                {
                    "id": "intro",
                    "title": "오늘의 질문 세우기",
                    "time": "5분",
                    "goal": "혈액형 유전을 효소의 관점에서 다시 보고, O형의 비밀을 질문으로 만든다.",
                    "sim": {"id": "abo-genotype", "title": "물려받은 대립유전자로 혈액형 정하기", "hint": "위 두 줄은 ABO 유전자, 아래 두 줄은 H 유전자(FUT1)입니다. 버튼을 바꾸면 적혈구 그림과 혈액형 판정이 바로 달라집니다. 왼쪽 아래 ‘당 사슬 하나를 크게 본 모습’에서 받침대·푸코스·끝에 붙는 당이 각각 무엇인지 확인하세요."},
                    "demo": "수업 모드 첫 화면의 시뮬레이터로 AO → OO를 바꿔 보여 주며 ‘O는 무엇이 빠져서 효소가 없을까?’를 칠판에 씁니다.",
                    "do": [
                        "아래 시뮬레이터의 <b>왼쪽 아래 ‘당 사슬 하나를 크게 본 모습’</b>을 먼저 봅니다. 아래에서부터 <b>적혈구 막 → 받침대 → 푸코스 → 끝에 붙는 당</b> 순서로 쌓여 있습니다.",
                        "위쪽 <b>ABO 유전자</b> 줄에서 엄마 <span class=\"ui\">A</span>, 아빠 <span class=\"ui\">O</span>를 고릅니다. 적혈구 그림 가운데에 쓰인 <b>혈액형 판정</b>을 읽습니다.",
                        "아빠를 <span class=\"ui\">B</span>로 바꿔 봅니다. 혈액형과 당 사슬 그림이 어떻게 달라지는지 봅니다.",
                        "엄마·아빠를 모두 <span class=\"ui\">O</span>로 바꿉니다. 끝에 붙는 당은 사라지고 <b>받침대와 푸코스는 그대로</b>인 것을 확인합니다. 바로 그 상태가 H 항원입니다.",
                        "이제 아래쪽 <b>H 유전자 FUT1</b> 줄에서 엄마·아빠를 모두 <span class=\"ui\">h (고장)</span>으로 바꿉니다. ABO는 A와 B로 두세요.",
                        "혈액형 판정이 어떻게 바뀌는지 읽고, 당 사슬에서 무엇이 더 사라졌는지 적습니다.",
                        "‘O 대립유전자의 DNA는 A와 무엇이 다를까?’를 노트 맨 위에 적습니다."
                    ],
                    "see": "엄마·아빠 모두 O면 끝에 아무것도 붙지 않은 <b>H 항원</b> 상태가 됩니다. H 유전자를 둘 다 고장(hh)내면 푸코스까지 사라져 <b>봄베이 O형</b>으로 판정됩니다. ABO 유전자형이 AB인데도 그렇습니다.",
                    "record": [
                        {"q": "AO인 사람의 혈액형과 적혈구 표면 항원은?", "a": "A형. A 항원이 생기고 일부 H 항원이 남습니다. O 대립유전자는 효소를 만들지 않기 때문입니다."},
                        {"q": "O가 ‘열성’처럼 보이는 이유를 효소로 설명하면?", "a": "O는 일하는 효소를 만들지 못하므로, 다른 대립유전자(A나 B)의 효소만 작용하기 때문입니다."},
                        {"q": "‘받침대’와 ‘H 항원’은 어떻게 다른가요?", "a": "받침대는 모든 사람에게 있는 기본 당 사슬이고, 그 위에 <b>푸코스</b>(빨간 세모)가 붙어야 비로소 H 항원이 됩니다. A·B 항원은 그 H 항원 위에 당이 하나 더 붙은 것입니다."},
                        {"q": "ABO 유전자형이 AB인데 hh이면 왜 O형으로 판정되나요?", "a": "A·B 효소는 정상이지만 당을 붙일 발판(H 항원)이 없기 때문입니다. 이것이 봄베이 O형이고, 2차시 STEP 09에서 그 유전자를 직접 찾아봅니다."}
                    ]
                },
                {
                    "id": "gene",
                    "title": "NCBI Gene에서 ABO 유전자 찾기",
                    "time": "8분",
                    "goal": "ABO 유전자가 어느 염색체 어디에 있는지, 무엇을 만드는지 확인한다.",
                    "link": {"label": "NCBI Gene 열기", "url": "https://www.ncbi.nlm.nih.gov/gene/"},
                    "demo": "검색 결과에서 생물 이름(Homo sapiens)을 꼭 확인하는 습관을 강조합니다. 다른 동물의 ABO도 함께 나옵니다.",
                    "do": [
                        "<span class=\"ui\">NCBI Gene 열기</span> 버튼을 눌러 새 탭에서 엽니다.",
                        "검색창에 <kbd>ABO human</kbd>을 입력하고 <span class=\"ui\">Search</span>를 누릅니다.",
                        "결과 목록에서 Name이 <b>ABO</b>, 생물이 <b>Homo sapiens (human)</b>, ID가 <b>28</b>인 줄의 파란 글씨 <b>ABO</b>를 누릅니다.",
                        "맨 위 <b>Summary</b> 상자에서 <b>Official Full Name</b>과 <b>Location</b>을 찾습니다.",
                        "아래로 내려 <b>Genomic context</b>에서 <b>Exon count</b>(엑손 수)를 찾습니다."
                    ],
                    "see": "페이지 제목이 <b>ABO ABO, alpha 1-3-N-acetylgalactosaminyltransferase and alpha 1-3-galactosyltransferase [Homo sapiens (human)]</b>이고 Gene ID가 <b>28</b>이면 맞게 찾은 것입니다.",
                    "trouble": [
                        "결과가 너무 많으면 검색창에 <kbd>ABO[sym] AND human[orgn]</kbd>을 입력하세요.",
                        "그래도 안 되면 주소창에 <kbd>ncbi.nlm.nih.gov/gene/28</kbd>을 입력하면 바로 열립니다.",
                        "화면이 영어라 어려우면 단어 하나씩만 찾으면 됩니다: Location(위치), Exon count(엑손 수)."
                    ],
                    "record": [
                        {"q": "ABO 유전자는 몇 번 염색체의 어디에 있나요?", "a": "9번 염색체 긴 팔의 9q34.2 위치입니다."},
                        {"q": "엑손은 몇 개인가요?", "a": "7개입니다."},
                        {"q": "공식 이름(Official Full Name)에 효소 이름이 두 개 들어 있는 이유는?", "a": "한 유전자가 대립유전자에 따라 A형 효소(α1-3-N-아세틸갈락토사민 전이효소) 또는 B형 효소(α1-3-갈락토스 전이효소)를 만들기 때문입니다."}
                    ]
                },
                {
                    "id": "refseq",
                    "title": "기준 서열 NM_020469에서 단백질 암호화 부분(CDS) 확인하기",
                    "time": "10분",
                    "goal": "mRNA 기준 서열에서 단백질을 만드는 구간을 찾고 FASTA 형식으로 받아 본다.",
                    "link": {"label": "NM_020469 열기", "url": "https://www.ncbi.nlm.nih.gov/nuccore/NM_020469"},
                    "demo": "GenBank 화면은 학생들이 처음 보면 겁을 먹습니다. 위에서부터 DEFINITION → FEATURES의 CDS → ORIGIN 세 군데만 짚어 줍니다.",
                    "do": [
                        "<span class=\"ui\">NM_020469 열기</span>를 누릅니다. (Gene 페이지 아래쪽 <b>NCBI Reference Sequences (RefSeq)</b> 칸에서 NM_020469를 눌러도 됩니다.)",
                        "맨 위 <b>DEFINITION</b> 줄 끝에서 <b>transcript variant A1.01</b>을 찾습니다. 이 서열이 <b>A 대립유전자</b>입니다.",
                        "<b>FEATURES</b> 아래에서 <b>CDS</b> 줄을 찾아 숫자 <b>13..1077</b>을 확인합니다. 이 구간이 단백질을 만드는 부분입니다.",
                        "CDS 아래 <b>/translation=\"MAEVLRTLAG…\"</b>을 찾습니다. NCBI가 미리 번역해 둔 단백질 서열입니다.",
                        "(선택) 오른쪽 위 <span class=\"ui\">Send to</span> → <span class=\"ui\">Coding Sequences</span> → Format <span class=\"ui\">FASTA Nucleotide</span> → <span class=\"ui\">Create File</span>로 CDS만 내려받아 메모장으로 열어 봅니다."
                    ],
                    "see": "CDS 길이 = 1077 − 13 + 1 = <b>1,065염기</b> = 355코돈입니다. 마지막 코돈은 종결 코돈(TGA)이므로 단백질은 <b>354개 아미노산</b>입니다.",
                    "trouble": [
                        "<b>Send to</b> 메뉴가 안 보이면 브라우저 창을 넓히세요. 화면이 좁으면 메뉴가 숨습니다.",
                        "학교 PC에서 파일 저장이 막혀 있으면 다음 단계의 ‘교사 제공 서열’ 복사 버튼을 쓰면 됩니다.",
                        "버전 번호(NM_020469.4)는 시간이 지나면 바뀔 수 있습니다. 숫자 뒤 버전이 달라도 괜찮습니다."
                    ],
                    "record": [
                        {"q": "CDS는 몇 염기이고, 단백질은 아미노산 몇 개인가요?", "a": "1,065염기, 354개입니다."},
                        {"q": "1065 ÷ 3 = 355인데 왜 아미노산은 354개인가요?", "a": "마지막 코돈 TGA는 종결 코돈이라 아미노산을 지정하지 않기 때문입니다."}
                    ]
                },
                {
                    "id": "alleles",
                    "title": "A·B·O 세 대립유전자 서열 준비하기",
                    "time": "5분",
                    "goal": "비교에 쓸 세 서열을 FASTA 형식으로 준비한다.",
                    "intro": "국제수혈학회(ISBT)는 B형과 O형 대립유전자를 ‘A1 서열과 어디가 다른지’로 정의합니다. 아래 서열은 NM_020469.4의 CDS(A1)에 국제 표준 차이를 그대로 적용한 수업용 서열입니다. B: 치환 7곳 · O: 결실 1곳.",
                    "demo": "어디가 다른지는 아직 알려 주지 않습니다. 다음 단계 정렬에서 학생이 직접 찾게 합니다.",
                    "do": [
                        "아래 <span class=\"ui\">세 서열 한꺼번에</span> 상자의 <span class=\"ui\">복사</span>를 누릅니다.",
                        "메모장(또는 노트 앱)에 붙여 넣고 <b>&gt;</b>로 시작하는 줄이 3개인지 확인합니다.",
                        "<b>&gt;</b> 줄은 서열의 이름표입니다. 그 아래 줄이 실제 염기 서열입니다."
                    ],
                    "copy": [
                        {"label": "세 서열 한꺼번에 (정렬용)", "note": "Clustal Omega에 그대로 붙여 넣으세요", "text": FA_A + "\n" + FA_B + "\n" + FA_O},
                        {"label": "A1 대립유전자 (ABO*A1.01)", "note": "NM_020469.4 CDS 13..1077", "text": FA_A},
                        {"label": "B 대립유전자 (ABO*B.01)", "note": "A1과 7곳 다름", "text": FA_B},
                        {"label": "O 대립유전자 (ABO*O.01.01)", "note": "A1과 1곳 다름", "text": FA_O}
                    ],
                    "see": "메모장에 <b>&gt;ABO_A1</b>, <b>&gt;ABO_B</b>, <b>&gt;ABO_O</b> 세 이름표가 보이면 준비 끝입니다.",
                    "record": [
                        {"q": "(도전) dbSNP에서 <kbd>rs8176719</kbd>를 검색해 보세요. 이 변이는 무엇이고 얼마나 흔한가요?", "a": "O 대립유전자를 만드는 c.261delG(G 1개 결실)입니다. 집단마다 다르지만 대체로 절반 안팎으로 매우 흔합니다(O형이 흔한 이유). dbSNP는 유전체 기준(+가닥)으로 표기하는데 ABO 유전자는 반대 가닥에 있어서, G 대신 C로 보일 수 있습니다."}
                    ]
                },
                {
                    "id": "align",
                    "title": "Clustal Omega로 세 서열 나란히 놓기(정렬)",
                    "time": "15분",
                    "goal": "정렬 결과에서 A·B·O가 서로 다른 자리를 찾는다.",
                    "link": {"label": "Clustal Omega 열기", "url": "https://www.ebi.ac.uk/jdispatcher/msa/clustalo"},
                    "video": {"name": "abo-clustal", "title": "Clustal Omega 정렬, 처음부터 끝까지", "note": "실제로 세 서열을 넣고 정렬한 화면입니다. 결과가 나오기까지 30초쯤 걸리는 것까지 그대로 담았습니다."},
                    "demo": "Submit 후 결과가 나오기까지 수십 초 걸립니다. 그 사이에 아래 시뮬레이터로 기호(*)와 줄 번호 읽는 법을 먼저 보여 주세요.",
                    "do": [
                        "<span class=\"ui\">Clustal Omega 열기</span>를 누릅니다.",
                        "<b>STEP 1</b>의 sequence type에서 <span class=\"ui\">DNA</span>를 고릅니다.",
                        "큰 입력창에 앞 단계에서 복사한 <b>세 서열</b>을 붙여 넣습니다(Ctrl+V).",
                        "다른 설정은 그대로 두고 맨 아래 <span class=\"ui\">Submit</span>을 누릅니다.",
                        "결과 페이지가 열리면 <span class=\"ui\">Alignments</span> 탭을 봅니다. 한 줄은 60글자이고, 오른쪽 숫자는 거기까지의 글자 수입니다.",
                        "각 묶음 맨 아래 줄의 <b>*</b>는 세 서열이 모두 같은 자리, <b>빈칸</b>은 다른 자리입니다. 빈칸을 모두 찾아 위치를 적습니다.",
                        "O 서열에서 <b>-</b>(빈칸, gap)를 찾습니다.",
                        "(선택) <span class=\"ui\">Result Summary</span> 탭의 <b>Percent Identity Matrix</b>에서 서열끼리 몇 % 같은지 확인합니다."
                    ],
                    "see": "O 줄의 <b>5번째 묶음</b>(241~300번 염기)에 <b>-</b>가 하나 있고, A와 B 사이에는 빈칸 표시가 <b>7곳</b> 있습니다.",
                    "sim": {"id": "abo-align", "title": "정렬 결과 읽기 연습", "hint": "Clustal Omega 결과와 같은 배치입니다. 다른 글자를 눌러 위치(c.번호), 코돈, 아미노산 변화를 확인하세요. 실제 사이트 결과를 기다리는 동안 써도 좋습니다."},
                    "trouble": [
                        "‘Invalid sequence’ 오류가 나면 <b>&gt;</b> 이름표 줄이 빠지지 않았는지 확인하세요.",
                        "결과 서열의 순서가 입력과 다를 수 있습니다. 줄 맨 앞 이름(ABO_A1, ABO_B, ABO_O)으로 구분하세요.",
                        "사이트가 느리면 시뮬레이터로 먼저 진행하고 결과는 나중에 확인해도 됩니다."
                    ],
                    "record": [
                        {"q": "O 서열의 ‘-’는 몇 번째 염기 자리인가요?", "a": "261번째(5번째 묶음의 21번째 칸)입니다. A와 B에는 이 자리에 G가 있습니다."},
                        {"q": "A와 B는 몇 군데가 다른가요? 위치를 적어 보세요.", "a": "7군데: 297, 526, 657, 703, 796, 803, 930번 염기."},
                        {"q": "Percent Identity Matrix에서 A1과 O는 몇 %인가요? 이 숫자가 이상한 이유는?", "a": "100%에 가깝게(빈칸은 계산에서 빠지므로 100%로) 나옵니다. 거의 똑같은데도 O는 효소를 만들지 못합니다. 염기 1개 결실의 결과는 다음 차시에 번역으로 확인합니다."}
                    ]
                }
            ]
        },
        {
            "title": "2차시 · 번역하고 3D 구조에서 확인하기",
            "short": "2차시",
            "time": "50분",
            "steps": [
                {
                    "id": "translate",
                    "title": "ExPASy Translate로 A와 O를 번역해 비교하기",
                    "time": "15분",
                    "goal": "염기 1개 결실이 단백질에 어떤 일을 일으키는지 번역으로 확인한다.",
                    "link": {"label": "ExPASy Translate 열기", "url": "https://web.expasy.org/translate/"},
                    "video": {"name": "abo-expasy", "title": "A1과 O를 차례로 번역하는 화면", "note": "같은 입력창에 A1을 넣어 번역한 뒤, 바로 O로 바꿔 번역합니다."},
                    "demo": "ExPASy 화면에서 빨간 부분(ORF)을 가리키며 ‘A는 끝까지 길게, O는 중간에 끊긴다’를 먼저 보여 주고, 시뮬레이터로 왜 끊기는지 설명합니다.",
                    "do": [
                        "<span class=\"ui\">ExPASy Translate 열기</span>를 누릅니다.",
                        "아래 <span class=\"ui\">A1 염기만</span>의 <span class=\"ui\">복사</span>를 눌러 입력창에 붙여 넣습니다.",
                        "<b>Output format</b>이 <span class=\"ui\">Compact: M, -, no spaces</span>에 찍혀 있는지 확인합니다(기본값). 종결 코돈이 <b>-</b>로 표시됩니다.",
                        "<b>Genetic codes</b>는 <span class=\"ui\">Standard, only A,C,G,T</span> 그대로 둡니다.",
                        "<span class=\"ui\">TRANSLATE!</span>를 누릅니다.",
                        "결과에서 <b>5'3' Frame 1</b>을 봅니다. 빨간색으로 칠해진 부분이 M(시작)부터 종결(-)까지의 ORF입니다.",
                        "결과를 확인했으면 <b>같은 입력창</b>의 내용을 지우고 <span class=\"ui\">O 염기만</span>을 붙여 넣은 뒤 다시 <span class=\"ui\">TRANSLATE!</span>를 누릅니다.",
                        "두 결과의 Frame 1을 비교합니다. 아래 시뮬레이터에서 같은 일을 직접 일으켜 봅니다."
                    ],
                    "copy": [
                        {"label": "A1 염기만 (ExPASy용)", "note": "이름표 줄 없이 염기만", "text": A},
                        {"label": "O 염기만 (ExPASy용)", "note": "이름표 줄 없이 염기만", "text": O}
                    ],
                    "see": "A1: Frame 1 전체가 하나의 긴 빨간 ORF이고 맨 끝에 <b>-</b>가 있습니다. O: 앞부분은 A1과 같다가 <b>88번째</b>부터 달라지고 <b>118번째</b> 자리에서 <b>-</b>(종결)가 나옵니다.",
                    "sim": {"id": "abo-frameshift", "title": "틀이동 시뮬레이터", "hint": "‘O형 만들기’를 누르거나 염기를 직접 눌러 지워 보세요. 3개를 지울 때와 1개를 지울 때를 비교하면 틀이동이 무엇인지 보입니다.", "opts": {"from": 80, "to": 125}},
                    "trouble": [
                        "결과가 6개(Frame 1~3, 역방향 1~3) 나와서 헷갈리면 <b>5'3' Frame 1</b>만 보면 됩니다. CDS가 ATG부터 시작하기 때문입니다.",
                        "<b>&gt;</b> 이름표 줄을 같이 붙여 넣으면 이상한 글자가 번역됩니다. ‘염기만’ 복사 버튼을 쓰세요.",
                        "아미노산 수를 세기 어려우면 시뮬레이터의 ‘단백질 길이’ 숫자로 확인하세요."
                    ],
                    "record": [
                        {"q": "O 단백질은 아미노산 몇 개에서 멈추나요?", "a": "117개입니다. 118번째 코돈이 TAA(종결)로 읽힙니다."},
                        {"q": "몇 번째 아미노산부터 A1과 달라지나요?", "a": "88번째부터입니다(Thr → Pro). 87번째 코돈의 셋째 자리(c.261) G가 빠져서 그다음 코돈부터 읽는 틀이 한 칸 밀립니다."},
                        {"q": "같은 자리에서 염기 3개를 지우면 어떻게 되나요?", "a": "읽는 틀이 유지됩니다. 아미노산 1개가 빠질 뿐 나머지는 정상과 같아 353개 길이의 단백질이 됩니다."},
                        {"q": "O 대립유전자가 효소를 만들지 못하는 이유를 한 문장으로 쓰세요.", "a": "261번 G 하나가 빠져 읽는 틀이 밀리고(틀이동) 곧 종결 코돈이 나와서, 활성 부위가 없는 117개짜리 짧은 단백질만 만들어지기 때문입니다."}
                    ]
                },
                {
                    "id": "protein",
                    "title": "A형 효소와 B형 효소의 아미노산 비교하기",
                    "time": "10분",
                    "goal": "염기 7곳이 다른데 아미노산은 몇 곳이 다른지 확인한다.",
                    "link": {"label": "Clustal Omega 다시 열기", "url": "https://www.ebi.ac.uk/jdispatcher/msa/clustalo"},
                    "demo": "‘염기 7개 차이 = 아미노산 7개 차이’라고 예상하게 한 뒤 결과로 반전을 보여 주면 침묵 돌연변이가 오래 기억에 남습니다.",
                    "do": [
                        "아래 <span class=\"ui\">두 단백질 한꺼번에</span>를 복사합니다. (직접 해 보고 싶으면 ExPASy로 B를 번역해도 됩니다.)",
                        "Clustal Omega를 다시 열고 sequence type을 <span class=\"ui\">PROTEIN</span>으로 고릅니다.",
                        "두 서열을 붙여 넣고 <span class=\"ui\">Submit</span>을 누릅니다.",
                        "<span class=\"ui\">Alignments</span> 탭에서 맨 아래 줄에 <b>*</b>가 없는 자리를 찾습니다(<b>.</b> 또는 <b>:</b> 또는 빈칸).",
                        "각 차이의 번호를 셉니다. 한 줄은 60글자이므로 <b>(줄 번호 − 1) × 60 + 칸 번호</b>입니다."
                    ],
                    "copy": [
                        {"label": "두 단백질 한꺼번에 (정렬용)", "note": "A1이 만드는 GTA와 B가 만드는 GTB", "text": FP_A + "\n" + FP_B}
                    ],
                    "see": "다른 자리는 정확히 <b>4곳</b>: 176번 R→G, 235번 G→S, 266번 L→M, 268번 G→A.",
                    "trouble": [
                        "기호가 헷갈리면: <b>*</b> 같음, <b>:</b> 성질이 매우 비슷한 아미노산, <b>.</b> 조금 비슷한 아미노산, 빈칸 = 다름.",
                        "번호 세기가 어려우면 1차시 시뮬레이터에서 c.526, c.703, c.796, c.803을 눌러 보세요. 코돈 번호가 아미노산 번호입니다."
                    ],
                    "record": [
                        {"q": "A형 효소와 B형 효소가 다른 아미노산 4곳을 쓰세요.", "a": "Arg176Gly, Gly235Ser, Leu266Met, Gly268Ala."},
                        {"q": "염기는 7곳이 다른데 아미노산은 4곳만 다른 이유는?", "a": "297·657·930번 염기 치환은 코돈이 바뀌어도 같은 아미노산을 지정하는 침묵 돌연변이이기 때문입니다(유전 암호의 중복성). 예: ACA→ACG 모두 트레오닌."}
                    ]
                },
                {
                    "id": "structure",
                    "title": "3D 구조에서 ‘당을 고르는 자리’ 찾기",
                    "time": "15분",
                    "goal": "아미노산 4곳 중 어느 것이 효소의 활성 부위에 있는지 구조로 확인한다.",
                    "link": {"label": "RCSB PDB 1LZI 열기", "url": "https://www.rcsb.org/structure/1LZI"},
                    "video": {"name": "abo-pdb", "title": "1LZI 구조를 열고 Mol*로 돌려 보기", "note": "3D View 탭을 눌러 뷰어가 뜨고 구조를 회전시키는 과정입니다."},
                    "demo": "Mol*가 학교 PC에서 무겁다면 이 단계는 아래 시뮬레이터의 3D 화면으로 대신해도 됩니다. 같은 구조(1LZI)입니다.",
                    "do": [
                        "<span class=\"ui\">RCSB PDB 1LZI 열기</span>를 누릅니다. 제목이 <b>Glycosyltransferase A + UDP + H antigen acceptor</b>인지 확인합니다(A형 효소, 2002년 결정 구조).",
                        "왼쪽 구조 그림 바로 아래의 <span class=\"ui\">3D View</span> → <span class=\"ui\">Structure</span>를 누르면 Mol* 뷰어가 열립니다.",
                        "마우스로 돌려 봅니다: 왼쪽 드래그 = 회전, 휠 = 확대, 오른쪽 드래그 = 이동.",
                        "화면 위쪽 서열 막대에서 <b>266</b>번 위치의 <b>L</b>을 누릅니다. 그 아미노산과 주변이 막대 모양으로 확대되어 보입니다.",
                        "같은 방법으로 <b>268</b>(G), <b>235</b>(G), <b>176</b>(R)을 차례로 눌러 위치를 비교합니다.",
                        "막대 모양 리간드 <b>UDP</b>(당을 운반하는 분자)와 각 아미노산이 얼마나 가까운지 봅니다.",
                        "아래 시뮬레이터에서 266·268번을 B형 아미노산으로 바꿔 주머니가 어떻게 변하는지 확인합니다."
                    ],
                    "see": "266·268번은 UDP 바로 옆, 기증자 당이 들어갈 자리를 둘러싸고 있습니다. 235번은 H 항원(받개) 쪽에, 176번은 비교적 떨어져 있습니다.",
                    "sim": {"id": "abo-pocket", "title": "활성 부위 스위치 + 실제 3D 구조", "hint": "위: 266·268번을 바꾸면 주머니 크기와 들어가는 당이 달라집니다(모식도). 아래: 실제 A형 효소 구조(1LZI)에서 네 아미노산의 위치를 직접 돌려 보세요.", "opts": {"structure": "data/structures/1LZI_GTA.txt"}},
                    "trouble": [
                        "서열 막대가 안 보이면 Mol* 오른쪽 위의 화면 설정에서 Sequence를 켜거나, 창을 넓혀 보세요.",
                        "177~195번은 구조에 없습니다(결정에서 위치가 정해지지 않은 유연한 고리). 176번 바로 뒤가 비어 있어도 정상입니다.",
                        "Mol*가 멈추거나 느리면 시뮬레이터의 3D 화면을 쓰세요."
                    ],
                    "record": [
                        {"q": "네 아미노산 중 UDP(기증자 당 자리)에 가장 가까운 두 개는?", "a": "266번과 268번입니다. 논문(Patenaude 외, 2002)에 따르면 네 자리 중 기질에 직접 닿는 위치는 이 두 곳뿐입니다."},
                        {"q": "266·268번이 B형 아미노산(Met·Ala)이면 왜 GalNAc를 붙이지 못하나요?", "a": "Met와 Ala의 곁사슬이 Leu·Gly보다 커서 주머니가 좁아지고, GalNAc의 N-아세틸기가 들어갈 공간이 없어지기 때문입니다. 그래서 N-아세틸기가 없는 Gal만 붙여 B 항원을 만듭니다."}
                    ]
                },
                {
                    "id": "fut1",
                    "title": "H 유전자(FUT1): 혈액형의 숨은 조건",
                    "time": "10분",
                    "goal": "A·B 항원이 붙을 받침대를 만드는 다른 유전자를 찾고, ABO 유전자형만으로 혈액형이 정해지지 않는 경우를 설명한다.",
                    "intro": "지금까지는 ABO 유전자만 봤습니다. 그런데 ABO 효소가 당을 붙이려면 <b>붙일 자리(H 항원)</b>가 먼저 있어야 합니다. 그 H 항원을 만드는 유전자가 FUT1입니다.",
                    "link": {"label": "NCBI Gene 열기", "url": "https://www.ncbi.nlm.nih.gov/gene/"},
                    "demo": "1차시에서 ABO를 찾던 것과 똑같은 방법입니다. 염색체 번호가 다르다는 점만 짚어 주면 ‘독립적으로 유전된다’로 자연스럽게 이어집니다.",
                    "do": [
                        ui("NCBI Gene 열기") + "를 누르고 검색창에 " + kbd("FUT1 human") + "을 입력합니다.",
                        "결과에서 <b>FUT1</b>, <b>Homo sapiens</b>, Gene ID <b>2523</b>인 줄을 누릅니다.",
                        "<b>Official Full Name</b>과 <b>Location</b>을 적고, 1차시에 적어 둔 ABO의 위치(9q34.2)와 비교합니다.",
                        "Summary에서 이 유전자가 만드는 효소가 어떤 당을 붙이는지 찾습니다(fucose).",
                        "아래 시뮬레이터로 돌아가 H 항원(노란 동그라미 + 빨간 세모)이 없으면 A·B 항원이 어떻게 되는지 생각해 봅니다."
                    ],
                    "see": "FUT1의 공식 이름은 <b>fucosyltransferase 1 (H blood group)</b>, 위치는 <b>19q13.33</b>입니다. ABO(9번 염색체)와 <b>다른 염색체</b>에 있습니다.",
                    "trouble": [
                        "검색 결과가 많으면 주소창에 " + kbd("ncbi.nlm.nih.gov/gene/2523") + "을 입력하세요.",
                        "FUT2라는 비슷한 유전자도 나옵니다. FUT2는 침·점액의 분비형(Secretor)을 정하는 유전자로, 적혈구의 H 항원은 FUT1이 만듭니다."
                    ],
                    "record": [
                        {"q": "FUT1은 몇 번 염색체에 있나요? 이것이 왜 중요한가요?", "a": "19번 염색체(19q13.33)입니다. 9번 염색체의 ABO와 다른 염색체에 있으므로 두 유전자는 서로 독립적으로 유전됩니다."},
                        {"q": "FUT1이 양쪽 다 고장 난 사람(hh)은 ABO 유전자형이 AB여도 혈액형 검사에서 어떻게 나올까요?", "a": "H 항원이 없어 A·B 효소가 당을 붙일 자리가 없으므로 A·B 항원이 만들어지지 않습니다. 검사에서는 O형처럼 보입니다. 이것을 <b>봄베이 O형(Oh)</b>이라고 합니다."},
                        {"q": "봄베이 O형인 사람에게 보통의 O형 혈액을 수혈하면 안 되는 이유는?", "a": "보통 O형 적혈구에는 H 항원이 있는데, 봄베이 O형인 사람은 H 항원이 없어 항-H 항체를 가지고 있습니다. 그래서 수혈받은 적혈구를 공격합니다. 봄베이 O형끼리만 수혈이 가능합니다."},
                        {"q": "부모가 각각 A형과 B형인데 자녀가 O형으로 판정됐습니다. 가능한 설명을 두 가지 쓰세요.", "a": "① 부모가 각각 AO, BO여서 자녀가 OO를 물려받은 평범한 경우 ② 자녀가 봄베이 O형(hh)이라 ABO 유전자형은 A나 B나 AB인데도 O형으로 보이는 경우."}
                    ]
                }
            ]
        }
    ],
    "wrapup": {
        "table": {
            "head": ["대립유전자", "DNA 차이 (A1 기준)", "단백질", "효소 활동", "적혈구 항원"],
            "rows": [
                ["A1", "기준", "354개 (Leu266·Gly268)", "GalNAc를 붙임", "A 항원"],
                ["B", "치환 7곳 (아미노산 4곳)", "354개 (Met266·Ala268)", "Gal을 붙임", "B 항원"],
                ["O", "c.261delG (결실 1곳)", "117개에서 멈춤", "없음", "H 항원만"],
                ["봄베이 Oh<br><span class=\"note\">(ABO가 아니라 19번 염색체 FUT1이 고장)</span>", "FUT1 양쪽 모두 기능 상실", "H 항원을 못 만듦", "ABO 효소는 정상일 수 있음", "H 항원조차 없음 → O형으로 보임"]
            ]
        },
        "think": [
            {"q": "AB형 사람의 적혈구 표면에는 무엇이 있을까요?", "a": "A형 효소와 B형 효소가 모두 만들어져 A 항원과 B 항원이 함께 있습니다."},
            {"q": "혈액형을 정하는 데 유전자가 최소 두 개(ABO, FUT1) 필요합니다. 이런 관계를 유전학 용어로 무엇이라고 할까요?", "a": "한 유전자가 다른 유전자의 발현(표현형)을 가리는 <b>상위성(epistasis)</b>입니다. hh 유전자형이 ABO 유전자형을 가립니다."},
            {"q": "A2형은 A1 서열에서 c.1061delC가 있습니다. 결실인데도 A 항원을 (약하게) 만드는 이유를 추리해 보세요.", "a": "결실 위치가 단백질 맨 끝부분(354번 근처)이라 활성 부위는 이미 다 만들어진 뒤에 틀이동이 일어납니다. 그래서 효소는 만들어지지만 끝이 달라져 활성이 약해집니다. 위치가 중요합니다!"}
        ],
        "next": "더 해 보기: 침팬지·고릴라의 ABO 서열을 NCBI에서 찾아 사람 A·B와 정렬해 보세요(#08 분자 계통수와 연결). 266·268번이 어떤 아미노산인지 보면 그 동물이 어떤 혈액형을 가질 수 있는지 예측할 수 있습니다."
    },
    "teacher": {
        "timeline": [
            {"part": "1차시 (50분)", "rows": [
                ["0–5분", "도입: 혈액형 판정 시뮬레이터로 AO·OO 비교, 오늘의 질문"],
                ["5–13분", "STEP 02 NCBI Gene 검색 (시연 → 따라하기)"],
                ["13–23분", "STEP 03 GenBank 화면 읽기: DEFINITION, CDS, translation"],
                ["23–28분", "STEP 04 세 서열 준비 (복사 버튼)"],
                ["28–45분", "STEP 05 Clustal Omega 정렬. 결과 대기 중 시뮬레이터로 기호 읽기"],
                ["45–50분", "기록 확인: 261번 gap, A–B 7곳. 다음 차시 예고 ‘100% 같은데 왜 효소가 없을까?’"]
            ]},
            {"part": "2차시 (50분)", "rows": [
                ["0–15분", "STEP 06 ExPASy 번역 + 틀이동 시뮬레이터 (1개 vs 3개 지우기)"],
                ["15–25분", "STEP 07 단백질 정렬: 염기 7곳 vs 아미노산 4곳, 침묵 돌연변이"],
                ["25–38분", "STEP 08 1LZI 구조, 266·268번 위치, 주머니 스위치"],
                ["38–48분", "STEP 09 FUT1과 봄베이 O형 (상위성)"],
                ["48–50분", "정리 표 완성, 생각해 보기는 과제로"]
            ]}
        ],
        "pitfalls": [
            "Clustal Omega에 FASTA 이름표(&gt; 줄) 없이 붙여 넣어 오류가 나는 경우가 가장 많습니다. ‘세 서열 한꺼번에’ 복사 버튼을 쓰게 하세요.",
            "ExPASy에는 반대로 이름표 없이 염기만 넣어야 깔끔합니다(‘염기만’ 버튼).",
            "Clustal 결과 순서가 입력 순서와 달라 A와 B를 혼동합니다. 이름을 보고 읽도록 안내하세요.",
            "학교 PC 그래픽 성능이 낮으면 Mol*가 느립니다. 시뮬레이터 3D 화면(같은 1LZI 구조)으로 대체 가능합니다.",
            "dbSNP는 유전체 +가닥 기준이라 c.261G가 C로 보입니다. ABO가 역방향 가닥에 있기 때문이라고 설명해 주세요."
        ],
        "assess": "활동지 핵심 4문항(261번 gap, O 단백질 117개, 아미노산 4곳, 266·268번 역할)과 ‘O 대립유전자가 효소를 만들지 못하는 이유를 DNA → mRNA → 단백질 → 기능 순서로 설명하기’ 서술 1문항.",
        "sources": [
            {"label": "NCBI Gene 28 (ABO)", "url": "https://www.ncbi.nlm.nih.gov/gene/28"},
            {"label": "NCBI RefSeq NM_020469.4", "url": "https://www.ncbi.nlm.nih.gov/nuccore/NM_020469", "note": "ABO transcript variant A1.01, MANE Select. CDS 13..1077"},
            {"label": "B·O 대립유전자 정의", "note": "ISBT 표준: ABO*B.01 = c.297A>G, c.526C>G, c.657C>T, c.703G>A, c.796C>A, c.803G>C, c.930G>A / ABO*O.01.01 = c.261delG"},
            {"label": "RCSB PDB 1LZI", "url": "https://www.rcsb.org/structure/1LZI", "note": "Patenaude et al. (2002) Nat Struct Biol 9:685–690"},
            {"label": "NCBI Gene 2523 (FUT1)", "url": "https://www.ncbi.nlm.nih.gov/gene/2523", "note": "fucosyltransferase 1 (H blood group), 19q13.33"},
            {"label": "dbSNP rs8176719", "url": "https://www.ncbi.nlm.nih.gov/snp/rs8176719", "note": "c.261delG"},
            {"label": "Clustal Omega (EMBL-EBI)", "url": "https://www.ebi.ac.uk/jdispatcher/msa/clustalo"},
            {"label": "ExPASy Translate (SIB)", "url": "https://web.expasy.org/translate/"}
        ]
    },
    "scripts": ["assets/sims/abo.js"],
    "data": {"A": A, "B": B, "O": O}
}

out = ROOT / 'data' / 'manuals' / 'abo.json'
out.write_text(json.dumps(manual, ensure_ascii=False, indent=1), encoding='utf-8')
print('wrote', out, out.stat().st_size, 'bytes')
