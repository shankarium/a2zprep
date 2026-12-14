/* A2Z Prep: personal strengths and weaknesses report + adaptive weak-topic practice.
   Reads practice answers saved by site.js in localStorage 'a2z-ans' ({id: {pick, ok, d?}}). */
(function () {
  var root = document.getElementById('rep'); if (!root) return;
  var R = null, MIN = 5, LAST = 10, GOAL = 20;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function txt(s) { return esc(s).replace(/\n/g, '<br>'); }
  function ans() { try { return JSON.parse(localStorage.getItem('a2z-ans') || '{}') || {}; } catch (e) { return {}; } }
  function saveAns(a) { try { localStorage.setItem('a2z-ans', JSON.stringify(a)); } catch (e) { } }
  function pc(c, n) { return n ? Math.round(c / n * 100) : 0; }
  var WEEK = 7 * 864e5;

  function stats() {
    var a = ans(), T = {}, S = {}, n = 0, c = 0, now = Date.now();
    Object.keys(a).forEach(function (id) {
      var t = R.q[id], x = a[id]; if (t == null || !x || x.pick === undefined && x.ok === undefined) return;
      n++; if (x.ok) c++;
      var o = T[t] = T[t] || { t: t, l: [], n: 0, c: 0, rn: 0, rc: 0 };
      o.l.push([x.d || 0, x.ok ? 1 : 0]); o.n++; if (x.ok) o.c++;
      if (x.d && now - x.d < WEEK) { o.rn++; if (x.ok) o.rc++; }
      var s = S[R.tp[t][1]] = S[R.tp[t][1]] || { n: 0, c: 0 }; s.n++; if (x.ok) s.c++;
    });
    Object.keys(T).forEach(function (k) {
      var o = T[k]; o.l.sort(function (p, q) { return p[0] - q[0]; });
      var last = o.l.slice(-LAST); o.ln = last.length; o.lc = last.reduce(function (s, v) { return s + v[1]; }, 0); o.acc = pc(o.lc, o.ln);
      o.oldn = o.n - o.rn; o.oldc = o.c - o.rc;
      o.st = o.n < MIN ? 'new' : o.acc >= 80 ? 'strong' : o.acc >= 50 ? 'work' : 'weak';
    });
    return { T: T, S: S, n: n, c: c };
  }

  function bar(p) { var col = p >= 80 ? 'var(--ok,#16a34a)' : p >= 50 ? '#d97706' : '#dc2626'; return '<span class="rbar"><i style="width:' + p + '%;background:' + col + '"></i></span>'; }
  function trend(o) {
    if (o.rn >= 3 && o.oldn >= 3) { var d = pc(o.rc, o.rn) - pc(o.oldc, o.oldn); if (d >= 10) return ' <span class="rup">▲ ' + d + '% this week</span>'; if (d <= -10) return ' <span class="rdn">▼ ' + (-d) + '% this week</span>'; }
    return '';
  }
  function row(o) {
    var t = R.tp[o.t];
    return '<li><div class="rrow"><b>' + esc(t[0]) + '</b> <span class="muted small">' + esc(R.sj[t[1]]) + '</span>' + trend(o) + '</div>' +
      '<div class="rrow">' + bar(o.acc) + ' <b>' + o.acc + '%</b> <span class="muted small">last ' + o.ln + ' of ' + o.n + ' answers</span></div>' +
      '<div class="rlinks small">' + (t[3] ? '<a href="' + esc(t[3]) + '">Read notes</a> · ' : '') + '<a href="' + esc(t[2]) + '">All ' + esc(t[0]) + ' questions</a></div></li>';
  }
  function group(title, cls, list, intro) {
    if (!list.length) return '';
    return '<div class="panel rgrp ' + cls + '"><h2>' + title + ' <span class="muted">(' + list.length + ')</span></h2>' + (intro ? '<p class="small muted">' + intro + '</p>' : '') + '<ul class="clean rlist">' + list.map(row).join('') + '</ul></div>';
  }

  function render() {
    var X = stats(), L = Object.keys(X.T).map(function (k) { return X.T[k]; });
    var by = function (s) { return L.filter(function (o) { return o.st === s; }); };
    var weak = by('weak').sort(function (a, b) { return a.acc - b.acc || b.n - a.n; }),
      work = by('work').sort(function (a, b) { return a.acc - b.acc; }),
      strong = by('strong').sort(function (a, b) { return b.acc - a.acc || b.n - a.n; }),
      fresh = by('new').sort(function (a, b) { return b.n - a.n; });
    var h = '';
    if (X.n < GOAL) {
      h += '<div class="panel rhero"><h2>' + (X.n ? 'Keep going: ' + (GOAL - X.n) + ' more answers for a full report' : 'Answer 20 practice questions to get your report') + '</h2>' +
        '<p>Your report builds itself from the questions you answer anywhere on A2Z Prep. Pick your exam and start practising.</p>' +
        '<div class="rprog">' + bar(Math.min(100, X.n / GOAL * 100)) + ' <b>' + X.n + ' / ' + GOAL + '</b></div>' +
        '<p style="margin-top:10px"><a class="btn" href="/practice/">Start practising</a> <a class="btn ghost" href="/daily-quiz/">Take today\'s quiz</a></p></div>';
    }
    if (X.n) {
      h += '<div class="rcards"><div><span>Answered</span><b>' + X.n + '</b></div><div><span>Accuracy</span><b>' + pc(X.c, X.n) + '%</b></div>' +
        '<div class="g"><span>Strong topics</span><b>' + strong.length + '</b></div><div class="r"><span>Weak topics</span><b>' + weak.length + '</b></div></div>';
      var nx = weak[0] || work[0];
      if (nx) {
        var t = R.tp[nx.t];
        h += '<div class="panel rnext"><h2>Your next step</h2><p>Your ' + (nx.st === 'weak' ? 'weakest' : 'next') + ' topic is <b>' + esc(t[0]) + '</b> (' + nx.acc + '% in your last ' + nx.ln + ' answers). ' +
          (t[3] ? '<a href="' + esc(t[3]) + '">Read the notes</a>, then fix it with a short practice set.' : 'Fix it with a short practice set.') + '</p>' +
          '<p style="margin-top:10px"><button type="button" class="btn" data-fix>Fix my weak topics: 10 questions</button></p></div>';
      } else if (strong.length) {
        h += '<div class="panel rnext"><h2>Your next step</h2><p>No weak topics so far. Keep your strengths sharp with a mixed revision set, and try new topics to widen your report.</p><p style="margin-top:10px"><button type="button" class="btn" data-fix>Revision set: 10 questions</button></p></div>';
      }
      h += '<div id="rquiz"></div>';
      var subs = Object.keys(X.S).map(function (k) { return [+k, X.S[k]]; }).filter(function (s) { return s[1].n >= 3; }).sort(function (a, b) { return b[1].n - a[1].n; });
      if (subs.length) h += '<div class="panel"><h2>Accuracy by subject</h2><ul class="clean rlist">' + subs.map(function (s) { var p = pc(s[1].c, s[1].n); return '<li><div class="rrow"><b>' + esc(R.sj[s[0]]) + '</b></div><div class="rrow">' + bar(p) + ' <b>' + p + '%</b> <span class="muted small">' + s[1].n + ' answers</span></div></li>'; }).join('') + '</ul></div>';
      h += group('Weak topics: study these first', 'rw', weak, 'Fewer than half right in your recent answers.');
      h += group('Needs work', 'rm', work, '50 to 79% right. A little more practice moves these up.');
      h += group('Your strengths', 'rs', strong, '80% or more right in your recent answers.');
      if (fresh.length) h += '<details class="panel"><summary><b>Topics with too few answers to judge (' + fresh.length + ')</b></summary><p class="small muted">Answer at least ' + MIN + ' questions in a topic to get a label.</p><ul class="clean rlist">' + fresh.map(function (o) { var t = R.tp[o.t]; return '<li><a href="' + esc(t[2]) + '">' + esc(t[0]) + '</a> <span class="muted small">' + o.c + ' of ' + o.n + ' right</span></li>'; }).join('') + '</ul></details>';
      if (X.n >= GOAL && window.a2zShare) {
        var best = strong[0], s = 'My A2Z Prep practice report: ' + X.n + ' questions, ' + pc(X.c, X.n) + '% accuracy' + (best ? ', strongest topic ' + R.tp[best.t][0] + ' (' + best.acc + '%)' : '') + '. Get your free report: ' + location.origin + '/my-report/';
        h += '<div class="panel">' + window.a2zShare(s, 'Share your report card and practise with friends.', 'report') + '</div>';
      }
    }
    root.innerHTML = h;
    var b = root.querySelector('[data-fix]'); if (b) b.addEventListener('click', function () { quiz(X, weak, work, strong); });
  }

  /* ---------- adaptive weak-topic practice ---------- */
  var cache = {};
  function bank(t) { if (cache[t]) return Promise.resolve(cache[t]); return fetch('/assets/qb/' + t + '.json').then(function (r) { return r.json(); }).then(function (j) { cache[t] = j; return j; }); }
  function pick(list, o, n, a) {
    // target level from recent accuracy: weak -> easy first, needs work -> moderate, strong -> hard
    var want = !o ? 1 : o.acc < 50 ? 0 : o.acc < 80 ? 1 : 2;
    var score = function (q) { var x = a[q[0]], s = x ? (x.ok ? 30 : 10) : 0; return s + Math.abs(q[5] - want) * 4 + Math.random() * 3; };
    return list.slice().sort(function (p, q) { return score(p) - score(q); }).slice(0, n);
  }
  function quiz(X, weak, work, strong) {
    var box = document.getElementById('rquiz'); box.innerHTML = '<p class="panel">Building your practice set…</p>';
    var plan = [], focus = weak.concat(work).slice(0, 4);
    if (!focus.length) focus = strong.slice(0, 3);
    var per = [3, 2, 2, 1].slice(0, focus.length); var tot = per.reduce(function (s, v) { return s + v; }, 0);
    var rev = strong.filter(function (o) { return focus.indexOf(o) < 0; }).slice(0, 2);
    focus.forEach(function (o, i) { plan.push([o, per[i] + (i === 0 ? Math.max(0, 8 - tot) : 0)]); });
    rev.forEach(function (o) { plan.push([o, 1]); });
    var a = ans();
    Promise.all(plan.map(function (p) { return bank(p[0].t); })).then(function (banks) {
      var qs = [];
      plan.forEach(function (p, i) { pick(banks[i], p[0], p[1], a).forEach(function (q) { qs.push({ q: q, t: p[0].t, rev: rev.indexOf(p[0]) >= 0 }); }); });
      if (!qs.length) { box.innerHTML = '<p class="panel">No questions found. Try a topic page instead.</p>'; return; }
      var before = {}; plan.forEach(function (p) { before[p[0].t] = p[0].st; });
      var h = '<div class="panel rq"><h2>Your practice set (' + qs.length + ' questions)</h2><p class="small muted">Mostly from your weak topics, at a level that suits your recent answers' + (rev.length ? ', plus a quick revision question from your strengths' : '') + '. Tap an option to check it.</p>';
      qs.forEach(function (x, k) {
        var q = x.q;
        h += '<article class="q" data-i="' + k + '"><p class="muted small">' + esc(R.tp[x.t][0]) + (x.rev ? ' · revision' : '') + '</p><p><b>Q' + (k + 1) + '.</b> ' + txt(q[1]) + '</p><ol class="opts">' +
          q[2].map(function (o, j) { return '<li><button type="button" class="opt" data-j="' + j + '"><span class="k">' + 'ABCDE'[j] + '</span> ' + txt(o) + '</button></li>'; }).join('') +
          '</ol><div class="ans" hidden></div></article>';
      });
      h += '<div id="rqres"></div></div>';
      box.innerHTML = h; box.scrollIntoView({ behavior: 'smooth' });
      var done = 0, right = 0;
      box.querySelectorAll('article.q').forEach(function (art) {
        var x = qs[+art.getAttribute('data-i')], q = x.q;
        art.querySelectorAll('.opt').forEach(function (b) {
          b.addEventListener('click', function () {
            if (b.disabled) return; var j = +b.getAttribute('data-j'), ok = j === q[3];
            art.querySelectorAll('.opt').forEach(function (bb, i) { bb.disabled = true; if (i === q[3]) bb.classList.add('right'); else if (i === j) bb.classList.add('wrong'); });
            var r = art.querySelector('.ans'); r.hidden = false; r.innerHTML = (ok ? '<b>Correct.</b> ' : '<b>Not quite.</b> Answer: ' + 'ABCDE'[q[3]] + '. ') + txt(q[4]) + (q[6] ? '<br><span class="small"><b>Shortcut:</b> ' + txt(q[6]) + '</span>' : '');
            var A = ans(); A[q[0]] = { pick: j, ok: ok, d: Date.now() }; saveAns(A);
            done++; if (ok) right++;
            if (done === qs.length) finish(qs, right, before);
          });
        });
      });
    }).catch(function () { box.innerHTML = '<p class="panel">Could not load questions. Check your connection and try again.</p>'; });
  }
  function finish(qs, right, before) {
    var X = stats(), msgs = [];
    Object.keys(before).forEach(function (t) {
      var o = X.T[t]; if (!o) return; var nm = esc(R.tp[t][0]);
      var lab = { weak: 'weak', work: 'needs work', strong: 'strength', 'new': 'not enough answers yet' };
      if (o.st !== before[t] && ({ 'new': 0, weak: 1, work: 2, strong: 3 })[o.st] > ({ 'new': 0, weak: 1, work: 2, strong: 3 })[before[t]]) msgs.push('🎉 <b>' + nm + '</b> moved up to <b>' + lab[o.st] + '</b> (' + o.acc + '% recently).');
      else msgs.push('<b>' + nm + '</b>: ' + o.acc + '% in your last ' + o.ln + ' answers (' + lab[o.st] + ').');
    });
    var el = document.getElementById('rqres');
    el.innerHTML = '<div class="panel" style="margin-top:12px"><h2>You got ' + right + ' of ' + qs.length + ' right</h2><ul>' + msgs.map(function (m) { return '<li>' + m + '</li>'; }).join('') + '</ul>' +
      '<p style="margin-top:10px"><button type="button" class="btn" data-again>Next set</button> <button type="button" class="btn ghost" data-upd>Update my report</button></p></div>';
    el.querySelector('[data-again]').addEventListener('click', function () { render(); var b = root.querySelector('[data-fix]'); if (b) b.click(); });
    el.querySelector('[data-upd]').addEventListener('click', function () { render(); window.scrollTo(0, 0); });
  }

  fetch('/assets/report.json').then(function (r) { return r.json(); }).then(function (j) { R = j; render(); })
    .catch(function () { root.innerHTML = '<p class="panel">Could not load your report. Please refresh the page.</p>'; });
  window.addEventListener('a2z-synced', function () { if (R) render(); });
})();
