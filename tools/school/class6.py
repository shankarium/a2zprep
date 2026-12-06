"""Class 6 lessons: Ganita Prakash (Maths) and Curiosity (Science), NCERT. Original explanations."""
from schoollib import *

MBOOK = 'NCERT Ganita Prakash, Grade 6'
SBOOK = 'NCERT Curiosity, Textbook of Science for Grade 6'

MATHS = [
 ('patterns', 1, 'Patterns in Mathematics', 'Number patterns and shape patterns, and how to describe them.', lesson(
  'Mathematics is the study of patterns: once you see the rule, you can predict what comes next.',
  [fig(340, 120, ''.join(f'<g transform="translate({20 + k * 80} 10)">' + ''.join(f'<circle cx="{c * 12}" cy="{80 - r * 12}" r="5" fill="{OR}"/>' for r in range(k + 1) for c in range(r, k + 1)) + f'<text x="0" y="104" font-size="12" font-weight="700">{(k + 1) * (k + 2) // 2}</text></g>' for k in range(4)),
    'Triangular numbers 1, 3, 6, 10 drawn as triangles of dots', 'Triangular numbers: 1, 3, 6, 10 … each adds one more row.'),
   T([['Odd numbers', '1, 3, 5, 7, 9 …', 'add 2'], ['Square numbers', '1, 4, 9, 16, 25 …', 'n × n'], ['Triangular numbers', '1, 3, 6, 10, 15 …', 'add 2, 3, 4 …'], ['Powers of 2', '1, 2, 4, 8, 16 …', 'double'], ['Cubes', '1, 8, 27, 64 …', 'n × n × n']], ['Sequence', 'Terms', 'Rule']),
   p('<b>A beautiful pattern:</b> adding odd numbers gives square numbers. 1 = 1, 1 + 3 = 4, 1 + 3 + 5 = 9, 1 + 3 + 5 + 7 = 16.')],
  ['Look at the difference between terms first.', 'Shape patterns can be counted to give number patterns.', 'Two triangular numbers next to each other add up to a square number.'],
  None, None, ['Guessing a rule from only two terms.', 'Mixing up square and triangular numbers.'])),
 ('lines-angles', 2, 'Lines and Angles', 'Points, lines, rays and angles, and how to measure angles.', lesson(
  'An angle is formed when two rays start from the same point; its size is how much one ray turns to reach the other.',
  [fig(340, 130, f'''<g stroke-width="3" fill="none"><path d="M20 100H90M20 100L70 50" stroke="{BL}"/><path d="M120 100H200M120 100V30" stroke="{GR}"/><path d="M230 100H320M230 100L180 50" stroke="{OR}"/></g>
<path d="M120 88h12v12" fill="none" stroke="{GR}"/><g font-size="12" font-weight="700"><text x="20" y="122">acute (&lt; 90°)</text><text x="122" y="122">right (90°)</text><text x="226" y="122">obtuse (&gt; 90°)</text></g>''',
    'Acute, right and obtuse angles', 'Acute: less than 90°. Right: exactly 90°. Obtuse: between 90° and 180°.'),
   T([['Line segment', 'has two end points', 'AB'], ['Ray', 'one end point, goes on forever one way', 'a torch beam'], ['Line', 'goes on forever both ways', '↔']], ['Name', 'Meaning', 'Example']),
   p('<b>Measuring:</b> place the protractor\'s centre on the corner (vertex), line up its zero with one arm and read where the other arm crosses the scale.')],
  ['Straight angle = 180°; full turn = 360°.', 'Complementary angles add to 90°; supplementary to 180°.', 'Reflex angles are between 180° and 360°.'],
  None, None, ['Reading the wrong scale on the protractor.', 'Thinking longer arms make a bigger angle.'])),
 ('number-play', 3, 'Number Play', 'Fun with digits, sums, place value and estimation.', lesson(
  'Playing with digits shows how place value works and builds number sense.',
  [p('<b>Biggest and smallest:</b> with the digits 5, 0, 8, 3, the largest 4-digit number is 8530 and the smallest is 3058 (zero cannot go first).'),
   fig(340, 90, numline(0, 10, [(3, 'odd', OR), (4, 'even', BL)]), 'Number line from 0 to 10', 'Numbers alternate odd, even, odd, even along the line.'),
   p('<b>Collatz game:</b> pick any number. If even, halve it; if odd, multiply by 3 and add 1. Keep going. Every number anyone has tried ends at 1! (7 → 22 → 11 → 34 → 17 → … → 1)')],
  ['The sum of two odd numbers is even.', 'Estimate by rounding: 498 + 302 is about 500 + 300 = 800.', 'A palindrome reads the same both ways: 121, 3443.'],
  None, None, ['Putting 0 first in a number.', 'Rounding 450 down to 400 (it rounds up to 500).'])),
 ('data-handling', 4, 'Data Handling and Presentation', 'Collecting, organising and showing data with tallies, pictographs and bar graphs.', lesson(
  'Data are collected facts; arranging them in tables and pictures makes them easy to understand.',
  [fig(320, 150, '<g font-size="13">' + ''.join(f'<text x="10" y="{30 + i * 30}" font-weight="700">{n}</text><text x="80" y="{30 + i * 30}">{"🍎" * v}</text>' for i, (n, v) in enumerate([('Mon', 4), ('Tue', 6), ('Wed', 3), ('Thu', 5)])) + '</g><text x="10" y="146" font-size="11">Each 🍎 = 10 apples sold</text>',
    'Pictograph of apples sold on four days', 'A pictograph: Tuesday had 6 × 10 = 60 apples sold, the most.'),
   T([['Tally marks', 'counting quickly', '𝍸 = 5'], ['Pictograph', 'showing counts with pictures', 'each picture = a fixed number'], ['Bar graph', 'comparing amounts', 'bar heights on a scale']], ['Tool', 'Good for', 'Note'])],
  ['Always give a graph a title and labels.', 'Choose a scale that fits the largest value.', 'Tallies are drawn in groups of five.'],
  None, None, ['Forgetting the key in a pictograph.', 'Using bars of different widths.'])),
 ('prime-time', 5, 'Prime Time', 'Factors, multiples, primes and composite numbers.', lesson(
  'A prime number has exactly two factors, 1 and itself; every other number above 1 can be built by multiplying primes.',
  [fig(320, 140, ''.join(f'<rect x="{10 + ((n - 1) % 10) * 30}" y="{10 + ((n - 1) // 10) * 30}" width="28" height="28" rx="4" fill="{GR if all(n % d for d in range(2, n)) and n > 1 else "none"}" fill-opacity=".45" stroke="currentColor" stroke-opacity=".3"/><text x="{24 + ((n - 1) % 10) * 30}" y="{29 + ((n - 1) // 10) * 30}" text-anchor="middle" font-size="11">{n}</text>' for n in range(1, 41)),
    'Numbers 1 to 40 with primes highlighted', 'Primes up to 40: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37. 1 is neither prime nor composite.'),
   p('<b>Sieve of Eratosthenes:</b> cross out 1, then every multiple of 2 (except 2), then of 3, then of 5, and so on. The numbers left are primes.'),
   p('<b>Co-prime numbers</b> share no common factor except 1, like 8 and 15.')],
  ['2 is the only even prime.', 'Factors divide a number exactly; multiples are the number times 1, 2, 3 …', 'Every composite number can be written as a product of primes.'],
  None, ('Find all factors of 36.', 'Pair them: 1 × 36, 2 × 18, 3 × 12, 4 × 9, 6 × 6.', 'Factors: 1, 2, 3, 4, 6, 9, 12, 18, 36.'),
  ['Calling 1 a prime.', 'Mixing up factors and multiples.'])),
 ('perimeter-area', 6, 'Perimeter and Area', 'Distance around a shape and space inside it.', lesson(
  'Perimeter is the length of the boundary; area is how many unit squares cover the inside.',
  [fig(320, 140, ''.join(f'<rect x="{30 + i * 25}" y="{20 + j * 25}" width="25" height="25" fill="{BL}" fill-opacity=".25" stroke="{BL}"/>' for i in range(6) for j in range(4)) + f'<rect x="30" y="20" width="150" height="100" fill="none" stroke="{OR}" stroke-width="4"/><text x="196" y="60" font-size="12" font-weight="700">area = 6 × 4 = 24 squares</text><text x="196" y="84" font-size="12" font-weight="700" fill="{OR}">perimeter = 6+4+6+4 = 20</text>',
    'A 6 by 4 rectangle on a grid', 'Count the squares inside for area; count the unit lengths around for perimeter.'),
   T([['Rectangle', '2 × (length + breadth)', 'length × breadth'], ['Square', '4 × side', 'side × side'], ['Triangle', 'sum of three sides', '½ × base × height']], ['Shape', 'Perimeter', 'Area'])],
  ['Perimeter is in cm or m; area is in cm² or m².', 'Shapes with the same area can have different perimeters.', 'A triangle is half of a rectangle.'],
  None, ('A square garden has side 12 m. Find the length of fencing needed.', 'Perimeter = 4 × 12.', '= 48 m.'),
  ['Adding only two sides for perimeter.', 'Giving area in cm instead of cm².'])),
 ('fractions', 7, 'Fractions', 'Parts of a whole, equivalent fractions, and comparing and adding fractions.', lesson(
  'A fraction shows equal parts of a whole: the bottom number says how many parts, the top says how many we take.',
  [fig(340, 120, ''.join(f'<rect x="{20 + i * 75}" y="20" width="75" height="34" fill="{OR if i < 1 else "none"}" fill-opacity=".55" stroke="currentColor"/>' for i in range(4)) + ''.join(f'<rect x="{20 + i * 37.5}" y="66" width="37.5" height="34" fill="{OR if i < 2 else "none"}" fill-opacity=".55" stroke="currentColor"/>' for i in range(8)) + '<text x="324" y="42" font-weight="700">1/4</text><text x="324" y="88" font-weight="700">2/8</text>',
    'Strips showing one quarter equals two eighths', 'Equivalent fractions: 1/4 = 2/8. Same amount, cut into more pieces.'),
   p('<b>Comparing:</b> with the same denominator, compare tops (3/7 > 2/7). Otherwise, make denominators equal first: 2/3 = 8/12 and 3/4 = 9/12, so 3/4 is bigger.'),
   p('<b>Adding:</b> only add when the pieces are the same size: 1/5 + 2/5 = 3/5. For 1/2 + 1/3, use sixths: 3/6 + 2/6 = 5/6.')],
  ['Numerator on top, denominator below.', 'Proper fraction: top smaller than bottom; improper: top bigger (7/4 = 1¾).', 'Simplest form: divide top and bottom by their HCF.'],
  None, None, ['Adding denominators: 1/2 + 1/3 ≠ 2/5.', 'Thinking 1/8 > 1/4 because 8 > 4.'])),
 ('constructions', 8, 'Playing with Constructions', 'Drawing circles, squares and rectangles with ruler and compass.', lesson(
  'With a ruler and compass we can draw exact shapes: the compass keeps every point at the same distance from the centre.',
  [fig(320, 160, f'''<circle cx="90" cy="80" r="60" fill="none" stroke="{BL}" stroke-width="2.5"/><circle cx="90" cy="80" r="3"/><path d="M90 80L150 80" stroke="{OR}" stroke-width="2"/><text x="108" y="74" font-size="12" font-weight="700" fill="{OR}">radius</text>
<path d="M200 130H300V30H200Z" fill="{GR}" fill-opacity=".15" stroke="{GR}" stroke-width="2.5"/><path d="M200 118h12v12M288 130v-12h12" fill="none" stroke="{GR}"/><text x="220" y="150" font-size="12" font-weight="700">square: 4 equal sides, 4 right angles</text>''',
    'A circle with its radius, and a square', 'Every point on a circle is the same distance (the radius) from the centre.'),
   p('<b>Drawing a rectangle 6 cm × 4 cm:</b> draw a 6 cm base; at each end make a 90° angle; mark 4 cm up each side; join the tops. Check that the diagonals are equal.'),
   p('<b>Designs:</b> overlapping circles of the same radius make flower patterns, rangoli designs and the "seed of life".')],
  ['Diameter = 2 × radius.', 'All radii of a circle are equal.', 'A rectangle\'s diagonals are equal; a square\'s also meet at 90°.'],
  None, None, ['Changing the compass width while drawing.', 'Measuring from the 1 cm mark on the ruler instead of 0.'])),
 ('symmetry', 9, 'Symmetry', 'Line symmetry and rotational symmetry in shapes and designs.', lesson(
  'A shape has line symmetry if it can be folded so both halves match, and rotational symmetry if it looks the same after a turn.',
  [fig(340, 130, f'''<path d="M60 20L100 110H20Z" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/><path d="M60 10V120" stroke="{PK}" stroke-dasharray="5 4" stroke-width="2"/>
<path d="M150 20H230V100H150Z" fill="{OR}" fill-opacity=".3" stroke="{OR}" stroke-width="2"/><path d="M190 10V110M140 60H240M145 15L235 105M235 15L145 105" stroke="{PK}" stroke-dasharray="5 4" stroke-width="1.5"/>
<path d="M290 30L300 60L330 60L306 78L316 108L290 90L264 108L274 78L250 60L280 60Z" fill="{GR}" fill-opacity=".35" stroke="{GR}" stroke-width="2"/>
<g font-size="11" font-weight="700"><text x="20" y="128">isosceles: 1 line</text><text x="150" y="128">square: 4 lines</text><text x="254" y="128">star: 5 lines</text></g>''',
    'Lines of symmetry of an isosceles triangle, a square and a star', 'Dashed lines show where each shape folds into two matching halves.'),
   T([['Equilateral triangle', '3', '3 (120° turns)'], ['Square', '4', '4 (90° turns)'], ['Rectangle', '2', '2 (180° turns)'], ['Circle', 'infinitely many', 'any angle'], ['Letter Z', '0', '2']], ['Shape', 'Lines of symmetry', 'Rotational order'])],
  ['Many rangoli, kolam and temple designs are symmetric.', 'The letters A, H, M, O, T, U, V, W, X, Y have a vertical line of symmetry.', 'A regular polygon with n sides has n lines of symmetry.'],
  None, None, ['Thinking a rectangle\'s diagonals are lines of symmetry.', 'Mixing up line and rotational symmetry.'])),
 ('other-side-zero', 10, 'The Other Side of Zero', 'Negative numbers, the number line, and adding and subtracting integers.', lesson(
  'Numbers below zero are negative; together with zero and positive numbers they form the integers.',
  [fig(340, 90, numline(-5, 5, [(-3, '−3 °C', BL), (4, '+4 °C', OR)]), 'Number line from −5 to 5 with temperatures marked', 'From −3 °C to +4 °C the temperature rises by 7 degrees.'),
   p('<b>Real life:</b> floors below ground in a building (−1, −2), temperatures in Ladakh in winter, and money owed are all negative numbers.'),
   p('<b>Adding on the number line:</b> start at the first number; move right to add a positive, left to add a negative. −2 + 5 = 3; 3 + (−7) = −4.')],
  ['Every positive number has an opposite: 5 and −5 add to 0.', 'Further right on the number line means bigger: −2 > −8.', 'Subtracting a number is adding its opposite.'],
  None, ('Find −4 − 3.', 'Start at −4 and move 3 to the left.', 'Answer: −7.'),
  ['Thinking −8 is bigger than −2.', 'Moving the wrong way on the number line for negatives.'])),
]

