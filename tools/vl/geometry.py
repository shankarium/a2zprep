from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Geometry and Trigonometry'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'Geometry: Angles, Triangles, Polygons and Circles'
LEAD = 'Complementary and supplementary angles, triangle angle rules, Pythagoras, polygon angles, circle theorems and similar triangles.'
SCENES = [
 sc('Angle pairs',
    ('Two angles that add to 90 degrees are complementary. 35 and 55 are complementary.', 'Complementary: sum 90° (35° + 55°)'),
    ('Two angles that add to 180 degrees are supplementary.', 'Supplementary: sum 180°'),
    ('When two lines cross, the opposite angles are equal. These are vertically opposite angles.', 'Vertically opposite angles are equal')),
 sc('Triangles',
    ('The three angles of a triangle add up to 180 degrees.', 'A + B + C = 180°'),
    ('An exterior angle equals the sum of the two opposite interior angles.', 'Exterior angle = sum of opposite interior angles'),
    ('In a right triangle, hypotenuse squared equals the sum of the squares of the other sides. 3, 4, 5 and 5, 12, 13 are common triples.', 'Pythagoras: c² = a² + b² · 3-4-5, 5-12-13, 8-15-17')),
 q('The angles of a triangle are in the ratio 2 : 3 : 4. What is the largest angle?', ['60°', '80°', '90°', '100°'], 1, '2 + 3 + 4 = 9 parts = 180°, so one part is 20°. Largest = 4 × 20 = 80°.'),
 sc('Polygons',
    ('The interior angles of an n-sided polygon add up to n minus 2, times 180 degrees.', 'Sum of interior angles = (n − 2) × 180°'),
    ('The exterior angles of any polygon add up to 360 degrees.', 'Sum of exterior angles = 360°'),
    ('So each exterior angle of a regular hexagon is 60 degrees, and each interior angle is 120.', 'Regular hexagon: exterior 60°, interior <b>120°</b>')),
 q('Each interior angle of a regular polygon is 140°. How many sides does it have?', ['8', '9', '10', '12'], 1, 'Each exterior angle = 180 − 140 = 40°. Sides = 360 ÷ 40 = 9.'),
 sc('Circles',
    ('The angle an arc makes at the centre is twice the angle it makes on the circle.', 'Angle at centre = 2 × angle at circumference'),
    ('An angle in a semicircle is always 90 degrees.', 'Angle in a semicircle = 90°'),
    ('A tangent is at right angles to the radius at the point where it touches.', 'Tangent ⟂ radius'),
    ('The two tangents drawn from an outside point are equal in length.', 'Tangents from one point are equal')),
 sc('Similar triangles',
    ('Similar triangles have the same shape: equal angles and sides in the same ratio.', 'Same angles, sides in ratio'),
    ('The ratio of their areas is the square of the ratio of their sides.', 'Area ratio = (side ratio)²'),
    ('If sides are in the ratio 2 to 3, the areas are in the ratio 4 to 9.', '2 : 3 → <b>4 : 9</b>')),
 q('In a circle, an arc makes an angle of 70° at the circumference. What angle does it make at the centre?', ['35°', '140°', '110°', '70°'], 1, 'Angle at centre = 2 × 70° = 140°.'),
 q('Two similar triangles have areas 81 cm² and 49 cm². If a side of the larger is 18 cm, what is the matching side of the smaller?', ['12 cm', '14 cm', '16 cm', '10.9 cm'], 1, 'Side ratio = √(81/49) = 9/7. 18 × 7/9 = 14 cm.'),
 summary(('Complementary adds to 90, supplementary to 180. A triangle\'s angles add to 180.', '90° · 180° · triangle 180°'),
         ('Polygon angles add to n minus 2 times 180. Exterior angles always add to 360.', '(n − 2)180° · exterior 360°'),
         ('At the centre, double the angle. In a semicircle, 90 degrees. Similar areas go by the square.', 'Centre 2× · semicircle 90° · area ∝ side²')),
]
assert 180/9*4 == 80 and 360/(180 - 140) == 9 and 180*(6 - 2)/6 == 120 and 2*70 == 140 and 18*F(7, 9) == 14 and (5*5 + 12*12) == 13*13
