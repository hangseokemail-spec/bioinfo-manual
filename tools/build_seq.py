"""서열·유전자 분류 매뉴얼: #01 인슐린, #03 센트럴 도그마, #04 겸형적혈구, #08 분자 계통수"""
from mk import DATA, fasta, ui, kbd, save, set_ready

# ------------------------------------------------------------------ #01 insulin
H = DATA['ins']['NP_000198']; BOS = DATA['ins']['NP_776351']; PIG = DATA['ins']['NP_001103242']
H_al = H
BOS_al = 'MALWTRLAPLLALLALWAPAPARAFVNQHLCGSHLVEALYLVCGERGFFYTPKARREVEGPQVGALELAGGPGAG-----GLEGPPQKRGIVEQCCASVCSLYQLENYCN'
PIG_al = 'MALWTRLLPLLALLALWAPAPAQAFVNQHLCGSHLVEALYLVCGERGFFYTPKARREAENPQAGAVELGG--GLGGLQALALEGPPQKRGIVEQCCTSICSLYQLENYCN'
assert BOS_al.replace('-', '') == BOS and PIG_al.replace('-', '') == PIG and len(BOS_al) == len(PIG_al) == len(H) == 110
assert H[53] == 'T' and BOS_al[53] == 'A' and PIG_al[53] == 'A'          # B30
assert H[96] == 'T' and BOS_al[96] == 'A' and PIG_al[96] == 'T'          # A8
assert H[98] == 'I' and BOS_al[98] == 'V' and PIG_al[98] == 'I'          # A10
mature = [i for i in list(range(24, 54)) + list(range(89, 110)) if not (H[i] == BOS_al[i] == PIG_al[i])]
assert mature == [53, 96, 98], mature

INS_FIG = '''<svg viewBox="0 0 760 150" role="img" aria-label="프리프로인슐린 110개 아미노산의 구간: 신호 펩타이드 1-24, B사슬 25-54, C-펩타이드 57-87, A사슬 90-110">
<style>.l{font:600 13px sans-serif;fill:#fff}.s{font:12px monospace;fill:var(--muted)}.t{font:13px sans-serif;fill:var(--ink)}</style>
<rect x="20" y="30" width="155" height="40" rx="6" fill="#8a9690"/><text class="l" x="97" y="55" text-anchor="middle">신호 펩타이드</text>
<rect x="175" y="30" width="195" height="40" rx="0" fill="#1c6fd1"/><text class="l" x="272" y="55" text-anchor="middle">B사슬 (30개)</text>
<rect x="370" y="30" width="220" height="40" fill="#c9a227"/><text class="l" x="480" y="55" text-anchor="middle">C-펩타이드 (31개)</text>
<rect x="590" y="30" width="150" height="40" rx="6" fill="#2b8a3e"/><text class="l" x="665" y="55" text-anchor="middle">A사슬 (21개)</text>
<text class="s" x="20" y="88">1</text><text class="s" x="168" y="88">25</text><text class="s" x="348" y="88">54</text><text class="s" x="572" y="88">87·90</text><text class="s" x="718" y="88">110</text>
<text class="t" x="20" y="120">세포 안에서 신호 펩타이드와 C-펩타이드가 잘려 나가고, B사슬과 A사슬이 이황화 결합(S–S)으로 이어진 51개짜리 인슐린이 됩니다.</text>
</svg>'''

