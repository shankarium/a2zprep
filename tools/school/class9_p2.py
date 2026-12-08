"""Class 9 Maths, Ganita Manjari Part II (chapters 9–14). Original explanations."""
from schoollib import *

MATHS2 = [
 ('propositions', 9, 'Propositions and their Converses', 'Statements that are true or false, "if–then" statements, their converses and counterexamples.', lesson(
  'A proposition is a statement that is either true or false; swapping the "if" and "then" parts gives its converse, which may or may not be true.',
  [flowfig(['if P|then Q', 'converse:|if Q then P', 'test with|examples', 'prove, or|disprove'], [BL, PU, OR, GR], 'How to examine a statement and its converse', 'One counterexample is enough to show a statement is false.', bw=90),
   T([['If a number is divisible by 4, it is even.', 'True', 'If a number is even, it is divisible by 4.', 'False (6)'], ['If a triangle is equilateral, all its angles are 60°.', 'True', 'If all angles are 60°, the triangle is equilateral.', 'True'], ['If x = 3, then x² = 9.', 'True', 'If x² = 9, then x = 3.', 'False (x = −3)']], ['Statement', 'True?', 'Converse', 'True?']),
   p('<b>If and only if:</b> when a statement and its converse are both true, we join them: "a triangle is equilateral <i>if and only if</i> all its angles are 60°".'),
   p('<b>Counterexample:</b> to show "every prime is odd" is false, one example is enough: 2 is prime and even.')],
  ['Questions and commands are not propositions: they are neither true nor false.', 'Checking many examples does not prove a statement; one counterexample disproves it.', 'Many theorems in geometry come in pairs: a theorem and its converse.'],
  None, ('Write the converse of "If two angles are vertically opposite, they are equal". Is it true?', 'Converse: "If two angles are equal, they are vertically opposite."', 'False: the two base angles of an isosceles triangle are equal but not vertically opposite.'),
  ['Assuming the converse is true because the statement is.', 'Using examples as a proof.'])),
 ('understanding-data', 10, 'How Quantities Combine: Understanding Data', 'Mean, median and mode, and how averages of groups combine.', lesson(
  "An average summarises a set of numbers, but to combine two groups you must weight each group's mean by its size.",
  [fig(340, 160, ''.join(f'<rect x="{30 + i * 56}" y="{140 - h}" width="38" height="{h}" rx="4" fill="{c}"/><text x="{49 + i * 56}" y="155" text-anchor="middle" font-size="11">{lab}</text><text x="{49 + i * 56}" y="{134 - h}" text-anchor="middle" font-size="11" font-weight="700">{v}</text>' for i, (lab, v, h, c) in enumerate([('4', 2, 30, BL), ('5', 5, 75, BL), ('6', 7, 105, OR), ('7', 4, 60, BL), ('8', 2, 30, BL)])) + '<text x="335" y="16" text-anchor="end" font-size="11" font-weight="700">mode = 6 (tallest bar)</text>',
    'Bar graph of marks and how many students scored each', 'Marks 4 to 8 and the number of students with each mark; the mode is 6.'),
   T([['Mean', 'sum of values ÷ number of values', 'affected by extreme values'], ['Median', 'middle value when sorted', 'not affected by a few extreme values'], ['Mode', 'most frequent value', 'can be used for non-numbers too']], ['Measure', 'How to find it', 'Note']),
   p('<b>Combining groups:</b> class A (30 students) averages 60 and class B (20 students) averages 70. The combined mean is (30 × 60 + 20 × 70) ÷ 50 = 3200 ÷ 50 = <b>64</b>, not 65.')],
  ['Mean of grouped values: Σ(value × frequency) ÷ Σ(frequency).', 'For an even number of values, the median is the mean of the two middle values.', 'Always check whether an average hides big differences in the data.'],
  None, None, ['Averaging two means without weighting by group size.', 'Forgetting to sort the data before finding the median.'])),
 ('algorithms', 11, 'The World of Algorithms', "Step-by-step procedures, flowcharts and classic algorithms such as Euclid's for HCF.", lesson(
  'An algorithm is a finite list of clear steps that turns an input into the required output, every time.',
  [flowfig(['divide a by b|remainder r', 'r = 0?|then HCF = b', 'else a ← b,|b ← r', 'repeat'], [BL, OR, PU, GR], "Euclid's algorithm for the HCF", 'HCF(84, 36): 84 = 2 × 36 + 12; 36 = 3 × 12 + 0, so HCF = 12.', bw=90),
   T([['Finite', 'it must stop after a limited number of steps'], ['Definite', 'each step has exactly one meaning'], ['Input and output', 'it takes data in and gives an answer out'], ['Effective', 'each step can actually be carried out']], ['Property', 'Meaning']),
   p('<b>Everyday algorithms:</b> a recipe, the steps of long division, finding the largest number in a list (keep the biggest seen so far), and sorting names alphabetically.')],
  ['A flowchart draws an algorithm: ovals for start/stop, boxes for steps, diamonds for decisions.', 'Different algorithms can solve the same problem; we prefer the one with fewer steps.', 'Computers follow algorithms exactly, so every step must be unambiguous.'],
  None, ("Use Euclid's algorithm to find HCF(126, 45).", '126 = 2 × 45 + 36; 45 = 1 × 36 + 9; 36 = 4 × 9 + 0.', 'The last non-zero remainder is 9, so HCF = 9.'),
  ['Steps that can be read in two ways.', 'A loop with no condition to stop.'])),
 ('quadrilaterals', 12, 'Quadrilaterals', 'Angle sum, properties of parallelograms and special quadrilaterals, and the mid-point theorem.', lesson(
  'The angles of every quadrilateral add up to 360°, and in a parallelogram opposite sides and angles are equal and the diagonals bisect each other.',
  [fig(340, 160, f'<path d="M40 120L230 120L300 30L110 30Z" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2.5"/><path d="M40 120L300 30M230 120L110 30" stroke="{OR}" stroke-width="2" stroke-dasharray="5 4"/><circle cx="170" cy="75" r="4" fill="{PK}"/><g font-size="12" font-weight="700"><text x="28" y="136">A</text><text x="232" y="136">B</text><text x="304" y="28">C</text><text x="98" y="26">D</text><text x="178" y="72" fill="{PK}">O</text></g><text x="170" y="154" text-anchor="middle" font-size="11">AO = OC and BO = OD</text>',
    'Parallelogram ABCD with diagonals meeting at O', 'In a parallelogram the diagonals cut each other into equal halves.'),
   T([['Parallelogram', 'opposite sides parallel and equal', 'bisect each other'], ['Rectangle', 'all angles 90°', 'equal and bisect each other'], ['Rhombus', 'all sides equal', 'bisect each other at 90°'], ['Square', 'all sides equal, all angles 90°', 'equal, bisect at 90°']], ['Shape', 'Sides and angles', 'Diagonals']),
   p('<b>Mid-point theorem:</b> the segment joining the mid-points of two sides of a triangle is parallel to the third side and half its length.')],
  ['Adjacent angles of a parallelogram add up to 180°.', 'Every square is a rectangle and a rhombus, but not the other way round.', 'A diagonal divides a parallelogram into two congruent triangles.'],
  None, ('In parallelogram ABCD, ∠A = 70°. Find the other angles.', '∠C = ∠A = 70° (opposite angles); ∠B = 180° − 70° = 110° (adjacent angles).', '∠D = ∠B = 110°. Check: 70 + 110 + 70 + 110 = 360°.'),
  ['Thinking the diagonals of every parallelogram are equal (only for rectangles).', 'Mixing up opposite and adjacent angles.'])),
 ('two-variables-one-line', 13, 'Two Variables, One Line', 'Linear equations in two variables, their many solutions and their straight-line graphs.', lesson(
  'An equation like x + y = 4 has infinitely many solutions, and when plotted they all lie on one straight line.',
  [fig(340, 175, '<path d="M40 150H320M60 160V10" stroke="currentColor" stroke-opacity=".5"/>' + ''.join(f'<path d="M{60 + i * 30} 150v4" stroke="currentColor" stroke-opacity=".5"/><text x="{60 + i * 30}" y="168" text-anchor="middle" font-size="10">{i}</text>' for i in range(9)) + ''.join(f'<text x="52" y="{154 - j * 30}" text-anchor="end" font-size="10">{j}</text>' for j in range(1, 5)) + f'<path d="M60 30L180 150" stroke="{PU}" stroke-width="3"/>' + ''.join(f'<circle cx="{60 + x * 30}" cy="{150 - (4 - x) * 30}" r="5" fill="{OR}"/>' for x in range(5)) + f'<text x="200" y="60" font-size="12" font-weight="700" fill="{PU}">x + y = 4</text><text x="200" y="80" font-size="10">(0,4) (1,3) (2,2) (3,1) (4,0)</text>',
    'Graph of x + y = 4 through five solution points', 'Every solution of x + y = 4 is a point on this line, and every point on the line is a solution.'),
   p('<b>General form:</b> ax + by + c = 0, where a and b are not both zero. Example: 2x + 3y = 12 is 2x + 3y − 12 = 0.'),
   p('<b>To draw the graph:</b> choose two or three values of x, work out y, plot the points and join them with a ruler.')],
  ['A point lies on the line exactly when its coordinates satisfy the equation.', 'The line cuts the x-axis where y = 0 and the y-axis where x = 0.', 'x = a is a vertical line; y = b is a horizontal line.'],
  None, ('Is (2, 3) a solution of 2x + 3y = 13? Find another solution.', '2(2) + 3(3) = 4 + 9 = 13, so yes.', 'Put x = 5: 10 + 3y = 13 → y = 1. So (5, 1) is another solution.'),
  ['Thinking a two-variable equation has only one solution.', 'Plotting (y, x) instead of (x, y).'])),
 ('surface-area-volume', 14, 'Math of Space: Surface Area and Volume', 'Surface areas and volumes of cuboids, cubes, cylinders, cones and spheres.', lesson(
  'Surface area measures the outer covering of a solid (in square units); volume measures the space inside it (in cubic units).',
  [T([['Cuboid (l, b, h)', '2(lb + bh + hl)', 'l × b × h'], ['Cube (side a)', '6a²', 'a³'], ['Cylinder (r, h)', 'curved 2πrh; total 2πr(r + h)', 'πr²h'], ['Cone (r, h, slant l)', 'curved πrl; total πr(l + r)', '⅓πr²h'], ['Sphere (r)', '4πr²', '(4/3)πr³'], ['Hemisphere (r)', 'curved 2πr²; total 3πr²', '(2/3)πr³']], ['Solid', 'Surface area', 'Volume']),
   p('<b>Slant height of a cone:</b> l = √(r² + h²), from Pythagoras.'),
   p('<b>Units:</b> 1 m³ = 1,000 litres and 1 litre = 1,000 cm³.')],
  ['A cone holds one third of the cylinder with the same base and height.', 'Doubling every length multiplies area by 4 and volume by 8.', 'Use the curved surface area for open objects such as a pipe or a tent.'],
  None, ('Find the volume and curved surface area of a cylinder with radius 7 cm and height 10 cm. (π = 22/7)', 'Volume = πr²h = 22/7 × 49 × 10 = 1,540 cm³.', 'Curved surface area = 2πrh = 2 × 22/7 × 7 × 10 = 440 cm².'),
  ['Forgetting that total surface area includes the ends.', 'Mixing radius and diameter.'])),
]
