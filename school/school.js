/* A2Z Prep School practice: a chapter defines window.SCH = {id, lv:[3 labels], gen(level) -> {q, opts:[...], ans, sol}}.
   Adaptive: 4 of the last 5 right on the first try moves up; 2 misses in a row moves down. Progress stays in this browser. */
(function () {
  const box = document.getElementById('sp'); if (!box || !window.SCH) return;
  const C = window.SCH, KEY = 'a2z-sch-' + C.id;
  let S = { l: 0, h: [], a: 0, c: 0, best: 0, run: 0 };
  try { const v = JSON.parse(localStorage.getItem(KEY) || 'null'); if (v && typeof v.l === 'number') S = Object.assign(S, v) } catch (e) { }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)) } catch (e) { } };
  const $ = s => box.querySelector(s);
  let Q = null, done = false;
  const L = ['A', 'B', 'C', 'D', 'E'];
  const stats = () => {
    $('.sp-lv').innerHTML = `Level ${S.l + 1} of 3 · <b>${C.lv[S.l]}</b>`;
    $('.sp-meter').innerHTML = [0, 1, 2].map(i => `<i class="${i <= S.l ? 'on' : ''}"></i>`).join('');
    $('.sp-st').textContent = S.a ? `${S.c} of ${S.a} right on the first try · streak ${S.run}` : 'No questions answered yet';
  };
  const next = () => {
    Q = C.gen(S.l); done = false;
    $('.sp-q').innerHTML = Q.q;
    $('.sp-o').innerHTML = Q.opts.map((o, i) => `<button type="button" class="sp-opt" data-v="${String(o).replace(/"/g, '&quot;')}"><span class="sp-k">${L[i]}</span><span>${o}</span></button>`).join('');
    $('.sp-fb').innerHTML = ''; $('.sp-sol').hidden = true; $('.sp-sol').innerHTML = ''; $('.sp-next').hidden = true; $('.sp-show').hidden = false;
    stats();
  };
  const adapt = ok => {
    S.a++; if (ok) { S.c++; S.run++; S.best = Math.max(S.best, S.run) } else S.run = 0;
    S.h.push(ok ? 1 : 0); const f = S.h.slice(-5); let m = '';
    if (f.length === 5 && f.reduce((a, b) => a + b, 0) >= 4 && S.l < 2) { S.l++; S.h = []; m = 'up' }
    else if (S.h.length >= 2 && !S.h[S.h.length - 1] && !S.h[S.h.length - 2] && S.l > 0) { S.l--; S.h = []; m = 'down' }
    save(); return m
  };
  const reveal = () => { $('.sp-sol').innerHTML = '<h3>Step-by-step solution</h3>' + Q.sol; $('.sp-sol').hidden = false; $('.sp-show').hidden = true; $('.sp-next').hidden = false; };
  $('.sp-o').addEventListener('click', e => {
    const b = e.target.closest('.sp-opt'); if (!b || done || b.classList.contains('no')) return;
    const ok = b.dataset.v === String(Q.ans); const first = !box.querySelector('.sp-opt.no');
    if (ok) {
      b.classList.add('ok'); done = true; const m = first ? adapt(true) : '';
      $('.sp-fb').innerHTML = first ? (m === 'up' ? '<b class="up">Correct! Level up: questions get harder now.</b>' : '<b class="good">Correct!</b>') : '<b class="good">Correct on the second try.</b> Read the solution to see where the first answer went wrong.';
      reveal();
    } else {
      b.classList.add('no');
      if (first) { const m = adapt(false); $('.sp-fb').innerHTML = m === 'down' ? '<b class="bad">Not quite.</b> We will go back to an easier level. Try once more, or see the solution.' : '<b class="bad">Not quite.</b> Try once more, or see the solution.' }
      else { done = true; $('.sp-fb').innerHTML = '<b class="bad">Not this one either.</b> Here is how to solve it.'; box.querySelectorAll('.sp-opt').forEach(x => { if (x.dataset.v === String(Q.ans)) x.classList.add('ok') }); reveal() }
    }
    stats();
  });
  const shareBox = () => {
    if (S.a < 5 || !window.a2zShare) return;
    const t = ((document.querySelector('h1') || {}).textContent || document.title).replace(/\s+/g, ' ').trim();
    const txt = (S.c / S.a >= .5 ? `I reached level ${S.l + 1} of 3 in "${t}" practice on A2Z Prep (${S.c}/${S.a} right). Can you beat me?` : `I am practising "${t}" on A2Z Prep. Join me!`) + ` Free: ${location.origin}${location.pathname}`;
    let b = document.getElementById('sp-share'); if (!b) { b = document.createElement('div'); b.id = 'sp-share'; box.insertAdjacentElement('afterend', b) }
    b.innerHTML = window.a2zShare(txt, 'Share your progress and challenge a friend.', 'practice-score');
  };
  new MutationObserver(shareBox).observe(box.querySelector('.sp-fb'), { childList: true });
  $('.sp-show').addEventListener('click', () => { if (!done) { if (!box.querySelector('.sp-opt.no')) adapt(false); done = true; box.querySelectorAll('.sp-opt').forEach(x => { if (x.dataset.v === String(Q.ans)) x.classList.add('ok') }); stats() } reveal() });
  $('.sp-next').addEventListener('click', () => { next(); box.scrollIntoView({ behavior: 'smooth', block: 'start' }) });
  $('.sp-reset').addEventListener('click', () => { S = { l: 0, h: [], a: 0, c: 0, best: 0, run: 0 }; save(); next() });
  next();
})();
