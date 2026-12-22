/* A2Z Prep study planner: builds a day-by-day timetable in the browser from /assets/planner.json */
(function () {
  var root = document.getElementById('planner');
  if (!root) return;
  var out = document.getElementById('pl-out'), D = null, KEY = 'a2z-plan';
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'], WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  function ls(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || 'null'); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pd(s) { var p = s.split('-'); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2], 12)); }
  function iso(d) { return d.toISOString().slice(0, 10); }
  function nice(d) { return WD[d.getUTCDay()] + ' ' + d.getUTCDate() + ' ' + MON[d.getUTCMonth()]; }
  function todayIso() { var n = new Date(); return iso(new Date(Date.UTC(n.getFullYear(), n.getMonth(), n.getDate(), 12))); }
  var $ = function (id) { return document.getElementById(id); };
  var exSel = $('pl-ex'), dateIn = $('pl-date'), hrsSel = $('pl-hrs'), offSel = $('pl-off'), hint = $('pl-hint');
  var st = ls(KEY) || {};
  st.done = st.done || {};

  fetch('/assets/planner.json').then(function (r) { return r.json(); }).then(function (d) {
    D = d;
    var q = (location.search.match(/[?&]exam=([A-Z0-9]+)/) || location.hash.match(/^#exam=([A-Z0-9]+)/) || [])[1];
    if (q && byCode(q)) { exSel.value = q; onExam(); if (st.code === q && st.date) { dateIn.value = st.date; hrsSel.value = st.hrs; offSel.value = st.off || ''; make(true); } }
    else if (st.code && byCode(st.code)) { exSel.value = st.code; dateIn.value = st.date; hrsSel.value = st.hrs; offSel.value = st.off || ''; onExam(true); make(true); }
  }).catch(function () { out.innerHTML = '<p class="panel">Could not load the planner. Please check your connection and reload.</p>'; });

  function byCode(c) { for (var i = 0; D && i < D.exams.length; i++) if (D.exams[i].c === c) return D.exams[i]; return null; }
  function onExam(keepDate) {
    var x = byCode(exSel.value);
    hint.textContent = '';
    if (!x) return;
    if (x.next) {
      if (!keepDate) dateIn.value = x.next[0];
      hint.textContent = 'On our exam calendar: ' + x.next[1] + ', ' + x.next[3] + (x.next[2] === 'official' ? '' : ' (tentative)') + '. Put in your own date from your admit card if you have it.';
    } else if (!keepDate) { dateIn.value = ''; hint.textContent = 'No exam date on our calendar yet: enter the date you are aiming for.'; }
  }
  exSel.addEventListener('change', function () { onExam(false); });
  $('pl-go').addEventListener('click', function () { make(); });
  $('pl-reset').addEventListener('click', function () {
    if (!confirm('Delete your study plan and all its ticks on this device?')) return;
    st = { done: {} }; ls(KEY, null); out.innerHTML = ''; exSel.value = ''; dateIn.value = ''; hint.textContent = '';
    if (location.search || /^#exam=/.test(location.hash)) history.replaceState(null, '', location.pathname);
  });

  function make(quiet) {
    var x = byCode(exSel.value);
    if (!x) { out.innerHTML = '<p class="panel">Choose your exam first.</p>'; exSel.focus(); return; }
    if (!dateIn.value) { out.innerHTML = '<p class="panel">Enter your exam date.</p>'; dateIn.focus(); return; }
    var hrs = +hrsSel.value, off = offSel.value, t0 = todayIso();
    st.code = x.c; st.date = dateIn.value; st.hrs = hrs; st.off = off; ls(KEY, st);
    // study days: today .. day before the exam
    var days = [], d = pd(t0), end = pd(dateIn.value);
    while (d < end) { if (off === '' || String(d.getUTCDay()) !== off) days.push(new Date(d)); d = new Date(d.getTime() + 864e5); }
    if (days.length < 2) { out.innerHTML = '<p class="panel">The exam date must be at least two days from today.</p>'; return; }
    // lessons, de-duplicated, with priority
    var weak = (ls('a2z-weak') || {})[x.c] || [], seen = {}, subs = [];
    x.subj.forEach(function (s) {
      var L = [];
      s.items.forEach(function (it, ii) {
        it.l.forEach(function (l) {
          if (seen[l[1]]) return; seen[l[1]] = 1;
          L.push({ t: l[0], u: l[1], s: s.n, w: it.w, o: L.length, weak: weak.indexOf(l[0]) >= 0 });
        });
      });
      L.sort(function (a, b) { return (b.weak - a.weak) || (b.w - a.w) || (a.o - b.o); });
      if (L.length) subs.push({ n: s.n, L: L });
    });
    var total = subs.reduce(function (a, s) { return a + s.L.length; }, 0);
    var N = days.length, R = N >= 10 ? Math.min(21, Math.max(2, Math.round(N * 0.15))) : 1, learn = N - R;
    var mockDays = {}, nm = 0;
    if ((x.mock || x.prac) && learn >= 10) for (var i = Math.ceil(learn / 3); i < learn; i += 7) { mockDays[i + 6 < learn ? i + 6 : -1] = 1; }
    delete mockDays[-1];
    for (var k in mockDays) nm++;
    var lessonDays = learn - nm, cap = Math.max(1, Math.floor(hrs * 60 / 45));
    var fit = Math.min(total, cap * lessonDays), dropped = total - fit;
    // keep the highest-priority lessons if there is not enough time
    if (dropped > 0) {
      var all = []; subs.forEach(function (s) { s.L.forEach(function (l) { all.push(l); }); });
      all.sort(function (a, b) { return (b.weak - a.weak) || (b.w - a.w) || (a.o - b.o); });
      var keep = {}; all.slice(0, fit).forEach(function (l) { keep[l.u] = 1; });
      subs.forEach(function (s) { s.L = s.L.filter(function (l) { return keep[l.u]; }); s.tot = s.L.length; });
    }
    subs = subs.filter(function (s) { return s.L.length; });
    subs.forEach(function (s) { s.tot = s.L.length; s.k = 0; });
    // interleave subjects in proportion to their size
    var seq = [];
    for (var n = 0; n < fit; n++) {
      var best = null;
      subs.forEach(function (s) { if (s.k < s.tot && (!best || s.k / s.tot < best.k / best.tot)) best = s; });
      seq.push(best.L[best.k++]);
    }
    // lay out days
    var plan = [], p = 0, left = lessonDays;
    for (var di = 0; di < N; di++) {
      var day = { d: days[di], t: [] };
      if (di < learn && mockDays[di]) {
        day.kind = 'mock';
        day.t.push({ k: 'm' + iso(days[di]), h: x.mock ? '<a href="' + x.mock + '">Full mock test</a>, timed, in one sitting' : 'Test day: <a href="' + x.prac + '">practice questions</a> from every subject against the clock (about one minute each)' });
        day.t.push({ k: 'r' + iso(days[di]), h: 'Go through every wrong and skipped answer; re-read the topics the result page lists as weak' });
      } else if (di < learn) {
        day.kind = 'learn';
        var nToday = Math.ceil((fit - p) / left); left--;
        var today = seq.slice(p, p + nToday); p += nToday;
        today.forEach(function (l) { day.t.push({ k: l.u, h: '<span class="pl-sub">' + esc(l.s) + '</span> <a href="' + l.u + '">' + esc(l.t) + '</a>' + (l.weak ? ' <span class="dz dz-md">weak in your mock</span>' : '') }); });
        if (today.length && x.prac) day.t.push({ k: 'p' + iso(days[di]), h: '<a href="' + x.prac + '">Practice questions</a> on today\'s topics (about 15 minutes per lesson)' });
        if (!today.length) day.t.push({ k: 'x' + iso(days[di]), h: 'Catch-up day: finish anything left from earlier days' });
      } else {
        day.kind = 'rev';
        var ri = di - learn;
        if (ri === R - 1 && R > 1) {
          day.t.push({ k: 'z' + iso(days[di]), h: 'Light revision of your short notes only. Check your admit card, ID proof and exam centre route; sleep early' });
        } else {
          var sub = subs.length ? subs[ri % subs.length] : null;
          if (sub) day.t.push({ k: 'v' + iso(days[di]), h: 'Revise <b>' + esc(sub.n) + '</b>: your short notes and the lessons you found hardest' });
          if (x.mock && ri % 2 === 0) day.t.push({ k: 'm' + iso(days[di]), h: '<a href="' + x.mock + '">Full mock test</a>, then review every mistake' });
          else if (x.prac) day.t.push({ k: 'p' + iso(days[di]), h: '<a href="' + x.prac + '">Mixed practice questions</a> against the clock' });
        }
      }
      plan.push(day);
    }
    render(x, plan, quiet, { N: N, total: total, fit: fit, dropped: dropped, nm: nm, R: R, cap: cap, hrs: hrs, weak: weak.length, t0: t0 });
  }

  function render(x, plan, quiet, m) {
    var keys = [], h = '';
    plan.forEach(function (d) { d.t.forEach(function (t) { keys.push(t.k); }); });
    var weeks = [];
    plan.forEach(function (d, i) { var w = Math.floor(i / 7); (weeks[w] = weeks[w] || []).push(d); });
    var t0 = m.t0;
    weeks.forEach(function (w, wi) {
      var cur = w.some(function (d) { return iso(d.d) === t0; }) || (wi === 0);
      var body = w.map(function (d) {
        var lab = d.kind === 'mock' ? 'Mock test day' : d.kind === 'rev' ? 'Revision' : 'Study';
        return '<div class="pl-day pl-' + d.kind + (iso(d.d) === t0 ? ' pl-today' : '') + '"><div class="pl-dh"><b>' + nice(d.d) + '</b><span class="small muted">' + lab + (iso(d.d) === t0 ? ' · today' : '') + '</span></div><ul>' +
          d.t.map(function (t) { return '<li><label><input type="checkbox" data-k="' + esc(t.k) + '"' + (st.done[t.k] ? ' checked' : '') + '> <span>' + t.h + '</span></label></li>'; }).join('') + '</ul></div>';
      }).join('');
      h += '<details class="panel pl-week"' + (cur ? ' open' : '') + '><summary><b>Week ' + (wi + 1) + '</b> <span class="muted small">' + nice(w[0].d) + ' – ' + nice(w[w.length - 1].d) + '</span> <span class="small pl-wp" data-w="' + wi + '"></span></summary>' + body + '</details>';
    });
    var warn = m.dropped > 0 ? '<p class="pl-warn">⚠️ With ' + m.hrs + ' hour' + (m.hrs > 1 ? 's' : '') + ' a day there is time for ' + m.fit + ' of the ' + m.total + ' lessons, so the plan keeps the most important topics from every subject. ' + (offSel.value !== '' ? 'Study on your day off or add' : 'Add') + ' an hour a day to cover everything.</p>' : '';
    out.innerHTML = '<div class="panel pl-sum"><h2>Your ' + esc(x.n) + ' plan</h2>' +
      '<div class="ljcount"><span><b>' + m.N + '</b><span>study days</span></span><span><b>' + m.fit + '</b><span>lessons</span></span><span><b>' + m.nm + '</b><span>' + (x.mock ? 'mock test days' : 'test days') + '</span></span><span><b>' + m.R + '</b><span>revision days at the end</span></span></div>' +
      warn + (m.weak ? '<p class="small">Topics you got wrong in your last ' + esc(x.n) + ' mock on this device are scheduled first.</p>' : '') +
      '<div class="pl-bar" aria-hidden="true"><i id="pl-bar"></i></div><p class="small" id="pl-prog"></p>' +
      '<p class="small muted">Lessons open in our <a href="' + x.book + '">free ' + esc(x.n) + ' study material</a>. Ticks are saved in this browser.</p></div>' + h +
      (window.a2zShare ? window.a2zShare('I made a free day-by-day study plan for ' + x.n + ' on A2Z Prep. Make yours: https://www.a2zprep.in/tools/study-planner/?exam=' + x.c, 'Share with friends preparing for the same exam.') : '');
    function prog() {
      var dn = keys.filter(function (k) { return st.done[k]; }).length;
      st.pg = [dn, keys.length]; ls(KEY, st);
      $('pl-bar').style.width = (keys.length ? Math.round(dn / keys.length * 100) : 0) + '%';
      $('pl-prog').textContent = dn + ' of ' + keys.length + ' tasks done (' + (keys.length ? Math.round(dn / keys.length * 100) : 0) + '%)';
      out.querySelectorAll('.pl-wp').forEach(function (el) {
        var w = weeks[+el.getAttribute('data-w')], a = 0, b = 0;
        w.forEach(function (d) { d.t.forEach(function (t) { b++; if (st.done[t.k]) a++; }); });
        el.textContent = a === b ? '✓ done' : a + '/' + b;
      });
    }
    out.querySelectorAll('input[data-k]').forEach(function (c) {
      c.addEventListener('change', function () { var k = c.getAttribute('data-k'); if (c.checked) st.done[k] = 1; else delete st.done[k]; ls(KEY, st); prog(); });
    });
    prog();
    if (!quiet) out.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
})();
