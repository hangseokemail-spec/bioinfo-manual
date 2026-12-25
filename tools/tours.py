"""사이트 화면 배치를 단순하게 그린 그림(page-tour 시뮬레이터용)."""


def _esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def mock(w, h, parts, title=''):
    """parts: (x, y, w, h, 글자, 종류) 목록. 종류: head/panel/field/btn/text/row/tab"""
    style = ('<style>.mk{font:12px sans-serif;fill:#5a6a64}.mkb{font:600 12.5px sans-serif;fill:#13201b}'
             '.mkw{font:600 12px sans-serif;fill:#fff}.mkm{font:11px monospace;fill:#5a6a64}</style>')
    s = [style, f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fbfcfc"/>']
    for (x, y, bw, bh, t, kind) in parts:
        t = _esc(t)
        cy = y + bh / 2 + 4
        if kind == 'head':
            s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="#0b6e69"/>'
                     f'<text class="mkw" x="{x+10}" y="{cy}">{t}</text>')
        elif kind == 'panel':
            s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="#fff" stroke="#d3dcd8"/>'
                     f'<text class="mkb" x="{x+9}" y="{y+17}">{t}</text>')
        elif kind == 'field':
            s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="#fff" stroke="#9fb0aa"/>'
                     f'<text class="mkm" x="{x+8}" y="{y+16}">{t}</text>')
        elif kind == 'btn':
            s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="5" fill="#1c6fd1"/>'
                     f'<text class="mkw" x="{x+bw/2}" y="{cy}" text-anchor="middle">{t}</text>')
        elif kind == 'tab':
            s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="#eef2f0" stroke="#d3dcd8"/>'
                     f'<text class="mkb" x="{x+bw/2}" y="{cy}" text-anchor="middle">{t}</text>')
        elif kind == 'row':
            s.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="#f6f8f7" stroke="#e5eae8"/>'
                     f'<text class="mkm" x="{x+8}" y="{cy}">{t}</text>')
        else:
            s.append(f'<text class="mk" x="{x}" y="{y+12}">{t}</text>')
    return ''.join(s)


# ---------------------------------------------------------------- NCBI Gene
GENE = {
    "w": 640, "h": 400, "title": "NCBI Gene",
    "bg": mock(640, 400, [
        (0, 0, 640, 34, 'NCBI   Gene', 'head'),
        (16, 46, 440, 28, 'ABO human', 'field'),
        (466, 46, 70, 28, 'Search', 'btn'),
        (16, 88, 608, 92, 'Summary', 'panel'),
        (26, 108, 0, 0, 'Official Symbol:  ABO', 'text'),
        (26, 128, 0, 0, 'Official Full Name:  ABO, alpha 1-3-N-acetylgalactosaminyltransferase …', 'text'),
        (26, 148, 0, 0, 'Organism:  Homo sapiens      Gene ID:  28', 'text'),
        (16, 192, 608, 70, 'Genomic context', 'panel'),
        (26, 214, 0, 0, 'Location:  9q34.2        Exon count:  7', 'text'),
        (26, 234, 0, 0, 'Annotation:  Chromosome 9, NC_000009.12', 'text'),
        (16, 274, 608, 108, 'NCBI Reference Sequences (RefSeq)', 'panel'),
        (26, 300, 300, 22, 'NM_020469.4  →  NP_065202.2', 'row'),
        (26, 326, 300, 22, 'NM_001008100.2  →  NP_001008100.1', 'row'),
    ]),
    "steps": [
        {"box": [16, 46, 440, 28], "t": "검색창", "d": "여기에 <b>ABO human</b>처럼 <b>유전자 이름 + 생물 이름</b>을 넣습니다. 생물 이름을 빼면 다른 동물의 같은 유전자가 섞여 나옵니다."},
        {"box": [16, 88, 608, 92], "t": "Summary — 이 유전자가 무엇인가", "d": "<b>Official Full Name</b>(정식 이름)과 <b>Organism</b>(생물), <b>Gene ID</b>(고유 번호)가 있습니다. Gene ID는 이름이 바뀌어도 그대로라 가장 확실한 식별자입니다."},
        {"box": [16, 192, 608, 70], "t": "Genomic context — 어디에 있는가", "d": "<b>Location</b>은 염색체 위치입니다. 9q34.2 = 9번 염색체 긴 팔(q) 34.2 구역. <b>Exon count</b>는 엑손 개수입니다."},
        {"box": [16, 274, 608, 108], "t": "RefSeq — 기준 서열 목록", "d": "이 유전자의 <b>기준 서열</b>들입니다. <b>NM_</b>은 mRNA, <b>NP_</b>는 그 mRNA가 만드는 단백질입니다. 번호를 누르면 서열 페이지로 갑니다."},
    ],
}

