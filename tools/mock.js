/* A2Z Prep timed mock test engine. Runs entirely in the browser. */
(function () {
  'use strict';
  var root = document.getElementById('mock');
  if (!root) return;
  var SRC = root.getAttribute('data-src'), ID = root.getAttribute('data-id');
  var KEY = 'a2z-mock-' + ID, HKEY = 'a2z-mock-hist-' + ID;
  var T, S, timerId, flat = [];

  function ls(k, v) {
    try {
      if (v === undefined) return JSON.parse(localStorage.getItem(k) || 'null');
      if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v));
    } catch (e) { return null; }
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(sec) {
    sec = Math.max(0, Math.round(sec));
    var h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), s = sec % 60;
    return (h ? h + ':' + (m < 10 ? '0' : '') : '') + m + ':' + (s < 10 ? '0' : '') + s;
  }
  function $(sel) { return root.querySelector(sel); }
  function num(x) { return Math.round(x * 100) / 100; }

  // ---------- start screen extras (history, resume)
  var startBtn = document.getElementById('mk-start');
  var hist = ls(HKEY) || [];
  var saved = ls(KEY);
  var info = document.getElementById('mk-info');
  if (info) {
    var h = '';
    if (saved && !saved.done) h += '<p class="mk-resume">You have an unfinished attempt. <button class="btn alt" id="mk-resume" type="button">Resume it</button></p>';
    if (hist.length) h += '<p class="small muted">Your previous scores on this device: ' + hist.slice(-5).map(function (x) { return '<b>' + x.s + '</b>/' + x.t + ' (' + x.d + ')'; }).join(' · ') + '</p>';
    info.innerHTML = h;
    var rb = document.getElementById('mk-resume');
    if (rb) rb.addEventListener('click', function () { load(function () { S = saved; build(S.ord, S.perm); begin(); }); });
  }
  if (startBtn) startBtn.addEventListener('click', function () {
    startBtn.disabled = true; startBtn.textContent = 'Loading…';
    load(function () { fresh(); begin(); });
  });

  function load(cb) {
    if (T) return cb();
    fetch(SRC).then(function (r) { return r.json(); }).then(function (d) {
      T = d; flat = [];
      T.sections.forEach(function (sec, si) { sec.qs.forEach(function (q, qi) { flat.push({ s: si, q: q, n: flat.length }); }); });
      cb();
    }).catch(function () {
      if (startBtn) { startBtn.disabled = false; startBtn.textContent = 'Could not load. Tap to try again'; }
    });
  }
  // Each attempt gets its own question order within every section (passages stay together)
  // and, where order does not matter, its own option order, as in real computer-based tests.
  function right(q, a) { if (a === null || a === undefined) return false; if (q.n !== undefined) { var v = parseFloat(String(a).replace(/\s/g, '')); return !isNaN(v) && Math.abs(v - q.n) < 1e-6; } return a === q.a; }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function build(ord, perm) {
    flat = [];
    T.sections.forEach(function (sec, si) {
      var idx = ord && ord[si] && ord[si].length === sec.qs.length ? ord[si] : sec.qs.map(function (_, k) { return k; });
      idx.forEach(function (qi) {
        var q0 = sec.qs[qi], pm = perm && perm[si + '.' + qi], q = q0;
        if (pm && pm.length === q0.o.length) {
          q = {}; for (var k in q0) q[k] = q0[k];
          q.o = pm.map(function (k) { return q0.o[k]; }); q.a = pm.indexOf(q0.a);
        }
        flat.push({ s: si, q: q, n: flat.length });
      });
    });
  }
  function fresh() {
    var ord = [], perm = {};
    T.sections.forEach(function (sec, si) {
      var units = [], byP = {};
      sec.qs.forEach(function (q, qi) {
        if (q.p !== undefined) { if (!byP[q.p]) { byP[q.p] = []; units.push(byP[q.p]); } byP[q.p].push(qi); } else units.push([qi]);
        if (q.m) perm[si + '.' + qi] = shuffle(q.o.map(function (_, k) { return k; }));
      });
      ord.push([].concat.apply([], shuffle(units)));
    });
    build(ord, perm);
    S = { ans: flat.map(function () { return null; }), mark: flat.map(function () { return false; }), seen: flat.map(function () { return false; }),
      time: flat.map(function () { return 0; }), cur: 0, sec: 0, left: T.sectional ? T.sections.map(function (s) { return s.mins * 60; }) : [T.mins * 60],
      done: false, started: Date.now(), ord: ord, perm: perm };
  }
  function save() { ls(KEY, S); }

  // ---------- test UI
  var last = Date.now();
  function begin() {
    document.body.classList.add('mk-on');
    root.innerHTML =
      '<div class="mk-top"><div class="mk-title">' + esc(T.title) + '</div><div class="mk-timer" id="mk-timer" aria-live="off"></div>' +
      '<button class="btn ghost mk-pal-btn" type="button" id="mk-pal-open">Questions</button></div>' +
      '<div class="mk-tabs" id="mk-tabs" role="tablist"></div>' +
      '<div class="mk-body"><div class="mk-main" id="mk-main"></div>' +
      '<aside class="mk-pal" id="mk-pal"><div class="mk-pal-head"><b>Question palette</b><button class="btn ghost" type="button" id="mk-pal-close">Close</button></div>' +
      '<div id="mk-grid" class="mk-grid"></div>' +
      '<ul class="mk-legend small"><li><i class="st-a"></i>Answered</li><li><i class="st-n"></i>Not answered</li><li><i class="st-u"></i>Not visited</li><li><i class="st-m"></i>Marked for review</li><li><i class="st-am"></i>Answered and marked (will be evaluated)</li></ul>' +
      '<button class="btn mk-submit" type="button" id="mk-submit">Submit test</button></aside></div>' +
      '<div class="mk-modal" id="mk-modal" hidden></div>';
    $('#mk-pal-open').onclick = function () { $('#mk-pal').classList.add('open'); };
    $('#mk-pal-close').onclick = function () { $('#mk-pal').classList.remove('open'); };
    $('#mk-submit').onclick = confirmSubmit;
    last = Date.now();
    clearInterval(timerId);
    timerId = setInterval(tick, 1000);
    paintTimer();
    window.addEventListener('beforeunload', save);
    document.addEventListener('visibilitychange', function () { if (document.hidden) save(); });
    show(S.cur);
    window.scrollTo(0, 0);
  }
  function secOf(i) { return flat[i].s; }
  function tick() {
    if (S.done) return;
    var now = Date.now(), dt = (now - last) / 1000; last = now;
    S.time[S.cur] += dt;
    var k = T.sectional ? S.sec : 0;
    S.left[k] -= dt;
    if (S.left[k] <= 0) {
      S.left[k] = 0;
      if (T.sectional && S.sec < T.sections.length - 1) { S.sec++; show(firstOf(S.sec)); modal('<h3>Time up for ' + esc(T.sections[S.sec - 1].name) + '</h3><p>You have moved to the next section: <b>' + esc(T.sections[S.sec].name) + '</b>. You cannot go back to the previous section, as in the real exam.</p><div class="btns"><button class="btn" type="button" data-close>Continue</button></div>'); }
      else { finish(true); return; }
    }
    paintTimer();
    if (Math.round(now / 1000) % 10 === 0) save();
  }
  function paintTimer() {
    var k = T.sectional ? S.sec : 0, el = $('#mk-timer');
    if (el) {
      el.textContent = (window.innerWidth < 500 ? '' : T.sectional ? 'Section time left ' : 'Time left ') + fmt(S.left[k]);
      el.classList.toggle('low', S.left[k] < 300);
    }
  }
  function firstOf(si) { for (var i = 0; i < flat.length; i++) if (flat[i].s === si) return i; return 0; }
  function lastOf(si) { for (var i = flat.length - 1; i >= 0; i--) if (flat[i].s === si) return i; return 0; }
  function status(i) {
    if (S.mark[i] && S.ans[i] !== null) return 'am';
    if (S.mark[i]) return 'm';
    if (S.ans[i] !== null) return 'a';
    if (S.seen[i]) return 'n';
    return 'u';
  }
  function show(i) {
    if (T.sectional && secOf(i) !== S.sec) return;
    S.cur = i; S.seen[i] = true;
    var it = flat[i], sec = T.sections[it.s], q = it.q;
    var tabs = T.sections.map(function (s, si) {
      var locked = T.sectional && si !== S.sec;
      return '<button type="button" role="tab" class="mk-tab' + (si === it.s ? ' on' : '') + '"' + (locked ? ' disabled' : '') + ' data-sec="' + si + '">' + esc(s.name) + '</button>';
    }).join('');
    $('#mk-tabs').innerHTML = tabs;
    root.querySelectorAll('.mk-tab').forEach(function (b) { b.onclick = function () { show(firstOf(+b.getAttribute('data-sec'))); }; });
    var qno = i - firstOf(it.s) + 1;
    var pas = (q.p !== undefined && T.passages) ? '<div class="mk-passage"><div class="mk-plabel small muted">Read the passage and answer the questions that follow.</div>' + T.passages[q.p] + '</div>' : '';
    var opts = q.n !== undefined ? '<label class="mk-num"><span class="small muted">Type your answer (a number):</span><input type="text" inputmode="decimal" autocomplete="off" id="mk-numin" maxlength="12" value="' + (S.ans[i] === null ? '' : esc(String(S.ans[i]))) + '"></label>' : q.o.map(function (o, k) {
      return '<label class="mk-opt' + (S.ans[i] === k ? ' on' : '') + '"><input type="radio" name="mk-o" value="' + k + '"' + (S.ans[i] === k ? ' checked' : '') + '><span class="mk-ol">' + 'ABCDE'[k] + '</span><span>' + o + '</span></label>';
    }).join('');
    $('#mk-main').innerHTML =
      '<div class="mk-qhead"><b>Question ' + qno + '</b> <span class="small muted">of ' + sec.qs.length + ' in ' + esc(sec.name) + ' · +' + num(sec.marks) + (sec.neg ? ', −' + num(sec.neg) : ', no negative marking') + '</span></div>' +
      pas + '<div class="mk-q">' + q.q + '</div><div class="mk-opts" role="radiogroup">' + opts + '</div>' +
      '<div class="mk-actions"><button type="button" class="btn ghost" id="mk-prev"' + (i === firstOf(T.sectional ? S.sec : 0) ? ' disabled' : '') + '>Previous</button>' +
      '<button type="button" class="btn ghost" id="mk-clear">Clear response</button>' +
      '<button type="button" class="btn ghost" id="mk-mark">Mark for review &amp; next</button>' +
      '<button type="button" class="btn" id="mk-next">Save &amp; next</button></div>';
    if (T.lang) $('#mk-main').querySelectorAll('.mk-q,.mk-opts,.mk-pas,.mk-passage').forEach(function (el) { el.setAttribute('lang', T.lang); });
    root.querySelectorAll('input[name=mk-o]').forEach(function (r) {
      r.onchange = function () { S.ans[i] = +r.value; root.querySelectorAll('.mk-opt').forEach(function (l, k) { l.classList.toggle('on', k === S.ans[i]); }); grid(); save(); };
    });
    var ni = $('#mk-numin');
    if (ni) ni.oninput = function () { var v = ni.value.replace(/[^0-9.\-]/g, ''); if (v !== ni.value) ni.value = v; S.ans[i] = v === '' || v === '-' || v === '.' ? null : v; grid(); save(); };
    $('#mk-prev').onclick = function () { show(i - 1); };
    $('#mk-clear').onclick = function () { S.ans[i] = null; show(i); save(); };
    $('#mk-mark').onclick = function () { S.mark[i] = true; next(i); };
    $('#mk-next').onclick = function () { S.mark[i] = false; next(i); };
    grid();
    $('#mk-pal').classList.remove('open');
    var m = $('#mk-main'); if (m.getBoundingClientRect().top < 0) m.scrollIntoView();
  }
  function next(i) {
    save();
    var end = T.sectional ? lastOf(S.sec) : flat.length - 1;
    if (i < end) show(i + 1);
    else if (T.sectional && S.sec < T.sections.length - 1) {
      modal('<h3>End of ' + esc(T.sections[S.sec].name) + '</h3><p>You can review this section until its time runs out, or move to the next section now. <b>You cannot come back</b> once you move on.</p><div class="btns"><button class="btn ghost" type="button" data-close>Stay in this section</button><button class="btn" type="button" id="mk-nextsec">Go to next section</button></div>');
      $('#mk-nextsec').onclick = function () { closeModal(); S.sec++; show(firstOf(S.sec)); };
    } else { grid(); $('#mk-pal').classList.add('open'); }
  }
  function grid() {
    var cur = flat[S.cur].s, h = '';
    T.sections.forEach(function (sec, si) {
      if (T.sectional && si !== S.sec) return;
      h += '<div class="mk-gsec small"><b>' + esc(sec.name) + '</b></div><div class="mk-gnums">';
      for (var i = firstOf(si); i <= lastOf(si); i++) h += '<button type="button" class="st-' + status(i) + (i === S.cur ? ' cur' : '') + '" data-i="' + i + '" aria-label="Question ' + (i - firstOf(si) + 1) + '">' + (i - firstOf(si) + 1) + '</button>';
      h += '</div>';
    });
    $('#mk-grid').innerHTML = h;
    root.querySelectorAll('#mk-grid button').forEach(function (b) { b.onclick = function () { show(+b.getAttribute('data-i')); }; });
  }
  function counts(from, to) {
    var c = { a: 0, n: 0, u: 0, m: 0, am: 0 };
    for (var i = from; i <= to; i++) c[status(i)]++;
    return c;
  }
  function modal(h) {
    var m = $('#mk-modal'); m.innerHTML = '<div class="mk-dlg" role="dialog" aria-modal="true">' + h + '</div>'; m.hidden = false;
    m.querySelectorAll('[data-close]').forEach(function (b) { b.onclick = closeModal; });
  }
  function closeModal() { $('#mk-modal').hidden = true; }
  function confirmSubmit() {
    var c = counts(0, flat.length - 1);
    var note = T.sectional && S.sec < T.sections.length - 1 ? '<p class="small">Sections you have not reached yet will be scored as unattempted.</p>' : '';
    modal('<h3>Submit the test?</h3><table class="mk-sum"><tr><td>Answered</td><td>' + (c.a + c.am) + '</td></tr><tr><td>Not answered</td><td>' + c.n + '</td></tr><tr><td>Marked for review (no answer)</td><td>' + c.m + '</td></tr><tr><td>Not visited</td><td>' + c.u + '</td></tr></table>' + note +
      '<div class="btns"><button class="btn ghost" type="button" data-close>Go back</button><button class="btn" type="button" id="mk-yes">Submit</button></div>');
    $('#mk-yes').onclick = function () { closeModal(); finish(false); };
  }

  // ---------- results
  function finish(auto) {
    clearInterval(timerId);
    S.done = true; save();
    var secPct = [], rows = '', tot = 0, max = 0, ca = 0, wa = 0, ua = 0, tt = 0;
    T.sections.forEach(function (sec, si) {
      var c = 0, w = 0, u = 0, t = 0;
      for (var i = firstOf(si); i <= lastOf(si); i++) {
        t += S.time[i];
        if (S.ans[i] === null) u++; else if (right(flat[i].q, S.ans[i])) c++; else w++;
      }
      var sc = c * sec.marks - w * sec.neg, mx = sec.qs.length * sec.marks;
      secPct.push(mx ? Math.max(0, sc) / mx * 100 : 0);
      tot += sc; max += mx; ca += c; wa += w; ua += u; tt += t;
      rows += '<tr><td>' + esc(sec.name) + '</td><td>' + (c + w) + '/' + sec.qs.length + '</td><td>' + c + '</td><td>' + w + '</td><td>' + (c + w ? Math.round(100 * c / (c + w)) + '%' : '–') + '</td><td><b>' + num(sc) + '</b>/' + mx + '</td><td>' + fmt(t) + '</td></tr>';
    });
    if (T.skip) {
      var su = 0;
      T.skip.secs.forEach(function (si) { for (var i = firstOf(si); i <= lastOf(si); i++) if (S.ans[i] === null) su++; });
      var sp = Math.max(0, su - T.skip.free) * T.skip.pen;
      if (sp) { tot -= sp; rows += '<tr><td>Penalty for unattempted questions beyond ' + T.skip.free + ' (' + esc(T.skip.label) + ')</td><td colspan="4">' + su + ' left unattempted</td><td><b>−' + num(sp) + '</b></td><td></td></tr>'; }
    }
    // ---- analysis: topics, time, negative marking
    var tp = {}, order = [], negLost = 0, slowW = 0, slowT = 0, secRes = [];
    T.sections.forEach(function (sec, si) {
      var a = 0, tt2 = 0, c2 = 0, w2 = 0;
      for (var i = firstOf(si); i <= lastOf(si); i++) if (S.ans[i] !== null) { a++; tt2 += S.time[i]; }
      var avg = a ? tt2 / a : 0;
      for (var i2 = firstOf(si); i2 <= lastOf(si); i2++) {
        var q = flat[i2].q, an = S.ans[i2], k2 = an === null ? 'u' : right(q, an) ? 'c' : 'w';
        if (k2 === 'w') { negLost += sec.neg; w2++; if (avg && S.time[i2] > 1.5 * avg && S.time[i2] > 40) { slowW++; slowT += S.time[i2]; } }
        if (k2 === 'c') c2++;
        if (q.t) { if (!tp[q.t]) { tp[q.t] = { t: q.t, r: q.r, c: 0, w: 0, u: 0 }; order.push(q.t); } tp[q.t][k2]++; }
      }
      secRes.push({ n: sec.name, p: secPct[si], at: c2 + w2, acc: c2 + w2 ? c2 / (c2 + w2) : 1 });
    });
    var tps = order.map(function (k) { return tp[k]; });
    var weakT = tps.filter(function (x) { return x.w + x.u > 0; }).sort(function (a, b) { return (b.w + b.u) - (a.w + a.u) || b.w - a.w; });
    var strongT = tps.filter(function (x) { return x.c >= 2 && !x.w && !x.u; });
    if (T.code) { var wk = ls('a2z-weak') || {}; wk[T.code] = weakT.slice(0, 20).map(function (x) { return x.t; }); ls('a2z-weak', wk); }
    var tips = [], accAll = ca + wa ? ca / (ca + wa) : 1, avail = (T.sectional ? T.sections.reduce(function (a, s) { return a + s.mins; }, 0) : T.mins) * 60;
    if (wa && negLost > 0) tips.push('Negative marking cost you <b>' + num(negLost) + ' marks</b> (' + wa + ' wrong answers).' + (accAll < 0.7 ? ' Your accuracy was ' + Math.round(accAll * 100) + '%: attempt a question only when you can rule out at least two options.' : ''));
    if (ua > (ca + wa + ua) * 0.2 && tt < avail * 0.85) tips.push('You left ' + ua + ' questions unattempted but had ' + fmt(avail - tt) + ' unused. Make a second pass through the skipped questions before submitting.');
    else if (ua > (ca + wa + ua) * 0.2) tips.push('You ran out of time with ' + ua + ' questions unattempted. Skip any question that takes more than about twice your average time, and come back to it at the end.');
    if (slowW) tips.push('You spent <b>' + fmt(slowT) + '</b> on ' + slowW + ' question' + (slowW > 1 ? 's' : '') + ' that you still got wrong, each much longer than your average. Practise leaving a question once it starts to drag.');
    if (secRes.length > 1) { var ws = secRes.slice().sort(function (a, b) { return a.p - b.p; })[0]; tips.push('Weakest section: <b>' + esc(ws.n) + '</b> (' + Math.round(ws.p) + '% of its marks' + (ws.at ? ', accuracy ' + Math.round(ws.acc * 100) + '%' : ', nothing attempted') + '). Give it extra time this week.'); }
    var ana = '<div class="panel mk-ana"><h2>Your analysis</h2>' + (tips.length ? '<ul class="clean">' + tips.map(function (t) { return '<li>' + t + '</li>'; }).join('') + '</ul>' : '<p>Excellent: no wrong answers and nothing skipped. Try a harder pace next time.</p>') +
      (weakT.length ? '<h3>Topics to revise first</h3><ul class="mk-tl">' + weakT.slice(0, 8).map(function (x) { return '<li><a href="' + x.r + '">' + esc(x.t) + '</a> <span class="small muted">' + (x.w ? x.w + ' wrong' : '') + (x.w && x.u ? ', ' : '') + (x.u ? x.u + ' skipped' : '') + (x.c ? ', ' + x.c + ' right' : '') + '</span></li>'; }).join('') + '</ul>' : '') +
      (strongT.length ? '<h3>Strong topics</h3><p class="small">' + strongT.slice(0, 8).map(function (x) { return esc(x.t); }).join(' · ') + '</p>' : '') +
      (T.plan && weakT.length ? '<div class="btns"><a class="btn" href="' + T.plan + '">Make a study plan with these topics first</a></div>' : '') + '</div>';
    var d = new Date(), ds = d.getDate() + ' ' + ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][d.getMonth()];
    var hs = ls(HKEY) || []; hs.push({ s: num(tot), t: max, d: ds }); ls(HKEY, hs.slice(-10));
    var pct = T.qual && T.qual.sec !== undefined ? secPct[T.qual.sec] : (max ? Math.max(0, tot) / max * 100 : 0);
    var cut = T.qual ? '<p>' + (pct >= T.qual.pct ? '✅ ' : '⚠️ ') + esc(T.qual.text) + '</p>' : '';
    root.innerHTML =
      '<div class="mk-res"><p class="eyebrow">' + (auto ? 'Time over: test submitted automatically' : 'Test submitted') + '</p><h1>Your score: ' + num(tot) + ' / ' + max + '</h1>' +
      '<p class="mk-rank" id="mk-rank" hidden></p>' + '<p class="lead">' + ca + ' correct, ' + wa + ' wrong, ' + ua + ' not attempted · time used ' + fmt(tt) + ' · accuracy ' + (ca + wa ? Math.round(100 * ca / (ca + wa)) : 0) + '%</p>' + cut +
      '<div class="tw"><table class="mk-rt"><thead><tr><th>Section</th><th>Attempted</th><th>Correct</th><th>Wrong</th><th>Accuracy</th><th>Score</th><th>Time</th></tr></thead><tbody>' + rows + '</tbody></table></div>' + ana +
      '<div class="btns"><button class="btn" type="button" id="mk-again">Take the test again</button><a class="btn ghost" href="/mock-tests/">All mock tests</a>' + (T.book ? '<a class="btn ghost" href="' + T.book + '">Study material</a>' : '') + '</div>' +
      (window.a2zShare ? window.a2zShare('I scored ' + num(tot) + '/' + max + ' in the free ' + document.title.replace(/\s*\|\s*A2Z Prep.*$/, '') + ' on A2Z Prep. Try it: ' + location.href.split('#')[0], 'Challenge your friends: share your score.') : '') + '<h2 style="margin-top:22px">Solutions</h2><div class="mk-filter" role="group"><button type="button" class="on" data-f="all">All</button><button type="button" data-f="w">Wrong (' + wa + ')</button><button type="button" data-f="u">Not attempted (' + ua + ')</button><button type="button" data-f="c">Correct (' + ca + ')</button></div><div id="mk-sol"></div></div>';
    if (window.A2Z_rank) window.A2Z_rank(T.id, Math.round(tot * 100) / 100, max).then(function (r) {
      var el = document.getElementById('mk-rank');
      if (!el || !r || !r.takers) return;
      var pc = Math.round(1000 * r.below / r.takers) / 10;
      el.innerHTML = '<b>Rank ' + (r.above + 1) + ' of ' + r.takers + '</b> · <b>percentile ' + pc + '</b>' +
        '<span class="small muted"> · among everyone who has taken this mock on A2Z Prep (first attempts only).' + (r.takers < 30 ? ' Few people have taken it so far, so this will move as more do.' : '') + '</span>';
      el.hidden = false;
    }).catch(function () { });
    document.body.classList.remove('mk-on');
    $('#mk-again').onclick = function () { ls(KEY, null); fresh(); begin(); };
    root.querySelectorAll('.mk-filter button').forEach(function (b) {
      b.onclick = function () { root.querySelectorAll('.mk-filter button').forEach(function (x) { x.classList.toggle('on', x === b); }); sol(b.getAttribute('data-f')); };
    });
    sol('all');
    window.scrollTo(0, 0);
  }
  function sol(f) {
    var h = '', lastP = -1;
    flat.forEach(function (it, i) {
      var q = it.q, a = S.ans[i], k = a === null ? 'u' : right(q, a) ? 'c' : 'w';
      if (f !== 'all' && f !== k) return;
      if (q.p !== undefined && q.p !== lastP) { h += '<details class="mk-passage"><summary>Passage</summary>' + T.passages[q.p] + '</details>'; }
      lastP = q.p === undefined ? -1 : q.p;
      h += '<div class="mk-s mk-' + k + '"><div class="small muted">' + esc(T.sections[it.s].name) + ' · Q' + (i - firstOf(it.s) + 1) + ' · ' + (k === 'c' ? 'Correct' : k === 'w' ? 'Wrong' : 'Not attempted') + ' · ' + fmt(S.time[i]) + '</div><div class="mk-q">' + q.q + '</div><ol type="A">' +
        (q.n !== undefined ? '' : q.o.map(function (o, j) { return '<li class="' + (j === q.a ? 'ok' : j === a ? 'no' : '') + '">' + o + (j === q.a ? ' ✓' : j === a ? ' ✗ (your answer)' : '') + '</li>'; }).join('')) +
        '</ol>' + (q.n !== undefined ? '<p class="small"><b>Correct answer: ' + num(q.n) + '</b>' + (a === null ? '' : ' · your answer: ' + esc(String(a)) + (k === 'c' ? ' ✓' : ' ✗')) + '</p>' : '') + '<p class="mk-e"><b>Explanation:</b> ' + q.e + '</p>' + (q.r ? '<p class="small"><a href="' + q.r + '">Study this topic →</a></p>' : '') + '</div>';
    });
    $('#mk-sol').innerHTML = h || '<p class="muted">Nothing here.</p>';
    if (T.lang) $('#mk-sol').querySelectorAll('.mk-q,ol,.mk-e').forEach(function (el) { el.setAttribute('lang', T.lang); });
  }
})();
