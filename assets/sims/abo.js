/* ABO 혈액형 매뉴얼 시뮬레이터 4종
   abo-genotype  : 대립유전자 2개 → 효소 → 적혈구 항원 → 혈액형
   abo-align     : A·B·O CDS 정렬 읽기 연습 (Clustal Omega 결과와 같은 배치)
   abo-frameshift: 염기를 지우거나 넣어 번역이 어떻게 바뀌는지 확인
   abo-pocket    : 266·268번 아미노산 스위치 + 1LZI 3D 구조 */
(function () {
  'use strict';
  const SIMS = (window.BIM_SIMS = window.BIM_SIMS || {});

  // ---------- genetic code ----------
  const BASES = 'TCAG';
  const AAS = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG';
  const CODE = {};
  let k = 0;
  for (const a of BASES) for (const b of BASES) for (const c of BASES) CODE[a + b + c] = AAS[k++];
  const AA3 = { A: 'Ala', R: 'Arg', N: 'Asn', D: 'Asp', C: 'Cys', Q: 'Gln', E: 'Glu', G: 'Gly', H: 'His', I: 'Ile', L: 'Leu', K: 'Lys', M: 'Met', F: 'Phe', P: 'Pro', S: 'Ser', T: 'Thr', W: 'Trp', Y: 'Tyr', V: 'Val', '*': '종결' };
  const AAKO = { A: '알라닌', R: '아르지닌', N: '아스파라진', D: '아스파트산', C: '시스테인', Q: '글루타민', E: '글루탐산', G: '글리신', H: '히스티딘', I: '아이소류신', L: '류신', K: '라이신', M: '메싸이오닌', F: '페닐알라닌', P: '프롤린', S: '세린', T: '트레오닌', W: '트립토판', Y: '타이로신', V: '발린', '*': '종결' };
  function translate(seq) {
    let p = '';
    for (let i = 0; i + 2 < seq.length; i += 3) {
      const aa = CODE[seq.substr(i, 3)] || 'X';
      p += aa;
      if (aa === '*') break;
    }
    return p;
  }

  // ---------- shared styles (injected once) ----------
  if (!document.getElementById('abo-sim-css')) {
    const st = document.createElement('style');
    st.id = 'abo-sim-css';
    st.textContent = `
.abo-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.abo-seg{display:inline-flex;border:1px solid var(--line);border-radius:9px;overflow:hidden}
.abo-seg button{min-width:52px;min-height:42px;padding:0 12px;border:0;border-right:1px solid var(--line);background:var(--surface);color:var(--ink);font:600 15px/1 var(--font-body);cursor:pointer}
.abo-seg button:last-child{border-right:0}
.abo-seg button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink)}
.abo-lbl{font-size:14px;color:var(--muted);min-width:9em}
.abo-geno{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:16px;align-items:center}
.abo-geno .picks{display:grid;gap:12px}
.abo-result{display:grid;gap:8px;font-size:15px}
.abo-result .big{font-size:26px;font-weight:700}
.abo-result .flow{display:grid;gap:6px}
.abo-result .flow div{display:grid;grid-template-columns:7.5em 1fr;gap:8px;padding:6px 10px;border-radius:8px;background:var(--surface-2)}
.abo-result .flow b{font:600 12px/1.7 var(--font-mono);color:var(--muted)}
.abo-legend{display:flex;flex-wrap:wrap;gap:10px;font-size:13px;color:var(--muted)}
.gx-help{margin-bottom:4px}
.gx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:18px;align-items:start}
.gx-left{display:grid;gap:14px;align-content:start}
.gx-picks{display:grid;gap:8px}
.gx-head{font:600 12px/1.4 var(--font-mono);letter-spacing:.04em;color:var(--accent);margin:6px 0 0}
.gx-row,.gx-presets{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.gx-lbl{display:grid;min-width:7.5em}
.gx-lbl b{font-size:14.5px;font-weight:600}
.gx-lbl i{font-style:normal;font-size:12px;color:var(--muted)}
.gx-presets{margin-top:10px;padding-top:10px;border-top:1px solid var(--line)}
.gx-out{display:grid;gap:10px}
.gx-out svg{width:100%;max-width:320px;height:auto;justify-self:center}
.gx-type{font:700 27px/1 var(--font-body);fill:#5a1f1f}
.gx-type.rare{font-size:21px;fill:#7a1030}
.gx-sub{font:500 11px/1 var(--font-body);fill:#8a5a5a}
.gx-geno{text-align:center;font-size:15px}
.gx-flow{display:grid;gap:5px}
.gx-flow div{display:grid;grid-template-columns:7.2em 1fr;gap:8px;padding:7px 10px;border-radius:8px;background:var(--surface-2);font-size:14.5px}
.gx-flow b{font:600 11.5px/1.7 var(--font-mono);color:var(--muted)}
.gx-warn{background:var(--mut-soft);border-radius:10px;padding:11px 13px;font-size:14.5px}
.gx-chain{border:1px solid var(--line);border-radius:12px;padding:12px;background:var(--surface-2);display:grid;gap:6px}
.gx-chain-t{font:600 12px/1.4 var(--font-mono);letter-spacing:.04em;color:var(--muted);margin-bottom:2px}
.gx-unit{display:grid;grid-template-columns:40px 1fr;gap:10px;align-items:center;padding:8px 10px;border-radius:9px;background:var(--surface);position:relative}
.gx-unit::after{content:"";position:absolute;left:30px;bottom:-6px;width:2px;height:6px;background:var(--line)}
.gx-unit:last-of-type::after{display:none}
.gx-unit.off{opacity:.6;background:transparent;border:1px dashed var(--line)}
.gx-unit.base{background:var(--accent-soft)}
.gx-ico{display:grid;place-items:center}
.gx-gl{width:26px;height:26px;display:inline-block;vertical-align:-6px}
.gx-unit .gx-ico svg+svg{margin-left:-8px}
.gx-txt{display:grid;gap:1px}
.gx-txt b{font-size:14.5px;font-weight:600}
.gx-txt i{font-style:normal;font-size:13px;color:var(--muted);line-height:1.5}
.gx-memb{margin-top:2px;padding:7px 10px;border-radius:9px;background:#e9a3a3;color:#5a1f1f;font:600 13px/1.3 var(--font-body);text-align:center}
.gx-legend{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:13px;color:var(--muted);align-items:center}
.gx-legend b{color:var(--ink)}
.gx-legend .gx-src{flex-basis:100%}
@media (max-width:760px){.gx{grid-template-columns:1fr}}

.abo-legend span{display:inline-flex;align-items:center;gap:5px}
.aln-wrap{display:grid;gap:10px}
.aln-block{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:var(--surface-2);padding:8px 10px}
.aln-line{display:flex;gap:10px;font:13px/1.55 var(--font-mono);white-space:pre}
.aln-line .nm{width:3.4em;color:var(--muted);flex:none}
.aln-line .ct{color:var(--muted);flex:none}
.aln-line .sq span{cursor:pointer;border-radius:2px}
.aln-line .sq span.d{background:var(--mut-soft);color:var(--mut);font-weight:600}
.aln-line .sq span.g{background:var(--mut);color:#fff;font-weight:600}
.aln-line .sq span.sel{outline:2px solid var(--accent);outline-offset:-1px}
.aln-line.cons .sq{color:var(--accent);cursor:default}
.aln-info{border-radius:10px;background:var(--accent-soft);padding:12px 14px;font-size:15px;display:grid;gap:4px}
.aln-info code{font-size:14px}
.aln-found{display:flex;flex-wrap:wrap;gap:6px}
.aln-found span{font:600 12.5px/1 var(--font-mono);padding:6px 8px;border-radius:6px;background:var(--surface-2);border:1px solid var(--line)}
.aln-found span.miss{color:var(--muted);border-style:dashed}
.fs-codons{display:flex;flex-wrap:wrap;gap:4px;font-family:var(--font-mono)}
.fs-c{display:grid;justify-items:center;gap:2px;padding:4px 3px 5px;border-radius:7px;background:var(--surface-2);min-width:52px}
.fs-c .nt{display:flex}
.fs-c .nt button{border:0;background:none;padding:0 1px;font:600 16px/1.3 var(--font-mono);cursor:pointer;border-radius:3px}
.fs-c .nt button:hover{background:var(--mut-soft)}
.fs-c .aa{font-size:12.5px;font-weight:600;padding:1px 6px;border-radius:5px}
.fs-c .no{font-size:10.5px;color:var(--muted)}
.fs-c.same .aa{color:var(--muted)}
.fs-c.chg{background:var(--mut-soft)}
.fs-c.chg .aa{color:var(--mut)}
.fs-c.stop{background:var(--ink)}
.fs-c.stop .aa,.fs-c.stop .no,.fs-c.stop .nt button{color:var(--bg)}
.fs-c.off{opacity:.35}
.fs-sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.fs-sum div{background:var(--surface-2);border-radius:10px;padding:10px 12px}
.fs-sum b{display:block;font:600 12px/1.4 var(--font-mono);color:var(--muted)}
.fs-sum strong{font-size:20px}
.fs-bar{height:12px;border-radius:99px;background:var(--line);overflow:hidden;margin-top:6px}
.fs-bar i{display:block;height:100%;background:var(--accent);transition:width .3s}
.fs-msg{padding:10px 14px;border-radius:10px;font-size:15.5px;background:var(--accent-soft)}
.fs-msg.bad{background:var(--mut-soft)}
.pk-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:start}
.pk-svg{background:var(--surface-2);border-radius:10px;padding:8px}
.pk-svg svg{display:block;width:100%;height:auto}
.pk-out{display:grid;gap:8px}
.pk-out .big{font-size:20px;font-weight:700}
.pk-fit{display:flex;gap:8px;flex-wrap:wrap}
.pk-fit span{padding:6px 10px;border-radius:8px;font-weight:600;font-size:14.5px}
.pk-fit .yes{background:var(--ok-soft);color:var(--ok)}
.pk-fit .no{background:var(--mut-soft);color:var(--mut)}
.pk-fit .weak{background:var(--warn-soft);color:var(--warn)}
.mol-wrap{display:grid;gap:10px}
.mol-view{position:relative;width:100%;height:420px;border-radius:10px;overflow:hidden;border:1px solid var(--line);background:var(--surface-2)}
.mol-view .ph{position:absolute;inset:0;display:grid;place-items:center;color:var(--muted);font-size:15px;text-align:center;padding:20px}
.mol-legend{display:flex;flex-wrap:wrap;gap:8px 14px;font-size:13.5px;color:var(--muted)}
.mol-legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
@media (max-width:720px){.abo-geno,.pk-grid{grid-template-columns:1fr}.mol-view{height:340px}}
.cm-slide .aln-line{font-size:15px}
.cm-slide .fs-c .nt button{font-size:19px}
.cm-slide .mol-view{height:520px}
`;
    document.head.appendChild(st);
  }

  function seg(values, current, onPick, labels) {
    const wrap = document.createElement('div');
    wrap.className = 'abo-seg';
    wrap.setAttribute('role', 'group');
    values.forEach((v, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = labels ? labels[i] : v;
      b.setAttribute('aria-pressed', v === current ? 'true' : 'false');
      b.addEventListener('click', () => {
        wrap.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', 'false'));
        b.setAttribute('aria-pressed', 'true');
        onPick(v);
      });
      wrap.appendChild(b);
    });
    return wrap;
  }

  // SNFG 기호: Gal 노란 원, GalNAc 노란 네모, Fuc 빨간 세모
  const SNFG = {
    gal: (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#FFD400" stroke="#333" stroke-width="1"/>`,
    galnac: (x, y, r) => `<rect x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" fill="#FFD400" stroke="#333" stroke-width="1"/>`,
    fuc: (x, y, r) => `<polygon points="${x},${y - r} ${x + r},${y + r * 0.8} ${x - r},${y + r * 0.8}" fill="#ED1C24" stroke="#333" stroke-width="1"/>`
  };

  // =====================================================================
  // 1. 혈액형 판정 시뮬레이터
  // =====================================================================
  SIMS['abo-genotype'] = function (el) {
    const st = { mAbo: 'A', pAbo: 'O', mH: 'H', pH: 'H' };
    el.innerHTML =
      '<p class="note gx-help">엄마와 아빠에게서 각각 <b>대립유전자 2종류</b>를 하나씩 물려받습니다. ' +
      '위 줄은 혈액형을 정하는 <b>ABO 유전자</b>(9번 염색체), 아래 줄은 받침대 위에 표시를 붙이는 <b>H 유전자 FUT1</b>(19번 염색체)입니다.</p>' +
      '<div class="gx"><div class="gx-left"><div class="gx-picks"></div><div class="gx-chain-slot"></div></div><div class="gx-out"></div></div>' +
      '<div class="gx-legend"></div>';
    const picks = el.querySelector('.gx-picks');

    function row(label, sub, vals, labels, key) {
      const r = document.createElement('div');
      r.className = 'gx-row';
      r.innerHTML = '<span class="gx-lbl"><b>' + label + '</b><i>' + sub + '</i></span>';
      r.appendChild(seg(vals, st[key], (v) => { st[key] = v; draw(); }, labels));
      picks.appendChild(r);
    }
    picks.innerHTML = '<p class="gx-head">ABO 유전자 (9번 염색체)</p>';
    row('엄마에게서', 'ABO 대립유전자', ['A', 'B', 'O'], ['A', 'B', 'O'], 'mAbo');
    row('아빠에게서', 'ABO 대립유전자', ['A', 'B', 'O'], ['A', 'B', 'O'], 'pAbo');
    picks.insertAdjacentHTML('beforeend', '<p class="gx-head">H 유전자 FUT1 (19번 염색체)</p>');
    row('엄마에게서', 'H 대립유전자', ['H', 'h'], ['H (정상)', 'h (고장)'], 'mH');
    row('아빠에게서', 'H 대립유전자', ['H', 'h'], ['H (정상)', 'h (고장)'], 'pH');
    const preset = document.createElement('div');
    preset.className = 'gx-presets';
    preset.innerHTML = '<span class="gx-lbl"><b>바로 보기</b></span>';
    [['흔한 A형', { mAbo: 'A', pAbo: 'O', mH: 'H', pH: 'H' }],
     ['AB형', { mAbo: 'A', pAbo: 'B', mH: 'H', pH: 'H' }],
     ['보통 O형', { mAbo: 'O', pAbo: 'O', mH: 'H', pH: 'H' }],
     ['봄베이 O형', { mAbo: 'A', pAbo: 'B', mH: 'h', pH: 'h' }]].forEach(([t, v]) => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'btn small'; b.textContent = t;
      b.addEventListener('click', () => { Object.assign(st, v); rebuild(); });
      preset.appendChild(b);
    });
    picks.appendChild(preset);

    function rebuild() {
      picks.querySelectorAll('.abo-seg').forEach((sg, i) => {
        const key = ['mAbo', 'pAbo', 'mH', 'pH'][i];
        const vals = i < 2 ? ['A', 'B', 'O'] : ['H', 'h'];
        sg.querySelectorAll('button').forEach((b, j) => b.setAttribute('aria-pressed', vals[j] === st[key] ? 'true' : 'false'));
      });
      draw();
    }

    // --- 당 사슬을 위에서 아래로 쌓아 보여 준다 (HTML + 작은 SVG 기호) ---
    const G = {
      gal: '<svg viewBox="0 0 28 28" class="gx-gl"><circle cx="14" cy="14" r="11" fill="#FFD400" stroke="#333" stroke-width="1.5"/></svg>',
      galnac: '<svg viewBox="0 0 28 28" class="gx-gl"><rect x="3" y="3" width="22" height="22" fill="#FFD400" stroke="#333" stroke-width="1.5"/></svg>',
      fuc: '<svg viewBox="0 0 28 28" class="gx-gl"><polygon points="14,3 25,23 3,23" fill="#ED1C24" stroke="#333" stroke-width="1.5"/></svg>',
      none: '<svg viewBox="0 0 28 28" class="gx-gl"><circle cx="14" cy="14" r="10" fill="none" stroke="var(--line)" stroke-width="2" stroke-dasharray="3 3"/></svg>'
    };

    function chainHTML(hasA, hasB, hasH) {
      const rows = [];
      // 1. 맨 끝에 붙는 당 (A/B 항원)
      if (hasA && hasB) rows.push([G.galnac + G.gal, 'A 항원과 B 항원', '사슬에 따라 ■ GalNAc 또는 ● Gal이 붙습니다. 두 효소가 모두 일합니다.', 'on']);
      else if (hasA) rows.push([G.galnac, 'A 항원', 'A형 효소가 <b>■ GalNAc</b>를 붙였습니다.', 'on']);
      else if (hasB) rows.push([G.gal, 'B 항원', 'B형 효소가 <b>● Gal</b>을 붙였습니다.', 'on']);
      else rows.push([G.none, '아무것도 안 붙음', hasH ? 'O 대립유전자는 효소를 만들지 못해 여기가 비어 있습니다.' : '붙일 자리(H 항원)부터 없습니다.', 'off']);
      // 2. 푸코스 = H 항원 표시
      if (hasH) rows.push([G.fuc, '푸코스 — 이것이 붙어야 <b>H 항원</b>', 'H 유전자(FUT1)가 만든 효소가 붙입니다. <b>A·B 항원이 올라설 발판</b>입니다.', 'on']);
      else rows.push([G.none, '푸코스 없음 → <b>H 항원이 아님</b>', 'H 유전자가 양쪽 다 고장(hh)이라 FUT1 효소가 없습니다. 발판이 없으니 ABO 효소가 멀쩡해도 아무것도 못 붙입니다.', 'off']);
      // 3. 받침대
      rows.push([G.gal, '받침대 — 기본 당 사슬', '모든 사람의 적혈구에 있습니다. 여기까지는 혈액형과 상관없이 똑같습니다.', 'base']);
      return '<div class="gx-chain"><p class="gx-chain-t">당 사슬 하나를 크게 본 모습 (위 = 바깥쪽)</p>' +
        rows.map((r) => '<div class="gx-unit ' + r[3] + '"><span class="gx-ico">' + r[0] + '</span><span class="gx-txt"><b>' + r[1] + '</b><i>' + r[2] + '</i></span></div>').join('') +
        '<div class="gx-memb">적혈구 막</div></div>';
    }

    function cellSVG(hasA, hasB, hasH, type, cls) {
      const n = 7, cx = 150, cy = 150, R = 76;
      let s = '<svg viewBox="0 0 300 215" role="img" aria-label="적혈구 표면 그림: ' + type + '">';
      s += `<ellipse cx="${cx}" cy="${cy + 30}" rx="${R + 38}" ry="${R - 6}" fill="#e9a3a3" stroke="#b34d4d" stroke-width="2"/>`;
      s += `<ellipse cx="${cx}" cy="${cy + 30}" rx="${R - 14}" ry="${R - 34}" fill="#dd8e8e"/>`;
      for (let i = 0; i < n; i++) {
        const ang = Math.PI * (0.1 + 0.8 * i / (n - 1));
        const bx = cx - Math.cos(ang) * (R + 30), by = cy + 30 - Math.sin(ang) * (R - 8);
        const tx = cx - Math.cos(ang) * (R + 50), ty = cy + 30 - Math.sin(ang) * (R + 16);
        s += `<line x1="${bx}" y1="${by}" x2="${tx}" y2="${ty}" stroke="#8a9690" stroke-width="2"/>`;
        s += `<circle cx="${tx}" cy="${ty}" r="6.5" fill="#FFD400" stroke="#333"/>`;   // 받침대
        if (hasH) s += `<polygon points="${tx + 12},${ty - 4} ${tx + 18},${ty + 7} ${tx + 6},${ty + 7}" fill="#ED1C24" stroke="#333"/>`;
        let tip = null;
        if (hasH) { if (hasA && hasB) tip = i % 2 ? 'gal' : 'galnac'; else if (hasA) tip = 'galnac'; else if (hasB) tip = 'gal'; }
        if (tip) {
          const ex = tx - Math.cos(ang) * 15, ey = ty - Math.sin(ang) * 15;
          s += `<line x1="${tx}" y1="${ty}" x2="${ex}" y2="${ey}" stroke="#8a9690" stroke-width="1.6"/>`;
          s += tip === 'gal' ? `<circle cx="${ex}" cy="${ey}" r="6.5" fill="#FFD400" stroke="#333"/>`
            : `<rect x="${ex - 6}" y="${ey - 6}" width="12" height="12" fill="#FFD400" stroke="#333"/>`;
        }
      }
      s += `<text x="${cx}" y="${cy + 38}" text-anchor="middle" class="gx-type ${cls}">${type}</text>`;
      s += `<text x="${cx}" y="${cy + 58}" text-anchor="middle" class="gx-sub">혈액형 판정</text>`;
      return s + '</svg>';
    }

    function draw() {
      const abo = [st.mAbo, st.pAbo], fut = [st.mH, st.pH];
      const hasH = fut.includes('H');
      const hasA = abo.includes('A') && hasH, hasB = abo.includes('B') && hasH;
      const bombay = !hasH;
      const type = bombay ? '봄베이 O형' : (abo.includes('A') && abo.includes('B')) ? 'AB형' : abo.includes('A') ? 'A형' : abo.includes('B') ? 'B형' : 'O형';
      const cls = bombay ? 'rare' : '';
      const enz = (x) => x === 'A' ? 'A형 효소 (■ GalNAc를 붙임)' : x === 'B' ? 'B형 효소 (● Gal을 붙임)' : '효소 없음 (O 대립유전자)';
      let surface;
      if (bombay) surface = '받침대만 있음 — H 항원조차 없음';
      else if (hasA && hasB) surface = 'A 항원 + B 항원';
      else if (hasA) surface = 'A 항원 (H 항원도 일부 남음)';
      else if (hasB) surface = 'B 항원 (H 항원도 일부 남음)';
      else surface = 'H 항원만';

      let note = '';
      if (bombay) {
        note = '<p class="gx-warn"><b>봄베이 O형(Oh)입니다.</b> ABO 유전자형은 <b>' + abo.slice().sort().join('') + '</b>인데도 ' +
          (abo.includes('A') || abo.includes('B') ? '효소가 붙일 발판(H 항원)이 없어 ' : '') +
          '검사에서는 O형으로 보입니다. 보통의 O형 피를 수혈받으면 안 됩니다 — 그 적혈구에는 H 항원이 있는데, 봄베이 O형인 사람은 항-H 항체를 가지고 있어 공격하기 때문입니다.</p>';
      } else if (abo.includes('O') && type !== 'O형') {
        note = '<p class="note">O는 효소를 만들지 못하므로 다른 대립유전자의 효소만 일합니다. 그래서 O가 ‘열성’처럼 보입니다.</p>';
      } else if (fut.includes('h')) {
        note = '<p class="note">H 대립유전자가 하나(Hh)만 정상이어도 효소는 충분히 만들어집니다. 그래서 h는 <b>둘 다 고장(hh)일 때만</b> 드러납니다.</p>';
      }

      el.querySelector('.gx-out').innerHTML =
        cellSVG(hasA, hasB, hasH, type, cls) +
        '<div class="gx-geno">유전자형 <b>ABO ' + abo.slice().sort().join('') + '</b> · <b>FUT1 ' + fut.slice().sort((a, b) => (a === 'H' ? -1 : 1)).join('') + '</b></div>' +
        '<div class="gx-flow">' +
        '<div><b>H 유전자</b><span>' + (hasH ? 'FUT1 효소가 있음 → 받침대에 푸코스를 붙여 <b>H 항원 완성</b>' : 'FUT1 효소 없음 → <b>H 항원이 만들어지지 않음</b>') + '</span></div>' +
        '<div><b>ABO 효소 ①</b><span>' + enz(st.mAbo) + '</span></div>' +
        '<div><b>ABO 효소 ②</b><span>' + enz(st.pAbo) + '</span></div>' +
        '<div><b>적혈구 표면</b><span>' + surface + '</span></div></div>' + note;
      el.querySelector('.gx-chain-slot').innerHTML = chainHTML(hasA, hasB, hasH);

      el.querySelector('.gx-legend').innerHTML =
        '<span>' + G.gal + ' <b>Gal</b> 받침대 / B 항원의 끝 당</span>' +
        '<span>' + G.galnac + ' <b>GalNAc</b> A 항원의 끝 당</span>' +
        '<span>' + G.fuc + ' <b>푸코스</b> H 항원 표시</span>' +
        '<span class="gx-src">당 기호는 국제 표준(SNFG)을 따랐습니다.</span>';
    }
    draw();
  };

  // =====================================================================
  // 2. 정렬 읽기 연습
  // =====================================================================
  SIMS['abo-align'] = function (el, ctx) {
    const A = ctx.data.A, B = ctx.data.B, O = ctx.data.O;
    const gapAt = (function () { for (let i = 0; i < O.length; i++) if (O[i] !== A[i]) return i; return -1; })();
    const cols = [];
    for (let i = 0; i < A.length; i++) cols.push({ a: A[i], b: B[i], o: i < gapAt ? O[i] : i === gapAt ? '-' : O[i - 1] });
    const diffs = [];
    cols.forEach((c, i) => { if (c.a !== c.b || c.o !== c.a) diffs.push(i); });
    const found = new Set();
    let sel = -1;
    const W = 60;
    el.innerHTML = '<div class="abo-row"><button type="button" class="btn small" data-act="prev">◀ 이전 차이</button><button type="button" class="btn small" data-act="next">다음 차이 ▶</button>' +
      '<span class="note">글자를 누르면 그 자리의 정보가 나옵니다. 분홍 칸 = 서로 다른 자리, 진한 칸 = 빈칸(-)</span></div>' +
      '<div class="aln-info" aria-live="polite">정렬에서 서로 다른 글자를 찾아 눌러 보세요. 아래 줄의 <code>*</code>는 세 서열이 모두 같은 자리입니다.</div>' +
      '<div><span class="box-label">찾은 차이</span><div class="aln-found"></div></div>' +
      '<div class="aln-wrap"></div>';
    const wrap = el.querySelector('.aln-wrap');
    const info = el.querySelector('.aln-info');
    const foundEl = el.querySelector('.aln-found');
    let cA = 0, cB = 0, cO = 0;
    let html = '';
    for (let s = 0; s < cols.length; s += W) {
      const slice = cols.slice(s, s + W);
      const row = (key, name) => {
        let out = '<div class="aln-line"><span class="nm">' + name + '</span><span class="sq">';
        slice.forEach((c, j) => {
          const i = s + j;
          const ch = c[key];
          const cls = ch === '-' ? 'g' : diffs.includes(i) ? 'd' : '';
          out += '<span data-c="' + i + '" class="' + cls + '">' + ch + '</span>';
        });
        if (key === 'a') cA += slice.length;
        if (key === 'b') cB += slice.length;
        if (key === 'o') cO += slice.filter((c) => c.o !== '-').length;
        return out + '</span><span class="ct">' + (key === 'a' ? cA : key === 'b' ? cB : cO) + '</span></div>';
      };
      html += '<div class="aln-block">' + row('a', 'A1') + row('b', 'B') + row('o', 'O') +
        '<div class="aln-line cons"><span class="nm"></span><span class="sq">' + slice.map((c) => (c.a === c.b && c.b === c.o ? '*' : ' ')).join('') + '</span></div></div>';
    }
    wrap.innerHTML = html;
    function renderFound() {
      foundEl.innerHTML = diffs.map((i) => found.has(i) ? '<span>c.' + (i + 1) + '</span>' : '<span class="miss">?</span>').join('') +
        '<span style="border:0;background:none">' + found.size + ' / ' + diffs.length + '</span>';
    }
    function describe(i) {
      const c = cols[i], p = i + 1, line = Math.floor(i / W) + 1, colInLine = (i % W) + 1;
      const codonNo = Math.floor(i / 3) + 1, cs = (codonNo - 1) * 3;
      const ca = A.substr(cs, 3), cb = B.substr(cs, 3);
      const aa = CODE[ca], ab = CODE[cb];
      let s = '<div><b>c.' + p + '</b> · CDS ' + p + '번째 염기 · 정렬 ' + line + '번째 줄 ' + colInLine + '번째 칸 · ' + codonNo + '번째 코돈의 ' + ((i % 3) + 1) + '번째 자리</div>';
      s += '<div>A1: <b>' + c.a + '</b> &nbsp; B: <b>' + c.b + '</b> &nbsp; O: <b>' + c.o + '</b></div>';
      if (c.o === '-') {
        s += '<div><b>O에서 이 염기(' + c.a + ')가 빠졌습니다 → <code>c.' + p + 'del' + c.a + '</code>.</b> 이 뒤의 모든 코돈은 읽는 틀이 한 칸씩 밀립니다(틀이동). 다음 단계에서 번역해 확인합니다.</div>';
      } else if (c.a !== c.b) {
        const silent = aa === ab;
        s += '<div>코돈 <code>' + ca + '</code>(' + AA3[aa] + ') → <code>' + cb + '</code>(' + AA3[ab] + ') · <code>c.' + p + c.a + '&gt;' + c.b + '</code></div>';
        s += '<div><b>' + (silent ? '침묵 돌연변이: 아미노산이 그대로 ' + AAKO[aa] + '입니다.' : '아미노산이 바뀝니다: ' + AAKO[aa] + ' → ' + AAKO[ab] + ' (<code>p.' + AA3[aa] + codonNo + AA3[ab] + '</code>)') + '</b></div>';
      } else {
        s += '<div>세 서열이 같은 자리입니다. 코돈 <code>' + ca + '</code> = ' + AAKO[aa] + '(' + AA3[aa] + ')</div>';
      }
      return s;
    }
    function select(i, scroll) {
      wrap.querySelectorAll('span.sel').forEach((x) => x.classList.remove('sel'));
      sel = i;
      wrap.querySelectorAll('span[data-c="' + i + '"]').forEach((x) => x.classList.add('sel'));
      if (diffs.includes(i)) found.add(i);
      info.innerHTML = describe(i);
      renderFound();
      if (scroll) {
        const t = wrap.querySelector('span[data-c="' + i + '"]');
        if (t) {
          const blk = t.closest('.aln-block');
          blk.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
          blk.scrollLeft = Math.max(0, t.offsetLeft - blk.clientWidth / 2);
        }
      }
    }
    wrap.addEventListener('click', (e) => {
      const t = e.target.closest('span[data-c]');
      if (t) select(+t.dataset.c, false);
    });
    el.querySelector('[data-act="next"]').addEventListener('click', () => {
      const n = diffs.find((d) => d > sel);
      select(n === undefined ? diffs[0] : n, true);
    });
    el.querySelector('[data-act="prev"]').addEventListener('click', () => {
      const p = diffs.slice().reverse().find((d) => d < sel);
      select(p === undefined ? diffs[diffs.length - 1] : p, true);
    });
    renderFound();
  };

  // =====================================================================
  // 3. 틀이동 시뮬레이터
  // =====================================================================
  SIMS['abo-frameshift'] = function (el, ctx) {
    const A = ctx.data.A;
    const pA = translate(A);
    const fullLen = pA.length - 1; // 354
    const first = ctx.opts.from || 80, last = ctx.opts.to || 125;
    let seq = A, mode = 'del', log = [];
    el.innerHTML = '<div class="abo-row"><span class="abo-lbl">글자를 누르면</span></div>' +
      '<div class="abo-row presets"></div>' +
      '<div class="fs-msg" aria-live="polite"></div>' +
      '<div class="fs-sum"></div>' +
      '<div><span class="box-label">' + first + '~' + last + '번째 코돈 (위: 염기를 눌러 편집 · 아래: 번역된 아미노산)</span><div class="fs-codons"></div></div>' +
      '<p class="note fs-log"></p>';
    const modeRow = el.querySelector('.abo-row');
    modeRow.appendChild(seg(['del', 'ins'], mode, (v) => { mode = v; }, ['그 염기 지우기', '앞에 G 넣기']));
    const presets = el.querySelector('.presets');
    const mk = (label, fn, primary) => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'btn small' + (primary ? ' primary' : ''); b.textContent = label;
      b.addEventListener('click', fn); presets.appendChild(b);
    };
    mk('O형 만들기: c.261 G 지우기', () => { seq = A.slice(0, 260) + A.slice(261); log = ['c.261 G 삭제']; draw(); }, true);
    mk('같은 자리에서 3개 지우기 (c.259~261)', () => { seq = A.slice(0, 258) + A.slice(261); log = ['c.259~261 GTG 삭제']; draw(); });
    mk('처음(A1)으로', () => { seq = A; log = []; draw(); });
    const codonsEl = el.querySelector('.fs-codons');
    codonsEl.addEventListener('click', (e) => {
      const b = e.target.closest('button[data-i]');
      if (!b) return;
      const i = +b.dataset.i;
      if (mode === 'del') { log.push('현재 ' + (i + 1) + '번 염기 ' + seq[i] + ' 삭제'); seq = seq.slice(0, i) + seq.slice(i + 1); }
      else { log.push('현재 ' + (i + 1) + '번 염기 앞에 G 삽입'); seq = seq.slice(0, i) + 'G' + seq.slice(i); }
      draw();
    });
    function draw() {
      const p = translate(seq);
      const hasStop = p.endsWith('*');
      const len = hasStop ? p.length - 1 : p.length;
      let firstDiff = -1;
      for (let i = 0; i < Math.max(p.length, pA.length); i++) if (p[i] !== pA[i]) { firstDiff = i; break; }
      const shift = (A.length - seq.length) % 3 !== 0;
      const same = firstDiff === -1;
      // summary
      el.querySelector('.fs-sum').innerHTML =
        '<div><b>단백질 길이</b><strong>' + len + '</strong> / ' + fullLen + ' 아미노산<div class="fs-bar"><i style="width:' + Math.min(100, (len / fullLen) * 100) + '%"></i></div></div>' +
        '<div><b>처음 달라지는 아미노산</b><strong>' + (same ? '없음' : (firstDiff + 1) + '번') + '</strong>' + (same ? '' : '<br>' + (AA3[pA[firstDiff]] || '-') + ' → ' + (AA3[p[firstDiff]] || '없음')) + '</div>' +
        '<div><b>종결 코돈</b><strong>' + (hasStop ? p.length + '번째' : '못 찾음') + '</strong>' + (hasStop ? '<br>' + seq.substr((p.length - 1) * 3, 3) : '') + '</div>';
      const msg = el.querySelector('.fs-msg');
      if (same) { msg.className = 'fs-msg'; msg.innerHTML = '정상 A1 단백질과 똑같습니다. 이 단백질이 A형 효소입니다. 위의 <b>O형 만들기</b>를 누르거나 염기를 직접 눌러 보세요.'; }
      else if (shift) { msg.className = 'fs-msg bad'; msg.innerHTML = '<b>틀이동!</b> 지우거나 넣은 염기 수가 3의 배수가 아니라서 그 뒤의 코돈이 모두 다르게 읽힙니다. ' + (firstDiff + 1) + '번째부터 엉뚱한 아미노산이 이어지다가 ' + (hasStop ? p.length + '번째 코돈에서 멈춥니다. 활성 부위(266·268번 근처)까지 만들어지지 못하므로 효소가 없습니다.' : '정상 종결 코돈을 지나칩니다.'); }
      else { msg.className = 'fs-msg'; msg.innerHTML = '<b>틀은 유지됩니다.</b> 3개(코돈 하나)가 빠지면 아미노산 1~2개만 달라지고 나머지는 정상과 같습니다. 단백질 길이: ' + len + '개.'; }
      // codon window
      let html = '';
      for (let c = first; c <= last; c++) {
        const s = (c - 1) * 3;
        const cod = seq.substr(s, 3);
        if (cod.length < 3) break;
        const aa = p[c - 1];
        const cls = aa === undefined ? 'off' : aa === '*' ? 'stop' : aa === pA[c - 1] ? 'same' : 'chg';
        html += '<div class="fs-c ' + cls + '"><span class="no">' + c + '</span><span class="nt">' +
          cod.split('').map((n, j) => '<button type="button" data-i="' + (s + j) + '" class="n-' + n + '" aria-label="' + (s + j + 1) + '번 염기 ' + n + '">' + n + '</button>').join('') +
          '</span><span class="aa">' + (aa === undefined ? '·' : aa === '*' ? '종결' : AA3[aa]) + '</span></div>';
      }
      codonsEl.innerHTML = html;
      el.querySelector('.fs-log').textContent = log.length ? '편집 기록: ' + log.join(' → ') : '편집 기록: 없음 (원래 A1 서열)';
    }
    draw();
  };

  // =====================================================================
  // 4. 활성 부위 스위치 + 3D 구조
  // =====================================================================
  SIMS['abo-pocket'] = function (el, ctx) {
    let r266 = 'L', r268 = 'G';
    el.innerHTML = '<div class="pk-grid"><div class="pk-svg"></div><div class="pk-out"><div class="abo-row r266"><span class="abo-lbl">266번 아미노산</span></div>' +
      '<div class="abo-row r268"><span class="abo-lbl">268번 아미노산</span></div><div class="pk-res" aria-live="polite"></div></div></div>' +
      '<div class="mol-wrap"><span class="box-label">실제 구조 · PDB 1LZI (A형 효소 + UDP + H 항원)</span>' +
      '<div class="abo-row"><button type="button" class="btn small" data-v="site">활성 부위 확대</button><button type="button" class="btn small" data-v="all">전체 보기</button>' +
      '<button type="button" class="btn small" data-v="spin" aria-pressed="false">회전</button><button type="button" class="btn small" data-v="labels" aria-pressed="true">라벨</button></div>' +
      '<div class="mol-view"><div class="ph">3D 구조를 불러오는 중입니다…</div></div>' +
      '<div class="mol-legend"><span><i style="background:#d6336c"></i>Leu266·Gly268 (당을 고르는 자리)</span><span><i style="background:#1c9fd1"></i>Arg176·Gly235</span>' +
      '<span><i style="background:#f08c00"></i>UDP (당 운반 분자)</span><span><i style="background:#2b8a3e"></i>H 항원 (받개)</span><span><i style="background:#7048e8"></i>Mn²⁺</span></div>' +
      '<p class="note">마우스: 왼쪽 드래그 = 회전 · 휠 = 확대 · 오른쪽 드래그(또는 Ctrl+드래그) = 이동. 휴대폰: 한 손가락 = 회전, 두 손가락 = 확대.</p></div>';
    el.querySelector('.r266').appendChild(seg(['L', 'M'], r266, (v) => { r266 = v; draw(); }, ['Leu (A형)', 'Met (B형)']));
    el.querySelector('.r268').appendChild(seg(['G', 'A'], r268, (v) => { r268 = v; draw(); }, ['Gly (A형)', 'Ala (B형)']));

    function pocketSVG(galnacFits, galFits) {
      const left = r266 === 'M' ? 34 : 14;   // 곁사슬 크기: Met > Leu
      const right = r268 === 'A' ? 22 : 4;   // Ala > Gly(곁사슬 없음)
      const x0 = 120, x1 = 300, top = 70, bottom = 210;
      let s = '<svg viewBox="0 0 420 240" role="img" aria-label="활성 부위 주머니 모식도">';
      s += `<path d="M40 ${top} H${x0} V${bottom} H${x1} V${top} H380 V230 H40 Z" fill="var(--line)"/>`;
      // walls (side chains)
      s += `<rect x="${x0}" y="120" width="${left}" height="44" rx="10" fill="#d6336c" opacity=".85"/>`;
      s += `<text x="${x0 + 4}" y="185" font-size="12" font-family="monospace" fill="var(--ink)">${r266 === 'M' ? 'Met' : 'Leu'}266</text>`;
      s += `<rect x="${x1 - right}" y="120" width="${Math.max(right, 2)}" height="44" rx="${right > 4 ? 10 : 1}" fill="#d6336c" opacity=".85"/>`;
      s += `<text x="${x1 - 64}" y="185" font-size="12" font-family="monospace" fill="var(--ink)">${r268 === 'A' ? 'Ala' : 'Gly'}268</text>`;
      // UDP at bottom
      s += `<rect x="175" y="188" width="70" height="18" rx="4" fill="#f08c00"/><text x="210" y="201" text-anchor="middle" font-size="11" fill="#fff" font-family="monospace">UDP</text>`;
      // sugars
      const gx = 175, gy = 140;
      s += `<g opacity="${galnacFits ? 1 : .35}"><rect x="${gx - 16}" y="${gy - 16}" width="32" height="32" fill="#FFD400" stroke="#333"/>` +
        `<rect x="${gx - 16 - 22}" y="${gy - 4}" width="22" height="8" fill="#FFD400" stroke="#333"/>` +
        `<text x="${gx}" y="${gy - 24}" text-anchor="middle" font-size="11" fill="var(--ink)">GalNAc</text></g>`;
      if (!galnacFits) s += `<text x="${gx - 30}" y="${gy + 4}" font-size="22" fill="#c2255c" font-weight="700">✕</text>`;
      const cx = 255;
      s += `<g opacity="${galFits ? 1 : .35}"><circle cx="${cx}" cy="${gy}" r="16" fill="#FFD400" stroke="#333"/><text x="${cx}" y="${gy - 24}" text-anchor="middle" font-size="11" fill="var(--ink)">Gal</text></g>`;
      s += '<text x="210" y="40" text-anchor="middle" font-size="13" fill="var(--muted)">기증자 당이 들어가는 주머니 (모식도)</text>';
      s += '<text x="44" y="'+(gy+4)+'" font-size="11" fill="var(--muted)">N-아세틸기</text>';
      return s + '</svg>';
    }
    function draw() {
      let galnac, gal, title, text;
      if (r266 === 'L' && r268 === 'G') { galnac = 'yes'; gal = 'weak'; title = 'A형 효소 (GTA)'; text = '곁사슬이 작아 주머니가 넉넉합니다. N-아세틸기가 달린 GalNAc가 들어가 H 항원 끝에 붙습니다 → <b>A 항원</b>.'; }
      else if (r266 === 'M' && r268 === 'A') { galnac = 'no'; gal = 'yes'; title = 'B형 효소 (GTB)'; text = 'Met·Ala의 큰 곁사슬이 주머니를 좁혀 GalNAc의 N-아세틸기가 걸립니다. 그래서 Gal만 붙습니다 → <b>B 항원</b>.'; }
      else if (r266 === 'L' && r268 === 'A') { galnac = 'weak'; gal = 'weak'; title = '섞인 효소'; text = '두 당을 모두 조금씩 붙입니다 → A와 B 항원이 함께. 실제로 A 대립유전자에 268번만 Ala로 바뀐 <b>cis-AB</b>라는 드문 혈액형이 이런 경우입니다.'; }
      else { galnac = 'weak'; gal = 'weak'; title = '섞인 효소'; text = '연구실에서 만든 혼합 효소 실험에서 두 가지 활성이 섞여 나타납니다. 266·268번 두 자리가 당의 종류를 결정한다는 증거입니다.'; }
      const lab = { yes: '들어감', weak: '조금', no: '안 들어감' };
      el.querySelector('.pk-svg').innerHTML = pocketSVG(galnac !== 'no', gal !== 'no');
      el.querySelector('.pk-res').innerHTML = '<div class="big">' + title + '</div><div class="pk-fit"><span class="' + galnac + '">GalNAc: ' + lab[galnac] + '</span><span class="' + gal + '">Gal: ' + lab[gal] + '</span></div><p>' + text + '</p>';
    }
    draw();

    // ---- 3D (3Dmol.js, loaded when the viewer scrolls into view) ----
    const view = el.querySelector('.mol-view');
    let viewer = null, spinning = false, labels = [], showLabels = true;
    const structUrl = ctx.opts.structure || 'data/structures/1LZI_GTA.txt';
    function load3Dmol() {
      if (window.$3Dmol) return Promise.resolve();
      if (window.__bim3dmol) return window.__bim3dmol;
      window.__bim3dmol = new Promise((res, rej) => {
        const s = document.createElement('script');
        s.src = 'https://cdnjs.cloudflare.com/ajax/libs/3Dmol/2.4.2/3Dmol-min.js';
        s.onload = res; s.onerror = () => rej(new Error('3Dmol.js'));
        document.head.appendChild(s);
      });
      return window.__bim3dmol;
    }
    function addLabels() {
      labels.forEach((l) => viewer.removeLabel(l)); labels = [];
      if (!showLabels) { viewer.render(); return; }
      const ink = getComputedStyle(document.documentElement).getPropertyValue('--ink').trim() || '#111';
      [[266, 'Leu266'], [268, 'Gly268'], [176, 'Arg176'], [235, 'Gly235']].forEach(([r, t]) => {
        const at = viewer.selectedAtoms({ resi: r, atom: 'CA', hetflag: false })[0];
        if (at) labels.push(viewer.addLabel(t, { position: { x: at.x, y: at.y, z: at.z }, fontSize: 13, fontColor: ink, backgroundOpacity: 0.0, showBackground: false, inFront: true }));
      });
      const u = viewer.selectedAtoms({ resn: 'UDP' })[0];
      if (u) labels.push(viewer.addLabel('UDP', { position: { x: u.x, y: u.y, z: u.z }, fontSize: 13, fontColor: '#f08c00', showBackground: false, inFront: true }));
      viewer.render();
    }
    async function init3D() {
      try {
        await load3Dmol();
        const r = await fetch(structUrl);
        if (!r.ok) throw new Error('구조 파일 ' + r.status);
        const pdb = await r.text();
        view.innerHTML = '';
        const bg = getComputedStyle(document.documentElement).getPropertyValue('--surface-2').trim() || '#f6f8f7';
        viewer = window.$3Dmol.createViewer(view, { backgroundColor: bg });
        viewer.addModel(pdb, 'pdb');
        viewer.setStyle({ hetflag: false }, { cartoon: { color: '#b9c6c1' } });
        viewer.setStyle({ resi: [266, 268], hetflag: false }, { cartoon: { color: '#b9c6c1' }, stick: { colorscheme: 'magentaCarbon', radius: 0.32 } });
        viewer.setStyle({ resi: [176, 235], hetflag: false }, { cartoon: { color: '#b9c6c1' }, stick: { colorscheme: 'cyanCarbon', radius: 0.26 } });
        viewer.setStyle({ resn: 'UDP' }, { stick: { colorscheme: 'orangeCarbon', radius: 0.28 } });
        viewer.setStyle({ resn: ['BHG', 'FUC'] }, { stick: { colorscheme: 'greenCarbon', radius: 0.28 } });
        viewer.setStyle({ resn: 'MN' }, { sphere: { color: '#7048e8', radius: 0.9 } });
        site();
        addLabels();
      } catch (e) {
        view.innerHTML = '<div class="ph">3D 구조를 불러오지 못했습니다 (' + e.message + '). 인터넷 연결을 확인하거나 RCSB PDB에서 1LZI를 직접 여세요.</div>';
      }
    }
    function site() { viewer.zoomTo({ resi: [266, 268, 235, 475] }); viewer.zoom(0.8); viewer.render(); }
    el.querySelector('.mol-wrap').addEventListener('click', (e) => {
      const b = e.target.closest('button[data-v]');
      if (!b || !viewer) return;
      const v = b.dataset.v;
      if (v === 'site') site();
      if (v === 'all') { viewer.zoomTo(); viewer.render(); }
      if (v === 'spin') { spinning = !spinning; viewer.spin(spinning ? 'y' : false); b.setAttribute('aria-pressed', spinning ? 'true' : 'false'); }
      if (v === 'labels') { showLabels = !showLabels; b.setAttribute('aria-pressed', showLabels ? 'true' : 'false'); addLabels(); }
    });
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver((ents) => { if (ents.some((x) => x.isIntersecting)) { io.disconnect(); init3D(); } }, { rootMargin: '200px' });
      io.observe(view);
    } else init3D();
  };
})();
