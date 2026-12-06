"""Class 8 lessons: Ganita Prakash Parts I and II (Maths) and Curiosity (Science), NCERT. Original explanations."""
from schoollib import *

MBOOK = 'NCERT Ganita Prakash, Grade 8, Parts I and II'
SBOOK = 'NCERT Curiosity, Textbook of Science for Grade 8'

SQGRID = fig(340, 130, ''.join(f'<g transform="translate({20 + k * 80} {110 - k * 22})">' + ''.join(f'<rect x="{i * 11}" y="{-j * 11}" width="10" height="10" fill="{BL}" fill-opacity=".55"/>' for i in range(k + 1) for j in range(k + 1)) + f'<text x="0" y="22" font-size="12" font-weight="700">{(k + 1) ** 2}</text></g>' for k in range(4)),
 'Square numbers 1, 4, 9, 16 drawn as square arrays of dots', 'Square numbers make perfect squares: 1, 4, 9, 16 …  Each new square adds an odd number of tiles (3, 5, 7 …).')

MATHS = [
 ('square-and-cube', 1, 'A Square and A Cube', 'Square numbers, cubes, square roots and cube roots.', lesson(
  'A square number is a number times itself (n²) and a cube is a number used three times (n³); roots undo these.',
  [SQGRID, p('<b>Spotting squares:</b> a perfect square never ends in 2, 3, 7 or 8. The square of an even number is even, of an odd number is odd.'),
   p('<b>Finding a square root by prime factors:</b> pair up the primes. 324 = 2 × 2 × 3 × 3 × 3 × 3 = (2 × 3 × 3)², so √324 = 18. For cube roots, make groups of three.')],
  ['Sum of the first n odd numbers is n².', 'Between n² and (n + 1)² there are 2n non-square numbers.', 'Cubes: 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000.'],
  ['√(a × b) = √a × √b', '∛(a³) = a'],
  ('Is 2352 a perfect square? If not, find the smallest number to multiply it by.', '2352 = 2⁴ × 3 × 7².', 'The 3 has no pair, so multiply by 3: 7056 = 84².'),
  ['Thinking every number ending in 6 is a square: 26 is not.', 'Halving instead of square-rooting.'])),
 ('power-play', 2, 'Power Play', 'Exponents, the laws of powers, and writing huge or tiny numbers.', lesson(
  'Exponents are a short way to write repeated multiplication, and a few simple laws let us multiply and divide them quickly.',
  [p('Fold a sheet of paper in half again and again. The layers go 2, 4, 8, 16 … after n folds there are 2ⁿ layers. After just 10 folds there would be 1024 layers.'),
   fig(340, 140, ''.join(f'<rect x="{20 + i * 62}" y="{120 - 2 ** i * 3}" width="44" height="{2 ** i * 3}" fill="{OR}" fill-opacity=".55"/><text x="{42 + i * 62}" y="{114 - 2 ** i * 3}" text-anchor="middle" font-size="12" font-weight="700">2<tspan baseline-shift="super" font-size="9">{i + 1}</tspan> = {2 ** (i + 1)}</text>' for i in range(5)), 'Bars doubling in height for powers of two', 'Powers of 2 grow very fast: each step doubles.'),
   T([['a<sup>m</sup> × a<sup>n</sup>', 'a<sup>m+n</sup>', '2³ × 2² = 2⁵'], ['a<sup>m</sup> ÷ a<sup>n</sup>', 'a<sup>m−n</sup>', '5⁶ ÷ 5² = 5⁴'], ['(a<sup>m</sup>)<sup>n</sup>', 'a<sup>mn</sup>', '(3²)³ = 3⁶'], ['a⁰', '1', '7⁰ = 1'], ['a<sup>−n</sup>', '1/a<sup>n</sup>', '10⁻² = 1/100']], ['Rule', 'Result', 'Example'])],
  ['Scientific notation: a × 10ⁿ with 1 ≤ a < 10.', 'The distance from Earth to the Sun is about 1.5 × 10⁸ km.', 'A negative exponent means a small number, not a negative one.'],
  None, ('Write 0.00045 in scientific notation.', 'Move the point 4 places right to get 4.5.', '0.00045 = 4.5 × 10⁻⁴.'),
  ['Writing 2³ × 2² = 2⁶ (multiplying exponents instead of adding).', 'Thinking a⁰ = 0.'])),
 ('story-of-numbers', 3, 'A Story of Numbers', 'How counting and number systems developed, and why place value with zero is powerful.', lesson(
  'Our numerals 0–9 with place value, developed in India, let us write any number with just ten symbols.',
  [p('Early people counted with tally marks and pebbles. Romans used letters (I, V, X, L, C, D, M), which made big numbers long: 1888 = MDCCCLXXXVIII. The Indian <b>place-value system</b> with a symbol for <b>zero</b> writes it in four digits.'),
   fig(340, 110, ''.join(f'<rect x="{20 + i * 76}" y="20" width="70" height="44" rx="6" fill="{c}" fill-opacity=".2" stroke="{c}"/><text x="{55 + i * 76}" y="48" text-anchor="middle" font-weight="700" font-size="18">{d}</text><text x="{55 + i * 76}" y="84" text-anchor="middle" font-size="11" font-weight="700">{t}</text><text x="{55 + i * 76}" y="99" text-anchor="middle" font-size="11">{m}</text>' for i, (d, t, m, c) in enumerate([('3', 'thousands', '× 1000', PU), ('0', 'hundreds', '× 100', PK), ('4', 'tens', '× 10', BL), ('7', 'ones', '× 1', GR)])),
    'Place value of 3047: 3 thousands, 0 hundreds, 4 tens, 7 ones', '3047 = 3 × 1000 + 0 × 100 + 4 × 10 + 7. Zero holds the empty hundreds place.'),
   p('<b>Other bases.</b> Computers use base 2 (binary), with only 0 and 1. In binary, 1011 means 1 × 8 + 0 × 4 + 1 × 2 + 1 × 1 = 11.')],
  ['The value of a digit depends on its place.', 'Zero as a number and a place-holder was described by Brahmagupta (7th century).', 'Roman numerals have no zero and no place value.'],
  None, None, ['Reading 3047 as "three hundred forty-seven": the zero matters.', 'Thinking binary 10 means ten: it means two.'])),
 ('quadrilaterals', 4, 'Quadrilaterals', 'Four-sided shapes, their angles, sides and diagonals.', lesson(
  'All quadrilaterals have angles adding to 360°, and special ones (parallelogram, rhombus, rectangle, square) have extra equal sides, angles or diagonals.',
  [fig(340, 150, f'''<path d="M30 120L60 40H160L130 120Z" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/><path d="M30 120L160 40M60 40L130 120" stroke="currentColor" stroke-dasharray="4 3"/>
<path d="M200 120V40H320V120Z" fill="{OR}" fill-opacity=".25" stroke="{OR}" stroke-width="2"/><path d="M200 120L320 40M200 40L320 120" stroke="currentColor" stroke-dasharray="4 3"/><text x="60" y="140" font-size="12" font-weight="700">parallelogram</text><text x="228" y="140" font-size="12" font-weight="700">rectangle</text>''',
    'A parallelogram and a rectangle with their diagonals', 'Diagonals of a parallelogram bisect each other; in a rectangle they are also equal.'),
   T([['Parallelogram', 'opposite sides parallel and equal', 'bisect each other'], ['Rectangle', 'all angles 90°', 'equal and bisect'], ['Rhombus', 'all sides equal', 'bisect at 90°'], ['Square', 'all sides equal, all angles 90°', 'equal, bisect at 90°'], ['Trapezium', 'one pair of parallel sides', 'no special rule'], ['Kite', 'two pairs of equal adjacent sides', 'one meets the other at 90°']], ['Shape', 'Sides and angles', 'Diagonals'])],
  ['A diagonal splits a quadrilateral into two triangles: 2 × 180° = 360°.', 'Adjacent angles of a parallelogram add to 180°.', 'A square is a special rectangle and a special rhombus.'],
  ['Angle sum of a quadrilateral = 360°', 'Polygon with n sides: (n − 2) × 180°'],
  ('In parallelogram ABCD, ∠A = 70°. Find the other angles.', '∠C = ∠A = 70° (opposite).', '∠B = ∠D = 180° − 70° = 110°.'),
  ['Saying every rhombus is a square.', 'Assuming diagonals are always equal.'])),
 ('number-play', 5, 'Number Play', 'Divisibility tricks, digit puzzles and patterns in numbers.', lesson(
  'Divisibility rules let you test big numbers in seconds by looking only at their digits.',
  [T([['2', 'last digit even'], ['3', 'digit sum divisible by 3'], ['4', 'last two digits divisible by 4'], ['5', 'last digit 0 or 5'], ['6', 'divisible by 2 and 3'], ['8', 'last three digits divisible by 8'], ['9', 'digit sum divisible by 9'], ['10', 'last digit 0'], ['11', 'alternate digit sums differ by 0 or 11']], ['Divisor', 'Quick test']),
   p('<b>Why the 9 rule works:</b> 10 = 9 + 1, 100 = 99 + 1, and so on, so 573 = 5 × 99 + 7 × 9 + (5 + 7 + 3). The first parts are multiples of 9, so 573 is a multiple of 9 only if 5 + 7 + 3 is.'),
   p('<b>Digit puzzles:</b> in a magic square every row, column and diagonal has the same sum. For a 3 × 3 square using 1 to 9, that sum is 15 and the centre must be 5.')],
  ['Even + even = even; odd + odd = even; odd + even = odd.', 'A number is divisible by 12 if divisible by both 3 and 4.', 'Reversing digits and subtracting (like 72 − 27) always gives a multiple of 9.'],
  None, ('Is 9548 divisible by 4? By 11?', 'Last two digits 48 ÷ 4 = 12: yes for 4.', '(9 + 4) − (5 + 8) = 0: yes, divisible by 11 too.'),
  ['Using the last digit for the 4 rule: use the last two.', 'Mixing up the 3 and 9 rules.'])),
 ('distribute-multiply', 6, 'We Distribute, Yet Things Multiply', 'Multiplying expressions using the distributive law, and special products.', lesson(
  'Multiplying a sum means multiplying every part: a(b + c) = ab + ac, and two brackets give four products.',
  [fig(300, 170, f'''<rect x="20" y="20" width="160" height="100" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/><rect x="180" y="20" width="90" height="100" fill="{OR}" fill-opacity=".25" stroke="{OR}" stroke-width="2"/>
<rect x="20" y="120" width="160" height="40" fill="{GR}" fill-opacity=".25" stroke="{GR}" stroke-width="2"/><rect x="180" y="120" width="90" height="40" fill="{PK}" fill-opacity=".25" stroke="{PK}" stroke-width="2"/>
<g font-weight="700" text-anchor="middle"><text x="100" y="75">ac</text><text x="225" y="75">bc</text><text x="100" y="145">ad</text><text x="225" y="145">bd</text></g><g font-size="12" text-anchor="middle"><text x="100" y="14">a</text><text x="225" y="14">b</text></g><text x="276" y="74" font-size="12">c</text><text x="276" y="144" font-size="12">d</text>''',
    'Rectangle of sides a plus b and c plus d split into four parts', '(a + b)(c + d) = ac + bc + ad + bd: every part of one bracket meets every part of the other.'),
   p('<b>Mental maths trick:</b> 23 × 17 = (20 + 3)(20 − 3) = 400 − 9 = 391, using (a + b)(a − b) = a² − b².')],
  ['(a + b)² = a² + 2ab + b²', '(a − b)² = a² − 2ab + b²', '(a + b)(a − b) = a² − b²', '(x + a)(x + b) = x² + (a + b)x + ab'],
  None, ('Expand (2x + 3)(x − 4).', '2x × x = 2x²; 2x × (−4) = −8x; 3 × x = 3x; 3 × (−4) = −12.', 'Total: 2x² − 5x − 12.'),
  ['Writing (a + b)² = a² + b².', 'Losing a minus sign when multiplying negatives.'])),
 ('proportional-1', 7, 'Proportional Reasoning I', 'Ratios, rates and the unitary method.', lesson(
  'Two quantities are in proportion when their ratio stays the same: double one and the other doubles too.',
  [fig(320, 180, plot([(lambda x: 15 * x, BL)], 0, 8, 0, 120, [(2, 30, '2 kg: ₹30', OR), (6, 90, '6 kg: ₹90', PK)], grid=1), 'Straight line through the origin for price against weight', 'Price ∝ weight: a straight line through (0, 0). ₹15 per kg.'),
   p('<b>Unitary method:</b> first find the value of <b>one</b>, then of as many as you need. If 4 notebooks cost ₹100, one costs ₹25, so 7 cost ₹175.'),
   p('<b>Ratios compare</b>; <b>rates</b> compare different units (km per hour, ₹ per kg). In a recipe for 4 people, double every ingredient for 8 people: the ratio stays the same.')],
  ['a : b is the same as a/b; simplify by dividing both by the HCF.', 'Equal ratios a : b = c : d means ad = bc (cross-multiplication).', 'Map scales are ratios: 1 : 50,000 means 1 cm on the map is 50,000 cm (0.5 km) on the ground.'],
  None, ('Divide ₹600 between Asha and Ravi in the ratio 2 : 3.', 'Total parts = 5; one part = 600 ÷ 5 = ₹120.', 'Asha ₹240, Ravi ₹360.'),
  ['Comparing quantities with different units without converting.', 'Adding instead of multiplying to scale a ratio.'])),
 ('fractions-disguise', 'II.1', 'Fractions in Disguise', 'Percentages as fractions out of 100, discounts, profit and loss, and interest.', lesson(
  'A percentage is just a fraction with denominator 100, so 25% = 25/100 = 1/4.',
  [fig(320, 170, ''.join(f'<rect x="{20 + (i % 10) * 14}" y="{20 + (i // 10) * 14}" width="12" height="12" fill="{OR if i < 25 else BL}" fill-opacity="{.85 if i < 25 else .15}"/>' for i in range(100)) + f'<text x="180" y="60" font-weight="700" font-size="14">25 of 100 squares</text><text x="180" y="84" font-weight="700" font-size="14">= 25% = 1/4 = 0.25</text>',
    'Hundred-square grid with 25 squares shaded', 'Four ways to write the same amount.'),
   T([['Discount', 'marked price − selling price', '% on marked price'], ['Profit', 'selling price − cost price', '% on cost price'], ['Loss', 'cost price − selling price', '% on cost price'], ['GST / tax', 'added to the price', '% of the price']], ['Idea', 'Amount', 'Percent is worked out on']),
   p('<b>Simple interest</b> = P × R × T / 100 (principal, rate per year, years). <b>Compound interest</b> adds interest to the amount each year, so it grows faster: A = P(1 + R/100)ᵀ.')],
  ['To find x% of y: x/100 × y.', 'Percentage increase = increase ÷ original × 100.', 'Two successive 10% discounts are a 19% total discount, not 20%.'],
  None, ('A shirt marked ₹800 is sold at 15% discount. Find the price paid.', 'Discount = 15% of 800 = ₹120.', 'Price = 800 − 120 = ₹680.'),
  ['Calculating profit % on the selling price.', 'Adding percentages of different amounts.'])),
 ('baudhayana-pythagoras', 'II.2', 'The Baudhayana–Pythagoras Theorem', 'The square on the longest side of a right triangle equals the sum of the squares on the other two.', lesson(
  'In any right triangle, hypotenuse² = base² + height², a fact written down by Baudhayana in the Sulba Sutras long before Pythagoras.',
  [fig(300, 240, f'''<path d="M100 160L180 160L100 100Z" fill="none" stroke="currentColor" stroke-width="3"/>
<rect x="100" y="160" width="80" height="80" fill="{BL}" fill-opacity=".3" stroke="{BL}"/><rect x="40" y="100" width="60" height="60" fill="{OR}" fill-opacity=".3" stroke="{OR}"/>
<path d="M100 100L180 160L240 80L160 20Z" fill="{GR}" fill-opacity=".3" stroke="{GR}"/><g font-weight="700" text-anchor="middle"><text x="140" y="206">16</text><text x="70" y="134">9</text><text x="170" y="94">25</text></g>''',
    'Squares on the sides of a 3-4-5 right triangle with areas 9, 16 and 25', 'Sides 3 and 4 give squares of area 9 and 16; together they equal the square of area 25 on the hypotenuse 5.'),
   p('<b>Pythagorean triples</b> are whole numbers that fit: (3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25). Multiply a triple to get more: (6, 8, 10).'),
   p('<b>Real use:</b> a ladder 13 m long reaches 12 m up a wall when its foot is 5 m away. Builders use a 3-4-5 rope to make perfect right angles.')],
  ['The hypotenuse is opposite the right angle and is always the longest side.', 'Converse: if c² = a² + b², the triangle is right-angled.'],
  ['<b>c² = a² + b²</b>'],
  ('A TV screen is 32 inches wide and 24 inches tall. How long is its diagonal?', 'd² = 32² + 24² = 1024 + 576 = 1600.', 'd = 40 inches.'),
  ['Adding the sides instead of their squares.', 'Using the theorem on a triangle with no right angle.'])),
 ('proportional-2', 'II.3', 'Proportional Reasoning II', 'Direct and inverse proportion in everyday problems.', lesson(
  'In direct proportion both quantities rise together; in inverse proportion one rises as the other falls, keeping their product fixed.',
  [fig(340, 170, plot([(lambda x: 60 / x, PK)], 1, 12, 0, 60, [(2, 30, '2 workers: 30 days', PK), (6, 10, '6: 10 days', OR)], W=340, H=170), 'Curve showing days falling as workers increase', 'Inverse proportion: workers × days = 60 stays the same.'),
   T([['Direct', 'cost and number of items', 'x/y stays the same'], ['Inverse', 'workers and days to finish a job', 'x × y stays the same'], ['Inverse', 'speed and time for a fixed distance', 'speed × time = distance']], ['Type', 'Example', 'Rule'])],
  ['Ask: if one doubles, does the other double (direct) or halve (inverse)?', 'Not every relation is proportional: age and height are not.'],
  ['Direct: x₁/y₁ = x₂/y₂ · Inverse: x₁ × y₁ = x₂ × y₂'],
  ('12 workers finish a wall in 10 days. How long would 8 workers take?', 'Inverse: 12 × 10 = 8 × d.', 'd = 120 ÷ 8 = 15 days.'),
  ['Treating an inverse problem as direct (8 workers would not take less time!).', 'Forgetting to keep units the same.'])),
 ('geometric-themes', 'II.4', 'Exploring Some Geometric Themes', '3D shapes, nets, faces, edges and vertices, and symmetry.', lesson(
  'Solid shapes can be counted by their faces, edges and vertices, and for many of them F + V − E = 2.',
  [fig(340, 150, f'''<path d="M40 60L90 40H150L100 60Z" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/><path d="M40 60H100V120H40Z" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2"/><path d="M100 60L150 40V100L100 120Z" fill="{BL}" fill-opacity=".22" stroke="{BL}" stroke-width="2"/><path d="M40 120L90 100V40M90 100H150" fill="none" stroke="{BL}" stroke-dasharray="4 3"/>
<g transform="translate(190 20)">{''.join(f'<rect x="{x}" y="{y}" width="30" height="30" fill="{OR}" fill-opacity=".25" stroke="{OR}"/>' for x, y in [(30, 0), (0, 30), (30, 30), (60, 30), (90, 30), (30, 60)])}</g>
<text x="60" y="142" font-size="12" font-weight="700">cube</text><text x="220" y="130" font-size="12" font-weight="700">a net of a cube</text>''',
    'A cube and one of its nets', 'Fold the net along the lines and it closes into a cube: 6 faces, 12 edges, 8 vertices.'),
   T([['Cube', '6', '8', '12'], ['Cuboid', '6', '8', '12'], ['Triangular prism', '5', '6', '9'], ['Square pyramid', '5', '5', '8'], ['Tetrahedron', '4', '4', '6']], ['Solid', 'Faces F', 'Vertices V', 'Edges E']),
   p("<b>Euler's formula</b> F + V − E = 2 works for all these: cube 6 + 8 − 12 = 2.")],
  ['A cube has 11 different nets.', 'Line symmetry: a shape folds onto itself; rotational symmetry: it looks the same after a turn.', 'Views: top, front and side views of a solid can look very different.'],
  None, None, ['Counting hidden edges twice or forgetting them.', 'Assuming every arrangement of 6 squares folds into a cube.'])),
 ('dots-and-lines', 'II.5', 'Tales by Dots and Lines', 'Reading and drawing graphs and charts, and summarising data.', lesson(
  'Graphs turn tables of numbers into pictures, so patterns and changes jump out at a glance.',
  [fig(320, 220, plot([(lambda x: [22, 24, 29, 33, 35, 31, 28][min(6, int(round(x)))], OR)], 0, 6, 15, 40, [(i, v, '', OR) for i, v in enumerate([22, 24, 29, 33, 35, 31, 28])], grid=1).replace('stroke-width="3"', 'stroke-width="0"') + f'<polyline points="{" ".join(f"{20 + i / 6 * 280:.1f},{200 - (v - 15) / 25 * 180:.1f}" for i, v in enumerate([22, 24, 29, 33, 35, 31, 28]))}" fill="none" stroke="{OR}" stroke-width="3"/>',
    'Line graph of temperature over seven days rising then falling', 'A line graph shows change over time: temperature rose to a peak on day 4, then fell.'),
   T([['Bar graph', 'compare separate groups', 'students in each house'], ['Line graph', 'show change over time', 'temperature each day'], ['Pie chart', 'show parts of a whole', 'how a family spends money'], ['Histogram', 'grouped numeric data', 'heights in 5 cm groups']], ['Graph', 'Best for', 'Example']),
   p('Always check the <b>scale</b> and the <b>title</b>. A graph whose y-axis does not start at 0 can make small changes look huge.')],
  ['Mean = sum ÷ count; median = middle value; mode = most common value.', 'Range = highest − lowest.', 'In a pie chart, each slice angle = (value ÷ total) × 360°.'],
  None, ('A family spends ₹6000 of ₹24000 on food. What angle is the food slice in a pie chart?', '6000 ÷ 24000 = 1/4.', '1/4 × 360° = 90°.'),
  ['Reading the wrong axis.', 'Joining points with a line when the data are separate categories.'])),
 ('algebra-play', 'II.6', 'Algebra Play', 'Using letters for unknown numbers, solving equations and puzzles.', lesson(
  'Algebra lets you work with a number before you know it, and solving an equation is undoing what was done to it.',
  [fig(340, 120, f'''<path d="M170 30V100" stroke="currentColor" stroke-width="3"/><path d="M60 40H280" stroke="currentColor" stroke-width="3"/><path d="M150 110H190" stroke="currentColor" stroke-width="4"/>
<rect x="70" y="44" width="34" height="34" fill="{BL}" fill-opacity=".5"/><text x="87" y="66" text-anchor="middle" font-weight="700">x</text><rect x="110" y="44" width="34" height="34" fill="{BL}" fill-opacity=".5"/><text x="127" y="66" text-anchor="middle" font-weight="700">x</text>
{''.join(f'<circle cx="{x}" cy="64" r="8" fill="{OR}"/>' for x in [152])}{''.join(f'<circle cx="{200 + (i % 4) * 20}" cy="{54 + (i // 4) * 20}" r="8" fill="{OR}"/>' for i in range(7))}''',
    'Balance with two x boxes and one counter on the left, seven counters on the right', 'A balance: 2x + 1 = 7. Remove 1 from both sides, then halve: x = 3.'),
   p('<b>Rule of the balance:</b> whatever you do to one side, do to the other. That keeps the equation true.'),
   p('<b>Think of a number puzzles</b> work because of algebra: think of a number, double it, add 6, halve it, subtract the number you thought of. The answer is always 3, because (2x + 6)/2 − x = 3.')],
  ['Like terms have the same letters and powers (3x and 5x).', 'An equation has an = sign; an expression does not.', 'Check a solution by putting it back into the equation.'],
  None, ('Solve 3(x − 2) = 2x + 5.', '3x − 6 = 2x + 5.', '3x − 2x = 5 + 6, so x = 11.'),
  ['Moving a term across without changing its sign.', 'Dividing only one term by a number instead of the whole side.'])),
 ('area', 'II.7', 'Area', 'Areas of triangles, parallelograms, trapeziums and other shapes.', lesson(
  'Most area formulas come from one idea: cut a shape and rearrange it into a rectangle.',
  [fig(340, 130, f'''<path d="M20 110L60 30H200L160 110Z" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/><path d="M60 30V110" stroke="currentColor" stroke-dasharray="4 3"/><path d="M20 110L60 30V110Z" fill="{OR}" fill-opacity=".4"/>
<path d="M220 110V30H320V110Z" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/><text x="64" y="74" font-size="12">h</text><text x="96" y="124" font-size="12">b</text><text x="262" y="124" font-size="12">b</text>''',
    'A parallelogram with a triangle cut off and moved to form a rectangle', 'Cut the orange triangle off one end and move it to the other: the parallelogram becomes a rectangle b × h.'),
   T([['Rectangle', 'l × b'], ['Parallelogram', 'b × h'], ['Triangle', '½ × b × h'], ['Trapezium', '½ × (a + b) × h'], ['Rhombus', '½ × d₁ × d₂'], ['Circle', 'πr²']], ['Shape', 'Area'])],
  ['Height is always measured at right angles to the base.', '1 m² = 10,000 cm²; 1 hectare = 10,000 m².', 'Break odd shapes into rectangles and triangles, then add.'],
  None, ('A trapezium has parallel sides 10 cm and 6 cm, height 4 cm. Find its area.', '½ × (10 + 6) × 4.', '= 32 cm².'),
  ['Using the slanted side as the height.', 'Forgetting the ½ in triangle and trapezium formulas.'])),
]

