"""Class 9 lessons: Ganita Manjari Part I (Maths) and Exploration (Science), NCERT 2026-27. Original explanations."""
from schoollib import *

MBOOK = 'NCERT Ganita Manjari, Grade 9, Part I (2026–27)'
SBOOK = 'NCERT Exploration, Textbook of Science for Grade 9 (2026–27)'

QUAD = fig(300, 240, f'''<path d="M20 120H280M150 10V230" stroke="currentColor" stroke-width="2"/><path d="M276 114l8 6-8 6M144 14l6-8 6 8" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="286" y="124" font-weight="700">x</text><text x="158" y="16" font-weight="700">y</text><text x="134" y="136">O</text>
<g font-weight="700"><text x="196" y="60" fill="{GR}">I (+, +)</text><text x="40" y="60" fill="{BL}">II (−, +)</text><text x="40" y="190" fill="{PU}">III (−, −)</text><text x="196" y="190" fill="{OR}">IV (+, −)</text></g>
<circle cx="230" cy="80" r="5" fill="{PK}"/><path d="M230 80V120M230 80H150" stroke="{PK}" stroke-dasharray="4 3"/><text x="236" y="76" fill="{PK}" font-weight="700">P(4, 2)</text>''',
 'Coordinate plane with four quadrants and the point P(4, 2)', 'The x-axis and y-axis cross at the origin O and split the plane into four quadrants. P(4, 2): go 4 right, then 2 up.')

