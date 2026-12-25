"""#02 BLAST, #06 바코딩, #07 16S, #09 코로나 변이, #10 프라이머, #11 제한효소, #12 CRISPR"""
from mk import DATA, fasta, ui, kbd, save, set_ready

X = DATA['extra']; CY = DATA['cytb']
BLAST_URL = "https://blast.ncbi.nlm.nih.gov/Blast.cgi?PROGRAM=blastn&PAGE_TYPE=BlastSearch&LINK_LOC=blasthome"
P1 = "PC·태블릿(크롬 권장)"
BLAST_DO = [ui("BLAST 열기") + "를 누릅니다(Nucleotide BLAST 화면).",
            "<b>Enter Query Sequence</b> 큰 칸에 서열을 붙여 넣습니다.",
            "<b>Choose Search Set</b>의 Database는 기본값(<b>core_nt</b>)을 그대로 둡니다.",
            "<b>Program Selection</b>은 기본값(<b>Highly similar sequences, megablast</b>)을 그대로 둡니다.",
            "맨 아래 파란 " + ui("BLAST") + " 버튼을 누르고 결과를 기다립니다(10초~1분).",
            "결과의 " + ui("Descriptions") + " 탭에서 맨 위 결과의 이름, <b>Query Cover</b>, <b>E value</b>, <b>Per. Ident</b>를 적습니다."]

# ------------------------------------------------------------------ #02 BLAST
samples = [("시료 1", DATA['hbb'][:300], "사람 헤모글로빈 β(HBB)", "Homo sapiens, HBB mRNA, 100%"),
           ("시료 2", DATA['gfp'][:300], "해파리 녹색 형광 단백질(GFP)", "Aequorea victoria GFP 또는 GFP가 들어간 실험용 벡터, 100%"),
           ("시료 3", X['spike']['seq'][:300], "SARS-CoV-2 스파이크 유전자", "Severe acute respiratory syndrome coronavirus 2, 100% (수천 개의 결과)"),
           ("시료 4", X['ecoli16s']['seq'][:400], "대장균 16S rRNA", "Escherichia coli(또는 매우 가까운 Shigella) 16S, 99~100%"),
           ("시료 5", CY['침팬지'][:400], "침팬지 미토콘드리아 cytb", "Pan troglodytes 100%, 보노보 약 96%, 사람 약 90%")]
