"""#06~#20 에서 쓰는 사이트 화면 배치도."""
from tours import mock

# ---------------------------------------------------------------- ClinVar
CLINVAR = {
    "w": 650, "h": 340, "title": "ClinVar 검색 결과",
    "bg": mock(650, 340, [
        (0, 0, 650, 34, 'NCBI   ClinVar', 'head'),
        (16, 46, 480, 28, 'HBB c.20A>T', 'field'),
        (506, 46, 70, 28, 'Search', 'btn'),
        (16, 88, 618, 24, 'Variation | Gene(s) | Protein change | Condition(s) | Germline classification | Review status', 'row'),
        (16, 116, 618, 34, 'NM_000518.5(HBB):c.20A>T (p.Glu7Val)  |  HBB  |  E7V  |  Sickle cell disease  |  Pathogenic  |  ★★★☆', 'row'),
        (16, 154, 618, 30, 'NM_000518.5(HBB):c.19G>A (p.Glu7Lys)  |  HBB  |  E7K  |  Hemoglobin C disease |  Pathogenic  |  ★★★☆', 'row'),
        (16, 188, 618, 30, 'NM_000518.5(HBB):c.315+1G>A          |  HBB  |  —    |  beta Thalassemia    |  Pathogenic  |  ★★☆☆', 'row'),
        (16, 230, 300, 94, 'Filter 왼쪽 메뉴', 'panel'),
        (26, 254, 0, 0, 'Germline classification', 'text'),
        (26, 272, 0, 0, '  ☐ Pathogenic (1,842)', 'text'),
        (26, 290, 0, 0, '  ☐ Uncertain significance (3,517)', 'text'),
        (26, 308, 0, 0, '  ☐ Benign (921)', 'text'),
    ]),
    "steps": [
        {"box": [16, 46, 480, 28], "t": "검색창", "d": "유전자 이름만 넣어도 되고(<b>CFTR</b>), 변이까지 넣어도 됩니다(<b>HBB c.20A&gt;T</b>). rs 번호도 됩니다."},
        {"box": [16, 116, 618, 34], "t": "한 줄 = 변이 하나", "d": "변이 이름, 유전자, <b>Protein change</b>(아미노산 변화), <b>Condition</b>(관련 질병), 그리고 판정이 한 줄에 들어 있습니다."},
        {"box": [430, 88, 130, 96], "t": "Germline classification", "d": "오늘의 핵심 열입니다. <b>Pathogenic</b>(병원성) · <b>Likely pathogenic</b> · <b>Uncertain significance = VUS</b> · <b>Likely benign</b> · <b>Benign</b> 다섯 단계."},
        {"box": [556, 88, 78, 96], "t": "Review status (별)", "d": "판정이 얼마나 검증되었는지입니다. 별 1개는 한 기관의 제출, 별 3~4개는 여러 기관이 일치했거나 전문가 패널이 검토한 것입니다."},
        {"box": [16, 230, 300, 94], "t": "왼쪽 필터", "d": "분류별로 걸러 개수를 셀 수 있습니다. CFTR로 검색해 <b>VUS 개수</b>와 <b>Pathogenic 개수</b>를 비교해 보세요."},
    ],
}

# ---------------------------------------------------------------- AlphaFold DB
AFDB = {
    "w": 650, "h": 390, "title": "AlphaFold DB 항목 페이지",
    "bg": mock(650, 390, [
        (0, 0, 650, 34, 'AlphaFold Protein Structure Database', 'head'),
        (16, 46, 618, 40, 'Cellular tumor antigen p53  ·  Homo sapiens  ·  UniProt P04637', 'panel'),
        (16, 96, 300, 150, '3D 구조 보기', 'panel'),
        (28, 120, 276, 100, '(구조가 색으로 칠해져 보임)', 'row'),
        (330, 96, 304, 150, 'Model Confidence (pLDDT)', 'panel'),
        (342, 124, 280, 18, 'Very high (pLDDT > 90)', 'row'),
        (342, 146, 280, 18, 'Confident (90 > pLDDT > 70)', 'row'),
        (342, 168, 280, 18, 'Low (70 > pLDDT > 50)', 'row'),
        (342, 190, 280, 18, 'Very low (pLDDT < 50)', 'row'),
        (342, 216, 0, 0, 'Global pLDDT  75.06', 'text'),
        (16, 258, 618, 118, 'Predicted Aligned Error (PAE)', 'panel'),
        (120, 284, 180, 84, '(가로·세로 모두 잔기 번호인 정사각 그래프)', 'row'),
        (316, 284, 0, 0, '짙은 색 = 두 위치의 상대적 배치를', 'text'),
        (316, 302, 0, 0, '믿을 수 있음', 'text'),
        (316, 326, 0, 0, '밝은 색 = 상대적 배치를 믿을 수 없음', 'text'),
    ]),
    "steps": [
        {"box": [16, 46, 618, 40], "t": "무슨 단백질인가", "d": "이름, 생물, <b>UniProt 번호</b>가 있습니다. UniProt 번호(P04637)는 단백질의 등록번호로, 검색할 때 가장 확실합니다."},
        {"box": [16, 96, 300, 150], "t": "구조 보기", "d": "마우스로 돌리고 확대할 수 있습니다. 색은 아미노산마다의 <b>예측 신뢰도</b>를 나타냅니다 — 무지개색(2차 구조)이 아닙니다."},
        {"box": [330, 96, 304, 150], "t": "pLDDT 색 범례", "d": "<b>파랑 90 이상</b> 매우 신뢰 · <b>하늘색 70~90</b> 뼈대 신뢰 · <b>노랑 50~70</b> 낮음 · <b>주황 50 미만</b> 신뢰하지 않음. 주황이 많다고 실패가 아니라, 그 부분이 <b>원래 흐물흐물하다</b>는 뜻인 경우가 많습니다."},
        {"box": [16, 258, 618, 118], "t": "PAE 그래프", "d": "가로·세로가 모두 잔기 번호입니다. <b>대각선 위의 짙은 정사각형</b> = 그 구간이 하나의 단단한 덩어리(도메인). 정사각형 <b>바깥이 밝으면</b> 그 덩어리와 나머지가 어떻게 배치되는지는 믿을 수 없다는 뜻입니다."},
        {"box": [330, 206, 160, 24], "t": "Global pLDDT", "d": "전체 평균 신뢰도입니다. p53은 75 안팎인데, 잘 접힌 도메인과 흐물흐물한 구간이 섞여 있어 평균이 중간쯤 나옵니다."},
    ],
}

