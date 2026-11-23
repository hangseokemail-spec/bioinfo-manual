"""매뉴얼 JSON 공용 도우미."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.load(open(ROOT / 'tools' / 'derived.json', encoding='utf-8'))
COMMON = ['assets/sims/common.js']


def fasta(name, s, w=60):
    return '>' + name + '\n' + '\n'.join(s[i:i + w] for i in range(0, len(s), w))


def ui(t):
    return '<span class="ui">' + t + '</span>'


def kbd(t):
    return '<kbd>' + t + '</kbd>'


def save(m):
    m.setdefault('scripts', COMMON)
    out = ROOT / 'data' / 'manuals' / (m['id'] + '.json')
    out.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
    print('wrote', out.name, out.stat().st_size)


def set_ready(ids):
    p = ROOT / 'data' / 'topics.json'
    t = json.loads(p.read_text(encoding='utf-8'))
    for x in t['topics']:
        if x['id'] in ids:
            x['status'] = 'ready'
    p.write_text(json.dumps(t, ensure_ascii=False, indent=2), encoding='utf-8')
