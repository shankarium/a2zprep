from fractions import Fraction as F
from _kit import bar, big, flow, summ, q
TITLE = 'Ratio and Proportion'; SUBJ = 'Mathematics'
LEAD = 'Simplifying ratios, dividing an amount in a ratio, combining ratios, proportion, mean and third proportional, and ratios that change.'
SCENES = [
 dict(t='What a ratio says', say=['A ratio compares two quantities of the same kind.', 'A class has 12 boys and 18 girls. The ratio of boys to girls is 12 to 18.', 'Divide both by 6, their HCF. The ratio becomes 2 to 3.', 'So for every 2 boys there are 3 girls.'],
      show=big('Boys : Girls', 0) + big('12 : 18', 1) + big('÷ 6 → <b>2 : 3</b>', 2) + big('2 boys for every 3 girls', 3)),
 dict(t='Dividing an amount in a ratio', say=['Divide 1,200 rupees between A and B in the ratio 3 to 5.', 'Add the parts: 3 plus 5 is 8 parts.', 'One part is 1,200 divided by 8, which is 150 rupees.', 'So A gets 3 times 150, which is 450, and B gets 5 times 150, which is 750.'],
      show=big('₹1,200 in 3 : 5', 0) + big('3 + 5 = 8 parts', 1) + big('1 part = 1,200 ÷ 8 = ₹150', 2) + bar('A: 3 × 150 = ₹450', 37.5, 3) + bar('B: 5 × 150 = ₹750', 62.5, 3, 'alt')),
 q('Divide ₹2,700 among A, B and C in the ratio 2 : 3 : 4. How much does C get?', ['₹900', '₹1,200', '₹1,080', '₹600'], 1, '2 + 3 + 4 = 9 parts. One part = 300. C gets 4 × 300 = ₹1,200.'),
 dict(t='Joining two ratios', say=['A to B is 2 to 3, and B to C is 4 to 5. Find A to B to C.', 'B appears in both, as 3 and as 4. Make B the same in both, using their LCM, 12.', 'Multiply the first ratio by 4: 8 to 12. Multiply the second by 3: 12 to 15.', 'So A to B to C is 8 to 12 to 15.'],
      show=big('A : B = 2 : 3 &nbsp;&nbsp; B : C = 4 : 5', 0) + big('Make B = LCM(3, 4) = 12', 1) + big('8 : 12 &nbsp;and&nbsp; 12 : 15', 2) + big('A : B : C = <b>8 : 12 : 15</b>', 3)),
 q('If A : B = 3 : 4 and B : C = 6 : 7, what is A : B : C?', ['3 : 4 : 7', '9 : 12 : 14', '18 : 24 : 7', '6 : 8 : 7'], 1, 'Make B = 12: A : B = 9 : 12 and B : C = 12 : 14. So 9 : 12 : 14.'),
 dict(t='Proportion', say=['When two ratios are equal, the four numbers are in proportion.', 'If a is to b as c is to d, then a times d equals b times c. Outer product equals inner product.', 'Example: 3 is to 7 as 12 is to x. Then 3 times x equals 7 times 12, which is 84.', 'So x is 28.'],
      show=big('a : b = c : d', 0) + big('a × d = b × c', 1) + big('3 : 7 = 12 : x → 3x = 84', 2) + big('x = <b>28</b>', 3)),
 dict(t='Mean and third proportional', say=['The mean proportional of two numbers is the square root of their product.', 'Mean proportional of 4 and 25 is the square root of 100, which is 10.', 'The third proportional to a and b is b squared divided by a.', 'Third proportional to 4 and 6 is 36 divided by 4, which is 9.'],
      show=big('Mean proportional = √(a × b)', 0) + big('√(4 × 25) = √100 = <b>10</b>', 1) + big('Third proportional = b² ÷ a', 2) + big('6² ÷ 4 = <b>9</b>', 3)),
 dict(t='When a ratio changes', say=['Two numbers are in the ratio 5 to 3. If 10 is added to each, the ratio becomes 3 to 2. Find the numbers.', 'Call them 5x and 3x. Then 5x plus 10, over 3x plus 10, equals 3 over 2.', 'Cross multiply: 10x plus 20 equals 9x plus 30. So x is 10.', 'The numbers are 50 and 30. Check: 60 to 40 is 3 to 2.'],
      show=big('5x : 3x, add 10 to each → 3 : 2', 0) + big('2(5x + 10) = 3(3x + 10)', 1) + big('10x + 20 = 9x + 30 → x = 10', 2) + big('Numbers: <b>50 and 30</b> ✓ 60 : 40 = 3 : 2', 3)),
 q('A bag has ₹1, ₹2 and ₹5 coins in the ratio 3 : 2 : 1. The total value is ₹240. How many ₹2 coins are there?', ['20', '40', '60', '30'], 1, 'One set of 3, 2 and 1 coins is worth 3 + 4 + 5 = ₹12. 240 ÷ 12 = 20 sets, so ₹2 coins = 2 × 20 = 40.'),
 dict(t='Summary', say=['To sum up.', 'Simplify a ratio by dividing by the HCF. To divide an amount, find the value of one part.', 'To join ratios, make the common term equal using the LCM.', 'In a proportion, outer product equals inner product. Now practise.'],
      show=summ(['Simplify by HCF · one part = total ÷ sum of parts', 'Join ratios: make the common term equal (LCM)', 'a : b = c : d → ad = bc · mean prop. = √ab'])),
]
assert F(12, 18) == F(2, 3) and 1200 // 8 * 3 == 450 and 1200 // 8 * 5 == 750 and 2700 // 9 * 4 == 1200
assert (2*4, 3*4, 4*3, 5*3) == (8, 12, 12, 15) and (3*3, 4*3, 6*2, 7*2) == (9, 12, 12, 14)
assert F(7*12, 3) == 28 and 10*10 == 4*25 and F(36, 4) == 9
assert F(60, 40) == F(3, 2) and 240 // 12 * 2 == 40 and 3*1+2*2+1*5 == 12
