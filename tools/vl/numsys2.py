from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Number System'; PART = 2; SUBJ = 'Mathematics'
TITLE = 'Number System (part 2): Unit Digits, Remainders and Factors'
LEAD = 'Unit digit of powers, remainders, number of factors, and sums of the first n natural numbers, squares and odd numbers.'
SCENES = [
 sc('Unit digit of a power',
    ('To find the last digit of a big power, look only at the last digit of the base.', 'Only the last digit of the base matters'),
    ('Last digits of powers repeat in cycles of 4. For 7: 7, 9, 3, 1, and then again 7.', '7¹→7 · 7²→9 · 7³→3 · 7⁴→1 · 7⁵→7'),
    ('So divide the power by 4 and use the remainder. If the remainder is 0, use the 4th place.', 'power ÷ 4 → remainder picks the place'),
    ('For 7 to the power 43: 43 divided by 4 leaves 3. The third in the cycle is 3.', 'Unit digit of 7⁴³ = <b>3</b>')),
 sc('Digits that never change',
    ('Numbers ending in 0, 1, 5 or 6 always keep that last digit, whatever the power.', '0, 1, 5, 6 → stay the same'),
    ('4 alternates: odd power gives 4, even power gives 6. 9 alternates between 9 and 1.', '4 → 4, 6 · 9 → 9, 1')),
 q('What is the unit digit of 3 to the power 65?', ['9', '3', '7', '1'], 1, 'Cycle of 3: 3, 9, 7, 1. 65 ÷ 4 leaves 1, so the unit digit is 3.'),
 sc('Remainders',
    ('Dividend equals divisor times quotient plus remainder.', 'Dividend = Divisor × Quotient + Remainder'),
    ('A number leaves remainder 5 when divided by 12. What is its remainder when divided by 6?', 'N ÷ 12 → remainder 5; N ÷ 6 → ?'),
    ('Write it as 12k plus 5. 12k is a multiple of 6, so only 5 matters. The remainder is 5.', 'N = 12k + 5 → remainder <b>5</b>')),
 q('A number divided by 21 leaves remainder 17. What is the remainder when it is divided by 7?', ['2', '3', '4', '6'], 1, 'N = 21k + 17. 21k is a multiple of 7 and 17 ÷ 7 leaves 3.'),
 sc('How many factors?',
    ('Break the number into prime factors. For 72 that is 2 cubed times 3 squared.', '72 = 2³ × 3²'),
    ('Add 1 to each power and multiply: 4 times 3 is 12.', '(3 + 1)(2 + 1) = <b>12 factors</b>'),
    ('Check: 1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36 and 72. Twelve factors.', '1 2 3 4 6 8 9 12 18 24 36 72')),
 q('How many factors does 360 have?', ['20', '24', '18', '36'], 1, '360 = 2³ × 3² × 5¹. (3 + 1)(2 + 1)(1 + 1) = 24.'),
 sc('Useful sums',
    ('The sum of the first n natural numbers is n times n plus 1, over 2. For 1 to 50 that is 1,275.', '1 + 2 + … + n = n(n + 1)/2 → 1 to 50 = 1,275'),
    ('The sum of the first n odd numbers is n squared. The first 20 odd numbers add to 400.', '1 + 3 + 5 + … (n terms) = n² → 400'),
    ('The sum of the first n squares is n times n plus 1 times 2n plus 1, over 6. For n equals 10, that is 385.', '1² + … + n² = n(n + 1)(2n + 1)/6 → 385')),
 q('What is the sum of all natural numbers from 1 to 100?', ['5,000', '5,050', '5,100', '10,100'], 1, '100 × 101 ÷ 2 = 5,050.'),
 summary(('For unit digits, use the cycle of 4.', 'Unit digit: power ÷ 4 → cycle place'),
         ('For remainders, write the number as divisor times k, plus remainder.', 'N = dk + r'),
         ('Count factors by adding 1 to each prime power and multiplying.', 'Factors of p^a q^b = (a + 1)(b + 1)')),
]
assert pow(7, 43, 10) == 3 and pow(3, 65, 10) == 3 and (12*7 + 5) % 6 == 5 and (21*3 + 17) % 7 == 3
f = lambda n: sum(1 for d in range(1, n + 1) if n % d == 0)
assert f(72) == 12 and f(360) == 24 and sum(range(51)) == 1275 and sum(range(1, 40, 2)) == 400 and sum(i*i for i in range(11)) == 385 and sum(range(101)) == 5050
