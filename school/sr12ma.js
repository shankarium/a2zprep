/* Class 12 Maths: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  // graph helper: world box [x0,x1]×[y0,y1] into screen (20..340, 200..20)
  const gr = (x0, x1, y0, y1) => { const sx = (x) => 20 + (x - x0) / (x1 - x0) * 320, sy = (y) => 200 - (y - y0) / (y1 - y0) * 180;
    const curve = (f, a, b, o = {}) => { let d = ''; for (let i = 0; i <= 120; i++) { const x = a + (b - a) * i / 120, y = f(x); if (!isFinite(y) || y < y0 - 2 || y > y1 + 2) continue; d += (d ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy(y).toFixed(1) } return P(d, o) };
    const axes = () => L(sx(x0), sy(0), sx(x1), sy(0), { c: MU, w: 1.2 }) + L(sx(0), sy(y0), sx(0), sy(y1), { c: MU, w: 1.2 });
    return { sx, sy, curve, axes } };

  A['relations-and-functions'] = { title: 'One-one, onto and inverse', steps: [
    { c: 'A function sends each input to exactly one output. Here every output is hit once: it is one-one and onto (a bijection).', d: 4500, f: (t) => arrows(t, [[0, 0], [1, 1], [2, 2]], ['1', '2', '3'], ['a', 'b', 'c']) },
    { c: 'Not one-one: two inputs share an output. Not onto: “c” is never reached. Such a function has no inverse.', d: 4500, f: (t) => arrows(t, [[0, 0], [1, 0], [2, 1]], ['1', '2', '3'], ['a', 'b', 'c']) },
    { c: 'For a bijection, reverse every arrow: that is the inverse function f⁻¹.', d: 4500, f: (t) => arrows(1, [[0, 0], [1, 1], [2, 2]], ['1', '2', '3'], ['a', 'b', 'c'], ease(t)) }] };
  function arrows(t, m, A1, B1, rev = 0) { let o = R(40, 30, 90, 160, { rx: 40, c: BL, f: '#e7f0ff' }) + R(230, 30, 90, 160, { rx: 40, c: OR, f: '#fff4e6' }) + T(85, 22, 'A', { sz: 14 }) + T(275, 22, 'B', { sz: 14 });
    A1.forEach((s, i) => o += T(85, 70 + i * 50, s, { sz: 16 })); B1.forEach((s, i) => o += T(275, 70 + i * 50, s, { sz: 16 }));
    m.forEach(([a, b], i) => { const k = ease(seg(t, i / 4, i / 4 + .4)); const y1 = 65 + a * 50, y2 = 65 + b * 50; if (k > 0) o += rev ? Ar(lerp(110, 255, 1), y2, lerp(255, 110, rev), lerp(y2, y1, rev), { c: rev > .5 ? PU : GR, w: 2 }) : Ar(105, y1, lerp(105, 255, k), lerp(y1, y2, k), { c: GR, w: 2 }) });
    return o + (rev ? T(180, 212, 'f⁻¹: B → A', { sz: 13, c: PU }) : '') }

  A['inverse-trigonometric-functions'] = { title: 'Why sin⁻¹ needs a principal range', steps: [
    { c: 'The line y = ½ cuts sin x many times: many angles have sine ½. So “the angle whose sine is ½” is not unique yet.', d: 4500, f: (t) => { const g = gr(-7, 7, -1.5, 1.5); let o = g.axes() + g.curve(Math.sin, -7, 7, { c: BL, w: 2.5 }) + L(20, g.sy(.5), 340, g.sy(.5), { c: OR, w: 1.5, dash: '4 3' });
      [-11 * Math.PI / 6 + 2 * Math.PI - 2 * Math.PI, Math.PI / 6, 5 * Math.PI / 6, -7 * Math.PI / 6, 13 * Math.PI / 6 - 2 * Math.PI + 2 * Math.PI].forEach((x, i) => { if (Math.abs(x) < 7) o += C(g.sx(x), g.sy(.5), 5, { f: PK, op: seg(t, i / 6, i / 6 + .2) }) });
      return o } },
    { c: 'Keep only the part from −π/2 to π/2. Now each value from −1 to 1 comes from exactly one angle: sin⁻¹(½) = π/6.', d: 4500, f: (t) => { const g = gr(-7, 7, -1.5, 1.5);
      return g.axes() + g.curve(Math.sin, -7, 7, { c: LI, w: 2 }) + g.curve(Math.sin, -Math.PI / 2, Math.PI / 2, { c: BL, w: 4 }) + R(g.sx(-Math.PI / 2), 20, g.sx(Math.PI / 2) - g.sx(-Math.PI / 2), 180, { f: BL, op: .08 * ease(t) }) + C(g.sx(Math.PI / 6), g.sy(.5), 6, { f: PK, op: ease(t) }) + T(g.sx(Math.PI / 6) + 30, g.sy(.5) - 10, 'π/6', { c: PK, sz: 14, op: ease(t) }) } }] };

  A['matrices'] = { title: 'Row times column', steps: [
    { c: 'To get entry (1, 1) of AB, run along row 1 of A and down column 1 of B, multiply pairs and add: 2×1 + 1×5 = 7.', d: 4500, f: (t) => mat(t, 0, 0) },
    { c: 'Entry (1, 2): row 1 of A with column 2 of B: 2×4 + 1×2 = 10. Every entry is a row · column.', d: 4500, f: (t) => mat(t, 0, 1) },
    { c: 'Entry (2, 1): row 2 with column 1: 0×1 + 3×5 = 15. And (2, 2): 0×4 + 3×2 = 6.', d: 4500, f: (t) => mat(t, 1, 0) }] };
  function mat(t, r, c) { const a = [[2, 1], [0, 3]], b = [[1, 4], [5, 2]], p = [[7, 10], [15, 6]]; let o = '';
    const cell = (x, y, v, hl, col) => (hl ? R(x - 16, y - 18, 32, 26, { f: col, op: .25, rx: 4 }) : '') + T(x, y, v, { sz: 16 });
    for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { o += cell(40 + j * 36, 90 + i * 40, a[i][j], i === r, PK) + cell(150 + j * 36, 90 + i * 40, b[i][j], j === c, BL); const shown = (i < r) || (i === r && j <= c); o += cell(270 + j * 40, 90 + i * 40, shown ? (i === r && j === c ? (t > .6 ? p[i][j] : '?') : p[i][j]) : '', i === r && j === c, GR) }
    o += T(120, 112, '×', { sz: 18 }) + T(232, 112, '=', { sz: 18 }) + T(58, 50, 'A', { sz: 14 }) + T(168, 50, 'B', { sz: 14 }) + T(290, 50, 'AB', { sz: 14 });
    const s = `${a[r][0]}×${b[0][c]} + ${a[r][1]}×${b[1][c]} = ${p[r][c]}`; return o + T(180, 190, s, { sz: 15, op: seg(t, .2, .6) }) }

  A['determinants'] = { title: 'Determinant as area', steps: [
    { c: 'The columns (3, 0) and (1, 2) span a parallelogram. Its area is |3×2 − 1×0| = 6, the determinant.', d: 4000, f: (t) => par(3, 0, lerp(0, 1, ease(t)), 2) },
    { c: 'Tilt the second column towards the first: the parallelogram gets thinner and the determinant shrinks.', d: 4500, f: (t) => par(3, 0, lerp(1, 3, ease(t)), lerp(2, .3, ease(t))) },
    { c: 'When the columns line up, the area is 0: det = 0, the matrix is singular and has no inverse.', d: 4000, f: (t) => par(3, 0, 3, lerp(.3, 0, ease(t))) }] };
  function par(a, c, b, d) { const g = gr(-1, 7, -1, 4), s = (x, y) => `${g.sx(x).toFixed(1)} ${g.sy(y).toFixed(1)}`;
    return g.axes() + P(`M${s(0, 0)}L${s(a, c)}L${s(a + b, c + d)}L${s(b, d)}Z`, { f: BL, op: 1, c: BL }).replace('fill="#3b6fe0"', 'fill="#3b6fe0" fill-opacity=".2"') + Ar(g.sx(0), g.sy(0), g.sx(a), g.sy(c), { c: OR, w: 3 }) + Ar(g.sx(0), g.sy(0), g.sx(b), g.sy(d), { c: GR, w: 3 }) + T(250, 40, `det = ${(a * d - b * c).toFixed(1)}`, { sz: 16 }) }

  A['continuity-and-differentiability'] = { title: 'From secant to tangent', steps: [
    { c: 'Join P(1, 1) to a nearby point Q on y = x². The slope of PQ is [f(1 + h) − f(1)]/h.', d: 3500, f: () => sec(1.6) },
    { c: 'Slide Q towards P (h → 0). The secant turns into the tangent and its slope approaches f′(1) = 2.', d: 5500, f: (t) => sec(lerp(1.6, .02, ease(t))) },
    { c: 'At a corner, like |x| at 0, the slope from the left (−1) and right (+1) disagree, so there is no derivative there, though the graph is unbroken.', d: 4500, f: (t) => { const g = gr(-3, 3, -1, 3); return g.axes() + g.curve(Math.abs, -3, 3, { c: BL, w: 3 }) + C(g.sx(0), g.sy(0), 5, { f: PK }) + T(g.sx(-1.5), g.sy(2), 'slope −1', { c: OR, sz: 13, op: seg(t, 0, .4) }) + T(g.sx(1.5), g.sy(2), 'slope +1', { c: GR, sz: 13, op: seg(t, .4, .8) }) } }] };
  function sec(h) { const g = gr(-.5, 3, -.5, 6), f = (x) => x * x, m = (f(1 + h) - f(1)) / h;
    return g.axes() + g.curve(f, -.5, 2.5, { c: BL, w: 3 }) + g.curve((x) => 1 + m * (x - 1), -.5, 3, { c: OR, w: 2 }) + C(g.sx(1), g.sy(1), 5, { f: PK }) + C(g.sx(1 + h), g.sy(f(1 + h)), 5, { f: GR }) + T(250, 190, `h = ${h.toFixed(2)}, slope = ${m.toFixed(2)}`, { sz: 14 }) }

  A['applications-of-derivatives'] = { title: 'Finding a maximum with the derivative', steps: [
    { c: 'Walk along f(x) = x³/3 − x² − 3x + 4. The tangent slope f′(x) is positive while f rises and negative while it falls.', d: 6000, f: (t) => walk(lerp(-2.5, 4.5, t)) },
    { c: 'At x = −1 and x = 3 the tangent is flat: f′(x) = 0. The slope changes + to − at x = −1 (maximum) and − to + at x = 3 (minimum).', d: 4500, f: (t) => walk(t < .5 ? -1 : 3, true) }] };
  function walk(x, mark) { const g = gr(-3, 5, -7, 8), f = (x) => x ** 3 / 3 - x * x - 3 * x + 4, d = (x) => x * x - 2 * x - 3, m = d(x);
    return g.axes() + g.curve(f, -3, 5, { c: BL, w: 3 }) + g.curve((u) => f(x) + m * (u - x), x - 1.2, x + 1.2, { c: m > 0 ? GR : m < 0 ? RD : OR, w: 3 }) + C(g.sx(x), g.sy(f(x)), 6, { f: PK }) + T(260, 30, `f′(x) = ${m.toFixed(1)}`, { sz: 15, c: m > .05 ? GR : m < -.05 ? RD : OR }) + (mark ? T(g.sx(-1), g.sy(f(-1)) - 14, 'max', { c: GR, sz: 13 }) + T(g.sx(3), g.sy(f(3)) + 24, 'min', { c: PK, sz: 13 }) : '') }

  A['integrals'] = { title: 'Area as a sum of thin strips', steps: [
    { c: 'Split the area under y = 4 − x² (from −2 to 2) into 4 rectangles. Their total is a rough estimate.', d: 3500, f: () => strips(4) },
    { c: 'Use more and thinner strips: the total gets closer and closer to the exact area, 32/3 ≈ 10.67. The definite integral is that limit.', d: 6000, f: (t) => strips(Math.round(lerp(4, 60, ease(t)))) }] };
  function strips(n) { const g = gr(-2.5, 2.5, -.5, 4.5), f = (x) => 4 - x * x, w = 4 / n; let o = g.axes(), s = 0;
    for (let i = 0; i < n; i++) { const xm = -2 + (i + .5) * w, h = f(xm); s += h * w; o += R(g.sx(-2 + i * w), g.sy(h), g.sx(w) - g.sx(0), g.sy(0) - g.sy(h), { f: OR, op: .35, c: OR, w: n > 30 ? 0 : 1 }) }
    return o + g.curve(f, -2.2, 2.2, { c: BL, w: 3 }) + T(260, 40, `${n} strips: ${s.toFixed(2)}`, { sz: 14 }) + T(260, 60, 'exact 32/3 ≈ 10.67', { sz: 12, c: MU }) }

  A['application-of-integrals'] = { title: 'Area between two curves', steps: [
    { c: 'y = x (orange) and y = x² (blue) meet at x = 0 and x = 1. Between them the line is on top.', d: 4000, f: (t) => betw(0, t) },
    { c: 'Sweep a thin strip from 0 to 1: each strip has height x − x². Adding them gives ∫₀¹ (x − x²) dx = 1/6.', d: 5500, f: (t) => betw(ease(t), 1) }] };
  function betw(u, show) { const g = gr(-.3, 1.4, -.3, 1.5); let o = g.axes();
    let d = ''; for (let i = 0; i <= 60; i++) { const x = u * i / 60; d += (i ? 'L' : 'M') + g.sx(x).toFixed(1) + ' ' + g.sy(x).toFixed(1) } for (let i = 60; i >= 0; i--) { const x = u * i / 60; d += 'L' + g.sx(x).toFixed(1) + ' ' + g.sy(x * x).toFixed(1) }
    if (u > 0) o += P(d + 'Z', { f: '#b2f2bb', c: 'none' });
    o += g.curve((x) => x, -.3, 1.4, { c: OR, w: 3 }) + g.curve((x) => x * x, -.3, 1.2, { c: BL, w: 3 });
    if (u > 0 && u < 1) o += L(g.sx(u), g.sy(u), g.sx(u), g.sy(u * u), { c: GR, w: 4 });
    return o + T(270, 190, `area so far = ${(u * u / 2 - u ** 3 / 3).toFixed(3)}`, { sz: 13, op: show }) }

  A['differential-equations'] = { title: 'A family of solutions', steps: [
    { c: 'dy/dx = y/2 tells you the slope at every point: short dashes show it. Any curve that follows the dashes is a solution.', d: 4500, f: (t) => slopes(t, []) },
    { c: 'The solutions are y = Ce^(x/2). Each C gives one curve. The condition y(0) = 1 picks C = 1 (orange).', d: 5000, f: (t) => slopes(1, [[.5, BL], [2, GR], [-1, PU], [1, OR]], ease(t)) }] };
  function slopes(t, cs, k = 1) { const g = gr(-3, 3, -4, 6); let o = g.axes();
    for (let x = -2.5; x <= 2.6; x += .7) for (let y = -3.5; y <= 5.6; y += 1) { const m = y / 2, a = Math.atan(m * 30 / 18); o += L(g.sx(x) - 8 * Math.cos(a), g.sy(y) + 8 * Math.sin(a), g.sx(x) + 8 * Math.cos(a), g.sy(y) - 8 * Math.sin(a), { c: MU, w: 1.4, op: t }) }
    cs.forEach(([c, col]) => { o += g.curve((x) => c * Math.exp(x / 2), -3, lerp(-3, 3, k), { c: col, w: 3 }) });
    return o + (cs.length ? C(g.sx(0), g.sy(1), 5, { f: PK, op: k }) : '') }

  A['vector-algebra'] = { title: 'Dot and cross product', steps: [
    { c: 'Add vectors head to tail: a + b goes from the start of a to the end of b.', d: 4000, f: (t) => { const k = ease(t); return Ar(60, 170, 200, 170, { c: BL, w: 3 }) + Ar(lerp(60, 200, k), lerp(170, 170, k), lerp(60, 200, k) + 60, lerp(170, 170, k) - 110, { c: OR, w: 3 }) + (k > .95 ? Ar(60, 170, 260, 60, { c: GR, w: 3 }) + T(150, 100, 'a + b', { c: GR, sz: 14 }) : '') + T(130, 190, 'a', { c: BL, sz: 14 }) } },
    { c: 'Turn b: a · b = |a||b| cos θ shrinks to 0 at 90° (perpendicular), while |a × b| (the shaded area) is largest there.', d: 6000, f: (t) => { const th = lerp(.15, 2.6, ease(t)), ax = 140, bx = 110 * Math.cos(th), by = 110 * Math.sin(th);
      return P(`M80 170L${80 + ax} 170L${80 + ax + bx} ${170 - by}L${80 + bx} ${170 - by}Z`, { c: 'none', f: '#d0bfff' }) + Ar(80, 170, 80 + ax, 170, { c: BL, w: 3 }) + Ar(80, 170, 80 + bx, 170 - by, { c: OR, w: 3 }) + T(270, 40, `θ = ${(th * 57.3).toFixed(0)}°`, { sz: 14 }) + T(270, 62, `a·b ∝ ${Math.cos(th).toFixed(2)}`, { sz: 13, c: BL }) + T(270, 84, `|a×b| ∝ ${Math.sin(th).toFixed(2)}`, { sz: 13, c: PU }) } }] };

  A['three-dimensional-geometry'] = { title: 'A line from a point and a direction', steps: [
    { c: 'Start at point A with position vector a. Choose a direction b.', d: 3500, f: (t) => line3(0, ease(t)) },
    { c: 'Every point on the line is r = a + λb. As λ runs through all numbers, the point traces the whole line in both directions.', d: 6000, f: (t) => line3(lerp(-2.2, 2.2, t), 1) }] };
  function line3(lam, op) { const P0 = [150, 120], b = [50, -28]; let o = L(60, 170, 60, 30, { c: MU }) + L(60, 170, 320, 170, { c: MU }) + L(60, 170, 20, 205, { c: MU }) + T(64, 28, 'z', { sz: 12, a: 'start' }) + T(320, 186, 'y', { sz: 12 }) + T(14, 205, 'x', { sz: 12 });
    o += L(P0[0] - 2.4 * b[0], P0[1] - 2.4 * b[1], P0[0] + 2.4 * b[0], P0[1] + 2.4 * b[1], { c: LI, w: 2, dash: '5 4' }) + Ar(60, 170, P0[0], P0[1], { c: BL, w: 2.5 }) + T(96, 136, 'a', { c: BL, sz: 14 }) + Ar(P0[0], P0[1], P0[0] + b[0], P0[1] + b[1], { c: OR, w: 3, op }) + T(P0[0] + b[0] + 10, P0[1] + b[1] - 6, 'b', { c: OR, sz: 14, op });
    const x = P0[0] + lam * b[0], y = P0[1] + lam * b[1]; return o + C(x, y, 6, { f: PK }) + T(260, 210, `λ = ${lam.toFixed(1)}`, { sz: 13 }) }

  A['linear-programming'] = { title: 'Corner points decide the best value', steps: [
    { c: 'Draw x + y ≤ 4 and 3x + y ≤ 6 with x, y ≥ 0. Where all hold is the feasible region (green).', d: 4500, f: (t) => lpp(t, -1) },
    { c: 'Slide the line 3x + 2y = Z outward. The last point of the region it touches is the corner B(1, 3): Z max = 9.', d: 6000, f: (t) => lpp(1, lerp(0, 9, ease(t))) }] };
  function lpp(t, Z) { const g = gr(-.5, 5, -.5, 6.5), s = (x, y) => `${g.sx(x).toFixed(1)} ${g.sy(y).toFixed(1)}`;
    let o = g.axes() + g.curve((x) => 4 - x, -.5, 4.5, { c: BL, w: 2 }) + g.curve((x) => 6 - 3 * x, 0, 2.2, { c: OR, w: 2 }) + P(`M${s(0, 0)}L${s(0, 4)}L${s(1, 3)}L${s(2, 0)}Z`, { c: GR, f: '#b2f2bb', op: ease(t) });
    [[0, 4, 'A'], [1, 3, 'B'], [2, 0, 'C'], [0, 0, 'O']].forEach(([x, y, n]) => o += C(g.sx(x), g.sy(y), 4, { f: INK }) + T(g.sx(x) + 12, g.sy(y) - 6, n, { sz: 12 }));
    if (Z >= 0) o += g.curve((x) => (Z - 3 * x) / 2, -.5, 5, { c: PK, w: 2.5, dash: '6 4' }) + T(270, 40, `Z = ${Z.toFixed(1)}`, { sz: 15, c: PK });
    return o }

  A['probability'] = { title: 'Bayes: which bag did the red ball come from?', steps: [
    { c: 'Pick a bag at random (½ each). Bag I has 3 red of 5; Bag II has 1 red of 4.', d: 4000, f: (t) => bags(t, 0) },
    { c: 'Imagine 40 tries: about 12 reds come from Bag I and 5 from Bag II. So P(red) = 17/40.', d: 4500, f: (t) => bags(1, ease(t)) },
    { c: 'You drew red. Of the 17 reds, 12 came from Bag I: P(Bag I | red) = 12/17. That is Bayes’ theorem.', d: 4500, f: (t) => bags(1, 1, ease(t)) }] };
  function bags(t, k, h = 0) { let o = R(30, 40, 120, 110, { rx: 14, c: BL, f: '#e7f0ff', op: ease(t) }) + R(210, 40, 120, 110, { rx: 14, c: OR, f: '#fff4e6', op: ease(t) }) + T(90, 32, 'Bag I', { sz: 13 }) + T(270, 32, 'Bag II', { sz: 13 });
    [RD, RD, RD, INK, INK].forEach((c, i) => o += C(55 + i * 22, 70, 9, { f: c, op: ease(t) })); [RD, INK, INK, INK].forEach((c, i) => o += C(237 + i * 22, 70, 9, { f: c, op: ease(t) }));
    if (k) { for (let i = 0; i < 12; i++) o += C(48 + (i % 6) * 17, 100 + Math.floor(i / 6) * 17, 6, { f: RD, op: k, c: h ? GR : 'none', w: 2 }); for (let i = 0; i < 5; i++) o += C(228 + i * 17, 100, 6, { f: RD, op: k * (1 - .6 * h) }); o += T(90, 168, '12 red', { sz: 12, op: k }) + T(270, 168, '5 red', { sz: 12, op: k }) }
    return o + (h ? T(180, 205, 'P(Bag I | red) = 12/17', { sz: 15, c: GR, op: h }) : '') }
})();
