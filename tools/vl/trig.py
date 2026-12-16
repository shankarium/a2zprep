from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Geometry and Trigonometry'; PART = 2; SUBJ = 'Mathematics'
TITLE = 'Trigonometry: Ratios, Standard Values, and Heights and Distances'
LEAD = 'sin, cos and tan in a right triangle, the table of standard angles, key identities, and heights and distances problems.'
SCENES = [
 sc('The three ratios',
    ('In a right triangle, pick an angle. Sine is opposite side over hypotenuse.', 'sin θ = opposite ÷ hypotenuse'),
    ('Cosine is adjacent side over hypotenuse.', 'cos θ = adjacent ÷ hypotenuse'),
    ('Tangent is opposite over adjacent. A handy memory line: "some people have curly brown hair turned permanently black".', 'tan θ = opposite ÷ adjacent'),
    ('In a 3, 4, 5 triangle, for the angle facing 3: sine is 3 over 5, cosine is 4 over 5, tangent is 3 over 4.', '3-4-5: sin = 3/5 · cos = 4/5 · tan = 3/4')),
 sc('Standard values',
    ('Learn the values at 0, 30, 45, 60 and 90 degrees.', ''),
    ('Sine goes 0, one half, one over root 2, root 3 over 2, 1.', '<table class="vtab" data-k="{k}"><tr><td>θ</td><td>0°</td><td>30°</td><td>45°</td><td>60°</td><td>90°</td></tr><tr><td>sin</td><td>0</td><td>½</td><td>1/√2</td><td>√3/2</td><td>1</td></tr></table>'),
    ('Cosine is the same list backwards.', '<table class="vtab" data-k="{k}"><tr><td>cos</td><td>1</td><td>√3/2</td><td>1/√2</td><td>½</td><td>0</td></tr></table>'),
    ('Tangent goes 0, one over root 3, 1, root 3, and is not defined at 90.', '<table class="vtab" data-k="{k}"><tr><td>tan</td><td>0</td><td>1/√3</td><td>1</td><td>√3</td><td>—</td></tr></table>')),
 q('What is the value of sin 30° + cos 60°?', ['½', '1', '√3', '√3/2'], 1, 'sin 30° = ½ and cos 60° = ½. Sum = 1.'),
 sc('Key identities',
    ('Sine squared plus cosine squared is always 1.', 'sin²θ + cos²θ = 1'),
    ('Secant squared minus tangent squared is 1. And cosecant squared minus cotangent squared is 1.', 'sec²θ − tan²θ = 1 · cosec²θ − cot²θ = 1'),
    ('Sine of an angle equals cosine of 90 minus that angle. So sin 40 equals cos 50.', 'sin θ = cos(90° − θ) → sin 40° = cos 50°')),
 q('What is the value of sin² 37° + sin² 53°?', ['0', '1', '2', '½'], 1, 'sin 53° = cos 37°, so the sum is sin² 37° + cos² 37° = 1.'),
 sc('Heights and distances',
    ('The angle of elevation is the angle you look up at. Here, tangent is height over distance.', 'tan(elevation) = height ÷ distance'),
    ('From 50 metres away, the top of a tower is at 45 degrees. tan 45 is 1, so the tower is 50 metres tall.', '45°, 50 m away → height = <b>50 m</b>'),
    ('At 60 degrees from the same spot, the height would be 50 root 3, about 86.6 metres.', '60° → 50√3 ≈ <b>86.6 m</b>')),
 q('A 20 m ladder leans against a wall, making a 60° angle with the ground. How high up the wall does it reach?', ['10 m', '10√3 m', '20√3 m', '10√2 m'], 1, 'Height = 20 × sin 60° = 20 × √3/2 = 10√3 m.'),
 q('If tan θ = 1, what is θ (between 0° and 90°)?', ['30°', '45°', '60°', '90°'], 1, 'tan 45° = 1.'),
 summary(('Sine is opposite over hypotenuse, cosine adjacent over hypotenuse, tangent opposite over adjacent.', 'sin O/H · cos A/H · tan O/A'),
         ('Learn the standard table; cosine is sine in reverse.', 'Table 0°–90° · cos = sin reversed'),
         ('Sine squared plus cosine squared is 1. Heights use tangent.', 'sin² + cos² = 1 · height = distance × tan')),
]
import math
assert abs(math.sin(math.radians(30)) + math.cos(math.radians(60)) - 1) < 1e-9 and abs(math.sin(math.radians(37))**2 + math.sin(math.radians(53))**2 - 1) < 1e-9
assert abs(50*math.tan(math.radians(60)) - 86.6) < 0.01 and abs(20*math.sin(math.radians(60)) - 10*3**.5) < 1e-9
