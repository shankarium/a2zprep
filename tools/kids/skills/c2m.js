(() => {
const { rnd, shuf, pickOne, near, nopts, grp, ICO, EI, eq, bank, clock, tm, tens, fmt } = KH;
const O = ['🐚', '🦀', '⭐', '🍎', '🎈', '🪁', '🐟', '🍬'];
const TB = bank([
   [['Which day comes after Monday?', 'Tuesday', ['Sunday', 'Friday'], 'Monday, Tuesday, Wednesday… Tuesday comes next.'],
    ['Which day comes before Saturday?', 'Friday', ['Sunday', 'Monday'], 'Thursday, Friday, Saturday. Friday comes just before.'],
    ['How many days are in a week?', '7', ['5', '10'], 'Sunday to Saturday: 7 days.'],
    ['In which season do we use umbrellas most?', 'rainy', ['summer', 'winter'], 'In the rainy season (monsoon) it rains a lot.', '☔'],
    ['In which season do we wear sweaters?', 'winter', ['summer', 'rainy'], 'Winter is cold, so we wear warm clothes.', '🧥'],
    ['In which season do we feel very hot?', 'summer', ['winter', 'rainy'], 'Summer has the hottest days of the year.', '☀️']],
   [],
   [['Which month comes after January?', 'February', ['March', 'December'], 'January, February, March… February comes next.'],
    ['How many months are in a year?', '12', ['10', '7'], 'January to December: 12 months.'],
    ['Which is the last month of the year?', 'December', ['January', 'November'], 'The year ends on 31 December.'],
    ['Today is Wednesday. What was yesterday?', 'Tuesday', ['Thursday', 'Monday'], 'Yesterday is the day before today: Tuesday.'],
    ['Today is Friday. What will tomorrow be?', 'Saturday', ['Thursday', 'Sunday'], 'Tomorrow is the day after today: Saturday.'],
    ['Which month comes before June?', 'May', ['July', 'April'], 'April, May, June. May comes just before June.']]]);
const coin = v => v >= 10 ? `<span class="coin n">₹${v}</span>` : `<span class="coin">₹${v}</span>`;
window.KIDS = { id: 'c2m', skills: {
 tens: { name: 'Tens and ones', icon: EI('🔟'), lv: ['Count bundles', 'Up to 99', 'Tens-ones riddles'], make(l) {
  const t = l === 0 ? rnd(1, 4) : rnd(1, 9), o = rnd(0, 9), n = t * 10 + o;
  if (l < 2) return { q: 'Each blue stick is 10. What number is this?', scene: tens(t, o), opts: near(n, [1, 10, 9, 11]), ans: n };
  return pickOne([
   () => ({ q: `${t} tens and ${o} ones make which number?`, scene: '', opts: shuf([{ v: n, h: n }, { v: o * 10 + t, h: o * 10 + t }, { v: n + 10 > 99 ? n - 10 : n + 10, h: n + 10 > 99 ? n - 10 : n + 10 }]).filter((x, i, a) => a.findIndex(y => y.v === x.v) === i), ans: n }),
   () => ({ q: `How many tens are in ${n}?`, scene: eq(n), opts: nopts(t, 0, 9), ans: t })])() } },
 compare: { name: 'Bigger and smaller', icon: EI('⚖️'), lv: ['Bigger number', 'Smaller number', '10 more, 10 less'], make(l) {
  let a, b; do { a = rnd(l ? 10 : 1, l ? 99 : 50); b = rnd(l ? 10 : 1, l ? 99 : 50) } while (a === b || (l && Math.floor(a / 10) !== Math.floor(b / 10) && Math.random() < .5));
  if (l === 0) return { q: 'Which number is bigger?', wide: 1, opts: [{ v: a, h: a }, { v: b, h: b }], ans: Math.max(a, b) };
  if (l === 1) return { q: 'Which number is smaller?', wide: 1, opts: [{ v: a, h: a }, { v: b, h: b }], ans: Math.min(a, b) };
  const up = Math.random() < .5, n = up ? rnd(10, 89) : rnd(20, 99), ans = up ? n + 10 : n - 10;
  return { q: `What is 10 ${up ? 'more' : 'less'} than ${n}?`, scene: eq(n), opts: near(ans, [1, 10, 9]), ans } } },
 add: { name: 'Adding', icon: ICO('<path d="M30 10v40M10 30h40" stroke="#2f9e44" stroke-width="9" stroke-linecap="round"/>'), lv: ['Add ones', 'Add tens', 'Carry over'], make(l) {
  let a, b; if (l === 0) { do { a = rnd(11, 88) } while (a % 10 > 7); b = rnd(1, 9 - a % 10) } else if (l === 1) { do { a = rnd(10, 79); b = rnd(10, 89 - a) } while ((a % 10) + (b % 10) > 9) } else { do { a = rnd(15, 69); b = rnd(5, 29) } while ((a % 10) + (b % 10) < 10 || a + b > 99) }
  const s = a + b; return { q: `${a} + ${b} = ?`, say: `${a} plus ${b}`, scene: eq(`${a} + ${b} = <em>?</em>`), opts: near(s, [1, 10, 2]), ans: s } } },
 sub: { name: 'Taking away', icon: ICO('<path d="M10 30h40" stroke="#e0336b" stroke-width="9" stroke-linecap="round"/>'), lv: ['Take away ones', 'Take away tens', 'Borrow'], make(l) {
  let a, b; if (l === 0) { do { a = rnd(15, 99) } while (a % 10 < 2); b = rnd(1, a % 10) } else if (l === 1) { a = rnd(30, 99); b = rnd(1, Math.floor(a / 10) - 1) * 10 + rnd(0, a % 10) } else { do { a = rnd(30, 99); b = rnd(11, a - 5) } while ((a % 10) >= (b % 10)) }
  const d = a - b; return { q: `${a} − ${b} = ?`, say: `${a} minus ${b}`, scene: eq(`${a} − ${b} = <em>?</em>`), opts: near(d, [1, 10, 2], 3, 0), ans: d } } },
 groups: { name: 'Groups and sharing', icon: EI('🧺'), lv: ['Skip count', 'Equal groups', 'Share equally'], make(l) {
  if (l === 0) { const st = pickOne([2, 5, 10]), s0 = st * rnd(0, 5); const seq = [s0, s0 + st, s0 + 2 * st, s0 + 3 * st]; return { q: `Count in ${st}s. What comes next?`, scene: `<div class="nl">${seq.map(x => `<span>${x}</span>`).join('')}<span class="m">?</span></div>`, opts: near(s0 + 4 * st, [1, st, 2]), ans: s0 + 4 * st } }
  const g = rnd(2, 5), e = rnd(2, 5), o = pickOne(O);
  if (l === 1) return { q: `${g} groups of ${e}. How many in all?`, scene: Array.from({ length: g }, () => grp(e, o)).join(''), opts: near(g * e, [1, e, 2]), ans: g * e };
  return { q: `Share ${g * e} ${o} equally among ${g} children. How many does each child get?`, scene: grp(g * e, o, 0, 6), opts: nopts(e, 1, 10), ans: e } } },
 shapes: { name: 'Shapes and lines', icon: EI('🔷'), lv: ['Solid shapes', 'Flat shapes', 'Corners and lines'], make: bank([
  [['Which one is shaped like a ball (sphere)?', '⚽', ['🎲', '📦'], 'A ball is round from every side. That shape is called a sphere.'],
   ['Which one is shaped like a box (cuboid)?', '📦', ['⚽', '🥫'], 'A box has flat faces and straight edges. That shape is a cuboid.'],
   ['Which one is shaped like a can (cylinder)?', '🥫', ['🎲', '🍊'], 'A can has a round top, a round bottom and a curved side. That is a cylinder.'],
   ['Which one is shaped like a cube?', '🎲', ['🥫', '🍉'], 'A dice has 6 square faces, all the same size. That is a cube.'],
   ['Which one is shaped like a cone?', '🍦', ['📦', '⚽'], 'An ice-cream cone is round at the top and pointed at the bottom: a cone.'],
   ['Which one can roll?', '⚽', ['📦', '🎲'], 'Round things like balls can roll. Boxes slide but do not roll.']],
  [['A coin is shaped like a…', 'circle', ['square', 'triangle'], 'A coin is round and flat, like a circle.'],
   ['How many sides does a triangle have?', '3', ['4', '5'], 'Tri means three. A triangle has 3 sides.', '🔺'],
   ['A square has how many equal sides?', '4', ['3', '2'], 'All 4 sides of a square are the same length.', '🟥'],
   ['Which shape has no corners?', 'circle', ['square', 'triangle'], 'A circle is one curved line, so it has no corners.'],
   ['A chapati is shaped like a…', 'circle', ['rectangle', 'triangle'], 'A chapati is round and flat, like a circle.'],
   ['The door of a classroom is shaped like a…', 'rectangle', ['circle', 'triangle'], 'A door has 4 sides; the long sides are equal and the short sides are equal. That is a rectangle.']],
  [['How many corners does a rectangle have?', '4', ['3', '5'], 'A rectangle has 4 sides and 4 corners.'],
   ['A straight line or a curved line: which one is the edge of a ruler?', 'straight', ['curved', 'zigzag'], 'A ruler has a straight edge, so we use it to draw straight lines.', '📏'],
   ['How many corners does a triangle have?', '3', ['4', '0'], 'A triangle has 3 sides and 3 corners.', '🔺'],
   ['How many flat faces does a cube have?', '6', ['4', '8'], 'A cube, like a dice, has 6 square faces.', '🎲'],
   ['Which line is not straight?', 'curved', ['standing', 'sleeping'], 'Standing and sleeping lines are straight. A curved line bends.'],
   ['A shadow of a ball on the wall looks like a…', 'circle', ['square', 'triangle'], 'From every side a ball looks round, so its shadow is a circle.']]]) },
 measure: { name: 'Long, heavy, full', icon: EI('📏'), lv: ['Compare', 'Measure with units', 'Pick the right unit'], make: bank([
  [['Which is longer?', '🚂 train', ['🚗 car', '🛵 scooter'], 'A train has many coaches, so it is much longer than a car.'],
   ['Which is heavier?', '🐘 elephant', ['🐕 dog', '🐈 cat'], 'An elephant is one of the heaviest animals on land.'],
   ['Which is taller?', '🌴 coconut tree', ['🌷 flower', '🌿 grass'], 'Coconut trees grow very tall, much taller than a house.'],
   ['Which holds more water?', '🪣 bucket', ['🥛 glass', '🥄 spoon'], 'A bucket is the biggest, so it holds the most water.'],
   ['Which is lighter?', '🪶 feather', ['🧱 brick', '🍉 watermelon'], 'A feather is so light that it floats in the air.'],
   ['Which is shorter?', '✏️ pencil', ['🚪 door', '🛏️ bed'], 'A pencil fits in your hand; a door and a bed are much longer.']],
  [['A pencil is 7 hand-widths long. A pen is 5. Which is longer?', 'pencil', ['pen', 'same'], '7 is more than 5, so the pencil is longer.'],
   ['A table is 10 spans long. A bench is 6 spans. How many spans longer is the table?', '4', ['6', '16'], '10 − 6 = 4 spans.'],
   ['A jug fills 4 glasses. Two jugs fill how many glasses?', '8', ['6', '4'], '4 + 4 = 8 glasses.'],
   ['A rope is 3 steps long. Another is 9 steps. How many steps longer?', '6', ['3', '12'], '9 − 3 = 6 steps.'],
   ['A bottle fills 5 cups. Which is bigger?', 'bottle', ['cup', 'same'], 'One bottle fills many cups, so the bottle holds more.'],
   ['Riya used 8 clips to measure a book. Ravi used 8 erasers. Did they get the same length?', 'not always', ['always', 'never'], 'Clips and erasers are different sizes, so 8 of each can be different lengths. That is why we use a ruler.']],
  [['We measure a ribbon with a…', 'ruler', ['clock', 'weighing scale'], 'A ruler or a tape measures length.'],
   ['We measure how heavy rice is with a…', 'weighing scale', ['ruler', 'clock'], 'A weighing scale tells how heavy something is.'],
   ['Length of your book is about…', '25 cm', ['25 m', '25 km'], 'A book is about as long as your forearm, roughly 25 centimetres.'],
   ['Milk is bought in…', 'litres', ['metres', 'kilograms'], 'We measure liquids like milk in litres.'],
   ['Potatoes are bought in…', 'kilograms', ['litres', 'metres'], 'We weigh vegetables in kilograms.'],
   ['Which is the best unit to measure a classroom?', 'metres', ['centimetres', 'kilograms'], 'A classroom is many metres long; centimetres would be too small.']]]) },
 time: { name: 'Time and seasons', icon: EI('⏰'), lv: ['Days and seasons', 'Clock', 'Calendar'], make(l) {
  if (l === 1) { const h = rnd(1, 12), m = pickOne([0, 30]), nx = h % 12 + 1; const s = new Set([tm(h, m)]); [tm(nx, m), tm(h, m ? 0 : 30), tm(h === 1 ? 12 : h - 1, m)].forEach(x => s.add(x)); return { q: 'What time is it?', scene: clock(h, m), opts: shuf([...s].slice(0, 3)).map(v => ({ v, h: v })), ans: tm(h, m) } }
  return TB(l) } },
 money: { name: 'Money', icon: EI('🪙'), lv: ['Count coins', 'Coins and notes', 'Get change'], make(l) {
  if (l < 2) { const vals = l ? [1, 2, 5, 10, 20] : [1, 2, 5]; const cs = Array.from({ length: rnd(2, l ? 4 : 3) }, () => pickOne(vals)).sort((a, b) => b - a); const s = cs.reduce((a, b) => a + b, 0);
   return { q: 'How much money is this?', scene: `<div class="coins">${cs.map(coin).join('')}</div>`, opts: near(s, [1, 2, 5], 3, 1, v => '₹' + v), ans: s } }
  const have = pickOne([10, 20, 50]), cost = rnd(Math.ceil(have / 4), have - 1); const c = have - cost;
  return { q: `You pay ₹${have} for a toy that costs ₹${cost}. How much change do you get?`, scene: `<div class="coins">${coin(have)}</div>`, opts: near(c, [1, 2, 5], 3, 0, v => '₹' + v), ans: c } } }
}};
})();
