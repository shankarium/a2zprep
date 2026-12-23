from kit import *
Q = 'reasoning/'
def person(x, y, nm, male, c=None): return (R(x - 22, y - 22, 44, 44, c or BL, 8) if male else C(x, y, 24, c or PK)) + tx(x, y, nm, 17, WH)
def row(items, y, c=BL, x0=180, w=44, h=40, size=18, gap=6, sel=None):
    N = len(items); x = x0 - (N * (w + gap) - gap) / 2
    return ''.join(R(x + i * (w + gap), y, w, h, (sel or {}).get(i, c), 9) + tx(x + i * (w + gap) + w / 2, y + h / 2, a, size, WH, True, 'middle', w - 4) for i, a in enumerate(items))
def clock(h, m, cx=180, cy=110, r=88, hands=True):
    s = C(cx, cy, r, WH, INK, 5) + ''.join(tx(cx + (r - 16) * math.sin(math.radians(30 * i)), cy - (r - 16) * math.cos(math.radians(30 * i)), str(i), 15) for i in range(1, 13))
    if hands:
        a = math.radians(30 * h + m / 2); b = math.radians(6 * m)
        s += L(cx, cy, cx + 44 * math.sin(a), cy - 44 * math.cos(a), OR, 7) + L(cx, cy, cx + 64 * math.sin(b), cy - 64 * math.cos(b), BL, 4) + C(cx, cy, 6, INK)
    return s

lesson(Q + 'blood-relations', 'Blood Relations',
 raw('Draw the family, never guess', ['Use a square for a man and a circle for a woman.', 'Husband and wife are joined by a double line.', 'Children hang below their parents.', 'Brothers and sisters sit in one line.'],
  [(0, person(110, 40, 'A', 1) + person(250, 40, 'B', 0)), (1, L(136, 36, 224, 36, INK, 3) + L(136, 44, 224, 44, INK, 3)), (2, L(180, 44, 180, 100, INK, 3) + L(90, 100, 270, 100, INK, 3) + L(90, 100, 90, 124, INK, 3) + L(270, 100, 270, 124, INK, 3) + person(90, 148, 'C', 1, GR) + person(270, 148, 'D', 0, OR)), (3, tx(180, 148, 'brother and sister', 13, MU))], 190),
 raw('Solve one with the tree', ['Pointing to a man, Sita says: he is the son of my mother’s only daughter.', 'Sita’s mother has only one daughter. That is Sita herself.', 'So the man is Sita’s son.'],
  [(0, person(80, 40, 'M', 0) + tx(80, 76, 'mother', 12, MU) + tx(250, 40, 'only daughter = ?', 15, OR)), (1, L(80, 86, 80, 108, INK, 3) + person(80, 134, 'S', 0, OR) + tx(150, 134, '= Sita', 15, OR)), (2, arr(200, 134, 246, 134, GR, 3) + person(276, 134, '?', 1, GR) + tx(276, 170, 'her son', 14, GR))], 188),
 cards('Words that confuse', [('👨‍👦', 'Paternal', 'father’s side', 'Paternal means from the father’s side.'), ('👩‍👦', 'Maternal', 'mother’s side', 'Maternal means from the mother’s side.'), ('🧔', 'Uncle', 'brother of father or mother', 'An uncle is a brother of your father or mother.'), ('👧', 'Niece, nephew', 'child of brother or sister', 'A niece or nephew is the child of your brother or sister.')]),
 quiz('A is B’s father. C is B’s sister. How is C related to A?', ['Mother', 'Daughter', 'Sister', 'Niece'], 1, 'C is a sister of A’s child, so C is A’s daughter.'),
 remember('Square = man, circle = woman', 'One generation = one row', 'Start from “my”, the speaker', 'Never guess a person’s gender'), also=['reasoning-in-depth-syllogism-blood-relations-clocks/blood-relations', 'bank-reasoning-other-types/blood-relations-direct-and-coded'])

lesson(Q + 'direction-sense', 'Direction Sense',
 raw('The compass in your head', ['North is always at the top, south at the bottom, east on the right and west on the left.', 'Turn right and you move clockwise. North, then east, south, west.', 'Turn left and you go the other way.'],
  [(0, C(180, 110, 78, WH, LINE, 4) + arr(180, 180, 180, 44, RD, 4) + arr(110, 110, 252, 110, INK, 3) + tx(180, 22, 'N', 20, RD) + tx(180, 202, 'S', 20) + tx(276, 110, 'E', 20) + tx(84, 110, 'W', 20)), (1, P(arc(180, 110, 60, 80, 10), GR, 4) + tx(262, 48, 'right turn ↻', 14, GR)), (2, P(arc(180, 110, 60, 100, 170), OR, 4) + tx(96, 48, 'left turn ↺', 14, OR))], 218),
 raw('Walk it on paper', ['Ravi walks 4 kilometres north.', 'He turns right and walks 3 kilometres.', 'How far is he from the start? Join the two ends. It is a 3, 4, 5 triangle, so 5 kilometres.', 'He is to the north-east of the start.'],
  [(0, C(90, 190, 7, INK) + tx(90, 210, 'start', 13, MU) + arr(90, 184, 90, 42, BL, 4) + tx(62, 112, '4 km', 15, BL)), (1, arr(90, 40, 205, 40, OR, 4) + tx(148, 22, '3 km', 15, OR)), (2, L(90, 190, 210, 42, GR, 4, '8 6') + tx(188, 130, '5 km', 17, GR)), (3, C(212, 40, 7, RD) + tx(286, 40, 'North-East', 15, RD))], 224),
 raw('Shadow questions', ['In the morning the sun is in the east.', 'So your shadow falls to the west.', 'In the evening, the sun is in the west and the shadow falls to the east.', 'At noon there is almost no side shadow.'],
  [(0, em(320, 40, '🌅', 36) + tx(320, 72, 'East', 13, OR) + em(180, 70, '🧍', 44)), (1, f'<ellipse cx="116" cy="98" rx="50" ry="8" fill="{INK}" opacity=".35"/>' + tx(90, 122, 'morning shadow → West', 13)), (2, em(40, 150, '🌇', 34) + tx(40, 182, 'West', 13, OR) + em(180, 176, '🧍', 44) + f'<ellipse cx="244" cy="204" rx="50" ry="8" fill="{INK}" opacity=".35"/>' + tx(256, 226, 'evening shadow → East', 13)), (3, '')], 240),
 quiz('You face south and turn left. You now face:', ['West', 'East', 'North', 'South-West'], 1, 'Left of south is east.'),
 remember('Draw every step', 'Right = clockwise', 'Shortest distance: Pythagoras', 'Morning shadow falls west'), also=['reasoning/maps', 'bank-reasoning-other-types/direction-and-distance-including-coded-directions'])

