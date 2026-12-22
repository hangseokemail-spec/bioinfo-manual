/* 바이오인포매틱스 실습 매뉴얼 — app shell
   데이터: data/topics.json (주제 목록) + data/manuals/<id>.json (매뉴얼 1개 = 파일 1개)
   시뮬레이터: assets/sims/*.js 가 window.BIM_SIMS[이름] = function(el, ctx) 로 등록 */
(function () {
  'use strict';

  const SIMS = (window.BIM_SIMS = window.BIM_SIMS || {});
  const app = document.getElementById('app');
  const cm = document.getElementById('classmode');
  const toastEl = document.getElementById('toast');
  const TAB_THRESHOLD = 6; // 주제가 6개를 넘으면 분류별 탭으로 나눈다

  const state = { topics: null, cats: [], tab: null, manuals: {}, loadedScripts: {}, primer: null };

  // ---------- storage (optional; page works without it) ----------
  const store = {
    get(k, d) { try { const v = localStorage.getItem('bim:' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('bim:' + k, JSON.stringify(v)); } catch (e) { /* ignore */ } }
  };

  // ---------- helpers ----------
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  function h(tag, attrs, html) {
    const el = document.createElement(tag);
    if (attrs) for (const k in attrs) {
      if (k === 'class') el.className = attrs[k];
      else if (k.startsWith('on')) el.addEventListener(k.slice(2), attrs[k]);
      else if (attrs[k] !== false && attrs[k] != null) el.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    }
    if (html != null) el.innerHTML = html;
    return el;
  }
  async function loadJSON(path) {
    const r = await fetch(path, { cache: 'no-cache' });
    if (!r.ok) throw new Error(path + ' (' + r.status + ')');
    return r.json();
  }
  function loadScript(src) {
    if (state.loadedScripts[src]) return state.loadedScripts[src];
    state.loadedScripts[src] = new Promise((res, rej) => {
      const s = document.createElement('script');
      s.src = src; s.onload = res; s.onerror = () => rej(new Error(src));
      document.head.appendChild(s);
    });
    return state.loadedScripts[src];
  }
  function toast(msg) {
    toastEl.textContent = msg; toastEl.hidden = false;
    clearTimeout(toast._t); toast._t = setTimeout(() => { toastEl.hidden = true; }, 1800);
  }
  async function copyText(text) {
    try { await navigator.clipboard.writeText(text); toast('복사했습니다. 붙여 넣기(Ctrl+V) 하세요.'); return; } catch (e) { /* fallback */ }
    const ta = h('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); toast('복사했습니다. 붙여 넣기(Ctrl+V) 하세요.'); } catch (e) { toast('복사가 막혀 있습니다. 직접 드래그해 복사하세요.'); }
    ta.remove();
  }
  const levelDots = (n) => '●'.repeat(n) + '○'.repeat(Math.max(0, 3 - n));
  const levelName = (n) => ['', '입문', '보통', '심화'][n] || '';

  // ---------- teacher toggle ----------
  function setTeacher(on) {
    document.body.classList.toggle('teacher', !!on);
    store.set('teacher', !!on);
    document.querySelectorAll('[data-teacher-btn]').forEach((b) => b.setAttribute('aria-pressed', on ? 'true' : 'false'));
  }

  // ---------- routing ----------
  function route() {
    const id = decodeURIComponent(location.hash.replace(/^#/, ''));
    closeClassMode();
    if (id && state.topics && state.topics.find((t) => t.id === id && t.status === 'ready')) renderManual(id);
    else renderHome();
  }

  // ---------- home ----------
  const RIBBON = [['ATG', 'M'], ['GCC', 'A'], ['GAG', 'E'], ['GTG', 'V'], ['TTG', 'L'], ['CGG', 'R'], ['ACG', 'T'], ['CTG', 'L'], ['GCC', 'A'], ['GGA', 'G'], ['AAA', 'K'], ['CCA', 'P'], ['AAA', 'K'], ['TGC', 'C'], ['CAC', 'H'], ['GCA', 'A'], ['CTT', 'L'], ['CGA', 'R'], ['CCT', 'P'], ['ATG', 'M'], ['ATC', 'I'], ['CTT', 'L']];
  function ribbonHTML() {
    return RIBBON.map(([c, a], i) => '<span class="codon" data-i="' + i + '"><b>' + c.split('').map((n) => '<span class="n-' + n + '">' + n + '</span>').join('') + '</b><i>' + a + '</i></span>').join('');
  }
  function animateRibbon(root) {
    const codons = root.querySelectorAll('.codon');
    if (!codons.length) return;
    let i = 0;
    codons[0].classList.add('on');
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    clearInterval(animateRibbon._t);
    animateRibbon._t = setInterval(() => {
      if (!document.body.contains(codons[0])) { clearInterval(animateRibbon._t); return; }
      codons[i].classList.remove('on'); i = (i + 1) % codons.length; codons[i].classList.add('on');
    }, 900);
  }

  function renderHome() {
    window.BIM_CURRENT = null;
    document.title = '바이오인포매틱스 실습 매뉴얼';
    const t = state.topics;
    const ready = t.filter((x) => x.status === 'ready').length;
    const main = h('main', { id: 'main', class: 'wrap' });
    main.innerHTML =
      '<div class="home-top"><header class="masthead">' +
      '  <p class="eyebrow">Bioinformatics Lab Manual · 과학고 생명과학</p>' +
      '  <h1>바이오인포매틱스 실습 매뉴얼</h1>' +
      '  <p class="lede">웹브라우저만 있으면 따라 할 수 있는 ' + t.length + '가지 탐구입니다. 카드를 누르면 어디에 쓰는지, 무엇을 알 수 있는지, 그리고 화면을 보며 그대로 따라 하는 단계별 매뉴얼이 나옵니다. 지금 ' + ready + '개의 매뉴얼을 쓸 수 있습니다.</p>' +
      '  <div class="ribbon" aria-hidden="true">' + ribbonHTML() + '</div>' +
      '</header>' +
      '<section class="howto" aria-label="수업에서 쓰는 법">' +
      '  <div><b>01 · 시연</b><p>교사가 <span class="ui">수업 모드</span>로 한 단계씩 화면에 크게 띄웁니다.</p></div>' +
      '  <div><b>02 · 따라하기</b><p>학생은 각자 기기에서 같은 단계를 열어 번호 순서대로 클릭합니다.</p></div>' +
      '  <div><b>03 · 확인·기록</b><p>‘이렇게 보이면 성공’으로 확인하고, 어려운 부분은 시뮬레이터로 연습합니다.</p></div>' +
      '</section></div>';

    const useTabs = t.length > TAB_THRESHOLD;
    const gridWrap = h('div');
    if (useTabs) {
      if (!state.tab || !state.cats.find((c) => c.id === state.tab)) state.tab = store.get('tab', state.cats[0].id);
      if (!state.cats.find((c) => c.id === state.tab)) state.tab = state.cats[0].id;
      const tabs = h('div', { class: 'tabs', role: 'tablist', 'aria-label': '분류' });
      state.cats.forEach((c) => {
        const n = t.filter((x) => x.cat === c.id).length;
        const b = h('button', { class: 'tab', role: 'tab', id: 'tab-' + c.id, 'aria-selected': c.id === state.tab ? 'true' : 'false', 'aria-controls': 'cards' },
          esc(c.name) + '<span class="count">' + n + '</span>');
        b.addEventListener('click', () => { state.tab = c.id; store.set('tab', c.id); renderHome(); document.getElementById('tab-' + c.id).focus(); });
        tabs.appendChild(b);
      });
      tabs.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        const i = state.cats.findIndex((c) => c.id === state.tab);
        const ni = (i + (e.key === 'ArrowRight' ? 1 : state.cats.length - 1)) % state.cats.length;
        state.tab = state.cats[ni].id; store.set('tab', state.tab); renderHome(); document.getElementById('tab-' + state.tab).focus();
      });
      main.appendChild(tabs);
    }
    const list = useTabs ? t.filter((x) => x.cat === state.tab) : t;
    const grid = h('div', { class: 'grid' + (list.length <= 6 ? ' few n' + list.length : ''), id: 'cards', role: useTabs ? 'tabpanel' : null, 'aria-labelledby': useTabs ? 'tab-' + state.tab : null });
    list.forEach((x) => grid.appendChild(card(x)));
    gridWrap.appendChild(grid);
    const note = h('div', { class: 'soon-note', hidden: true, id: 'soon-note' });
    gridWrap.appendChild(note);
    main.appendChild(gridWrap);
    main.appendChild(h('footer', { class: 'footer' },
      '<span>매뉴얼 데이터: <code>data/manuals/</code> 폴더의 JSON 파일</span><span>외부 도구는 각 기관의 무료 공개 서비스입니다 (NCBI, EMBL-EBI, RCSB PDB 등)</span>'));
    app.replaceChildren(main);
    animateRibbon(main);
    window.scrollTo(0, 0);
  }

  function card(x) {
    const ready = x.status === 'ready';
    const b = h('button', { class: 'card ' + (ready ? 'ready' : 'soon'), 'aria-label': x.no + '번 ' + x.title + (ready ? '' : ' (제작 예정)') });
    b.innerHTML =
      '<div class="card-top"><span class="card-no">#' + String(x.no).padStart(2, '0') + '</span>' +
      '<span class="pill ' + (ready ? 'ready' : 'soon') + '">' + (ready ? '매뉴얼 있음' : '제작 예정') + '</span></div>' +
      '<h3>' + esc(x.title) + '</h3>' +
      '<dl><div><dt>어디에 쓰나</dt><dd>' + esc(x.use) + '</dd></div><div><dt>무엇을 알 수 있나</dt><dd>' + esc(x.learn) + '</dd></div></dl>' +
      (x.steps ? '<ol class="steps-in">' + x.steps.map((s) => '<li>' + esc(s) + '</li>').join('') + '</ol>' : '') +
      '<div class="chips">' + (x.videos ? '<span class="chip vid">▶ 영상 ' + x.videos + '편</span>' : '') +
      '<span class="chip">' + x.sessions + '차시</span><span class="chip"><span class="level" aria-hidden="true">' + levelDots(x.level) + '</span> ' + levelName(x.level) + '</span>' +
      (x.tools || []).slice(0, 3).map((tl) => '<span class="chip">' + esc(tl) + '</span>').join('') + '</div>';
    b.addEventListener('click', () => {
      if (ready) { location.hash = x.id; return; }
      const n = document.getElementById('soon-note');
      n.hidden = false;
      n.innerHTML = '<b>#' + String(x.no).padStart(2, '0') + ' ' + esc(x.title) + '</b> 매뉴얼은 제작 중입니다. 계획된 활동: ' + esc(x.plan || x.learn);
      n.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    });
    return b;
  }

  // ---------- manual ----------
  async function renderManual(id) {
    const topic = state.topics.find((t) => t.id === id);
    app.replaceChildren(h('main', { id: 'main', class: 'wrap' }, '<p class="loading">매뉴얼을 불러오는 중입니다…</p>'));
    let m;
    try {
      m = state.manuals[id] || (state.manuals[id] = await loadJSON(topic.manual));
      for (const s of m.scripts || []) await loadScript(s);
    } catch (e) {
      app.replaceChildren(h('main', { id: 'main', class: 'wrap' }, '<p class="loading">매뉴얼을 불러오지 못했습니다: ' + esc(e.message) + '. 새로고침해 보세요.</p>'));
      return;
    }
    document.title = m.title + ' · 바이오인포매틱스 실습 매뉴얼';
    window.BIM_CURRENT = { manual: m, topic: topic };   // 물어보기(ask.js)가 읽는다
    const done = new Set(store.get('done:' + id, []));
    const allSteps = [];
    m.parts.forEach((p) => p.steps.forEach((s) => allSteps.push(s)));

    const bar = h('div', { class: 'topbar' });
    bar.innerHTML = '<div class="topbar-in"><a class="btn ghost small" href="#">← 주제 목록</a><span class="crumb">#' + String(topic.no).padStart(2, '0') + ' ' + esc(m.title) + '</span><span class="actions"></span></div>';
    const actions = bar.querySelector('.actions');
    const teachBtn = h('button', { class: 'btn small', 'data-teacher-btn': '', 'aria-pressed': document.body.classList.contains('teacher') ? 'true' : 'false', title: '교사용 시연 포인트와 정답을 함께 보여 줍니다' }, '교사용 보기');
    teachBtn.addEventListener('click', () => setTeacher(!document.body.classList.contains('teacher')));
    const classBtn = h('button', { class: 'btn primary small' }, '수업 모드 ▶');
    classBtn.addEventListener('click', () => openClassMode(m, topic, 0));
    actions.append(teachBtn, classBtn);

    const main = h('main', { id: 'main', class: 'wrap' });
    const metaBits = [
      ['차시', m.meta.duration],
      ['난이도', levelDots(m.meta.level) + ' ' + levelName(m.meta.level)],
      ['계정', m.meta.account],
      ['준비물', m.meta.prep.join(', ')]
    ];
    main.appendChild(h('header', { class: 'hero' },
      '<p class="eyebrow">#' + String(topic.no).padStart(2, '0') + ' · ' + esc(catName(topic.cat)) + '</p>' +
      '<h1>' + esc(m.title) + '</h1>' +
      '<p class="question">' + esc(m.question) + '</p>' +
      '<div class="meta">' + metaBits.map(([k, v]) => '<span><b>' + k + '</b>' + esc(v) + '</span>').join('') + '</div>'));

    const layout = h('div', { class: 'layout' });
    const toc = h('details', { class: 'toc', 'aria-label': '단계 목차', open: !store.get('toc-closed', false) });
    toc.addEventListener('toggle', () => store.set('toc-closed', !toc.open));
    const body = h('div');
    layout.append(toc, body);
    main.appendChild(layout);

    // TOC
    function renderToc() {
      let html = '<summary><b>목차</b><span class="toc-sum">' + done.size + ' / ' + allSteps.length + '</span></summary>' +
        '<div class="toc-body"><h2>진행 상황</h2><div class="progress"><i style="width:' + Math.round((done.size / allSteps.length) * 100) + '%"></i></div>' +
        '<p class="progress-label">' + done.size + ' / ' + allSteps.length + ' 단계 완료</p>';
      html += '<ol>' + (state.primer ? '<li><button data-go="sec-primer"><span class="no">?</span>처음이신가요?</button></li>' : '') +
        '<li><button data-go="sec-use"><span class="no">·</span>어디에 쓰나</button></li><li><button data-go="sec-learn"><span class="no">·</span>무엇을 알 수 있나</button></li><li><button data-go="sec-concept"><span class="no">·</span>먼저 알고 가기</button></li></ol>';
      let n = 0;
      m.parts.forEach((p) => {
        html += '<p class="part">' + esc(p.short || p.title) + '</p><ol>';
        p.steps.forEach((s) => {
          n++;
          html += '<li class="' + (done.has(s.id) ? 'done' : '') + '"><button data-go="step-' + s.id + '"><span class="no">' + String(n).padStart(2, '0') + '</span><span class="ttl">' + esc(s.title) +
            (s.video ? ' <span class="vid-dot" title="화면 녹화 영상 있음">▶</span>' : '') + '</span></button></li>';
        });
        html += '</ol>';
      });
      html += '<ol><li><button data-go="sec-wrap"><span class="no">·</span>정리와 확장</button></li><li><button data-go="sec-teacher"><span class="no">·</span>교사용 운영 안내</button></li></ol></div>';
      toc.innerHTML = html;
    }
    toc.addEventListener('click', (e) => {
      const b = e.target.closest('[data-go]'); if (!b) return;
      const el = document.getElementById(b.dataset.go);
      if (!el) return;
      if (el.tagName === 'DETAILS') el.open = true;
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    renderToc();

    // 처음 쓰는 사람을 위한 안내
    const pb = primerBlock();
    if (pb) body.appendChild(pb);

    // uses / learn / concept
    body.appendChild(h('section', { class: 'section', id: 'sec-use' },
      '<h2>어디에 쓰나 <span class="tag">USE</span></h2><div class="uses">' +
      m.use.map((u) => '<div class="use"><h3>' + esc(u.t) + '</h3><p>' + u.d + '</p></div>').join('') + '</div>'));
    body.appendChild(h('section', { class: 'section', id: 'sec-learn' },
      '<h2>무엇을 알 수 있나 <span class="tag">LEARN</span></h2><ol class="learn">' + m.learn.map((l) => '<li><span>' + l + '</span></li>').join('') + '</ol>'));
    if (m.concept) {
      const sec = h('section', { class: 'section', id: 'sec-concept' }, '<h2>' + esc(m.concept.title) + ' <span class="tag">CONCEPT</span></h2>');
      const box = h('div', { class: 'concept' }, m.concept.html + (m.concept.figure ? '<div class="fig">' + m.concept.figure + '</div>' : ''));
      sec.appendChild(box);
      if (m.concept.sim) box.appendChild(simBlock(m.concept.sim, m));
      body.appendChild(sec);
    }

    // parts & steps
    let n = 0;
    m.parts.forEach((p) => {
      body.appendChild(h('div', { class: 'part-head' }, '<h2>' + esc(p.title) + '</h2><span>' + esc(p.time || '') + '</span>'));
      p.steps.forEach((s) => {
        n++;
        const el = stepBlock(s, n, m, false);
        const tg = el.querySelector('.done-toggle input');
        if (tg) {
          tg.checked = done.has(s.id);
          tg.addEventListener('change', () => {
            if (tg.checked) done.add(s.id); else done.delete(s.id);
            store.set('done:' + id, Array.from(done)); renderToc();
          });
        }
        body.appendChild(el);
      });
    });

    // wrap-up
    if (m.wrapup) {
      const w = m.wrapup;
      let html = '<h2>정리와 확장 <span class="tag">WRAP-UP</span></h2>';
      if (w.table) html += '<div class="tablewrap"><table class="data"><thead><tr>' + w.table.head.map((x) => '<th>' + esc(x) + '</th>').join('') + '</tr></thead><tbody>' +
        w.table.rows.map((r) => '<tr>' + r.map((c) => '<td>' + c + '</td>').join('') + '</tr>').join('') + '</tbody></table></div>';
      const sec = h('section', { class: 'section', id: 'sec-wrap' }, html);
      if (w.think && w.think.length) {
        const th = h('div', { class: 'record think', style: 'margin-top:14px' }, '<span class="box-label">생각해 보기</span>');
        w.think.forEach((q) => th.appendChild(qBlock(q)));
        sec.appendChild(th);
      }
      if (w.next) sec.appendChild(h('p', { class: 'note', style: 'margin-top:12px' }, w.next));
      body.appendChild(sec);
    }

    // teacher
    if (m.teacher) {
      const t = m.teacher;
      let html = '<h2>교사용 운영 안내 <span class="tag">TEACHER</span></h2>';
      (t.timeline || []).forEach((tl) => {
        html += '<h3 style="font-size:17px;margin:14px 0 8px">' + esc(tl.part) + '</h3><div class="tablewrap"><table class="data"><thead><tr><th>시간</th><th>활동</th></tr></thead><tbody>' +
          tl.rows.map((r) => '<tr><td class="mono" style="white-space:nowrap">' + esc(r[0]) + '</td><td>' + r[1] + '</td></tr>').join('') + '</tbody></table></div>';
      });
      if (t.pitfalls) html += '<h3 style="font-size:17px;margin:18px 0 8px">자주 막히는 곳</h3><ul style="margin:0;padding-left:20px;display:grid;gap:6px">' + t.pitfalls.map((x) => '<li>' + x + '</li>').join('') + '</ul>';
      if (t.assess) html += '<h3 style="font-size:17px;margin:18px 0 8px">평가 아이디어</h3><p>' + t.assess + '</p>';
      if (t.sources) html += '<h3 style="font-size:17px;margin:18px 0 8px">데이터와 출처</h3><ul class="sources">' + t.sources.map((s) => '<li>' + (s.url ? '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.label) + '</a>' : esc(s.label)) + (s.note ? ' — ' + esc(s.note) : '') + '</li>').join('') + '</ul>';
      body.appendChild(h('section', { class: 'section', id: 'sec-teacher' }, html));
    }

    app.replaceChildren(bar, main);
    window.scrollTo(0, 0);
  }

  function catName(id) { const c = state.cats.find((x) => x.id === id); return c ? c.name : ''; }

  function qBlock(q) {
    const el = h('div', { class: 'q' }, '<p>' + q.q + '</p>');
    const btn = h('button', { class: 'btn small', 'aria-expanded': 'false' }, '정답 보기');
    const ans = h('div', { class: 'ans' }, q.a);
    btn.addEventListener('click', () => {
      const open = el.classList.toggle('open');
      btn.textContent = open ? '정답 숨기기' : '정답 보기';
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    el.append(btn, ans);
    if (document.body.classList.contains('teacher')) { el.classList.add('open'); btn.textContent = '정답 숨기기'; }
    return el;
  }

  function stepBlock(s, n, m, big) {
    const el = h('article', { class: big ? 'cm-slide' : 'step', id: big ? null : 'step-' + s.id });
    const no = 'STEP ' + String(n).padStart(2, '0');
    if (big) {
      el.appendChild(h('span', { class: 'step-no' }, no + (s.time ? ' · ' + esc(s.time) : '')));
      el.appendChild(h('h2', null, esc(s.title) + (s.video ? ' <span class="vid-badge">▶ 영상 포함</span>' : '')));
      if (s.goal) el.appendChild(h('p', { class: 'goal' }, s.goal));
    } else {
      el.appendChild(h('div', { class: 'step-head' },
        '<span class="step-no">' + no + '</span><div><h3>' + esc(s.title) +
        (s.video ? '<button type="button" class="vid-badge" title="이 단계의 화면 녹화 영상으로 가기">▶ 영상 포함</button>' : '') +
        '</h3>' + (s.goal ? '<p class="goal">' + s.goal + '</p>' : '') + '</div>' +
        '<span class="step-time">' + esc(s.time || '') + '</span>'));
      const vb = el.querySelector('.vid-badge');
      if (vb) vb.addEventListener('click', () => (el.querySelector('video') || el).scrollIntoView({ behavior: 'smooth', block: 'center' }));
    }
    if (s.intro) el.appendChild(h('div', { class: 'note' }, s.intro));
    if (s.demo && !big) el.appendChild(h('div', { class: 'tip teacher-only' }, '<span class="box-label">교사 시연 포인트</span>' + s.demo));
    if (s.link) {
      const lr = h('div', { class: 'linkrow' });
      [].concat(s.link).forEach((l) => {
        lr.appendChild(h('a', { class: 'btn primary', href: l.url, target: '_blank', rel: 'noopener' }, esc(l.label) + ' ↗'));
        if (!big) lr.appendChild(h('span', { class: 'url' }, esc(l.url)));
      });
      el.appendChild(lr);
    }
    if (s.do && s.do.length) {
      const wrap = h('div', null, '<span class="box-label">따라하기</span>');
      wrap.appendChild(h('ol', { class: 'do' }, s.do.map((d) => '<li><span>' + d + '</span></li>').join('')));
      el.appendChild(wrap);
    }
    if (s.copy && s.copy.length) {
      const cp = h('div', { class: 'copies' });
      s.copy.forEach((c) => {
        const b = h('div', { class: 'copyblock' });
        const head = h('header', null, '<b>' + esc(c.label) + (c.note ? '<small>' + esc(c.note) + '</small>' : '') + '</b>');
        const btn = h('button', { class: 'btn small primary' }, '복사');
        btn.addEventListener('click', () => copyText(c.text));
        head.appendChild(btn);
        b.append(head, h('pre', null, esc(c.text)));
        cp.appendChild(b);
      });
      el.appendChild(cp);
    }
    if (s.video) el.appendChild(videoBlock(s.video));
    if (s.see) el.appendChild(h('div', { class: 'see' }, '<span class="box-label">이렇게 보이면 성공</span>' + s.see));
    if (s.sim) el.appendChild(simBlock(s.sim, m));
    if (s.trouble && s.trouble.length) {
      const d = h('details', { class: 'trouble' }, '<summary>막히면 이렇게</summary><ul>' + s.trouble.map((t) => '<li>' + t + '</li>').join('') + '</ul>');
      el.appendChild(d);
    }
    if (s.record && s.record.length) {
      const r = h('div', { class: 'record' }, '<span class="box-label">기록하기 · 활동지</span>');
      s.record.forEach((q) => r.appendChild(qBlock(q)));
      el.appendChild(r);
    }
    if (!big) {
      el.appendChild(h('label', { class: 'done-toggle' }, '<input type="checkbox" id="done-' + esc(s.id) + '"> 이 단계를 끝냈어요'));
    }
    return el;
  }

  // ---------- 처음 쓰는 사람을 위한 안내 ----------
  function primerBlock() {
    const d = state.primer;
    if (!d) return null;
    const openByDefault = false;
    const box = h('details', { class: 'primer', id: 'sec-primer', open: openByDefault });
    box.innerHTML =
      '<summary><span class="p-icon" aria-hidden="true">?</span><span><b>' + esc(d.title) + '</b>' +
      '<i>링크 여는 법, 서열 복사, 화면이 다를 때 — 2분이면 읽습니다</i></span></summary>' +
      '<div class="primer-body"><p class="primer-lead">' + d.lead + '</p>' +
      '<ol class="primer-list">' + d.basics.map((x) => '<li><b>' + esc(x.t) + '</b><span>' + x.d + '</span></li>').join('') + '</ol>' +
      '<div class="primer-teacher teacher-only"><span class="box-label">교사용 · 수업 전 준비</span><ul>' +
      d.teacher.map((x) => '<li>' + x + '</li>').join('') + '</ul></div>' +
      '<details class="primer-gloss"><summary>이 매뉴얼에 나오는 용어 ' + d.glossary.length + '개</summary><dl>' +
      d.glossary.map((x) => '<dt>' + esc(x.t) + '</dt><dd>' + x.d + '</dd>').join('') + '</dl></details></div>';
    box.addEventListener('toggle', () => { if (!box.open) store.set('primer-seen', true); });
    return box;
  }

  // ---------- screencast ----------
  function videoBlock(v) {
    const name = typeof v === 'string' ? v : v.name;
    const box = h('section', { class: 'cast' });
    box.innerHTML = '<header><b>화면 녹화</b><h4>' + esc((typeof v === 'object' && v.title) || '이 단계를 실제로 해 보는 영상') + '</h4>' +
      '<p>' + ((typeof v === 'object' && v.note) || '같은 화면을 그대로 따라 하면 됩니다. 소리는 없습니다.') + '</p></header>';
    const body = h('div', { class: 'cast-body' }, '<p class="note">영상을 불러오는 중입니다…</p>');
    box.appendChild(body);
    loadJSON('data/screencasts/' + name + '.json').then((meta) => {
      body.replaceChildren();
      const vid = h('video', { controls: true, preload: 'metadata', playsinline: true, src: meta.file, poster: meta.poster || null, 'aria-label': '화면 녹화 영상' });
      body.appendChild(vid);
      if (meta.chapters && meta.chapters.length) {
        const row = h('div', { class: 'cast-ch' }, '<span class="box-label">장면 바로 가기</span>');
        const list = h('div', { class: 'cast-ch-list' });
        meta.chapters.forEach((c) => {
          const b = h('button', { class: 'btn small', type: 'button' }, esc(c.label));
          b.addEventListener('click', () => { vid.currentTime = c.t; vid.play().catch(() => {}); });
          list.appendChild(b);
        });
        row.appendChild(list);
        body.appendChild(row);
      }
      body.appendChild(h('p', { class: 'note' }, '길이 ' + Math.round(meta.duration) + '초. 사이트 화면은 바뀔 수 있으니 버튼 이름과 순서를 중심으로 보세요.'));
    }).catch(() => {
      body.replaceChildren(h('p', { class: 'note' }, '영상을 불러오지 못했습니다. 아래 따라하기 순서대로 진행하세요.'));
    });
    return box;
  }

  function simBlock(sim, m) {
    const box = h('section', { class: 'sim' });
    box.appendChild(h('header', null, '<b>SIMULATOR</b><h4>' + esc(sim.title) + '</h4>' + (sim.hint ? '<p>' + sim.hint + '</p>' : '')));
    const bodyEl = h('div', { class: 'sim-body' });
    box.appendChild(bodyEl);
    const fn = SIMS[sim.id];
    if (!fn) bodyEl.appendChild(h('p', { class: 'sim-err' }, '시뮬레이터(' + esc(sim.id) + ')를 불러오지 못했습니다.'));
    else {
      try { fn(bodyEl, { data: m.data || {}, opts: sim.opts || {}, h, esc, copyText, toast }); }
      catch (e) { bodyEl.appendChild(h('p', { class: 'sim-err' }, '시뮬레이터 오류: ' + esc(e.message))); }
    }
    return box;
  }

  // ---------- class mode (projector) ----------
  let cmState = null;
  function slidesFor(m) {
    const slides = [{ kind: 'intro' }];
    let n = 0;
    m.parts.forEach((p) => {
      slides.push({ kind: 'part', part: p });
      p.steps.forEach((s) => { n++; slides.push({ kind: 'step', step: s, n }); });
    });
    slides.push({ kind: 'wrap' });
    return slides;
  }
  function openClassMode(m, topic, idx) {
    cmState = { m, topic, slides: slidesFor(m), i: idx || 0 };
    cm.hidden = false;
    document.body.style.overflow = 'hidden';
    renderSlide();
    document.addEventListener('keydown', cmKeys);
  }
  function closeClassMode() {
    if (!cmState) return;
    cm.hidden = true; cm.replaceChildren(); cmState = null;
    document.body.style.overflow = '';
    document.removeEventListener('keydown', cmKeys);
  }
  function cmKeys(e) {
    if (!cmState) return;
    if (e.target && /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { go(1); e.preventDefault(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { go(-1); e.preventDefault(); }
    else if (e.key === 'Escape') closeClassMode();
  }
  function go(d) {
    const ni = Math.min(cmState.slides.length - 1, Math.max(0, cmState.i + d));
    if (ni !== cmState.i) { cmState.i = ni; renderSlide(); }
  }
  function renderSlide() {
    const { m, topic, slides, i } = cmState;
    const sl = slides[i];
    const top = h('div', { class: 'cm-top' }, '<span class="title">#' + String(topic.no).padStart(2, '0') + ' ' + esc(m.title) + ' · 수업 모드</span>');
    const close = h('button', { class: 'btn small' }, '닫기 (Esc)');
    close.addEventListener('click', closeClassMode);
    top.appendChild(close);
    const stage = h('div', { class: 'cm-stage' });
    let slide;
    if (sl.kind === 'intro') {
      slide = h('div', { class: 'cm-slide' },
        '<span class="step-no">오늘의 탐구</span><h2>' + esc(m.title) + '</h2><p class="question">' + esc(m.question) + '</p>' +
        '<div><span class="box-label">무엇을 알 수 있나</span><ol class="do">' + m.learn.map((l) => '<li><span>' + l + '</span></li>').join('') + '</ol></div>');
      if (m.concept && m.concept.sim) slide.appendChild(simBlock(m.concept.sim, m));
    } else if (sl.kind === 'part') {
      slide = h('div', { class: 'cm-slide' }, '<span class="step-no">' + esc(sl.part.time || '') + '</span><h2>' + esc(sl.part.title) + '</h2>' +
        '<ol class="do">' + sl.part.steps.map((s) => '<li><span>' + esc(s.title) + '</span></li>').join('') + '</ol>');
    } else if (sl.kind === 'step') {
      slide = stepBlock(sl.step, sl.n, m, true);
    } else {
      slide = h('div', { class: 'cm-slide' }, '<span class="step-no">정리</span><h2>오늘 확인한 것</h2>');
      if (m.wrapup && m.wrapup.table) slide.appendChild(h('div', { class: 'tablewrap' }, '<table class="data"><thead><tr>' + m.wrapup.table.head.map((x) => '<th>' + esc(x) + '</th>').join('') + '</tr></thead><tbody>' +
        m.wrapup.table.rows.map((r) => '<tr>' + r.map((c) => '<td>' + c + '</td>').join('') + '</tr>').join('') + '</tbody></table>'));
      if (m.wrapup && m.wrapup.think) { const th = h('div', { class: 'record' }); m.wrapup.think.forEach((q) => th.appendChild(qBlock(q))); slide.appendChild(th); }
    }
    stage.appendChild(slide);
    const bottom = h('div', { class: 'cm-bottom' });
    const prev = h('button', { class: 'btn' }, '← 이전');
    const next = h('button', { class: 'btn primary' }, '다음 →');
    prev.disabled = i === 0; next.disabled = i === slides.length - 1;
    prev.addEventListener('click', () => go(-1)); next.addEventListener('click', () => go(1));
    const dots = h('div', { class: 'cm-dots', 'aria-label': '슬라이드 이동' });
    slides.forEach((_, k) => {
      const d = h('button', { 'aria-label': (k + 1) + '번째 화면', 'aria-current': k === i ? 'true' : 'false' });
      d.addEventListener('click', () => { cmState.i = k; renderSlide(); });
      dots.appendChild(d);
    });
    bottom.append(prev, h('span', { class: 'cm-count' }, (i + 1) + ' / ' + slides.length), dots, next);
    cm.replaceChildren(top, stage, bottom);
    stage.scrollTop = 0;
  }

  // ---------- boot ----------
  async function boot() {
    setTeacher(store.get('teacher', false));
    try {
      const d = await loadJSON('data/topics.json');
      state.topics = d.topics; state.cats = d.categories;
      try { state.primer = await loadJSON('data/primer.json'); } catch (e) { state.primer = null; }
    } catch (e) {
      app.replaceChildren(h('main', { id: 'main', class: 'wrap' }, '<p class="loading">주제 목록(data/topics.json)을 불러오지 못했습니다. 파일을 직접 열었다면 웹 서버(GitHub Pages 등)로 열어 주세요.</p>'));
      return;
    }
    window.addEventListener('hashchange', route);
    route();
  }
  boot();
})();
