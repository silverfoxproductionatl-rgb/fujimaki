/* Common card + navigation logic (shared by every page, JA and EN) */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;
  var EN = root.lang === 'en';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DUR = reduce ? 0 : 360;

  /* ---------- nav ---------- */
  var nav = doc.querySelector('.nav');
  var burger = doc.querySelector('.burger');
  if (burger) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    doc.querySelectorAll('.drawer a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); });
    });
  }
  /* keep the real nav height in a CSS var so nothing hides under it */
  function syncNav() {
    if (!nav) return;
    var h = nav.getBoundingClientRect().height;
    if (h) root.style.setProperty('--nav-real', h + 'px');
  }
  syncNav(); window.addEventListener('resize', syncNav);

  /* ---------- reveal ---------- */
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -6% 0px' });
    doc.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  } else {
    doc.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); });
  }


  /* ---------- official photos: any file placed in assets/img/photos/ is shown automatically ---------- */
  (function photos() {
    var slots = doc.querySelectorAll('[data-photo]');
    if (!slots.length) return;
    var repo = (doc.querySelector('meta[name="photo-repo"]') || {}).content;
    var css = doc.querySelector('link[href*="assets/css/style.css"]');
    var base = css ? css.getAttribute('href').split('assets/css/')[0] : '/';
    function apply(map) {
      slots.forEach(function (el) {
        var f = map[el.getAttribute('data-photo')];
        if (!f || el.classList.contains('has-photo')) return;
        var im = doc.createElement('img');
        im.className = 'photo'; im.decoding = 'async'; im.draggable = false;
        if (el.classList.contains('hero-media')) { im.fetchPriority = 'high'; } else { im.loading = 'lazy'; }
        var card = el.closest('.card');
        im.alt = card ? (card.getAttribute('aria-label') || '') : (EN ? 'Ryota Fujimaki' : '藤巻亮太');
        im.src = base + 'assets/img/photos/' + f;
        im.onload = function () { el.classList.add('has-photo'); };
        el.insertBefore(im, el.firstChild);
      });
    }
    function fromList(names) {
      var map = {};
      names.forEach(function (n) {
        var m = /^(.+)\.(jpe?g|png|webp|avif)$/i.exec(n);
        if (m && !map[m[1]]) map[m[1]] = n;
      });
      apply(map);
    }
    var cacheKey = 'fr-photos';
    try { var c = JSON.parse(sessionStorage.getItem(cacheKey) || 'null'); if (c && Date.now() - c.t < 120000) { fromList(c.n); return; } } catch (_) {}
    if (!repo || !window.fetch) return;
    fetch('https://api.github.com/repos/' + repo + '/contents/assets/img/photos?ref=main', { headers: { Accept: 'application/vnd.github+json' } })
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (list) {
        var names = (list || []).filter(function (x) { return x.type === 'file'; }).map(function (x) { return x.name; });
        try { sessionStorage.setItem(cacheKey, JSON.stringify({ t: Date.now(), n: names })); } catch (_) {}
        fromList(names);
      })['catch'](function () {});
  })();

  /* ---------- cards ---------- */
  var groups = {};
  doc.querySelectorAll('[data-group]').forEach(function (g) {
    var name = g.getAttribute('data-group');
    var cards = Array.prototype.slice.call(g.querySelectorAll('.card'));
    groups[name] = { el: g, cards: cards };
    cards.forEach(function (c, i) {
      c.addEventListener('click', function (e) {
        if (e.target.closest('a')) return;
        open(name, i, c);
      });
      c.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(name, i, c); }
      });
      c.querySelectorAll('img').forEach(function (im) { im.draggable = false; });
    });
  });
  if (!Object.keys(groups).length) return;

  var L = EN ? { close: 'Close', prev: 'Previous', next: 'Next' } : { close: '閉じる', prev: '前へ', next: '次へ' };
  var X_SVG = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2L14 14M14 2L2 14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';

  var mdl = doc.createElement('div');
  mdl.className = 'mdl';
  mdl.setAttribute('role', 'dialog');
  mdl.setAttribute('aria-modal', 'true');
  mdl.setAttribute('aria-hidden', 'true');
  mdl.innerHTML = '<div class="mdl-bg"></div><div class="mdl-stage">' +
    '<button class="arrow prev" type="button" aria-label="' + L.prev + '">&#8249;</button>' +
    '<button class="arrow next" type="button" aria-label="' + L.next + '">&#8250;</button>' +
    '<div class="count" aria-live="polite"></div></div>';
  doc.body.appendChild(mdl);
  var stage = mdl.querySelector('.mdl-stage');
  var bg = mdl.querySelector('.mdl-bg');
  var btnPrev = mdl.querySelector('.prev'), btnNext = mdl.querySelector('.next');
  var countEl = mdl.querySelector('.count');

  var state = { group: null, idx: 0, panel: null, origin: null, busy: false, scrollY: 0 };

  function build(card) {
    var p = doc.createElement('div');
    p.className = 'panel';
    var vis = card.querySelector('.cv');
    var detail = card.querySelector('.card-detail');
    var id = 'mt-' + Math.random().toString(36).slice(2, 8);
    var visHTML = vis ? vis.innerHTML : '';
    p.innerHTML =
      (vis ? '<div class="pvis"><span class="grab-hint" aria-hidden="true"></span>' + visHTML +
        '<button class="x" type="button" aria-label="' + L.close + '">' + X_SVG + '</button></div>' : '') +
      '<div class="pbody">' + (vis ? '' : '<button class="x" type="button" aria-label="' + L.close + '">' + X_SVG + '</button>') +
      (detail ? detail.innerHTML : '') + '</div>';
    var h = p.querySelector('.pbody h2');
    if (h) { h.id = id; }
    p.setAttribute('aria-labelledby', id);
    p.querySelectorAll('img').forEach(function (im) { im.draggable = false; });
    p.querySelectorAll('a[href^="http"]').forEach(function (a) { a.target = '_blank'; a.rel = 'noopener'; });
    p.querySelector('.x').addEventListener('click', function (e) { e.stopPropagation(); close(); });
    bindBodyTouch(p);
    return p;
  }

  function setSize(g) {
    var el = groups[g].el;
    stage.style.setProperty('--mw', (el.getAttribute('data-mw') || 560) + 'px');
    stage.style.setProperty('--mh', (el.getAttribute('data-mh') || 700) + 'px');
    stage.style.setProperty('--par', el.getAttribute('data-par') || '16/9');
  }

  function updateUI() {
    var n = groups[state.group].cards.length;
    var multi = n > 1;
    btnPrev.hidden = !multi || state.idx === 0;
    btnNext.hidden = !multi || state.idx === n - 1;
    countEl.textContent = multi ? (state.idx + 1) + ' / ' + n : '';
    mdl.setAttribute('aria-labelledby', (state.panel.getAttribute('aria-labelledby')) || '');
  }

  function lock() {
    state.scrollY = window.scrollY || window.pageYOffset;
    var sbw = window.innerWidth - root.clientWidth;
    doc.body.style.position = 'fixed';
    doc.body.style.top = (-state.scrollY) + 'px';
    doc.body.style.left = '0'; doc.body.style.right = '0';
    if (sbw > 0) doc.body.style.paddingRight = sbw + 'px';
    root.classList.add('locked');
  }
  function unlock() {
    doc.body.style.position = ''; doc.body.style.top = ''; doc.body.style.left = ''; doc.body.style.right = ''; doc.body.style.paddingRight = '';
    root.classList.remove('locked');
    var prev = root.style.scrollBehavior; root.style.scrollBehavior = 'auto';
    window.scrollTo(0, state.scrollY);
    root.style.scrollBehavior = prev;
  }

  function anim(el, from, to, dur, done) {
    if (!dur || !el.animate) { Object.assign(el.style, to); done && done(); return; }
    var a = el.animate([from, to], { duration: dur, easing: 'cubic-bezier(.22,.8,.24,1)', fill: 'forwards' });
    a.onfinish = function () { Object.assign(el.style, to); a.cancel(); done && done(); };
  }

  function open(g, i, card) {
    if (state.panel) return;
    state.group = g; state.idx = i; state.origin = card;
    setSize(g);
    lock();
    mdl.classList.add('on');
    mdl.setAttribute('aria-hidden', 'false');
    var p = build(card);
    stage.appendChild(p);
    state.panel = p;
    updateUI();
    /* rise from the card's position */
    var r = card.getBoundingClientRect(), s = stage.getBoundingClientRect();
    var dx = (r.left + r.width / 2) - (s.left + s.width / 2);
    var dy = (r.top + r.height / 2) - (s.top + s.height / 2);
    var sc = Math.max(0.25, Math.min(r.width / s.width, 1));
    anim(p, { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(' + sc + ')', opacity: 0.2 },
      { transform: 'none', opacity: 1 }, reduce ? 0 : 420);
    setTimeout(function () { var x = p.querySelector('.x'); x && x.focus({ preventScroll: true }); }, 30);
  }

  function close() {
    if (!state.panel || state.busy) return;
    state.busy = true;
    var p = state.panel, card = state.origin;
    var cur = getComputedStyle(p).transform;
    mdl.classList.remove('on');
    anim(p, { transform: cur === 'none' ? 'none' : cur, opacity: 1 },
      { transform: 'translateY(24px) scale(.96)', opacity: 0 }, reduce ? 0 : 260, function () {
        p.remove(); state.panel = null; state.busy = false;
        mdl.setAttribute('aria-hidden', 'true');
        unlock();
        var cards = groups[state.group].cards;
        var back = cards[state.idx] || card;
        back && back.focus({ preventScroll: true });
      });
  }

  function go(dir) {
    if (!state.panel || state.busy) return;
    var cards = groups[state.group].cards;
    var ni = state.idx + dir;
    if (ni < 0 || ni >= cards.length) { snapBack(); return; }
    state.busy = true;
    var oldP = state.panel;
    var w = stage.getBoundingClientRect().width + 40;
    var cur = getComputedStyle(oldP).transform;
    anim(oldP, { transform: cur === 'none' ? 'none' : cur, opacity: 1 },
      { transform: 'translateX(' + (-dir * w) + 'px)', opacity: 0.3 }, DUR, function () { oldP.remove(); });
    var np = build(cards[ni]);
    stage.appendChild(np);
    state.panel = np; state.idx = ni;
    updateUI();
    anim(np, { transform: 'translateX(' + (dir * w) + 'px)', opacity: 0.3 }, { transform: 'none', opacity: 1 }, DUR, function () {
      state.busy = false;
      var x = np.querySelector('.x'); x && x.focus({ preventScroll: true });
    });
  }

  function snapBack() {
    var p = state.panel; if (!p) return;
    p.classList.remove('dragging');
    var cur = getComputedStyle(p).transform;
    anim(p, { transform: cur === 'none' ? 'none' : cur }, { transform: 'none', opacity: 1 }, reduce ? 0 : 240);
  }

  btnPrev.addEventListener('click', function (e) { e.stopPropagation(); go(-1); });
  btnNext.addEventListener('click', function (e) { e.stopPropagation(); go(1); });
  bg.addEventListener('click', close);
  mdl.addEventListener('click', function (e) { if (e.target === mdl) close(); });

  /* ---------- pointer drag: touch swipe + mouse drag ---------- */
  var drag = null, suppressClick = false;
  var INTERACTIVE = 'a,button,input,select,textarea,label,summary,[contenteditable]';

  stage.addEventListener('pointerdown', function (e) {
    if (!state.panel || state.busy) return;
    if (e.button !== 0) return;
    if (e.target.closest(INTERACTIVE)) return;
    if (!e.target.closest('.panel')) return;
    drag = {
      id: e.pointerId, x: e.clientX, y: e.clientY, t: Date.now(), axis: null,
      inVis: !!e.target.closest('.pvis'), mouse: e.pointerType === 'mouse', dx: 0, dy: 0
    };
  });
  window.addEventListener('pointermove', function (e) {
    if (!drag || e.pointerId !== drag.id || !state.panel) return;
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.axis) {
      if (Math.abs(dx) < 8 && Math.abs(dy) < 8) return;
      if (Math.abs(dx) > Math.abs(dy)) drag.axis = 'x';
      else if (dy > 0 && (drag.inVis || drag.mouse && drag.inVis)) drag.axis = 'y';
      else { drag = null; return; }
      state.panel.classList.add('dragging');
      if (window.getSelection) { var s = window.getSelection(); s && s.removeAllRanges(); }
      try { stage.setPointerCapture(e.pointerId); } catch (_) {}
    }
    drag.dx = dx; drag.dy = dy;
    if (drag.axis === 'x') {
      var n = groups[state.group].cards.length;
      var edge = (state.idx === 0 && dx > 0) || (state.idx === n - 1 && dx < 0) || n < 2;
      var tx = edge ? dx * 0.25 : dx;
      state.panel.style.transform = 'translateX(' + tx + 'px) rotate(' + (tx / 60) + 'deg)';
    } else {
      var ty = Math.max(0, dy);
      state.panel.style.transform = 'translateY(' + ty + 'px) scale(' + (1 - Math.min(ty / 1600, 0.08)) + ')';
      bg.style.opacity = String(1 - Math.min(ty / 500, 0.6));
    }
    e.preventDefault();
  }, { passive: false });
  function endDrag(e) {
    if (!drag || (e && e.pointerId !== drag.id)) return;
    var d = drag; drag = null;
    if (!d.axis || !state.panel) return;
    suppressClick = true; setTimeout(function () { suppressClick = false; }, 60);
    var dt = Math.max(1, Date.now() - d.t);
    var w = stage.getBoundingClientRect().width;
    state.panel.classList.remove('dragging');
    if (d.axis === 'x') {
      var v = Math.abs(d.dx) / dt;
      if (Math.abs(d.dx) > Math.min(110, w * 0.22) || (v > 0.5 && Math.abs(d.dx) > 30)) go(d.dx < 0 ? 1 : -1);
      else snapBack();
    } else {
      bg.style.opacity = '';
      if (d.dy > 110 || (d.dy / dt > 0.6 && d.dy > 40)) close(); else snapBack();
    }
  }
  window.addEventListener('pointerup', endDrag);
  window.addEventListener('pointercancel', function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    if (drag.axis) endDrag(e); else drag = null;
  });
  stage.addEventListener('click', function (e) { if (suppressClick) { e.stopPropagation(); e.preventDefault(); } }, true);
  stage.addEventListener('dragstart', function (e) { e.preventDefault(); });

  /* swipe down from the top of the scrolling text area (touch) */
  function bindBodyTouch(p) {
    var body = p.querySelector('.pbody'); if (!body) return;
    var t = null;
    body.addEventListener('touchstart', function (e) {
      if (e.touches.length !== 1) { t = null; return; }
      t = { x: e.touches[0].clientX, y: e.touches[0].clientY, top: body.scrollTop <= 0, on: false, s: Date.now() };
    }, { passive: true });
    body.addEventListener('touchmove', function (e) {
      if (!t || !t.top) return;
      var dx = e.touches[0].clientX - t.x, dy = e.touches[0].clientY - t.y;
      if (!t.on) {
        if (dy > 10 && dy > Math.abs(dx) * 1.3 && body.scrollTop <= 0) t.on = true; else if (Math.abs(dx) > 10 || dy < -6) { t = null; return; } else return;
      }
      e.preventDefault();
      t.dy = dy;
      p.style.transform = 'translateY(' + dy + 'px) scale(' + (1 - Math.min(dy / 1600, 0.08)) + ')';
      bg.style.opacity = String(1 - Math.min(dy / 500, 0.6));
    }, { passive: false });
    body.addEventListener('touchend', function () {
      if (!t || !t.on) { t = null; return; }
      var dy = t.dy || 0, dt = Math.max(1, Date.now() - t.s); t = null;
      bg.style.opacity = '';
      if (dy > 110 || (dy / dt > 0.6 && dy > 40)) close(); else snapBack();
    });
  }

  /* trackpad horizontal gesture */
  var wheelAcc = 0, wheelLock = 0;
  stage.addEventListener('wheel', function (e) {
    if (!state.panel) return;
    if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
    e.preventDefault();
    if (Date.now() < wheelLock) return;
    wheelAcc += e.deltaX;
    if (Math.abs(wheelAcc) > 70) { go(wheelAcc > 0 ? 1 : -1); wheelAcc = 0; wheelLock = Date.now() + 650; }
    clearTimeout(stage._wt); stage._wt = setTimeout(function () { wheelAcc = 0; }, 180);
  }, { passive: false });

  /* keyboard */
  doc.addEventListener('keydown', function (e) {
    if (!state.panel) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    else if (e.key === 'Tab') {
      var f = Array.prototype.filter.call(mdl.querySelectorAll('a[href],button:not([hidden]),[tabindex]:not([tabindex="-1"])'), function (el) { return el.offsetParent !== null; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && doc.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
})();
