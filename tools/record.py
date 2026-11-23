"""수업 매뉴얼용 화면 녹화기.

실제 웹사이트를 직접 조작하면서 화면을 녹화하고, 단계마다 시각(챕터)을 기록한다.
  python3 tools/record.py abo-clustal
결과: data/screencasts/<name>.mp4 와 <name>.json (챕터 목록)

주의
- 사람이 하듯 한 번에 한 작업만 하고, 공개 서비스에는 작업을 1건만 제출한다.
- 봇 차단이 있는 사이트(NCBI)는 녹화하지 않는다.
"""
import asyncio, json, os, pathlib, subprocess, sys, time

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
        self.t0 = time.monotonic()   # 녹화 시작 시각

    @property
    def t(self):
        """녹화 시작부터 실제로 흐른 시간(초)."""
        return time.monotonic() - self.t0

    async def _inject(self):
        try:
            await self.p.evaluate(HILITE)
        except Exception:
            pass

    async def wait(self, ms):
        await self.p.wait_for_timeout(ms)

    async def check(self, sel, ms=1500):
        """라디오·체크박스를 눌러 켠다."""
        el = await self.focus_on(sel, ms)
        await el.check()
        await self.wait(900)
        await self.p.evaluate("() => { window.bimRing && window.bimRing(null); window.bimDot && window.bimDot(null); }")

    async def say(self, text, ms=2600, chapter=None):
        await self._inject()
        await self.p.evaluate("t => window.bimCap(t)", text)
        if chapter:
            self.chapters.append({"t": round(self.t, 1), "label": chapter})
        await self.wait(ms)

    async def focus_on(self, sel, ms=1400):
        await self._inject()
        el = self.p.locator(sel).first
        await el.scroll_into_view_if_needed()
        await self.wait(400)
        box = await el.bounding_box()
        if box:
            await self.p.evaluate("r => window.bimRing(r)", box)
            await self.p.evaluate("([x,y]) => window.bimDot(x,y)", [box['x'] + box['width'] / 2, box['y'] + box['height'] / 2])
        await self.wait(ms)
        return el

    async def click(self, sel, ms=1500):
        el = await self.focus_on(sel, ms)
        await el.click()
        await self.wait(900)
        await self.p.evaluate("() => { window.bimRing && window.bimRing(null); window.bimDot && window.bimDot(null); }")

    async def type_in(self, sel, text, ms=1200):
        el = await self.focus_on(sel, ms)
        await el.click()
        await el.fill(text)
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
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(src), '-vf', 'scale=1120:-2',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', '-an', str(mp4)], check=True)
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
    importlib.import_module('scripts_abo')
    for n in sys.argv[1:] or list(R.SCRIPTS):
        asyncio.run(run(n, R.SCRIPTS[n]))