MATHS = [
 ('coordinates', 1, 'Orienting Yourself: The Use of Coordinates', 'Locating points with two numbers, and finding distances and midpoints.', lesson(
  'Two numbers (x, y) are enough to pin down any point on a flat surface, like a seat number in a cinema: row and column.',
  [p('Draw two number lines at right angles: the horizontal <b>x-axis</b> and the vertical <b>y-axis</b>. They meet at the <b>origin</b> (0, 0). To plot (x, y), start at the origin, move x steps left or right, then y steps up or down. Order matters: (4, 2) and (2, 4) are different points.'), QUAD,
   p('<b>Distance between two points</b> comes straight from Pythagoras: the horizontal gap and the vertical gap are the two legs of a right triangle, and the distance is its hypotenuse.')],
  ['A point on the x-axis has y = 0; a point on the y-axis has x = 0.', 'Signs in quadrants: I (+, +), II (−, +), III (−, −), IV (+, −).', 'Distance from the origin to (x, y) is √(x² + y²).'],
  ['<b>Distance</b> = √[(x₂ − x₁)² + (y₂ − y₁)²]', '<b>Midpoint</b> = ((x₁ + x₂)/2, (y₁ + y₂)/2)'],
  ('Find the distance between A(1, 2) and B(4, 6).', 'Horizontal gap = 4 − 1 = 3; vertical gap = 6 − 2 = 4.', 'Distance = √(3² + 4²) = √25 = 5 units.'),
  ['Writing (y, x) instead of (x, y).', 'Forgetting that a negative difference squared is positive.'])),
 ('linear-polynomials', 2, 'Introduction to Linear Polynomials', 'Expressions like 3x + 2, their values, zeroes and straight-line graphs.', lesson(
  'A linear polynomial ax + b grows by the same amount a every time x goes up by 1, so its graph is a straight line.',
  [p('Think of a taxi fare: ₹50 to start plus ₹12 per km. Fare = 12x + 50. Each extra kilometre adds exactly ₹12, so a table of values grows evenly and the points line up.'),
   fig(320, 220, plot([(lambda x: 2 * x + 1, BL)], -3, 4, -4, 9, [(0, 1, '', GR), (-0.5, 0, '', PK), (2, 5, '(2, 5)', OR)]), 'Graph of y = 2x + 1', 'y = 2x + 1: the green dot shows it crossing the y-axis at 1 (the constant), the pink dot is its zero x = −½, and rises 2 for every 1 step right (the slope).'),
   p('The <b>zero</b> of ax + b is where the line crosses the x-axis: set ax + b = 0, so x = −b/a.')],
  ['Degree 1: the highest power of x is 1.', 'In y = mx + c, m is the slope (steepness) and c is where the line meets the y-axis.', 'Equal steps in x give equal steps in y: that is how to spot a linear pattern in a table.'],
  ['Zero of ax + b: <b>x = −b/a</b>', 'Slope from two points: <b>m = (y₂ − y₁)/(x₂ − x₁)</b>'],
  ('Find the zero of p(x) = 3x − 12.', '3x − 12 = 0.', '3x = 12, so x = 4. Check: p(4) = 12 − 12 = 0.'),
  ['Thinking the zero of 3x − 12 is −4: solve carefully.', 'Mixing up slope and the y-intercept.'])),
 ('world-of-numbers', 3, 'The World of Numbers', 'Rational and irrational numbers, decimals, and simplifying square roots.', lesson(
  'Every point on the number line is a real number; some can be written as fractions (rational) and some, like √2, can never be (irrational).',
  [p('Draw a square with side 1. Its diagonal is √(1² + 1²) = √2. Swing that diagonal down onto the number line with a compass and you have marked √2 exactly, even though its decimal 1.41421356… never ends or repeats.'),
   fig(340, 160, numline(0, 3, [(1.414, '√2', PK), (1.732, '√3', OR)]), 'Number line with root 2 and root 3 marked', '√2 ≈ 1.414 and √3 ≈ 1.732 sit between the whole numbers 1 and 2.'),
   p('<b>Decimals tell you the type.</b> A fraction in lowest terms gives a <b>terminating</b> decimal if its denominator has only 2s and 5s (3/8 = 0.375), and a <b>repeating</b> one otherwise (1/3 = 0.333…). Irrational numbers give decimals that neither end nor repeat.')],
  ['Natural ⊂ whole ⊂ integers ⊂ rational ⊂ real numbers.', 'Between any two rational numbers there are infinitely many more (density).', '√ of a prime, π and e are irrational.'],
  ['√(ab) = √a × √b · √(a/b) = √a / √b', 'Example: √72 = √(36 × 2) = 6√2'],
  ('Is 0.272727… rational? Write it as a fraction.', 'Let x = 0.2727…; then 100x = 27.2727…', '99x = 27, so x = 27/99 = 3/11. Yes, it is rational.'),
  ['Calling 22/7 equal to π: it is only an approximation.', 'Thinking every square root is irrational: √49 = 7.'])),
 ('algebraic-identities', 4, 'Exploring Algebraic Identities', 'Identities like (a + b)² that are true for every value, seen as areas.', lesson(
  'An identity is an equation true for all values of its letters, and many of them can be seen as areas of rectangles and squares.',
  [p('Take a big square of side (a + b). Cut it into four pieces: a square a × a, a square b × b and two rectangles a × b. The total area is the same, so (a + b)² = a² + 2ab + b².'),
   fig(240, 240, f'''<rect x="20" y="20" width="130" height="130" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/><rect x="150" y="20" width="70" height="130" fill="{OR}" fill-opacity=".3" stroke="{OR}" stroke-width="2"/><rect x="20" y="150" width="130" height="70" fill="{OR}" fill-opacity=".3" stroke="{OR}" stroke-width="2"/><rect x="150" y="150" width="70" height="70" fill="{GR}" fill-opacity=".35" stroke="{GR}" stroke-width="2"/>
<g font-weight="700" text-anchor="middle" font-size="16"><text x="85" y="90">a²</text><text x="185" y="90">ab</text><text x="85" y="190">ab</text><text x="185" y="190">b²</text></g><g font-size="12" text-anchor="middle"><text x="85" y="14">a</text><text x="185" y="14">b</text></g>''',
    'Square of side a plus b split into a squared, two ab rectangles and b squared', '(a + b)² = a² + ab + ab + b² = a² + 2ab + b².'),
   p('<b>Why identities help:</b> 103² is hard, but (100 + 3)² = 10000 + 600 + 9 = 10609 is easy. Factorising uses the same identities backwards: x² − 9 = (x + 3)(x − 3).')],
  ['(a + b)² = a² + 2ab + b²; (a − b)² = a² − 2ab + b²', '(a + b)(a − b) = a² − b²', '(x + a)(x + b) = x² + (a + b)x + ab', '(a + b)³ = a³ + b³ + 3ab(a + b)'],
  None,
  ('Factorise 4x² − 25.', 'It is a difference of two squares: (2x)² − 5².', '= (2x + 5)(2x − 5).'),
  ['Writing (a + b)² = a² + b²: the 2ab is missing.', 'Sign errors in (a − b)²: the last term b² is positive.'])),
 ('circles', 5, "I'm Up and Down, and Round and Round", 'Chords, arcs and angles in a circle, and cyclic quadrilaterals.', lesson(
  'The angle an arc makes at the centre is always twice the angle it makes anywhere on the rest of the circle; most circle facts follow from this.',
  [fig(300, 200, f'''<circle cx="150" cy="100" r="80" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="150" cy="100" r="3"/><text x="140" y="118">O</text>
<path d="M83 144L150 100L217 144" fill="none" stroke="{BL}" stroke-width="2.5"/><path d="M83 144L150 20L217 144" fill="none" stroke="{OR}" stroke-width="2.5"/><path d="M83 144A80 80 0 0 0 217 144" fill="none" stroke="{PK}" stroke-width="5"/>
<text x="136" y="96" fill="{BL}" font-weight="700">2θ</text><text x="144" y="46" fill="{OR}" font-weight="700">θ</text><text x="64" y="156">A</text><text x="222" y="156">B</text><text x="146" y="14">C</text>''',
    'Arc AB with angle 2 theta at the centre and theta at C on the circle', 'Arc AB (pink): angle AOB at the centre is twice angle ACB on the circle.'),
   p('<b>Angle in a semicircle.</b> If AB is a diameter, the angle at the centre is a straight line, 180°. So the angle at any point C on the circle is half of that: <b>90°</b>.'),
   p('<b>Cyclic quadrilateral.</b> When all four corners lie on a circle, opposite angles add up to 180°.')],
  ['Equal chords are equally far from the centre and make equal angles at the centre.', 'The perpendicular from the centre to a chord cuts the chord in half.', 'Angles in the same segment (on the same arc) are equal.'],
  ['Angle at centre = 2 × angle at circumference', 'Angle in a semicircle = 90°', 'Opposite angles of a cyclic quadrilateral: ∠A + ∠C = 180°'],
  ('A chord of length 16 cm is 6 cm from the centre. Find the radius.', 'The perpendicular from the centre halves the chord: half-chord = 8 cm.', 'r = √(8² + 6²) = √100 = 10 cm.'),
  ['Using the "twice" rule when the angle at the circumference stands on a different arc.', 'Forgetting that only quadrilaterals inside a circle (cyclic) have opposite angles adding to 180°.'])),
 ('perimeter-and-area', 6, 'Measuring Space: Perimeter and Area', 'Perimeters and areas of triangles, quadrilaterals and circles, including Heron\'s formula.', lesson(
  'Perimeter is the length around a shape, area is the space inside it, and most area formulas come from cutting shapes into rectangles and triangles.',
  [p('A parallelogram can be cut and rearranged into a rectangle with the same base and height, so its area is base × height. A triangle is half a parallelogram, so its area is ½ × base × height.'),
   fig(340, 120, f'''<path d="M20 100L60 30H160L120 100Z" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/><path d="M60 30V100" stroke="currentColor" stroke-dasharray="4 3"/><text x="64" y="70">h</text><text x="66" y="116">base b</text>
<path d="M200 100L260 30L320 100Z" fill="{OR}" fill-opacity=".25" stroke="{OR}" stroke-width="2"/><path d="M260 30V100" stroke="currentColor" stroke-dasharray="4 3"/><text x="264" y="70">h</text><text x="244" y="116">base b</text>''',
    'A parallelogram and a triangle with base b and height h', 'Parallelogram: b × h. Triangle: ½ × b × h.'),
   p("<b>Heron's formula</b> finds a triangle's area from its three sides alone, without the height. First find the semi-perimeter s = (a + b + c)/2.")],
  ['Rectangle: area l × b, perimeter 2(l + b).', 'Circle: circumference 2πr, area πr².', 'Units: lengths in cm, areas in cm².'],
  ["<b>Heron:</b> Area = √[s(s − a)(s − b)(s − c)], s = (a + b + c)/2", 'Trapezium: ½ × (sum of parallel sides) × height'],
  ('Find the area of a triangle with sides 13, 14 and 15 cm.', 's = (13 + 14 + 15)/2 = 21.', 'Area = √(21 × 8 × 7 × 6) = √7056 = 84 cm².'),
  ['Using a slanted side as the height.', 'Mixing perimeter (cm) and area (cm²) units.'])),
 ('probability', 7, 'The Mathematics of Maybe: Introduction to Probability', 'Chance as a number, from experiments and from counting equally likely outcomes.', lesson(
  'Probability measures how likely something is on a scale from 0 (impossible) to 1 (certain).',
  [p('<b>Two ways to find it.</b> Toss a coin 100 times and count heads: that gives an <b>experimental</b> probability. Or reason that heads and tails are equally likely: that gives the <b>theoretical</b> probability 1/2. With more trials, the two come closer.'),
   fig(320, 200, f'''<g font-weight="700" text-anchor="middle"><circle cx="30" cy="100" r="6"/><path d="M36 100L110 50M36 100L110 150" stroke="currentColor"/>
<text x="124" y="54" fill="{BL}">H</text><text x="124" y="154" fill="{OR}">T</text><path d="M134 50L210 25M134 50L210 75M134 150L210 125M134 150L210 175" stroke="currentColor"/>
<text x="222" y="29" fill="{BL}">H</text><text x="222" y="79" fill="{OR}">T</text><text x="222" y="129" fill="{BL}">H</text><text x="222" y="179" fill="{OR}">T</text>
<text x="280" y="29">HH</text><text x="280" y="79">HT</text><text x="280" y="129">TH</text><text x="280" y="179">TT</text></g>''',
    'Tree diagram for tossing two coins', 'Two coins: 4 equally likely outcomes. P(exactly one head) = 2/4 = 1/2.'),
   p('A <b>tree diagram</b> lists every outcome step by step, so nothing is missed or counted twice.')],
  ['0 ≤ P(E) ≤ 1.', 'P(E) + P(not E) = 1.', 'Experimental probability changes with each experiment; theoretical stays fixed.'],
  ['<b>P(E) = favourable outcomes / total equally likely outcomes</b>', 'Experimental P = times event happened / total trials'],
  ('A die is rolled. Find P(a number less than 3).', 'Favourable: 1, 2 → 2 outcomes; total 6.', 'P = 2/6 = 1/3.'),
  ['Treating HT and TH as the same outcome.', 'Expecting exactly 50 heads in 100 tosses.'])),
 ('sequences', 8, 'Predicting What Comes Next: Sequences and Progressions', 'Patterns that grow by adding (AP) or multiplying (GP).', lesson(
  'If a pattern adds the same number each time it is an arithmetic progression; if it multiplies by the same number it is a geometric progression.',
  [fig(340, 170, ''.join(f'<rect x="{20 + i * 30}" y="{150 - (2 + 3 * i) * 7}" width="22" height="{(2 + 3 * i) * 7}" fill="{BL}" fill-opacity=".5"/>' for i in range(5)) + ''.join(f'<rect x="{190 + i * 30}" y="{150 - 2 ** i * 7}" width="22" height="{2 ** i * 7}" fill="{OR}" fill-opacity=".55"/>' for i in range(5)) +
    f'<text x="20" y="166" font-size="12" font-weight="700" fill="{BL}">AP: 2, 5, 8, 11, 14 (+3)</text><text x="190" y="166" font-size="12" font-weight="700" fill="{OR}">GP: 1, 2, 4, 8, 16 (×2)</text>', 'Bars growing by adding 3 versus doubling', 'An AP grows steadily; a GP grows faster and faster.'),
   p('<b>Recursive rule:</b> describe each term using the one before ("add 3", "double it"). <b>Explicit rule:</b> jump straight to any term ("the nth term is 3n − 1").'),
   p('A folk story tells of a king who agreed to put 1 grain of rice on the first square of a chessboard, 2 on the next, 4 on the next, doubling each time. By square 64 it would be more rice than the world grows: that is the power of a GP.')],
  ['AP: common difference d = a₂ − a₁.', 'GP: common ratio r = a₂ ÷ a₁.', 'Sum 1 + 2 + … + n = n(n + 1)/2.'],
  ['AP nth term: <b>aₙ = a + (n − 1)d</b>', 'GP nth term: <b>aₙ = a × rⁿ⁻¹</b>'],
  ('Find the 10th term of 3, 6, 12, 24, …', 'It is a GP: a = 3, r = 2.', 'a₁₀ = 3 × 2⁹ = 3 × 512 = 1536.'),
  ['Using n instead of (n − 1).', 'Calling 1, 4, 9, 16 an AP: the differences 3, 5, 7 are not equal.'])),
]

