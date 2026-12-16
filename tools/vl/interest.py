from fractions import Fraction as F
from _kit import bar, big, flow, summ, q
TITLE = 'Simple and Compound Interest'; SUBJ = 'Mathematics'
LEAD = 'Simple interest, amount, finding rate and time, compound interest year by year, the CI minus SI shortcut, half-yearly compounding and doubling time.'
SCENES = [
 dict(t='Simple interest', say=['Simple interest is paid only on the money you first put in, the principal.', 'The formula: SI equals P times R times T, divided by 100.', '5,000 rupees at 8% a year for 3 years: 5,000 times 8 times 3, over 100, is 1,200.', 'The amount at the end is principal plus interest: 6,200 rupees.'],
      show=big('Interest only on the principal', 0) + big('SI = P × R × T ÷ 100', 1) + big('5,000 × 8 × 3 ÷ 100 = <b>₹1,200</b>', 2) + big('Amount = 5,000 + 1,200 = <b>₹6,200</b>', 3)),
 dict(t='Finding the rate', say=['Simple interest on 3,000 rupees for 5 years is 900. Find the rate.', 'Turn the formula around: R equals SI times 100, divided by P times T.', '900 times 100 is 90,000. Divide by 3,000 times 5, which is 15,000.', 'The rate is 6% a year.'],
      show=big('SI ₹900, P ₹3,000, T 5 years', 0) + big('R = SI × 100 ÷ (P × T)', 1) + big('90,000 ÷ 15,000', 2) + big('R = <b>6%</b> a year', 3)),
 q('What is the simple interest on ₹4,000 at 7.5% a year for 2 years?', ['₹300', '₹600', '₹750', '₹560'], 1, '4,000 × 7.5 × 2 ÷ 100 = ₹600.'),
 dict(t='Compound interest: interest on interest', say=['In compound interest, each year\'s interest is added to the principal.', '10,000 rupees at 10%. Year one: interest 1,000, total 11,000.', 'Year two: 10% of 11,000 is 1,100. Total interest is 2,100.', 'Simple interest would have been only 2,000. The extra 100 is interest on the first year\'s interest.'],
      show=big('Interest is added each year', 0) + flow(['₹10,000', '+1,000', '₹11,000'], 1) + flow(['₹11,000', '+1,100', '₹12,100'], 2) + big('CI = 2,100 &nbsp; SI = 2,000 &nbsp; extra = 100', 3)),
 dict(t='The CI formula and a shortcut', say=['The amount is P times, 1 plus R over 100, to the power n.', 'For two years, CI minus SI equals P times R over 100, squared.', 'For 10,000 at 10%: 10,000 times one hundredth is 100. That matches.'],
      show=big('A = P (1 + R/100)<sup>n</sup>', 0) + big('2 years: CI − SI = P (R/100)²', 1) + big('10,000 × (0.1)² = <b>100</b> ✓', 2)),
 q('What is the compound interest on ₹5,000 at 20% a year for 2 years?', ['₹2,000', '₹2,200', '₹2,400', '₹1,200'], 1, '5,000 × 1.2 × 1.2 = 7,200. CI = 7,200 − 5,000 = ₹2,200.'),
 dict(t='Half-yearly compounding', say=['If interest is compounded every half year, halve the rate and double the number of periods.', '8,000 rupees at 10% a year, compounded half-yearly, for 1 year.', 'That is 5% for 2 periods: 8,000 times 1.05 times 1.05 is 8,820.', 'So the compound interest is 820 rupees.'],
      show=big('Half-yearly: rate ÷ 2, periods × 2', 0) + big('10% a year → 5% per half-year, 2 periods', 1) + big('8,000 × 1.05² = 8,820', 2) + big('CI = <b>₹820</b>', 3)),
 dict(t='When does money double?', say=['Under simple interest, money doubles when the interest equals the principal.', 'That happens after 100 divided by R years.', 'At 8% a year, money doubles in 100 over 8, which is 12 and a half years.'],
      show=big('Doubles when SI = P', 0) + big('T = 100 ÷ R', 1) + big('R = 8% → <b>12.5 years</b>', 2)),
 q('What is the difference between CI and SI on ₹6,000 at 5% a year for 2 years?', ['₹10', '₹15', '₹30', '₹12'], 1, 'P (R/100)² = 6,000 × (0.05)² = 6,000 × 0.0025 = ₹15.'),
 q('A sum doubles in 8 years at simple interest. What is the rate?', ['10%', '12.5%', '8%', '15%'], 1, 'Doubling time = 100 ÷ R, so R = 100 ÷ 8 = 12.5%.'),
 dict(t='Summary', say=['To sum up.', 'Simple interest: P R T over 100, on the principal only.', 'Compound interest: multiply by 1 plus R over 100 each period. Half-yearly means half the rate, double the periods.', 'Two-year CI minus SI is P times R over 100 squared, and SI doubles money in 100 over R years.'],
      show=summ(['SI = PRT/100 · amount = P + SI', 'CI: A = P(1 + R/100)ⁿ · half-yearly: R/2, 2n', 'CI − SI (2 yr) = P(R/100)² · SI doubles in 100/R yr'])),
]
assert F(5000*8*3, 100) == 1200 and F(900*100, 3000*5) == 6 and F(4000*F(15, 2)*2, 100) == 600
assert 10000*F(11, 10)**2 - 10000 == 2100 and 10000*F(1, 10)**2 == 100 and 5000*F(12, 10)**2 - 5000 == 2200
assert 8000*F(105, 100)**2 == 8820 and F(100, 8) == F(25, 2) and 6000*F(5, 100)**2 == 15