# ---------------------------------------------------------------- AlphaFold Server
AFSERVER = {
    "w": 640, "h": 380, "title": "AlphaFold Server",
    "bg": mock(640, 380, [
        (0, 0, 640, 34, 'AlphaFold Server   (구글 계정 로그인 필요)', 'head'),
        (16, 46, 618, 44, 'Jobs remaining today:  18 / 20', 'panel'),
        (16, 100, 618, 96, 'Entity 1', 'panel'),
        (26, 124, 150, 26, 'Protein ▾', 'field'),
        (186, 124, 436, 26, 'GIVEQCCTSICSLYQLENYCN', 'field'),
        (26, 158, 150, 26, 'Copies: 1', 'field'),
        (16, 206, 180, 28, '+ Add entity', 'tab'),
        (16, 244, 618, 44, 'Job name', 'panel'),
        (26, 262, 300, 20, 'insulin_A_plus_B', 'row'),
        (16, 300, 230, 32, 'Continue and preview job', 'btn'),
        (260, 300, 180, 32, 'Confirm and submit', 'btn'),
        (16, 344, 0, 0, '결과: pTM 0.82   ipTM 0.86   (History 탭에서 확인)', 'text'),
    ]),
    "steps": [
        {"box": [16, 46, 618, 44], "t": "남은 작업 수", "d": "하루에 돌릴 수 있는 수가 정해져 있습니다. <b>학생 전원이 각자 돌리기는 어렵습니다</b> — 교사 계정으로 시연하거나 조별 1건으로 운영하세요."},
        {"box": [26, 124, 150, 26], "t": "Entity type", "d": "넣을 분자의 종류입니다. Protein · DNA · RNA · Ligand · Ion 중에서 고릅니다. 인슐린 사슬은 Protein입니다."},
        {"box": [186, 124, 436, 26], "t": "서열 칸", "d": "아미노산 한 글자 서열을 그대로 붙여 넣습니다. FASTA의 <b>&gt;</b> 이름표 줄은 넣지 않습니다."},
        {"box": [16, 206, 180, 28], "t": "Add entity — 복합체의 핵심", "d": "이 버튼을 눌러 사슬을 <b>하나 더</b> 추가하면 두 사슬을 함께 예측합니다. 따로 넣을 때와 결과가 어떻게 달라지는지가 오늘의 관찰 대상입니다."},
        {"box": [16, 300, 424, 32], "t": "제출은 두 단계", "d": "<b>Continue and preview job</b>으로 입력을 확인한 뒤 <b>Confirm and submit</b>을 눌러야 작업이 들어갑니다. 한 번에 제출되지 않으니 당황하지 마세요."},
        {"box": [16, 336, 400, 20], "t": "결과에서 볼 숫자", "d": "<b>pTM</b>은 구조 전체, <b>ipTM</b>은 사슬끼리의 배치 신뢰도입니다. 복합체에서는 ipTM이 중요하고, <b>0.8 이상이면 신뢰할 만하고</b>, 0.6 미만이면 결합을 믿기 어렵습니다."},
    ],
}

# ---------------------------------------------------------------- MEGA
MEGA = {
    "w": 640, "h": 370, "title": "MEGA 12 (설치해서 쓰는 프로그램)",
    "bg": mock(640, 370, [
        (0, 0, 640, 30, 'MEGA 12', 'head'),
        (16, 38, 100, 26, 'Align', 'tab'),
        (120, 38, 110, 26, 'Phylogeny', 'tab'),
        (234, 38, 100, 26, 'Distance', 'tab'),
        (338, 38, 100, 26, 'Models', 'tab'),
        (16, 76, 618, 110, '1단계 · Alignment Explorer (Align 메뉴에서 열림)', 'panel'),
        (26, 102, 598, 18, 'Human         ATGACCCCAATACGCAAAATTAACCCCCTAATAAAATTAATTAACCACTCA', 'row'),
        (26, 124, 598, 18, 'Chimpanzee    ATGACCCCGATACGCAAAACTAACCCACTAATAAAATTAATTAACCACTCA', 'row'),
        (26, 146, 598, 18, 'Gorilla       ATGACCCCAATACGCAAAACCAACCCCCTAATAAAACTAATTAACCACTCA', 'row'),
        (16, 198, 618, 60, '2단계 · Phylogeny → Construct/Test Neighbor-Joining Tree', 'panel'),
        (26, 224, 280, 22, 'Test of Phylogeny:  Bootstrap method  (500)', 'row'),
        (314, 224, 290, 22, 'Substitution Model:  Kimura 2-parameter', 'row'),
        (16, 270, 618, 86, '3단계 · 완성된 계통수', 'panel'),
        (40, 296, 0, 0, '      ┌── Human', 'text'),
        (40, 314, 0, 0, '   ┌──┤ 99', 'text'),
        (40, 332, 0, 0, '   │  └── Chimpanzee', 'text'),
    ]),
    "steps": [
        {"box": [16, 38, 100, 26], "t": "Align 메뉴부터", "d": "<b>Align → Edit/Build Alignment → Retrieve sequences from a file</b>로 저장해 둔 .fas 파일을 엽니다. 처음 쓸 때 가장 헷갈리는 곳입니다."},
        {"box": [16, 76, 618, 110], "t": "Alignment Explorer", "d": "별도 창이 열립니다. 여기서 <b>Alignment → Align by MUSCLE</b>을 눌러 정렬한 뒤, <b>Data → Phylogenetic Analysis</b>로 메인 창에 넘깁니다."},
        {"box": [26, 216, 280, 30], "t": "Bootstrap 설정", "d": "<b>Test of Phylogeny</b>를 Bootstrap method로, 반복을 500으로 둡니다. 느리면 100으로 줄여도 수업에는 충분합니다."},
        {"box": [314, 216, 290, 30], "t": "치환 모델", "d": "<b>Kimura 2-parameter</b>를 고릅니다. 같은 자리에 돌연변이가 여러 번 일어난 것을 보정해 주는 모델입니다. 1차시에서 손으로 한 계산에는 이 보정이 없었습니다."},
        {"box": [16, 270, 618, 86], "t": "가지 옆 숫자 = 부트스트랩", "d": "자료를 무작위로 다시 뽑아 계통수를 500번 그렸을 때 그 묶음이 몇 % 나타났는지입니다. <b>70 이상이면 믿을 만</b>, 95 이상이면 매우 강한 근거로 봅니다."},
    ],
}