blast = {
    "id": "blast", "no": 2, "title": "DNA 탐정: 이 서열의 주인은?", "question": "정체를 모르는 DNA 조각의 주인을 어떻게 알아낼까?",
    "meta": {"duration": "50분 × 1차시", "level": 1, "account": "필요 없음", "prep": [P1, "인터넷", "결과 기록표"]},
    "use": [{"t": "식품 원료 판별", "d": "가공 식품 속 DNA를 검색해 표시된 원료가 맞는지 확인합니다(#06)."}, {"t": "병원체 확인", "d": "환자 시료에서 읽은 서열을 검색해 어떤 세균·바이러스인지 알아냅니다."}, {"t": "연구의 첫 검색", "d": "새로 얻은 서열이 이미 알려진 유전자인지 확인할 때 연구자가 가장 먼저 쓰는 도구입니다."}],
    "learn": ["BLAST가 ‘서열의 검색 엔진’이라는 것", "결과표의 <b>Query Cover · E value · Per. Ident</b> 세 숫자로 결과를 믿을지 판단하는 법", "일치율 100%가 아니어도 가까운 종을 추정할 수 있다는 것", "검색 결과를 근거와 함께 표로 정리하는 법"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>BLAST는 내가 가진 서열을 수억 개의 공개 서열과 비교해 가장 비슷한 것을 찾아 줍니다. 결과를 볼 때는 세 가지를 확인합니다. <b>Query Cover</b>: 내 서열의 몇 %가 맞춰졌나. <b>E value</b>: 이만큼 비슷한 서열이 우연히 나올 기댓값(0에 가까울수록 믿을 만함). <b>Per. Ident</b>: 맞춰진 부분에서 같은 글자의 비율.</p>"},
    "parts": [{"title": "1차시 · 다섯 개의 DNA 시료 감정하기", "short": "1차시", "time": "50분", "steps": [
        {"id": "first", "title": "첫 번째 시료 함께 검색하기", "time": "12분", "goal": "BLAST 화면 구성과 결과표 읽는 법을 익힌다.", "link": {"label": "BLAST 열기", "url": BLAST_URL},
         "demo": "시료 1을 교사가 시연합니다. 결과 첫 화면의 그래픽(빨간 막대)과 Descriptions 표 두 부분을 짚어 주세요.",
         "do": [ui("시료 1") + "의 " + ui("복사") + "를 누릅니다."] + BLAST_DO,
         "copy": [{"label": s[0], "note": "정체를 모르는 DNA 조각 " + str(len(s[1])) + "염기", "text": fasta('sample_' + s[0][-1], s[1])} for s in samples[:1]],
         "see": "맨 위 결과가 <b>Homo sapiens hemoglobin subunit beta (HBB)</b>이고 Query Cover 100%, E value 0(또는 매우 작은 값), Per. Ident 100%입니다.",
         "trouble": ["결과 페이지가 ‘Searching’에서 오래 멈추면 새로고침하지 말고 기다리세요. 1분이 넘으면 다시 제출합니다.", "결과에 같은 유전자가 여러 줄 나오는 것은 여러 사람·여러 연구에서 등록한 서열이기 때문입니다."],
         "record": [{"q": "시료 1의 주인과 근거(세 숫자)를 쓰세요.", "a": "사람 HBB. Query Cover 100%, E value 0에 가까움, Per. Ident 100%."}]},
        {"id": "groups", "title": "나머지 네 시료 조별로 감정하기", "time": "18분", "goal": "같은 방법을 혼자 반복하며 결과를 표로 정리한다.", "link": {"label": "BLAST 열기", "url": BLAST_URL},
         "do": ["조마다 시료 2~5 중 하나를 맡습니다(시간이 되면 모두).", "같은 순서로 BLAST를 실행합니다.", "결과표 위 3줄의 생물 이름과 세 숫자를 기록표에 적습니다.", "Scientific Name 열을 보고 무슨 생물인지 한국어로 찾아 적습니다."],
         "copy": [{"label": s[0], "note": str(len(s[1])) + "염기", "text": fasta('sample_' + s[0][-1], s[1])} for s in samples[1:]],
         "see": "시료마다 맨 위 결과의 Per. Ident가 99~100%로 나옵니다. 시료 5는 1위와 2·3위의 일치율 차이가 눈에 띕니다.",
         "record": [{"q": "시료 2~5의 주인은?", "a": "2: 해파리 GFP(실험용 벡터로도 많이 나옴) · 3: SARS-CoV-2 스파이크 유전자 · 4: 대장균 16S rRNA · 5: 침팬지 미토콘드리아 cytb"}]},
        {"id": "read", "title": "애매한 결과 해석하기", "time": "12분", "goal": "1위가 아닌 결과의 숫자로 가까운 종과 먼 종을 구별한다.",
         "do": ["시료 5의 결과에서 보노보와 사람 줄을 찾아 Per. Ident를 비교합니다.", "아래 시뮬레이터 표에서 각 줄을 눌러 해석을 읽습니다.", "열 제목(E value, Per. Ident)을 눌러 정렬해 봅니다."],
         "sim": {"id": "blast-reader", "title": "결과표 해석 연습 (시료 5)", "hint": "일치율은 실제 서열로 계산한 값입니다. 점수와 E value는 예시입니다.", "opts": {"hits": [
             {"desc": "Pan troglodytes mitochondrion, complete genome", "score": 739, "cover": 100, "evalue": "0", "ident": 100.0, "good": True, "why": "1위: 침팬지와 완전히 같음 → 시료의 주인은 침팬지"},
             {"desc": "Pan paniscus mitochondrion, complete genome", "score": 630, "cover": 100, "evalue": "1e-178", "ident": 95.8, "why": "보노보: 같은 속(Pan)이라 매우 비슷하지만 100%는 아님"},
             {"desc": "Homo sapiens mitochondrion, complete genome", "score": 540, "cover": 100, "evalue": "4e-151", "ident": 90.2, "why": "사람: 가까운 친척이지만 다른 종"},
             {"desc": "Gorilla gorilla gorilla mitochondrion, complete genome", "score": 510, "cover": 100, "evalue": "2e-142", "ident": 88.8},
             {"desc": "Macaca mulatta mitochondrion, complete genome", "score": 340, "cover": 98, "evalue": "8e-91", "ident": 79.2, "bad": True, "why": "E value는 작지만 일치율이 낮음 → 먼 친척"}]}},
         "see": "E value가 모두 매우 작아도(=우연이 아님) 일치율 차이로 ‘같은 종’과 ‘친척 종’을 구별할 수 있습니다.",
         "record": [{"q": "E value가 작다는 것만으로 같은 종이라고 할 수 있나요?", "a": "아닙니다. E value는 ‘우연이 아니다’라는 것만 알려 줍니다. 같은 종인지는 일치율(대개 98~99% 이상)과 Query Cover를 함께 봐야 합니다."}]},
        {"id": "report", "title": "감정서 쓰기", "time": "8분", "goal": "결과를 근거와 함께 보고서 형식으로 정리한다.",
         "do": ["시료 하나를 골라 ‘감정서’를 씁니다: 시료 번호, 판정한 생물, 근거 숫자 3개, 확신 정도(높음/보통/낮음).", "확신이 낮은 경우 무엇을 더 하면 좋을지 씁니다(더 긴 서열, 다른 유전자)."],
         "see": "숫자 근거가 들어간 감정서가 완성됩니다."}
    ]}],
    "wrapup": {"table": {"head": ["숫자", "뜻", "믿을 만한 기준(대략)"], "rows": [["Query Cover", "내 서열 중 맞춰진 비율", "90% 이상"], ["E value", "우연히 이만큼 비슷할 기댓값", "1e-50보다 작음"], ["Per. Ident", "맞춰진 부분의 같은 글자 비율", "같은 종 판정에 98~99% 이상"]]},
               "think": [{"q": "시료 2(GFP)를 검색하면 해파리보다 ‘cloning vector’가 많이 나옵니다. 왜일까요?", "a": "GFP 유전자는 실험용 벡터(플라스미드)에 넣어 전 세계에서 쓰기 때문에, 해파리 자체보다 벡터 서열이 데이터베이스에 훨씬 많이 등록되어 있습니다."}]},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–12분", "STEP 01 시연"], ["12–30분", "STEP 02 조별 검색"], ["30–42분", "STEP 03 해석 시뮬레이터"], ["42–50분", "STEP 04 감정서"]]}],
                "pitfalls": ["여러 반이 동시에 검색하면 NCBI가 느려질 수 있습니다. 조별로 시료를 나누면 요청이 줄어듭니다.", "학생들이 첫 줄만 보고 끝내기 쉽습니다. 2·3위와 비교하게 하세요."],
                "sources": [{"label": "NCBI BLAST", "url": "https://blast.ncbi.nlm.nih.gov/"}, {"label": "시료 서열", "note": "NM_000518(HBB), M62653(GFP), NC_045512.2(SARS-CoV-2 S), NR_024570(대장균 16S), NC_001643(침팬지 cytb)의 앞부분"}]}
}
save(blast)