CELL = fig(340, 190, f'''<rect x="20" y="20" width="140" height="140" rx="6" fill="{GR}" fill-opacity=".15" stroke="{GR}" stroke-width="5"/><rect x="28" y="28" width="124" height="124" rx="4" fill="none" stroke="{GR}" stroke-width="1.5"/>
<rect x="60" y="60" width="70" height="60" rx="18" fill="{BL}" fill-opacity=".25" stroke="{BL}"/><circle cx="45" cy="50" r="13" fill="#e9c46a" stroke="#b08900"/><ellipse cx="130" cy="40" rx="12" ry="6" fill="{GR}"/><ellipse cx="45" cy="135" rx="12" ry="6" fill="{GR}"/>
<ellipse cx="255" cy="90" rx="70" ry="60" fill="{PK}" fill-opacity=".12" stroke="{PK}" stroke-width="2"/><circle cx="255" cy="85" r="16" fill="#e9c46a" stroke="#b08900"/><ellipse cx="290" cy="110" rx="9" ry="5" fill="{OR}"/><ellipse cx="220" cy="60" rx="9" ry="5" fill="{OR}"/>
<g font-size="11" font-weight="700"><text x="20" y="178">plant cell</text><text x="230" y="178">animal cell</text><text x="70" y="94">vacuole</text><text x="30" y="80" font-size="10">nucleus</text><text x="104" y="32" font-size="10">chloroplast</text></g>''',
 'A plant cell with cell wall, chloroplasts and large vacuole beside an animal cell', 'Plant cells have a rigid cell wall, chloroplasts and one big vacuole. Animal cells have none of these, and are often rounder.')

