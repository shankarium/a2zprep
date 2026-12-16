from itertools import permutations
from _kit import sc, q, summary
TOPIC = 'Analytical Reasoning'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Analytical Reasoning: Ranking and Ordering'
LEAD = 'Position from the top and bottom, total in a row, comparisons (who is tallest, who is lightest) and arranging clues in order.'
SCENES = [
 sc('Position in a row',
    ('If someone is 12th from the left and 18th from the right, how many are in the row?', '12th from left, 18th from right'),
    ('Add the two positions and subtract 1, because the person is counted twice.', 'Total = left + right − 1'),
    ('12 plus 18 minus 1 is 29.', 'Total = <b>29</b>')),
 q('In a class of 45, Ritu is 16th from the top. What is her rank from the bottom?', ['29', '30', '31', '28'], 1, 'From bottom = total − from top + 1 = 45 − 16 + 1 = 30.'),
 sc('Comparison chains',
    ('A is taller than B. C is shorter than B. D is taller than A.', 'A > B · C < B · D > A'),
    ('Line them up from tallest: D, A, B, C.', 'D > A > B > C'),
    ('So D is the tallest and C is the shortest.', 'Tallest <b>D</b> · shortest <b>C</b>')),
 q('P earns more than Q but less than R. S earns more than R. T earns the least. Who earns the second highest?', ['P', 'R', 'S', 'Q'], 1, 'Order: S > R > P > Q > T. R is second.'),
 sc('Interchanging places',
    ('In a row, Ajay is 10th from the left. Vijay is 15th from the right. They swap places, and Ajay becomes 20th from the left.', 'Ajay 10th (L) · Vijay 15th (R) · swap → Ajay 20th (L)'),
    ('Ajay now sits in Vijay\'s old seat. So that seat is 20th from the left and 15th from the right.', 'Vijay\'s old seat: 20th L = 15th R'),
    ('The row has 20 plus 15 minus 1, which is 34 people.', 'Total = 20 + 15 − 1 = <b>34</b>')),
 q('Five friends sit for a test. A scores more than B. C scores less than D but more than A. E scores the least. Who scored the highest?', ['C', 'D', 'A', 'B'], 1, 'D > C > A > B > E. D scored the highest.'),
 summary(('Total in a row is left plus right minus 1.', 'L + R − 1'),
         ('Rank from the bottom is total minus rank from the top, plus 1.', 'N − top + 1'),
         ('Write comparisons as a single chain using greater-than signs.', 'Build one chain')),
]
sols = [p for p in permutations('PQRST') if p.index('S') < p.index('R') < p.index('P') < p.index('Q') and p[-1] == 'T']
assert 20 + 15 - 1 == 34 and len(sols) == 1 and sols[0][1] == 'R' and 12 + 18 - 1 == 29 and 45 - 16 + 1 == 30
sols = [p for p in permutations('ABCDE') if p.index('A') < p.index('B') and p.index('D') < p.index('C') < p.index('A') and p[-1] == 'E']
assert len(sols) == 1 and sols[0][0] == 'D'
sols = [p for p in permutations('ABCD') if p.index('A') < p.index('B') and p.index('B') < p.index('C') and p.index('D') < p.index('A')]
assert sols == [tuple('DABC')]
