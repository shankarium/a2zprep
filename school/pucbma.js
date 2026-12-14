/* II PUC Basic Mathematics: step-by-step animations for key chapters (uses PA helpers) */
(function () {
  const { T, L, C, P, R, ease, seg, lerp, BL, OR, GR, PK, PU, TE, MU } = AN; const A = window.ANIMS = window.ANIMS || {};
  const sx = (x) => 50 + x * 40, sy = (y) => 196 - y * 25;
  const axes = () => L(50, 196, 340, 196, { c: MU }) + L(50, 196, 50, 14, { c: MU }) + T(334, 212, 'x', { sz: 11, c: MU }) + T(40, 20, 'y', { sz: 11, c: MU })
    + [1, 2, 3, 4, 5, 6].map((v) => T(sx(v), 210, v, { sz: 9, c: MU }) + T(40, sy(v) + 4, v, { sz: 9, c: MU })).join('');
  const line = (x1, y1, x2, y2, c, k) => L(sx(x1), sy(y1), lerp(sx(x1), sx(x2), k), lerp(sy(y1), sy(y2), k), { c, w: 2.5 });
  const cons = (k1, k2, k3) => line(0, 6, 6.6, -0.6, BL, k1) + (k1 > .9 ? T(sx(5.6), sy(1.4), 'x + y = 6', { sz: 11, c: BL }) : '')
    + line(0, 5, 6.8, 5, OR, k2) + (k2 > .9 ? T(sx(5.8), sy(5.3), 'y = 5', { sz: 11, c: OR }) : '')
    + line(4, 0, 4, 6.8, GR, k3) + (k3 > .9 ? T(sx(4.7), sy(6.5), 'x = 4', { sz: 11, c: GR }) : '');
  const poly = (op) => P(`M${sx(0)} ${sy(0)}L${sx(4)} ${sy(0)}L${sx(4)} ${sy(2)}L${sx(1)} ${sy(5)}L${sx(0)} ${sy(5)}Z`, { f: GR, op });
  const corners = [[0, 0, 0], [4, 0, 20], [4, 2, 28], [1, 5, 25], [0, 5, 20]];
  A['linear-programming-problems'] = { title: 'Solving an LPP graphically', steps: [
    { c: 'Maximise Z = 5x + 4y. Draw each constraint as a line: x + y = 6, y = 5 and x = 4.', d: 6000, f: (t) => axes() + cons(seg(t, 0, .33), seg(t, .33, .66), seg(t, .66, 1)) },
    { c: 'Shade the side every constraint allows (with x, y ≥ 0). That is the feasible region.', d: 4500, f: (t) => axes() + poly(.3 * ease(t)) + cons(1, 1, 1) },
    { c: 'The best value is always at a corner. Mark the five corners.', d: 5000, f: (t) => axes() + poly(.3) + cons(1, 1, 1) + corners.map(([x, y], i) => seg(t, i / 5, (i + 1) / 5) > 0 ? C(sx(x), sy(y), 5, { f: PK }) : '').join('') },
    { c: 'Work out Z at each corner. Z is largest, 28, at (4, 2): make 4 of x and 2 of y.', d: 6500, f: (t) => axes() + poly(.3) + cons(1, 1, 1) + corners.map(([x, y, z], i) => { const k = seg(t, i / 5, (i + 1) / 5); return C(sx(x), sy(y), z === 28 ? 7 : 5, { f: z === 28 && t > .95 ? OR : PK }) + (k > 0 ? T(sx(x) + (x === 0 ? 26 : 22), sy(y) + (x === 0 && y === 5 ? 18 : -8), 'Z=' + z, { sz: 11, c: z === 28 ? OR : PU, op: k }) : ''); }).join('') }] };

  const LX = (n) => 95 + Math.log2(n) * 75, LY = (h) => 196 - h * 1.7;
  const lc = [[1, 100], [2, 80], [4, 64], [8, 51.2]];
  A['learning-curve'] = { title: 'How an 80% learning curve works', steps: [
    { c: 'The first unit takes 100 hours. Each time total output doubles, the average time per unit becomes 80% of what it was.', d: 6500, f: (t) => L(50, 196, 340, 196, { c: MU }) + L(50, 196, 50, 14, { c: MU }) + T(300, 20, 'x-axis: units made', { sz: 10, c: MU }) + T(300, 34, 'bars: average hours', { sz: 10, c: MU })
      + lc.map(([n, h], i) => { const k = seg(t, i / 4, (i + 1) / 4); if (k <= 0) return ''; return R(LX(n) - 18, LY(h * k), 36, 196 - LY(h * k), { f: i ? BL : PU, rx: 3 }) + T(LX(n), 210, n, { sz: 11, c: MU }) + (k > .9 ? T(LX(n), LY(h) - 6, h + ' h', { sz: 11 }) : ''); }).join('') },
    { c: 'Total time = average × units. 4 units take 64 × 4 = 256 hours, not 400.', d: 6000, f: (t) => PA.table(t, ['Units', 'Average', 'Total'], [['1', '100 h', '100 h'], ['2', '80 h', '160 h'], ['4', '64 h', '256 h'], ['8', '51.2 h', '409.6 h']], { cw: [90, 110, 110] }) },
    { c: 'As a formula: y = a xᵇ with b = log 0.8 ÷ log 2 ≈ −0.322.', d: 5000, f: (t) => PA.calc(t, ['y = 100 × 4^(−0.322)', '= 100 × 0.64 = 64 hours', 'Units 3 and 4 alone: 256 − 160 = 96 h']) }] };

  A['bill-discounting'] = { title: 'Discounting a bill at the bank', steps: [
    { c: 'A bill of ₹24,000 is drawn. Its legal due date = date of drawing + period + 3 days of grace.', d: 5500, f: (t) => PA.flow(t, ['Date drawn', '+ Period', '+ 3 days|of grace', 'Legal|due date']) },
    { c: 'The holder needs cash 73 days early, so the bank pays now and deducts interest on the face value: banker\'s discount.', d: 6000, f: (t) => PA.bars(t, [{ l: 'Face value', p: [[24000, BL, '₹24,000']] }, { l: 'Proceeds', p: [[23520, GR, '₹23,520'], [480, OR, '']] }], 24000) },
    { c: 'BD = 24,000 × 10% × 73/365 = ₹480. True discount is on the present value, so it is a little less.', d: 6500, f: (t) => PA.calc(t, ['BD = 24,000 × 0.10 × 0.2 = ₹480', 'TD = 24,000 × 0.02 ÷ 1.02 = ₹470.59', 'Banker\'s gain = 480 − 470.59 = ₹9.41']) }] };
})();