# ------------------------------------------------------------------ #06 barcode
ESC = X['escolar']['seq']; YF = X['yellowfin']['seq']
bc = {
    "id": "barcode", "no": 6, "title": "수산물 위장 판매 적발: DNA 바코딩", "question": "‘흰다랑어 회’로 팔린 생선, DNA로 정체를 밝힐 수 있을까?",
    "meta": {"duration": "50분 × 1차시", "level": 1, "account": "필요 없음", "prep": [P1, "인터넷"]},
    "use": [{"t": "식품 표시 단속", "d": "식품 당국과 연구자는 DNA 바코딩으로 수산물의 종 표시가 맞는지 조사합니다."}, {"t": "건강 보호", "d": "‘흰다랑어’로 팔리기도 하는 기름치(escolar)는 소화되지 않는 기름 성분이 많아 설사를 일으킬 수 있습니다."}, {"t": "생물 다양성 조사", "d": "물속 DNA(환경 DNA)를 바코딩해 어떤 생물이 사는지 조사합니다."}],
    "learn": ["동물 DNA 바코드 = 미토콘드리아 COI 유전자 약 650염기라는 것", "BOLD ID Engine과 BLAST로 종을 동정하는 법", "같은 속(참치끼리)과 다른 과(참치–기름치)의 일치율 차이", "가까운 종은 바코드로 구별이 어려울 수 있다는 한계"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>바코드가 상품을 구별하듯, 짧은 표준 유전자 구간으로 종을 구별하는 방법이 <b>DNA 바코딩</b>입니다. 동물은 미토콘드리아의 <b>COI</b>(시토크롬 c 산화효소 소단위 I) 유전자 앞부분 약 650염기를 씁니다. 같은 종은 대개 98% 이상 같고, 다른 종은 그보다 낮습니다.</p>"},
    "parts": [{"title": "1차시 · 회 한 접시의 정체", "short": "1차시", "time": "50분", "steps": [
        {"id": "story", "title": "사건 개요", "time": "5분", "goal": "조사할 질문을 정한다.",
         "do": ["상황: 한 식당의 ‘흰다랑어 회’를 먹은 손님 여럿이 설사를 했습니다. 남은 회에서 COI 서열을 읽었습니다(시료 A).", "비교용으로 확실한 황다랑어 시료(시료 B)도 준비했습니다.", "질문: 시료 A는 정말 참치(Thunnus 속)일까?"],
         "copy": [{"label": "시료 A (식당의 ‘흰다랑어 회’)", "note": "COI " + str(len(ESC)) + "염기", "text": fasta('sample_A', ESC)}, {"label": "시료 B (확인된 황다랑어)", "note": "COI " + str(len(YF)) + "염기", "text": fasta('sample_B', YF)}],
         "see": "두 시료 서열을 복사할 준비가 되었습니다."},
        {"id": "bold", "title": "BOLD ID Engine으로 동정하기", "time": "15분", "goal": "바코드 전용 데이터베이스로 종을 판정한다.", "link": {"label": "BOLD ID Engine 열기", "url": "https://id.boldsystems.org/"},
         "do": [ui("BOLD ID Engine 열기") + "를 누릅니다(계정 필요 없음).", "데이터베이스(라이브러리) 목록에서 <b>ANIMAL LIBRARY (PUBLIC)</b>를 고릅니다.", "입력 칸에 시료 A를 FASTA 형식 그대로 붙여 넣습니다.", ui("Submit") + "(또는 검색 버튼)을 누릅니다.", "결과표 맨 위 줄의 종 이름(Species)과 유사도(Similarity)를 적습니다.", "시료 B로 반복합니다."],
         "see": "시료 A는 <b>Lepidocybium flavobrunneum(기름치, escolar)</b>, 시료 B는 <b>Thunnus albacares(황다랑어)</b>로 99~100% 유사도가 나옵니다.",
         "trouble": ["BOLD 사이트는 최근 버전(v5)으로 바뀌어 화면이 다를 수 있습니다. 같은 서열로 NCBI BLAST를 써도 결과는 같습니다.", "결과가 늦게 나오면 BLAST로 먼저 확인하세요."],
         "record": [{"q": "시료 A의 정체와 근거는?", "a": "기름치(Lepidocybium flavobrunneum). BOLD에서 유사도 99~100%로 기름치와 일치합니다. 참치가 아닙니다."}]},
        {"id": "compare", "title": "참치와 기름치는 얼마나 다를까?", "time": "15분", "goal": "같은 속과 다른 과의 일치율 차이를 숫자로 확인한다.", "link": {"label": "BLAST 열기", "url": BLAST_URL},
         "do": ["BLAST 화면에서 " + ui("Align two or more sequences") + "에 체크합니다.", "위 칸에 시료 A, 아래 칸에 시료 B를 붙여 넣고 " + ui("BLAST") + "를 누릅니다.", "결과의 Per. Ident를 적습니다.", "아래 시뮬레이터에서 참치 세 종과 기름치를 비교한 표를 읽습니다."],
         "sim": {"id": "blast-reader", "title": "시료 A(기름치)와 비교한 결과", "hint": "일치율은 실제 COI 서열로 계산했습니다. 점수와 E value는 예시입니다.", "opts": {"hits": [
             {"desc": "Lepidocybium flavobrunneum (기름치) COI", "score": 1225, "cover": 100, "evalue": "0", "ident": 100.0, "good": True, "why": "같은 종: 일치율 100%"},
             {"desc": "Thunnus albacore 계열: Thunnus alalunga (날개다랑어) COI", "score": 760, "cover": 96, "evalue": "0", "ident": 85.7, "bad": True, "why": "다른 과(고등어과)의 물고기: 85% 수준"},
             {"desc": "Thunnus obesus (눈다랑어) COI", "score": 755, "cover": 97, "evalue": "0", "ident": 85.3, "bad": True},
             {"desc": "Thunnus albacares (황다랑어) COI", "score": 750, "cover": 97, "evalue": "0", "ident": 85.0, "bad": True, "why": "시료 B와의 차이: 약 15%"}]}},
         "see": "기름치와 참치는 약 85%만 같습니다. 참치끼리(황다랑어–눈다랑어)는 99.4%로 매우 비슷합니다.",
         "record": [{"q": "황다랑어와 눈다랑어의 COI는 99.4% 같습니다. 이 결과가 주는 주의점은?", "a": "아주 가까운 종은 COI 바코드만으로 구별이 어려울 수 있습니다. 이럴 때는 다른 유전자나 여러 개체 비교가 필요합니다."}]},
        {"id": "report", "title": "조사 보고서", "time": "15분", "goal": "식당에 보낼 조사 결과를 근거와 함께 쓴다.",
         "do": ["보고서 항목: 시료, 사용한 유전자(COI), 데이터베이스, 판정 종, 일치율, 결론.", "손님들이 설사를 한 원인을 추론합니다.", "이런 위장 판매를 막을 방법을 제안합니다."],
         "see": "‘흰다랑어 회는 기름치(COI 100% 일치)이며, 기름치의 왁스 성분이 소화 장애의 원인일 가능성’이 담긴 보고서가 완성됩니다."}
    ]}],
    "wrapup": {"think": [{"q": "식물은 COI 대신 어떤 바코드를 쓸까요?", "a": "식물은 미토콘드리아 유전자가 천천히 변해 COI가 부적합하므로 엽록체의 rbcL, matK 유전자를 주로 씁니다. 균류는 ITS를 씁니다."}]},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–5분", "사건 개요"], ["5–20분", "BOLD 동정"], ["20–35분", "참치·기름치 비교"], ["35–50분", "보고서"]]}],
                "pitfalls": ["BOLD 서버가 느릴 때를 대비해 BLAST를 예비로 준비하세요."],
                "sources": [{"label": "시료 A: GenBank " + X['escolar']['acc'], "note": "Lepidocybium flavobrunneum COI"}, {"label": "시료 B: GenBank " + X['yellowfin']['acc'], "note": "Thunnus albacares COI"}, {"label": "비교: " + X['bigeye']['acc'] + " (눈다랑어), " + X['albacore']['acc'] + " (날개다랑어)"}, {"label": "BOLD Systems", "url": "https://boldsystems.org/"}]}
}
save(bc)

