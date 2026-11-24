/* 추가 시뮬레이터
   bars     : 집단별 빈도 막대그래프 (누르면 설명)
   mismatch : 가이드 RNA에 불일치를 넣어 Cas9가 여전히 붙는지 판단
   seq-find : 서열에서 모티프(짧은 패턴) 찾기 */
(function () {
  'use strict';
  const SIMS = (window.BIM_SIMS = window.BIM_SIMS || {});
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  if (!document.getElementById('more-sim-css')) {
    const st = document.createElement('style');
    st.id = 'more-sim-css';
    st.textContent = `
.bb-wrap{display:grid;gap:12px}
.bb-chart{display:grid;gap:5px}
.bb-row{display:grid;grid-template-columns:9.5em 1fr 4.2em;gap:9px;align-items:center;cursor:pointer;padding:3px 5px;border-radius:7px}
.bb-row:hover{background:var(--surface-2)}
.bb-row.on{background:var(--accent-soft)}
.bb-row .nm{font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bb-row .bar{height:19px;border-radius:4px;background:var(--line);overflow:hidden}
.bb-row .bar i{display:block;height:100%;background:var(--accent);transition:width .3s}
.bb-row.on .bar i{background:var(--mut)}
.bb-row .val{font:600 13.5px/1 var(--font-mono);text-align:right}
.bb-axis{display:grid;grid-template-columns:9.5em 1fr 4.2em;gap:9px;font:11px var(--font-mono);color:var(--muted)}
.bb-axis span:nth-child(2){display:flex;justify-content:space-between}
.bb-info{border-radius:10px;background:var(--accent-soft);padding:12px 14px;font-size:15px;min-height:3.6em}
.bb-info b{display:block;margin-bottom:2px}
.mm-wrap{display:grid;gap:12px}
.mm-guide{display:flex;flex-wrap:wrap;gap:3px;align-items:flex-end}
.mm-nt{display:grid;justify-items:center;gap:3px}
.mm-nt button{width:26px;height:30px;border:1px solid var(--line);border-radius:5px;background:var(--surface);color:var(--ink);font:600 14px/1 var(--font-mono);cursor:pointer;padding:0}
.mm-nt button:hover{border-color:var(--accent)}
.mm-nt button.bad{background:var(--mut);border-color:var(--mut);color:#fff}
.mm-nt .no{font:10px var(--font-mono);color:var(--muted)}
.mm-zone{display:flex;gap:3px;align-items:center;font-size:12.5px;color:var(--muted);margin-top:2px}
.mm-zone i{display:inline-block;height:5px;border-radius:3px}
.mm-pam{background:var(--warn-soft);color:var(--warn);border-radius:5px;padding:7px 9px;font:600 14px/1 var(--font-mono);align-self:center}
.mm-verdict{border-radius:10px;padding:12px 14px;font-size:15.5px}
.mm-verdict.cut{background:var(--mut-soft);color:var(--ink)}
.mm-verdict.safe{background:var(--ok-soft);color:var(--ink)}
.sf-wrap{display:grid;gap:10px}
.sf-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.sf-in{font:600 16px/1 var(--font-mono);letter-spacing:.12em;text-transform:uppercase;padding:9px 11px;width:9em;border:2px solid var(--accent);border-radius:8px;background:var(--surface);color:var(--ink)}
.sf-seq{font:13px/1.9 var(--font-mono);word-break:break-all;background:var(--surface-2);border:1px solid var(--line);border-radius:9px;padding:10px 12px}
.sf-seq mark{background:var(--accent);color:var(--accent-ink);border-radius:3px;padding:1px 0;font-weight:700}
.sf-hits{display:flex;flex-wrap:wrap;gap:6px}
.sf-hits span{font:600 12.5px/1 var(--font-mono);padding:6px 9px;border-radius:6px;background:var(--accent-soft);color:var(--accent)}
.sf-info{border-radius:10px;background:var(--accent-soft);padding:11px 13px;font-size:15px}
.sf-info.none{background:var(--surface-2);color:var(--muted)}
@media (max-width:560px){.bb-row,.bb-axis{grid-template-columns:7em 1fr 3.6em}}
`;
    document.head.appendChild(st);
  }

  // =========================================================== bars
  // opts: { max, unit, items:[{t, v, d}], intro }
  SIMS['bars'] = function (el, ctx) {
    const o = ctx.opts, max = o.max || Math.max(...o.items.map((x) => x.v));
    el.innerHTML = '<div class="bb-wrap">' + (o.intro ? '<p class="note">' + o.intro + '</p>' : '') +
      '<div class="bb-info" aria-live="polite">막대를 눌러 보세요.</div>' +
      '<div class="bb-axis"><span></span><span><span>0</span><span>' + max + (o.unit || '') + '</span></span><span></span></div>' +
      '<div class="bb-chart">' + o.items.map((x, i) =>
        '<div class="bb-row" data-i="' + i + '" role="button" tabindex="0"><span class="nm">' + esc(x.t) + '</span>' +
        '<span class="bar"><i style="width:' + Math.round(x.v / max * 100) + '%"></i></span>' +
        '<span class="val">' + x.v + (o.unit || '') + '</span></div>').join('') + '</div></div>';
    const info = el.querySelector('.bb-info');
    function pick(i) {
      el.querySelectorAll('.bb-row').forEach((r, k) => r.classList.toggle('on', k === i));
      const x = o.items[i];
      info.innerHTML = '<b>' + esc(x.t) + ' — ' + x.v + (o.unit || '') + '</b>' + (x.d || '');
    }
    el.addEventListener('click', (e) => { const r = e.target.closest('[data-i]'); if (r) pick(+r.dataset.i); });
    el.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const r = e.target.closest('[data-i]'); if (r) { e.preventDefault(); pick(+r.dataset.i); }
    });
  };

  // =========================================================== mismatch
  // opts: { guide (20nt), pam }
  SIMS['mismatch'] = function (el, ctx) {
    const o = ctx.opts, G = (o.guide || 'GTCATCCTCATCCTGATAAA').toUpperCase().slice(0, 20);
    const bad = new Set();
    el.innerHTML = '<div class="mm-wrap"><p class="note">가이드 RNA 20염기 중 <b>PAM에 가까운 쪽 10개(씨앗 구간)</b>는 하나만 어긋나도 Cas9가 잘 붙지 못합니다. ' +
      '반대로 <b>먼 쪽</b>은 몇 개 어긋나도 붙을 수 있어서, 엉뚱한 곳을 자르는 일(표적 이탈)이 여기서 생깁니다. 글자를 눌러 어긋나게 만들어 보세요.</p>' +
      '<div class="mm-guide"></div><div class="mm-zone"></div><div class="mm-verdict" aria-live="polite"></div>' +
      '<div class="cs-row"><button type="button" class="btn small" data-a="reset">모두 되돌리기</button>' +
      '<button type="button" class="btn small" data-a="seed">씨앗 구간에 1개</button>' +
      '<button type="button" class="btn small" data-a="far">먼 쪽에 3개</button></div></div>';
    const gw = el.querySelector('.mm-guide');
    function draw() {
      gw.innerHTML = G.split('').map((n, i) =>
        '<span class="mm-nt"><button type="button" data-i="' + i + '" class="' + (bad.has(i) ? 'bad' : '') + '">' + n + '</button><span class="no">' + (i + 1) + '</span></span>').join('') +
        '<span class="mm-pam">' + esc(o.pam || 'NGG') + '<br><span style="font:10px var(--font-body)">PAM</span></span>';
      el.querySelector('.mm-zone').innerHTML =
        '<span style="width:' + (10 * 29) + 'px">먼 쪽 1~10번 (불일치에 너그러움)</span>' +
        '<span>씨앗 구간 11~20번 (불일치에 민감)</span>';
      const seed = [...bad].filter((i) => i >= 10).length, far = [...bad].filter((i) => i < 10).length;
      const v = el.querySelector('.mm-verdict');
      if (!bad.size) { v.className = 'mm-verdict cut'; v.innerHTML = '<b>완전히 일치합니다 → Cas9가 자릅니다.</b> 표적에서 일어나야 할 일입니다.'; }
      else if (seed >= 1) { v.className = 'mm-verdict safe'; v.innerHTML = '<b>씨앗 구간에 불일치 ' + seed + '개 → 거의 붙지 못합니다.</b> 이런 자리는 표적 이탈 걱정이 적습니다.' + (far ? ' (먼 쪽 불일치 ' + far + '개는 영향이 작습니다.)' : ''); }
      else if (far <= 3) { v.className = 'mm-verdict cut'; v.innerHTML = '<b>먼 쪽에만 불일치 ' + far + '개 → 그래도 잘릴 수 있습니다.</b> 설계 도구가 off-target을 따로 검색해 주는 이유입니다.'; }
      else { v.className = 'mm-verdict safe'; v.innerHTML = '<b>먼 쪽 불일치가 ' + far + '개까지 늘면 결합이 약해집니다.</b> 그래도 완전히 안전하다고 단정할 수는 없습니다.'; }
    }
    el.addEventListener('click', (e) => {
      const b = e.target.closest('button[data-i]');
      if (b) { const i = +b.dataset.i; bad.has(i) ? bad.delete(i) : bad.add(i); return draw(); }
      const a = e.target.closest('button[data-a]'); if (!a) return;
      bad.clear();
      if (a.dataset.a === 'seed') bad.add(16);
      if (a.dataset.a === 'far') { bad.add(1); bad.add(4); bad.add(7); }
      draw();
    });
    draw();
  };

  // =========================================================== seq-find
  // opts: { seq, motif, name, notes:{모티프: 설명}, numberFrom }
  SIMS['seq-find'] = function (el, ctx) {
    const o = ctx.opts, S = (o.seq || '').toUpperCase().replace(/\s/g, '');
    let m = (o.motif || '').toUpperCase();
    el.innerHTML = '<div class="sf-wrap"><div class="sf-row"><label class="note" for="sf-in">찾을 글자</label>' +
      '<input class="sf-in" id="sf-in" value="' + esc(m) + '" autocomplete="off" spellcheck="false">' +
      (o.presets || []).map((p) => '<button type="button" class="btn small" data-p="' + esc(p) + '">' + esc(p) + '</button>').join('') +
      '</div><div class="sf-info" aria-live="polite"></div><div class="sf-hits"></div>' +
      '<div><span class="box-label">' + esc(o.name || '서열') + ' (' + S.length + '글자)</span><div class="sf-seq"></div></div></div>';
    const inp = el.querySelector('.sf-in');
    function draw() {
      const hits = [];
      if (m.length) { let i = S.indexOf(m); while (i >= 0) { hits.push(i); i = S.indexOf(m, i + 1); } }
      let h = '', last = 0;
      hits.forEach((i) => { h += esc(S.slice(last, i)) + '<mark>' + esc(S.substr(i, m.length)) + '</mark>'; last = i + m.length; });
      h += esc(S.slice(last));
      el.querySelector('.sf-seq').innerHTML = h;
      el.querySelector('.sf-hits').innerHTML = hits.map((i) => '<span>' + (i + (o.numberFrom || 1)) + '번</span>').join('');
      const info = el.querySelector('.sf-info');
      if (!m.length) { info.className = 'sf-info none'; info.textContent = '찾을 글자를 넣어 보세요.'; return; }
      if (!hits.length) { info.className = 'sf-info none'; info.innerHTML = '<b>' + esc(m) + '</b>는 이 서열에 없습니다.'; return; }
      info.className = 'sf-info';
      info.innerHTML = '<b>' + esc(m) + '</b>를 ' + hits.length + '곳에서 찾았습니다: ' +
        hits.map((i) => (i + (o.numberFrom || 1)) + '번').join(', ') +
        ((o.notes && o.notes[m]) ? '<br>' + o.notes[m] : '');
    }
    inp.addEventListener('input', () => { m = inp.value.toUpperCase(); draw(); });
    el.addEventListener('click', (e) => {
      const b = e.target.closest('button[data-p]'); if (!b) return;
      m = b.dataset.p; inp.value = m; draw();
    });
    draw();
  };
})();