ATOM = fig(240, 220, f'''<circle cx="120" cy="110" r="22" fill="{PK}" fill-opacity=".35" stroke="{PK}" stroke-width="2"/><text x="120" y="108" text-anchor="middle" font-size="11" font-weight="700">6p</text><text x="120" y="122" text-anchor="middle" font-size="11" font-weight="700">6n</text>
<circle cx="120" cy="110" r="55" fill="none" stroke="currentColor" stroke-dasharray="4 3"/><circle cx="120" cy="110" r="90" fill="none" stroke="currentColor" stroke-dasharray="4 3"/>
{''.join(f'<circle cx="{120 + r * math.cos(a):.1f}" cy="{110 + r * math.sin(a):.1f}" r="6" fill="{BL}"/>' for r, a in [(55, 0.3), (55, 3.44), (90, 0.2), (90, 1.77), (90, 3.34), (90, 4.91)])}''',
 'Bohr model of a carbon atom with 6 protons, 6 neutrons and electrons in shells of 2 and 4', 'Carbon: 6 protons and 6 neutrons in the nucleus; 6 electrons arranged 2, 4 in shells (K, L).')

WAVE = fig(340, 120, ''.join(f'<path d="M{20 + i * 6} 25V95" stroke="{BL}" stroke-width="2" stroke-opacity="{.35 + .6 * abs(math.cos(i * 0.35))}"/>' for i in range(52)) + f'<text x="22" y="112" font-size="11" font-weight="700">compression</text><text x="68" y="18" font-size="11" font-weight="700">rarefaction</text><path d="M20 105H130" stroke="{PK}" stroke-width="2"/><text x="140" y="112" font-size="11" fill="{PK}" font-weight="700">one wavelength (λ)</text>',
 'Sound wave shown as compressions and rarefactions of air layers', 'Sound travels as squeezed (compression) and stretched (rarefaction) layers of air.')

