from kit import *
AC, BL_, BE, QA = 'ca-foundation-accounting/', 'ca-foundation-business-laws/', 'ca-foundation-business-economics/', 'ca-foundation-quantitative-aptitude/'
I1, I2, I3, I3B, I4, I5, I6A, I6B = ('ca-intermediate-p1/', 'ca-intermediate-p2/', 'ca-intermediate-p3a/', 'ca-intermediate-p3b/', 'ca-intermediate-p4/', 'ca-intermediate-p5/', 'ca-intermediate-p6a/', 'ca-intermediate-p6b/')
S1, S2, S3, S4, S5, S6, S7 = (f'cs-executive-p{i}/' for i in range(1, 8))
CR, FD, PG, JE, JA = 'criminal-law-bns-bnss-bsa/', 'criminal-law-section-finder-procedure/', 'cuet-pg-commerce-coqp08/cuet-pg-commerce-', 'economics-microeconomics/', 'economics-macroeconomics-indian-economic-development/'
CD, CI_, CL, CM = 'ctet-child-development/', 'ctet-inclusive-education-learning-pedagogy/', 'ctet-language-pedagogy/', 'ctet-mathematics-pedagogy/'

# ------------------------------------------------ ACCOUNTING
lesson(AC + 'accounting-process', 'The Accounting Process',
 balance('Always in balance', [('Assets 100', 0)], [('Capital 60', 0), ('Loans 40', 0)], ['What the business owns equals what it owes. Assets are capital plus liabilities.', 'Buy a machine for 20 by a loan. Assets go up by 20, loans go up by 20.', 'Still balanced. Every entry touches two places. This is double entry.'], notes=[('Assets = Capital + Liabilities', 0), ('+20 machine   |   +20 loan', 1)]),
 flow('Three golden rules', [('🧍', 'Personal account', 'Debit the receiver, credit the giver', 'Personal account: debit the receiver, credit the giver.'), ('📦', 'Real account', 'Debit what comes in, credit what goes out', 'Real account: debit what comes in, credit what goes out.'), ('💸', 'Nominal account', 'Debit expenses, credit incomes', 'Nominal account: debit expenses and losses, credit incomes and gains.')], arrows=False),
 taccount('See it in a T', 'Cash account', [('Capital', '50,000', 1), ('Sales', '20,000', 2)], [('Rent', '5,000', 3), ('Balance c/d', '65,000', 4)], ['Every account looks like a T. Left is debit, right is credit.', 'The owner brings 50,000. Cash comes in: debit.', 'Cash sales of 20,000: debit again.', 'Rent paid, 5,000. Cash goes out: credit.', 'The balance is 65,000. Both sides now total 70,000.'], total=('70,000', '70,000', 4)),
 flow('From bill to balance sheet', [('🧾', 'Voucher', 'the proof', 'It begins with a voucher, the proof.'), ('📓', 'Journal', 'day by day', 'Then the journal, day by day.'), ('📚', 'Ledger', 'account by account', 'Then the ledger, account by account.'), ('⚖️', 'Trial balance', 'do debits = credits?', 'Then the trial balance checks the totals.'), ('🏁', 'Final accounts', 'profit, and balance sheet', 'At last, the final accounts.')]),
 quiz('Salary paid in cash. Which account is debited?', ['Cash', 'Salary', 'Bank', 'Capital'], 1, 'Salary is an expense, so debit it. Cash goes out: credit.'),
 remember('Assets = Capital + Liabilities', 'Every debit has a credit', 'Journal → Ledger → Trial balance'), also=[S4 + 'company-accounts-schedule-iii-and-accounting-standards', PG + 'financial-and-corporate-accounting', I1 + 'accounting-standards-framework-and-applicability'])

lesson(AC + 'depreciation-and-amortisation', 'Depreciation',
 G(0, 5, 0, 110, 'years', '₹ thousand').ln(0, 100, 5, 0, 0, BL, 4, None).c(lambda x: 100 * .8 ** x, 1, OR).lab(1.6, 45, 'straight line', 0, BL).lab(3.8, 62, 'written down value', 1, OR, 13).go('A machine loses value', ['A machine of 1 lakh, 20% a year. Straight line: the same 20,000 every year, till it is zero.', 'Written down value: 20% of what is left. 20,000, then 16,000, then 12,800. It never reaches zero.']),
 formula('Straight line method', '(Cost − Scrap) ÷ Life', [('Cost', 'price + freight + installation', 'Cost includes freight and installation.'), ('Scrap', 'what you get at the end', 'Scrap is what you get at the end.'), ('Life', 'useful years', 'Life is the useful years.')], 'Cost minus scrap, divided by life.'),
 board('WDV after 2 years', ('Machine ₹50,000 at 10% WDV. Value after 2 years?', 'A machine of 50,000 at 10% written down value. What is its value after 2 years?'), [('Year 1: 50,000 − 5,000 = 45,000', 'Year one: minus 5,000, so 45,000.'), ('Year 2: 45,000 − 4,500', 'Year two: minus 4,500.'), ('= ₹40,500', 'The value is 40,500.')]),
 quiz('Under which method is depreciation the same every year?', ['WDV', 'Straight line', 'Sum of digits', 'Units of output'], 1, 'Straight line.'),
 remember('SLM: same amount', 'WDV: same rate on what is left', 'Land is not depreciated', 'Depreciation is an expense, not cash'))

lesson(AC + 'bank-reconciliation-statement', 'Bank Reconciliation',
 raw('Two diaries, one bank account', ['You keep a cash book. The bank keeps a pass book.', 'You gave a cheque of 5,000. You wrote it today, but the bank will know only later.', 'The bank cut charges of 100. The bank knows, but you do not know yet.', 'So the two balances differ. The B R S explains why.'],
  [(0, R(20, 20, 140, 60, BL, 10) + tx(90, 42, '📓 Cash book', 15, WH) + tx(90, 63, '₹20,000', 15, WH) + R(200, 20, 140, 60, OR, 10) + tx(270, 42, '🏦 Pass book', 15, WH) + tx(270, 63, '₹24,900', 15, WH)), (1, tx(180, 112, 'cheque not yet paid: + 5,000', 15, GR)), (2, tx(180, 138, 'bank charges: − 100', 15, RD)), (3, tx(180, 172, '20,000 + 5,000 − 100 = 24,900 ✓', 17, INK))], 192),
 versus('Start from the cash book', ('➕', 'Add'), ('➖', 'Subtract'), [('cheques given, not presented', 'cheques deposited, not cleared', 'Add cheques given but not presented. Subtract cheques deposited but not cleared.'), ('interest given by bank', 'bank charges, auto payments', 'Add interest given by the bank. Subtract charges.')], ca=GR, cb=RD),
 quiz('Cheques issued but not presented make the pass book balance:', ['less', 'more', 'the same', 'zero'], 1, 'The bank has not paid them yet, so it shows more.'),
 remember('Pass book higher? Cheques not presented', 'Overdraft: signs turn around', 'BRS is a statement, not an account'))

lesson(AC + 'partnership-and-llp-accounts', 'Partnership Accounts',
 pie('Sharing the profit', [('A', 3, '3/5', 'A and B share profit 3 to 2. A gets three fifths.'), ('B', 2, '2/5', 'B gets two fifths.')], 'Think of the profit as a cake.', 'profit'),
 raw('A new partner needs a slice', ['C comes in for one sixth of the profit.', 'So five sixths is left for A and B, still 3 to 2.', 'A gets 3 by 5 of 5 by 6, which is 3 by 6. B gets 2 by 6. The new ratio is 3, 2, 1.'],
  [(0, R(20, 30, 53, 60, GR, 4) + tx(46, 60, 'C 1/6', 13, WH)), (1, R(75, 30, 265, 60, mix(MU, .5), 4) + tx(208, 60, '5/6 left', 17, INK)), (2, R(75, 30, 158, 60, BL, 4) + tx(154, 60, 'A 3/6', 17, WH) + R(235, 30, 105, 60, OR, 4) + tx(288, 60, 'B 2/6', 17, WH) + tx(180, 124, 'new ratio 3 : 2 : 1', 20, INK))], 146),
 formula('Two ratios', 'Sacrifice = old share − new share', [('Gain', 'new − old (when one leaves)', 'When one partner leaves, the others gain.'), ('Goodwill', 'goes to those who sacrifice', 'The goodwill brought by C goes to those who sacrifice.')], 'Old share minus new share is the sacrifice.'),
 quiz('With no partnership deed, interest on a partner’s loan is:', ['nil', '6% a year', '10% a year', '12% a year'], 1, 'The Partnership Act says 6%, and equal sharing of profit.'),
 remember('No deed: equal profit, 6% on loan', 'New partner → others sacrifice', 'Revaluation: old partners, old ratio'), also=[BL_ + 'the-indian-partnership-act-1932'])

lesson(I4 + 'marginal-costing-and-cost-volume-profit-analysis', 'Break-even Point',
 G(0, 10, 0, 100, 'units (hundreds)', '₹ thousand', h=250).ln(0, 30, 10, 30, 0, MU, 3).lab(8.4, 24, 'fixed cost', 0, MU).ln(0, 30, 10, 80, 1, RD, 4, None).lab(8.2, 62, 'total cost', 1, RD).ln(0, 0, 10, 100, 2, BL, 4, None).lab(8.2, 95, 'sales', 2, BL).pt(6, 60, 3, 'BREAK-EVEN', GR, -10, -12, 'end').lab(3, 12, 'loss', 3, RD).lab(9.2, 82, 'profit', 3, GR, 12).go('Where loss turns to profit', ['Rent is there even if you sell nothing. This is the fixed cost.', 'Add the cost of each unit, and you get the total cost.', 'Sales start at zero and climb faster.', 'Where they meet is break-even: no profit, no loss. After it, profit.']),
 formula('Three formulas', 'BEP = Fixed cost ÷ Contribution per unit', [('Contrib.', 'selling price − variable cost', 'Contribution is selling price minus variable cost.'), ('P/V ratio', 'contribution ÷ sales × 100', 'P V ratio is contribution over sales.'), ('Safety', 'actual sales − break-even sales', 'Margin of safety is how far you are above break-even.')], 'Break-even is fixed cost over contribution.'),
 board('Work it out', ('Price ₹50, variable ₹30, fixed ₹40,000. BEP?', 'The price is 50, variable cost 30, and fixed cost 40,000. Find the break-even.'), [('Contribution = 20', 'Contribution is 20 a unit.'), ('40,000 ÷ 20', '40,000 divided by 20.'), ('= 2,000 units', '2,000 units.')]),
 quiz('If the selling price goes up, break-even:', ['goes up', 'comes down', 'stays the same', 'doubles'], 1, 'Contribution grows, so fewer units are needed.'),
 remember('Contribution = S − V = F + P', 'Fixed cost: same in total', 'Variable cost: same per unit'), also=[S4 + 'security-analysis-and-marginal-costing-for-decisions', PG + 'cost-accounting'])