# ---------------------------------------------------------------- Primer-BLAST
PRIMERBLAST = {
    "w": 650, "h": 380, "title": "Primer-BLAST",
    "bg": mock(650, 380, [
        (0, 0, 650, 34, 'NCBI   Primer designing tool (Primer-BLAST)', 'head'),
        (16, 46, 618, 76, 'PCR Template', 'panel'),
        (26, 70, 598, 44, 'ATGAGTAAAGGAGAAGAACTTTTCACTGGAGTTGTCCCAATTCTTGTTGAATTAGATGGT…', 'field'),
        (16, 132, 618, 60, 'Primer Parameters', 'panel'),
        (26, 156, 170, 26, 'PCR product size  Min 300', 'field'),
        (206, 156, 150, 26, 'Max 600', 'field'),
        (366, 156, 250, 26, 'Primer melting temp  57.0 ~ 63.0', 'field'),
        (16, 202, 618, 66, 'Primer Pair Specificity Checking Parameters', 'panel'),
        (26, 228, 280, 26, 'Database:  Refseq mRNA', 'field'),
        (316, 228, 300, 26, 'Organism:  Homo sapiens', 'field'),
        (16, 278, 150, 32, 'Get Primers', 'btn'),
        (16, 324, 618, 44, '결과: Primer pair 1', 'panel'),
        (26, 346, 598, 16, 'Forward  CTGTCAGTGGAGAGGGTGAAG   Tm 59.4   GC% 57.1   Product length 420', 'text'),
    ]),
    "steps": [
        {"box": [26, 70, 598, 44], "t": "PCR Template", "d": "증폭하고 싶은 구간이 들어 있는 서열을 붙여 넣습니다. 등록번호만 넣어도 됩니다."},
        {"box": [26, 148, 330, 34], "t": "산물 크기 범위", "d": "원하는 PCR 산물 길이입니다. 전기영동으로 확인하기 좋은 <b>300~600 bp</b>가 수업에 적당합니다."},
        {"box": [366, 148, 250, 34], "t": "Tm 범위", "d": "프라이머가 붙는 온도 범위입니다. 기본값(약 57~63°C)을 그대로 두면 됩니다. 두 프라이머의 Tm이 비슷해야 한다는 조건도 자동으로 맞춰 줍니다."},
        {"box": [16, 202, 618, 66], "t": "특이성 검사 — 이것이 핵심", "d": "설계한 프라이머가 <b>엉뚱한 유전자에도 붙는지</b> 자동으로 BLAST 검색합니다. Organism을 Homo sapiens로 두면 사람 유전체에서 비특이 증폭이 생기는지 확인해 줍니다."},
        {"box": [16, 324, 618, 44], "t": "결과 읽기", "d": "쌍마다 <b>서열 · Tm · GC% · 산물 길이</b>가 나옵니다. 위에 있을수록 조건을 잘 만족한 쌍입니다. 시뮬레이터에 넣어 숫자를 직접 확인해 보세요."},
    ],
}

# ---------------------------------------------------------------- SwissDock
SWISSDOCK = {
    "w": 640, "h": 360, "title": "SwissDock",
    "bg": mock(640, 360, [
        (0, 0, 640, 34, 'SwissDock', 'head'),
        (16, 46, 618, 76, 'Target (표적 단백질)', 'panel'),
        (26, 72, 200, 26, 'PDB ID:  4PH9', 'field'),
        (236, 72, 230, 26, '또는 파일 업로드', 'field'),
        (26, 100, 400, 16, '☑ Remove existing ligands  (원래 들어 있던 약을 빼기)', 'text'),
        (16, 132, 618, 72, 'Ligand (붙일 분자)', 'panel'),
        (26, 158, 380, 26, 'SMILES:  CC(C)Cc1ccc(cc1)C(C)C(=O)O', 'field'),
        (416, 158, 200, 26, '또는 이름으로 검색', 'field'),
        (16, 214, 618, 64, 'Docking method', 'panel'),
        (26, 240, 240, 24, '◉ AutoDock Vina  (빠름)', 'row'),
        (276, 240, 240, 24, '○ Attracting Cavities  (정확)', 'row'),
        (16, 290, 130, 32, 'Submit', 'btn'),
        (16, 334, 0, 0, '결과: 자세마다 결합 에너지(kcal/mol)가 점수 순으로', 'text'),
    ]),
    "steps": [
        {"box": [26, 72, 200, 26], "t": "표적 넣기", "d": "PDB ID를 넣으면 구조를 가져옵니다. 내가 만든 모델 파일을 올릴 수도 있습니다(#20에서 그렇게 합니다)."},
        {"box": [26, 94, 400, 22], "t": "원래 리간드 제거 — 꼭 확인", "d": "4PH9에는 이미 이부프로펜이 들어 있습니다. <b>빼지 않으면 답이 적힌 시험지</b>를 푸는 셈이 됩니다. 공정하게 평가하려면 빈 주머니에 다시 넣어야 합니다."},
        {"box": [26, 158, 380, 26], "t": "리간드 넣기", "d": "<b>SMILES</b>는 분자 구조를 글자로 적는 표준 표기법입니다. 매뉴얼의 복사 버튼에 준비되어 있습니다. 이름으로 검색해도 됩니다."},
        {"box": [26, 232, 490, 32], "t": "도킹 방법", "d": "<b>AutoDock Vina</b>는 빠르고, <b>Attracting Cavities</b>는 더 정확하지만 오래 걸립니다. 수업에서는 Vina를 권합니다."},
        {"box": [16, 326, 500, 22], "t": "결과", "d": "여러 <b>자세(pose)</b>가 점수 순으로 나옵니다. 결합 에너지는 <b>음수가 클수록</b> 강한 결합 예측입니다. 다만 점수가 좋아도 자세가 틀릴 수 있어, 실제 구조와 비교해 채점해야 합니다."},
    ],
}

