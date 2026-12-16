from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Decimals and Fractions'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'Decimals and Fractions'
LEAD = 'Types of fractions, comparing fractions, operations, converting recurring decimals to fractions, and simplification order (BODMAS).'
SCENES = [
 sc('Kinds of fractions',
    ('In a proper fraction the top is smaller than the bottom, like 3 over 5.', 'Proper: 3/5'),
    ('In an improper fraction the top is bigger, like 7 over 4. As a mixed number that is 1 and 3 quarters.', 'Improper: 7/4 = 1¾'),
    ('Equivalent fractions have the same value: 2 over 3 equals 8 over 12.', 'Equivalent: 2/3 = 8/12')),
 sc('Comparing fractions',
    ('Which is bigger, 5 over 7 or 7 over 10?', '5/7 or 7/10?'),
    ('Cross multiply: 5 times 10 is 50, and 7 times 7 is 49.', '5 × 10 = 50 · 7 × 7 = 49'),
    ('50 is bigger, so 5 over 7 is the bigger fraction.', '50 > 49 → <b>5/7 is bigger</b>')),
 q('Which is the largest: 3/4, 5/8, 7/9 or 2/3?', ['3/4', '7/9', '5/8', '2/3'], 1, 'As decimals: 0.75, 0.625, 0.778, 0.667. So 7/9 is the largest.'),
 sc('Adding and dividing fractions',
    ('To add, make the bottoms the same. 1 over 4 plus 2 over 3 becomes 3 twelfths plus 8 twelfths, which is 11 twelfths.', '1/4 + 2/3 = 3/12 + 8/12 = <b>11/12</b>'),
    ('To divide, flip the second fraction and multiply. 3 over 4 divided by 9 over 8 is 3 over 4 times 8 over 9.', '3/4 ÷ 9/8 = 3/4 × 8/9'),
    ('That equals 24 over 36, which is 2 over 3.', '= 24/36 = <b>2/3</b>')),
 sc('Recurring decimals to fractions',
    ('0.3 recurring, where the 3 repeats forever, equals 3 over 9, which is 1 third.', '0.333… = 3/9 = 1/3'),
    ('When two digits repeat, put them over 99. 0.27 recurring is 27 over 99, which is 3 over 11.', '0.2727… = 27/99 = <b>3/11</b>'),
    ('If one digit does not repeat, like 0.1 then 6 recurring: take 16 minus 1, which is 15, over 90. That is 1 sixth.', '0.1666… = (16 − 1)/90 = 15/90 = <b>1/6</b>')),
 q('Which fraction equals 0.454545…?', ['9/20', '5/11', '45/100', '4/9'], 1, '45/99 = 5/11.'),
 sc('BODMAS: the order of operations',
    ('Solve in this order: brackets, then of, then division and multiplication, then addition and subtraction.', 'Brackets → Of → ÷ × → + −'),
    ('Example: 18 plus 12 divided by 4 times 2. Division and multiplication go left to right: 12 divided by 4 is 3, times 2 is 6.', '18 + 12 ÷ 4 × 2 = 18 + 6'),
    ('So the answer is 24, not 19.5.', '= <b>24</b>')),
 q('Simplify: 25 − 15 ÷ 5 × 3 + 2', ['8', '18', '24', '14'], 1, '15 ÷ 5 = 3, × 3 = 9. 25 − 9 + 2 = 18.'),
 q('What is 0.25 × 0.04 ÷ 0.5?', ['0.2', '0.02', '0.002', '2'], 1, '0.25 × 0.04 = 0.01. 0.01 ÷ 0.5 = 0.02.'),
 summary(('Compare fractions by cross multiplying.', 'Compare: cross multiply'),
         ('For division, flip the second fraction and multiply.', '÷ → flip and ×'),
         ('Recurring digits go over 9s. And always follow BODMAS.', 'Recurring → over 9, 99 · BODMAS left to right')),
]
assert 5*10 > 7*7 and max([F(3, 4), F(5, 8), F(7, 9), F(2, 3)]) == F(7, 9) and F(1, 4)+F(2, 3) == F(11, 12) and F(3, 4)/F(9, 8) == F(2, 3)
assert F(27, 99) == F(3, 11) and F(15, 90) == F(1, 6) and F(45, 99) == F(5, 11) and 18 + 12/4*2 == 24 and 25 - 15/5*3 + 2 == 18
assert F(25, 100)*F(4, 100)/F(1, 2) == F(2, 100)
