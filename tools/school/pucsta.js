/* II PUC Statistics: one step-by-step animation per chapter (uses PA helpers) */
(function () {
  const { T, L, C, P, R, ease, seg, lerp, BL, OR, GR, PK, PU, TE, MU } = AN; const A = window.ANIMS = window.ANIMS || {};
  const F = (items, o) => (t) => PA.flow(t, items, o);
  const sx = (x) => 50 + x * 28, sy = (y) => 196 - y * 17.5;
  const axes = (xl, yl) => L(50, 196, 340, 196, { c: MU }) + L(50, 196, 50, 14, { c: MU }) + T(330, 214, xl, { sz: 11, c: MU }) + T(30, 20, yl, { sz: 11, c: MU });
  A['vital-statistics'] = { title: 'Reading a life table', steps: [
    { c: 'Start with 1,000 babies (l₀). Each year some die (dₓ) and the rest survive to the next age.', d: 6000, f: (t) => PA.table(t, ['Age x', 'lₓ', 'dₓ', 'qₓ'], [['0', '1,000', '40', '0.040'], ['1', '960', '10', '0.010'], ['2', '950', '5', '0.005']], { cw: [70, 90, 80, 90] }) },
    { c: 'Lₓ = average alive during the year = (lₓ + lₓ₊₁)/2. Tₓ adds Lₓ from age x to the end. eₓ = Tₓ/lₓ.', d: 6000, f: (t) => PA.calc(t, ['L₀ = (1,000 + 960) ÷ 2 = 980', 'Tₓ = Lₓ + Lₓ₊₁ + …', 'eₓ = Tₓ ÷ lₓ (years left to live)']) }] };
  A['index-numbers'] = { title: 'Laspeyres, Paasche and Fisher', steps: [
    { c: 'Laspeyres weights with base-year quantities: Σp₁q₀ ÷ Σp₀q₀ × 100.', d: 4500, f: (t) => PA.calc(t, ['Σp₁q₀ = 242, Σp₀q₀ = 200', 'Laspeyres = 121']) },
    { c: 'Paasche weights with current-year quantities: Σp₁q₁ ÷ Σp₀q₁ × 100.', d: 4500, f: (t) => PA.calc(t, ['Σp₁q₁ = 250, Σp₀q₁ = 250', 'Paasche = 100']) },
    { c: 'Fisher is their geometric mean: √(121 × 100) = 110, and it passes both reversal tests.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Laspeyres', p: [[121, BL, '121']] }, { l: 'Paasche', p: [[100, OR, '100']] }, { l: 'Fisher', p: [[110, GR, '110']] }], 130, { y0: 30 }) }] };
  A['time-series-analysis'] = { title: 'Fitting a trend line', steps: [
    { c: 'Sales for five years: 10, 12, 15, 17, 21.', d: 4500, f: (t) => axes('Year', 'Sales') + [10, 12, 15, 17, 21].map((v, i) => seg(t, i / 5, (i + 1) / 5) > 0 ? C(sx(1 + i * 2), sy(v / 2.5), 5, { f: BL }) + T(sx(1 + i * 2), 214, 2021 + i, { sz: 10, c: MU }) : '').join('') },
    { c: 'Least squares gives y = 15 + 2.7x (x = year − 2023).', d: 5000, f: (t) => axes('Year', 'Sales') + [10, 12, 15, 17, 21].map((v, i) => C(sx(1 + i * 2), sy(v / 2.5), 5, { f: BL })).join('') + L(sx(1), sy(9.6 / 2.5), lerp(sx(1), sx(9), ease(t)), lerp(sy(9.6 / 2.5), sy(20.4 / 2.5), ease(t)), { c: OR, w: 2.5 }) },
    { c: 'Extend the line to forecast 2026: y = 15 + 2.7 × 3 = 23.1.', d: 4500, f: (t) => PA.calc(t, ['x for 2026 = 3', 'y = 15 + 2.7 × 3', 'Forecast = 23.1']) }] };
  A['interpolation-and-extrapolation'] = { title: 'Filling a gap with differences', steps: [
    { c: 'Values 10, 14, ?, 30 at equal steps. Three known values, so assume Δ³y₀ = 0.', d: 5000, f: (t) => PA.table(t, ['x', '2020', '2021', '2022', '2023'], [['y', '10', '14', '?', '30']], { cw: [50, 70, 70, 70, 70] }) },
    { c: 'y₃ − 3y₂ + 3y₁ − y₀ = 0 → 30 − 3y₂ + 42 − 10 = 0 → y₂ ≈ 20.67.', d: 5500, f: (t) => PA.calc(t, ['y₃ − 3y₂ + 3y₁ − y₀ = 0', '30 − 3y₂ + 42 − 10 = 0', 'y₂ = 62 ÷ 3 ≈ 20.67']) }] };
  A['theoretical-distributions'] = { title: 'Binomial: n = 4, p = 0.5', steps: [
    { c: 'Probabilities of 0 to 4 successes: 1/16, 4/16, 6/16, 4/16, 1/16.', d: 5500, f: (t) => axes('x', 'P') + [1, 4, 6, 4, 1].map((v, i) => { const k = ease(seg(t, i / 5, (i + 1) / 5)); return R(sx(1 + i * 2) - 14, sy(v * 1.4 * k), 28, 196 - sy(v * 1.4 * k), { f: BL, rx: 3 }) + T(sx(1 + i * 2), 214, i, { sz: 11, c: MU }) + (k > .9 ? T(sx(1 + i * 2), sy(v * 1.4) - 6, v + '/16', { sz: 10 }) : '') }).join('') },
    { c: 'Mean = np = 2 and variance = npq = 1. As n grows, the shape approaches the normal curve.', d: 5000, f: (t) => PA.calc(t, ['Mean = np = 4 × 0.5 = 2', 'Variance = npq = 1', 'Symmetric because p = 0.5']) }] };
  A['statistical-inference'] = { title: 'A two-tailed Z test', steps: [
    { c: 'H₀: μ = 50. Sample of 100 gives x̄ = 52; σ = 10, so SE = 1.', d: 4500, f: (t) => PA.calc(t, ['SE = σ ÷ √n = 10 ÷ 10 = 1', 'Z = (52 − 50) ÷ 1 = 2']) },
    { c: 'At 5% (two-tailed) the critical value is 1.96. Z = 2 lies in the critical region: reject H₀.', d: 5500, f: (t) => { let s = axes('Z', ''); let d = ''; for (let i = 0; i <= 60; i++) { const z = -3 + i * .1; d += (i ? 'L' : 'M') + (195 + z * 45).toFixed(1) + ' ' + (190 - 150 * Math.exp(-z * z / 2)).toFixed(1); } s += P(d, { c: BL, w: 2.5 }) + R(195 + 1.96 * 45, 40, 340 - (195 + 1.96 * 45), 150, { f: '#e03131', op: .15 }) + R(50, 40, 195 - 1.96 * 45 - 50, 150, { f: '#e03131', op: .15 }); if (t > .5) s += L(195 + 2 * 45, 40, 195 + 2 * 45, 190, { c: GR, w: 2.5 }) + T(195 + 2 * 45, 34, 'Z = 2', { c: GR, sz: 12 }); return s + T(195 + 1.96 * 45, 206, '1.96', { sz: 10, c: '#e03131' }) + T(195 - 1.96 * 45, 206, '−1.96', { sz: 10, c: '#e03131' }); } }] };
  A['statistical-quality-control'] = { title: 'A c chart in action', steps: [
    { c: 'c̄ = 4 defects per piece. Limits: UCL = 4 + 3√4 = 10, LCL = 0.', d: 5000, f: (t) => axes('Sample', 'Defects') + L(50, sy(4 * .7), 340, sy(4 * .7), { c: GR, w: 2 }) + L(50, sy(10 * .7), 340, sy(10 * .7), { c: '#e03131', w: 2, dash: '6 4' }) + T(330, sy(10 * .7) - 6, 'UCL 10', { sz: 11, c: '#e03131', a: 'end' }) + T(330, sy(4 * .7) - 6, 'CL 4', { sz: 11, c: GR, a: 'end' }) },
    { c: 'Plot each sample. A point above UCL (sample 7) signals an assignable cause: investigate.', d: 6000, f: (t) => axes('Sample', 'Defects') + L(50, sy(2.8), 340, sy(2.8), { c: GR }) + L(50, sy(7), 340, sy(7), { c: '#e03131', dash: '6 4' }) + [3, 5, 4, 2, 6, 4, 12, 3, 5].map((v, i) => seg(t, i / 9, (i + 1) / 9) > 0 ? C(sx(.5 + i), sy(v * .7), 5, { f: v > 10 ? '#e03131' : BL }) : '').join('') }] };
  A['operations-research'] = { title: 'LPP by the corner-point method', steps: [
    { c: 'Constraints x + y ≤ 4, x ≤ 2, y ≤ 3 with x, y ≥ 0 make a feasible region (shaded).', d: 5000, f: (t) => axes('x', 'y') + P(`M${sx(0)} ${sy(0)}L${sx(2 * 1.6)} ${sy(0)}L${sx(2 * 1.6)} ${sy(2 * 1.6)}L${sx(1 * 1.6)} ${sy(3 * 1.6)}L${sx(0)} ${sy(3 * 1.6)}Z`, { f: '#d3f9d8', c: GR, op: ease(t) }) },
    { c: 'Evaluate Z = 3x + 2y at each corner: 0, 6, 10, 9, 6. The maximum Z = 10 is at (2, 2).', d: 6000, f: (t) => PA.table(t, ['Corner', 'Z = 3x + 2y'], [['(0, 0)', '0'], ['(2, 0)', '6'], ['(2, 2)', '10'], ['(1, 3)', '9'], ['(0, 3)', '6']], { cw: [150, 150], hl: 2 }) }] };
})();
