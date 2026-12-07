/* A2Z Prep step animations: tiny SVG scenes drawn frame by frame. window.ANIMS[slug] = {title, steps:[{c:caption, d:ms, f:t=>svg}]} */
(function () {
  const N = (v) => +(+v).toFixed(1);
  const att = (o) => Object.entries(o).filter(([, v]) => v !== undefined && v !== null).map(([k, v]) => `${k}="${v}"`).join(' ');
  const H = window.AN = {
    INK: '#1c2540', MU: '#6b7394', BL: '#3b6fe0', OR: '#f08c00', GR: '#2b9348', PK: '#d6336c', PU: '#7048e8', TE: '#0c8599', RD: '#e03131', YE: '#fab005', LI: '#dfe3ee',
    cl: (t) => Math.max(0, Math.min(1, t)),
    seg: (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a))),
    ease: (t) => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2,
    lerp: (a, b, t) => a + (b - a) * t,
    T: (x, y, s, o = {}) => `<text ${att({ x: N(x), y: N(y), 'font-size': o.sz || 13, fill: o.c || H.INK, 'font-weight': o.w || 600, 'text-anchor': o.a || 'middle', opacity: o.op, transform: o.tr })}>${s}</text>`,
    L: (x1, y1, x2, y2, o = {}) => `<line ${att({ x1: N(x1), y1: N(y1), x2: N(x2), y2: N(y2), stroke: o.c || H.INK, 'stroke-width': o.w || 2, 'stroke-dasharray': o.dash, opacity: o.op, 'stroke-linecap': 'round' })}/>`,
    C: (cx, cy, r, o = {}) => `<circle ${att({ cx: N(cx), cy: N(cy), r: N(Math.max(0, r)), fill: o.f || 'none', stroke: o.c, 'stroke-width': o.w, opacity: o.op, 'stroke-dasharray': o.dash })}/>`,
    R: (x, y, w, h, o = {}) => `<rect ${att({ x: N(x), y: N(y), width: N(Math.max(0, w)), height: N(Math.max(0, h)), rx: o.rx, fill: o.f || 'none', stroke: o.c, 'stroke-width': o.w, opacity: o.op })}/>`,
    P: (d, o = {}) => `<path ${att({ d, fill: o.f || 'none', stroke: o.c === undefined ? H.INK : o.c, 'stroke-width': o.w || 2, opacity: o.op, 'stroke-dasharray': o.dash, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' })}/>`,
    Ar: (x1, y1, x2, y2, o = {}) => { const a = Math.atan2(y2 - y1, x2 - x1), s = o.hs || 7; const c = o.c || H.INK;
      return H.L(x1, y1, x2, y2, o) + `<path d="M${N(x2)} ${N(y2)}L${N(x2 - s * Math.cos(a - .45))} ${N(y2 - s * Math.sin(a - .45))}L${N(x2 - s * Math.cos(a + .45))} ${N(y2 - s * Math.sin(a + .45))}Z" fill="${c}" ${o.op !== undefined ? `opacity="${o.op}"` : ''}/>` },
    G: (inner, o = {}) => `<g ${att({ transform: o.tr, opacity: o.op })}>${inner}</g>`,
    // draw a polyline progressively: pts=[[x,y]...], t in 0..1
    poly: (pts, t, o = {}) => { const n = pts.length - 1, k = t * n, i = Math.floor(k); if (t <= 0) return '';
      let d = 'M' + pts[0].map(N).join(' '); for (let j = 1; j <= Math.min(i, n); j++) d += 'L' + pts[j].map(N).join(' ');
      if (i < n) { const f = k - i; d += 'L' + N(H.lerp(pts[i][0], pts[i + 1][0], f)) + ' ' + N(H.lerp(pts[i][1], pts[i + 1][1], f)); } return H.P(d, o) },
    rng: (s) => () => (s = (s * 16807) % 2147483647) / 2147483647,
  };
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function mount(box, A) {
    const steps = A.steps; let i = 0, t = 0, last = 0, playing = false, raf = 0, hold = 0;
    box.innerHTML = `<div class="an-stage"><svg viewBox="0 0 360 220" role="img" aria-label="${A.title}"></svg></div>
<div class="an-bar"><div class="an-prog"></div></div><p class="an-cap" aria-live="polite"></p>
<div class="an-ctl"><button type="button" class="an-b" data-a="prev" aria-label="Previous step">◀</button><button type="button" class="an-b an-play" data-a="play">▶ Play</button><button type="button" class="an-b" data-a="next" aria-label="Next step">▶▶</button><span class="an-dots">${steps.map(() => '<i></i>').join('')}</span></div>`;
    const svg = box.querySelector('svg'), cap = box.querySelector('.an-cap'), pb = box.querySelector('.an-play'), prog = box.querySelector('.an-prog'), dots = [...box.querySelectorAll('.an-dots i')];
    function draw() {
      const s = steps[i]; let out = '';
      try { out = s.f(H.cl(t)); } catch (e) { out = ''; console.error(e); }
      svg.innerHTML = out; cap.innerHTML = `<b>Step ${i + 1} of ${steps.length}.</b> ${s.c}`;
      dots.forEach((d, k) => d.className = k < i ? 'done' : k === i ? 'on' : '');
      prog.style.width = ((i + H.cl(t)) / steps.length * 100) + '%';
    }
    function tick(now) {
      const dt = Math.min(64, now - (last || now)); last = now;
      if (t < 1) { t += dt / (steps[i].d || 3000); if (t >= 1) { t = 1; hold = 0; } }
      else { hold += dt; if (hold > 1600) { if (i < steps.length - 1) { i++; t = 0; } else { stop(true); draw(); return; } } }
      draw(); raf = requestAnimationFrame(tick);
    }
    function play() { if (i === steps.length - 1 && t >= 1) { i = 0; t = 0; } playing = true; last = 0; pb.textContent = '❚❚ Pause'; cancelAnimationFrame(raf); raf = requestAnimationFrame(tick); }
    function stop(end) { playing = false; cancelAnimationFrame(raf); pb.textContent = end ? '↺ Replay' : '▶ Play'; }
    box.addEventListener('click', (e) => { const b = e.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a;
      if (a === 'play') { playing ? stop() : play(); return; }
      stop(); if (a === 'next') { if (t < 1) t = 1; else if (i < steps.length - 1) { i++; t = reduce ? 1 : 0; if (!reduce) { play(); return; } } }
      if (a === 'prev') { i = Math.max(0, i - 1); t = 1; } draw(); });
    t = reduce ? 1 : 0; draw();
    if (!reduce && 'IntersectionObserver' in window) {
      const io = new IntersectionObserver((es) => { es.forEach((en) => { if (en.isIntersecting && en.intersectionRatio > .6) { play(); io.disconnect(); } }); }, { threshold: [.6] });
      io.observe(box);
    } else { t = 1; draw(); }
  }
  function init() { const A = window.ANIMS || {}; document.querySelectorAll('[data-anim]').forEach((b) => { const a = A[b.dataset.anim]; if (a) mount(b, a); else b.remove(); }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
