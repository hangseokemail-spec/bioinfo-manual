/* 공용 시뮬레이터 — 매뉴얼 JSON의 sim.opts로 내용을 넣어 재사용한다.
   seq-align · translator · blast-reader · gel · primer-check · pam-finder · mol3d · upgma · hw · sorter · poses · network */
(function () {
  'use strict';
  const SIMS = (window.BIM_SIMS = window.BIM_SIMS || {});
  const BASES = 'TCAG', AAS = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG';
  const CODE = {}; let k = 0;
  for (const a of BASES) for (const b of BASES) for (const c of BASES) CODE[a + b + c] = AAS[k++];
  const AA3 = { A: 'Ala', R: 'Arg', N: 'Asn', D: 'Asp', C: 'Cys', Q: 'Gln', E: 'Glu', G: 'Gly', H: 'His', I: 'Ile', L: 'Leu', K: 'Lys', M: 'Met', F: 'Phe', P: 'Pro', S: 'Ser', T: 'Thr', W: 'Trp', Y: 'Tyr', V: 'Val', '*': '종결', '-': '빈칸' };
  const COMP = { A: 'T', T: 'A', G: 'C', C: 'G', N: 'N' };
  const rc = (s) => s.split('').reverse().map((c) => COMP[c] || 'N').join('');
  const clean = (s) => String(s || '').replace(/^>.*$/gm, '').toUpperCase().replace(/U/g, 'T').replace(/[^ACGTN]/g, '');
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  window.BIM_BIO = { CODE, AA3, rc, clean };

  if (!document.getElementById('common-sim-css')) {
    const st = document.createElement('style');
    st.id = 'common-sim-css';
    st.textContent = `
.cs-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.cs-note{font-size:14px;color:var(--muted)}
.cs-info{border-radius:10px;background:var(--accent-soft);padding:12px 14px;font-size:15px;display:grid;gap:4px}
.cs-info.bad{background:var(--mut-soft)}
.cs-info.ok{background:var(--ok-soft)}
.cs-ta{width:100%;min-height:90px;font:13px/1.5 var(--font-mono);padding:10px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);resize:vertical}
.cs-in{font:15px var(--font-mono);padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);min-width:0}
.cs-seg{display:inline-flex;border:1px solid var(--line);border-radius:9px;overflow:hidden;flex-wrap:wrap}
.cs-seg button{min-height:38px;padding:0 12px;border:0;border-right:1px solid var(--line);background:var(--surface);color:var(--ink);font:600 14px/1 var(--font-body);cursor:pointer}
.cs-seg button:last-child{border-right:0}
.cs-seg button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink)}
.cs-block{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--surface-2);padding:8px 10px}
.cs-line{display:flex;gap:10px;font:13px/1.55 var(--font-mono);white-space:pre}
.cs-line .nm{width:7.5em;color:var(--muted);flex:none;overflow:hidden;text-overflow:ellipsis}
.cs-line .ct{color:var(--muted);flex:none}
.cs-line .sq span{cursor:pointer;border-radius:2px}
.cs-line .sq span.d{background:var(--mut-soft);color:var(--mut);font-weight:600}
.cs-line .sq span.g{color:var(--muted)}
.cs-line .sq span.hl{background:var(--warn-soft);color:var(--warn);font-weight:600}
.cs-line .sq span.sel{outline:2px solid var(--accent);outline-offset:-1px}
.cs-line.cons .sq{color:var(--accent)}
.cs-frames{display:grid;gap:8px}
.cs-frame{overflow-x:auto;border:1px solid var(--line);border-radius:8px;padding:6px 8px;background:var(--surface-2)}
.cs-frame b{font:600 12px/1.4 var(--font-mono);color:var(--muted)}
.cs-frame .aa{font:13px/1.6 var(--font-mono);white-space:pre;letter-spacing:.02em}
.cs-frame .aa i{font-style:normal}
.cs-frame .aa .orf{background:var(--accent-soft);color:var(--accent);font-weight:600}
.cs-frame .aa .st{background:var(--ink);color:var(--bg)}
.cs-frame .aa .m{background:var(--ok);color:#fff}
.cs-table{width:100%;border-collapse:collapse;font-size:14.5px}
.cs-table th,.cs-table td{text-align:left;padding:8px 8px;border-bottom:1px solid var(--line)}
.cs-table th{font:600 12px/1.3 var(--font-mono);color:var(--muted);cursor:pointer;white-space:nowrap}
.cs-table tr.pick{background:var(--accent-soft)}
.cs-table td.num{font-family:var(--font-mono);white-space:nowrap}
.cs-wrap{overflow-x:auto}
.cs-gel{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:16px;align-items:start}
.cs-gel svg{width:100%;height:auto;display:block;background:#1c2330;border-radius:10px}
.cs-checks{display:flex;flex-wrap:wrap;gap:6px}
.cs-checks label{display:inline-flex;gap:6px;align-items:center;padding:6px 10px;border:1px solid var(--line);border-radius:8px;font-size:14px;cursor:pointer;background:var(--surface)}
.cs-checks input{accent-color:var(--accent)}
.cs-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px}
.cs-stats div{background:var(--surface-2);border-radius:10px;padding:8px 10px}
.cs-stats b{display:block;font:600 11.5px/1.4 var(--font-mono);color:var(--muted)}
.cs-stats strong{font-size:19px}
.cs-stats .good{color:var(--ok)} .cs-stats .warn{color:var(--warn)} .cs-stats .bad{color:var(--mut)}
.cs-seqview{font:13px/1.7 var(--font-mono);overflow-wrap:anywhere;word-break:break-all;background:var(--surface-2);border:1px solid var(--line);border-radius:8px;padding:8px 10px}
.cs-seqview .pam{background:var(--warn);color:#fff;border-radius:2px}
.cs-seqview .guide{background:var(--accent-soft);color:var(--accent);font-weight:600}
.cs-seqview .cut{border-left:2px solid var(--mut)}
.cs-mol{position:relative;width:100%;height:420px;border-radius:10px;overflow:hidden;border:1px solid var(--line);background:var(--surface-2)}
.cs-mol .ph{position:absolute;inset:0;display:grid;place-items:center;color:var(--muted);font-size:15px;text-align:center;padding:20px}
.cs-legend{display:flex;flex-wrap:wrap;gap:8px 14px;font-size:13.5px;color:var(--muted)}
.cs-legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.cs-tree svg{width:100%;height:auto;display:block}
.cs-mat{border-collapse:collapse;font:13px var(--font-mono)}
.cs-mat td,.cs-mat th{border:1px solid var(--line);padding:5px 7px;text-align:center}
.cs-mat td.min{background:var(--mut-soft);color:var(--mut);font-weight:700}
.cs-sort{display:grid;gap:8px}
.cs-sort .item{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--surface)}
.cs-sort .item.right{border-color:var(--ok);background:var(--ok-soft)}
.cs-sort .item.wrong{border-color:var(--mut);background:var(--mut-soft)}
.cs-sort .why{grid-column:1/-1;font-size:14px;color:var(--muted)}
.cs-net svg{width:100%;height:auto;display:block;background:var(--surface-2);border-radius:10px}
.cs-net circle{cursor:pointer}
@media (max-width:720px){.cs-gel{grid-template-columns:1fr}.cs-mol{height:340px}}
.cm-slide .cs-mol{height:520px}
`;
    document.head.appendChild(st);
  }
  function seg(values, labels, current, onPick) {
    const w = document.createElement('div'); w.className = 'cs-seg'; w.setAttribute('role', 'group');
    values.forEach((v, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = labels[i];
      b.setAttribute('aria-pressed', v === current ? 'true' : 'false');
      b.addEventListener('click', () => { w.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true'); onPick(v); });
      w.appendChild(b);
    });
    return w;
  }

  // =========================================================== seq-align
  // opts: { seqs:[{name, seq}] (같은 길이, 빈칸은 '-'), width, start:[시작번호...], notes:{정렬열(1부터): 설명}, highlight:[열...] }
  SIMS['seq-align'] = function (el, ctx) {
    const o = ctx.opts, S = o.seqs, W = o.width || 60, L = S[0].seq.length;
    const hl = new Set(o.highlight || []);
    const diffs = [];
    for (let i = 0; i < L; i++) { const c0 = S[0].seq[i]; if (S.some((s) => s.seq[i] !== c0)) diffs.push(i); }
    const cnt = S.map(() => 0);
    const posAt = S.map((s) => { const a = []; let n = (s.start || 1) - 1; for (let i = 0; i < L; i++) { if (s.seq[i] !== '-') n++; a.push(s.seq[i] === '-' ? null : n); } return a; });
    let html = '';
    for (let st = 0; st < L; st += W) {
      html += '<div class="cs-block">';
      S.forEach((s, r) => {
        let line = '<div class="cs-line"><span class="nm" title="' + esc(s.name) + '">' + esc(s.name) + '</span><span class="sq">';
        for (let i = st; i < Math.min(L, st + W); i++) {
          const ch = s.seq[i];
          if (ch !== '-') cnt[r]++;
          const cls = ch === '-' ? 'g' : hl.has(i + 1) ? 'hl' : diffs.includes(i) ? 'd' : '';
          line += '<span data-c="' + i + '" class="' + cls + '">' + ch + '</span>';
        }
        html += line + '</span><span class="ct">' + cnt[r] + '</span></div>';
      });
      let cons = '';
      for (let i = st; i < Math.min(L, st + W); i++) cons += diffs.includes(i) ? ' ' : '*';
      html += '<div class="cs-line cons"><span class="nm"></span><span class="sq">' + cons + '</span></div></div>';
    }
    el.innerHTML = '<div class="cs-row"><button type="button" class="btn small" data-a="prev">◀ 이전 차이</button><button type="button" class="btn small" data-a="next">다음 차이 ▶</button><span class="cs-note">다른 자리 ' + diffs.length + '곳 · 글자를 누르면 정보가 나옵니다</span></div>' +
      '<div class="cs-info" aria-live="polite">' + (o.intro || '분홍 칸이 서로 다른 자리입니다. 아래 줄의 *는 모두 같은 자리입니다.') + '</div><div style="display:grid;gap:8px">' + html + '</div>';
    const info = el.querySelector('.cs-info');
    let sel = -1;
    function pick(i, scroll) {
      sel = i;
      el.querySelectorAll('span.sel').forEach((x) => x.classList.remove('sel'));
      el.querySelectorAll('span[data-c="' + i + '"]').forEach((x) => x.classList.add('sel'));
      let s = '<div><b>정렬 ' + (i + 1) + '번째 열</b> · ' + (Math.floor(i / W) + 1) + '번째 묶음 ' + ((i % W) + 1) + '번째 칸</div><div>' +
        S.map((q, r) => esc(q.name) + ': <b>' + q.seq[i] + '</b>' + (posAt[r][i] ? ' (' + posAt[r][i] + '번)' : '') + (o.type === 'protein' && AA3[q.seq[i]] ? ' ' + AA3[q.seq[i]] : '')).join(' &nbsp;·&nbsp; ') + '</div>';
      if (o.notes && o.notes[i + 1]) s += '<div><b>' + o.notes[i + 1] + '</b></div>';
      else if (!diffs.includes(i)) s += '<div>모든 서열이 같은 자리입니다.</div>';
      info.innerHTML = s;
      if (scroll) { const t = el.querySelector('span[data-c="' + i + '"]'); if (t) { const b = t.closest('.cs-block'); b.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); b.scrollLeft = Math.max(0, t.offsetLeft - b.clientWidth / 2); } }
    }
    el.addEventListener('click', (e) => {
      const t = e.target.closest('span[data-c]'); if (t) return pick(+t.dataset.c, false);
      const b = e.target.closest('button[data-a]'); if (!b || !diffs.length) return;
      if (b.dataset.a === 'next') { const n = diffs.find((d) => d > sel); pick(n === undefined ? diffs[0] : n, true); }
      else { const p = diffs.slice().reverse().find((d) => d < sel); pick(p === undefined ? diffs[diffs.length - 1] : p, true); }
    });
  };

  // =========================================================== translator
  // opts: { seq, reverse:true|false, mutate:true, presets:[{label, pos(1부터), base}] }
  SIMS['translator'] = function (el, ctx) {
    const o = ctx.opts;
    let orig = clean(o.seq || 'ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG');
    let seq = orig;
    el.innerHTML = '<label class="cs-note" for="tr-' + (++k) + '">DNA 서열 (직접 붙여 넣어도 됩니다)</label><textarea class="cs-ta" id="tr-' + k + '"></textarea>' +
      (o.mutate ? '<div class="cs-row"><span class="cs-note">염기 바꾸기:</span><input class="cs-in" type="number" min="1" style="width:6em" aria-label="위치" placeholder="위치"><select class="cs-in" aria-label="바꿀 염기"><option>A</option><option>C</option><option>G</option><option>T</option></select><button type="button" class="btn small" data-a="mut">바꾸기</button><span class="pre"></span><button type="button" class="btn small" data-a="reset">처음으로</button></div>' : '') +
      '<div class="cs-info" aria-live="polite"></div><div class="cs-frames"></div>' +
      '<p class="cs-note">초록 = 시작 코돈(Met) · 청록 = ORF(시작~종결) · 검정 = 종결 코돈. 한 글자 = 아미노산 1개(코돈 3염기).</p>';
    const ta = el.querySelector('textarea'); ta.value = seq;
    const pre = el.querySelector('.pre');
    if (pre && o.presets) o.presets.forEach((p) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'btn small primary'; b.textContent = p.label;
      b.addEventListener('click', () => { seq = orig.slice(0, p.pos - 1) + p.base + orig.slice(p.pos); ta.value = seq; draw(p.pos); });
      pre.appendChild(b);
    });
    ta.addEventListener('input', () => { seq = clean(ta.value); draw(); });
    el.addEventListener('click', (e) => {
      const b = e.target.closest('button[data-a]'); if (!b) return;
      if (b.dataset.a === 'reset') { seq = orig; ta.value = seq; draw(); }
      if (b.dataset.a === 'mut') {
        const pos = +el.querySelector('input[type=number]').value, base = el.querySelector('select').value;
        if (!pos || pos > seq.length) { ctx.toast('1부터 ' + seq.length + ' 사이의 위치를 넣으세요.'); return; }
        seq = seq.slice(0, pos - 1) + base + seq.slice(pos); ta.value = seq; draw(pos);
      }
    });
    function frame(s, f) {
      const aa = []; for (let i = f; i + 2 < s.length; i += 3) aa.push(CODE[s.substr(i, 3)] || 'X');
      // ORF marking
      const cls = aa.map(() => ''); let open = -1;
      aa.forEach((a, i) => { if (a === 'M' && open < 0) open = i; if (a === '*') { if (open >= 0) for (let j = open; j < i; j++) cls[j] = 'orf'; open = -1; } });
      return aa.map((a, i) => '<i class="' + (a === '*' ? 'st' : a === 'M' && cls[i] === 'orf' ? 'm' : cls[i]) + '">' + (a === '*' ? '-' : a) + '</i>').join('');
    }
    function longestOrf(s) {
      let best = { len: 0 };
      [0, 1, 2].forEach((f) => { let st = -1, idx = 0; for (let i = f; i + 2 < s.length; i += 3, idx++) { const a = CODE[s.substr(i, 3)]; if (a === 'M' && st < 0) st = i; if (a === '*' && st >= 0) { const len = (i - st) / 3; if (len > best.len) best = { len, f: f + 1, st: st + 1, en: i + 3 }; st = -1; } } });
      return best;
    }
    function draw(mutPos) {
      const fr = el.querySelector('.cs-frames');
      let h = '';
      [0, 1, 2].forEach((f) => { h += '<div class="cs-frame"><b>5\'→3\' 읽기틀 ' + (f + 1) + '</b><div class="aa">' + frame(seq, f) + '</div></div>'; });
      if (o.reverse !== false) { const r = rc(seq); [0, 1, 2].forEach((f) => { h += '<div class="cs-frame"><b>3\'→5\' 읽기틀 ' + (f + 1) + ' (반대 가닥)</b><div class="aa">' + frame(r, f) + '</div></div>'; }); }
      fr.innerHTML = h;
      const b = longestOrf(seq);
      let msg = '염기 ' + seq.length + '개 · GC 비율 ' + (seq.length ? Math.round((seq.replace(/[AT]/g, '').length / seq.length) * 100) : 0) + '%';
      msg += b.len ? ' · 가장 긴 ORF: 읽기틀 ' + b.f + ', ' + b.st + '~' + b.en + '번 염기, 아미노산 ' + b.len + '개' : ' · 정방향 ORF 없음';
      if (mutPos) { const c = Math.floor((mutPos - 1) / 3), o1 = orig.substr(c * 3, 3), n1 = seq.substr(c * 3, 3); msg += '<br><b>' + mutPos + '번 염기 변경: 코돈 ' + (c + 1) + ' ' + o1 + '(' + AA3[CODE[o1]] + ') → ' + n1 + '(' + AA3[CODE[n1]] + ')</b>' + (CODE[o1] === CODE[n1] ? ' · 침묵 돌연변이' : CODE[n1] === '*' ? ' · 넌센스(종결) 돌연변이' : ' · 미스센스 돌연변이'); }
      el.querySelector('.cs-info').innerHTML = msg;
    }
    draw();
  };

  // =========================================================== blast-reader
  // opts: { hits:[{desc, sci, score, cover, evalue, ident, acc}], query, answer:{row, why} , example:true}
  SIMS['blast-reader'] = function (el, ctx) {
    const o = ctx.opts; let rows = o.hits.slice(); let key = null, dir = 1;
    el.innerHTML = (o.example !== false ? '<p class="cs-note">예시 결과표입니다. 실제 검색 결과와 숫자가 조금 다를 수 있습니다.</p>' : '') +
      '<div class="cs-wrap"><table class="cs-table"><thead><tr><th data-k="desc">Description</th><th data-k="score">Max Score</th><th data-k="cover">Query Cover</th><th data-k="evalue">E value</th><th data-k="ident">Per. Ident</th></tr></thead><tbody></tbody></table></div>' +
      '<div class="cs-info" aria-live="polite">행을 누르면 그 결과를 해석해 줍니다. 열 제목을 누르면 정렬됩니다.</div>';
    const tb = el.querySelector('tbody'), info = el.querySelector('.cs-info');
    function draw() {
      tb.innerHTML = rows.map((r, i) => '<tr data-i="' + o.hits.indexOf(r) + '"><td>' + esc(r.desc) + '</td><td class="num">' + r.score + '</td><td class="num">' + r.cover + '%</td><td class="num">' + esc(r.evalue) + '</td><td class="num">' + r.ident + '%</td></tr>').join('');
    }
    el.querySelector('thead').addEventListener('click', (e) => {
      const th = e.target.closest('th'); if (!th) return;
      const kk = th.dataset.k; dir = key === kk ? -dir : 1; key = kk;
      rows.sort((a, b) => { const va = kk === 'evalue' ? parseFloat(a.evalue) : a[kk], vb = kk === 'evalue' ? parseFloat(b.evalue) : b[kk]; return (va > vb ? 1 : va < vb ? -1 : 0) * dir; });
      draw();
    });
    tb.addEventListener('click', (e) => {
      const tr = e.target.closest('tr'); if (!tr) return;
      tb.querySelectorAll('tr').forEach((x) => x.classList.remove('pick')); tr.classList.add('pick');
      const r = o.hits[+tr.dataset.i];
      const ev = parseFloat(r.evalue);
      const evTxt = ev === 0 ? 'E value 0 = 우연히 이만큼 비슷한 서열이 나올 확률이 사실상 0' : ev < 1e-50 ? 'E value가 매우 작음 = 우연일 가능성이 거의 없음' : ev < 1e-5 ? 'E value가 작음 = 의미 있는 유사성' : 'E value가 큼 = 우연히 비슷할 수 있음, 믿기 어려움';
      const idTxt = r.ident >= 99 ? '거의 같은 서열 → 같은 종일 가능성이 매우 높음' : r.ident >= 97 ? '매우 비슷 → 같은 종이거나 아주 가까운 종' : r.ident >= 90 ? '비슷 → 같은 속(genus)이나 가까운 무리' : '덜 비슷 → 먼 친척';
      const cvTxt = r.cover >= 95 ? '질문 서열 거의 전체가 맞춰짐' : r.cover >= 70 ? '대부분 맞춰짐' : '일부만 맞춰짐 → 전체가 같은지 알 수 없음';
      info.className = 'cs-info' + (r.good ? ' ok' : r.bad ? ' bad' : '');
      info.innerHTML = '<div><b>' + esc(r.desc) + '</b></div><div>· ' + evTxt + '</div><div>· 일치율 ' + r.ident + '%: ' + idTxt + '</div><div>· Query Cover ' + r.cover + '%: ' + cvTxt + '</div>' + (r.why ? '<div><b>' + r.why + '</b></div>' : '');
    });
    draw();
  };

  // =========================================================== gel
  // opts: { plasmid:{name, length, circular:true}, sites:[{enzyme, pos}], ladder:[bp...], presets:[[enzymes]] }
  SIMS['gel'] = function (el, ctx) {
    const o = ctx.opts, P = o.plasmid, enz = Array.from(new Set(o.sites.map((s) => s.enzyme)));
    const lanes = (o.presets || [[enz[0]]]).map((x) => x.slice());
    let cur = 0;
    el.innerHTML = '<div class="cs-gel"><div><svg viewBox="0 0 360 300" role="img" aria-label="가상 아가로스 겔"></svg><p class="cs-note">왼쪽 첫 줄 = DNA 크기 표지(래더). 작은 조각일수록 멀리(아래로) 이동합니다.</p></div>' +
      '<div style="display:grid;gap:10px"><div class="cs-row lanes"></div><div><span class="cs-note">이 줄(레인)에 넣을 제한효소</span><div class="cs-checks"></div></div><div class="cs-info" aria-live="polite"></div></div></div>';
    const svg = el.querySelector('svg'), checks = el.querySelector('.cs-checks'), info = el.querySelector('.cs-info');
    function frags(es) {
      const cuts = o.sites.filter((s) => es.includes(s.enzyme)).map((s) => s.pos).sort((a, b) => a - b);
      if (!cuts.length) return { list: [P.length], uncut: true, cuts };
      if (P.circular === false) { const pts = [0].concat(cuts, [P.length]); const l = []; for (let i = 1; i < pts.length; i++) l.push(pts[i] - pts[i - 1]); return { list: l, cuts }; }
      const l = []; for (let i = 1; i < cuts.length; i++) l.push(cuts[i] - cuts[i - 1]); l.push(P.length - cuts[cuts.length - 1] + cuts[0]); return { list: l, cuts };
    }
    const y = (bp) => 40 + (Math.log10(12000) - Math.log10(Math.max(bp, 80))) / (Math.log10(12000) - Math.log10(80)) * 230;
    function renderLanes() {
      const lr = el.querySelector('.lanes'); lr.innerHTML = '';
      lanes.forEach((ls, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'btn small'; b.setAttribute('aria-pressed', i === cur ? 'true' : 'false'); b.textContent = (i + 1) + '번 레인'; b.addEventListener('click', () => { cur = i; renderAll(); }); lr.appendChild(b); });
      checks.innerHTML = enz.map((e) => '<label><input type="checkbox" value="' + esc(e) + '"' + (lanes[cur].includes(e) ? ' checked' : '') + '> ' + esc(e) + '</label>').join('');
    }
    checks.addEventListener('change', () => { lanes[cur] = Array.from(checks.querySelectorAll('input:checked')).map((x) => x.value); renderAll(false); });
    function renderAll(redoLanes) {
      if (redoLanes !== false) renderLanes();
      const n = lanes.length + 1, lw = 300 / n;
      let s = '<rect x="10" y="10" width="340" height="280" rx="8" fill="#232b3a"/>';
      for (let i = 0; i < n; i++) s += `<rect x="${30 + i * lw}" y="22" width="${lw - 16}" height="8" fill="#0f141d"/>`;
      (o.ladder || []).forEach((bp) => { s += `<rect x="${30}" y="${y(bp)}" width="${lw - 16}" height="3" fill="#9fb3d1"/><text x="20" y="${y(bp) + 4}" font-size="9" fill="#9fb3d1" text-anchor="end" font-family="monospace">${bp >= 1000 ? (bp / 1000) + 'k' : bp}</text>`; });
      lanes.forEach((ls, i) => {
        const f = frags(ls), x = 30 + (i + 1) * lw;
        f.list.forEach((bp) => { s += `<rect x="${x}" y="${y(bp)}" width="${lw - 16}" height="4" rx="1" fill="${i === cur ? '#7ef0c8' : '#c8f5e3'}" opacity="${f.uncut ? .55 : .95}"/>`; });
        s += `<text x="${x + (lw - 16) / 2}" y="18" font-size="10" fill="#cfd8e6" text-anchor="middle" font-family="monospace">${i + 1}</text>`;
      });
      svg.innerHTML = s.replace('viewBox', '');
      svg.setAttribute('viewBox', '0 0 360 300');
      const f = frags(lanes[cur]);
      info.innerHTML = f.uncut ? '<b>자르지 않음:</b> 원형 플라스미드는 자르지 않으면 꼬인 모양 때문에 실제 겔에서는 크기와 다른 위치에 띠가 생깁니다(여기서는 ' + P.length + ' bp로 표시).'
        : '<b>' + lanes[cur].join(' + ') + '</b> · 자르는 위치: ' + f.cuts.join(', ') + '번 · 조각 ' + f.list.length + '개: <b>' + f.list.slice().sort((a, b) => b - a).join(', ') + ' bp</b> (합 ' + f.list.reduce((a, b) => a + b, 0) + ' = 전체 ' + P.length + ' bp)';
    }
    renderAll();
  };

  // =========================================================== primer-check
  // opts: { template, fwd, rev }
  SIMS['primer-check'] = function (el, ctx) {
    const o = ctx.opts, T = clean(o.template || '');
    el.innerHTML = '<div class="cs-row"><label class="cs-note" style="min-width:7em">정방향(F) 5\'→3\'</label><input class="cs-in" data-p="f" style="flex:1" value="' + esc(o.fwd || '') + '"></div>' +
      '<div class="cs-row"><label class="cs-note" style="min-width:7em">역방향(R) 5\'→3\'</label><input class="cs-in" data-p="r" style="flex:1" value="' + esc(o.rev || '') + '"></div>' +
      '<div class="cs-stats f"></div><div class="cs-stats r"></div><div class="cs-info" aria-live="polite"></div>' +
      '<p class="cs-note">Tm은 간이식(염기 14개 이상: 64.9 + 41×(G+C−16.4)/길이)으로 계산해 Primer-BLAST 값과 1~3°C 다를 수 있습니다.</p>';
    function stats(p) {
      const n = p.length, gc = (p.match(/[GC]/g) || []).length;
      const tm = n < 14 ? 2 * (n - gc) + 4 * gc : 64.9 + 41 * (gc - 16.4) / n;
      const clamp = (p.slice(-5).match(/[GC]/g) || []).length;
      const run = /(A{5,}|C{5,}|G{5,}|T{5,})/.test(p);
      const r = rc(p); let self = 0;
      for (let l = 4; l <= 8; l++) { const end = p.slice(-l); if (r.includes(end)) self = l; }
      return { n, gc: n ? Math.round(gc / n * 100) : 0, tm: Math.round(tm * 10) / 10, clamp, run, self };
    }
    function grade(v, lo, hi) { return v >= lo && v <= hi ? 'good' : 'warn'; }
    function box(s, label) {
      return '<div><b>' + label + ' 길이</b><strong class="' + grade(s.n, 18, 24) + '">' + s.n + '</strong> nt</div><div><b>GC%</b><strong class="' + grade(s.gc, 40, 60) + '">' + s.gc + '</strong>%</div>' +
        '<div><b>Tm</b><strong class="' + grade(s.tm, 55, 65) + '">' + s.tm + '</strong>°C</div><div><b>3\' 끝 GC (마지막 5개)</b><strong class="' + (s.clamp >= 1 && s.clamp <= 3 ? 'good' : 'warn') + '">' + s.clamp + '</strong>개</div>' +
        '<div><b>같은 염기 5개 연속</b><strong class="' + (s.run ? 'bad' : 'good') + '">' + (s.run ? '있음' : '없음') + '</strong></div><div><b>3\' 끝 자기 상보</b><strong class="' + (s.self >= 6 ? 'bad' : s.self >= 4 ? 'warn' : 'good') + '">' + (s.self ? s.self + 'nt' : '없음') + '</strong></div>';
    }
    function draw() {
      const f = clean(el.querySelector('[data-p=f]').value), r = clean(el.querySelector('[data-p=r]').value);
      const sf = stats(f), sr = stats(r);
      el.querySelector('.cs-stats.f').innerHTML = box(sf, 'F');
      el.querySelector('.cs-stats.r').innerHTML = box(sr, 'R');
      let msg = '';
      if (T && f.length >= 10 && r.length >= 10) {
        const fi = T.indexOf(f), ri = T.indexOf(rc(r));
        if (fi < 0) msg += 'F 프라이머가 주형과 정확히 맞는 곳이 없습니다. ';
        if (ri < 0) msg += 'R 프라이머의 역상보 서열이 주형에 없습니다(R은 반대 가닥에 붙으므로 역상보로 찾습니다). ';
        if (fi >= 0 && ri >= 0) msg = ri > fi ? '<b>PCR 산물 크기: ' + (ri + r.length - fi) + ' bp</b> (주형 ' + (fi + 1) + '번 ~ ' + (ri + r.length) + '번)' : 'R 결합 위치가 F보다 앞에 있어 증폭되지 않습니다.';
      }
      const dTm = Math.abs(sf.tm - sr.tm);
      msg += (msg ? '<br>' : '') + 'F와 R의 Tm 차이: <b>' + dTm.toFixed(1) + '°C</b> ' + (dTm <= 5 ? '(5°C 이내: 좋음)' : '(5°C보다 큼: 한쪽만 잘 붙을 수 있음)');
      el.querySelector('.cs-info').innerHTML = msg;
    }
    el.addEventListener('input', draw); draw();
  };

  // =========================================================== pam-finder
  // opts: { seq, name }
  SIMS['pam-finder'] = function (el, ctx) {
    const o = ctx.opts; let seq = clean(o.seq);
    el.innerHTML = '<label class="cs-note">표적 DNA (' + esc(o.name || '') + ')</label><textarea class="cs-ta"></textarea>' +
      '<div class="cs-info" aria-live="polite"></div><div class="cs-seqview"></div><div class="cs-wrap"><table class="cs-table"><thead><tr><th>#</th><th>가닥</th><th>가이드 20nt (5\'→3\')</th><th>PAM</th><th>GC%</th><th>주의</th></tr></thead><tbody></tbody></table></div>';
    const ta = el.querySelector('textarea'); ta.value = seq;
    let guides = [], sel = -1;
    function find() {
      guides = [];
      for (let i = 21; i + 1 < seq.length; i++) if (seq[i] === 'G' && seq[i + 1] === 'G') { const g = seq.slice(i - 21, i - 1); if (g.length === 20) guides.push({ strand: '+', g, pam: seq.slice(i - 1, i + 2), start: i - 21, cut: i - 4 }); }
      for (let i = 0; i + 23 <= seq.length; i++) if (seq[i] === 'C' && seq[i + 1] === 'C') { const prot = seq.slice(i + 3, i + 23); if (prot.length === 20) guides.push({ strand: '−', g: rc(prot), pam: rc(seq.slice(i, i + 3)), start: i, cut: i + 6 }); }
      guides.forEach((x) => { x.gc = Math.round((x.g.match(/[GC]/g) || []).length / 20 * 100); x.warn = [x.gc < 40 ? 'GC 낮음' : '', x.gc > 70 ? 'GC 높음' : '', /TTTT/.test(x.g) ? 'TTTT(전사 멈춤)' : ''].filter(Boolean).join(', '); });
    }
    function draw() {
      find();
      el.querySelector('.cs-info').innerHTML = '염기 ' + seq.length + '개에서 PAM(NGG)을 찾았습니다: <b>+가닥 ' + guides.filter((x) => x.strand === '+').length + '개, −가닥 ' + guides.filter((x) => x.strand === '−').length + '개</b> &middot; 표의 줄을 누르면 위 서열에 표시됩니다(청록 = 가이드, 주황 = PAM, 빨간 선 = 자르는 곳).';
      el.querySelector('tbody').innerHTML = guides.map((x, i) => '<tr data-i="' + i + '" class="' + (i === sel ? 'pick' : '') + '"><td class="num">' + (i + 1) + '</td><td>' + x.strand + '</td><td class="num">' + x.g + '</td><td class="num">' + x.pam + '</td><td class="num">' + x.gc + '</td><td>' + (x.warn || '–') + '</td></tr>').join('');
      const g = guides[sel];
      let h = '';
      for (let i = 0; i < seq.length; i++) {
        let c = '';
        if (g) {
          if (g.strand === '+') { if (i >= g.start && i < g.start + 20) c = 'guide'; if (i >= g.start + 20 && i < g.start + 23) c = 'pam'; }
          else { if (i >= g.start && i < g.start + 3) c = 'pam'; if (i >= g.start + 3 && i < g.start + 23) c = 'guide'; }
          if (i === g.cut) c += ' cut';
        }
        h += c ? '<span class="' + c + '">' + seq[i] + '</span>' : seq[i];
      }
      el.querySelector('.cs-seqview').innerHTML = h;
    }
    ta.addEventListener('input', () => { seq = clean(ta.value); sel = -1; draw(); });
    el.querySelector('tbody').addEventListener('click', (e) => { const tr = e.target.closest('tr'); if (!tr) return; sel = +tr.dataset.i; draw(); });
    draw();
  };

  // =========================================================== mol3d (3Dmol.js)
  // opts: { file, base:{cartoon:{color}}, styles:[{sel, style}], views:[{label, sel, zoom}], labels:[{sel, text, color}], legend:[{color,text}], surface:{sel, opacity, color} }
  function load3Dmol() {
    if (window.$3Dmol) return Promise.resolve();
    if (window.__bim3dmol) return window.__bim3dmol;
    window.__bim3dmol = new Promise((res, rej) => { const s = document.createElement('script'); s.src = 'https://cdnjs.cloudflare.com/ajax/libs/3Dmol/2.4.2/3Dmol-min.js'; s.onload = res; s.onerror = () => rej(new Error('3Dmol.js')); document.head.appendChild(s); });
    return window.__bim3dmol;
  }
  SIMS['mol3d'] = function (el, ctx) {
    const o = ctx.opts;
    el.innerHTML = '<div class="cs-row views"></div><div class="cs-mol"><div class="ph">3D 구조를 불러오는 중입니다…</div></div>' +
      '<div class="cs-legend">' + (o.legend || []).map((l) => '<span><i style="background:' + l.color + '"></i>' + l.text + '</span>').join('') + '</div>' +
      '<p class="cs-note">마우스: 왼쪽 드래그 = 회전 · 휠 = 확대 · 오른쪽 드래그(또는 Ctrl+드래그) = 이동. 휴대폰: 한 손가락 = 회전, 두 손가락 = 확대.</p>';
    const view = el.querySelector('.cs-mol'), vr = el.querySelector('.views');
    let viewer = null, spinning = false, surf = null;
    const btn = (label, fn) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'btn small'; b.textContent = label; b.addEventListener('click', () => viewer && fn(b)); vr.appendChild(b); return b; };
    (o.views || []).forEach((v) => btn(v.label, () => { viewer.zoomTo(v.sel || {}); if (v.zoom) viewer.zoom(v.zoom); viewer.render(); }));
    btn('전체 보기', () => { viewer.zoomTo(); viewer.render(); });
    btn('회전', (b) => { spinning = !spinning; viewer.spin(spinning ? 'y' : false); b.setAttribute('aria-pressed', spinning ? 'true' : 'false'); });
    if (o.surface) btn('표면 보기', (b) => { if (surf !== null) { viewer.removeSurface(surf); surf = null; b.setAttribute('aria-pressed', 'false'); viewer.render(); return; } surf = viewer.addSurface(window.$3Dmol.SurfaceType.VDW, { opacity: o.surface.opacity || 0.7, color: o.surface.color || 'white', colorscheme: o.surface.colorscheme }, o.surface.sel || { hetflag: false }); b.setAttribute('aria-pressed', 'true'); });
    async function init() {
      try {
        await load3Dmol();
        const r = await fetch(o.file); if (!r.ok) throw new Error('구조 파일 ' + r.status);
        const txt = await r.text();
        view.innerHTML = '';
        viewer = window.$3Dmol.createViewer(view, { backgroundColor: getComputedStyle(document.documentElement).getPropertyValue('--surface-2').trim() || '#f6f8f7' });
        viewer.addModel(txt, o.format || 'pdb');
        viewer.setStyle({ hetflag: false }, o.base || { cartoon: { color: 'spectrum' } });
        (o.styles || []).forEach((s) => viewer.setStyle(s.sel, s.style));
        const ink = getComputedStyle(document.documentElement).getPropertyValue('--ink').trim() || '#111';
        (o.labels || []).forEach((l) => { const at = viewer.selectedAtoms(l.sel)[0]; if (at) viewer.addLabel(l.text, { position: { x: at.x, y: at.y, z: at.z }, fontSize: 13, fontColor: l.color || ink, showBackground: false, inFront: true }); });
        const v0 = (o.views || [])[0];
        viewer.zoomTo(v0 && v0.sel ? v0.sel : {}); if (v0 && v0.zoom) viewer.zoom(v0.zoom);
        viewer.render();
      } catch (e) { view.innerHTML = '<div class="ph">3D 구조를 불러오지 못했습니다 (' + esc(e.message) + '). 인터넷 연결을 확인하세요.</div>'; }
    }
    if ('IntersectionObserver' in window) { const io = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); init(); } }, { rootMargin: '200px' }); io.observe(view); } else init();
  };

  // =========================================================== upgma
  // opts: { taxa:[...], matrix:[[...]] (대칭, 단위 %) }
  SIMS['upgma'] = function (el, ctx) {
    const o = ctx.opts;
    let clusters, D, steps;
    el.innerHTML = '<div class="cs-row"><button type="button" class="btn small primary" data-a="step">가장 가까운 둘 묶기 ▶</button><button type="button" class="btn small" data-a="all">끝까지</button><button type="button" class="btn small" data-a="reset">처음으로</button></div>' +
      '<div class="cs-info" aria-live="polite"></div><div class="cs-wrap"><table class="cs-mat"></table></div><div class="cs-tree"><svg viewBox="0 0 520 260" role="img" aria-label="계통수"></svg></div>';
    function reset() { clusters = o.taxa.map((t, i) => ({ name: t, size: 1, h: 0, kids: null, id: i })); D = o.matrix.map((r) => r.slice()); steps = []; draw(); }
    function minPair() { let m = Infinity, a = -1, b = -1; for (let i = 0; i < D.length; i++) for (let j = i + 1; j < D.length; j++) if (D[i][j] < m) { m = D[i][j]; a = i; b = j; } return [a, b, m]; }
    function step() {
      if (clusters.length < 2) return false;
      const [a, b, m] = minPair(); const A = clusters[a], B = clusters[b];
      const nc = { name: '(' + A.name + ', ' + B.name + ')', size: A.size + B.size, h: m / 2, kids: [A, B] };
      const row = D.map((r, i) => (r[a] * A.size + r[b] * B.size) / (A.size + B.size));
      steps.push(A.name + ' + ' + B.name + ' (거리 ' + m.toFixed(1) + ')');
      const keep = D.map((_, i) => i).filter((i) => i !== a && i !== b);
      const ND = keep.map((i) => keep.map((j) => D[i][j]).concat([row[i]]));
      ND.push(keep.map((i) => row[i]).concat([0]));
      D = ND; clusters = keep.map((i) => clusters[i]).concat([nc]);
      return true;
    }
    function draw() {
      const [a, b] = clusters.length > 1 ? minPair() : [-1, -1];
      el.querySelector('.cs-mat').innerHTML = '<tr><th></th>' + clusters.map((c) => '<th>' + esc(c.name) + '</th>').join('') + '</tr>' +
        clusters.map((c, i) => '<tr><th>' + esc(c.name) + '</th>' + D[i].map((v, j) => '<td class="' + ((i === a && j === b) || (i === b && j === a) ? 'min' : '') + '">' + (i === j ? '–' : v.toFixed(1)) + '</td>').join('') + '</tr>').join('');
      el.querySelector('.cs-info').innerHTML = clusters.length > 1 ? '표에서 가장 작은 거리(분홍)를 가진 두 무리를 묶습니다. 묶은 뒤에는 두 무리의 평균 거리로 표를 다시 계산합니다.' + (steps.length ? '<br>지금까지: ' + steps.join(' → ') : '') : '<b>완성!</b> 묶은 순서: ' + steps.join(' → ');
      // tree
      const leaves = []; const collect = (n) => { if (!n.kids) leaves.push(n); else n.kids.forEach(collect); };
      clusters.forEach(collect);
      const maxH = Math.max(...clusters.map((c) => c.h), 1);
      const X = (h) => 380 - (h / maxH) * 330, Ys = {}; leaves.forEach((l, i) => { Ys[l.name] = 30 + i * (200 / Math.max(1, leaves.length - 1)); });
      let s = '';
      const draw1 = (n) => { if (!n.kids) return Ys[n.name]; const ys = n.kids.map(draw1); const y = (ys[0] + ys[1]) / 2; n.kids.forEach((kd, i) => { s += `<line x1="${X(n.h)}" y1="${ys[i]}" x2="${X(kd.h)}" y2="${ys[i]}" stroke="var(--ink)" stroke-width="2"/>`; }); s += `<line x1="${X(n.h)}" y1="${ys[0]}" x2="${X(n.h)}" y2="${ys[1]}" stroke="var(--ink)" stroke-width="2"/>`; return y; };
      clusters.forEach(draw1);
      leaves.forEach((l) => { s += `<text x="${X(0) + 8}" y="${Ys[l.name] + 5}" font-size="14" fill="var(--ink)">${esc(l.name)}</text><circle cx="${X(0)}" cy="${Ys[l.name]}" r="3" fill="var(--accent)"/>`; });
      el.querySelector('svg').innerHTML = s;
    }
    el.addEventListener('click', (e) => { const b = e.target.closest('button[data-a]'); if (!b) return; if (b.dataset.a === 'step') step(); if (b.dataset.a === 'all') while (step()); if (b.dataset.a === 'reset') return reset(); draw(); });
    reset();
  };

  // =========================================================== hw (하디-바인베르크)
  // opts: { labels:['GG','GA','AA'], counts:[n1,n2,n3], alleles:['G','A'], title }
  SIMS['hw'] = function (el, ctx) {
    const o = ctx.opts, L = o.labels || ['AA', 'Aa', 'aa'], al = o.alleles || ['A', 'a'];
    el.innerHTML = '<div class="cs-row">' + L.map((l, i) => '<label class="cs-note">' + esc(l) + ' <input class="cs-in" type="number" min="0" style="width:6.5em" data-i="' + i + '" value="' + ((o.counts || [36, 48, 16])[i]) + '"></label>').join('') + '</div><div class="cs-stats"></div><div class="cs-info" aria-live="polite"></div>';
    function draw() {
      const n = Array.from(el.querySelectorAll('input')).map((x) => Math.max(0, +x.value || 0)), N = n[0] + n[1] + n[2];
      if (!N) return;
      const p = (2 * n[0] + n[1]) / (2 * N), q = 1 - p;
      const exp = [p * p * N, 2 * p * q * N, q * q * N];
      const chi = n.reduce((s, v, i) => s + (exp[i] ? (v - exp[i]) ** 2 / exp[i] : 0), 0);
      el.querySelector('.cs-stats').innerHTML = '<div><b>전체 인원</b><strong>' + N + '</strong></div><div><b>' + al[0] + ' 빈도 p</b><strong>' + p.toFixed(3) + '</strong></div><div><b>' + al[1] + ' 빈도 q</b><strong>' + q.toFixed(3) + '</strong></div>' +
        L.map((l, i) => '<div><b>' + l + ' 관찰 / 기대</b><strong>' + n[i] + '</strong> / ' + exp[i].toFixed(1) + '</div>').join('') + '<div><b>카이제곱 χ²</b><strong class="' + (chi < 3.84 ? 'good' : 'bad') + '">' + chi.toFixed(2) + '</strong></div>';
      el.querySelector('.cs-info').innerHTML = 'p = (2×' + L[0] + ' + ' + L[1] + ') ÷ (2×전체) = ' + p.toFixed(3) + ' · 기대값 = p², 2pq, q² × 전체<br>' + (chi < 3.84 ? '<b>χ² &lt; 3.84 → 하디-바인베르크 평형과 다르다고 말할 수 없습니다</b> (자유도 1, 유의수준 5%).' : '<b>χ² ≥ 3.84 → 평형에서 벗어났습니다.</b> 선택, 이주, 비무작위 짝짓기 등을 의심합니다.');
    }
    el.addEventListener('input', draw); draw();
  };

  // =========================================================== sorter (분류 퀴즈)
  // opts: { cats:[...], items:[{text, answer, why}] }
  SIMS['sorter'] = function (el, ctx) {
    const o = ctx.opts;
    el.innerHTML = '<div class="cs-sort"></div><div class="cs-info" aria-live="polite">각 항목에 맞는 분류를 고르세요.</div>';
    const box = el.querySelector('.cs-sort'); let score = 0;
    o.items.forEach((it) => {
      const row = document.createElement('div'); row.className = 'item'; row.innerHTML = '<span>' + it.text + '</span>';
      const sg = seg(o.cats, o.cats, null, (v) => {
        const ok = v === it.answer; row.classList.toggle('right', ok); row.classList.toggle('wrong', !ok);
        let why = row.querySelector('.why'); if (!why) { why = document.createElement('div'); why.className = 'why'; row.appendChild(why); }
        why.innerHTML = (ok ? '맞았습니다. ' : '정답: <b>' + esc(it.answer) + '</b>. ') + (it.why || '');
        score = box.querySelectorAll('.item.right').length;
        el.querySelector('.cs-info').textContent = '맞힌 개수: ' + score + ' / ' + o.items.length;
      });
      row.appendChild(sg); box.appendChild(row);
    });
  };

  // =========================================================== poses (도킹 결과 읽기)
  // opts: { poses:[{rank, dg, rmsd, site}], note }
  SIMS['poses'] = function (el, ctx) {
    const o = ctx.opts;
    el.innerHTML = (o.example !== false ? '<p class="cs-note">예시 결과표입니다. 실제 도킹 결과와 숫자가 다를 수 있습니다.</p>' : '') +
      '<div class="cs-wrap"><table class="cs-table"><thead><tr><th>순위</th><th>결합 에너지 ΔG (kcal/mol)</th><th>실제 구조와의 RMSD (Å)</th><th>결합 위치</th></tr></thead><tbody>' +
      o.poses.map((p, i) => '<tr data-i="' + i + '"><td class="num">' + p.rank + '</td><td class="num">' + p.dg.toFixed(1) + '</td><td class="num">' + p.rmsd.toFixed(1) + '</td><td>' + esc(p.site) + '</td></tr>').join('') + '</tbody></table></div><div class="cs-info" aria-live="polite">행을 눌러 해석을 보세요.</div>';
    el.querySelector('tbody').addEventListener('click', (e) => {
      const tr = e.target.closest('tr'); if (!tr) return; el.querySelectorAll('tr').forEach((x) => x.classList.remove('pick')); tr.classList.add('pick');
      const p = o.poses[+tr.dataset.i];
      el.querySelector('.cs-info').className = 'cs-info' + (p.rmsd <= 2 ? ' ok' : ' bad');
      el.querySelector('.cs-info').innerHTML = 'ΔG ' + p.dg.toFixed(1) + ' kcal/mol: ' + (p.dg <= -9 ? '매우 강한 결합 예측' : p.dg <= -7 ? '강한 결합 예측' : '약한 결합 예측') + ' (음수가 클수록 단단히 붙음).<br>RMSD ' + p.rmsd.toFixed(1) + ' Å: ' + (p.rmsd <= 2 ? '<b>실제 결합 모양과 거의 같음 → 도킹 성공</b>' : '<b>실제 결합 모양과 다름</b> → 점수가 좋아도 틀린 자세일 수 있음') + (p.note ? '<br>' + p.note : '');
    });
  };

  // =========================================================== network
  // opts: { center, nodes:[{id, note}], edges:[[a,b,score]] }
  SIMS['network'] = function (el, ctx) {
    const o = ctx.opts, N = o.nodes, idx = {}; N.forEach((n, i) => { idx[n.id] = i; });
    const deg = N.map(() => 0); o.edges.forEach(([a, b]) => { deg[idx[a]]++; deg[idx[b]]++; });
    const cx = 260, cy = 200, R = 150; const pos = {};
    const others = N.filter((n) => n.id !== o.center);
    pos[o.center] = [cx, cy]; others.forEach((n, i) => { const t = (i / others.length) * Math.PI * 2 - Math.PI / 2; pos[n.id] = [cx + Math.cos(t) * R, cy + Math.sin(t) * R * 0.85]; });
    el.innerHTML = '<div class="cs-net"><svg viewBox="0 0 520 400" role="img" aria-label="단백질 상호작용 네트워크"></svg></div><div class="cs-info" aria-live="polite">동그라미(단백질)를 누르면 연결 수와 설명이 나옵니다. 선이 굵을수록 근거 점수가 높습니다.</div>';
    let s = '';
    o.edges.forEach(([a, b, sc]) => { s += `<line x1="${pos[a][0]}" y1="${pos[a][1]}" x2="${pos[b][0]}" y2="${pos[b][1]}" stroke="var(--muted)" stroke-opacity=".55" stroke-width="${1 + (sc || 0.5) * 3}"/>`; });
    N.forEach((n, i) => { const [x, y] = pos[n.id]; const r = 14 + deg[i] * 1.6; s += `<g data-n="${i}"><circle cx="${x}" cy="${y}" r="${r}" fill="${n.id === o.center ? 'var(--mut)' : 'var(--accent)'}" fill-opacity=".9"/><text x="${x}" y="${y + r + 14}" text-anchor="middle" font-size="13" font-weight="600" fill="var(--ink)">${esc(n.id)}</text></g>`; });
    el.querySelector('svg').innerHTML = s;
    el.querySelector('svg').addEventListener('click', (e) => { const g = e.target.closest('g[data-n]'); if (!g) return; const n = N[+g.dataset.n]; el.querySelector('.cs-info').innerHTML = '<b>' + esc(n.id) + '</b> · 이 그림 안에서 연결된 단백질 ' + deg[+g.dataset.n] + '개<br>' + (n.note || ''); });
  };
})();
