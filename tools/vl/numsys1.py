from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Number System'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'Number System (part 1): Types of Numbers and Divisibility'
LEAD = 'Natural, whole, integer, rational and irrational numbers, primes and composites, and quick divisibility rules for 2 to 11.'
SCENES = [
 sc('Families of numbers',
    ('Natural numbers are the counting numbers: 1, 2, 3 and so on.', 'Natural: 1, 2, 3, …'),
    ('Add zero and you get whole numbers.', 'Whole: 0, 1, 2, 3, …'),
    ('Add the negatives and you get integers.', 'Integers: …, −2, −1, 0, 1, 2, …'),
    ('A rational number can be written as p over q, where q is not zero. Like 3 over 4, or 0.5.', 'Rational: p/q, q ≠ 0 · 3/4, 0.5, −7'),
    ('Irrational numbers cannot. Their decimals never end and never repeat, like root 2 and pi.', 'Irrational: √2, √3, π')),
 sc('Primes and composites',
    ('A prime number has exactly two factors: 1 and itself.', 'Prime: exactly 2 factors'),
    ('The primes up to 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29. That is 10 primes.', '2 3 5 7 11 13 17 19 23 29'),
    ('2 is the only even prime. And 1 is neither prime nor composite.', '2 = only even prime · 1 = neither'),
    ('There are 25 prime numbers from 1 to 100. This is asked often.', '<b>25</b> primes from 1 to 100')),
 q('How many prime numbers are there between 1 and 50?', ['14', '15', '16', '13'], 1, 'They are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 and 47: fifteen primes.'),
 sc('Divisibility: 2, 3, 4, 5, 9',
    ('Divisible by 2: the last digit is even.', '2 → last digit even'),
    ('Divisible by 3: the sum of digits is divisible by 3. And for 9, the sum is divisible by 9.', '3 / 9 → sum of digits'),
    ('Divisible by 4: the last two digits form a number divisible by 4.', '4 → last two digits'),
    ('Divisible by 5: the last digit is 0 or 5.', '5 → ends in 0 or 5'),
    ('Example: 7,362. Digits add to 18, so it is divisible by both 3 and 9.', '7,362: 7+3+6+2 = 18 ✓ 3 ✓ 9')),
 sc('Divisibility: 6, 8 and 11',
    ('Divisible by 6: it must be divisible by both 2 and 3.', '6 → by 2 and by 3'),
    ('Divisible by 8: the last three digits form a number divisible by 8.', '8 → last three digits'),
    ('Divisible by 11: take the digits in odd places and in even places. Their sums must differ by 0 or a multiple of 11.', '11 → (odd places) − (even places) = 0, 11, 22…'),
    ('Example: 918,082. Odd places give 2 plus 0 plus 1, which is 3. Even places give 8 plus 8 plus 9, which is 25. The difference is 22, so it is divisible by 11.', '918,082: 25 − 3 = 22 ✓')),
 q('Which of these numbers is divisible by 11?', ['45,673', '73,183', '52,416', '61,238'], 1, '73,183: odd places 3 + 1 + 7 = 11, even places 8 + 3 = 11. Difference 0, so it is divisible by 11.'),
 q('If the 6-digit number 54,3x26 is divisible by 9, what is x?', ['3', '7', '5', '1'], 1, 'Digit sum = 5 + 4 + 3 + x + 2 + 6 = 20 + x. The next multiple of 9 is 27, so x = 7.'),
 sc('Even, odd and their sums',
    ('Even plus even is even. Odd plus odd is also even.', 'E + E = E · O + O = E'),
    ('Even plus odd is odd.', 'E + O = O'),
    ('A product is odd only when every number in it is odd.', 'Product odd ⟺ all factors odd')),
 q('Which of these is an irrational number?', ['√49', '√50', '0.25', '22/7'], 1, '√49 = 7 and 0.25 and 22/7 are rational. 50 is not a perfect square, so √50 is irrational.'),
 summary(('Natural, whole, integers, rational and irrational numbers nest inside each other.', 'N ⊂ W ⊂ Z ⊂ Q · irrational: √2, π'),
         ('2 is the only even prime, and there are 25 primes up to 100.', '2 only even prime · 25 primes ≤ 100'),
         ('Use digit sums for 3 and 9, last digits for 2, 4, 5 and 8, and alternate sums for 11.', 'Divisibility: digit sum (3, 9) · last digits (2, 4, 5, 8) · alternate (11)')),
]
pr = [n for n in range(2, 101) if all(n % d for d in range(2, n))]
assert len(pr) == 25 and len([p for p in pr if p < 50]) == 15 and len([p for p in pr if p <= 30]) == 10
assert 7362 % 9 == 0 and 918082 % 11 == 0 and 73183 % 11 == 0 and all(x % 11 for x in (45673, 52416, 61238))
assert [x for x in range(10) if int(f'543{x}26') % 9 == 0] == [7]
assert int(50 ** .5) ** 2 != 50