# ---------------------------------------------------------------- GenBank
GENBANK = {
    "w": 640, "h": 420, "title": "GenBank 기록",
    "bg": mock(640, 420, [
        (0, 0, 640, 34, 'NCBI   Nucleotide', 'head'),
        (16, 46, 608, 58, 'LOCUS / DEFINITION', 'panel'),
        (26, 68, 0, 0, 'LOCUS       NM_020469    1283 bp    mRNA', 'text'),
        (26, 86, 0, 0, 'DEFINITION  Homo sapiens ABO …, transcript variant A1.01', 'text'),
        (16, 116, 608, 150, 'FEATURES', 'panel'),
        (26, 140, 0, 0, '     source          1..1283', 'text'),
        (26, 160, 0, 0, '     gene            1..1283', 'text'),
        (26, 180, 0, 0, '     CDS             13..1077', 'text'),
        (26, 200, 0, 0, '                     /gene="ABO"', 'text'),
        (26, 220, 0, 0, '                     /translation="MAEVLRTLAGKPKCHALRPM…"', 'text'),
        (16, 278, 608, 128, 'ORIGIN', 'panel'),
        (26, 302, 0, 0, '        1 gccacagatg gcggcggtta ctacagcagc agaccacaag', 'text'),
        (26, 320, 0, 0, '       61 gcggctgggt gtgcagctcc tcccgcgcgg cgcccgcgcg', 'text'),
        (26, 338, 0, 0, '      121 cgtcctgccc ccgcgcgccc gcgtggcgcc ccagccccgc', 'text'),
        (470, 46, 154, 26, 'Send to ▾', 'tab'),
    ]),
    "steps": [
        {"box": [16, 46, 608, 58], "t": "DEFINITION — 무엇의 서열인가", "d": "생물 이름, 유전자 이름, 그리고 <b>transcript variant</b>(어느 형태인지)가 적혀 있습니다. 여기서 ‘A1.01’을 보고 이 서열이 A 대립유전자임을 알 수 있습니다."},
        {"box": [16, 116, 608, 150], "t": "FEATURES — 구간 정보", "d": "서열의 어느 부분이 무엇인지 적힌 곳입니다. 가장 중요한 줄이 <b>CDS</b>로, 단백질을 만드는 구간의 시작과 끝 번호를 알려 줍니다."},
        {"box": [26, 176, 300, 22], "t": "CDS 13..1077", "d": "13번째 염기부터 1077번째까지가 단백질을 만듭니다. 길이는 1077 − 13 + 1 = <b>1,065염기</b>. 3으로 나누면 355코돈이고, 마지막은 종결 코돈이므로 아미노산은 <b>354개</b>입니다."},
        {"box": [26, 214, 440, 22], "t": "/translation — 미리 번역된 단백질", "d": "NCBI가 CDS를 번역해 둔 아미노산 서열입니다. 직접 번역한 결과와 맞춰 보면 맞는지 확인할 수 있습니다."},
        {"box": [16, 278, 608, 128], "t": "ORIGIN — 실제 염기 서열", "d": "왼쪽 숫자는 <b>그 줄 첫 글자의 번호</b>입니다. 10글자마다 띄어쓰기가 있는데 번호를 셀 때는 무시하세요."},
        {"box": [470, 46, 154, 26], "t": "Send to — 내려받기", "d": "서열을 파일로 받는 메뉴입니다. <b>Coding Sequences</b>를 고르면 CDS만 따로 받을 수 있습니다. 화면이 좁으면 숨으니 창을 넓히세요."},
    ],
}

