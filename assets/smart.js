/* A2Z Prep smart tools: today's plan with spaced repetition, fresh-number practice,
   worksheet maker, parent summary and friend challenges. All data stays in this browser
   (localStorage 'a2z-ans' is written by site.js: {id: {pick, ok, d}}). */
(function () {
  var DAY = 864e5, R = null;
  function $(s, r) { return (r || document).querySelector(s); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  // question text: escape everything, then allow a few layout tags and turn a [[bars|title|a=1;b=2]] chart into words
  function txt(s) { return esc(s).replace(/&lt;(\/?(?:br|table|tr|td|th|b|i|u|sup|sub))&gt;/g, '<$1>').replace(/\[\[bars\|([^|\]]*)\|([^\]]*)\]\]/g, function (m, a, b) { return a + ': ' + b.split(';').map(function (x) { return x.replace('=', ' '); }).join(', ') + '. '; }).replace(/([^\s^])\^(?:\(((?:[^()]|\([^()]*\))*)\)|([−-]?(?:\d+|Δ?[A-Za-zα-ω∞])))/g, function (m, p, a, b) { return p + '<sup>' + (a || b) + '</sup>'; }).replace(/\n/g, '<br>'); }
  function get(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } }
  function ans() { return get('a2z-ans', {}) || {}; }
  function inr(n) { return Number(n).toLocaleString('en-IN', { maximumFractionDigits: 2 }); }
  function rnd(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function shuffle(a, rng) { rng = rng || Math.random; a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rng() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function mulberry(s) { return function () { s |= 0; s = s + 0x6D2B79F5 | 0; var t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function today() { var d = new Date(Date.now() + 5.5 * 36e5); return d.toISOString().slice(0, 10); }
  function loadR() { return R ? Promise.resolve(R) : fetch('/assets/report.json').then(function (r) { return r.json(); }).then(function (j) { return (R = j); }); }
  var QC = {};
  function topicQs(t) { return QC[t] ? Promise.resolve(QC[t]) : fetch('/assets/qb/' + t + '.json').then(function (r) { return r.json(); }).then(function (rows) { return (QC[t] = rows.map(function (x) { return { id: x[0], q: x[1], o: x[2], a: x[3], e: x[4], t: t, al: x[7] || [] }; })); }); }
  function qById(id) { var t = R.q[id]; if (t == null) return Promise.resolve(null); return topicQs(t).then(function (L) { for (var i = 0; i < L.length; i++) if (L[i].id === id || L[i].al.indexOf(id) >= 0) return L[i]; return null; }); }
  function tname(t) { return R.tp[t] ? R.tp[t][0] : ''; }
  function topicHelp(q) { var tp = R && R.tp[q.t]; if (!tp) return ''; return '<p class="small sq-help">Still unsure? ' + (tp[3] ? '<a href="' + esc(tp[3]) + '">Read the ' + esc(tp[0]) + ' lesson</a> · ' : '') + '<a href="' + esc(tp[2]) + '">More ' + esc(tp[0]) + ' questions</a></p>'; }

  /* ---------- one-question-at-a-time quiz ---------- */
  function quiz(box, items, opt) {
    opt = opt || {}; var i = 0, score = 0;
    function next() {
      if (typeof items === 'function') { var it = items(i); if (!it) return done(); show(it); return; }
      if (i >= items.length) return done(); show(items[i]);
    }
    function show(q) {
      var n = typeof items === 'function' ? '' : ' of ' + items.length;
      box.innerHTML = '<div class="panel sq"><p class="small muted">Question ' + (i + 1) + n + (q.tag ? ' · ' + esc(q.tag) : '') + '</p><div class="sq-q">' + (q.html ? q.q : txt(q.q)) + '</div>' +
        '<div class="sq-o">' + q.o.map(function (o, j) { return '<button type="button" class="btn ghost" data-j="' + j + '">' + (q.html ? o : txt(o)) + '</button>'; }).join('') + '</div><div class="sq-f" aria-live="polite"></div></div>';
      box.querySelectorAll('.sq-o button').forEach(function (b) {
        b.onclick = function () {
          var j = +b.getAttribute('data-j'), ok = j === q.a; if (ok) score++;
          box.querySelectorAll('.sq-o button').forEach(function (x, k) { x.disabled = true; if (k === q.a) x.classList.add('sq-ok'); else if (k === j) x.classList.add('sq-no'); });
          if (opt.onAnswer) opt.onAnswer(q, ok, j);
          $('.sq-f', box).innerHTML = '<p><b>' + (ok ? '✅ Correct.' : '❌ Not quite. The answer is: ' + (q.html ? q.o[q.a] : txt(q.o[q.a]))) + '</b></p>' + (q.e ? '<p class="small">' + (q.html ? q.e : txt(q.e)) + '</p>' : '') +
            (!ok && opt.help ? opt.help(q) : '') + '<p class="rq-wrap"><button type="button" class="rq" onclick="a2zRQ(this)">⚑ Report an issue with this question</button></p>' +
            '<div class="btns"><button type="button" class="btn" id="sq-next">' + (opt.nextLabel || 'Next question') + '</button>' + (typeof items === 'function' ? '<button type="button" class="btn ghost" id="sq-stop">Finish</button>' : '') + '</div>';
          i++; var sim = $('#sq-sim', box); if (sim) sim.onclick = function () { show(opt.similar(q)); }; $('#sq-next', box).onclick = next; var st = $('#sq-stop', box); if (st) st.onclick = done; $('#sq-next', box).focus();
        };
      });
    }
    function done() { if (opt.onDone) opt.onDone(score, i); else box.innerHTML = '<div class="panel"><h3>Done: ' + score + ' / ' + i + '</h3></div>'; }
    next();
  }

  /* ---------- spaced repetition ---------- */
  var GAP = [1, 3, 7];
  function srSync() {
    var a = ans(), sr = get('a2z-sr', {}), now = Date.now(), ch = 0;
    Object.keys(a).forEach(function (id) {
      var x = a[id]; if (!x || x.ok !== false || R.q[id] == null) return;
      var e = sr[id], d = x.d || now;
      if (!e || (e.x && d > (e.t || 0))) { sr[id] = { b: 0, due: d + DAY, t: d }; ch++; }
    });
    if (ch) put('a2z-sr', sr);
    return sr;
  }
  function srAnswer(q, ok, j) {
    var sr = get('a2z-sr', {}), e = sr[q.id] || { b: 0 }, now = Date.now();
    if (ok) { e.b++; if (e.b >= 3) e.x = 1; else e.due = now + GAP[e.b] * DAY; } else { e.b = 0; e.x = 0; e.due = now + DAY; }
    e.t = now; sr[q.id] = e; put('a2z-sr', sr);
    var a = ans(); a[q.id] = { pick: j, ok: ok, d: now }; put('a2z-ans', a);
  }
  function weakTopics() {
    var a = ans(), T = {};
    Object.keys(a).forEach(function (id) { var t = R.q[id], x = a[id]; if (t == null || !x || x.ok === undefined) return; (T[t] = T[t] || []).push([x.d || 0, x.ok ? 1 : 0]); });
    return Object.keys(T).map(function (t) { var l = T[t].sort(function (p, q) { return q[0] - p[0]; }).slice(0, 10), c = l.reduce(function (s, p) { return s + p[1]; }, 0); return { t: +t, n: l.length, p: Math.round(c / l.length * 100) }; })
      .filter(function (o) { return o.n >= 5 && o.p < 70; }).sort(function (p, q) { return p.p - q.p; });
  }
  // weak topics from mock tests (newest mock first, mapped to practice topics) plus weak practice topics; up to 3
  function fixTopics() {
    var th = get('a2z-thist', {}), wk = get('a2z-weak', {}), a = ans(), out = [], seen = {}, mm = R.mm || {};
    Object.keys(wk).map(function (c) { var h = th[c] || {}, last = 0; Object.keys(h).forEach(function (t) { var l = h[t]; if (l.length && l[l.length - 1][0] > last) last = l[l.length - 1][0]; }); return { c: c, last: last }; })
      .sort(function (p, q) { return q.last - p.last; })
      .forEach(function (x) { (wk[x.c] || []).forEach(function (nm) { var i = mm[nm]; if (i == null || seen[i] || out.length >= 3) return; seen[i] = 1; var h = (th[x.c] || {})[nm] || []; out.push({ t: i, nm: nm, m: h[h.length - 1] }); }); });
    weakTopics().forEach(function (w) { if (out.length < 3 && !seen[w.t]) { seen[w.t] = 1; out.push({ t: w.t, w: w }); } });
    out.forEach(function (o) { var since = o.m ? o.m[0] : 0, c = 0, n = 0; Object.keys(a).forEach(function (id) { var x = a[id]; if (R.q[id] === o.t && x && x.ok !== undefined && (x.d || 0) > since) { n++; if (x.ok) c++; } }); o.c = c; o.n = n; });
    return out;
  }
  function fixLine(o) {
    var nm = tname(o.t), tp = R.tp[o.t] || [];
    var h = '<li><b>' + esc(o.nm || nm) + '</b>' + (o.nm && o.nm.toLowerCase() !== nm.toLowerCase() ? ' <span class="small muted">(practice: ' + esc(nm) + ')</span>' : '') + '<br><span class="small">';
    if (o.m) {
      var mp = o.m[2] ? Math.round(o.m[1] / o.m[2] * 100) : 0;
      h += 'Last mock: ' + o.m[1] + ' of ' + o.m[2] + ' right';
      if (o.n) { var pp = Math.round(o.c / o.n * 100); h += ' · Practice since: ' + o.c + ' of ' + o.n + ' (' + pp + '%)' + (o.n >= 3 ? (pp > mp ? ' <b class="fx-up">↑ improving</b>' : pp < mp ? ' <b class="fx-dn">↓ keep going</b>' : '') : ''); }
      else h += ' · not practised since';
    } else h += o.w.p + '% in your last ' + o.w.n + ' practice answers';
    return h + (tp[3] ? ' · <a href="' + esc(tp[3]) + '">Read the lesson</a>' : '') + '</span></li>';
  }
  function streakBump() {
    var s = get('a2z-plan-st', {}), d = today(), y = new Date(Date.parse(d) - DAY).toISOString().slice(0, 10);
    if (s.last === d) return s; s.streak = s.last === y ? (s.streak || 0) + 1 : 1; s.last = d; put('a2z-plan-st', s); return s;
  }
  function streakNow() { var s = get('a2z-plan-st', {}), d = today(), y = new Date(Date.parse(d) - DAY).toISOString().slice(0, 10); return s.last === d || s.last === y ? s.streak || 0 : 0; }

  function planPage(root) {
    loadR().then(function () {
      var sr = srSync(), now = Date.now(), ids = Object.keys(sr).filter(function (id) { return !sr[id].x && sr[id].due <= now; }).sort(function (p, q) { return sr[p].due - sr[q].due; });
      var tom = Object.keys(sr).filter(function (id) { return !sr[id].x && sr[id].due > now && sr[id].due <= now + DAY; }).length;
      var mastered = Object.keys(sr).filter(function (id) { return sr[id].x; }).length, FX = fixTopics(), ex = get('a2z-exam', null), st = streakNow();
      var cd = '';
      if (ex && ex.d) { var left = Math.ceil((Date.parse(ex.d) - Date.parse(today())) / DAY); cd = left >= 0 ? '<b>' + left + ' day' + (left === 1 ? '' : 's') + '</b> to ' + esc(ex.n || 'your exam') + ' <button type="button" class="linkbtn" id="ex-clear">change</button>' : ''; }
      if (!cd) cd = '<form id="ex-f" class="st-ex"><label>Exam <input name="n" placeholder="e.g. SSC CGL" maxlength="40" required></label><label>Date <input name="d" type="date" required></label><button class="btn ghost">Start countdown</button></form>';
      root.innerHTML =
        '<div class="st-top"><div class="panel"><p class="small muted">Daily plan streak</p><p class="st-big">🔥 ' + st + ' day' + (st === 1 ? '' : 's') + '</p></div><div class="panel"><p class="small muted">Exam countdown</p><div>' + cd + '</div></div><div class="panel"><p class="small muted">Mistakes fixed for good</p><p class="st-big">✔ ' + mastered + '</p></div></div>' +
        '<div class="st-steps">' +
        '<div class="panel"><h2>1. Review your mistakes <span class="small muted">(' + ids.length + ' due)</span></h2><p class="small">Questions you got wrong come back after 1 day, then 3, then 7. Get one right three times and it is fixed for good.</p>' + (ids.length ? '<button class="btn" type="button" id="go-sr">Review ' + Math.min(ids.length, 10) + ' questions</button>' : '<p>Nothing due today. ' + (tom ? tom + ' come back tomorrow.' : 'Answer practice questions and any you miss will appear here.') + '</p>') + '</div>' +
        '<div class="panel" id="fix"><h2>2. Fix your weak topics</h2>' + (FX.length ? '<p class="small">From your latest mock tests and practice answers.</p><ul class="clean fx-l">' + FX.map(fixLine).join('') + '</ul><button class="btn" type="button" id="go-wk">Practise ' + (FX.length > 1 ? '12' : '6') + ' questions on ' + (FX.length > 1 ? 'these topics' : 'this topic') + '</button>' : '<p class="small">No weak topic found yet. Take a <a href="/mock-tests/">mock test</a>, or answer at least 5 questions in a topic on any <a href="/practice/">practice page</a>, and your weakest topics show here with a practice set.</p>') + '</div>' +
        '<div class="panel"><h2>3. Today\'s daily quiz</h2><p class="small">10 questions, the same for everyone today.</p><a class="btn ghost" href="/daily-quiz/">Take the daily quiz</a></div>' +
        '<div class="panel"><h2>4. Learn something new</h2><p class="small">Try fresh-number questions that never repeat, or plan your whole syllabus to your exam date.</p><a class="btn ghost" href="/practice/fresh-numbers/">Fresh-number practice</a> <a class="btn ghost" href="/tools/study-planner/">Study planner</a></div></div>' +
        '<div id="sp-q"></div><div class="panel"><h2>Share your progress with a parent</h2><p class="small">Makes a private summary link (topics and accuracy only, no name) that you can send on WhatsApp.</p><div id="par-make"></div></div>';
      var f = $('#ex-f'); if (f) f.onsubmit = function (ev) { ev.preventDefault(); put('a2z-exam', { n: f.n.value.trim(), d: f.d.value }); planPage(root); };
      var c = $('#ex-clear'); if (c) c.onclick = function () { put('a2z-exam', null); planPage(root); };
      var box = $('#sp-q');
      function finish(score, n) { var s = streakBump(); box.innerHTML = '<div class="panel"><h2>Well done: ' + score + ' / ' + n + '</h2><p>🔥 Plan streak: ' + s.streak + ' day' + (s.streak === 1 ? '' : 's') + '. Come back tomorrow to keep it going.</p><button class="btn ghost" type="button" id="sp-back">Back to today\'s plan</button></div>'; $('#sp-back').onclick = function () { planPage(root); }; }
      var g = $('#go-sr'); if (g) g.onclick = function () {
        Promise.all(ids.slice(0, 10).map(qById)).then(function (L) { L = L.filter(Boolean).map(function (q) { return Object.assign({ tag: 'Review · ' + tname(q.t) }, q); }); quiz(box, L, { onAnswer: srAnswer, onDone: finish, help: topicHelp }); box.scrollIntoView({ behavior: 'smooth' }); });
      };
      var w = $('#go-wk'); if (w) w.onclick = function () {
        var per = FX.length > 1 ? Math.ceil(12 / FX.length) : 6;
        Promise.all(FX.map(function (o) { return topicQs(o.t); })).then(function (LL) {
          var a = ans(), set = [];
          LL.forEach(function (L) { var fresh = L.filter(function (q) { return !(a[q.id] && a[q.id].ok); }); set = set.concat(shuffle(fresh.length >= per ? fresh : L).slice(0, per).map(function (q) { return Object.assign({ tag: 'Weak topic · ' + tname(q.t) }, q); })); });
          quiz(box, shuffle(set).slice(0, 12), { onAnswer: srAnswer, onDone: finish, help: topicHelp }); box.scrollIntoView({ behavior: 'smooth' });
        });
      };
      if (w && location.hash === '#fix') w.click();
      parentMaker($('#par-make'));
    }).catch(function () { root.innerHTML = '<p class="panel">Could not load your plan. Please refresh the page.</p>'; });
  }

  /* ---------- parent summary ---------- */
  function enc(o) { return btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function dec(s) { return JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g, '+').replace(/_/g, '/'))))); }
  function parentMaker(el) {
    if (!el) return;
    loadR().then(function () {
      var a = ans(), n = 0, c = 0, wk = 0, now = Date.now(), T = {};
      Object.keys(a).forEach(function (id) { var x = a[id], t = R.q[id]; if (!x || x.ok === undefined) return; n++; if (x.ok) c++; if (x.d && now - x.d < 7 * DAY) wk++; if (t != null) { var o = T[t] = T[t] || [0, 0]; o[0]++; if (x.ok) o[1]++; } });
      if (n < 10) { el.innerHTML = '<p class="small muted">Answer at least 10 practice questions first.</p>'; return; }
      var L = Object.keys(T).filter(function (t) { return T[t][0] >= 5; }).map(function (t) { return [tname(t), Math.round(T[t][1] / T[t][0] * 100), T[t][0]]; });
      var weak = L.slice().sort(function (p, q) { return p[1] - q[1]; }).slice(0, 3), strong = L.slice().sort(function (p, q) { return q[1] - p[1]; }).filter(function (x) { return x[1] >= 70; }).slice(0, 3);
      var url = location.origin + '/parent/#d=' + enc({ n: n, c: c, w: wk, s: streakNow(), wk: weak, st: strong, at: today(), ex: get('a2z-exam', null) });
      el.innerHTML = '<div class="btns"><button type="button" class="btn ghost" id="par-copy">Copy parent link</button><a class="btn ghost" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent('My study progress on A2Z Prep: ' + url) + '">Send on WhatsApp</a></div>';
      $('#par-copy').onclick = function () { var b = this; (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () { b.textContent = 'Copied ✓'; }, function () { prompt('Copy this link', url); }); };
    });
  }
  function parentPage(root) {
    var m = location.hash.match(/d=([\w-]+)/); var D = null; try { D = m && dec(m[1]); } catch (e) { }
    if (!D) { root.innerHTML = '<div class="panel"><p>This page shows a student\'s progress summary. Ask your child to open <a href="/today/">Today\'s plan</a> on A2Z Prep and tap <b>Copy parent link</b>, then send it to you.</p></div>'; return; }
    var row = function (x) { return '<li><b>' + esc(x[0]) + '</b>: ' + x[1] + '% correct (' + x[2] + ' answered)</li>'; };
    root.innerHTML = '<div class="st-top"><div class="panel"><p class="small muted">Questions answered</p><p class="st-big">' + D.n + '</p></div><div class="panel"><p class="small muted">Overall accuracy</p><p class="st-big">' + Math.round(D.c / D.n * 100) + '%</p></div><div class="panel"><p class="small muted">This week</p><p class="st-big">' + D.w + '</p></div></div>' +
      '<div class="panel"><h2>Needs more practice</h2><ul>' + (D.wk.map(row).join('') || '<li>Not enough answers yet.</li>') + '</ul><h2>Doing well</h2><ul>' + (D.st.map(row).join('') || '<li>Keep practising: strengths show after 5+ answers in a topic.</li>') + '</ul>' +
      '<p class="small">Daily plan streak: ' + (D.s || 0) + ' day(s)' + (D.ex && D.ex.d ? ' · Exam: ' + esc(D.ex.n || '') + ' on ' + esc(D.ex.d) : '') + ' · Summary made on ' + esc(D.at) + '.</p>' +
      '<p class="small muted">This summary was created by the student from practice on A2Z Prep. It is a practice record, not an official score.</p></div>';
  }

  /* ---------- fresh-number generator ---------- */
  var r2 = function (x) { return Math.round(x * 100) / 100; };
  var G = {
    quant: ['Quantitative aptitude', [
      function () { var p = pick([5, 10, 12, 15, 20, 25, 30, 40]), y = rnd(4, 40) * 20; return { t: 'Percentage', q: 'What is ' + p + '% of ' + inr(y) + '?', a: r2(p * y / 100), w: p + '% of ' + y + ' = ' + y + ' × ' + p + ' ÷ 100 = ' + inr(r2(p * y / 100)) + '.' }; },
      function () { var p = pick([10, 20, 25, 30]); return { t: 'Percentage', q: 'A price rises by ' + p + '% and then falls by ' + p + '%. What is the net change?', a: -p * p / 100, u: '%', w: 'Net change = −p²/100 = −' + p + '² ÷ 100 = −' + (p * p / 100) + '% (a fall).' }; },
      function () { var P = rnd(2, 20) * 1000, r = pick([4, 5, 6, 8, 10, 12]), t = rnd(2, 5); return { t: 'Simple interest', q: 'Find the simple interest on ₹' + inr(P) + ' at ' + r + '% a year for ' + t + ' years.', a: P * r * t / 100, m: '₹', w: 'SI = P × R × T ÷ 100 = ' + inr(P) + ' × ' + r + ' × ' + t + ' ÷ 100 = ₹' + inr(P * r * t / 100) + '.' }; },
      function () { var P = rnd(1, 10) * 10000, r = pick([5, 10, 20]); var ci = r2(P * (Math.pow(1 + r / 100, 2) - 1)); return { t: 'Compound interest', q: 'Find the compound interest on ₹' + inr(P) + ' for 2 years at ' + r + '% a year, compounded yearly.', a: ci, m: '₹', w: 'Amount = ' + inr(P) + ' × (1 + ' + r + '/100)² = ₹' + inr(r2(P + ci)) + '. CI = Amount − P = ₹' + inr(ci) + '.' }; },
      function () { var cp = rnd(4, 50) * 20, p = pick([5, 10, 15, 20, 25, -10, -20]), sp = cp * (100 + p) / 100; return { t: 'Profit and loss', q: 'An article bought for ₹' + inr(cp) + ' is sold for ₹' + inr(sp) + '. Find the profit or loss per cent (loss as negative).', a: p, u: '%', w: (p >= 0 ? 'Profit' : 'Loss') + ' = ' + inr(Math.abs(sp - cp)) + '; % = ' + inr(Math.abs(sp - cp)) + ' ÷ ' + inr(cp) + ' × 100 = ' + Math.abs(p) + '%.' }; },
      function () { var mp = rnd(5, 60) * 20, d = pick([5, 10, 15, 20, 25]); return { t: 'Discount', q: 'The marked price is ₹' + inr(mp) + ' and the discount is ' + d + '%. Find the selling price.', a: mp * (100 - d) / 100, m: '₹', w: 'SP = ' + inr(mp) + ' × (100 − ' + d + ') ÷ 100 = ₹' + inr(mp * (100 - d) / 100) + '.' }; },
      function () { var a = rnd(1, 7), b = rnd(1, 7); if (a === b) b++; var k = rnd(2, 30) * 10, T = (a + b) * k; return { t: 'Ratio', q: '₹' + inr(T) + ' is shared in the ratio ' + a + ':' + b + '. Find the larger share.', a: Math.max(a, b) * k, m: '₹', w: 'Total parts = ' + (a + b) + '; one part = ' + inr(T) + ' ÷ ' + (a + b) + ' = ' + k + '; larger share = ' + Math.max(a, b) + ' × ' + k + ' = ₹' + inr(Math.max(a, b) * k) + '.' }; },
      function () { var s = pick([[10, 15, 6], [12, 24, 8], [20, 30, 12], [6, 12, 4], [15, 30, 10], [18, 36, 12], [12, 36, 9], [10, 40, 8], [20, 60, 15]]); return { t: 'Time and work', q: 'A can finish a job in ' + s[0] + ' days and B in ' + s[1] + ' days. In how many days can they finish it together?', a: s[2], u: ' days', w: 'Together = (A × B) ÷ (A + B) = ' + s[0] + ' × ' + s[1] + ' ÷ ' + (s[0] + s[1]) + ' = ' + s[2] + ' days.' }; },
      function () { var v = rnd(2, 8) * 18, L = rnd(2, 12) * 5 * v / 18; L = Math.round(L); var t = r2(L / (v * 5 / 18)); return { t: 'Trains', q: 'A train ' + L + ' m long runs at ' + v + ' km/h. How many seconds does it take to pass a pole?', a: t, u: ' s', w: 'Speed = ' + v + ' × 5/18 = ' + (v * 5 / 18) + ' m/s; time = ' + L + ' ÷ ' + (v * 5 / 18) + ' = ' + t + ' s.' }; },
      function () { var L = [rnd(20, 90), rnd(20, 90), rnd(20, 90), rnd(20, 90)], s = L.reduce(function (p, q) { return p + q; }, 0), x = 5 - s % 5; if (x === 5) x = 0; L.push(rnd(4, 18) * 5 + x); s += L[4]; return { t: 'Average', q: 'Find the average of ' + L.join(', ') + '.', a: s / 5, w: 'Sum = ' + s + '; average = ' + s + ' ÷ 5 = ' + (s / 5) + '.' }; }]],
    acc: ['Accountancy', [
      function () { var c = rnd(5, 50) * 10000, s = rnd(0, 5) * 5000, n = pick([4, 5, 8, 10]); if ((c - s) % n) s = 0; return { t: 'Depreciation (SLM)', q: 'A machine costs ₹' + inr(c) + ', scrap value ₹' + inr(s) + ', useful life ' + n + ' years. Find annual depreciation (straight line).', a: (c - s) / n, m: '₹', w: '(Cost − scrap) ÷ life = (' + inr(c) + ' − ' + inr(s) + ') ÷ ' + n + ' = ₹' + inr((c - s) / n) + '.' }; },
      function () { var c = rnd(1, 20) * 10000, r = pick([10, 20]), v = c * Math.pow(1 - r / 100, 2); return { t: 'Depreciation (WDV)', q: 'Asset cost ₹' + inr(c) + ', depreciation ' + r + '% a year on written-down value. Find the book value after 2 years.', a: r2(v), m: '₹', w: 'Year 1: ' + inr(c) + ' × ' + (1 - r / 100) + ' = ' + inr(c * (1 - r / 100)) + '; year 2: × ' + (1 - r / 100) + ' = ₹' + inr(r2(v)) + '.' }; },
      function () { var C = rnd(2, 20) * 50000, r = pick([5, 6, 8, 10, 12]), m = pick([12, 6, 9, 3]); return { t: 'Interest on capital', q: 'A partner\'s capital is ₹' + inr(C) + ' and interest on capital is ' + r + '% a year. Find the interest for ' + m + ' months.', a: C * r / 100 * m / 12, m: '₹', w: inr(C) + ' × ' + r + '% × ' + m + '/12 = ₹' + inr(C * r / 100 * m / 12) + '.' }; },
      function () { var p = [rnd(4, 20) * 3000, rnd(4, 20) * 3000, rnd(4, 20) * 3000], y = pick([2, 3]), av = (p[0] + p[1] + p[2]) / 3; return { t: 'Goodwill', q: 'Profits of the last three years: ₹' + p.map(inr).join(', ₹') + '. Find goodwill at ' + y + ' years\' purchase of average profit.', a: av * y, m: '₹', w: 'Average = ' + inr(p[0] + p[1] + p[2]) + ' ÷ 3 = ' + inr(av) + '; goodwill = ' + inr(av) + ' × ' + y + ' = ₹' + inr(av * y) + '.' }; },
      function () { var s = rnd(5, 40) * 10000, g = pick([20, 25, 30, 40]); return { t: 'Gross profit ratio', q: 'Revenue from operations ₹' + inr(s) + ', gross profit ₹' + inr(s * g / 100) + '. Find the gross profit ratio.', a: g, u: '%', w: 'GP ratio = GP ÷ revenue × 100 = ' + inr(s * g / 100) + ' ÷ ' + inr(s) + ' × 100 = ' + g + '%.' }; },
      function () { var cl = rnd(2, 20) * 10000, k = pick([1.5, 2, 2.5, 1.2, 1.8]); return { t: 'Current ratio', q: 'Current assets ₹' + inr(cl * k) + ', current liabilities ₹' + inr(cl) + '. Find the current ratio.', a: k, u: ':1', w: inr(cl * k) + ' ÷ ' + inr(cl) + ' = ' + k + ' : 1.' }; }]],
    cmaths: ['Commerce maths', [
      function () { var F = rnd(5, 50) * 1200, r = pick([6, 8, 9, 10, 12]), m = pick([2, 3, 4, 6]); return { t: 'Bill discounting', q: 'A bill of ₹' + inr(F) + ' is discounted ' + m + ' months before its legal due date at ' + r + '% a year. Find the banker\'s discount.', a: r2(F * r / 100 * m / 12), m: '₹', w: 'BD = F × r × t = ' + inr(F) + ' × ' + r + '% × ' + m + '/12 = ₹' + inr(r2(F * r / 100 * m / 12)) + '.' }; },
      function () { var d = pick([5, 8, 10, 12, 15]), mv = pick([80, 100, 120, 125, 150, 200, 250]); return { t: 'Stocks and shares', q: 'A ₹100 share paying ' + d + '% dividend is bought at ₹' + mv + '. Find the yield.', a: r2(d / mv * 100), u: '%', w: 'Yield = ' + d + ' ÷ ' + mv + ' × 100 = ' + r2(d / mv * 100) + '%.' }; },
      function () { var b = rnd(4, 50) * 1000, s = b + rnd(1, 20) * 1000, r = pick([5, 12, 18]); return { t: 'VAT', q: 'A dealer buys goods for ₹' + inr(b) + ' and sells them for ₹' + inr(s) + '. VAT ' + r + '%. Find VAT payable.', a: r2((s - b) * r / 100), m: '₹', w: 'Output tax ' + inr(s * r / 100) + ' − input tax ' + inr(b * r / 100) + ' = ₹' + inr(r2((s - b) * r / 100)) + '.' }; },
      function () { var a = rnd(5, 20) * 10, r = pick([80, 90]); return { t: 'Learning curve', q: 'The first unit takes ' + a + ' hours; learning rate ' + r + '%. Find the cumulative average time per unit for 4 units.', a: r2(a * r * r / 10000), u: ' h', w: a + ' × ' + r / 100 + ' × ' + r / 100 + ' = ' + r2(a * r * r / 10000) + ' hours.' }; },
      function () { var p = rnd(-5, 9), q = rnd(-5, 9), s = rnd(-5, 9), t = rnd(-5, 9); return { t: 'Determinants', q: 'Find |' + p + ' ' + q + '; ' + s + ' ' + t + '|.', a: p * t - q * s, w: '(' + p + ')(' + t + ') − (' + q + ')(' + s + ') = ' + (p * t - q * s) + '.' }; },
      function () { var n = rnd(5, 10), r = rnd(2, 4), f = function (k) { return k <= 1 ? 1 : k * f(k - 1); }; var v = f(n) / f(r) / f(n - r); return { t: 'Combinations', q: 'Find ' + n + 'C' + r + ' (ways to choose ' + r + ' from ' + n + ').', a: v, w: n + '! ÷ (' + r + '! × ' + (n - r) + '!) = ' + v + '.' }; }]]
  };
  function genItem(cat) {
    var f = typeof cat === 'function' ? cat : pick(G[cat][1]), x = f();
    var fm = function (v) { return (x.m || '') + inr(v) + (x.u || ''); }, a = x.a, set = [a], k = 0;
    var deltas = [a * 1.1, a * 0.9, a * 1.2, a * 0.8, a + 1, a - 1, a * 2, a / 2, -a];
    while (set.length < 4 && k < 40) { var d = r2(pick(deltas)); if (Number.isInteger(a)) d = Math.round(d); if (set.indexOf(d) < 0) set.push(d); k++; }
    while (set.length < 4) set.push(a + set.length * 3);
    set = shuffle(set);
    return { tag: x.t, q: x.q, o: set.map(fm), a: set.indexOf(a), e: 'Working: ' + x.w, f: f };
  }
  function genPage(root) {
    var cats = Object.keys(G);
    root.innerHTML = '<div class="btns" role="group" aria-label="Topic">' + cats.map(function (c, i) { return '<button type="button" class="btn ' + (i ? 'ghost' : '') + '" data-c="' + c + '">' + G[c][0] + '</button>'; }).join('') + '</div><p class="small muted" id="gen-s" aria-live="polite"></p><div id="gen-q"></div>';
    var right = 0, tot = 0;
    function start(c) {
      root.querySelectorAll('[data-c]').forEach(function (b) { b.classList.toggle('ghost', b.getAttribute('data-c') !== c); });
      right = tot = 0; $('#gen-s').textContent = '';
      quiz($('#gen-q'), function () { return genItem(c); }, { nextLabel: 'New question (fresh numbers)', help: function () { return '<p class="small sq-help">Read the working above, then try the same kind of question with new numbers. <button type="button" class="btn ghost" id="sq-sim">Try a similar one</button></p>'; }, similar: function (q) { return genItem(q.f); }, onAnswer: function (q, ok) { tot++; if (ok) right++; $('#gen-s').textContent = 'This session: ' + right + ' / ' + tot + ' correct'; }, onDone: function (s, n) { $('#gen-q').innerHTML = '<div class="panel"><h3>Session done: ' + right + ' / ' + tot + '</h3><button class="btn" type="button" id="gen-again">Keep going</button></div>'; $('#gen-again').onclick = function () { start(c); }; } });
    }
    root.querySelectorAll('[data-c]').forEach(function (b) { b.onclick = function () { start(b.getAttribute('data-c')); }; });
    start(cats[0]);
  }

  /* ---------- topic pickers ---------- */
  function picker(el, cb) {
    loadR().then(function () {
      var sjs = R.sj.map(function (s, i) { return '<option value="' + i + '">' + esc(s) + '</option>'; }).join('');
      el.innerHTML = '<label>Subject <select id="pk-s">' + sjs + '</select></label> <label>Topic <select id="pk-t"></select></label>';
      function fill() { var s = +$('#pk-s', el).value; $('#pk-t', el).innerHTML = R.tp.map(function (t, i) { return [t, i]; }).filter(function (x) { return x[0][1] === s; }).map(function (x) { return '<option value="' + x[1] + '">' + esc(x[0][0]) + '</option>'; }).join(''); if (cb) cb(); }
      $('#pk-s', el).onchange = fill; $('#pk-t', el).onchange = cb || null; fill();
    });
  }

  /* ---------- worksheet maker ---------- */
  function wsPage(root) {
    root.innerHTML = '<div class="panel ws-hide"><form id="ws-f" class="ws-f"><div id="ws-pk"></div><label>Or fresh-number set <select id="ws-g"><option value="">(use the topic above)</option>' + Object.keys(G).map(function (c) { return '<option value="' + c + '">' + G[c][0] + '</option>'; }).join('') + '</select></label>' +
      '<label>Questions <select id="ws-n"><option>10</option><option selected>15</option><option>20</option><option>25</option></select></label><label>Title <input id="ws-title" maxlength="60" placeholder="Class test"></label><label><input type="checkbox" id="ws-k" checked> Answer key with working</label>' +
      '<div class="btns"><button class="btn" type="submit">Make worksheet</button><button class="btn ghost" type="button" id="ws-p" disabled>Print or save as PDF</button></div></form></div><div id="ws-out"></div>';
    picker($('#ws-pk'));
    $('#ws-p').onclick = function () { document.body.classList.add('ws-on'); window.print(); };
    $('#ws-f').onsubmit = function (ev) {
      ev.preventDefault(); var n = +$('#ws-n').value, g = $('#ws-g').value, t = +$('#pk-t').value, title = $('#ws-title').value.trim();
      (g ? Promise.resolve({ name: G[g][0], L: Array.from({ length: n }, function () { return genItem(g); }) }) : topicQs(t).then(function (L) { return { name: tname(t), L: shuffle(L).slice(0, n) }; })).then(function (W) {
        var abc = 'abcd', qs = W.L.map(function (q, i) { return '<li><div>' + (q.html ? q.q : txt(q.q)) + '</div><ol class="ws-o" type="a">' + q.o.map(function (o) { return '<li>' + (q.html ? o : txt(o)) + '</li>'; }).join('') + '</ol></li>'; }).join('');
        var key = $('#ws-k').checked ? '<div class="ws-key"><h2>Answer key</h2><ol>' + W.L.map(function (q) { return '<li><b>(' + abc[q.a] + ') ' + (q.html ? q.o[q.a] : txt(q.o[q.a])) + '</b>' + (q.e ? '<br><span class="small">' + txt(q.e) + '</span>' : '') + '</li>'; }).join('') + '</ol></div>' : '';
        $('#ws-out').innerHTML = '<div class="ws-sheet"><h1>' + esc(title || W.name + ' worksheet') + '</h1><p class="ws-meta">Topic: ' + esc(W.name) + ' · ' + W.L.length + ' questions · Name: ____________ Class: ______ Date: ________</p><ol class="ws-q">' + qs + '</ol>' + key + '<p class="small muted">Made with A2Z Prep (www.a2zprep.in) · original practice questions</p></div>';
        $('#ws-p').disabled = false; $('#ws-out').scrollIntoView({ behavior: 'smooth' });
      });
    };
  }

  /* ---------- friend challenge ---------- */
  function chPage(root) {
    var h = {}; location.hash.slice(1).split('&').forEach(function (kv) { var p = kv.split('='); if (p[0]) h[p[0]] = decodeURIComponent(p[1] || ''); });
    loadR().then(function () {
      if (h.t && R.tp[+h.t]) {
        var t = +h.t, seed = +h.s || 1, who = (h.n || 'A friend').slice(0, 30);
        root.innerHTML = '<div class="panel"><h2>' + esc(who) + ' challenges you</h2><p>10 questions on <b>' + esc(tname(t)) + '</b>. Everyone with this link gets the same questions.</p><button class="btn" type="button" id="ch-go">Start the challenge</button></div><div id="ch-q"></div>';
        $('#ch-go').onclick = function () {
          topicQs(t).then(function (L) {
            var set = shuffle(L.slice().sort(function (p, q) { return p.id < q.id ? -1 : 1; }), mulberry(seed)).slice(0, 10);
            quiz($('#ch-q'), set, { onAnswer: srAnswer, help: topicHelp, onDone: function (sc, n) {
              var link = location.href, msg = 'I scored ' + sc + '/' + n + ' on the ' + tname(t) + ' challenge on A2Z Prep. Can you beat me? ' + link;
              $('#ch-q').innerHTML = '<div class="panel"><h2>You scored ' + sc + ' / ' + n + '</h2><p>Send the same challenge back, or to your group.</p><div class="btns"><a class="btn" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent(msg) + '">Share on WhatsApp</a><button class="btn ghost" type="button" id="ch-cp">Copy message</button><a class="btn ghost" href="/challenge/">Make your own challenge</a></div></div>';
              $('#ch-cp').onclick = function () { var b = this; (navigator.clipboard ? navigator.clipboard.writeText(msg) : Promise.reject()).then(function () { b.textContent = 'Copied ✓'; }, function () { prompt('Copy', msg); }); };
            } });
            $('#ch-go').disabled = true;
          });
        };
        return;
      }
      root.innerHTML = '<div class="panel"><h2>Make a challenge</h2><form id="ch-f"><div id="ch-pk"></div><label>Your name (shown to friends) <input id="ch-n" maxlength="30" placeholder="e.g. Anu"></label><div class="btns"><button class="btn" type="submit">Create challenge link</button></div></form><div id="ch-out"></div></div>';
      picker($('#ch-pk'));
      $('#ch-f').onsubmit = function (ev) {
        ev.preventDefault(); var t = $('#pk-t').value, n = $('#ch-n').value.trim() || 'A friend', s = Math.floor(Math.random() * 1e9);
        var url = location.origin + '/challenge/#t=' + t + '&s=' + s + '&n=' + encodeURIComponent(n), msg = n + ' challenges you: 10 questions on ' + tname(+t) + ' on A2Z Prep. ' + url;
        $('#ch-out').innerHTML = '<p class="small" style="word-break:break-all">' + esc(url) + '</p><div class="btns"><a class="btn" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent(msg) + '">Send on WhatsApp</a><a class="btn ghost" href="' + esc(url) + '" id="ch-me">Take it yourself first</a></div>';
        $('#ch-me').onclick = function () { setTimeout(function () { location.reload(); }, 50); };
      };
    });
  }

  var m;
  if ((m = $('#sp-plan'))) planPage(m);
  if ((m = $('#sp-gen'))) genPage(m);
  if ((m = $('#sp-ws'))) wsPage(m);
  if ((m = $('#sp-ch'))) chPage(m);
  if ((m = $('#sp-par'))) parentPage(m);
  if ((m = $('#par-make'))) parentMaker(m);
})();