lesson(Q + 'coding-and-decoding', 'Coding and Decoding',
 raw('Give every letter its number', ['A is 1, B is 2, up to Z, 26.', 'Remember EJOTY: E 5, J 10, O 15, T 20, Y 25.', 'For the opposite letter, the two numbers add to 27. A pairs with Z, B with Y.'],
  [(0, row('ABCDE', 14, BL) + tx(180, 72, '1   2   3   4   5 …', 16, MU)), (1, row('EJOTY', 92, OR) + ''.join(tx(80 + i * 50, 146, str(v), 16, OR) for i, v in enumerate((5, 10, 15, 20, 25)))), (2, R(60, 170, 240, 38, GR, 12) + tx(180, 189, 'A ↔ Z,  B ↔ Y  (sum 27)', 15, WH))], 220),
 raw('Find the shift', ['CAT is written as ECV.', 'C to E is plus 2. A to C is plus 2. T to V is plus 2.', 'So DOG becomes FQI.'],
  [(0, row('CAT', 16, BL) + row('ECV', 100, OR)), (1, ''.join(arr(130 + i * 50, 60, 130 + i * 50, 96, GR, 3) + tx(148 + i * 50, 78, '+2', 13, GR) for i in range(3))), (2, tx(180, 172, 'DOG → FQI', 24, GR))], 194),
 cards('Common patterns', [('➡️', 'Shift', '+1, −2, +3 …', 'Each letter moves by a fixed number.'), ('🪞', 'Mirror', 'A↔Z, B↔Y', 'Each letter becomes its opposite.'), ('🔄', 'Reverse', 'word written backwards', 'The word is turned around.'), ('🔢', 'Numbers', 'sum of positions', 'Letters are added as numbers. CAT is 3 plus 1 plus 20, which is 24.')]),
 quiz('If BOY = 42, then GIRL = ?', ['44', '46', '48', '50'], 1, 'BOY is 2 + 15 + 25 = 42. GIRL is 7 + 9 + 18 + 12 = 46.'),
 remember('EJOTY = 5, 10, 15, 20, 25', 'Opposite letters add to 27', 'Test the rule on EVERY letter'), also=['reasoning/the-alphabet-positions-and-pairs', 'bank-reasoning-other-types/coding-decoding-new-pattern'])

lesson(Q + 'seating-arrangement', 'Seating Arrangement',
 seats('Round table: facing the centre', ['A', 'B', 'C', 'D', 'E', 'F'], ['Six friends sit around a table, facing the centre.', 'Fix the first person, A, at any seat.', 'C is second to the left of A. Facing the centre, left means clockwise. So count two seats clockwise.', 'B sits between A and C.', 'D is opposite A. In a table of 6, opposite means 3 seats away.', 'E is opposite B, and F takes the last seat.'], ks=[1, 3, 2, 4, 5, 5]),
 versus('Left and right change!', ('🙂', 'Facing centre'), ('🙃', 'Facing outside'), [('LEFT = clockwise', 'LEFT = anti-clockwise', 'Facing the centre, your left hand points clockwise. Facing outside, it points anti-clockwise.'), ('RIGHT = anti-clockwise', 'RIGHT = clockwise', 'Right is simply the other way.')]),
 raw('Solve a straight row', ['Five people sit in a row facing north. C is in the middle.', 'A is at the left end.', 'B sits just right of C.', 'E is not at an end, so E goes between A and C. D takes the last seat.'],
  [(0, ''.join(R(20 + i * 66, 50, 56, 56, WH, 10, LINE, 2.5) for i in range(5)) + R(152, 50, 56, 56, BL, 10) + tx(180, 78, 'C', 24, WH) + tx(180, 24, '⬆ facing north', 14, MU)), (1, R(20, 50, 56, 56, OR, 10) + tx(48, 78, 'A', 24, WH)), (2, R(218, 50, 56, 56, GR, 10) + tx(246, 78, 'B', 24, WH)), (3, R(86, 50, 56, 56, PK, 10) + tx(114, 78, 'E', 24, WH) + R(284, 50, 56, 56, PU, 10) + tx(312, 78, 'D', 24, WH) + tx(180, 136, 'A E C B D', 20, GR))], 158),
 quiz('8 people sit evenly around a table. Who is opposite the first person?', ['3rd from him', '4th from him', '5th from him', '6th from him'], 1, 'Half of 8 is 4 seats away.'),
 remember('Draw the seats first', 'Start with the definite clue', 'Facing centre: left = clockwise', 'Opposite = half the seats away'), also=['bank-reasoning-puzzles/circular-square-and-rectangular-seating', 'bank-reasoning-puzzles/linear-seating-arrangement', 'gate-general-aptitude/gate-ga-arrangements-and-puzzles'])