SCIENCE = [
 ('exploration', 1, 'Exploration: Entering the World of Secondary Science', 'How scientists ask questions, test ideas and share results.', lesson(
  'Science is a careful way of finding out: observe, ask, guess, test fairly, and let the evidence decide.',
  [flowfig(["observe", "question", "hypothesis", "test", "conclude"], [BL, PU, OR, GR, PK], 'Scientific method steps in a row', 'The steps often loop: a result can raise a new question.'),
   p('A <b>fair test</b> changes only one thing (the <b>independent variable</b>), measures one result (the <b>dependent variable</b>) and keeps everything else the same (<b>controlled variables</b>). To test whether light affects plant growth, change only the light; keep water, soil and pot size the same.'),
   p('Scientists share results so others can repeat them. A result that others can repeat is more trustworthy.')],
  ['A hypothesis is a testable guess, not just an opinion.', 'Repeat measurements and take an average to reduce errors.', 'Science, technology and society shape each other.'],
  None, ('Does salt make water boil at a higher temperature? Design a fair test.', 'Change: amount of salt. Measure: boiling temperature.', 'Keep the same: volume of water, pan, flame. Repeat each reading 3 times.'),
  ['Changing two things at once, so you cannot tell which caused the result.', 'Treating one surprising result as proof.'])),
 ('cell', 2, 'Cell: The Building Block of Life', 'The parts of a cell, plant versus animal cells, and how microscopes reveal them.', lesson(
  'Every living thing is made of cells, the smallest units that can carry out life on their own.',
  [p('Robert Hooke first saw "cells" in 1665 in thin slices of cork. Most cells are too small to see without a microscope; a typical cell is about 0.01 to 0.1 mm across.'), CELL,
   p('Think of a cell as a tiny factory: the <b>nucleus</b> is the head office with the instructions (DNA), <b>mitochondria</b> are the power plants, the <b>cell membrane</b> is the security gate, and <b>chloroplasts</b> in plant cells are solar panels that make food.')],
  ['Prokaryotic cells (bacteria) have no proper nucleus; eukaryotic cells do.', 'Cell membrane: lets only some substances in and out (selectively permeable).', 'Water moves across membranes by osmosis, from dilute to concentrated solution.'],
  None, None,
  ['Saying animal cells have a cell wall.', 'Thinking all cells are the same size and shape: nerve cells are long, red blood cells are disc-shaped.'])),
 ('tissues', 3, 'Tissues in Action', 'Groups of similar cells working together in plants and animals.', lesson(
  'A tissue is a team of similar cells doing one job; tissues build organs, and organs build bodies.',
  [flowfig(["cell", "tissue", "organ", "organ|system", "organism"], [BL, GR, OR, PU, PK], 'Levels of organisation from cell to organism', 'Muscle cells → muscle tissue → heart → circulatory system → you.'),
   T([['Meristematic', 'tips of roots and shoots', 'cells keep dividing; growth'], ['Permanent: xylem', 'stem, roots, leaves', 'carries water up'], ['Permanent: phloem', 'stem, roots, leaves', 'carries food'], ['Epithelial (animal)', 'skin, lining of organs', 'covers and protects'], ['Muscular', 'arms, heart, gut', 'movement'], ['Nervous', 'brain, nerves', 'carries messages'], ['Connective: blood, bone', 'whole body', 'joins and supports']], ['Tissue', 'Where', 'Job']),
   p('Plants grow only at certain places (tips and sides) because only meristematic tissue divides. Animals grow more evenly.')],
  ['Three kinds of muscle: skeletal (voluntary), smooth (involuntary, in the gut), cardiac (heart, never tires).', 'Blood is a fluid connective tissue.', 'Tendons join muscle to bone; ligaments join bone to bone.'],
  None, None, ['Mixing tendons and ligaments.', 'Calling xylem a food-carrying tissue.'])),
 ('motion', 4, 'Describing Motion Around Us', 'Distance, displacement, speed, velocity, acceleration and motion graphs.', lesson(
  'Motion is described by how far, in which direction, and how fast something moves, and how fast that speed changes.',
  [fig(320, 130, f'''<circle cx="40" cy="90" r="6" fill="{GR}"/><circle cx="280" cy="90" r="6" fill="{PK}"/><path d="M40 90C80 10 160 10 200 60S260 120 280 90" fill="none" stroke="{OR}" stroke-width="3" stroke-dasharray="6 4"/><path d="M40 90H272" stroke="{BL}" stroke-width="3"/><path d="M266 84l8 6-8 6" fill="none" stroke="{BL}" stroke-width="3"/>
<text x="90" y="20" fill="{OR}" font-weight="700">distance (path)</text><text x="110" y="112" fill="{BL}" font-weight="700">displacement</text>''',
    'Curved path versus straight arrow from start to finish', 'Distance counts the whole path; displacement is the straight arrow from start to finish.'),
   p('<b>Speed</b> = distance ÷ time; <b>velocity</b> = displacement ÷ time, with a direction. <b>Acceleration</b> is how quickly velocity changes: a = (v − u)/t.'),
   fig(320, 200, plot([(lambda t: 2 * t, BL), (lambda t: 6, OR)], 0, 8, 0, 16, [(4, 8, 'speeding up', BL), (6, 6, 'steady', OR)], grid=1), 'Velocity-time graph with a rising line and a flat line', 'On a velocity–time graph, a rising line means acceleration; a flat line means constant velocity. The area under the line is the distance travelled.')],
  ['Displacement can be zero even if distance is not (a full lap).', 'Uniform motion: equal distances in equal times.', 'Negative acceleration (deceleration) means slowing down.'],
  ['<b>v = u + at</b> · <b>s = ut + ½at²</b> · <b>v² = u² + 2as</b>'],
  ('A car speeds up from 10 m/s to 30 m/s in 5 s. Find its acceleration.', 'a = (v − u)/t = (30 − 10)/5.', 'a = 4 m/s².'),
  ['Saying speed and velocity are the same.', 'Reading a distance–time graph as if it were a velocity–time graph.'])),
 ('mixtures', 5, 'Exploring Mixtures and their Separation', 'Kinds of mixtures and choosing the right way to separate them.', lesson(
  'A mixture keeps the properties of its parts, so we can separate it by using a difference in size, density, boiling point or solubility.',
  [T([['Sand + water', 'size (solid does not dissolve)', 'filtration'], ['Salt + water', 'water evaporates, salt does not', 'evaporation'], ['Ink colours', 'different speeds on paper', 'chromatography'], ['Oil + water', 'density, do not mix', 'separating funnel'], ['Alcohol + water', 'different boiling points', 'distillation'], ['Iron + sulphur', 'iron is magnetic', 'magnet'], ['Cream from milk', 'density', 'centrifugation']], ['Mixture', 'Difference used', 'Method']),
   fig(300, 200, f'''<path d="M50 30L150 30L110 100V140H90V100Z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M60 40L140 40L105 95H95Z" fill="#c9a66b" fill-opacity=".5"/><path d="M100 140V160" stroke="{BL}" stroke-width="2" stroke-dasharray="3 3"/><path d="M70 160H130V195H70Z" fill="{BL}" fill-opacity=".3" stroke="currentColor" stroke-width="2"/>
<text x="150" y="60" font-size="11">filter paper</text><text x="135" y="185" font-size="11">filtrate</text><text x="40" y="22" font-size="11">residue: sand</text>''',
    'Filtration funnel with sand left on filter paper and clear water below', 'Filtration: the solid (residue) stays on the paper; the liquid (filtrate) passes through.')],
  ['Homogeneous mixtures look the same throughout (salt water); heterogeneous do not (sand in water).', 'Solutions are homogeneous; suspensions settle; colloids (milk) scatter light but do not settle.', 'Pure substances have fixed melting and boiling points.'],
  None, None, ['Trying to filter out dissolved salt: it passes through the paper.', 'Confusing evaporation (keeps the solid) with distillation (keeps the liquid too).'])),
 ('forces', 6, 'How Forces Affect Motion', 'Balanced and unbalanced forces, inertia, and Newton\'s laws.', lesson(
  'An object keeps doing what it is doing unless an unbalanced force acts; then it speeds up, slows down or turns.',
  [fig(340, 120, f'''<rect x="40" y="40" width="60" height="40" fill="{BL}" fill-opacity=".3" stroke="{BL}"/>{arrow(0, 60, 38)}<path d="M140 60H102" stroke="currentColor" stroke-width="2"/><path d="M109 55L102 60L109 65" fill="none" stroke="currentColor" stroke-width="2"/><text x="20" y="100" font-size="11" font-weight="700">balanced: no change</text>
<rect x="220" y="40" width="60" height="40" fill="{OR}" fill-opacity=".3" stroke="{OR}"/><path d="M160 60H218" stroke="currentColor" stroke-width="5"/><path d="M210 52L220 60L210 68" fill="none" stroke="currentColor" stroke-width="3"/><path d="M320 60H282" stroke="currentColor" stroke-width="2"/><path d="M289 55L282 60L289 65" fill="none" stroke="currentColor" stroke-width="2"/><text x="190" y="100" font-size="11" font-weight="700">unbalanced: speeds up →</text>''',
    'Equal opposite forces on a box versus a bigger push on one side', 'Equal forces cancel out. When one side is bigger, the box accelerates that way.'),
   T([['1st law', 'An object stays at rest or in uniform motion unless a net force acts (inertia).', 'You lurch forward when a bus brakes.'], ['2nd law', 'F = m × a: bigger force, bigger acceleration; heavier mass, smaller acceleration.', 'Pushing an empty vs a full trolley.'], ['3rd law', 'Every action has an equal and opposite reaction.', 'A rocket pushes gas down, gas pushes rocket up.']], ['Law', 'In words', 'Everyday example'])],
  ['Force is measured in newtons (N); 1 N gives 1 kg an acceleration of 1 m/s².', 'Friction always opposes motion.', 'Momentum p = m × v.'],
  ['<b>F = m × a</b> · <b>p = m × v</b>'],
  ('A 5 kg box is pushed with a net force of 20 N. Find its acceleration.', 'a = F/m = 20/5.', 'a = 4 m/s².'),
  ['Thinking a moving object needs a force to keep moving at steady speed: it only needs one to overcome friction.', 'Thinking action and reaction cancel: they act on different objects.'])),
 ('work-energy', 7, 'Work, Energy, and Simple Machines', 'When work is done, the forms of energy, power, and how machines help.', lesson(
  'Work is done only when a force moves something; energy is the ability to do that work; machines let a smaller force do the same work.',
  [p('Pushing a wall all day does <b>no work</b> in science, because the wall does not move. Lifting a bag onto a shelf does work: W = force × distance moved in the direction of the force.'),
   fig(340, 140, f'''<path d="M20 110H320" stroke="currentColor" stroke-width="5"/><path d="M160 110L150 130H170Z" fill="{OR}"/><rect x="34" y="78" width="40" height="30" fill="{BL}" fill-opacity=".4" stroke="{BL}"/><path d="M290 60V102" stroke="{GR}" stroke-width="4"/><path d="M283 92l7 12 7-12" fill="none" stroke="{GR}" stroke-width="3"/>
<text x="30" y="70" font-size="11" font-weight="700">load</text><text x="250" y="52" font-size="11" font-weight="700" fill="{GR}">small effort</text><text x="140" y="140" font-size="11" font-weight="700">fulcrum</text><text x="60" y="128" font-size="11">short arm</text><text x="210" y="128" font-size="11">long arm</text>''',
    'A lever with a load near the fulcrum and effort far from it', 'Lever: effort × effort arm = load × load arm. A long effort arm means a small effort.'),
   p('<b>Energy changes form</b> but is never lost: a falling ball turns potential energy (height) into kinetic energy (speed).')],
  ['Kinetic energy KE = ½mv²; potential energy PE = mgh.', 'Power = work ÷ time, measured in watts (W).', 'Simple machines: lever, pulley, wheel and axle, inclined plane, wedge, screw.'],
  ['<b>W = F × s</b> · <b>P = W/t</b> · <b>KE = ½mv²</b> · <b>PE = mgh</b>'],
  ('A 2 kg stone is lifted 5 m. Find the potential energy gained (g = 10 m/s²).', 'PE = mgh = 2 × 10 × 5.', 'PE = 100 J.'),
  ['Thinking a machine reduces the work: it reduces the force, but you move further.', 'Forgetting to square the velocity in kinetic energy.'])),
 ('inside-atom', 8, 'Journey Inside the Atom', 'Protons, neutrons and electrons, and how models of the atom changed.', lesson(
  'An atom is mostly empty space: a tiny, heavy nucleus of protons and neutrons, with light electrons moving around it in shells.',
  [p('Models improved as evidence grew. <b>Thomson</b> pictured a ball of positive charge with electrons stuck in it, like seeds in a watermelon. <b>Rutherford</b> fired alpha particles at thin gold foil: most went straight through, a few bounced back. So the atom is mostly empty, with a small dense nucleus. <b>Bohr</b> added fixed shells for electrons.'), ATOM,
   T([['Proton', '+1', '1 u', 'nucleus'], ['Neutron', '0', '1 u', 'nucleus'], ['Electron', '−1', 'about 1/1836 u', 'shells']], ['Particle', 'Charge', 'Mass', 'Where'])],
  ['Atomic number Z = number of protons.', 'Mass number A = protons + neutrons.', 'Shells fill as 2, 8, 8 for the first 18 elements; valence electrons decide how an atom reacts.', 'Isotopes: same Z, different A (carbon-12 and carbon-14).'],
  ['Neutrons = A − Z'],
  ('Sodium has Z = 11 and A = 23. Find its electrons, neutrons and arrangement.', 'Electrons = protons = 11; neutrons = 23 − 11 = 12.', 'Arrangement: 2, 8, 1. One valence electron, so it easily forms Na⁺.'),
  ['Adding electrons to the mass number.', 'Thinking the nucleus fills most of the atom.'])),
 ('atomic-foundations', 9, 'Atomic Foundations of Matter', 'Elements, compounds, molecules, formulas and the mole.', lesson(
  'All matter is built from about 118 kinds of atoms (elements) that join in fixed ratios to make compounds.',
  [fig(340, 110, f'''<g>{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{BL}"/>' for x, y in [(30, 40), (52, 40), (30, 70), (52, 70)])}</g><g>{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{BL}"/><circle cx="{x + 18}" cy="{y}" r="9" fill="{BL}"/>' for x, y in [(110, 40), (110, 75)])}</g>
<g>{''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{OR}"/><circle cx="{x - 12}" cy="{y + 12}" r="7" fill="#adb5bd"/><circle cx="{x + 12}" cy="{y + 12}" r="7" fill="#adb5bd"/>' for x, y in [(205, 38), (205, 74)])}</g><g>{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in [(270, 40, BL), (300, 45, OR), (285, 75, BL), (315, 75, '#adb5bd')])}</g>
<g font-size="11" font-weight="700"><text x="22" y="104">atoms</text><text x="96" y="104">molecules</text><text x="180" y="104">compound</text><text x="268" y="104">mixture</text></g>''',
    'Particle diagrams of an element of atoms, an element of molecules, a compound and a mixture', 'Left to right: an element made of single atoms, an element made of molecules (O₂), a compound and a mixture. Compound: different atoms bonded in a fixed ratio (H₂O). Mixture: different particles just mixed.'),
   p('<b>Valency</b> is the combining power of an atom. To write a formula, cross over the valencies: Al (3) and O (2) give Al₂O₃.'),
   p('Atoms are too small to count one by one, so chemists count in <b>moles</b>: 1 mole = 6.022 × 10²³ particles, and it weighs the molar mass in grams (12 g of carbon).')],
  ['Law of conservation of mass: mass is not created or destroyed in a reaction.', 'Law of constant proportions: a compound always has its elements in the same mass ratio.', 'Molecular mass = sum of atomic masses (H₂O = 2 × 1 + 16 = 18 u).'],
  ['<b>Number of moles = mass ÷ molar mass</b>', '1 mole = 6.022 × 10²³ particles (Avogadro number)'],
  ('How many moles are in 36 g of water?', 'Molar mass of H₂O = 18 g/mol.', 'Moles = 36 ÷ 18 = 2 mol.'),
  ['Writing a formula without balancing valencies.', 'Calling air a compound: it is a mixture.'])),
 ('sound', 10, 'Sound Waves: Characteristics and Applications', 'How sound is made and travels, and pitch, loudness and echoes.', lesson(
  'Sound is a vibration passed from particle to particle as squeezes and stretches of the medium, so it cannot travel through empty space.',
  [WAVE, p('<b>Frequency</b> (vibrations per second, hertz) decides <b>pitch</b>: a whistle is high, a drum is low. <b>Amplitude</b> (how big the vibration is) decides <b>loudness</b>.'),
   p('<b>Echo:</b> sound bouncing off a wall comes back. To hear a separate echo the reflected sound must arrive at least 0.1 s later, so the wall must be at least about 17 m away (sound travels about 344 m/s in air).')],
  ['Sound travels fastest in solids, slower in liquids, slowest in gases.', 'Humans hear about 20 Hz to 20,000 Hz; above that is ultrasound.', 'Uses of ultrasound: scanning the body, SONAR for sea depth, cleaning delicate parts.'],
  ['<b>speed = frequency × wavelength (v = fλ)</b>', 'Echo distance = speed × time ÷ 2'],
  ('A ship sends a sound pulse and gets the echo after 2 s. Sound in water travels 1500 m/s. How deep is the sea?', 'Total path = 1500 × 2 = 3000 m (down and back).', 'Depth = 3000 ÷ 2 = 1500 m.'),
  ['Forgetting to halve the echo distance.', 'Thinking sound can travel in space.'])),
 ('reproduction', 11, 'Reproduction: How Life Continues', 'Asexual and sexual reproduction, and why variation matters.', lesson(
  'Reproduction makes new individuals; asexual reproduction copies one parent, while sexual reproduction mixes two parents and creates variety.',
  [flowfig(["parents", "gametes|(sperm, egg)", "fertil-|isation", "zygote", "embryo"], [PU, BL, PK, OR, GR], 'Sexual reproduction steps from gametes to embryo', 'Gametes have half the chromosomes; at fertilisation they combine to make a full set.'),
   T([['Binary fission', 'Amoeba, bacteria', 'one cell splits in two'], ['Budding', 'Hydra, yeast', 'a bud grows and breaks off'], ['Fragmentation', 'Spirogyra', 'pieces grow into new individuals'], ['Spores', 'fungi, ferns', 'tiny cells spread by air'], ['Vegetative', 'potato, rose, Bryophyllum', 'new plants from stems, roots or leaves']], ['Asexual method', 'Example', 'How']),
   p('Why have two parents? Mixing genes creates <b>variation</b>. When the environment changes, some varied individuals may survive, so the species continues.')],
  ['Cell division for growth makes identical cells (mitosis); making gametes halves the chromosome number (meiosis).', 'In flowers: pollination, then fertilisation, then seeds and fruit.', 'Asexual reproduction is quick but gives little variety.'],
  None, None, ['Confusing pollination with fertilisation.', 'Saying asexual reproduction always gives exact copies: small DNA copying errors still happen.'])),
 ('diversity-classification', 12, 'Patterns in Life: Diversity and Classification', 'Grouping living things by shared features, from kingdoms to species.', lesson(
  'Scientists sort the huge variety of life into groups inside groups, based on shared features, so it can be studied and named.',
  [fig(300, 220, ''.join(f'<rect x="{150 - w / 2}" y="{10 + i * 28}" width="{w}" height="24" rx="5" fill="{c}" fill-opacity=".5"/><text x="150" y="{27 + i * 28}" text-anchor="middle" font-weight="700" font-size="12">{t}</text>' for i, (w, c, t) in enumerate([(280, GR, 'Kingdom: Animalia'), (240, '#82c91e', 'Phylum: Chordata'), (200, BL, 'Class: Mammalia'), (160, PU, 'Order: Carnivora'), (130, OR, 'Family: Felidae'), (100, PK, 'Genus: Panthera'), (70, PK, 'Species: tigris')])),
    'Classification levels from kingdom down to species for the tiger', 'The tiger: Panthera tigris. Each level down holds fewer, more similar organisms.'),
   p('<b>Binomial names</b> (two-part scientific names) avoid confusion: the genus is written first with a capital letter, the species second, both in italics: <i>Homo sapiens</i>, <i>Mangifera indica</i> (mango).')],
  ['Basic questions: one cell or many? nucleus or not? makes its own food or not?', 'Five-kingdom idea: Monera, Protista, Fungi, Plantae, Animalia.', 'Vertebrate classes: fish, amphibians, reptiles, birds, mammals.'],
  None, None, ['Calling a bat a bird: it is a mammal (fur, feeds young milk).', 'Writing scientific names without italics or with a capital species name.'])),
 ('earth-system', 13, 'Earth as a System: Energy, Matter, and Life', 'The spheres of Earth and how energy and matter move between them.', lesson(
  'Earth works as one connected system: air, water, rock and life constantly swap matter and energy, powered mostly by the Sun.',
  [fig(300, 220, f'''<circle cx="150" cy="110" r="95" fill="{BL}" fill-opacity=".08" stroke="{BL}" stroke-width="2"/><circle cx="150" cy="110" r="70" fill="#1c7ed6" fill-opacity=".2"/><circle cx="150" cy="110" r="45" fill="#a0522d" fill-opacity=".35"/><circle cx="150" cy="110" r="20" fill="{OR}" fill-opacity=".6"/>
<g font-size="11" font-weight="700"><text x="110" y="26">atmosphere (air)</text><text x="114" y="52">hydrosphere (water)</text><text x="118" y="80">lithosphere (rock)</text><text x="140" y="114" font-size="10">core</text></g><path d="M70 160C90 150 100 170 120 158" stroke="{GR}" stroke-width="4" fill="none"/><text x="20" y="200" font-size="11" font-weight="700" fill="{GR}">biosphere: life where these meet</text>''',
    'Earth spheres: atmosphere, hydrosphere, lithosphere and biosphere', 'Life (the biosphere) lives where air, water and rock meet.'),
   flowfig(["CO₂|in air", "plants|photo-|synthesis", "animals|eat", "respiration,|decay", "CO₂|back"], [BL, GR, OR, PU, BL], 'Carbon cycle', 'The carbon cycle: matter goes round and round; burning fossil fuels adds extra CO₂.'),
   p('<b>Energy flows, matter cycles.</b> Sunlight enters, drives weather, the water cycle and photosynthesis, and leaves as heat. The atoms of carbon, water and nitrogen are reused again and again.')],
  ['Greenhouse gases (CO₂, methane, water vapour) trap heat; more of them warms the planet.', 'The water cycle: evaporation, condensation, precipitation, collection.', 'Earthquakes and volcanoes show that the lithosphere moves (plate tectonics).'],
  None, None, ['Thinking energy is recycled like matter.', 'Treating the greenhouse effect as always bad: without it Earth would be too cold to live on.'])),
]

# Part II (chapters 9–14)
from class9_p2 import MATHS2
MATHS = MATHS + MATHS2