lesson(I4 + 'material-cost-eoq-stock-levels-and-pricing-of-issues', 'Economic Order Quantity',
 G(1, 12, 0, 100, 'order size', 'cost').c(lambda x: 7 * x, 0, BL).lab(10.6, 60, 'storage', 0, BL).c(lambda x: 150 / x, 1, OR, x0=1.6).lab(10.4, 8, 'ordering', 1, OR).c(lambda x: 7 * x + 150 / x, 2, GR, x0=1.9).pt(4.63, 64.8, 3, 'EOQ: lowest total', RD, 0, -26, 'middle').go('Order too much or too little?', ['Order a lot, and storage costs climb.', 'Order a little, and you must order again and again. That costs too.', 'Add both. The total falls, then rises.', 'The lowest point is the best order size.']),
 formula('EOQ', 'EOQ = √(2 A O / C)', [('A', 'yearly need', 'A is the yearly need.'), ('O', 'cost of one order', 'O is the cost of one order.'), ('C', 'storage cost per unit a year', 'C is the storage cost of one unit for a year.')], 'The root of 2 A O by C.'),
 board('Try it', ('Need 3,600 a year, order cost ₹200, storage ₹4. EOQ?', 'You need 3,600 units. One order costs 200, storage is 4 a unit.'), [('2 × 3,600 × 200 = 14,40,000', '2 times 3,600 times 200 is 14 lakh 40 thousand.'), ('÷ 4 = 3,60,000', 'Divide by 4: 3 lakh 60 thousand.'), ('√ = 600 units', 'The root is 600 units.')]),
 quiz('At EOQ, ordering cost is:', ['zero', 'equal to carrying cost', 'maximum', 'double of carrying cost'], 1, 'The two costs are equal there.'),
 remember('Reorder level = max use × max time', 'FIFO: first in, first out', 'At EOQ both costs are equal'))

lesson(I6A + 'capital-budgeting-and-investment-appraisal-techniques', 'NPV and Time Value',
 raw('₹100 today is more than ₹100 later', ['Put 100 in a bank at 10%.', 'After one year it is 110. After two, 121.', 'So 121 after two years is worth only 100 today. This is discounting.'],
  [(0, C(50, 70, 30, GR) + tx(50, 70, '₹100', 15, WH) + tx(50, 116, 'today', 13, MU)), (1, arr(84, 60, 144, 60, BL, 4) + tx(114, 44, '× 1.1', 13, BL) + C(180, 70, 33, BL) + tx(180, 70, '₹110', 15, WH) + arr(216, 60, 272, 60, BL, 4) + tx(244, 44, '× 1.1', 13, BL) + C(310, 70, 36, PU) + tx(310, 70, '₹121', 15, WH)), (2, P('M310 112V146H50V128', RD, 4) + arr(50, 140, 50, 126, RD, 4) + tx(180, 166, 'present value = ₹100', 17, RD))], 184),
 raw('NPV: money out, money in', ['You spend 1,000 today.', 'You get 600 after one year and 600 after two.', 'Bring them to today at 10%: 545 and 496. Total 1,041.', 'NPV is plus 41. So accept the project.'],
  [(0, L(20, 100, 340, 100, INK, 3) + arr(60, 100, 60, 170, RD, 8) + tx(60, 188, '−1,000', 15, RD)), (1, arr(180, 100, 180, 50, GR, 8) + tx(180, 34, '+600', 15, GR) + arr(300, 100, 300, 50, GR, 8) + tx(300, 34, '+600', 15, GR)), (2, tx(180, 124, '545', 15, BL) + tx(300, 124, '496', 15, BL)), (3, tx(230, 170, 'NPV = +41 ✓', 19, GR))], 206),
 flow('Decision rules', [('💰', 'NPV', 'accept if more than 0', 'Accept if N P V is above zero.'), ('📈', 'IRR', 'accept if more than cost of capital', 'Accept if I R R is above the cost of capital.'), ('⏱️', 'Payback', 'shorter is better; ignores time value', 'A shorter payback is better, but it ignores the value of time.')], arrows=False),
 quiz('IRR is the rate at which NPV is:', ['maximum', 'zero', 'one', 'negative'], 1, 'At the I R R, N P V is zero.'),
 remember('PV = FV / (1 + r)ⁿ', 'NPV > 0 → accept', 'If NPV and IRR fight, choose NPV'), also=[S4 + 'time-value-of-money-and-capital-budgeting', QA + 'equations-inequalities-and-mathematics-of-finance'])

lesson(I6A + 'financial-analysis-and-ratio-analysis', 'Ratio Analysis',
 cards('A health check for a company', [('💧', 'Current ratio', 'current assets ÷ current liabilities, 2 : 1', 'Current ratio: can it pay soon? About 2 to 1 is healthy.'), ('🧪', 'Quick ratio', 'without stock, 1 : 1', 'Quick ratio leaves out stock. About 1 to 1.'), ('🏋️', 'Debt–equity', 'loans ÷ own funds', 'Debt equity: how heavy are the loans?'), ('📊', 'Net profit ratio', 'net profit ÷ sales × 100', 'Net profit ratio: how much of each sale stays.')]),
 board('Read a small balance sheet', ('Current assets ₹4 lakh (stock 1.5), current liabilities ₹2 lakh', 'Current assets are 4 lakh, of which stock is one and a half. Current liabilities are 2 lakh.'), [('Current ratio = 4 ÷ 2 = 2', 'The current ratio is 2.'), ('Quick = (4 − 1.5) ÷ 2', 'For quick, take out the stock.'), ('= 1.25 : healthy', 'It is 1.25. Healthy.')]),
 quiz('Which is left out of quick assets?', ['Cash', 'Debtors', 'Stock', 'Bank'], 2, 'Stock takes time to sell.'),
 remember('Liquidity, solvency, activity, profit', 'Ideal current 2 : 1, quick 1 : 1', 'High gearing = more risk'), also=[S4 + 'financial-statement-analysis-and-ratio-analysis'])

lesson(I6A + 'working-capital-requirement-and-the-operating-cycle', 'Working Capital',
 cycle('Money goes round', [('💵', 'Cash', 'You start with cash.'), ('🧱', 'Raw material', 'You buy raw material.'), ('🏭', 'Goods', 'You make goods.'), ('🧾', 'Debtors', 'You sell on credit, and they pay later. Then cash comes back.')], 'operating cycle'),
 formula('How long is the cycle?', 'Cycle = Stock days + Debtor days − Creditor days', [('Shorter', 'less money stuck', 'A shorter cycle means less money is stuck.')], 'Stock days plus debtor days, minus the days your suppliers wait.'),
 quiz('If suppliers allow more time, the cash cycle becomes:', ['longer', 'shorter', 'the same', 'zero'], 1, 'Creditor days are subtracted.'),
 remember('Working capital = CA − CL', 'Fast collection, slow payment', 'Too much = idle, too little = risk'), also=[S4 + 'working-capital-management', I6A + 'managing-cash-receivables-payables-and-inventory'])

lesson(I5 + 'audit-report-opinion-types-key-audit-matters-and-caro', 'Audit Opinions',
 flow('Four answers an auditor can give', [('✅', 'Unmodified (clean)', 'true and fair view', 'Clean: the accounts are true and fair.'), ('⚠️', 'Qualified', '“except for” one matter', 'Qualified: fine, except for one matter.'), ('❌', 'Adverse', 'wrong and widespread', 'Adverse: the accounts are wrong in many places.'), ('🤷', 'Disclaimer', 'could not get evidence', 'Disclaimer: the auditor could not get enough evidence.')], arrows=False),
 raw('Choose with two questions', ['Is it material but limited? Then qualified.', 'Is it material and spread everywhere? If the accounts are wrong: adverse.', 'If the evidence is missing: disclaimer.'],
  [(0, R(130, 20, 200, 30, INK, 6) + tx(182, 35, 'limited', 14, WH) + tx(280, 35, 'spread', 14, WH) + tx(66, 74, 'accounts wrong', 13, INK) + tx(66, 122, 'no evidence', 13, INK) + R(132, 56, 96, 36, YE, 6) + tx(180, 74, 'Qualified', 14) + R(132, 104, 96, 36, YE, 6) + tx(180, 122, 'Qualified', 14)), (1, R(234, 56, 96, 36, RD, 6) + tx(282, 74, 'Adverse', 14, WH)), (2, R(234, 104, 96, 36, PU, 6) + tx(282, 122, 'Disclaimer', 14, WH))], 156),
 quiz('Accounts are wrong, and the effect is material and pervasive. The opinion is:', ['qualified', 'adverse', 'disclaimer', 'clean'], 1, 'Adverse.'),
 remember('Material only → qualified', 'Pervasive + wrong → adverse', 'Pervasive + no evidence → disclaimer', 'SA 700, 705, 706'), also=[PG + 'auditing'])

lesson(I6B + 'corporate-level-strategies-growth-stability-retrenchment-ansoff-and-bcg', 'BCG Matrix',
 raw('Four animals of business', ['Market growing and we are big: a star. Invest.', 'Market slow and we are big: a cash cow. It gives money.', 'Market growing but we are small: a question mark. Decide.', 'Market slow and we are small: a dog. Sell it.'],
  [(0, R(60, 20, 136, 78, mix(YE, .3), 8) + em(128, 48, '⭐', 34) + tx(128, 82, 'Star: invest', 14) + tx(28, 60, 'high¶growth', 11.5, MU, True, 'middle', 56, 2) + tx(28, 142, 'low¶growth', 11.5, MU, True, 'middle', 56, 2)), (1, R(60, 102, 136, 78, mix(GR, .6), 8) + em(128, 130, '🐄', 34) + tx(128, 164, 'Cash cow: milk', 14)), (2, R(200, 20, 136, 78, mix(BL, .6), 8) + em(268, 48, '❓', 34) + tx(268, 82, 'Question: decide', 14)), (3, R(200, 102, 136, 78, mix(MU, .5), 8) + em(268, 130, '🐕', 34) + tx(268, 164, 'Dog: sell', 14) + tx(128, 194, 'high share', 12, MU) + tx(268, 194, 'low share', 12, MU))], 208),
 raw('Ansoff: four ways to grow', ['Same product, same market: sell more. Market penetration.', 'New market: market development.', 'New product: product development.', 'Both new: diversification. The most risk.'],
  [(0, R(60, 40, 136, 60, BL, 8) + tx(128, 70, 'Penetration', 15, WH) + tx(128, 22, 'same product', 12.5, MU) + tx(268, 22, 'new product', 12.5, MU) + tx(28, 70, 'same¶market', 11.5, MU, True, 'middle', 56, 2) + tx(28, 134, 'new¶market', 11.5, MU, True, 'middle', 56, 2)), (1, R(60, 104, 136, 60, GR, 8) + tx(128, 134, 'Market development', 14, WH, True, 'middle', 124, 2)), (2, R(200, 40, 136, 60, OR, 8) + tx(268, 70, 'Product development', 14, WH, True, 'middle', 124, 2)), (3, R(200, 104, 136, 60, RD, 8) + tx(268, 134, 'Diversification', 15, WH))], 180),
 quiz('High market share in a slow market is a:', ['star', 'cash cow', 'dog', 'question mark'], 1, 'It gives cash without much spending.'),
 remember('Star → invest, Cow → milk', 'Question → decide, Dog → sell', 'Diversification: most risk'))

