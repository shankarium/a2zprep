/* A2Z Prep visual lessons: animated pictures revealed step by step, read aloud by the phone's own voice. No video download. */
(function () {
  var synth = window.speechSynthesis, live = null, calm = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  function get(k, d) { try { return localStorage.getItem(k) || d } catch (e) { return d } }
  function set(k, v) { try { localStorage.setItem(k, v) } catch (e) {} }
  function esc(x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c] }) }
  function voice(t) { if (!synth) return null; var v = synth.getVoices(); if (/[\u0900-\u097F]/.test(t)) return v.filter(function (x) { return /^hi/i.test(x.lang) })[0] || null; return v.filter(function (x) { return /en[-_]IN/i.test(x.lang) })[0] || v.filter(function (x) { return /^en/i.test(x.lang) })[0] || null }
  if (synth && synth.addEventListener) synth.addEventListener('voiceschanged', function () {});
  function spoken(s) {
    return s.replace(/×/g, ' times ').replace(/÷/g, ' divided by ').replace(/(\d)\s*%/g, '$1 percent').replace(/₹\s?([\d,.]+)( crore| lakh)?/g, '$1$2 rupees').replace(/−/g, ' minus ').replace(/→/g, ', ').replace(/=/g, ' equals ')
      .replace(/²/g, ' squared').replace(/³/g, ' cubed').replace(/√/g, ' root ').replace(/π/g, ' pi ').replace(/θ/g, ' theta ').replace(/°/g, ' degrees').replace(/(\d)–(\d)/g, '$1 to $2').replace(/≥/g, ' at least ').replace(/≤/g, ' at most ').replace(/≠/g, ' not equal to ').replace(/\s\/\s/g, ' by ');
  }
  function spokenHi(s) {
    return s.replace(/×/g, ' गुणा ').replace(/÷/g, ' भाग ').replace(/(\d)\s*%/g, '$1 प्रतिशत').replace(/₹\s?([\d,.]+)( करोड़| लाख)?/g, '$1$2 रुपये').replace(/−/g, ' घटा ').replace(/\+/g, ' जोड़ ').replace(/→/g, ', ').replace(/=/g, ' बराबर ')
      .replace(/²/g, ' का वर्ग').replace(/³/g, ' का घन').replace(/√/g, ' वर्गमूल ').replace(/π/g, ' पाई ').replace(/θ/g, ' थीटा ').replace(/°/g, ' डिग्री').replace(/(\d)–(\d)/g, '$1 से $2').replace(/(\d)\/(\d)/g, '$1 बटा $2').replace(/ई\.पू\./g, 'ईसा पूर्व');
  }
  var TX = {
    en: { play: 'Play this lesson', net: 'No internet. Tap to try again', qh: '🧠 Quick check', tap: 'Tap your answer, then see why.', go: 'Tap ▸ to go on.', ok: 'Correct! ', no: 'Not quite. ', end: 'Lesson complete', next: 'Next: ', prac: 'Practise questions', again: 'Watch again', read: 'Now read the notes below once. They will feel easy.' },
    hi: { play: 'यह पाठ हिंदी में चलाएँ', net: 'इंटरनेट नहीं है। फिर से दबाएँ', qh: '🧠 झटपट सवाल', tap: 'अपना उत्तर दबाइए, फिर कारण देखिए।', go: 'आगे बढ़ने के लिए ▸ दबाइए।', ok: 'सही! ', no: 'सही नहीं। ', end: 'पाठ पूरा हुआ', next: 'अगला: ', prac: 'प्रश्नों का अभ्यास', again: 'फिर से देखें', read: 'अब नीचे के नोट्स एक बार पढ़ लीजिए। वे आसान लगेंगे।' }
  };
  document.querySelectorAll('.vz[data-src]').forEach(function (root) {
    var D = null, i = 0, k = 0, on = false, tm = null, mute = get('a2z-vz-mute', '0') === '1', rate = +get('a2z-vz-rate', '1') || 1, sayId = 0;
    var st = root.querySelector('.vz-st'), cap = root.querySelector('.vz-cap'), ctl = root.querySelector('.vz-ctl'), seg = root.querySelector('.vz-seg');
    var hi = root.getAttribute('data-hi'), lang = hi && get('a2z-vz-lang', 'en') === 'hi' ? 'hi' : 'en', T = TX[lang], memo = {};
    var goT = root.querySelector('.vz-go span'), nv = root.querySelector('.vz-nv');
    function setLang(x, keep) {
      lang = x; T = TX[x]; if (keep) { set('a2z-vz-lang', x); document.dispatchEvent(new CustomEvent('a2z-vz-lang', { detail: x })) } goT.textContent = T.play;
      root.querySelectorAll('[data-lg]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-lg') === x ? 'true' : 'false') });
      if (nv) { var v = synth ? synth.getVoices() : []; nv.hidden = !(x === 'hi' && v.length && !v.some(function (y) { return /^hi/i.test(y.lang) })) }
    }
    function load(x) {
      if (memo[x]) return Promise.resolve(memo[x]);
      return fetch(x === 'hi' ? hi : root.getAttribute('data-src')).then(function (r) { if (!r.ok) throw 0; return r.json() }).then(function (j) { return memo[x] = j });
    }
    var Q = function (a) { return root.querySelector('[data-v=' + a + ']') };
    root.querySelector('.vz-go').addEventListener('click', function () {
      var b = this; b.disabled = true; b.classList.add('ld');
      load(lang).then(function (j) {
        D = j; root.classList.add('on'); ctl.hidden = false; cap.hidden = false; seg.hidden = false;
        seg.innerHTML = D.map(function (s, n) { return '<button type="button" data-seg="' + n + '" aria-label="Picture ' + (n + 1) + '"><i></i></button>' }).join('');
        on = true; show(0); play();
        if (window.gtag) gtag('event', 'visual_lesson', { lesson: root.getAttribute('data-vz'), lang: lang });
      }).catch(function () { b.disabled = false; b.classList.remove('ld'); goT.textContent = T.net });
    });
    root.querySelectorAll('[data-lg]').forEach(function (b) {
      b.addEventListener('click', function () {
        var x = b.getAttribute('data-lg'); if (x === lang && D) return; var was = lang; setLang(x, true);
        if (!D) { root.querySelector('.vz-go').click(); return }
        pause(); load(x).then(function (j) { D = j; show(i); play() }).catch(function () { setLang(was, true); cap.textContent = TX[x].net });
      });
    });
    setLang(lang);
    if (hi) document.addEventListener('a2z-vz-lang', function (e) { if (!D && lang !== e.detail) setLang(e.detail) });   // one choice for every lesson on the page
    if (hi && synth && synth.addEventListener) synth.addEventListener('voiceschanged', function () { setLang(lang) });
    function show(n) {
      clearTimeout(tm); if (synth) synth.cancel(); sayId++; i = n; k = 0; var s = D[i];
      seg.querySelectorAll('button').forEach(function (b, m) { b.className = m < i ? 'done' : m === i ? 'now' : '' });
      if (s.q) {
        st.innerHTML = '<div class="vz-q"><p class="vz-qh">' + T.qh + '</p><p class="vz-qt">' + esc(s.q) + '</p><div>' + s.o.map(function (o, m) { return '<button type="button" data-o="' + m + '">' + esc(o) + '</button>' }).join('') + '</div><p class="vz-why" aria-live="polite" hidden></p></div>';
        cap.textContent = T.tap;
      } else {
        st.innerHTML = '<p class="vz-t">' + esc(s.t) + '</p><svg viewBox="0 0 360 ' + s.h + '" role="img" aria-label="' + esc(s.t) + '">' + s.svg + '</svg>'; step(0);
      }
      Q('prev').disabled = i === 0;
    }
    function step(m) {
      k = m; var s = D[i];
      st.querySelectorAll('[data-k]').forEach(function (e) { var z = +e.getAttribute('data-k'); e.classList.toggle('in', z <= k); e.classList.toggle('new', z === k && k > 0) });
      cap.textContent = s.say[k]; var b = seg.children[i]; if (b) b.firstChild.style.width = ((k + 1) / s.say.length * 100) + '%';
    }
    function say(t, done) {
      var id = ++sayId, fin = function () { if (id === sayId) { sayId++; clearTimeout(tm); done() } }, ms = Math.max(1900, t.split(' ').length * 390) / rate;
      clearTimeout(tm);
      if (!mute && synth) {
        try {
          synth.cancel(); var x = lang === 'hi' ? spokenHi(t) : spoken(t), u = new SpeechSynthesisUtterance(x), v = voice(x); if (v) u.voice = v; if (lang === 'hi' && !v) v = synth.getVoices().filter(function (x) { return /^hi/i.test(x.lang) })[0] || null, v && (u.voice = v); u.lang = v ? v.lang : lang === 'hi' ? 'hi-IN' : /[\u0900-\u097F]/.test(x) ? 'hi-IN' : 'en-IN'; u.rate = rate; u.onend = fin;
          u.onerror = function (e) { if (id === sayId && e.error !== 'canceled' && e.error !== 'interrupted') tm = setTimeout(fin, ms) };
          synth.speak(u); tm = setTimeout(fin, ms * 1.9 + 3000); return;
        } catch (e) {}
      }
      tm = setTimeout(fin, ms);
    }
    function run() {
      if (!on) return; var s = D[i];
      if (s.q) { say(s.q, function () {}); clearTimeout(tm); return }
      say(s.say[k], function () { if (on) tm = setTimeout(function () { if (on) fwd() }, 350) });
    }
    function fwd() { var s = D[i]; if (!s.q && k < s.say.length - 1) { step(k + 1); run() } else if (i < D.length - 1) { show(i + 1); run() } else end() }
    function play() { if (live && live !== pause) live(); live = pause; on = true; Q('play').innerHTML = '❚❚<span class="vh">Pause</span>'; run() }
    function pause() { on = false; clearTimeout(tm); sayId++; if (synth) synth.cancel(); Q('play').innerHTML = '▶<span class="vh">Play</span>' }
    function end() {
      pause(); var nx = root.getAttribute('data-next'), pr = root.getAttribute('data-prac');
      st.innerHTML = '<div class="vz-end"><p>🎉</p><h3>' + T.end + '</h3><div>' + (nx ? '<a class="btn" href="' + esc(nx) + '">' + T.next + esc(root.getAttribute('data-nextt')) + '</a>' : '') + (pr ? '<a class="btn alt" href="' + esc(pr) + '">' + T.prac + '</a>' : '') + '<button type="button" class="btn ghost" data-seg="0">' + T.again + '</button></div></div>';
      cap.textContent = T.read;
    }
    root.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-v],[data-seg],[data-o]'); if (!b || !D) return; var a = b.getAttribute('data-v');
      if (b.hasAttribute('data-seg')) { show(+b.getAttribute('data-seg')); play() }
      else if (b.hasAttribute('data-o')) {
        var s = D[i], m = +b.getAttribute('data-o'); st.querySelectorAll('[data-o]').forEach(function (x, z) { x.disabled = true; if (z === s.a) x.className = 'ok'; else if (z === m) x.className = 'no' });
        var w = st.querySelector('.vz-why'), t = (m === s.a ? T.ok : T.no) + s.why; w.hidden = false; w.textContent = t; cap.textContent = T.go; if (on) say(t, function () { tm = setTimeout(function () { if (on) fwd() }, 900) });
      }
      else if (a === 'play') on ? pause() : play();
      else if (a === 'next') { if (live && live !== pause) live(); var w0 = on; sayId++; clearTimeout(tm); if (synth) synth.cancel(); if (w0) fwd(); else { on = false; var s2 = D[i]; if (!s2.q && k < s2.say.length - 1) step(k + 1); else if (i < D.length - 1) show(i + 1); else end() } }
      else if (a === 'prev') { var w1 = on; if (k > 0 && !D[i].q) show(i); else if (i > 0) show(i - 1); if (w1) run() }
      else if (a === 'mute') { mute = !mute; set('a2z-vz-mute', mute ? '1' : '0'); lab(); if (on) run() }
      else if (a === 'rate') { rate = rate >= 1.3 ? .8 : rate >= 1 ? 1.3 : 1; set('a2z-vz-rate', rate); lab(); if (on) run() }
    });
    function lab() { Q('mute').innerHTML = (mute ? '🔇' : '🔊') + '<span class="vh">' + (mute ? 'Turn voice on' : 'Turn voice off') + '</span>'; Q('rate').innerHTML = '<span class="vh">Speed </span>' + (rate === 1 ? '1×' : rate + '×') }
    lab();
  });
  document.addEventListener('visibilitychange', function () { if (document.hidden && live) live() });
  window.addEventListener('pagehide', function () { if (synth) synth.cancel() });
})();