# ------------------------------------------------------------------ #07 16S
BV = X['bvel16s']['seq']
r16 = {
    "id": "rrna16s", "no": 7, "title": "16S rRNA로 세균 이름 찾기", "question": "분리한 세균의 이름을 DNA로 알아낼 수 있을까? 어디까지 알 수 있을까?",
    "meta": {"duration": "50분 × 2차시", "level": 2, "account": "필요 없음", "prep": [P1, "인터넷"]},
    "use": [{"t": "분리 균주 동정", "d": "R&E에서 분리한 세균(예: 식물 내생세균)의 16S 분석을 시퀀싱 업체에 맡기면 이런 서열을 받습니다. 오늘 그 해석법을 배웁니다."}, {"t": "미생물 군집 연구", "d": "장내·토양 미생물이 어떤 무리로 이루어졌는지 16S로 조사합니다."}, {"t": "감염 진단", "d": "배양이 어려운 병원균을 16S 서열로 확인합니다."}],
    "learn": ["16S rRNA 유전자가 모든 세균에 있고 보존 구간과 변이 구간이 섞여 있어 ‘세균 바코드’로 쓰인다는 것", "BLAST의 16S 전용 데이터베이스로 검색하는 법", "16S로는 <b>속(genus)</b>까지는 잘 알 수 있지만 가까운 <b>종</b>은 구별이 어려울 수 있다는 한계", "BLAST 결과로 간이 계통수를 그리는 법"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>16S rRNA는 리보솜을 이루는 RNA입니다. 그 유전자(약 1,500염기)는 모든 세균에 있고, 아주 천천히 변하는 구간과 빨리 변하는 구간(V1~V9)이 번갈아 있어 세균을 분류하는 표준 유전자로 씁니다. 흔히 일치율 <b>98.7% 이상이면 같은 종 후보</b>로 봅니다.</p>"},
    "parts": [
        {"title": "1차시 · 미지 균주 검색하기", "short": "1차시", "time": "50분", "steps": [
            {"id": "sample", "title": "미지 균주 서열 받기", "time": "5분", "goal": "분석할 16S 서열을 준비한다.",
             "do": ["상황: 콩 뿌리에서 분리한 세균 한 균주의 16S 서열을 받았습니다(" + str(len(BV)) + "염기).", ui("복사") + "를 눌러 서열을 준비합니다."],
             "copy": [{"label": "미지 균주 16S rRNA", "note": str(len(BV)) + "염기", "text": fasta('isolate_R1_16S', BV)}]},
            {"id": "blast16s", "title": "16S 전용 데이터베이스로 BLAST", "time": "15분", "goal": "표준 균주의 16S만 모인 데이터베이스로 검색한다.", "link": {"label": "BLAST 열기", "url": BLAST_URL},
             "demo": "Database를 바꾸는 단계가 핵심입니다. 기본값(core_nt)으로 검색하면 이름이 정해지지 않은 균주가 많이 섞여 나옵니다.",
             "do": [ui("BLAST 열기") + "를 누르고 서열을 붙여 넣습니다.", "<b>Choose Search Set</b>에서 " + ui("rRNA/ITS databases") + "를 고릅니다.", "그 아래 목록에서 <b>16S ribosomal RNA sequences (Bacteria and Archaea)</b>를 고릅니다.", ui("BLAST") + "를 누릅니다.", "Descriptions 위 10줄의 학명과 Per. Ident를 기록합니다."],
             "see": "맨 위에 <b>Bacillus velezensis</b>가 나오고, 바로 아래에 <b>B. amyloliquefaciens, B. subtilis</b> 등 다른 Bacillus 종이 99% 이상으로 줄줄이 나옵니다.",
             "trouble": ["‘rRNA/ITS databases’ 선택지는 Database 칸 바로 위의 라디오 버튼입니다.", "결과가 수백 개면 Per. Ident 열 제목을 눌러 정렬하세요."],
             "record": [{"q": "1위와 2~5위의 일치율 차이는 얼마나 되나요?", "a": "1% 미만입니다. 1위 B. velezensis 100%, B. subtilis 약 99.7% 등 여러 종이 거의 같은 점수입니다."}]},
            {"id": "limit", "title": "‘속’은 확실, ‘종’은 애매", "time": "15분", "goal": "16S 동정의 한계를 숫자로 확인한다.",
             "do": ["아래 시뮬레이터 표의 각 줄을 눌러 해석을 읽습니다.", "98.7% 기준을 넘는 종이 몇 개인지 셉니다.", "‘이 균주는 무엇이라고 보고해야 할까?’를 조별로 정합니다."],
             "sim": {"id": "blast-reader", "title": "미지 균주 결과 해석", "hint": "일치율은 실제 16S 서열로 계산했습니다(B. velezensis NR_075005, B. subtilis NR_102783, P. fluorescens NR_115715, E. coli NR_024570). 점수·E value는 예시입니다.", "opts": {"hits": [
                 {"desc": "Bacillus velezensis strain FZB42 16S ribosomal RNA", "score": 2863, "cover": 100, "evalue": "0", "ident": 100.0, "good": True, "why": "1위지만 혼자가 아닙니다"},
                 {"desc": "Bacillus subtilis subsp. subtilis strain 168 16S ribosomal RNA", "score": 2846, "cover": 100, "evalue": "0", "ident": 99.7, "why": "98.7%를 훨씬 넘음 → 16S만으로는 B. velezensis와 구별 불가"},
                 {"desc": "Pseudomonas fluorescens strain CCM 2115 16S ribosomal RNA", "score": 1600, "cover": 99, "evalue": "0", "ident": 80.8, "bad": True, "why": "다른 문(phylum)의 세균"},
                 {"desc": "Escherichia coli strain U 5/41 16S ribosomal RNA", "score": 1500, "cover": 93, "evalue": "0", "ident": 78.7, "bad": True}]}},
             "see": "결론: ‘<b>Bacillus 속</b>(B. subtilis 무리)’까지는 확실하지만 종은 16S만으로 단정할 수 없습니다.",
             "record": [{"q": "이 균주를 보고서에 어떻게 쓰는 것이 정직한가요?", "a": "‘Bacillus sp. (B. subtilis 무리, 16S 99.7~100%)’처럼 속 수준으로 쓰고, 종 확인을 위해 gyrB 같은 다른 유전자나 유전체 분석이 필요하다고 적습니다."}]},
            {"id": "next", "title": "종까지 가려면?", "time": "15분", "goal": "추가 분석 방법을 조사한다.",
             "do": ["Bacillus 종 구별에 쓰는 유전자(gyrB, rpoB)를 검색해 봅니다.", "R&E 실험에서 균주를 동정할 때의 계획(16S → 추가 유전자 → 생화학 검사)을 세웁니다."]}
        ]},
        {"title": "2차시 · 결과로 계통수 그리기", "short": "2차시", "time": "50분", "steps": [
            {"id": "tree", "title": "BLAST 결과로 계통수 보기", "time": "25분", "goal": "BLAST 결과 위쪽 균주들의 관계를 계통수로 본다.", "link": {"label": "BLAST 열기", "url": BLAST_URL},
             "do": ["1차시 BLAST 결과 페이지로 돌아갑니다(또는 다시 검색).", "Descriptions 표 위 " + ui("Distance tree of results") + " 링크를 누릅니다.", "새 창의 계통수에서 내 서열(노란색 표시, query)을 찾습니다.", "내 서열과 같은 가지에 묶인 종들을 적습니다."],
             "see": "query가 Bacillus 종들과 촘촘한 가지에 묶이고, 다른 속은 먼 가지에 있습니다.",
             "trouble": ["링크가 안 보이면 표 위의 ‘Download’ 옆 메뉴를 찾아보세요. 결과 순서는 그대로입니다."]},
            {"id": "present", "title": "동정 보고서 발표", "time": "25분", "goal": "근거와 한계가 들어간 동정 결과를 발표한다.",
             "do": ["항목: 시료 출처, 서열 길이, 데이터베이스, 상위 결과 3개와 일치율, 결론(속 수준), 다음 실험 계획.", "조별 2분 발표."]}
        ]}],
    "wrapup": {"table": {"head": ["일치율", "흔한 해석"], "rows": [["98.7% 이상", "같은 종 후보(다른 근거로 확인 필요)"], ["94.5~98.7%", "같은 속, 다른 종"], ["86.5~94.5%", "같은 과"], ["86.5% 미만", "더 먼 무리"]]},
               "think": [{"q": "왜 사람 같은 진핵생물에는 16S 대신 18S rRNA를 쓸까요?", "a": "진핵생물의 리보솜 작은 소단위 RNA는 18S이기 때문입니다. 원핵생물(세균·고균)은 16S입니다."}]},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–5분", "균주 소개"], ["5–20분", "16S BLAST"], ["20–35분", "한계 해석"], ["35–50분", "추가 분석 조사"]]}, {"part": "2차시", "rows": [["0–25분", "Distance tree"], ["25–50분", "보고서 발표"]]}],
                "pitfalls": ["Database를 기본값(core_nt)으로 두면 ‘uncultured bacterium’이 많이 나옵니다. 16S 전용 DB를 쓰게 하세요."],
                "sources": [{"label": "NCBI RefSeq 16S", "note": "NR_075005.2 (B. velezensis FZB42), NR_102783.2 (B. subtilis 168), NR_115715.1, NR_024570.1"}, {"label": "기준값", "note": "종 경계 98.7%, 속 94.5%, 과 86.5% (Yarza 외 2014의 제안값)"}]}
}
save(r16)