SCIENCE = [
 ('world-of-science', 1, 'The Wonderful World of Science', 'Science starts with curiosity: observing, asking and finding out.', lesson(
  'Science is a way of finding out about the world by observing carefully, asking questions and testing ideas.',
  [flowfig(['notice', 'wonder|why?', 'guess', 'test', 'learn'], [BL, PU, OR, GR, PK], 'The cycle of finding out', 'Every answer can lead to a new question.'),
   p('Questions like "Why does a ball fall down?" or "Why do leaves change colour?" are where science begins. You are already a scientist when you ask "why?" and try to find out.')],
  ['Use your senses and simple tools to observe.', 'Record what you see honestly.', 'Science is everywhere: kitchen, garden, playground.'],
  None, None, ['Thinking science is only done in labs.', 'Giving up when the first guess is wrong.'])),
 ('diversity', 2, 'Diversity in the Living World', 'The variety of plants and animals, and how we group them.', lesson(
  'Living things come in a huge variety, and grouping them by similar features helps us study them.',
  [T([['Herbs', 'small, soft green stem', 'tulsi, mint, wheat'], ['Shrubs', 'bushy, hard stem branching near the ground', 'rose, hibiscus'], ['Trees', 'tall, thick woody trunk', 'mango, neem'], ['Climbers', 'weak stem, climb with support', 'money plant, pea'], ['Creepers', 'weak stem, spread on ground', 'pumpkin, watermelon']], ['Plant type', 'Feature', 'Examples']),
   fig(340, 120, f'''<path d="M50 100V40" stroke="{GR}" stroke-width="3"/>{''.join(f'<path d="M50 {50 + i * 12}l-16 -8M50 {50 + i * 12}l16 -8" stroke="{GR}" stroke-width="2"/>' for i in range(4))}<text x="20" y="118" font-size="11" font-weight="700">parallel veins (grass)</text>
<path d="M220 100V40" stroke="{GR}" stroke-width="3"/>{''.join(f'<path d="M220 {50 + i * 12}q-20 -4 -28 -14M220 {50 + i * 12}q20 -4 28 -14" stroke="{GR}" stroke-width="2" fill="none"/>' for i in range(4))}<path d="M206 56l-6 -6M234 70l6 -6" stroke="{GR}"/><text x="180" y="118" font-size="11" font-weight="700">net-like veins (mango)</text>''',
    'Parallel venation and reticulate venation in leaves', 'Leaves with parallel veins usually have fibrous roots; leaves with net-like veins usually have a taproot.'),
   p('Animals can be grouped by where they live (land, water, both), what they eat, or whether they have a backbone.')],
  ['Habitat: the place where a living thing lives.', 'Adaptations help living things survive in their habitat (a camel\'s hump, a fish\'s gills).', 'Protecting biodiversity keeps nature healthy.'],
  None, None, ['Calling all small plants "herbs" without checking the stem.', 'Thinking whales are fish.'])),
 ('mindful-eating', 3, 'Mindful Eating: A Path to a Healthy Body', 'Nutrients, a balanced diet, and healthy eating habits.', lesson(
  'Food gives us nutrients for energy, growth and protection, so a balanced plate with variety keeps us healthy.',
  [fig(260, 220, f'''<circle cx="130" cy="110" r="95" fill="none" stroke="currentColor" stroke-width="3"/>{''.join(f'<path d="M130 110L{130 + 95 * __import__("math").cos(a0):.1f} {110 + 95 * __import__("math").sin(a0):.1f}A95 95 0 0 1 {130 + 95 * __import__("math").cos(a1):.1f} {110 + 95 * __import__("math").sin(a1):.1f}Z" fill="{c}" fill-opacity=".45" stroke="#fff"/>' for a0, a1, c in [(-1.57, 0.31, GR), (0.31, 1.88, '#fab005'), (1.88, 3.45, OR), (3.45, 4.71, BL)])}
<g font-size="12" font-weight="700" text-anchor="middle"><text x="175" y="70">vegetables</text><text x="170" y="165">grains</text><text x="85" y="160">proteins</text><text x="90" y="70">fruits, milk</text></g>''',
    'A balanced plate divided into vegetables, grains, proteins, and fruits and milk', 'A balanced plate: plenty of vegetables and grains, some protein foods, plus fruits and milk products.'),
   T([['Carbohydrates', 'energy', 'rice, roti, potato'], ['Proteins', 'growth and repair', 'dal, eggs, milk, paneer'], ['Fats', 'stored energy', 'ghee, oil, nuts'], ['Vitamins and minerals', 'protection from disease', 'fruits, vegetables'], ['Fibre and water', 'digestion', 'whole grains, vegetables']], ['Nutrient', 'Job', 'Sources']),
   p('<b>Tests:</b> iodine turns starch blue-black; copper sulphate and caustic soda turn protein violet; fat leaves an oily patch on paper.')],
  ['Millets like ragi and bajra are rich in fibre and minerals.', 'Eat slowly and stop when full (mindful eating).', 'Lack of nutrients causes deficiency diseases (scurvy from low vitamin C).'],
  None, None, ['Skipping breakfast.', 'Thinking fats should be avoided completely: we need a little.'])),
 ('magnets', 4, 'Exploring Magnets', 'Magnetic materials, poles, attraction and repulsion, and the compass.', lesson(
  'Every magnet has a north and a south pole; unlike poles attract, like poles repel.',
  [fig(340, 110, f'''<rect x="20" y="20" width="60" height="26" fill="{PK}"/><rect x="80" y="20" width="60" height="26" fill="{BL}"/><text x="50" y="38" text-anchor="middle" fill="#fff" font-weight="700">N</text><text x="110" y="38" text-anchor="middle" fill="#fff" font-weight="700">S</text>
<rect x="190" y="20" width="60" height="26" fill="{PK}"/><rect x="250" y="20" width="60" height="26" fill="{BL}"/><text x="220" y="38" text-anchor="middle" fill="#fff" font-weight="700">N</text><text x="280" y="38" text-anchor="middle" fill="#fff" font-weight="700">S</text>
<rect x="20" y="64" width="60" height="26" fill="{PK}"/><rect x="80" y="64" width="60" height="26" fill="{BL}"/><text x="50" y="82" text-anchor="middle" fill="#fff" font-weight="700">N</text><text x="110" y="82" text-anchor="middle" fill="#fff" font-weight="700">S</text>
<rect x="160" y="64" width="60" height="26" fill="{BL}"/><rect x="220" y="64" width="60" height="26" fill="{PK}"/><text x="190" y="82" text-anchor="middle" fill="#fff" font-weight="700">S</text><text x="250" y="82" text-anchor="middle" fill="#fff" font-weight="700">N</text>
<text x="150" y="40" font-size="11" font-weight="700" fill="{GR}">attract →←</text><text x="290" y="82" font-size="11" font-weight="700" fill="{PK}">←→ repel</text>''',
    'Magnets attracting when unlike poles face and repelling when like poles face', 'S facing N: attract. S facing S: repel.'),
   p('<b>Compass:</b> a freely hanging magnet always points north–south. Travellers and sailors used this to find directions.'),
   p('<b>Magnetic materials:</b> iron, nickel and cobalt are attracted. Plastic, wood, paper, aluminium and copper are not.')],
  ['Magnetic force is strongest at the poles.', 'You can make a magnet by stroking an iron nail with a magnet in one direction.', 'Heating, dropping or hammering can weaken a magnet.'],
  None, None, ['Thinking all metals are magnetic.', 'Saying a magnet has only one pole if you cut it: each piece gets two poles.'])),
 ('length-motion', 5, 'Measurement of Length and Motion', 'Units, measuring correctly, and kinds of motion.', lesson(
  'To measure means to compare with a standard unit; the metre is the standard unit of length.',
  [fig(340, 90, ''.join(f'<path d="M{20 + i * 30} 30v{20 if i % 5 == 0 else 12}" stroke="currentColor"/>' for i in range(11)) + '<path d="M20 30H320" stroke="currentColor" stroke-width="2"/>' + ''.join(f'<text x="{20 + i * 150}" y="68" font-size="11" text-anchor="middle">{i * 5}</text>' for i in range(3)) + f'<path d="M80 22V10M200 22V10" stroke="{PK}" stroke-width="2"/><text x="96" y="14" font-size="11" font-weight="700" fill="{PK}">length = 6 − 2 = 4 cm</text>',
    'Ruler measuring an object from 2 cm to 6 cm', 'If the ruler\'s zero is broken, start at another mark and subtract.'),
   T([['10 mm', '1 cm'], ['100 cm', '1 m'], ['1000 m', '1 km']], ['Small unit', 'Equals']),
   p('<b>Motion:</b> straight-line (a car on a straight road), circular (a fan blade), periodic (a swing that repeats). Hand spans and footsteps differ between people, which is why we need standard units.')],
  ['Keep your eye straight above the mark to avoid errors.', 'Use a thread to measure curved lines.', 'The SI unit of length is the metre (m).'],
  None, None, ['Starting the measurement at 1 instead of 0.', 'Looking at the scale from an angle.'])),
 ('materials', 6, 'Materials Around Us', 'Properties of materials and why we choose them for objects.', lesson(
  'We choose materials for objects because of their properties: hard or soft, transparent or opaque, soluble or not.',
  [T([['Hardness', 'iron is hard, cotton is soft', 'tools vs pillows'], ['Transparency', 'glass is transparent, wood opaque', 'windows vs doors'], ['Lustre', 'metals are shiny', 'jewellery'], ['Floats or sinks', 'wood floats, iron sinks', 'boats need special shapes'], ['Soluble in water', 'salt dissolves, sand does not', 'cooking']], ['Property', 'Example', 'Use']),
   p('<b>Why is a pot made of metal but its handle of plastic?</b> Metal conducts heat to cook food; plastic does not, so we can hold it.')],
  ['Materials can be natural (wood, cotton) or made by people (plastic, glass).', 'Choosing reusable materials reduces waste.'],
  None, None, ['Thinking heavy things always sink (big ships float).', 'Calling every shiny thing a metal.'])),
 ('temperature', 7, 'Temperature and its Measurement', 'Hot and cold, thermometers, and the Celsius scale.', lesson(
  'Temperature tells how hot or cold something is, and we measure it with a thermometer in degrees Celsius (°C).',
  [fig(200, 230, f'''<rect x="80" y="20" width="24" height="170" rx="12" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="92" cy="200" r="20" fill="{PK}"/><rect x="88" y="100" width="8" height="100" fill="{PK}"/>
{''.join(f'<path d="M104 {180 - i * 16}h12" stroke="currentColor"/><text x="122" y="{184 - i * 16}" font-size="11">{i * 10}</text>' for i in range(11))}<text x="10" y="104" font-size="11" font-weight="700">37 °C</text>''',
    'Thermometer with a red column reaching about 37 degrees', 'Normal body temperature is about 37 °C.'),
   T([['Water freezes', '0 °C'], ['Normal body temperature', 'about 37 °C'], ['Water boils', '100 °C'], ['Hot summer day in India', 'about 40–45 °C']], ['Event', 'Temperature']),
   p('A <b>clinical thermometer</b> reads 35–42 °C for the body; a <b>laboratory thermometer</b> reads a much wider range, about −10 to 110 °C. Digital thermometers are safer than mercury ones.')],
  ['Touch can mislead: a metal bench feels colder than a wooden one at the same temperature.', 'Shake down a clinical thermometer before use.', 'Read at eye level.'],
  None, None, ['Using a clinical thermometer to measure boiling water.', 'Judging temperature by touch.'])),
 ('states-of-water', 8, 'A Journey through States of Water', 'Ice, water and vapour, and the water cycle.', lesson(
  'Water can be solid (ice), liquid (water) or gas (vapour), and heating or cooling changes it from one state to another.',
  [fig(340, 140, f'''<g text-anchor="middle" font-weight="700"><rect x="10" y="40" width="80" height="50" rx="10" fill="{BL}" fill-opacity=".3"/><text x="50" y="70">ice</text><rect x="130" y="40" width="80" height="50" rx="10" fill="{BL}" fill-opacity=".55"/><text x="170" y="70">water</text><rect x="250" y="40" width="80" height="50" rx="10" fill="#adb5bd" fill-opacity=".45"/><text x="290" y="70">vapour</text></g>
<path d="M92 55H126M212 55H246" stroke="{PK}" stroke-width="2"/><path d="M120 50l6 5-6 5M240 50l6 5-6 5" fill="none" stroke="{PK}" stroke-width="2"/><path d="M126 78H92M246 78H212" stroke="{BL}" stroke-width="2"/><path d="M98 73l-6 5 6 5M218 73l-6 5 6 5" fill="none" stroke="{BL}" stroke-width="2"/>
<g font-size="10" text-anchor="middle"><text x="110" y="34" fill="{PK}">melting</text><text x="230" y="34" fill="{PK}">evaporation</text><text x="110" y="104" fill="{BL}">freezing</text><text x="230" y="104" fill="{BL}">condensation</text></g><text x="10" y="132" font-size="11">red: heating · blue: cooling</text>''',
    'Ice melting to water and evaporating to vapour, and cooling back', 'Heating moves right; cooling moves left.'),
   flowfig(['sea and|lakes', 'evaporation', 'clouds|(condensation)', 'rain|(precipitation)', 'rivers back|to sea'], [BL, PK, '#868e96', BL, GR], 'The water cycle', 'The Sun powers the water cycle, which keeps fresh water moving around Earth.')],
  ['Evaporation is faster on hot, windy, dry days.', 'Water droplets on a cold glass come from vapour in the air.', 'The total water on Earth stays almost the same.'],
  None, None, ['Saying the droplets on a cold glass leak through it.', 'Thinking clouds are made of vapour (they are tiny droplets).'])),
 ('separation', 9, 'Methods of Separation in Everyday Life', 'Handpicking, sieving, winnowing, filtering and more.', lesson(
  'We separate mixtures to get the useful part or remove unwanted parts, choosing a method by how the parts differ.',
  [T([['Handpicking', 'small stones from rice', 'size, colour'], ['Threshing', 'grain from stalks', 'beating loosens grain'], ['Winnowing', 'husk from grain', 'wind blows lighter husk away'], ['Sieving', 'bran from flour', 'size of particles'], ['Sedimentation and decantation', 'mud from water', 'heavy particles settle'], ['Filtration', 'tea leaves from tea', 'solid does not pass'], ['Evaporation', 'salt from sea water', 'water leaves, salt stays']], ['Method', 'Example', 'Based on']),
   fig(300, 130, f'''<path d="M60 40Q150 10 240 40" stroke="currentColor" stroke-width="3" fill="none"/>{''.join(f'<circle cx="{150 + (i % 4 - 1.5) * 10}" cy="{60 + i * 6}" r="3" fill="#a0522d"/>' for i in range(8))}{''.join(f'<path d="M{180 + i * 18} {54 + i * 4}l8 -2" stroke="#e9c46a" stroke-width="3"/>' for i in range(5))}
<text x="250" y="60" font-size="11">wind</text><path d="M290 70H246" stroke="currentColor" stroke-width="2"/><path d="M253 65l-7 5 7 5" fill="none" stroke="currentColor" stroke-width="2"/><text x="100" y="124" font-size="11" font-weight="700">grain falls straight down; husk blows away</text>''',
    'Winnowing: grain falls while lighter husk is carried by wind', 'Winnowing uses wind to separate light husk from heavier grain.')],
  ['Sometimes we use two methods one after another.', 'Loading: alum helps mud settle faster in water.', 'Separation helps us get clean water and food.'],
  None, None, ['Trying to filter dissolved salt.', 'Using sieving when particles are the same size.'])),
 ('living-creatures', 10, 'Living Creatures: Exploring their Characteristics', 'What makes something alive: growth, breathing, response and more.', lesson(
  'Living things grow, need food, breathe, respond to their surroundings, reproduce, get rid of waste and eventually die.',
  [T([['Grow', 'a seed becomes a tree'], ['Need food', 'plants make it; animals eat'], ['Breathe (respire)', 'take in air, release energy'], ['Respond', 'touch-me-not leaves fold'], ['Reproduce', 'make more of their kind'], ['Excrete', 'remove waste']], ['Living things…', 'Example']),
   fig(340, 100, flow(['seed', 'seedling', 'plant', 'flower|and fruit'], [OR, GR, GR, PK], w=340), 'Life cycle of a plant', 'A seed grows into a plant that makes flowers and fruits with new seeds.'),
   p('<b>Is a seed alive?</b> It shows no signs of life until it gets water, air and warmth; then it germinates. It was alive but resting (dormant).')],
  ['Non-living things like a stone do not grow, breathe or reproduce.', 'A car moves and uses fuel but is not alive.', 'The life cycle of a frog: egg → tadpole → froglet → frog.'],
  None, None, ['Calling anything that moves "living".', 'Thinking plants do not breathe.'])),
 ('natures-treasures', 11, "Nature's Treasures", 'Natural resources: air, water, soil, forests, minerals, and using them wisely.', lesson(
  'Nature gives us air, water, soil, forests and minerals; some renew themselves, others can run out, so we must use them carefully.',
  [T([['Renewable', 'sunlight, wind, water, forests (if replanted)', 'can be replaced naturally'], ['Non-renewable', 'coal, petroleum, natural gas, minerals', 'took millions of years to form']], ['Type', 'Examples', 'Why']),
   p('<b>Reduce, reuse, recycle:</b> switch off fans and lights, close taps, carry a cloth bag, repair instead of throwing away, and separate waste for recycling.'),
   p('Sacred groves and community forests in India have protected trees and wildlife for centuries.')],
  ['Air: oxygen to breathe, wind energy.', 'Soil takes hundreds of years to form.', 'Solar and wind power do not pollute the air.'],
  None, None, ['Thinking water will never run out.', 'Believing small savings do not matter.'])),
 ('beyond-earth', 12, 'Beyond Earth', 'Stars, planets, the Moon and the solar system.', lesson(
  'Earth is one of eight planets going around the Sun, a star, and the Moon is Earth\'s natural satellite.',
  [fig(360, 120, f'<circle cx="20" cy="60" r="30" fill="#fab005"/>' + ''.join(f'<circle cx="{x}" cy="60" r="{r}" fill="{c}"/><text x="{x}" y="{96 if i % 2 else 30}" text-anchor="middle" font-size="9" font-weight="700">{n}</text>' for i, (x, r, c, n) in enumerate([(70, 3, '#adb5bd', 'Mercury'), (95, 5, '#e9c46a', 'Venus'), (122, 5, BL, 'Earth'), (147, 4, '#d9480f', 'Mars'), (195, 14, '#c9a66b', 'Jupiter'), (250, 12, '#e9c46a', 'Saturn'), (295, 8, '#74c0fc', 'Uranus'), (335, 8, '#4263eb', 'Neptune')])) + '<ellipse cx="250" cy="60" rx="20" ry="4" fill="none" stroke="#c9a66b" stroke-width="2"/>',
    'The Sun and eight planets in order (not to scale)', 'In order from the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. (Sizes and distances are not to scale.)'),
   p('<b>Stars vs planets:</b> stars make their own light; planets shine by reflecting sunlight and wander against the background of stars. Groups of stars that form patterns are constellations, such as Saptarishi (the Big Dipper).'),
   p('India\'s missions: Chandrayaan explored the Moon, Mangalyaan reached Mars in its first attempt, and Aditya-L1 studies the Sun.')],
  ['The Sun is the nearest star.', 'Jupiter is the largest planet; Mercury the smallest and closest to the Sun.', 'Artificial satellites help with weather, TV and GPS.'],
  None, None, ['Calling the Moon a planet.', 'Thinking stars disappear in the day (sunlight hides them).'])),
]