lesson(Q + 'puzzles', 'Puzzles',
 flow('The five-step method', [('📖', 'Read all the clues once', 'don’t write yet', 'Read every clue once before you write.'), ('🗂️', 'Draw the table or floors', 'the fixed thing goes on the side', 'Draw a table. Put the fixed thing, like days or floors, on the side.'), ('📌', 'Place the definite clues', '“R lives on floor 3”', 'Fill the definite clues first.'), ('🔀', 'Make two cases if stuck', 'Case 1 and Case 2', 'If a clue has two choices, draw two cases.'), ('❌', 'Cut the wrong case', 'use the “not” clues', 'The remaining clues will cut the wrong case.')]),
 raw('Floor puzzle, live', ['Five people live on five floors. Floor 1 is the lowest. P lives on floor 3.', 'Q lives just above P. So Q is on 4.', 'R lives below P but not on the ground floor. So R is on 2.', 'S lives above T. S takes 5 and T takes 1.'],
  [(0, ''.join(R(110, 16 + i * 40, 150, 36, WH, 6, LINE, 2) + tx(90, 34 + i * 40, str(5 - i), 17, MU) for i in range(5)) + R(110, 96, 150, 36, BL, 6) + tx(185, 114, 'P', 20, WH)), (1, R(110, 56, 150, 36, OR, 6) + tx(185, 74, 'Q', 20, WH), 'drop'), (2, R(110, 136, 150, 36, GR, 6) + tx(185, 154, 'R', 20, WH), 'drop'), (3, R(110, 16, 150, 36, PU, 6) + tx(185, 34, 'S', 20, WH) + R(110, 176, 150, 36, PK, 6) + tx(185, 194, 'T', 20, WH), 'drop')], 226),
 quiz('In the puzzle above, how many people live between S and R?', ['1', '2', '3', '0'], 1, 'S is on 5 and R on 2, so Q and P are between them.'),
 remember('Definite clue first', 'Then clues linked to it', 'Two choices → two cases', 'Tick each clue after using it'), also=['bank-reasoning-puzzles/how-to-solve-any-puzzle-the-five-step-method', 'bank-reasoning-puzzles/floor-and-flat-puzzles'])

def vc(x, y, r, c, t, ty=None): return C(x, y, r, c, c, 3, op=.35) + C(x, y, r, 'none', c, 3) + tx(x, ty or y, t, 15, INK)
lesson(Q + 'syllogism', 'Syllogism',
 raw('Three sentences, three pictures', ['All cats are animals. The cat circle sits fully inside.', 'Some cats are black. The circles overlap.', 'No cat is a dog. The circles stay apart.'],
  [(0, C(64, 84, 54, mix(BL, .7), BL, 3) + C(64, 98, 26, mix(OR, .4), OR, 3) + tx(64, 98, 'cat', 12) + tx(64, 50, 'animal', 12) + tx(64, 160, 'All', 17, BL)), (1, vc(160, 84, 32, OR, 'cat') + vc(204, 84, 32, INK, 'black').replace('font-size="15"', 'font-size="11"') + tx(182, 160, 'Some', 17, GR)), (2, vc(270, 60, 26, OR, 'cat').replace('font-size="15"', 'font-size="12"') + vc(316, 112, 26, GR, 'dog').replace('font-size="15"', 'font-size="12"') + tx(294, 160, 'No', 17, RD))], 180),
 raw('Test a conclusion', ['All pens are books. All books are toys.', 'Draw pens inside books, and books inside toys.', 'Are all pens toys? Yes, pens are deep inside toys.', 'Are all toys pens? No. Toys can be outside.'],
  [(1, C(120, 110, 90, mix(GR, .8), GR, 3) + tx(120, 36, 'toys', 15, GR) + C(120, 122, 62, mix(BL, .7), BL, 3) + tx(120, 78, 'books', 14, BL) + C(120, 136, 34, mix(OR, .5), OR, 3) + tx(120, 136, 'pens', 14)), (2, tx(280, 80, 'All pens are toys', 14, INK) + tx(280, 104, '✓ follows', 17, GR)), (3, tx(280, 144, 'All toys are pens', 14, INK) + tx(280, 168, '✗ no', 17, RD))], 214),
 versus('Certain or possible?', ('✅', 'Follows'), ('🤔', 'Possibility'), [('true in EVERY picture', 'true in at least ONE picture', 'A conclusion follows only if it is true in every possible picture. A possibility needs just one picture.'), ('some A are B → some B are A', 'all A are B → all B are A may be', 'Some works both ways. All does not, but the reverse is possible.')]),
 quiz('All roses are flowers. Some flowers are red. Conclusion: some roses are red.', ['Follows', 'Does not follow', 'Always false', 'Cannot be drawn'], 1, 'The red flowers may all be outside the roses, so it does not follow.'),
 remember('All = inside', 'Some = overlap', 'No = apart', 'Must be true in every picture'), also=['reasoning-in-depth-syllogism-blood-relations-clocks/syllogism', 'bank-reasoning-other-types/syllogism-venn-method-only-a-few-and-possibilities'])

