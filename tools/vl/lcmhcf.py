from fractions import Fraction as F
from math import gcd, lcm
from _kit import sc, q, table, summary
TOPIC = 'LCM and HCF'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'LCM and HCF'
LEAD = 'HCF and LCM by prime factors, the product rule, HCF and LCM of fractions, and the word problems: bells, tiles, remainders.'
SCENES = [
 sc('What HCF and LCM mean',
    ('HCF is the highest common factor: the biggest number that divides all the given numbers.', 'HCF = biggest common divisor'),
    ('LCM is the least common multiple: the smallest number that all of them divide.', 'LCM = smallest common multiple'),
    ('HCF answers "largest size that fits", LCM answers "when do they meet again".', 'HCF → largest size · LCM → meet again')),
 sc('Using prime factors',
    ('Take 36 and 48. 36 is 2 squared times 3 squared. 48 is 2 to the 4 times 3.', '36 = 2² × 3² · 48 = 2⁴ × 3'),
    ('For HCF, take the lowest power of each common prime: 2 squared times 3, which is 12.', 'HCF = 2² × 3 = <b>12</b>'),
    ('For LCM, take the highest power of every prime: 2 to the 4 times 3 squared, which is 144.', 'LCM = 2⁴ × 3² = <b>144</b>')),
 sc('The product rule',
    ('For two numbers, HCF times LCM equals the product of the numbers.', 'HCF × LCM = a × b'),
    ('Check: 12 times 144 is 1,728, and 36 times 48 is also 1,728.', '12 × 144 = 1,728 = 36 × 48')),
 q('The HCF of two numbers is 8 and their LCM is 240. One number is 48. What is the other?', ['30', '40', '60', '32'], 1, '8 × 240 = 48 × other, so other = 1,920 ÷ 48 = 40.'),
 sc('Bells and lights: use LCM',
    ('Three bells ring every 6, 8 and 12 minutes. They ring together at 9 a.m. When will they next ring together?', 'Bells: 6, 8, 12 min'),
    ('LCM of 6, 8 and 12 is 24.', 'LCM = 24'),
    ('So they ring together again at 9:24 a.m.', 'Next together: <b>9:24 a.m.</b>')),
 sc('Largest tile: use HCF',
    ('A room is 6 metres 24 centimetres by 4 metres 32 centimetres. What is the largest square tile that fits exactly?', '624 cm × 432 cm'),
    ('HCF of 624 and 432 is 48.', 'HCF(624, 432) = 48'),
    ('So the largest tile is 48 centimetres a side.', 'Tile side = <b>48 cm</b>')),
 q('What is the smallest number which, when divided by 12, 15 and 20, leaves remainder 4 each time?', ['64', '124', '184', '60'], 1, 'LCM(12, 15, 20) = 60. Add the remainder: 60 + 4 = 64. Check: 64 leaves 4 when divided by 12, 15 or 20.'),
 sc('HCF and LCM of fractions',
    ('For fractions: HCF is HCF of the tops over LCM of the bottoms.', 'HCF = HCF(tops) ÷ LCM(bottoms)'),
    ('LCM is LCM of the tops over HCF of the bottoms.', 'LCM = LCM(tops) ÷ HCF(bottoms)'),
    ('So the LCM of 2 over 3, 4 over 9 and 5 over 6 is 20 over 3.', 'LCM(2/3, 4/9, 5/6) = 20/3')),
 q('What is the greatest number that divides 43, 91 and 183 leaving the same remainder in each case?', ['8', '4', '12', '6'], 1, 'Take differences: 91 − 43 = 48, 183 − 91 = 92, 183 − 43 = 140. HCF(48, 92, 140) = 4.'),
 summary(('HCF uses the lowest powers, LCM the highest.', 'HCF: lowest powers · LCM: highest powers'),
         ('HCF times LCM is the product of two numbers.', 'HCF × LCM = a × b'),
         ('Meeting again means LCM. Largest size that fits means HCF.', 'meet again → LCM · largest fit → HCF')),
]
assert gcd(36, 48) == 12 and lcm(36, 48) == 144 and 12*144 == 36*48 and 8*240//48 == 40 and gcd(48, 40) == 8 and lcm(48, 40) == 240
assert lcm(6, 8, 12) == 24 and gcd(624, 432) == 48 and lcm(12, 15, 20) + 4 == 64 and all(64 % d == 4 for d in (12, 15, 20))
assert F(lcm(2, 4, 5), gcd(3, 9, 6)) == F(20, 3) and gcd(48, 92, 140) == 4
