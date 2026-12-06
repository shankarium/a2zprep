/* A2Z Prep Kids game engine. A page defines window.KIDS = {id, skills:{key:{name, icon, lv:[3 labels], make(level) -> question}}}
   A question is {q, scene, opts:[{v, h, n}], ans, wide, col, txt, ex, say}. Helpers live on window.KH so skill files can use them. */
(function () {
  const $ = id => document.getElementById(id);
  const K0 = window.KIDS, G = K0.skills, K = Object.keys(G), KEY = 'a2zk-' + K0.id;
  const PIP = '<svg class="pip" viewBox="0 0 120 120" aria-hidden="true"><ellipse cx="60" cy="113" rx="32" ry="5" fill="#000" opacity=".12"/><path d="M18 70c-9 4-11 13-6 17 7-2 11-9 11-16zM102 70c9 4 11 13 6 17-7-2-11-9-11-16z" fill="#fab005"/><circle cx="60" cy="64" r="44" fill="#ffd43b" stroke="#e8a800" stroke-width="3"/><path d="M58 21c-5-9 1-16 8-14-6 2-6 8-3 14z" fill="#e8a800"/><g class="eyes"><circle cx="44" cy="56" r="10" fill="#fff"/><circle cx="76" cy="56" r="10" fill="#fff"/><circle cx="46" cy="58" r="5" fill="#2b2100"/><circle cx="78" cy="58" r="5" fill="#2b2100"/></g><path d="M51 71l9 9 9-9z" fill="#f76707"/><circle cx="33" cy="77" r="6" fill="#ff8fb1" opacity=".6"/><circle cx="87" cy="77" r="6" fill="#ff8fb1" opacity=".6"/></svg>';
  document.querySelectorAll('.pipbox').forEach(b => b.innerHTML = PIP);
  const H = window.KH;
  const { rnd, pickOne } = H;
  const COL = H.COL;

  let S = { v: 1, snd: true, stars: 0, stk: 0, sk: {} };
  try { const v = JSON.parse(localStorage.getItem(KEY) || 'null'); if (v && v.v === 1) S = v } catch (e) { }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)) } catch (e) { } };
  K.forEach(k => { S.sk[k] = S.sk[k] || { l: 0, h: [], a: 0, c: 0 } });

  let AC = null;
  const tone = (f, d = .15, w = 0, type = 'sine') => { if (!S.snd) return; try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const o = AC.createOscillator(), g = AC.createGain(); o.type = type; o.frequency.value = f; const st = AC.currentTime + w; g.gain.setValueAtTime(.0001, st); g.gain.exponentialRampToValueAtTime(.25, st + .02); g.gain.exponentialRampToValueAtTime(.0001, st + d); o.connect(g).connect(AC.destination); o.start(st); o.stop(st + d + .05) } catch (e) { } };
  const sfx = { ok: () => { tone(660); tone(880, .2, .12) }, no: () => tone(200, .25, 0, 'triangle'), up: () => [523, 659, 784, 1047].forEach((f, i) => tone(f, .18, i * .11)) };
  const plain = s => String(s).replace(/<[^>]+>/g, ' ').replace(/[\u{1F000}-\u{1FFFF}☀-➿️]/gu, '').replace(/\s+/g, ' ').trim();
  const say = txt => { if (!S.snd) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(plain(txt)); u.lang = 'en-IN'; u.rate = .9; speechSynthesis.speak(u) } catch (e) { } };

  const burst = () => { const b = $('board'); for (let i = 0; i < 26; i++) { const c = document.createElement('span'); c.className = 'cf'; c.style.background = COL[i % 5]; c.style.setProperty('--x', rnd(-260, 260) + 'px'); c.style.setProperty('--y', rnd(-220, 160) + 'px'); b.appendChild(c); setTimeout(() => c.remove(), 1200) } };
  const pipDo = c => { const p = document.querySelector('#pip2 .pip'); if (!p) return; p.classList.remove('happy', 'oops'); void p.offsetWidth; p.classList.add(c) };
  const STAR = '<svg viewBox="0 0 24 24"><path d="M12 2l3 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.8 5.7 21.4l1.5-7.1L1.8 9.4 9 8.6z" fill="FILL"/></svg>';
  const STK = ['mango', 'balloon', 'fish', 'ball', 'flower', 'sun'];
  const stkSvg = i => `<svg viewBox="0 0 60 60" style="filter:hue-rotate(${i > 5 ? 150 : 0}deg)"><use href="#${STK[i % 6]}"/></svg>`;

  const drawHome = () => {
    $('skills').innerHTML = K.map(k => { const s = S.sk[k]; return `<button class="tile" data-g="${k}"><span class="ic">${G[k].icon}</span><b>${G[k].name}</b><span class="meter" aria-label="Level ${s.l + 1} of 3">${[0, 1, 2].map(i => `<i class="${i <= s.l ? 'on' : ''}"></i>`).join('')}</span></button>` }).join('');
    $('stars').textContent = S.stars; $('stkN').textContent = S.stk;
    $('prog').innerHTML = K.map(k => { const s = S.sk[k]; return `<tr><td data-l="Skill">${G[k].name}</td><td class="r" data-l="Level">${s.l + 1} · ${G[k].lv[s.l]}</td><td class="r" data-l="First try">${s.a ? Math.round(100 * s.c / s.a) + '% of ' + s.a : 'Not played'}</td></tr>` }).join('')
  };

  const N = 8; let R = null, Q = null, first = true, busy = false, hinted = false, lastK = null;
  const pickMix = () => { let best = null, bs = -1; for (const k of K) { if (k === lastK && K.length > 1) continue; const s = S.sk[k]; const sc = (3 - s.l) + (s.a ? (1 - s.c / s.a) * 3 : 1.5) + Math.random() * 1.6; if (sc > bs) { bs = sc; best = k } } return best };
  const dots = () => { $('dots').innerHTML = Array.from({ length: N }, (_, i) => `<i class="${i < R.n ? 'on' : i === R.n ? 'now' : ''}"></i>`).join('') };
  const start = mode => { R = { mode, n: 0, ok: 0 }; $('home').hidden = true; $('play').hidden = false; $('end').hidden = true; window.scrollTo(0, 0); next() };
  const next = () => {
    if (R.n >= N) return finish();
    const k = R.mode === 'mix' ? pickMix() : R.mode; lastK = k; R.k = k; const l = S.sk[k].l;
    Q = G[k].make(l); first = true; busy = false; hinted = false;
    $('q').innerHTML = Q.q; $('lvl').textContent = `${G[k].name} · level ${l + 1} of 3 · ${G[k].lv[l]}`;
    $('scene').innerHTML = Q.scene || ''; $('fb').textContent = ''; $('fb').className = 'fb'; $('ex').textContent = ''; $('nextB').hidden = true;
    $('opts').className = 'opts' + (Q.wide ? ' wide' : '') + (Q.col ? ' col' : '');
    $('opts').innerHTML = Q.opts.map(o => `<button class="opt${Q.txt ? ' txt' : ''}" data-v="${String(o.v).replace(/"/g, '&quot;')}" aria-label="${plain(o.n || o.h || o.v).replace(/"/g, '')}">${o.h}</button>`).join('');
    $('hint').hidden = !$('scene').querySelector('.o'); dots(); say(Q.say || Q.q)
  };
  const adapt = ok => {
    const s = S.sk[R.k]; s.a++; if (ok) s.c++; s.h.push(ok ? 1 : 0); const f = s.h.slice(-5);
    if (f.length === 5 && f.reduce((a, b) => a + b, 0) >= 4 && s.l < 2) { s.l++; s.h = []; return 'up' }
    if (s.h.length >= 2 && !s.h[s.h.length - 1] && !s.h[s.h.length - 2] && s.l > 0) { s.l--; s.h = []; return 'down' } return ''
  };
  const finish = () => {
    const st = R.ok >= 7 ? 3 : R.ok >= 5 ? 2 : 1; S.stars += st; let won = ''; if (S.stk < 12) { won = stkSvg(S.stk); S.stk++ } save(); drawHome();
    $('endS').innerHTML = [0, 1, 2].map(i => STAR.replace('FILL', i < st ? '#e0336b' : '#e9dcae')).join('');
    $('endP').textContent = `${R.ok} of ${N} right on the first try.` + (won ? ' New sticker:' : ''); $('endK').innerHTML = won; $('end').hidden = false; sfx.up(); say('Round complete!')
  };
  const goOn = m => { if (Q.ex) { $('ex').textContent = Q.ex; $('nextB').hidden = false; say(($('fb').textContent || '') + ' ' + Q.ex) } else { say($('fb').textContent); setTimeout(next, m ? 1700 : 1100) } };

  $('opts').addEventListener('click', e => {
    const b = e.target.closest('.opt'); if (!b || busy || b.classList.contains('no')) return;
    const ok = String(Q.ans) === b.dataset.v;
    if (ok) {
      busy = true; b.classList.add('ok'); let m = ''; if (first && !hinted) { m = adapt(true); R.ok++ } R.n++; S.stars++; save(); dots(); $('stars').textContent = S.stars; pipDo('happy');
      if (m === 'up') { $('fb').textContent = 'Level up!'; $('fb').classList.add('up'); sfx.up(); burst() } else { $('fb').textContent = pickOne(['Super!', 'Well done!', 'You got it!', 'Brilliant!', 'Shabash!']); sfx.ok() }
      goOn(m); return
    }
    b.classList.add('no'); sfx.no(); pipDo('oops');
    if (first && !hinted) { const m = adapt(false); save(); if (m === 'down') { busy = true; first = false; $('fb').textContent = "Let's try an easier one"; say("Let's try an easier one"); setTimeout(next, 1500); return } }
    first = false; $('fb').textContent = 'Try again'; say('Try again')
  });
  $('nextB').addEventListener('click', next);
  $('hint').addEventListener('click', () => { if (busy) return; hinted = true; const els = [...$('scene').querySelectorAll('.o:not(.x)')]; els.forEach(e => e.classList.remove('n')); els.forEach((e, i) => setTimeout(() => { e.dataset.n = i + 1; e.classList.add('n'); say(String(i + 1)); tone(500 + i * 30, .08) }, i * 750)) });
  $('skills').addEventListener('click', e => { const b = e.target.closest('.tile'); if (b) start(b.dataset.g) });
  $('mix').addEventListener('click', () => start('mix'));
  $('say').addEventListener('click', () => Q && say(Q.say || Q.q));
  const goHome = () => { $('play').hidden = true; $('end').hidden = true; $('home').hidden = false; drawHome(); try { speechSynthesis.cancel() } catch (e) { } };
  $('back').addEventListener('click', goHome); $('home2').addEventListener('click', goHome);
  $('again').addEventListener('click', () => start(R.mode));
  $('book').addEventListener('click', () => { $('stk').innerHTML = Array.from({ length: 12 }, (_, i) => `<span>${i < S.stk ? stkSvg(i) : '?'}</span>`).join(''); $('books').hidden = false });
  $('closeB').addEventListener('click', () => $('books').hidden = true);
  const sndUI = () => { $('snd').textContent = S.snd ? 'Sound on' : 'Sound off'; $('snd').setAttribute('aria-pressed', S.snd) };
  $('snd').addEventListener('click', () => { S.snd = !S.snd; save(); sndUI(); if (!S.snd) try { speechSynthesis.cancel() } catch (e) { } });
  $('reset').addEventListener('click', () => { S = { v: 1, snd: S.snd, stars: 0, stk: 0, sk: {} }; K.forEach(k => S.sk[k] = { l: 0, h: [], a: 0, c: 0 }); save(); goHome() });
  sndUI(); drawHome();
})();
