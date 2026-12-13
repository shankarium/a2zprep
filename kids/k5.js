/* A2Z Prep Kids, Class 5 learning games. One script for the Class 5 hub, subject pages and chapter pages.
   Progress lives only in this browser, under localStorage key a2z-k5. A chapter page carries its questions in <script id="k5d" type="application/json">. */
(function () {
  'use strict';
  const $ = id => document.getElementById(id);
  const KEY = 'a2z-k5';
  const LV = ['Easy', 'Medium', 'Hard'];
  const GAMES = {
    quiz: { name: 'Quiz', icon: '❓', tip: 'Pick the right answer' },
    tf: { name: 'True or False race', icon: '⚡', tip: 'Beat the clock' },
    pairs: { name: 'Match the pairs', icon: '🔗', tip: 'Join what goes together' },
    memory: { name: 'Memory flip', icon: '🃏', tip: 'Find the hidden pairs' },
    fill: { name: 'Fill the gap', icon: '✏️', tip: 'Find the missing word' },
    sort: { name: 'Sort it', icon: '🧺', tip: 'Put each one in its basket' },
    order: { name: 'Put in order', icon: '🔢', tip: 'Tap them in the right order' },
    mix: { name: 'Chapter challenge', icon: '🏆', tip: 'A mix of everything. Get all right to win a medal' }
  };
  const GK = Object.keys(GAMES);
  const MEDAL = ['🥉', '🥈', '🥇'];
  const BADGES = [
    ['first', '🎈', 'First round'], ['perfect', '🌟', 'First perfect round'], ['p10', '🏅', '10 perfect rounds'],
    ['s100', '⭐', '100 stars'], ['s500', '🌠', '500 stars'], ['d3', '🔥', '3 days in a row'], ['d7', '🚀', '7 days in a row'],
    ['bronze', '🥉', 'First medal'], ['gold', '🥇', 'First gold medal'], ['racer', '⚡', 'Speed racer'],
    ['brain', '🧠', 'Memory master'], ['all', '🎯', 'Played every game in a chapter'], ['explore', '🧭', 'Played 4 subjects']
  ];
  const PRAISE = ['Great!', 'Super!', 'Well done!', 'Brilliant!', 'You got it!', 'Fantastic!', 'Yes!'];

  /* ---------- saved progress ---------- */
  const blank = () => ({ v: 1, snd: true, best: {}, med: {}, lv: {}, bd: [], days: [], rounds: 0, perfect: 0, hist: [] });
  let S = blank();
  try { const v = JSON.parse(localStorage.getItem(KEY) || 'null'); if (v && v.v === 1) S = Object.assign(blank(), v) } catch (e) { }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)) } catch (e) { } };
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0') };
  const totalStars = () => Object.values(S.best).reduce((a, b) => a + b[0], 0);
  const streak = () => {
    const set = new Set(S.days); let n = 0; const d = new Date();
    if (!set.has(today())) d.setDate(d.getDate() - 1);
    for (; ;) { const k = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); if (!set.has(k)) break; n++; d.setDate(d.getDate() - 1) }
    return n
  };
  const chStars = ch => Object.entries(S.best).reduce((a, [k, b]) => a + (k.startsWith(ch + '/') ? b[0] : 0), 0);
  const medalOf = ch => { const m = S.med[ch] || 0; return m & 4 ? 2 : m & 2 ? 1 : m & 1 ? 0 : -1 };
  const medalHtml = ch => { const m = S.med[ch] || 0; return '<span class="k5med" aria-label="Medals">' + MEDAL.map((e, i) => `<span class="${m & (1 << i) ? '' : 'off'}" title="${LV[i]} challenge">${e}</span>`).join('') + '</span>' };
  const starRow = n => '★'.repeat(n) + '☆'.repeat(3 - n);
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] } return a };

  /* ---------- sound and speech ---------- */
  let AC = null;
  const tone = (f, d = .15, w = 0, type = 'sine') => { if (!S.snd) return; try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const o = AC.createOscillator(), g = AC.createGain(); o.type = type; o.frequency.value = f; const st = AC.currentTime + w; g.gain.setValueAtTime(.0001, st); g.gain.exponentialRampToValueAtTime(.22, st + .02); g.gain.exponentialRampToValueAtTime(.0001, st + d); o.connect(g).connect(AC.destination); o.start(st); o.stop(st + d + .05) } catch (e) { } };
  const sfx = { ok: () => { tone(660); tone(880, .2, .12) }, no: () => tone(200, .25, 0, 'triangle'), win: () => [523, 659, 784, 1047].forEach((f, i) => tone(f, .18, i * .11)), flip: () => tone(440, .06) };
  const plain = s => String(s).replace(/<[^>]+>/g, ' ').replace(/___/g, ' blank ').replace(/[\u{1F000}-\u{1FFFF}☀-➿️★☆]/gu, '').replace(/\s+/g, ' ').trim();
  let LANG = 'en-IN';
  const say = txt => { if (!S.snd) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(plain(txt)); u.lang = LANG; u.rate = .9; speechSynthesis.speak(u) } catch (e) { } };
  const sndUI = () => { const b = $('snd'); if (b) { b.textContent = S.snd ? '🔊 Sound on' : '🔈 Sound off'; b.setAttribute('aria-pressed', S.snd) } };
  if ($('snd')) $('snd').addEventListener('click', () => { S.snd = !S.snd; save(); sndUI(); if (!S.snd) try { speechSynthesis.cancel() } catch (e) { } });
  sndUI();
  const PIP = '<svg class="pip" viewBox="0 0 120 120" aria-hidden="true"><ellipse cx="60" cy="113" rx="32" ry="5" fill="#000" opacity=".12"/><path d="M18 70c-9 4-11 13-6 17 7-2 11-9 11-16zM102 70c9 4 11 13 6 17-7-2-11-9-11-16z" fill="#fab005"/><circle cx="60" cy="64" r="44" fill="#ffd43b" stroke="#e8a800" stroke-width="3"/><path d="M58 21c-5-9 1-16 8-14-6 2-6 8-3 14z" fill="#e8a800"/><g class="eyes"><circle cx="44" cy="56" r="10" fill="#fff"/><circle cx="76" cy="56" r="10" fill="#fff"/><circle cx="46" cy="58" r="5" fill="#2b2100"/><circle cx="78" cy="58" r="5" fill="#2b2100"/></g><path d="M51 71l9 9 9-9z" fill="#f76707"/><circle cx="33" cy="77" r="6" fill="#ff8fb1" opacity=".6"/><circle cx="87" cy="77" r="6" fill="#ff8fb1" opacity=".6"/></svg>';
  document.querySelectorAll('.pipbox').forEach(b => b.innerHTML = PIP);
  const pipDo = c => document.querySelectorAll('.pip').forEach(p => { p.classList.remove('happy', 'oops'); void p.getBoundingClientRect(); p.classList.add(c) });
  const header = () => { if ($('stars')) $('stars').textContent = totalStars() };

  /* ---------- badges ---------- */
  const earned = () => {
    const ts = totalStars(), st = streak(), meds = Object.values(S.med), subj = new Set(S.hist.map(h => h.c.split('/')[0]).concat(Object.keys(S.best).map(k => k.split('/')[0])));
    const byCh = {}; Object.keys(S.best).forEach(k => { const p = k.split('/'); (byCh[p[0] + '/' + p[1]] = byCh[p[0] + '/' + p[1]] || new Set()).add(p[3]) });
    const has = { first: S.rounds >= 1, perfect: S.perfect >= 1, p10: S.perfect >= 10, s100: ts >= 100, s500: ts >= 500, d3: st >= 3, d7: st >= 7, bronze: meds.some(m => m), gold: meds.some(m => m & 4), racer: Object.entries(S.best).some(([k, b]) => k.endsWith('/2/tf') && b[0] === 3), brain: Object.entries(S.best).some(([k, b]) => k.endsWith('/2/memory') && b[0] === 3), all: Object.values(byCh).some(s => s.size >= GK.length), explore: subj.size >= 4 };
    return BADGES.filter(b => has[b[0]]).map(b => b[0])
  };
  const badgeGrid = () => { const e = new Set(S.bd); return BADGES.map(b => `<div class="${e.has(b[0]) ? '' : 'off'}"><span aria-hidden="true">${b[1]}</span>${b[2]}</div>`).join('') };

  const mode = document.body.dataset.k5;
  header();

  /* ---------- hub and subject pages ---------- */
  if (mode === 'hub' || mode === 'subject') {
    document.querySelectorAll('[data-ch]').forEach(a => {
      const ch = a.dataset.ch, s = chStars(ch), r = a.querySelector('.st');
      if (r) r.innerHTML = `⭐ ${s} of 72` + medalHtml(ch);
      const b = a.querySelector('.k5bar i'); if (b) b.style.width = Math.min(100, Math.round(100 * s / 72)) + '%'
    });
    document.querySelectorAll('[data-subj]').forEach(a => {
      const sj = a.dataset.subj, max = +a.dataset.max || 1;
      const s = Object.entries(S.best).reduce((x, [k, b]) => x + (k.startsWith(sj + '/') ? b[0] : 0), 0);
      const m = Object.entries(S.med).filter(([k, v]) => k.startsWith(sj + '/') && v).length;
      a.querySelector('.k5bar i').style.width = Math.min(100, Math.round(100 * s / max)) + '%';
      a.querySelector('.st').textContent = `⭐ ${s} stars · ${m} medal${m === 1 ? '' : 's'}`
    });
    if ($('me')) $('me').innerHTML = `<span>⭐ ${totalStars()} stars</span><span>🏅 ${Object.values(S.med).filter(Boolean).length} chapter medals</span><span>🔥 ${streak()} day${streak() === 1 ? '' : 's'} in a row</span><span>🎮 ${S.rounds} rounds</span>`;
    if ($('badges')) $('badges').innerHTML = badgeGrid();
    if ($('parents')) {
      const MAP = window.K5MAP || {};
      const agg = {};
      Object.entries(S.best).forEach(([k, b]) => { const p = k.split('/'), c = p[0] + '/' + p[1]; const a = agg[c] = agg[c] || { p: 0, n: 0, plays: 0 }; a.p += b[1]; a.n++; a.plays += b[2] });
      const weak = Object.entries(agg).filter(([c, a]) => a.p / a.n < 70).sort((x, y) => x[1].p / x[1].n - y[1].p / y[1].n).slice(0, 6);
      const link = c => MAP[c] ? `<a href="${MAP[c][1]}">${esc(MAP[c][0])}</a>` : esc(c);
      const fmt = t => { const d = new Date(t); return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' }) + ' ' + d.toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit' }) };
      $('weak').innerHTML = weak.length ? weak.map(([c, a]) => `<li>${link(c)}: best scores average ${Math.round(a.p / a.n)}%</li>`).join('') : '<li>Nothing yet. Chapters with best scores under 70% show up here.</li>';
      $('recent').innerHTML = S.hist.length ? S.hist.slice(-10).reverse().map(h => `<tr><td data-l="When">${fmt(h.t)}</td><td data-l="Chapter">${link(h.c)}</td><td data-l="Game">${GAMES[h.g] ? GAMES[h.g].name : h.g} · ${LV[h.l]}</td><td class="r" data-l="Score">${h.ok} of ${h.n} · ${starRow(h.s)}</td></tr>`).join('') : '<tr><td colspan="4">No rounds played yet on this device.</td></tr>';
      $('reset').addEventListener('click', () => { if (confirm('Clear all Class 5 stars, medals and badges on this device?')) { const snd = S.snd; S = blank(); S.snd = snd; save(); location.reload() } })
    }
    return
  }
  if (mode !== 'chapter') return;

  /* ---------- chapter page ---------- */
  const D = JSON.parse($('k5d').textContent);
  const CH = D.subject + '/' + D.slug;
  const HI = D.subject === 'hindi';
  if (HI) LANG = 'hi-IN';
  let L = S.lv[CH] != null ? S.lv[CH] : 0;
  const lvBtns = $('lv').querySelectorAll('button');
  const bestOf = (l, g) => S.best[`${CH}/${l}/${g}`];
  const drawPick = () => {
    lvBtns.forEach((b, i) => { b.setAttribute('aria-pressed', i === L); const st = GK.reduce((a, g) => a + ((bestOf(i, g) || [0])[0]), 0); b.querySelector('small').textContent = `⭐ ${st} of 24` });
    $('games').innerHTML = GK.map(g => { const b = bestOf(L, g); return `<button class="k5g${g === 'mix' ? ' big' : ''}" data-g="${g}"><span class="ic" aria-hidden="true">${GAMES[g].icon}</span><b>${GAMES[g].name}</b><small>${GAMES[g].tip}</small><span class="k5st" aria-label="Best ${b ? b[0] : 0} stars">${b ? starRow(b[0]) : '☆☆☆'}</span></button>` }).join('');
    $('chmed').innerHTML = medalHtml(CH); header()
  };
  lvBtns.forEach((b, i) => b.addEventListener('click', () => { L = i; S.lv[CH] = i; save(); drawPick() }));
  $('games').addEventListener('click', e => { const b = e.target.closest('[data-g]'); if (b) start(b.dataset.g) });

  /* round state */
  let R = null, timer = null;
  const stage = () => $('stage');
  const stopTimer = () => { if (timer) clearInterval(timer); timer = null; $('time').hidden = true };
  const runTimer = (secs, onEnd) => {
    stopTimer(); const t = $('time'); let left = secs; t.hidden = false;
    const draw = () => { t.textContent = '⏱ ' + left; t.classList.toggle('low', left <= 5) };
    draw(); timer = setInterval(() => { left--; draw(); if (left <= 0) { stopTimer(); onEnd() } }, 1000)
  };
  const dots = () => { $('dots').innerHTML = R.total > 12 ? `<b>${Math.min(R.i + 1, R.total)} / ${R.total}</b>` : Array.from({ length: R.total }, (_, i) => `<i class="${i < R.i ? 'on' : i === R.i ? 'now' : ''}"></i>`).join('') };
  const burst = () => { const b = $('end'), col = ['#e0336b', '#2f9e44', '#1c7ed6', '#fab005', '#ae3ec9']; for (let i = 0; i < 30; i++) { const c = document.createElement('span'); c.className = 'cf'; c.style.background = col[i % 5]; c.style.setProperty('--x', (Math.random() * 520 - 260) + 'px'); c.style.setProperty('--y', (Math.random() * 380 - 220) + 'px'); b.appendChild(c); setTimeout(() => c.remove(), 1200) } };
  const fb = (ok, extra) => { $('fb').textContent = ok ? PRAISE[Math.floor(Math.random() * PRAISE.length)] : (extra || 'Not quite'); $('fb').style.color = ok ? 'var(--leaf)' : 'var(--pink)'; ok ? sfx.ok() : sfx.no(); pipDo(ok ? 'happy' : 'oops') };
  const clearFb = () => { $('fb').textContent = ''; $('ex').textContent = ''; $('nextB').hidden = true };
  const showNext = (fn, label) => { const n = $('nextB'); n.textContent = label || 'Next →'; n.hidden = false; n.onclick = () => { n.hidden = true; fn() }; setTimeout(() => n.scrollIntoView({ block: 'nearest', behavior: 'smooth' }), 50) };
  const lang = HI ? ' lang="hi"' : '';
  const qBox = (q, extra) => `<div class="bub"><div class="k5q"${lang}>${q}</div><button class="say" id="sayB" aria-label="Hear it"><svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9z" fill="#fff"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button></div>${extra || ''}`;
  const wireSay = txt => { const b = $('sayB'); if (b) b.onclick = () => { const was = S.snd; S.snd = true; say(txt); S.snd = was } };
  const blankQ = q => esc(q).replace('___', '<span class="k5blank">?</span>');

  const start = g => {
    const lvl = D.levels[LV[L].toLowerCase()];
    R = { g, l: L, ok: 0, miss: 0, i: 0, total: 0, wrong: [], t0: Date.now() };
    $('pick').hidden = true; $('play').hidden = false; $('end').hidden = true; clearFb();
    $('gname').textContent = `${GAMES[g].icon} ${GAMES[g].name} · ${LV[L]}`;
    window.scrollTo(0, 0);
    ({ quiz: gQuiz, tf: gTF, pairs: gPairs, memory: gMemory, fill: gFill, sort: gSort, order: gOrder, mix: gMix })[g](lvl)
  };
  const back = () => { if (R) R.dead = true; stopTimer(); try { speechSynthesis.cancel() } catch (e) { } $('play').hidden = true; $('end').hidden = true; $('pick').hidden = false; drawPick(); window.scrollTo(0, 0) };
  $('back').addEventListener('click', back);

  /* one multiple-choice step, shared by Quiz, Fill (tiles) and the challenge */
  const askChoice = (q, opts, ans, ex, done, sayTxt) => {
    clearFb();
    stage().innerHTML = qBox(q) + `<div class="k5opts">${opts.map(o => `<button class="k5o"${lang} data-v="${esc(o)}">${esc(o)}</button>`).join('')}</div>`;
    wireSay(sayTxt || q);
    stage().querySelectorAll('.k5o').forEach(b => b.addEventListener('click', () => {
      if (R.locked) return; R.locked = true; stopTimer();
      const ok = b.dataset.v === ans;
      stage().querySelectorAll('.k5o').forEach(x => { x.disabled = true; if (x.dataset.v === ans) x.classList.add('ok') });
      if (!ok) b.classList.add('no');
      fb(ok, 'The answer is: ' + ans); $('ex').textContent = ex || ''; done(ok)
    }))
  };
  const askTyped = (q, it, done) => {
    clearFb();
    stage().innerHTML = qBox(blankQ(q.q)) + `<form class="k5in" id="tf1"><input id="ans" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Your answer" placeholder="Type the missing word"><button class="go" style="font-size:20px;min-height:56px;padding:6px 20px">Check</button></form>`;
    wireSay(q.q); setTimeout(() => { const a = $('ans'); if (a && !a.disabled) a.focus() }, 60);
    $('tf1').addEventListener('submit', e => {
      e.preventDefault(); if (R.locked) return; const v = $('ans').value; if (!v.trim()) return; R.locked = true;
      const ok = match(v, it); $('ans').disabled = true;
      fb(ok, 'The answer is: ' + it.a); $('ex').textContent = it.ex || ''; done(ok)
    })
  };
  const norm = s => String(s).toLowerCase().normalize('NFC').replace(/[.,!?;"'’‘“”()]/g, '').replace(/\s+/g, ' ').trim().replace(/^(the|a|an) /, '');
  const match = (v, it) => [it.a].concat(it.alt || []).some(a => norm(a) === norm(v));
  const tilesFor = (it, pool) => shuf([it.a].concat(shuf(pool.filter(x => norm(x) !== norm(it.a) && !(it.alt || []).some(a => norm(a) === norm(x)))).filter((x, i, a) => a.findIndex(y => norm(y) === norm(x)) === i).slice(0, 3)));
  const fillPool = () => Object.values(D.levels).flatMap(l => l.fill.map(f => f.a));
  const record = (it, ok, ans) => { if (ok) R.ok++; else R.wrong.push({ q: it, a: ans }) };

  const gQuiz = lvl => {
    const items = shuf(lvl.mcq); R.total = items.length;
    const step = () => {
      if (R.i >= R.total) return finish(R.ok / R.total);
      dots(); R.locked = false; const it = items[R.i];
      askChoice(esc(it.q), shuf([it.a].concat(it.w)), it.a, it.ex, ok => { record(it.q, ok, it.a); R.i++; showNext(step, R.i >= R.total ? 'See my stars →' : 'Next →') }, it.q);
      if (R.l === 2) runTimer(25, () => { if (!R.locked) { R.locked = true; stage().querySelectorAll('.k5o').forEach(x => { x.disabled = true; if (x.dataset.v === it.a) x.classList.add('ok') }); fb(false, "Time's up! The answer is: " + it.a); $('ex').textContent = it.ex || ''; record(it.q, false, it.a); R.i++; showNext(step) } })
    };
    step()
  };

  const gTF = lvl => {
    const items = shuf(lvl.tf); R.total = items.length; let over = false;
    const me = R;
    const end = () => { if (over || me.dead) return; over = true; stopTimer(); finish(R.ok / R.total) };
    runTimer([100, 80, 60][R.l], () => { items.slice(R.i).forEach(it => R.wrong.push({ q: it.s, a: (it.t ? 'True' : 'False') + '. ' + (it.ex || '') })); end() });
    const step = () => {
      if (over || me.dead) return; if (R.i >= R.total) return end();
      dots(); R.locked = false; clearFb(); const it = items[R.i];
      stage().innerHTML = qBox(esc(it.s)) + `<div class="k5tf"><button class="k5o" data-v="1">✔ True</button><button class="k5o" data-v="0">✘ False</button></div>`;
      wireSay(it.s);
      stage().querySelectorAll('.k5o').forEach(b => b.addEventListener('click', () => {
        if (R.locked || over) return; R.locked = true;
        const ok = (b.dataset.v === '1') === !!it.t; b.classList.add(ok ? 'ok' : 'no');
        fb(ok, it.t ? 'It was True' : 'It was False');
        if (!ok) R.wrong.push({ q: it.s, a: (it.t ? 'True' : 'False') + '. ' + (it.ex || '') }); else R.ok++;
        R.i++; setTimeout(step, ok ? 650 : 1500)
      }))
    };
    step()
  };

  const colorPairs = (pairs, kind) => {
    R.total = pairs.length; const P = pairs.map((p, i) => ({ l: p[0], r: p[1], i }));
    const L1 = shuf(P), R1 = shuf(P); let sel = null, got = 0;
    stage().innerHTML = qBox(kind) + `<div class="k5cols"><div>${L1.map(p => `<button class="k5o"${lang} data-s="l" data-i="${p.i}">${esc(p.l)}</button>`).join('')}</div><div>${R1.map(p => `<button class="k5o"${lang} data-s="r" data-i="${p.i}">${esc(p.r)}</button>`).join('')}</div></div>`;
    wireSay(kind); $('dots').innerHTML = `<b id="pairN">0 of ${R.total} matched</b>`;
    stage().querySelectorAll('.k5o').forEach(b => b.addEventListener('click', () => {
      if (b.disabled) return;
      if (!sel || sel.dataset.s === b.dataset.s) { if (sel) sel.classList.remove('sel'); sel = b; b.classList.add('sel'); if (S.snd) say(b.textContent); return }
      const a = sel; sel = null; a.classList.remove('sel');
      if (a.dataset.i === b.dataset.i) { [a, b].forEach(x => { x.disabled = true; x.classList.add('m' + (got % 6)) }); got++; fb(true); $('pairN').textContent = `${got} of ${R.total} matched`; if (got === R.total) { const me = R; setTimeout(() => { if (!me.dead) finishMistakes([0, 2, 4]) }, 700) } }
      else { R.miss++; [a, b].forEach(x => { x.classList.add('no'); setTimeout(() => x.classList.remove('no'), 400) }); fb(false, 'Try another one') }
    }))
  };
  const gPairs = lvl => colorPairs(lvl.pairs, 'Tap one on the left, then its partner on the right.');

  const gMemory = lvl => {
    const P = lvl.pairs; R.total = P.length; let open = [], got = 0, lock = false;
    const cards = shuf(P.flatMap((p, i) => [{ t: p[0], i }, { t: p[1], i }]));
    stage().innerHTML = qBox('Flip two cards. Find the ones that go together.') + `<div class="k5mem">${cards.map((c, k) => `<button class="k5card" data-k="${k}" aria-label="Hidden card"><span class="qm">?</span></button>`).join('')}</div>`;
    wireSay('Flip two cards. Find the ones that go together.'); $('dots').innerHTML = `<b id="pairN">0 of ${R.total} found</b>`;
    stage().querySelectorAll('.k5card').forEach(b => b.addEventListener('click', () => {
      if (lock || b.classList.contains('up') || b.classList.contains('got')) return;
      const c = cards[+b.dataset.k]; b.classList.add('up'); b.innerHTML = `<span${lang}>${esc(c.t)}</span>`; b.setAttribute('aria-label', c.t); sfx.flip(); open.push(b);
      if (open.length < 2) return;
      const [x, y] = open; open = [];
      if (cards[+x.dataset.k].i === cards[+y.dataset.k].i) { [x, y].forEach(z => { z.classList.remove('up'); z.classList.add('got') }); got++; fb(true); $('pairN').textContent = `${got} of ${R.total} found`; if (got === R.total) { const me = R; setTimeout(() => { if (!me.dead) finishMistakes([6, 10, 99]) }, 700) } }
      else { R.miss++; lock = true; setTimeout(() => { [x, y].forEach(z => { z.classList.remove('up'); z.innerHTML = '<span class="qm">?</span>'; z.setAttribute('aria-label', 'Hidden card') }); lock = false; $('fb').textContent = '' }, 1100) }
    }))
  };

  const gFill = lvl => {
    const items = shuf(lvl.fill), pool = fillPool(); R.total = items.length; const typed = R.l > 0 && !HI;
    const step = () => {
      if (R.i >= R.total) return finish(R.ok / R.total);
      dots(); R.locked = false; const it = items[R.i];
      const done = ok => { record(it.q.replace('___', it.a), ok, it.a); R.i++; showNext(step, R.i >= R.total ? 'See my stars →' : 'Next →') };
      if (typed) askTyped(it, it, done); else askChoice(blankQ(it.q), tilesFor(it, pool), it.a, it.ex, done, it.q)
    };
    step()
  };

  const gSort = lvl => {
    const s = lvl.sort, items = shuf(s.items); R.total = items.length;
    const step = () => {
      dots(); clearFb();
      if (R.i >= R.total) return finishMistakes([0, 2, 4]);
      const it = items[R.i];
      $('itemNow').innerHTML = `<small>Where does this go?</small><span${lang}>${esc(it[0])}</span>`;
      if (S.snd) say(it[0])
    };
    stage().innerHTML = qBox(esc(s.q)) + `<div class="k5item" id="itemNow"></div><div class="k5bk">${s.groups.map((g, i) => `<button class="k5o" data-b="${i}"><b${lang}>🧺 ${esc(g)}</b><span class="k5chips" id="bk${i}"></span></button>`).join('')}</div>`;
    wireSay(s.q);
    stage().querySelectorAll('[data-b]').forEach(b => b.addEventListener('click', () => {
      if (R.i >= R.total || R.locked) return; const it = items[R.i];
      if (+b.dataset.b === it[1]) { fb(true); $('bk' + it[1]).insertAdjacentHTML('beforeend', `<i${lang}>${esc(it[0])}</i>`); R.i++; R.locked = true; const me = R; setTimeout(() => { if (me.dead) return; R.locked = false; step() }, 450) }
      else { R.miss++; R.wrong.push({ q: it[0], a: 'goes in: ' + s.groups[it[1]] }); b.classList.add('no'); setTimeout(() => b.classList.remove('no'), 400); fb(false, 'Try the other basket') }
    }));
    step()
  };

  const gOrder = lvl => {
    const puzzles = lvl.order; R.total = puzzles.reduce((a, p) => a + p.items.length, 0); let pi = 0, placed = 0;
    const puzzle = () => {
      clearFb(); if (pi >= puzzles.length) return finishMistakes([0, 1, 3]);
      const p = puzzles[pi]; let k = 0;
      stage().innerHTML = qBox(esc(p.q) + `<div class="lvl">Puzzle ${pi + 1} of ${puzzles.length}</div>`) + `<div class="k5slots" id="slots">${p.items.map(() => '<div></div>').join('')}</div><div class="k5opts" id="tiles">${shuf(p.items.map((t, i) => ({ t, i }))).map(o => `<button class="k5o"${lang} data-i="${o.i}">${esc(o.t)}</button>`).join('')}</div>`;
      wireSay(p.q); $('dots').innerHTML = `<b>${placed} of ${R.total} placed</b>`;
      $('tiles').querySelectorAll('.k5o').forEach(b => b.addEventListener('click', () => {
        if (b.disabled) return;
        if (+b.dataset.i === k) { const sl = $('slots').children[k]; sl.innerHTML = `<span${lang}>${esc(p.items[k])}</span>`; sl.classList.add('f'); b.disabled = true; b.classList.add('done'); k++; placed++; tone(500 + k * 80, .12); $('dots').innerHTML = `<b>${placed} of ${R.total} placed</b>`; if (k === p.items.length) { fb(true); pi++; showNext(puzzle, pi >= puzzles.length ? 'See my stars →' : 'Next puzzle →') } }
        else { R.miss++; b.classList.add('no'); setTimeout(() => b.classList.remove('no'), 400); fb(false, 'Not that one yet') }
      }))
    };
    puzzle()
  };

  const gMix = lvl => {
    const pool = fillPool();
    const items = shuf([].concat(shuf(lvl.mcq).slice(0, 4).map(x => ['m', x]), shuf(lvl.tf).slice(0, 3).map(x => ['t', x]), shuf(lvl.fill).slice(0, 3).map(x => ['f', x])));
    R.total = items.length;
    const step = () => {
      if (R.i >= R.total) return finish(R.ok / R.total);
      dots(); R.locked = false; const [k, it] = items[R.i];
      const nx = () => { R.i++; showNext(step, R.i >= R.total ? 'See my stars →' : 'Next →') };
      if (k === 'm') askChoice(esc(it.q), shuf([it.a].concat(it.w)), it.a, it.ex, ok => { record(it.q, ok, it.a); nx() }, it.q);
      else if (k === 't') askChoice(esc(it.s) + '<div class="lvl">True or false?</div>', ['True', 'False'], it.t ? 'True' : 'False', it.ex, ok => { record(it.s, ok, it.t ? 'True' : 'False'); nx() }, it.s);
      else askChoice(blankQ(it.q), tilesFor(it, pool), it.a, it.ex, ok => { record(it.q.replace('___', it.a), ok, it.a); nx() }, it.q)
    };
    step()
  };

  /* ---------- end of a round ---------- */
  const finishMistakes = cut => { const m = R.miss, s = m <= cut[0] ? 3 : m <= cut[1] ? 2 : m <= cut[2] ? 1 : 1; R.ok = R.total; end(s, Math.round(100 * R.total / (R.total + m))) };
  const finish = frac => { const s = frac === 1 ? 3 : frac >= .8 ? 2 : frac >= .5 ? 1 : 0; end(s, Math.round(100 * frac)) };
  const end = (stars, pct) => {
    stopTimer(); clearFb();
    const k = `${CH}/${R.l}/${R.g}`, old = S.best[k] || [0, 0, 0];
    S.best[k] = [Math.max(old[0], stars), Math.max(old[1], pct), old[2] + 1];
    let medal = '';
    if (R.g === 'mix' && stars === 3) { const had = (S.med[CH] || 0) & (1 << R.l); S.med[CH] = (S.med[CH] || 0) | (1 << R.l); if (!had) medal = `<div class="k5newb">${MEDAL[R.l]} You won the ${LV[R.l]} medal for this chapter!</div>` }
    S.rounds++; if (stars === 3) S.perfect++;
    if (S.days[S.days.length - 1] !== today()) { S.days.push(today()); S.days = S.days.slice(-60) }
    S.hist.push({ t: Date.now(), c: CH, g: R.g, l: R.l, ok: R.g === 'mix' || ['quiz', 'tf', 'fill'].includes(R.g) ? R.ok : R.total, n: R.total, s: stars }); S.hist = S.hist.slice(-40);
    const before = new Set(S.bd), now = earned(); S.bd = now; const fresh = BADGES.filter(b => now.includes(b[0]) && !before.has(b[0]));
    save(); header();
    const mistakeGame = ['pairs', 'memory', 'sort', 'order'].includes(R.g);
    $('endT').textContent = stars === 3 ? 'Perfect! 🎉' : stars === 2 ? 'Great work!' : stars === 1 ? 'Good try!' : 'Keep practising!';
    $('endS').innerHTML = [0, 1, 2].map(i => `<svg viewBox="0 0 24 24"><path d="M12 2l3 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.8 5.7 21.4l1.5-7.1L1.8 9.4 9 8.6z" fill="${i < stars ? '#fab005' : '#d9d0b4'}"/></svg>`).join('');
    const secs = Math.round((Date.now() - R.t0) / 1000);
    $('endP').textContent = (mistakeGame ? (R.miss ? `Done with ${R.miss} wrong tr${R.miss === 1 ? 'y' : 'ies'}.` : 'No wrong tries at all!') : `${R.ok} of ${R.total} right.`) + ` Time: ${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, '0')}.` + (stars < 3 ? (mistakeGame ? ' Fewer wrong tries win more stars.' : ' Get every one right for 3 stars.') : '');
    $('endK').innerHTML = medal + fresh.map(b => `<div class="k5newb">${b[1]} New badge: ${b[2]}</div>`).join('') +
      (R.wrong.length && !mistakeGame ? `<ul class="k5miss">${R.wrong.slice(0, 6).map(w => `<li${lang}><b>${esc(w.q)}</b>${esc(w.a)}</li>`).join('')}</ul>` : '');
    $('harder').hidden = !(stars === 3 && R.l < 2);
    $('play').hidden = true; $('pick').hidden = false; drawPick(); $('end').hidden = false;
    if (stars === 3) { sfx.win(); burst(); pipDo('happy') }
    say($('endT').textContent + ' ' + $('endP').textContent)
  };
  $('again').addEventListener('click', () => start(R.g));
  $('harder').addEventListener('click', () => { L = Math.min(2, R.l + 1); S.lv[CH] = L; save(); drawPick(); start(R.g) });
  $('other').addEventListener('click', () => { $('end').hidden = true; window.scrollTo(0, $('lv').offsetTop - 20) });
  drawPick()
})();
