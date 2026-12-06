(() => {
const { rnd, shuf, pickOne, near, nopts, ICO, EI, eq, bank, clock, tm, fbar, bars, grid, fmt } = KH;
const uniq = (ans, cands, f = x => x) => { const s = [ans]; for (const c of cands) if (!s.includes(c) && s.length < 3) s.push(c); return shuf(s).map(v => ({ v, h: f(v) })) };
const F = v => fmt(v);
const gcd = (a, b) => b ? gcd(b, a % b) : a;
const ANG = bank([
 [['A quarter turn is how many degrees?', '90°', ['45°', '180°'], 'A full turn is 360°. A quarter of 360° is 90°, a right angle.'],
  ['A half turn is how many degrees?', '180°', ['90°', '360°'], 'Half of a full turn (360°) is 180°: you end up facing the opposite way.'],
  ['A full turn is how many degrees?', '360°', ['180°', '100°'], 'Turning all the way round once is 360°.'],
  ['You face North and make a half turn. Which way do you face now?', 'South', ['East', 'West'], 'A half turn makes you face the opposite direction. Opposite of North is South.'],
  ['The corner of a book is what kind of angle?', 'right angle', ['acute angle', 'obtuse angle'], 'A book corner is a square corner: a right angle, 90°.', '📘'],
  ['You face North and make a quarter turn clockwise. Which way do you face?', 'East', ['West', 'South'], 'Clockwise from North, a quarter turn brings you to East.']],
 [['An angle smaller than a right angle is called…', 'acute', ['obtuse', 'straight'], 'Acute angles are less than 90°. Think of a sharp pizza slice tip.'],
  ['An angle bigger than a right angle but less than a straight line is…', 'obtuse', ['acute', 'right'], 'Obtuse angles are between 90° and 180°.'],
  ['At 3 o\'clock, the hands of a clock make which angle?', 'right angle', ['straight angle', 'acute angle'], 'From 12 to 3 is a quarter of the clock face: 90°.'],
  ['At 6 o\'clock, the clock hands make a…', 'straight angle', ['right angle', 'acute angle'], 'The hands point in opposite directions, a straight line: 180°.'],
  ['How many right angles make a full turn?', '4', ['2', '3'], '4 × 90° = 360°.'],
  ['The minute hand moves from 12 to 6. How much has it turned?', 'half turn', ['quarter turn', 'full turn'], '12 to 6 is half way round the clock.']],
 [['The minute hand moves from 12 to 9 clockwise. How much has it turned?', 'three-quarter turn', ['quarter turn', 'half turn'], '12→3→6→9 is three quarter turns, which is 270°.'],
  ['How many degrees does the minute hand turn in 15 minutes?', '90°', ['15°', '60°'], '60 minutes is a full 360°, so 15 minutes is a quarter: 90°.'],
  ['How many degrees does the minute hand turn in 5 minutes?', '30°', ['5°', '60°'], '360° ÷ 12 = 30° for each 5-minute mark.'],
  ['At 1 o\'clock, the angle between the clock hands is…', '30°', ['60°', '90°'], 'Each hour mark is 30° apart, and the hands are one mark apart.'],
  ['Which of these angles is obtuse?', '120°', ['60°', '90°'], '120° is more than 90° and less than 180°.'],
  ['You turn clockwise from East to North. How much did you turn?', 'three-quarter turn', ['quarter turn', 'half turn'], 'East → South → West → North is three quarter turns clockwise.']]]);
window.KIDS = { id: 'c5m', skills: {
 large: { name: 'Large numbers', icon: EI('🧳'), lv: ['Read lakhs', 'Compare', 'Round off'], make(l) {
  const n = rnd(10000, 999999);
  if (l === 0) { const p = pickOne([['lakhs', 100000], ['ten thousands', 10000], ['thousands', 1000], ['hundreds', 100]]); const d = Math.floor(n / p[1]) % 10; return { q: `In ${F(n)}, which digit is in the ${p[0]} place?`, scene: eq(F(n)), opts: uniq(d, [Math.floor(n / (p[1] * 10)) % 10, Math.floor(n / (p[1] / 10)) % 10, (d + 1) % 10, (d + 3) % 10]), ans: d } }
  if (l === 1) { let m; do { m = n + pickOne([1, -1]) * pickOne([1000, 10000, 100000, 100]) } while (m < 10000 || m > 999999); const big = Math.random() < .5; return { q: `Which is ${big ? 'more' : 'less'}?`, wide: 1, opts: [{ v: n, h: F(n) }, { v: m, h: F(m) }], ans: big ? Math.max(n, m) : Math.min(n, m) } }
  const to = pickOne([1000, 10000]); const r = Math.round(n / to) * to; return { q: `Round ${F(n)} to the nearest ${F(to)}.`, opts: uniq(r, [r + to, r - to, Math.round(n / (to / 10)) * to / 10], F), ans: r } } },
 ops: { name: 'Travellers\' sums', icon: EI('🚆'), lv: ['Add and subtract', '3-digit × 2-digit', 'Divide'], make(l) {
  if (l === 0) { const a = rnd(10000, 60000), b = rnd(1000, 30000); return Math.random() < .5 ? { q: `${F(a)} + ${F(b)} = ?`, scene: eq(`${F(a)} + ${F(b)}`), opts: near(a + b, [1000, 100, 10], 3, 0, F), ans: a + b } : { q: `${F(a + b)} − ${F(b)} = ?`, scene: eq(`${F(a + b)} − ${F(b)}`), opts: near(a, [1000, 100, 10], 3, 0, F), ans: a } }
  if (l === 1) { const a = rnd(101, 999), b = rnd(11, 49); return { q: `${a} × ${b} = ?`, say: `${a} times ${b}`, scene: eq(`${a} × ${b}`), opts: near(a * b, [a, 10, 100], 3, 0, F), ans: a * b } }
  const d = rnd(2, 12), q = rnd(21, 250); return { q: `${F(d * q)} ÷ ${d} = ?`, say: `${d * q} divided by ${d}`, scene: eq(`${F(d * q)} ÷ ${d}`), opts: near(q, [1, 10, 2], 3, 1), ans: q } } },
 fractions: { name: 'Fractions', icon: ICO('<rect x="6" y="18" width="48" height="24" fill="#fff" stroke="#2b2100" stroke-width="3"/><rect x="6" y="18" width="24" height="24" fill="#e0336b"/><path d="M30 18v24" stroke="#2b2100" stroke-width="2"/>'), lv: ['Equal fractions', 'Add and subtract', 'Compare'], make(l) {
  if (l === 0) { const [x, y] = pickOne([[2, 4], [3, 6], [4, 8], [2, 6], [3, 9], [4, 12], [6, 8], [5, 10]]); const g = gcd(x, y), ans = `${x / g}/${y / g}`; return { q: `${x}/${y} in simplest form is…`, scene: fbar(y, x), opts: uniq(ans, [`${x / g}/${y}`, `${x}/${y / g}`, `${x - 1}/${y - 1}`]), ans } }
  if (l === 1) { const d = pickOne([5, 6, 7, 8, 9, 10]), a = rnd(1, d - 2), b = rnd(1, d - 1 - a); const add = Math.random() < .5; return add ? { q: `${a}/${d} + ${b}/${d} = ?`, scene: eq(`${a}/${d} + ${b}/${d}`), opts: uniq(`${a + b}/${d}`, [`${a + b}/${2 * d}`, `${a * b}/${d}`, `${a + b + 1}/${d}`]), ans: `${a + b}/${d}` } : { q: `${a + b}/${d} − ${b}/${d} = ?`, scene: eq(`${a + b}/${d} − ${b}/${d}`), opts: uniq(`${a}/${d}`, [`${a}/0`, `${a + 1}/${d}`, `${b}/${d}`]), ans: `${a}/${d}` } }
  const [p, q] = shuf([[1, 2], [1, 3], [1, 4], [2, 3], [3, 4], [1, 5], [2, 5]]).slice(0, 2); const v = x => x[0] / x[1]; if (v(p) === v(q)) return this.make(2); const big = Math.random() < .5; const a = (big ? (v(p) > v(q)) : (v(p) < v(q))) ? `${p[0]}/${p[1]}` : `${q[0]}/${q[1]}`;
  return { q: `Which is ${big ? 'bigger' : 'smaller'}?`, wide: 1, opts: [{ v: `${p[0]}/${p[1]}`, h: `${p[0]}/${p[1]}` }, { v: `${q[0]}/${q[1]}`, h: `${q[0]}/${q[1]}` }], ans: a } } },
 angles: { name: 'Angles as turns', icon: ICO('<path d="M10 50h40M10 50L40 14" stroke="#2b2100" stroke-width="4" stroke-linecap="round"/><path d="M26 50a16 16 0 0 0-5-12" stroke="#e0336b" stroke-width="3" fill="none"/>'), lv: ['Turns', 'Kinds of angles', 'Clock angles'], make: ANG },
 distance: { name: 'Far and near', icon: EI('🗺️'), lv: ['km and m', 'Kg, g, L, mL', 'Journeys'], make(l) {
  if (l === 0) { const a = rnd(1, 20), b = rnd(1, 19) * 50; return Math.random() < .5 ? { q: `${a} km ${b} m = how many metres?`, opts: uniq(a * 1000 + b, [a * 100 + b, a * 1000 + b * 10, a + b], v => F(v) + ' m'), ans: a * 1000 + b } : { q: `${F(a * 1000)} m = how many km?`, opts: uniq(a, [a * 10, a * 100, a + 1], v => v + ' km'), ans: a } }
  if (l === 1) { const [u, s] = pickOne([['kg', 'g'], ['L', 'mL']]); const a = rnd(2, 15), b = rnd(1, 9) * 100; return { q: `${a} ${u} ${b} ${s} = how many ${s}?`, opts: uniq(a * 1000 + b, [a * 100 + b, a * 1000 + b * 10, a * 10000 + b], v => F(v) + ' ' + s), ans: a * 1000 + b } }
  const a = rnd(5, 60), b = rnd(5, 60); return pickOne([{ q: `From the village to the town is ${a} km. From the town to the city is ${b} km. How far from the village to the city through the town?`, opts: near(a + b, [10, 1, 5], 3, 1, v => v + ' km'), ans: a + b }, { q: `A trip is ${a + b} km. You have gone ${a} km. How far is left?`, opts: near(b, [10, 1, 5], 3, 1, v => v + ' km'), ans: b }]) } },
 area: { name: 'Quilts: area and perimeter', icon: ICO('<rect x="8" y="8" width="44" height="44" fill="#2f9e44"/><path d="M8 19h44M8 30h44M8 41h44M19 8v44M30 8v44M41 8v44" stroke="#fff" stroke-width="2"/>'), lv: ['Count squares', 'Perimeter', 'Area of rectangles'], make(l) {
  const w = rnd(2, l ? 12 : 6), h = rnd(2, l ? 9 : 5);
  if (l === 0) return { q: 'How many squares are in this quilt?', scene: grid(w, h), opts: near(w * h, [1, w, h], 3, 1), ans: w * h };
  if (l === 1) return { q: `A rectangle is ${w} cm long and ${h} cm wide. What is its perimeter?`, scene: grid(Math.min(w, 12), Math.min(h, 9), '#1c7ed6'), opts: uniq(2 * (w + h), [w * h, w + h, 2 * (w + h) + 2], v => v + ' cm'), ans: 2 * (w + h) };
  return { q: `A rectangle is ${w} cm long and ${h} cm wide. What is its area?`, opts: uniq(w * h, [2 * (w + h), w + h, w * h + w], v => v + ' sq cm'), ans: w * h } } },
 multiples: { name: 'Animal jumps', icon: EI('🐸'), lv: ['Multiples', 'Common multiples', 'Factors'], make(l) {
  if (l === 0) { const j = rnd(2, 9), k = rnd(3, 9); return { q: `A frog jumps ${j} steps at a time, starting at 0. Which number does it land on?`, opts: uniq(j * k, [j * k + 1, j * k - 1, j * k + 2]), ans: j * k } }
  if (l === 1) { const [a, b] = pickOne([[2, 3], [3, 4], [2, 5], [4, 6], [3, 5], [6, 8]]); const L = a * b / gcd(a, b); return { q: `A rabbit jumps ${a} steps and a frog jumps ${b} steps. Both start at 0. Where do they first land on the same number?`, opts: uniq(L, [a * b === L ? L + a : a * b, a + b, L * 2]), ans: L } }
  const n = pickOne([12, 18, 20, 24, 30, 36, 16, 28]); const fs = []; for (let i = 2; i < n; i++) if (n % i === 0) fs.push(i); const f = pickOne(fs); const nf = shuf([5, 7, 9, 11, 13, 8, 10].filter(x => n % x)).slice(0, 2);
  return { q: `Which number is a factor of ${n}? (It divides ${n} exactly.)`, opts: uniq(f, nf), ans: f } } },
 time: { name: 'Racing seconds', icon: EI('⏱️'), lv: ['Seconds and minutes', 'How long?', 'Read the clock'], make(l) {
  if (l === 0) { const m = rnd(1, 9), s = rnd(0, 5) * 10; return { q: `${m} minute${m > 1 ? 's' : ''} ${s} seconds = how many seconds?`, opts: uniq(m * 60 + s, [m * 100 + s, m * 60 + s + 10, m + s]), ans: m * 60 + s } }
  if (l === 1) { const a = rnd(8, 11), am = pickOne([0, 15, 30, 45]), d = rnd(35, 170); const st = a * 60 + am, en = st + d; const h = t => `${Math.floor(t / 60) % 12 || 12}:${String(t % 60).padStart(2, '0')}`; return { q: `A race starts at ${h(st)} and ends at ${h(en)}. How many minutes long was it?`, opts: near(d, [5, 10, 60], 3, 1, v => v + ' min'), ans: d } }
  const h = rnd(1, 12), m = rnd(0, 59); return { q: 'What time is it?', scene: clock(h, m), opts: uniq(tm(h, m), [tm(h % 12 + 1, m), tm(h, (m + 30) % 60), tm(h === 1 ? 12 : h - 1, m)]), ans: tm(h, m) } } },
 data: { name: 'Data through pictures', icon: ICO('<rect x="8" y="30" width="10" height="24" fill="#2f9e44"/><rect x="25" y="14" width="10" height="40" fill="#e0336b"/><rect x="42" y="22" width="10" height="32" fill="#1c7ed6"/>'), lv: ['Read the chart', 'Compare', 'Totals and averages'], make(l) {
  const it = shuf([['🥥', 'Coconuts'], ['🥭', 'Mangoes'], ['🍌', 'Bananas'], ['🍍', 'Pineapples']]); const unit = pickOne([10, 20, 50]); const vals = it.map(() => rnd(2, 9)); const rows = it.map((x, i) => [x[0] + ' ' + x[1], vals[i]]);
  const sc = `<p class="sc">Fruit sold at the farm stall this week<br><small>Each picture = ${unit} fruits</small></p><div class="bars pict">` + it.map((x, i) => `<div><span>${x[1]}</span><i>${x[0].repeat(vals[i])}</i></div>`).join('') + '</div>';
  if (l === 0) { const i = rnd(0, 3); return { q: `How many ${it[i][1].toLowerCase()} were sold?`, scene: sc, opts: near(vals[i] * unit, [unit, 2 * unit], 3, 0), ans: vals[i] * unit } }
  if (l === 1) { const [i, j] = shuf([0, 1, 2, 3]).slice(0, 2); const d = Math.abs(vals[i] - vals[j]) * unit; if (!d) return this.make(1); return { q: `What is the difference between ${it[i][1].toLowerCase()} and ${it[j][1].toLowerCase()} sold?`, scene: sc, opts: near(d, [unit, 2 * unit], 3, 0), ans: d } }
  const s = vals.reduce((a, b) => a + b, 0) * unit; return { q: 'How many fruits were sold in all?', scene: sc, opts: near(s, [unit, 2 * unit, 10], 3, 1), ans: s } } }
}};
})();