lesson(I6B + 'analysing-the-external-environment-with-pestle-and-porter-s-five-forces', 'SWOT, PESTLE, Five Forces',
 hub('Porter’s five forces', 'Rivals today', [('🚪', 'New entrants', 'New companies may enter.'), ('🔄', 'Substitutes', 'Another product may do the same job.'), ('🛒', 'Buyers', 'Strong buyers push the price down.'), ('🏭', 'Suppliers', 'Strong suppliers push the cost up.')], 'In the middle are today’s rivals. Four forces press from outside.'),
 cards('PESTLE: look outside', [('🏛️', 'Political', '', 'Political.'), ('💰', 'Economic', '', 'Economic.'), ('👥', 'Social', '', 'Social.'), ('💻', 'Technology', '', 'Technological.'), ('⚖️', 'Legal', '', 'Legal.'), ('🌱', 'Environment', '', 'And environmental.')], cols=3),
 raw('SWOT', ['Inside the company: strengths and weaknesses.', 'Outside: opportunities and threats.'], [(0, R(40, 20, 136, 60, GR, 8) + tx(108, 50, 'Strengths', 17, WH) + R(184, 20, 136, 60, RD, 8) + tx(252, 50, 'Weaknesses', 17, WH) + tx(180, 96, 'inside', 13, MU)), (1, R(40, 112, 136, 60, BL, 8) + tx(108, 142, 'Opportunities', 17, WH) + R(184, 112, 136, 60, OR, 8) + tx(252, 142, 'Threats', 17, WH) + tx(180, 188, 'outside', 13, MU))], 204),
 quiz('In SWOT, which two are from outside?', ['S and W', 'O and T', 'S and O', 'W and T'], 1, 'Opportunities and threats.'),
 remember('Five forces: rivals + 4', 'SW inside, OT outside'), also=[I6B + 'value-chain-analysis-and-swot-analysis', I6B + 'industry-and-competitive-analysis'])

lesson(I3B + 'gst-structure-in-india-cgst-sgst-igst-utgst-and-the-gst-council', 'GST and Input Tax Credit',
 raw('Tax only on the value you add', ['A farmer sells cotton for 100 with 10 tax.', 'The mill sells cloth for 300. The tax is 30. But it already paid 10, so it pays only 20.', 'The shop sells a shirt for 500. The tax is 50, minus 30, so 20.', 'In total the government gets 50. The customer bears it.'],
  [(0, em(50, 40, '🧑‍🌾', 36) + tx(50, 82, '₹100', 15) + tx(50, 106, 'pays 10', 14, GR)), (1, arr(80, 40, 146, 40, INK, 3) + em(180, 40, '🏭', 36) + tx(180, 82, '₹300', 15) + tx(180, 106, '30 − 10 = 20', 14, GR)), (2, arr(212, 40, 276, 40, INK, 3) + em(310, 40, '🏬', 36) + tx(310, 82, '₹500', 15) + tx(310, 106, '50 − 30 = 20', 14, GR)), (3, R(70, 130, 220, 38, INK, 12) + tx(180, 149, '10 + 20 + 20 = 50', 18, WH) + tx(180, 188, '(10% used only to keep numbers easy)', 12, MU))], 206),
 tree('GST', [('🏠', 'Inside a State', 'CGST + SGST', 'A sale inside a State has C G S T and S G S T, half and half.'), ('🚚', 'Between States', 'IGST', 'Between States it is I G S T.'), ('🏝️', 'In some UTs', 'CGST + UTGST', 'In Union Territories without a legislature, C G S T and U T G S T.')], 'One tax with three faces.', e='🧾'),
 flow('Using the credit: the order', [('1️⃣', 'IGST credit first', 'against IGST, then CGST or SGST', 'Use I G S T credit first.'), ('2️⃣', 'CGST credit', 'CGST, then IGST', 'C G S T credit goes to C G S T, then I G S T.'), ('🚫', 'Never', 'CGST credit for SGST, or the reverse', 'C G S T credit can never be used for S G S T.')], arrows=False),
 quiz('A trader in Kerala sells to a buyer in Tamil Nadu. The tax is:', ['CGST + SGST', 'IGST', 'UTGST', 'no tax'], 1, 'Between two States: I G S T.'),
 remember('Tax on value added', 'CGST and SGST credits never cross', 'GST Council: Article 279A'), also=[I3B + 'input-tax-credit-conditions-blocked-credits-and-utilisation', S7 + 'input-tax-credit-and-gst-procedures', S7 + 'constitutional-framework-and-levy-of-gst'])

lesson(I3 + 'basic-concepts-previous-year-assessment-year-person-and-income', 'Income Tax Basics',
 hub('Five heads of income', 'Total income', [('💼', 'Salary', 'Salary.'), ('🏠', 'House property', 'Rent from a house.'), ('🏪', 'Business', 'Business or profession.'), ('📈', 'Capital gains', 'Profit on selling property or shares.'), ('🎁', 'Other sources', 'And other sources, like bank interest.')], 'Every rupee of income goes to one of five heads.'),
 flow('From income to tax', [('➕', 'Add the five heads', 'gross total income', 'Add the five heads.'), ('➖', 'Take away deductions', 'as the regime allows', 'Take away the deductions allowed.'), ('🧮', 'Apply slab rates', 'more income, higher rate', 'Apply the slab rates.'), ('🏁', 'Add cess, take away TDS', 'pay or get a refund', 'Add cess, and take away the tax already paid.')]),
 quiz('Interest on a savings account comes under:', ['Salary', 'Business', 'Capital gains', 'Other sources'], 3, 'Income from other sources.'),
 remember('Five heads', 'Slab: only the part above is taxed more', 'TDS is tax paid in advance'), also=[S7 + 'tax-system-basic-concepts-and-residential-status', PG + 'income-tax-law-basics'])

# ------------------------------------------------ ECONOMICS
lesson(BE + 'theory-of-demand-and-supply', 'Demand and Supply',
 G(0, 10, 0, 10, 'quantity', 'price').c(lambda q: 9 - .8 * q, 0, BL).lab(8.6, 3.6, 'demand', 0, BL).c(lambda q: 1 + .8 * q, 1, OR).lab(8.6, 9.2, 'supply', 1, OR).pt(5, 5, 2, 'market price', RD, 12, 0).go('Where two hands meet', ['When the price falls, people buy more. The demand curve slopes down.', 'When the price rises, sellers bring more. The supply curve slopes up.', 'They meet at one price. Here buyers and sellers agree.']),
 G(0, 10, 0, 10, 'quantity', 'price').c(lambda q: 9 - .8 * q, 0, mix(BL, .4)).c(lambda q: 1 + .8 * q, 0, OR).pt(5, 5, 0, '', RD).c(lambda q: 11.4 - .8 * q, 1, BL, x0=1.8).pt(6.5, 6.2, 1, 'new price: higher', RD, 12, 4).ln(3.4, 6.5, 4.6, 7.5, 1, GR, 4, None, True).go('Festival rush', ['This is a normal day.', 'At Diwali more people want sweets at every price. The whole demand curve moves right. The price goes up, and more is sold.']),
 versus('Move along or shift?', ('↘️', 'Movement'), ('➡️', 'Shift'), [('its own price changes', 'anything else changes', 'If the price of the thing changes, we move along the curve. If anything else changes, the curve shifts.'), ('rice gets cheaper', 'income, taste, season', 'Like income, taste or season.')]),
 bars('Elasticity: who reacts to price?', [('Salt', 5, 'hardly: inelastic', 'If salt becomes costly, you still buy it. Inelastic.'), ('Milk', 40, 'a little', 'Milk, a little.'), ('Holiday trips', 180, 'a lot: elastic', 'Holiday trips drop a lot. Elastic.')], note='Elasticity = % change in quantity ÷ % change in price'),
 quiz('Price rises 10% and quantity falls 20%. Elasticity is:', ['0.5', '1', '2', '10'], 2, '20 by 10 is 2. Elastic.'),
 remember('Demand slopes down, supply up', 'Own price: move; others: shift', 'Necessities inelastic, luxuries elastic', 'Giffen goods break the rule'), also=[JE + 'demand-and-price-elasticity-of-demand', BE + 'introduction-to-business-economics', PG + 'micro-and-macro-economics', JE + 'the-firm-under-perfect-competition-and-market-equilibrium'])

lesson(BE + 'theory-of-production-and-cost', 'Production and Cost',
 G(0, 11.2, 0, 40, 'workers', 'output').c(lambda x: 1.2 * x * x - .085 * x ** 3, 0, BL, x1=11.1).lab(2.2, 13, '1: grows fast', 1, GR, 12, mw=90).lab(6.2, 14, '2: grows slowly', 2, OR, 12, mw=100).lab(10, 28, '3: falls', 3, RD, 12).go('Too many cooks', ['A small kitchen. Add workers one by one.', 'At first output grows fast. They share the work.', 'Then each new worker adds less. This is the law of diminishing returns.', 'At last they are in each other’s way, and output falls.']),
 G(.5, 10, 0, 14, 'quantity', 'cost').c(lambda x: 8 / x + .16 * x * x - 1.2 * x + 5, 0, BL, x0=.8).lab(1.9, 12, 'AC: U shape', 0, BL).c(lambda x: .48 * x * x - 2.4 * x + 5, 1, RD).lab(8.2, 12.4, 'MC', 1, RD).pt(4.82, 8 / 4.82 + .16 * 4.82 ** 2 - 1.2 * 4.82 + 5, 2, 'lowest AC', GR, 0, 18, 'middle').go('MC cuts AC at the bottom', ['Average cost falls first, then rises. Like a U.', 'Marginal cost is the cost of one more unit.', 'It cuts the average cost at its lowest point.']),
 quiz('When MC is below AC, AC is:', ['rising', 'falling', 'constant', 'zero'], 1, 'A lower new cost pulls the average down.'),
 remember('TC = TFC + TVC', 'MC cuts AC at the lowest point', 'AFC always falls', 'Best output: MR = MC'), also=[JE + 'production-and-costs-short-run-and-long-run'])

lesson(BE + 'price-determination-in-different-markets', 'Types of Markets',
 cards('Four markets', [('🌾', 'Perfect competition', 'many sellers, same goods', 'Perfect competition: many sellers with the same goods, like wheat.'), ('👗', 'Monopolistic', 'many sellers, small differences', 'Monopolistic competition: many sellers, small differences, like clothes.'), ('📱', 'Oligopoly', 'a few big sellers', 'Oligopoly: a few big sellers, like mobile networks.'), ('🚆', 'Monopoly', 'one seller', 'Monopoly: only one seller, like the Railways.')]),
 versus('Who fixes the price?', ('🌾', 'Perfect'), ('🚆', 'Monopoly'), [('price taker', 'price maker', 'In perfect competition a seller takes the price. A monopolist makes it.'), ('P = MR = MC', 'P > MC', 'Price equals marginal cost in one, and is above it in the other.'), ('flat demand line', 'falling demand line', 'The demand line is flat for one, and falls for the other.')]),
 quiz('Few large sellers watching each other is called:', ['monopoly', 'oligopoly', 'perfect competition', 'monopsony'], 1, 'Oligopoly.'),
 remember('All firms: MR = MC', 'Kinked demand: oligopoly', 'Long run, perfect: normal profit only'))