# ------------------------------------------------------------------ #09 COVID
cov = {
    "id": "covid", "no": 9, "title": "코로나19 변이 추적", "question": "바이러스는 어디가 바뀌면서 더 잘 퍼지게 되었을까?",
    "meta": {"duration": "50분 × 2차시", "level": 2, "account": "필요 없음", "prep": [P1, "인터넷"]},
    "use": [{"t": "감염병 감시", "d": "각국이 바이러스 유전체를 읽어 새 변이주를 조기에 찾습니다."}, {"t": "백신 업데이트", "d": "스파이크 단백질의 변이를 보고 백신에 넣을 변이주를 정합니다."}, {"t": "치료 항체 설계", "d": "변이가 몰린 자리를 피하거나 겨냥해 항체를 설계합니다."}],
    "learn": ["Nextstrain 계통수에서 변이주(클레이드)의 출현 순서를 읽는 법", "스파이크 단백질의 수용체 결합 부위(RBD)가 사람 ACE2에 붙는 구조", "N501Y, E484K, K417N 같은 표기법 읽기(원래 아미노산·번호·바뀐 아미노산)", "변이가 결합 부위에 몰리는 이유를 자연선택으로 설명"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>SARS-CoV-2는 스파이크(S) 단백질의 RBD로 사람 세포의 ACE2 수용체에 붙습니다. <b>N501Y</b>는 ‘501번 아스파라진(N)이 타이로신(Y)으로 바뀜’이라는 뜻입니다. 전파력이 좋아지거나 항체를 피하는 변이가 선택되어 퍼집니다.</p>"},
    "parts": [
        {"title": "1차시 · 변이주의 족보", "short": "1차시", "time": "50분", "steps": [
            {"id": "nextstrain", "title": "Nextstrain 계통수 열기", "time": "15분", "goal": "실시간 계통수에서 변이주의 출현 순서를 확인한다.", "link": {"label": "Nextstrain 열기", "url": "https://nextstrain.org/ncov/open/global/all-time"},
             "demo": "화면 왼쪽 위 날짜 축(가로)이 시간이라는 것, 점 하나가 바이러스 유전체 하나라는 것을 먼저 짚어 주세요.",
             "do": [ui("Nextstrain 열기") + "를 누릅니다(공개 데이터, 로그인 필요 없음).", "가운데 계통수에서 가로축이 날짜(시간)임을 확인합니다.", "왼쪽 " + ui("Color By") + " 메뉴가 <b>Clade</b>인지 확인합니다.", "색깔 범례에서 Alpha, Delta, Omicron 계열을 찾아 처음 나타난 시기를 적습니다.", "점 하나에 마우스를 올려 국가와 날짜를 확인합니다."],
             "see": "계통수 왼쪽(초기)에서 오른쪽(최근)으로 갈수록 새 클레이드가 가지를 치며 이어집니다.",
             "trouble": ["화면이 무거우면 아래 지도(Map) 패널을 접으세요.", "모바일에서는 가로 화면으로 보세요."],
             "record": [{"q": "Alpha, Delta, Omicron이 처음 보인 시기를 순서대로 쓰세요.", "a": "Alpha(2020년 말) → Delta(2021년) → Omicron(2021년 말). 계통수에서 각 가지가 시작되는 날짜로 확인합니다."}]},
            {"id": "genotype", "title": "501번 자리 색칠하기", "time": "20분", "goal": "특정 아미노산 자리의 변이가 언제 퍼졌는지 본다.",
             "do": [ui("Color By") + "를 " + ui("Genotype") + "으로 바꿉니다.", "Gene에 " + kbd("S") + ", Position에 " + kbd("501") + "을 입력합니다.", "N(원래)과 Y(변이)의 색이 시간에 따라 어떻게 바뀌는지 봅니다.", "같은 방법으로 484번, 417번도 확인합니다."],
             "see": "501번이 Y인 가지가 점점 넓어져 최근에는 대부분이 Y가 됩니다.",
             "record": [{"q": "N501Y가 여러 변이주에서 따로따로 나타나 퍼진 이유를 추측해 보세요.", "a": "이 변이가 ACE2 결합을 강하게 해 전파에 유리했기 때문에 자연선택으로 여러 번 선택되었다고 볼 수 있습니다(수렴 진화)."}]},
            {"id": "notation", "title": "변이 표기법 연습", "time": "15분", "goal": "변이 이름을 읽고 쓴다.",
             "do": ["E484K, K417N, N501Y를 각각 ‘원래 아미노산 – 번호 – 바뀐 아미노산’으로 풀어 씁니다.", "아미노산 한 글자 표에서 성질(전하, 크기)을 찾아 적습니다."],
             "record": [{"q": "E484K는 전하가 어떻게 바뀌나요?", "a": "글루탐산(E, 음전하) → 라이신(K, 양전하). 전하가 정반대가 되어 항체 결합이 약해질 수 있습니다."}]}
        ]},
        {"title": "2차시 · 구조에서 변이 위치 보기", "short": "2차시", "time": "50분", "steps": [
            {"id": "rbd", "title": "RBD–ACE2 결합 구조(6M0J) 보기", "time": "25분", "goal": "변이 자리가 ACE2와 맞닿는 곳에 있는지 확인한다.", "link": {"label": "RCSB PDB 6M0J 열기", "url": "https://www.rcsb.org/structure/6M0J"},
             "do": ["6M0J 페이지에서 제목 <b>SARS-CoV-2 spike receptor-binding domain bound with ACE2</b>를 확인합니다.", "아래 시뮬레이터에서 " + ui("결합면 확대") + "를 누릅니다.", "회색(ACE2)과 초록(RBD)이 맞닿는 곳에서 분홍 막대(417, 484, 501번)를 찾습니다.", ui("표면 보기") + "로 두 단백질이 맞물린 모습을 봅니다."],
             "sim": {"id": "mol3d", "title": "스파이크 RBD + 사람 ACE2 (PDB 6M0J)", "hint": "회색 = 사람 ACE2(A사슬), 초록 = 바이러스 RBD(E사슬), 분홍 = 변이가 자주 나타난 자리.", "opts": {
                 "file": "data/structures/6M0J_RBD_ACE2.txt", "base": {"cartoon": {"color": "#b9c6c1"}},
                 "styles": [{"sel": {"chain": "E"}, "style": {"cartoon": {"color": "#8fd19e"}}},
                            {"sel": {"chain": "E", "resi": [417, 484, 501]}, "style": {"cartoon": {"color": "#8fd19e"}, "stick": {"colorscheme": "magentaCarbon", "radius": 0.35}}},
                            {"sel": {"chain": "A", "resi": [41, 353]}, "style": {"cartoon": {"color": "#b9c6c1"}, "stick": {"colorscheme": "cyanCarbon", "radius": 0.25}}}],
                 "views": [{"label": "결합면 확대", "sel": {"chain": "E", "resi": [417, 449, 484, 493, 498, 501, 505]}, "zoom": 0.8}],
                 "labels": [{"sel": {"chain": "E", "resi": 501, "atom": "CA"}, "text": "N501"}, {"sel": {"chain": "E", "resi": 484, "atom": "CA"}, "text": "E484"}, {"sel": {"chain": "E", "resi": 417, "atom": "CA"}, "text": "K417"}],
                 "legend": [{"color": "#8fd19e", "text": "RBD (바이러스)"}, {"color": "#b9c6c1", "text": "ACE2 (사람)"}, {"color": "#d6336c", "text": "변이 자리"}, {"color": "#1c9fd1", "text": "ACE2 Tyr41·Lys353"}],
                 "surface": {"sel": {"chain": "E"}, "opacity": 0.6}}},
             "see": "501번은 ACE2의 Tyr41·Lys353 바로 앞, 417번도 결합면에 있습니다. 484번은 결합면 가장자리로, 항체가 붙는 자리이기도 합니다.",
             "record": [{"q": "변이가 RBD에 몰리는 이유는?", "a": "RBD는 수용체 결합(전파력)과 중화 항체 결합(면역 회피)이 모두 일어나는 곳이라, 여기 변이가 바이러스의 생존에 가장 큰 영향을 주기 때문입니다."}]},
            {"id": "discuss", "title": "토의: 다음 변이는 어디서?", "time": "25분", "goal": "구조와 진화 지식을 종합해 예측한다.",
             "do": ["Nextstrain에서 최근 많이 보이는 변이 자리 하나를 골라 Genotype으로 확인합니다.", "그 자리가 RBD 안인지 밖인지 구조에서 찾습니다.", "‘백신 업데이트가 필요한 이유’를 서열·구조 근거로 씁니다."]}
        ]}],
    "wrapup": {"table": {"head": ["변이", "뜻", "주요 영향(알려진 것)"], "rows": [["N501Y", "Asn → Tyr", "ACE2 결합 강화"], ["E484K", "Glu → Lys", "일부 항체 회피"], ["K417N", "Lys → Asn", "일부 항체 회피"]]}},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–15분", "Nextstrain 기본"], ["15–35분", "Genotype 색칠"], ["35–50분", "표기법"]]}, {"part": "2차시", "rows": [["0–25분", "6M0J 구조"], ["25–50분", "토의"]]}],
                "pitfalls": ["Nextstrain은 데이터가 커서 학교 PC에서 느릴 수 있습니다. 교사 화면 시연 후 학생은 시뮬레이터 위주로 진행해도 됩니다."],
                "sources": [{"label": "Nextstrain SARS-CoV-2 (open data)", "url": "https://nextstrain.org/ncov/open/global/all-time"}, {"label": "RCSB PDB 6M0J", "url": "https://www.rcsb.org/structure/6M0J"}]}
}
save(cov)