# ---------------------------------------------------------------- BLAST 입력
BLAST_FORM = {
    "w": 640, "h": 390, "title": "BLAST 입력 화면",
    "bg": mock(640, 390, [
        (0, 0, 640, 34, 'BLAST   Nucleotide BLAST', 'head'),
        (16, 46, 608, 120, 'Enter Query Sequence', 'panel'),
        (26, 68, 588, 86, '>sample_1\nATGGTGCATCTGACTCCTGAGGAGAAGTCTGCCGTTACTGCC…', 'field'),
        (16, 178, 608, 74, 'Choose Search Set', 'panel'),
        (26, 200, 320, 26, 'Database:  Core nucleotide database (core_nt)', 'field'),
        (16, 264, 608, 66, 'Program Selection', 'panel'),
        (26, 288, 320, 24, '◉ Highly similar sequences (megablast)', 'row'),
        (16, 344, 110, 32, 'BLAST', 'btn'),
    ]),
    "steps": [
        {"box": [26, 68, 588, 86], "t": "서열을 넣는 큰 칸", "d": "여기에 서열을 붙여 넣습니다. <b>&gt;</b>로 시작하는 이름표 줄이 있어도 되고 없어도 됩니다. 등록번호(NM_000518 같은)를 넣어도 됩니다."},
        {"box": [26, 200, 320, 26], "t": "Database — 어디서 찾을까", "d": "기본값 <b>core_nt</b>는 전체 염기 서열 모음입니다. 세균 동정(#07)에서는 이 자리를 <b>16S rRNA 전용</b>으로 바꿉니다."},
        {"box": [26, 288, 320, 24], "t": "Program — 얼마나 비슷한 것을 찾을까", "d": "기본값 <b>megablast</b>는 ‘아주 비슷한 서열’을 빠르게 찾습니다. 먼 친척까지 찾으려면 blastn을 고르지만, 수업에서는 기본값으로 충분합니다."},
        {"box": [16, 344, 110, 32], "t": "BLAST 버튼", "d": "맨 아래에 있습니다. 누르면 결과 페이지로 넘어가고 ‘Searching…’이 나옵니다. <b>새로고침하지 마세요</b> — 처음부터 다시 계산합니다."},
    ],
}

# ---------------------------------------------------------------- BLAST 결과
BLAST_RESULT = {
    "w": 660, "h": 330, "title": "BLAST 결과표",
    "bg": mock(660, 330, [
        (0, 0, 660, 34, 'BLAST   Results', 'head'),
        (16, 44, 120, 26, 'Descriptions', 'tab'),
        (140, 44, 100, 26, 'Alignments', 'tab'),
        (244, 44, 110, 26, 'Taxonomy', 'tab'),
        (16, 80, 628, 26, 'Description | Scientific Name | Max Score | Query Cover | E value | Per. Ident | Accession', 'row'),
        (16, 108, 628, 26, 'Homo sapiens hemoglobin subunit beta (HBB), mRNA   |  555  |  100%  |  2e-153  |  100.00%  |  NM_000518.5', 'row'),
        (16, 136, 628, 26, 'Homo sapiens HBB gene, complete cds                |  555  |  100%  |  2e-153  |  100.00%  |  LT548096.1', 'row'),
        (16, 164, 628, 26, 'Gorilla gorilla hemoglobin subunit beta, mRNA      |  549  |  100%  |  1e-151  |   99.67%  |  XM_019036164', 'row'),
        (16, 200, 628, 26, 'Pan troglodytes hemoglobin subunit beta, mRNA      |  549  |  100%  |  1e-151  |   99.67%  |  XM_508242.6', 'row'),
    ]),
    "steps": [
        {"box": [16, 44, 120, 26], "t": "Descriptions 탭", "d": "결과 목록이 나오는 기본 화면입니다. <b>Alignments</b> 탭으로 가면 실제로 어떻게 맞춰졌는지 글자 단위로 볼 수 있습니다."},
        {"box": [16, 108, 628, 26], "t": "맨 윗줄 = 가장 비슷한 서열", "d": "기본적으로 점수가 높은 순으로 정렬됩니다. 이름과 <b>Scientific Name</b>(학명)을 보고 무슨 생물인지 판단합니다."},
        {"box": [360, 80, 110, 26], "t": "Query Cover", "d": "<b>내가 넣은 서열 중 몇 %가 맞춰졌는가.</b> 90% 미만이면 일부만 비슷하다는 뜻이라 ‘같은 것’이라고 말하기 어렵습니다."},
        {"box": [470, 80, 80, 26], "t": "E value", "d": "<b>이만큼 비슷한 서열이 우연히 나올 기댓값.</b> 0에 가까울수록 우연이 아닙니다. 다만 ‘우연이 아니다’일 뿐, ‘같은 종이다’는 아닙니다."},
        {"box": [550, 80, 94, 26], "t": "Per. Ident", "d": "<b>맞춰진 부분에서 글자가 같은 비율.</b> 같은 종이라고 말하려면 보통 98~99% 이상이어야 합니다. 98%대면 가까운 친척 종일 수 있습니다."},
        {"box": [16, 200, 628, 26], "t": "아래쪽 결과도 보세요", "d": "1위만 보고 끝내면 안 됩니다. 여기 숫자는 사람 HBB를 실제로 검색한 결과인데, 고릴라·침팬지도 <b>99.67%</b>로 바싹 따라옵니다. 그만큼 가까운 친척이라는 뜻이고, 동시에 <b>100%와 99.67%의 차이가 종을 가른다</b>는 뜻이기도 합니다."},
    ],
}