ins = {
    "id": "insulin", "no": 1,
    "title": "인슐린은 동물마다 얼마나 다를까?",
    "question": "돼지 인슐린으로 사람의 당뇨병을 치료할 수 있었던 이유는 서열에 있을까?",
    "meta": {"duration": "50분 × 1차시", "level": 1, "account": "필요 없음", "prep": ["PC·태블릿(크롬 권장)", "인터넷", "활동지 또는 노트"]},
    "use": [
        {"t": "당뇨병 치료의 역사", "d": "1920년대부터 수십 년 동안 소·돼지 췌장에서 뽑은 인슐린으로 당뇨병을 치료했습니다. 오늘 그 이유를 서열로 확인합니다."},
        {"t": "유전자 재조합 의약품", "d": "사람 인슐린 유전자를 대장균에 넣어 만든 인슐린(1982년 승인)은 최초의 재조합 의약품입니다."},
        {"t": "보존된 부분 = 중요한 부분", "d": "종이 달라도 변하지 않은 부분은 기능에 꼭 필요한 곳입니다. 신약 표적이나 백신 부위를 고를 때 쓰는 생각법입니다."}
    ],
    "learn": [
        "NCBI Protein에서 단백질 서열을 찾고 FASTA 형식을 읽는 법",
        "Clustal Omega로 여러 서열을 정렬하고 * : . 기호를 해석하는 법",
        "인슐린 전구체에서 <b>잘려 나가는 부분(C-펩타이드)</b>은 많이 다르고, <b>호르몬으로 일하는 부분(A·B사슬)</b>은 거의 같다는 것",
        "사람과 돼지 인슐린은 <b>51개 중 1개</b>, 소는 <b>3개</b>만 다르다는 것"
    ],
    "concept": {"title": "먼저 알고 가기", "html": "<p>인슐린 유전자는 처음에 <b>110개 아미노산</b>짜리 긴 단백질(프리프로인슐린)을 만듭니다. 이것이 잘리고 접혀서 <b>B사슬 30개 + A사슬 21개 = 51개</b>짜리 인슐린이 됩니다. 오늘은 세 동물의 110개 서열을 나란히 놓고 어느 구간이 같고 어느 구간이 다른지 찾습니다.</p>", "figure": INS_FIG},
    "parts": [{
        "title": "1차시 · 세 동물의 인슐린 나란히 놓기", "short": "1차시", "time": "50분",
        "steps": [
            {"id": "search", "title": "NCBI Protein에서 사람 인슐린 찾기", "time": "8분",
             "goal": "사람 인슐린 전구체 서열(NP_000198)을 찾고 길이와 구간을 확인한다.",
             "link": {"label": "NCBI Protein 열기", "url": "https://www.ncbi.nlm.nih.gov/protein/"},
             "demo": "검색 결과에 비슷한 이름이 많습니다. 이름 끝 대괄호 속 생물 이름과 ‘NP_’로 시작하는 기준 서열(RefSeq)을 고르는 습관을 보여 주세요.",
             "do": [ui("NCBI Protein 열기") + "를 누릅니다.",
                    "검색창에 " + kbd("insulin preproprotein homo sapiens") + "을 입력하고 " + ui("Search") + "를 누릅니다.",
                    "결과에서 <b>insulin preproprotein [Homo sapiens]</b>, 번호 <b>NP_000198</b>을 누릅니다.",
                    "맨 위 LOCUS 줄에서 길이 <b>110 aa</b>를 확인합니다.",
                    "FEATURES에서 " + kbd("sig_peptide") + "(신호 펩타이드)와 " + kbd("mat_peptide") + "(성숙 펩타이드) 줄의 숫자 범위를 찾아 노트에 적습니다.",
                    "페이지 위쪽 " + ui("FASTA") + " 링크를 눌러 서열만 보이는 화면도 확인합니다."],
             "see": "FASTA 화면 첫 줄이 <b>&gt;NP_000198.1 insulin preproprotein [Homo sapiens]</b>이고, 아래에 MALWMRLLPL…로 시작하는 서열이 보이면 성공입니다.",
             "trouble": ["결과가 너무 많으면 주소창에 " + kbd("ncbi.nlm.nih.gov/protein/NP_000198") + "을 입력하세요.",
                         "FEATURES의 영어가 어려우면 B chain, C peptide, A chain 세 단어만 찾으세요."],
             "record": [{"q": "사람 인슐린 전구체는 아미노산 몇 개인가요? B사슬과 A사슬은 몇 번부터 몇 번인가요?", "a": "110개. B사슬 25~54번, A사슬 90~110번(C-펩타이드 57~87번, 신호 펩타이드 1~24번)."}]},
            {"id": "seqs", "title": "소·돼지 인슐린 서열 준비하기", "time": "5분",
             "goal": "비교할 세 동물의 서열을 FASTA 형식으로 모은다.",
             "intro": "같은 방법으로 소(NP_776351, 105개)와 돼지(NP_001103242, 108개)를 찾을 수 있습니다. 시간을 아끼려면 아래 상자를 복사하세요.",
             "do": ["(선택) NCBI Protein에서 " + kbd("NP_776351") + "과 " + kbd("NP_001103242") + "를 검색해 FASTA를 직접 확인합니다.",
                    ui("세 동물 한꺼번에") + " 상자의 " + ui("복사") + "를 누릅니다.",
                    "메모장에 붙여 넣고 <b>&gt;</b> 줄이 3개인지 확인합니다."],
             "copy": [{"label": "세 동물 한꺼번에 (정렬용)", "note": "NCBI RefSeq 단백질 서열", "text": fasta('Human NP_000198.1', H) + '\n' + fasta('Cow NP_776351.2', BOS) + '\n' + fasta('Pig NP_001103242.1', PIG)}],
             "see": "세 서열의 길이가 110, 105, 108로 서로 다릅니다. 어디가 짧은지는 정렬하면 보입니다.",
             "record": [{"q": "세 동물의 서열 길이가 서로 다른데, 그래도 비교할 수 있을까요?", "a": "정렬 프로그램이 빈칸(-)을 넣어 비슷한 부분끼리 줄을 맞춰 주므로 비교할 수 있습니다."}]},
            {"id": "align", "title": "Clustal Omega로 정렬하기", "time": "12분",
             "goal": "세 서열을 정렬하고 같은 곳과 다른 곳을 기호로 읽는다.",
             "link": {"label": "Clustal Omega 열기", "url": "https://www.ebi.ac.uk/jdispatcher/msa/clustalo"},
             "demo": "결과를 기다리는 동안 아래 시뮬레이터로 기호 읽는 법을 먼저 보여 줍니다.",
             "do": [ui("Clustal Omega 열기") + "를 누릅니다.",
                    "sequence type에서 " + ui("PROTEIN") + "을 고릅니다.",
                    "입력창에 세 서열을 붙여 넣고 " + ui("Submit") + "을 누릅니다.",
                    "결과의 " + ui("Alignments") + " 탭을 봅니다.",
                    "맨 아래 기호 줄을 읽습니다: <b>*</b> 모두 같음, <b>:</b> 성질이 매우 비슷한 아미노산, <b>.</b> 조금 비슷함, 빈칸 = 다름.",
                    "빈칸(-)이 들어간 곳이 어느 구간인지 확인합니다."],
             "see": "소에는 5칸, 돼지에는 2칸의 빈칸(-)이 들어가며, 모두 <b>C-펩타이드 구간(57~87번)</b> 안에 있습니다.",
             "sim": {"id": "seq-align", "title": "인슐린 정렬 읽기 연습", "hint": "노란 칸은 호르몬으로 일하는 A·B사슬 안에서 다른 자리, 분홍 칸은 그 밖에서 다른 자리입니다. 글자를 눌러 보세요.",
                     "opts": {"type": "protein", "seqs": [{"name": "Human", "seq": H_al}, {"name": "Cow", "seq": BOS_al}, {"name": "Pig", "seq": PIG_al}],
                              "highlight": [54, 97, 99],
                              "notes": {"54": "B사슬 30번(B30): 사람 Thr, 소·돼지 Ala. 돼지와 사람의 유일한 차이입니다.", "97": "A사슬 8번(A8): 소만 Ala (사람·돼지 Thr)", "99": "A사슬 10번(A10): 소만 Val (사람·돼지 Ile)"},
                              "intro": "1~24번 신호 펩타이드, 25~54번 B사슬, 57~87번 C-펩타이드, 90~110번 A사슬입니다(사람 번호)."}},
             "trouble": ["결과 순서가 입력 순서와 다를 수 있습니다. 줄 앞의 이름(Human, Cow, Pig)으로 구분하세요.",
                         "‘Invalid sequence’가 나오면 sequence type이 PROTEIN인지 확인하세요."],
             "record": [{"q": "빈칸(-)과 차이가 가장 많이 몰린 구간은 어디인가요?", "a": "C-펩타이드 구간(57~87번)입니다. 신호 펩타이드에도 차이가 몇 개 있습니다."}]},
            {"id": "mature", "title": "호르몬으로 일하는 부분만 비교하기", "time": "15분",
             "goal": "A사슬(21개)과 B사슬(30개)에서 다른 아미노산 수를 센다.",
             "do": ["정렬 결과에서 25~54번(B사슬)과 90~110번(A사슬) 구간만 봅니다. 한 줄이 60글자이므로 B사슬은 첫 줄 25번째 칸부터, A사슬은 둘째 줄 30번째 칸부터입니다.",
                    "그 구간에서 기호가 <b>*</b>가 아닌 자리를 모두 찾습니다.",
                    "찾은 자리마다 사람·소·돼지의 아미노산을 표로 적습니다.",
                    "시뮬레이터의 노란 칸을 눌러 답을 확인합니다."],
             "see": "성숙 인슐린 51개 중 <b>돼지는 1곳(B30), 소는 3곳(A8, A10, B30)</b>만 사람과 다릅니다.",
             "record": [{"q": "사람과 돼지의 성숙 인슐린은 몇 곳이 다른가요? 같은 비율은?", "a": "1곳(B30 Thr↔Ala). 51개 중 50개가 같아 약 98%가 같습니다."},
                        {"q": "C-펩타이드는 많이 다른데 A·B사슬은 거의 같은 이유는?", "a": "A·B사슬은 인슐린 수용체에 붙어 일하는 부분이라 바뀌면 기능을 잃어 자연선택에서 제거됩니다. C-펩타이드는 잘려 나가는 부분이라 바뀌어도 영향이 적어 변이가 쌓였습니다."}]},
            {"id": "conclude", "title": "결론: 돼지 인슐린이 약이 된 이유", "time": "10분",
             "goal": "서열 비교 결과를 의학의 역사와 연결해 설명한다.",
             "do": ["조별로 ‘돼지 인슐린이 사람에게 효과가 있었던 이유’를 서열 근거로 한 문장 씁니다.",
                    "‘그래도 왜 사람 인슐린을 따로 만들게 되었을까?’를 토의합니다(면역 반응, 공급량).",
                    "정리 표를 완성합니다."],
             "see": "‘일하는 부분(A·B사슬)이 거의 같아서 사람 수용체에도 붙는다’는 설명이 나오면 성공입니다.",
             "record": [{"q": "유전자 재조합으로 사람 인슐린을 만들게 된 이유를 두 가지 쓰세요.", "a": "동물 인슐린은 서열이 조금 달라 일부 환자에게 항체(면역 반응)가 생길 수 있었고, 동물 췌장에서 얻는 양에 한계가 있었습니다. 재조합 인슐린은 사람과 서열이 같고 대량 생산이 가능합니다."}]}
        ]}],
    "wrapup": {"table": {"head": ["구간", "길이(사람)", "사람과 다른 수 (소 / 돼지)", "해석"],
                         "rows": [["신호 펩타이드", "24", "여러 곳", "세포 밖으로 보내는 꼬리표, 잘려 나감"], ["B사슬", "30", "1 / 1", "수용체 결합, 매우 보존"], ["C-펩타이드", "31", "많음 + 빈칸", "잘려 나감, 변이가 쌓임"], ["A사슬", "21", "2 / 0", "수용체 결합, 매우 보존"]]},
               "think": [{"q": "물고기나 닭의 인슐린은 사람과 어떨까요? 예상해 보고 NCBI에서 확인해 보세요.", "a": "진화적으로 멀수록 차이가 커지지만 A·B사슬의 시스테인(이황화 결합) 위치는 대부분 보존됩니다."}],
               "next": "더 해 보기: 같은 방법으로 사람·침팬지·생쥐의 헤모글로빈 β를 비교해 보세요(#04, #08과 연결)."},
    "teacher": {"timeline": [{"part": "1차시 (50분)", "rows": [["0–5분", "도입: 동물 인슐린으로 치료하던 시절 이야기"], ["5–13분", "STEP 01 NCBI Protein"], ["13–18분", "STEP 02 서열 준비"], ["18–30분", "STEP 03 Clustal Omega + 시뮬레이터"], ["30–45분", "STEP 04 성숙 인슐린 비교"], ["45–50분", "STEP 05 결론, 정리 표"]]}],
                "pitfalls": ["Clustal Omega sequence type을 DNA로 두면 오류가 납니다.", "학생들이 전구체 110개 전체 차이를 세어 ‘많이 다르다’고 결론 내리기 쉽습니다. 성숙 인슐린 구간만 따로 보게 하세요."],
                "assess": "성숙 인슐린 차이 수(돼지 1, 소 3)와 ‘보존 = 기능’ 논리를 서술하게 합니다.",
                "sources": [{"label": "NCBI Protein NP_000198.1 (사람)", "url": "https://www.ncbi.nlm.nih.gov/protein/NP_000198"}, {"label": "NCBI Protein NP_776351.2 (소)", "url": "https://www.ncbi.nlm.nih.gov/protein/NP_776351"}, {"label": "NCBI Protein NP_001103242.1 (돼지)", "url": "https://www.ncbi.nlm.nih.gov/protein/NP_001103242"}, {"label": "정렬", "note": "시뮬레이터 정렬은 BLOSUM62 전역 정렬로 미리 계산(Clustal Omega 결과와 빈칸 위치가 조금 다를 수 있음)"}]}
}
save(ins)