lesson(BE + 'business-cycles', 'Business Cycles',

 cycle('The economy breathes', [('🚀', 'Expansion', 'Expansion: jobs and demand grow.'), ('⛰️', 'Peak', 'Peak: the top. Prices rise.'), ('📉', 'Contraction', 'Contraction: demand falls. People lose jobs.'), ('🕳️', 'Trough', 'Trough: the lowest point. Then recovery begins.')], 'business cycle'),
 versus('What can be done?', ('🔥', 'In a boom'), ('🥶', 'In a slump'), [('raise repo rate', 'cut repo rate', 'In a boom the RBI raises rates. In a slump it cuts them.'), ('raise tax, spend less', 'cut tax, spend more', 'The government spends less in a boom and more in a slump.')], ca=RD, cb=BL),
 quiz('Two quarters of falling GDP in a row is commonly called:', ['boom', 'recession', 'inflation', 'recovery'], 1, 'It is a common sign of recession.'),
 remember('Expansion, peak, contraction, trough', 'Leading sign: share market', 'Lagging sign: unemployment'))

lesson(BE + 'international-trade', 'International Trade',
 raw('Why should a doctor not type?', ['A doctor types faster than her typist. Should she type?', 'No. In that hour she can treat patients and earn much more.', 'Countries do the same. Each makes what costs it the least to give up. This is comparative advantage.'],
  [(0, em(80, 60, '👩‍⚕️', 50) + em(280, 60, '🧑‍💻', 50) + tx(80, 106, 'types 80 wpm', 14) + tx(280, 106, 'types 60 wpm', 14)), (1, tx(80, 134, 'treats: ₹2,000/h', 14, GR) + tx(280, 134, 'types: ₹200/h', 14, OR)), (2, R(40, 156, 280, 36, INK, 12) + tx(180, 174, 'do what you give up least for', 15, WH))], 208),
 cards('Walls against trade', [('🧱', 'Tariff', 'tax on imports', 'A tariff is a tax on imports.'), ('🔢', 'Quota', 'limit on quantity', 'A quota limits the quantity.'), ('💸', 'Subsidy', 'help to home makers', 'A subsidy helps home makers.'), ('🚢', 'Dumping', 'selling abroad below normal price', 'Dumping is selling abroad below the normal price.')]),
 quiz('Theory of comparative advantage was given by:', ['Adam Smith', 'David Ricardo', 'Keynes', 'Marshall'], 1, 'Ricardo. Adam Smith gave absolute advantage.'),
 remember('Smith: absolute, Ricardo: comparative', 'WTO: Geneva, 1995', 'Rupee falls → exports cheaper'), also=[JA + 'open-economy-macroeconomics-balance-of-payments-and-exchange-rates', PG + 'international-trade-of-india'])

lesson(JA + 'national-income-accounting-circular-flow-gdp-and-methods', 'Circular Flow and Multiplier',
 raw('Money runs in a circle', ['Families give work to companies.', 'Companies give wages to families.', 'Families spend on goods, and the money goes back to companies.', 'So we can measure national income in three ways: product, income or spending.'],
  [(0, R(14, 80, 96, 50, BL, 12) + tx(62, 105, '🏠 Families', 14, WH) + R(250, 80, 96, 50, OR, 12) + tx(298, 105, '🏭 Firms', 14, WH) + P('M62 78Q180 10 298 70', BL, 4) + arr(290, 64, 299, 76, BL, 4) + tx(180, 28, 'work', 14, BL)), (1, P('M260 78Q180 44 100 74', GR, 4) + arr(108, 70, 98, 76, GR, 4) + tx(180, 74, 'wages', 14, GR)), (2, P('M62 132Q180 200 298 138', RD, 4) + arr(290, 143, 300, 134, RD, 4) + tx(180, 186, 'spending', 14, RD)), (3, '')], 206),
 formula('Spending method', 'GDP = C + I + G + (X − M)', [('C', 'families spend', 'C is what families spend.'), ('I', 'companies invest', 'I is investment.'), ('G', 'government spends', 'G is government spending.'), ('X − M', 'exports − imports', 'And exports minus imports.')], 'Add up all spending.'),
 board('The multiplier', ('People spend 80% of extra income. Government spends ₹100 cr. Income rises by?', 'People spend 80% of every extra rupee. The government spends 100 crore. How much does income rise?'), [('k = 1 / (1 − MPC)', 'The multiplier is 1 over 1 minus M P C.'), ('= 1 / 0.2 = 5', '1 over 0.2 is 5.'), ('Income rises ₹500 cr', 'So income rises by 500 crore.')]),
 quiz('If MPC = 0.75, the multiplier is:', ['0.75', '3', '4', '1.33'], 2, '1 over 0.25 is 4.'),
 remember('Product = income = spending', 'GDP = C + I + G + X − M', 'k = 1/(1 − MPC)'), also=[JA + 'determination-of-income-and-employment-aggregate-demand-and-the-multiplier'])

lesson(JE + 'introduction-to-microeconomics-central-problems-and-the-ppc', 'Choices: PPC and Indifference Curves',
 G(0, 10, 0, 10, 'guns', 'butter').c(lambda x: math.sqrt(max(0, 81 - x * x)), 0, BL, x1=9).pt(5, math.sqrt(56), 1, 'full use', GR).pt(3.5, 4, 1, 'waste', OR).pt(8.2, 8, 2, 'not possible now', RD, -8, -12, 'middle').go('What can a country make?', ['With the same workers we can make guns or butter. This curve shows the limit.', 'On the curve: full use. Inside: we are wasting.', 'Outside: not possible today. Growth moves the curve out.']),
 formula('Opportunity cost', 'Cost = the next best thing you gave up', [('e.g.', 'job of ₹20,000 left to study', 'If you leave a job of 20,000 to study, that is part of the cost of study.')], 'The real cost of a choice is the next best thing you gave up.'),
 quiz('A point inside the PPC shows:', ['growth', 'unused resources', 'an impossible point', 'full employment'], 1, 'Some resources are idle.'),
 remember('PPC bends outward', 'On it: efficient, inside: waste', 'What, how, for whom to produce'), also=[JE + 'consumer-behaviour-utility-indifference-curves-and-the-budget-line'])

# ------------------------------------------------ LAW
lesson(BL_ + 'the-indian-contract-act-1872', 'Law of Contract',
 flow('How a promise becomes a contract', [('🗣️', 'Offer', '“I will sell my bike for ₹20,000”', 'First an offer: I will sell my bike for 20,000.'), ('👍', 'Acceptance', '“Yes, I agree”: full and clear', 'Then acceptance, full and clear.'), ('💰', 'Consideration', 'each gives something', 'Each side gives something. This is consideration.'), ('⚖️', 'Lawful + able people', '18 or more, sound mind, free consent', 'Both are 18 or more, of sound mind, and agree freely.'), ('📜', 'Contract', 'the court will enforce it', 'Now it is a contract.')]),
 versus('Void or voidable?', ('🚫', 'Void'), ('🤔', 'Voidable'), [('no effect in law', 'valid until one side cancels', 'Void has no effect. Voidable is good until one side cancels it.'), ('with a minor (Mohori Bibee)', 'by force, fraud, undue influence', 'A minor’s contract is void. A contract by force or fraud is voidable.')], ca=RD, cb=OR),
 cards('If it is broken', [('💵', 'Damages', 'money for the loss (Sec 73)', 'Damages: money for the loss.'), ('📌', 'Specific performance', 'do what you promised', 'Specific performance: do what you promised.'), ('✋', 'Injunction', 'stop doing it', 'Injunction: stop.'), ('⚖️', 'Quantum meruit', 'pay for work done', 'Quantum meruit: pay for the work already done.')]),
 quiz('An agreement with a minor is:', ['valid', 'voidable', 'void', 'illegal'], 2, 'Void from the beginning: Mohori Bibee v. Dharmodas Ghose, 1903.'),
 remember('Offer + acceptance + consideration', 'Minor: void', 'Force or fraud: voidable', 'No consideration, no contract (some exceptions)'), also=[S1 + 'law-of-contract', PG + 'business-law'])

lesson(BL_ + 'the-sale-of-goods-act-1930', 'Sale of Goods',
 versus('Sale or agreement to sell?', ('🛍️', 'Sale'), ('📅', 'Agreement'), [('ownership passes NOW', 'ownership passes LATER', 'In a sale, ownership passes now. In an agreement to sell, later.'), ('risk is the buyer’s', 'risk is still the seller’s', 'So the risk also passes with ownership.')]),
 versus('Condition or warranty?', ('🧱', 'Condition'), ('🎀', 'Warranty'), [('the main point', 'a side point', 'A condition is the main point. A warranty is a side point.'), ('broken → cancel', 'broken → only damages', 'If a condition breaks, you can cancel. For a warranty, only damages.')], ca=RD, cb=TE),
 quiz('“Caveat emptor” means:', ['let the seller beware', 'let the buyer beware', 'no warranty', 'sold as seen'], 1, 'The buyer must check before buying.'),
 remember('Risk follows ownership', 'Condition: cancel, Warranty: damages', 'Unpaid seller: lien, stoppage, resale'), also=[S1 + 'sale-of-goods-and-negotiable-instruments'])

lesson(BL_ + 'the-negotiable-instruments-act-1881', 'Cheques and Bills',
 raw('Three people in a cheque', ['You sign the cheque. You are the drawer.', 'Your bank must pay. It is the drawee.', 'Your friend gets the money. He is the payee.'],
  [(0, R(60, 20, 240, 84, '#fdf6df', 8, BR, 3) + tx(180, 40, 'Pay …… ₹5,000', 16) + tx(248, 84, '✍️ signed', 13, BL) + tx(60, 130, 'drawer: you', 15, BL)), (1, tx(180, 130, 'drawee: bank', 15, OR)), (2, tx(304, 130, 'payee: friend', 15, GR))], 150),
 flow('A cheque bounces: Section 138', [('🏦', 'Cheque returns unpaid', 'no money', 'The cheque returns without payment.'), ('📨', 'Notice in 30 days', 'from the bank’s memo', 'Send a notice within 30 days.'), ('⏳', '15 days to pay', 'after getting the notice', 'He gets 15 days to pay.'), ('⚖️', 'Complaint in 1 month', 'jail up to 2 years or fine up to twice', 'If not paid, file a complaint within one month.')]),
 versus('Note or bill?', ('🤞', 'Promissory note'), ('👉', 'Bill of exchange'), [('“I promise to pay”', '“You pay him”', 'A note says, I promise to pay. A bill says, you pay him.'), ('2 people', '3 people', 'A note has 2 people. A bill has 3.')]),
 quiz('In a cheque the drawee is always a:', ['friend', 'bank', 'company', 'court'], 1, 'A cheque is always drawn on a bank.'),
 remember('Drawer, drawee, payee', 'Sec 138: bounce', 'Crossed cheque: only into an account'))

