/* 물어보기 — 매뉴얼을 보면서 바로 질문하기.
 *
 * seoks.app 에서는 열쇠 없이 바로 씁니다(2026-12-23, 석스님 "AI 키는 서버 공용 키 하나").
 * 질문은 같은 주소의 서버 길(POST /api/ai/claude)로 가고, 서버가 모델과 하루 상한을 정합니다.
 *
 * 다른 주소(깃허브 페이지·내 컴퓨터)에서는 서버 길이 없으므로 예전처럼 이 브라우저에 넣어 둔 열쇠로
 * api.anthropic.com 에 직접 묻습니다. 그 열쇠는 이 브라우저에만 있고 AES-GCM 으로 암호를 걸어 둡니다.
 * 암호 문구를 걸지 않으면 그 컴퓨터를 쓸 수 있는 사람은 꺼낼 수 있습니다.
 */
(function () {
  'use strict';

  var SERVER = /(^|\.)seoks\.app$/.test(location.hostname);   // 서버 공용 키 길이 있는 주소인가
  var API = 'https://api.anthropic.com/v1/';
  var VER = '2026-10-21';
  var LS = { blob: 'bim:ask:key', cfg: 'bim:ask:cfg', models: 'bim:ask:models' };

  // 목록을 못 불러올 때 쓰는 기본값. 실제 목록은 저장 직후 /v1/models 로 받아 옵니다.
  var FALLBACK = [
    { id: 'claude-haiku-5-5', name: 'Claude Haiku 5.5', line: 'haiku' },
    { id: 'claude-sonnet-5-6', name: 'Claude Sonnet 5.6', line: 'sonnet' },
    { id: 'claude-opus-5-6', name: 'Claude Opus 5.6', line: 'opus' },
    { id: 'claude-fable-5-2', name: 'Claude Fable 5.2', line: 'fable' }
  ];
  // 참고용 단가 (백만 토큰당 미국 달러). 공식 가격표가 바뀔 수 있으므로 어림값으로만 보여 줍니다.
  var PRICE = {
    'claude-haiku-5-5': [0.10, 0.50], 'claude-sonnet-5-6': [2, 10],
    'claude-opus-5-6': [4, 20], 'claude-fable-5-2': [8, 40]
  };
  var DEFAULT_MODEL = 'claude-sonnet-5-6';

  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  var el = function (tag, attrs, html) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (attrs[k] === true) n.setAttribute(k, '');
      else if (attrs[k] !== false && attrs[k] != null) n.setAttribute(k, attrs[k]);
    });
    if (html != null) n.innerHTML = html;
    return n;
  };
  var b64 = {
    enc: function (buf) { var s = ''; new Uint8Array(buf).forEach(function (b) { s += String.fromCharCode(b); }); return btoa(s); },
    dec: function (str) { return Uint8Array.from(atob(str), function (c) { return c.charCodeAt(0); }); }
  };

  // ======================================================= 열쇠 보관함
  var vault = {
    mem: null,        // 이번 방문 동안만 메모리에 둔 평문 키
    _crypto: function () {
      if (!window.crypto || !window.crypto.subtle) throw new Error('이 브라우저에서는 암호 기능(Web Crypto)을 쓸 수 없습니다. https 주소로 열어 주세요.');
      return window.crypto;
    },
    _derive: async function (secret, salt) {
      var c = this._crypto();
      var base = await c.subtle.importKey('raw', new TextEncoder().encode(secret), 'PBKDF2', false, ['deriveKey']);
      return c.subtle.deriveKey({ name: 'PBKDF2', salt: salt, iterations: 310000, hash: 'SHA-256' },
        base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
    },
    // 암호 문구를 걸지 않을 때 쓰는 이 기기 전용 비밀값
    _deviceSecret: function () {
      var k = 'bim:ask:dev';
      var v = null;
      try { v = localStorage.getItem(k); } catch (e) { /* 저장 못 하면 매번 새로 */ }
      if (!v) {
        v = b64.enc(this._crypto().getRandomValues(new Uint8Array(32)));
        try { localStorage.setItem(k, v); } catch (e) { /* ignore */ }
      }
      return v;
    },
    read: function () { try { return JSON.parse(localStorage.getItem(LS.blob) || 'null'); } catch (e) { return null; } },
    has: function () { return !!this.read(); },
    locked: function () { var b = this.read(); return !!(b && b.pass && !this.mem); },
    save: async function (apiKey, passphrase) {
      var c = this._crypto();
      var salt = c.getRandomValues(new Uint8Array(16));
      var iv = c.getRandomValues(new Uint8Array(12));
      var usePass = !!(passphrase && passphrase.length);
      var key = await this._derive(usePass ? passphrase : this._deviceSecret(), salt);
      var ct = await c.subtle.encrypt({ name: 'AES-GCM', iv: iv }, key, new TextEncoder().encode(apiKey));
      localStorage.setItem(LS.blob, JSON.stringify({
        v: 1, pass: usePass, salt: b64.enc(salt), iv: b64.enc(iv), ct: b64.enc(ct),
        tail: apiKey.slice(-4), at: Date.now()
      }));
      this.mem = apiKey;
      return true;
    },
    unlock: async function (passphrase) {
      var b = this.read();
      if (!b) throw new Error('저장된 열쇠가 없습니다.');
      var secret = b.pass ? passphrase : this._deviceSecret();
      if (b.pass && !secret) throw new Error('암호 문구를 넣어 주세요.');
      var key = await this._derive(secret, b64.dec(b.salt));
      var pt;
      try {
        pt = await this._crypto().subtle.decrypt({ name: 'AES-GCM', iv: b64.dec(b.iv) }, key, b64.dec(b.ct));
      } catch (e) {
        throw new Error(b.pass ? '암호 문구가 맞지 않습니다.' : '저장된 열쇠를 열지 못했습니다. 다시 넣어 주세요.');
      }
      this.mem = new TextDecoder().decode(pt);
      return this.mem;
    },
    get: async function () {
      if (this.mem) return this.mem;
      var b = this.read();
      if (!b) return null;
      if (b.pass) return null;      // 암호 문구가 걸려 있으면 먼저 unlock
      return this.unlock(null);
    },
    forget: function () { this.mem = null; try { localStorage.removeItem(LS.blob); } catch (e) { /* ignore */ } },
    tail: function () { var b = this.read(); return b ? b.tail : ''; }
  };

  // ======================================================= 설정 (비밀 아님)
  var cfg = {
    _d: { model: DEFAULT_MODEL, maxTokens: 1500 },
    all: function () {
      try { return Object.assign({}, this._d, JSON.parse(localStorage.getItem(LS.cfg) || '{}')); }
      catch (e) { return Object.assign({}, this._d); }
    },
    set: function (o) {
      try { localStorage.setItem(LS.cfg, JSON.stringify(Object.assign(this.all(), o))); } catch (e) { /* ignore */ }
    }
  };

  var models = {
    list: function () {
      try {
        var v = JSON.parse(localStorage.getItem(LS.models) || 'null');
        if (v && v.at && Date.now() - v.at < 14 * 864e5 && v.items && v.items.length) return v.items;
      } catch (e) { /* ignore */ }
      return FALLBACK;
    },
    refresh: async function (apiKey) {
      var r = await fetch(API + 'models?limit=60', { headers: headers(apiKey) });
      if (!r.ok) throw new Error(await errText(r));
      var d = await r.json();
      var items = (d.data || [])
        .filter(function (m) { return !m.lifecycle || m.lifecycle === 'active' || m.lifecycle === 'generally_available'; })
        .map(function (m) { return { id: m.id, name: m.display_name || m.id, line: m.line || '' }; });
      if (!items.length) throw new Error('모델 목록이 비어 있습니다.');
      try { localStorage.setItem(LS.models, JSON.stringify({ at: Date.now(), items: items })); } catch (e) { /* ignore */ }
      return items;
    }
  };

  function headers(apiKey) {
    return {
      'x-api-key': apiKey,
      'anthropic-version': VER,
      'content-type': 'application/json',
      // 브라우저에서 바로 부르려면 이 헤더가 필요합니다. 없으면 CORS 오류가 납니다.
      'anthropic-dangerous-direct-browser-access': 'true'
    };
  }

  // 물어볼 준비가 됐나 — 서버 길이면 늘 됨
  var ready = function () { return SERVER || (vault.has() && !vault.locked()); };

  // 서버 공용 키로 묻기. 답은 한 번에 온다(스트리밍 없음).
  async function askServer(system, messages, maxTokens) {
    var r;
    try {
      r = await fetch('/api/ai/claude', {
        method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ app: 'bioinfo', system: system, messages: messages, max_tokens: maxTokens })
      });
    } catch (e) { throw new Error('답하는 서버에 연결하지 못했습니다. 인터넷 연결을 확인하고 다시 물어보세요.'); }
    var j = null;
    try { j = await r.json(); } catch (e2) { /* 아래에서 처리 */ }
    if (!r.ok || !j || !j.content) {
      throw new Error((j && typeof j.error === 'string' && j.error) || ('서버가 답하지 않았습니다(' + r.status + '). 잠시 뒤에 다시 물어보세요.'));
    }
    return {
      text: j.content.map(function (c) { return c.type === 'text' ? c.text : ''; }).join(''),
      model: j.model, usage: j.usage
    };
  }

  async function errText(r) {
    var t = '';
    try { var j = await r.json(); t = (j.error && j.error.message) || JSON.stringify(j); }
    catch (e) { try { t = await r.text(); } catch (e2) { t = ''; } }
    var hint = '';
    if (r.status === 401) hint = ' — 열쇠가 틀렸거나 만료되었을 수 있습니다. 설정에서 다시 넣어 보세요.';
    else if (r.status === 400 && /model/i.test(t)) hint = ' — 고른 모델을 이 열쇠로 쓸 수 없을 수 있습니다. 설정에서 다른 모델을 골라 보세요.';
    else if (r.status === 429) hint = ' — 요청이 너무 잦습니다. 잠시 뒤에 다시 물어보세요.';
    else if (r.status === 402 || /credit|balance/i.test(t)) hint = ' — 콘솔에서 잔액을 확인해 보세요.';
    else if (r.status >= 500) hint = ' — 서버 쪽 문제입니다. 잠시 뒤에 다시 시도해 보세요.';
    return 'HTTP ' + r.status + ' ' + (t || '(내용 없음)') + hint;
  }

  // ======================================================= 지금 보고 있는 화면
  function pageContext() {
    var cur = window.BIM_CURRENT || null;
    if (!cur || !cur.manual) {
      return { where: '주제 목록 화면', text: '학생이 아직 매뉴얼을 고르지 않고 주제 목록을 보고 있습니다.' };
    }
    var m = cur.manual, t = cur.topic || {};
    var L = [];
    L.push('# 지금 보고 있는 매뉴얼: #' + String(t.no || m.no || '').padStart(2, '0') + ' ' + m.title);
    if (m.question) L.push('이 실습이 답하려는 질문: ' + m.question);
    if (m.meta) L.push('차시 ' + m.meta.duration + ' · 난이도 ' + m.meta.level + '단계 · 계정 ' + m.meta.account);
    if (m.use && m.use.length) L.push('어디에 쓰나: ' + m.use.join(' / '));
    if (m.learn && m.learn.length) L.push('무엇을 알 수 있나: ' + m.learn.join(' / '));
    if (m.concept && m.concept.html) {
      L.push('\n## 배경 개념\n' + m.concept.html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 1800));
    }
    L.push('\n## 단계 목록');
    (m.parts || []).forEach(function (p) {
      L.push('\n### ' + p.title + (p.time ? ' (' + p.time + ')' : ''));
      (p.steps || []).forEach(function (s) {
        var bits = ['- [' + s.id + '] ' + s.title];
        if (s.goal) bits.push('목표: ' + s.goal);
        if (s.intro) bits.push(String(s.intro).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 300));
        if (s.do && s.do.length) bits.push('할 일: ' + s.do.map(function (d) {
          return String(d).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
        }).join(' → ').slice(0, 500));
        if (s.see) bits.push('이렇게 나오면 맞음: ' + String(s.see).replace(/<[^>]+>/g, ' ').trim().slice(0, 240));
        if (s.trouble && s.trouble.length) bits.push('막힐 때: ' + s.trouble.join(' / ').replace(/<[^>]+>/g, ' ').slice(0, 400));
        // sim.opts 는 분류 퀴즈 정답이 들어 있어 일부러 넣지 않습니다.
        if (s.sim) bits.push('이 단계에 붙은 시뮬레이터: ' + s.sim.title);
        if (s.video) bits.push('이 단계에 붙은 영상: ' + s.video.title);
        L.push(bits.join(' | '));
      });
    });
    if (m.wrapup && m.wrapup.think) L.push('\n## 생각해 볼 것\n' + [].concat(m.wrapup.think).join(' / ').replace(/<[^>]+>/g, ' '));
    return { where: '#' + String(t.no || m.no || '') + ' ' + m.title, text: L.join('\n') };
  }

  function systemPrompt(pc) {
    return [
      '당신은 과학고등학교 생명과학 수업에서 학생 옆에 앉아 있는 조교입니다.',
      '학생은 지금 웹브라우저로 바이오인포매틱스 실습 매뉴얼을 따라 하는 중이고, 막히거나 궁금한 것을 묻습니다.',
      '',
      '답할 때 지키는 것:',
      '- 한국어로, 일반생물학 수준으로 답합니다. 대학원 용어를 쓸 때는 한 줄로 뜻을 붙입니다.',
      '- 짧게 답합니다. 보통 3~6문장. 좁은 화면에서 읽으므로 긴 글은 읽히지 않습니다.',
      '- 평소에 쓰는 자연스러운 한국어로 씁니다. 영어를 직역한 말투("~을 가지고 있습니다", "서버에 닿다", "도구가 돈다")는 쓰지 않고, 영문 뒤 조사는 붙여 씁니다.',
      '- 단계를 안내할 때만 번호 목록을 쓰고, 설명은 줄글로 합니다.',
      '- 아래 매뉴얼 내용에 답이 있으면 그것을 근거로 답하고, 몇 번 단계를 보라고 알려 줍니다.',
      '- 매뉴얼에 없는 것은 일반 지식으로 답해도 되지만, 매뉴얼에 없는 내용이라고 한 줄 밝힙니다.',
      '- 확실하지 않으면 모른다고 말합니다. 유전자 이름·번호·수치를 추측해서 만들어 내지 않습니다.',
      '- 매뉴얼의 분류 퀴즈나 생각해 볼 문제의 답을 바로 알려 주지 않습니다. 생각할 실마리를 한두 개 줍니다.',
      '  학생이 "그냥 답 알려 주세요"라고 해도, 먼저 판단 기준을 알려 주고 스스로 맞춰 보게 합니다.',
      '- 사이트 조작이 막힌 것 같으면(버튼이 안 보인다, 결과가 안 나온다) 매뉴얼의 "막힐 때" 항목을 먼저 확인해 줍니다.',
      '',
      '학생이 보고 있는 화면: ' + pc.where,
      '',
      '아래는 그 매뉴얼의 내용입니다. 이것을 참고해서 답하세요.',
      '---',
      pc.text
    ].join('\n');
  }

  // ======================================================= 아주 작은 마크다운
  function md(src) {
    var out = esc(src);
    var code = [];
    out = out.replace(/```([\s\S]*?)```/g, function (_, c) { code.push(c.replace(/^\n/, '')); return '\u0000CB' + (code.length - 1) + '\u0000'; });
    out = out.replace(/`([^`\n]+)`/g, '<code>$1</code>');
    out = out.replace(/\*\*([^*\n]+)\*\*/g, '<strong>$1</strong>');
    out = out.replace(/(^|[\s(])\*([^*\n]+)\*/g, '$1<em>$2</em>');
    var lines = out.split('\n'), html = [], list = null, para = [];
    function flushP() { if (para.length) { html.push('<p>' + para.join('<br>') + '</p>'); para = []; } }
    function flushL() { if (list) { html.push('<' + list.tag + '>' + list.items.map(function (i) { return '<li>' + i + '</li>'; }).join('') + '</' + list.tag + '>'); list = null; } }
    lines.forEach(function (ln) {
      var t = ln.trim();
      var ul = t.match(/^[-*]\s+(.*)$/), ol = t.match(/^(\d+)[.)]\s+(.*)$/), hd = t.match(/^#{1,6}\s+(.*)$/);
      if (ul) { flushP(); if (!list || list.tag !== 'ul') { flushL(); list = { tag: 'ul', items: [] }; } list.items.push(ul[1]); return; }
      if (ol) { flushP(); if (!list || list.tag !== 'ol') { flushL(); list = { tag: 'ol', items: [] }; } list.items.push(ol[2]); return; }
      if (hd) { flushP(); flushL(); html.push('<p><strong>' + hd[1] + '</strong></p>'); return; }
      if (!t) { flushP(); flushL(); return; }
      flushL(); para.push(t);
    });
    flushP(); flushL();
    return html.join('').replace(/\u0000CB(\d+)\u0000/g, function (_, i) { return '<pre><code>' + code[+i] + '</code></pre>'; });
  }

  // ======================================================= UI
  var ui = {};
  var chat = [];      // {role, content}
  var busy = false;
  var ctxKey = null;  // 화면이 바뀌면 대화를 새로 시작

  function buildFab() {
    var b = el('button', { class: 'ask-fab', type: 'button', title: '이 매뉴얼에 대해 물어보기', 'aria-haspopup': 'dialog' },
      '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
      + '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 9.9 9.9 0 0 1-2.8-.4L3 21l1.6-4.6A8.3 8.3 0 0 1 3.6 11.5 8.4 8.4 0 0 1 12 3.1a8.4 8.4 0 0 1 9 8.4z"/></svg><span>물어보기</span>');
    b.addEventListener('click', openPanel);
    document.body.appendChild(b);
    ui.fab = b;
  }

  function buildPanel() {
    var p = el('aside', { class: 'ask-panel', hidden: true, role: 'dialog', 'aria-modal': 'false', 'aria-label': '물어보기' });
    p.innerHTML =
      '<div class="ask-head">'
      + '<div style="flex:1"><h2>물어보기</h2><span class="sub"></span></div>'
      + '<button class="ask-ico" data-a="new" type="button" title="대화 새로 시작" aria-label="대화 새로 시작">'
      + '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></button>'
      + '<button class="ask-ico" data-a="cfg" type="button" title="' + (SERVER ? '설정' : '설정 (열쇠·모델)') + '" aria-label="설정">'
      + '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="3.1"/><path d="M19.4 15a1.6 1.6 0 0 0 .33 1.76l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.6 1.6 0 0 0-1.76-.33 1.6 1.6 0 0 0-.97 1.47V21a2 2 0 1 1-4 0v-.1A1.6 1.6 0 0 0 9.2 19.4a1.6 1.6 0 0 0-1.76.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.6 1.6 0 0 0 .33-1.76 1.6 1.6 0 0 0-1.47-.97H3a2 2 0 1 1 0-4h.1A1.6 1.6 0 0 0 4.6 9.2a1.6 1.6 0 0 0-.33-1.76l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.6 1.6 0 0 0 9 4.94h.08A1.6 1.6 0 0 0 10.5 3.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 .97 1.47 1.6 1.6 0 0 0 1.76-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.6 1.6 0 0 0-.33 1.76V9a1.6 1.6 0 0 0 1.47.97H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5.97z"/></svg></button>'
      + '<button class="ask-ico" data-a="close" type="button" title="닫기" aria-label="닫기">'
      + '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>'
      + '</div>'
      + '<div class="ask-log" tabindex="-1"></div>'
      + '<div class="ask-foot"><form class="ask-form">'
      + '<textarea class="ask-ta" rows="1" placeholder="궁금한 것을 물어보세요" aria-label="질문"></textarea>'
      + '<button class="ask-send" type="submit" title="보내기 (Enter)" aria-label="보내기">'
      + '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></button>'
      + '</form><p class="hint"><span>Enter 보내기 · Shift+Enter 줄바꿈</span><span class="who"></span></p></div>';
    document.body.appendChild(p);
    ui.panel = p;
    ui.log = p.querySelector('.ask-log');
    ui.ta = p.querySelector('.ask-ta');
    ui.sub = p.querySelector('.ask-head .sub');
    ui.who = p.querySelector('.hint .who');
    ui.send = p.querySelector('.ask-send');

    p.querySelector('[data-a=close]').addEventListener('click', closePanel);
    p.querySelector('[data-a=cfg]').addEventListener('click', function () { openCfg(); });
    p.querySelector('[data-a=new]').addEventListener('click', function () { chat = []; paintLog(); ui.ta.focus(); });
    p.querySelector('.ask-form').addEventListener('submit', function (e) { e.preventDefault(); submit(); });
    ui.ta.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); submit(); }
    });
    ui.ta.addEventListener('input', function () {
      ui.ta.style.height = 'auto';
      ui.ta.style.height = Math.min(150, ui.ta.scrollHeight) + 'px';
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && ui.panel && !ui.panel.hidden && !(ui.dlg && ui.dlg.open)) closePanel();
    });
  }

  var narrow = function () {
    return window.matchMedia && window.matchMedia('(max-width: 560px)').matches;
  };
  // 휴대폰에서는 패널이 화면 아래를 덮으므로, 그동안 가판대 단추도 숨겨지게 표시해 둔다
  // (index.html 의 data-hide-over 가 .ask-panel.cover 를 본다)
  function syncCover() {
    if (!ui.panel) return;
    ui.panel.classList.toggle('cover', !ui.panel.hidden && narrow());
  }

  function syncFab() {
    if (!ui.fab) return;
    var cmEl = document.getElementById('classmode');
    var classOn = !!(cmEl && !cmEl.hasAttribute('hidden'));
    var panelOn = !!(ui.panel && !ui.panel.hidden);
    ui.fab.hidden = classOn || panelOn;
  }

  function openPanel() {
    if (!ui.panel) buildPanel();
    var pc = pageContext();
    if (ctxKey !== pc.where) { ctxKey = pc.where; chat = []; }
    ui.sub.textContent = pc.where;
    ui.panel.hidden = false;
    document.body.classList.add('ask-open');
    syncFab(); syncCover();
    requestAnimationFrame(function () { ui.panel.classList.add('open'); });
    paintLog();
    if (ready()) ui.ta.focus();
    else openCfg(!vault.has());
  }
  function closePanel() {
    if (!ui.panel) return;
    ui.panel.classList.remove('open');
    ui.panel.classList.remove('cover');
    document.body.classList.remove('ask-open');
    setTimeout(function () {
      if (ui.panel && !ui.panel.classList.contains('open')) ui.panel.hidden = true;
      syncFab(); syncCover();
    }, 300);
    syncFab();
    if (ui.fab) { ui.fab.hidden = false; ui.fab.focus(); }
  }

  function paintLog() {
    var c = cfg.all(), name = (models.list().find(function (m) { return m.id === c.model; }) || {}).name || c.model;
    ui.who.textContent = SERVER ? '' : !vault.has() ? '열쇠 필요' : (vault.locked() ? '잠김 — 암호 문구 필요' : name);
    if (!chat.length) {
      var pc = pageContext();
      var cur = window.BIM_CURRENT;
      var chips = cur && cur.manual
        ? ['이 실습이 왜 의미가 있나요?', '지금 단계에서 뭘 하는 건지 다시 설명해 주세요', '결과가 안 나와요. 뭘 확인해야 하나요?', '여기 나온 용어 뜻을 쉽게 알려 주세요']
        : ['어떤 주제부터 하면 좋을까요?', '한 차시에 끝나는 주제는 뭐가 있나요?', '컴퓨터실 없이 할 수 있는 게 있나요?'];
      ui.log.innerHTML = '';
      var intro;
      if (!SERVER && !vault.has()) {
        intro = '아직 <b>API 열쇠</b>가 없습니다. 오른쪽 위 톱니바퀴를 눌러 넣어 주세요.<br>'
          + '열쇠는 이 브라우저에만 저장되고 다른 곳으로 올라가지 않습니다.';
      } else if (!SERVER && vault.locked()) {
        intro = '열쇠가 <b>암호 문구로 잠겨</b> 있습니다. 톱니바퀴를 눌러 암호 문구를 넣으면 질문할 수 있습니다.';
      } else {
        intro = '<b>' + esc(pc.where) + '</b> 에 대해 물어보세요.<br>매뉴얼 내용을 같이 읽고 답합니다.';
      }
      var e = el('div', { class: 'ask-empty' }, intro);
      var cw = el('div', { class: 'ask-chips' });
      if (ready()) chips.forEach(function (q) {
        var b = el('button', { type: 'button' }, esc(q));
        b.addEventListener('click', function () { ui.ta.value = q; submit(); });
        cw.appendChild(b);
      });
      e.appendChild(cw);
      ui.log.appendChild(e);
      return;
    }
    ui.log.innerHTML = '';
    chat.forEach(function (m) {
      if (m.role === 'user') ui.log.appendChild(el('div', { class: 'ask-msg me' }, esc(m.content)));
      else if (m.role === 'error') ui.log.appendChild(el('div', { class: 'ask-msg err' }, '<b>답을 받지 못했습니다</b><code>' + esc(m.content) + '</code>'));
      else {
        ui.log.appendChild(el('div', { class: 'ask-msg ai' }, md(m.content)));
        if (m.usage) ui.log.appendChild(el('div', { class: 'ask-meta' }, esc(m.usage)));
      }
    });
    ui.log.scrollTop = ui.log.scrollHeight;
  }

  function usageLine(model, u) {
    if (!u) return '';
    var i = u.input_tokens || 0, o = u.output_tokens || 0;
    var s = '토큰 ' + i.toLocaleString() + ' 들어가고 ' + o.toLocaleString() + ' 나옴';
    var p = PRICE[model];
    if (p) {
      var usd = i / 1e6 * p[0] + o / 1e6 * p[1];
      s += ' · 약 $' + (usd < 0.01 ? usd.toFixed(4) : usd.toFixed(3)) + ' (참고값)';
    }
    return s;
  }

  async function submit() {
    if (busy) return;
    var q = (ui.ta.value || '').trim();
    if (!q) return;
    var key = null;
    if (!SERVER) {
      if (!vault.has()) { openCfg(true); return; }
      try { key = await vault.get(); } catch (e) { key = null; }
      if (!key) { openCfg(false, '먼저 암호 문구를 넣어 열쇠를 열어 주세요.'); return; }
    }

    ui.ta.value = ''; ui.ta.style.height = 'auto';
    chat.push({ role: 'user', content: q });
    paintLog();

    busy = true; ui.send.disabled = true;
    var aiBox = el('div', { class: 'ask-msg ai' }, '<span class="ask-dots"><i></i><i></i><i></i></span>');
    ui.log.appendChild(aiBox);
    ui.log.scrollTop = ui.log.scrollHeight;

    var c = cfg.all(), pc = pageContext(), text = '', usage = null;
    var msgs = chat.filter(function (m) { return m.role === 'user' || m.role === 'assistant'; })
      .map(function (m) { return { role: m.role, content: m.content }; });
    try {
      if (SERVER) {
        msgs = msgs.slice(-9);                       // 앞 대화는 최근 네 번 주고받은 것까지만
        while (msgs[0].role !== 'user') msgs.shift();
        var got = await askServer(systemPrompt(pc), msgs, c.maxTokens);
        if (!got.text.trim()) throw new Error('빈 답이 돌아왔습니다. 설정에서 답변 길이를 늘려 보세요.');
        chat.push({ role: 'assistant', content: got.text, usage: usageLine(got.model, got.usage) });
        return;
      }
      var r = await fetch(API + 'messages', {
        method: 'POST',
        headers: headers(key),
        body: JSON.stringify({
          model: c.model,
          max_tokens: c.maxTokens,
          system: systemPrompt(pc),
          stream: true,
          messages: msgs
        })
      });
      if (!r.ok) throw new Error(await errText(r));
      if (!r.body) throw new Error('이 브라우저가 스트리밍을 지원하지 않습니다.');

      var rd = r.body.getReader(), dec = new TextDecoder(), buf = '';
      for (;;) {
        var chunk = await rd.read();
        if (chunk.done) break;
        buf += dec.decode(chunk.value, { stream: true });
        var parts = buf.split('\n\n'); buf = parts.pop();
        parts.forEach(function (block) {
          block.split('\n').forEach(function (ln) {
            if (ln.indexOf('data:') !== 0) return;
            var raw = ln.slice(5).trim();
            if (!raw || raw === '[DONE]') return;
            var ev;
            try { ev = JSON.parse(raw); } catch (e) { return; }
            if (ev.type === 'content_block_delta' && ev.delta) {
              if (typeof ev.delta.text === 'string') text += ev.delta.text;
            } else if (ev.type === 'message_start' && ev.message && ev.message.usage) {
              usage = Object.assign({}, ev.message.usage);
            } else if (ev.type === 'message_delta') {
              if (ev.usage) usage = Object.assign(usage || {}, ev.usage);
            } else if (ev.type === 'error') {
              throw new Error((ev.error && ev.error.message) || '스트리밍 중 오류');
            }
          });
        });
        if (text) { aiBox.innerHTML = md(text); ui.log.scrollTop = ui.log.scrollHeight; }
      }
      if (!text.trim()) throw new Error('빈 답이 돌아왔습니다. 답변 길이(max_tokens)를 늘려 보세요.');
      chat.push({ role: 'assistant', content: text, usage: usageLine(c.model, usage) });
    } catch (e) {
      var msg = String((e && e.message) || e);
      if (/Failed to fetch|NetworkError|load failed/i.test(msg)) {
        msg = '네트워크에 연결하지 못했습니다. 인터넷 연결을 확인하거나, 학교 방화벽이 api.anthropic.com 을 막고 있는지 확인해 주세요. (원래 메시지: ' + msg + ')';
      }
      chat.push({ role: 'error', content: msg });
    } finally {
      busy = false; ui.send.disabled = false;
      aiBox.remove();
      paintLog();
      ui.ta.focus();
    }
  }

  // ======================================================= 설정 창
  function buildCfg() {
    var d = el('dialog', { class: 'ask-dlg' });
    d.innerHTML = '<div class="ask-dlg-in"></div>';
    document.body.appendChild(d);
    ui.dlg = d;
    ui.dlgIn = d.querySelector('.ask-dlg-in');
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
    ui.dlgIn.addEventListener('click', onCfgClick);
    ui.dlg.addEventListener('close', function () { paintLog(); });
  }

  function openCfg(firstTime, warn) {
    if (!ui.dlg) buildCfg();
    paintCfg(firstTime, warn);
    if (!ui.dlg.open) ui.dlg.showModal();
  }

  function paintCfg(firstTime, warn) {
    var c = cfg.all(), has = vault.has(), b = vault.read(), lockedNow = vault.locked();
    var list = models.list();
    var H = [];

    if (SERVER) {
      H.push('<h2>설정</h2>');
      H.push('<p class="lede">열쇠를 넣지 않아도 바로 물어볼 수 있습니다. 모델은 서버가 고르고, 모두가 함께 쓰는 하루 질문 수에 상한이 있습니다.</p>');
      H.push('<p class="ask-err"></p>');
    } else {
      H.push('<h2>' + (firstTime ? 'API 열쇠 넣기' : '설정') + '</h2>');
      H.push('<p class="lede">이 열쇠로 질문을 보냅니다. <b>열쇠는 이 브라우저에만</b> 저장되고, 깃허브나 다른 서버로 올라가지 않습니다. 질문은 이 브라우저에서 <code>api.anthropic.com</code> 으로 바로 갑니다.</p>');
      H.push('<p class="ask-err"></p>');

      // --- 열쇠
      H.push('<div class="ask-field">');
      if (has && !lockedNow) {
        H.push('<label>API 열쇠</label>');
        H.push('<div class="ask-saved"><span>저장돼 있습니다 <span class="k">····' + esc(b.tail) + '</span>'
          + (b.pass ? ' · 암호 문구 걸림' : ' · 이 브라우저에서 바로 열림') + '</span>'
          + '<button class="btn small" type="button" data-a="replace">바꾸기</button></div>');
      } else if (lockedNow) {
        H.push('<label for="ask-pass-unlock">암호 문구</label>');
        H.push('<div class="ask-row"><input class="ask-in" id="ask-pass-unlock" type="password" autocomplete="current-password" placeholder="저장할 때 정한 암호 문구">'
          + '<button class="btn primary small" type="button" data-a="unlock">열기</button></div>');
        H.push('<p class="note">열쇠 <span class="k">····' + esc(b.tail) + '</span> 가 암호 문구로 잠겨 있습니다. '
          + '<button type="button" data-a="replace" style="font:inherit;color:var(--accent);background:none;border:0;padding:0;cursor:pointer;text-decoration:underline">암호 문구를 잊었으면 열쇠를 새로 넣으세요</button></p>');
      } else {
        H.push('<label for="ask-key">API 열쇠</label>');
        H.push('<input class="ask-in mono" id="ask-key" type="password" autocomplete="off" spellcheck="false" placeholder="sk-ant-…">');
        H.push('<p class="note">Claude 콘솔(<code>console.anthropic.com</code>) → API Keys 에서 만든 열쇠를 붙여 넣으세요.</p>');
        H.push('<div class="ask-opt"><input type="checkbox" id="ask-usepass"><div class="t"><b><label for="ask-usepass">암호 문구로 잠그기</label></b>'
          + '<span>공용 컴퓨터라면 켜세요. 켜면 이 사이트를 열 때마다 암호 문구를 한 번 넣어야 하고, 대신 그 컴퓨터를 쓰는 다른 사람이 열쇠를 꺼낼 수 없습니다. '
          + '끄면 바로 쓸 수 있지만, 그 컴퓨터를 쓸 수 있는 사람은 꺼낼 수 있습니다.</span></div></div>');
        H.push('<div id="ask-passwrap" hidden><input class="ask-in" type="password" id="ask-pass" autocomplete="new-password" placeholder="암호 문구 (잊으면 열쇠를 다시 넣어야 합니다)"></div>');
      }
      H.push('</div>');

      // --- 모델
      H.push('<div class="ask-field"><label for="ask-model">모델</label>');
      H.push('<select class="ask-sel" id="ask-model">');
      var seen = {};
      list.forEach(function (m) {
        if (seen[m.id]) return; seen[m.id] = 1;
        var p = PRICE[m.id];
        H.push('<option value="' + esc(m.id) + '"' + (m.id === c.model ? ' selected' : '') + '>'
          + esc(m.name) + (p ? '  —  입력 $' + p[0] + ' / 출력 $' + p[1] + ' (백만 토큰당)' : '') + '</option>');
      });
      if (!seen[c.model]) H.push('<option value="' + esc(c.model) + '" selected>' + esc(c.model) + '</option>');
      H.push('</select>');
      H.push('<p class="note">질문 하나에 보통 매뉴얼 내용까지 3,000~6,000 토큰쯤 들어갑니다. '
        + '수업에서 여러 번 물어볼 거라면 <b>Haiku</b>가 가장 저렴하고 빠릅니다. '
        + '어려운 개념 질문은 <b>Sonnet</b> 이상을 권합니다. '
        + '<button type="button" data-a="refresh" style="font:inherit;color:var(--accent);background:none;border:0;padding:0;cursor:pointer;text-decoration:underline">목록 새로 받기</button></p>');
      H.push('</div>');
    }

    // --- 답변 길이
    H.push('<div class="ask-field"><label for="ask-max">답변 길이 상한</label>');
    H.push('<select class="ask-sel" id="ask-max">');
    [[800, '짧게 (800 토큰)'], [1500, '보통 (1,500 토큰)'], [3000, '길게 (3,000 토큰)']].forEach(function (x) {
      H.push('<option value="' + x[0] + '"' + (c.maxTokens === x[0] ? ' selected' : '') + '>' + x[1] + '</option>');
    });
    H.push('</select></div>');

    if (!SERVER) H.push('<div class="ask-warn"><b>학생들에게 이 사이트를 그대로 쓰게 할 때</b>'
      + '열쇠는 각 브라우저에 따로 넣어야 합니다. 선생님 열쇠를 학생 기기에 넣으면 그 학생이 열쇠를 꺼내 쓸 수 있고 요금이 선생님께 청구됩니다. '
      + '시연은 선생님 화면으로 하고, 학생이 각자 물어봐야 한다면 중간 서버를 하나 두는 쪽이 안전합니다.</div>');

    H.push('<div class="ask-dlg-btns">');
    if (has) H.push('<button class="btn small" type="button" data-a="forget">열쇠 지우기</button>');
    H.push('<span class="spacer"></span>');
    H.push('<button class="btn small" type="button" data-a="cancel">닫기</button>');
    H.push('<button class="btn primary small" type="button" data-a="save">저장</button>');
    H.push('</div>');

    ui.dlgIn.innerHTML = H.join('');
    var errEl = ui.dlgIn.querySelector('.ask-err');
    if (warn) errEl.textContent = warn;

    var up = ui.dlgIn.querySelector('#ask-usepass');
    if (up) up.addEventListener('change', function () {
      ui.dlgIn.querySelector('#ask-passwrap').hidden = !up.checked;
      if (up.checked) ui.dlgIn.querySelector('#ask-pass').focus();
    });

  }

  async function onCfgClick(e) {
      var btn = e.target.closest('[data-a]');
      if (!btn) return;
      var a = btn.dataset.a;
      var errEl = ui.dlgIn.querySelector('.ask-err');
      var up = ui.dlgIn.querySelector('#ask-usepass');
      errEl.textContent = '';

      if (a === 'cancel') { ui.dlg.close(); return; }

      if (a === 'replace') { vault.forget(); paintCfg(false); return; }

      if (a === 'forget') {
        vault.forget(); chat = [];
        ui.dlg.close();
        return;
      }

      if (a === 'unlock') {
        var pv = ui.dlgIn.querySelector('#ask-pass-unlock').value;
        btn.disabled = true;
        try { await vault.unlock(pv); ui.dlg.close(); ui.ta && ui.ta.focus(); }
        catch (err) { errEl.textContent = err.message; btn.disabled = false; }
        return;
      }

      if (a === 'refresh') {
        var k = null;
        try { k = await vault.get(); } catch (err2) { k = null; }
        if (!k) { errEl.textContent = '먼저 열쇠를 저장해야 모델 목록을 받아올 수 있습니다.'; return; }
        btn.textContent = '받는 중…';
        try { await models.refresh(k); paintCfg(false, '모델 목록을 새로 받았습니다.'); }
        catch (err3) { errEl.textContent = '모델 목록을 받지 못했습니다: ' + err3.message; btn.textContent = '목록 새로 받기'; }
        return;
      }

      if (a === 'save') {
        var sel = ui.dlgIn.querySelector('#ask-model'), mx = ui.dlgIn.querySelector('#ask-max');
        cfg.set({ model: sel ? sel.value : cfg.all().model, maxTokens: parseInt(mx.value, 10) || 1500 });
        var kin = ui.dlgIn.querySelector('#ask-key');
        if (kin) {
          var val = kin.value.trim();
          if (!val) { errEl.textContent = 'API 열쇠를 넣어 주세요.'; kin.focus(); return; }
          var usePass = up && up.checked;
          var pass = usePass ? ui.dlgIn.querySelector('#ask-pass').value : '';
          if (usePass && pass.length < 4) { errEl.textContent = '암호 문구를 4자 이상으로 정해 주세요.'; return; }
          btn.disabled = true; btn.textContent = '확인 중…';
          try {
            // 저장 전에 한 번 실제로 불러 봅니다 — 틀린 열쇠가 저장되는 것을 막습니다.
            var items = await models.refresh(val);
            await vault.save(val, pass);
            if (!items.some(function (m) { return m.id === sel.value; })) {
              var pick = items.find(function (m) { return m.id === DEFAULT_MODEL; })
                || items.find(function (m) { return /sonnet/.test(m.line || m.id); }) || items[0];
              if (pick) cfg.set({ model: pick.id });
            }
            ui.dlg.close(); chat = []; ui.ta && ui.ta.focus();
          } catch (err4) {
            errEl.textContent = '열쇠를 확인하지 못해 저장하지 않았습니다. ' + err4.message;
            btn.disabled = false; btn.textContent = '저장';
          }
          return;
        }
        ui.dlg.close();
        return;
      }
  }

  // ======================================================= 시작
  function boot() {
    buildFab();
    // 수업 모드(전체 화면)가 열려 있는 동안은 단추를 숨긴다
    var cmEl = document.getElementById('classmode');
    if (cmEl && window.MutationObserver) {
      var onCm = function () {
        if (!cmEl.hasAttribute('hidden') && ui.panel && !ui.panel.hidden) closePanel();
        syncFab();
      };
      new MutationObserver(onCm).observe(cmEl, { attributes: true, attributeFilter: ['hidden'] });
      onCm();
    }
    syncFab();
    window.addEventListener('hashchange', function () {
      if (ui.panel && !ui.panel.hidden) setTimeout(function () {
        var pc = pageContext();
        if (ctxKey !== pc.where) { ctxKey = pc.where; chat = []; ui.sub.textContent = pc.where; paintLog(); }
      }, 350);
    });
  }

  window.BIM_ASK = { open: openPanel, settings: function () { openCfg(); } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
