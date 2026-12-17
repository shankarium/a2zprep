/* A2Z Prep "My preparation" dashboard: reads the a2z-* progress saved in this browser (synced to the account by auth.js) and /assets/my-prep.json. */
(function () {
  var root = document.getElementById('myprep');
  if (!root) return;
  var MY = 'a2z-myexams', M = null;
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function ls(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || 'null'); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pd(s) { var p = s.split('-'); return Date.UTC(+p[0], +p[1] - 1, +p[2]); }
  function today() { var n = new Date(); return Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); }
  function days(s) { return Math.round((pd(s) - today()) / 864e5); }
  function inDays(s, e) { var a = days(s), b = days(e || s); return a > 1 ? 'in ' + a + ' days' : a === 1 ? 'tomorrow' : a === 0 ? 'today' : b >= 0 ? 'on now' : ''; }
  function mine() { var m = ls(MY); return Array.isArray(m) ? m : []; }
  function codes() { var s = {}, o = []; mine().forEach(function (k) { var c = String(k).split('|')[0]; if (M.ex[c] && !s[c]) { s[c] = 1; o.push(c); } }); return o; }
  var KIND = { exam: 'Exam', app: 'Apply', res: 'Result or admit card' };

  function exams() {
    var cs = codes(), opts = Object.keys(M.ex).filter(function (c) { return cs.indexOf(c) < 0; }).sort(function (a, b) { return M.ex[a][0] < M.ex[b][0] ? -1 : 1; })
      .map(function (c) { return '<option value="' + c + '">' + esc(M.ex[c][0]) + '</option>'; }).join('');
    var add = '<div class="mp-add"><label class="f" for="mp-add">Add an exam<select id="mp-add"><option value="">Choose an exam…</option>' + opts + '</select></label>' +
      '<a class="btn ghost" href="/eligibility-checker/">Find exams that fit me</a></div>';
    if (!cs.length) return '<div class="panel"><h2>My exams</h2><p style="margin-top:6px">You haven\'t chosen any exams yet. Use the <a href="/eligibility-checker/">career and exam finder</a> to see which exams you can apply for, and tap "Add to my exams", or pick one here.</p>' + add + '</div>';
    return '<div class="panel"><h2>My exams</h2><div class="fres">' + cs.map(function (c) {
      var x = M.ex[c], d = x[6][0];
      return '<div class="fcard"><div class="top"><b><a href="' + x[1] + '">' + esc(x[0]) + '</a></b><button type="button" class="mp-rm" data-c="' + c + '" aria-label="Remove ' + esc(x[0]) + '">Remove</button></div>' +
        (d ? '<p><b>' + esc(KIND[d[5]] || 'Date') + (d[4] === 'official' ? ' ' + esc(inDays(d[0], d[1])) : '') + ':</b> ' + esc(d[3]) + ', ' + esc(d[2]) + (d[4] !== 'official' ? ' <span class="small muted">(' + (d[4] === 'tentative' ? 'tentative' : 'expected') + ')</span>' : '') + '</p>' : '<p class="small muted">No date announced yet. We add it as soon as the official notice is out.</p>') +
        weak(c) +
        '<p class="plinks"><a href="' + x[2] + '">Practice</a>' + (x[3] ? '<a href="' + x[3] + '">Mock test</a>' : '') + (x[4] ? '<a href="' + x[4] + '">Notes</a>' : '') + (x[5] ? '<a href="/tools/study-planner/?exam=' + c + '">Study plan</a>' : '') + '</p></div>';
    }).join('') + '</div>' + add + '</div>';
  }

  function weak(c) {
    var w = (ls('a2z-weak') || {})[c];
    return w && w.length ? '<p class="small"><b>Revise first:</b> ' + w.slice(0, 4).map(esc).join(' · ') + ' <a href="/today/#fix">Fix them now →</a></p>' : '';
  }

  function dates() {
    var all = [];
    codes().forEach(function (c) { M.ex[c][6].forEach(function (d) { all.push({ c: c, d: d }); }); });
    all.sort(function (a, b) { return a.d[0] < b.d[0] ? -1 : 1; });
    if (!all.length) return '';
    return '<div class="panel"><h2>Coming up for my exams</h2><ul class="clean mp-dates">' + all.slice(0, 8).map(function (x) {
      var d = x.d, p = d[0].split('-');
      return '<li><span class="mp-day">' + (d[4] === 'official' ? '<b>' + (+p[2]) + '</b> ' + MON[+p[1] - 1] : '<b>~</b> Not fixed') + '</span><span><b>' + esc(d[3]) + '</b><br><span class="small muted">' + esc(d[2]) + (d[4] === 'official' && inDays(d[0], d[1]) ? ' · ' + esc(inDays(d[0], d[1])) : '') + (d[4] !== 'official' ? ' · ' + (d[4] === 'tentative' ? 'tentative' : 'expected') : '') + '</span></span></li>';
    }).join('') + '</ul><p class="small" style="margin-top:8px"><a href="/upcoming-exams/">All upcoming exam dates →</a></p></div>';
  }

  function plan() {
    var p = ls('a2z-plan');
    if (!p || !p.code || !p.date) return '<div class="panel"><h2>Study plan</h2><p style="margin-top:6px">Make a free day-by-day timetable for your exam, tick tasks as you finish them, and your syllabus progress shows here. <a href="/tools/study-planner/">Make my study plan →</a></p></div>';
    var x = M.ex[p.code], n = x ? x[0] : p.code, left = days(p.date), pg = Array.isArray(p.pg) ? p.pg : null, pc = pg && pg[1] ? Math.round(pg[0] / pg[1] * 100) : 0;
    return '<div class="panel"><h2>Study plan: ' + esc(n) + '</h2><p style="margin-top:6px">Exam on ' + esc(new Date(pd(p.date)).getUTCDate() + ' ' + MON[new Date(pd(p.date)).getUTCMonth()] + ' ' + new Date(pd(p.date)).getUTCFullYear()) +
      (left > 0 ? ', ' + left + ' day' + (left > 1 ? 's' : '') + ' to go' : left === 0 ? ', today' : ', date passed') + '.</p>' +
      (pg ? '<div class="mp-bar" role="progressbar" aria-valuenow="' + pc + '" aria-valuemin="0" aria-valuemax="100"><span style="width:' + pc + '%"></span></div><p class="small">' + pg[0] + ' of ' + pg[1] + ' tasks done (' + pc + '% of your plan).</p>' : '<p class="small muted">Open your plan once to show your progress here.</p>') +
      '<p class="small"><a href="/tools/study-planner/?exam=' + esc(p.code) + '">Open my study plan →</a></p></div>';
  }

  function hists() {
    var o = [];
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf('a2z-mock-hist-') === 0) { var h = ls(k), s = k.slice(14); if (Array.isArray(h) && h.length) o.push({ s: s, h: h.filter(function (x) { return x && x.t; }) }); } } } catch (e) { }
    return o.filter(function (r) { return r.h.length; });
  }
  function pct(s, t) { return t ? Math.max(0, +s) / t * 100 : 0; }
  function rnd(x) { return Math.round(x); }

  // practice answers grouped: {code: {n, c, tp: {topic: [c, w]}}} and per-exam question counts
  function prac() {
    var a = ls('a2z-ans') || {}, by = {}, tot = {};
    Object.keys(M.qs).forEach(function (id) { var c = M.ec[M.qs[id][2]]; tot[c] = (tot[c] || 0) + 1; });
    Object.keys(a).forEach(function (id) {
      var q = M.qs[id]; if (!q || !a[id]) return;
      var c = M.ec[q[2]], t = M.tl[q[1]], b = by[c] = by[c] || { n: 0, c: 0, tp: {} };
      b.n++; if (a[id].ok) b.c++;
      var x = b.tp[t] = b.tp[t] || [0, 0]; x[a[id].ok ? 0 : 1]++;
    });
    return { by: by, tot: tot };
  }

  function summary() {
    var H = hists(), n = 0, sum = 0, best = 0, P = prac(), pn = 0, pc = 0;
    H.forEach(function (r) { r.h.forEach(function (x) { var p = pct(x.s, x.t); n++; sum += p; if (p > best) best = p; }); });
    Object.keys(P.by).forEach(function (c) { pn += P.by[c].n; pc += P.by[c].c; });
    var dq = ls('a2z-daily') || {}, ist = function (o) { return new Date(Date.now() + 330 * 6e4 + o * 864e5).toISOString().slice(0, 10); };
    var stk = dq.last === ist(0) || dq.last === ist(-1) ? (dq.streak || 0) : 0;
    if (!n && !pn && !stk) return '';
    var cell = function (k, v) { return '<div><dt>' + k + '</dt><dd>' + v + '</dd></div>'; };
    return '<div class="panel"><h2>My performance</h2><dl class="kv mp-kv" style="margin-top:8px">' +
      cell('Mock tests taken', n) + cell('Average mock score', n ? rnd(sum / n) + '%' : '–') + cell('Best mock score', n ? rnd(best) + '%' : '–') +
      cell('Practice answered', pn) + cell('Practice accuracy', pn ? rnd(pc / pn * 100) + '%' : '–') + cell('Daily quiz streak', stk + (stk === 1 ? ' day' : ' days')) +
      '</dl></div>';
  }

  // exams to give advice for: my exams, else exams of mocks taken or the study plan
  function targets() {
    var cs = codes();
    if (!cs.length) {
      var p = ls('a2z-plan'); if (p && p.code && M.ex[p.code]) cs.push(p.code);
      hists().forEach(function (r) { var m = M.mk[r.s]; if (m && M.ex[m[1]] && cs.indexOf(m[1]) < 0) cs.push(m[1]); });
    }
    return cs.slice(0, 4);
  }

  function focus(c, P) {
    var x = M.ex[c], name = x[0], att = 0, last = null, bestP = 0, G = {}, gorder = [];
    hists().forEach(function (r) {
      var m = M.mk[r.s]; if (!m || m[1] !== c) return;
      att += r.h.length; r.h.forEach(function (e) { if (e.at && (!last || e.at > last.at)) last = e; });
      r.h.forEach(function (e) { var p = pct(e.s, e.t); if (p > bestP) bestP = p; });
      if (!m[2]) return;
      // mocks of the same paper (same sections) are read together; prelims and mains stay apart
      var gk = m[2].join('|'), g = G[gk];
      if (!g) { g = G[gk] = { t: m[0].replace(/:?\s*Full Mock Test \d+$/i, ''), sec: {}, so: [], paper: 0, ng: 0, un: 0, qn: 0, nn: 0 }; gorder.push(gk); }
      r.h.slice(-3).forEach(function (e) {
        if (!Array.isArray(e.sec) || e.sec.length !== m[2].length) return;
        g.nn++; g.paper += e.t; g.ng += e.ng || 0; g.un += e.u || 0;
        e.sec.forEach(function (v, i) {
          var k = m[2][i], o = g.sec[k]; g.qn += v[0] + v[1] + v[2];
          if (!o) { o = g.sec[k] = { n: k, sc: 0, mx: 0, c: 0, w: 0, u: 0 }; g.so.push(k); }
          o.sc += Math.max(0, v[3]); o.mx += v[4]; o.c += v[0]; o.w += v[1]; o.u += v[2];
        });
      });
    });
    var gs = gorder.map(function (k) { return G[k]; }).filter(function (g) { return g.nn; }).sort(function (a, b) { return b.nn - a.nn; });
    gs.forEach(function (g) {
      g.ss = g.so.map(function (k) { var o = g.sec[k]; o.p = pct(o.sc, o.mx); o.share = g.paper ? o.mx / g.paper * 100 : 0; o.gain = g.paper ? (o.mx - o.sc) / g.paper * 100 : 0; return o; })
        .sort(function (a, b) { return b.gain - a.gain; });
    });
    var g0 = gs[0] || { ss: [], nn: 0, paper: 0, ng: 0, un: 0, qn: 0 }, ss = g0.ss, nn = g0.nn, paper = g0.paper, ng = g0.ng, un = g0.un, qn = g0.qn;
    // topics: mock topics for this exam plus practice topics
    var tp = {}, ts = (ls('a2z-tstat') || {})[c] || {}, pb = P.by[c];
    Object.keys(ts).forEach(function (t) { var v = ts[t]; tp[t] = { t: t, c: v[0], w: v[1] + v[2], r: v[3] }; });
    if (pb) Object.keys(pb.tp).forEach(function (t) { var o = tp[t] = tp[t] || { t: t, c: 0, w: 0, r: '' }; o.c += pb.tp[t][0]; o.w += pb.tp[t][1]; });
    var tl = Object.keys(tp).map(function (k) { var o = tp[k]; o.n = o.c + o.w; o.a = o.n ? o.c / o.n : 0; return o; });
    var weakT = tl.filter(function (o) { return o.n >= 3 && o.a < 0.6; }).sort(function (a, b) { return a.a - b.a || b.n - a.n; }).slice(0, 6);
    var strongT = tl.filter(function (o) { return o.n >= 3 && o.a >= 0.85; }).sort(function (a, b) { return b.n - a.n; }).slice(0, 5);
    var ed = x[6].filter(function (d) { return d[5] === 'exam' && d[4] === 'official'; })[0], left = ed ? days(ed[0]) : null;
    var tips = [];
    if (!att) tips.push(x[3] ? 'Take the <a href="' + x[3] + '">free ' + esc(name) + ' mock test</a>. Your marks by section will show here, with the section to work on first.' : 'There is no full mock test for this exam yet, so the advice below comes from your practice answers.');
    if (ss.length > 1 && ss[0].gain > 0) tips.push('Put most time into <b>' + esc(ss[0].n) + '</b>' + (gs.length > 1 ? ' in ' + esc(g0.t) : '') + '. You score ' + rnd(ss[0].p) + '% there, and it carries ' + rnd(ss[0].share) + '% of the marks, so it is where you can gain the most.');
    else if (ss.length === 1 && ss[0].p < 100) tips.push('Your recent mock scores average ' + rnd(ss[0].p) + '% of the marks.');
    if (weakT.length) tips.push('Revise these topics first, where you got fewer than 60% right: ' + weakT.map(function (o) { return (o.r ? '<a href="' + esc(o.r) + '">' + esc(o.t) + '</a>' : esc(o.t)) + ' <span class="small muted">(' + o.c + '/' + o.n + ')</span>'; }).join(' · ') + '.');
    if (nn && paper && ng / paper > 0.03) tips.push('Wrong answers cost you about <b>' + (Math.round(ng / nn * 10) / 10) + ' marks</b> a test. Answer only when you can rule out at least two options.');
    if (nn && qn && un / qn > 0.2) tips.push('You leave about ' + rnd(un / nn) + ' questions unattempted in each test. Go back to skipped questions before you submit.');
    var pn = pb ? pb.n : 0, tq = P.tot[c] || 0;
    if (tq && pn < Math.min(30, tq)) tips.push('Answer more <a href="' + x[2] + '">' + esc(name) + ' practice questions</a>. You have done ' + pn + ' of ' + tq + '.');
    var pl = ls('a2z-plan');
    if (x[5] && (!pl || pl.code !== c)) tips.push('<a href="/tools/study-planner/?exam=' + c + '">Make a day-by-day study plan</a>' + (weakT.length ? ' and put these topics first.' : '.'));
    if (!tips.length) tips.push('You are doing well. Keep taking a mock test every week and revise any topic where you slip.');
    var head = att ? 'Mock tests: ' + att + ' taken, ' + (last ? 'latest ' + rnd(pct(last.s, last.t)) + '%, ' : '') + 'best ' + rnd(bestP) + '%.' : 'No mock test taken yet for this exam.';
    if (pn) head += ' Practice: ' + rnd(pb.c / pn * 100) + '% right.';
    if (left !== null && left >= 0) head += ' Exam ' + (left === 0 ? 'today' : 'in ' + left + ' day' + (left > 1 ? 's' : '')) + '.';
    return '<div class="panel mp-focus"><h2>Where to focus for ' + esc(name) + '</h2><p class="small muted" style="margin-top:4px">' + head + '</p><ol>' + tips.map(function (t) { return '<li>' + t + '</li>'; }).join('') + '</ol>' +
      gs.map(function (g) { return '<h3>' + (gs.length > 1 ? esc(g.t) + ': marks' : 'Your marks') + ' by section <span class="small muted">(last ' + g.nn + ' mock' + (g.nn > 1 ? 's' : '') + ')</span></h3><div class="tscroll"><table><thead><tr><th>Section</th><th class="r">Share of paper</th><th class="r">Your score</th><th class="r">Accuracy</th><th>Progress</th></tr></thead><tbody>' +
        g.ss.map(function (o) { var at = o.c + o.w; return '<tr><td>' + esc(o.n) + '</td><td class="r">' + rnd(o.share) + '%</td><td class="r">' + rnd(o.p) + '%</td><td class="r">' + (at ? rnd(o.c / at * 100) + '%' : '–') + '</td><td><div class="mp-bar mp-sbar' + (o.p < 50 ? ' low' : '') + '"><span style="width:' + rnd(o.p) + '%"></span></div></td></tr>'; }).join('') +
        '</tbody></table></div>'; }).join('') +
      (strongT.length ? '<p class="small" style="margin-top:8px"><b>Strong topics:</b> ' + strongT.map(function (o) { return esc(o.t); }).join(' · ') + '</p>' : '') + '</div>';
  }

  function focusAll() {
    var cs = targets(), P = prac();
    if (!cs.length) return '';
    return cs.map(function (c) { return focus(c, P); }).join('');
  }

  function mocks() {
    var rows = hists();
    if (!rows.length) return '<div class="panel"><h2>Mock test scores</h2><p style="margin-top:6px">Your scores appear here after you finish a full mock test. <a href="/mock-tests/">Take a free mock test →</a></p></div>';
    var mc = codes();
    rows.sort(function (a, b) { var ia = M.mk[a.s] && mc.indexOf(M.mk[a.s][1]) >= 0 ? 0 : 1, ib = M.mk[b.s] && mc.indexOf(M.mk[b.s][1]) >= 0 ? 0 : 1; return ia - ib || b.h.length - a.h.length; });
    return '<div class="panel"><h2>Mock test scores</h2><div class="tscroll"><table><thead><tr><th>Mock test</th><th class="r">Tries</th><th class="r">Latest</th><th class="r">Best</th><th>Trend</th></tr></thead><tbody>' +
      rows.map(function (r) {
        var t = M.mk[r.s], last = r.h[r.h.length - 1], best = r.h.reduce(function (a, x) { return x.t && x.s / x.t > a.s / a.t ? x : a; }, r.h[0]);
        var pc = function (x) { return x.t ? Math.round(Math.max(0, x.s) / x.t * 100) + '%' : '–'; };
        var tr = r.h.length > 1 ? (last.s / last.t > r.h[r.h.length - 2].s / r.h[r.h.length - 2].t ? '↑ improving' : last.s / last.t < r.h[r.h.length - 2].s / r.h[r.h.length - 2].t ? '↓ lower than last time' : '→ same as last time') : 'First try';
        return '<tr><td>' + (t ? '<a href="/mock-tests/' + esc(r.s) + '/">' + esc(t[0]) + '</a>' : esc(r.s)) + '</td><td class="r">' + r.h.length + '</td><td class="r">' + esc(last.s) + ' / ' + esc(last.t) + ' <span class="small muted">(' + pc(last) + ', ' + esc(last.d) + ')</span></td><td class="r">' + pc(best) + '</td><td class="small">' + tr + '</td></tr>';
      }).join('') + '</tbody></table></div></div>';
  }

  function practice() {
    var a = ls('a2z-ans') || {}, by = {}, att = 0, cor = 0;
    Object.keys(a).forEach(function (id) { var s = M.qs[id]; if (s === undefined || !a[id]) return; s = s[0]; att++; if (a[id].ok) cor++; by[s] = by[s] || [0, 0]; by[s][0]++; if (a[id].ok) by[s][1]++; });
    if (!att) return '<div class="panel"><h2>Practice questions</h2><p style="margin-top:6px">Answer practice questions and your accuracy by subject shows here. <a href="/practice/">Start practising →</a></p></div>';
    var ss = Object.keys(by).sort(function (x, y) { return by[y][0] - by[x][0]; });
    return '<div class="panel"><h2>Practice questions</h2><dl class="kv" style="margin-top:8px"><div><dt>Answered</dt><dd>' + att + '</dd></div><div><dt>Correct</dt><dd>' + cor + '</dd></div><div><dt>Accuracy</dt><dd>' + Math.round(cor / att * 100) + '%</dd></div></dl>' +
      '<div class="tscroll" style="margin-top:10px"><table><thead><tr><th>Subject</th><th class="r">Answered</th><th class="r">Accuracy</th></tr></thead><tbody>' +
      ss.map(function (s) { var b = by[s], p = Math.round(b[1] / b[0] * 100); return '<tr><td>' + esc(M.sj[s]) + '</td><td class="r">' + b[0] + '</td><td class="r">' + p + '%' + (b[0] >= 5 && p < 50 ? ' <span class="small muted">· revise</span>' : '') + '</td></tr>'; }).join('') +
      '</tbody></table></div></div>';
  }

  function render() {
    root.innerHTML = summary() + focusAll() + exams() + dates() + plan() + mocks() + practice();
    var sel = document.getElementById('mp-add');
    if (sel) sel.addEventListener('change', function () { var c = sel.value; if (!c) return; var m = mine(); m.push(c + '|' + M.ex[c][0]); ls(MY, m); render(); });
  }

  root.addEventListener('click', function (e) {
    var b = e.target.closest('.mp-rm'); if (!b) return;
    var c = b.getAttribute('data-c'); ls(MY, mine().filter(function (k) { return String(k).split('|')[0] !== c; })); render();
  });
  if (document.documentElement.classList.contains('a2z-in')) { var n = document.querySelector('[data-mp-acct]'); if (n) n.textContent = 'Signed in: your dashboard is saved to your A2Z Prep account.'; }
  fetch('/assets/my-prep.json').then(function (r) { return r.json(); }).then(function (d) { M = d; render(); })
    .catch(function () { root.innerHTML = '<p class="panel">Could not load your dashboard. Please check your connection and reload.</p>'; });
})();