# ---------------------------------------------------------------- SWISS-MODEL
SWISSMODEL = {
    "w": 640, "h": 350, "title": "SWISS-MODEL",
    "bg": mock(640, 350, [
        (0, 0, 640, 34, 'SWISS-MODEL   Interactive Workspace', 'head'),
        (16, 46, 618, 80, 'Target Sequence', 'panel'),
        (26, 72, 598, 44, 'PQITLWQRPLVTIKIGGQLKEALLDTGADDTVLEEMSLPGRWKPKMIGGIGGFIKVRQYDQ…', 'field'),
        (16, 136, 300, 30, 'Project Title:  HIV_protease', 'field'),
        (16, 178, 150, 32, 'Build Model', 'btn'),
        (16, 222, 618, 112, '결과 · Model Results', 'panel'),
        (26, 248, 598, 22, 'Template:  1HSG.1.A    Seq Identity  99.0%    Coverage 1.00', 'row'),
        (26, 276, 290, 22, 'GMQE  0.92', 'row'),
        (326, 276, 290, 22, 'QMEANDisCo Global  0.88 ± 0.05', 'row'),
        (26, 304, 598, 20, '[ Download PDB ]   [ Download mmCIF ]', 'row'),
    ]),
    "steps": [
        {"box": [26, 72, 598, 44], "t": "서열만 넣으면 됩니다", "d": "아미노산 한 글자 서열을 붙여 넣습니다. 나머지는 자동입니다 — 비슷한 구조(주형)를 데이터베이스에서 찾아 그 틀에 내 서열을 얹는 방식입니다."},
        {"box": [26, 240, 598, 30], "t": "Template — 무엇을 베꼈나", "d": "쓰인 주형의 PDB ID와 <b>서열 일치율</b>입니다. 일치율이 높을수록 믿을 만합니다. HIV 단백질분해효소는 구조가 수백 개 있어 거의 100%가 나옵니다 — 진짜 미지의 단백질에서는 이 숫자가 훨씬 낮습니다."},
        {"box": [26, 268, 290, 30], "t": "GMQE", "d": "0~1 사이의 전체 품질 예상치입니다. <b>0.7 이상이면 쓸 만</b>하다고 봅니다."},
        {"box": [326, 268, 290, 30], "t": "QMEANDisCo", "d": "역시 0~1의 품질 점수인데, 모델의 각 부분이 얼마나 그럴듯한지 따로 평가한 값입니다. 두 점수가 모두 높아야 안심할 수 있습니다."},
        {"box": [26, 296, 598, 24], "t": "PDB로 내려받기", "d": "다음 단계(도킹)에서 이 파일을 표적으로 올립니다. <b>꼭 내려받아 두세요.</b>"},
    ],
}

# ---------------------------------------------------------------- BOLD
BOLD = {
    "w": 640, "h": 330, "title": "BOLD ID Engine",
    "bg": mock(640, 330, [
        (0, 0, 640, 34, 'BOLD Systems   Barcode ID Engine', 'head'),
        (16, 46, 618, 66, 'Select a reference library', 'panel'),
        (26, 72, 280, 26, '◉ ANIMAL LIBRARY (species)', 'row'),
        (316, 72, 280, 26, '○ PLANT  /  ○ FUNGI', 'row'),
        (16, 122, 618, 86, 'Paste sequences here', 'panel'),
        (26, 148, 598, 50, '>sample_A\nACTTTATTTTATTTTTGGTGCCTGAGCCGGAATAGTAGGCACAGCCCTAAGCCT…', 'field'),
        (16, 218, 130, 32, 'Identify', 'btn'),
        (16, 262, 618, 60, '결과', 'panel'),
        (26, 286, 598, 24, 'Lepidocybium flavobrunneum   Similarity 100%   Escolar   (COI-5P)', 'row'),
    ]),
    "steps": [
        {"box": [26, 72, 280, 26], "t": "라이브러리 고르기 — 먼저 할 일", "d": "무엇을 동정할지에 따라 참조 자료가 다릅니다. 물고기는 <b>ANIMAL LIBRARY</b>입니다. 식물은 rbcL·matK, 균류는 ITS를 쓰므로 라이브러리가 따로 있습니다."},
        {"box": [26, 148, 598, 50], "t": "서열 붙여 넣기", "d": "FASTA 형식 그대로 넣습니다. 여러 개를 한 번에 넣어도 됩니다. COI 약 650염기가 표준 바코드입니다."},
        {"box": [16, 218, 130, 32], "t": "Identify", "d": "누르면 참조 바코드와 비교해 가장 비슷한 종을 찾아 줍니다. 몇 초에서 1분쯤 걸립니다."},
        {"box": [16, 262, 618, 60], "t": "결과 읽기", "d": "<b>종 이름</b>과 <b>Similarity(유사도)</b>가 핵심입니다. 보통 <b>98% 이상이면 같은 종</b>으로 봅니다. 다만 아주 가까운 종끼리는 바코드만으로 구별이 어려울 수 있습니다."},
    ],
}

# ---------------------------------------------------------------- Nextstrain
NEXTSTRAIN = {
    "w": 660, "h": 360, "title": "Nextstrain",
    "bg": mock(660, 360, [
        (0, 0, 660, 30, 'Nextstrain / ncov / open / global', 'head'),
        (10, 38, 150, 306, '왼쪽 설정 패널', 'panel'),
        (18, 64, 134, 24, 'Dataset', 'row'),
        (18, 96, 134, 24, 'Color By  ▾', 'row'),
        (18, 124, 134, 20, '  Clade', 'row'),
        (18, 146, 134, 20, '  Genotype', 'row'),
        (18, 174, 134, 24, 'Gene:  S', 'row'),
        (18, 202, 134, 24, 'Position:  501', 'row'),
        (18, 238, 134, 24, 'Date Range', 'row'),
        (170, 38, 480, 200, '계통수 (가로축 = 날짜)', 'panel'),
        (190, 76, 0, 0, '  ╭─── 21K (Omicron)', 'text'),
        (190, 100, 0, 0, '╭─┤', 'text'),
        (190, 124, 0, 0, '│ ╰─── 21L', 'text'),
        (190, 150, 0, 0, '┤', 'text'),
        (190, 174, 0, 0, '╰───── 21J (Delta)', 'text'),
        (170, 248, 480, 96, '지도 / 빈도 그래프', 'panel'),
    ]),
    "steps": [
        {"box": [170, 38, 480, 200], "t": "계통수 — 가로축은 날짜", "d": "점 하나가 바이러스 유전체 하나입니다. 왼쪽이 초기, 오른쪽이 최근이고, 가지가 갈라진 지점이 새 변이주가 생긴 시점입니다."},
        {"box": [18, 88, 134, 32], "t": "Color By — 가장 중요한 메뉴", "d": "점의 색을 무엇으로 칠할지 정합니다. 기본은 <b>Clade</b>(변이주 계보)입니다. 여기를 바꿔 가며 보는 것이 Nextstrain 사용법의 전부라고 해도 됩니다."},
        {"box": [18, 140, 134, 26], "t": "Genotype 고르기", "d": "특정 <b>아미노산 자리</b>의 값으로 색칠합니다. 어떤 변이가 언제부터 퍼졌는지 눈으로 볼 수 있습니다."},
        {"box": [18, 166, 134, 68], "t": "Gene과 Position", "d": "Genotype을 고르면 나타납니다. Gene에 <b>S</b>(스파이크), Position에 <b>501</b>을 넣으면 501번 아미노산이 N인 가지와 Y인 가지가 다른 색이 됩니다."},
        {"box": [170, 248, 480, 96], "t": "아래쪽 지도와 그래프", "d": "어느 지역에서 채집된 유전체인지, 시간에 따라 각 변이주의 비율이 어떻게 변했는지 보여 줍니다. 화면이 무거우면 접어 두세요."},
    ],
}

