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
  // Hindi wording for Hindi pages; L('text {0}', a) fills {0}, {1}… in either language.
  var HI = document.documentElement.lang === 'hi';
  var D = {
    'You have an unfinished attempt.': 'आपका एक अधूरा प्रयास बाकी है।', 'Resume it': 'वहीं से जारी रखें',
    'Your previous scores on this device: ': 'इस डिवाइस पर आपके पिछले स्कोर: ', 'Loading…': 'लोड हो रहा है…',
    'Could not load. Tap to try again': 'लोड नहीं हुआ। फिर से कोशिश करें', 'Questions': 'प्रश्न', 'Question palette': 'प्रश्न पैलेट', 'Close': 'बंद करें',
    'Answered': 'उत्तर दिया', 'Not answered': 'उत्तर नहीं दिया', 'Not visited': 'नहीं देखा', 'Marked for review': 'रिव्यू के लिए चिह्नित',
    'Answered and marked (will be evaluated)': 'उत्तर दिया और चिह्नित (जाँचा जाएगा)', 'Submit test': 'टेस्ट सबमिट करें',
    'Time up for {0}': '{0} का समय समाप्त', 'You have moved to the next section: <b>{0}</b>. You cannot go back to the previous section, as in the real exam.': 'आप अगले खंड में आ गए हैं: <b>{0}</b>। असली परीक्षा की तरह आप पिछले खंड में वापस नहीं जा सकते।',
    'Continue': 'आगे बढ़ें', 'Section time left ': 'खंड का बचा समय ', 'Time left ': 'बचा समय ',
    'Read the passage and answer the questions that follow.': 'गद्यांश पढ़ें और नीचे दिए प्रश्नों के उत्तर दें।', 'Type your answer (a number):': 'अपना उत्तर लिखें (एक संख्या):',
    'Question {0}': 'प्रश्न {0}', 'of {0} in {1}': '{1} के {0} में से', ', no negative marking': ', कोई नेगेटिव मार्किंग नहीं',
    'Previous': 'पिछला', 'Clear response': 'उत्तर हटाएँ', 'Mark for review &amp; next': 'रिव्यू के लिए चिह्नित करें और आगे', 'Save &amp; next': 'सेव करें और आगे',
    'End of {0}': '{0} समाप्त', 'You can review this section until its time runs out, or move to the next section now. <b>You cannot come back</b> once you move on.': 'समय खत्म होने तक आप इस खंड को दोबारा देख सकते हैं, या अभी अगले खंड में जा सकते हैं। आगे बढ़ने के बाद <b>आप वापस नहीं आ सकते</b>।',
    'Stay in this section': 'इसी खंड में रहें', 'Go to next section': 'अगले खंड में जाएँ',
    'Sections you have not reached yet will be scored as unattempted.': 'जिन खंडों तक आप नहीं पहुँचे, उन्हें बिना प्रयास वाला माना जाएगा।',
    'Submit the test?': 'टेस्ट सबमिट करें?', 'Marked for review (no answer)': 'रिव्यू के लिए चिह्नित (उत्तर नहीं)', 'Go back': 'वापस जाएँ', 'Submit': 'सबमिट करें',
    'Negative marking cost you <b>{0} marks</b> ({1} wrong answers).': 'नेगेटिव मार्किंग से आपके <b>{0} अंक</b> कटे ({1} गलत उत्तर)।',
    ' Your accuracy was {0}%: attempt a question only when you can rule out at least two options.': ' आपकी सटीकता {0}% रही: कोई प्रश्न तभी करें जब आप कम से कम दो विकल्प हटा सकें।',
    'You left {0} questions unattempted but had {1} unused. Make a second pass through the skipped questions before submitting.': 'आपने {0} प्रश्न छोड़ दिए, जबकि {1} समय बचा था। सबमिट करने से पहले छोड़े गए प्रश्नों को एक बार और देखें।',
    'You ran out of time with {0} questions unattempted. Skip any question that takes more than about twice your average time, and come back to it at the end.': 'आपका समय खत्म हो गया और {0} प्रश्न बाकी रह गए। जो प्रश्न आपके औसत समय से दोगुना ले, उसे छोड़ें और अंत में लौटें।',
    'You spent <b>{0}</b> on {1} questions that you still got wrong, each much longer than your average. Practise leaving a question once it starts to drag.': 'आपने {1} गलत प्रश्नों पर <b>{0}</b> लगाए, हर एक पर औसत से बहुत ज़्यादा। जो प्रश्न लंबा खिंचे, उसे छोड़ने का अभ्यास करें।',
    'Weakest section: <b>{0}</b> ({1}% of its marks{2}). Give it extra time this week.': 'सबसे कमज़ोर खंड: <b>{0}</b> (उसके {1}% अंक{2})। इस हफ़्ते इसे ज़्यादा समय दें।',
    'Time spent on each question': 'हर प्रश्न पर लगा समय',
    'Each bar is one question: taller means more time. Green correct, red wrong, grey not attempted.': 'हर पट्टी एक प्रश्न है: जितनी ऊँची, उतना ज़्यादा समय। हरा सही, लाल गलत, स्लेटी बिना प्रयास।',
    'Questions you should have skipped': 'ये प्रश्न छोड़ देने चाहिए थे',
    'You got these wrong after spending much longer than your average. Next time, mark them and move on:': 'इन पर आपने औसत से बहुत ज़्यादा समय लगाया और फिर भी गलत हुए। अगली बार इन्हें मार्क करके आगे बढ़ें:',
    'Without negative marking you would have scored <b>{0}</b>; skipping just the questions below would have saved <b>{1}</b> marks.': 'नेगेटिव मार्किंग के बिना आपके <b>{0}</b> अंक होते; सिर्फ़ नीचे वाले प्रश्न छोड़ने से <b>{1}</b> अंक बचते।',
    'If you had attempted the {0} questions you left, at your accuracy of {1}% you would score about <b>{2}</b>. Attempting more is worth it for you.': 'अगर आप छोड़े गए {0} प्रश्न भी करते, तो आपकी {1}% सटीकता पर लगभग <b>{2}</b> अंक आते। आपके लिए ज़्यादा प्रश्न करना फ़ायदेमंद है।',
    'At your accuracy of {0}%, guessing the questions you left would have cost marks. Skipping them was the right call; build accuracy first.': 'आपकी {0}% सटीकता पर छोड़े गए प्रश्नों का अनुमान लगाने से अंक कटते। उन्हें छोड़ना सही था; पहले सटीकता बढ़ाइए।',
    'Retry only the {0} you got wrong': 'सिर्फ़ गलत हुए {0} प्रश्न फिर से करें', 'Retry score: {0} / {1}': 'दोबारा प्रयास का स्कोर: {0} / {1}', 'Next': 'अगला',
    'Without negative marking you would have scored <b>{0}</b>.': 'नेगेटिव मार्किंग के बिना आपके <b>{0}</b> अंक होते।',
    'Time and attempt analysis': 'समय और प्रयास का विश्लेषण',
    '📊 See your full strengths and weaknesses report →': '📊 अपनी पूरी मज़बूती और कमज़ोरी रिपोर्ट देखें →',
    ', accuracy {0}%': ', सटीकता {0}%', ', nothing attempted': ', कोई प्रयास नहीं', 'Your analysis': 'आपका विश्लेषण',
    'Excellent: no wrong answers and nothing skipped. Try a harder pace next time.': 'बहुत बढ़िया: कोई गलत उत्तर नहीं और कुछ छूटा नहीं। अगली बार और तेज़ गति से करें।',
    'Topics to revise first': 'पहले दोहराने वाले टॉपिक', '{0} wrong': '{0} गलत', '{0} skipped': '{0} छोड़े', '{0} right': '{0} सही', 'Strong topics': 'मज़बूत टॉपिक',
    'Make a study plan with these topics first': 'इन टॉपिक से शुरू करके स्टडी प्लान बनाएँ', 'Time over: test submitted automatically': 'समय समाप्त: टेस्ट अपने आप सबमिट हो गया',
    'Test submitted': 'टेस्ट सबमिट हो गया', 'Your score: {0} / {1}': 'आपका स्कोर: {0} / {1}',
    '{0} correct, {1} wrong, {2} not attempted · time used {3} · accuracy {4}%': '{0} सही, {1} गलत, {2} बिना प्रयास · लगा समय {3} · सटीकता {4}%',
    'Section': 'खंड', 'Attempted': 'प्रयास किए', 'Correct': 'सही', 'Wrong': 'गलत', 'Accuracy': 'सटीकता', 'Score': 'स्कोर', 'Time': 'समय',
    'Take the test again': 'टेस्ट फिर से दें', 'All mock tests': 'सभी मॉक टेस्ट', 'See all my progress': 'मेरी पूरी प्रगति देखें', 'Your score is saved on this device. <a href="/login/#next=/my-prep/">Sign in free</a> to keep it on any device and see your performance and where to focus for your exam.': 'आपका स्कोर इस डिवाइस पर सेव है। इसे हर डिवाइस पर रखने और अपना प्रदर्शन व अपनी परीक्षा के लिए किस पर ध्यान दें, यह देखने के लिए <a href="/login/#next=/my-prep/">मुफ़्त साइन इन करें</a>।', 'Study material': 'स्टडी मटेरियल',
    'Challenge your friends: share your score.': 'दोस्तों को चुनौती दें: अपना स्कोर शेयर करें।', 'Solutions': 'हल', 'All': 'सभी', 'Not attempted': 'बिना प्रयास',
    'Passage': 'गद्यांश', ' ✗ (your answer)': ' ✗ (आपका उत्तर)', 'Correct answer: {0}': 'सही उत्तर: {0}', ' · your answer: ': ' · आपका उत्तर: ',
    'Explanation:': 'व्याख्या:', 'Fix these topics now: short practice set': 'इन टॉपिक को अभी सुधारें: 12 अभ्यास प्रश्न', 'Study this topic →': 'यह टॉपिक पढ़ें →', 'Nothing here.': 'यहाँ कुछ नहीं है।',
    'Your rank on A2Z Prep': 'A2Z Prep पर आपकी रैंक', 'out of {0} students': '/ {0} छात्र', 'You scored more than {0}% of them.': 'आपका स्कोर इनमें से {0}% से ज़्यादा है।',
    'This counts only students who signed in and finished this test here, on their first attempt. It does not predict your rank in the real exam.': 'इसमें सिर्फ़ वे छात्र गिने गए हैं जिन्होंने साइन इन करके यह टेस्ट यहाँ पूरा किया (पहला प्रयास)। यह असली परीक्षा की रैंक का अनुमान नहीं है।',
    'Last cut-off': 'पिछला कट-ऑफ़', '{0} (out of {1})': '{0} ({1} में से)', '{0} above': '{0} ज़्यादा', '{0} short': '{0} कम', 'Equal': 'बराबर',
    'A guide only: this is a practice test, and cut-offs change every year with the paper, the candidates and the vacancies.': 'यह सिर्फ़ अंदाज़ा है: यह अभ्यास टेस्ट है, और कट-ऑफ़ हर साल पेपर, उम्मीदवारों और पदों के साथ बदलता है।',
    'Source: ': 'स्रोत: ', 'More cut-offs for this exam': 'इस परीक्षा के और कट-ऑफ़', 'Show {0} more': '{0} और दिखाएँ'
  };
  function L(s) { var a = arguments, t = (HI && D[s]) || s; return t.replace(/\{(\d)\}/g, function (_, k) { return a[+k + 1]; }); }
  // share the score right under it: people share most just after they see a score. The link carries utm tags (added in site.js).
  function shareBox(sc, mx) {
    if (!window.a2zShare) return '';
    var name = document.title.replace(/\s*\|\s*A2Z Prep.*$/, '').replace(/\s*\((Free, Timed|मुफ़्त, टाइम्ड)\)/, '').replace(/:\s*/, ' '), url = 'https://www.a2zprep.in' + location.pathname;
    var text = HI ? (mx && sc / mx >= .5 ? 'मैंने A2Z Prep पर मुफ़्त ' + name + ' में ' + sc + '/' + mx + ' अंक पाए। क्या आप मुझसे ज़्यादा ला सकते हैं? ' : 'मैंने A2Z Prep पर मुफ़्त ' + name + ' दिया। आप भी आज़माएँ! ') + url
      : (mx && sc / mx >= .5 ? 'I scored ' + sc + '/' + mx + ' in the free ' + name + ' on A2Z Prep. Can you beat my score? ' : 'I just took the free ' + name + ' on A2Z Prep. Try it and see how you do! ') + url;
    return window.a2zShare(text, L('Challenge your friends: share your score.'), 'mock-score');
  }

  // the last real cut-off for the same paper (T.cut, from tools/mock_cutoffs.py), next to the score
  function cutBox(sc, mx) {
    var c = T.cut; if (!c) return '';
    var li = c.r.map(function (x) {
      var d = num(sc - x[1]), v = x[1] % 1 ? x[1].toFixed(2) : x[1];
      return '<li class="' + (d >= 0 ? 'ok' : 'no') + '"><span>' + esc(x[0]) + '</span> <b>' + v + '</b> <span class="small">' + (d > 0 ? L('{0} above', d) : d < 0 ? L('{0} short', num(-d)) : L('Equal')) + '</span></li>';
    }), k = li.length > 6 ? 5 : 6, top = li.slice(0, k).join(''), more = li.slice(k);
    return '<div class="panel mk-cut"><h2>' + L('Last cut-off') + '</h2><p>' + L('{0} (out of {1})', esc(c.t), num(mx)) + '</p><ul class="mk-cutl">' + top + '</ul>' +
      (more.length ? '<details><summary class="small">' + L('Show {0} more', more.length) + '</summary><ul class="mk-cutl">' + more.join('') + '</ul></details>' : '') +
      '<p class="small muted">' + L('A guide only: this is a practice test, and cut-offs change every year with the paper, the candidates and the vacancies.') + (c.n ? ' ' + esc(c.n) : '') + '</p>' +
      '<p class="small">' + L('Source: ') + '<a href="' + esc(c.s[1]) + '" rel="nofollow noopener" target="_blank">' + esc(c.s[0]) + '</a> · <a href="' + c.u + '">' + L('More cut-offs for this exam') + '</a></p></div>';
  }

  // rank among signed-in students on this same test (a2zRank in auth.js). Shown only once RANK_MIN others have finished it,
  // so that a rank is never drawn from a handful of people, and only for a real attempt of 5 minutes or more.
  var RANK_MIN = 20;
  function rankBox(sc, secs) {
    if (!window.a2zRank || secs < 300) return;
    window.a2zRank(ID, sc, function (r) {
      var b = document.getElementById('mk-rank'); if (!b || !(r.others >= RANK_MIN)) return;
      var n = r.others + 1, pc = Math.round(100 * (r.others - r.higher - r.same) / r.others);
      b.innerHTML = '<div class="panel mk-rank"><h2>' + L('Your rank on A2Z Prep') + '</h2><p><b>' + (r.higher + 1) + '</b> ' + L('out of {0} students', n) + '</p>' +
        (pc >= 1 ? '<p>' + L('You scored more than {0}% of them.', pc) + '</p>' : '') +
        '<p class="small muted">' + L('This counts only students who signed in and finished this test here, on their first attempt. It does not predict your rank in the real exam.') + '</p></div>';
    });
  }

  // ---------- start screen extras (history, resume)
  var startBtn = document.getElementById('mk-start');   // the one under the title; .mk-go is the same button repeated after the instructions
  var goBtns = [].slice.call(root.querySelectorAll('.mk-go')); if (!goBtns.length && startBtn) goBtns = [startBtn];
  var hist = ls(HKEY) || [];
  var saved = ls(KEY);
  var info = document.getElementById('mk-info');
  if (info) {
    var h = '';
    if (saved && !saved.done) h += '<p class="mk-resume">' + L('You have an unfinished attempt.') + ' <button class="btn alt" id="mk-resume" type="button">' + L('Resume it') + '</button></p>';
    if (hist.length) h += '<p class="small muted">' + L('Your previous scores on this device: ') + hist.slice(-5).map(function (x) { return '<b>' + x.s + '</b>/' + x.t + ' (' + x.d + ')'; }).join(' · ') + '</p>';
    info.innerHTML = h;
    var rb = document.getElementById('mk-resume');
    if (rb) rb.addEventListener('click', function () { load(function () { S = saved; build(S.ord, S.perm); begin(); }); });
  }
  function goText(off, t) { goBtns.forEach(function (b) { b.disabled = off; b.textContent = t; }); }
  goBtns.forEach(function (b) { b.addEventListener('click', function () {
    goText(true, L('Loading…'));
    load(function () { fresh(); begin(); });
  }); });

  function load(cb) {
    if (T) return cb();
    fetch(SRC).then(function (r) { return r.json(); }).then(function (d) {
      T = d; flat = [];
      T.sections.forEach(function (sec, si) { sec.qs.forEach(function (q, qi) { flat.push({ s: si, q: q, n: flat.length }); }); });
      cb();
    }).catch(function () {
      goText(false, L('Could not load. Tap to try again'));
    });
  }
  // Each attempt gets its own question order within every section (passages stay together)
  // and, where order does not matter, its own option order, as in real computer-based tests.
  function ng(sec, q) { return q && q.z ? 0 : sec.neg; }  // q.z: typed answer with no negative marking
  function right(q, a) { if (a === null || a === undefined) return false; if (q.ms) return a.length === q.ms.length && a.every(function (x) { return q.ms.indexOf(x) >= 0; }); if (q.n !== undefined) { var v = parseFloat(String(a).replace(/\s/g, '')); return !isNaN(v) && Math.abs(v - q.n) < 1e-6; } return a === q.a; }
  // One or more correct options: +3, +2 or +1 when only correct options are chosen but some are missed (JEE Advanced rule).
  function part(q, a) { return q.ms && q.pm && a && !right(q, a) && a.every(function (x) { return q.ms.indexOf(x) >= 0; }) ? Math.min(a.length, 3) : 0; }
  function lost(sec, q, a) { return part(q, a) ? -part(q, a) : ng(sec, q); }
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
      '<button class="btn ghost mk-pal-btn" type="button" id="mk-pal-open">' + L('Questions') + '</button><button class="btn mk-top-sub" type="button" id="mk-submit-top" aria-label="' + L('Submit test') + '">' + L('Submit') + '</button></div>' +
      '<div class="mk-tabs" id="mk-tabs" role="tablist"></div>' +
      '<div class="mk-body"><div class="mk-main" id="mk-main"></div>' +
      '<aside class="mk-pal" id="mk-pal"><div class="mk-pal-head"><b>' + L('Question palette') + '</b><button class="btn ghost" type="button" id="mk-pal-close">' + L('Close') + '</button></div>' +
      '<div id="mk-grid" class="mk-grid"></div>' +
      '<ul class="mk-legend small"><li><i class="st-a"></i>' + L('Answered') + '</li><li><i class="st-n"></i>' + L('Not answered') + '</li><li><i class="st-u"></i>' + L('Not visited') + '</li><li><i class="st-m"></i>' + L('Marked for review') + '</li><li><i class="st-am"></i>' + L('Answered and marked (will be evaluated)') + '</li></ul>' +
      '<button class="btn mk-submit" type="button" id="mk-submit">' + L('Submit test') + '</button></aside></div>' +
      '<div class="mk-modal" id="mk-modal" hidden></div>';
    $('#mk-pal-open').onclick = function () { $('#mk-pal').classList.add('open'); };
    $('#mk-pal-close').onclick = function () { $('#mk-pal').classList.remove('open'); };
    $('#mk-submit').onclick = confirmSubmit; $('#mk-submit-top').onclick = confirmSubmit;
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
      if (T.sectional && S.sec < T.sections.length - 1) { S.sec++; show(firstOf(S.sec)); modal('<h3>' + L('Time up for {0}', esc(T.sections[S.sec - 1].name)) + '</h3><p>' + L('You have moved to the next section: <b>{0}</b>. You cannot go back to the previous section, as in the real exam.', esc(T.sections[S.sec].name)) + '</p><div class="btns"><button class="btn" type="button" data-close>' + L('Continue') + '</button></div>'); }
      else { finish(true); return; }
    }
    paintTimer();
    if (Math.round(now / 1000) % 10 === 0) save();
  }
  function paintTimer() {
    var k = T.sectional ? S.sec : 0, el = $('#mk-timer');
    if (el) {
      el.textContent = (window.innerWidth < 500 ? '' : T.sectional ? L('Section time left ') : L('Time left ')) + fmt(S.left[k]);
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
    var pas = (q.p !== undefined && T.passages) ? '<div class="mk-passage"><div class="mk-plabel small muted">' + L('Read the passage and answer the questions that follow.') + '</div>' + T.passages[q.p] + '</div>' : '';
    var on = function (k) { return q.ms ? !!S.ans[i] && S.ans[i].indexOf(k) >= 0 : S.ans[i] === k; };
    var opts = q.n !== undefined ? '<label class="mk-num"><span class="small muted">' + L('Type your answer (a number):') + '</span><input type="text" inputmode="decimal" autocomplete="off" id="mk-numin" maxlength="12" value="' + (S.ans[i] === null ? '' : esc(String(S.ans[i]))) + '"></label>' : q.o.map(function (o, k) {
      return '<label class="mk-opt' + (on(k) ? ' on' : '') + '"><input type="' + (q.ms ? 'checkbox' : 'radio') + '" name="mk-o" value="' + k + '"' + (on(k) ? ' checked' : '') + '><span class="mk-ol">' + 'ABCDE'[k] + '</span><span>' + o + '</span></label>';
    }).join('');
    $('#mk-main').innerHTML =
      '<div class="mk-qhead"><b>' + L('Question {0}', qno) + '</b> <span class="small muted">' + L('of {0} in {1}', sec.qs.length, esc(sec.name)) + ' · +' + num(sec.marks) + (ng(sec, q) ? ', −' + num(sec.neg) : L(', no negative marking')) + '</span></div>' +
      pas + '<div class="mk-q">' + q.q + '</div>' + (q.ms ? '<p class="small muted">One or more options are correct. Tick all that are.</p>' : '') + '<div class="mk-opts" role="' + (q.ms ? 'group' : 'radiogroup') + '">' + opts + '</div>' +
      '<div class="mk-actions"><button type="button" class="btn ghost" id="mk-prev"' + (i === firstOf(T.sectional ? S.sec : 0) ? ' disabled' : '') + '>' + L('Previous') + '</button>' +
      '<button type="button" class="btn ghost" id="mk-clear">' + L('Clear response') + '</button>' +
      '<button type="button" class="btn ghost" id="mk-mark">' + L('Mark for review &amp; next') + '</button>' +
      '<button type="button" class="btn" id="mk-next">' + L('Save &amp; next') + '</button></div>';
    if (T.lang) $('#mk-main').querySelectorAll('.mk-q,.mk-opts,.mk-pas,.mk-passage').forEach(function (el) { el.setAttribute('lang', T.lang); });
    root.querySelectorAll('input[name=mk-o]').forEach(function (r) {
      r.onchange = function () { if (q.ms) { var A = []; root.querySelectorAll('input[name=mk-o]').forEach(function (x) { if (x.checked) A.push(+x.value); }); S.ans[i] = A.length ? A : null; } else S.ans[i] = +r.value; root.querySelectorAll('.mk-opt').forEach(function (l, k) { l.classList.toggle('on', on(k)); }); grid(); save(); };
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
      modal('<h3>' + L('End of {0}', esc(T.sections[S.sec].name)) + '</h3><p>' + L('You can review this section until its time runs out, or move to the next section now. <b>You cannot come back</b> once you move on.') + '</p><div class="btns"><button class="btn ghost" type="button" data-close>' + L('Stay in this section') + '</button><button class="btn" type="button" id="mk-nextsec">' + L('Go to next section') + '</button></div>');
      $('#mk-nextsec').onclick = function () { closeModal(); S.sec++; show(firstOf(S.sec)); };
    } else { grid(); confirmSubmit(); }   // last question: offer to submit, with a way back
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
    var note = T.sectional && S.sec < T.sections.length - 1 ? '<p class="small">' + L('Sections you have not reached yet will be scored as unattempted.') + '</p>' : '';
    modal('<h3>' + L('Submit the test?') + '</h3><table class="mk-sum"><tr><td>' + L('Answered') + '</td><td>' + (c.a + c.am) + '</td></tr><tr><td>' + L('Not answered') + '</td><td>' + c.n + '</td></tr><tr><td>' + L('Marked for review (no answer)') + '</td><td>' + c.m + '</td></tr><tr><td>' + L('Not visited') + '</td><td>' + c.u + '</td></tr></table>' + note +
      '<div class="btns"><button class="btn ghost" type="button" data-close>' + L('Go back') + '</button><button class="btn" type="button" id="mk-yes">' + L('Submit') + '</button></div>');
    $('#mk-yes').onclick = function () { closeModal(); finish(false); };
  }

  // ---------- results
  function finish(auto) {
    clearInterval(timerId);
    S.done = true; save();
    var secPct = [], secArr = [], rows = '', tot = 0, max = 0, ca = 0, wa = 0, ua = 0, tt = 0;
    T.sections.forEach(function (sec, si) {
      var c = 0, w = 0, u = 0, t = 0, nl = 0;
      for (var i = firstOf(si); i <= lastOf(si); i++) {
        t += S.time[i];
        if (S.ans[i] === null) u++; else if (right(flat[i].q, S.ans[i])) c++; else { w++; nl += lost(sec, flat[i].q, S.ans[i]); }
      }
      var sc = c * sec.marks - nl, mx = sec.qs.length * sec.marks;
      secPct.push(mx ? Math.max(0, sc) / mx * 100 : 0); secArr.push([c, w, u, num(sc), mx, t]);
      tot += sc; max += mx; ca += c; wa += w; ua += u; tt += t;
      rows += '<tr><td>' + esc(sec.name) + '</td><td data-l="' + L('Attempted') + '">' + (c + w) + '/' + sec.qs.length + '</td><td data-l="' + L('Correct') + '">' + c + '</td><td data-l="' + L('Wrong') + '">' + w + '</td><td data-l="' + L('Accuracy') + '">' + (c + w ? Math.round(100 * c / (c + w)) + '%' : '–') + '</td><td data-l="' + L('Score') + '"><b>' + num(sc) + '</b>/' + num(mx) + '</td><td data-l="' + L('Time') + '">' + fmt(t) + '</td></tr>';
    });
    if (T.skip) {
      var su = 0;
      T.skip.secs.forEach(function (si) { for (var i = firstOf(si); i <= lastOf(si); i++) if (S.ans[i] === null) su++; });
      var sp = Math.max(0, su - T.skip.free) * T.skip.pen;
      if (sp) { tot -= sp; rows += '<tr><td>Penalty for unattempted questions beyond ' + T.skip.free + ' (' + esc(T.skip.label) + ')</td><td colspan="4">' + su + ' left unattempted</td><td><b>−' + num(sp) + '</b></td><td></td></tr>'; }
    }
    // ---- analysis: topics, time, negative marking
    var tp = {}, order = [], negLost = 0, slowW = 0, slowT = 0, secRes = [], slowL = [];
    T.sections.forEach(function (sec, si) {
      var a = 0, tt2 = 0, c2 = 0, w2 = 0;
      for (var i = firstOf(si); i <= lastOf(si); i++) if (S.ans[i] !== null) { a++; tt2 += S.time[i]; }
      var avg = a ? tt2 / a : 0;
      for (var i2 = firstOf(si); i2 <= lastOf(si); i2++) {
        var q = flat[i2].q, an = S.ans[i2], k2 = an === null ? 'u' : right(q, an) ? 'c' : 'w';
        if (k2 === 'w') { negLost += part(q, an) ? 0 : ng(sec, q); w2++; if (avg && S.time[i2] > 1.5 * avg && S.time[i2] > 40) { slowW++; slowT += S.time[i2]; slowL.push(i2); } }
        if (k2 === 'c') c2++;
        if (q.t) { if (!tp[q.t]) { tp[q.t] = { t: q.t, r: q.r, c: 0, w: 0, u: 0 }; order.push(q.t); } tp[q.t][k2]++; }
      }
      secRes.push({ n: sec.name, p: secPct[si], at: c2 + w2, acc: c2 + w2 ? c2 / (c2 + w2) : 1 });
    });
    var tps = order.map(function (k) { return tp[k]; });
    var weakT = tps.filter(function (x) { return x.w + x.u > 0; }).sort(function (a, b) { return (b.w + b.u) - (a.w + a.u) || b.w - a.w; });
    var strongT = tps.filter(function (x) { return x.c >= 2 && !x.w && !x.u; });
    if (T.code) { var wk = ls('a2z-weak') || {}; wk[T.code] = weakT.slice(0, 20).map(function (x) { return x.t; }); ls('a2z-weak', wk);
      var ts = ls('a2z-tstat') || {}, tc = ts[T.code] || {};
      tps.forEach(function (x) { var o = tc[x.t] || [0, 0, 0, '']; o[0] += x.c; o[1] += x.w; o[2] += x.u; if (x.r) o[3] = x.r; tc[x.t] = o; });
      ts[T.code] = tc; ls('a2z-tstat', ts);
      var th = ls('a2z-thist') || {}, hc = th[T.code] || {}, now = Date.now();
      tps.forEach(function (x) { var l = hc[x.t] || []; l.push([now, x.c, x.c + x.w + x.u]); hc[x.t] = l.slice(-5); });
      th[T.code] = hc; ls('a2z-thist', th); }
    var tips = [], accAll = ca + wa ? ca / (ca + wa) : 1, avail = (T.sectional ? T.sections.reduce(function (a, s) { return a + s.mins; }, 0) : T.mins) * 60;
    if (wa && negLost > 0) tips.push(L('Negative marking cost you <b>{0} marks</b> ({1} wrong answers).', num(negLost), wa) + (accAll < 0.7 ? L(' Your accuracy was {0}%: attempt a question only when you can rule out at least two options.', Math.round(accAll * 100)) : ''));
    if (ua > (ca + wa + ua) * 0.2 && tt < avail * 0.85) tips.push(L('You left {0} questions unattempted but had {1} unused. Make a second pass through the skipped questions before submitting.', ua, fmt(avail - tt)));
    else if (ua > (ca + wa + ua) * 0.2) tips.push(L('You ran out of time with {0} questions unattempted. Skip any question that takes more than about twice your average time, and come back to it at the end.', ua));
    if (slowW) tips.push(HI ? L('You spent <b>{0}</b> on {1} questions that you still got wrong, each much longer than your average. Practise leaving a question once it starts to drag.', fmt(slowT), slowW) : 'You spent <b>' + fmt(slowT) + '</b> on ' + slowW + ' question' + (slowW > 1 ? 's' : '') + ' that you still got wrong, each much longer than your average. Practise leaving a question once it starts to drag.');
    if (secRes.length > 1) { var ws = secRes.slice().sort(function (a, b) { return a.p - b.p; })[0]; tips.push(L('Weakest section: <b>{0}</b> ({1}% of its marks{2}). Give it extra time this week.', esc(ws.n), Math.round(ws.p), ws.at ? L(', accuracy {0}%', Math.round(ws.acc * 100)) : L(', nothing attempted'))); }
    var ana = '<div class="panel mk-ana"><h2>' + L('Your analysis') + '</h2>' + (tips.length ? '<ul class="clean">' + tips.map(function (t) { return '<li>' + t + '</li>'; }).join('') + '</ul>' : '<p>' + L('Excellent: no wrong answers and nothing skipped. Try a harder pace next time.') + '</p>') +
      (weakT.length ? '<h3>' + L('Topics to revise first') + '</h3><ul class="mk-tl">' + weakT.slice(0, 8).map(function (x) { return '<li><a href="' + x.r + '">' + esc(x.t) + '</a> <span class="small muted">' + (x.w ? L('{0} wrong', x.w) : '') + (x.w && x.u ? ', ' : '') + (x.u ? L('{0} skipped', x.u) : '') + (x.c ? ', ' + L('{0} right', x.c) : '') + '</span></li>'; }).join('') + '</ul>' : '') +
      (strongT.length ? '<h3>' + L('Strong topics') + '</h3><p class="small">' + strongT.slice(0, 8).map(function (x) { return esc(x.t); }).join(' · ') + '</p>' : '') +
      (weakT.length ? '<div class="btns"><a class="btn" href="/today/#fix">' + L('Fix these topics now: short practice set') + '</a>' + (T.plan ? '<a class="btn ghost" href="' + T.plan + '">' + L('Make a study plan with these topics first') + '</a>' : '') + '</div>' : '') + '</div>';
    var mxT = 1; flat.forEach(function (it, i) { if (S.time[i] > mxT) mxT = S.time[i]; });
    var strip = '<div class="mk-strip" role="img" aria-label="' + L('Time spent on each question') + '">' + flat.map(function (it, i) {
      var a2 = S.ans[i], k3 = a2 === null ? 'u' : right(it.q, a2) ? 'c' : 'w';
      return '<i class="mk-' + k3 + '" style="height:' + Math.max(4, Math.round(S.time[i] / mxT * 60)) + 'px" title="Q' + (i + 1) + ' · ' + fmt(S.time[i]) + '"></i>';
    }).join('') + '</div><p class="small muted">' + L('Each bar is one question: taller means more time. Green correct, red wrong, grey not attempted.') + '</p>';
    var skipH = slowL.length ? '<h3>' + L('Questions you should have skipped') + '</h3><p class="small">' + L('You got these wrong after spending much longer than your average. Next time, mark them and move on:') + ' ' +
      slowL.map(function (i) { return 'Q' + (i - firstOf(flat[i].s) + 1) + ' (' + esc(T.sections[flat[i].s].name) + ', ' + fmt(S.time[i]) + ')'; }).join(' · ') + '</p>' : '';
    var svd = num(slowL.reduce(function (a3, i) { return a3 + ng(T.sections[flat[i].s], flat[i].q); }, 0));
    var noNeg = negLost > 0 ? '<p>' + (svd > 0 ? L('Without negative marking you would have scored <b>{0}</b>; skipping just the questions below would have saved <b>{1}</b> marks.', num(tot + negLost), svd) : L('Without negative marking you would have scored <b>{0}</b>.', num(tot + negLost))) + '</p>' : '';
    var proj = '';
    if (ua > 0 && ca + wa >= 5) {
      var acc = ca / (ca + wa), gain = 0;
      T.sections.forEach(function (sec, si) { for (var i = firstOf(si); i <= lastOf(si); i++) if (S.ans[i] === null) gain += acc * sec.marks - (1 - acc) * ng(sec, flat[i].q); });
      if (gain > 0) proj = '<p>' + L('If you had attempted the {0} questions you left, at your accuracy of {1}% you would score about <b>{2}</b>. Attempting more is worth it for you.', ua, Math.round(acc * 100), num(Math.round((tot + gain) * 10) / 10)) + '</p>';
      else proj = '<p>' + L('At your accuracy of {0}%, guessing the questions you left would have cost marks. Skipping them was the right call; build accuracy first.', Math.round(acc * 100)) + '</p>';
    }
    ana += '<div class="panel mk-ana"><h2>' + L('Time and attempt analysis') + '</h2>' + strip + proj + noNeg + skipH +
      '<p style="margin-top:8px"><a href="/my-report/">' + L('📊 See your full strengths and weaknesses report →') + '</a></p></div>';
    var d = new Date(), ds = d.getDate() + ' ' + ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][d.getMonth()];
    var hs = ls(HKEY) || []; hs.push({ s: num(tot), t: max, d: ds, sec: secArr, ng: num(negLost), w: wa, u: ua, tm: tt, at: Date.now() }); ls(HKEY, hs.slice(-10));
    try { document.dispatchEvent(new CustomEvent('a2z:act', { detail: { kind: 'mock', id: ID, title: String((T && T.title) || document.title).slice(0, 120), score: num(tot), max: max, secs: Math.round(tt) } })); } catch (e) { }
    var pct = T.qual && T.qual.sec !== undefined ? secPct[T.qual.sec] : (max ? Math.max(0, tot) / max * 100 : 0);
    var cut = T.qual ? '<p>' + (pct >= T.qual.pct ? '✅ ' : '⚠️ ') + esc(T.qual.text) + '</p>' : '';
    root.innerHTML =
      '<div class="mk-res"><p class="eyebrow">' + (auto ? L('Time over: test submitted automatically') : L('Test submitted')) + '</p><h1>' + L('Your score: {0} / {1}', num(tot), max) + '</h1>' +
      '<p class="lead">' + L('{0} correct, {1} wrong, {2} not attempted · time used {3} · accuracy {4}%', ca, wa, ua, fmt(tt), ca + wa ? Math.round(100 * ca / (ca + wa)) : 0) + '</p>' + cut + '<div id="mk-rank" aria-live="polite"></div>' + cutBox(num(tot), max) + (document.documentElement.classList.contains('a2z-in') ? '' : '<p class="small mk-signnote">' + L('Your score is saved on this device. <a href="/login/#next=/my-prep/">Sign in free</a> to keep it on any device and see your performance and where to focus for your exam.') + '</p>') +
      '<div class="tw"><table class="mk-rt"><thead><tr>' + ['Section', 'Attempted', 'Correct', 'Wrong', 'Accuracy', 'Score', 'Time'].map(function (x) { return '<th>' + L(x) + '</th>'; }).join('') + '</tr></thead><tbody>' + rows + '</tbody></table></div>' + ana + shareBox(num(tot), max) +
      (wa && !T.nort ? '<div class="btns"><button class="btn" type="button" id="mk-retry">' + L('Retry only the {0} you got wrong', wa) + '</button></div><div id="mk-rq"></div>' : '') + '<div class="btns"><button class="btn" type="button" id="mk-again">' + L('Take the test again') + '</button><a class="btn ghost" href="/mock-tests/">' + L('All mock tests') + '</a><a class="btn ghost" href="/my-prep/">' + L('See all my progress') + '</a>' + (T.book ? '<a class="btn ghost" href="' + T.book + '">' + L('Study material') + '</a>' : '') + '</div>' +
      '<h2 style="margin-top:22px">' + L('Solutions') + '</h2><div class="mk-filter" role="group"><button type="button" class="on" data-f="all">' + L('All') + '</button><button type="button" data-f="w">' + L('Wrong') + ' (' + wa + ')</button><button type="button" data-f="u">' + L('Not attempted') + ' (' + ua + ')</button><button type="button" data-f="c">' + L('Correct') + ' (' + ca + ')</button></div><div id="mk-sol"></div></div>';
    rankBox(num(tot), Math.round(tt));
    document.body.classList.remove('mk-on');
    $('#mk-again').onclick = function () { ls(KEY, null); fresh(); begin(); };
    var rb = $('#mk-retry'); if (rb) rb.onclick = function () {
      var W = []; flat.forEach(function (it, i) { if (S.ans[i] !== null && !right(it.q, S.ans[i]) && it.q.n === undefined && !it.q.ms) W.push(it.q); });
      for (var k = W.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = W[k]; W[k] = W[j]; W[j] = t; }
      var box = $('#mk-rq'), n = 0, sc = 0; rb.disabled = true;
      function nx() {
        if (n >= W.length) { box.innerHTML = '<div class="panel"><h3>' + L('Retry score: {0} / {1}', sc, W.length) + '</h3></div>'; return; }
        var q = W[n];
        box.innerHTML = '<div class="panel"><p class="small muted">' + L('Question {0}', n + 1) + ' / ' + W.length + '</p><div class="mk-q">' + q.q + '</div><div class="sq-o">' + q.o.map(function (o, j) { return '<button type="button" class="btn ghost" data-j="' + j + '">' + o + '</button>'; }).join('') + '</div><div class="sq-f"></div></div>';
        box.querySelectorAll('.sq-o button').forEach(function (bt) { bt.onclick = function () {
          var j = +bt.getAttribute('data-j'), ok = j === q.a; if (ok) sc++;
          box.querySelectorAll('.sq-o button').forEach(function (x, k2) { x.disabled = true; if (k2 === q.a) x.classList.add('sq-ok'); else if (k2 === j) x.classList.add('sq-no'); });
          box.querySelector('.sq-f').innerHTML = '<p class="mk-e"><b>' + L('Explanation:') + '</b> ' + q.e + '</p><p class="rq-wrap"><button type="button" class="rq" onclick="a2zRQ(this)">⚑ Report an issue with this question</button></p><button class="btn" type="button" id="mk-rn">' + L('Next') + '</button>';
          n++; $('#mk-rn').onclick = nx;
        }; });
      }
      nx();
    };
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
      if (q.p !== undefined && q.p !== lastP) { h += '<details class="mk-passage"><summary>' + L('Passage') + '</summary>' + T.passages[q.p] + '</details>'; }
      lastP = q.p === undefined ? -1 : q.p;
      h += '<div class="mk-s mk-' + k + '"><div class="small muted">' + esc(T.sections[it.s].name) + ' · Q' + (i - firstOf(it.s) + 1) + ' · ' + (part(q, a) ? 'Partly correct: +' + part(q, a) : L(k === 'c' ? 'Correct' : k === 'w' ? 'Wrong' : 'Not attempted')) + ' · ' + fmt(S.time[i]) + '</div><div class="mk-q">' + q.q + '</div><ol type="A">' +
        (q.n !== undefined ? '' : q.o.map(function (o, j) { var g = q.ms ? q.ms.indexOf(j) >= 0 : j === q.a, y = q.ms ? !!a && a.indexOf(j) >= 0 : j === a; return '<li class="' + (g ? 'ok' : y ? 'no' : '') + '">' + o + (g ? ' ✓' + (q.ms && y ? ' (you ticked this)' : '') : y ? L(' ✗ (your answer)') : '') + '</li>'; }).join('')) +
        '</ol>' + (q.n !== undefined ? '<p class="small"><b>' + L('Correct answer: {0}', num(q.n)) + '</b>' + (a === null ? '' : L(' · your answer: ') + esc(String(a)) + (k === 'c' ? ' ✓' : ' ✗')) + '</p>' : '') + '<p class="mk-e"><b>' + L('Explanation:') + '</b> ' + q.e + '</p><p class="rq-wrap"><button type="button" class="rq" onclick="a2zRQ(this)">⚑ Report an issue with this question</button></p>' + (q.r ? '<p class="small"><a href="' + q.r + '">' + L('Study this topic →') + '</a></p>' : '') + '</div>';
    });
    $('#mk-sol').innerHTML = h || '<p class="muted">' + L('Nothing here.') + '</p>';
    if (T.lang) $('#mk-sol').querySelectorAll('.mk-q,ol,.mk-e').forEach(function (el) { el.setAttribute('lang', T.lang); });
  }
})();