# ------------------------------------------------------------------ #10 primer
G = DATA['gfp']; F = 'CTGTCAGTGGAGAGGGTGAAG'; R = 'GGGCAGATTGTGTGGACAGG'
pr = {
    "id": "primer", "no": 10, "title": "PCR 프라이머 설계", "question": "원하는 DNA 구간만 골라 복제하려면 프라이머를 어떻게 만들어야 할까?",
    "meta": {"duration": "50분 × 2차시", "level": 2, "account": "필요 없음", "prep": [P1, "인터넷"]},
    "use": [{"t": "진단 PCR", "d": "코로나19 PCR 검사는 바이러스 유전자에만 붙는 프라이머로 증폭합니다."}, {"t": "유전자 클로닝", "d": "원하는 유전자만 증폭해 플라스미드에 넣을 때 씁니다."}, {"t": "학교 PCR 실험", "d": "실험 전에 설계·검증을 컴퓨터로 해 두면 실패를 줄일 수 있습니다."}],
    "learn": ["좋은 프라이머의 조건: 길이 18~24, GC 40~60%, Tm 55~65°C, 3' 끝 G/C 1~3개", "정방향(F)과 역방향(R) 프라이머가 서로 반대 가닥에 붙는 원리", "Primer-BLAST로 설계하고 특이성(엉뚱한 곳에 안 붙는지)을 확인하는 법", "PCR 산물 크기를 미리 계산하는 법"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>PCR은 두 프라이머 사이 구간만 복제합니다. F 프라이머는 주형의 위 가닥 서열 그대로, R 프라이머는 아래 가닥에 붙으므로 위 가닥의 <b>역상보 서열</b>로 씁니다. 두 프라이머의 녹는점(Tm)이 비슷해야 같은 온도에서 함께 붙습니다.</p>"},
    "parts": [
        {"title": "1차시 · 좋은 프라이머의 조건", "short": "1차시", "time": "50분", "steps": [
            {"id": "rules", "title": "나쁜 프라이머 고쳐 보기", "time": "20분", "goal": "규칙을 숫자로 확인하며 익힌다.",
             "do": ["아래 시뮬레이터의 F 칸에 GFP 첫 20염기 " + kbd(G[:20]) + "를 넣습니다.", "GC%와 Tm이 주황(기준 밖)인지 확인합니다.", "F 칸에 " + kbd(F) + "를 넣고 숫자가 어떻게 바뀌는지 봅니다.", "R 칸의 서열이 주형 어디에 붙는지, 산물 크기가 얼마인지 확인합니다."],
             "sim": {"id": "primer-check", "title": "프라이머 검사기 (GFP 주형)", "hint": "초록 = 기준 안, 주황 = 주의, 분홍 = 나쁨.", "opts": {"template": G, "fwd": G[:20], "rev": R}},
             "see": "첫 20염기는 GC 35%, Tm 약 46°C로 너무 낮고, 고친 F는 GC 52%, Tm 약 59°C로 R과 비슷합니다. 산물은 <b>" + str(G.index(DATA['gfp'][G.index(F):]) if False else (G.index('CCTGTCCACACAATCTGCCC') + 20 - G.index(F))) + " bp</b>입니다.",
             "record": [{"q": "두 프라이머의 Tm 차이가 크면 어떤 문제가 생기나요?", "a": "낮은 Tm에 맞추면 높은 쪽이 엉뚱한 곳에도 붙고, 높은 Tm에 맞추면 낮은 쪽이 잘 붙지 않아 증폭이 약해집니다."}]},
            {"id": "rc", "title": "R 프라이머가 역상보인 이유", "time": "15분", "goal": "두 가닥과 5'→3' 방향을 그림으로 이해한다.",
             "do": ["노트에 이중 가닥 DNA를 그리고 5', 3'을 표시합니다.", "F는 위 가닥과 같은 서열로 아래 가닥에 붙어 오른쪽으로, R은 아래 가닥과 같은 서열로 위 가닥에 붙어 왼쪽으로 늘어남을 화살표로 그립니다.", "시뮬레이터 R 칸의 서열을 거꾸로 뒤집고 상보 염기로 바꿔 GFP 서열에서 찾아봅니다."],
             "record": [{"q": "R 프라이머 GGGCAGATTGTGTGGACAGG의 역상보 서열은?", "a": "CCTGTCCACACAATCTGCCC. 이 서열이 GFP 위 가닥에 있습니다."}]},
            {"id": "design", "title": "내 프라이머 설계해 보기", "time": "15분", "goal": "규칙을 지켜 다른 구간의 프라이머를 직접 만든다.",
             "do": ["GFP 주형의 다른 구간에서 20염기를 골라 F로 넣어 봅니다.", "모든 칸이 초록이 될 때까지 위치를 조정합니다.", "산물 크기가 300~600 bp가 되도록 R도 바꿔 봅니다."]}
        ]},
        {"title": "2차시 · Primer-BLAST로 설계와 검증", "short": "2차시", "time": "50분", "steps": [
            {"id": "pblast", "title": "Primer-BLAST로 자동 설계", "time": "25분", "goal": "실제 연구 도구로 프라이머를 설계한다.", "link": {"label": "Primer-BLAST 열기", "url": "https://www.ncbi.nlm.nih.gov/tools/primer-blast/"},
             "do": [ui("Primer-BLAST 열기") + "를 누릅니다.", "<b>PCR Template</b> 칸에 GFP 서열을 붙여 넣습니다(아래 복사).", "<b>PCR product size</b>를 Min " + kbd("300") + ", Max " + kbd("600") + "으로 정합니다.", "<b>Primer Pair Specificity Checking Parameters</b>의 Database는 <b>Refseq mRNA</b>, Organism은 <b>Homo sapiens</b>로 둡니다.", ui("Get Primers") + "를 누릅니다.", "Primer pair 1의 서열, Tm, GC%, Product length를 적습니다."],
             "copy": [{"label": "GFP CDS (M62653, 717염기)", "text": fasta('GFP_CDS', G)}],
             "see": "Primer pair 1~10이 나오고, 각 쌍에 Tm 약 59~61°C, GC 45~60%가 표시됩니다. 특이성 검사 결과 사람 mRNA에는 붙는 곳이 없다고 나옵니다.",
             "trouble": ["결과가 1~2분 걸릴 수 있습니다.", "‘No primers found’가 나오면 product size 범위를 넓히세요."],
             "record": [{"q": "특이성 검사에서 사람 mRNA를 고른 이유는?", "a": "사람 세포에 넣은 GFP 유전자를 검출할 때 사람 유전자가 잘못 증폭되지 않는지 확인하기 위해서입니다."}]},
            {"id": "check", "title": "자동 설계 결과 검사하기", "time": "25분", "goal": "Primer-BLAST 결과를 시뮬레이터로 다시 검증한다.",
             "do": ["Primer pair 1의 F, R을 1차시 시뮬레이터에 넣습니다.", "산물 크기가 Primer-BLAST 값과 같은지 확인합니다.", "Tm 값이 조금 다른 이유(계산식 차이)를 토의합니다."]}
        ]}],
    "wrapup": {"table": {"head": ["항목", "좋은 범위"], "rows": [["길이", "18~24 nt"], ["GC%", "40~60%"], ["Tm", "55~65°C, 두 프라이머 차이 5°C 이내"], ["3' 끝", "마지막 5개 중 G/C 1~3개"], ["피할 것", "같은 염기 4~5개 연속, 자기 상보 서열"]]}},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–20분", "나쁜 프라이머 고치기"], ["20–35분", "역상보 그림"], ["35–50분", "직접 설계"]]}, {"part": "2차시", "rows": [["0–25분", "Primer-BLAST"], ["25–50분", "검증"]]}],
                "pitfalls": ["R 프라이머를 위 가닥 서열 그대로 쓰는 실수가 가장 많습니다.", "시뮬레이터 Tm은 간이식이라 Primer-BLAST와 1~3°C 다를 수 있습니다."],
                "sources": [{"label": "GenBank M62653 GFP CDS"}, {"label": "Primer-BLAST", "url": "https://www.ncbi.nlm.nih.gov/tools/primer-blast/"}]}
}
save(pr)