# ---------------------------------------------------------------- STRING
STRING = {
    "w": 650, "h": 360, "title": "STRING",
    "bg": mock(650, 360, [
        (0, 0, 650, 34, 'STRING   functional protein association networks', 'head'),
        (16, 46, 618, 76, 'Protein by Name', 'panel'),
        (26, 72, 280, 26, 'Protein Name:  TP53', 'field'),
        (316, 72, 300, 26, 'Organism:  Homo sapiens', 'field'),
        (16, 132, 110, 30, 'SEARCH', 'btn'),
        (16, 174, 618, 108, '네트워크 그림', 'panel'),
        (300, 214, 0, 0, '●TP53', 'text'),
        (210, 196, 0, 0, '●MDM2', 'text'),
        (390, 196, 0, 0, '●CDKN1A', 'text'),
        (210, 250, 0, 0, '●ATM', 'text'),
        (390, 250, 0, 0, '●BAX', 'text'),
        (16, 292, 150, 26, 'Legend', 'tab'),
        (170, 292, 150, 26, 'Settings', 'tab'),
        (324, 292, 150, 26, 'Analysis', 'tab'),
        (16, 326, 0, 0, 'Analysis 탭 → KEGG Pathways / GO Biological Process 표', 'text'),
    ]),
    "steps": [
        {"box": [26, 72, 280, 26], "t": "단백질 이름", "d": "유전자 이름을 넣습니다(TP53). 여러 개를 한꺼번에 넣으려면 왼쪽 메뉴의 <b>Multiple proteins</b>를 씁니다."},
        {"box": [316, 72, 300, 26], "t": "Organism — 빠뜨리기 쉬움", "d": "비워 두면 다른 생물의 같은 이름 단백질이 섞여 나옵니다. <b>Homo sapiens</b>를 꼭 지정하세요. 가장 흔한 실수입니다."},
        {"box": [16, 174, 618, 108], "t": "네트워크 그림", "d": "동그라미가 단백질, 선이 관계입니다. <b>선이 굵을수록 근거가 강합니다.</b> 동그라미를 끌어 옮길 수 있고, 선에 마우스를 올리면 무슨 근거인지 나옵니다(실험·같은 경로·논문 동시 등장 등)."},
        {"box": [324, 292, 150, 26], "t": "Analysis 탭 — 오늘의 목표", "d": "네트워크 아래에 있습니다. 여기서 <b>기능 농축 분석</b> 표를 봅니다. 내 유전자 목록에 어떤 경로가 우연보다 많이 들어 있는지 통계로 알려 줍니다."},
        {"box": [16, 318, 540, 24], "t": "농축 분석 표에서 볼 것", "d": "<b>strength</b>는 얼마나 많이 몰려 있는지, <b>FDR</b>(false discovery rate)은 우연일 확률입니다. FDR이 작을수록 의미 있습니다. 보통 0.05보다 작은 것만 봅니다."},
    ],
}

# ---------------------------------------------------------------- CHOPCHOP
CHOPCHOP = {
    "w": 650, "h": 350, "title": "CHOPCHOP",
    "bg": mock(650, 350, [
        (0, 0, 650, 34, 'CHOPCHOP', 'head'),
        (16, 46, 618, 90, '표적 입력', 'panel'),
        (26, 72, 280, 26, 'CCR5', 'field'),
        (26, 104, 180, 24, 'In:  Homo sapiens (hg38)', 'row'),
        (216, 104, 160, 24, 'For:  knock-out', 'row'),
        (386, 104, 230, 24, 'Using:  CRISPR/Cas9', 'row'),
        (16, 146, 170, 32, 'Find Target Sites', 'btn'),
        (16, 190, 618, 148, '결과 표', 'panel'),
        (26, 214, 598, 22, 'Rank | Target sequence | Genomic location | Strand | GC% | Self-compl | MM0 MM1 MM2 MM3 | Efficiency', 'row'),
        (26, 240, 598, 22, '  1   GTCATCCTCATCCTGATAAA   chr3:46373...   +   40   0   0  0  0  3   0.68', 'row'),
        (26, 266, 598, 22, '  2   AGTCAGTATCAATTCTGGAA   chr3:46373...   −   35   0   0  0  1  8   0.64', 'row'),
        (26, 292, 598, 22, '  3   TCATCCTCATCCTGATAAAC   chr3:46373...   +   40   0   0  0  2  12  0.61', 'row'),
    ]),
    "steps": [
        {"box": [26, 72, 280, 26], "t": "표적 입력", "d": "유전자 이름(CCR5)을 넣으면 됩니다. 이름으로 못 찾으면 서열을 직접 붙여 넣는 탭을 쓰세요."},
        {"box": [26, 96, 590, 40], "t": "세 가지 설정", "d": "<b>In</b>은 생물과 유전체 버전(hg38), <b>For</b>는 목적(knock-out = 유전자 끄기), <b>Using</b>은 어떤 가위를 쓸지입니다. 수업에서는 CRISPR/Cas9 그대로 둡니다."},
        {"box": [26, 206, 598, 30], "t": "결과 표의 열 이름", "d": "왼쪽부터 순위, 가이드 서열, 유전체 위치, 가닥, GC%, 자기 상보, <b>MM0~MM3</b>, 효율 점수입니다."},
        {"box": [380, 206, 150, 110], "t": "MM0 MM1 MM2 MM3 — off-target", "d": "<b>불일치 개수별로 유전체에 비슷한 자리가 몇 곳 있는지</b>입니다. MM0은 완전히 같은 자리 수 — 표적 말고 또 있으면 큰일입니다. <b>MM0·MM1이 0</b>인 가이드를 골라야 합니다."},
        {"box": [530, 206, 90, 110], "t": "Efficiency", "d": "얼마나 잘 자를지 예측한 점수입니다. 높을수록 좋지만, <b>효율만 보고 고르면 안 됩니다</b> — off-target이 많은 가이드는 점수가 높아도 탈락입니다."},
    ],
}

