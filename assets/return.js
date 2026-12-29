/* A2Z Prep for returning students. Reads only the progress already saved in this browser (synced to the account by auth.js when signed in):
   - home page: a small "Continue" box with the student's exam, last score and next test (#ret-home)
   - current affairs: daily quiz streak and the days missed in the last week (#ret-ca)
   - mock tests page: finished tests marked with their score, and the next test to take (#ret-mk)
   A first-time visitor sees none of it. Exam and test names come from /assets/return.json (made by tools/build.py). */
(function () {
  var home = document.getElementById('ret-home'), ca = document.getElementById('ret-ca'), hub = document.getElementById('ret-mk');
  if (!home && !ca && !hub) return;
  var DAY = 864e5, IST = 330 * 6e4, MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'], WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  var HK = 'a2z-mock-hist-', MK = 'a2z-mock-', R = null;

  function ls(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }
  function obj(v) { return v && typeof v === 'object' && !Array.isArray(v) ? v : {}; }
  function arr(v) { return Array.isArray(v) ? v : []; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function iso(ms) { return new Date(ms + IST).toISOString().slice(0, 10); }           // the India date of a moment
  function today(off) { return iso(Date.now() + (off || 0) * DAY); }
  function isDay(s) { return /^\d{4}-\d{2}-\d{2}$/.test(s); }
  function dm(s) { var p = s.split('-'); return +p[2] + ' ' + MON[p[1] - 1]; }
  function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
  function num(x) { return Math.round(x * 100) / 100; }
  function abs(p) { return location.origin + p; }  // full address, so the state filter on the mock tests page leaves these links alone

  /* ---------- what is saved on this device ---------- */
  function keys() { var o = []; try { for (var i = 0; i < localStorage.length; i++) o.push(localStorage.key(i)); } catch (e) { } return o; }
  // finished mock tests: {slug: {n: tries, last, best}}; entries that are damaged or have no marks are left out
  function finished() {
    var o = {};
    keys().forEach(function (k) {
      if (k.indexOf(HK) !== 0) return;
      var h = arr(ls(k)).filter(function (x) { return x && isFinite(x.s) && x.s !== null && +x.t > 0; });
      if (!h.length) return;
      var last = h[0], best = h[0];
      h.forEach(function (x) { if ((+x.at || 0) >= (+last.at || 0)) last = x; if (x.s / x.t > best.s / best.t) best = x; });
      o[k.slice(HK.length)] = { n: h.length, last: last, best: best, at: +last.at || 0 };
    });
    return o;
  }
  // tests left part way: at least one answer, started in the last 30 days, and not finished since
  function open(F) {
    var o = {};
    keys().forEach(function (k) {
      if (k.indexOf(MK) !== 0 || k.indexOf(HK) === 0) return;
      var s = ls(k), id = k.slice(MK.length);
      if (!s || s.done || !Array.isArray(s.ans) || !(s.started > Date.now() - 30 * DAY)) return;
      var a = s.ans.filter(function (x) { return x !== null && x !== undefined; }).length;
      if (a && !(F[id] && F[id].at > s.started)) o[id] = { a: a, of: s.ans.length, at: +s.started };
    });
    return o;
  }
  function pc(x) { return Math.round(Math.max(0, +x.s) / x.t * 100); }
  function score(x) { return '<b>' + esc(num(+x.s)) + ' / ' + esc(num(+x.t)) + '</b> (' + pc(x) + '%)'; }
  function when(x) { return +x.at ? dm(iso(+x.at)) : typeof x.d === 'string' ? x.d.slice(0, 12) : ''; }
  // pages opened on an earlier day: shows that this visitor has come back
  function recent() { return arr(ls('a2z-recent')).filter(function (x) { return x && typeof x.p === 'string' && /^\/[\w\-\/]*$/.test(x.p) && +x.d; }); }
  function cameBack(L) { var t = today(); return L.some(function (x) { return iso(+x.d) < t; }); }

  /* ---------- the next test ---------- */
  function load() { return R ? Promise.resolve(R) : fetch('/assets/return.json?v=' + today()).then(function (r) { return r.json(); }).then(function (d) {
    d.by = {}; d.t.forEach(function (t, i) { d.by[t[0]] = { s: t[0], t: t[1], c: t[2], sig: t[3], hi: !!t[4], sh: !!t[5], i: i, stem: t[1].replace(/\s*\([^)]*\)\s*$/, '').replace(/\s*\d+\s*$/, '').toLowerCase() }; });
    d.of = function (c) { return d.t.filter(function (t) { return t[2] === c; }).map(function (t) { return d.by[t[0]]; }); };
    return (R = d); }); }
  // same series first (Full Mock Test 1, then 2), then the same paper, then other full tests of the exam, then short tests. Hindi stays with Hindi.
  function nextTest(c, last, F, O) {
    var all = R.of(c), hi = !!(last && last.hi), same = all.filter(function (t) { return t.hi === hi; });
    function left(L) { return L.filter(function (t) { return !F[t.s]; }); }
    var L = left(same); if (!L.length) L = left(all);
    if (L.length) { L = L.filter(function (t) { return !O[t.s]; }); if (!L.length) return null; } // the only ones left are already part way: "Resume" covers them
    if (!L.length) { // everything finished: go back to the lowest score
      var low = (same.length ? same : all).slice().sort(function (a, b) { return pc(F[a.s].best) - pc(F[b.s].best); })[0];
      return low ? { t: low, again: true, n: all.length } : null;
    }
    function rank(t) {
      if (!last) return t.sh ? 1 : 0;
      if (t.stem === last.stem) return t.i > last.i ? 0 : 1;
      if (t.sh !== last.sh) return 4;
      return t.sig === last.sig ? 2 : 3;
    }
    return { t: L.slice().sort(function (a, b) { return rank(a) - rank(b) || a.i - b.i; })[0] };
  }
  // the student's exam: newest mock test, else an exam they chose or planned for, else the last exam page they opened
  function state() {
    var F = finished(), O = open(F), s = { F: F, O: O, last: null, open: null };
    Object.keys(F).forEach(function (k) { if (R.by[k] && (!s.last || F[k].at > F[s.last].at)) s.last = k; });
    Object.keys(O).forEach(function (k) { if (R.by[k] && (!s.open || O[k].at > O[s.open].at)) s.open = k; });
    if (s.open && s.last && F[s.last].at > O[s.open].at) s.open = null;
    s.rec = recent();
    if (s.open) s.c = R.by[s.open].c; else if (s.last) s.c = R.by[s.last].c;
    if (!s.c) {
      var m = arr(ls('a2z-myexams')).map(function (k) { return String(k).split('|')[0]; }).filter(function (c) { return R.ex[c]; });
      if (m.length) s.c = m[m.length - 1];
      var p = obj(ls('a2z-plan')); if (!s.c && R.ex[p.code]) s.c = p.code;
    }
    if (!s.c && cameBack(s.rec)) s.rec.some(function (x) {
      var a = x.p.split('/'), c = '';
      if (a[1] === 'mock-tests') c = R.by[a[2]] ? R.by[a[2]].c : '';
      else Object.keys(R.ex).some(function (k) { if (R.ex[k][1] === '/' + a[1] + '/') { c = k; return true; } });
      if (c) s.c = c; return !!c;
    });
    s.next = s.c ? nextTest(s.c, s.last && R.by[s.last].c === s.c ? R.by[s.last] : null, F, O) : null;
    return s;
  }
  function btn(p, label, title, cls) { return '<a class="btn' + (cls ? ' ' + cls : '') + '" href="' + esc(abs(p)) + '"' + (title ? ' aria-label="' + esc(label + ': ' + title) + '"' : '') + '>' + label + '</a>'; }
  function tname(t) { return '<b' + (t.hi ? ' lang="hi"' : '') + '>' + esc(t.t) + '</b>'; }
  function openLine(s) {
    var t = R.by[s.open], o = s.O[s.open];
    return '<div class="ret-n"><p><span class="ret-k">Unfinished test</span>' + tname(t) + '<small>' + o.a + ' of ' + o.of + ' answered</small></p>' + btn('/mock-tests/' + t.s + '/', 'Resume', t.t, 'alt') + '</div>';
  }
  function nextLine(s) {
    var n = s.next; if (!n) return '';
    return '<div class="ret-n"><p><span class="ret-k">' + (n.again ? 'All ' + n.n + ' tests finished. Beat your lowest score' : s.last ? 'Next test' : 'First test') + '</span>' + tname(n.t) +
      (n.again ? '<small>Best so far: ' + pc(s.F[n.t.s].best) + '%</small>' : s.last && R.by[s.last].hi && !n.t.hi ? '<small>This test is in English</small>' : '') + '</p>' + btn('/mock-tests/' + n.t.s + '/', n.again ? 'Try again' : 'Start', n.t.t, 'alt') + '</div>';
  }

  /* ---------- home page ---------- */
  function drawHome() {
    var s = state(), h = '';
    if (s.c) {
      var x = R.ex[s.c], l = s.last && R.by[s.last].c === s.c ? s.F[s.last].last : null;
      h = '<p class="ret-h"><span class="ret-tag">Continue</span><a class="ret-x" href="' + esc(x[1]) + '">' + esc(x[0]) + '</a></p>' +
        (l ? '<p class="ret-s">Last score: ' + score(l) + (when(l) ? ', ' + esc(when(l)) : '') + '<small>' + esc(R.by[s.last].t) + '</small></p>' : '') +
        (s.open ? openLine(s) : s.next ? nextLine(s) : '<div class="ret-n"><p>Carry on with the practice questions.</p>' + btn(x[2] || x[1], 'Practise', x[0], 'alt') + '</div>') +
        (l ? '<p class="ret-m"><a href="/my-prep/">See all my progress →</a></p>' : '');
    } else if (cameBack(s.rec)) {
      var r = s.rec[0];
      h = '<p class="ret-h"><span class="ret-tag">Continue</span></p><div class="ret-n"><p><span class="ret-k">' + esc(r.k || 'Last opened') + '</span><b>' + esc(r.t || r.p) + '</b></p>' + btn(r.p, 'Open', r.t, 'alt') + '</div>';
    }
    put(home, h && '<div class="wrap"><div class="ret">' + h + '</div></div>');
  }

  /* ---------- current affairs ---------- */
  function drawCa() {
    var d = obj(ls('a2z-daily')), hist = obj(d.hist), t = today(), y = today(-1), days = Object.keys(hist).filter(function (k) { return isDay(k) && k <= t; }).sort();
    if (!days.length) {
      put(ca, cameBack(recent()) && '<div class="ret"><div class="ret-n"><p><b>Start a daily quiz streak</b><small>10 questions a day. Your streak and any days you miss will show here.</small></p>' + btn('/daily-quiz/', 'Take today\'s quiz', '', 'alt') + '</div></div>');
      return;
    }
    var st = d.last === t || d.last === y ? Math.max(1, +d.streak || 1) : 0, best = Math.max(+d.best || 0, st, 1), done = hist[t] != null, first = days[0];
    var pages = (ca.getAttribute('data-days') || '').split(','), read = obj(ls('a2z-ca-read')), miss = [], cells = '';
    for (var i = 6; i >= 0; i--) {
      var k = today(-i), got = hist[k] != null, cls = got ? 'ok' : k === t ? 'now' : k < first ? 'na' : 'no', w = WD[new Date(k + 'T00:00:00Z').getUTCDay()];
      if (cls === 'no') miss.push(k);
      cells += '<li class="' + cls + '"><span>' + w + '</span><i aria-hidden="true">' + (got ? '✓' : cls === 'no' ? '✕' : cls === 'now' ? '?' : '–') + '</i><small>' +
        (got ? (+hist[k] >= 0 ? +hist[k] + '/10' : 'Done') : cls === 'no' ? 'Missed' : cls === 'now' ? 'Today' : '<span class="vh">Not started yet</span>') + '</small></li>';
    }
    var head = done ? (st > 1 ? st + '-day streak' : 'Streak started') + '. Today\'s quiz is done.' :
      st ? st + '-day streak. Take today\'s quiz to make it ' + (st + 1) + '.' :
      'Start a new streak today.' + (best > 1 ? ' Your best is ' + best + ' days.' : '');
    var links = miss.filter(function (k) { return pages.indexOf(k) >= 0; }).slice(-3).reverse();
    var away = miss.length >= 5;
    put(ca, '<div class="ret"><div class="ret-n"><p><span class="ret-k">Your daily quiz</span><b>' + head + '</b></p>' + (done ? btn('/daily-quiz/', 'See my result', '', 'ghost') : btn('/daily-quiz/', 'Take today\'s quiz', '', 'alt')) + '</div>' +
      '<ol class="ret-w" aria-label="Daily quiz, last 7 days">' + cells + '</ol>' +
      (miss.length ? '<p class="ret-c">' + (away ? 'Welcome back.' : 'You missed ' + plural(miss.length, 'day') + ' in the last 7.') + (links.length ? ' Catch up with the news and quiz of ' : '') +
        links.map(function (k) { return '<a href="/current-affairs/' + k + '/" data-ca="' + k + '">' + dm(k) + '</a>' + (read[k] ? ' (opened)' : ''); }).join(', ') + (links.length ? '.' : '') + '</p>' : '') + '</div>');
  }
  if (ca) ca.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('[data-ca]'); if (!a) return;
    var r = obj(ls('a2z-ca-read')), old = today(-30); Object.keys(r).forEach(function (k) { if (k < old) delete r[k]; });
    r[a.getAttribute('data-ca')] = 1; try { localStorage.setItem('a2z-ca-read', JSON.stringify(r)); } catch (e) { }
  });

  /* ---------- mock tests page ---------- */
  function drawHub() {
    var s = state(), ids = Object.keys(s.F).filter(function (k) { return R.by[k]; }).sort(function (a, b) { return s.F[b].at - s.F[a].at; });
    var h = '';
    if (ids.length || s.open || s.c) {
      h = '<h2>' + (ids.length || s.open ? 'Your tests' : 'Start with ' + esc(R.ex[s.c][0])) + '</h2>' + (s.open ? openLine(s) : '') + (s.open && !ids.length ? '' : nextLine(s)) +
        (ids.length ? '<details class="ret-d"><summary>' + plural(ids.length, 'test') + ' finished: see scores</summary><ul>' + ids.map(function (k) {
          var f = s.F[k], t = R.by[k];
          return '<li><a href="' + esc(abs('/mock-tests/' + k + '/')) + '"' + (t.hi ? ' lang="hi"' : '') + '>' + esc(t.t) + '</a><span>' + score(f.last) + (when(f.last) ? ', ' + esc(when(f.last)) : '') + (f.n > 1 ? ' · best ' + pc(f.best) + '%' : '') + '</span></li>';
        }).join('') + '</ul><p class="ret-m"><a href="' + esc(abs('/my-prep/')) + '">Where to focus next →</a></p></details>' : '');
    }
    if (!s.c && !ids.length && !s.open) h = '';
    if (h && !s.open && !s.next && !ids.length) h = '';
    put(hub, h && '<div class="ret">' + h + '</div>');
    // mark the test cards in the long list
    [].forEach.call(document.querySelectorAll('.mk-card'), function (c) {
      var a = c.querySelector('a.btn'), m = a && /^\/mock-tests\/([\w-]+)\/$/.exec(a.getAttribute('href')), b = c.querySelector('.ret-b'); if (!m) return;
      if (!a.hasAttribute('data-l')) a.setAttribute('data-l', a.textContent);
      if (b) b.remove();
      var f = s.F[m[1]], o = s.O[m[1]], nx = !o && !s.open && s.next && s.next.t.s === m[1] && !s.next.again, t = c.querySelector('b').textContent;
      c.classList.toggle('ret-done', !!f); c.classList.toggle('ret-next', !!(nx || o));
      a.textContent = o ? 'Resume' : f ? 'Try again' : a.getAttribute('data-l'); a.classList.toggle('ghost', !!f && !o);
      a.setAttribute('aria-label', (o ? 'Resume the test: ' : f ? 'Take the test again: ' : 'Take the test: ') + t);
      var x = o ? 'Unfinished: ' + o.a + ' of ' + o.of + ' answered' : f ? '✓ Finished: ' + score(f.last) + (f.n > 1 ? ', best ' + pc(f.best) + '%, ' + plural(f.n, 'try').replace('trys', 'tries') : '') : nx ? 'Suggested next' : '';
      if (x) a.insertAdjacentHTML('beforebegin', '<span class="ret-b">' + x + '</span>');
    });
    // "2 of 15 finished" beside each exam's heading
    [].forEach.call(document.querySelectorAll('.panel[id]'), function (p) {
      var h2 = p.querySelector('h2'), n = p.querySelectorAll('.mk-card').length, d = p.querySelectorAll('.mk-card.ret-done').length, b = h2 && h2.querySelector('.ret-q');
      if (b) b.remove(); if (h2 && d) h2.insertAdjacentHTML('beforeend', ' <span class="ret-q">' + d + ' of ' + n + ' finished</span>');
    });
  }

  function put(el, h) { el.style.minHeight = ''; el.innerHTML = h || ''; el.hidden = !h; }
  var css = document.createElement('style');
  css.textContent = '#ret-home{padding:12px 0 2px}#ret-ca{margin:14px 0}.ret{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--marigold);border-radius:14px;padding:12px 14px;min-width:0}' +
    '.ret p{margin:0;min-width:0}.ret small{display:block;color:var(--muted);font-size:.82rem;font-weight:400}.ret h2{margin:0 0 6px;font-size:1.15rem}' +
    '.ret-h{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px}.ret-tag{font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;background:var(--marigold-soft);color:var(--ink);border-radius:99px;padding:2px 9px}.ret-x{font-weight:800;font-size:1.1rem;color:var(--ink)}' +
    '.ret .ret-s{margin-top:6px}.ret-n{display:flex;align-items:center;justify-content:space-between;gap:10px 14px}.ret-n+.ret-n,.ret-h+.ret-n,.ret-s+.ret-n{margin-top:10px;padding-top:10px;border-top:1px solid var(--line)}.ret-n p{flex:1 1 auto}.ret-n b{display:block;line-height:1.35;overflow-wrap:anywhere}.ret-n .btn{flex:none;white-space:nowrap}' +
    '.ret-k{display:block;font-size:.8rem;font-weight:700;color:var(--muted)}.ret .ret-m{margin-top:8px;font-size:.88rem}' +
    '.ret-w{list-style:none;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:3px;margin:12px -6px 0;padding:0;text-align:center}.ret-w li{display:grid;gap:2px;justify-items:center;padding:6px 0;border-radius:10px;background:var(--bg);font-size:.78rem;min-width:0}.ret-w i{font-style:normal;font-weight:800;font-size:1rem;line-height:1.2}.ret-w small{font-size:.68rem;color:var(--ink);white-space:nowrap}' +
    '.ret-w .ok{background:var(--good-soft)}.ret-w .ok i{color:var(--good)}.ret-w .no{border:1px dashed var(--line)}.ret-w .no i{color:var(--muted)}.ret-w .now{background:var(--marigold-soft)}.ret-w .na{color:var(--muted)}.ret .ret-c{margin-top:10px;font-size:.9rem}' +
    '.ret-d{margin-top:10px;padding-top:8px;border-top:1px solid var(--line)}.ret-d summary{cursor:pointer;font-weight:700;padding:4px 0}.ret-d ul{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:8px}.ret-d li{display:grid;gap:1px;font-size:.92rem}.ret-d li span{color:var(--muted);font-size:.85rem}' +
    '.ret-b{justify-self:start;font-size:.84rem;font-weight:600;border-radius:8px;padding:3px 9px;background:var(--marigold-soft);color:var(--ink)}.ret-done .ret-b{background:var(--good-soft)}.ret-next .ret-b{background:var(--marigold-soft)}.mk-card.ret-next{border-color:var(--marigold)}.ret-q{font-size:.8rem;font-weight:600;color:var(--good);white-space:nowrap}';
  document.head.appendChild(css);

  function draw() {
    if (ca) { try { drawCa(); } catch (e) { put(ca, ''); } }
    if (!home && !hub) return;
    var K = keys().some(function (k) { return k.indexOf(MK) === 0; }) || arr(ls('a2z-myexams')).length || obj(ls('a2z-plan')).code || cameBack(recent());
    if (!K) { [home, hub].forEach(function (el) { if (el) put(el, ''); }); return; }  // nothing saved: a first-time visitor downloads nothing extra
    load().then(function () { if (home) drawHome(); if (hub) drawHub(); }).catch(function () { if (home) put(home, ''); if (hub) put(hub, ''); });
  }
  draw();
  window.addEventListener('pageshow', function (e) { if (e.persisted) draw(); });  // back from a test: show the new score
  window.addEventListener('a2z-synced', draw);
})();
