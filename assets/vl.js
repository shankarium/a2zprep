/* A2Z Prep visual lesson player: scenes revealed step by step, read aloud by the phone's own voice. No video download. */
(function () {
  var synth = window.speechSynthesis, current = null;
  document.querySelectorAll('.vl-embed [data-vl-open]').forEach(function (b) {
    b.addEventListener('click', function () {
      var box = b.closest('.vl-embed'), host = box.querySelector('.vl-host');
      if (current && current !== host) { if (synth) synth.cancel(); current.innerHTML = ''; current.hidden = true }
      host.hidden = false; current = host; mount(host, JSON.parse(document.getElementById(b.getAttribute('data-vl-open')).textContent));
      host.scrollIntoView({ block: 'start', behavior: 'smooth' });
    });
  });
  var solo = document.getElementById('vl'); if (solo) mount(solo, JSON.parse(document.getElementById('vl-data').textContent));
function mount(root, L) {
  var S = L.scenes, i = 0, k = -1, playing = false, timer = null, voice = null, rate = 1;
  try { rate = parseFloat(localStorage.getItem('a2z-vl-rate')) || 1 } catch (e) {}
  function pickVoice() {
    if (!synth) return; var vs = synth.getVoices();
    voice = vs.filter(function (v) { return /en[-_]IN/i.test(v.lang) })[0] || vs.filter(function (v) { return /^en/i.test(v.lang) })[0] || null;
  }
  if (synth) { pickVoice(); synth.onvoiceschanged = pickVoice }
  root.innerHTML =
    '<div class="vl-stage"><div class="vl-top"><span class="vl-count"></span><span class="vl-title"></span></div>' +
    '<div class="vl-bar"><i></i></div><div class="vl-scene" aria-live="polite"></div><p class="vl-cap"></p></div>' +
    '<div class="vl-ctl"><button class="btn ghost" data-a="prev" type="button" aria-label="Previous">◀ Back</button>' +
    '<button class="btn" data-a="play" type="button">▶ Play with voice</button>' +
    '<button class="btn ghost" data-a="step" type="button">Next step ▶</button></div>' +
    '<div class="vl-opt"><label>Speed <select data-a="rate"><option value="0.85">Slow</option><option value="1">Normal</option><option value="1.2">Fast</option></select></label>' +
    '<span class="small">Tip: on a slow connection this works the same, the voice comes from your phone.</span></div>' +
    '<ol class="vl-toc"></ol>';
  var $ = function (s) { return root.querySelector(s) };
  $('[data-a=rate]').value = String(rate);
  $('.vl-toc').innerHTML = S.map(function (s, n) { return '<li><button type="button" data-go="' + n + '">' + esc(s.t) + '</button></li>' }).join('');
  function esc(x) { return String(x).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c] }) }
  function sents(s) { return s.q ? [s.q] : s.say }
  function render() {
    var s = S[i]; k = -1;
    $('.vl-count').textContent = (i + 1) + ' / ' + S.length; $('.vl-title').textContent = s.t;
    $('.vl-bar i').style.width = ((i + 1) / S.length * 100) + '%';
    root.querySelectorAll('.vl-toc button').forEach(function (b, n) { b.classList.toggle('on', n === i) });
    var sc = $('.vl-scene');
    if (s.q) {
      sc.innerHTML = '<div class="vl-quiz"><p class="vl-qh">Check yourself</p><p class="vl-q">' + s.q + '</p><div class="vl-opts">' +
        s.o.map(function (o, n) { return '<button type="button" data-o="' + n + '">' + o + '</button>' }).join('') + '</div><p class="vl-why" hidden></p></div>';
      sc.querySelectorAll('[data-o]').forEach(function (b) {
        b.onclick = function () {
          var n = +b.getAttribute('data-o'), ok = n === s.a;
          sc.querySelectorAll('[data-o]').forEach(function (x, m) { x.disabled = true; if (m === s.a) x.classList.add('ok'); else if (m === n) x.classList.add('no') });
          var w = sc.querySelector('.vl-why'); w.hidden = false; w.innerHTML = (ok ? '<b>Correct.</b> ' : '<b>Not quite.</b> ') + s.why;
          if (playing) speak(w.textContent, function () { later(next, 1200) });
        };
      });
    } else sc.innerHTML = '<div class="vl-show">' + s.show + '</div>';
    $('.vl-cap').textContent = ''; $('.vl-cap').hidden = !!s.q;
    step();
  }
  function step() {
    var s = S[i], ss = sents(s);
    if (k >= ss.length - 1) { next(); return }
    k++;
    root.querySelectorAll('.vl-scene [data-k]').forEach(function (el) { el.classList.toggle('in', +el.getAttribute('data-k') <= k) });
    $('.vl-cap').innerHTML = s.q ? '' : ss[k];
    if (playing) {
      if (s.q) { speak(strip(s.q) + '. Pick an answer.', function () {}); return }
      speak(strip(ss[k]), function () { later(step, 500) });
    }
  }
  function next() { if (i < S.length - 1) { i++; render() } else stop() }
  function strip(h) { var d = document.createElement('div'); d.innerHTML = h; return d.textContent.replace(/×/g, ' times ').replace(/÷/g, ' divided by ').replace(/%/g, ' percent').replace(/₹\s?/g, 'rupees ').replace(/−/g, ' minus ') }
  function later(f, ms) { clearTimeout(timer); timer = setTimeout(function () { if (playing) f() }, ms) }
  function speak(t, done) {
    if (synth && voice !== undefined) {
      try {
        synth.cancel(); var u = new SpeechSynthesisUtterance(t); if (voice) u.voice = voice; u.lang = voice ? voice.lang : 'en-IN'; u.rate = rate;
        var fired = false; u.onend = function () { if (!fired) { fired = true; done() } };
        u.onerror = function () { if (!fired) { fired = true; later(done, t.split(' ').length * 380 / rate) } };
        synth.speak(u); return;
      } catch (e) {}
    }
    later(done, Math.max(1800, t.split(' ').length * 380 / rate));
  }
  function play() { playing = true; $('[data-a=play]').textContent = '❚❚ Pause'; k = Math.max(-1, k - 1); step() }
  function stop() { playing = false; clearTimeout(timer); if (synth) synth.cancel(); $('[data-a=play]').textContent = '▶ Play with voice' }
  root.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-a],[data-go]'); if (!b) return;
    var a = b.getAttribute('data-a');
    if (b.hasAttribute('data-go')) { stop(); i = +b.getAttribute('data-go'); render(); $('.vl-stage').scrollIntoView({ block: 'start' }); return }
    if (a === 'play') playing ? stop() : play();
    else if (a === 'step') { if (synth) synth.cancel(); clearTimeout(timer); step() }
    else if (a === 'prev') { stop(); if (i > 0) { i--; render() } }
  });
  $('[data-a=rate]').onchange = function () { rate = parseFloat(this.value); try { localStorage.setItem('a2z-vl-rate', rate) } catch (e) {} };
  root.tabIndex = -1; root.addEventListener('keydown', function (ev) { if (ev.target.closest('input,select,textarea')) return; if (ev.key === 'ArrowRight') { stop(); step() } else if (ev.key === 'ArrowLeft') { stop(); if (i > 0) { i--; render() } } });
  render();
}
})();