# ------------------------------------------------------------------ #03 central dogma
GM = DATA['gfp_mrna']; GC = DATA['gfp']
assert GM[25:742] == GC
cd = {
    "id": "central-dogma", "no": 3,
    "title": "센트럴 도그마를 컴퓨터로",
    "question": "mRNA 서열만 보고 단백질을 만드는 부분을 어떻게 찾을까?",
    "meta": {"duration": "50분 × 1차시", "level": 1, "account": "필요 없음", "prep": ["PC·태블릿", "인터넷", "유전 암호표"]},
    "use": [
        {"t": "유전체 주석", "d": "새로 해독한 생물의 유전체에서 단백질을 만드는 유전자를 찾는 첫 단계가 ORF 찾기입니다."},
        {"t": "형광 단백질 연구", "d": "오늘 쓰는 GFP(녹색 형광 단백질) 유전자는 세포 속 단백질 위치를 보는 표지로 전 세계 실험실에서 씁니다."},
        {"t": "돌연변이 해석", "d": "염기 하나가 바뀌면 아미노산이 바뀌는지(미스센스), 멈추는지(넌센스), 그대로인지(침묵) 번역으로 판단합니다."}
    ],
    "learn": ["DNA 한 가닥을 읽는 방법이 <b>읽기틀 3개 × 두 가닥 = 6개</b>라는 것", "ORF(열린 읽기틀) = 시작 코돈 ATG부터 종결 코돈까지라는 정의", "ORFfinder와 ExPASy Translate 사용법", "점돌연변이의 세 종류(침묵·미스센스·넌센스)를 번역으로 구별하는 법"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>DNA → (전사) → mRNA → (번역) → 단백질. 리보솜은 mRNA를 <b>3염기(코돈)씩</b> 읽습니다. 어디서부터 셋씩 끊느냐에 따라 전혀 다른 단백질이 되므로, 컴퓨터는 가능한 6가지 방법(정방향 3 + 반대 가닥 3)을 모두 번역해 보고 가장 그럴듯한 ORF를 찾습니다. 오늘의 재료는 해파리(Aequorea victoria)의 GFP mRNA(GenBank M62653, 966염기)입니다.</p>"},
    "parts": [{"title": "1차시 · mRNA에서 단백질 찾기", "short": "1차시", "time": "50분", "steps": [
        {"id": "hand", "title": "손으로 번역해 보기", "time": "8분", "goal": "유전 암호표로 GFP의 앞부분 5개 코돈을 번역한다.",
         "do": ["아래 서열 앞부분을 봅니다: " + kbd(GC[:15]), "세 글자씩 끊어 씁니다: ATG / AGT / AAA / GGA / GAA", "유전 암호표에서 각 코돈의 아미노산을 찾아 적습니다.", "한 칸 밀어서(TGA / GTA / AAG …) 다시 끊으면 어떻게 되는지도 해 봅니다."],
         "see": "M-S-K-G-E(메싸이오닌-세린-라이신-글리신-글루탐산)가 나오면 성공입니다. 한 칸 밀면 첫 코돈이 TGA(종결)가 되어 바로 멈춥니다.",
         "record": [{"q": "ATG AGT AAA GGA GAA를 번역하면?", "a": "Met-Ser-Lys-Gly-Glu (M S K G E)"}, {"q": "한 칸 밀어 읽으면 왜 단백질이 만들어지지 않나요?", "a": "TGA가 첫 코돈이 되는데 TGA는 종결 코돈이기 때문입니다. 읽기틀이 중요하다는 증거입니다."}]},
        {"id": "orffinder", "title": "ORFfinder로 GFP 유전자 찾기", "time": "12분", "goal": "GenBank 번호만 넣어 6개 읽기틀의 ORF를 찾는다.",
         "link": {"label": "ORFfinder 열기", "url": "https://www.ncbi.nlm.nih.gov/orffinder/"},
         "demo": "그래픽 화면의 초록 막대(ORF)가 6줄(+1,+2,+3,−1,−2,−3)에 흩어져 있는 모습을 보여 주고 ‘어느 것이 진짜 유전자일까?’를 묻습니다.",
         "do": [ui("ORFfinder 열기") + "를 누릅니다.", "맨 위 입력창에 " + kbd("M62653") + "을 입력합니다(서열을 붙여 넣어도 됩니다).", "다른 설정은 그대로 두고 맨 아래 " + ui("Submit") + "을 누릅니다.", "결과 그래픽에서 가장 긴 초록 막대를 누릅니다.", "오른쪽 표에서 그 ORF의 <b>Frame(틀)</b>, <b>Start–Stop</b>, <b>Length (nt | aa)</b>를 적습니다.", "아래에 나온 아미노산 서열의 첫 5글자를 손 번역 결과와 비교합니다."],
         "see": "가장 긴 ORF가 <b>+2 틀, 26~742번, 717 nt | 238 aa</b>이고 MSKGE…로 시작하면 성공입니다.",
         "copy": [{"label": "GFP mRNA 전체 (M62653, 966염기)", "note": "번호 입력이 안 될 때 붙여 넣기", "text": fasta('M62653 Aequorea victoria GFP mRNA', GM)}],
         "trouble": ["‘No ORFs found’가 나오면 서열 앞의 &gt; 줄을 지우거나 번호 입력 방식을 쓰세요.", "결과가 6줄로 나뉜 것이 바로 6개 읽기틀입니다. 줄 이름 +1, +2, +3, −1, −2, −3을 확인하세요."],
         "record": [{"q": "GFP ORF는 몇 번째 읽기틀에 있고 아미노산 몇 개인가요?", "a": "+2 읽기틀(26번째 염기부터), 238개입니다(종결 코돈 제외)."}, {"q": "ORF는 왜 1번 염기가 아닌 26번부터 시작하나요?", "a": "mRNA 앞쪽 25염기는 번역되지 않는 5' UTR(비번역 부위)입니다. 리보솜은 첫 ATG에서 번역을 시작합니다."}]},
        {"id": "expasy", "title": "ExPASy로 6개 읽기틀 한눈에 보기", "time": "10분", "goal": "같은 서열을 6가지로 번역해 진짜 ORF가 어떻게 보이는지 확인한다.",
         "link": {"label": "ExPASy Translate 열기", "url": "https://web.expasy.org/translate/"},
         "do": [ui("ExPASy Translate 열기") + "를 누릅니다.", "위 " + ui("GFP mRNA 전체") + "를 복사해 붙여 넣습니다(&gt; 줄은 지워도 되고 남겨도 됩니다).", "Output format을 " + ui("Compact: M, -, no spaces") + "로 고릅니다.", ui("TRANSLATE!") + "를 누릅니다.", "6개 결과 중 빨간색으로 길게 칠해진 틀을 찾습니다.", "아래 시뮬레이터에서도 같은 결과를 확인합니다."],
         "see": "<b>5'3' Frame 2</b>에 M부터 시작하는 긴 빨간 구간이 있고, 다른 틀은 ‘-’(종결)가 자주 나와 짧게 끊깁니다.",
         "sim": {"id": "translator", "title": "6개 읽기틀 번역기", "hint": "가장 긴 ORF가 몇 번째 틀에 있는지 보세요. 서열을 지우거나 바꾸면 바로 다시 번역됩니다.", "opts": {"seq": GM}},
         "record": [{"q": "진짜 유전자가 있는 틀과 아닌 틀은 어떻게 다르게 보이나요?", "a": "진짜 틀은 종결 코돈 없이 수백 개가 길게 이어지고, 나머지 틀은 종결 코돈(-)이 자주 나와 짧게 끊깁니다. 무작위 서열에서는 평균 64코돈 중 3개가 종결 코돈이기 때문입니다."}]},
        {"id": "mutate", "title": "점돌연변이 세 종류 만들어 보기", "time": "15분", "goal": "염기 하나를 바꿔 침묵·미스센스·넌센스 돌연변이를 구별한다.",
         "do": ["아래 시뮬레이터에 GFP CDS만 들어 있습니다(1번 = ATG의 A).", "프리셋 버튼 세 개를 차례로 누르고 결과 문장을 읽습니다.", "직접 위치와 염기를 골라 " + ui("바꾸기") + "를 누르고 어떤 종류인지 맞혀 봅니다.", "세 종류의 예를 하나씩 활동지에 적습니다."],
         "sim": {"id": "translator", "title": "돌연변이 번역기 (GFP CDS)", "hint": "버튼을 누르면 해당 위치의 염기가 바뀌고 코돈 변화가 아래에 표시됩니다.", "opts": {"seq": GC, "reverse": False, "mutate": True,
                 "presets": [{"label": "침묵: 6번 T→C", "pos": 6, "base": "C"}, {"label": "미스센스: 197번 A→G", "pos": 197, "base": "G"}, {"label": "넌센스: 7번 A→T", "pos": 7, "base": "T"}]}},
         "see": "6번 T→C는 AGT→AGC(Ser→Ser, 침묵), 7번 A→T는 AAA→TAA(종결, 넌센스)로 표시됩니다.",
         "record": [{"q": "넌센스 돌연변이가 일어나면 GFP는 형광을 낼 수 있을까요?", "a": "3번째 코돈에서 번역이 멈추므로 단백질이 거의 만들어지지 않아 형광을 내지 못합니다."}]},
        {"id": "wrap", "title": "정리: 컴퓨터가 유전자를 찾는 규칙", "time": "5분", "goal": "ORF 찾기 규칙을 스스로 정리한다.",
         "do": ["‘컴퓨터가 유전자를 찾는 규칙’ 3가지를 조별로 씁니다.", "실제 유전체에서는 이 규칙만으로 부족한 이유(인트론, 짧은 유전자)를 토의합니다."],
         "see": "① ATG에서 시작 ② 3염기씩 ③ 종결 코돈에서 끝, 그리고 가장 긴 ORF가 진짜일 가능성이 높다는 규칙이 나오면 성공입니다.",
         "record": [{"q": "사람 유전체 DNA에서 ORFfinder만으로 유전자를 찾기 어려운 이유는?", "a": "사람 유전자는 인트론으로 엑손이 나뉘어 있어 DNA에서는 ORF가 끊겨 보입니다. 그래서 mRNA(인트론이 제거된 서열)나 다른 근거를 함께 씁니다."}]}
    ]}],
    "wrapup": {"table": {"head": ["돌연변이", "코돈 변화 예", "결과"], "rows": [["침묵", "AGT → AGC", "같은 아미노산(Ser)"], ["미스센스", "1개 아미노산 바뀜", "기능이 바뀔 수도, 그대로일 수도"], ["넌센스", "AAA → TAA", "번역이 일찍 멈춤"]]},
               "think": [{"q": "삽입·결실이 3의 배수가 아니면 어떤 일이 생길까요?", "a": "읽기틀이 밀리는 틀이동이 생겨 뒤쪽 아미노산이 모두 바뀌고 대개 곧 종결 코돈이 나옵니다(#05 ABO 혈액형 매뉴얼에서 직접 확인)."}]},
    "teacher": {"timeline": [{"part": "1차시 (50분)", "rows": [["0–8분", "STEP 01 손 번역"], ["8–20분", "STEP 02 ORFfinder"], ["20–30분", "STEP 03 ExPASy + 번역기"], ["30–45분", "STEP 04 돌연변이 세 종류"], ["45–50분", "STEP 05 정리"]]}],
                "pitfalls": ["ORFfinder 결과에서 반대 가닥(−) ORF를 고르는 학생이 있습니다. 길이와 시작 아미노산(M)을 함께 확인하게 하세요.", "유전 암호표는 mRNA(U) 기준인 경우가 많습니다. DNA의 T = mRNA의 U임을 짚어 주세요."],
                "sources": [{"label": "GenBank M62653 (Aequorea victoria GFP mRNA)", "url": "https://www.ncbi.nlm.nih.gov/nuccore/M62653"}, {"label": "NCBI ORFfinder", "url": "https://www.ncbi.nlm.nih.gov/orffinder/"}, {"label": "ExPASy Translate", "url": "https://web.expasy.org/translate/"}]}
}
save(cd)

# ------------------------------------------------------------------ #04 sickle
HB = DATA['hbb']
assert HB[18:21] == 'GAG' and len(HB) == 444
sk = {
    "id": "sickle", "no": 4,
    "title": "겸형적혈구 빈혈증: 염기 하나가 바꾼 단백질",
    "question": "A 하나가 T로 바뀌었을 뿐인데 왜 적혈구가 낫 모양이 될까?",
    "meta": {"duration": "50분 × 2차시", "level": 2, "account": "필요 없음", "prep": ["PC·태블릿(크롬 권장)", "인터넷", "활동지"]},
    "use": [{"t": "유전병 진단", "d": "신생아 선별 검사와 유전자 검사로 HBB 유전자의 이 변이(rs334)를 확인합니다."},
            {"t": "유전자 치료", "d": "겸형적혈구 빈혈증은 CRISPR 유전자 편집 치료제가 처음 승인된 질병입니다(2023년)."},
            {"t": "진화와 말라리아", "d": "변이 대립유전자를 하나만 가진 사람은 말라리아에 강해, 말라리아 지역에서 이 변이가 흔합니다."}],
    "learn": ["HBB 유전자의 <b>c.20A&gt;T</b> 한 글자가 6번(또는 7번) 아미노산 Glu → Val로 바뀌는 과정", "번호가 6번과 7번 두 가지로 불리는 이유(시작 메싸이오닌의 제거)", "친수성 Glu가 소수성 Val로 바뀌면 단백질 <b>표면</b>에 ‘끈끈한 자리’가 생긴다는 것", "실제 결정 구조(2HBS)에서 Val6이 다른 헤모글로빈의 소수성 주머니에 끼어드는 모습"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>헤모글로빈은 α사슬 2개와 β사슬 2개로 된 4차 구조 단백질입니다. 겸형적혈구 빈혈증은 β사슬 유전자(HBB)의 염기 하나가 바뀌어 생깁니다. 산소가 적을 때 변이 헤모글로빈(HbS)끼리 달라붙어 긴 섬유를 만들고, 적혈구가 낫 모양으로 찌그러집니다.</p>"},
    "parts": [
        {"title": "1차시 · 유전자에서 변이 찾기", "short": "1차시", "time": "50분", "steps": [
            {"id": "gene", "title": "HBB 기준 서열에서 CDS 찾기", "time": "10분", "goal": "HBB mRNA(NM_000518)에서 단백질 암호화 부분을 확인한다.",
             "link": {"label": "NM_000518 열기", "url": "https://www.ncbi.nlm.nih.gov/nuccore/NM_000518"},
             "do": [ui("NM_000518 열기") + "를 누릅니다.", "DEFINITION이 <b>Homo sapiens hemoglobin subunit beta (HBB), mRNA</b>인지 확인합니다.", "FEATURES의 <b>CDS</b> 줄에서 범위 <b>51..494</b>를 찾습니다.", "/translation=\"MVHLTPEEKSAV…\"에서 앞 10글자를 적습니다.", "ORIGIN에서 51번째 염기부터 세 글자씩 끊어 앞 7개 코돈을 적습니다."],
             "see": "CDS = 444염기(147코돈, 마지막은 종결). 번역 앞부분은 <b>M V H L T P E E K</b>이고 7번째 코돈이 <b>GAG(Glu)</b>입니다.",
             "trouble": ["ORIGIN의 숫자는 그 줄 첫 글자의 번호입니다. 51번은 첫 줄(1)의 51번째 글자입니다.", "띄어쓰기는 10글자마다 들어간 것이니 무시하세요."],
             "record": [{"q": "HBB의 7번째 코돈과 아미노산은?", "a": "GAG, 글루탐산(Glu, E)"}]},
            {"id": "mutate", "title": "번역기로 HbS 만들기", "time": "12분", "goal": "c.20A>T가 아미노산을 어떻게 바꾸는지 확인한다.",
             "do": ["아래 번역기에 HBB CDS가 들어 있습니다.", ui("HbS: 20번 A→T") + "를 누릅니다.", "결과 문장의 코돈 변화와 아미노산 변화를 적습니다.", ui("HbC: 19번 G→A") + "도 눌러 비교합니다.", "두 경우 모두 ‘미스센스’인지 확인합니다."],
             "sim": {"id": "translator", "title": "HBB 돌연변이 번역기", "hint": "프리셋을 누르면 해당 염기가 바뀝니다. 위치와 염기를 직접 골라도 됩니다.", "opts": {"seq": HB, "reverse": False, "mutate": True, "presets": [{"label": "HbS: 20번 A→T", "pos": 20, "base": "T"}, {"label": "HbC: 19번 G→A", "pos": 19, "base": "A"}]}},
             "see": "HbS: 코돈 7 GAG(Glu) → GTG(Val). HbC: GAG(Glu) → AAG(Lys).",
             "record": [{"q": "HbS 변이를 HGVS 방식으로 쓰면 c.20A>T, p.Glu7Val입니다. 교과서에서는 왜 ‘6번 Glu → Val’이라고 할까요?", "a": "완성된 β사슬에서는 첫 메싸이오닌이 잘려 나가 번호가 하나씩 당겨지기 때문입니다. 단백질 구조(PDB)도 6번으로 표기합니다."}]},
            {"id": "dbsnp", "title": "dbSNP에서 rs334 확인하기", "time": "10분", "goal": "실제 변이 데이터베이스에서 이 변이의 정보와 빈도를 찾는다.",
             "link": {"label": "dbSNP rs334 열기", "url": "https://www.ncbi.nlm.nih.gov/snp/rs334"},
             "do": [ui("dbSNP rs334 열기") + "를 누릅니다.", "Gene: Consequence 칸에서 HBB와 <b>Missense Variant</b>를 확인합니다.", ui("Frequency") + " 탭에서 집단별 빈도 표를 봅니다.", ui("Clinical Significance") + " 탭에서 질병 이름을 찾습니다."],
             "see": "HBB 유전자의 미스센스 변이로 표시되고, 아프리카계 집단에서 빈도가 높게 나타납니다.",
             "trouble": ["dbSNP는 유전체 기준(+가닥)으로 표기해 A>T가 T>A로 보일 수 있습니다. HBB는 반대 가닥에 있기 때문입니다."],
             "record": [{"q": "이 변이가 아프리카 일부 지역에서 흔한 이유는?", "a": "변이를 하나만 가진 이형접합자(보인자)는 말라리아에 저항성이 있어 말라리아 지역에서 자연선택으로 유지되었기 때문입니다."}]},
            {"id": "hydro", "title": "Glu와 Val의 성질 비교", "time": "10분", "goal": "아미노산 하나의 성질 변화가 왜 중요한지 예측한다.",
             "do": ["교과서나 아미노산 표에서 Glu와 Val의 곁사슬을 그립니다.", "각각 친수성인지 소수성인지, 전하가 있는지 적습니다.", "β사슬 6번이 단백질의 안쪽인지 표면인지 예측합니다(2차시에 확인)."],
             "see": "Glu = 음전하·친수성, Val = 전하 없음·소수성. 6번은 표면에 있어 물에 닿는 자리입니다.",
             "record": [{"q": "표면의 친수성 아미노산이 소수성으로 바뀌면 어떤 일이 생길 수 있을까요?", "a": "물을 피하려는 소수성 부분이 다른 단백질의 소수성 부분과 달라붙을 수 있습니다(소수성 상호작용)."}]}
        ]},
        {"title": "2차시 · 구조에서 원인 찾기", "short": "2차시", "time": "50분", "steps": [
            {"id": "hba", "title": "정상 헤모글로빈(4HHB) 둘러보기", "time": "12분", "goal": "4차 구조와 β사슬 6번 위치를 확인한다.",
             "link": {"label": "RCSB PDB 4HHB 열기", "url": "https://www.rcsb.org/structure/4HHB"},
             "do": [ui("RCSB PDB 4HHB 열기") + "를 누르고 " + ui("3D View") + " → " + ui("Structure") + "로 Mol*를 엽니다.", "사슬 4개(A·C = α, B·D = β)가 색으로 구분되는지 봅니다.", "위쪽 서열 막대에서 체인을 <b>B</b>로 바꾸고 6번 <b>E</b>를 누릅니다.", "Glu6이 표면 쪽에 있는지 확인합니다.", "헴(HEM) 4개의 위치도 찾습니다."],
             "see": "β사슬(B)의 Glu6이 단백질 바깥 표면에 튀어나와 있습니다.",
             "trouble": ["서열 막대의 체인 선택 메뉴는 막대 왼쪽에 있습니다(Chain A ▾).", "Mol*가 느리면 다음 단계의 시뮬레이터 3D를 쓰세요."],
             "record": [{"q": "헤모글로빈 한 분자에 헴은 몇 개이고, 산소는 최대 몇 개 붙을까요?", "a": "헴 4개, 산소 4분자"}]},
            {"id": "hbs", "title": "HbS 결정 구조(2HBS)에서 달라붙는 자리 보기", "time": "20분", "goal": "Val6이 이웃 헤모글로빈의 주머니에 끼어드는 모습을 확인한다.",
             "link": {"label": "RCSB PDB 2HBS 열기", "url": "https://www.rcsb.org/structure/2HBS"},
             "demo": "2HBS 결정 안에는 HbS 분자 2개가 들어 있습니다. 한 분자의 Val6이 옆 분자의 Phe85·Leu88 주머니에 꽂힌 장면이 섬유화의 출발점입니다. 시뮬레이터의 ‘달라붙는 자리’ 버튼으로 보여 주세요.",
             "do": ["2HBS 페이지에서 제목 <b>THE HIGH RESOLUTION CRYSTAL STRUCTURE OF DEOXYHEMOGLOBIN S</b>를 확인합니다.", "아래 시뮬레이터에서 " + ui("달라붙는 자리") + "를 누릅니다.", "분홍 막대(Val6, H사슬)가 청록 막대(B사슬의 Phe85·Leu88)와 맞닿은 곳을 찾습니다.", ui("표면 보기") + "를 눌러 두 분자가 맞물리는 모양을 봅니다.", "Mol*에서도 H사슬 6번을 눌러 주변을 확인해 봅니다(선택)."],
             "sim": {"id": "mol3d", "title": "HbS 두 분자의 접촉 (PDB 2HBS)", "hint": "회색 계열 = 첫째 HbS 분자(A–D), 초록 계열 = 둘째 분자(E–H).", "opts": {
                 "file": "data/structures/2HBS_HbS.txt",
                 "base": {"cartoon": {"color": "#b9c6c1"}},
                 "styles": [{"sel": {"chain": ["E", "F", "G", "H"]}, "style": {"cartoon": {"color": "#9fd8b0"}}},
                            {"sel": {"resi": 6, "chain": ["B", "D", "F", "H"]}, "style": {"cartoon": {"color": "#9fd8b0"}, "stick": {"colorscheme": "magentaCarbon", "radius": 0.35}}},
                            {"sel": {"chain": "B", "resi": [85, 88]}, "style": {"cartoon": {"color": "#b9c6c1"}, "stick": {"colorscheme": "cyanCarbon", "radius": 0.3}}},
                            {"sel": {"resn": "HEM"}, "style": {"stick": {"colorscheme": "orangeCarbon", "radius": 0.2}}}],
                 "views": [{"label": "달라붙는 자리", "sel": {"chain": "B", "resi": [70, 73, 84, 85, 88]}, "zoom": 0.7}],
                 "labels": [{"sel": {"chain": "H", "resi": 6, "atom": "CA"}, "text": "Val6 (둘째 분자)", "color": "#c2255c"}, {"sel": {"chain": "B", "resi": 85, "atom": "CA"}, "text": "Phe85"}, {"sel": {"chain": "B", "resi": 88, "atom": "CA"}, "text": "Leu88"}],
                 "legend": [{"color": "#d6336c", "text": "Val6 (β사슬)"}, {"color": "#1c9fd1", "text": "Phe85·Leu88 (B사슬 주머니)"}, {"color": "#f08c00", "text": "헴"}],
                 "surface": {"sel": {"chain": ["B", "H"]}, "opacity": 0.6}}},
             "see": "둘째 분자 H사슬의 Val6이 첫째 분자 B사슬의 Phe85·Leu88 근처(약 4 Å)에 끼어 있습니다.",
             "record": [{"q": "정상 HbA에서는 이런 결합이 잘 일어나지 않는 이유는?", "a": "6번이 음전하를 띤 친수성 Glu라 소수성 주머니(Phe85·Leu88)에 들어가지 않기 때문입니다."}]},
            {"id": "explain", "title": "DNA에서 증상까지 연결하기", "time": "18분", "goal": "유전자 → 단백질 → 세포 → 개체로 이어지는 인과 사슬을 완성한다.",
             "do": ["조별로 아래 빈칸 사슬을 완성합니다: 염기 ___ → 코돈 ___ → 아미노산 ___ → 단백질 표면 ___ → 산소가 적을 때 ___ → 적혈구 ___ → 증상 ___.", "말라리아 저항성과 연결해 ‘해로운 대립유전자가 사라지지 않은 이유’를 씁니다.", "정리 표를 확인합니다."],
             "see": "A→T → GAG→GTG → Glu→Val → 소수성 자리 → HbS 섬유 → 낫 모양 → 혈관 막힘·빈혈의 사슬이 완성되면 성공입니다."}
        ]}],
    "wrapup": {"table": {"head": ["수준", "정상 (HbA)", "겸형 (HbS)"], "rows": [["DNA (c.20)", "A", "T"], ["코돈 7", "GAG", "GTG"], ["아미노산 (β6)", "Glu (음전하, 친수성)", "Val (소수성)"], ["분자", "따로따로 녹아 있음", "산소가 적으면 서로 붙어 섬유"], ["세포", "원반 모양, 유연", "낫 모양, 딱딱"]]},
               "think": [{"q": "HbC(Glu6Lys)는 HbS보다 증상이 가볍습니다. 성질로 설명해 보세요.", "a": "Lys도 전하를 띤 친수성 아미노산이라 소수성 접착 자리가 생기지 않습니다. 대신 다른 방식으로 결정이 생겨 가벼운 증상이 나타납니다."}],
               "next": "더 해 보기: #12 CRISPR 매뉴얼에서 HBB를 표적으로 가이드 RNA를 설계해 보세요."},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–10분", "STEP 01 NM_000518"], ["10–22분", "STEP 02 번역기"], ["22–32분", "STEP 03 dbSNP rs334"], ["32–50분", "STEP 04 성질 비교와 예측"]]}, {"part": "2차시", "rows": [["0–12분", "STEP 05 4HHB"], ["12–32분", "STEP 06 2HBS 접촉부"], ["32–50분", "STEP 07 인과 사슬 정리"]]}],
                "pitfalls": ["6번/7번 번호 혼동이 가장 많습니다. 시작 메싸이오닌 제거로 설명하세요.", "2HBS에는 분자가 2개(A–D, E–H) 들어 있어 사슬이 8개입니다."],
                "sources": [{"label": "NCBI NM_000518 (HBB mRNA)", "url": "https://www.ncbi.nlm.nih.gov/nuccore/NM_000518"}, {"label": "dbSNP rs334", "url": "https://www.ncbi.nlm.nih.gov/snp/rs334"}, {"label": "RCSB PDB 4HHB (HbA)", "url": "https://www.rcsb.org/structure/4HHB"}, {"label": "RCSB PDB 2HBS (HbS)", "url": "https://www.rcsb.org/structure/2HBS"}]}
}
save(sk)

# ------------------------------------------------------------------ #08 phylo
CY = DATA['cytb']; M = DATA['cytbM']
EN = {'사람': 'Human', '침팬지': 'Chimpanzee', '보노보': 'Bonobo', '고릴라': 'Gorilla', '오랑우탄': 'Orangutan', '붉은털원숭이': 'Rhesus_macaque'}
ACC = {'사람': 'NC_012920', '침팬지': 'NC_001643', '보노보': 'NC_001644', '고릴라': 'NC_011120', '오랑우탄': 'NC_001646', '붉은털원숭이': 'NC_005943'}
CYFA = '\n'.join(fasta(EN[k] + ' ' + ACC[k] + ' CYTB', v) for k, v in CY.items())
ph = {
    "id": "phylo", "no": 8,
    "title": "분자 계통수: 사람과 가장 가까운 동물은?",
    "question": "DNA 서열만으로 진화의 족보를 그릴 수 있을까?",
    "meta": {"duration": "50분 × 2차시", "level": 2, "account": "필요 없음", "prep": ["PC(MEGA 12 설치) 또는 웹브라우저", "인터넷", "활동지"]},
    "use": [{"t": "진화 관계 규명", "d": "형태만으로 구별하기 어려운 생물의 친척 관계를 DNA로 판단합니다."}, {"t": "감염병 추적", "d": "바이러스의 계통수로 어디서 어디로 퍼졌는지 추적합니다(#09)."}, {"t": "보전 생물학", "d": "멸종위기종의 집단이 서로 얼마나 다른지 판단해 보호 단위를 정합니다."}],
    "learn": ["미토콘드리아 시토크롬 b(cytb) 유전자로 6종 영장류를 비교하는 법", "서열 차이(%) → 거리 행렬 → 계통수의 흐름", "UPGMA 계산을 손(시뮬레이터)으로 따라 하며 계통수가 만들어지는 원리", "MEGA 12의 근린결합(NJ) 계통수와 부트스트랩 값 읽는 법"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>두 종이 갈라진 지 오래될수록 DNA에 서로 다른 돌연변이가 많이 쌓입니다. 그래서 <b>서열이 다른 정도 = 갈라진 뒤 흐른 시간의 대략적인 척도</b>가 됩니다. 오늘은 6종 영장류 미토콘드리아의 cytb 유전자(1,141염기)를 씁니다. 가장 적게 다른 둘부터 차례로 묶으면 계통수가 됩니다.</p>"},
    "parts": [
        {"title": "1차시 · 서열 모으고 거리 계산하기", "short": "1차시", "time": "50분", "steps": [
            {"id": "ncbi", "title": "사람 미토콘드리아 유전체에서 cytb 찾기", "time": "10분", "goal": "유전체 기록에서 원하는 유전자 하나를 찾아내는 법을 익힌다.",
             "link": {"label": "NC_012920 열기", "url": "https://www.ncbi.nlm.nih.gov/nuccore/NC_012920"},
             "do": [ui("NC_012920 열기") + "를 누릅니다(사람 미토콘드리아 전체 유전체, 16,569염기).", "Ctrl+F로 " + kbd("CYTB") + "를 검색합니다.", "gene 줄의 범위 <b>14747..15887</b>을 확인합니다.", "범위를 계산해 길이를 구합니다."],
             "see": "15887 − 14747 + 1 = <b>1,141염기</b>입니다.",
             "record": [{"q": "미토콘드리아 DNA를 계통 연구에 많이 쓰는 이유는?", "a": "세포마다 사본이 많아 얻기 쉽고, 핵 DNA보다 빨리 변해 가까운 종도 구별되며, 모계로만 전달되어 재조합이 거의 없습니다."}]},
            {"id": "seqs", "title": "6종 cytb 서열 준비하기", "time": "5분", "goal": "비교할 서열을 FASTA 파일로 만든다.",
             "do": ["아래 상자의 " + ui("복사") + "를 누릅니다.", "메모장에 붙여 넣고 " + kbd("cytb.fas") + "로 저장합니다(파일 형식: 모든 파일).", "&gt; 줄이 6개인지 확인합니다."],
             "copy": [{"label": "영장류 6종 cytb (각 1,141염기)", "note": "NCBI RefSeq 미토콘드리아 유전체에서 CYTB 구간을 잘라 낸 서열", "text": CYFA}],
             "see": "cytb.fas 파일이 저장되었습니다."},
            {"id": "upgma", "title": "거리 행렬로 계통수 직접 만들기", "time": "25분", "goal": "UPGMA 방법을 단계별로 따라 하며 계통수의 원리를 이해한다.",
             "demo": "‘가장 가까운 둘 묶기’를 한 번 누를 때마다 표가 어떻게 줄어드는지 학생들과 함께 계산합니다. 첫 번째 묶음(침팬지+보노보)은 학생이 직접 찾게 하세요.",
             "do": ["시뮬레이터의 표는 두 종 사이에 <b>다른 염기의 비율(%)</b>입니다.", "표에서 가장 작은 숫자(분홍)를 찾아 어느 두 종인지 적습니다.", ui("가장 가까운 둘 묶기 ▶") + "를 누르고 표가 어떻게 바뀌는지 봅니다(묶인 무리와 나머지의 거리 = 평균).", "끝까지 반복하며 묶인 순서를 적습니다.", "완성된 계통수에서 사람과 가장 가까운 무리를 찾습니다."],
             "sim": {"id": "upgma", "title": "UPGMA 계통수 만들기", "hint": "실제 cytb 서열로 계산한 거리(%)입니다.", "opts": {"taxa": M['taxa'], "matrix": M['M']}},
             "see": "묶이는 순서: <b>침팬지+보노보 → +사람 → +고릴라 → +오랑우탄 → +붉은털원숭이</b>.",
             "record": [{"q": "사람과 가장 가까운 무리는?", "a": "침팬지·보노보(Pan 속)입니다. 고릴라는 그다음입니다."}, {"q": "붉은털원숭이가 가장 마지막에 묶이는 이유는?", "a": "구세계원숭이로, 유인원(사람·침팬지·고릴라·오랑우탄)과 가장 먼저 갈라졌기 때문입니다. 거리가 모두 19% 이상으로 큽니다."}]},
            {"id": "caveat", "title": "거리의 함정 생각하기", "time": "10분", "goal": "단순 차이 비율의 한계를 이해한다.",
             "do": ["같은 자리에서 돌연변이가 두 번 일어나면(A→G→A) 차이로 보이지 않는다는 점을 토의합니다.", "그래서 실제 연구는 보정 모델(예: K2P)을 쓴다는 것을 확인합니다.", "2차시에 MEGA로 보정된 계통수를 그려 비교할 것을 예고합니다."],
             "record": [{"q": "오래전에 갈라진 종일수록 실제 거리보다 작게 계산되는 이유는?", "a": "같은 자리에 여러 번 돌연변이가 일어나 원래대로 돌아가거나 덮여서, 겉보기 차이가 실제 변화보다 적게 계산되기 때문입니다(포화)."}]}
        ]},
        {"title": "2차시 · MEGA 12로 계통수 그리기", "short": "2차시", "time": "50분", "steps": [
            {"id": "mega-align", "title": "MEGA 12에서 서열 정렬하기", "time": "15분", "goal": "MEGA로 FASTA를 열어 정렬한다.",
             "link": {"label": "MEGA 내려받기", "url": "https://www.megasoftware.net/"},
             "demo": "학교 PC에 미리 MEGA 12를 설치해 두세요. 설치가 막혀 있으면 STEP 08의 웹 대안을 씁니다.",
             "do": ["MEGA 12를 실행합니다.", "메뉴 " + ui("Align") + " → " + ui("Edit/Build Alignment") + "를 누릅니다.", ui("Retrieve sequences from a file") + "을 고르고 cytb.fas를 엽니다.", "Alignment Explorer 창에서 " + ui("Alignment") + " → " + ui("Align by MUSCLE") + "을 누르고 OK.", "정렬이 끝나면 " + ui("Data") + " → " + ui("Phylogenetic Analysis") + "를 누르고 ‘protein-coding?’ 질문에 Yes를 누릅니다."],
             "see": "6줄이 빈칸 없이 나란히 정렬되고(같은 길이), 메인 창 아래에 데이터가 활성화되었다는 표시가 나타납니다.",
             "trouble": ["메뉴 이름이 버전마다 조금 다릅니다. ‘Open a File/Session’으로 .fas 파일을 열고 ‘Align’을 골라도 됩니다.", "유전 암호를 묻는 창이 나오면 <b>Vertebrate Mitochondrial</b>을 고르세요."]},
            {"id": "mega-tree", "title": "근린결합(NJ) 계통수와 부트스트랩", "time": "20분", "goal": "보정 모델과 부트스트랩으로 신뢰도가 표시된 계통수를 그린다.",
             "do": ["메인 창에서 " + ui("Phylogeny") + " → " + ui("Construct/Test Neighbor-Joining Tree") + "를 누릅니다.", ui("Test of Phylogeny") + "를 <b>Bootstrap method</b>로, 반복 횟수를 <b>500</b>으로 정합니다.", ui("Substitution Model") + "은 <b>Kimura 2-parameter</b>를 고릅니다.", ui("OK") + "(또는 Compute)를 누릅니다.", "가지 옆 숫자(부트스트랩 값)를 읽고, 붉은털원숭이를 바깥 무리(outgroup)로 지정해 뿌리를 정합니다(가지 선택 → Root)."],
             "see": "Human이 Chimpanzee·Bonobo와 한 가지로 묶이고, 그 가지의 부트스트랩 값이 높게(대개 90 이상) 나옵니다.",
             "trouble": ["계산이 오래 걸리면 반복 횟수를 100으로 줄이세요.", "트리가 1차시 UPGMA와 모양이 조금 다를 수 있습니다. 묶이는 관계(위상)를 비교하세요."],
             "record": [{"q": "부트스트랩 값 95의 의미는?", "a": "자료를 무작위로 다시 뽑아 계통수를 500번 그렸을 때 그 묶음이 95% 나타났다는 뜻으로, 그 묶음을 믿을 만하다는 근거입니다."}]},
            {"id": "web", "title": "(설치가 안 될 때) 웹으로 계통수 그리기", "time": "15분", "goal": "설치 없이 같은 분석을 한다.",
             "link": {"label": "NGPhylogeny.fr 열기", "url": "https://ngphylogeny.fr/"},
             "do": [ui("NGPhylogeny.fr 열기") + "를 누릅니다.", ui("One Click") + " 워크플로를 고릅니다.", "cytb 6종 FASTA를 붙여 넣거나 파일을 올리고 실행합니다.", "결과의 트리 그림에서 사람과 가장 가까운 가지를 찾습니다."],
             "see": "Human이 Chimpanzee·Bonobo와 묶인 트리가 나옵니다."}
        ]}],
    "wrapup": {"table": {"head": ["비교", "cytb 차이(%)", "해석"], "rows": [["침팬지–보노보", "5.2", "가장 최근에 갈라짐"], ["사람–보노보 / 침팬지", "10.9 / 11.6", "사람의 가장 가까운 친척"], ["사람–고릴라", "12.4", "그다음"], ["사람–오랑우탄", "14.8", "아시아 대형 유인원"], ["사람–붉은털원숭이", "21.1", "구세계원숭이(바깥 무리)"]]},
               "think": [{"q": "유전자 하나(cytb)로 그린 계통수만 믿어도 될까요?", "a": "유전자마다 진화 역사가 조금씩 다를 수 있어(불완전 계통 분류), 여러 유전자나 유전체 전체로 확인하는 것이 좋습니다."}]},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–10분", "STEP 01 cytb 찾기"], ["10–15분", "STEP 02 파일 만들기"], ["15–40분", "STEP 03 UPGMA 시뮬레이터"], ["40–50분", "STEP 04 거리의 함정"]]}, {"part": "2차시", "rows": [["0–15분", "STEP 05 MEGA 정렬"], ["15–35분", "STEP 06 NJ + 부트스트랩"], ["35–50분", "비교·정리 (설치 불가 시 STEP 07)"]]}],
                "pitfalls": ["메모장 저장 시 확장자가 .fas.txt가 되는 경우가 많습니다. ‘파일 형식: 모든 파일’을 고르게 하세요.", "MEGA에서 유전 암호를 Standard로 두면 미토콘드리아 종결 코돈 때문에 경고가 납니다. Vertebrate Mitochondrial로 바꾸세요."],
                "sources": [{"label": "NCBI RefSeq 미토콘드리아 유전체", "note": "NC_012920, NC_001643, NC_001644, NC_011120, NC_001646, NC_005943의 CYTB"}, {"label": "MEGA (Kumar 외)", "url": "https://www.megasoftware.net/"}, {"label": "NGPhylogeny.fr", "url": "https://ngphylogeny.fr/"}, {"label": "거리 행렬", "note": "시뮬레이터의 거리는 정렬 없이 같은 위치 비교(p-distance)로 계산한 값"}]}
}
save(ph)
set_ready(['insulin', 'central-dogma', 'sickle', 'phylo'])
