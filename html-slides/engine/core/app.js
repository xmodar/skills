/* ==========================================================================
   leadership-slides engine: screens + beats (data-b) + staged demos +
   presenter window + print and run-sheet modes. One offline file.
   Config comes from window.DECK (written by deck.py build).
   ========================================================================== */
(function () {
  'use strict';

  var CFG = window.DECK || {};
  var S = CFG.strings || {};
  var W = 1920, H = 1080, doc = document, root = doc.documentElement;
  var RTL = (CFG.dir || root.dir) === 'rtl';
  var qs = new URLSearchParams(location.search);
  var MODE = qs.has('print') ? 'print' : qs.has('sheet') ? 'sheet' : qs.has('presenter') ? 'presenter' : 'show';
  root.classList.add('mode-' + MODE);

  // Arrow keys follow reading direction: in RTL decks the left arrow moves forward.
  var NEXT_KEYS = [RTL ? 'ArrowLeft' : 'ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'];
  var PREV_KEYS = [RTL ? 'ArrowRight' : 'ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'];

  function $(s, r) { return (r || doc).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function clock(sec) { sec = Math.max(0, Math.round(sec)); return pad(Math.floor(sec / 60)) + ':' + pad(sec % 60); }
  function el(tag, cls, html) { var e = doc.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function use(id) { return '<svg class="ico"><use href="#i-' + id + '"/></svg>'; }
  function fmt(key, vals) { var s = S[key] || key; Object.keys(vals || {}).forEach(function (k) { s = s.split('{' + k + '}').join(vals[k]); }); return s; }
  function cssVar(name) { return getComputedStyle(root).getPropertyValue(name).trim(); }

  var PARTS = CFG.parts || [];
  var PART_NAME = { open: S.partOpen || '', extra: S.partExtra || '' };
  PARTS.forEach(function (p) { PART_NAME[p.id] = p.label; });

  var stage = $('#stage');
  var screens = $$('.screen');
  var META = screens.map(function (s, i) {
    var max = 0;
    $$('[data-b]', s).forEach(function (e) { max = Math.max(max, +e.dataset.b); });
    $$('[data-bo]', s).forEach(function (e) { max = Math.max(max, +e.dataset.bo); });
    $$('[data-reveal]', s).forEach(function (e) { max = Math.max(max, +e.dataset.reveal); });
    $$('[data-cur]', s).forEach(function (e) { e.dataset.cur.split('-').forEach(function (v) { max = Math.max(max, +v || 0); }); });
    if (s.dataset.beats) max = Math.max(max, +s.dataset.beats);
    var tpl = $('template.notes', s);
    return {
      el: s, i: i, id: s.id.slice(2), beats: max,
      part: s.dataset.part || 'open', title: s.dataset.title || '',
      step: s.dataset.step ? +s.dataset.step : 0, stepLabel: s.dataset.stepLabel || '',
      min: parseFloat(s.dataset.min || '0'), off: s.hasAttribute('data-off'),
      notes: tpl ? tpl.innerHTML : ''
    };
  });
  var PATH = META.filter(function (m) { return !m.off; });
  var byId = {}; META.forEach(function (m) { byId[m.id] = m; });
  (function () { var t = 0; PATH.forEach(function (m) { m.planStart = t; t += m.min * 60; m.planEnd = t; }); })();

  /* ---------------- typewriter: word by word (never splits Arabic letters) ---------------- */
  function splitWords(node) {
    Array.prototype.slice.call(node.childNodes).forEach(function (k) {
      if (k.nodeType === 3) {
        var parts = k.nodeValue.split(/(\s+)/), frag = doc.createDocumentFragment();
        parts.forEach(function (p) {
          if (!p) return;
          if (/^\s+$/.test(p)) frag.appendChild(doc.createTextNode(p));
          else { var w = doc.createElement('span'); w.className = 'w'; w.textContent = p; frag.appendChild(w); }
        });
        node.replaceChild(frag, k);
      } else if (k.nodeType === 1 && !k.classList.contains('w')) splitWords(k);
    });
  }
  function prepType(scope) { $$('[data-type]', scope).forEach(function (e) { if (!e._split) { splitWords(e); e._split = 1; } }); }
  function typeRun(e) {
    var ws = $$('.w', e), step = +(e.dataset.type || 0) || 60, delay = +(e.dataset.delay || 0);
    clearTimeout(e._t); ws.forEach(function (w) { w.classList.add('h'); });
    var k = 0;
    e._t = setTimeout(function tick() { if (k >= ws.length) return; ws[k++].classList.remove('h'); e._t = setTimeout(tick, step); }, delay);
  }
  function typeFinal(e) { clearTimeout(e._t); $$('.w', e).forEach(function (w) { w.classList.remove('h'); }); }
  function typeHide(e) { clearTimeout(e._t); $$('.w', e).forEach(function (w) { w.classList.add('h'); }); }

  /* ---------------- counters ---------------- */
  function fmtCount(e, v) {
    if (e.dataset.fmt === 'clock') return clock(v);
    var dec = +(e.dataset.dec || 0);
    var s = dec ? v.toFixed(dec) : String(Math.round(v));
    if (e.dataset.sep !== undefined) s = s.replace(/(\d)(?=(\d{3})+$)/g, '$1,');
    return (e.dataset.pre || '') + s + (e.dataset.suf || '');
  }
  function countRun(e) {
    var to = parseFloat(e.dataset.count), from = parseFloat(e.dataset.from || '0'), dur = +(e.dataset.dur || 1200), t0 = null;
    cancelAnimationFrame(e._r);
    function fr(ts) {
      if (t0 === null) t0 = ts;
      var p = Math.min(1, (ts - t0) / dur), q = 1 - Math.pow(1 - p, 3);
      e.textContent = fmtCount(e, from + (to - from) * q);
      if (p < 1) e._r = requestAnimationFrame(fr);
    }
    e._r = requestAnimationFrame(fr);
  }
  function countFinal(e) { cancelAnimationFrame(e._r); e.textContent = fmtCount(e, parseFloat(e.dataset.count)); }
  function countZero(e) { cancelAnimationFrame(e._r); e.textContent = fmtCount(e, parseFloat(e.dataset.from || '0')); }

  function owner(e, scr) { var o = e.closest('[data-b],[data-bo]'); return o && scr.contains(o) ? o : null; }
  function fx(scope, mode) {
    $$('[data-type]', scope).forEach(function (e) { if (mode === 'run') typeRun(e); else if (mode === 'final') typeFinal(e); else typeHide(e); });
    $$('[data-count]', scope).forEach(function (e) { if (mode === 'run') countRun(e); else if (mode === 'final') countFinal(e); else countZero(e); });
  }

  /* ---------------- per-screen demo hooks: DEMO[id] = {enter, leave, beat, final} ---------------- */
  var DEMO = {};
  function fire(m, what, a, b, c) { var d = DEMO[m.id]; if (d && d[what]) { try { d[what](m.el, a, b, c); } catch (err) { if (window.console) console.error(err); } } }

  /* ---------------- beats ---------------- */
  function isOn(e, b) {
    if (e.dataset.bo !== undefined) return b === +e.dataset.bo;
    var on = b >= +e.dataset.b;
    if (on && e.dataset.until !== undefined) on = b < +e.dataset.until;
    return on;
  }
  /* data-cur="n" or "n-m": the element gets class "cur" while the step is in that range (tabs, rings, agenda) */
  function applyCur(scr, b) {
    $$('[data-cur]', scr).forEach(function (e) {
      var r = e.dataset.cur.split('-'), a = +r[0], z = r.length > 1 ? (r[1] === '' ? 1e9 : +r[1]) : a;
      e.classList.toggle('cur', b >= a && b <= z);
    });
  }
  function applyBeats(m, b, instant) {
    var scr = m.el;
    for (var n = 1; n <= m.beats; n++) scr.classList.toggle('at-' + n, b >= n);
    applyCur(scr, b);
    $$('[data-b],[data-bo]', scr).forEach(function (e) {
      var want = isOn(e, b), was = e.classList.contains('on');
      if (want === was) return;
      e.classList.toggle('on', want);
      var mine = $$('[data-type],[data-count]', e).filter(function (x) { return owner(x, scr) === e; });
      if (e.matches('[data-type],[data-count]')) mine.push(e);
      mine.forEach(function (x) {
        var isT = x.dataset.type !== undefined;
        if (!want) { if (isT) typeHide(x); else countZero(x); }
        else if (instant) { if (isT) typeFinal(x); else countFinal(x); }
        else { if (isT) typeRun(x); else countRun(x); }
      });
    });
    $$('.choice[data-reveal]', scr).forEach(function (ch) {
      var r = +ch.dataset.reveal;
      if (b >= r) { $$('.opt', ch).forEach(function (o) { o.classList.add('open'); }); ch.classList.remove('dimothers'); }
      else if (!ch._touched || b < r - 1) { $$('.opt', ch).forEach(function (o) { o.classList.remove('open'); }); ch.classList.remove('dimothers'); ch._touched = 0; }
    });
  }

  /* ---------------- navigation ---------------- */
  var cur = null, beat = 0, t0 = 0, returnTo = null;
  function pathIndex(m) { return PATH.indexOf(m); }
  function show(m, b, instant) {
    if (!m) return;
    if (m !== cur) {
      if (cur) { cur.el.classList.remove('active'); fire(cur, 'leave'); }
      var forward = cur && !instant;
      cur = m; beat = -1;
      $$('[data-type],[data-count]', m.el).forEach(function (x) {
        if (owner(x, m.el)) { if (x.dataset.type !== undefined) typeHide(x); else countZero(x); }
        else if (instant) { if (x.dataset.type !== undefined) typeFinal(x); else countFinal(x); }
        else { if (x.dataset.type !== undefined) typeRun(x); else countRun(x); }
      });
      $$('[data-b],[data-bo]', m.el).forEach(function (e) { e.classList.remove('on'); });
      m.el.classList.add('active');
      fire(m, 'enter', !!forward);
    }
    b = Math.max(0, Math.min(b, m.beats));
    var prev = beat; beat = b;
    applyBeats(m, b, !!instant);
    fire(m, 'beat', b, prev, !!instant);
    chrome(); syncHash(); tellPresenter();
  }
  function next() {
    if (!cur) return;
    if (beat < cur.beats) return show(cur, beat + 1, false);
    var i = pathIndex(cur);
    if (i < 0) { if (returnTo) { var r = returnTo; returnTo = null; show(r.m, r.b, true); } return; }
    if (i < PATH.length - 1) { if (i === 0 && !t0) t0 = Date.now(); show(PATH[i + 1], 0, false); }
  }
  function prev() {
    if (!cur) return;
    if (beat > 0) return show(cur, beat - 1, true);
    var i = pathIndex(cur);
    if (i < 0) { if (returnTo) { var r = returnTo; returnTo = null; show(r.m, r.b, true); } return; }
    if (i > 0) show(PATH[i - 1], PATH[i - 1].beats, true);
  }
  function jump(id, b) {
    var m = byId[id]; if (!m) return;
    if (m.off && cur && !cur.off) returnTo = { m: cur, b: beat };
    if (!t0 && pathIndex(m) > 0) t0 = Date.now();
    show(m, b || 0, true);
  }
  function syncHash() { try { history.replaceState(null, '', '#/' + cur.id + (beat ? '/' + beat : '')); } catch (e) { location.hash = '/' + cur.id + (beat ? '/' + beat : ''); } }
  function fromHash() {
    var p = location.hash.replace(/^#\/?/, '').split('/');
    var m = byId[p[0]];
    return m ? { m: m, b: Math.min(parseInt(p[1] || '0', 10) || 0, m.beats) } : null;
  }

  /* ---------------- journey bar, sub-steps, progress, slide number ---------------- */
  var journey = $('#journey'), substeps = $('#substeps');
  function buildJourney() {
    if (!journey) return;
    journey.innerHTML = '';
    PARTS.forEach(function (p, k) {
      if (k) journey.appendChild(el('span', 'ln'));
      var st = el('button', 'st', '<span class="n">' + (k + 1) + '</span><span>' + p.label + '</span>');
      st.type = 'button'; st.dataset.part = p.id;
      st.addEventListener('click', function () { var f = PATH.filter(function (m) { return m.part === p.id; })[0]; if (f) jump(f.id, 0); });
      journey.appendChild(st);
    });
  }
  function chrome() {
    if (MODE !== 'show') return;
    var pi = -1; PARTS.forEach(function (p, k) { if (p.id === cur.part) pi = k; });
    var inPath = pathIndex(cur);
    root.classList.toggle('bare', cur.el.classList.contains('full') && cur.part === 'open');
    $('#topbar').style.opacity = cur.el.classList.contains('nobar') ? 0 : 1;
    var chap = $('#chapTag');
    if (chap) chap.innerHTML = (pi >= 0 && !cur.el.hasAttribute('data-nochap')) ? '<b>' + pad(pi + 1) + '</b><i></i><span>' + (PART_NAME[cur.part] || '') + '</span>' : '';
    $$('.st', journey).forEach(function (st, k) {
      st.classList.toggle('cur', k === pi);
      st.classList.toggle('done', pi > k || cur.part === 'extra');
      $('.n', st).innerHTML = (pi > k) ? use('check') : String(k + 1);
    });
    $$('.ln', journey).forEach(function (ln, k) { ln.classList.toggle('done', pi > k); });
    var steps = [], seen = {};
    META.forEach(function (m) { if (m.part === cur.part && m.step && !seen[m.step]) { seen[m.step] = 1; steps.push(m); } });
    if (cur.step && steps.length > 1) {
      substeps.innerHTML = '';
      steps.forEach(function (m) {
        var s = el('button', 'ss' + (m.step === cur.step ? ' cur' : m.step < cur.step ? ' done' : ''),
          '<span class="n">' + (m.step < cur.step ? use('check') : m.step) + '</span><span>' + m.stepLabel + '</span>');
        s.type = 'button'; s.style.pointerEvents = 'auto';
        s.addEventListener('click', function () { jump(m.id, 0); });
        substeps.appendChild(s);
      });
      substeps.classList.add('show');
    } else substeps.classList.remove('show');
    var total = 0, done = 0;
    PATH.forEach(function (m, k) { total += m.beats + 1; if (k < inPath) done += m.beats + 1; });
    if (inPath >= 0) done += beat + 1;
    $('#progressFill').style.width = (inPath < 0 ? 100 : (100 * done / total)) + '%';
    $('#navCount').textContent = inPath < 0 ? (S.appendix || '') : (inPath + 1) + ' / ' + PATH.length;
    $$('.hub-item').forEach(function (h) { h.classList.toggle('cur', h.dataset.id === cur.id); });
  }

  /* ---------------- session map ---------------- */
  function buildHub() {
    var g = $('#hubGrid'); if (!g) return; g.innerHTML = '';
    META.forEach(function (m) {
      if (!m.title || m.el.hasAttribute('data-nohub')) return;
      var b = el('button', 'hub-item', '<span class="hp">' + (PART_NAME[m.part] || '') + '</span><span class="ht">' + m.title + '</span>');
      b.type = 'button'; b.dataset.id = m.id;
      b.addEventListener('click', function () { toggle('hub', false); jump(m.id, 0); });
      g.appendChild(b);
    });
  }
  function toggle(id, on) { var o = $('#' + id); if (!o) return; o.hidden = on === undefined ? !o.hidden : !on; }
  function anyOverlay() { return $$('.overlay').some(function (o) { return !o.hidden; }); }

  /* ---------------- keyboard ---------------- */
  function onKey(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var k = e.key;
    if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (k === 'Escape') { if (anyOverlay()) { $$('.overlay').forEach(function (o) { o.hidden = true; }); } else if (returnTo) { var r = returnTo; returnTo = null; show(r.m, r.b, true); } $('#blackout').hidden = true; return; }
    if (anyOverlay()) { if (k === 'h' || k === 'H' || k === 'ا') toggle('hub', false); if (k === '?' || k === '؟') toggle('help', false); return; }
    if (NEXT_KEYS.indexOf(k) >= 0) { e.preventDefault(); next(); return; }
    if (PREV_KEYS.indexOf(k) >= 0) { e.preventDefault(); prev(); return; }
    switch (k) {
      case 'Home': jump(PATH[0].id, 0); break;
      case 'End': jump(PATH[PATH.length - 1].id, 0); break;
      case 'h': case 'H': case 'ا': toggle('hub', true); break;
      case 's': case 'S': case 'س': if (byId.sources) { if (cur.id === 'sources') prev(); else jump('sources', 0); } break;
      case 'p': case 'P': case 'ح': openPresenter(); break;
      case 'f': case 'F': case 'ب': if (doc.fullscreenElement) doc.exitFullscreen(); else if (root.requestFullscreen) root.requestFullscreen(); break;
      case 'b': case 'B': case '.': case 'لا': $('#blackout').hidden = !$('#blackout').hidden; break;
      case '?': case '؟': case '/': toggle('help', true); break;
    }
  }

  /* ---------------- room question (.choice) ---------------- */
  function bindChoices() {
    $$('.choice').forEach(function (ch) {
      $$('.opt', ch).forEach(function (o) {
        o.addEventListener('click', function () {
          var m = cur; if (!m || !m.el.contains(ch)) return;
          var r = +(ch.dataset.reveal || 0);
          if (r && beat >= r) return;
          o.classList.toggle('open'); ch._touched = 1;
          ch.classList.toggle('dimothers', $$('.opt.open', ch).length > 0);
          tellPresenter();
        });
      });
    });
  }

  /* ---------------- workshop widgets: copy prompt, hotspots, in-screen next/back ---------------- */
  function bindWidgets() {
    $$('.prompt').forEach(function (pb) {
      var btn = $('.copy', pb), txt = $('.pr-text', pb); if (!btn || !txt) return;
      if (!btn.textContent.trim()) btn.innerHTML = use('copy') + '<span>' + (S.copy || 'Copy') + '</span>';
      btn.addEventListener('click', function () {
        var t = txt.innerText;
        function done() { btn.classList.add('ok'); var sp = $('span', btn); var was = sp ? sp.textContent : ''; if (sp) sp.textContent = S.copied || 'Copied'; setTimeout(function () { btn.classList.remove('ok'); if (sp) sp.textContent = was; }, 1600); }
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, fallback); else fallback();
        function fallback() { var ta = el('textarea'); ta.value = t; ta.style.cssText = 'position:fixed;opacity:0'; doc.body.appendChild(ta); ta.select(); try { doc.execCommand('copy'); } catch (e) { } ta.remove(); done(); }
      });
    });
    $$('.screen').forEach(function (scr) {
      var hots = $$('.spot', scr), ctr = $('[data-explored]', scr);
      function upd() { if (ctr) ctr.textContent = fmt('explored', { n: $$('.spot.seen', scr).length, m: hots.length }); }
      hots.forEach(function (h) {
        h.addEventListener('click', function (e) { e.stopPropagation(); var was = h.classList.contains('show'); $$('.spot.show', scr).forEach(function (x) { x.classList.remove('show'); }); h.classList.toggle('show', !was); h.classList.add('seen'); upd(); });
      });
      upd();
    });
    $$('[data-act]').forEach(function (b) { b.addEventListener('click', function () { if (b.dataset.act === 'next') next(); else if (b.dataset.act === 'prev') prev(); }); });
    $$('[data-jump]').forEach(function (b) { b.addEventListener('click', function () { jump(b.dataset.jump, +(b.dataset.beat || 0)); }); });
    $$('.illus-tag[data-tool]').forEach(function (t) { if (!t.textContent.trim()) t.innerHTML = use('monitor') + '<span>' + fmt('illustration', { tool: t.dataset.tool }) + '</span>'; });
    $$('.illus-foot').forEach(function (t) { if (!t.textContent.trim()) t.textContent = S.illusFoot || ''; });
  }

  /* ---------------- fit the 1920x1080 stage to any window ---------------- */
  function fit() {
    if (MODE !== 'show') return;
    var s = Math.min(innerWidth / W, innerHeight / H);
    stage.style.transform = 'translate(' + ((innerWidth - W * s) / 2) + 'px,' + ((innerHeight - H * s) / 2) + 'px) scale(' + s + ')';
  }

  /* ---------------- presenter window ---------------- */
  var pw = null, TAG = CFG.tag || 'leadership-slides';
  function openPresenter() {
    var url = location.href.split('#')[0].split('?')[0] + '?presenter=1';
    try { pw = window.open(url, TAG + '_presenter', 'width=1180,height=780'); } catch (e) { pw = null; }
    if (!pw) flash(S.popupBlocked || 'Pop-up blocked');
  }
  function state() { return { tag: TAG, t: 'state', id: cur.id, beat: beat, t0: t0 }; }
  function tellPresenter() { if (pw && !pw.closed) { try { pw.postMessage(state(), '*'); } catch (e) { } } }
  function flash(msg) { var f = el('div', 'flash', msg); stage.appendChild(f); setTimeout(function () { f.remove(); }, 6000); }
  function onMessage(ev) {
    var d = ev.data; if (!d || d.tag !== TAG) return;
    if (MODE === 'show') {
      if (d.t === 'hello') { pw = ev.source; tellPresenter(); }
      else if (d.t === 'cmd') { if (d.c === 'next') next(); else if (d.c === 'prev') prev(); else if (d.c === 'reset') { t0 = Date.now(); tellPresenter(); } }
    } else if (MODE === 'presenter' && d.t === 'state') renderPresenter(d);
  }
  var prState = null;
  function renderPresenter(d) {
    prState = d;
    var m = byId[d.id]; if (!m) return;
    var i = PATH.indexOf(m), nx = d.beat < m.beats ? m : PATH[i + 1];
    $('#prPart').textContent = PART_NAME[m.part] || '';
    $('#prTitle').textContent = m.title || '—';
    $('#prBeat').textContent = m.beats ? fmt('stepOf', { n: d.beat, m: m.beats }) : (S.noBeats || '');
    $('#prNotes').innerHTML = m.notes || '<p class="cut">' + (S.noNotes || '') + '</p>';
    $('#prNext').textContent = d.beat < m.beats ? (S.nextSameScreen || '') : (nx ? nx.title : (S.endOfShow || ''));
    $('#prHint').hidden = true;
    tickPresenter();
  }
  function tickPresenter() {
    if (!prState) return;
    var m = byId[prState.id], pace = $('#prPace');
    var sec = prState.t0 ? (Date.now() - prState.t0) / 1000 : 0;
    $('#prElapsed').textContent = clock(sec);
    if (m && m.planEnd !== undefined) {
      $('#prPlan').textContent = clock(m.planEnd);
      var late = sec - m.planEnd, early = m.planStart - sec;
      pace.className = '';
      if (!prState.t0) pace.textContent = S.notStarted || '';
      else if (late > 30) { pace.textContent = fmt('late', { n: Math.ceil(late / 60) }); pace.className = 'late'; }
      else if (early > 60) { pace.textContent = fmt('early', { n: Math.floor(early / 60) }); pace.className = 'early'; }
      else pace.textContent = S.onTime || '';
    } else { $('#prPlan').textContent = '—'; pace.textContent = '—'; }
  }
  function initPresenter() {
    $('#presenter').hidden = false;
    doc.title = (S.presenterTitle || 'Presenter') + ' · ' + (CFG.title || '');
    function send(c) { if (window.opener && !window.opener.closed) window.opener.postMessage({ tag: TAG, t: 'cmd', c: c }, '*'); }
    $('#prNextBtn').addEventListener('click', function () { send('next'); });
    $('#prPrev').addEventListener('click', function () { send('prev'); });
    $('#prReset').addEventListener('click', function () { send('reset'); });
    doc.addEventListener('keydown', function (e) {
      if (NEXT_KEYS.indexOf(e.key) >= 0) { e.preventDefault(); send('next'); }
      else if (PREV_KEYS.indexOf(e.key) >= 0) { e.preventDefault(); send('prev'); }
    });
    window.addEventListener('message', onMessage);
    if (window.opener) window.opener.postMessage({ tag: TAG, t: 'hello' }, '*');
    else { $('#prTitle').textContent = S.openFromShow || ''; $('#prNotes').innerHTML = '<p>' + (S.openFromShowHint || '') + '</p>'; }
    setInterval(tickPresenter, 500);
  }

  /* ---------------- print mode: every screen in its final state, one page each ---------------- */
  function initPrint() {
    var logos = $('.topbar .logos');
    META.forEach(function (m) {
      prepType(m.el);
      $$('[data-b],[data-bo]', m.el).forEach(function (e) { e.classList.add('on'); });
      for (var n = 1; n <= m.beats; n++) m.el.classList.add('at-' + n);
      applyCur(m.el, m.beats);
      fx(m.el, 'final');
      $$('.choice .opt', m.el).forEach(function (o) { o.classList.add('open'); });
      var h = el('div', 'p-head', '<span>' + (PART_NAME[m.part] || '') + (m.stepLabel ? ' · ' + m.stepLabel : '') + '</span>');
      if (logos) h.appendChild(logos.cloneNode(true));
      m.el.insertBefore(h, m.el.firstChild);
      m.el.classList.add('active');
      fire(m, 'final');
    });
  }

  /* ---------------- run sheet (A4) ---------------- */
  function initSheet() {
    var sh = $('#sheet'); sh.hidden = false;
    doc.title = (S.sheetTitle || 'Run sheet') + ' · ' + (CFG.title || '');
    var total = PATH.reduce(function (a, m) { return a + m.min; }, 0);
    var h = '<h1>' + (S.sheetTitle || '') + ': ' + (CFG.title || '') + '</h1>' +
      '<div class="sh-sub">' + fmt('sheetSub', { min: Math.round(total * 10) / 10, total: CFG.minutes || Math.ceil(total) }) + '</div>' +
      '<table><thead><tr><th>' + S.thStart + '</th><th>' + S.thScreen + '</th><th>' + S.thClicks + '</th><th>' + S.thNotes + '</th></tr></thead><tbody>';
    var lastPart = '';
    PATH.forEach(function (m) {
      if (m.part !== lastPart) { lastPart = m.part; h += '<tr class="part"><td colspan="4">' + (PART_NAME[m.part] || '') + '</td></tr>'; }
      h += '<tr><td class="t">' + clock(m.planStart) + '</td><td class="t">' + m.title + '</td><td>' + m.beats + '</td><td>' + (m.notes || '') + '</td></tr>';
    });
    var nk = RTL ? S.arrowLeftName : S.arrowRightName, pk = RTL ? S.arrowRightName : S.arrowLeftName;
    h += '</tbody></table><div class="sh-keys">' + fmt('sheetKeys', { next: nk, prev: pk }) + '</div>';
    var src = byId.sources ? $('template.links', byId.sources.el) : null;
    if (src) h += '<h2>' + (S.sourceLinks || '') + '</h2><div class="sh-links">' + src.innerHTML + '</div>';
    sh.innerHTML = h;
  }

  /* ---------------- orb: a rotating sphere of dots in the theme's --orb colours ---------------- */
  function orbColors() {
    var v = cssVar('--orb');
    var c = v ? v.split(',').map(function (x) { return x.trim(); }).filter(Boolean) : [];
    return c.length ? c : ['#66ccff', '#2b33d6', '#33cc99', '#fdbd4d'];
  }
  function hexA(hex, a) {
    var h = hex.replace('#', ''); if (h.length === 3) h = h.replace(/./g, '$&$&');
    var n = parseInt(h, 16); if (isNaN(n)) return 'rgba(255,255,255,' + a + ')';
    return 'rgba(' + (n >> 16 & 255) + ',' + (n >> 8 & 255) + ',' + (n & 255) + ',' + a + ')';
  }
  function makeOrb(cv, css, N, speed, glow) {
    var dpr = Math.min(2, window.devicePixelRatio || 1), S2 = css * dpr; cv.width = cv.height = S2;
    var cols = orbColors(), pts = [];
    for (var i = 0; i < N; i++) {
      var y = 1 - 2 * (i + 0.5) / N, r = Math.sqrt(1 - y * y), th = i * 2.399963;
      pts.push({ x: Math.cos(th) * r, y: y, z: Math.sin(th) * r, c: cols[Math.floor(((th % 6.2832) / 6.2832) * cols.length) % cols.length], k: i % 7 });
    }
    var ctx = cv.getContext('2d'), c = S2 / 2, R = S2 * (glow ? 0.37 : 0.43), tilt = 0.42, ct = Math.cos(tilt), st = Math.sin(tilt);
    return function draw(t) {
      ctx.clearRect(0, 0, S2, S2);
      if (glow) {
        var g = ctx.createRadialGradient(c, c, R * 0.1, c, c, R * 1.35);
        g.addColorStop(0, hexA(cols[0], 0.2)); g.addColorStop(0.6, hexA(cols[1 % cols.length], 0.1)); g.addColorStop(1, hexA(cols[1 % cols.length], 0));
        ctx.fillStyle = g; ctx.fillRect(0, 0, S2, S2);
      }
      var a = t * speed, ca = Math.cos(a), sa = Math.sin(a);
      for (var k = 0; k < pts.length; k++) {
        var p = pts[k], x = p.x * ca + p.z * sa, z = -p.x * sa + p.z * ca;
        var y2 = p.y * ct - z * st, d = (p.y * st + z * ct + 1) / 2;
        var wave = glow ? 1 + 0.045 * Math.sin(t * 0.0012 + p.y * 5 + p.k) : 1;
        ctx.globalAlpha = 0.16 + 0.84 * d * d;
        ctx.fillStyle = p.c;
        ctx.beginPath(); ctx.arc(c + x * R * wave, c + y2 * R * wave, glow ? (S2 / 820) * (0.9 + 3.0 * d) : S2 * (0.011 + 0.03 * d), 0, 6.2832); ctx.fill();
      }
      ctx.globalAlpha = 1;
    };
  }
  /* ---------------- mosaic: a hexagon of glowing triangles in the --orb colours (canvas.mosaic) ---------------- */
  function makeMosaic(cv, css, seed) {
    var dpr = Math.min(2, window.devicePixelRatio || 1), S2 = css * dpr; cv.width = cv.height = S2;
    var cols = orbColors(), ctx = cv.getContext('2d'), c = S2 / 2, R = S2 * 0.42, n = +(cv.dataset.n || 7), tris = [];
    var rnd = (function (s) { return function () { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; })(seed * 7919 + 13);
    var h = R / n, w = h * 2 / Math.sqrt(3);
    for (var row = -n; row < n; row++) {
      for (var col = -2 * n; col <= 2 * n; col++) {
        var up = ((row + col) % 2 + 2) % 2 === 0;
        var x0 = c + col * w / 2, y0 = c + row * h, cx = x0, cy = y0 + h / 2;
        var dx = cx - c, dy = cy - c, ang = Math.atan2(dy, dx), dist = Math.sqrt(dx * dx + dy * dy);
        var hexR = R * Math.cos(Math.PI / 6) / Math.cos(((ang % (Math.PI / 3)) + Math.PI / 3) % (Math.PI / 3) - Math.PI / 6);
        if (dist > hexR * 0.98) continue;
        var keep = rnd(); if (keep < 0.14) continue;
        var ci = Math.floor((((ang + Math.PI) / (2 * Math.PI)) * cols.length + seed) % cols.length);
        tris.push({ up: up, x: x0, y: y0, c: cols[ci], c2: cols[(ci + 1) % cols.length], d: dist / R, p: rnd() * 6.28, s: 0.82 + rnd() * 0.12 });
      }
    }
    return function draw(t) {
      ctx.clearRect(0, 0, S2, S2);
      var g = ctx.createRadialGradient(c, c, R * 0.05, c, c, R * 1.25);
      g.addColorStop(0, hexA(cols[0], 0.22)); g.addColorStop(1, hexA(cols[0], 0));
      ctx.fillStyle = g; ctx.fillRect(0, 0, S2, S2);
      for (var k = 0; k < tris.length; k++) {
        var q = tris[k], a = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 0.0011 + q.p + q.d * 3)) * (1 - 0.45 * q.d);
        var s = q.s, mx = q.x, my = q.y + h / 2;
        var p1, p2, p3;
        if (q.up) { p1 = [mx, my - h / 2 * s]; p2 = [mx - w / 2 * s, my + h / 2 * s]; p3 = [mx + w / 2 * s, my + h / 2 * s]; }
        else { p1 = [mx, my + h / 2 * s]; p2 = [mx - w / 2 * s, my - h / 2 * s]; p3 = [mx + w / 2 * s, my - h / 2 * s]; }
        var lg = ctx.createLinearGradient(p2[0], p2[1], p3[0], p1[1]);
        lg.addColorStop(0, hexA(q.c, a)); lg.addColorStop(1, hexA(q.c2, a * 0.75));
        ctx.fillStyle = lg;
        ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.lineTo(p3[0], p3[1]); ctx.closePath(); ctx.fill();
      }
    };
  }
  var orbs = [];
  function orbsInit() {
    $$('canvas.mosaic').forEach(function (cv, i) {
      var size = +(cv.dataset.size || cv.getAttribute('width') / 2 || 300);
      orbs.push({ cv: cv, draw: makeMosaic(cv, size, +(cv.dataset.seed || i + 1)) });
    });
    if (CFG.orb === false) { root.classList.add('no-orb'); }
    else {
    var hero = $('#heroCanvas');
    if (hero) orbs.push({ cv: hero, draw: makeOrb(hero, 820, 1500, 0.00016, true), hero: true });
    $$('#markOrb, canvas.orb').forEach(function (cv) {
      var size = +(cv.dataset.size || cv.getAttribute('width') / 2 || 44);
      orbs.push({ cv: cv, draw: makeOrb(cv, size, size > 120 ? 600 : 170, 0.00045, size > 120) });
    });
    }
    if (MODE === 'print') { orbs.forEach(function (o) { o.draw(9000); }); return; }
    var last = -100;
    (function loop(ts) {
      requestAnimationFrame(loop);
      if (ts - last < 40) return; last = ts;
      orbs.forEach(function (o) {
        var scr = o.cv.closest('.screen');
        if (scr && !scr.classList.contains('active')) return;
        o.draw(ts);
      });
    })(0);
  }

  /*{{DEMOS}}*/

  /* ---------------- start ---------------- */
  window.addEventListener('message', MODE === 'presenter' ? function () { } : onMessage);
  if (MODE === 'presenter') { initPresenter(); return; }
  if (MODE === 'sheet') { initSheet(); return; }
  if (MODE === 'print') { initPrint(); orbsInit(); return; }

  META.forEach(function (m) { prepType(m.el); if (m.step) m.el.classList.add('sub'); });
  buildJourney(); buildHub(); bindChoices(); bindWidgets(); fit(); orbsInit();
  window.addEventListener('resize', fit);
  doc.addEventListener('keydown', onKey);
  doc.addEventListener('click', function (e) { if (!e.target.closest('.spot')) $$('.spot.show').forEach(function (x) { x.classList.remove('show'); }); });
  $$('[data-close]').forEach(function (b) { b.addEventListener('click', function () { b.closest('.overlay').hidden = true; }); });
  var start = fromHash();
  if (start) show(start.m, start.b, true); else show(PATH[0], 0, true);
  window.__show = {
    next: next, prev: prev, jump: jump, meta: META, path: PATH, rtl: RTL, nextKey: NEXT_KEYS[0], prevKey: PREV_KEYS[0],
    cur: function () { return { id: cur.id, beat: beat }; }
  };
})();