lesson(BL_ + 'the-companies-act-2013', 'Company Law',
 raw('A company is a separate person', ['Salomon formed a company and gave it a loan.', 'The company failed. Must Salomon pay its debts?', 'No. The court said the company is a separate person. This is the famous case of 1897.'],
  [(0, em(70, 70, '🧔', 50) + tx(70, 116, 'Salomon', 14) + em(290, 70, '🏢', 54) + tx(290, 116, 'Salomon & Co.', 14)), (1, L(180, 20, 180, 130, RD, 5, '10 8') + tx(180, 146, 'the corporate veil', 14, RD)), (2, tx(180, 176, 'company’s debt ≠ owner’s debt', 17, GR))], 194),
 versus('Private and public', ('🔒', 'Private'), ('🌐', 'Public'), [('at least 2 members, up to 200', 'at least 7, no upper limit', 'A private company has 2 to 200 members. A public one has at least 7.'), ('at least 2 directors', 'at least 3 directors', 'At least 2 directors, or 3.'), ('shares cannot be sold freely', 'shares freely sold', 'Private shares cannot be sold freely.')]),
 versus('Two birth papers', ('📜', 'Memorandum'), ('📘', 'Articles'), [('what the company can do', 'how it is run inside', 'The memorandum says what it can do. The articles say how it is run.'), ('outside it: ultra vires, void', 'below the memorandum', 'Anything outside the memorandum is ultra vires.')]),
 quiz('Minimum number of members in a public company:', ['2', '3', '7', '200'], 2, 'Seven.'),
 remember('Separate person: Salomon 1897', 'Private 2–200, public 7+', 'OPC: one person', 'AGM every year, not for OPC'), also=[S2 + 'corporate-personality-ultra-vires-and-types-of-companies', S2 + 'memorandum-and-articles-of-association', I2 + 'incorporation-of-companies-and-matters-incidental', I2 + 'key-definitions-under-the-companies-act-2013', PG + 'company-law-and-secretarial-practice'])

lesson(S2 + 'general-meetings-resolutions-and-secretarial-standard-2', 'Meetings and Resolutions',
 bars('How many must say yes?', [('Ordinary resolution', 51, 'more than 50%', 'An ordinary resolution needs more votes for than against.'), ('Special resolution', 75, 'at least 75%', 'A special resolution needs three times as many votes for as against.')]),
 flow('AGM timeline', [('📨', '21 clear days’ notice', '', 'Give 21 clear days of notice.'), ('🗓️', 'First AGM: within 9 months', 'of the first financial year end', 'The first is within 9 months of the end of the first financial year.'), ('🔁', 'Next: within 6 months of year end', 'gap not more than 15 months', 'Later, within 6 months, with a gap of not more than 15 months.')], arrows=False),
 quiz('Changing the articles needs:', ['ordinary resolution', 'special resolution', 'board resolution', 'court order'], 1, 'Section 14: a special resolution.'),
 remember('Ordinary > 50%, special ≥ 75%', 'Notice: 21 clear days', 'Board: 4 meetings a year, gap ≤ 120 days'), also=[I2 + 'members-meetings-agm-and-resolutions', S2 + 'board-powers-board-meetings-and-committees'])

lesson(S5 + 'structure-of-the-indian-capital-market-and-its-instruments', 'Capital Market',
 raw('Two markets', ['A company sells new shares to people. This is the primary market, the IPO. Money goes to the company.', 'Later people sell to each other on the stock exchange. This is the secondary market. The company gets nothing.', 'SEBI watches both.'],
  [(0, em(50, 60, '🏢', 42) + arr(80, 60, 146, 60, BL, 5) + tx(112, 42, 'IPO', 15, BL) + em(180, 60, '🧑', 42) + tx(114, 100, 'primary', 14, BL)), (1, arr(208, 52, 280, 52, OR, 5) + arr(280, 72, 208, 72, GR, 5) + em(312, 60, '👩', 42) + tx(246, 100, 'secondary: BSE, NSE', 14, OR)), (2, R(100, 124, 160, 38, INK, 12) + tx(180, 143, '👮 SEBI, 1992', 16, WH))], 178),
 versus('Share or debenture?', ('🧑‍💼', 'Share'), ('🏦', 'Debenture'), [('you are an owner', 'you are a lender', 'With a share you own a part. With a debenture you have lent money.'), ('dividend, if profit', 'interest, always', 'You get dividend only if there is profit. Interest must always be paid.'), ('vote', 'no vote', 'Owners vote. Lenders do not.')]),
 quiz('In an IPO the money goes to:', ['old shareholders always', 'the company', 'SEBI', 'the stock exchange'], 1, 'In a fresh issue it goes to the company.'),
 remember('Primary: new, Secondary: old', 'SEBI Act 1992', 'Insider trading is an offence', 'Demat: NSDL, CDSL'), also=['banking-awareness-inclusion-markets/financial-markets-and-their-regulators-for-bank-exams', S5 + 'depositories-and-dematerialisation'])

lesson(S6 + 'trade-marks-law', 'Intellectual Property',
 cards('What protects what?', [('™️', 'Trade mark', 'name, logo: 10 years, renew', 'A trade mark protects a name or logo, for 10 years, again and again.'), ('💡', 'Patent', 'new invention: 20 years', 'A patent protects an invention for 20 years.'), ('📚', 'Copyright', 'book, song, film: life + 60', 'Copyright protects a book for the life of the author plus 60 years.'), ('🍵', 'GI tag', 'Darjeeling tea: 10 years, renew', 'A G I tag protects a product of a place, like Darjeeling tea.')]),
 quiz('A patent in India lasts:', ['10 years', '15 years', '20 years', 'life + 60'], 2, 'Twenty years from the filing date.'),
 remember('Patent 20, trade mark 10 (renew)', 'Copyright: life + 60', 'First GI: Darjeeling tea, 2004–05'), also=[S6 + 'law-of-patents', S6 + 'copyright-law', S6 + 'geographical-indications-and-industrial-designs'])

lesson(CR + 'bharatiya-nyaya-sanhita-2023-general-principles', 'BNS: General Principles',
 raw('Old law, new law', ['From 1 July 2024 three new laws came.', 'The I P C became the B N S. The Cr P C became the B N S S.', 'The Evidence Act became the B S A.'],
  [(0, tx(180, 22, '1 July 2024', 18, RD)), (1, ''.join(R(20, 44 + i * 48, 120, 38, mix(MU, .4), 8) + tx(80, 63 + i * 48, a, 15, WH) + arr(146, 63 + i * 48, 206, 63 + i * 48, INK, 4) + R(212, 44 + i * 48, 128, 38, c, 8) + tx(276, 63 + i * 48, b, 15, WH) for i, (a, b, c) in enumerate((('IPC 1860', 'BNS 2023', BL), ('CrPC 1973', 'BNSS 2023', OR))))), (2, R(20, 140, 120, 38, mix(MU, .4), 8) + tx(80, 159, 'Evidence 1872', 14, WH) + arr(146, 159, 206, 159, INK, 4) + R(212, 140, 128, 38, GR, 8) + tx(276, 159, 'BSA 2023', 15, WH))], 192),
 flow('Four stages of a crime', [('💭', 'Intention', 'not punished', 'First, the thought. It is not punished.'), ('🧰', 'Preparation', 'mostly not punished', 'Then preparation. Mostly not punished.'), ('🎯', 'Attempt', 'punished', 'Then the attempt. It is punished.'), ('✅', 'Commission', 'punished', 'And the act itself.')]),
 raw('Guilty mind + guilty act', ['A crime needs a guilty act.', 'And a guilty mind.', 'A child below 7 has no guilty mind in law. So it is no offence.'], [(0, R(20, 40, 140, 60, BL, 12) + tx(90, 62, 'Actus reus', 16, WH) + tx(90, 84, 'guilty act', 12.5, WH)), (1, tx(180, 70, '+', 26) + R(200, 40, 140, 60, OR, 12) + tx(270, 62, 'Mens rea', 16, WH) + tx(270, 84, 'guilty mind', 12.5, WH)), (2, tx(180, 134, 'under 7: no offence', 17, GR))], 156),
 quiz('BNS replaced the:', ['CrPC', 'IPC', 'Evidence Act', 'CPC'], 1, 'The Indian Penal Code of 1860.'),
 remember('IPC → BNS, CrPC → BNSS, Evidence → BSA', 'In force: 1 July 2024', 'Community service is a new punishment'), also=[S1 + 'criminal-law-criminal-procedure-and-evidence', FD + 'bns-and-ipc-old-and-new-sections', FD + 'general-exceptions-and-private-defence'])

lesson(CR + 'bharatiya-nyaya-sanhita-2023-key-offences', 'BNS: Key Offences',
 flow('Property offences: what changes?', [('🤏', 'Theft', 'taken secretly, without consent', 'Theft: moved without consent.'), ('😨', 'Extortion', 'given out of fear', 'Extortion: given out of fear.'), ('🔪', 'Robbery', 'theft or extortion + violence now', 'Robbery: theft or extortion with violence.'), ('👥', 'Dacoity', 'robbery by 5 or more', 'Dacoity: robbery by five or more people.')]),
 versus('Two that confuse', ('🤥', 'Cheating'), ('🔑', 'Breach of trust'), [('dishonest from the START', 'dishonest LATER', 'In cheating, the plan is bad from the start. In breach of trust, it turns bad later.'), ('you were tricked into giving', 'you gave it in trust', 'You were tricked. Or you gave it in trust.')]),
 cards('New section numbers', [('⚰️', 'Murder', '103 (old 302)', 'Murder is punished under 103. It was 302.'), ('🎭', 'Cheating', '318(4) (old 420)', 'Cheating is 318. It was 420.'), ('🤏', 'Theft', '303 (old 379)', 'Theft is 303. It was 379.'), ('🤝', 'Common intention', '3(5) (old 34)', 'Common intention is 3, 5. It was 34.')]),
 quiz('Robbery by five or more persons is:', ['extortion', 'dacoity', 'theft', 'riot'], 1, 'Dacoity needs five or more.'),
 remember('Theft → fear → violence → five people', '302 → 103, 420 → 318(4)', 'Theft: movable property only'))

lesson(CR + 'bharatiya-nagarik-suraksha-sanhita-2023-criminal-procedure', 'BNSS: From FIR to Judgment',
 flow('The road of a case', [('📝', 'FIR', 'Section 173; also Zero FIR, e-FIR', 'It begins with the F I R. It can be given at any police station.'), ('🔎', 'Investigation', 'arrest, search, statements', 'Then investigation.'), ('📄', 'Charge sheet', 'police report, Section 193', 'Then the charge sheet.'), ('⚖️', 'Trial', 'charge, evidence, arguments', 'Then the trial.'), ('🔨', 'Judgment', 'guilty or not', 'At last the judgment.')]),
 raw('Rights when arrested', ['You must be told why you are arrested.', 'You must be taken to a magistrate within 24 hours.', 'You can meet a lawyer, and a relative must be informed.'],
  [(0, em(50, 40, '❓', 30) + tx(210, 40, 'told the reason', 17, INK)), (1, em(50, 96, '⏰', 34) + tx(210, 96, 'magistrate in 24 hours', 17, RD)), (2, em(50, 152, '👨‍⚖️', 34) + tx(210, 152, 'lawyer, family informed', 17, GR))], 180),
 versus('Two kinds of offence', ('🚔', 'Cognizable'), ('✉️', 'Non-cognizable'), [('police can arrest without warrant', 'needs a warrant', 'In a cognizable offence the police can arrest without a warrant.'), ('murder, theft, robbery', 'defamation', 'Like murder and theft. Defamation is non-cognizable.')]),
 quiz('An arrested person must be produced before a magistrate within:', ['12 hours', '24 hours', '48 hours', '7 days'], 1, 'Article 22 and the B N S S both say 24 hours.'),
 remember('FIR → investigation → charge sheet → trial', 'Zero FIR: at any police station', 'Bail is a right in bailable offences'), also=[FD + 'bnss-from-fir-to-charge-sheet', FD + 'bnss-bail-trial-and-after'])

