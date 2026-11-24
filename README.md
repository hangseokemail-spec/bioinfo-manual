# 바이오인포매틱스 실습 매뉴얼

과학고 생명과학 수업용 바이오인포매틱스 실습 매뉴얼 웹앱. 20가지 주제, 일반생물학 수준.

## 쓰는 법

- 정적 사이트입니다. GitHub Pages에 그대로 올리면 됩니다(서버 불필요).
- 로컬에서 보려면 **웹 서버로** 열어야 합니다(JSON을 fetch하므로 `file://`로는 안 됩니다).
  ```
  python3 -m http.server 8000
  # 브라우저에서 http://localhost:8000
  ```

## 석스 가판대 단추

`index.html` 맨 끝의 `home.js` 한 줄(`data-hide-over="#classmode"`, 수업 모드가 열려 있는 동안은 숨김)은
석스 가판대(https://hangseokemail-spec.github.io/)로 돌아가는 떠 있는 단추입니다. 화면을 다시 만들어도 **이 한 줄은 지우지 마세요.**
단추 모양은 가판대 저장소의 `home.js`에서 고칩니다.

## 구조

```
index.html              앱 껍데기
assets/app.css          스타일 (라이트·다크 테마)
assets/app.js           카드·탭·매뉴얼 렌더러, 수업 모드, 영상 플레이어
assets/sims/common.js   공용 시뮬레이터 12종
assets/sims/tour.js     화면 안내·유전 암호표·아미노산 성질
assets/sims/more.js     집단 빈도 막대·불일치 실험·서열 찾기
assets/sims/abo.js      ABO 전용 시뮬레이터 4종
tools/tours.py          NCBI 등 사이트 화면의 배치도 (page-tour 입력)
tools/tours2.py         #06~#20 에서 쓰는 사이트 배치도 18종
tools/wire.py           #01~#05 단계에 영상/시뮬레이터를 붙이는 스크립트
tools/wire2.py          #06~#20 단계에 영상/시뮬레이터를 붙이는 스크립트
tools/check.py          전체 매뉴얼을 브라우저로 열어 렌더링·콘솔 오류 확인
data/topics.json        주제 20개 목록 (카드에 보이는 내용)
data/primer.json        모든 매뉴얼 맨 위에 붙는 '처음이신가요?' 안내와 용어 사전
data/manuals/<id>.json  매뉴얼 1개 = 파일 1개
data/structures/*.txt   3D 구조 파일 (PDB 형식, 확장자만 .txt)
data/screencasts/*      화면 녹화 mp4 + 썸네일 jpg + 챕터 json
tools/                  매뉴얼 JSON 생성 스크립트와 녹화 스크립트
```

## 매뉴얼 JSON 형식

```jsonc
{
  "id": "abo", "no": 5,
  "title": "...", "question": "한 줄 탐구 질문",
  "meta": { "duration": "50분 × 2차시", "level": 2, "account": "필요 없음", "prep": [...] },
  "use":   [ { "t": "어디에 쓰나", "d": "설명" } ],
  "learn": [ "무엇을 알 수 있나 (HTML 가능)" ],
  "concept": { "title": "먼저 알고 가기", "html": "...", "figure": "<svg>...", "sim": {...} },
  "parts": [ { "title": "1차시 · ...", "short": "1차시", "time": "50분", "steps": [
    { "id": "...", "title": "...", "time": "10분", "goal": "...",
      "intro": "...",                      // 선택: 단계 앞 설명
      "demo": "...",                       // 교사용 보기에서만 표시
      "link": { "label": "...", "url": "..." },   // 또는 배열
      "video": { "name": "abo-expasy", "title": "...", "note": "..." },
      "do":   [ "따라하기 1", "따라하기 2" ],
      "copy": [ { "label": "...", "note": "...", "text": "복사될 내용" } ],
      "see":  "이렇게 보이면 성공",
      "sim":  { "id": "translator", "title": "...", "hint": "...", "opts": {...} },
      "trouble": [ "막히면 이렇게" ],
      "record":  [ { "q": "질문", "a": "정답(버튼을 눌러야 보임)" } ] }
  ] } ],
  "wrapup":  { "table": {...}, "think": [{q,a}], "next": "..." },
  "teacher": { "timeline": [...], "pitfalls": [...], "assess": "...", "sources": [...] },
  "scripts": [ "assets/sims/common.js" ],   // 이 매뉴얼이 쓰는 시뮬레이터 파일
  "data":    { }                            // 시뮬레이터에 넘길 서열 등
}
```

## 시뮬레이터

`window.BIM_SIMS[이름] = function(el, ctx)` 로 등록합니다. `ctx.opts`가 매뉴얼 JSON의 `sim.opts`입니다.

| id | 하는 일 |
|---|---|
| `seq-align` | 정렬 결과 읽기 (차이 자리 찾기) |
| `translator` | 6개 읽기틀 번역 + 점돌연변이 |
| `blast-reader` | BLAST 결과표 해석 |
| `gel` | 제한효소 절단 → 가상 전기영동 |
| `primer-check` | 프라이머 Tm·GC·특이성 검사 |
| `pam-finder` | PAM 찾기 → 가이드 RNA |
| `mol3d` | 3D 구조 보기 (3Dmol.js) |
| `upgma` | 거리 행렬 → 계통수 단계별 |
| `hw` | 하디-바인베르크 계산 |
| `sorter` | 분류 퀴즈 |
| `poses` | 도킹 결과 해석 |
| `network` | 단백질 상호작용 네트워크 |
| `page-tour` | 사이트 화면 배치도. 번호를 눌러 어디를 봐야 하는지 익힘 |
| `codon-table` | 유전 암호표 (코돈 ↔ 아미노산) |
| `aa-props` | 아미노산 두 개의 곁사슬·전하·친수성 비교 (16종) |
| `seq-find` | 서열에서 짧은 패턴(모티프) 찾기 — 위치와 설명 표시 |
| `bars` | 집단별 빈도·점수 막대그래프. 막대를 누르면 해설 |
| `mismatch` | 가이드 RNA에 불일치를 넣어 Cas9 결합 여부 판단 |
| `abo-*` | ABO 전용 4종 |

모든 단계(104개)에 영상 또는 시뮬레이터가 하나씩 붙어 있습니다.
붙은 상태는 `python3 tools/check.py`로 확인합니다.

## 매뉴얼 추가·수정

```
cd tools
python3 build_abo.py       # data/manuals/abo.json 생성
```
`tools/mk.py`의 `save()`가 JSON을 쓰고 `set_ready()`가 topics.json의 상태를 바꿉니다.
새 주제는 `data/topics.json`에 항목을 추가하고 `status`를 `soon` → `ready`로 바꾸면 카드가 활성화됩니다.

## 검증

```
cd tools
python3 check.py
```
20개 매뉴얼을 실제 브라우저(Chromium)로 모두 열어, 시뮬레이터가 빈 채로 남지 않는지,
3D 구조가 실패하지 않는지, 콘솔 오류가 없는지, 수업 모드가 열리는지 확인합니다.

`main`에 푸시하면 **GitHub Actions가 같은 검사를 자동으로 돌립니다**
(`.github/workflows/매뉴얼 검사`). 공개 저장소라 실행 시간은 무료입니다. 검사 항목:

1. 모든 JSON 문법
2. 참조 무결성 — 시뮬레이터 id가 JS에 있는지, `scripts`에 해당 파일이 들어 있는지,
   영상 mp4·jpg와 구조 파일이 실제로 있는지, 모든 단계에 영상이나 시뮬레이터가 붙어 있는지,
   `topics.json`의 영상 편수가 실제와 맞는지
3. 영상이 1분을 넘지 않는지
4. 브라우저 렌더링 (위 `check.py`)

빨간 X가 뜨면 저장소 **Actions** 탭에서 어느 줄이 문제인지 볼 수 있습니다.
수업 전에 내용을 고쳤을 때 깨진 채로 학생에게 가는 것을 막아 줍니다.

## 터미널 없이 내용 고치기

매뉴얼은 전부 JSON 파일이라 글자만 고치면 됩니다. 터미널을 쓰지 않는 세 가지 방법:

| 방법 | 설치 | 쓸 때 |
|---|---|---|
| **github.dev** (권장) | 없음 | 저장소 화면에서 **`.`(마침표) 키**를 누르면 브라우저에 VS Code가 열립니다. 파일을 고치고 왼쪽 Source Control에서 커밋하면 바로 배포됩니다. 무료, GitHub 로그인만 필요 |
| GitHub 웹 편집 | 없음 | 파일을 열고 연필 아이콘 → 고치고 Commit changes. 한 파일만 빠르게 고칠 때 |
| GitHub Desktop | 설치 필요 (Windows·macOS, Linux 미지원) | 무료. 여러 파일을 한 번에 고치거나 변경 내용을 나란히 비교해 볼 때 편합니다 |

어느 방법으로 고쳐도 위의 자동 검사가 돌아가므로, 오타로 매뉴얼이 깨지면 Actions 탭에 빨간 X가 뜹니다.

> 영상을 새로 녹화하거나 매뉴얼을 새로 만드는 일(`tools/*.py`)은 파이썬과 Playwright가 필요해
> 터미널에서 해야 합니다. **글자·숫자·설명을 고치는 일은 위 표만으로 충분합니다.**

## 화면 녹화

```
cd tools
python3 record.py abo-expasy          # 하나만
python3 record.py                      # 전부
```
대본은 `tools/scripts_*.py`에 있고 `@script('이름')`으로 등록합니다.
`record.py`가 3단계로 다듬습니다 — 대본의 명시적 `dead()` 구간 삭제 → 정지 화면 2초 초과분 삭제
→ 챕터 사이 간격 3초 초과분 삭제. 결과는 보통 10~20초입니다.

`www.ncbi.nlm.nih.gov`는 자동화 접속을 차단하므로 녹화할 수 없습니다
(Primer-BLAST, ClinVar, dbSNP, Gene, ORFfinder). 이들은 `page-tour` 배치도로 대신합니다.
`blast.ncbi.nlm.nih.gov`는 녹화됩니다.
완성 영상은 **1분 이내**가 되도록 세 단계로 다듬습니다(실제로는 12~21초).
1. 대본에서 `r.dead(...)`로 감싼 대기 구간을 통째로 잘라냅니다(서버 계산 대기 등).
2. `freezedetect`로 화면이 실제로 멈춘 구간을 찾아 2.0초까지만 남깁니다.
3. 장면(챕터) 사이가 3초를 넘으면 가운데를 잘라냅니다(작은 애니메이션 때문에 2단계를 피해 간 구간).
챕터 시각은 세 단계 모두에서 자동으로 당겨집니다.

`tools/scripts_abo.py`에 대본을 쓰면 실제 사이트를 조작하며 녹화하고
`data/screencasts/<이름>.mp4`, 썸네일 `.jpg`, 챕터 `.json`을 만듭니다.
녹화를 추가·삭제한 뒤에는 `python3 tools/sync.py`를 실행해 카드의 영상 편수 표시를 맞춥니다.
영상이 있는 단계는 주제 카드의 `▶ 영상 N편` 칩, 목차의 `▶` 표시, 단계 제목 옆 `▶ 영상 포함` 배지로 나타납니다.
NCBI는 자동 접속을 차단하므로 녹화 대상에서 제외했습니다.

## 출처

각 매뉴얼의 **교사용 운영 안내 → 데이터와 출처**에 서열 accession, PDB ID, 도구 논문을 적어 두었습니다.
서열과 구조는 모두 NCBI·RCSB PDB·EMBL-EBI의 공개 데이터에서 받아 수치를 검증했습니다.
