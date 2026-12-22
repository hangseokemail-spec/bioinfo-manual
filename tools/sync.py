"""매뉴얼 JSON을 훑어 topics.json의 영상 편수와 단계 제목(첫 화면 카드에 보임)을 갱신한다.

매뉴얼에 video를 추가하거나 뺀 뒤 실행:  python3 tools/sync.py
"""
import glob, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
counts = {}
steps = {}
for f in glob.glob(str(ROOT / 'data' / 'manuals' / '*.json')):
    d = json.load(open(f, encoding='utf-8'))
    steps[d['id']] = [s['title'] for p in d['parts'] for s in p['steps']]
    n = sum(1 for p in d['parts'] for s in p['steps'] if s.get('video'))
    if n:
        counts[d['id']] = n

p = ROOT / 'data' / 'topics.json'
t = json.loads(p.read_text(encoding='utf-8'))
for x in t['topics']:
    n = counts.get(x['id'])
    if n:
        x['videos'] = n
    else:
        x.pop('videos', None)
    if steps.get(x['id']):
        x['steps'] = steps[x['id']]
p.write_text(json.dumps(t, ensure_ascii=False, indent=2), encoding='utf-8')
print('영상 편수 갱신:', counts or '없음')
