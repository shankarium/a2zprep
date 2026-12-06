(() => {
const { rnd, shuf, pickOne, near, nopts, grp, ICO, EI, eq, bank, clock, tm, hund, fbar } = KH;
const coin = v => v >= 10 ? `<span class="coin n">₹${v}</span>` : `<span class="coin">₹${v}</span>`;
const uniq = (ans, cands, f = x => x) => { const s = [ans]; for (const c of cands) if (!s.includes(c) && s.length < 3) s.push(c); return shuf(s).map(v => ({ v, h: f(v) })) };
const MB = bank([
 [['1 metre is how many centimetres?', '100', ['10', '1000'], '1 m = 100 cm. A metre stick has 100 small centimetre marks.'],
  ['Milk in a packet is measured in…', 'millilitres', ['grams', 'centimetres'], 'Liquids are measured in litres (L) and millilitres (mL).'],
  ['A bag of flour is measured in…', 'kilograms', ['litres', 'metres'], 'We weigh flour, rice and dal in kilograms (kg).'],
  ['Which is heavier: 1 kg of cotton or 1 kg of iron?', 'both same', ['iron', 'cotton'], 'Both weigh 1 kg. Cotton just takes up more space.'],
  ['How tall is a classroom door, about?', '2 metres', ['2 centimetres', '20 metres'], 'A door is a little taller than an adult, about 2 m.'],
  ['1 litre is how many millilitres?', '1000', ['100', '10'], '1 L = 1000 mL.']],
 [['Half a metre is how many centimetres?', '50', ['5', '500'], 'Half of 100 cm is 50 cm.'],
  ['A jug holds 1 litre. How many 250 mL glasses can it fill?', '4', ['2', '10'], '250 + 250 + 250 + 250 = 1000 mL = 1 L.'],
  ['Half a kilogram is how many grams?', '500', ['50', '5000'], '1 kg = 1000 g, so half a kg is 500 g.'],
  ['A ribbon is 1 m long. You cut 30 cm. How much is left?', '70 cm', ['30 cm', '130 cm'], '100 cm − 30 cm = 70 cm.'],
  ['A bucket holds 10 L. A mug holds 1 L. How many mugs fill the bucket?', '10', ['1', '100'], '10 L ÷ 1 L = 10 mugs.'],
  ['Which weighs about 1 kg?', 'a packet of sugar', ['a pencil', 'a car'], 'A big packet of sugar from the shop is usually 1 kg.']],
 [['2 m 40 cm is how many centimetres?', '240', ['24', '2040'], '2 m = 200 cm, and 200 + 40 = 240 cm.'],
  ['3 kg 200 g is how many grams?', '3200', ['320', '32000'], '3 kg = 3000 g, and 3000 + 200 = 3200 g.'],
  ['A bottle has 750 mL. How much more makes 1 litre?', '250 mL', ['25 mL', '350 mL'], '1000 − 750 = 250 mL.'],
  ['Which is longer: 150 cm or 1 m?', '150 cm', ['1 m', 'same'], '1 m = 100 cm, and 150 cm is more than 100 cm.'],
  ['Asha weighs 25 kg. Her bag weighs 3 kg. Both together?', '28 kg', ['22 kg', '253 kg'], '25 + 3 = 28 kg.'],
  ['A tank has 5 L. You pour out 1 L 500 mL. How much is left?', '3 L 500 mL', ['4 L 500 mL', '3 L'], '5000 mL − 1500 mL = 3500 mL = 3 L 500 mL.']]]);
window.KIDS = { id: 'c3m', skills: {
 place: { name: 'Hundreds, tens, ones', icon: EI('💯'), lv: ['Read blocks', 'Compare numbers', 'Expanded form'], make(l) {
  const h = rnd(1, 9), t = rnd(0, 9), o = rnd(0, 9), n = h * 100 + t * 10 + o;
  if (l === 0) { const h2 = rnd(1, 3); const n2 = h2 * 100 + t * 10 + o; return { q: 'Purple square = 100, blue stick = 10, orange = 1. What number is this?', scene: hund(h2, t, o), opts: near(n2, [1, 10, 100]), ans: n2 } }
  if (l === 1) { let m; do { m = n + pickOne([-100, 100, -10, 10, -1, 1, 90, -90]) * (rnd(1, 2)) } while (m === n || m < 100 || m > 999); const big = Math.random() < .5; return { q: `Which number is ${big ? 'bigger' : 'smaller'}?`, wide: 1, opts: [{ v: n, h: n }, { v: m, h: m }], ans: big ? Math.max(n, m) : Math.min(n, m) } }
  return { q: `${h * 100} + ${t * 10} + ${o} = ?`, scene: '', opts: uniq(n, [h * 100 + o * 10 + t, t * 100 + h * 10 + o, n + 10, n + 100]), ans: n } } },
 addsub: { name: 'Add and take away', icon: EI('➕'), lv: ['Add', 'Add with carry', 'Take away with borrow'], make(l) {
  let a, b, s; if (l === 0) { do { a = rnd(100, 800); b = rnd(10, 199) } while ((a % 10) + (b % 10) > 9 || (Math.floor(a / 10) % 10) + (Math.floor(b / 10) % 10) > 9 || a + b > 999); s = a + b; return { q: `${a} + ${b} = ?`, scene: eq(`${a} + ${b}`), opts: near(s, [10, 100, 1]), ans: s } }
  if (l === 1) { do { a = rnd(100, 700); b = rnd(15, 280) } while ((a % 10) + (b % 10) < 10 || a + b > 999); s = a + b; return { q: `${a} + ${b} = ?`, scene: eq(`${a} + ${b}`), opts: near(s, [10, 1, 100]), ans: s } }
  do { a = rnd(200, 999); b = rnd(15, a - 50) } while ((a % 10) >= (b % 10)); s = a - b; return { q: `${a} − ${b} = ?`, say: `${a} minus ${b}`, scene: eq(`${a} − ${b}`), opts: near(s, [10, 1, 100], 3, 0), ans: s } } },
 tables: { name: 'Times tables', icon: EI('✖️'), lv: ['Tables 2 to 5', 'Tables 6 to 10', 'Rakhi problems'], make(l) {
  if (l < 2) { const a = l ? rnd(6, 10) : rnd(2, 5), b = rnd(1, 10), p = a * b; return { q: `${a} × ${b} = ?`, say: `${a} times ${b}`, scene: eq(`${a} × ${b}`), opts: near(p, [a, b, 1, 2]), ans: p } }
  const g = rnd(3, 9), e = rnd(3, 9); return { q: pickOne([`Each rakhi has ${e} beads. How many beads in ${g} rakhis?`, `${g} plates have ${e} laddoos each. How many laddoos?`, `A box has ${e} pencils. How many pencils in ${g} boxes?`]), opts: near(g * e, [g, e, 1]), ans: g * e } } },
 share: { name: 'Fair share', icon: EI('🍪'), lv: ['Share objects', 'Division facts', 'Story sums'], make(l) {
  const d = rnd(2, l ? 9 : 4), e = rnd(2, l ? 10 : 5), n = d * e;
  if (l === 0) return { q: `Share ${n} 🍪 equally among ${d} friends. How many each?`, scene: grp(n, '🍪', 0, 6), opts: nopts(e, 1, 10), ans: e };
  if (l === 1) return { q: `${n} ÷ ${d} = ?`, say: `${n} divided by ${d}`, scene: eq(`${n} ÷ ${d}`), opts: nopts(e, 1, 12), ans: e };
  return { q: pickOne([`${n} children stand in ${d} equal lines. How many in each line?`, `${n} mangoes are packed ${e} in a bag. How many bags?`]), opts: nopts(e, 1, 12), ans: e, _: 0 } } },
 fractions: { name: 'Halves and quarters', icon: ICO('<circle cx="30" cy="30" r="24" fill="#fff" stroke="#2b2100" stroke-width="3"/><path d="M30 6a24 24 0 0 1 0 48z" fill="#e0336b"/>'), lv: ['Find the half', 'Name the part', 'Part of a number'], make(l) {
  if (l === 0) { const n = pickOne([2, 4, 6, 8]); return { q: 'Which bar is half coloured?', col: 1, opts: shuf([n / 2, n / 2 - 1 || n / 2 + 1, n]).map(f => ({ v: f, h: fbar(n, f) })).filter((x, i, a) => a.findIndex(y => y.v === x.v) === i), ans: n / 2 } }
  if (l === 1) { const [n, f] = pickOne([[2, 1], [4, 1], [4, 2], [4, 3], [3, 1], [3, 2]]); const ans = `${f}/${n}`; return { q: 'What part is coloured?', scene: fbar(n, f), opts: uniq(ans, [`${n - f}/${n}`, `${f}/${n + 1}`, `1/${f + 1}`, `${n}/${f}`]), ans } }
  const k = pickOne([2, 4]), n = k * rnd(2, 10); return { q: `What is ${k === 2 ? 'half' : 'one quarter'} of ${n}?`, scene: '', opts: near(n / k, [1, 2, n / k]), ans: n / k } } },
 measure: { name: 'Length, weight, liquid', icon: EI('⚖️'), lv: ['Units', 'Half and parts', 'Mixed units'], make: MB },
 time: { name: 'Time goes on', icon: EI('⏰'), lv: ['Quarter hours', '5 minutes', 'How long?'], make(l) {
  if (l < 2) { const h = rnd(1, 12), m = l ? 5 * rnd(1, 11) : pickOne([0, 15, 30, 45]); const nx = h % 12 + 1; return { q: 'What time is it?', scene: clock(h, m), opts: uniq(tm(h, m), [tm(nx, m), tm(h, (m + 15) % 60), tm(h === 1 ? 12 : h - 1, m), tm(m / 5 || 12, h * 5 % 60)]), ans: tm(h, m) } }
  const s = rnd(1, 9), d = pickOne([1, 2, 3]); return { q: `School starts at ${s}:00 and you study for ${d} hour${d > 1 ? 's' : ''}. What time is it then?`, opts: uniq(tm(s + d, 0), [tm(s + d + 1, 0), tm(s, 0), tm(s + d, 30)]), ans: tm(s + d, 0) } } },
 money: { name: 'Fair money', icon: EI('🪙'), lv: ['Count money', 'Add prices', 'Change from ₹100'], make(l) {
  if (l === 0) { const cs = Array.from({ length: rnd(3, 5) }, () => pickOne([1, 2, 5, 10, 20, 50])).sort((a, b) => b - a); const s = cs.reduce((a, b) => a + b, 0); return { q: 'How much money is this?', scene: `<div class="coins">${cs.map(coin).join('')}</div>`, opts: near(s, [1, 5, 10], 3, 1, v => '₹' + v), ans: s } }
  if (l === 1) { const a = rnd(12, 60), b = rnd(8, 35); return { q: `A toy costs ₹${a} and a ball costs ₹${b}. How much for both?`, opts: near(a + b, [1, 10], 3, 1, v => '₹' + v), ans: a + b } }
  const c = rnd(15, 95); return { q: `You give ₹100 for a book of ₹${c}. How much change?`, scene: `<div class="coins">${coin(100)}</div>`, opts: near(100 - c, [10, 1, 5], 3, 1, v => '₹' + v), ans: 100 - c } } },
 pattern: { name: 'Number patterns', icon: EI('🔢'), lv: ['Jumps of 2, 5, 10', 'Jumps of 3, 4, 50', 'Going down'], make(l) {
  const st = l === 0 ? pickOne([2, 5, 10]) : l === 1 ? pickOne([3, 4, 25, 50, 100]) : -pickOne([2, 3, 5, 10, 100]); const s0 = l === 2 ? rnd(40, 90) * (st === -100 ? 10 : 1) : rnd(0, 20) * (Math.abs(st) >= 25 ? 10 : 1);
  const seq = [0, 1, 2, 3].map(i => s0 + i * st); const a = s0 + 4 * st; return { q: 'What comes next?', scene: `<div class="nl">${seq.map(x => `<span style="width:auto;padding:0 10px">${x}</span>`).join('')}<span class="m">?</span></div>`, opts: near(a, [Math.abs(st), 1, 10], 3, 0), ans: a } } }
}};
})();
