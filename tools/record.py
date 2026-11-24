"""수업 매뉴얼용 화면 녹화기.

실제 웹사이트를 직접 조작하면서 화면을 녹화하고, 단계마다 시각(챕터)을 기록한다.
  python3 tools/record.py abo-clustal
결과: data/screencasts/<name>.mp4 와 <name>.json (챕터 목록)

주의
- 사람이 하듯 한 번에 한 작업만 하고, 공개 서비스에는 작업을 1건만 제출한다.
- 봇 차단이 있는 사이트(NCBI)는 녹화하지 않는다.
"""
import asyncio, json, os, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'data' / 'screencasts'
OUT.mkdir(parents=True, exist_ok=True)
TMP = pathlib.Path('/tmp/rec')
W, H = 1280, 800
PROXY = os.environ.get('HTTPS_PROXY')

HILITE = """
(() => {
  if (window.__bimHi) return;
  window.__bimHi = true;
  const s = document.createElement('style');
  s.textContent = `
  .bim-ring{position:fixed;z-index:2147483646;border:4px solid #e8590c;border-radius:10px;
    box-shadow:0 0 0 4000px rgba(10,20,16,.42);pointer-events:none;transition:all .35s ease}
  .bim-cap{position:fixed;z-index:2147483647;left:50%;transform:translateX(-50%);bottom:26px;
    background:#0b6e69;color:#fff;font:600 21px/1.45 "Noto Sans KR",system-ui,sans-serif;
    padding:12px 22px;border-radius:12px;max-width:85%;text-align:center;box-shadow:0 6px 24px rgba(0,0,0,.3)}
  .bim-dot{position:fixed;z-index:2147483647;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;
    background:rgba(232,89,12,.85);box-shadow:0 0 0 7px rgba(232,89,12,.28);pointer-events:none;transition:all .3s ease}`;
  document.head.appendChild(s);
  window.bimRing = (r) => {
    let e = document.querySelector('.bim-ring');
    if (!r) { if (e) e.remove(); return; }
    if (!e) { e = document.createElement('div'); e.className = 'bim-ring'; document.body.appendChild(e); }
    e.style.left = (r.x - 6) + 'px'; e.style.top = (r.y - 6) + 'px';
    e.style.width = (r.width + 12) + 'px'; e.style.height = (r.height + 12) + 'px';
  };
  window.bimCap = (t) => {
    let e = document.querySelector('.bim-cap');
    if (!t) { if (e) e.remove(); return; }
    if (!e) { e = document.createElement('div'); e.className = 'bim-cap'; document.body.appendChild(e); }
    e.textContent = t;
  };
  window.bimDot = (x, y) => {
    let e = document.querySelector('.bim-dot');
    if (x == null) { if (e) e.remove(); return; }
    if (!e) { e = document.createElement('div'); e.className = 'bim-dot'; document.body.appendChild(e); }
    e.style.left = x + 'px'; e.style.top = y + 'px';
  };
})();
"""