lesson(Q + 'venn-diagrams-relationships-between-classes', 'Venn Diagrams',
 raw('Which picture fits?', ['India, Kerala and Kochi: each sits inside the next.', 'Doctors, women and singers: they can all overlap.', 'Boys and girls inside students: two apart, inside one.'],
  [(0, C(62, 84, 52, mix(BL, .75), BL, 3) + C(62, 92, 34, mix(OR, .6), OR, 3) + C(62, 100, 16, mix(GR, .4), GR, 3) + tx(62, 156, 'nested', 14, BL)), (1, vc(166, 68, 30, BL, '') + vc(194, 68, 30, OR, '') + vc(180, 94, 30, GR, '') + tx(180, 156, 'all overlap', 14, GR)), (2, C(298, 84, 52, mix(PU, .8), PU, 3) + C(276, 88, 19, mix(BL, .4), BL, 3) + C(320, 88, 19, mix(PK, .4), PK, 3) + tx(298, 156, 'two inside', 14, PU))], 176),
 raw('Count with circles', ['In a class, 25 like tea, 20 like coffee and 10 like both.', 'Write the both number, 10, in the middle first.', 'Only tea is 15. Only coffee is 10.', 'So 35 like at least one.'],
  [(0, C(135, 90, 72, mix(BL, .7), BL, 3, op=.8) + C(225, 90, 72, mix(OR, .6), OR, 3, op=.7) + tx(80, 24, 'tea 25', 14, BL) + tx(284, 24, 'coffee 20', 14, OR)), (1, tx(180, 90, '10', 26, INK)), (2, tx(100, 90, '15', 26, BL) + tx(262, 90, '10', 26, OR)), (3, tx(180, 188, '15 + 10 + 10 = 35', 20, GR))], 208),
 formula('The formula', 'A or B = A + B − both', [('Why?', '“both” was counted twice', 'We subtract both because it was counted twice.')], 'A or B is A plus B minus both.'),
 quiz('Best picture for: Animals, Dogs, Cats', ['Three nested', 'Two apart inside one', 'All overlapping', 'All apart'], 1, 'Dogs and cats are separate, but both are animals.'),
 remember('Fill the middle first', 'Only A = A − both', 'A or B = A + B − both'))

lesson(Q + 'clock', 'Clocks',
 raw('How fast do the hands move?', ['A full circle is 360 degrees and has 12 hours. So each hour gap is 30 degrees.', 'The minute hand moves 6 degrees every minute.', 'The hour hand moves only half a degree a minute.'],
  [(0, clock(3, 0, 110, 110, 92) + tx(284, 40, '360 ÷ 12 = 30°', 15)), (1, R(214, 72, 136, 44, BL, 10) + tx(282, 94, 'minute: 6°/min', 14, WH)), (2, R(214, 128, 136, 44, OR, 10) + tx(282, 150, 'hour: ½°/min', 14, WH))], 218),
 formula('Angle between the hands', '| 30H − 5.5M |', [('H', 'hour', 'H is the hour.'), ('M', 'minutes', 'M is the minutes.'), ('>180?', 'subtract from 360', 'If you get more than 180, subtract it from 360.')], 'The angle is 30 H minus 5.5 M. Ignore a minus sign.'),
 raw('Angle at 4:20', ['At 4:20, the minute hand is on 4.', 'But the hour hand has already moved past 4.', '30 times 4 is 120. 5.5 times 20 is 110. The angle is 10 degrees.'],
  [(0, clock(4, 20, 110, 110, 92)), (1, tx(284, 60, 'not zero!', 18, RD)), (2, tx(284, 100, '120 − 110', 18, BL) + tx(284, 134, '= 10°', 26, GR))], 218),
 cards('Counts to remember', [('🤝', 'Overlap', '11 times in 12 hours', 'The hands meet 11 times in 12 hours, 22 times a day.'), ('↔️', 'Opposite', '11 times in 12 hours', 'They are opposite 11 times in 12 hours.'), ('📐', 'Right angle', '22 times in 12 hours', 'They make a right angle 22 times in 12 hours, 44 times a day.'), ('⏱️', 'Meet after', '65 5/11 minutes', 'They meet again every 65 and 5 by 11 minutes.')]),
 quiz('Angle between the hands at 3:30?', ['90°', '75°', '105°', '60°'], 1, '90 minus 165 is 75 without the sign.'),
 remember('Each hour gap = 30°', 'Angle = |30H − 5.5M|', 'Overlap 22 times a day', 'Right angle 44 times a day'), also=['reasoning-in-depth-syllogism-blood-relations-clocks/clocks-and-calendars'])

