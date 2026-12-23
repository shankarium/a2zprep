/* A2Z Prep: personal strengths and weaknesses report + adaptive weak-topic practice.
   Reads practice answers saved by site.js in localStorage 'a2z-ans' ({id: {pick, ok, d?}}). */
(function () {
  var root = document.getElementById('rep'); if (!root) return;
  var R = null, MIN = 5, LAST = 10, GOAL = 20;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  // question text: escape everything, then allow a few layout tags and turn a [[bars|title|a=1;b=2]] chart into words
  function txt(s) { return esc(s).replace(/&lt;(\/?(?:br|table|tr|td|th|b|i|u|sup|sub))&gt;/g, '<$1>').replace(/\[\[bars\|([^|\]]*)\|([^\]]*)\]\]/g, function (m, a, b) { return a + ': ' + b.split(';').map(function (x) { return x.replace('=', ' '); }).join(', ') + '. '; }).replace(/([^\s^])\^(?:\(((?:[^()]|\([^()]*\))*)\)|([−-]?(?:\d+|Δ?[A-Za-zα-ω∞])))/g, function (m, p, a, b) { return p + '<sup>' + (a || b) + '</sup>'; }).replace(/\n/g, '<br>'); }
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


  /* ---------- mock tests ---------- */
  function ls(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }
  function mocks() {
    var o = [];
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf('a2z-mock-hist-') === 0) { var h = ls(k), id = k.slice(14); if (Array.isArray(h) && h.length) o.push({ id: id, h: h.filter(function (x) { return x && x.t; }) }); } } } catch (e) { }
    return o.filter(function (m) { return m.h.length; }).sort(function (a, b) { return (b.h[b.h.length - 1].at || 0) - (a.h[a.h.length - 1].at || 0); });
  }
  function mockTopics() {
    var ts = ls('a2z-tstat') || {}, out = [];
    Object.keys(ts).forEach(function (c) { var t = ts[c] || {}; Object.keys(t).forEach(function (nm) { var v = t[nm], n = v[0] + v[1] + v[2]; if (n >= 3) out.push({ t: nm, r: v[3], c: v[0], n: n, p: pc(v[0], n) }); }); });
    return out;
  }
  function mockHtml() {
    var M = mocks(); if (!M.length) return '';
    var rows = M.slice(0, 8).map(function (m) {
      var h = m.h, l = h[h.length - 1], f = h[0], p = pc(Math.max(0, l.s), l.t), best = Math.max.apply(null, h.map(function (x) { return +x.s; }));
      var nm = (R.mk && R.mk[m.id]) || m.id.replace(/-/g, ' ');
      var tr = h.length > 1 ? (l.s - f.s >= 0 ? ' <span class="rup">▲ ' + Math.round((l.s - f.s) * 100) / 100 + ' since your first attempt</span>' : ' <span class="rdn">▼ ' + Math.round((f.s - l.s) * 100) / 100 + ' since your first attempt</span>') : '';
      return '<li><div class="rrow"><a href="/mock-tests/' + esc(m.id) + '/"><b>' + esc(nm) + '</b></a></div><div class="rrow">' + bar(p) + ' <b>' + l.s + '</b>/' + l.t + ' <span class="muted small">latest · best ' + best + ' · ' + h.length + ' attempt' + (h.length > 1 ? 's' : '') + '</span>' + tr + '</div>' +
        (l.ng > 0 ? '<div class="small muted">Negative marking cost ' + l.ng + ' marks last time.</div>' : '') + '</li>';
    }).join('');
    var mt = mockTopics(), mw = mt.filter(function (x) { return x.p < 50; }).sort(function (a, b) { return a.p - b.p; }).slice(0, 8);
    return '<div class="panel"><h2>Your mock tests</h2><ul class="clean rlist">' + rows + '</ul>' +
      (mw.length ? '<h3 style="margin-top:12px">Weak topics in your mock tests</h3><ul class="clean rlist">' + mw.map(function (x) { return '<li>' + (x.r ? '<a href="' + esc(x.r) + '">' + esc(x.t) + '</a>' : esc(x.t)) + ' <span class="muted small">' + x.c + ' of ' + x.n + ' right</span></li>'; }).join('') + '</ul>' : '') + '</div>';
  }

  /* ---------- report card image ---------- */
  function card(X, weak, strong) {
    var W = 1080, H = 1350, cv = document.createElement('canvas'); cv.width = W; cv.height = H; var g = cv.getContext('2d');
    var F = '-apple-system,Segoe UI,Roboto,Arial,sans-serif';
    g.fillStyle = '#0f1e4a'; g.fillRect(0, 0, W, H);
    g.fillStyle = '#ffffff'; g.fillRect(60, 60, W - 120, H - 120);
    g.fillStyle = '#0f1e4a'; g.font = '700 44px ' + F; g.fillText('A2Z Prep', 110, 150);
    g.fillStyle = '#64748b'; g.font = '500 30px ' + F; g.fillText('My practice report', 110, 200);
    var st = [['Answered', X.n], ['Accuracy', pc(X.c, X.n) + '%'], ['Strong topics', strong.length]];
    st.forEach(function (x, i) { var x0 = 110 + i * 290; g.fillStyle = '#f1f5f9'; g.fillRect(x0, 250, 260, 160); g.fillStyle = '#64748b'; g.font = '500 28px ' + F; g.fillText(x[0], x0 + 24, 300); g.fillStyle = '#0f172a'; g.font = '800 64px ' + F; g.fillText(String(x[1]), x0 + 24, 380); });
    var y = 470;
    function list(title, col, L) {
      if (!L.length) return; g.fillStyle = col; g.font = '700 36px ' + F; g.fillText(title, 110, y); y += 30;
      L.slice(0, 3).forEach(function (o) {
        var nm = R.tp[o.t][0]; if (nm.length > 30) nm = nm.slice(0, 29) + '…';
        g.fillStyle = '#0f172a'; g.font = '600 32px ' + F; g.fillText(nm, 110, y + 40);
        g.fillStyle = '#e2e8f0'; g.fillRect(110, y + 54, 700, 20); g.fillStyle = col; g.fillRect(110, y + 54, 7 * o.acc, 20);
        g.fillStyle = '#0f172a'; g.font = '700 32px ' + F; g.fillText(o.acc + '%', 840, y + 74); y += 92;
      }); y += 30;
    }
    list('Strengths', '#16a34a', strong); list('Working on', '#dc2626', weak);
    g.fillStyle = '#0f1e4a'; g.fillRect(60, H - 210, W - 120, 150);
    g.fillStyle = '#ffffff'; g.font = '700 38px ' + F; g.fillText('Get your free report: a2zprep.in/my-report', 110, H - 125);
    g.font = '500 26px ' + F; g.fillStyle = '#cbd5e1'; g.fillText('Free practice for every exam · @a2zprep.in', 110, H - 80);
    return cv;
  }
  function shareCard(X, weak, strong) {
    var cv = card(X, weak, strong);
    cv.toBlob(function (b) {
      if (!b) return;
      var f = null; try { f = new File([b], 'a2zprep-report.png', { type: 'image/png' }); } catch (e) { }
      if (f && navigator.canShare && navigator.canShare({ files: [f] })) { navigator.share({ files: [f], text: 'My A2Z Prep practice report. Get yours free: https://www.a2zprep.in/my-report/' }).catch(function () { }); return; }
      var u = URL.createObjectURL(b), a = document.createElement('a'); a.href = u; a.download = 'a2zprep-report.png'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 4000);
    }, 'image/png');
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
      h += '<div class="panel rhero"><h2>' + (X.n ? 'Keep going: ' + (GOAL - X.n) + ' more answers for a full report' : 'Not sure what to study? Start with a quick skill check') + '</h2>' +
        '<p>Tell us your education and interests, take a quick 10-question check or a detailed 50-question test on the subjects that matter for you, and get your strong and weak areas, the topics to study first and exams to look at.</p>' +
        (X.n ? '<div class="rprog">' + bar(Math.min(100, X.n / GOAL * 100)) + ' <b>' + X.n + ' / ' + GOAL + '</b> answers for your full report</div>' : '') +
        '<p style="margin-top:10px"><button type="button" class="btn" data-skill>Find out what to study</button> <a class="btn ghost" href="/practice/">Practise by exam</a></p></div><div id="rquiz"></div>';
    }
    if (!X.n) h += mockHtml();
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
      h += mockHtml();
      h += group('Weak topics: study these first', 'rw', weak, 'Fewer than half right in your recent answers.');
      h += group('Needs work', 'rm', work, '50 to 79% right. A little more practice moves these up.');
      h += group('Your strengths', 'rs', strong, '80% or more right in your recent answers.');
      if (fresh.length) h += '<details class="panel"><summary><b>Topics with too few answers to judge (' + fresh.length + ')</b></summary><p class="small muted">Answer at least ' + MIN + ' questions in a topic to get a label.</p><ul class="clean rlist">' + fresh.map(function (o) { var t = R.tp[o.t]; return '<li><a href="' + esc(t[2]) + '">' + esc(t[0]) + '</a> <span class="muted small">' + o.c + ' of ' + o.n + ' right</span></li>'; }).join('') + '</ul></details>';
      if (X.n >= GOAL && window.a2zShare) {
        var best = strong[0], s = 'My A2Z Prep practice report: ' + X.n + ' questions, ' + pc(X.c, X.n) + '% accuracy' + (best ? ', strongest topic ' + R.tp[best.t][0] + ' (' + best.acc + '%)' : '') + '. Get your free report: ' + location.origin + '/my-report/';
        h += '<div class="panel"><h2>Share your report card</h2><p class="small" style="margin-bottom:8px"><button type="button" class="btn" data-card>📸 Share report as image</button></p>' + window.a2zShare(s, 'Or share it as a link.', 'report') + '</div>';
      }
    }
    root.innerHTML = h;
    var cb = root.querySelector('[data-card]'); if (cb) cb.addEventListener('click', function () { shareCard(X, weak, strong); });
    var b = root.querySelector('[data-fix]'); if (b) b.addEventListener('click', function () { quiz(X, weak, work, strong); });
    var sk = root.querySelector('[data-skill]'); if (sk) sk.addEventListener('click', skill);
  }

  /* ---------- adaptive weak-topic practice ---------- */
  var cache = {};
  function bank(t) { if (cache[t]) return Promise.resolve(cache[t]); return fetch('/assets/qb/' + t + '.json').then(function (r) { return r.json(); }).then(function (j) { cache[t] = j; return j; }); }
  function pick(list, o, n, a) {
    // target level from recent accuracy: weak -> easy first, needs work -> moderate, strong -> hard
    var want = !o ? 1 : o.acc < 50 ? 0 : o.acc < 80 ? 1 : 2;
    var score = function (q) { var x = a[q[0]]; (q[7] || []).forEach(function (i) { x = x || a[i]; }); var s = x ? (x.ok ? 30 : 10) : 0; return s + Math.abs(q[5] - want) * 4 + Math.random() * 3; };
    return list.slice().sort(function (p, q) { return score(p) - score(q); }).slice(0, n);
  }
  function quiz(X, weak, work, strong) {
    window.a2zBusy = true;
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

  /* ---------- skill check: a few questions about you, then up to 10 questions, then advice ---------- */
  var QA = 'Quantitative Aptitude', RE = 'Reasoning', EN = 'English', GA = 'General Awareness & Science';
  var INT = {
    rail: ['Railway jobs', [QA, RE, GA]], ssc: ['SSC jobs', [QA, RE, EN, GA]], bank: ['Bank jobs', [QA, RE, EN]],
    def: ['Defence and police', [QA, RE, GA, EN]], psc: ['UPSC and state PSC', [GA, RE, QA]], teach: ['Teaching jobs', ['Child Development & Pedagogy', RE, GA]],
    med: ['Medical (NEET)', ['Biology', 'Chemistry', 'Physics']], eng: ['Engineering (JEE)', ['Mathematics', 'Physics', 'Chemistry']],
    law: ['Law (CLAT)', ['Legal Reasoning', EN, RE]], mba: ['MBA (CAT and others)', [QA, RE, EN]], school: ['School studies', [GA, QA, EN]]
  };
  var SHORT = { 'Quantitative Aptitude': 'Maths', 'General Awareness & Science': 'General Awareness', 'Child Development & Pedagogy': 'Child Development' };
  var EX = {
    rail: { 10: [['RRB Group D', '/rrb-group-d/']], 12: [['RRB NTPC (12th level)', '/rrb-ntpc/'], ['RRB Group D', '/rrb-group-d/']], g: [['RRB NTPC (Graduate)', '/rrb-ntpc/'], ['RRB Group D', '/rrb-group-d/']] },
    ssc: { 10: [['SSC GD Constable', '/ssc-gd/'], ['SSC MTS', '/ssc-mts/']], 12: [['SSC CHSL', '/ssc-chsl/'], ['SSC GD Constable', '/ssc-gd/']], g: [['SSC CGL', '/ssc-cgl/'], ['SSC CHSL', '/ssc-chsl/']] },
    bank: { g: [['IBPS PO', '/ibps-po/'], ['SBI PO', '/sbi-po/'], ['IBPS Clerk', '/ibps-clerk/']] },
    def: { 10: [['Agniveer', '/agniveer/'], ['SSC GD Constable', '/ssc-gd/']], 12: [['NDA', '/nda/'], ['Agniveer', '/agniveer/']], g: [['CDS', '/cds/'], ['SSC CGL (CPO)', '/ssc-cgl/']] },
    psc: { g: [['UPSC Civil Services', '/upsc-civil-services/'], ['State PSC exams', '/exams/']] },
    teach: { 12: [['CTET', '/ctet/'], ['KTET', '/ktet/']], g: [['CTET', '/ctet/'], ['KTET', '/ktet/']] },
    med: { 12: [['NEET UG', '/neet-ug/']] }, eng: { 12: [['JEE Main', '/jee-main/']] }, law: { 12: [['CLAT', '/clat/']], g: [['CLAT', '/clat/']] },
    mba: { g: [['CAT', '/cat/']] }, school: {}
  };
  // share of marks by subject in each exam's first stage (from the exam patterns on A2Z Prep's exam pages)
  var M = 'Maths', RS = 'Reasoning', E2 = 'English', G2 = 'General Awareness';
  var EXS = [
    ['RRB NTPC', '/rrb-ntpc/', '12', 'rail', [[G2, 40], [M, 30], [RS, 30]]],
    ['RRB Group D', '/rrb-group-d/', '10', 'rail', [[G2, 45], [RS, 30], [M, 25]]],
    ['SSC CGL', '/ssc-cgl/', 'g', 'ssc', [[RS, 25], [G2, 25], [M, 25], [E2, 25]]],
    ['SSC CHSL', '/ssc-chsl/', '12', 'ssc', [[E2, 25], [RS, 25], [M, 25], [G2, 25]]],
    ['SSC GD Constable', '/ssc-gd/', '10', 'def', [[RS, 25], [G2, 25], [M, 25], [E2, 25]]],
    ['IBPS PO', '/ibps-po/', 'g', 'bank', [[RS, 40], [M, 30], [E2, 30]]],
    ['IBPS Clerk', '/ibps-clerk/', 'g', 'bank', [[M, 35], [RS, 35], [E2, 30]]],
    ['NDA', '/nda/', '12', 'def', [[G2, 44], [M, 33], [E2, 22]]],
    ['CDS', '/cds/', 'g', 'def', [[E2, 33], [G2, 33], [M, 33]]],
    ['UPSC Civil Services (Prelims)', '/upsc-civil-services/', 'g', 'psc', [[G2, 100]]],
    ['CTET', '/ctet/', '12', 'teach', [['Child Development', 20], [E2, 40], [M, 20], [G2, 20]]],
    ['CLAT', '/clat/', '12', 'law', [[G2, 25], ['Legal Reasoning', 25], [E2, 20], [RS, 20], [M, 10]]],
    ['CAT', '/cat/', 'g', 'mba', [[E2, 35], [RS, 32], [M, 32]]],
    ['NEET UG', '/neet-ug/', '12', 'med', [['Biology', 50], ['Chemistry', 25], ['Physics', 25]]],
    ['JEE Main', '/jee-main/', '12', 'eng', [['Mathematics', 34], ['Physics', 33], ['Chemistry', 33]]]
  ];
  function suggest(P, p, ints) {
    var ok = { s: [], '10': ['10'], '12': ['10', '12'], g: ['10', '12', 'g'] }[p.ed] || [];
    var cand = EXS.filter(function (x) { return ok.indexOf(x[2]) >= 0; });
    var mine = cand.filter(function (x) { return ints.indexOf(x[3]) >= 0; });
    var pool = mine.length >= 2 ? mine : cand;
    var sc = pool.map(function (x) {
      var cov = 0, sum = 0; x[4].forEach(function (w) { if (P[w[0]] != null) { cov += w[1]; sum += w[1] * P[w[0]]; } });
      return { x: x, cov: cov, fit: cov ? Math.round(sum / cov) : 0 };
    }).filter(function (o) { return o.cov >= 60; }).sort(function (a, b) { return b.fit - a.fit || b.cov - a.cov; });
    return sc.slice(0, 3);
  }
  var STATE = /(Kerala|Tamil|Karnataka|Andhra|Telangana|Maharashtra|Gujarat|Rajasthan|Punjab|Haryana|Bihar|Jharkhand|Odisha|Bengal|Assam|Uttar|Uttarakhand|Himachal|Madhya|Chhattisgarh|Goa|Delhi|Kashmir|Manipur|Meghalaya|Tripura|Mizoram|Nagaland|Sikkim|Arunachal|Malayalam|Hindi)/i;
  function prof() { try { return JSON.parse(localStorage.getItem('a2z-profile') || '{}') || {}; } catch (e) { return {}; } }
  function skill() {
    window.a2zBusy = true;
    var box = document.getElementById('rquiz') || root, P = prof(), sel = P.int || [];
    var ed = [['s', 'Studying in school (Class 6–10)'], ['10', 'Passed Class 10'], ['12', 'Passed Class 12'], ['g', 'Graduate or above']];
    box.innerHTML = '<form class="panel rq skf"><h2>First, a little about you</h2><p class="small muted">Three quick questions so we pick the right questions for you. Saved only on this device.</p>' +
      '<fieldset><legend><b>1. Your education</b></legend>' + ed.map(function (x) { return '<label class="skopt"><input type="radio" name="ed" value="' + x[0] + '"' + (P.ed === x[0] ? ' checked' : '') + ' required> ' + x[1] + '</label>'; }).join('') + '</fieldset>' +
      '<fieldset><legend><b>2. What are you interested in?</b> <span class="small muted">(pick up to 3)</span></legend><div class="skgrid">' + Object.keys(INT).map(function (k) { return '<label class="skopt"><input type="checkbox" name="int" value="' + k + '"' + (sel.indexOf(k) >= 0 ? ' checked' : '') + '> ' + INT[k][0] + '</label>'; }).join('') + '</div></fieldset>' +
      '<fieldset><legend><b>3. How much time do you have?</b></legend>' +
      '<label class="skopt"><input type="radio" name="len" value="10"' + (P.len !== 50 ? ' checked' : '') + '> <span><b>Quick check: 10 questions</b> · about 10 minutes</span></label>' +
      '<label class="skopt"><input type="radio" name="len" value="50"' + (P.len === 50 ? ' checked' : '') + '> <span><b>Detailed test: 50 questions</b> · about 45 minutes, a much more accurate result</span></label></fieldset>' +
      '<p class="skerr small" hidden style="color:var(--bad,#dc2626)">Please pick your education and at least one interest.</p><p style="margin-top:10px"><button class="btn" type="submit">Start</button></p></form>';
    var f = box.querySelector('form');
    f.addEventListener('change', function (ev) { var c = f.querySelectorAll('input[name=int]:checked'); if (c.length > 3 && ev.target.name === 'int') ev.target.checked = false; });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var e1 = f.querySelector('input[name=ed]:checked'), ints = [].map.call(f.querySelectorAll('input[name=int]:checked'), function (x) { return x.value; });
      if (!e1 || !ints.length) { f.querySelector('.skerr').hidden = false; return; }
      var ln = f.querySelector('input[name=len]:checked'), p = { ed: e1.value, int: ints, len: ln && ln.value === '50' ? 50 : 10 }; try { localStorage.setItem('a2z-profile', JSON.stringify(p)); } catch (e) { }
      if (p.ed === 's' && ints.indexOf('school') < 0) ints.push('school');
      skillQs(box, p, ints);
    });
    box.scrollIntoView({ behavior: 'smooth' });
  }
  function skillQs(box, p, ints) {
    var areas = [];
    for (var r = 0; r < 4 && areas.length < 4; r++) ints.forEach(function (k) { var a = INT[k][1][r]; if (a && areas.indexOf(a) < 0 && R.sj.indexOf(a) >= 0 && areas.length < 4) areas.push(a); });
    var N = p.len || 10, fr = areas.length === 1 ? [1] : areas.length === 2 ? [.5, .5] : areas.length === 3 ? [.4, .3, .3] : [.3, .3, .2, .2];
    box.innerHTML = '<p class="panel">Picking your questions…</p>';
    var groups = [];  // [label, topic list, target]
    if (p.ed === 's') {  // school students: only the class-level topics, grouped as Maths, Science, Social Science and GK
      [['Maths', ['Mathematics'], .4], ['Science', ['Physics', 'Chemistry', 'Biology'], .3], ['Social Science and GK', [GA], .3]].forEach(function (g) {
        var ts = []; R.tp.forEach(function (t, i) { if (/^Class \d/.test(t[0]) && g[1].indexOf(R.sj[t[1]]) >= 0) ts.push(i); });
        groups.push([g[0], ts, Math.round(N * g[2])]);
      });
    } else areas.forEach(function (a, ai) {
      var si = R.sj.indexOf(a), ts = []; R.tp.forEach(function (t, i) { if (t[1] === si && !/^Class \d/.test(t[0]) && !STATE.test(t[0]) && !/\b(MP|UP|TN|AP)\b/.test(t[0])) ts.push(i); });
      groups.push([SHORT[a] || a, ts, Math.round(N * fr[ai])]);
    });
    var tot = groups.reduce(function (s, g) { return s + g[2]; }, 0); if (groups.length) groups[0][2] += N - tot;
    var plan = [];
    groups.forEach(function (g) { g[1].sort(function () { return Math.random() - .5; }); g[1] = g[1].slice(0, g[2] + 4); g[1].forEach(function (t) { plan.push(t); }); });
    Promise.all(plan.map(function (t) { return bank(t).catch(function () { return []; }); })).then(function () {
      var qs = [], A = ans(), seenQ = {};
      groups.forEach(function (g) {
        var pools = g[1].map(function (t) { var b = (cache[t] || []).filter(function (q) { return q[2].length >= 2; }); b.sort(function (x, y) { return (A[x[0]] ? 1 : 0) - (A[y[0]] ? 1 : 0) || Math.abs(x[5] - 1) - Math.abs(y[5] - 1) || Math.random() - .5; }); return { t: t, b: b }; });
        var got = 0, guard = 0;
        while (got < g[2] && guard++ < 400) {
          var moved = false;
          pools.forEach(function (pl) { if (got >= g[2]) return; var q = pl.b.shift(); while (q && seenQ[q[0]]) q = pl.b.shift(); if (q) { seenQ[q[0]] = 1; qs.push({ q: q, t: pl.t, area: g[0] }); got++; moved = true; } });
          if (!moved) break;
        }
      });
      var got = {}; qs.forEach(function (x) { got[x.area] = 1; });
      window.a2zSkillT0 = Date.now();
      var h = '<div class="panel rq"><h2>Your ' + qs.length + ' questions <span class="skcount small muted">· 0 answered</span></h2><p class="small muted">From ' + esc(Object.keys(got).join(', ')) + ', the subjects that matter for what you picked.</p>';
      qs.forEach(function (x, k) {
        var q = x.q;
        h += '<article class="q" data-i="' + k + '"><p class="muted small">' + esc(x.area) + ' · ' + esc(R.tp[x.t][0]) + '</p><p><b>Q' + (k + 1) + '.</b> ' + txt(q[1]) + '</p><ol class="opts">' +
          q[2].map(function (o, j) { return '<li><button type="button" class="opt" data-j="' + j + '"><span class="k">' + 'ABCDE'[j] + '</span> ' + txt(o) + '</button></li>'; }).join('') + '</ol><div class="ans" hidden></div></article>';
      });
      h += '<div id="rqres"></div></div>'; box.innerHTML = h; box.scrollIntoView({ behavior: 'smooth' });
      var done = 0, res = {};
      box.querySelectorAll('article.q').forEach(function (art) {
        var x = qs[+art.getAttribute('data-i')], q = x.q;
        art.querySelectorAll('.opt').forEach(function (b) {
          b.addEventListener('click', function () {
            if (b.disabled) return; var j = +b.getAttribute('data-j'), ok = j === q[3];
            art.querySelectorAll('.opt').forEach(function (bb, i) { bb.disabled = true; if (i === q[3]) bb.classList.add('right'); else if (i === j) bb.classList.add('wrong'); });
            var r = art.querySelector('.ans'); r.hidden = false; r.innerHTML = (ok ? '<b>Correct.</b> ' : '<b>Not quite.</b> Answer: ' + 'ABCDE'[q[3]] + '. ') + txt(q[4]);
            var A2 = ans(); A2[q[0]] = { pick: j, ok: ok, d: Date.now() }; saveAns(A2);
            var o = res[x.area] = res[x.area] || { c: 0, n: 0, miss: [] }; o.n++; if (ok) o.c++; else o.miss.push(x.t);
            ++done; var cc = box.querySelector('.skcount'); if (cc) cc.textContent = '· ' + done + ' of ' + qs.length + ' answered';
            if (done === qs.length) skillDone(res, p, ints, qs.length);
          });
        });
      });
    }).catch(function () { box.innerHTML = '<p class="panel">Could not load questions. Check your connection and try again.</p>'; });
  }
  function skillDone(res, p, ints, nq) {
    var mins = Math.max(1, Math.round((Date.now() - (window.a2zSkillT0 || Date.now())) / 60000)), tc = 0; Object.keys(res).forEach(function (k) { tc += res[k].c; });
    var areas = Object.keys(res).map(function (k) { return { a: k, p: pc(res[k].c, res[k].n), o: res[k] }; }).sort(function (x, y) { return x.p - y.p; });
    var weak = areas[0], best = areas[areas.length - 1];
    var P = {}; areas.forEach(function (x) { P[x.a] = x.p; }); var sug = suggest(P, p, ints);
    var miss = []; areas.forEach(function (x) { x.o.miss.forEach(function (t) { if (miss.indexOf(t) < 0) miss.push(t); }); });
    var h = '<div class="panel" style="margin-top:12px"><h2>Your result and what to do next</h2><p><b>' + tc + ' of ' + nq + ' correct</b> (' + pc(tc, nq) + '%) in about ' + mins + ' minute' + (mins > 1 ? 's' : '') + ' · ' + (Math.round(mins * 60 / nq)) + ' seconds a question on average.</p><ul class="clean rlist">' +
      areas.slice().reverse().map(function (x) { return '<li><div class="rrow"><b>' + esc(x.a) + '</b> <span>' + x.o.c + ' / ' + x.o.n + '</span></div>' + bar(x.p) + '</li>'; }).join('') + '</ul>' +
      '<h3 style="margin-top:14px">Study first</h3>' + (areas.length > 1 ? '<p><b>' + esc(weak.a) + '</b> needs the most work. Your strongest area is <b>' + esc(best.a) + '</b>.</p>' : '') +
      (miss.length ? '<ul>' + miss.slice(0, 5).map(function (t) { var T = R.tp[t]; return '<li>' + esc(T[0]) + ': ' + (T[3] ? '<a href="' + esc(T[3]) + '">read the notes</a> · ' : '') + '<a href="' + esc(T[2]) + '">practise</a></li>'; }).join('') + '</ul>' : '<p>All correct. Take a full mock test to find harder gaps.</p>') +
      (sug.length ? '<h3 style="margin-top:14px">Exams that suit your strengths</h3><p>You did best in <b>' + esc(best.a) + '</b>. These exams give a big share of marks to the subjects you scored well in:</p><ol>' +
        sug.map(function (o) { var x = o.x; return '<li><a href="' + x[1] + '"><b>' + esc(x[0]) + '</b></a> · your match ' + o.fit + '%<br><span class="small muted">Marks: ' + x[4].map(function (w) { return (w[0] === best.a ? '<b>' + esc(w[0]) + ' ' + w[1] + '%</b>' : esc(w[0]) + ' ' + w[1] + '%'); }).join(' · ') + '</span></li>'; }).join('') +
        '</ol><p class="small muted">Match = your score in each subject, weighted by how many marks that subject carries in the exam. Check eligibility (age, qualification) on each exam page.</p>'
        : (p.ed === 's' ? '<h3 style="margin-top:14px">For your class</h3><p><a href="/school/">Class 6 to 12 lessons and practice</a> · <a href="/kids/">Class 1 to 5 games</a></p>' : '')) +
      (nq < 50 ? '<p class="small muted">10 questions give a first idea. For a more accurate picture, take the detailed 50-question test.</p>' : '<p class="small muted">Your full report keeps getting sharper as you practise more.</p>') +
      '<p style="margin-top:10px"><button type="button" class="btn" data-upd>See my full report</button> <button type="button" class="btn ghost" data-again>Try again</button></p></div>';
    var el = document.getElementById('rqres'); el.innerHTML = h; el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    el.querySelector('[data-upd]').addEventListener('click', function () { window.a2zBusy = false; render(); window.scrollTo(0, 0); });
    el.querySelector('[data-again]').addEventListener('click', function () { skill(); });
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
    el.querySelector('[data-upd]').addEventListener('click', function () { window.a2zBusy = false; render(); window.scrollTo(0, 0); });
  }

  fetch('/assets/report.json').then(function (r) { return r.json(); }).then(function (j) { R = j; render(); if (location.hash === '#skill-check') skill(); })
    .catch(function () { root.innerHTML = '<p class="panel">Could not load your report. Please refresh the page.</p>'; });
  window.addEventListener('hashchange', function () { if (R && location.hash === '#skill-check') skill(); });
  window.addEventListener('a2z-synced', function () { if (R && !window.a2zBusy) render(); });
})();