lesson(CR + 'bharatiya-sakshya-adhiniyam-2023-the-law-of-evidence', 'BSA: Evidence',
 cards('What the court can see and hear', [('🗣️', 'Oral', 'what a witness saw or heard', 'Oral evidence: what a witness himself saw or heard.'), ('📄', 'Documents', 'paper and electronic records', 'Documents, also electronic records.'), ('🚫', 'Hearsay', '“he told me” : mostly not allowed', 'Hearsay, he told me, is mostly not allowed.'), ('🛏️', 'Dying declaration', 'an exception', 'A dying declaration is an exception.')]),
 raw('Who must prove?', ['The one who claims must prove.', 'In a criminal case the prosecution must prove beyond reasonable doubt.', 'In a civil case, more likely than not is enough.'],
  [(0, tx(180, 22, 'burden of proof', 16, INK)), (1, tx(180, 56, 'Criminal', 15, RD) + R(30, 70, 300, 22, mix(RD, .8), 8) + R(30, 70, 285, 22, RD, 8) + tx(180, 81, 'beyond reasonable doubt', 13, WH)), (2, tx(180, 116, 'Civil', 15, BL) + R(30, 130, 300, 22, mix(BL, .8), 8) + R(30, 130, 160, 22, BL, 8) + tx(108, 141, 'more likely', 13, WH))], 168),
 quiz('A confession made to a police officer is generally:', ['fully accepted', 'not proved against the accused', 'enough for punishment', 'taken as a document'], 1, 'It cannot be proved against him, with limited exceptions.'),
 remember('Best evidence: the original', 'Confession to police: not proved', 'Leading question: not in chief examination'), also=[FD + 'bsa-rules-of-evidence-for-the-court'])

lesson(S1 + 'administrative-law-and-law-of-torts', 'Law of Torts',
 raw('Neighbour principle', ['A woman drank ginger beer and found a snail in it. She fell ill.', 'She had not bought it herself. Could she sue the maker?', 'Yes. The court said you must take care of anyone your act can harm. Donoghue and Stevenson, 1932.'],
  [(0, em(60, 60, '🍾', 44) + em(110, 70, '🐌', 26) + em(290, 60, '🤢', 44)), (1, arr(140, 60, 250, 60, OR, 4) + tx(196, 42, 'no contract', 14, OR)), (2, R(40, 110, 280, 40, INK, 12) + tx(180, 130, 'duty of care to your neighbour', 15, WH))], 166),
 flow('Negligence: three steps', [('🤝', 'Duty', 'you had to take care', 'Duty: you had to take care.'), ('💔', 'Breach', 'you did not', 'Breach: you did not.'), ('🤕', 'Damage', 'someone was hurt by it', 'Damage: someone was hurt because of it.')]),
 versus('Strict and absolute', ('🌊', 'Strict'), ('☠️', 'Absolute'), [('Rylands v Fletcher, 1868', 'M. C. Mehta, 1986', 'Strict liability is from Rylands and Fletcher. Absolute is from the M C Mehta case.'), ('some excuses allowed', 'no excuse', 'Strict liability has some excuses. Absolute has none.')]),
 quiz('Absolute liability in India came from:', ['Donoghue v Stevenson', 'M. C. Mehta case', 'Salomon case', 'Kesavananda case'], 1, 'The Oleum gas leak case, 1986.'),
 remember('Duty, breach, damage', 'Volenti: you agreed to the risk', 'Tort: damages are not fixed before'))

# ------------------------------------------------ TEACHING
lesson(CD + 'piaget-s-theory-of-cognitive-development', 'Piaget’s Four Stages',
 flow('How thinking grows', [('👶', '0–2: Sensorimotor', 'learns by touching; peek-a-boo', 'From 0 to 2 the child learns by touching. It learns that a hidden toy still exists.'), ('🧸', '2–7: Pre-operational', 'talks to dolls; “I” at the centre', 'From 2 to 7 it talks to dolls, and thinks everyone sees what it sees.'), ('🧮', '7–11: Concrete operational', 'logic with real things', 'From 7 to 11 it can think with real things.'), ('💡', '11+: Formal operational', 'thinks “what if?”', 'After 11 it can think, what if?')]),
 raw('The water glass test', ['Two equal glasses of water. The child says: same.', 'Pour one into a tall thin glass.', 'A child of 5 says the tall one has more. A child of 8 says it is the same. This is conservation.'],
  [(0, ''.join(R(x, 50, 60, 80, WH, 6, INK, 3) + R(x + 2, 84, 56, 44, BL, 4, op=.6) for x in (30, 110))), (1, arr(180, 90, 226, 90, OR, 4) + R(246, 20, 34, 110, WH, 6, INK, 3) + R(248, 52, 30, 76, BL, 4, op=.6)), (2, tx(110, 158, 'age 5: “tall has more”', 14, RD) + tx(110, 182, 'age 8: “same!”', 14, GR))], 198),
 cards('Piaget’s words', [('📦', 'Schema', 'a box of ideas in the mind', 'Schema: a box of ideas in the mind.'), ('🐶', 'Assimilation', 'new thing in an old box', 'Assimilation: calling a cow a big dog.'), ('🆕', 'Accommodation', 'make a new box', 'Accommodation: making a new box for cow.'), ('⚖️', 'Equilibrium', 'balance again', 'Equilibrium: balance again.')]),
 quiz('Conservation develops in which stage?', ['Sensorimotor', 'Pre-operational', 'Concrete operational', 'Formal operational'], 2, 'At about 7 years.'),
 remember('0–2, 2–7, 7–11, 11+', 'Object permanence: first stage', 'Child = little scientist'))

lesson(CD + 'vygotsky-s-socio-cultural-theory', 'Vygotsky',
 raw('The zone of learning', ['The inner circle is what the child can do alone.', 'The outer part is what it cannot do even with help.', 'Between them is the zone of proximal development. Here it can do it with help. Teach here!'],
  [(0, C(130, 110, 40, GR) + tx(130, 110, 'alone', 15, WH)), (1, C(130, 110, 100, mix(MU, .7), MU, 3) + tx(130, 24, 'not yet', 14, MU) + C(130, 110, 40, GR) + tx(130, 110, 'alone', 15, WH)), (2, C(130, 110, 72, YE, OR, 4) + C(130, 110, 40, GR) + tx(130, 110, 'alone', 15, WH) + tx(130, 56, 'with help', 14, INK) + tx(292, 90, 'ZPD', 24, OR) + tx(292, 118, 'teach here', 14, INK))], 222),
 flow('Scaffolding: like a cycle’s side wheels', [('🚲', 'Full help at first', 'hold the cycle', 'At first you hold the cycle.'), ('🤏', 'Less and less', 'hold lightly', 'Then you hold it lightly.'), ('🎉', 'Let go', 'the child rides alone', 'Then you let go.')]),
 versus('Piaget and Vygotsky', ('🔬', 'Piaget'), ('👨‍👩‍👧', 'Vygotsky'), [('child learns alone', 'child learns with others', 'For Piaget the child is a little scientist. For Vygotsky it learns with others.'), ('thinking → language', 'language → thinking', 'For Piaget, thought comes first. For Vygotsky, language shapes thought.'), ('fixed stages', 'no fixed stages', 'Piaget has fixed stages.')]),
 quiz('Help that is slowly taken away is called:', ['schema', 'scaffolding', 'conservation', 'reinforcement'], 1, 'Scaffolding.'),
 remember('ZPD: with help today, alone tomorrow', 'MKO: more knowledgeable other', 'Private speech helps thinking'))

lesson(CD + 'kohlberg-s-theory-of-moral-development', 'Kohlberg’s Moral Stages',
 pyramid('Why should I be good?', [('Post-conventional', 'my own principles', 'At the top: I follow my own principles, even if a law is wrong.'), ('Conventional', 'good boy, law and order', 'Then: people will like me, and law must be obeyed.'), ('Pre-conventional', 'punishment, reward', 'A small child: I will be punished, or I will get a sweet.')], 'Three levels, two stages in each.'),
 raw('Heinz’s problem', ['Heinz’s wife is dying. The medicine is too costly. Should he steal it?', 'What matters is not yes or no, but the reason.', 'He will go to jail: level 1. Law is law: level 2. Life is above property: level 3.'],
  [(0, em(80, 50, '🧔', 44) + em(180, 50, '💊', 40) + em(280, 50, '🛌', 44)), (1, tx(180, 96, 'the REASON shows the level', 15, INK)), (2, tx(180, 126, '“jail” → 1', 15, RD) + tx(180, 152, '“law is law” → 2', 15, OR) + tx(180, 178, '“life is above money” → 3', 15, GR))], 196),
 quiz('“I will not cheat because I will be punished” is:', ['pre-conventional', 'conventional', 'post-conventional', 'formal'], 0, 'Fear of punishment is stage 1.'),
 remember('3 levels, 6 stages', 'Look at the reason, not the act', 'Critic: Carol Gilligan'))

lesson(CD + 'intelligence-language-and-thought-and-gender', 'Intelligence',
 hub('Gardner’s multiple intelligences', 'Many ways to be smart', [('📖', 'Words', 'Word smart: a writer.'), ('🔢', 'Logic', 'Number smart: a scientist.'), ('🎵', 'Music', 'Music smart.'), ('🎨', 'Space', 'Picture smart: an artist.'), ('🏃', 'Body', 'Body smart: a dancer.'), ('🤝', 'People', 'People smart: a leader.'), ('🧘', 'Self', 'Self smart.'), ('🌿', 'Nature', 'And nature smart.')], 'Do not ask how smart is the child. Ask how is the child smart.'),
 board('IQ', ('A child of 10 answers like a child of 12. IQ?', 'A child of 10 answers like a child of 12. What is the I Q?'), [('IQ = mental age / real age × 100', 'I Q is mental age over real age, times 100.'), ('12 / 10 × 100', '12 by 10 times 100.'), ('= 120', 'It is 120.')]),
 quiz('Who gave the theory of multiple intelligences?', ['Spearman', 'Gardner', 'Piaget', 'Binet'], 1, 'Howard Gardner, 1983.'),
 remember('Gardner: 8 kinds', 'Spearman: g and s', 'Sternberg: three kinds', 'First test: Binet, 1905'))

lesson(CD + 'child-centred-and-progressive-education-other-learning-theorists', 'How We Learn: Theories',
 cards('Four famous experiments', [('🔔', 'Pavlov: dog', 'bell → food; then bell alone works', 'Pavlov: a bell came with food. Soon the bell alone made the dog’s mouth water.'), ('🐀', 'Skinner: rat', 'reward makes it repeat', 'Skinner: a rat pressed a bar and got food. Reward makes us repeat.'), ('🐈', 'Thorndike: cat', 'trial and error', 'Thorndike: a cat learned by trial and error.'), ('🐒', 'Kohler: ape', 'sudden insight', 'Kohler: an ape joined two sticks in a flash. Insight.')]),
 pyramid('Maslow: first things first', [('Self-actualise', 'be your best', 'At the top, be your best.'), ('Esteem', 'respect', 'Then respect.'), ('Love', 'friends, family', 'Then love.'), ('Safety', 'a safe school', 'Then safety.'), ('Food, water, sleep', 'basic needs', 'A hungry child cannot learn. Basic needs come first.')], 'Climb from the bottom.'),
 flow('Bruner: do, see, say', [('🖐️', 'Enactive', 'by doing', 'First by doing.'), ('🖼️', 'Iconic', 'by pictures', 'Then by pictures.'), ('🔤', 'Symbolic', 'by words and symbols', 'Then by words and symbols.')]),
 quiz('Learning by observing others was explained by:', ['Skinner', 'Bandura', 'Pavlov', 'Thorndike'], 1, 'Bandura’s Bobo doll experiment.'),
 remember('Pavlov: link, Skinner: reward', 'Bandura: watching', 'Dewey: learning by doing', 'Maslow: needs first'), also=[CI_ + 'how-children-think-and-learn-why-children-fail', CI_ + 'cognition-emotions-motivation-and-factors-in-learning', 'kerala-psc-si-special-topics/basics-of-human-psychology'])