lesson(Q + 'calendar', 'Calendar',
 raw('Odd days: what is left after weeks', ['A week has 7 days. After every 7 days, the same day comes again.', 'A normal year has 365 days. That is 52 weeks and 1 extra day.', 'A leap year has 2 extra days.', 'So 1 January moves one day ahead each year, and two after a leap year.'],
  [(0, ''.join(R(12 + i * 49, 20, 44, 44, CYC[i], 8) + tx(34 + i * 49, 42, d, 12.5, WH) for i, d in enumerate(('Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat')))), (1, R(20, 86, 320, 36, mix(BL, .8), 10) + tx(180, 104, '365 = 52 × 7 + 1  → 1 odd day', 15, BL)), (2, R(20, 130, 320, 36, mix(OR, .8), 10) + tx(180, 148, '366 = 52 × 7 + 2  → 2 odd days', 15, OR)), (3, tx(180, 190, 'extra days = how far the day shifts', 14, GR))], 208),
 cards('Is it a leap year?', [('4️⃣', 'Divide by 4', '2024, 2028 ✓', 'A year that divides by 4 is a leap year.'), ('💯', 'But century years', 'must divide by 400', 'Century years must divide by 400.'), ('❌', '1900', 'not a leap year', 'So 1900 was not a leap year.'), ('✅', '2000', 'a leap year', 'But 2000 was.')]),
 board('Find the day', ('1 January 2026 is Thursday. What day is 1 January 2027?', 'The first of January 2026 is a Thursday. What day is the first of January 2027?'), [('2026 is a normal year', '2026 is a normal year.'), ('1 odd day', 'So there is 1 odd day.'), ('Thursday + 1 = Friday', 'Move one day ahead. It is a Friday.')]),
 quiz('Today is Monday. What day will it be after 61 days?', ['Friday', 'Saturday', 'Sunday', 'Tuesday'], 1, '61 is 8 weeks and 5 days. Monday plus 5 is Saturday.'),
 remember('Divide by 7, use the remainder', 'Normal year: 1 odd day', 'Leap year: 2 odd days', 'Century: divide by 400'))

def cube(x, y, z, a, b, c, ca=BL, cb=OR, cc=GR):
    d = z * .5; return poly([(x, y), (x + z, y), (x + z, y + z), (x, y + z)], ca, WH, 2) + poly([(x, y), (x + d, y - d), (x + z + d, y - d), (x + z, y)], cb, WH, 2) + poly([(x + z, y), (x + z + d, y - d), (x + z + d, y + z - d), (x + z, y + z)], cc, WH, 2) + tx(x + z / 2, y + z / 2, a, z * .4, WH) + tx(x + z / 2 + d / 2, y - d / 2, b, z * .3, WH) + tx(x + z + d / 2, y + z / 2 - d / 2, c, z * .3, WH)
lesson(Q + 'cubes-and-dice', 'Cubes and Dice',
 raw('Cut a painted cube', ['Paint a cube and cut each side into 3. You get 27 small cubes.', 'The 8 corner cubes have 3 painted faces.', 'The 12 edge middles have 2 painted faces.', 'The 6 face centres have 1.', 'And 1 cube hidden in the centre has none.'],
  [(0, poly([(30, 70), (150, 70), (150, 190), (30, 190)], mix(BL, .5), INK, 2) + poly([(30, 70), (80, 20), (200, 20), (150, 70)], mix(BL, .7), INK, 2) + poly([(150, 70), (200, 20), (200, 140), (150, 190)], mix(BL, .3), INK, 2) + ''.join(L(30 + 40 * i, 70, 30 + 40 * i, 190, INK, 1.5) + L(30, 70 + 40 * i, 150, 70 + 40 * i, INK, 1.5) + L(30 + 40 * i, 70, 80 + 40 * i, 20, INK, 1.5) + L(150, 70 + 40 * i, 200, 20 + 40 * i, INK, 1.5) + L(30 + 16.7 * i, 70 - 16.7 * i, 150 + 16.7 * i, 70 - 16.7 * i, INK, 1.5) + L(150 + 16.7 * i, 70 - 16.7 * i, 150 + 16.7 * i, 190 - 16.7 * i, INK, 1.5) for i in (1, 2))), (1, ''.join(R(a, b, 36, 36, RD, 3) for a, b in ((32, 72), (112, 72), (32, 152), (112, 152))) + tx(284, 40, '3 faces: 8', 16, RD)), (2, ''.join(R(a, b, 36, 36, OR, 3) for a, b in ((72, 72), (32, 112), (112, 112), (72, 152))) + tx(284, 80, '2 faces: 12', 16, OR)), (3, R(72, 112, 36, 36, GR, 3) + tx(284, 120, '1 face: 6', 16, GR)), (4, tx(284, 160, '0 faces: 1', 16, MU))], 206),
 formula('For any cut n', 'Total = n³', [('3 faces', '8 corners, always', 'Three faces: always 8.'), ('2 faces', '12 (n − 2)', 'Two faces: 12 times n minus 2.'), ('1 face', '6 (n − 2)²', 'One face: 6 times n minus 2, squared.'), ('0 faces', '(n − 2)³', 'No face: n minus 2, cubed.')], 'If each edge is cut into n parts, there are n cubed cubes.'),
 raw('Dice: find the opposite face', ['Two views of the same dice share the number 2 in the same place.', 'Move clockwise from 2 in each view.', 'First view: 2, 3, 1. Second view: 2, 5, 4. So 3 is opposite 5, and 1 is opposite 4.'],
  [(0, cube(40, 70, 70, '2', '3', '1') + cube(210, 70, 70, '2', '5', '4')), (1, tx(100, 158, "clockwise: 2, 3, 1", 12, MU) + tx(270, 158, "clockwise: 2, 5, 4", 12, MU)), (2, tx(180, 184, "3 ↔ 5  and  1 ↔ 4", 20, GR))], 204),
 quiz('A painted cube is cut into 64 equal cubes. How many have exactly 2 painted faces?', ['8', '12', '24', '36'], 2, '64 means n is 4. 12 times 2 is 24.'),
 remember('Corners: always 8', 'Edges: 12(n − 2)', 'Faces: 6(n − 2)²', 'Standard dice: opposite faces add to 7'))