# ------------------------------------------------------------------ #11 restriction
PU = DATA['puc19']
SITES = {'EcoRI': ('GAATTC', 1), 'HindIII': ('AAGCTT', 1), 'BamHI': ('GGATCC', 1), 'PvuII': ('CAGCTG', 3), 'ScaI': ('AGTACT', 3), 'NdeI': ('CATATG', 2), 'SspI': ('AATATT', 3), 'PvuI': ('CGATCG', 4)}
import re
sites = []
for e, (s, off) in SITES.items():
    for m in re.finditer('(?=' + s + ')', PU + PU[:5]):
        if m.start() < len(PU):
            sites.append({"enzyme": e, "pos": m.start() + off})
rs = {
    "id": "restriction", "no": 11, "title": "제한효소 지도와 가상 전기영동", "question": "플라스미드를 잘랐을 때 겔에 띠가 몇 개, 어디에 생길까?",
    "meta": {"duration": "50분 × 1차시", "level": 1, "account": "필요 없음", "prep": [P1, "인터넷"]},
    "use": [{"t": "재조합 확인", "d": "유전자를 넣은 플라스미드를 잘라 띠 크기로 제대로 들어갔는지 확인합니다."}, {"t": "실험 설계", "d": "어떤 효소로 자를지 미리 계산해 실험을 줄입니다."}, {"t": "학교 실험 연계", "d": "전기영동 실험 결과를 예측하고 실제와 비교합니다."}],
    "learn": ["제한효소가 특정 서열(예: EcoRI = GAATTC)을 자른다는 것", "원형 DNA는 n번 자르면 n조각, 선형 DNA는 n+1조각이 된다는 것", "조각 크기로 겔 띠 위치를 예측하는 법(작을수록 멀리 이동)", "NEBcutter 사용법"],
    "concept": {"title": "먼저 알고 가기", "html": "<p>오늘의 재료는 실험실에서 가장 많이 쓰는 플라스미드 <b>pUC19</b>(2,686 bp, 원형)입니다. 제한효소마다 자르는 위치가 정해져 있어, 서열만 알면 조각 크기를 계산할 수 있습니다.</p>"},
    "parts": [{"title": "1차시 · 자르고 예측하고 확인하기", "short": "1차시", "time": "50분", "steps": [
        {"id": "nebcutter", "title": "NEBcutter로 절단 지도 그리기", "time": "15분", "goal": "플라스미드에서 효소별 절단 위치를 찾는다.", "link": {"label": "NEBcutter 열기", "url": "https://nc3.neb.com/NEBcutter/"},
         "do": [ui("NEBcutter 열기") + "를 누릅니다.", "아래 pUC19 서열을 복사해 입력 칸에 붙여 넣습니다(또는 GenBank 번호 " + kbd("L09137") + ").", "모양(topology)을 <b>Circular</b>로 고릅니다.", ui("Submit") + "을 누릅니다.", "지도에서 <b>EcoRI, HindIII, PvuII, ScaI</b>의 위치 숫자를 찾아 적습니다."],
         "copy": [{"label": "pUC19 전체 서열 (2,686 bp)", "note": "GenBank L09137", "text": fasta('pUC19', PU)}],
         "see": "EcoRI 396, HindIII 447 근처(다중 클로닝 자리), PvuII 두 곳(306, 628 근처), ScaI 2177 근처가 표시됩니다.",
         "trouble": ["위치 숫자는 도구마다 1~5 정도 다를 수 있습니다(자르는 지점 기준 차이).", "‘1 cutter’만 보이게 되어 있으면 표시 옵션에서 2 cutters도 켜세요."],
         "record": [{"q": "다중 클로닝 자리(MCS)란?", "a": "여러 제한효소 자리가 좁은 구간(396~454번)에 모여 있어 원하는 효소로 유전자를 끼워 넣을 수 있게 만든 곳입니다."}]},
        {"id": "predict", "title": "띠 위치 예측하기", "time": "20분", "goal": "조각 크기를 계산하고 가상 겔로 확인한다.",
         "do": ["EcoRI만 넣으면 원형 DNA가 몇 조각이 될지 예측합니다.", "PvuII(두 곳)로 자른 조각 크기를 직접 계산합니다: 628 − 306 = ?, 2686 − ? = ?", "EcoRI + ScaI 조각 크기를 계산합니다.", "시뮬레이터에서 레인마다 효소를 고르고 결과를 비교합니다."],
         "sim": {"id": "gel", "title": "가상 전기영동 (pUC19)", "hint": "레인을 고르고 효소를 체크하세요. 절단 위치는 실제 pUC19 서열에서 찾은 것입니다.", "opts": {"plasmid": {"name": "pUC19", "length": len(PU)}, "sites": sites, "ladder": [10000, 5000, 3000, 2000, 1500, 1000, 700, 500, 300, 200, 100], "presets": [[], ["EcoRI"], ["PvuII"], ["EcoRI", "ScaI"]]}},
         "see": "EcoRI = 2,686 bp 한 띠, PvuII = 2,364 + 322 bp, EcoRI + ScaI = 1,781 + 905 bp.",
         "record": [{"q": "원형 DNA를 두 곳에서 자르면 몇 조각인가요? 선형이면?", "a": "원형 2조각, 선형 3조각"}]},
        {"id": "design", "title": "실험 설계 문제", "time": "15분", "goal": "원하는 띠 패턴을 만드는 효소 조합을 찾는다.",
         "do": ["문제: ‘1,000 bp보다 작은 조각이 꼭 하나 생기는 조합’을 찾습니다.", "문제: ‘조각이 3개 생기는 조합’을 찾습니다.", "찾은 조합을 시뮬레이터로 확인합니다."],
         "record": [{"q": "조각이 3개 생기는 조합의 예는?", "a": "PvuII + ScaI, EcoRI + PvuII 등 서로 다른 위치를 세 곳 자르는 조합"}]}
    ]}],
    "wrapup": {"table": {"head": ["레인", "효소", "예상 조각(bp)"], "rows": [["1", "자르지 않음", "꼬인 원형 (크기와 다른 위치)"], ["2", "EcoRI", "2,686"], ["3", "PvuII", "2,364 + 322"], ["4", "EcoRI + ScaI", "1,781 + 905"]]}},
    "teacher": {"timeline": [{"part": "1차시", "rows": [["0–15분", "NEBcutter"], ["15–35분", "예측과 가상 겔"], ["35–50분", "설계 문제"]]}],
                "pitfalls": ["원형/선형 조각 수 혼동이 가장 많습니다.", "자르지 않은 원형 플라스미드는 초나선 때문에 실제 겔에서 더 빨리 이동합니다."],
                "sources": [{"label": "GenBank L09137 (pUC19)", "url": "https://www.ncbi.nlm.nih.gov/nuccore/L09137"}, {"label": "NEBcutter", "url": "https://nc3.neb.com/NEBcutter/"}]}
}
save(rs)
set_ready(['blast','barcode','rrna16s','covid','primer','restriction'])
