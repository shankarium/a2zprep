/* II PUC Economics: one step-by-step animation per chapter (uses PA helpers) */
(function () {
  const { T, L, C, P, Ar, ease, seg, lerp, BL, OR, GR, PK, PU, TE, MU, INK } = AN; const A = window.ANIMS = window.ANIMS || {};
  const F = (items, o) => (t) => PA.flow(t, items, o);
  // simple graph box 0..10 × 0..10 → screen
  const sx = (x) => 50 + x * 28, sy = (y) => 196 - y * 17.5;
  const axes = (xl, yl) => L(50, 196, 340, 196, { c: MU }) + L(50, 196, 50, 14, { c: MU }) + T(330, 214, xl, { sz: 11, c: MU }) + T(28, 20, yl, { sz: 11, c: MU });
  const line = (x1, y1, x2, y2, c, t = 1, lab) => { const x = lerp(x1, x2, t), y = lerp(y1, y2, t); return L(sx(x1), sy(y1), sx(x), sy(y), { c, w: 2.5 }) + (lab && t > .95 ? T(sx(x2) + 4, sy(y2) - 6, lab, { c, sz: 12, a: 'start' }) : ''); };
  const dot = (x, y, lab, c = PK) => C(sx(x), sy(y), 5, { f: c }) + T(sx(x) + 8, sy(y) - 8, lab, { c, sz: 12, a: 'start' }) + L(sx(x), sy(y), sx(x), 196, { c, dash: '4 4', w: 1 }) + L(sx(x), sy(y), 50, sy(y), { c, dash: '4 4', w: 1 });
  const ppc = (r, c, t) => { let d = ''; const n = Math.max(1, Math.round(40 * t)); for (let i = 0; i <= n; i++) { const a = i / 40 * Math.PI / 2; d += (i ? 'L' : 'M') + sx(r * Math.sin(a)).toFixed(1) + ' ' + sy(r * Math.cos(a)).toFixed(1); } return P(d, { c, w: 2.5 }); };
  A['microeconomics-introduction'] = { title: 'Production possibility curve', steps: [
    { c: 'With all resources fully used, the economy can produce any point on the curve.', d: 4500, f: (t) => axes('Good X', 'Good Y') + ppc(8, BL, ease(t)) },
    { c: 'Point A on the curve is efficient; point B inside means idle resources.', d: 4500, f: (t) => axes('Good X', 'Good Y') + ppc(8, BL, 1) + (t > .2 ? dot(4.8, 6.4, 'A') : '') + (t > .6 ? dot(3, 3.5, 'B', OR) : '') },
    { c: 'New technology or more resources shift the whole curve outward: growth.', d: 4500, f: (t) => axes('Good X', 'Good Y') + ppc(8, BL, 1) + ppc(lerp(8, 9.6, ease(t)), GR, 1) }] };
  A['theory-of-consumer-behaviour'] = { title: 'Budget line', steps: [
    { c: 'Income ₹120, X costs ₹10, Y costs ₹20. All on X: 12 units. All on Y: 6 units.', d: 5000, f: (t) => axes('X', 'Y') + line(0, 4.5, 7.5, 0, BL, ease(t), '10x + 20y = 120') },
    { c: 'If income rises, the line shifts out parallel.', d: 4500, f: (t) => { const k = ease(t); return axes('X', 'Y') + line(0, 4.5, 7.5, 0, BL, 1) + line(0, lerp(4.5, 6, k), lerp(7.5, 10, k), 0, GR, 1) } },
    { c: 'If only the price of Y falls, the line rotates outward on the Y-axis.', d: 4500, f: (t) => axes('X', 'Y') + line(0, 4.5, 7.5, 0, BL, 1) + line(0, lerp(4.5, 7, ease(t)), 7.5, 0, OR, 1) }] };
  A['production-and-costs'] = { title: 'Why marginal cost cuts average cost at its minimum', steps: [
    { c: 'If the next unit costs less than the average, the average falls.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Average cost', p: [[80, BL, '₹80']] }, { l: 'Next unit (MC)', p: [[60, GR, '₹60']] }, { l: 'New average', p: [[78, BL, 'falls']] }], 100, { y0: 30 }) },
    { c: 'If the next unit costs more than the average, the average rises.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Average cost', p: [[60, BL, '₹60']] }, { l: 'Next unit (MC)', p: [[90, OR, '₹90']] }, { l: 'New average', p: [[63, BL, 'rises']] }], 100, { y0: 30 }) },
    { c: 'So average cost is lowest exactly where MC = AC.', d: 4000, f: (t) => PA.calc(t, ['MC < AC → AC falls', 'MC > AC → AC rises', 'MC = AC at the minimum of AC']) }] };
  A['theory-of-the-firm-under-perfect-competition'] = { title: 'Choosing output: price = MC', steps: [
    { c: 'The firm takes the market price ₹20 as given: a horizontal AR = MR line.', d: 4500, f: (t) => axes('Output', '₹') + line(0, 5, 8.6, 5, BL, ease(t), 'p = ₹20') },
    { c: 'Rising marginal cost meets the price line at q = 8: the profit-maximising output.', d: 5000, f: (t) => axes('Output', '₹') + line(0, 5, 8.6, 5, BL, 1, 'p = MR') + line(2, 1, 9.6, 6.07, OR, ease(t), 'MC') + (t > .9 ? dot(8, 5, 'q = 8') : '') },
    { c: 'Profit = (p − AC) × q = (20 − 16) × 8 = ₹32.', d: 4500, f: (t) => PA.calc(t, ['TR = 20 × 8 = ₹160', 'TC = 16 × 8 = ₹128', 'Profit = ₹32']) }] };
  A['market-equilibrium'] = { title: 'Demand meets supply', steps: [
    { c: 'Demand slopes down, supply slopes up.', d: 4500, f: (t) => axes('Quantity', 'Price') + line(1, 9, 9, 1, BL, ease(t), 'D') + line(1, 1, 9, 9, OR, ease(t), 'S') },
    { c: 'They cross at E: equilibrium price and quantity.', d: 4000, f: (t) => axes('Quantity', 'Price') + line(1, 9, 9, 1, BL, 1, 'D') + line(1, 1, 9, 9, OR, 1, 'S') + (t > .3 ? dot(5, 5, 'E') : '') },
    { c: 'Demand rises (D shifts right): both price and quantity rise to E′.', d: 5000, f: (t) => { const k = ease(t); return axes('Quantity', 'Price') + line(1, 9, 9, 1, '#adb5bd', 1) + line(1 + 2 * k, 9, 9 + 1 * k > 10 ? 10 : 9 + k, 1 + k, BL, 1, "D'") + line(1, 1, 9, 9, OR, 1, 'S') + (t > .9 ? dot(6, 6, "E'", GR) : '') } }] };
  A['macroeconomics-introduction'] = { title: 'The circular flow of income', steps: [
    { c: 'Households supply land, labour, capital and enterprise to firms.', d: 4500, f: F(['Households', 'factor|services', 'Firms']) },
    { c: 'Firms pay rent, wages, interest and profit: households\' income.', d: 4500, f: F(['Firms', 'rent, wages,|interest, profit', 'Households']) },
    { c: 'Households spend that income on firms\' goods, and the flow goes round again.', d: 4500, f: F(['Households', 'spending', 'Firms', 'goods and|services', 'Households'], { per: 3 }) }] };
  A['national-income-accounting'] = { title: 'From GDP to national income', steps: [
    { c: 'Start: GDP at market price ₹1,000 crore.', d: 3500, f: (t) => PA.bars(t, [{ l: 'GDPmp', p: [[1000, BL, '1,000']] }], 1040, { y0: 60 }) },
    { c: 'Subtract depreciation (80), add net factor income from abroad (20), subtract net indirect taxes (100).', d: 6000, f: (t) => PA.bars(t, [{ l: 'GDPmp', p: [[1000, BL, '1,000']] }, { l: '− depreciation', p: [[920, BL, '920']] }, { l: '+ NFIA', p: [[940, BL, '940']] }, { l: '− net ind. taxes', p: [[840, GR, '840']] }], 1040, { y0: 20, gap: 14 }) },
    { c: 'National income (NNP at factor cost) = ₹840 crore.', d: 4000, f: (t) => PA.calc(t, ['1,000 − 80 + 20 − 100', 'National income = ₹840 crore']) }] };
  A['money-and-banking'] = { title: 'How banks create credit', steps: [
    { c: 'A ₹1,000 deposit; the bank keeps 20% (₹200) and lends ₹800, which is deposited again.', d: 5500, f: (t) => PA.table(t, ['Round', 'Deposit', 'Reserve 20%', 'Loan'], [['1', '1,000', '200', '800'], ['2', '800', '160', '640'], ['3', '640', '128', '512'], ['…', '…', '…', '…']], { cw: [60, 90, 90, 90] }) },
    { c: 'Adding all rounds: total deposits = 1,000 × 1/0.2 = ₹5,000. Money multiplier = 5.', d: 5000, f: (t) => PA.calc(t, ['Money multiplier = 1 ÷ 0.2 = 5', 'Total deposits = 1,000 × 5', '= ₹5,000 (credit created ₹4,000)']) }] };
  A['determination-of-income-and-employment'] = { title: 'The multiplier at work', steps: [
    { c: 'Investment rises by ₹100 crore. MPC = 0.8, so each round 80% is spent again.', d: 5500, f: (t) => PA.bars(t, [{ l: 'Round 1', p: [[100, BL, '100']] }, { l: 'Round 2', p: [[80, BL, '80']] }, { l: 'Round 3', p: [[64, BL, '64']] }, { l: 'Round 4', p: [[51.2, BL, '51']] }], 100, { y0: 24, gap: 14 }) },
    { c: 'The total rise in income = 100 × 1/(1 − 0.8) = ₹500 crore.', d: 4500, f: (t) => PA.calc(t, ['k = 1 ÷ (1 − MPC) = 1 ÷ 0.2 = 5', 'ΔY = 5 × ΔI = 5 × 100', 'ΔY = ₹500 crore']) }] };
  A['government-budget-and-the-economy'] = { title: 'Three deficits', steps: [
    { c: 'Revenue expenditure ₹950 cr vs revenue receipts ₹800 cr: revenue deficit ₹150 cr.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Rev. receipts', p: [[800, GR, '800']] }, { l: 'Rev. expenditure', p: [[950, OR, '950']] }], 1200, { y0: 50 }) },
    { c: 'Total expenditure ₹1,200 cr vs receipts other than borrowing ₹900 cr: fiscal deficit (borrowing) ₹300 cr.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Non-debt receipts', p: [[900, GR, '900']] }, { l: 'Total expenditure', p: [[1200, OR, '1,200']] }], 1200, { y0: 50 }) },
    { c: 'Take out interest (₹120 cr): primary deficit ₹180 cr.', d: 4500, f: (t) => PA.calc(t, ['RD = 950 − 800 = 150', 'FD = 1,200 − 900 = 300', 'PD = 300 − 120 = 180']) }] };
  A['open-economy-macroeconomics'] = { title: 'When the rupee depreciates', steps: [
    { c: 'Exchange rate moves from ₹75 to ₹80 per dollar: the rupee has depreciated.', d: 4500, f: (t) => PA.bars(t, [{ l: '₹ per $ before', p: [[75, BL, '₹75']] }, { l: '₹ per $ after', p: [[80, OR, '₹80']] }], 90, { y0: 50 }) },
    { c: 'A $100 import now costs ₹8,000 instead of ₹7,500; a $100 export earns ₹8,000.', d: 5000, f: (t) => PA.table(t, ['', 'Before', 'After'], [['$100 import costs', '₹7,500', '₹8,000'], ['$100 export earns', '₹7,500', '₹8,000']], { cw: [150, 90, 90] }) },
    { c: 'Imports get dearer and exports more competitive; the final effect depends on elasticities.', d: 4500, f: F(['Rupee|depreciates', 'Imports|dearer', 'Exports|cheaper abroad']) }] };
})();
