from fractions import Fraction as F
from _kit import bar, big, flow, summ, q
TITLE = 'Profit and Loss'; SUBJ = 'Mathematics'
LEAD = 'Cost price, selling price, profit and loss per cent, finding CP from SP, marked price and discount, successive discounts and the classic traps.'
SCENES = [
 dict(t='The three prices', say=['Cost price, CP, is what the shopkeeper paid.', 'Selling price, SP, is what the customer pays.', 'If SP is more than CP there is a profit; if less, a loss.', 'Profit or loss per cent is always worked out on the cost price.'],
      show=bar('CP: what the seller paid', 70, 0) + bar('SP: what the buyer pays', 85, 1, 'alt') + big('SP > CP → profit · SP < CP → loss', 2) + big('Profit % = Profit ÷ <u>CP</u> × 100', 3)),
 dict(t='Profit per cent', say=['A shopkeeper buys a fan for 400 rupees and sells it for 460.', 'Profit is 460 minus 400, which is 60 rupees.', 'Profit per cent is 60 over 400, times 100.', 'That is 15% profit.'],
      show=big('CP ₹400 → SP ₹460', 0) + big('Profit = ₹60', 1) + big('60 ÷ 400 × 100', 2) + big('= <b>15% profit</b>', 3)),
 dict(t='Finding SP and CP with multipliers', say=['If CP is 800 and the loss is 12%, SP is 800 times 0.88, which is 704.', 'Going backwards: SP is 690 after a 15% profit. What was the CP?', 'SP equals CP times 1.15, so CP is 690 divided by 1.15.', 'That gives 600 rupees.'],
      show=big('Loss 12% → × 0.88: 800 × 0.88 = <b>₹704</b>', 0) + big('SP ₹690 after 15% profit', 1) + big('CP × 1.15 = 690', 2) + big('CP = 690 ÷ 1.15 = <b>₹600</b>', 3)),
 q('An article bought for ₹250 is sold for ₹300. What is the profit per cent?', ['16⅔%', '20%', '25%', '50%'], 1, 'Profit = 50. 50 ÷ 250 × 100 = 20%. Divide by CP, not SP.'),
 dict(t='Marked price and discount', say=['The marked price, MP, is the price on the tag. Discount is taken off the marked price.', 'A shirt is marked 1,000 rupees with a 20% discount. SP is 800.', 'If the shop paid 640 for it, profit is 160.', '160 over 640 is 25% profit.'],
      show=big('Discount is on <u>MP</u>', 0) + flow(['MP ₹1,000', '−20%', 'SP ₹800'], 1) + big('CP ₹640 → profit ₹160', 2) + big('160 ÷ 640 × 100 = <b>25%</b>', 3)),
 dict(t='Successive discounts', say=['Two discounts of 20% and 10% are not the same as 30%.', 'Multiply: 0.8 times 0.9 is 0.72.', 'So you pay 72% of the marked price. The total discount is 28%.'],
      show=big('20% then 10% ≠ 30%', 0) + big('0.8 × 0.9 = 0.72', 1) + big('Total discount = <b>28%</b>', 2)),
 q('A TV is marked ₹1,500. Two successive discounts of 10% each are given. What is the selling price?', ['₹1,200', '₹1,215', '₹1,230', '₹1,185'], 1, '1,500 × 0.9 × 0.9 = 1,500 × 0.81 = ₹1,215.'),
 dict(t='Trap: same SP, equal profit and loss', say=['Two articles are sold at the same price. One at 20% profit, the other at 20% loss.', 'Many think the result is no profit, no loss. It is not.', 'There is always a loss, equal to r squared over 100 per cent.', 'Here, 20 squared over 100 is 4. So a 4% loss overall.'],
      show=big('Same SP: +20% and −20%', 0) + big('✗ "No profit, no loss"', 1, 'vwarn') + big('Loss % = r² ÷ 100', 2) + big('20² ÷ 100 = <b>4% loss</b>', 3)),
 dict(t='Dishonest weights', say=['A trader claims to sell at cost price but uses a 900 gram weight for 1 kilogram.', 'He gives 900 grams but charges for 1,000. His gain is 100 grams.', 'Profit per cent is gain divided by what he actually gives: 100 over 900.', 'That is 11 and one ninth per cent.'],
      show=big('Gives 900 g, charges for 1,000 g', 0) + big('Gain = 100 g', 1) + big('100 ÷ 900 × 100', 2) + big('= <b>11 1/9 %</b>', 3)),
 q('By selling an article for ₹456, a man gains 14%. What was the cost price?', ['₹392', '₹400', '₹420', '₹390'], 1, 'CP = 456 ÷ 1.14 = ₹400.'),
 q('An article sold for ₹840 gives a 20% profit. At what price should it be sold to make a 30% profit?', ['₹900', '₹910', '₹920', '₹1,008'], 1, 'CP = 840 ÷ 1.2 = 700. For 30% profit: 700 × 1.3 = ₹910.'),
 dict(t='Summary', say=['To sum up.', 'Profit and loss per cent are on CP. Discount is on MP.', 'Use multipliers for SP, and divide by the multiplier to get back CP.', 'Successive discounts multiply. Same SP with plus and minus r per cent always gives a loss of r squared over 100.'],
      show=summ(['Profit/loss % on CP · discount on MP', 'SP = CP × multiplier · CP = SP ÷ multiplier', 'Successive: multiply · same SP ±r% → r²/100 % loss'])),
]
assert F(60, 400)*100 == 15 and 800*F(88, 100) == 704 and F(690)/F(115, 100) == 600 and F(50, 250)*100 == 20
assert 1000*F(8, 10) == 800 and F(160, 640)*100 == 25 and F(8, 10)*F(9, 10) == F(72, 100) and 1500*F(81, 100) == 1215
assert F(120, 100)*F(80, 100) == F(96, 100) and F(100, 900)*100 == F(100, 9) and F(456)/F(114, 100) == 400 and F(840)/F(12, 10)*F(13, 10) == 910
