/* 화면 안내·암호표·아미노산 성질 시뮬레이터
   page-tour   : 사이트 화면의 배치를 단순하게 그린 지도. 번호를 눌러 각 부분이 무엇인지 익힌다.
   codon-table : 유전 암호표. 코돈을 넣거나 표를 눌러 아미노산을 찾는다.
   aa-props    : 아미노산 두 개의 곁사슬과 성질을 나란히 비교한다. */
(function () {
  'use strict';
  const SIMS = (window.BIM_SIMS = window.BIM_SIMS || {});
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  if (!document.getElementById('tour-sim-css')) {
    const st = document.createElement('style');
    st.id = 'tour-sim-css';
    st.textContent = `
.tr-wrap{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:16px;align-items:start}
.tr-map{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--surface)}
.tr-map svg{display:block;width:100%;height:auto}
.tr-map .hot{cursor:pointer}
.tr-map .hot rect{fill:transparent;stroke:var(--line);stroke-width:1.5;stroke-dasharray:4 3}
.tr-map .hot:hover rect,.tr-map .hot.on rect{fill:color-mix(in srgb,var(--accent) 14%,transparent);stroke:var(--accent);stroke-width:2.5;stroke-dasharray:none}
.tr-map .pin{fill:var(--accent);}
.tr-map .hot.on .pin{fill:var(--mut)}
.tr-map .pint{fill:#fff;font:700 11px/1 monospace}
.tr-info{display:grid;gap:8px}
.tr-info .box{border-radius:10px;background:var(--accent-soft);padding:12px 14px;font-size:15px;min-height:4.5em}
.tr-info .box b{display:block;font-size:15.5px;margin-bottom:3px}
.tr-steps{display:grid;gap:5px}
.tr-steps button{display:grid;grid-template-columns:24px 1fr;gap:9px;align-items:start;text-align:left;padding:8px 10px;border:1px solid var(--line);border-radius:9px;background:var(--surface);color:var(--ink);font:14.5px/1.45 var(--font-body);cursor:pointer}
.tr-steps button:hover{border-color:var(--accent)}
.tr-steps button[aria-current="true"]{border-color:var(--accent);background:var(--accent-soft)}
.tr-steps .n{display:grid;place-items:center;width:21px;height:21px;border-radius:50%;background:var(--accent);color:var(--accent-ink);font:600 11.5px/1 var(--font-mono)}
.tr-note{font-size:13px;color:var(--muted)}
.ct-wrap{display:grid;gap:12px}
.ct-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.ct-in{font:600 20px/1 var(--font-mono);letter-spacing:.18em;text-transform:uppercase;padding:9px 12px;width:7em;border:2px solid var(--accent);border-radius:9px;background:var(--surface);color:var(--ink)}
.ct-out{border-radius:10px;background:var(--accent-soft);padding:12px 14px;font-size:16px}
.ct-out b{font-size:19px}
.ct-grid{overflow-x:auto}
.ct-grid table{border-collapse:collapse;font:12.5px var(--font-mono);min-width:430px}
.ct-grid td,.ct-grid th{border:1px solid var(--line);padding:3px 5px;text-align:center}
.ct-grid th{background:var(--surface-2);font-weight:600}
.ct-grid td{cursor:pointer}
.ct-grid td:hover{background:var(--accent-soft)}
.ct-grid td.on{background:var(--accent);color:var(--accent-ink);font-weight:700}
.ct-grid td.stop{background:var(--ink);color:var(--bg)}
.ct-grid td.start{background:var(--ok);color:#fff}
.ap-wrap{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ap-card{border:1px solid var(--line);border-radius:12px;padding:14px;background:var(--surface);display:grid;gap:8px}
.ap-card.sel{border-color:var(--accent);border-width:2px}
.ap-card h5{font-size:17px}
.ap-card svg{width:100%;max-width:190px;height:auto;justify-self:center;background:var(--surface-2);border-radius:9px}
.ap-props{display:grid;gap:4px;font-size:14px}
.ap-props div{display:grid;grid-template-columns:5.6em 1fr;gap:8px}
.ap-props b{font:600 11.5px/1.6 var(--font-mono);color:var(--muted)}
.ap-tag{display:inline-block;justify-self:start;padding:2px 8px;border-radius:999px;font:600 12.5px/1.7 var(--font-body)}
.ap-tag.water{background:#d7e9ff;color:#1b4e86}
.ap-tag.oil{background:#ffe9c7;color:#8a5200}
.ap-tag.neg{background:#ffd9e2;color:#9b1b43}
.ap-tag.pos{background:#d9f0dc;color:#1d6b2c}
.ap-tag.none{background:var(--surface-2);color:var(--muted)}
.ap-msg{grid-column:1/-1;border-radius:10px;background:var(--accent-soft);padding:12px 14px;font-size:15px}
@media (max-width:760px){.tr-wrap,.ap-wrap{grid-template-columns:1fr}}
`;
    document.head.appendChild(st);
  }

  // =========================================================== page-tour
  // opts: { w,h, title, note, parts:[{x,y,w,h,label}], steps:[{n, t, d}] }
  SIMS['page-tour'] = function (el, ctx) {
    const o = ctx.opts, W = o.w || 640, H = o.h || 420;
    let sel = 0;
    const boxes = o.steps.map((s, i) => {
      const p = s.box;
      return `<g class="hot" data-i="${i}"><rect x="${p[0]}" y="${p[1]}" width="${p[2]}" height="${p[3]}" rx="4"/>` +
        `<circle class="pin" cx="${p[0] + 11}" cy="${p[1] + 11}" r="9"/>` +
        `<text class="pint" x="${p[0] + 11}" y="${p[1] + 15}" text-anchor="middle">${i + 1}</text></g>`;
    }).join('');
    el.innerHTML = '<div class="tr-wrap"><div><div class="tr-map"><svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(o.title) + ' 화면 구성">' +
      o.bg + boxes + '</svg></div><p class="tr-note">실제 화면의 배치를 단순하게 그린 그림입니다. 글씨와 위치는 사이트 개편에 따라 달라질 수 있습니다.</p></div>' +
      '<div class="tr-info"><div class="box" aria-live="polite"></div><div class="tr-steps"></div></div></div>';
    const info = el.querySelector('.box'), steps = el.querySelector('.tr-steps');
    steps.innerHTML = o.steps.map((s, i) => '<button type="button" data-i="' + i + '" aria-current="false"><span class="n">' + (i + 1) + '</span><span>' + esc(s.t) + '</span></button>').join('');
    function pick(i) {
      sel = i;
      el.querySelectorAll('.hot').forEach((g, k) => g.classList.toggle('on', k === i));
      el.querySelectorAll('.tr-steps button').forEach((b, k) => b.setAttribute('aria-current', k === i ? 'true' : 'false'));
      info.innerHTML = '<b>' + (i + 1) + '. ' + esc(o.steps[i].t) + '</b>' + o.steps[i].d;
    }
    el.addEventListener('click', (e) => {
      const g = e.target.closest('[data-i]');
      if (g) pick(+g.dataset.i);
    });
    pick(0);
  };

  // =========================================================== codon-table
  const B = 'TCAG';
  const AAS = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG';
  const CODE = {}; let k = 0;
  for (const a of B) for (const b of B) for (const c of B) CODE[a + b + c] = AAS[k++];
  const NAME = { A: ['Ala', '알라닌'], R: ['Arg', '아르지닌'], N: ['Asn', '아스파라진'], D: ['Asp', '아스파트산'], C: ['Cys', '시스테인'], Q: ['Gln', '글루타민'], E: ['Glu', '글루탐산'], G: ['Gly', '글리신'], H: ['His', '히스티딘'], I: ['Ile', '아이소류신'], L: ['Leu', '류신'], K: ['Lys', '라이신'], M: ['Met', '메싸이오닌'], F: ['Phe', '페닐알라닌'], P: ['Pro', '프롤린'], S: ['Ser', '세린'], T: ['Thr', '트레오닌'], W: ['Trp', '트립토판'], Y: ['Tyr', '타이로신'], V: ['Val', '발린'], '*': ['Stop', '종결'] };
  SIMS['codon-table'] = function (el, ctx) {
    const o = ctx.opts || {};
    el.innerHTML = '<div class="ct-wrap"><div class="ct-row"><label class="tr-note" for="ct-in">코돈 3글자를 넣어 보세요</label>' +
      '<input class="ct-in" id="ct-in" maxlength="3" value="' + esc(o.start || 'ATG') + '" autocomplete="off" spellcheck="false">' +
      '<span class="tr-note">또는 아래 표에서 직접 찾기</span></div>' +
      '<div class="ct-out" aria-live="polite"></div><div class="ct-grid"></div>' +
      '<p class="tr-note">초록 = 시작 코돈(ATG) · 검정 = 종결 코돈. mRNA에서는 T가 U로 바뀝니다.</p></div>';
    const inp = el.querySelector('.ct-in'), out = el.querySelector('.ct-out');
    let cur = (o.start || 'ATG').toUpperCase();
    function grid() {
      let h = '<table><tr><th>1번째</th>' + B.split('').map((c) => '<th>2번째 ' + c + '</th>').join('') + '<th>3번째</th></tr>';
      for (const a of B) {
        for (const c of B) {
          h += '<tr>' + (c === 'T' ? '<th rowspan="4">' + a + '</th>' : '');
          for (const b of B) {
            const cod = a + b + c, aa = CODE[cod];
            const cls = cod === cur ? 'on' : aa === '*' ? 'stop' : cod === 'ATG' ? 'start' : '';
            h += '<td class="' + cls + '" data-c="' + cod + '">' + cod + ' ' + (aa === '*' ? '종결' : NAME[aa][0]) + '</td>';
          }
          h += '<th>' + c + '</th></tr>';
        }
      }
      el.querySelector('.ct-grid').innerHTML = h + '</table>';
    }
    function show() {
      const aa = CODE[cur];
      if (!aa) { out.innerHTML = '세 글자를 A·C·G·T로 넣어 주세요.'; }
      else if (aa === '*') out.innerHTML = '<b>' + cur + '</b> → <b>종결 코돈</b>입니다. 여기서 번역이 멈춥니다. 아미노산을 지정하지 않습니다.';
      else out.innerHTML = '<b>' + cur + '</b> → <b>' + NAME[aa][1] + '</b> (' + NAME[aa][0] + ', 한 글자 <b>' + aa + '</b>)' +
        (cur === 'ATG' ? ' · <b>시작 코돈</b>이기도 합니다.' : '') +
        '<br><span class="tr-note">같은 아미노산을 지정하는 코돈: ' + Object.keys(CODE).filter((c) => CODE[c] === aa).join(', ') + '</span>';
      grid();
    }
    inp.addEventListener('input', () => { cur = inp.value.toUpperCase().replace(/U/g, 'T'); show(); });
    el.querySelector('.ct-grid').addEventListener('click', (e) => {
      const td = e.target.closest('td[data-c]'); if (!td) return;
      cur = td.dataset.c; inp.value = cur; show();
    });
    show();
  };

  // =========================================================== aa-props
  // opts: { a:'E', b:'V', msg }
  const SIDE = {
    E: { sv: '<path d="M60 150 L60 110 L95 90 L95 50" stroke="#555" stroke-width="5" fill="none"/><circle cx="95" cy="42" r="13" fill="#d6336c"/><text x="95" y="47" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">−</text><text x="118" y="47" font-size="12" fill="var(--ink)">COO⁻</text>', len: '중간', chg: 'neg', wat: 'water' },
    V: { sv: '<path d="M60 150 L60 112 M60 112 L35 88 M60 112 L85 88" stroke="#555" stroke-width="5" fill="none"/><circle cx="35" cy="80" r="11" fill="#e8a33d"/><circle cx="85" cy="80" r="11" fill="#e8a33d"/><text x="108" y="84" font-size="12" fill="var(--ink)">CH₃</text>', len: '짧음', chg: 'none', wat: 'oil' },
    K: { sv: '<path d="M60 150 L60 60 L90 40" stroke="#555" stroke-width="5" fill="none"/><circle cx="96" cy="36" r="13" fill="#2b8a3e"/><text x="96" y="41" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">+</text><text x="118" y="41" font-size="12" fill="var(--ink)">NH₃⁺</text>', len: '긺', chg: 'pos', wat: 'water' },
    L: { sv: '<path d="M60 150 L60 110 L60 85 M60 85 L36 64 M60 85 L84 64" stroke="#555" stroke-width="5" fill="none"/><circle cx="36" cy="56" r="11" fill="#e8a33d"/><circle cx="84" cy="56" r="11" fill="#e8a33d"/>', len: '중간', chg: 'none', wat: 'oil' },
    M: { sv: '<path d="M60 150 L60 105 L60 78 L88 58" stroke="#555" stroke-width="5" fill="none"/><circle cx="60" cy="78" r="12" fill="#c9a227"/><text x="60" y="83" text-anchor="middle" font-size="12" fill="#333" font-weight="700">S</text><circle cx="94" cy="54" r="11" fill="#e8a33d"/>', len: '긺', chg: 'none', wat: 'oil' },
    G: { sv: '<path d="M60 150 L60 125" stroke="#555" stroke-width="5" fill="none"/><circle cx="60" cy="118" r="9" fill="#bbb"/><text x="80" y="122" font-size="12" fill="var(--ink)">H 하나뿐</text>', len: '없음', chg: 'none', wat: 'none' },
    A: { sv: '<path d="M60 150 L60 110" stroke="#555" stroke-width="5" fill="none"/><circle cx="60" cy="102" r="11" fill="#e8a33d"/><text x="80" y="106" font-size="12" fill="var(--ink)">CH₃</text>', len: '짧음', chg: 'none', wat: 'oil' },
    I: { sv: '<path d="M60 150 L60 112 M60 112 L36 92 M60 112 L84 92 M84 92 L84 66" stroke="#555" stroke-width="5" fill="none"/><circle cx="36" cy="84" r="11" fill="#e8a33d"/><circle cx="84" cy="58" r="11" fill="#e8a33d"/>', len: '중간(가지 하나 더 김)', chg: 'none', wat: 'oil' },
    N: { sv: '<path d="M60 150 L60 108 L60 82" stroke="#555" stroke-width="5" fill="none"/><circle cx="60" cy="74" r="12" fill="#4dabf7"/><text x="60" y="79" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">N</text><circle cx="36" cy="62" r="9" fill="#e03131"/><text x="82" y="78" font-size="12" fill="var(--ink)">아마이드</text>', len: '중간', chg: 'none', wat: 'water' },
    Y: { sv: '<path d="M60 150 L60 118 L60 96" stroke="#555" stroke-width="5" fill="none"/><polygon points="60,52 78,64 78,86 60,98 42,86 42,64" fill="none" stroke="#555" stroke-width="4"/><circle cx="60" cy="44" r="10" fill="#e03131"/><text x="88" y="48" font-size="12" fill="var(--ink)">OH</text><text x="96" y="80" font-size="11" fill="var(--muted)">고리</text>', len: '큼 (고리)', chg: 'none', wat: 'water' },
    R: { sv: '<path d="M60 150 L60 70 L88 50" stroke="#555" stroke-width="5" fill="none"/><circle cx="96" cy="44" r="14" fill="#2b8a3e"/><text x="96" y="49" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">+</text><text x="116" y="49" font-size="11" fill="var(--ink)">구아니딘</text>', len: '가장 긺', chg: 'pos', wat: 'water' },
    S: { sv: '<path d="M60 150 L60 112" stroke="#555" stroke-width="5" fill="none"/><circle cx="60" cy="104" r="10" fill="#e03131"/><text x="80" y="108" font-size="12" fill="var(--ink)">OH</text>', len: '짧음', chg: 'none', wat: 'water' },
    T: { sv: '<path d="M60 150 L60 112 M60 112 L38 94 M60 112 L82 94" stroke="#555" stroke-width="5" fill="none"/><circle cx="38" cy="86" r="10" fill="#e03131"/><circle cx="82" cy="86" r="10" fill="#e8a33d"/><text x="100" y="90" font-size="11" fill="var(--ink)">OH + CH₃</text>', len: '짧음', chg: 'none', wat: 'water' },
    D: { sv: '<path d="M60 150 L60 110 L88 92" stroke="#555" stroke-width="5" fill="none"/><circle cx="96" cy="86" r="13" fill="#d6336c"/><text x="96" y="91" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">−</text><text x="116" y="91" font-size="11" fill="var(--ink)">COO⁻</text>', len: '짧음', chg: 'neg', wat: 'water' }
  };
  SIMS['aa-props'] = function (el, ctx) {
    const o = ctx.opts, pair = [o.a, o.b];
    const tag = { water: '물과 친함 (친수성)', oil: '물을 피함 (소수성)', none: '거의 없음' };
    const ctag = { neg: '음전하 (−)', pos: '양전하 (+)', none: '전하 없음' };
    el.innerHTML = '<div class="ap-wrap">' + pair.map((x, i) => {
      const d = SIDE[x] || SIDE.G;
      return '<div class="ap-card' + (i ? '' : ' sel') + '"><h5>' + NAME[x][1] + ' (' + NAME[x][0] + ', ' + x + ')</h5>' +
        '<svg viewBox="0 0 200 165" role="img" aria-label="' + NAME[x][1] + ' 곁사슬"><rect x="40" y="150" width="120" height="9" rx="4" fill="#8a9690"/>' +
        '<text x="100" y="149" text-anchor="middle" font-size="10" fill="var(--muted)">단백질 뼈대</text>' + d.sv + '</svg>' +
        '<div class="ap-props"><div><b>곁사슬</b><span>' + d.len + '</span></div>' +
        '<div><b>전하</b><span class="ap-tag ' + d.chg + '">' + ctag[d.chg] + '</span></div>' +
        '<div><b>물과의 관계</b><span class="ap-tag ' + d.wat + '">' + tag[d.wat] + '</span></div></div></div>';
    }).join('') + '<div class="ap-msg">' + o.msg + '</div></div>';
  };
})();
