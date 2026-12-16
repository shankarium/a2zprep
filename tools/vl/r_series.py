from _kit import sc, q, summary
TOPIC = 'Completion of Number and Alphabetical Series'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Number and Letter Series'
LEAD = 'Finding the next or missing term: differences, ratios, squares and cubes, alternating series and letter-position series.'
P = lambda c: ord(c) - 64
SCENES = [
 sc('Start with differences',
    ('First, find the difference between neighbouring terms.', 'Step 1: differences'),
    ('Series: 4, 7, 12, 19, 28. The differences are 3, 5, 7, 9: odd numbers.', '4, 7, 12, 19, 28 → +3 +5 +7 +9'),
    ('The next difference is 11, so the next term is 39.', 'Next: 28 + 11 = <b>39</b>')),
 sc('Then try ratios',
    ('If terms grow fast, check what each term is multiplied by.', 'Step 2: ratios'),
    ('Series: 3, 6, 18, 72. Multiply by 2, then 3, then 4.', '3, 6, 18, 72 → ×2 ×3 ×4'),
    ('Next, multiply by 5: 360.', 'Next: 72 × 5 = <b>360</b>')),
 q('Find the next term: 2, 5, 11, 23, 47, ?', ['94', '95', '96', '93'], 1, 'Each term is ×2 + 1: 47 × 2 + 1 = 95.'),
 sc('Squares, cubes and primes',
    ('Look for squares: 1, 4, 9, 16, or squares plus 1: 2, 5, 10, 17.', 'n² · n² + 1'),
    ('Cubes: 1, 8, 27, 64, 125.', 'n³'),
    ('And primes: 2, 3, 5, 7, 11, 13.', 'primes')),
 q('Find the missing term: 0, 7, 26, 63, ?, 215', ['124', '125', '126', '99'], 0, 'The terms are n³ − 1: 1−1, 8−1, 27−1, 64−1, 125−1 = 124, 216−1.'),
 sc('Two series mixed together',
    ('Sometimes the odd and even places follow different rules.', 'Alternate terms'),
    ('Series: 1, 10, 3, 20, 5, 30, ?. Odd places go 1, 3, 5. Even places go 10, 20, 30.', '1, 10, 3, 20, 5, 30, ?'),
    ('The next term is in an odd place, so it is 7.', 'Next: <b>7</b>')),
 sc('Letter series',
    ('Convert letters to numbers and find the steps.', 'A = 1 … Z = 26'),
    ('B, E, H, K: positions 2, 5, 8, 11. Each step is plus 3.', 'B E H K → +3'),
    ('Next is 14, which is N.', 'Next: <b>N</b>')),
 q('Find the next group: AZ, CX, EV, GT, ?', ['IS', 'IR', 'HR', 'JR'], 1, 'First letters: A, C, E, G, I (+2). Second letters: Z, X, V, T, R (−2). So IR.'),
 summary(('Try differences first, then ratios.', 'Differences → ratios'),
         ('Check squares, cubes and primes, and alternate places.', 'n², n³, primes, alternate'),
         ('For letters, use positions from 1 to 26.', 'Letter positions')),
]
assert 28 + 11 == 39 and 72*5 == 360 and 47*2 + 1 == 95 and [n**3 - 1 for n in range(1, 7)] == [0, 7, 26, 63, 124, 215]
assert [P(c) for c in 'BEHK'] == [2, 5, 8, 11] and chr(64 + 14) == 'N' and chr(64 + 9) + chr(64 + 18) == 'IR'
