"""Kerala SCERT Class 10 (SSLC) lessons, new textbooks (2025 onwards): Mathematics, Physics, Chemistry, Biology.
Chapter lists follow the SCERT Part 1 and Part 2 books and the SSLC unit weightage. Explanations are original, written by A2Z Prep."""
from schoollib import *

MBOOK = 'SCERT Kerala Mathematics, Standard X, Parts 1 and 2 (new textbook, 2025 onwards)'
PBOOK = 'SCERT Kerala Physics, Standard X, Parts 1 and 2 (new textbook, 2025 onwards)'
CBOOK = 'SCERT Kerala Chemistry, Standard X, Parts 1 and 2 (new textbook, 2025 onwards)'
BBOOK = 'SCERT Kerala Biology, Standard X, Parts 1 and 2 (new textbook, 2025 onwards)'
TE = '#0c8599'


def circ(cx, cy, r, c='currentColor'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="2"/>'


def pt(x, y, t, c='currentColor', dx=6, dy=-6):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/><text x="{x + dx}" y="{y + dy}" font-weight="700" fill="{c}">{t}</text>'


def onc(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def L2(x1, y1, x2, y2, c='currentColor', w=2, dash=''):
    return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'


# ---------- figures ----------
_O = (110, 110); _R = 80
_A, _B, _P, _Q = onc(*_O, _R, 200), onc(*_O, _R, 340), onc(*_O, _R, 95), onc(*_O, _R, 140)
INSCRIBED = fig(380, 210, circ(*_O, _R) + L2(*_A, *_O, BL) + L2(*_B, *_O, BL) + L2(*_A, *_P, OR) + L2(*_B, *_P, OR) + L2(*_A, *_Q, GR) + L2(*_B, *_Q, GR)
                + pt(*_O, 'O', BL, 6, 16) + pt(*_A, 'A', dx=-16, dy=12) + pt(*_B, 'B', dx=4, dy=14) + pt(*_P, 'P', OR) + pt(*_Q, 'Q', GR, -16)
                + f'<g font-size="12"><text x="220" y="50" fill="{BL}" font-weight="700">∠AOB = 2 × ∠APB</text><text x="220" y="80" fill="{OR}">∠APB = ∠AQB</text><text x="220" y="104" fill="{GR}">(same arc AB, same side)</text><text x="220" y="140">All angles on the</text><text x="220" y="158">major arc that stand on</text><text x="220" y="176">arc AB are equal.</text></g>',
                'Angle at the centre is twice the angle on the circle; angles on the same arc are equal',
                'Arc AB makes ∠AOB at the centre and ∠APB, ∠AQB on the circle. The centre angle is double, and the angles on the circle are equal.')
_K = [onc(*_O, _R, d) for d in (150, 40, -30, -140)]
CYCLIC = fig(380, 210, circ(*_O, _R) + ''.join(L2(*_K[i], *_K[(i + 1) % 4], PU) for i in range(4))
             + ''.join(pt(*_K[i], 'ABCD'[i], PU, -18 if i in (0, 3) else 6, 14 if i > 1 else -6) for i in range(4))
             + f'<g font-size="12"><text x="222" y="60" font-weight="700" fill="{PU}">Cyclic quadrilateral</text><text x="222" y="88">∠A + ∠C = 180°</text><text x="222" y="110">∠B + ∠D = 180°</text><text x="222" y="146">Converse: if opposite</text><text x="222" y="164">angles add to 180°, the four</text><text x="222" y="182">corners lie on one circle.</text></g>',
             'Cyclic quadrilateral with opposite angles adding to 180 degrees', 'All four corners on one circle: each pair of opposite angles adds up to 180°.')
_T = (200, 30)
TANGENT = fig(380, 220, circ(110, 120, 70) + L2(110, 120, 110, 50, BL) + L2(10, 50, 300, 50, OR) + f'<path d="M110 62h12v-12" fill="none" stroke="{BL}"/>'
              + pt(110, 120, 'O', BL, 6, 16) + pt(110, 50, 'T', OR, -4, -10)
              + L2(330, 140, 180, 120 - 70 * 0.98, GR) + L2(330, 140, 180 - 0, 190, GR)
              + f'<g font-size="12"><text x="250" y="40" fill="{OR}" font-weight="700">tangent ⟂ radius</text><text x="238" y="176" fill="{GR}">equal tangents</text><text x="238" y="194" fill="{GR}">from one outside point</text></g>',
              'A tangent touches a circle at one point and is perpendicular to the radius there', 'The tangent at T is perpendicular to the radius OT. Two tangents drawn from an outside point are equal in length.')
CHORDS = fig(360, 200, circ(100, 100, 80) + L2(*onc(100, 100, 80, 160), *onc(100, 100, 80, -20), BL) + L2(*onc(100, 100, 80, 100), *onc(100, 100, 80, 250), OR)
             + f'<g font-size="12" font-weight="700"><text x="20" y="84" fill="{BL}">A</text><text x="176" y="140" fill="{BL}">B</text><text x="78" y="22" fill="{OR}">C</text><text x="60" y="194" fill="{OR}">D</text><text x="84" y="94">P</text></g>'
             + f'<g font-size="12"><text x="200" y="70" font-weight="700">PA × PB = PC × PD</text><text x="200" y="96">Chords AB and CD</text><text x="200" y="114">cross at P.</text><text x="200" y="150">Outside point with a</text><text x="200" y="168">tangent PT: PT² = PA × PB</text></g>',
             'Two chords crossing inside a circle', 'When two chords cross, the products of the two parts of each chord are equal.')
PYR = fig(340, 210, f'''<path d="M60 170L200 170L250 130L110 130Z" fill="{BL}" fill-opacity=".08" stroke="{BL}" stroke-width="2"/><path d="M155 30L60 170M155 30L200 170M155 30L250 130M155 30L110 130" stroke="{BL}" stroke-width="2"/>
<path d="M155 30L155 150" stroke="{OR}" stroke-dasharray="5 4" stroke-width="2"/><path d="M155 30L130 170" stroke="{GR}" stroke-dasharray="5 4" stroke-width="2"/><circle cx="155" cy="150" r="3" fill="{OR}"/>
<g font-size="12" font-weight="700"><text x="160" y="110" fill="{OR}">h</text><text x="118" y="112" fill="{GR}">l</text><text x="120" y="190">a</text><text x="210" y="60">e</text></g>
<g font-size="12"><text x="262" y="60" fill="{OR}">h = height</text><text x="262" y="80" fill="{GR}">l = slant height</text><text x="262" y="100">e = lateral edge</text><text x="262" y="120">a = base edge</text></g>''',
          'Square pyramid with its height, slant height and lateral edge', 'Square pyramid: height h, slant height l (from the top to the middle of a base edge) and lateral edge e.')
SPECIAL = fig(360, 170, f'''<path d="M20 140H140V20Z" fill="{BL}" fill-opacity=".1" stroke="{BL}" stroke-width="2"/><path d="M128 140v-12h12" fill="none" stroke="{BL}"/>
<g font-size="12" font-weight="700"><text x="70" y="158">1</text><text x="146" y="84">1</text><text x="58" y="74">√2</text><text x="28" y="134">45°</text><text x="114" y="40">45°</text></g>
<path d="M200 140H340V59Z" fill="{OR}" fill-opacity=".1" stroke="{OR}" stroke-width="2"/><path d="M328 140v-12h12" fill="none" stroke="{OR}"/>
<g font-size="12" font-weight="700"><text x="262" y="158">√3</text><text x="346" y="104">1</text><text x="260" y="92">2</text><text x="208" y="134">30°</text><text x="318" y="80">60°</text></g>''',
              'The 45-45-90 and 30-60-90 triangles with their side ratios', 'Sides of the two special right triangles: 1 : 1 : √2 and 1 : √3 : 2.')
TRIG = fig(320, 180, f'''<path d="M30 150H250V40Z" fill="{BL}" fill-opacity=".08" stroke="{BL}" stroke-width="2"/><path d="M238 150v-12h12" fill="none" stroke="{BL}"/><path d="M62 150a32 32 0 0 0-3-14" fill="none" stroke="{PK}" stroke-width="2"/>
<g font-size="12" font-weight="700"><text x="66" y="144" fill="{PK}">θ</text><text x="120" y="170">adjacent</text><text x="256" y="100">opposite</text><text x="110" y="86" transform="rotate(-27 130 90)">hypotenuse</text></g>''',
           'Right triangle labelled opposite, adjacent and hypotenuse for angle theta', 'For the angle θ: sin θ = opposite/hypotenuse, cos θ = adjacent/hypotenuse, tan θ = opposite/adjacent.')
SECLINE = fig(320, 200, plot([(lambda x: 0.5 * x + 1, BL)], -2, 8, -1, 6, [(2, 2, 'A(2, 2)', GR), (6, 4, 'B(6, 4)', OR)]),
              'Line through A(2, 2) and B(6, 4)', 'From A to B: 4 steps right and 2 steps up, so the slope is 2/4 = ½.')
CHANCE = fig(320, 170, ''.join(f'<rect x="{20 + 34 * c}" y="{12 + 24 * r}" width="30" height="20" rx="4" fill="{GR if (r + c + 2) == 7 else BL}" fill-opacity="{.75 if (r + c + 2) == 7 else .12}"/><text x="{35 + 34 * c}" y="{27 + 24 * r}" text-anchor="middle" font-size="11">{r + 1},{c + 1}</text>' for r in range(6) for c in range(6))
               + f'<g font-size="12"><text x="232" y="40" font-weight="700">36 pairs</text><text x="232" y="62" fill="{GR}" font-weight="700">6 add to 7</text><text x="232" y="96">P(sum 7)</text><text x="232" y="114">= 6/36 = 1/6</text></g>',
               'All 36 outcomes of throwing two dice, with the six that add to 7 shaded', 'Two dice give 6 × 6 = 36 equally likely pairs. Six of them add up to 7.')

MATHS = [
 ('arithmetic-sequences', 1, 'Arithmetic Sequences', 'Sequences that grow by a fixed amount: the common difference, any term and checking if a number belongs.', lesson(
  'In an arithmetic sequence you add the same number every time, so any term can be reached in one jump instead of counting step by step.',
  [p('Take 5, 8, 11, 14, … . Each term is 3 more than the one before: 3 is the <b>common difference</b> d. To reach the 10th term from the 1st you take 9 steps of 3, so x₁₀ = 5 + 9 × 3 = 32.'),
   T([['1st', '5', '5'], ['2nd', '8', '5 + 1 × 3'], ['3rd', '11', '5 + 2 × 3'], ['nth', '?', '5 + (n − 1) × 3 = 3n + 2']], ['Position', 'Term', 'How it is built']),
   p('<b>Jumping between terms.</b> The gap between any two terms is the common difference times the number of steps between them: x₁₂ − x₅ = 7d. So if the 5th term is 20 and the 12th is 41, then 7d = 21 and d = 3.'),
   p('<b>Does a number belong?</b> Every term is the first term plus a whole number of d’s. So (number − first term) must be a whole multiple of d. In 5, 8, 11, …, is 100 a term? 100 − 5 = 95, which is not a multiple of 3, so no. Is 101? 101 − 5 = 96 = 32 × 3, so yes: it is the 33rd term.'),
   p('<b>Terms equally far from the middle.</b> In 5, 8, 11, 14, 17, the 2nd and 4th terms add to 8 + 14 = 22, twice the middle term 11. In general, if three terms are equally spaced, the middle one is the average of the other two.')],
  ['Common difference d = any term − the term before it.', 'Going m steps forward adds m × d.', 'If d is positive the terms grow; if negative they shrink; if 0 all terms are equal.', 'In a sequence of the form dn + b, every term leaves the same remainder when divided by d.'],
  ['<b>nth term</b>: xₙ = x₁ + (n − 1)d', '<b>Gap between terms</b>: xₘ − xₙ = (m − n)d', '<b>Number of terms</b> from x₁ to xₙ: n = (xₙ − x₁)/d + 1'],
  ('The 4th term of an arithmetic sequence is 23 and the 9th term is 48. Find the first term and the 20th term.', 'From the 4th to the 9th term is 5 steps: 5d = 48 − 23 = 25, so d = 5.', 'First term = 23 − 3 × 5 = 8.', '20th term = 8 + 19 × 5 = <b>103</b>.'),
  ['Using n instead of (n − 1) in the nth-term formula.', 'Forgetting that d can be negative or a fraction.', 'Saying a number belongs without checking that the position worked out is a whole number.'])),
 ('circles-and-angles', 2, 'Circles and Angles', 'Angles at the centre and on the circle, angles in a semicircle and cyclic quadrilaterals.', lesson(
  'An arc of a circle makes an angle at the centre that is exactly twice any angle it makes on the circle, and almost every result in this chapter follows from that.',
  [INSCRIBED,
   p('<b>Why it is double.</b> Join P to O and extend. The two triangles OAP and OBP are isosceles (OA = OP = OB, all radii), so each exterior angle at O equals twice an angle at P. Adding gives ∠AOB = 2∠APB.'),
   p('<b>Angles on the same arc are equal.</b> Every point on the major arc sees arc AB at half of ∠AOB, so they all see it at the same angle. Points on the other side (the minor arc) see it at 180° minus that angle.'),
   p('<b>Angle in a semicircle.</b> If AB is a diameter, ∠AOB = 180°, so any angle on the circle standing on AB is 90°.'),
   CYCLIC,
   p('<b>Why opposite angles of a cyclic quadrilateral add to 180°.</b> ∠A and ∠C stand on the two arcs that make up the whole circle. Their centre angles add to 360°, so ∠A + ∠C = 180°. The converse is also true, and it is the test for whether four points lie on a circle. The exterior angle of a cyclic quadrilateral equals the interior opposite angle.')],
  ['Centre angle = 2 × angle on the circle on the same arc.', 'Angles in the same segment are equal.', 'Angle in a semicircle = 90°.', 'Opposite angles of a cyclic quadrilateral add to 180°; if they do not, the four points are not on one circle.'],
  ['∠ at centre = 2 × ∠ on circle (same arc)', 'Cyclic quadrilateral: ∠A + ∠C = ∠B + ∠D = 180°'],
  ('In a circle with centre O, ∠AOB = 130°. P is a point on the major arc and Q on the minor arc. Find ∠APB and ∠AQB.', '∠APB = 130° ÷ 2 = <b>65°</b>.', 'APBQ is a cyclic quadrilateral, so ∠AQB = 180° − 65° = <b>115°</b>.'),
  ['Halving the wrong angle: the centre angle is the bigger one.', 'Using the reflex centre angle for a point on the minor arc and forgetting to subtract from 180°.', 'Assuming any quadrilateral is cyclic.'])),
 ('arithmetic-sequences-and-algebra', 3, 'Arithmetic Sequences and Algebra', 'The algebraic form of a sequence, sums of terms and finding a sequence from its sum.', lesson(
  'Every arithmetic sequence is xₙ = an + b for some numbers a and b, and the sum of its first n terms is always of the form pn² + qn.',
  [p('<b>Algebraic form.</b> xₙ = x₁ + (n − 1)d = dn + (x₁ − d). So 5, 8, 11, … is 3n + 2. The number multiplying n is the common difference. Read it backwards too: 7n − 4 is the sequence 3, 10, 17, … with d = 7.'),
   p('<b>Adding terms by pairing.</b> Write the sum forwards and backwards: each pair (first + last), (second + second-last), … has the same total. There are n terms, so n/2 pairs: Sₙ = n/2 × (x₁ + xₙ).'),
   T([['1 + 2 + 3 + … + n', 'n(n + 1)/2', '1 + 2 + … + 100 = 5050'], ['1 + 3 + 5 + … (n terms)', 'n²', 'first 10 odd numbers add to 100'], ['2 + 4 + 6 + … (n terms)', 'n(n + 1)', 'first 10 even numbers add to 110']], ['Sum', 'Formula', 'Example']),
   p('<b>The sum is a quadratic in n.</b> Put xₙ = x₁ + (n − 1)d into the pairing formula: Sₙ = (d/2)n² + (x₁ − d/2)n. For 5, 8, 11, …: Sₙ = 1.5n² + 3.5n. A sum formula has no constant term.'),
   p('<b>Going back from a sum.</b> If the sum of the first n terms is given, the first term is S₁, and any term is xₙ = Sₙ − Sₙ₋₁. Example: Sₙ = 2n² + 3n gives S₁ = 5, S₂ = 14, so x₂ = 9 and d = 4: the sequence is 5, 9, 13, ….')],
  ['xₙ = dn + (x₁ − d): the coefficient of n is d.', 'Sum = number of terms × average of first and last.', 'Sₙ = (d/2)n² + (x₁ − d/2)n.', 'xₙ = Sₙ − Sₙ₋₁; and d = 2 × (coefficient of n²) in the sum formula.'],
  ['Sₙ = n/2 (x₁ + xₙ) = n/2 [2x₁ + (n − 1)d]', '1 + 2 + … + n = n(n + 1)/2', 'Sum of first n odd numbers = n²'],
  ('Find the sum of all two-digit numbers that leave remainder 1 when divided by 4.', 'They are 13, 17, 21, …, 97 with d = 4.', 'Number of terms = (97 − 13)/4 + 1 = 22.', 'Sum = 22/2 × (13 + 97) = 11 × 110 = <b>1210</b>.'),
  ['Counting terms as (last − first)/d and forgetting the +1.', 'Treating the sum formula Sₙ as the nth term.', 'Thinking a sequence with formula like n² + 1 is arithmetic: its differences are not constant.'])),
 ('mathematics-of-chance', 4, 'Mathematics of Chance', 'Probability as a fraction, counting pairs of outcomes and probability from areas.', lesson(
  'Probability is the fraction of equally likely outcomes that give the result you want, a number from 0 (impossible) to 1 (certain).',
  [p('A box has 4 red and 6 blue beads. Picking one without looking, each bead is equally likely, so P(red) = 4/10 = 2/5 and P(blue) = 3/5. The two add to 1, because one of them must happen.'),
   CHANCE,
   p('<b>Pairs of outcomes.</b> When two things happen together (two dice, a bead from each of two boxes, a boy and a girl from two groups), the number of possible pairs is the product: m outcomes × n outcomes = mn pairs. List or count the pairs you want, then divide.'),
   p('<b>Probability from areas.</b> If a point is chosen at random inside a shape, the chance it lands in a smaller region is (area of region) ÷ (whole area). A dot dropped in a square of side 2 lands inside the inscribed circle (radius 1) with probability π/4.'),
   p('<b>At least one.</b> It is often easier to find the chance that something does <i>not</i> happen at all and subtract from 1. P(at least one six in two throws) = 1 − P(no six) = 1 − 25/36 = 11/36.')],
  ['0 ≤ probability ≤ 1.', 'P(not A) = 1 − P(A).', 'Two independent choices: total pairs = product of the counts.', 'Geometric probability = favourable area ÷ total area.'],
  ['P(event) = favourable outcomes ÷ total outcomes', 'P(not A) = 1 − P(A)', 'Pairs from m and n choices = m × n'],
  ('One box has 3 white and 2 black balls; another has 4 white and 1 black. One ball is taken from each. What is the probability that both are white?', 'Total pairs = 5 × 5 = 25.', 'Pairs with both white = 3 × 4 = 12.', 'P(both white) = <b>12/25</b>.'),
  ['Adding the counts of two boxes instead of multiplying to get pairs.', 'Counting (1, 2) and (2, 1) as one outcome with dice: they are different.', 'Giving a probability greater than 1.'])),
 ('second-degree-equations', 5, 'Second Degree Equations', 'Solving ax² + bx + c = 0 by completing the square and by the formula, and choosing sensible answers.', lesson(
  'A second degree (quadratic) equation can always be solved by turning one side into a perfect square, and the quadratic formula is that method done once for all.',
  [p('<b>The idea.</b> x² + 6x = 16. Since (x + 3)² = x² + 6x + 9, add 9 to both sides: (x + 3)² = 25. So x + 3 = 5 or −5, giving x = 2 or x = −8.'),
   p('<b>Completing the square in general.</b> For x² + bx, add (b/2)². If the coefficient of x² is not 1, divide through by it first.'),
   p('<b>The formula.</b> Doing the same steps for ax² + bx + c = 0 gives x = [−b ± √(b² − 4ac)] / 2a. The number b² − 4ac (the <b>discriminant</b>) tells you what to expect before you solve.'),
   T([['b² − 4ac > 0', 'two different answers'], ['b² − 4ac = 0', 'one answer (both roots equal)'], ['b² − 4ac < 0', 'no real answer']], ['Discriminant', 'Solutions']),
   p('<b>Word problems.</b> Translate to an equation, solve, then check which root makes sense: a length, a number of people or a speed cannot be negative.')],
  ['Get the equation in the form ax² + bx + c = 0 before using the formula.', 'Add (half the coefficient of x)² to complete the square.', 'A second degree equation has at most two answers.', 'Always check answers against the story of the problem.'],
  ['x = [−b ± √(b² − 4ac)] / 2a', 'Discriminant D = b² − 4ac'],
  ('The length of a rectangle is 3 m more than its breadth, and its area is 40 m². Find its sides.', 'Breadth x, length x + 3: x(x + 3) = 40, so x² + 3x − 40 = 0.', 'D = 9 + 160 = 169, √D = 13.', 'x = (−3 ± 13)/2 = 5 or −8. A length cannot be negative, so breadth = 5 m, length = <b>8 m</b>.'),
  ['Forgetting the ± and losing one root.', 'Using b instead of −b in the formula.', 'Keeping a negative answer for a length.'])),
 ('trigonometry', 6, 'Trigonometry', 'Special triangles, sine, cosine and tangent, area and the sine rule, and heights and distances.', lesson(
  'In right triangles with the same angles the sides are always in the same ratio, so the ratio is fixed by the angle alone: that ratio is what sin, cos and tan measure.',
  [SPECIAL,
   p('These two triangles give exact values. In the 30-60-90 triangle the side opposite 30° is half the hypotenuse.'),
   TRIG,
   T([['sin', '1/2', '1/√2', '√3/2'], ['cos', '√3/2', '1/√2', '1/2'], ['tan', '1/√3', '1', '√3']], ['', '30°', '45°', '60°']),
   p('<b>Area of any triangle.</b> If two sides a and b and the angle C between them are known, the height on side a is b sin C, so area = ½ ab sin C.'),
   p('<b>Sine rule.</b> In any triangle a/sin A = b/sin B = c/sin C. This common ratio is the diameter of the circle through the three corners.'),
   p('<b>Heights and distances.</b> Looking up at the top of a tower makes an <b>angle of elevation</b>; looking down from a height makes an <b>angle of depression</b>. Draw the right triangle and use tan = height ÷ distance.')],
  ['sin θ = opp/hyp, cos θ = adj/hyp, tan θ = opp/adj = sin θ/cos θ.', 'sin²θ + cos²θ = 1.', 'sin(90° − θ) = cos θ.', 'Area = ½ ab sin C works for every triangle.'],
  ['Area = ½ ab sin C', 'a/sin A = b/sin B = c/sin C', 'tan(elevation) = height ÷ horizontal distance'],
  ('From a point 30 m from the foot of a tree, the angle of elevation of its top is 60°. Find the height of the tree.', 'tan 60° = height ÷ 30.', 'Height = 30 × √3 ≈ 30 × 1.73.', 'Height ≈ <b>51.9 m</b>.'),
  ['Mixing up opposite and adjacent sides.', 'Measuring the angle of depression from the vertical instead of the horizontal.', 'Using ½ ab sin C with an angle that is not between sides a and b.'])),
 ('coordinates', 7, 'Coordinates', 'Locating points, distance between two points, and shapes on the coordinate plane.', lesson(
  'Coordinates turn geometry into arithmetic: the distance between two points comes straight from Pythagoras.',
  [p('Two perpendicular number lines, the x-axis and y-axis, meet at the origin (0, 0). A point (x, y) is x units across and y units up.'),
   p('<b>Points on lines parallel to an axis.</b> If two points have the same y-coordinate, the distance is just the difference of the x’s. This helps with rectangles whose sides are parallel to the axes: if (1, 2) and (6, 5) are opposite corners, the other two corners are (6, 2) and (1, 5).'),
   p('<b>Distance between any two points.</b> The horizontal and vertical gaps form a right triangle with the segment as hypotenuse, so distance = √[(x₂ − x₁)² + (y₂ − y₁)²].'),
   p('<b>Three points on a line.</b> If the two shorter distances add up to the longest, the points are collinear; otherwise they form a triangle. Distances also tell you if a triangle is isosceles, equilateral or right-angled (check Pythagoras).')],
  ['Distance from the origin to (x, y) is √(x² + y²).', 'Points with the same x lie on a vertical line; same y, on a horizontal line.', 'Squaring removes the sign, so the order of subtraction does not matter.'],
  ['Distance = √[(x₂ − x₁)² + (y₂ − y₁)²]'],
  ('Show that A(1, 1), B(4, 5) and C(7, 9) lie on a line.', 'AB = √(9 + 16) = 5, BC = √(9 + 16) = 5, AC = √(36 + 64) = 10.', 'AB + BC = 10 = AC.', 'So the three points are <b>collinear</b>.'),
  ['Adding the gaps instead of squaring and adding.', 'Swapping x and y coordinates.', 'Forgetting the square root at the end.'])),
 ('tangents', 8, 'Tangents', 'Tangents and radii, equal tangents, the tangent–chord angle and circles inside triangles and quadrilaterals.', lesson(
  'A tangent touches a circle at exactly one point and is always at right angles to the radius drawn to that point.',
  [TANGENT,
   p('<b>Why equal tangents.</b> From an outside point P draw tangents PA and PB. Triangles OAP and OBP are right-angled with the same hypotenuse OP and equal radii OA = OB, so PA = PB, and OP bisects the angle between the tangents.'),
   p('<b>Tangent and chord.</b> The angle between a tangent and a chord through the point of contact equals the angle the chord makes on the circle on the other side (the alternate segment).'),
   p('<b>Circle inside a quadrilateral.</b> If a circle touches all four sides of a quadrilateral, the tangent pieces from each corner are equal, so the sums of opposite sides are equal: AB + CD = AD + BC.'),
   p('<b>Incircle of a triangle.</b> The centre is where the angle bisectors meet. If r is the radius and s is half the perimeter, the area of the triangle is r × s. The tangent piece from a corner equals s minus the opposite side.')],
  ['Tangent ⟂ radius at the point of contact.', 'Two tangents from one outside point are equal.', 'Tangent–chord angle = angle in the alternate segment.', 'Area of a triangle = inradius × semiperimeter.'],
  ['PA = PB (tangents from P)', 'PT² = OP² − r²', 'Area of triangle = r × s'],
  ('The distance of a point P from the centre of a circle of radius 5 cm is 13 cm. Find the length of a tangent from P.', 'The tangent, radius and OP form a right triangle with the right angle at the point of contact.', 'PT² = 13² − 5² = 169 − 25 = 144.', 'PT = <b>12 cm</b>.'),
  ['Putting the right angle at P instead of at the point of contact.', 'Thinking a line through two points of the circle is a tangent: that is a secant.', 'Forgetting that the incircle centre is on the angle bisectors, not the perpendicular bisectors.'])),
 ('polynomials-and-equations', 9, 'Polynomials and Equations', 'Factorising second degree polynomials, finding two numbers from their sum and product, and the quadratic formula.', lesson(
  'Factorising a second degree polynomial is the same job as solving the equation it makes: the factors x − a and x − b give the answers a and b.',
  [p('<b>Factors and solutions.</b> If x² − 5x + 6 = (x − 2)(x − 3), then the equation x² − 5x + 6 = 0 has answers 2 and 3. Conversely, if p(a) = 0 then x − a is a factor of p(x).'),
   p('<b>Two numbers from their sum and product.</b> To factorise x² − sx + p we need two numbers with sum s and product p. Their difference is √(s² − 4p), because (a − b)² = (a + b)² − 4ab. From the sum and the difference, the numbers are (sum ± difference)/2.'),
   ex('Factorise x² − 13x + 40.', 'Sum 13, product 40.', 'Difference = √(169 − 160) = 3.', 'Numbers: (13 + 3)/2 = 8 and (13 − 3)/2 = 5.', 'x² − 13x + 40 = <b>(x − 8)(x − 5)</b>.'),
   p('<b>Where the formula comes from.</b> For ax² + bx + c, the two roots have sum −b/a and product c/a. Using the sum-and-difference idea, the difference of the roots is √(b² − 4ac)/a, which gives x = [−b ± √(b² − 4ac)]/2a.')],
  ['p(a) = 0 ⇔ (x − a) is a factor.', 'For ax² + bx + c: sum of roots = −b/a, product = c/a.', 'If b² − 4ac is not a perfect square, the polynomial has no factors with whole-number coefficients.'],
  ['(a − b)² = (a + b)² − 4ab', 'Sum of roots = −b/a, product of roots = c/a'],
  ('Find a second degree polynomial whose roots are 3 and −5.', 'Sum = −2, product = −15.', 'Polynomial = x² − (sum)x + product.', '= <b>x² + 2x − 15</b>.'),
  ['Getting the signs of the factors wrong: root 3 gives factor (x − 3).', 'Forgetting to divide by a when a ≠ 1.', 'Taking the difference as s² − 4p without the square root.'])),
 ('circles-and-lines', 10, 'Circles and Lines', 'Crossing chords, the product of the parts, and tangents and secants from an outside point.', lesson(
  'Through a fixed point, every line that cuts a circle gives the same product of the two distances to the circle.',
  [CHORDS,
   p('<b>Why the products are equal.</b> Join AC and BD. Triangles PAC and PDB have equal angles (angles in the same segment), so they are similar, and PA/PD = PC/PB, which gives PA × PB = PC × PD.'),
   p('<b>The product for a point inside.</b> If P is at distance d from the centre of a circle of radius r, every chord through P gives PA × PB = r² − d². The chord through P perpendicular to OP is bisected at P, so each half is √(r² − d²).'),
   p('<b>Point outside: tangent and secant.</b> If a line from an outside point P cuts the circle at A and B, and PT is a tangent, then PA × PB = PT². This is used to construct a square with the same area as a rectangle: the tangent length is the side of the square.')],
  ['Two chords crossing: products of parts are equal.', 'Inside point: PA × PB = r² − d².', 'Outside point: PA × PB = PT² = d² − r².'],
  ['PA × PB = PC × PD', 'PA × PB = PT²'],
  ('Two chords AB and CD of a circle cross at P. PA = 6 cm, PB = 4 cm and PC = 3 cm. Find PD.', 'PA × PB = PC × PD.', '6 × 4 = 3 × PD.', 'PD = <b>8 cm</b>.'),
  ['Multiplying a part by the whole chord.', 'Using PA + PB instead of the product.', 'Mixing up which parts belong to which chord.'])),
 ('geometry-and-algebra', 11, 'Geometry and Algebra', 'Dividing a segment in a ratio, slope, equations of lines and the equation of a circle.', lesson(
  'Lines and circles can be described by equations in x and y, so geometric questions become algebra.',
  [p('<b>Midpoint and dividing in a ratio.</b> The midpoint of (x₁, y₁) and (x₂, y₂) is the average of the coordinates. The point dividing the segment in the ratio m : n (from the first point) is ((nx₁ + mx₂)/(m + n), (ny₁ + my₂)/(m + n)).'),
   p('<b>Fourth vertex of a parallelogram.</b> The diagonals bisect each other, so for parallelogram ABCD, A + C = B + D (adding coordinates). D = A + C − B.'),
   SECLINE,
   p('<b>Slope.</b> For a line through two points, slope = (y₂ − y₁)/(x₂ − x₁): how much y changes for each step in x. Parallel lines have equal slopes; perpendicular lines have slopes whose product is −1.'),
   p('<b>Equation of a line.</b> Through (x₁, y₁) with slope m: y − y₁ = m(x − x₁). Any point (x, y) on the line satisfies it, and points off the line do not.'),
   p('<b>Equation of a circle.</b> A point (x, y) is on the circle with centre (a, b) and radius r exactly when its distance from the centre is r: (x − a)² + (y − b)² = r². With centre at the origin: x² + y² = r².')],
  ['Slope of a horizontal line is 0; a vertical line has no slope.', 'Parallel: equal slopes. Perpendicular: product −1.', 'To check if a point is on a line or circle, substitute its coordinates.'],
  ['Midpoint = ((x₁ + x₂)/2, (y₁ + y₂)/2)', 'Slope m = (y₂ − y₁)/(x₂ − x₁)', 'Line: y − y₁ = m(x − x₁)', 'Circle: (x − a)² + (y − b)² = r²'],
  ('Find the equation of the line through (2, 3) and (6, 11).', 'Slope = (11 − 3)/(6 − 2) = 2.', 'y − 3 = 2(x − 2).', 'So <b>y = 2x − 1</b>. Check with (6, 11): 2 × 6 − 1 = 11 ✓.'),
  ['Subtracting coordinates in different orders on the top and bottom of the slope.', 'Swapping m and n in the ratio formula.', 'Forgetting to square r in the circle equation.'])),
 ('solids', 12, 'Solids', 'Pyramids, cones and spheres: surface areas and volumes, and how they connect.', lesson(
  'A pyramid or cone holds exactly one third of the prism or cylinder with the same base and height, and a sphere holds two thirds of the cylinder that just encloses it.',
  [PYR,
   p('<b>Square pyramid.</b> The slant height l, half the base edge and the height h form a right triangle: l² = h² + (a/2)². The lateral surface is four triangles: 2al. Total surface area = a² + 2al. Volume = ⅓ a²h.'),
   p('<b>Cone.</b> Slant height l² = r² + h². Curved surface area = πrl, total = πr(l + r), volume = ⅓πr²h.'),
   p('<b>A cone made from a sector.</b> Rolling a sector into a cone: the radius of the sector becomes the slant height, and the arc length becomes the circumference of the base. So if a sector of radius 12 cm and angle 120° is rolled up, the base circumference = (120/360) × 2π × 12 = 8π, giving base radius 4 cm.'),
   p('<b>Sphere.</b> Surface area = 4πr², volume = (4/3)πr³. A hemisphere has curved area 2πr², total 3πr², volume (2/3)πr³. A sphere fitting exactly in a cylinder (height 2r) has volume 2/3 of the cylinder, and its surface area equals the curved surface of the cylinder.')],
  ['Volume of a pyramid or cone = ⅓ × base area × height.', 'Slant height is always longer than the height.', 'A sector’s radius becomes the cone’s slant height; its arc becomes the base circumference.', 'Keep all lengths in the same unit before calculating.'],
  ['Square pyramid: V = ⅓a²h, lateral area = 2al', 'Cone: V = ⅓πr²h, curved area = πrl, l² = r² + h²', 'Sphere: A = 4πr², V = (4/3)πr³'],
  ('A cone has base radius 6 cm and height 8 cm. Find its slant height, curved surface area and volume (in terms of π).', 'l = √(36 + 64) = 10 cm.', 'Curved surface area = π × 6 × 10 = <b>60π cm²</b>.', 'Volume = ⅓ × π × 36 × 8 = <b>96π cm³</b>.'),
  ['Using height instead of slant height in surface area formulas.', 'Forgetting the ⅓ for pyramids and cones.', 'Using the diameter in place of the radius.'])),
 ('statistics', 13, 'Statistics', 'Mean and median, why the median resists extreme values, and the median of grouped data.', lesson(
  'The median is the middle value of data in order, so a few very large or very small values cannot pull it far, unlike the mean.',
  [p('<b>Mean versus median.</b> Daily wages of 7 workers: 400, 450, 450, 500, 550, 600, 3000. The mean is 850, more than six of the seven earn. The median (4th value) is 500, which describes the typical worker better.'),
   p('<b>Median of listed data.</b> Arrange in order. With an odd number n of values, the median is the ((n + 1)/2)th. With an even number, it is the average of the two middle values.'),
   p('<b>Median from a frequency table.</b> Add up the frequencies as you go (cumulative frequency) and find the row where the middle position falls.'),
   p('<b>Median of grouped data.</b> When only class intervals are given, assume the values in a class are spread evenly. If a class of width h contains f values, split it into f equal parts and take each value at the middle of its part: the values then form an arithmetic sequence with first term (lower limit + h/2f) and common difference h/f. Find the position of the median inside the median class and pick that term.'),
   ex('Marks of 40 students: 0–10: 4, 10–20: 6, 20–30: 12, 30–40: 10, 40–50: 8. Find the median.', 'Cumulative frequencies: 4, 10, 22, 32, 40. With 40 values the middle lies between the 20th and 21st.', 'Both are in 20–30 (values 11 to 22): they are its 10th and 11th values.', 'Values in 20–30 form an arithmetic sequence: first term 20 + 10/24 ≈ 20.42, difference 10/12 ≈ 0.83. So the 10th ≈ 27.92 and the 11th ≈ 28.75.', 'Median ≈ (27.92 + 28.75)/2 ≈ <b>28.3</b>. (The same as lower limit + (n/2 − cumulative frequency before) ÷ f × h = 20 + 10/12 × 10.)')],
  ['The median divides the data into two halves of equal size.', 'Extreme values change the mean much more than the median.', 'For grouped data the median is an estimate, based on assuming values are evenly spread.'],
  ['Median position (n odd) = (n + 1)/2', 'Grouped: values in a class form an arithmetic sequence with d = h/f'],
  ('Find the median of 12, 7, 15, 9, 20, 11.', 'In order: 7, 9, 11, 12, 15, 20.', 'Six values: the middle two are 11 and 12.', 'Median = <b>11.5</b>.'),
  ['Finding the middle of unsorted data.', 'Taking the middle class, not the class with the middle cumulative frequency.', 'Using class marks for the median as if every value were at the centre of its class.'])),
]