# ---------------------------------------------------------------- FASTA
FASTA = {
    "w": 620, "h": 230, "title": "FASTA 형식",
    "bg": mock(620, 230, [
        (16, 16, 588, 196, 'FASTA 형식의 서열', 'panel'),
        (28, 44, 560, 26, '>NP_000198.1 insulin preproprotein [Homo sapiens]', 'field'),
        (28, 78, 560, 22, 'MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYT', 'row'),
        (28, 102, 560, 22, 'PKTRREAEDLQVGQVELGGGPGAGSLQPLALEGSLQKRGIVEQCCTSICSL', 'row'),
        (28, 126, 560, 22, 'YQLENYCN', 'row'),
        (28, 160, 560, 26, '>NP_776351.2 insulin preproprotein [Bos taurus]', 'field'),
        (28, 190, 560, 16, 'MALWTRLAPLLALLALWAPAPARAFVNQHLCGSHLVEALYLVCGERGFFYT…', 'row'),
    ]),
    "steps": [
        {"box": [28, 44, 560, 26], "t": "이름표 줄 (&gt;로 시작)", "d": "<b>&gt;</b>로 시작하는 줄은 서열의 이름표입니다. 등록번호, 설명, 대괄호 안의 생물 이름이 들어갑니다. <b>서열 자체가 아닙니다.</b>"},
        {"box": [28, 78, 560, 70], "t": "서열 줄", "d": "이름표 다음 줄부터가 실제 서열입니다. 보기 좋게 60~70글자마다 줄을 바꿔 놓은 것일 뿐, <b>줄바꿈은 의미가 없습니다.</b>"},
        {"box": [28, 160, 560, 46], "t": "여러 서열을 한 파일에", "d": "<b>&gt;</b> 줄을 다시 쓰면 다음 서열이 시작됩니다. 이렇게 여러 개를 이어 붙여 정렬 사이트에 한 번에 넣습니다."},
        {"box": [16, 16, 588, 196], "t": "어디에 이름표가 필요한가", "d": "<b>정렬 사이트(Clustal Omega)</b>는 이름표가 있어야 결과에서 누가 누군지 구별합니다. 반대로 <b>번역 사이트(ExPASy)</b>는 염기만 넣는 편이 깔끔합니다. 매뉴얼의 복사 버튼이 상황에 맞게 준비해 둡니다."},
    ],
}