lesson(Q + 'mirror-images-water-images-paper-folding-and-embedded-figures', 'Mirror, Water and Paper Folding',
 raw('Mirror: left and right swap', ['Hold a word before a mirror.', 'Left becomes right. The top stays at the top.', 'A, H, I, M, O, T, U, V, W, X and Y look the same.'],
  [(0, tx(100, 80, 'F7R', 44, BL) + L(180, 20, 180, 140, TE, 5)), (1, '<g transform="translate(360 0) scale(-1 1)">' + tx(100, 80, 'F7R', 44, OR) + '</g>'), (2, tx(180, 166, 'A H I M O T U V W X Y', 17, GR))], 186),
 raw('Water: top and bottom swap', ['Now keep the word above water.', 'It turns upside down. Left stays on the left.', 'C, D, E, H, I, K, O and X look the same.'],
  [(0, tx(180, 40, 'F7R', 44, BL) + R(0, 72, 360, 60, '#cfe6ff', 0)), (1, '<g transform="translate(0 144) scale(1 -1)">' + tx(180, 40, 'F7R', 44, OR) + '</g>'), (2, tx(180, 156, 'C D E H I K O X', 17, GR))], 176),
 raw('Paper folding: open it backwards', ['A square paper is folded in half, right over left.', 'One hole is punched.', 'Open it. The hole appears on both sides, at the same distance from the fold.'],
  [(0, R(20, 30, 90, 90, WH, 0, INK, 2.5) + L(65, 30, 65, 120, MU, 2, '5 5') + arr(105, 18, 40, 18, OR, 3)), (1, R(150, 30, 45, 90, mix(BL, .8), 0, INK, 2.5) + C(166, 60, 7, INK)), (2, R(250, 30, 90, 90, WH, 0, INK, 2.5) + L(295, 30, 295, 120, MU, 2, '5 5') + C(266, 60, 7, INK) + C(324, 60, 7, INK) + tx(295, 140, '2 holes', 15, GR))], 160),
 quiz('Which word looks the same in a mirror?', ['TOMATO', 'HATTER', 'MAXIM', 'OTTO'], 3, 'Each letter must be symmetric and the word must read the same backwards. OTTO does both.'),
 remember('Mirror: left ↔ right', 'Water: top ↔ bottom', 'Unfold in reverse order', '1 fold → 2 holes, 2 folds → 4'), also=['non-verbal-reasoning/pattern-folding-punched-holes-and-figure-completion'])

lesson(Q + 'order-and-ranking', 'Order and Ranking',
 raw('Rank from both ends', ['Meena is 7th from the left in a row.', 'She is 5th from the right.', 'Add and take away 1, because she was counted twice. The row has 11.'],
  [(0, ''.join(C(30 + i * 30, 70, 11, mix(BL, .6)) for i in range(11)) + C(210, 70, 14, OR) + tx(120, 34, '7th from left →', 14, BL)), (1, tx(280, 110, '← 5th from right', 14, GR)), (2, tx(180, 146, '7 + 5 − 1 = 11', 22, GR))], 168),
 raw('Who is tallest?', ['A is taller than B. C is taller than A.', 'So far: C, A, B.', 'D is shorter than B. So D is the shortest.'],
  [(0, R(130, 60, 50, 110, BL, 6) + tx(155, 116, 'A', 20, WH) + R(200, 90, 50, 80, OR, 6) + tx(225, 130, 'B', 20, WH)), (0, R(60, 30, 50, 140, GR, 6) + tx(85, 100, 'C', 20, WH)), (1, tx(170, 188, 'C  >  A  >  B', 17)), (2, R(270, 120, 50, 50, PK, 6) + tx(295, 145, 'D', 20, WH))], 204),
 quiz('Raju is 12th from the top and 20th from the bottom. How many students?', ['30', '31', '32', '33'], 1, '12 + 20 − 1 is 31.'),
 remember('Total = left + right − 1', 'From other end = total − rank + 1', 'Draw bars for taller and shorter'), also=['bank-reasoning-other-types/order-and-ranking-in-bank-exams', 'bank-reasoning-puzzles/comparison-ranking-and-order-puzzles'])

lesson(Q + 'series-numbers-letters-and-mixed', 'Series',
 raw('Letters are numbers too', ['B, E, H, K. What is next?', 'Change to numbers: 2, 5, 8, 11.', 'The step is plus 3. Next is 14, the letter N.'],
  [(0, row('BEHK?', 20, BL, sel={4: OR})), (1, ''.join(tx(80 + i * 50, 80, str(v), 18, MU) for i, v in enumerate((2, 5, 8, 11)))), (2, ''.join(tx(105 + i * 50, 104, '+3', 14, GR) for i in range(4)) + tx(280, 80, '14', 18, OR) + tx(180, 140, 'Next = N', 22, GR))], 162),
 raw('Two series playing together', ['3, 20, 6, 17, 9, 14. It goes up and down.', 'Read the odd places: 3, 6, 9. Plus 3.', 'Read the even places: 20, 17, 14. Minus 3.', 'The next is 12.'],
  [(0, row(['3', '20', '6', '17', '9', '14', '?'], 50, INK, w=42)), (1, ''.join(R(15 + i * 48, 50, 42, 40, BL, 9) + tx(36 + i * 48, 70, v, 18, WH) for i, v in ((0, '3'), (2, '6'), (4, '9'))) + tx(180, 24, 'odd places: +3', 15, BL)), (2, tx(180, 116, 'even places: −3', 15, OR) + row(['20', '17', '14'], 134, OR)), (3, R(303, 50, 42, 40, GR, 9) + tx(324, 70, '12', 18, WH) + tx(180, 196, 'Next = 9 + 3 = 12', 19, GR))], 216),
 quiz('Z, W, T, Q, ?', ['M', 'N', 'O', 'P'], 1, 'Each step is minus 3. Q is 17, so 14 is N.'),
 remember('Letters → numbers', 'Try gaps, then multiplication', 'Zig-zag means two series'), also=['bank-reasoning-other-types/alphanumeric-and-word-series', 'non-verbal-reasoning/figural-analogy-classification-and-series'])