# ---------------------------------------------------------------- MEGA 분리
MEGA_ALIGN = {"w": MEGA["w"], "h": 200, "title": "MEGA 12 — 정렬까지",
              "bg": mock(640, 200, [
                  (0, 0, 640, 30, 'MEGA 12', 'head'),
                  (16, 38, 100, 26, 'Align', 'tab'),
                  (120, 38, 110, 26, 'Phylogeny', 'tab'),
                  (16, 76, 618, 110, 'Alignment Explorer (별도 창)', 'panel'),
                  (26, 102, 598, 18, 'Human         ATGACCCCAATACGCAAAACTAACCCCCTAATAAAATTAATTAACCACTCA', 'row'),
                  (26, 124, 598, 18, 'Chimpanzee    ATGACCCCGACACGCAAAATTAACCCACTAATAAAATTAATTAATCACTCA', 'row'),
                  (26, 146, 598, 18, 'Gorilla       ATGACCCCTATACGCAAAACTAACCCACTAGCAAAACTAATTAACCACTCA', 'row'),
              ]),
              "steps": [
                  {"box": [16, 38, 100, 26], "t": "Align 메뉴부터", "d": "<b>Align → Edit/Build Alignment → Retrieve sequences from a file</b>로 저장해 둔 .fas 파일을 엽니다. 처음 쓸 때 가장 헷갈리는 곳입니다."},
                  {"box": [16, 76, 618, 110], "t": "Alignment Explorer는 별도 창", "d": "메인 창이 아닌 <b>새 창</b>이 열립니다. 창을 잃어버렸다고 생각하기 쉬우니 작업 표시줄을 확인하세요."},
                  {"box": [26, 96, 598, 90], "t": "정렬 실행", "d": "<b>Alignment → Align by MUSCLE</b>(DNA는 ClustalW도 가능)을 누르고 기본값으로 OK. 끝나면 <b>Data → Phylogenetic Analysis</b>로 메인 창에 넘깁니다."},
              ]}

MEGA_TREE = {"w": 640, "h": 240, "title": "MEGA 12 — 계통수 그리기",
             "bg": mock(640, 240, [
                 (0, 0, 640, 30, 'MEGA 12', 'head'),
                 (16, 38, 130, 26, 'Phylogeny ▾', 'tab'),
                 (16, 74, 618, 68, 'Construct/Test Neighbor-Joining Tree — 설정 창', 'panel'),
                 (26, 100, 280, 24, 'Test of Phylogeny:  Bootstrap method', 'row'),
                 (26, 112, 280, 22, 'No. of Bootstrap Replications:  500', 'row'),
                 (314, 100, 290, 24, 'Substitution Model:  Kimura 2-parameter', 'row'),
                 (314, 112, 290, 22, 'Gaps/Missing Data:  Pairwise deletion', 'row'),
                 (16, 154, 618, 76, '결과 계통수', 'panel'),
                 (46, 178, 0, 0, '      ┌── 사람', 'text'),
                 (46, 196, 0, 0, '   ┌──┤ 99', 'text'),
                 (46, 214, 0, 0, '   │  └── 침팬지', 'text'),
             ]),
             "steps": [
                 {"box": [16, 38, 130, 26], "t": "Phylogeny 메뉴", "d": "<b>Construct/Test Neighbor-Joining Tree</b>를 고릅니다. NJ는 거리 기반이라 빠르고, 수업 시간에 바로 결과가 나옵니다."},
                 {"box": [26, 92, 280, 42], "t": "Bootstrap 켜기", "d": "<b>Test of Phylogeny</b>를 Bootstrap method로 바꾸고 반복을 500으로 둡니다. 느리면 100으로 줄여도 수업에는 충분합니다. 이것을 켜지 않으면 가지 옆 숫자가 나오지 않습니다."},
                 {"box": [314, 92, 290, 42], "t": "치환 모델", "d": "<b>Kimura 2-parameter</b>를 고릅니다. 같은 자리에 돌연변이가 여러 번 일어난 것을 보정해 주는 모델입니다 — 손으로 센 거리에는 이 보정이 없었습니다."},
                 {"box": [16, 154, 618, 76], "t": "가지 옆 숫자 = 부트스트랩", "d": "자료를 무작위로 다시 뽑아 계통수를 500번 그렸을 때 그 묶음이 몇 % 나타났는지입니다. <b>70 이상이면 믿을 만</b>, 95 이상이면 매우 강한 근거로 봅니다. 숫자가 낮은 가지는 '모른다'는 뜻으로 읽어야 합니다."},
             ]}

# ---------------------------------------------------------------- Nextstrain 빈도 패널
NEXTSTRAIN_FREQ = {
    "w": 640, "h": 300, "title": "Nextstrain — 변이주 빈도 그래프",
    "bg": mock(640, 300, [
        (0, 0, 640, 30, 'Nextstrain  ·  아래로 내리면 나오는 Frequencies 패널', 'head'),
        (16, 40, 618, 190, 'Variant frequencies over time', 'panel'),
        (40, 66, 0, 0, '100%┤', 'text'),
        (56, 76, 540, 36, '21J (Delta) — 넓다가 줄어듦', 'row'),
        (56, 114, 540, 52, '21K (Omicron BA.1) — 급격히 넓어짐', 'row'),
        (56, 168, 540, 34, '21L (BA.2) — 뒤이어 넓어짐', 'row'),
        (40, 210, 0, 0, '  0%┤', 'text'),
        (56, 214, 540, 14, '2021-10        2021-12        2022-02        2022-04', 'row'),
        (16, 244, 618, 46, '읽는 법', 'panel'),
        (26, 266, 0, 0, '세로 두께 = 그 시점에 그 변이주가 차지한 비율 (합이 100%)', 'text'),
    ]),
    "steps": [
        {"box": [16, 40, 618, 190], "t": "쌓은 면적 그래프", "d": "어느 한 시점에서 <b>세로로 자른 두께</b>가 그 변이주의 비율입니다. 전체를 합하면 늘 100%가 됩니다."},
        {"box": [56, 76, 540, 36], "t": "줄어드는 띠", "d": "델타처럼 <b>두께가 얇아지는</b> 변이주는 밀려나고 있다는 뜻입니다. 사라진 것이 아니라 비율이 줄어든 것입니다."},
        {"box": [56, 114, 540, 52], "t": "넓어지는 띠 = 교체", "d": "오미크론처럼 <b>몇 주 만에 띠가 급격히 두꺼워</b>지면 기존 변이주를 밀어낸 것입니다. 이것이 '우세종이 바뀌었다'는 말의 실제 모습입니다."},
        {"box": [56, 208, 540, 22], "t": "가로축은 날짜", "d": "교체가 <b>얼마나 빨리</b> 일어났는지를 가로 길이로 읽습니다. 오미크론 교체는 약 6주 만에 일어났습니다."},
        {"box": [16, 244, 618, 46], "t": "비율과 환자 수는 다릅니다", "d": "이 그래프는 <b>비율</b>만 보여 줍니다. 비율이 늘어도 전체 환자 수는 줄 수 있고 그 반대일 수도 있습니다. 두 가지를 섞어 말하지 않도록 주의하세요."},
    ],
}

