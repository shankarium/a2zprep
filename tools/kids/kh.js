window.KH = (() => {
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const shuf = a => { for (let i = a.length - 1; i > 0; i--) { const j = rnd(0, i); [a[i], a[j]] = [a[j], a[i]] } return a };
  const pickOne = a => a[rnd(0, a.length - 1)];
  const COL = ['#e0336b', '#2f9e44', '#1c7ed6', '#f08c00', '#7048e8'];
  const fmt = n => Number(n).toLocaleString('en-IN');
  /* number options: the answer plus k-1 near misses built from the given offsets */
  const near = (ans, offs, k = 3, lo = 0, f = x => x) => { const s = new Set([ans]); let g = 0; while (s.size < k && g++ < 200) { const d = ans + pickOne(offs) * (Math.random() < .5 ? -1 : 1); if (d >= lo) s.add(d) } let x = ans + 1; while (s.size < k) s.add(x++); return shuf([...s]).map(v => ({ v, h: f(v) })) };
  const nopts = (ans, lo, hi, k = 3) => { const s = new Set([ans]); let g = 0; while (s.size < k && g++ < 80) { const d = ans + rnd(-3, 3); if (d >= lo && d <= hi) s.add(d) } let x = lo; while (s.size < k) s.add(x++); return shuf([...s]).map(v => ({ v, h: v })) };
  const grp = (n, e, cross = 0, cols = 5) => `<div class="grp" style="grid-template-columns:repeat(${Math.min(n, cols)},auto)">${Array.from({ length: n }, (_, i) => `<span class="o${i >= n - cross ? ' x' : ''}" style="animation-delay:${i * 30}ms"><span class="emo" style="font-size:clamp(34px,7vw,56px)">${e}</span></span>`).join('')}</div>`;
  const ICO = inner => `<svg viewBox="0 0 60 60">${inner}</svg>`;
  const EI = e => `<svg viewBox="0 0 60 60"><text x="30" y="44" font-size="40" text-anchor="middle">${e}</text></svg>`;
  const eq = s => `<div class="eq" style="font-size:clamp(36px,8vw,64px)">${s}</div>`;
  /* question bank: levels = [[ [question, right, [wrong, wrong], explanation, scene], ... ] x3] */
  const bank = (levels, opt = {}) => {
    const seen = [[], [], []];
    return l => {
      const L = levels[l]; let i, g = 0;
      do { i = rnd(0, L.length - 1) } while (seen[l].includes(i) && g++ < 30);
      seen[l].push(i); if (seen[l].length > Math.min(6, L.length - 1)) seen[l].shift();
      const [q, a, w, ex, sc] = L[i];
      const all = shuf([a, ...w]); const short = all.every(x => String(x).length <= 4);
      return { q, ans: a, ex, scene: sc ? (sc.startsWith('<') ? sc : `<div class="emo">${sc}</div>`) : '', txt: !short, col: !short && all.some(x => String(x).length > 26), opts: all.map(x => ({ v: x, h: x })) }
    }
  };
  const clock = (h, m) => { const ha = ((h % 12) + m / 60) * 30, ma = m * 6; const nums = Array.from({ length: 12 }, (_, i) => { const a = (i + 1) * Math.PI / 6; return `<text x="${(50 + 36 * Math.sin(a)).toFixed(1)}" y="${(54 - 36 * Math.cos(a)).toFixed(1)}" font-size="11" font-weight="800" text-anchor="middle" fill="#2b2100">${i + 1}</text>` }).join(''); const ticks = Array.from({ length: 60 }, (_, i) => i % 5 ? `<line x1="50" y1="5" x2="50" y2="8" stroke="#999" stroke-width="1" transform="rotate(${i * 6} 50 50)"/>` : '').join(''); return `<div class="big1"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="47" fill="#fff" stroke="#2f9e44" stroke-width="5"/>${ticks}${nums}<line x1="50" y1="50" x2="50" y2="27" stroke="#2b2100" stroke-width="5" stroke-linecap="round" transform="rotate(${ha} 50 50)"/><line x1="50" y1="50" x2="50" y2="12" stroke="#e0336b" stroke-width="3" stroke-linecap="round" transform="rotate(${ma} 50 50)"/><circle cx="50" cy="50" r="4" fill="#2b2100"/></svg></div>` };
  const tm = (h, m) => h + ':' + String(m).padStart(2, '0');
  const bars = (rows, unit = 1) => { const mx = Math.max(...rows.map(r => r[1])); return `<div class="bars">${rows.map(r => `<div><span>${r[0]}</span><i style="width:${(100 * r[1] / mx).toFixed(0)}%"></i><b>${r[1] * unit}</b></div>`).join('')}</div>` };
  const fbar = (n, f) => `<div class="frac">${Array.from({ length: n }, (_, i) => `<i class="${i < f ? 'f' : ''}"></i>`).join('')}</div>`;
  const grid = (w, h, c = '#2f9e44') => `<svg viewBox="0 0 ${w * 10 + 2} ${h * 10 + 2}" style="width:min(100%,${w * 34}px)">${Array.from({ length: w * h }, (_, i) => `<rect x="${1 + (i % w) * 10}" y="${1 + Math.floor(i / w) * 10}" width="10" height="10" fill="${c}" stroke="#fff" stroke-width="1"/>`).join('')}</svg>`;
  const tens = (t, o) => `<div class="seq">${Array.from({ length: t }, () => '<svg viewBox="0 0 14 60" style="width:clamp(14px,3vw,20px);height:clamp(60px,12vw,86px)">' + Array.from({ length: 10 }, (_, j) => `<rect x="1" y="${j * 6}" width="12" height="5.5" rx="1" fill="#1c7ed6"/>`).join('') + '</svg>').join('')}<span style="width:12px"></span>${Array.from({ length: o }, () => '<svg viewBox="0 0 14 14" style="width:clamp(14px,3vw,20px)"><rect x="1" y="1" width="12" height="12" rx="2" fill="#f08c00"/></svg>').join('')}</div>`;
  const hund = (h, t, o) => `<div class="seq">${Array.from({ length: h }, () => '<svg viewBox="0 0 60 60" style="width:clamp(46px,9vw,64px)"><rect width="60" height="60" rx="3" fill="#7048e8"/>' + Array.from({ length: 9 }, (_, j) => `<path d="M${(j + 1) * 6} 0v60M0 ${(j + 1) * 6}h60" stroke="#fff" stroke-width=".6"/>`).join('') + '</svg>').join('')}${tens(t, o).replace('<div class="seq">', '').replace(/<\/div>$/, '')}</div>`;
  return { clock, tm, bars, fbar, grid, tens, hund, rnd, shuf, pickOne, COL, fmt, near, nopts, grp, ICO, EI, eq, bank };
})();
