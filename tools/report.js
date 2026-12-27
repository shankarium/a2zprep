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
      h += '<div class="panel rhero"><h2>' + (X.n ? 'Keep going: ' + (GOAL - X.n) + ' more answers for a full report' : 'Not sure what to prepare for? Let’s find out') + '</h2>' +
        '<p>Tell us what you have studied and what sounds interesting. Then answer 10 questions at your level. You get exams that fit, their next dates, and what to study first.</p>' +
        (X.n ? '<div class="rprog">' + bar(Math.min(100, X.n / GOAL * 100)) + ' <b>' + X.n + ' / ' + GOAL + '</b> answers for your full report</div>' : '') +
        '<p style="margin-top:10px"><button type="button" class="btn" data-skill>Help me choose</button> <a class="btn ghost" href="/practice/">Practise by exam</a></p></div><div id="rquiz"></div>';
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
      var h = '<div class="panel rqz"><h2>Your practice set (' + qs.length + ' questions)</h2><p class="small muted">Mostly from your weak topics, at a level that suits your recent answers' + (rev.length ? ', plus a quick revision question from your strengths' : '') + '. Tap an option to check it.</p>';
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

  /* ---------- "Not sure? Help me choose": what you have studied, what you like, then questions at your level, then exams ---------- */
  // Questions come from /assets/skill/<level or stream>.json and exams from /assets/skill/exams.json (tools/skill_build.py)
  var SM = 'Maths', SR = 'Reasoning', SE = 'English', SG = 'General Awareness';
  var LVL = { s: 0, '10': 1, '12': 2, g: 3 }, LN = { s: 'school', '10': 'Class 10', '12': 'Class 12', g: 'graduate' };
  // interest: [label, lowest level its exams need, subjects to test, exams to name, what to say below that level or about it]
  var INT = {
    unsure: ['I’m not sure yet', '10', [SG, SR, SM, SE]],
    rail: ['Railway jobs', '10', [SG, SR, SM]], ssc: ['SSC and central govt jobs', '10', [SM, SR, SE, SG]],
    bank: ['Bank jobs', 'g', [SR, SM, SE], 'Bank exams need a degree.'],
    def: ['Defence and police', '10', [SG, SM, SE, SR]],
    psc: ['UPSC and State PSC', 'g', [SG, SR, SM, SE], 'UPSC and State PSC civil services exams need a degree.'],
    com: ['Commerce and CA', '12', ['Accounts', SM, 'Economics', SR], 'CA Foundation is taken after Class 12, though you can register for it after Class 10.'],
    teach: ['Teaching jobs', '12', [SE, 'Child Development', SM, SG], 'Teaching exams need Class 12 and a teaching course such as a D.El.Ed, or a degree with a B.Ed.'],
    med: ['Medical (NEET)', '12', ['Biology', 'Chemistry', 'Physics'], 'NEET UG is taken in or after Class 12, with Physics, Chemistry and Biology.'],
    eng: ['Engineering (JEE)', '12', ['Mathematics', 'Physics', 'Chemistry'], 'JEE is taken in or just after Class 12, with Physics and Maths.'],
    law: ['Law (CLAT)', '12', ['Legal Reasoning', SG, SE, SR], 'CLAT is taken in or after Class 12.'],
    mba: ['MBA (CAT and others)', 'g', [SE, SR, SM], 'MBA entrance exams need a degree, or the final year of one.']
  };
  var STREAM = { com: ['Accounts', 'Economics'], teach: ['Child Development'], med: ['Biology', 'Chemistry', 'Physics'], eng: ['Mathematics', 'Physics', 'Chemistry'], law: ['Legal Reasoning'] };
  // exams to name for each interest and level, best known first
  var OPT = {
    rail: { '10': ['GRPD'], '12': ['NTPC', 'GRPD'], g: ['NTPC', 'GRPD'] }, ssc: { '10': ['MTS', 'GD'], '12': ['CHSL', 'GD'], g: ['CGL', 'CHSL'] },
    bank: { g: ['IBPSPO', 'SBIPO', 'IBPSCL'] }, def: { '10': ['AGNI', 'GD'], '12': ['NDA', 'AGNI', 'GD'], g: ['CDS', 'GD'] }, psc: { g: ['UPSC', 'BPSC'] },
    com: { '10': ['CAF'], '12': ['CAF', 'CUET'], g: ['CAINT', 'CSEXE', 'CMAINT'] }, teach: { '12': ['CTET', 'KTET'], g: ['CTET', 'UPTET', 'KVSNVS'] },
    med: { '10': ['NEET'], '12': ['NEET'], g: ['NEET', 'NEETPG', 'NORCET'] }, eng: { '10': ['JEEM'], '12': ['JEEM'], g: ['GATE', 'ESE', 'SSCJE'] },
    law: { '10': ['CLAT'], '12': ['CLAT'], g: ['CLAT', 'CLATPG'] }, mba: { g: ['CAT', 'XAT', 'CMAT'] }, unsure: { '10': ['GD', 'GRPD', 'MTS'], '12': ['CHSL', 'NTPC', 'CUET'], g: ['CGL', 'IBPSPO', 'NTPC'] }
  };
  var X_ = null, SK = {};
  function skFile(f) { return SK[f] ? Promise.resolve(SK[f]) : fetch('/assets/skill/' + f + '.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { SK[f] = j; return j; }); }
  function prof() { try { return JSON.parse(localStorage.getItem('a2z-profile') || '{}') || {}; } catch (e) { return {}; } }
  function fits(k, ed) { return LVL[ed] >= LVL[INT[k][1]]; }
  // engineering for a graduate means GATE and similar, which need general subjects here, not Class 12 PCM
  function areasOf(k, ed) { return fits(k, ed) && !(k === 'eng' && ed === 'g') && !(k === 'com' && ed === '10') ? INT[k][2] : ((k === 'med' || k === 'eng') && ed === '10' ? ['Science', SM, SR, SE] : [SG, SR, SM, SE]); }
  function poolFor(a, ed, ints) {
    if (ed === 's') return 's';
    for (var i = 0; i < ints.length; i++) if (STREAM[ints[i]] && STREAM[ints[i]].indexOf(a) >= 0) return ints[i];
    return ed === 'g' && ints.length === 1 && ints[0] === 'mba' && a !== SG ? 'mba' : ed;
  }
  function skill() {
    window.a2zBusy = true;
    var box = document.getElementById('rquiz') || root, P = prof(), sel = P.int || [];
    var ed = [['s', 'Studying in Class 6 to 10'], ['10', 'Passed Class 10, or studying in Class 11 or 12'], ['12', 'Passed Class 12'], ['g', 'Graduate, or in the final year of a degree']];
    box.innerHTML = '<form class="panel rqz skf"><h2>First, a little about you</h2><p class="small muted">Three quick questions, so we ask at your level. Saved only on this device.</p>' +
      '<fieldset><legend><b>1. What have you studied?</b></legend>' + ed.map(function (x) { return '<label class="skopt"><input type="radio" name="ed" value="' + x[0] + '"' + (P.ed === x[0] ? ' checked' : '') + ' required> ' + x[1] + '</label>'; }).join('') + '</fieldset>' +
      '<fieldset class="skint"><legend><b>2. What sounds interesting?</b> <span class="small muted">(up to 2, or pick “I’m not sure yet”)</span></legend><div class="skgrid">' + Object.keys(INT).map(function (k) { return '<label class="skopt"><input type="checkbox" name="int" value="' + k + '"' + (sel.indexOf(k) >= 0 ? ' checked' : '') + '> ' + INT[k][0] + '</label>'; }).join('') + '</div></fieldset>' +
      '<fieldset><legend><b>3. How much time do you have?</b></legend>' +
      '<label class="skopt"><input type="radio" name="len" value="10"' + (P.len !== 50 ? ' checked' : '') + '> <span><b>Quick check: 10 questions</b> · about 10 minutes</span></label>' +
      '<label class="skopt"><input type="radio" name="len" value="50"' + (P.len === 50 ? ' checked' : '') + '> <span><b>Detailed test: 50 questions</b> · about 45 minutes, a much more accurate result</span></label></fieldset>' +
      '<p class="skerr small" hidden role="alert" style="color:var(--bad,#dc2626)">Please pick what you have studied.</p><p style="margin-top:10px"><button class="btn" type="submit">Start</button></p></form>';
    var f = box.querySelector('form');
    function sync() { var e1 = f.querySelector('input[name=ed]:checked'); f.querySelector('.skint').hidden = !!(e1 && e1.value === 's'); }
    sync();
    f.addEventListener('change', function (ev) {
      if (ev.target.name === 'int' && ev.target.checked) {
        if (ev.target.value === 'unsure') f.querySelectorAll('input[name=int]').forEach(function (x) { if (x !== ev.target) x.checked = false; });
        else { f.querySelector('input[value=unsure]').checked = false; if (f.querySelectorAll('input[name=int]:checked').length > 2) ev.target.checked = false; }
      }
      sync();
    });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var e1 = f.querySelector('input[name=ed]:checked'), ints = [].map.call(f.querySelectorAll('input[name=int]:checked'), function (x) { return x.value; });
      if (!e1) { f.querySelector('.skerr').hidden = false; return; }
      if (!ints.length || e1.value === 's') ints = ['unsure'];
      var ln = f.querySelector('input[name=len]:checked'), p = { ed: e1.value, int: ints, len: ln && ln.value === '50' ? 50 : 10 }; try { localStorage.setItem('a2z-profile', JSON.stringify(p)); } catch (e) { }
      skillQs(box, p, ints);
    });
    box.scrollIntoView({ behavior: 'smooth' });
  }
  function notes(p, ints) { return ints.filter(function (k) { return p.ed !== 's' && INT[k][3] && (!fits(k, p.ed) || k === 'teach' || (k === 'eng' && p.ed === 'g')); }).map(function (k) { return k === 'eng' && p.ed === 'g' ? 'JEE is for Class 12 students. After an engineering degree, look at GATE, UPSC ESE or SSC JE.' : INT[k][3]; }); }
  function skillQs(box, p, ints) {
    var N = p.len || 10, areas = [], left = [];
    if (p.ed === 's') areas = [SM, 'Science', SR];
    else ints.forEach(function (k, n) {   // a second interest is added only if all its subjects fit; otherwise we say it was left out
      var add = areasOf(k, p.ed).filter(function (a) { return areas.indexOf(a) < 0; });
      if (n && areas.length + add.length > (N === 50 ? 7 : 4)) left.push(k); else areas = areas.concat(add);
    });
    var share = N === 50 ? null : { 1: [10], 2: [5, 5], 3: [4, 3, 3], 4: [3, 3, 2, 2] }[areas.length];
    if (!share) { share = areas.map(function () { return Math.floor(N / areas.length); }); for (var z = 0; z < N - Math.floor(N / areas.length) * areas.length; z++) share[z]++; }
    box.innerHTML = '<p class="panel">Picking your questions…</p>';
    var used = ints.filter(function (k) { return left.indexOf(k) < 0; }), files = {};
    areas.forEach(function (a) { files[poolFor(a, p.ed, used)] = 1; });
    Promise.all([skFile('exams')].concat(Object.keys(files).map(skFile))).then(function () {
      X_ = SK.exams;
      var qs = [], A = ans();
      areas.forEach(function (a, ai) {
        var J = SK[poolFor(a, p.ed, used)], rows = (J.a[a] || []).slice(), by = {};
        rows.forEach(function (q, i) { (by[q[5]] = by[q[5]] || []).push([q, (A[q[0]] ? 100 : 0) + (N === 10 ? i / 4 : 0) + Math.random() * 12]); });   // new questions first; easier ones first in the quick check
        var ts = Object.keys(by); ts.forEach(function (t) { by[t].sort(function (x, y) { return x[1] - y[1]; }); }); ts.sort(function (x, y) { return by[x][0][1] - by[y][0][1]; });
        for (var r = 0, got = 0; got < share[ai] && r < 60; r++) ts.forEach(function (t) { var c = by[t][r]; if (c && got < share[ai]) { qs.push({ q: c[0], T: J.t[c[0][5]], area: a }); got++; } });
      });
      if (!qs.length) throw 0;
      window.a2zSkillT0 = Date.now();
      var nt = notes(p, ints), below = ints.filter(function (k) { return p.ed !== 's' && !fits(k, p.ed); });
      var h = '<div class="panel rqz">' + (nt.length ? '<p class="sknote">' + nt.map(esc).join(' ') + (below.length ? ' Until then, we’ll check you on subjects that ' + (p.ed === '10' ? 'Class 10' : 'Class 12') + ' pass exams use.' : '') + '</p>' : '') +
        '<h2>Your ' + qs.length + ' questions <span class="skcount small muted">· 0 answered</span></h2><p class="small muted">' + esc(areas.join(', ')) + (p.ed === 's' ? ', from Class 5 to 9 topics.' : ', at ' + ({ '10': 'Class 10', '12': 'Class 12', g: 'graduate' })[p.ed] + ' level.') + ' Skip nothing: a guess is fine.</p>' +
        (left.length ? '<p class="small muted">A quick check can’t cover ' + esc(left.map(function (k) { return INT[k][0]; }).join(' and ')) + ' as well. Take it again for that one, or pick the 50-question test.</p>' : '');
      qs.forEach(function (x, k) {
        var q = x.q;
        h += '<article class="q" data-i="' + k + '"><p class="muted small">' + esc(x.area) + ' · ' + esc(x.T[0]) + '</p><p><b>Q' + (k + 1) + '.</b> ' + txt(q[1]) + '</p><ol class="opts">' +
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
            var o = res[x.area] = res[x.area] || { c: 0, n: 0, miss: [] }; o.n++; if (ok) o.c++; else o.miss.push(x.T);
            ++done; var cc = box.querySelector('.skcount'); if (cc) cc.textContent = '· ' + done + ' of ' + qs.length + ' answered';
            if (done === qs.length) skillDone(res, p, ints, qs.length);
          });
        });
      });
    }).catch(function () { box.innerHTML = '<p class="panel">Could not load questions. Check your connection and try again.</p>'; });
  }
  /* An exam is matched only when every subject that carries 20% or more of its marks was tested, with enough questions for its size. */
  function suggest(res, p, ints) {
    var cand = X_.ex.filter(function (x) {
      if (LVL[p.ed] < LVL[x.l] || (x.k === 'JEEM' && p.ed === 'g')) return false;
      return x.w.every(function (w) { var o = res[w[0]]; return w[1] < 20 || (o && o.n >= Math.max(2, Math.round(w[1] / 15))); });
    }).map(function (x) {
      var cov = 0, sum = 0, c = 0, n = 0; x.w.forEach(function (w) { var o = res[w[0]]; if (o) { cov += w[1]; sum += w[1] * o.c / o.n; c += o.c; n += o.n; } });
      return { x: x, fit: Math.round(sum / cov * 100), c: c, n: n, mine: ints.indexOf(x.i) >= 0 };
    });
    var mine = cand.filter(function (o) { return o.mine; }), any = ints[0] === 'unsure' || !mine.length;
    // with equal scores, the exam nearest the student's own level comes first
    return (any ? cand : mine).sort(function (a, b) { return b.fit - a.fit || LVL[b.x.l] - LVL[a.x.l]; }).slice(0, 3);
  }
  function exLine(x) { return '<li><a href="' + x.u + '"><b>' + esc(x.n) + '</b></a> <span class="small muted">· Needs: ' + esc(x.q) + '</span><br><span class="small">' + esc(x.d.join('. ')) + '</span>'; }
  function skillDone(res, p, ints, nq) {
    var mins = Math.max(1, Math.round((Date.now() - (window.a2zSkillT0 || Date.now())) / 60000)), tc = 0; Object.keys(res).forEach(function (k) { tc += res[k].c; });
    var areas = Object.keys(res).map(function (k) { return { a: k, p: pc(res[k].c, res[k].n), o: res[k] }; }).sort(function (x, y) { return x.p - y.p; });
    var weak = areas[0], best = areas[areas.length - 1], level = weak.p === best.p, sug = p.ed === 's' ? [] : suggest(res, p, ints), low = pc(tc, nq) < 40;
    var miss = [], seen = {}; areas.forEach(function (x) { x.o.miss.forEach(function (T) { if (!seen[T[0]]) { seen[T[0]] = 1; miss.push(T); } }); });
    var named = {}; sug.forEach(function (o) { named[o.x.k] = 1; });
    // when the match is not from the family they picked, the family they picked still comes first
    var own = ints[0] === 'unsure' || !!ints.filter(function (k) { return !fits(k, p.ed); }).length || sug.some(function (o) { return o.mine; });
    var opts = []; if (p.ed !== 's') ints.forEach(function (k) { var o = (OPT[k] || {})[p.ed]; if (!o) return; o.forEach(function (c) { if (!named[c] && opts.length < 4) { named[c] = 1; opts.push(X_.al[c] || X_.ex.filter(function (x) { return x.k === c; })[0]); } }); });
    var below = ints.filter(function (k) { return p.ed !== 's' && !fits(k, p.ed); }), nt = notes(p, ints);
    var h = '<div class="panel" style="margin-top:12px"><h2>Your result and what to do next</h2><p><b>' + tc + ' of ' + nq + ' correct</b> (' + pc(tc, nq) + '%) in about ' + mins + ' minute' + (mins > 1 ? 's' : '') + '.' + (low ? ' That is a normal place to start from.' : '') + '</p><ul class="clean rlist">' +
      areas.slice().reverse().map(function (x) { return '<li><div class="rrow"><b>' + esc(x.a) + '</b> <span>' + x.o.c + ' / ' + x.o.n + '</span></div>' + bar(x.p) + '</li>'; }).join('') + '</ul>';
    var oh = opts.length ? '<h3 style="margin-top:14px">' + (sug.length && own ? 'Also worth a look' : below.length ? 'What you can aim for' : 'Exams for what you picked') + '</h3><ul class="skex">' + opts.map(function (x) { return exLine(x) + '</li>'; }).join('') + '</ul>' : '';
    if (nt.length) h += '<p class="sknote" style="margin-top:14px">' + nt.map(esc).join(' ') + '</p>';
    if (sug.length) {
      h += (own ? '' : oh) + '<h3 style="margin-top:14px">' + (!own ? 'These also fit your score' : below.length ? 'Until then, these fit you' : 'Exams to look at first') + '</h3><ol class="skex">' +
        sug.map(function (o) { return exLine(o.x) + '<br><span class="small muted">' + (nq >= 50 ? 'Your match: ' + o.fit + '%. ' : 'You got ' + o.c + ' of ' + o.n + ' right in its subjects. ') + 'Marks: ' + o.x.w.map(function (w) { return esc(w[0]) + ' ' + w[1] + '%'; }).join(', ') + '</span></li>'; }).join('') + '</ol>';
    } else if (p.ed !== 's' && !below.length) {
      h += '<p class="small muted" style="margin-top:14px">We haven’t given you a match, because this check didn’t cover every big subject of these exams.' + (ints.indexOf('com') >= 0 && p.ed !== '10' ? ' Business Laws, a quarter of CA Foundation, is new to most students.' : '') + '</p>';
    }
    if (own || !sug.length) h += oh;
    if (p.ed === 's') h += '<h3 style="margin-top:14px">For your class</h3><p><a href="/school/">Class 6 to 12 lessons and practice</a> · <a href="/olympiad/">Maths and Science olympiads</a> · <a href="/sainik-school-entrance-exam-aissee/">Sainik School entrance</a></p>';
    else h += '<p style="margin-top:10px"><a class="btn" href="/eligibility-checker/?q=' + ({ '10': '10', '12': '12', g: 'grad' })[p.ed] + '">See every exam you’re eligible for</a></p>';
    h += '<h3 style="margin-top:14px">Study first</h3>' + (areas.length > 1 && !level ? '<p><b>' + esc(weak.a) + '</b> needs the most work. Your strongest area is <b>' + esc(best.a) + '</b>.</p>' : '') +
      (miss.length ? '<ul>' + miss.slice(0, 5).map(function (T) { return '<li>' + esc(T[0]) + ': ' + (T[1] ? '<a href="' + esc(T[1]) + '">read the notes</a> · ' : '') + '<a href="' + esc(T[2]) + '">practise' + (T[3] ? ' in ' + esc(T[3]) + ' questions' : '') + '</a></li>'; }).join('') + '</ul>' : '<p>All correct. Take a full mock test to find harder gaps.</p>') +
      '<p class="small muted">' + (nq < 50 ? 'Ten questions give only a first idea. For a better picture, take the 50-question test.' : 'Match means your score in each subject, weighted by the marks that subject carries in the exam.') + ' Check your age on the exam page before you decide.</p>' +
      '<p style="margin-top:10px"><button type="button" class="btn ghost" data-upd>See my full report</button> <button type="button" class="btn ghost" data-again>Try again</button></p></div>';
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
