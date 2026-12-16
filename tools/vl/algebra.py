from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Elementary Algebra'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'Elementary Algebra'
LEAD = 'Key identities, solving linear equations in one and two variables, the x + 1/x family, and age and number word problems.'
SCENES = [
 sc('Identities to know',
    ('a plus b, the whole squared, is a squared plus 2 a b plus b squared.', '(a + b)² = a² + 2ab + b²'),
    ('a minus b, squared, is a squared minus 2 a b plus b squared.', '(a − b)² = a² − 2ab + b²'),
    ('a squared minus b squared is a plus b, times a minus b.', 'a² − b² = (a + b)(a − b)'),
    ('This makes mental sums easy: 103 times 97 is 100 squared minus 3 squared, which is 9,991.', '103 × 97 = 100² − 3² = <b>9,991</b>')),
 sc('Cubes',
    ('a plus b, cubed, is a cubed plus b cubed plus 3 a b times a plus b.', '(a + b)³ = a³ + b³ + 3ab(a + b)'),
    ('a cubed plus b cubed is a plus b, times a squared minus a b plus b squared.', 'a³ + b³ = (a + b)(a² − ab + b²)'),
    ('If a plus b plus c is zero, then a cubed plus b cubed plus c cubed equals 3 a b c.', 'a + b + c = 0 → a³ + b³ + c³ = 3abc')),
 q('Find the value of 52² − 48².', ['16', '400', '200', '800'], 1, '(52 + 48)(52 − 48) = 100 × 4 = 400.'),
 sc('The x plus 1 over x family',
    ('If x plus 1 over x is 3, find x squared plus 1 over x squared.', 'x + 1/x = 3'),
    ('Square both sides: x squared plus 2 plus 1 over x squared equals 9.', 'x² + 2 + 1/x² = 9'),
    ('So x squared plus 1 over x squared is 7.', 'x² + 1/x² = <b>7</b>'),
    ('And x cubed plus 1 over x cubed is 3 cubed minus 3 times 3, which is 18.', 'x³ + 1/x³ = 3³ − 3 × 3 = <b>18</b>')),
 q('If x − 1/x = 4, what is x² + 1/x²?', ['14', '18', '16', '20'], 1, 'Square: x² − 2 + 1/x² = 16, so x² + 1/x² = 18.'),
 sc('Linear equations',
    ('Solve 5x minus 7 equals 3x plus 9.', '5x − 7 = 3x + 9'),
    ('Move x terms to one side and numbers to the other: 2x equals 16.', '2x = 16'),
    ('So x is 8.', 'x = <b>8</b>')),
 sc('Two equations, two unknowns',
    ('x plus y is 14 and x minus y is 4.', 'x + y = 14 · x − y = 4'),
    ('Add the equations: 2x is 18, so x is 9.', '2x = 18 → x = 9'),
    ('Then y is 14 minus 9, which is 5.', 'y = <b>5</b>')),
 q('A father is 3 times as old as his son. In 12 years he will be twice as old. How old is the son now?', ['10', '12', '15', '14'], 1, 'Son s, father 3s. 3s + 12 = 2(s + 12) gives s = 12.'),
 q('The sum of two numbers is 40 and their difference is 10. What is their product?', ['300', '375', '400', '350'], 1, 'The numbers are 25 and 15. 25 × 15 = 375.'),
 summary(('Learn the square and cube identities, and a squared minus b squared.', '(a ± b)² · a² − b² · cubes'),
         ('For x plus 1 over x, square or cube both sides.', 'x + 1/x → square or cube'),
         ('For equations, collect terms; for two unknowns, add or subtract the equations.', 'Collect terms · add/subtract equations')),
]
assert 103*97 == 9991 and 52**2 - 48**2 == 400
x = (3 + 5**.5)/2; assert abs(x*x + 1/x/x - 7) < 1e-9 and abs(x**3 + 1/x**3 - 18) < 1e-9
y = 2 + 5**.5; assert abs(y - 1/y - 4) < 1e-9 and abs(y*y + 1/y/y - 18) < 1e-9
assert 5*8 - 7 == 3*8 + 9 and (9 + 5, 9 - 5) == (14, 4) and 3*12 + 12 == 2*(12 + 12) and 25*15 == 375