# ---------------------------------------------------------------- RCSB 검색
RCSB_SEARCH = {
    "w": 650, "h": 320, "title": "RCSB PDB 검색",
    "bg": mock(650, 320, [
        (0, 0, 650, 34, 'RCSB PDB', 'head'),
        (16, 46, 500, 30, 'hemoglobin', 'field'),
        (524, 46, 100, 30, '검색', 'btn'),
        (16, 88, 180, 220, '왼쪽 필터', 'panel'),
        (26, 112, 0, 0, 'Organism', 'text'),
        (26, 130, 0, 0, '  Homo sapiens (412)', 'text'),
        (26, 154, 0, 0, 'Experimental Method', 'text'),
        (26, 172, 0, 0, '  X-RAY (1,803)', 'text'),
        (26, 190, 0, 0, '  EM (55)', 'text'),
        (26, 214, 0, 0, 'Resolution', 'text'),
        (26, 232, 0, 0, '  0 – 2.0 Å (640)', 'text'),
        (26, 256, 0, 0, 'Polymer Entity Type', 'text'),
        (26, 274, 0, 0, '  Protein (2,210)', 'text'),
        (206, 88, 428, 72, '4HHB · THE CRYSTAL STRUCTURE OF HUMAN DEOXYHAEMOGLOBIN', 'panel'),
        (216, 116, 408, 18, 'Homo sapiens · X-RAY · 1.74 Å · 1984', 'row'),
        (216, 136, 408, 16, 'Chains: A, B, C, D   Ligands: HEM', 'text'),
        (206, 170, 428, 64, '1GZX · OXY T STATE HAEMOGLOBIN', 'panel'),
        (216, 196, 408, 18, 'Homo sapiens · X-RAY · 2.10 Å · 2002', 'row'),
        (206, 244, 428, 64, '2HHB · DEOXYHAEMOGLOBIN (2.0 Å)', 'panel'),
    ]),
    "steps": [
        {"box": [16, 46, 500, 30], "t": "이름으로 검색", "d": "단백질 이름을 영어로 넣습니다(hemoglobin, insulin, lysozyme). PDB ID를 알면 그것만 넣는 게 가장 빠릅니다."},
        {"box": [16, 96, 180, 80], "t": "Organism 필터", "d": "같은 단백질이라도 사람·말·돼지 구조가 섞여 나옵니다. <b>Homo sapiens</b>로 걸러야 사람 것만 봅니다."},
        {"box": [16, 146, 180, 60], "t": "실험 방법", "d": "<b>X-RAY</b>(결정학)가 가장 많고 해상도가 좋습니다. <b>EM</b>(전자현미경)은 큰 복합체에 강합니다. NMR은 작은 단백질에 씁니다."},
        {"box": [16, 206, 180, 50], "t": "Resolution — 고를 때의 핵심", "d": "숫자가 <b>작을수록</b> 선명합니다. <b>2.0 Å 이하</b>면 원자 하나하나가 잘 보입니다. 3 Å을 넘으면 곁사슬 방향을 단정하기 어렵습니다."},
        {"box": [206, 88, 428, 72], "t": "결과 카드 읽기", "d": "제목·생물·방법·해상도·연도가 한눈에 나옵니다. 같은 단백질의 구조가 수십 개 있으면 <b>해상도가 좋고 내가 보려는 상태</b>(산소가 붙은 것/안 붙은 것)인 것을 고릅니다."},
    ],
}

# ---------------------------------------------------------------- AlphaFold Server 여러 사슬
AFSERVER_MULTI = {
    "w": 640, "h": 330, "title": "AlphaFold Server — 복합체 설정",
    "bg": mock(640, 330, [
        (0, 0, 640, 30, 'AlphaFold Server  ·  Entity 두 개 넣기', 'head'),
        (16, 40, 618, 80, 'Entity 1', 'panel'),
        (26, 62, 130, 24, 'Protein ▾', 'field'),
        (166, 62, 456, 24, 'GIVEQCCTSICSLYQLENYCN   (A사슬 21개)', 'field'),
        (26, 92, 130, 24, 'Copies: 1', 'field'),
        (16, 130, 618, 80, 'Entity 2', 'panel'),
        (26, 152, 130, 24, 'Protein ▾', 'field'),
        (166, 152, 456, 24, 'FVNQHLCGSHLVEALYLVCGERGFFYTPKT   (B사슬 30개)', 'field'),
        (26, 182, 130, 24, 'Copies: 1', 'field'),
        (16, 220, 170, 28, '+ Add entity', 'tab'),
        (200, 220, 200, 28, '🗑 Entity 삭제', 'tab'),
        (16, 262, 618, 56, '결과 History', 'panel'),
        (26, 288, 598, 22, 'insulin_complex   pTM 0.82   ipTM 0.86   ✓ 완료', 'row'),
    ]),
    "steps": [
        {"box": [16, 40, 618, 80], "t": "Entity 1 = 첫 사슬", "d": "A사슬 서열을 넣습니다. Copies는 같은 사슬이 몇 개 들어가는지입니다 — 헤모글로빈처럼 같은 사슬이 둘이면 2로 둡니다."},
        {"box": [16, 220, 170, 28], "t": "Add entity가 복합체의 전부", "d": "이 버튼 한 번이 '따로 예측'과 '함께 예측'을 가릅니다. 누르면 Entity 2 칸이 생깁니다."},
        {"box": [16, 130, 618, 80], "t": "Entity 2 = 두 번째 사슬", "d": "B사슬 서열을 넣습니다. 두 사슬을 <b>한 작업</b>으로 보내는 것이 핵심 — 각각 따로 보내면 두 개의 따로 떨어진 구조가 나올 뿐입니다."},
        {"box": [16, 262, 618, 56], "t": "ipTM을 꼭 보세요", "d": "복합체에서만 나오는 숫자입니다. <b>pTM</b>은 구조 전체의 신뢰도, <b>ipTM</b>은 '두 사슬의 상대적 배치'의 신뢰도입니다. ipTM이 낮으면 각 사슬은 맞아도 붙은 모양은 믿을 수 없습니다."},
    ],
}

