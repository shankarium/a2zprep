"""Class 7 lessons: Ganita Prakash Parts I and II (Maths) and Curiosity (Science), NCERT. Original explanations."""
from schoollib import *

MBOOK = 'NCERT Ganita Prakash, Grade 7, Parts I and II'
SBOOK = 'NCERT Curiosity, Textbook of Science for Grade 7'

def pv(digits, labels, cap, label):
    n = len(digits); w = n * 64 + 20
    return fig(w, 100, ''.join(f'<rect x="{10 + i * 64}" y="10" width="58" height="42" rx="6" fill="{[PU, PK, BL, GR, OR, PU, PK, BL][i % 8]}" fill-opacity=".2" stroke="currentColor" stroke-opacity=".3"/><text x="{39 + i * 64}" y="38" text-anchor="middle" font-weight="700" font-size="18">{d}</text><text x="{39 + i * 64}" y="72" text-anchor="middle" font-size="10">{l}</text>' for i, (d, l) in enumerate(zip(digits, labels))), label, cap)

MATHS = [
 ('large-numbers', 1, 'Large Numbers Around Us', 'Reading, writing and estimating lakhs and crores.', lesson(
  'Big numbers become easy when we group digits: in India we use thousands, lakhs and crores.',
  [pv(list('34567890'), ['crore', 'ten lakh', 'lakh', 'ten thou.', 'thousand', 'hundred', 'ten', 'one'], '3,45,67,890 = 3 crore 45 lakh 67 thousand 8 hundred 90.', 'Indian place value chart for 3,45,67,890'),
   p('<b>Indian vs international commas:</b> 3,45,67,890 (Indian) = 34,567,890 (international) = 34.6 million. 1 lakh = 100 thousand; 1 crore = 100 lakh = 10 million.'),
   p('<b>Estimating:</b> round to a convenient place. India\'s population, about 1,45,00,00,000, is "about 145 crore" or "about 1.45 billion".')],
  ['10 lakh = 1 million; 1 crore = 10 million; 100 crore = 1 billion.', 'The value of a digit is 10 times the value of the same digit one place to its right.', 'Round up when the next digit is 5 or more.'],
  None, ('How many lakhs make 5 crore?', '1 crore = 100 lakh.', '5 crore = 500 lakh.'),
  ['Placing commas the international way when asked for the Indian way.', 'Confusing a million (10 lakh) with a crore.'])),
 ('arithmetic-expressions', 2, 'Arithmetic Expressions', 'Order of operations, brackets, and comparing expressions.', lesson(
  'When an expression has several operations, brackets come first, then multiplication and division, then addition and subtraction.',
  [fig(340, 90, f'<g font-size="12">{flow(["Brackets", "× and ÷|left to right", "+ and −|left to right"], [PU, BL, GR], w=340)}</g>', 'Order of operations', 'This order is often remembered as BODMAS.'),
   p('<b>Why it matters:</b> 6 + 4 × 5. Doing addition first gives 50 (wrong); multiplication first gives 26 (right). Everyone must follow the same rule so that one expression has one value.'),
   p('<b>Terms:</b> 12 − 3 × 2 + 8 has terms 12, −(3 × 2) and +8. Thinking of subtraction as adding a negative term makes rearranging easy.')],
  ['a + b = b + a and a × b = b × a (order does not matter).', 'a − b ≠ b − a and a ÷ b ≠ b ÷ a.', 'a × (b + c) = a × b + a × c (distributive).'],
  None, ('Evaluate 40 − 2 × (3 + 5) ÷ 4.', 'Brackets: 3 + 5 = 8.', '2 × 8 = 16; 16 ÷ 4 = 4; 40 − 4 = 36.'),
  ['Working strictly left to right without respecting × and ÷.', 'Dropping a minus sign when removing brackets: −(a + b) = −a − b.'])),
 ('beyond-point', 3, 'A Peek Beyond the Point', 'Decimals: tenths, hundredths, place value and comparing.', lesson(
  'Digits after the decimal point show parts of one: tenths, hundredths, thousandths.',
  [pv(['2', '.', '3', '5'], ['ones', 'point', 'tenths', 'hundredths'], '2.35 = 2 + 3/10 + 5/100.', 'Place value of 2.35'),
   fig(340, 70, numline(2, 3, [(2.35, '2.35', PK), (2.7, '2.7', OR)]), 'Number line from 2 to 3 with 2.35 and 2.7 marked', 'Between 2 and 3 lie 2.1, 2.2 … and between those even smaller steps.'),
   p('<b>Comparing:</b> line up the points and compare digit by digit from the left. 2.7 > 2.35 because 7 tenths > 3 tenths, even though 35 looks bigger than 7.')],
  ['0.5 = 5/10 = 1/2; 0.25 = 1/4; 0.75 = 3/4.', 'Adding zeros at the end does not change a decimal: 2.5 = 2.50.', 'Money and lengths use decimals: ₹12.50, 1.35 m.'],
  None, ('Add 4.7 and 3.85.', 'Write 4.70 + 3.85, lining up the points.', '= 8.55.'),
  ['Thinking 0.35 > 0.7 because 35 > 7.', 'Lining up the last digits instead of the decimal points.'])),
 ('letter-numbers', 4, 'Expressions using Letter-Numbers', 'Using letters for numbers to describe patterns and rules.', lesson(
  'A letter can stand for any number, so one expression like 3n + 2 can describe a whole pattern.',
  [fig(340, 110, ''.join(f'<g transform="translate({20 + k * 100} 10)">' + ''.join(f'<rect x="{i * 14}" y="{j * 14}" width="12" height="12" fill="{BL}" fill-opacity=".6"/>' for i in range(k + 1) for j in range(3)) + ''.join(f'<rect x="{(k + 1) * 14}" y="{j * 14}" width="12" height="12" fill="{OR}" fill-opacity=".7"/>' for j in range(2)) + f'<text x="0" y="66" font-size="11" font-weight="700">step {k + 1}: {3 * (k + 1) + 2}</text></g>' for k in range(3)),
    'Pattern of tiles growing by 3 each step', 'Each step adds a column of 3 blue tiles; the 2 orange tiles stay. Tiles at step n = 3n + 2.'),
   p('<b>Evaluating:</b> to find step 10, put n = 10: 3 × 10 + 2 = 32 tiles, without drawing anything.'),
   p('<b>Like terms</b> have the same letter part: 4a and 7a combine to 11a, but 4a and 7b cannot be combined.')],
  ['3n means 3 × n; n² means n × n.', 'Perimeter of a square of side s is 4s.', 'Expressions can be equal for all values (2(a + b) = 2a + 2b).'],
  None, ('Simplify 5x + 3 − 2x + 7.', 'x terms: 5x − 2x = 3x.', 'numbers: 3 + 7 = 10. Answer: 3x + 10.'),
  ['Writing 3n + 2 as 5n.', 'Combining unlike terms such as 2a + 3b = 5ab.'])),
 ('parallel-lines', 5, 'Parallel and Intersecting Lines', 'Angles formed when lines cross, and when a transversal cuts parallel lines.', lesson(
  'When a line crosses two parallel lines, it makes eight angles that come in only two sizes.',
  [fig(320, 190, f'''<path d="M20 60H300M20 140H300" stroke="currentColor" stroke-width="2.5"/><path d="M110 10L210 180" stroke="{OR}" stroke-width="2.5"/>
<path d="M139 60A12 12 0 0 1 152 62" stroke="{BL}" stroke-width="3" fill="none"/><path d="M186 140A12 12 0 0 1 199 142" stroke="{BL}" stroke-width="3" fill="none"/><path d="M127 46A12 12 0 0 0 126 60" stroke="{PK}" stroke-width="3" fill="none"/><path d="M175 126A12 12 0 0 0 174 140" stroke="{PK}" stroke-width="3" fill="none"/>
<text x="158" y="54" fill="{BL}" font-weight="700">a</text><text x="205" y="134" fill="{BL}" font-weight="700">a</text><text x="110" y="52" fill="{PK}" font-weight="700">b</text><text x="158" y="132" fill="{PK}" font-weight="700">b</text><text x="20" y="54" font-size="11">line 1</text><text x="20" y="134" font-size="11">line 2 (parallel)</text>''',
    'Two parallel lines cut by a transversal, with equal corresponding angles marked', 'Corresponding angles (same position) are equal. a + b = 180°.'),
   T([['Vertically opposite', 'equal'], ['Corresponding', 'equal'], ['Alternate interior', 'equal'], ['Co-interior (same side)', 'add to 180°'], ['Linear pair', 'add to 180°']], ['Angle pair', 'Rule'])],
  ['Parallel lines never meet and stay the same distance apart.', 'Perpendicular lines meet at 90°.', 'If corresponding angles are equal, the lines are parallel.'],
  None, ('One angle at a crossing is 65°. Find the other three.', 'Its linear pair: 180° − 65° = 115°.', 'Vertically opposite pairs: 65°, 115°, 65°, 115°.'),
  ['Thinking co-interior angles are equal.', 'Using parallel-line rules when the lines are not parallel.'])),
 ('number-play', 6, 'Number Play', 'Patterns, divisibility and puzzles with numbers.', lesson(
  'Numbers hide patterns: odd and even rules, digit sums and simple tests tell us a lot without long division.',
  [T([['odd + odd', 'even'], ['even + even', 'even'], ['odd + even', 'odd'], ['odd × odd', 'odd'], ['even × anything', 'even']], ['Combination', 'Result']),
   p('<b>Digit-sum trick:</b> a number is divisible by 3 (or 9) exactly when its digit sum is. 7,341: 7 + 3 + 4 + 1 = 15, divisible by 3 but not 9, so 7,341 ÷ 3 = 2,447.'),
   p('<b>Kaprekar\'s puzzle:</b> take any 4-digit number (not all digits the same), arrange the digits largest-first and smallest-first, subtract, and repeat. You always reach 6174 within 7 steps.')],
  ['Divisible by 2: last digit even. By 5: ends in 0 or 5. By 10: ends in 0.', 'Divisible by 4: last two digits divisible by 4.', 'The sum of two consecutive numbers is always odd.'],
  None, None, ['Using the last digit to test for 3.', 'Assuming a pattern always continues without checking.'])),
 ('three-lines', 7, 'A Tale of Three Intersecting Lines', 'Triangles: kinds, angle sum, and which side lengths are possible.', lesson(
  'Three lines that cross in pairs make a triangle, whose angles always add up to 180°.',
  [fig(340, 150, f'''<path d="M30 130L170 130L100 30Z" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2.5"/><path d="M48 130A18 18 0 0 0 41 115" fill="none" stroke="{PK}" stroke-width="3"/><path d="M152 130A18 18 0 0 1 160 116" fill="none" stroke="{GR}" stroke-width="3"/><path d="M92 42A14 14 0 0 0 108 42" fill="none" stroke="{OR}" stroke-width="3"/>
<path d="M200 130H330" stroke="currentColor" stroke-width="2"/><path d="M265 130L265 130" /><path d="M265 130m-50 0a50 50 0 0 1 100 0" fill="none" stroke="currentColor" stroke-dasharray="3 3"/><path d="M265 130L230 95" stroke="{PK}" stroke-width="3"/><path d="M265 130L300 95" stroke="{GR}" stroke-width="3"/><text x="215" y="148" font-size="11">corners make 180°</text>''',
    'A triangle with three coloured angles that fit together on a straight line', 'Tear off the three corners and place them side by side: they form a straight angle, 180°.'),
   T([['Equilateral', 'all sides equal, all angles 60°'], ['Isosceles', 'two sides equal, two angles equal'], ['Scalene', 'no sides equal'], ['Right-angled', 'one angle 90°'], ['Obtuse-angled', 'one angle more than 90°']], ['Triangle', 'Property']),
   p('<b>Triangle inequality:</b> any two sides together must be longer than the third. Sticks of 3, 4 and 9 cm cannot make a triangle, because 3 + 4 < 9.')],
  ['Exterior angle = sum of the two opposite interior angles.', 'The longest side faces the biggest angle.'],
  ['Angle sum of a triangle = 180°'],
  ('Two angles of a triangle are 48° and 77°. Find the third.', '48° + 77° = 125°.', 'Third angle = 180° − 125° = 55°.'),
  ['Forgetting the triangle inequality.', 'Thinking a triangle can have two right angles.'])),
 ('working-fractions', 8, 'Working with Fractions', 'Multiplying and dividing fractions, and fractions of quantities.', lesson(
  'Multiplying fractions means taking a part of a part; dividing by a fraction is the same as multiplying by its reciprocal.',
  [fig(300, 170, ''.join(f'<rect x="{30 + i * 40}" y="{20 + j * 40}" width="40" height="40" fill="{OR if i < 2 and j < 2 else (BL if i < 2 else "none")}" fill-opacity="{.65 if i < 2 and j < 2 else .25}" stroke="currentColor" stroke-opacity=".4"/>' for i in range(3) for j in range(3)) + '<text x="160" y="60" font-size="12" font-weight="700">2/3 of the width</text><text x="160" y="80" font-size="12" font-weight="700">× 2/3 of the height</text><text x="160" y="104" font-size="12" font-weight="700" fill="#e8590c">= 4/9 of the square</text>',
    'Grid showing two thirds of two thirds as four ninths', '2/3 × 2/3 = 4/9: the overlap is 4 of the 9 small squares.'),
   p('<b>Dividing:</b> how many halves are in 3? Six. So 3 ÷ 1/2 = 3 × 2 = 6. Flip the second fraction and multiply.')],
  ['a/b × c/d = ac/bd.', 'a/b ÷ c/d = a/b × d/c.', '"of" means multiply: 3/4 of 40 = 30.', 'Simplify before multiplying to keep numbers small.'],
  None, ('Find 2/5 ÷ 4/15.', 'Flip: 2/5 × 15/4.', '= 30/20 = 3/2 = 1½.'),
  ['Flipping the first fraction instead of the second.', 'Adding denominators when multiplying.'])),
 ('geometric-twins', 'II.1', 'Geometric Twins', 'Congruent figures and the tests for congruent triangles.', lesson(
  'Two figures are congruent when one fits exactly on the other: same shape and same size.',
  [fig(320, 140, f'''<path d="M20 120L120 120L50 40Z" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2.5"/><path d="M180 120L280 120L210 40Z" fill="{OR}" fill-opacity=".25" stroke="{OR}" stroke-width="2.5"/>
<g font-size="12" font-weight="700"><text x="10" y="134">A</text><text x="122" y="134">B</text><text x="44" y="34">C</text><text x="170" y="134">P</text><text x="282" y="134">Q</text><text x="204" y="34">R</text></g>''',
    'Two congruent triangles ABC and PQR', '△ABC ≅ △PQR: A matches P, B matches Q, C matches R.'),
   T([['SSS', 'three sides equal'], ['SAS', 'two sides and the angle between them'], ['ASA', 'two angles and the side between them'], ['RHS', 'right angle, hypotenuse and one side']], ['Test', 'What must match']),
   p('<b>Not a test:</b> AAA (three equal angles) only gives the same shape, not the same size. SSA does not always work either.')],
  ['Corresponding parts of congruent triangles are equal (CPCT).', 'The order of letters shows which parts match.', 'Two coins of the same value, or photocopies at 100%, are congruent.'],
  None, None, ['Writing the letters in the wrong order.', 'Using AAA as a congruence test.'])),
 ('integers', 'II.2', 'Operations with Integers', 'Adding, subtracting, multiplying and dividing positive and negative numbers.', lesson(
  'Negative numbers sit to the left of zero, and a few sign rules handle every operation.',
  [fig(340, 70, numline(-5, 5, [(-3, '−3', BL), (2, '+2', OR)]), 'Number line from −5 to 5', 'Moving right adds; moving left subtracts. −3 + 5 = 2.'),
   T([['+ × +', '+', '3 × 4 = 12'], ['− × −', '+', '(−3) × (−4) = 12'], ['+ × −', '−', '3 × (−4) = −12'], ['− ÷ +', '−', '(−12) ÷ 4 = −3']], ['Signs', 'Result', 'Example']),
   p('<b>Subtracting a negative</b> is adding: 5 − (−3) = 5 + 3 = 8. Think of removing a debt: your money goes up.')],
  ['Temperatures below zero, depths below sea level and debts use negatives.', 'The sum of a number and its opposite is 0.'],
  None, ('Find (−6) × 3 − (−8).', '(−6) × 3 = −18.', '−18 − (−8) = −18 + 8 = −10.'),
  ['Thinking −3 is greater than −1.', 'Applying the multiplication sign rule to addition.'])),
 ('common-ground', 'II.3', 'Finding Common Ground', 'Common factors and multiples: HCF and LCM in real problems.', lesson(
  'The HCF is the biggest number that divides two numbers; the LCM is the smallest number both divide.',
  [fig(320, 160, f'''<g transform="translate(0 6)"><circle cx="120" cy="80" r="64" fill="{BL}" fill-opacity=".12" stroke="{BL}" stroke-width="2"/><circle cx="200" cy="80" r="64" fill="{OR}" fill-opacity=".12" stroke="{OR}" stroke-width="2"/>
<g text-anchor="middle" font-weight="700" font-size="15"><text x="92" y="86">2</text><text x="160" y="72">2</text><text x="160" y="96">3</text><text x="228" y="86">5</text></g><text x="40" y="12" font-weight="700" fill="{BL}">24 = 2·2·2·3</text><text x="200" y="12" font-weight="700" fill="{OR}">60 = 2·2·3·5</text><text x="66" y="64" font-size="15" font-weight="700">2</text></g>''',
    'Venn diagram of the prime factors of 24 and 60', 'Shared primes 2 × 2 × 3 = 12 = HCF. All primes 2 × 2 × 2 × 3 × 5 = 120 = LCM.'),
   p('<b>When to use which:</b> cutting ribbons of 24 cm and 60 cm into equal longest pieces → HCF (12 cm). Two bells ringing every 24 and 60 minutes, when together again → LCM (120 minutes).')],
  ['HCF × LCM = product of the two numbers.', 'Co-prime numbers have HCF 1.', 'The LCM is always a multiple of the HCF.'],
  None, None, ['Choosing HCF when the question asks "when together again".', 'Taking the largest common factor of only part of the numbers.'])),
 ('peek-again', 'II.4', 'Another Peek Beyond the Point', 'Multiplying and dividing decimals.', lesson(
  'Multiply decimals as whole numbers, then count decimal places; multiplying by 10, 100 or 1000 just shifts the point.',
  [T([['× 10', 'point moves 1 place right', '3.47 → 34.7'], ['× 100', '2 places right', '3.47 → 347'], ['÷ 10', '1 place left', '3.47 → 0.347'], ['÷ 100', '2 places left', '3.47 → 0.0347']], ['Operation', 'What happens', 'Example']),
   p('<b>Multiplying two decimals:</b> 1.2 × 0.3. Multiply 12 × 3 = 36. There are 1 + 1 = 2 decimal places in total, so the answer is 0.36.'),
   p('<b>Dividing by a decimal:</b> make the divisor whole first. 4.8 ÷ 0.6 = 48 ÷ 6 = 8 (multiply both by 10).')],
  ['Multiplying by a number less than 1 makes it smaller.', 'Check with estimation: 2.9 × 4.1 is about 3 × 4 = 12.'],
  None, ('Find 2.5 × 1.4.', '25 × 14 = 350.', '2 decimal places: 3.50 = 3.5.'),
  ['Forgetting to count decimal places in both numbers.', 'Moving the point the wrong way when dividing by 10.'])),
 ('connecting-dots', 'II.5', 'Connecting the Dots', 'Collecting data, averages, and reading graphs.', lesson(
  'Averages summarise a whole set of data in one number, and graphs show patterns at a glance.',
  [fig(320, 190, ''.join(f'<rect x="{30 + i * 55}" y="{170 - v * 12}" width="40" height="{v * 12}" fill="{BL}" fill-opacity=".55"/><text x="{50 + i * 55}" y="{164 - v * 12}" text-anchor="middle" font-size="12" font-weight="700">{v}</text><text x="{50 + i * 55}" y="186" text-anchor="middle" font-size="11">{d}</text>' for i, (d, v) in enumerate(zip(['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], [6, 9, 4, 11, 8]))),
    'Bar graph of books read each day', 'Books read: total 38 over 5 days, so the mean is 7.6 a day.'),
   T([['Mean', 'sum ÷ count', 'everyday "average"'], ['Median', 'middle value when sorted', 'not pulled by extreme values'], ['Mode', 'most frequent value', 'most popular shoe size'], ['Range', 'highest − lowest', 'how spread out']], ['Measure', 'How to find', 'Good for'])],
  ['Sort the data before finding the median.', 'With an even count, the median is the mean of the two middle values.'],
  None, ('Marks: 7, 9, 6, 9, 10, 4. Find mean, median and mode.', 'Mean = 45 ÷ 6 = 7.5.', 'Sorted 4, 6, 7, 9, 9, 10: median = (7 + 9)/2 = 8; mode = 9.'),
  ['Finding the median without sorting.', 'Dividing by the wrong count.'])),
 ('constructions-tilings', 'II.6', 'Constructions and Tilings', 'Constructing with ruler and compass, and shapes that tile a floor.', lesson(
  'With just a ruler and compass we can draw exact shapes, and some shapes fit together to cover a floor with no gaps.',
  [fig(340, 140, ''.join(f'<path d="M{x} {y}l20 -35l20 35z" fill="{BL if (k % 2 == 0) else OR}" fill-opacity=".4" stroke="currentColor" stroke-opacity=".5"/>' for k, (x, y) in enumerate([(20 + i * 20, 60 if i % 2 == 0 else 25) for i in range(7)])) + ''.join(f'<path d="M{200 + c * 36 + (r % 2) * 18} {35 + r * 30}l18 -10 18 10v20l-18 10 -18 -10z" fill="{GR}" fill-opacity=".35" stroke="currentColor" stroke-opacity=".5"/>' for r in range(3) for c in range(3)) + '<text x="20" y="128" font-size="11" font-weight="700">triangles tile</text><text x="210" y="128" font-size="11" font-weight="700">hexagons tile</text>',
    'Triangles and hexagons covering a surface without gaps', 'Equilateral triangles, squares and regular hexagons tile a plane because their angles fit exactly around a point (360°).'),
   p('<b>Why some shapes tile:</b> at each corner the angles must add to exactly 360°. Six triangles (6 × 60°), four squares (4 × 90°) or three hexagons (3 × 120°) do. Regular pentagons (108°) do not: 3 × 108° = 324° leaves a gap.'),
   p('<b>Classic constructions:</b> a perpendicular bisector of a line, an angle bisector, a 60° angle (by drawing an equilateral triangle) and copying a triangle with SSS.')],
  ['A compass draws circles and copies lengths.', 'Bees use hexagons: they tile with the least wax for the most space.'],
  None, None, ['Thinking every regular shape can tile.', 'Changing the compass width in the middle of a construction.'])),
 ('finding-unknown', 'II.7', 'Finding the Unknown', 'Writing and solving simple equations.', lesson(
  'An equation is a balance: do the same thing to both sides until the unknown is alone.',
  [fig(340, 90, f'<g font-size="12">{flow(["3x + 5 = 20", "− 5 both sides|3x = 15", "÷ 3 both sides|x = 5"], [BL, OR, GR], w=340)}</g>', 'Steps to solve 3x + 5 = 20', 'Undo the operations in reverse order.'),
   p('<b>From words to equations:</b> "Ravi\'s age 5 years from now will be 18." Let his age be r. Then r + 5 = 18, so r = 13.'),
   p('<b>Always check:</b> put the answer back. 3 × 5 + 5 = 20 ✓.')],
  ['Moving a term to the other side changes its sign.', 'Some equations have the unknown on both sides: collect x terms on one side first.'],
  None, ('Solve 4(x − 2) = 2x + 6.', '4x − 8 = 2x + 6.', '2x = 14, so x = 7.'),
  ['Dividing only one term by the number.', 'Forgetting to check the answer.'])),
]

SCIENCE = [
 ('evolving-science', 1, 'The Ever-Evolving World of Science', 'How scientific ideas grow and change with new evidence.', lesson(
  'Science is never finished: new observations and better tools keep improving our ideas.',
  [flowfig(['old idea', 'new|evidence', 'test|again', 'better|idea'], [BL, OR, PU, GR], 'Ideas change with evidence', 'People once thought the Sun went round Earth; careful observations changed that idea.'),
   p('Indian scientists contributed greatly: Aryabhata on Earth\'s rotation, C. V. Raman on the scattering of light, and Janaki Ammal on plant breeding.')],
  ['Good scientists stay curious and open to being wrong.', 'Instruments (microscopes, telescopes) extend our senses.'],
  None, None, ['Thinking science is a fixed list of facts.', 'Ignoring evidence that does not fit.'])),
 ('acids-bases', 2, 'Exploring Substances: Acidic, Basic, and Neutral', 'Tasting (safely) and testing with indicators.', lesson(
  'Acids taste sour, bases taste bitter and feel soapy, and indicators change colour to tell them apart safely.',
  [T([['Litmus', 'blue → red', 'red → blue', 'no change'], ['Turmeric', 'stays yellow', 'turns red', 'stays yellow'], ['China rose', 'dark pink', 'green', 'no change']], ['Indicator', 'Acid', 'Base', 'Neutral']),
   p('<b>Neutralisation:</b> acid + base → salt + water + heat. An antacid tablet neutralises extra stomach acid; ant bites (acidic) are soothed with baking soda (basic).')],
  ['Acids: lemon juice, vinegar, curd. Bases: soap, baking soda, lime water.', 'Never taste unknown substances in the lab.', 'Acid rain harms buildings and plants.'],
  None, None, ['Saying all salts are neutral.', 'Tasting chemicals to test them.'])),
 ('circuits', 3, 'Electricity: Circuits and their Components', 'Cells, bulbs, switches and conductors in a closed circuit.', lesson(
  'Current flows only through a complete (closed) loop from one terminal of the cell back to the other.',
  [fig(320, 160, f'''<path d="M40 40H280V130H40Z" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="28" y="70" width="24" height="30" style="fill:var(--surface)"/><path d="M28 78H52M34 86H46M28 94H52" stroke="currentColor" stroke-width="3"/>
<circle cx="160" cy="40" r="14" style="fill:var(--surface)" stroke="#fab005" stroke-width="3"/><path d="M150 30L170 50M170 30L150 50" stroke="#fab005" stroke-width="2"/><path d="M220 130L248 116" stroke="currentColor" stroke-width="3"/><rect x="214" y="124" width="12" height="12" style="fill:var(--surface)"/>
<text x="62" y="90" font-size="11" font-weight="700">cell</text><text x="140" y="70" font-size="11" font-weight="700">bulb</text><text x="210" y="152" font-size="11" font-weight="700">switch (open)</text>''',
    'Simple circuit with a cell, a bulb and an open switch', 'With the switch open the circuit is broken and the bulb is off. Closing it completes the loop.'),
   p('<b>Conductors</b> (copper, iron, graphite) let current pass; <b>insulators</b> (plastic, rubber, wood) do not. Wires are copper inside a plastic coating.'),
   p('A battery is two or more cells joined together. The longer line in the cell symbol is the positive terminal.')],
  ['A bulb lights only when its filament is part of a closed loop.', 'Switches open and close circuits.', 'Never experiment with the mains supply.'],
  None, None, ['Thinking current is "used up" in the bulb.', 'Calling a single cell a battery.'])),
 ('metals-nonmetals', 4, 'The World of Metals and Non-metals', 'Properties and uses of metals and non-metals.', lesson(
  'Metals are generally shiny, strong, bendable and good conductors; non-metals are generally dull, brittle and poor conductors.',
  [T([['Lustre', 'shiny', 'dull (except iodine)'], ['Malleable / ductile', 'yes', 'no, brittle'], ['Conducts heat and electricity', 'yes', 'no (graphite is an exception)'], ['Sound when struck', 'ringing (sonorous)', 'dull'], ['Oxides', 'basic', 'acidic']], ['Property', 'Metals', 'Non-metals']),
   p('<b>Rusting:</b> iron + oxygen + water → rust (iron oxide). Painting, oiling and galvanising (coating with zinc) prevent it.')],
  ['Mercury is a liquid metal; bromine is a liquid non-metal.', 'Oxygen, nitrogen and carbon are vital non-metals.', 'Gold and platinum hardly react, so they stay shiny.'],
  None, None, ['Saying all metals are hard (sodium is soft).', 'Forgetting that rusting needs both air and water.'])),
 ('changes', 5, 'Changes Around Us: Physical and Chemical', 'Reversible physical changes and new substances in chemical changes.', lesson(
  'In a physical change the substance stays the same; in a chemical change a new substance forms.',
  [T([['Melting ice', 'physical', 'still water'], ['Cutting paper', 'physical', 'still paper'], ['Burning paper', 'chemical', 'ash, smoke, gases'], ['Rusting iron', 'chemical', 'rust'], ['Curdling milk', 'chemical', 'curd'], ['Dissolving salt', 'physical', 'salt can be recovered']], ['Change', 'Type', 'Why']),
   p('<b>Signs of a chemical change:</b> new colour, gas bubbles, heat or light, a new smell, or a solid forming.'),
   p('Vinegar + baking soda fizzes because a new gas, carbon dioxide, is produced.')],
  ['Many physical changes can be reversed; most chemical changes cannot easily be.', 'Crystallisation gives pure crystals from a solution.'],
  None, None, ['Calling dissolving a chemical change.', 'Thinking every change with heat is chemical (melting needs heat but is physical).'])),
 ('adolescence', 6, 'Adolescence: A Stage of Growth and Change', 'Body and mind changes during the teenage years, and staying healthy.', lesson(
  'Adolescence (about 10 to 19 years) is when the body grows quickly and matures, guided by hormones.',
  [T([['Growth spurt', 'height increases quickly'], ['Voice', 'deepens in boys; the voice box grows'], ['Skin', 'more oil and sweat, sometimes pimples'], ['Feelings', 'stronger emotions, need for independence']], ['Change', 'What happens']),
   p('<b>Staying healthy:</b> eat a balanced diet with protein, iron and calcium, exercise, sleep 8 to 10 hours, keep clean, and talk to trusted adults about worries. Changes happen at different times for different people, and that is normal.')],
  ['Hormones are chemical messengers made by glands.', 'Iron-rich foods (greens, jaggery, dates) prevent anaemia.', 'Say no to tobacco, alcohol and drugs.'],
  None, None, ['Comparing your growth with friends: everyone has their own timing.', 'Skipping meals to lose weight.'])),
 ('heat-transfer', 7, 'Heat Transfer in Nature', 'Conduction, convection and radiation, and land and sea breezes.', lesson(
  'Heat always moves from hotter to colder places, by conduction (touch), convection (moving fluids) or radiation (rays).',
  [T([['Conduction', 'through solids, particle to particle', 'a steel spoon in hot tea gets hot'], ['Convection', 'in liquids and gases, by moving currents', 'water circulating in a pan; sea breeze'], ['Radiation', 'no medium needed', 'warmth from the Sun or a fire']], ['Method', 'How', 'Example']),
   p('<b>Dark and light colours:</b> dark surfaces absorb more heat, so we wear light clothes in summer and dark in winter.')],
  ['Good conductors: metals. Poor conductors (insulators): wood, plastic, air.', 'A vacuum flask stops all three kinds of heat transfer.', 'Land heats and cools faster than water, causing sea and land breezes.'],
  None, None, ['Saying cold flows into things.', 'Thinking radiation needs air to travel.'])),
 ('time-motion', 8, 'Measurement of Time and Motion', 'Measuring time, speed, and kinds of motion.', lesson(
  'Speed tells how fast something moves: the distance it covers in a unit of time.',
  [fb('<b>Speed = distance ÷ time</b>', 'Units: m/s or km/h'),
   fig(320, 150, f'''<path d="M100 20V90" stroke="currentColor" stroke-width="2"/><circle cx="100" cy="18" r="4"/><path d="M100 20L60 100" stroke="{BL}" stroke-width="2"/><circle cx="60" cy="104" r="10" fill="{OR}"/><path d="M100 20L140 100" stroke="{BL}" stroke-dasharray="4 3"/><circle cx="140" cy="104" r="10" fill="{OR}" fill-opacity=".35"/>
<text x="180" y="60" font-size="12" font-weight="700">one oscillation:</text><text x="180" y="80" font-size="12">left → right → left</text>''',
    'A swinging pendulum', 'A pendulum\'s time period depends on its length, not on how heavy the bob is.'),
   p('<b>Kinds of motion:</b> straight-line (a car on a straight road), circular (a merry-go-round), periodic (a pendulum, which repeats after equal time).')],
  ['1 hour = 60 minutes = 3600 seconds.', 'Uniform motion: same distance in each equal time interval.', 'Odometers measure distance; speedometers show speed.'],
  None, ('A bus travels 150 km in 3 hours. Find its speed.', 'Speed = 150 ÷ 3.', '= 50 km/h.'),
  ['Mixing units (km with seconds).', 'Thinking a heavier bob swings faster.'])),
 ('animal-processes', 9, 'Life Processes in Animals', 'How animals digest food, breathe and move materials around.', lesson(
  'Animals take in food, break it down, breathe in oxygen to release energy, and carry materials around in blood.',
  [flowfig(['mouth', 'food pipe', 'stomach', 'small|intestine', 'large|intestine'], [OR, OR, PK, GR, BL], 'Human digestive tract', 'Food is digested step by step; nutrients are absorbed in the small intestine.'),
   p('<b>Breathing in different animals:</b> humans and other mammals use lungs; fish use gills; earthworms breathe through their moist skin; insects through tiny holes called spiracles.'),
   p('<b>Heart and blood:</b> the heart pumps blood through arteries to the body and gets it back through veins, carrying oxygen and food to every cell.')],
  ['Saliva starts digesting starch in the mouth.', 'Ruminants like cows chew the cud to digest grass.', 'Respiration: glucose + oxygen → carbon dioxide + water + energy.'],
  None, None, ['Mixing breathing (moving air) with respiration (releasing energy).', 'Saying fish breathe air.'])),
 ('plant-processes', 10, 'Life Processes in Plants', 'Photosynthesis, transport and transpiration in plants.', lesson(
  'Green plants make their own food in leaves using sunlight, water and carbon dioxide, and move water and food through tubes.',
  [fb('carbon dioxide + water → glucose + oxygen (with sunlight and chlorophyll)'),
   fig(240, 220, f'''<path d="M120 210V70" stroke="{GR}" stroke-width="6"/><path d="M120 120C80 100 60 70 70 50C100 60 115 90 120 120" fill="{GR}" fill-opacity=".6"/><path d="M120 95C160 75 180 50 172 30C140 40 125 70 120 95" fill="{GR}" fill-opacity=".6"/>
<path d="M120 210L100 228M120 210L140 230M120 210L120 232" stroke="#a0522d" stroke-width="3"/><path d="M100 180V120" stroke="{BL}" stroke-width="2"/><path d="M95 128l5 -10 5 10" fill="{BL}"/><text x="20" y="160" font-size="11" fill="{BL}" font-weight="700">water up (xylem)</text>
<text x="150" y="150" font-size="11" fill="{OR}" font-weight="700">food (phloem)</text><circle cx="200" cy="20" r="14" fill="#fab005"/><text x="150" y="60" font-size="10">CO₂ in, O₂ out</text>''',
    'Plant with water rising through xylem and food moving through phloem', 'Roots take in water; xylem carries it up; leaves make food; phloem carries food to all parts.'),
   p('<b>Transpiration:</b> leaves lose water vapour through tiny pores called stomata. This pull helps lift water up from the roots.')],
  ['Iodine turns starch blue-black, proving leaves store food made by photosynthesis.', 'Plants also respire all the time.', 'Insect-eating plants like the pitcher plant get extra nitrogen from insects.'],
  None, None, ['Thinking plants take food from the soil.', 'Saying plants do not respire.'])),
 ('light', 11, 'Light: Shadows and Reflections', 'How light travels, how shadows form, and how mirrors reflect.', lesson(
  'Light travels in straight lines, so an opaque object blocks it and makes a shadow; a smooth shiny surface bounces it back.',
  [fig(340, 130, f'''<circle cx="30" cy="65" r="12" fill="#fab005"/><path d="M42 60L150 30M42 70L150 100" stroke="#fab005" stroke-dasharray="4 3"/><rect x="140" y="40" width="20" height="50" fill="#495057"/>
<path d="M160 40L300 20V110L160 90Z" fill="#495057" fill-opacity=".25"/><path d="M300 10V120" stroke="currentColor" stroke-width="3"/><text x="230" y="70" font-size="11" font-weight="700">shadow</text><text x="10" y="100" font-size="11" font-weight="700">light</text><text x="132" y="110" font-size="11" font-weight="700">object</text>''',
    'Light source, opaque object and its shadow on a screen', 'A shadow forms where an opaque object blocks the straight-line path of light.'),
   T([['Transparent', 'lets almost all light through', 'clear glass'], ['Translucent', 'lets some light through', 'butter paper, frosted glass'], ['Opaque', 'lets no light through', 'wood, metal']], ['Material', 'Light', 'Example']),
   p('A <b>pinhole camera</b> shows an upside-down image, which proves light travels in straight lines.')],
  ['Angle of incidence = angle of reflection.', 'A plane mirror image is upright, the same size and laterally inverted.', 'Shadows are longest in the morning and evening.'],
  None, None, ['Thinking shadows show an object\'s colours.', 'Saying the mirror image is real.'])),
 ('earth-moon-sun', 12, 'Earth, Moon, and the Sun', 'Day and night, phases of the Moon, and eclipses.', lesson(
  'Earth spins to make day and night, the Moon orbits Earth to show phases, and when they line up with the Sun we get eclipses.',
  [fig(340, 120, f'''<circle cx="40" cy="60" r="28" fill="#fab005"/><circle cx="180" cy="60" r="20" fill="{BL}"/><path d="M180 40A20 20 0 0 1 180 80Z" fill="#1d2a6b"/><circle cx="280" cy="60" r="10" fill="#adb5bd"/>
<text x="20" y="108" font-size="11" font-weight="700">Sun</text><text x="164" y="108" font-size="11" font-weight="700">Earth</text><text x="262" y="108" font-size="11" font-weight="700">Moon</text><text x="200" y="30" font-size="10">night side</text>''',
    'Sun lighting one half of Earth while the other half is in night', 'The half of Earth facing the Sun has day; Earth\'s spin brings each place into day and night.'),
   p('<b>Eclipses:</b> in a solar eclipse the Moon blocks the Sun (only at new moon). In a lunar eclipse Earth\'s shadow falls on the Moon (only at full moon).')],
  ['Earth spins from west to east, so the Sun seems to rise in the east.', 'The Moon takes about 27 days to orbit Earth; the phases repeat every 29.5 days.', 'Never look directly at the Sun, even in an eclipse.'],
  None, None, ['Saying phases are caused by Earth\'s shadow.', 'Thinking the Sun moves around Earth each day.'])),
]