lesson(CD + 'concept-and-principles-of-development', 'Principles of Development',
 raw('Two directions of growth', ['A baby controls its head first, then the body, then the legs. From head to toe.', 'It moves the shoulder first, then the arm, then the fingers. From the centre to outside.', 'The order is the same for all children. The speed is different.'],
  [(0, em(100, 90, '👶', 100) + arr(36, 40, 36, 150, BL, 6) + tx(72, 176, 'head → toe', 15, BL)), (1, arr(150, 90, 240, 90, OR, 6) + tx(270, 66, 'centre → out', 15, OR)), (2, tx(260, 136, 'same order,¶different speed', 15, GR, True, 'middle', 170, 2))], 194),
 versus('Growth and development', ('📏', 'Growth'), ('🌱', 'Development'), [('size, weight', 'all-round change', 'Growth is size. Development is every change.'), ('stops one day', 'never stops', 'Growth stops. Development goes on for life.'), ('can be measured', 'seen in behaviour', 'Growth is measured. Development is seen.')]),
 quiz('Head-to-toe development is called:', ['proximodistal', 'cephalocaudal', 'spiral', 'linear'], 1, 'Cephalocaudal. Centre to outside is proximodistal.'),
 remember('Cephalocaudal: head → toe', 'Proximodistal: centre → out', 'General → specific', 'Heredity × environment'), also=[CD + 'heredity-and-environment'])

lesson(CD + 'assessment-for-learning-cce-and-school-based-assessment', 'Assessment',
 versus('Tasting the soup', ('👩‍🍳', 'Formative'), ('🍽️', 'Summative'), [('the cook tastes it', 'the guest tastes it', 'When the cook tastes the soup, that is formative. He can still add salt. When the guest tastes it, that is summative.'), ('during learning', 'at the end', 'Formative is during learning. Summative is at the end.'), ('to improve', 'to grade', 'One is to improve, the other to grade.')]),
 pyramid('Bloom’s ladder', [('Create', '', 'And create.'), ('Evaluate', 'judge', 'Evaluate.'), ('Analyse', 'break up', 'Analyse.'), ('Apply', 'use it', 'Apply.'), ('Understand', 'explain', 'Then understand.'), ('Remember', 'recall', 'First remember.')], 'Good questions climb higher.'),
 quiz('A teacher asks questions during the lesson to help. This is:', ['summative', 'formative', 'placement', 'external'], 1, 'Assessment for learning.'),
 remember('FOR learning: formative', 'OF learning: summative', 'CCE: continuous and comprehensive', 'Portfolio: child’s own work'), also=[CM + 'evaluation-diagnostic-and-remedial-teaching-in-mathematics'])

lesson(CI_ + 'inclusive-education-concept-laws-and-classroom-practice', 'Inclusive Education',
 raw('Four pictures', ['Exclusion: some children are left outside.', 'Segregation: they are in a separate group.', 'Integration: inside, but in a corner.', 'Inclusion: all together, each with the help he or she needs.'],
  [(0, C(54, 64, 38, 'none', BL, 3) + ''.join(C(54 + 18 * math.cos(a), 64 + 18 * math.sin(a), 6, BL) for a in range(6)) + C(14, 24, 6, RD) + C(100, 108, 6, RD) + tx(54, 128, 'Exclusion', 12.5, RD)), (1, C(140, 58, 32, 'none', BL, 3) + ''.join(C(140 + 15 * math.cos(a), 58 + 15 * math.sin(a), 6, BL) for a in range(6)) + C(166, 102, 13, 'none', RD, 3) + C(166, 102, 6, RD) + tx(140, 128, 'Segregation', 12.5, OR)), (2, C(226, 64, 38, 'none', BL, 3) + ''.join(C(220 + 15 * math.cos(a), 56 + 15 * math.sin(a), 6, BL) for a in range(6)) + C(242, 84, 12, 'none', RD, 2.5) + C(242, 84, 6, RD) + tx(228, 128, 'Integration', 12.5, PU)), (3, C(312, 64, 38, 'none', GR, 4) + ''.join(C(312 + 21 * math.cos(a), 64 + 21 * math.sin(a), 6, RD if a in (1, 4) else BL) for a in range(6)) + tx(312, 128, 'Inclusion ✓', 12.5, GR))], 146),
 cards('Learning difficulties', [('📖', 'Dyslexia', 'reading', 'Dyslexia: trouble in reading.'), ('✍️', 'Dysgraphia', 'writing', 'Dysgraphia: trouble in writing.'), ('🔢', 'Dyscalculia', 'numbers', 'Dyscalculia: trouble with numbers.'), ('🐝', 'ADHD', 'attention, sitting still', 'A D H D: trouble with attention.')]),
 quiz('In inclusive education, who must change?', ['the child', 'the school', 'the parents', 'nobody'], 1, 'The school changes to fit every child.'),
 remember('RPwD Act 2016: 21 disabilities', 'RTE 2009: age 6 to 14', 'IEP: a plan for one child', 'They are not lazy: they learn differently'), also=[CI_ + 'children-with-learning-difficulties-impairments-and-special-abilities'])

lesson(CL + 'language-acquisition-and-language-learning', 'Acquisition and Learning',
 versus('Mother tongue and school language', ('🏠', 'Acquisition'), ('🏫', 'Learning'), [('natural, at home', 'taught, in class', 'Acquisition is natural, at home. Learning is taught in class.'), ('no rules in mind', 'rules in mind', 'You do not think of rules in your mother tongue.'), ('like walking', 'like driving', 'One is like walking. The other is like learning to drive.')]),
 flow('Listen first, write last: LSRW', [('👂', 'Listening', 'input', 'First the child listens.'), ('🗣️', 'Speaking', 'output', 'Then it speaks.'), ('📖', 'Reading', 'input', 'Then it reads.'), ('✍️', 'Writing', 'output', 'And at last it writes.')]),
 quiz('Chomsky said that a child is born with a:', ['schema', 'language acquisition device', 'ZPD', 'reinforcement'], 1, 'He called it the L A D.'),
 remember('L-S-R-W is the natural order', 'Chomsky: LAD', 'Krashen: input just above level (i + 1)', 'Mother tongue helps learning'), also=[CL + 'listening-speaking-reading-and-writing-lsrw'])

# ------------------------------------------------ BANKING, MBA, CSAT, HINDI
lesson('banking-awareness-system-rbi/non-performing-assets-basel-norms-and-bank-regulation', 'NPA and Basel',
 timeline('A loan goes bad', [('Day 1', 'EMI not paid', 'overdue', 'One E M I is missed.'), ('30', 'SMA-1', 'warning', 'After 30 days it is a warning account.'), ('60', 'SMA-2', 'stronger warning', 'After 60, a stronger warning.'), ('90+', 'NPA', 'non-performing asset', 'After 90 days it becomes an N P A.')]),
 flow('Three pillars of Basel', [('🏛️', 'Capital', 'keep enough own money', 'One: keep enough of your own money.'), ('👮', 'Supervision', 'RBI checks', 'Two: the RBI checks.'), ('📢', 'Disclosure', 'tell the public', 'Three: tell the public.')], arrows=False),
 quiz('A loan becomes an NPA if payment is overdue for more than:', ['30 days', '60 days', '90 days', '180 days'], 2, 'More than 90 days.'),
 remember('NPA: 90 days', 'SARFAESI 2002: take the security', 'CAR: 9% in India', 'IBC 2016: insolvency'))

lesson('banking-awareness-system-rbi/payment-systems-and-digital-banking', 'NEFT, RTGS, IMPS, UPI',
 cards('Four ways to send money', [('📬', 'NEFT', 'in half-hour batches, 24 × 7', 'N E F T goes in half hour batches, day and night.'), ('🚀', 'RTGS', 'large sums, ₹2 lakh or more, at once', 'R T G S is for 2 lakh or more, at once.'), ('⚡', 'IMPS', 'at once, up to ₹5 lakh', 'I M P S is at once, usually up to 5 lakh.'), ('📱', 'UPI', 'phone, QR, PIN', 'U P I needs only a phone.')]),
 raw('What happens in UPI', ['You scan the code and put your P I N.', 'N P C I sends the message to both banks.', 'Your bank takes the money and the shop’s bank adds it. All in seconds.'],
  [(0, em(46, 60, '📱', 44) + tx(46, 104, 'you', 14)), (1, arr(74, 60, 138, 60, BL, 4) + R(142, 38, 76, 44, INK, 12) + tx(180, 60, 'NPCI', 17, WH) + arr(222, 60, 286, 60, BL, 4) + em(314, 60, '🏪', 44) + tx(314, 104, 'shop', 14)), (2, tx(110, 136, '🏦 −₹100', 16, RD) + tx(250, 136, '🏦 +₹100', 16, GR))], 156),
 quiz('Who runs UPI?', ['RBI', 'NPCI', 'SBI', 'SEBI'], 1, 'The National Payments Corporation of India.'),
 remember('RTGS: from ₹2 lakh', 'UPI, RuPay, IMPS: NPCI', 'IFSC: 11 characters', 'Never share the PIN or OTP'))

lesson('banking-awareness-system-rbi/indian-banking-history-and-structure', 'Banks in India',
 timeline('Story of our banks', [('1806', 'Bank of Calcutta', 'grew into SBI', 'The Bank of Calcutta came in 1806. It later became the State Bank.'), ('1935', 'RBI', '1 April', 'The R B I came in 1935.'), ('1969', '14 banks nationalised', '19 July', 'In 1969, 14 banks were nationalised.'), ('1980', '6 more', '', 'In 1980, 6 more.'), ('2020', 'Big merger', '10 PSBs into 4', 'In 2020, ten public banks became four.')]),
 tree('Banks in India', [('🏛️', 'Public sector', 'SBI, PNB, BoB', 'Public sector banks.'), ('🏢', 'Private', 'HDFC, ICICI, Axis', 'Private banks.'), ('🌾', 'Regional rural', 'for villages', 'Regional rural banks.'), ('🤏', 'Small finance, payments', 'small loans; no loans', 'Small finance banks give small loans. Payments banks cannot give loans.')], 'All are watched by the RBI.', e='🏦'),
 quiz('Which bank cannot give loans?', ['Small finance bank', 'Payments bank', 'RRB', 'Cooperative bank'], 1, 'A payments bank can only take small deposits and make payments.'),
 remember('Nationalised: 1969 (14), 1980 (6)', 'NABARD: 1982, farm credit', 'SBI: 1 July 1955'))

