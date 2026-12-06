(() => {
const { rnd, shuf, pickOne, near, nopts, ICO, EI, eq, bank, clock, tm, fbar, bars, fmt } = KH;
const uniq = (ans, cands, f = x => x) => { const s = [ans]; for (const c of cands) if (!s.includes(c) && s.length < 3) s.push(c); return shuf(s).map(v => ({ v, h: f(v) })) };
const F = v => fmt(v);
const SYM = bank([
 [['How many lines of symmetry does a square have?', '4', ['2', '1'], 'A square folds evenly along 2 lines through the middle of its sides and 2 corner-to-corner lines.', '🟥'],
  ['Which letter has a standing (vertical) line of symmetry?', 'A', ['F', 'R'], 'Fold A down the middle and both halves match.'],
  ['Which letter has a sleeping (horizontal) line of symmetry?', 'B', ['A', 'N'], 'The top and bottom halves of B match when folded across the middle.'],
  ['How many lines of symmetry does a rectangle (not a square) have?', '2', ['4', '0'], 'A rectangle folds evenly only across the middle, one way and the other way.'],
  ['Which shape looks the same after a half turn?', 'rectangle', ['triangle', 'letter F'], 'Turn a rectangle halfway round and it fits its own outline again.'],
  ['Does the letter Z have a line of symmetry?', 'no', ['yes, standing', 'yes, sleeping'], 'Z has no fold line where both halves match, but it looks the same after a half turn.']],
 [['How many lines of symmetry does an equilateral triangle have?', '3', ['1', '0'], 'Each line goes from a corner to the middle of the opposite side.', '🔺'],
  ['How many lines of symmetry does a circle have?', 'many', ['1', '4'], 'Any line through the centre of a circle is a line of symmetry.'],
  ['Which letter has both a standing and a sleeping line of symmetry?', 'H', ['A', 'E'], 'H matches when folded left-right and when folded top-bottom.'],
  ['Which word has a standing line of symmetry through its middle?', 'TOT', ['TAN', 'CAT'], 'T, O and T are each symmetric, and the word reads the same from both ends.'],
  ['A butterfly picture usually has how many lines of symmetry?', '1', ['2', '0'], 'Its left wing mirrors its right wing along one line down the body.', '🦋'],
  ['Which number looks the same after a half turn?', '69', ['16', '47'], 'Turn 69 upside down and it reads 69 again.']],
 [['A rangoli is made of 8 equal petals around a dot. How many lines of symmetry can it have?', '8', ['2', '4'], 'With 8 equal petals, each petal line and the line between petals can be a fold line: 8 in all.'],
  ['How many lines of symmetry does a regular hexagon have?', '6', ['3', '4'], '3 corner-to-corner lines and 3 side-to-side lines make 6.'],
  ['Which letter looks the same after a half turn?', 'S', ['E', 'A'], 'S turned upside down is still S.'],
  ['Which digit has a sleeping line of symmetry?', '8', ['7', '4'], 'The top loop and bottom loop of 8 match.'],
  ['A kite shape has how many lines of symmetry?', '1', ['2', '4'], 'Only the long line from the top point to the bottom point folds it evenly.', '🪁'],
  ['A regular pentagon has how many lines of symmetry?', '5', ['1', '10'], 'A regular shape has as many lines of symmetry as it has sides.']]]);
window.KIDS = { id: 'c4m', skills: {
 thousands: { name: 'Thousands around us', icon: EI('🏟️'), lv: ['Place value', 'Compare and order', 'Round off'], make(l) {
  const n = rnd(1000, 9999), d = String(n);
  if (l === 0) { const p = rnd(0, 3), nm = ['thousands', 'hundreds', 'tens', 'ones'][p]; return { q: `In ${F(n)}, which digit is in the ${nm} place?`, scene: eq(F(n)), opts: uniq(+d[p], [+d[(p + 1) % 4], +d[(p + 2) % 4], +d[(p + 3) % 4], (+d[p] + 1) % 10, (+d[p] + 2) % 10]), ans: +d[p] } }
  if (l === 1) { const ns = [n, n + pickOne([-1000, 1000, -100, 100, -10, 10, 90, -900])].filter(x => x >= 1000 && x <= 9999); if (ns.length < 2) ns.push(n + 1); const big = Math.random() < .5; return { q: `Which is ${big ? 'bigger' : 'smaller'}?`, wide: 1, opts: ns.map(v => ({ v, h: F(v) })), ans: big ? Math.max(...ns) : Math.min(...ns) } }
  const to = pickOne([10, 100, 1000]); const r = Math.round(n / to) * to; return { q: `Round ${F(n)} to the nearest ${to}.`, opts: uniq(r, [r + to, r - to, Math.floor(n / to) * to === r ? r + to : Math.floor(n / to) * to], F), ans: r } } },
 addsub: { name: 'Add and subtract', icon: EI('➕'), lv: ['Add 4-digit', 'Subtract 4-digit', 'Word sums'], make(l) {
  if (l === 0) { const a = rnd(1000, 6000), b = rnd(100, 3500); return { q: `${F(a)} + ${F(b)} = ?`, scene: eq(`${F(a)} + ${F(b)}`), opts: near(a + b, [10, 100, 1000, 1], 3, 0, F), ans: a + b } }
  if (l === 1) { const a = rnd(3000, 9999), b = rnd(500, a - 500); return { q: `${F(a)} − ${F(b)} = ?`, say: `${a} minus ${b}`, scene: eq(`${F(a)} − ${F(b)}`), opts: near(a - b, [10, 100, 1000, 1], 3, 0, F), ans: a - b } }
  const a = rnd(1200, 4800), b = rnd(300, 2500); return pickOne([
   { q: `A village has ${F(a)} people. ${F(b)} more come for the fair. How many now?`, opts: near(a + b, [100, 10, 1000], 3, 0, F), ans: a + b },
   { q: `A school had ${F(a + b)} books. It gave away ${F(b)}. How many are left?`, opts: near(a, [100, 10, 1000], 3, 0, F), ans: a }]) } },
 mult: { name: 'Equal groups (×)', icon: EI('✖️'), lv: ['× 10 and × 100', '2-digit × 1-digit', '2-digit × 2-digit'], make(l) {
  if (l === 0) { const a = rnd(2, 99), b = pickOne([10, 100]); return { q: `${a} × ${b} = ?`, scene: eq(`${a} × ${b}`), opts: uniq(a * b, [a * b * 10, a * b / 10 || a + b, a + b], F), ans: a * b } }
  const a = rnd(11, l === 1 ? 99 : 40), b = l === 1 ? rnd(2, 9) : rnd(11, 25); return { q: `${a} × ${b} = ?`, say: `${a} times ${b}`, scene: eq(`${a} × ${b}`), opts: near(a * b, [a, b, 10, 1], 3, 1, F), ans: a * b } } },
 div: { name: 'Sharing (÷)', icon: EI('➗'), lv: ['Division facts', '2-digit ÷ 1-digit', 'Remainders'], make(l) {
  if (l < 2) { const d = rnd(2, 9), q = l ? rnd(11, 30) : rnd(2, 10); return { q: `${d * q} ÷ ${d} = ?`, say: `${d * q} divided by ${d}`, scene: eq(`${d * q} ÷ ${d}`), opts: near(q, [1, 2, 10], 3, 1), ans: q } }
  const d = rnd(3, 9), q = rnd(3, 12), r = rnd(1, d - 1), n = d * q + r; return { q: `${n} sweets are shared among ${d} children. How many are left over?`, opts: nopts(r, 0, d), ans: r } } },
 fractions: { name: 'Fractions', icon: ICO('<rect x="6" y="18" width="48" height="24" fill="#fff" stroke="#2b2100" stroke-width="3"/><rect x="6" y="18" width="36" height="24" fill="#e0336b"/><path d="M18 18v24M30 18v24M42 18v24" stroke="#2b2100" stroke-width="2"/>'), lv: ['Name the fraction', 'Equal fractions', 'Fraction of a number'], make(l) {
  if (l === 0) { const n = rnd(3, 8), f = rnd(1, n - 1), a = `${f}/${n}`; return { q: 'What fraction is coloured?', scene: fbar(n, f), opts: uniq(a, [`${n - f}/${n}`, `${f}/${n - f}`, `${f + 1}/${n}`, `1/${n}`]), ans: a } }
  if (l === 1) { const [a, b] = pickOne([[1, 2], [1, 3], [2, 3], [1, 4], [3, 4]]), k = rnd(2, 4); const ans = `${a * k}/${b * k}`; return { q: `Which is equal to ${a}/${b}?`, opts: uniq(ans, [`${a + k}/${b + k}`, `${a * k}/${b}`, `${a}/${b * k}`]), ans } }
  const b = pickOne([2, 3, 4, 5, 10]), a = rnd(1, b - 1), n = b * rnd(2, 12); return { q: `What is ${a}/${b} of ${n}?`, opts: near(n / b * a, [n / b, 1, 2], 3, 1), ans: n / b * a } } },
 length: { name: 'Measuring length', icon: EI('📏'), lv: ['cm and mm', 'm and cm', 'km and m'], make(l) {
  const [big, small, k] = [['cm', 'mm', 10], ['m', 'cm', 100], ['km', 'm', 1000]][l]; const a = rnd(1, 9), b = rnd(1, k - 1), tot = a * k + b;
  return Math.random() < .5 ? { q: `${a} ${big} ${b} ${small} = how many ${small}?`, opts: uniq(tot, [a * 10 + b, a + b, a * k * 10 + b, tot + k], v => F(v) + ' ' + small), ans: tot }
   : { q: `${F(a * k)} ${small} = how many ${big}?`, opts: uniq(a, [a * 10, a * k / 10, a + 1], v => F(v) + ' ' + big), ans: a } } },
 weigh: { name: 'Weigh it, pour it', icon: EI('🧴'), lv: ['kg and g', 'L and mL', 'Add and compare'], make(l) {
  if (l < 2) { const [big, small] = l ? ['L', 'mL'] : ['kg', 'g']; const a = rnd(1, 9), b = rnd(1, 19) * 50; return { q: `${a} ${big} ${b} ${small} = how many ${small}?`, opts: uniq(a * 1000 + b, [a * 100 + b, a + b, a * 1000 + b * 10], v => F(v) + ' ' + small), ans: a * 1000 + b } }
  const x = rnd(2, 18) * 50, y = rnd(2, 18) * 50; if (Math.random() < .5) return { q: `A bag of ${x} g and a bag of ${y} g. Together?`, opts: uniq(x + y, [x + y + 100, Math.abs(x - y), x + y - 50], v => F(v) + ' g'), ans: x + y };
  const need = 1000 - x; return { q: `A bottle has ${x} mL. How much more to make 1 litre?`, opts: uniq(need, [need + 100, x, need - 50], v => F(v) + ' mL'), ans: need } } },
 clocks: { name: 'Clocks and calendar', icon: EI('📅'), lv: ['Read the clock', '24-hour time', 'Days and dates'], make(l) {
  if (l === 0) { const h = rnd(1, 12), m = rnd(1, 59); return { q: 'What time is it?', scene: clock(h, m), opts: uniq(tm(h, m), [tm(h % 12 + 1, m), tm(h, (m + 5) % 60), tm(h === 1 ? 12 : h - 1, m)]), ans: tm(h, m) } }
  if (l === 1) { const h = rnd(13, 23), m = pickOne([0, 15, 30, 45]); const p = `${h - 12}:${String(m).padStart(2, '0')} pm`; return { q: `${tm(h, m)} in 12-hour time is…`, opts: uniq(p, [`${h - 12}:${String(m).padStart(2, '0')} am`, `${h - 10}:${String(m).padStart(2, '0')} pm`, `${h % 10 || 10}:${String(m).padStart(2, '0')} pm`]), ans: p } }
  return pickOne([
   () => { const d = pickOne([['April', 30], ['June', 30], ['September', 30], ['November', 30], ['January', 31], ['March', 31], ['July', 31], ['August', 31], ['October', 31], ['December', 31], ['May', 31]]); return { q: `How many days are in ${d[0]}?`, opts: uniq(d[1], [d[1] === 30 ? 31 : 30, 28]), ans: d[1] } },
   () => { const w = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']; const i = rnd(0, 6), k = pickOne([7, 14, 8, 3]); return { q: `Today is ${w[i]}. What day will it be after ${k} days?`, opts: uniq(w[(i + k) % 7], [w[(i + k + 1) % 7], w[(i + k + 6) % 7], w[i]]), ans: w[(i + k) % 7] } },
   () => { const s = rnd(8, 10), m = pickOne([0, 15, 30]), dh = pickOne([1, 2]), dm = pickOne([15, 30, 45]); const h12 = t => { const h = Math.floor(t / 60) % 12 || 12; return `${h}:${String(t % 60).padStart(2, '0')}` }; const st = s * 60 + m, tot = st + dh * 60 + dm, a = h12(tot);
    return { q: `A bus leaves at ${h12(st)} in the morning and the trip takes ${dh} hour${dh > 1 ? 's' : ''} ${dm} minutes. When does it reach?`, opts: uniq(a, [h12(tot + 60), h12(tot - dm), h12(tot + 15)]), ans: a } }])() } },
 symmetry: { name: 'Fun with symmetry', icon: EI('🦋'), lv: ['Basic shapes', 'Letters and pictures', 'Rangoli and polygons'], make: SYM },
 data: { name: 'Data handling', icon: ICO('<rect x="8" y="30" width="10" height="24" fill="#2f9e44"/><rect x="25" y="14" width="10" height="40" fill="#e0336b"/><rect x="42" y="22" width="10" height="32" fill="#1c7ed6"/>'), lv: ['Most and least', 'How many more', 'Total'], make(l) {
  const it = shuf([['🐘', 'Elephants'], ['🐅', 'Tigers'], ['🐆', 'Leopards'], ['🦌', 'Deer']]).slice(0, rnd(3, 4)); const vals = shuf([2, 3, 4, 5, 6, 7, 8, 9]).slice(0, it.length); const unit = l === 2 ? 1 : pickOne([1, 10]);
  const rows = it.map((x, i) => [x[0] + ' ' + x[1], vals[i]]); const sc = `<p class="sc">Animals seen in a forest${unit > 1 ? ' (in tens)' : ''}</p>` + bars(rows, unit);
  if (l === 0) { const most = Math.random() < .5; const v = most ? Math.max(...vals) : Math.min(...vals); const a = it[vals.indexOf(v)][1]; return { q: `Which animal was seen ${most ? 'the most' : 'the least'}?`, scene: sc, opts: uniq(a, it.map(x => x[1])), ans: a } }
  if (l === 1) { const [i, j] = shuf([0, 1, 2]).slice(0, 2), a = Math.max(vals[i], vals[j]), b = Math.min(vals[i], vals[j]); const big = it[vals.indexOf(a)], sm = it[vals.indexOf(b)]; return { q: `How many more ${big[1].toLowerCase()} than ${sm[1].toLowerCase()}?`, scene: sc, opts: near((a - b) * unit, [unit, 2 * unit], 3, 0), ans: (a - b) * unit } }
  const s = vals.reduce((a, b) => a + b, 0); return { q: 'How many animals in all?', scene: sc, opts: near(s, [1, 2, 3], 3, 1), ans: s } } }
}};
})();
