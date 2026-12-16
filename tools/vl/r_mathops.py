from _kit import sc, q, summary
TOPIC = 'Mathematical Operations'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Mathematical Operations (Symbol Substitution)'
LEAD = 'Replacing symbols or letters with operations, then solving with BODMAS, and checking which interchange makes an equation correct.'
SCENES = [
 sc('Swap, then solve',
    ('In these questions, symbols are given new meanings. For example, plus means multiply.', 'Symbols get new meanings'),
    ('Rewrite the whole expression with the real signs first.', 'Step 1: rewrite'),
    ('Then solve with BODMAS: division and multiplication before addition and subtraction.', 'Step 2: BODMAS')),
 sc('Worked example',
    ('Let plus mean times, minus mean divide, times mean plus, and divide mean minus.', '+ → × · − → ÷ · × → + · ÷ → −'),
    ('Solve 8 plus 6 minus 3 times 5 divide 4.', '8 + 6 − 3 × 5 ÷ 4'),
    ('Rewritten: 8 times 6 divided by 3, plus 5 minus 4.', '8 × 6 ÷ 3 + 5 − 4'),
    ('48 divided by 3 is 16. 16 plus 5 minus 4 is 17.', '16 + 5 − 4 = <b>17</b>')),
 q('If × means +, + means −, − means ÷ and ÷ means ×, what is 20 × 12 − 4 + 3 ÷ 2?', ['20', '17', '23', '29'], 1, 'Rewrite: 20 + 12 ÷ 4 − 3 × 2 = 20 + 3 − 6 = 17.'),
 sc('Which swap makes it true?',
    ('Another type asks which two signs must be interchanged to make an equation correct.', 'Interchange two signs'),
    ('Take: 12 divided by 4 minus 6 times 3 plus 9 equals 14.', '12 ÷ 4 − 6 × 3 + 9 = 14 ?'),
    ('Try swapping divide and plus: 12 plus 4 minus 6 times 3 divided by 9.', '12 + 4 − 6 × 3 ÷ 9'),
    ('6 times 3 divided by 9 is 2. 12 plus 4 minus 2 is 14. Correct, so that is the swap.', '16 − 2 = <b>14</b> ✓')),
 q('Which interchange of signs makes this correct? 12 ÷ 4 − 6 × 3 + 9 = 24', ['+ and ×', '− and +', '÷ and −', '× and ÷'], 0, 'Swap + and ×: 12 ÷ 4 − 6 + 3 × 9 = 3 − 6 + 27 = 24.'),
 summary(('Rewrite the expression with the real signs before doing any arithmetic.', 'Rewrite first'),
         ('Then follow BODMAS, left to right for division and multiplication.', 'BODMAS'),
         ('For swap questions, test each option quickly.', 'Test each option')),
]
assert 12+4-6*3/9 == 14 and 12/4-6+3*9 == 24 and 12/4+6*3-9 != 24 and 12-4/6*3+9 != 24 and 12*4-6/3+9 != 24 and 8*6/3 + 5 - 4 == 17 and 20 + 12/4 - 3*2 == 17