class Rec:
    """녹화 도우미: 자막·강조 표시와 챕터 기록."""

    def __init__(self, page, name):
        self.p = page
        self.name = name
        self.chapters = []
        self.cuts = []               # 영상에서 잘라낼 (시작, 끝) 구간
        self.t0 = time.monotonic()   # 녹화 시작 시각

    @property
    def t(self):
        """녹화 시작부터 실제로 흐른 시간(초)."""
        return time.monotonic() - self.t0

    async def _stall(self, coro, budget):
        """coro 를 실행하되, budget(초)를 넘겨 걸린 시간은 잘라낼 구간으로 기록한다.

        클릭 직후 페이지가 넘어가기를 기다리는 시간처럼, 화면이 멈춘 채
        예상보다 오래 걸리는 구간을 자동으로 걸러 내기 위한 것이다.
        """
        t0 = self.t
        try:
            await coro
        except Exception:
            pass
        extra = self.t - t0 - budget
        if extra > 0.8:
            self.cuts.append((t0 + budget * 0.5, self.t - 0.3))

    async def _inject(self):
        try:
            await self.p.evaluate(HILITE)
        except Exception:
            pass

    async def wait(self, ms):
        await self.p.wait_for_timeout(ms)

    async def dead(self, coro_or_ms, caption=None):
        """아무 일도 일어나지 않는 구간. 이 구간은 완성된 영상에서 잘라낸다.

        coro_or_ms 가 숫자면 그만큼 기다리고, 코루틴이면 끝날 때까지 기다린다.
        """
        if caption:
            await self._inject()
            await self.p.evaluate("t => window.bimCap(t)", caption)
        t0 = self.t
        if isinstance(coro_or_ms, (int, float)):
            await self.p.wait_for_timeout(coro_or_ms)
        else:
            try:
                await coro_or_ms
            except Exception:
                pass
        t1 = self.t
        if t1 - t0 > 0.8:
            self.cuts.append((t0 + 0.4, t1 - 0.4))

    async def check(self, sel, ms=1500):
        """라디오·체크박스를 눌러 켠다."""
        el = await self.focus_on(sel, ms)
        await self._stall(el.check(), 1.0)
        await self.wait(900)
        await self.p.evaluate("() => { window.bimRing && window.bimRing(null); window.bimDot && window.bimDot(null); }")

    async def say(self, text, ms=2600, chapter=None):
        await self._inject()
        await self._stall(self.p.evaluate("t => window.bimCap(t)", text), 0.6)
        if chapter:
            self.chapters.append({"t": round(self.t, 1), "label": chapter})
        await self.wait(ms)

    async def focus_on(self, sel, ms=1400):
        await self._inject()
        el = self.p.locator(sel).first
        await self._stall(el.scroll_into_view_if_needed(), 0.6)
        await self.wait(400)
        box = None
        try:
            box = await el.bounding_box()
        except Exception:
            pass
        if box:
            await self.p.evaluate("r => window.bimRing(r)", box)
            await self.p.evaluate("([x,y]) => window.bimDot(x,y)", [box['x'] + box['width'] / 2, box['y'] + box['height'] / 2])
        await self.wait(ms)
        return el

    async def click(self, sel, ms=1500):
        el = await self.focus_on(sel, ms)
        await self._stall(el.click(), 1.0)
        await self.wait(900)
        await self._stall(self.p.evaluate("() => { window.bimRing && window.bimRing(null); window.bimDot && window.bimDot(null); }"), 0.6)

    async def type_in(self, sel, text, ms=1200):
        el = await self.focus_on(sel, ms)
        await self._stall(el.click(), 1.0)
        await self._stall(el.fill(text), 1.0)
        await self.wait(900)

    async def clear_marks(self):
        try:
            await self.p.evaluate("() => { window.bimRing&&window.bimRing(null); window.bimDot&&window.bimDot(null); window.bimCap&&window.bimCap(null); }")
        except Exception:
            pass