# ---------------------------------------------------------------- SwissDock 내 모델 올리기
SWISSDOCK_UPLOAD = {
    "w": 640, "h": 300, "title": "SwissDock — 내가 만든 모델 올리기",
    "bg": mock(640, 300, [
        (0, 0, 640, 30, 'SwissDock  ·  Target', 'head'),
        (16, 40, 618, 92, 'Target 입력 방법 고르기', 'panel'),
        (26, 64, 280, 24, '○ PDB ID 로 가져오기', 'row'),
        (26, 92, 380, 26, '◉ 파일 업로드:  HIV_protease_model.pdb', 'field'),
        (416, 92, 190, 26, '[ 파일 선택 ]', 'btn'),
        (16, 142, 618, 70, 'Ligand', 'panel'),
        (26, 166, 500, 26, 'SMILES:  CC(C)(C)NC(=O)[C@@H]1CN(Cc2cccnc2)CCN1C…', 'field'),
        (16, 222, 618, 66, '주의', 'panel'),
        (26, 246, 0, 0, '내가 만든 모델에는 원래 들어 있던 약이 없습니다 →', 'text'),
        (26, 264, 0, 0, '빈 주머니에 처음부터 넣는 공정한 시험이 됩니다', 'text'),
    ]),
    "steps": [
        {"box": [26, 56, 380, 32], "t": "PDB ID 대신 업로드", "d": "앞 단계에서 SWISS-MODEL로 만들어 내려받은 <b>.pdb 파일</b>을 올립니다. 실험 구조가 아니라 내가 만든 모델로 도킹하는 것이 이 주제의 핵심입니다."},
        {"box": [26, 84, 580, 42], "t": "파일 고르기", "d": "SWISS-MODEL에서 <b>Download PDB</b>로 받은 파일입니다. 파일 이름에 공백이나 한글이 들어가면 오류가 날 수 있으니 영어로 바꿔 두세요."},
        {"box": [16, 142, 618, 70], "t": "리간드는 SMILES로", "d": "인디나비르의 SMILES를 매뉴얼의 복사 버튼에서 가져옵니다. 긴 글자열이므로 중간에 줄바꿈이 끼지 않았는지 확인하세요."},
        {"box": [16, 222, 618, 66], "t": "여기선 리간드 제거가 필요 없습니다", "d": "#17에서는 4PH9에 이미 약이 들어 있어 빼야 했습니다. 내가 서열로 만든 모델에는 애초에 리간드가 없으므로, <b>자동으로 공정한 시험</b>이 됩니다. 대신 표적 구조 자체가 예측이라는 새 불확실성이 생깁니다."},
    ],
}

# ---------------------------------------------------------------- Ensembl 집단 빈도 표
ENSEMBL_POP = {
    "w": 650, "h": 330, "title": "Ensembl — Population genetics 표",
    "bg": mock(650, 330, [
        (0, 0, 650, 30, 'Ensembl  ·  Variant: rs4988235  ·  Population genetics', 'head'),
        (16, 40, 618, 34, 'Alleles:  G/A      Location: 2:135,851,076      Ancestral: G', 'panel'),
        (16, 84, 618, 24, 'Population                        | Allele: G | Allele: A | Genotypes', 'row'),
        (16, 112, 618, 24, '1000GENOMES:phase_3:ALL           |  0.839    |  0.161    | GG 0.70 GA 0.28 AA 0.02', 'row'),
        (16, 140, 618, 24, '1000GENOMES:phase_3:CEU (유럽계)   |  0.263    |  0.737    | GG 0.07 GA 0.39 AA 0.54', 'row'),
        (16, 168, 618, 24, '1000GENOMES:phase_3:TSI (이탈리아)  |  0.911    |  0.089    | GG 0.83 GA 0.16 AA 0.01', 'row'),
        (16, 196, 618, 24, '1000GENOMES:phase_3:CHB (중국)     |  1.000    |  0.000    | GG 1.00 GA 0.00 AA 0.00', 'row'),
        (16, 224, 618, 24, '1000GENOMES:phase_3:YRI (나이지리아) |  1.000    |  0.000    | GG 1.00 GA 0.00 AA 0.00', 'row'),
        (16, 262, 618, 56, '주의', 'panel'),
        (26, 286, 0, 0, '표기가 C/T가 아니라 G/A입니다 — 참조 유전체가 반대 가닥이기 때문', 'text'),
    ]),
    "steps": [
        {"box": [16, 40, 618, 34], "t": "Alleles 줄부터 확인", "d": "교과서와 논문은 이 변이를 <b>−13910 C&gt;T</b>로 적지만, Ensembl은 <b>G/A</b>로 표시합니다. 참조 유전체가 반대 가닥을 기준으로 삼기 때문입니다. <b>A = 유당 분해 지속</b> 대립유전자입니다."},
        {"box": [16, 84, 618, 24], "t": "표의 머리글", "d": "대립유전자마다 열이 하나씩 있습니다. 어느 열이 어느 염기인지 <b>머리글을 반드시 읽고</b> 숫자를 가져오세요. 순서는 변이마다 다릅니다."},
        {"box": [16, 112, 618, 24], "t": "ALL 줄은 평균", "d": "1000 Genomes 전체 평균입니다. 세계 평균 16%라는 숫자는 집단별 차이를 완전히 가려 버립니다 — 그래서 집단별로 봐야 합니다."},
        {"box": [16, 140, 618, 52], "t": "같은 '유럽'도 다릅니다", "d": "유럽계 미국인(CEU)은 74%인데 이탈리아 토스카나(TSI)는 9%입니다. <b>'유럽인은 우유를 소화한다'는 말이 왜 지나친 단순화인지</b>가 이 두 줄에 그대로 드러납니다."},
        {"box": [16, 196, 618, 52], "t": "0%인 집단", "d": "중국·나이지리아 표본에는 A가 아예 없습니다. 이때 Ensembl은 A 행을 <b>아예 표시하지 않기도</b> 합니다 — 빈 칸을 '자료 없음'으로 오해하지 마세요. G가 1.000이면 A는 0입니다."},
        {"box": [16, 104, 618, 148], "t": "Genotypes 열", "d": "유전자형 비율입니다. 하디-바인베르크 계산을 검산할 때 씁니다 — 빈도에서 계산한 값과 실제 관측값을 비교해 보세요."},
    ],
}