lesson('banking-awareness-inclusion-markets/insurance-and-pensions', 'Insurance',
 raw('Many put a little, one gets a lot', ['100 shop owners each put 1,000 in one pot.', 'One shop burns down.', 'The pot gives him 1 lakh. This is insurance: sharing the risk.'],
  [(0, ''.join(em(30 + i * 34, 36, '🏪', 24) for i in range(10)) + ''.join(arr(30 + i * 34, 54, 150 + i * 6.6, 90, GR, 2, 6) for i in range(10)) + em(180, 116, '🏺', 48)), (1, em(132, 36, '🔥', 30)), (2, arr(206, 116, 280, 116, OR, 5) + tx(318, 116, '₹1 lakh', 15, OR))], 156),
 cards('Principles', [('🤝', 'Utmost good faith', 'tell the truth', 'Utmost good faith: tell everything.'), ('🏠', 'Insurable interest', 'you must lose if it is lost', 'Insurable interest: you must lose if it is lost.'), ('⚖️', 'Indemnity', 'only the real loss', 'Indemnity: you get only the real loss, not a profit.'), ('🔎', 'Nearest cause', 'what truly caused it', 'Proximate cause: the real cause.')]),
 quiz('Indemnity does NOT apply to:', ['fire insurance', 'marine insurance', 'life insurance', 'motor insurance'], 2, 'A life has no market price.'),
 remember('IRDAI: Hyderabad', 'PMJJBY: life, PMSBY: accident', 'APY: pension 1,000 to 5,000'), also=[PG + 'insurance-principles'])

lesson('bank-reasoning-other-types/inequality-direct-and-coded', 'Inequality',
 raw('Follow the open mouths', ['A > B ≥ C = D > E. Read it as a chain.', 'Can we say A > D? All mouths open the same way, and one of them is strict. Yes.', 'If the mouths turn, like A > B < C, we can say nothing about A and C.'],
  [(0, ''.join(R(22 + i * 66, 30, 44, 40, BL, 9) + tx(44 + i * 66, 50, v, 19, WH) for i, v in enumerate('ABCDE')) + ''.join(tx(77 + i * 66, 50, v, 22, OR) for i, v in enumerate('>≥=>'))), (1, P('M44 74Q140 120 242 74', GR, 3.5) + tx(142, 116, 'A > D ✓', 17, GR)), (2, tx(180, 160, 'A  >  B  <  C   → A ? C', 18, RD))], 182),
 board('Either–or', ('A ≥ B = C. Conclusions: I. A > C  II. A = C', 'A is greater or equal to B, and B equals C. Conclusion one: A is greater than C. Two: A equals C.'), [('Known: A ≥ C', 'We know A is greater or equal to C.'), ('I alone ✗, II alone ✗', 'Neither is sure alone.'), ('Either I or II ✓', 'But one of them must be true: either or.')]),
 quiz('P > Q = R ≥ S. Which is sure?', ['P = S', 'P > S', 'S > Q', 'R > P'], 1, 'All signs go one way and one is strict.'),
 remember('Same way: join', 'Opposite way: nothing', '≥ gives “either–or”'))

lesson('mba-entrance-verbal-reasoning-decision-making/xat-decision-making', 'Decision Making',
 flow('A calm way to choose', [('👥', 'Who is affected?', 'staff, customers, company', 'First, who is affected?'), ('📋', 'What are the facts?', 'only what is written', 'Second, what are the facts? Only what is written.'), ('⚖️', 'Is it fair and legal?', 'cut the rest', 'Third, is it fair and legal? Cut the rest.'), ('🎯', 'Does it solve the cause?', 'not only the sign', 'Fourth, does it solve the cause, not only the sign?')]),
 versus('Options to reject and like', ('❌', 'Reject'), ('✅', 'Like'), [('hides the problem', 'faces it, talks first', 'Reject options that hide the problem. Like those that face it.'), ('extreme: fire everyone', 'balanced, step by step', 'Reject extreme ones. Like balanced ones.'), ('helps one, hurts many', 'helps in the long run', 'Reject what helps one and hurts many.')], ca=RD, cb=GR),
 quiz('An employee makes a first small mistake. The best step is to:', ['dismiss him', 'ignore it', 'talk, find the cause and guide', 'cut his salary'], 2, 'Balanced, fair, and it solves the cause.'),
 remember('People, facts, fairness, cause', 'Avoid extremes', 'Do not add your own facts'), also=['upsc-csat-paper-2/decision-making-and-problem-solving', 'reasoning/decision-making'])

lesson('general-hindi/sandhi', 'संधि',
 raw('दो अक्षर मिले, नया बना', ['विद्या और आलय मिले। आ और आ मिलकर आ बने। विद्यालय।', 'सूर्य और उदय। अ और उ मिलकर ओ। सूर्योदय।', 'इति और आदि। इ और आ मिलकर या। इत्यादि।'],
  [(0, tx(180, 36, 'विद्या + आलय = विद्यालय', 20, BL)), (1, tx(180, 84, 'सूर्य + उदय = सूर्योदय', 20, OR)), (2, tx(180, 132, 'इति + आदि = इत्यादि', 20, GR))], 160),
 cards('तीन प्रकार', [('🔤', 'स्वर संधि', 'स्वर + स्वर', 'स्वर संधि: स्वर और स्वर का मेल।'), ('🔠', 'व्यंजन संधि', 'जगत् + नाथ = जगन्नाथ', 'व्यंजन संधि: जगत् और नाथ से जगन्नाथ।'), ('〰️', 'विसर्ग संधि', 'मनः + बल = मनोबल', 'विसर्ग संधि: मनः और बल से मनोबल।')], cols=3),
 flow('स्वर संधि के पाँच भेद', [('1️⃣', 'दीर्घ', 'विद्या + अर्थी = विद्यार्थी', 'दीर्घ: विद्यार्थी।'), ('2️⃣', 'गुण', 'महा + इंद्र = महेंद्र', 'गुण: महेंद्र।'), ('3️⃣', 'वृद्धि', 'एक + एक = एकैक', 'वृद्धि: एकैक।'), ('4️⃣', 'यण', 'अति + अधिक = अत्यधिक', 'यण: अत्यधिक।'), ('5️⃣', 'अयादि', 'ने + अन = नयन', 'अयादि: नयन।')], arrows=False),
 quiz('“महोत्सव” में कौन-सी संधि है?', ['दीर्घ', 'गुण', 'यण', 'वृद्धि'], 1, 'महा + उत्सव: आ + उ = ओ, यह गुण संधि है।'),
 remember('दीर्घ: आ, ई, ऊ', 'गुण: ए, ओ, अर्', 'यण: य, व, र'))

lesson('general-hindi/samas', 'समास',
 cards('कौन-सा पद प्रधान?', [('1️⃣', 'अव्ययीभाव', 'पहला पद प्रधान: यथाशक्ति', 'अव्ययीभाव: पहला पद प्रधान। यथाशक्ति।'), ('2️⃣', 'तत्पुरुष', 'दूसरा प्रधान: राजपुत्र', 'तत्पुरुष: दूसरा पद प्रधान। राजपुत्र।'), ('👫', 'द्वंद्व', 'दोनों प्रधान: माता-पिता', 'द्वंद्व: दोनों प्रधान। माता-पिता।'), ('🎭', 'बहुव्रीहि', 'कोई तीसरा: दशानन (रावण)', 'बहुव्रीहि: तीसरा अर्थ। दशानन, यानी रावण।'), ('🌸', 'कर्मधारय', 'विशेषण: नीलकमल', 'कर्मधारय: विशेषण। नीलकमल।'), ('🔢', 'द्विगु', 'संख्या: त्रिभुवन', 'द्विगु: संख्या। त्रिभुवन।')], cols=3),
 flow('पहचान का तरीका', [('✂️', 'विग्रह करो', 'राजपुत्र = राजा का पुत्र', 'पहले विग्रह करो। राजा का पुत्र।'), ('🔎', '“का, के लिए, से” आया?', 'तत्पुरुष', 'का, के लिए, से आए, तो तत्पुरुष।'), ('➕', '“और” आया?', 'द्वंद्व', 'और आए, तो द्वंद्व।'), ('🔢', 'संख्या है?', 'द्विगु', 'संख्या हो, तो द्विगु।')]),
 quiz('“चौराहा” में कौन-सा समास है?', ['द्वंद्व', 'द्विगु', 'बहुव्रीहि', 'तत्पुरुष'], 1, 'चार राहों का समूह: पहला पद संख्या है।'),
 remember('और → द्वंद्व', 'संख्या → द्विगु', 'तीसरा अर्थ → बहुव्रीहि'))

lesson('hindi-ras-chhand-alankar-sahitya/alankar-shabdalankar-arthalankar', 'अलंकार',
 cards('चार अलंकार, चार चित्र', [('🔁', 'अनुप्रास', 'एक वर्ण बार-बार', 'अनुप्रास: एक ही वर्ण बार-बार।'), ('👯', 'यमक', 'शब्द दो बार, अर्थ अलग', 'यमक: एक शब्द दो बार, अर्थ अलग।'), ('🟰', 'उपमा', 'सा, सी, सम, जैसा', 'उपमा: सा, सी, जैसा।'), ('🎭', 'रूपक', 'चरण ही कमल हैं', 'रूपक: एक को दूसरा ही मान लेना।')]),
 versus('उपमा या रूपक?', ('🟰', 'उपमा'), ('🎭', 'रूपक'), [('चाँद-सा मुख', 'मुख-चंद्र', 'चाँद सा मुख, यह उपमा है। मुख चंद्र, यह रूपक है।'), ('“सा” है: तुलना', '“सा” नहीं: एक ही मान लिया', 'सा हो तो तुलना। न हो तो एक ही मान लिया।')]),
 quiz('“चरण-कमल” में कौन-सा अलंकार है?', ['उपमा', 'रूपक', 'यमक', 'अनुप्रास'], 1, 'चरण को ही कमल मान लिया गया है।'),
 remember('सा, सम, जैसा → उपमा', 'मनु, जनु, मानो → उत्प्रेक्षा', 'शब्द दो बार, अर्थ अलग → यमक'))

lesson('hindi-ras-chhand-alankar-sahitya/ras-nau-ras-aur-sthayi-bhav', 'रस',
 cards('नौ रस, नौ चेहरे', [('😍', 'शृंगार', 'रति', 'शृंगार: रति।'), ('😂', 'हास्य', 'हास', 'हास्य: हास।'), ('😢', 'करुण', 'शोक', 'करुण: शोक।'), ('😡', 'रौद्र', 'क्रोध', 'रौद्र: क्रोध।'), ('💪', 'वीर', 'उत्साह', 'वीर: उत्साह।'), ('😱', 'भयानक', 'भय', 'भयानक: भय।'), ('🤢', 'वीभत्स', 'जुगुप्सा', 'वीभत्स: जुगुप्सा, यानी घृणा।'), ('😲', 'अद्भुत', 'विस्मय', 'अद्भुत: विस्मय।'), ('😌', 'शांत', 'निर्वेद', 'शांत: निर्वेद।')], cols=3),
 quiz('वीर रस का स्थायी भाव है:', ['क्रोध', 'उत्साह', 'भय', 'शोक'], 1, 'उत्साह। क्रोध रौद्र रस का है।'),
 remember('रसों का राजा: शृंगार', 'वीर: उत्साह, रौद्र: क्रोध', 'भरत मुनि: नाट्यशास्त्र'))