async def run(name, fn):
    from playwright.async_api import async_playwright
    vdir = TMP / name
    if vdir.exists():
        for f in vdir.iterdir():
            f.unlink()
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome',
                                     args=['--no-sandbox', '--hide-scrollbars'],
                                     proxy={'server': PROXY, 'bypass': 'localhost,127.0.0.1'} if PROXY else None)
        ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='ko-KR',
                                  record_video_dir=str(vdir), record_video_size={'width': W, 'height': H})
        page = await ctx.new_page()
        page.set_default_timeout(60000)
        r = Rec(page, name)
        try:
            await fn(page, r)
        finally:
            await r.clear_marks()
            await ctx.close()
            await b.close()
    src = next(vdir.glob('*.webm'))
    mp4 = OUT / (name + '.mp4')
    tmp = TMP / (name + '-cut.mp4')

    # 1단계: 대본에서 표시한 대기 구간을 잘라낸다
    total = _duration(src)
    keep = _keep_from_cuts(r.cuts, total)
    chapters = [{"t": round(_shift(c["t"], keep), 1), "label": c["label"]} for c in r.chapters]
    _encode(src, tmp, keep)
    step1 = _duration(tmp)

    # 2단계: 그래도 화면이 멈춰 있는 구간을 영상에서 찾아 짧게 줄인다
    tmp2 = TMP / (name + '-freeze.mp4')
    keep2, chapters, _ = _cap_freezes(tmp, tmp2, chapters)
    if keep2 is None:
        tmp.replace(tmp2)
    step2 = _duration(tmp2)

    # 3단계: 장면 사이가 지나치게 길면 가운데를 잘라낸다 (작은 애니메이션으로 멈춤 감지를 피한 구간)
    keep3, chapters, _ = _cap_gaps(tmp2, mp4, chapters)
    if keep3 is None:
        tmp2.replace(mp4)
    r.chapters = chapters
    print(f'  [{name}] 원본 {total:.0f}초 → 대기 {step1:.0f}초 → 멈춤 {step2:.0f}초 → 장면 {_duration(mp4):.0f}초')

    jpg = OUT / (name + '.jpg')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '3', '-i', str(mp4),
                    '-frames:v', '1', '-vf', 'scale=640:-2', '-q:v', '6', str(jpg)], check=True)
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(mp4)],
                         capture_output=True, text=True).stdout.strip()
    meta = {"file": 'data/screencasts/' + name + '.mp4', "poster": 'data/screencasts/' + name + '.jpg',
            "duration": round(float(dur), 1), "chapters": r.chapters}
    (OUT / (name + '.json')).write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8')
    print(name, mp4.stat().st_size // 1024, 'KB', meta['duration'], 's', len(r.chapters), 'chapters')
    return meta


def _duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-of', 'csv=p=0', str(path)], capture_output=True, text=True).stdout.strip()
    return float(out)


def _keep_from_cuts(cuts, total):
    """잘라낼 구간 목록에서 '남길 구간' 목록을 만든다."""
    keep, pos = [], 0.0
    for a, b in sorted(cuts):
        a, b = max(0.0, a), min(total, b)
        if a > pos + 0.3:
            keep.append((pos, a))
        pos = max(pos, b)
    if total > pos + 0.3:
        keep.append((pos, total))
    return keep or [(0.0, total)]


def _shift(t, keep):
    """원본의 시각 t 가 잘라낸 뒤 몇 초가 되는지."""
    out = 0.0
    for a, b in keep:
        if t >= b:
            out += b - a
        elif t > a:
            return out + (t - a)
        else:
            break
    return out


def _encode(src, dst, keep, extra_vf='scale=1120:-2'):
    sel = '+'.join(f"between(t,{a:.2f},{b:.2f})" for a, b in keep)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(src),
                    '-vf', f"select='{sel}',setpts=N/FRAME_RATE/TB,{extra_vf}",
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', '-an', str(dst)], check=True)


def _frozen_spans(path, min_len=1.8):
    """화면이 실제로 멈춰 있는 구간을 영상에서 직접 찾는다."""
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(path),
                          '-vf', f'freezedetect=n=-58dB:d={min_len}', '-map', '0:v', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    spans, start = [], None
    for m in re.finditer(r'freeze_(start|end):\s*([0-9.]+)', out):
        kind, t = m.group(1), float(m.group(2))
        if kind == 'start':
            start = t
        elif start is not None:
            spans.append((start, t))
            start = None
    if start is not None:
        spans.append((start, _duration(path)))
    return spans


def _cap_freezes(src, dst, chapters, cap=2.0):
    """멈춘 구간을 cap 초까지만 남기고 잘라낸다. 자막 읽을 시간은 지켜진다."""
    total = _duration(src)
    cuts = [(a + cap, b) for a, b in _frozen_spans(src) if b - a > cap + 0.5]
    if not cuts:
        return None, chapters, total
    keep = _keep_from_cuts(cuts, total)
    _encode(src, dst, keep, extra_vf='null')
    return keep, [{"t": round(_shift(c["t"], keep), 1), "label": c["label"]} for c in chapters], total


def _cap_gaps(src, dst, chapters, max_gap=3.0, tail=5.0):
    """장면 사이가 max_gap 보다 길면 가운데를 잘라낸다.

    페이지에 작은 애니메이션이 있으면 '멈춤'으로 잡히지 않아 지루한 구간이 남는다.
    장면(챕터) 간격에 상한을 두면 그런 구간도 확실히 줄어든다.
    """
    total = _duration(src)
    marks = [c["t"] for c in chapters] + [total]
    cuts = []
    for a, b in zip(marks, marks[1:]):
        if b - a > max_gap:
            cuts.append((a + max_gap * 0.6, b - max_gap * 0.4))
    if total - marks[-2] > tail:
        pass
    if not cuts:
        return None, chapters, total
    keep = _keep_from_cuts(cuts, total)
    _encode(src, dst, keep, extra_vf='null')
    return keep, [{"t": round(_shift(c["t"], keep), 1), "label": c["label"]} for c in chapters], total


# ----------------------------------------------------------------- 녹화 대본
SCRIPTS = {}


def script(name):
    def deco(f):
        SCRIPTS[name] = f
        return f
    return deco


if __name__ == '__main__':
    import importlib
    R = importlib.import_module('record')   # 대본은 이 모듈에 등록된다
    for mod in ('scripts_abo', 'scripts_seq', 'scripts_more', 'scripts_phylo'):
        try:
            importlib.import_module(mod)
        except ModuleNotFoundError:
            pass
    for n in sys.argv[1:] or list(R.SCRIPTS):
        asyncio.run(run(n, R.SCRIPTS[n]))
