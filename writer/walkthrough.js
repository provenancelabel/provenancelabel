/* PL Writer walkthrough: an illustrated tour, one scene per step.
 *
 * Each scene is an inline SVG in writer/index.html. The script below gives
 * each one a short timeline: the cursor moves and clicks, text is typed,
 * and parts fade in. Elements are found by data-k inside their own scene.
 *
 * Behavior:
 *  - Plays through the scenes once, when the walkthrough is scrolled into view.
 *  - Clicking a step plays that step and stops there (no auto-advance).
 *  - Pauses while scrolled out of view, and resumes when it's back.
 *  - With reduced motion, nothing moves on its own: each step shows its
 *    finished frame, and Play is still there for anyone who wants it.
 */
(function () {
  'use strict';
  var root = document.getElementById('walk');
  if (!root) return;

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var scenes = [].slice.call(root.querySelectorAll('.walk-scene'));
  var tabs = [].slice.call(root.querySelectorAll('.walk-tab'));
  var copies = [].slice.call(root.querySelectorAll('.walk-copy'));
  var playBtn = root.querySelector('.walk-play');
  var nextBtn = root.querySelector('.walk-next');

  // Keep a pristine copy of each scene, so it can be reset before each play.
  scenes.forEach(function (s) { s._tpl = s.cloneNode(true); });

  function wordCount(s) { s = s.trim(); return s ? s.split(/\s+/).length : 0; }

  // ── Scene scripts (times in ms) ──────────────────────────────────────────
  var SCRIPTS = [
    // 1 · Assign: the professor makes an assignment and copies its link.
    function (a) {
      a.start(640, 700);
      a.move(300, 240, 217, 700); a.click(1000);
      a.type(1100, 'title', 'Essay 2: Memory and evidence', 1300);
      a.move(2600, 240, 300, 500); a.click(3100);
      a.type(3200, 'ins1', '1,200–1,500 words. Use at least two quoted sources.', 1500);
      a.type(4800, 'ins2', 'You may use AI to talk through ideas.', 1000);
      a.move(6000, 240, 411, 500); a.click(6500);
      a.type(6600, 'due', 'Oct 20, 11:59 PM', 600);
      a.move(7400, 305, 474, 600); a.click(8000);
      a.on(8200, 'result');
      a.move(8900, 950, 595, 800); a.click(9700);
      a.text(9750, 'copy', 'COPIED ✓');
      a.on(10000, 'call');
      a.dur(13000);
    },

    // 2 · Write: the student types, and the totals keep count.
    function (a) {
      var L1 = 'My grandmother kept the flood line penciled on the kitchen';
      var L2 = 'doorframe, a record no one had asked her to keep.';
      function count() {
        var n = 214 + wordCount(a.q('l1').textContent) + wordCount(a.q('l2').textContent);
        a.q('total').textContent = n;
        a.q('typed').textContent = n;
      }
      a.start(640, 700);
      a.move(300, 200, 490, 700); a.click(1000);
      a.on(1050, 'caret');
      a.cls(1200, 'cur', 'gone');
      a.type(1300, 'l1', L1, 3000, { caret: 'caret', each: count });
      a.type(4500, 'l2', L2, 2700, { caret: 'caret', each: count });
      a.on(7600, 'call');
      a.dur(11000);
    },

    // 3 · Paste: PL Writer asks where it came from; the student says Quoted.
    function (a) {
      a.start(700, 700);
      a.move(300, 196, 562, 600); a.click(900);
      a.on(1000, 'caret');
      a.off(1300, 'caret');
      a.on(1300, 'hi'); a.on(1300, 'ptext');
      a.text(1300, 'total', '244'); a.text(1300, 'pasted', '1');
      a.on(1600, 'pop');
      a.move(1900, 426, 651, 800); a.click(2900);
      a.cls(2900, 'q', 'on');
      a.off(3400, 'pop'); a.off(3400, 'hi'); a.on(3400, 'qtag');
      a.text(3400, 'src', ' (quoted)');
      a.cls(3600, 'cur', 'gone');
      a.on(3900, 'call');
      a.dur(8500);
    },

    // 4 · AI: the student's own AI sends a line; it waits; Insert labels it AI.
    function (a) {
      a.start(700, 720);
      a.on(300, 'chat');
      a.type(1000, 'ai1', 'The river forgets its banks each spring;', 1300);
      a.type(2400, 'ai2', 'the doorframe never did.', 800);
      a.move(3400, 215, 571, 700); a.click(4200);
      a.text(4250, 'send', 'SENT TO PL WRITER \u2713');
      a.off(5000, 'chat'); a.off(5300, 'idle'); a.on(5400, 'card');
      a.on(5900, 'n1');
      a.move(7000, 942, 289, 800); a.click(7900);
      a.text(7950, 'ins', 'INSERTED \u2713');
      a.off(8000, 'n1');
      a.on(8000, 'aihi'); a.on(8000, 'aitext'); a.on(8000, 'aitag');
      a.text(8000, 'ai', '11'); a.text(8000, 'total', '255');
      a.cls(8400, 'cur', 'gone');
      a.on(8600, 'n2');
      a.dur(13500);
    },

    // 5 · Label: Turn in first shows what the label will read.
    function (a) {
      a.start(600, 700);
      a.move(300, 1116, 72, 900); a.click(1300);
      a.on(1450, 'dim'); a.on(1500, 'dlg');
      a.on(2200, 'bar'); a.on(2400, 'split');
      a.on(3600, 'call');
      a.move(4400, 419, 459, 800);
      a.dur(9000);
    },

    // 6 · Turn in: confirm, see the label, and the top bar says Turned in.
    function (a) {
      a.start(419, 459);
      a.click(700);
      a.off(900, 'ask'); a.on(1000, 'done');
      a.move(4200, 586, 503, 600); a.click(4900);
      a.off(5100, 'dlg'); a.off(5100, 'dim'); a.off(5100, 'topa');
      a.on(5300, 'topb'); a.text(5300, 'tbtn', 'TURN IN AGAIN');
      a.cls(5500, 'cur', 'gone');
      a.on(5900, 'call');
      a.dur(11000);
    },

    // 7 · Read: the professor opens a paper; its label is checked, then Verified.
    function (a) {
      a.start(640, 700);
      a.move(300, 985, 285, 900); a.click(1300);
      a.off(1500, 'list'); a.on(1800, 'reader'); a.on(1800, 'chk');
      a.cls(1900, 'cur', 'gone');
      a.off(3200, 'chk'); a.on(3300, 'ver');
      a.on(3900, 'call');
      a.dur(10000);
    }
  ];

  // Size each note's dark card to fit its text.
  function sizeNotes(svg) {
    [].forEach.call(svg.querySelectorAll('.note'), function (n) {
      var b = n.querySelector('.note-text').getBBox();
      var card = n.querySelector('.note-card'), bar = n.querySelector('.note-bar');
      var x = b.x - 18, y = b.y - 12, w = b.width + 36, h = b.height + 24;
      card.setAttribute('x', x); card.setAttribute('y', y); card.setAttribute('width', w); card.setAttribute('height', h);
      bar.setAttribute('x', x); bar.setAttribute('y', y); bar.setAttribute('width', 4); bar.setAttribute('height', h);
    });
  }

  // ── Timeline builder ─────────────────────────────────────────────────────
  function build(svg) {
    var ev = [], dur = 0;
    function q(k) { return svg.querySelector('[data-k="' + k + '"]'); }
    function at(t, f) { ev.push({ t: t, f: f }); }
    function place(x, y, ms) {
      var c = q('cur');
      svg._x = x; svg._y = y;
      c.style.transition = ms
        ? 'transform ' + ms + 'ms cubic-bezier(.45,0,.25,1), opacity .3s'
        : 'opacity .3s';
      c.style.transform = 'translate(' + x + 'px,' + y + 'px)';
    }
    function caretTo(el, c) {
      c.setAttribute('x', +el.getAttribute('x') + el.getComputedTextLength() + 2);
      c.setAttribute('y', +el.getAttribute('y') - 17);
    }
    var a = {
      q: q,
      start: function (x, y) { at(0, function () { place(x, y, 0); }); },
      move: function (t, x, y, ms) { at(t, function (instant) { place(x, y, instant ? 0 : ms); }); },
      click: function (t) {
        at(t, function (instant) {
          if (instant) return;
          var r = q('ring');
          r.setAttribute('cx', svg._x); r.setAttribute('cy', svg._y);
          r.classList.remove('go'); void r.getBoundingClientRect(); r.classList.add('go');
        });
      },
      on: function (t, k) { at(t, function () { q(k).classList.add('on'); }); },
      off: function (t, k) { at(t, function () { q(k).classList.remove('on'); }); },
      cls: function (t, k, c) { at(t, function () { q(k).classList.add(c); }); },
      text: function (t, k, s) { at(t, function () { q(k).textContent = s; }); },
      type: function (t, k, s, ms, o) {
        o = o || {};
        var n = s.length;
        for (var j = 1; j <= n; j++) {
          (function (j) {
            at(t + Math.round(ms * j / n), function () {
              var el = q(k);
              el.textContent = s.slice(0, j);
              if (o.caret) caretTo(el, q(o.caret));
              if (o.each) o.each();
            });
          })(j);
        }
      },
      dur: function (ms) { dur = ms; }
    };
    return { a: a, done: function () { return { ev: ev.sort(function (x, y) { return x.t - y.t; }), dur: dur }; } };
  }

  // ── Player ───────────────────────────────────────────────────────────────
  var run = null, playing = false, looping = false, auto = true, finished = false;
  var last = 0, scrollPaused = false;

  function progress() {
    var p = run.tl.dur ? Math.min(100, run.t / run.tl.dur * 100) : 100;
    tabs[run.i].style.setProperty('--p', p + '%');
  }

  function load(i, instant) {
    var svg = scenes[i];
    svg.replaceChildren.apply(svg, [].slice.call(svg._tpl.cloneNode(true).childNodes));
    sizeNotes(svg);
    var b = build(svg);
    SCRIPTS[i](b.a);
    run = { i: i, tl: b.done(), t: 0, k: 0 };
    finished = false;
    scenes.forEach(function (s, j) { s.classList.toggle('active', j === i); s.setAttribute('aria-hidden', j === i ? 'false' : 'true'); });
    copies.forEach(function (c, j) { c.classList.toggle('active', j === i); });
    tabs.forEach(function (t, j) {
      if (j === i) t.setAttribute('aria-current', 'step'); else t.removeAttribute('aria-current');
      t.style.setProperty('--p', '0%');
    });
    nextBtn.disabled = i >= scenes.length - 1;
    // The first event places the cursor; fire it now so the scene never flashes at 0,0.
    if (run.tl.ev.length && run.tl.ev[0].t === 0) { run.tl.ev[0].f(true); run.k = 1; }
    if (instant) {
      while (run.k < run.tl.ev.length) run.tl.ev[run.k++].f(true);
      run.t = run.tl.dur;
      progress();
    }
  }

  function setPlaying(p) {
    playing = p;
    playBtn.textContent = p ? 'Pause' : (finished ? 'Replay' : 'Play');
    if (p) {
      last = performance.now();
      if (!looping) { looping = true; requestAnimationFrame(tick); }
    }
  }

  function tick(now) {
    if (!playing) { looping = false; return; }
    run.t += Math.min(now - last, 100);
    last = now;
    var ev = run.tl.ev;
    while (run.k < ev.length && ev[run.k].t <= run.t) ev[run.k++].f(false);
    progress();
    if (run.t >= run.tl.dur) {
      if (auto && run.i < scenes.length - 1) {
        load(run.i + 1, false);
      } else {
        finished = true;
        setPlaying(false);
      }
    }
    if (playing) requestAnimationFrame(tick); else looping = false;
  }

  function goTo(i) {
    auto = false;
    scrollPaused = false;
    load(i, reduce);
    setPlaying(!reduce);
  }

  tabs.forEach(function (t, i) {
    if (i < scenes.length) t.addEventListener('click', function () { goTo(i); });
  });
  nextBtn.addEventListener('click', function () { if (run.i < scenes.length - 1) goTo(run.i + 1); });
  playBtn.addEventListener('click', function () {
    scrollPaused = false;
    if (playing) { setPlaying(false); return; }
    if (finished && auto) load(0, false);
    else if (run.t >= run.tl.dur) load(run.i, false);
    setPlaying(true);
  });

  // Start: reduced motion shows step 1 finished; otherwise step 1 waits at its start.
  load(0, reduce);
  setPlaying(false);
  if (reduce || !('IntersectionObserver' in window)) return;

  var started = false;
  new IntersectionObserver(function (entries) {
    var vis = entries[0].isIntersecting;
    if (vis && !started) { started = true; setPlaying(true); }
    else if (!vis && playing) { setPlaying(false); scrollPaused = true; }
    else if (vis && scrollPaused) { scrollPaused = false; setPlaying(true); }
  }, { threshold: 0.5 }).observe(root.querySelector('.walk-stage'));
})();
