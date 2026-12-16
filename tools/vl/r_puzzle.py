from itertools import permutations
from _kit import sc, q, summary
TOPIC = 'Puzzles'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Puzzles: Seating Arrangements'
LEAD = 'Straight-line and circular seating: placing the surest clues first, left and right, and checking the arrangement against every clue.'
SCENES = [
 sc('Straight line: left and right',
    ('When people sit in a row facing north, their left is your left as you look at the page.', 'Facing north: left = your left'),
    ('Place the surest clue first: someone at an end, or a fixed position.', 'Fix the surest clue first'),
    ('Then add the clues that link to people already placed.', 'Then chain the rest')),
 sc('Worked example',
    ('Five friends A, B, C, D and E sit in a row facing north. C is in the middle. A is at the left end. B is to the immediate right of C. D is not next to A.', 'A at left end · C middle · B right of C · D not next to A'),
    ('A is in seat 1, C in seat 3, B in seat 4.', 'A _ C B _'),
    ('D cannot be in seat 2, next to A, so D is in seat 5 and E is in seat 2.', 'A E C B D'),
    ('Check every clue. They all hold. So the order is A, E, C, B, D.', '<b>A E C B D</b> ✓')),
 q('Using the arrangement above, who sits second from the right end?', ['D', 'B', 'C', 'E'], 1, 'The row is A E C B D. Second from the right is B.'),
 sc('Circular seating',
    ('In a circle facing the centre, your right is anticlockwise as seen from above.', 'Facing centre: right = anticlockwise'),
    ('Six people P, Q, R, S, T and U sit in a circle facing the centre. P is opposite S. Q is to the immediate right of P. T is opposite Q. R is next to S.', 'P opp S · Q right of P · T opp Q · R next to S'),
    ('Place P at the top. S is at the bottom. Work out the rest and check each clue.', 'Place, then check')),
 q('In the circular arrangement above (P opposite S, Q immediately right of P, T opposite Q, R next to S), who is opposite R?', ['P', 'U', 'Q', 'T'], 1, 'Seats in anticlockwise order from P: P, Q, R, S, T, U. Opposite pairs are 3 apart: P–S, Q–T, R–U. So U is opposite R.'),
 summary(('Facing north, left is your left. Facing the centre of a circle, right is anticlockwise.', 'Know your directions'),
         ('Place fixed clues first, then chain.', 'Fixed clues first'),
         ('Check the final answer against every clue.', 'Check every clue')),
]
row = [p for p in permutations('ABCDE') if p[0] == 'A' and p[2] == 'C' and p[3] == 'B' and abs(p.index('D') - p.index('A')) != 1]
assert row == [tuple('AECBD')] and row[0][-2] == 'B'
# circle: seats 0..5 anticlockwise; right of X (facing centre) = next anticlockwise seat
circ = [p for p in permutations('QRSTU') for p in [('P',) + p] if p.index('S') == 3 and p.index('Q') == 1 and (p.index('T') - p.index('Q')) % 6 == 3 and (abs(p.index('R') - 3) in (1, 5))]
assert len(circ) == 1 and circ[0][(circ[0].index('R') + 3) % 6] == 'U'
