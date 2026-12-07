/* Class 10 Maths: one short animated explainer per chapter */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI, rng } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const f1 = (v, d = 1) => (+v).toFixed(d);
  const node = (x, y, s, o = {}) => C(x, y, 17, { f: o.f || '#fff', c: o.c || INK, w: 2, op: o.op }) + T(x, y + 5, s, { sz: 14, op: o.op, c: o.tc || INK });
  const brick = (x, y, s, c, op) => R(x - 14, y - 13, 28, 26, { rx: 7, f: c, op }) + T(x, y + 5, s, { c: '#fff', sz: 14, op });
  const axes = (ox, oy, x1, y1, o = {}) => Ar(o.x0 || 20, oy, x1, oy, { c: MU, w: 1.5, hs: 6 }) + Ar(ox, o.y0 || 205, ox, y1, { c: MU, w: 1.5, hs: 6 });
  const grid = (ox, oy, s, nx, ny) => { let g = ''; for (let i = 1; i <= nx; i++) g += L(ox + i * s, oy, ox + i * s, oy - ny * s, { c: LI, w: 1 }); for (let j = 1; j <= ny; j++) g += L(ox, oy - j * s, ox + nx * s, oy - j * s, { c: LI, w: 1 }); return g };

  // 1 Real numbers: factor tree, then HCF/LCM from shared bricks
  const tree = (t, fade) => {
    const a = fade ? .3 : 1, b1 = seg(t, 0, .35), b2 = seg(t, .4, .75), pr = seg(t, .8, 1);
    let s = node(180, 30, '60', { op: a });
    s += L(170, 44, 130, 72, { op: b1 * a }) + L(190, 44, 230, 72, { op: b1 * a }) + node(120, 85, '6', { op: b1 * a }) + node(240, 85, '10', { op: b1 * a });
    s += [[120, 95, 145], [120, 145, 145], [240, 215, 145], [240, 265, 145]].map(([px, x, y]) => L(px, 102, x, y - 17, { op: b2 * a })).join('');
    s += [[95, '2'], [145, '3'], [215, '2'], [265, '5']].map(([x, v]) => node(x, 145, v, { op: b2 * a, f: pr > 0 && !fade ? `rgba(43,147,72,${.25 * pr})` : '#fff', c: pr > .5 ? GR : INK })).join('');
    return s;
  };
  A['real-numbers'] = { title: 'Prime factorisation and HCF, LCM', steps: [
    { c: 'Split 60 into factors, and keep splitting until every piece is a prime number.', d: 4000, f: (t) => tree(t) + T(180, 205, 'primes cannot be split any further', { op: seg(t, .8, 1), c: GR, sz: 12 }) },
    { c: 'Collect the prime "bricks": 60 = 2 × 2 × 3 × 5. Every number has exactly one such set of bricks.', d: 3000, f: (t) => {
      let s = tree(1, true); const from = [[95, 145], [145, 145], [215, 145], [265, 145]], to = [[105, 195], [155, 195], [205, 195], [255, 195]], v = ['2', '3', '2', '5'], ord = [0, 2, 1, 3];
      ord.forEach((k, j) => { const e = ease(seg(t, j * .15, .5 + j * .15)); s += brick(lerp(from[k][0], to[j][0], e), lerp(from[k][1], to[j][1], e), v[k], [GR, GR, BL, PK][j]); });
      [130, 180, 230].forEach((x) => s += T(x, 200, '×', { op: seg(t, .8, 1), sz: 15 })); return s + T(40, 200, '60 =', { op: seg(t, .8, 1), sz: 15 }) }
    },
    { c: '12 = 2·2·3 and 18 = 2·3·3. The bricks they share give the HCF; all bricks once give the LCM.', d: 4500, f: (t) => {
      const g = ease(seg(t, 0, .3)); let s = C(140, 100, 72 * g, { f: 'rgba(59,111,224,.12)', c: BL, w: 2 }) + C(220, 100, 72 * g, { f: 'rgba(240,140,0,.12)', c: OR, w: 2 });
      s += T(105, 20, '12', { c: BL, sz: 15, op: g }) + T(255, 20, '18', { c: OR, sz: 15, op: g });
      const b = seg(t, .3, .6); s += brick(100, 100, '2', BL, b) + brick(180, 82, '2', PU, b) + brick(180, 118, '3', PU, b) + brick(260, 100, '3', OR, b);
      s += T(180, 196, 'HCF = 2 × 3 = 6', { c: PU, sz: 14, op: seg(t, .65, .8) }) + T(180, 215, 'LCM = 2 × 2 × 3 × 3 = 36', { c: INK, sz: 13, op: seg(t, .82, .95) }); return s }
    },
  ] };

  // 2 Polynomials: graph and zeros
  const px = (x) => 180 + 30 * x, py = (y) => 120 - 12 * y, pf = (x) => x * x - x - 6;
  const pcurve = (t, o) => { const pts = []; for (let x = -3; x <= 4.001; x += .1) pts.push([px(x), py(pf(x))]); return poly(pts, t, { c: PU, w: 3, ...o }) };
  const paxes = () => axes(180, 120, 345, 10, { x0: 15 }) + [-3, -2, -1, 1, 2, 3, 4].map((x) => L(px(x), 117, px(x), 123, { c: MU, w: 1 }) + T(px(x), 136, x, { sz: 10, c: MU, w: 500 })).join('') + T(338, 112, 'x', { c: MU, sz: 12 });
  A['polynomials'] = { title: 'Zeros of a polynomial on its graph', steps: [
    { c: 'Plot p(x) = x² − x − 6. A quadratic always makes this U-shaped curve, a parabola.', d: 3500, f: (t) => paxes() + pcurve(t) + T(300, 40, 'p(x) = x² − x − 6', { c: PU, op: seg(t, .7, 1), sz: 12 }) },
    { c: 'The zeros are where the curve cuts the x-axis: x = −2 and x = 3, because p(−2) = 0 and p(3) = 0.', d: 3000, f: (t) => { const r = 5 + 3 * Math.abs(Math.sin(t * 9)); return paxes() + pcurve(1) + C(px(-2), 120, r, { f: PK }) + C(px(3), 120, r, { f: PK }) + T(px(-2) - 6, 105, 'x = −2', { c: PK, op: seg(t, .2, .5), a: 'end' }) + T(px(3) + 8, 105, 'x = 3', { c: PK, op: seg(t, .2, .5), a: 'start' }) } },
    { c: 'Check with the coefficients (a = 1, b = −1, c = −6): sum of zeros = −b/a = 1 and product = c/a = −6.', d: 3000, f: (t) => paxes() + pcurve(1) + C(px(-2), 120, 5, { f: PK }) + C(px(3), 120, 5, { f: PK }) + R(108, 10, 144, 52, { rx: 10, f: '#fff', c: PK, w: 1.5, op: seg(t, 0, .3) }) + T(180, 31, '−2 + 3 = 1 = −b/a', { op: seg(t, .1, .4), sz: 12 }) + T(180, 51, '−2 × 3 = −6 = c/a', { op: seg(t, .5, .8), sz: 12 }) },
  ] };

  // 3 Linear equations: two lines meeting
  const lx = (x) => 60 + 25 * x, ly = (y) => 190 - 25 * y;
  const lbase = () => grid(60, 190, 25, 10, 7) + axes(60, 190, 340, 10, { x0: 40, y0: 205 });
  const line1 = (t, op) => L(lx(0), ly(5), lerp(lx(0), lx(5), t), lerp(ly(5), ly(0), t), { c: BL, w: 3, op }) + T(lx(0) + 12, ly(5) - 8, 'x + y = 5', { c: BL, op: (op ?? 1) * seg(t, .5, 1), a: 'start', sz: 12 });
  const line2 = (t, op) => L(lx(1), ly(0), lerp(lx(1), lx(7), t), lerp(ly(0), ly(6), t), { c: OR, w: 3, op }) + T(lx(7) + 4, ly(6) - 6, 'x − y = 1', { c: OR, op: (op ?? 1) * seg(t, .7, 1), a: 'start', sz: 12 });
  A['linear-equations'] = { title: 'Pair of linear equations as two lines', steps: [
    { c: 'Each linear equation is a straight line. Draw x + y = 5: every point on it adds up to 5.', d: 2600, f: (t) => lbase() + line1(ease(t)) },
    { c: 'Now draw the second equation, x − y = 1, on the same graph.', d: 2600, f: (t) => lbase() + line1(1) + line2(ease(t)) },
    { c: 'The lines cross at (3, 2). That point is on both lines, so x = 3, y = 2 solves both equations.', d: 3000, f: (t) => lbase() + line1(1) + line2(1) + L(lx(3), ly(2), lx(3), 190, { c: PK, dash: '4 4', w: 1.5, op: seg(t, .3, .6) }) + L(lx(3), ly(2), 60, ly(2), { c: PK, dash: '4 4', w: 1.5, op: seg(t, .3, .6) }) + C(lx(3), ly(2), 6 + 3 * Math.abs(Math.sin(t * 8)), { f: PK }) + T(lx(3) + 14, ly(2) + 18, '(3, 2)', { c: PK, a: 'start', sz: 14, op: seg(t, .5, .8) }) },
    { c: 'If the lines are parallel (x + y = 5 and x + y = 7) they never meet, so there is no solution.', d: 2800, f: (t) => lbase() + line1(1) + L(lx(0), ly(7), lerp(lx(0), lx(7), ease(t)), lerp(ly(7), ly(0), ease(t)), { c: GR, w: 3 }) + T(lx(5) + 8, ly(2) - 6, 'x + y = 7', { c: GR, a: 'start', sz: 12, op: seg(t, .6, 1) }) + T(270, 30, 'no meeting point', { c: RD, op: seg(t, .7, 1), sz: 13 }) },
  ] };

  // 4 Quadratic equations: completing the square
  const sq = () => R(90, 50, 80, 80, { f: 'rgba(59,111,224,.25)', c: BL, w: 2 }) + T(130, 96, 'x²', { c: BL, sz: 18 });
  A['quadratic-equations'] = { title: 'Completing the square', steps: [
    { c: 'Picture x² + 6x as a square of side x and a strip of area 6x.', d: 2500, f: (t) => sq() + R(195, 50, 60 * ease(t), 80, { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + T(225, 96, '6x', { c: OR, sz: 18, op: seg(t, .5, 1) }) + T(130, 148, 'x', { c: MU }) + T(225, 148, '6', { c: MU, op: seg(t, .5, 1) }) },
    { c: 'Cut the strip into two halves (3x each) and stick one on the right side and one on the bottom.', d: 3500, f: (t) => { const e = ease(t); return sq() + R(lerp(195, 170, e), 50, 30, 80, { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + R(lerp(225, 90, e), lerp(50, 130, e), lerp(30, 80, e), lerp(80, 30, e), { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + T(185, 96, '3x', { c: OR, op: seg(t, .8, 1) }) + T(130, 150, '3x', { c: OR, op: seg(t, .8, 1) }) } },
    { c: 'One small 3 × 3 corner is missing. Add 9 and it becomes a full square: x² + 6x + 9 = (x + 3)².', d: 3000, f: (t) => sq() + R(170, 50, 30, 80, { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + R(90, 130, 80, 30, { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + R(170, 130, 30, 30, { f: `rgba(214,51,108,${.15 + .5 * seg(t, 0, .5)})`, c: PK, w: 2, dash: t < .5 ? '4 3' : null }) + T(185, 150, '9', { c: PK, op: seg(t, .3, .6) }) + R(86, 46, 118, 118, { c: GR, w: 3, op: seg(t, .6, .9), rx: 2 }) + T(145, 186, 'side = x + 3', { c: GR, op: seg(t, .7, 1) }) },
    { c: 'Solve x² + 6x + 5 = 0: add 4 to both sides and use the square.', d: 4500, f: (t) => { const ls = ['x² + 6x + 5 = 0', 'x² + 6x + 9 = 4', '(x + 3)² = 4', 'x + 3 = 2 or −2', 'x = −1 or x = −5']; return G(sq() + R(170, 50, 30, 80, { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + R(90, 130, 80, 30, { f: 'rgba(240,140,0,.3)', c: OR, w: 2 }) + R(170, 130, 30, 30, { f: 'rgba(214,51,108,.4)', c: PK, w: 2 }), { tr: 'translate(-60 0)' }) + ls.map((s, k) => T(265, 50 + k * 30, s, { op: seg(t, k * .18, k * .18 + .15), sz: 14, c: k === 4 ? GR : INK })).join('') } },
  ] };

  // 5 AP: staircase and Gauss pairing
  const apv = [2, 5, 8, 11, 14, 17], bx = (i) => 55 + i * 44;
  const bars = (t, o = {}) => apv.map((v, i) => { const g = ease(seg(t, i / 7, (i + 1.5) / 7)); return R(bx(i), 200 - 8 * v * g, 32, 8 * v * g, { f: BL, rx: 3, op: o.op }) + T(bx(i) + 16, 194 - 8 * v * g, v, { c: '#fff', sz: 12, op: g > .3 ? (o.op ?? 1) : 0 }) }).join('');
  A['arithmetic-progressions'] = { title: 'Arithmetic progressions and their sum', steps: [
    { c: 'An AP adds the same amount every time. Here a = 2 and d = 3: 2, 5, 8, 11, 14, 17.', d: 4000, f: (t) => bars(t) + apv.slice(1).map((v, i) => T(bx(i + 1) + 16, 192 - 8 * v - 12, '+3', { c: OR, sz: 12, op: seg(t, (i + 2) / 7, (i + 2.6) / 7) })).join('') },
    { c: 'To add them up, place a reversed copy on top of each bar.', d: 3500, f: (t) => bars(1) + apv.map((_, i) => { const v = apv[5 - i], e = ease(seg(t, i * .1, .5 + i * .1)), top = 200 - 8 * apv[i] - 8 * v; return R(bx(i), lerp(top - 60, top, e), 32, 8 * v, { f: OR, rx: 3, op: e }) + T(bx(i) + 16, lerp(top - 60, top, e) + 16, v, { c: '#fff', sz: 12, op: e }) }).join('') },
    { c: 'Every column is now 2 + 17 = 19. Six columns make 6 × 19 = 114, which is twice the sum. So the sum is 57: Sₙ = n(a + l) ÷ 2.', d: 3500, f: (t) => bars(1) + apv.map((_, i) => { const v = apv[5 - i], top = 200 - 8 * apv[i] - 8 * v; return R(bx(i), top, 32, 8 * v, { f: OR, rx: 3 }) + T(bx(i) + 16, top + 16, v, { c: '#fff', sz: 12 }) }).join('') + L(45, 48, 325, 48, { c: PK, dash: '5 4', op: seg(t, 0, .3) }) + T(185, 38, 'each column = 19', { c: PK, op: seg(t, .1, .4) }) + T(185, 18, 'Sum = 6 × 19 ÷ 2 = 57', { c: GR, sz: 15, op: seg(t, .5, .8) }) },
  ] };

  // 6 Triangles: similarity, BPT, Pythagoras
  A['triangles'] = { title: 'Similar triangles and Pythagoras', steps: [
    { c: 'Similar triangles have the same angles; every side is scaled by the same number.', d: 3500, f: (t) => { const s = 1 + ease(t); const tri = (x, y, k, c) => P(`M${x} ${y}L${x + 60 * k} ${y}L${x + 15 * k} ${y - 45 * k}Z`, { c, w: 2.5, f: c === BL ? 'rgba(59,111,224,.15)' : 'rgba(240,140,0,.15)' });
      return tri(30, 190, 1, BL) + T(60, 205, '4', { c: BL }) + T(15, 168, '3', { c: BL }) + tri(160, 190, s, OR) + T(160 + 30 * s, 207, f1(4 * s), { c: OR }) + T(146 + 3 * s, 190 - 22 * s, f1(3 * s), { c: OR, a: 'end' }) + T(270, 40, `scale × ${f1(s)}`, { c: OR, sz: 15 }) } },
    { c: 'Basic Proportionality Theorem: a line parallel to one side cuts the other two sides in the same ratio.', d: 4500, f: (t) => { const k = .5 + .25 * Math.sin(t * Math.PI * 2), Rr = [150, 25], Pp = [40, 195], Q = [300, 195], D = [lerp(Rr[0], Pp[0], k), lerp(Rr[1], Pp[1], k)], E = [lerp(Rr[0], Q[0], k), lerp(Rr[1], Q[1], k)];
      return P(`M${Pp}L${Q}L${Rr}Z`, { w: 2.5, f: 'rgba(59,111,224,.08)' }) + L(D[0], D[1], E[0], E[1], { c: PK, w: 3 }) + C(D[0], D[1], 4, { f: PK }) + C(E[0], E[1], 4, { f: PK }) + T(D[0] - 8, D[1], 'D', { a: 'end' }) + T(E[0] + 8, E[1], 'E', { a: 'start' }) + T(150, 18, 'A') + T(30, 210, 'B') + T(310, 210, 'C') + T(285, 60, `AD/DB = ${f1(k / (1 - k), 2)}`, { c: BL, sz: 12 }) + T(285, 80, `AE/EC = ${f1(k / (1 - k), 2)}`, { c: OR, sz: 12 }) + T(285, 100, 'always equal!', { c: GR, sz: 12 }) } },
    { c: 'Pythagoras: in a right triangle, the squares on the two shorter sides add up to the square on the longest side.', d: 4500, f: (t) => { const a = seg(t, .1, .35), b = seg(t, .35, .6), c = seg(t, .6, .85);
      return R(92, 72, 48, 48, { f: 'rgba(59,111,224,.3)', c: BL, op: a }) + T(116, 101, '9', { op: a, c: BL, sz: 15 }) + R(140, 120, 64, 64, { f: 'rgba(240,140,0,.3)', c: OR, op: b }) + T(172, 157, '16', { op: b, c: OR, sz: 15 }) + P('M140 72L204 120L252 56L188 8Z', { f: 'rgba(43,147,72,.3)', c: GR, op: c }) + T(196, 69, '25', { op: c, c: GR, sz: 15 }) + P('M140 72L140 120L204 120Z', { w: 3, f: '#fff' }) + R(140, 110, 10, 10, { c: INK, w: 1 }) + T(146, 102, '3', { a: 'start', sz: 12 }) + T(172, 136, '4') + T(300, 120, '9 + 16 = 25', { sz: 16, op: seg(t, .85, 1), c: GR }) + T(300, 145, '3² + 4² = 5²', { sz: 14, op: seg(t, .9, 1) }) } },
  ] };

  // 7 Coordinate geometry
  const cx = (x) => 60 + 30 * x, cy = (y) => 190 - 30 * y, cbase = () => grid(60, 190, 30, 9, 6) + axes(60, 190, 345, 8, { x0: 40 }) + T(52, 204, 'O', { c: MU, sz: 11 });
  A['coordinate-geometry'] = { title: 'Distance and midpoint', steps: [
    { c: 'To reach P(4, 3): start at the origin, go 4 units right, then 3 units up.', d: 3500, f: (t) => { const a = ease(seg(t, 0, .5)), b = ease(seg(t, .5, 1)), x = cx(4 * a), y = cy(3 * b); return cbase() + L(60, 190, x, 190, { c: BL, w: 3 }) + (b > 0 ? L(x, 190, x, y, { c: OR, w: 3 }) : '') + C(x, y, 7, { f: PK }) + T(cx(2), 207, '4 right', { c: BL, op: seg(t, .3, .5), sz: 12 }) + T(cx(4) + 8, cy(1.5), '3 up', { c: OR, op: seg(t, .8, 1), a: 'start', sz: 12 }) + T(cx(4) + 10, cy(3) - 10, 'P(4, 3)', { op: seg(t, .9, 1), a: 'start', c: PK }) } },
    { c: 'The distance OP is the slanting side of a right triangle: √(4² + 3²) = √25 = 5.', d: 3000, f: (t) => cbase() + L(60, 190, cx(4), 190, { c: BL, w: 3 }) + L(cx(4), 190, cx(4), cy(3), { c: OR, w: 3 }) + R(cx(4) - 10, 180, 10, 10, { c: INK, w: 1 }) + L(60, 190, lerp(60, cx(4), ease(t)), lerp(190, cy(3), ease(t)), { c: PK, w: 3 }) + C(cx(4), cy(3), 6, { f: PK }) + T(cx(2) - 12, cy(1.5) - 8, 'OP = 5', { c: PK, op: seg(t, .7, 1), sz: 15, a: 'end' }) + T(250, 30, 'd = √[(x₂−x₁)² + (y₂−y₁)²]', { sz: 12, op: seg(t, .8, 1) }) },
    { c: 'The midpoint of A(1, 5) and B(7, 1) is the average of the coordinates: M(4, 3).', d: 3500, f: (t) => cbase() + C(cx(1), cy(5), 6, { f: BL }) + C(cx(7), cy(1), 6, { f: OR }) + T(cx(1) - 8, cy(5) - 8, 'A(1, 5)', { a: 'start', c: BL, sz: 12 }) + T(cx(7) + 2, cy(1) + 20, 'B(7, 1)', { c: OR, sz: 12 }) + L(cx(1), cy(5), lerp(cx(1), cx(7), ease(seg(t, 0, .5))), lerp(cy(5), cy(1), ease(seg(t, 0, .5))), { c: INK, w: 2 }) + C(cx(4), cy(3), 7 * seg(t, .5, .7), { f: GR }) + T(cx(4) + 10, cy(3) - 10, 'M(4, 3)', { a: 'start', c: GR, op: seg(t, .6, .8) }) + T(255, 25, '((1+7)/2, (5+1)/2) = (4, 3)', { op: seg(t, .75, 1), sz: 12 }) },
  ] };

  // 8 Trigonometry
  const trig = (th, o = {}) => { const r = th * Math.PI / 180, h = 160, B = [40 + h * Math.cos(r), 190 - h * Math.sin(r)];
    return L(40, 190, B[0], 190, { c: BL, w: 4 }) + L(B[0], 190, B[0], B[1], { c: PK, w: 4 }) + L(40, 190, B[0], B[1], { w: 3 }) + R(B[0] - 10, 180, 10, 10, { c: INK, w: 1 }) + P(`M70 190A30 30 0 0 0 ${40 + 30 * Math.cos(r)} ${190 - 30 * Math.sin(r)}`, { c: OR, w: 2 }) + T(82, 182, `${Math.round(th)}°`, { c: OR, sz: 11, a: 'start' })
      + T(290, 40, `θ = ${Math.round(th)}°`, { sz: 16, c: OR }) + T(290, 72, `sin θ = ${f1(Math.sin(r), 2)}`, { c: PK, sz: 14 }) + T(290, 96, `cos θ = ${f1(Math.cos(r), 2)}`, { c: BL, sz: 14 }) + T(290, 120, `tan θ = ${f1(Math.tan(r), 2)}`, { sz: 14 }) + (o.sum ? T(290, 160, `sin² + cos² = ${f1(Math.sin(r) ** 2 + Math.cos(r) ** 2, 2)}`, { c: GR, sz: 13 }) : '') + T(232, 205, 'opposite', { c: PK, sz: 10, a: 'end', op: o.lab ? 1 : 0 }) };
  A['trigonometry'] = { title: 'Sine, cosine and tangent', steps: [
    { c: 'Keep the slanting side (hypotenuse) fixed and open the angle θ. The opposite side (pink) grows and the adjacent side (blue) shrinks.', d: 4000, f: (t) => trig(lerp(15, 75, ease(t))) },
    { c: 'sin θ = opposite ÷ hypotenuse, cos θ = adjacent ÷ hypotenuse. At 30°, the opposite side is exactly half the hypotenuse: sin 30° = 0.5.', d: 3000, f: (t) => trig(lerp(75, 30, ease(t))) + T(290, 190, t > .95 ? 'sin 30° = 1/2' : '', { c: PK, sz: 14 }) },
    { c: 'Whatever the angle, sin² θ + cos² θ = 1. This is just Pythagoras divided by hypotenuse².', d: 4000, f: (t) => trig(lerp(30, 60, Math.sin(t * Math.PI) * .5 + t * .5), { sum: true }) },
  ] };

  // 9 Applications: height of a tower
  const scene9 = (ang, o = {}) => { const r = ang * Math.PI / 180, ex = 60, ey = 180;
    return L(20, 180, 340, 180, { c: MU }) + R(190, 40, 26, 140, { f: o.tw ? 'rgba(240,140,0,.4)' : '#cfd5e6', c: INK, w: 1.5 }) + T(46, 178, '🧍', { sz: 30, a: 'middle' }) + L(ex, ey, ex + 190 * Math.cos(r), ey - 190 * Math.sin(r), { c: PK, w: 2.5, dash: '6 4' }) + P(`M${ex + 40} ${ey}A40 40 0 0 0 ${ex + 40 * Math.cos(r)} ${ey - 40 * Math.sin(r)}`, { c: OR, w: 2 }) + T(ex + 48, ey - 10, `${Math.round(ang)}°`, { c: OR, sz: 12, a: 'start' }) };
  A['applications-of-trigonometry'] = { title: 'Finding the height of a tower', steps: [
    { c: 'Stand 20 m from a tower and look up at its top. The angle your eyes turn up through is the angle of elevation.', d: 3500, f: (t) => scene9(45 * ease(t)) },
    { c: 'Your line of sight, the ground and the tower make a right triangle. tan 45° = height ÷ distance.', d: 3000, f: (t) => scene9(45) + P('M60 180L203 180L203 40', { c: GR, w: 3, op: seg(t, 0, .4) }) + T(130, 200, 'distance = 20 m', { c: GR, op: seg(t, .2, .5) }) + T(230, 110, 'height h', { c: OR, a: 'start', op: seg(t, .5, .8) }) },
    { c: 'tan 45° = 1, so h ÷ 20 = 1 and the tower is 20 m tall, found without climbing it!', d: 3000, f: (t) => scene9(45, { tw: t > .3 }) + T(130, 200, 'distance = 20 m', { c: GR }) + T(285, 70, 'tan 45° = h/20', { sz: 13, op: seg(t, 0, .3) }) + T(285, 95, '1 = h/20', { sz: 13, op: seg(t, .3, .55) }) + T(285, 125, 'h = 20 m', { sz: 16, c: OR, op: seg(t, .55, .8) }) },
  ] };

  // 10 Circles: tangents
  A['circles'] = { title: 'Tangents to a circle', steps: [
    { c: 'A tangent touches the circle at just one point, and it is always at 90° to the radius at that point.', d: 5000, f: (t) => { const a = -Math.PI / 2 + t * Math.PI * 1.4, O = [130, 110], r = 70, Pt = [O[0] + r * Math.cos(a), O[1] + r * Math.sin(a)], d = [-Math.sin(a), Math.cos(a)];
      const m = (k) => [Pt[0] + d[0] * k, Pt[1] + d[1] * k]; const q1 = [Pt[0] - Math.cos(a) * 12, Pt[1] - Math.sin(a) * 12];
      return C(...O, r, { c: BL, w: 2.5 }) + C(...O, 3, { f: INK }) + L(...O, ...Pt, { c: OR, w: 2.5 }) + L(...m(-90), ...m(90), { c: PK, w: 3 }) + P(`M${q1}L${[q1[0] + d[0] * 12, q1[1] + d[1] * 12]}L${[Pt[0] + d[0] * 12, Pt[1] + d[1] * 12]}`, { w: 1.5 }) + C(...Pt, 5, { f: PK }) + T(300, 60, 'radius ⟂ tangent', { c: PK, sz: 13 }) + T(300, 82, 'always 90°', { c: MU, sz: 12 }) } },
    { c: 'From a point outside, you can draw exactly two tangents, and they are always the same length.', d: 4000, f: (t) => { const O = [130, 110], E = [300, 110], T1 = [158.8, 46.2], T2 = [158.8, 173.8], g = ease(seg(t, 0, .6));
      return C(...O, 70, { c: BL, w: 2.5 }) + C(...O, 3, { f: INK }) + C(...E, 5, { f: INK }) + T(312, 114, 'P', { a: 'start' }) + L(...E, lerp(E[0], T1[0], g), lerp(E[1], T1[1], g), { c: PK, w: 3 }) + L(...E, lerp(E[0], T2[0], g), lerp(E[1], T2[1], g), { c: PK, w: 3 }) + L(...O, ...T1, { c: OR, w: 2, op: seg(t, .6, .8) }) + L(...O, ...T2, { c: OR, w: 2, op: seg(t, .6, .8) }) + T(238, 66, '155', { c: PK, op: seg(t, .7, 1) }) + T(238, 166, '155', { c: PK, op: seg(t, .7, 1) }) + T(240, 205, 'PA = PB', { c: GR, sz: 14, op: seg(t, .8, 1) }) } },
  ] };

  // 11 Areas related to circles: sector and segment
  const sector = (th, cx0 = 110, cy0 = 110, r = 80, fill = 'rgba(240,140,0,.45)') => { if (th >= 359.9) return C(cx0, cy0, r, { f: fill, c: OR, w: 2 }); const a = th * Math.PI / 180, x = cx0 + r * Math.sin(a), y = cy0 - r * Math.cos(a); return P(`M${cx0} ${cy0}L${cx0} ${cy0 - r}A${r} ${r} 0 ${th > 180 ? 1 : 0} 1 ${x.toFixed(1)} ${y.toFixed(1)}Z`, { f: fill, c: OR, w: 2 }) };
  A['areas-related-to-circles'] = { title: 'Sector and segment', steps: [
    { c: 'A sector is a slice of the circle. Its area is (θ ÷ 360) of the full circle area πr². Here r = 7 cm, so πr² = 154 cm².', d: 4500, f: (t) => { const th = 360 * ease(t); return C(110, 110, 80, { c: BL, w: 2 }) + sector(th) + T(270, 70, `θ = ${Math.round(th)}°`, { sz: 16, c: OR }) + T(270, 100, `area = ${Math.round(th)}/360 × 154`, { sz: 12 }) + T(270, 125, `= ${f1(154 * th / 360)} cm²`, { sz: 15, c: GR }) } },
    { c: 'For a quarter circle (θ = 90°): area = ¼ × 154 = 38.5 cm².', d: 2500, f: (t) => { const th = lerp(360, 90, ease(t)); return C(110, 110, 80, { c: BL, w: 2 }) + sector(th) + T(270, 70, `θ = ${Math.round(th)}°`, { sz: 16, c: OR }) + T(270, 125, `= ${f1(154 * th / 360)} cm²`, { sz: 15, c: GR }) } },
    { c: 'A segment is the sector minus the triangle: 38.5 − ½ × 7 × 7 = 38.5 − 24.5 = 14 cm².', d: 3500, f: (t) => C(110, 110, 80, { c: BL, w: 2 }) + sector(90) + P('M110 110L110 30L190 110Z', { f: '#fff', c: INK, w: 2, op: seg(t, 0, .4) }) + T(130, 95, '24.5', { sz: 12, op: seg(t, .2, .5) }) + T(165, 60, '14', { c: PK, sz: 15, op: seg(t, .5, .8) }) + T(275, 80, 'segment', { c: PK, sz: 15, op: seg(t, .5, .8) }) + T(275, 105, '= sector − triangle', { sz: 12, op: seg(t, .6, .9) }) + T(275, 130, '= 38.5 − 24.5 = 14 cm²', { sz: 12, c: GR, op: seg(t, .7, 1) }) },
  ] };

  // 12 Surface areas and volumes: 3 cones fill a cylinder
  const cyl = (lvl) => { const top = 50, bot = 170, h = (bot - top) * lvl; return R(210, bot - h, 80, h, { f: 'rgba(59,111,224,.45)' }) + (lvl > .01 ? `<ellipse cx="250" cy="${(bot - h).toFixed(1)}" rx="40" ry="9" fill="rgba(59,111,224,.6)"/>` : '') + `<ellipse cx="250" cy="${bot}" rx="40" ry="9" fill="none" stroke="${INK}" stroke-width="2"/>` + L(210, top, 210, bot) + L(290, top, 290, bot) + `<ellipse cx="250" cy="${top}" rx="40" ry="9" fill="none" stroke="${INK}" stroke-width="2"/>` };
  const cone = (lvl, x = 90, tilt = 0) => { const y = lerp(170, 60, lvl), w = 40 * (170 - y) / 110; return G((lvl > .01 ? P(`M${x} 170L${x - w} ${y}L${x + w} ${y}Z`, { f: 'rgba(59,111,224,.45)', c: 'none' }) : '') + P(`M${x - 40} 60L${x} 170L${x + 40} 60`, { w: 2 }) + `<ellipse cx="${x}" cy="60" rx="40" ry="9" fill="none" stroke="${INK}" stroke-width="2"/>`, { tr: `rotate(${tilt} ${x} 115)` }) };
  A['surface-areas-and-volumes'] = { title: 'Why a cone is one third of a cylinder', steps: [
    { c: 'A cone and a cylinder with the same base and the same height. Fill the cone with water.', d: 2500, f: (t) => cone(ease(t)) + cyl(0) + T(90, 200, 'cone', { c: MU }) + T(250, 200, 'cylinder', { c: MU }) + T(170, 112, 'same r, same h', { sz: 11, c: MU }) },
    { c: 'Pour it into the cylinder, three times. Three full cones exactly fill the cylinder!', d: 6000, f: (t) => { const k = Math.min(2, Math.floor(t * 3)), u = t * 3 - k, pour = seg(u, .2, .8), refill = k < 3 ? seg(u, .85, 1) : 0, lvl = Math.min(1, (k + pour) / 3);
      return cone(u < .85 ? 1 - pour : refill, 110, -40 * Math.sin(Math.min(1, u * 1.2) * Math.PI)) + cyl(lvl) + T(250, 200, `${Math.min(3, k + (pour > .99 ? 1 : 0))} of 3 cones`, { c: BL }) + (pour > 0 && pour < 1 ? L(170, 80, 220, 175 - 120 * lvl, { c: BL, w: 4, op: .6 }) : '') } },
    { c: 'So: cylinder = πr²h, cone = ⅓ πr²h. In the same way, a hemisphere holds ⅔ of its cylinder.', d: 3000, f: (t) => cone(0) + cyl(1) + T(250, 115, 'πr²h', { c: '#fff', sz: 15, op: seg(t, 0, .4) }) + T(90, 200, 'cone = ⅓ πr²h', { c: OR, sz: 13, op: seg(t, .3, .7) }) + T(250, 200, 'cylinder = πr²h', { c: BL, sz: 13, op: seg(t, 0, .4) }) },
  ] };

  // 13 Statistics: mean as balance point
  const sdata = [2, 3, 3, 5, 7, 10], sx = (v) => 40 + 27 * v;
  const seesaw = (fx, ang, op = 1) => { const blocks = {}; let s = ''; const rr = ang * Math.PI / 180, py0 = 150, rot = (x, y) => [fx + (x - fx) * Math.cos(rr) - (y - py0) * Math.sin(rr), py0 + (x - fx) * Math.sin(rr) + (y - py0) * Math.cos(rr)];
    s += G(L(sx(0) - 10, py0, sx(10) + 10, py0, { w: 4 }) + [0, 2, 4, 6, 8, 10].map((v) => T(sx(v), py0 + 18, v, { sz: 10, c: MU })).join('') + sdata.map((v) => { const k = blocks[v] = (blocks[v] || 0) + 1; return R(sx(v) - 10, py0 - 2 - 20 * k, 20, 18, { f: BL, rx: 3 }) }).join(''), { tr: `rotate(${ang.toFixed(2)} ${fx} ${py0})` });
    return s + P(`M${fx} ${py0 + 2}L${fx - 14} ${py0 + 30}L${fx + 14} ${py0 + 30}Z`, { f: OR, c: OR }) + L(20, py0 + 30, 340, py0 + 30, { c: MU }) };
  A['statistics'] = { title: 'Mean, median and mode', steps: [
    { c: 'Data: 2, 3, 3, 5, 7, 10. Place each value as a block on a number line (a seesaw).', d: 3000, f: (t) => seesaw(180, 0) + R(0, 0, 360, 150 - 120 * ease(t), { f: '#fffdf7' }) },
    { c: 'Move the support until the seesaw balances. It balances at 5, the mean: (2+3+3+5+7+10) ÷ 6 = 30 ÷ 6 = 5.', d: 4500, f: (t) => { const fx = lerp(sx(1), sx(5), ease(t)), m = (fx - 40) / 27, torque = sdata.reduce((a, v) => a + v - m, 0); return seesaw(fx, Math.max(-12, Math.min(12, torque * 1.6))) + T(180, 30, `support at ${f1(m)}`, { c: OR, sz: 14 }) + T(180, 55, t > .97 ? 'balanced! mean = 5' : 'tipping…', { c: t > .97 ? GR : RD, sz: 13 }) } },
    { c: 'The median is the middle of the sorted list: (3 + 5) ÷ 2 = 4. The mode is the most common value: 3.', d: 3000, f: (t) => seesaw(sx(5), 0) + T(sx(3), 82, 'mode = 3', { c: PK, op: seg(t, 0, .4) }) + L(sx(4), 100, sx(4), 150, { c: GR, dash: '4 3', op: seg(t, .4, .7) }) + T(sx(4) + 4, 40, 'median = 4', { c: GR, op: seg(t, .5, .8), a: 'start' }) + T(sx(5), 196, 'mean = 5', { c: OR, sz: 12 }) },
  ] };

  // 14 Probability: rolling a die
  const r = rng(7), rolls = Array.from({ length: 600 }, () => 1 + Math.floor(r() * 6));
  const dieFace = (v, x, y) => { const pts = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], 6: [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]] }[v];
    return R(x - 28, y - 28, 56, 56, { rx: 10, f: '#fff', c: INK, w: 2.5 }) + pts.map(([a, b]) => C(x + a * 14, y + b * 14, 5, { f: INK })).join('') };
  const hist = (n, o = {}) => { const c = [0, 0, 0, 0, 0, 0]; for (let i = 0; i < n; i++) c[rolls[i] - 1]++; const sc = o.frac ? 600 : 6;
    let s = c.map((k, i) => { const h = o.frac ? (n ? k / n : 0) * sc : k * sc; return R(115 + i * 38, 190 - h, 28, h, { f: o.even && i % 2 === 1 ? PK : BL, rx: 3 }) + T(129 + i * 38, 206, i + 1, { sz: 12, c: MU }) + T(129 + i * 38, 184 - h, o.frac ? (n ? f1(k / n, 2) : '') : k, { sz: 10 }) }).join('');
    if (o.frac) s += L(108, 190 - 100, 340, 190 - 100, { c: OR, dash: '5 4' }) + T(104, 94, '1/6', { c: OR, a: 'end', sz: 12 });
    return s + L(108, 190, 340, 190, { c: MU }) };
  A['probability'] = { title: 'Probability with a die', steps: [
    { c: 'Roll a die again and again and count how often each face comes up.', d: 5000, f: (t) => { const n = Math.floor(lerp(1, 60, t)); return dieFace(rolls[n - 1], 50, 90) + T(50, 150, `roll ${n}`, { c: MU }) + hist(n) } },
    { c: 'With many rolls, each face turns up close to 1/6 of the time. So P(any one face) = 1/6.', d: 5000, f: (t) => { const n = Math.floor(lerp(60, 600, ease(t))); return dieFace(rolls[n - 1], 50, 90) + T(50, 150, `${n} rolls`, { c: MU }) + hist(n, { frac: true }) } },
    { c: 'Probability = favourable outcomes ÷ total outcomes. P(even) = 3 favourable (2, 4, 6) ÷ 6 = 1/2.', d: 3000, f: (t) => dieFace(4, 50, 90) + hist(600, { frac: true, even: t > .2 }) + T(50, 160, 'P(even)', { c: PK, op: seg(t, .3, .6) }) + T(50, 182, '= 3/6 = 1/2', { c: PK, op: seg(t, .5, .8), sz: 14 }) },
  ] };
})();
