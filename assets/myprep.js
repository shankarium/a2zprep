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
    return w && w.length ? '<p class="small"><b>Revise first:</b> ' + w.slice(0, 4).map(esc).join(' · ') + '</p>' : '';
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

  function mocks() {
    var rows = [];
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf('a2z-mock-hist-') === 0) { var h = ls(k), s = k.slice(14); if (Array.isArray(h) && h.length) rows.push({ s: s, h: h }); } } } catch (e) { }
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
    Object.keys(a).forEach(function (id) { var s = M.qs[id]; if (s === undefined) return; att++; if (a[id].ok) cor++; by[s] = by[s] || [0, 0]; by[s][0]++; if (a[id].ok) by[s][1]++; });
    if (!att) return '<div class="panel"><h2>Practice questions</h2><p style="margin-top:6px">Answer practice questions and your accuracy by subject shows here. <a href="/practice/">Start practising →</a></p></div>';
    var ss = Object.keys(by).sort(function (x, y) { return by[y][0] - by[x][0]; });
    return '<div class="panel"><h2>Practice questions</h2><dl class="kv" style="margin-top:8px"><div><dt>Answered</dt><dd>' + att + '</dd></div><div><dt>Correct</dt><dd>' + cor + '</dd></div><div><dt>Accuracy</dt><dd>' + Math.round(cor / att * 100) + '%</dd></div></dl>' +
      '<div class="tscroll" style="margin-top:10px"><table><thead><tr><th>Subject</th><th class="r">Answered</th><th class="r">Accuracy</th></tr></thead><tbody>' +
      ss.map(function (s) { var b = by[s], p = Math.round(b[1] / b[0] * 100); return '<tr><td>' + esc(M.sj[s]) + '</td><td class="r">' + b[0] + '</td><td class="r">' + p + '%' + (b[0] >= 5 && p < 50 ? ' <span class="small muted">· revise</span>' : '') + '</td></tr>'; }).join('') +
      '</tbody></table></div></div>';
  }

  function render() {
    root.innerHTML = exams() + dates() + plan() + mocks() + practice();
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