SCIENCE = [
 ('investigative-world', 1, 'Exploring the Investigative World of Science', 'Thinking like a scientist: questions, fair tests and evidence.', lesson(
  'Scientists find answers by asking clear questions, testing them fairly and trusting evidence over guesses.',
  [flowfig(['wonder', 'question', 'predict', 'test fairly', 'share'], [BL, PU, OR, GR, PK], 'Steps of investigation', 'Investigation is a loop: sharing results often leads to new questions.'),
   p('<b>Example:</b> Does salt help ice melt faster? Put equal ice cubes in two identical cups, add salt to one only, and time both. Changing only one thing makes the test fair.')],
  ['Observations use the senses or instruments; inferences are explanations of observations.', 'Record results in tables; draw graphs to see patterns.', 'Be safe: wear goggles, do not taste chemicals, handle heat carefully.'],
  None, None, ['Changing more than one thing at a time.', 'Ignoring results that do not match the prediction.'])),
 ('invisible-world', 2, 'The Invisible Living World: Beyond Our Naked Eye', 'Microorganisms: what they are, where they live, and how they help and harm us.', lesson(
  'Microorganisms are living things too small to see without a microscope; most are harmless or helpful, a few cause disease.',
  [T([['Bacteria', 'curd from milk, nitrogen in soil', 'typhoid, cholera'], ['Fungi', 'yeast for bread, penicillin', 'ringworm, food rot'], ['Protozoa', 'part of food chains in water', 'malaria, amoebic dysentery'], ['Algae', 'make oxygen, food for fish', 'algal blooms in polluted water'], ['Viruses', 'used to make some vaccines', 'flu, measles, COVID-19']], ['Group', 'Helpful', 'Harmful']),
   flowfig(["milk", "+ a little|curd", "keep warm|6–8 hours", "curd"], [BL, PU, OR, GR], 'Making curd from milk', 'Lactobacillus bacteria turn milk sugar into acid, which thickens milk into curd.'),
   p('Viruses are on the border of life: they can multiply only inside a living cell.')],
  ['Vaccines train the body to fight a germ before it attacks.', 'Antibiotics kill bacteria but do not work on viruses.', 'Food is preserved with salt, sugar, oil, heating, cooling and drying, which slow microbe growth.'],
  None, None, ['Taking antibiotics for a cold (a virus).', 'Thinking all bacteria are harmful.'])),
 ('health', 3, 'Health: The Ultimate Treasure', 'Staying healthy: nutrition, hygiene, how diseases spread and how to prevent them.', lesson(
  'Good health is physical, mental and social well-being, kept by good food, clean habits, exercise, sleep and prevention of disease.',
  [T([['Air', 'tuberculosis, flu', 'mask, covering coughs'], ['Water and food', 'cholera, typhoid', 'boiled water, washed food'], ['Mosquitoes', 'malaria, dengue', 'nets, no stagnant water'], ['Contact', 'skin infections', 'own towel, washing hands']], ['Spread by', 'Examples', 'Prevention']),
   p('<b>Communicable diseases</b> spread from person to person by germs. <b>Non-communicable diseases</b> such as diabetes and heart disease do not spread; they are linked to lifestyle and genes.'),
   p('<b>Immunity:</b> after an infection or a vaccine, the body remembers the germ and fights it faster next time.')],
  ['A balanced diet has carbohydrates, proteins, fats, vitamins, minerals, fibre and water.', 'Sleep, play and talking about feelings matter for mental health.', 'Wash hands with soap for about 20 seconds.'],
  None, None, ['Thinking diabetes is catching.', 'Stopping a medicine course early because you feel better.'])),
 ('electricity-effects', 4, 'Electricity: Magnetic and Heating Effects', 'How current heats wires and makes magnets, and where we use these effects.', lesson(
  'Current flowing through a wire heats it and creates a magnetic field around it, and many appliances use one effect or the other.',
  [fig(340, 150, f'''<path d="M30 110H110V40H230V110H310" fill="none" stroke="currentColor" stroke-width="3"/><path d="M110 40C140 10 200 10 230 40" fill="none" stroke="{OR}" stroke-width="4"/>
<rect x="150" y="96" width="40" height="28" fill="none" stroke="currentColor"/><path d="M155 104h30M160 112h20" stroke="currentColor" stroke-width="3"/><text x="146" y="142" font-size="11">battery</text>
<path d="M240 70C250 60 260 80 270 70S290 60 300 70" stroke="{BL}" stroke-width="2" fill="none"/><text x="122" y="56" font-size="11" font-weight="700" fill="{OR}">element glows</text><text x="236" y="56" font-size="11" font-weight="700" fill="{BL}">coil → magnet</text>''',
    'Circuit with a glowing heating element and a coil acting as an electromagnet', 'Heating effect: toaster, iron, fuse. Magnetic effect: electric bell, motors, cranes that lift scrap iron.'),
   p('<b>Electromagnet:</b> wind insulated wire around an iron nail and connect a cell. The nail attracts pins while current flows and drops them when it stops. More turns or more current make it stronger.'),
   p('<b>Fuse:</b> a thin wire that melts if too much current flows, breaking the circuit and protecting the house.')],
  ['Heat produced depends on current, resistance and time.', 'An electromagnet can be switched on and off, unlike a permanent magnet.', 'LED bulbs waste less energy as heat than filament bulbs.'],
  None, None, ['Thinking a fuse should never melt.', 'Using a copper wire as a fuse.'])),
 ('forces', 5, 'Exploring Forces', 'Pushes and pulls, contact and non-contact forces, and friction.', lesson(
  'A force is a push or pull that can change an object\'s speed, direction or shape; some forces need contact and some act from a distance.',
  [T([['Contact', 'muscular force, friction, normal force', 'needs touching'], ['Non-contact', 'gravity, magnetic force, electrostatic force', 'acts across a gap']], ['Type', 'Examples', 'How it acts']),
   fig(320, 120, f'''<path d="M20 100H300" stroke="currentColor" stroke-width="3"/><path d="M20 100l8 8M50 100l8 8M80 100l8 8M110 100l8 8M140 100l8 8M170 100l8 8M200 100l8 8M230 100l8 8M260 100l8 8" stroke="currentColor"/>
<rect x="120" y="60" width="70" height="40" fill="{BL}" fill-opacity=".35" stroke="{BL}"/>{arrow(195, 80, 260)}<path d="M115 96H70" stroke="{PK}" stroke-width="3"/><path d="M77 91L70 96L77 101" fill="none" stroke="{PK}" stroke-width="3"/><text x="220" y="70" font-size="12" font-weight="700">push</text><text x="56" y="88" font-size="12" font-weight="700" fill="{PK}">friction</text>''',
    'A box being pushed right with friction acting to the left', 'Friction acts along the surface, against the motion.'),
   p('<b>Friction</b> is useful (walking, brakes, writing) and wasteful (wears out tyres, heats machine parts). Reduce it with oil, ball bearings and smooth surfaces; increase it with treads and grip.')],
  ['Force is measured in newtons (N) with a spring balance.', 'Weight is the force of gravity: weight = mass × g.', 'Rolling friction is smaller than sliding friction, which is why wheels help.'],
  None, None, ['Confusing mass (kg) with weight (N).', 'Thinking friction only slows things down: we cannot walk without it.'])),
 ('pressure-winds', 6, 'Pressure, Winds, Storms, and Cyclones', 'Pressure in solids, liquids and air, and how air pressure differences make wind and storms.', lesson(
  'Pressure is force spread over an area, and air moving from high to low pressure is what we feel as wind.',
  [p('A sharp knife cuts easily because its thin edge puts the force on a tiny area: high pressure. Camels have wide feet so they do not sink in sand: low pressure.'), fb('<b>Pressure = force ÷ area</b> (unit: pascal, 1 Pa = 1 N/m²)'),
   fig(340, 160, f'''<rect x="20" y="20" width="120" height="110" rx="10" fill="{PK}" fill-opacity=".15" stroke="{PK}"/><text x="80" y="80" text-anchor="middle" font-weight="700">warm land</text><text x="80" y="100" text-anchor="middle" font-size="11">low pressure</text>
<rect x="200" y="20" width="120" height="110" rx="10" fill="{BL}" fill-opacity=".15" stroke="{BL}"/><text x="260" y="80" text-anchor="middle" font-weight="700">cool sea</text><text x="260" y="100" text-anchor="middle" font-size="11">high pressure</text>
<path d="M198 110H146" stroke="currentColor" stroke-width="3"/><path d="M154 104L144 110L154 116" fill="none" stroke="currentColor" stroke-width="3"/><text x="150" y="128" font-size="11" font-weight="700">sea breeze</text><path d="M80 36C110 6 230 6 262 36" fill="none" stroke="{PK}" stroke-dasharray="5 4" stroke-width="2"/><text x="20" y="146" font-size="11" fill="{PK}">warm air rises over land</text>''',
    'Sea breeze: cool air from high pressure over the sea moves to low pressure over warm land', 'By day the land heats faster, warm air rises, and cooler sea air rushes in: a sea breeze.'),
   p('<b>Cyclones</b> form over warm oceans: warm moist air rises, pressure drops, and air spirals in at great speed. The calm centre is the <b>eye</b>. India gets cyclone warnings from the IMD.')],
  ['Liquid pressure increases with depth, which is why dams are thicker at the bottom.', 'Air exerts pressure in all directions (a sucker sticks because outside air pushes it).', 'Wind always blows from high to low pressure.'],
  None, None, ['Thinking a bigger area means more pressure: it means less.', 'Saying wind blows from low to high pressure.'])),
 ('particulate-matter', 7, 'Particulate Nature of Matter', 'Matter is made of tiny moving particles; their spacing explains solids, liquids and gases.', lesson(
  'All matter is made of very small particles with spaces between them, always moving; how tightly they are held decides whether it is a solid, liquid or gas.',
  [fig(340, 130, ''.join(f'<rect x="{20 + k * 110}" y="20" width="90" height="80" fill="none" stroke="currentColor"/>' for k in range(3)) + ''.join(f'<circle cx="{32 + (i % 6) * 13}" cy="{32 + (i // 6) * 13}" r="5.5" fill="{BL}"/>' for i in range(36)) + ''.join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{GR}"/>' for x, y in [(140, 60), (152, 72), (165, 58), (178, 80), (190, 66), (145, 88), (160, 92), (175, 94), (188, 88), (198, 92), (135, 78), (157, 46)]) + ''.join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{OR}"/>' for x, y in [(250, 34), (290, 50), (262, 82), (300, 88), (276, 60)]) + '<g font-size="12" font-weight="700"><text x="44" y="118">solid</text><text x="150" y="118">liquid</text><text x="262" y="118">gas</text></g>',
    'Particles closely packed in a solid, loosely in a liquid and far apart in a gas', 'Solid: packed, vibrate in place. Liquid: close but slide past. Gas: far apart, move fast in all directions.'),
   p('<b>Evidence:</b> a drop of ink spreads through water by itself (diffusion); sugar dissolves and "disappears" into the spaces between water particles; gas can be squeezed into a cylinder because its particles are far apart.')],
  ['Heating gives particles more energy: solids melt, liquids boil.', 'Diffusion is faster in gases and in warmer liquids.', 'Changes of state: melting, freezing, evaporation, condensation, sublimation.'],
  None, None, ['Thinking particles grow bigger when heated: they move faster and spread apart.', 'Saying there are no gaps between particles in a liquid.'])),
 ('elements-compounds-mixtures', 8, 'Nature of Matter: Elements, Compounds, and Mixtures', 'Pure substances versus mixtures, and how elements join into compounds.', lesson(
  'An element has one kind of atom, a compound has elements chemically joined in a fixed ratio, and a mixture is substances simply mixed.',
  [fig(340, 110, f'''<g>{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{BL}"/>' for x, y in [(30, 40), (52, 40), (30, 70), (52, 70)])}</g><g>{''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{OR}"/><circle cx="{x - 12}" cy="{y + 12}" r="7" fill="#adb5bd"/><circle cx="{x + 12}" cy="{y + 12}" r="7" fill="#adb5bd"/>' for x, y in [(150, 38), (150, 72)])}</g><g>{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in [(250, 40, BL), (290, 45, OR), (265, 75, BL), (305, 75, '#adb5bd')])}</g>
<g font-size="12" font-weight="700"><text x="20" y="104">element</text><text x="122" y="104">compound</text><text x="250" y="104">mixture</text></g>''',
    'Particle pictures of an element, a compound and a mixture', 'Element: one kind of atom. Compound: atoms bonded in a fixed ratio. Mixture: different particles, not bonded.'),
   T([['Composition', 'fixed', 'can vary'], ['Properties', 'new, different from its elements', 'keeps properties of its parts'], ['Separation', 'only by chemical reactions', 'by physical methods'], ['Example', 'water, salt', 'air, sea water']], ['', 'Compound', 'Mixture']),
   p('Sodium is a reactive metal and chlorine a poisonous gas, yet joined they make table salt, which we eat: a compound has totally new properties.')],
  ['About 118 elements are known; most are metals.', 'Metals: shiny, conduct heat and electricity; non-metals usually do not.', 'Alloys like brass and steel are mixtures of metals (or metals with carbon).'],
  None, None, ['Calling air a compound.', 'Thinking a compound keeps the properties of its elements.'])),
 ('solutions', 9, 'The Amazing World of Solutes, Solvents, and Solutions', 'Dissolving, saturated solutions, and what affects solubility.', lesson(
  'A solution forms when a solute spreads evenly through a solvent; how much can dissolve depends mostly on temperature.',
  [fig(320, 140, f'''<path d="M40 30V120H120V30" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="42" y="60" width="76" height="58" fill="{BL}" fill-opacity=".25"/>{''.join(f'<circle cx="{50 + (i * 17) % 64}" cy="{70 + (i * 11) % 44}" r="3" fill="{OR}"/>' for i in range(14))}
<path d="M200 30V120H280V30" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="202" y="60" width="76" height="58" fill="{BL}" fill-opacity=".25"/>{''.join(f'<circle cx="{210 + (i * 17) % 64}" cy="{70 + (i * 11) % 40}" r="3" fill="{OR}"/>' for i in range(24))}<path d="M206 116h68" stroke="{OR}" stroke-width="5"/>
<text x="40" y="138" font-size="12" font-weight="700">unsaturated</text><text x="204" y="138" font-size="12" font-weight="700">saturated + extra</text>''',
    'An unsaturated solution and a saturated solution with undissolved solute at the bottom', 'A saturated solution cannot dissolve any more solute at that temperature; the extra settles at the bottom.'),
   p('Water dissolves so many substances that it is called the <b>universal solvent</b>. Heating usually lets more solid dissolve; stirring and powdering make it dissolve faster (but not more).'),
   fb('Concentration (mass %) = mass of solute ÷ mass of solution × 100')],
  ['Solute + solvent = solution (salt + water = salt solution).', 'Gases dissolve less in warm water: fish need cool, oxygen-rich water.', 'Not everything dissolves in water: oil, sand and chalk do not.'],
  None, ('15 g of sugar is dissolved in 85 g of water. Find the concentration.', 'Mass of solution = 15 + 85 = 100 g.', 'Concentration = 15/100 × 100 = 15%.'),
  ['Dividing by the mass of solvent instead of solution.', 'Thinking stirring increases how much can dissolve.'])),
 ('mirrors-lenses', 10, 'Light: Mirrors and Lenses', 'Reflection, curved mirrors, lenses and their uses.', lesson(
  'Mirrors bounce light back and lenses bend it; curving them changes the size and position of the images we see.',
  [fig(340, 150, f'''<path d="M170 20V130" stroke="{BL}" stroke-width="5"/><path d="M60 40L170 90L60 140" fill="none" stroke="{OR}" stroke-width="2.5"/><path d="M170 90H90" stroke="currentColor" stroke-dasharray="4 3"/>
<text x="74" y="36" font-size="11" font-weight="700">incident ray</text><text x="70" y="148" font-size="11" font-weight="700">reflected ray</text><text x="94" y="86" font-size="11">normal</text><text x="136" y="76" font-size="12" fill="{PK}">i</text><text x="136" y="112" font-size="12" fill="{PK}">r</text>
<text x="190" y="70" font-size="12" font-weight="700">angle i = angle r</text>''',
    'Light reflecting from a plane mirror with equal angles of incidence and reflection', 'Law of reflection: the angle of incidence equals the angle of reflection.'),
   T([['Plane mirror', 'same size, upright, laterally inverted', 'dressing mirror'], ['Concave mirror', 'magnified when close; can form real images', 'torch, shaving mirror, dentist'], ['Convex mirror', 'smaller, upright, wide view', 'vehicle side mirror'], ['Convex lens', 'converges light; magnifies near objects', 'magnifying glass, camera'], ['Concave lens', 'diverges light; smaller image', 'spectacles for short sight']], ['Mirror or lens', 'Image', 'Use'])],
  ['Lateral inversion: in a mirror, your right hand looks like a left hand.', 'Light bends (refracts) when it passes between materials like air and glass.', 'A convex lens can focus sunlight to a hot spot.'],
  None, None, ['Mixing up convex and concave uses.', 'Thinking a plane mirror image is behind the mirror for real (it is virtual).'])),
 ('keeping-time', 11, 'Keeping Time with the Skies', 'Days, months and years from the Sun and Moon, phases of the Moon and calendars.', lesson(
  'Our units of time come from the sky: a day is one spin of Earth, a month is roughly one cycle of the Moon\'s phases, a year is one orbit of the Sun.',
  [fig(340, 110, '<defs>' + ''.join(f'<clipPath id="mc{k}"><circle cx="{40 + k * 65}" cy="45" r="18"/></clipPath>' for k in range(5)) + '</defs>' + ''.join(f'<g clip-path="url(#mc{k})"><circle cx="{40 + k * 65}" cy="45" r="18" fill="{lit if k else "#495057"}"/>{sh}</g><circle cx="{40 + k * 65}" cy="45" r="18" fill="none" stroke="#868e96"/><text x="{40 + k * 65}" y="84" text-anchor="middle" font-size="11" font-weight="700">{t}</text>' for k, lit, sh, t in [(0, '#495057', '', 'new moon'), (1, '#fff3bf', '<circle cx="{}" cy="45" r="18" fill="#495057"/>'.format(40 + 65 - 9), 'crescent'), (2, '#fff3bf', '<rect x="{}" y="27" width="18" height="36" fill="#495057"/>'.format(40 + 130 - 18), 'first quarter'), (3, '#fff3bf', '', 'full moon'), (4, '#fff3bf', '<rect x="{}" y="27" width="18" height="36" fill="#495057"/>'.format(40 + 260), 'last quarter')]),
    'Phases of the Moon from new moon to full moon and back', 'The Moon\'s lit half faces the Sun; we see different amounts of it as it goes round Earth in about 29.5 days.'),
   T([['Day', 'Earth spins once on its axis', '24 hours'], ['Month (lunar)', 'new moon to new moon', 'about 29.5 days'], ['Year', 'Earth goes once around the Sun', 'about 365¼ days']], ['Unit', 'Sky event', 'Length']),
   p('Because a year is about 365¼ days, we add a leap day every 4 years. Many Indian calendars use both the Moon and the Sun (luni-solar), adding an extra month (adhik maas) every few years to stay in step with the seasons.')],
  ['Eclipses: solar when the Moon blocks the Sun; lunar when Earth\'s shadow falls on the Moon.', 'Sunrise and sunset times change through the year because Earth\'s axis is tilted.', 'Ancient Indian astronomers like Aryabhata calculated the length of the year closely.'],
  None, None, ['Saying the Moon makes its own light.', 'Thinking phases are caused by Earth\'s shadow (that is a lunar eclipse).'])),
 ('nature-harmony', 12, 'How Nature Works in Harmony', 'Ecosystems, food chains and webs, and the balance between living things.', lesson(
  'Every living thing depends on others and on its surroundings; together they form an ecosystem that stays in balance when no link is broken.',
  [flowfig(['sun', 'grass|(producer)', 'deer|(herbivore)', 'tiger|(carnivore)', 'decomposers'], ['#fab005', GR, OR, PK, PU], 'Food chain from sun to decomposers', 'Energy passes along a food chain; decomposers return nutrients to the soil.'),
   p('<b>If one link breaks:</b> if tigers disappear, deer increase and over-graze the grass, soil erodes, and many other species suffer. Predators keep the balance.'),
   p('<b>Interdependence:</b> bees pollinate flowers and get nectar; birds spread seeds; fungi help tree roots take up minerals.')],
  ['Producers make food; consumers eat; decomposers recycle.', 'Food webs are many linked food chains.', 'Biodiversity makes ecosystems stronger against change.'],
  None, None, ['Leaving decomposers out of an ecosystem.', 'Thinking removing a "harmful" animal always helps.'])),
 ('our-earth', 13, 'Our Home: Earth, a Unique Life Sustaining Planet', 'Why Earth supports life and how we can protect it.', lesson(
  'Earth has liquid water, a breathable atmosphere, the right temperature and a protective magnetic field, which together make life possible.',
  [T([['Distance from the Sun', 'not too hot, not too cold, so water stays liquid'], ['Atmosphere', 'oxygen to breathe, ozone blocks UV, keeps heat in at night'], ['Water', 'needed by every living cell'], ['Magnetic field', 'shields us from harmful particles from the Sun'], ['Soil', 'grows plants that feed everything else']], ['Feature', 'Why it matters']),
   p('<b>Our impact:</b> pollution, deforestation and burning fossil fuels are changing the climate. Small actions add up: save electricity and water, plant trees, reduce plastic, reuse and recycle.')],
  ['Earth is the only planet known to have life.', 'Only about 3% of Earth\'s water is fresh, and most of that is ice.', 'Protected areas: national parks, wildlife sanctuaries, biosphere reserves.'],
  None, None, ['Thinking fresh water is unlimited.', 'Believing one person\'s actions do not matter.'])),
]