lesson(Q + 'analogy', 'Analogy and Odd One Out',
 raw('Find the bridge', ['Bird is to nest as bee is to what?', 'Make a sentence: a bird lives in a nest.', 'Use the same bridge: a bee lives in a hive.'],
  [(0, em(60, 50, '🐦', 40) + em(150, 50, '🪹', 40) + em(60, 140, '🐝', 40) + tx(150, 140, '?', 36, RD)), (1, arr(84, 50, 122, 50, BL, 3) + tx(262, 50, '“lives in a”', 17, BL)), (2, arr(84, 140, 122, 140, GR, 3) + tx(262, 140, 'hive', 24, GR))], 182),
 cards('Bridges that repeat', [('🏛️', 'Country : capital', 'Japan : Tokyo', 'Country and its capital.'), ('🌡️', 'Tool : what it measures', 'barometer : pressure', 'An instrument and what it measures.'), ('👨‍🔧', 'Worker : tool', 'surgeon : scalpel', 'A worker and the tool.'), ('🔢', 'Number : its square', '7 : 49', 'A number and its square or cube.')]),
 raw('Odd one out', ['Here is a set: 8, 27, 36, 64.', 'Look for the shared rule. 8, 27 and 64 are cubes.', '36 is not a cube, so it is the odd one.'], [(0, row(['8', '27', '36', '64'], 30, BL, w=62, h=54, size=24)), (1, tx(180, 112, '2³, 3³, 4³', 20, GR)), (2, R(183, 26, 70, 62, 'none', 12, RD, 4) + tx(180, 146, '36 is the odd one', 19, RD))], 168),
 quiz('Thermometer : Temperature :: Ammeter : ?', ['Voltage', 'Current', 'Resistance', 'Power'], 1, 'An ammeter measures electric current.'),
 remember('Make a sentence with the pair', 'Use the SAME sentence again', 'Odd one out: find the rule of three'), also=['reasoning/classification-odd-one-out', 'gate-general-aptitude/gate-ga-analogies-and-numerical-reasoning'])

lesson(Q + 'statement-and-conclusion-assumption-and-course-of-action', 'Statement Questions',
 versus('Conclusion or assumption?', ('➡️', 'Conclusion'), ('🧱', 'Assumption'), [('comes AFTER the statement', 'hidden BEFORE the statement', 'A conclusion comes out of the statement. An assumption is hidden under it.'), ('“So it must be true that …”', '“He is taking for granted that …”', 'Say these sentences in your head to test.')]),
 raw('See the hidden brick', ['A notice says: use the lift, the stairs are wet.', 'It takes for granted that people can read the notice, and that the lift works.', 'It concludes nothing about who made it wet. Do not add your own story.'],
  [(0, R(70, 20, 220, 60, YE, 12) + tx(180, 50, '“Use the lift, stairs are wet”', 14, INK, True, 'middle', 210)), (1, R(70, 100, 105, 56, GR, 8) + tx(122, 128, 'lift works', 14, WH) + R(185, 100, 105, 56, GR, 8) + tx(237, 128, 'people read it', 13, WH, True, 'middle', 98) + tx(180, 174, 'hidden bricks = assumptions ✓', 14, GR)), (2, tx(180, 204, '“Someone spilled water” ✗ your own story', 14, RD))], 222),
 flow('Course of action', [('❓', 'Is the problem real?', 'as the statement says', 'First see the problem.'), ('🛠️', 'Does the action reduce it?', 'directly', 'The action must directly reduce the problem.'), ('⚖️', 'Is it practical?', 'not extreme, not a dream', 'And it must be practical, not extreme.')], 'For action questions, ask three things.'),
 quiz('Statement: Buy only ISI-marked helmets. Which is assumed?', ['All helmets are costly', 'ISI marking shows quality', 'People dislike helmets', 'Helmets are banned'], 1, 'The advice makes sense only if the ISI mark shows quality.'),
 remember('Conclusion: 100% from the text', 'Assumption: needed for the text', 'Reject “all”, “only”, “never” unless stated'), also=['mba-entrance-verbal-reasoning-decision-making/critical-reasoning-assumptions-strengthen-and-weaken', 'bank-reasoning-other-types/critical-and-analytical-reasoning'])

