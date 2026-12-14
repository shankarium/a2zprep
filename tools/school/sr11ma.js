/* Class 11 Maths: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const lab = (x, y, s, c = INK, sz = 12) => T(x, y, s, { sz, c });
  const gr = (x0, x1, y0, y1) => { const sx = (x) => 20 + (x - x0) / (x1 - x0) * 320, sy = (y) => 200 - (y - y0) / (y1 - y0) * 180;
    const curve = (f, a, b, o = {}) => { let d = ''; for (let i = 0; i <= 160; i++) { const x = a + (b - a) * i / 160, y = f(x); if (!isFinite(y) || y < y0 - 1 || y > y1 + 1) { continue } d += (d ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy(y).toFixed(1) } return d ? P(d, o) : '' };
    const axes = () => L(sx(x0), sy(0), sx(x1), sy(0), { c: MU, w: 1.2 }) + L(sx(0), sy(y0), sx(0), sy(y1), { c: MU, w: 1.2 }); return { sx, sy, curve, axes } };

  A['sets'] = { title: 'Union and intersection', steps: [
    { c: 'A = {1, 2, 3, 4} and B = {3, 4, 5}. The overlap holds the elements in both: A ∩ B = {3, 4}.', d: 4500, f: (t) => venn(t, 'i') },
    { c: 'Everything in either circle is the union: A ∪ B = {1, 2, 3, 4, 5}. Count: 4 + 3 − 2 = 5.', d: 4500, f: (t) => venn(t, 'u') }] };
  function venn(t, m) { const k = ease(t); let o = R(10, 10, 340, 200, { c: MU }) + C(140, 110, 75, { c: BL, w: 2, f: m === 'u' ? '#d0ebff' : 'none' }) + C(220, 110, 75, { c: OR, w: 2, f: m === 'u' ? '#ffe8cc' : 'none' });
    if (m === 'i') o += P('M180 47A75 75 0 0 1 180 173A75 75 0 0 1 180 47Z', { f: GR, op: .35 * k, c: 'none' });
    [['1', 100, 90], ['2', 110, 140], ['3', 180, 95], ['4', 180, 135], ['5', 255, 110]].forEach(([s, x, y]) => o += T(x, y, s, { sz: 16 }));
    return o + lab(90, 30, 'A', BL, 15) + lab(270, 30, 'B', OR, 15) + lab(180, 205, m === 'i' ? 'A ∩ B = {3, 4}' : 'A ∪ B = {1, 2, 3, 4, 5}', GR, 13) }

  A['relations-and-functions'] = { title: 'Vertical line test', steps: [
    { c: 'Slide a vertical line across y = x². It never cuts the graph twice, so each x has one y: it is a function.', d: 5000, f: (t) => vlt(t, false) },
    { c: 'For the circle x² + y² = 4 the line cuts twice: one x gives two y values. A circle is a relation but not a function.', d: 5000, f: (t) => vlt(t, true) }] };
  function vlt(t, circ) { const g = gr(-3, 3, -3, 4); const x = lerp(-2.5, 2.5, t); let o = g.axes();
    if (!circ) o += g.curve((x) => x * x, -2, 2, { c: BL, w: 3 }) + C(g.sx(x), g.sy(x * x), 5, { f: GR });
    else { o += g.curve((x) => Math.sqrt(4 - x * x), -2, 2, { c: OR, w: 3 }) + g.curve((x) => -Math.sqrt(4 - x * x), -2, 2, { c: OR, w: 3 }); if (Math.abs(x) < 2) o += C(g.sx(x), g.sy(Math.sqrt(4 - x * x)), 5, { f: RD }) + C(g.sx(x), g.sy(-Math.sqrt(4 - x * x)), 5, { f: RD }) }
    return o + L(g.sx(x), 15, g.sx(x), 205, { c: PU, w: 2, dash: '5 4' }) }

  A['trigonometric-functions'] = { title: 'From the unit circle to the sine graph', steps: [
    { c: 'A point goes round a circle of radius 1. Its height is sin θ. Plot that height against θ and the sine wave appears.', d: 7000, f: (t) => { const th = t * 6.283, cx = 70, cy = 110, r = 50; let o = C(cx, cy, r, { c: MU, w: 1.5 }) + L(cx - 60, cy, cx + 60, cy, { c: LI }) + L(140, cy, 345, cy, { c: LI });
      const px = cx + r * Math.cos(th), py = cy - r * Math.sin(th); o += L(cx, cy, px, py, { c: BL, w: 2 }) + L(px, py, px, cy, { c: OR, w: 2.5 }) + C(px, py, 5, { f: BL });
      const pts = []; for (let u = 0; u <= th; u += .05) pts.push([140 + u * 32, cy - r * Math.sin(u)]); if (pts.length > 1) o += P('M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join('L'), { c: OR, w: 2.5 });
      return o + L(px, py, 140 + th * 32, py, { c: LI, dash: '3 3' }) + lab(250, 200, `θ = ${(th * 57.3).toFixed(0)}°, sin θ = ${Math.sin(th).toFixed(2)}`, INK, 12) } }] };

  A['complex-numbers-and-quadratic-equations'] = { title: 'Multiplying by i rotates by 90°', steps: [
    { c: 'Plot z = 3 + 2i on the Argand plane.', d: 3000, f: () => arg(0) },
    { c: 'Multiply by i: iz = −2 + 3i. The point turns 90° anticlockwise about O. Multiply again and you reach −z (i² = −1).', d: 6000, f: (t) => arg(ease(t) * 2) }] };
  function arg(k) { const g = gr(-5, 5, -4, 4); const a = k * Math.PI / 2, x = 3 * Math.cos(a) - 2 * Math.sin(a), y = 3 * Math.sin(a) + 2 * Math.cos(a); let o = g.axes() + C(g.sx(0), g.sy(0), (g.sx(Math.sqrt(13)) - g.sx(0)), { c: LI, w: 1, dash: '3 3' });
    o += Ar(g.sx(0), g.sy(0), g.sx(3), g.sy(2), { c: BL, w: 2, op: k ? .4 : 1 }) + Ar(g.sx(0), g.sy(0), g.sx(x), g.sy(y), { c: OR, w: 3 });
    return o + lab(g.sx(x) + 20, g.sy(y) - 8, `(${x.toFixed(1)}, ${y.toFixed(1)})`, OR, 11) + lab(320, 196, 'Re', MU, 11) + lab(g.sx(0) + 14, 26, 'Im', MU, 11) }

  A['linear-inequalities'] = { title: 'Shading a half-plane', steps: [
    { c: 'Draw x + y = 4. Test (0, 0): 0 + 0 ≤ 4 is true, so shade the side containing the origin.', d: 4500, f: (t) => half(t, 1) },
    { c: 'Add y ≥ 2x − 2, x ≥ 0 and y ≥ 0. The solution of the whole system is where all shadings overlap.', d: 5000, f: (t) => half(1, 2, t) }] };
  function half(t, n, u = 0) { const g = gr(-1, 5, -2, 5), s = (x, y) => `${g.sx(x).toFixed(1)} ${g.sy(y).toFixed(1)}`; let o = g.axes();
    o += P(`M${s(-1, 5)}L${s(5, -1)}L${s(-1, -1)}Z`, { f: BL, op: .15 * ease(t), c: 'none' }) + g.curve((x) => 4 - x, -1, 5, { c: BL, w: 2.5 }) + C(g.sx(0), g.sy(0), 4, { f: PK });
    if (n > 1) o += g.curve((x) => 2 * x - 2, -.5, 3.5, { c: OR, w: 2.5 }) + P(`M${s(0, 0)}L${s(0, 4)}L${s(2, 2)}L${s(1, 0)}Z`, { f: GR, op: .45 * ease(u), c: GR });
    return o }

  A['permutations-and-combinations'] = { title: 'Arrangements versus selections', steps: [
    { c: 'Arrange 2 of the letters A, B, C in order: AB and BA are different. ³P₂ = 6.', d: 4500, f: (t) => perm(t, true) },
    { c: 'Choose 2 of them for a team: {A, B} is the same as {B, A}. ³C₂ = 3 = 6 ÷ 2!.', d: 4500, f: (t) => perm(t, false) }] };
  function perm(t, ord) { const items = ord ? ['AB', 'BA', 'AC', 'CA', 'BC', 'CB'] : ['AB', 'AC', 'BC']; let o = '';
    items.forEach((s, i) => { const k = seg(t, i / (items.length + 1), (i + 1) / (items.length + 1)); o += R(30 + (i % 3) * 105, 50 + Math.floor(i / 3) * 70, 90, 50, { rx: 8, f: ord ? BL : GR, op: .2 + .5 * k, c: ord ? BL : GR }) + T(75 + (i % 3) * 105, 82 + Math.floor(i / 3) * 70, s, { sz: 20, op: k }) });
    return o + lab(180, 205, ord ? 'order matters: 6' : 'order does not matter: 3', INK, 13) }

  A['binomial-theorem'] = { title: 'Building Pascal’s triangle', steps: [
    { c: 'Each number is the sum of the two numbers above it. Row n gives the coefficients of (a + b)ⁿ.', d: 7000, f: (t) => { let o = ''; const rows = Math.min(6, Math.floor(t * 7)); for (let n = 0; n <= rows; n++) for (let k = 0; k <= n; k++) { let c = 1; for (let j = 0; j < k; j++) c = c * (n - j) / (j + 1); o += T(180 + (k - n / 2) * 42, 26 + n * 28, c, { sz: 15, c: n === rows ? OR : INK }) }
      return o + lab(180, 212, rows >= 4 ? '(a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴' : '', BL, 12) } }] };

  A['sequences-and-series'] = { title: 'Adding a geometric series', steps: [
    { c: 'Start with a square of area 1 and keep adding halves: ½ + ¼ + ⅛ + … Each piece fills half of what is left.', d: 7000, f: (t) => { let o = R(90, 20, 180, 180, { c: INK, w: 2 }); let x = 90, y = 20, w = 180, h = 180, sum = 0; const n = Math.floor(t * 8);
      for (let i = 0; i < n; i++) { if (i % 2 === 0) { o += R(x, y, w / 2, h, { f: [BL, OR, GR, PK, PU, TE, YE, RD][i], op: .6, c: '#fff' }); x += w / 2; w /= 2 } else { o += R(x, y, w, h / 2, { f: [BL, OR, GR, PK, PU, TE, YE, RD][i], op: .6, c: '#fff' }); y += h / 2; h /= 2 } sum += Math.pow(.5, i + 1) }
      return o + lab(180, 214, `sum = ${sum.toFixed(4)} → approaches 1 = (½)/(1 − ½)`, INK, 12) } }] };

  A['straight-lines'] = { title: 'Changing slope and intercept', steps: [
    { c: 'y = mx + c. Change m and the line turns about the point (0, c): bigger m is steeper, negative m slopes down.', d: 5000, f: (t) => yl(lerp(-2, 2, ease(t)), 1) },
    { c: 'Change c and the line slides up or down without turning: parallel lines have the same m.', d: 5000, f: (t) => yl(.5, lerp(-2, 3, ease(t))) }] };
  function yl(m, c) { const g = gr(-5, 5, -4, 5); return g.axes() + g.curve((x) => m * x + c, -5, 5, { c: BL, w: 3 }) + C(g.sx(0), g.sy(c), 5, { f: PK }) + lab(260, 30, `y = ${m.toFixed(1)}x ${c < 0 ? '−' : '+'} ${Math.abs(c).toFixed(1)}`, BL, 14) }

  A['conic-sections'] = { title: 'An ellipse from two pins and a string', steps: [
    { c: 'Fix two pins (the foci) and loop a string round them. Keep the string tight with a pencil: the sum of distances to the foci stays 2a, and the pencil draws an ellipse.', d: 7000, f: (t) => { const a = 120, b = 70, c = Math.sqrt(a * a - b * b), cx = 180, cy = 110, th = t * 6.283, x = cx + a * Math.cos(th), y = cy - b * Math.sin(th);
      const pts = []; for (let u = 0; u <= th; u += .04) pts.push([cx + a * Math.cos(u), cy - b * Math.sin(u)]); let o = pts.length > 1 ? P('M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join('L'), { c: BL, w: 3 }) : '';
      return o + C(cx - c, cy, 5, { f: INK }) + C(cx + c, cy, 5, { f: INK }) + L(cx - c, cy, x, y, { c: OR, w: 1.5 }) + L(cx + c, cy, x, y, { c: OR, w: 1.5 }) + C(x, y, 5, { f: PK }) + lab(cx - c, cy + 20, 'F₁', INK, 12) + lab(cx + c, cy + 20, 'F₂', INK, 12) + lab(180, 210, 'PF₁ + PF₂ = 2a', OR, 13) } }] };

  A['introduction-to-three-dimensional-geometry'] = { title: 'Locating a point in space', steps: [
    { c: 'To reach P(3, 4, 5): go 3 along x, then 4 parallel to y, then 5 up parallel to z.', d: 6000, f: (t) => { const O = [150, 140], ex = [-22, 14], ey = [26, 0], ez = [0, -20]; const at = (x, y, z) => [O[0] + x * ex[0] + y * ey[0] + z * ez[0], O[1] + x * ex[1] + y * ey[1] + z * ez[1]];
      let o = Ar(...O, ...at(4, 0, 0), { c: MU }) + Ar(...O, ...at(0, 7, 0), { c: MU }) + Ar(...O, ...at(0, 0, 6), { c: MU }) + lab(...at(4.3, 0, 0), 'x', MU, 12) + lab(...at(0, 7.3, 0), 'y', MU, 12) + lab(...at(0, 0, 6.4), 'z', MU, 12);
      const a = ease(seg(t, 0, .33)), b = ease(seg(t, .33, .66)), c = ease(seg(t, .66, 1)); o += L(...O, ...at(3 * a, 0, 0), { c: BL, w: 3 }); if (b) o += L(...at(3, 0, 0), ...at(3, 4 * b, 0), { c: OR, w: 3 }); if (c) o += L(...at(3, 4, 0), ...at(3, 4, 5 * c), { c: GR, w: 3 });
      const p = at(3 * a, 4 * b, 5 * c); return o + C(...p, 5, { f: PK }) + (t > .95 ? lab(p[0] + 30, p[1], 'P(3, 4, 5)', PK, 13) : '') } }] };

  A['limits-and-derivatives'] = { title: 'Approaching a limit', steps: [
    { c: 'f(x) = (x² − 4)/(x − 2) has a hole at x = 2. Move x closer to 2 from both sides: f(x) gets closer to 4.', d: 6000, f: (t) => { const g = gr(-1, 5, -1, 7), h = lerp(1.5, .02, ease(t)); let o = g.axes() + g.curve((x) => x + 2, -1, 4.8, { c: BL, w: 3 }) + C(g.sx(2), g.sy(4), 6, { f: '#fff', c: RD, w: 2.5 });
      o += C(g.sx(2 - h), g.sy(4 - h), 5, { f: GR }) + C(g.sx(2 + h), g.sy(4 + h), 5, { f: OR }); return o + lab(250, 190, `x = 2 ± ${h.toFixed(2)}`, INK, 12) + lab(250, 40, `f(x) → 4`, RD, 14) } }] };

  A['statistics'] = { title: 'Same mean, different spread', steps: [
    { c: 'Two classes both average 50 marks. In class A the marks cluster near 50: small standard deviation.', d: 4500, f: (t) => dots(t, 4, BL, 'σ small') },
    { c: 'In class B the marks are spread from very low to very high: same mean, much bigger standard deviation.', d: 4500, f: (t) => dots(t, 16, OR, 'σ large') }] };
  function dots(t, s, c, l) { const rn = AN.rng(s * 7); let o = L(20, 150, 340, 150, { c: MU }) + L(180, 40, 180, 160, { c: PK, w: 2, dash: '4 3' }) + lab(180, 30, 'mean 50', PK, 12);
    for (let i = 0; i < 20; i++) { let z = 0; for (let j = 0; j < 4; j++) z += rn() - .5; const x = 180 + z * s * 9 * ease(t); o += C(x, 140 - (i % 5) * 12, 5, { f: c }) }
    return o + L(180 - s * 5, 175, 180 + s * 5, 175, { c, w: 3 }) + lab(180, 200, l, c, 13) }

  A['probability'] = { title: 'Sample space of two dice', steps: [
    { c: 'Throwing two dice gives 36 equally likely outcomes, shown as a 6 × 6 grid.', d: 3500, f: (t) => dice(t, 0) },
    { c: 'The event “sum is 7” is the diagonal of 6 cells, so P(sum = 7) = 6/36 = 1/6.', d: 4500, f: (t) => dice(1, ease(t)) }] };
  function dice(a, b) { let o = ''; for (let i = 1; i <= 6; i++) for (let j = 1; j <= 6; j++) { const k = seg(a, (i * 6 + j) / 50, (i * 6 + j) / 50 + .1), hit = i + j === 7; o += R(70 + (j - 1) * 30, 10 + (i - 1) * 30, 26, 26, { rx: 4, f: hit && b ? GR : LI, op: hit && b ? .3 + .6 * b : k }) + T(83 + (j - 1) * 30, 28 + (i - 1) * 30, i + j, { sz: 10, op: k }) }
    return o + lab(180, 205, b ? 'P(sum = 7) = 6/36 = 1/6' : '36 outcomes', b ? GR : INK, 13) }
})();