# ---------------------------------------------------------------- dbSNP
DBSNP = {
    "w": 640, "h": 350, "title": "dbSNP 변이 페이지",
    "bg": mock(640, 350, [
        (0, 0, 640, 34, 'NCBI   dbSNP', 'head'),
        (16, 46, 608, 58, 'rs334', 'panel'),
        (26, 72, 0, 0, 'Variant type:  SNV        Alleles:  T>A  (유전체 기준 가닥)', 'text'),
        (26, 90, 0, 0, 'Chromosome:  11:5227002  (GRCh38)', 'text'),
        (16, 116, 608, 68, 'Gene : Consequence', 'panel'),
        (26, 142, 400, 24, 'HBB : Missense Variant   p.Glu7Val   c.20A>T', 'row'),
        (16, 196, 150, 26, 'Frequency', 'tab'),
        (170, 196, 180, 26, 'Clinical Significance', 'tab'),
        (16, 232, 608, 100, '집단별 빈도', 'panel'),
        (26, 258, 560, 22, '1000Genomes      African 0.0634   European 0.0010   East Asian 0.0000', 'row'),
        (26, 284, 560, 22, 'ALFA             Total 0.0082', 'row'),
    ]),
    "steps": [
        {"box": [16, 46, 608, 58], "t": "변이의 정체", "d": "<b>Variant type</b>은 변이의 종류(SNV = 염기 하나 치환), <b>Alleles</b>는 어떤 염기가 어떤 염기로 바뀌는지입니다."},
        {"box": [26, 66, 450, 18], "t": "왜 T&gt;A로 보일까", "d": "dbSNP는 <b>유전체 기준 가닥</b>으로 적습니다. HBB 유전자는 그 반대 가닥에 있어서, 유전자 기준의 <b>A&gt;T</b>가 여기서는 <b>T&gt;A</b>로 보입니다. 같은 변이입니다."},
        {"box": [26, 142, 400, 24], "t": "Gene : Consequence", "d": "어느 유전자의 어떤 변화인지입니다. <b>Missense</b>는 아미노산이 바뀌는 변이, <b>Synonymous</b>는 아미노산이 그대로인 변이, <b>Intron</b>은 단백질 부위가 아닌 곳입니다."},
        {"box": [16, 196, 334, 26], "t": "탭 두 개", "d": "<b>Frequency</b>는 집단별로 이 변이가 얼마나 흔한지, <b>Clinical Significance</b>는 질병과 관련이 있는지입니다."},
        {"box": [16, 232, 608, 100], "t": "집단별 빈도", "d": "같은 변이라도 집단마다 빈도가 크게 다릅니다. 겸형적혈구 변이는 말라리아가 있던 지역에서 높습니다. <b>빈도가 0인 집단은 표에 아예 안 나올 수 있습니다.</b>"},
    ],
}

# ---------------------------------------------------------------- ORFfinder
ORFFINDER = {
    "w": 640, "h": 360, "title": "ORFfinder",
    "bg": mock(640, 360, [
        (0, 0, 640, 34, 'NCBI   ORFfinder', 'head'),
        (16, 46, 608, 78, 'Enter query sequence', 'panel'),
        (26, 70, 450, 26, 'M62653', 'field'),
        (26, 104, 0, 0, 'Minimal ORF length (nt): 75    Genetic code: 1 Standard', 'text'),
        (16, 136, 110, 30, 'Submit', 'btn'),
        (16, 182, 608, 76, 'ORF 그림 (6개 읽기틀)', 'panel'),
        (26, 206, 400, 10, '+1 ▭▭    ▭', 'row'),
        (26, 220, 520, 12, '+2 ████████████████████████  ← 가장 긴 ORF', 'row'),
        (26, 236, 300, 10, '+3 ▭  ▭▭', 'row'),
        (16, 270, 608, 76, 'ORF 목록', 'panel'),
        (26, 294, 560, 22, 'ORF1   +2   26..742   717 nt | 238 aa   MSKGEELFTG…', 'row'),
        (26, 320, 560, 20, 'ORF2   -1   811..903   93 nt | 30 aa', 'row'),
    ]),
    "steps": [
        {"box": [26, 70, 450, 26], "t": "서열 넣는 칸", "d": "서열을 붙여 넣어도 되고, <b>등록번호만</b> 적어도 됩니다(M62653처럼). 번호를 쓰면 NCBI가 알아서 서열을 가져옵니다."},
        {"box": [26, 96, 450, 18], "t": "설정 두 가지", "d": "<b>Minimal ORF length</b>는 이보다 짧은 ORF는 무시한다는 뜻이고, <b>Genetic code</b>는 어떤 유전 암호표를 쓸지입니다. 수업에서는 기본값 그대로 둡니다."},
        {"box": [16, 182, 608, 76], "t": "6개 읽기틀 그림", "d": "가로줄 6개가 각각 하나의 읽기틀입니다(+1 +2 +3은 정방향, −1 −2 −3은 반대 가닥). 막대 하나가 ORF 하나이고, <b>길수록 진짜 유전자일 가능성이 큽니다.</b>"},
        {"box": [26, 294, 560, 22], "t": "ORF 목록", "d": "막대를 누르면 여기 자세한 정보가 나옵니다. <b>읽기틀 · 시작~끝 번호 · 길이(염기 | 아미노산) · 번역된 서열</b> 순서입니다."},
    ],
}