lesson(Q + 'data-sufficiency', 'Data Sufficiency',
 flow('Four checks, in this order', [('1️⃣', 'Statement I alone', 'forget II', 'Try statement one alone. Forget the second.'), ('2️⃣', 'Statement II alone', 'forget I', 'Then statement two alone. Forget the first.'), ('➕', 'Both together', 'only if both failed', 'Only if both fail, join them.'), ('🚫', 'Still not enough', 'then “cannot be answered”', 'If it still fails, the data is not sufficient.')], 'You do not need the answer. You only need to know if you could find it.'),
 board('Try it', ('What is x?  I: x² = 9   II: x > 0', 'What is x? Statement one: x squared is 9. Statement two: x is more than zero.'), [('I alone: x = 3 or −3 ✗', 'One alone gives 3 or minus 3. Two answers, so not enough.'), ('II alone: any positive ✗', 'Two alone gives any positive number.'), ('Both: x = 3 ✓', 'Together, x must be 3. So both are needed.')]),
 quiz('Is n even?  I: n is divisible by 4.  II: n is less than 100.', ['Only I is enough', 'Only II is enough', 'Both are needed', 'Neither is enough'], 0, 'Any number divisible by 4 is even, so statement I alone is enough.'),
 remember('Do not solve fully', 'One clear answer = sufficient', 'Test each statement ALONE first'), also=['bank-quant-data-interpretation/data-sufficiency-in-quantitative-aptitude', 'bank-reasoning-other-types/data-sufficiency-in-reasoning'])

lesson(Q + 'counting-figures', 'Counting Figures',
 raw('Triangles in a fan', ['A big triangle has lines from the top to the base.', 'The base is cut into 4 parts. Number them 1 to 4.', 'Add the numbers: 1 plus 2 plus 3 plus 4. There are 10 triangles.'],
  [(0, poly([(180, 20), (50, 150), (310, 150)], '#eef3ff', INK, 3) + ''.join(L(180, 20, x, 150, INK, 2.5) for x in (115, 180, 245))), (1, ''.join(tx(82 + i * 65, 166, str(i + 1), 17, OR) for i in range(4))), (2, tx(180, 196, '1 + 2 + 3 + 4 = 10', 20, GR))], 214),
 raw('Squares in a grid', ['Take a 3 by 3 grid.', 'There are 9 small squares.', '4 squares of size 2.', 'And 1 of size 3. In all 14.'],
  [(0, ''.join(R(40 + i * 45, 20 + j * 45, 45, 45, WH, 0, INK, 2.5) for i in range(3) for j in range(3))), (1, tx(270, 40, '1×1 → 9', 17, BL)), (2, R(41, 21, 88, 88, 'none', 0, OR, 5) + tx(270, 76, '2×2 → 4', 17, OR)), (3, tx(270, 112, '3×3 → 1', 17, GR) + tx(270, 146, '9 + 4 + 1 = 14', 17, INK))], 176),
 formula('Shortcuts', 'Squares in n × n = 1² + 2² + … + n²', [('fan', 'triangles = n(n + 1)/2', 'For a fan with n parts, n times n plus 1 by 2.'), ('grid', '4 × 4 → 16 + 9 + 4 + 1 = 30', 'A 4 by 4 grid has 30 squares.')], 'For squares in a grid, add the squares of the numbers.'),
 quiz('Squares in a 5 × 5 grid?', ['25', '30', '55', '50'], 2, '25 + 16 + 9 + 4 + 1 is 55.'),
 remember('Fan: n(n + 1)/2', 'Grid: 1² + 2² + … + n²', 'Count by size, small to big'))

lesson(Q + 'mathematical-operations', 'Mathematical Operations',
 raw('Swap the signs first', ['If plus means times and minus means divide, solve 8 plus 6 minus 3.', 'Rewrite it with the real signs: 8 times 6 divided by 3.', 'Now follow BODMAS. The answer is 16.'],
  [(0, row(['8', '+', '6', '−', '3'], 20, BL, sel={1: OR, 3: OR})), (1, arr(130, 64, 130, 92, GR, 3) + arr(230, 64, 230, 92, GR, 3) + row(['8', '×', '6', '÷', '3'], 96, BL, sel={1: GR, 3: GR})), (2, tx(180, 166, '= 16', 26, GR))], 188),
 quiz('If A = +, B = −, C = ×: what is 5 C 4 A 6 B 3?', ['23', '27', '20', '17'], 0, '5 × 4 + 6 − 3 is 23.'),
 remember('Rewrite the whole line first', 'Then use BODMAS', 'Swap-two-signs type: test each option'), also=['non-verbal-reasoning/symbolic-and-numerical-operations'])

lesson(Q + 'jumbling-words-and-logical-order', 'Logical Order',
 flow('Put them in natural order', [('🌱', 'Seed', '1', 'A seed comes first.'), ('🌿', 'Plant', '2', 'It becomes a plant.'), ('🌸', 'Flower', '3', 'The plant flowers.'), ('🍎', 'Fruit', '4', 'The flower becomes fruit.')], 'Arrange: fruit, seed, flower, plant. Think of the real life order.'),
 raw('Dictionary order', ['Arrange: Trade, Train, Tract, Track.', 'The first three letters are the same: T, R, A. So look at the fourth.', 'C comes before D and I. Between Track and Tract, K comes before T.', 'So: Track, Tract, Trade, Train.'],
  [(0, ''.join(tx(180, 30 + i * 28, w, 20, INK) for i, w in enumerate(('Trade', 'Train', 'Tract', 'Track')))), (1, R(148, 14, 40, 112, 'none', 6, OR, 3)), (2, tx(290, 72, 'c < d < i', 17, BL) + tx(290, 98, 'k < t', 17, BL)), (3, tx(180, 152, 'Track, Tract, Trade, Train', 17, GR))], 172),
 quiz('Natural order of: Doctor, Fever, Medicine, Prescription, Recovery starts with:', ['Doctor', 'Fever', 'Medicine', 'Prescription'], 1, 'Fever comes first, then the doctor, prescription, medicine and recovery.'),
 remember('Order: time, size or cause', 'Dictionary: compare letter by letter', 'Check the first and last in the options'))
