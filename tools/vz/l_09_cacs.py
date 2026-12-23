from kit import *
I1, I2, I3, I3B, I4, I5, I6A, I6B = ('ca-intermediate-p1/', 'ca-intermediate-p2/', 'ca-intermediate-p3a/', 'ca-intermediate-p3b/', 'ca-intermediate-p4/', 'ca-intermediate-p5/', 'ca-intermediate-p6a/', 'ca-intermediate-p6b/')
S1, S2, S3, S4, S5, S6, S7 = (f'cs-executive-p{i}/' for i in range(1, 8))

# ------------------------------------------------ FINANCE
lesson(I6A + 'cost-of-capital-and-weighted-average-cost-of-capital', 'Cost of Capital (WACC)',
 raw('Money is not free', ['A company takes money from two places: owners and lenders.', 'Lenders want 10%. But interest saves tax, so it really costs 7%.', 'Owners take more risk, so they want 15%.', 'With half from each, the average cost is 11%. Every project must earn more than this.'],
  [(0, R(20, 20, 140, 56, BL, 10) + tx(90, 48, '👤 Owners 50%', 15, WH) + R(200, 20, 140, 56, OR, 10) + tx(270, 48, '🏦 Lenders 50%', 15, WH)), (1, tx(270, 98, '10% − tax 30% = 7%', 14, OR)), (2, tx(90, 98, 'want 15%', 14, BL)), (3, arr(90, 114, 150, 142, BL, 3) + arr(270, 114, 210, 142, OR, 3) + R(100, 146, 160, 44, INK, 12) + tx(180, 168, 'WACC = 11%', 18, WH))], 206),
 formula('Three costs', 'WACC = Σ weight × cost', [('Debt', 'interest × (1 − tax)', 'Debt: interest after tax.'), ('Equity', 'D₁ / P₀ + g', 'Equity: next dividend by price, plus growth.'), ('Retained', 'like equity, no issue cost', 'Retained profit costs like equity, without the cost of issue.')], 'Multiply each cost by its weight and add.'),
 board('Try it', ('Dividend next year ₹6, price ₹100, growth 8%. Cost of equity?', 'The dividend next year is 6 rupees, the price 100, and growth 8%.'), [('6 / 100 = 6%', '6 by 100 is 6%.'), ('6% + 8%', 'Add growth of 8%.'), ('= 14%', 'The cost of equity is 14%.')]),
 quiz('Why is debt usually cheaper than equity?', ['No repayment', 'Interest saves tax, and risk is lower', 'Owners fix it', 'It has no cost'], 1, 'Lenders are paid first, and interest is deducted before tax.'),
 remember('Debt cost: after tax', 'Equity: D₁/P₀ + g', 'WACC = the least a project must earn'), also=[S4 + 'cost-of-capital-leverage-and-capital-structure'])

lesson(I6A + 'capital-structure-theories-and-leverage', 'Leverage',
 raw('A small push, a big lift', ['A lever lifts a heavy stone with a small push.', 'Fixed costs are the same. Sales move a little, and profit moves a lot.', 'It works both ways. If sales fall a little, profit falls a lot.'],
  [(0, P('M30 150L330 70', BR, 8) + poly([(120, 126), (96, 170), (144, 170)], MU, MU, 1) + em(312, 56, '🪨', 40) + arr(40, 100, 40, 138, GR, 5)), (1, tx(74, 84, 'sales +10%', 14, GR) + tx(262, 118, 'profit +25%', 17, BL)), (2, tx(230, 160, 'and −10% → −25%', 15, RD))], 186),
 flow('From sales to EPS', [('🛒', 'Sales', 'minus variable cost', 'Start with sales, minus variable cost.'), ('📦', 'Contribution', 'minus fixed cost', 'That is contribution. Take away fixed cost.'), ('🏭', 'EBIT', 'minus interest', 'That is E B I T. Take away interest.'), ('💼', 'EBT', 'what is left before tax', 'That is E B T, the profit before tax.')]),
 formula('Three leverages', 'Combined = Operating × Financial', [('Operating', 'contribution ÷ EBIT', 'Operating leverage is contribution by E B I T.'), ('Financial', 'EBIT ÷ EBT', 'Financial leverage is E B I T by E B T.'), ('Combined', 'contribution ÷ EBT', 'Combined leverage is contribution by E B T.')], 'Multiply the two.'),
 board('Work it out', ('Contribution ₹50, fixed cost ₹30, interest ₹10', 'Contribution is 50, fixed cost 30, interest 10.'), [('EBIT = 20, EBT = 10', 'E B I T is 20, and E B T is 10.'), ('OL = 2.5, FL = 2', 'Operating leverage 2.5, financial leverage 2.'), ('Combined = 5', 'Combined, 5. If sales rise 1%, E P S rises 5%.')]),
 quiz('Financial leverage comes from:', ['rent', 'interest', 'wages', 'raw material'], 1, 'From the fixed cost of borrowed money.'),
 remember('Operating: fixed costs', 'Financial: fixed interest', 'Without tax, MM: value does not depend on debt'))

lesson(I6A + 'dividend-decisions-walter-gordon-and-modigliani-miller-models', 'Dividend Decisions',
 raw('Eat the mango or plant the seed?', ['The company made a profit. It can give it to the owners now.', 'Or it can keep it and grow.', 'Who earns more on that money, the company or you? That decides.'],
  [(0, em(64, 66, '🥭', 50) + tx(64, 116, 'dividend now', 14, OR)), (1, em(296, 66, '🌱', 50) + tx(296, 116, 'keep and grow', 14, GR)), (2, tx(180, 66, 'r  or  K ?', 22, INK) + tx(180, 146, 'r = company earns   K = you expect', 14, MU))], 166),
 versus('Walter’s rule', ('🌱', 'r > K'), ('🥭', 'r < K'), [('company earns more', 'you can earn more', 'If r is more than K, the company earns more. If less, you can earn more outside.'), ('pay 0%', 'pay 100%', 'So the best payout is zero in the first, and 100% in the second.')], ca=GR, cb=OR),
 cards('Three views', [('🧮', 'Walter', 'r against K', 'Walter: compare r and K.'), ('🐦', 'Gordon', 'a bird in the hand', 'Gordon: people like money today. A bird in the hand.'), ('⚖️', 'MM', 'does not matter, in a perfect market', 'Modigliani and Miller: dividend does not matter in a perfect market.')], cols=3),
 quiz('In Walter’s model, if r = K, the best payout is:', ['0%', '50%', '100%', 'any: price is the same'], 3, 'Dividend makes no difference then.'),
 remember('Growth firm (r > K): keep profit', 'Declining firm (r < K): pay all', 'Gordon: P = D₁ / (K − g)'), also=[S4 + 'dividend-policy-and-valuation-models'])

lesson(S4 + 'cash-flow-statement-and-financial-forecasting', 'Cash Flow Statement',
 raw('Profit is not cash', ['You sold goods for 100, but the buyer will pay later.', 'Your books show a profit of 40. Your pocket is empty.', 'The cash flow statement follows only the cash.'],
  [(0, em(60, 60, '🛍️', 44) + arr(92, 60, 158, 60, BL, 4) + em(196, 60, '🧑', 44) + tx(196, 104, '“I will pay later”', 13, MU)), (1, tx(60, 136, 'profit ₹40', 17, GR) + tx(290, 136, 'cash ₹0', 17, RD) + em(296, 60, '👛', 44)), (2, tx(180, 170, 'cash in − cash out', 17, INK))], 190),
 cards('Three taps', [('🏪', 'Operating', 'sales, wages, tax', 'Operating: sales, wages and tax.'), ('🏭', 'Investing', 'buy or sell machines, land', 'Investing: buying and selling machines or land.'), ('🏦', 'Financing', 'shares, loans, dividend paid', 'Financing: shares, loans and dividend paid.')], cols=3),
 board('Indirect method', ('Profit ₹50, depreciation ₹10, debtors up ₹15', 'Profit is 50, depreciation 10, and debtors went up by 15.'), [('50 + 10 = 60', 'Add depreciation. No cash went out for it.'), ('60 − 15', 'Take away 15: customers have not paid it yet.'), ('Operating cash = ₹45', 'Cash from operations is 45.')]),
 quiz('Buying a machine for cash is:', ['operating', 'investing', 'financing', 'not shown'], 1, 'It is an investing outflow.'),
 remember('Add back depreciation', 'Debtors up → cash down', 'Creditors up → cash up', 'AS 3'))

# ------------------------------------------------ COSTING
lesson(I4 + 'cost-concepts-classification-and-the-cost-sheet', 'The Cost Sheet',
 layers('A cost grows floor by floor', [*reversed([('Prime cost', 'material + labour + direct expenses', 'First, prime cost: direct material, direct labour and direct expenses.'), ('Works cost', '+ factory overheads', 'Add factory overheads: works cost.'), ('Cost of production', '+ office overheads for production', 'Add administration for production: cost of production.'), ('Cost of sales', '+ selling and delivery', 'Add selling and delivery: cost of sales.'), ('Sales', '+ profit', 'Add profit: sales.')])], up=True),
 cards('Three kinds of cost', [('🏠', 'Fixed', 'rent: same at any output', 'Fixed cost, like rent, is the same at any output.'), ('🧵', 'Variable', 'cloth: grows with output', 'Variable cost, like cloth, grows with output.'), ('📞', 'Semi-variable', 'phone bill: part fixed', 'A phone bill is part fixed and part growing.')], cols=3),
 board('Quick sheet', ('Material 40, labour 30, factory 20, office 5, selling 5, profit 25', 'Material 40, labour 30, factory cost 20, office 5, selling 5, and profit 25.'), [('Prime = 70, Works = 90', 'Prime cost 70. Works cost 90.'), ('Production = 95, Sales cost = 100', 'Cost of production 95. Cost of sales 100.'), ('Price = ₹125', 'The price is 125.')]),
 quiz('Prime cost does NOT include:', ['direct material', 'direct wages', 'factory rent', 'direct expenses'], 2, 'Factory rent is an overhead.'),
 remember('Prime → Works → Production → Sales', 'Sunk cost: gone, ignore it', 'Opportunity cost: what you gave up'), also=[I4 + 'unit-batch-and-job-costing'])

lesson(I4 + 'overheads-allocation-apportionment-and-absorption', 'Overheads',
 flow('Rent for a full factory', [('📍', 'Allocation', 'whole cost to one department', 'If a cost belongs to one department, give it whole. This is allocation.'), ('🍰', 'Apportionment', 'share it fairly: rent by area', 'If many use it, share it fairly. Rent goes by floor area.'), ('🔁', 'Reapportionment', 'canteen → machine, assembly', 'Then send the cost of service departments to production departments.'), ('📦', 'Absorption', 'into each product', 'At last, load it on each product.')]),
 cards('A fair way to share', [('🏠', 'Rent', 'floor area', 'Rent: by floor area.'), ('💡', 'Lighting', 'light points', 'Lighting: by light points.'), ('🍛', 'Canteen', 'number of workers', 'Canteen: by number of workers.'), ('⚙️', 'Depreciation', 'machine value', 'Depreciation: by the value of machines.')]),
 board('Over or under?', ('Rate ₹20 an hour, 1,000 hours worked, actual overhead ₹22,000', 'The rate is 20 an hour. 1,000 hours were worked. The actual overhead was 22,000.'), [('Absorbed = 20 × 1,000 = 20,000', 'Absorbed: 20,000.'), ('Actual = 22,000', 'Actual: 22,000.'), ('Under-absorbed ₹2,000', 'Under absorbed by 2,000.')]),
 quiz('The best base to share canteen cost is:', ['area', 'number of employees', 'machine hours', 'sales'], 1, 'More workers, more meals.'),
 remember('Allocate: whole', 'Apportion: share', 'Absorb: load on the product'), also=[I4 + 'activity-based-costing'])

lesson(I4 + 'standard-costing-and-variance-analysis', 'Variance Analysis',
 raw('Plan and reality', ['You plan a cake: 10 kilo flour at 40 rupees. The plan is 400.', 'You really used 11 kilo at 38 rupees. You spent 418.', 'So you spent 18 more. Why? The price was lower, but you used more.'],
  [(0, R(20, 16, 150, 66, BL, 10) + tx(95, 38, 'Plan', 15, WH) + tx(95, 62, '10 kg × ₹40 = 400', 14, WH)), (1, R(190, 16, 150, 66, OR, 10) + tx(265, 38, 'Real', 15, WH) + tx(265, 62, '11 kg × ₹38 = 418', 14, WH)), (2, tx(180, 112, '₹18 more', 21, RD) + tx(180, 142, 'price: saved   |   use: wasted', 15, INK))], 162),
 formula('Material variances', 'Cost variance = Price + Usage', [('Price', '(SP − AP) × AQ', 'Price variance: standard minus actual price, times actual quantity.'), ('Usage', '(SQ − AQ) × SP', 'Usage variance: standard minus actual quantity, times standard price.')], 'Cost variance is price variance plus usage variance.'),
 board('Our cake', ('SQ 10, SP 40, AQ 11, AP 38', 'Standard 10 at 40. Actual 11 at 38.'), [('Price: (40 − 38) × 11 = 22 F', 'Price variance: 22, favourable.'), ('Usage: (10 − 11) × 40 = 40 A', 'Usage variance: 40, adverse.'), ('Total = 18 A', 'Together, 18 adverse. It matches.')]),
 quiz('Actual price is less than standard price. The price variance is:', ['adverse', 'favourable', 'zero', 'fixed'], 1, 'You paid less, so it is good.'),
 remember('F = good for profit, A = bad', 'Labour: rate and efficiency', 'Price × actual qty, usage × standard price'))

lesson(I4 + 'budgets-and-budgetary-control', 'Budgets',
 flow('Budgets in order', [('🛒', 'Sales budget', 'how much can we sell?', 'Start with the sales budget.'), ('🏭', 'Production budget', 'sales + closing − opening stock', 'Production is sales, plus closing stock, minus opening stock.'), ('📦', 'Material and labour', 'what we need', 'Then material and labour.'), ('💰', 'Cash budget', 'when does money come and go?', 'Then the cash budget.'), ('👑', 'Master budget', 'the whole plan', 'All of them make the master budget.')]),
 versus('Fixed or flexible?', ('🧊', 'Fixed'), ('🎈', 'Flexible'), [('one level of output', 'many levels', 'A fixed budget is for one level. A flexible budget is for many.'), ('unfair if output changes', 'fair comparison', 'If output changes, only the flexible budget compares fairly.')]),
 board('Flex it', ('At 100 units: fixed ₹500, variable ₹1,000. Budget for 120?', 'For 100 units, fixed cost is 500 and variable 1,000. Make a budget for 120 units.'), [('Fixed stays 500', 'Fixed cost stays 500.'), ('Variable = 10 × 120 = 1,200', 'Variable is 10 a unit: 1,200.'), ('= ₹1,700', 'The budget is 1,700.')]),
 quiz('Zero-based budgeting starts from:', ['last year’s budget', 'zero, every item must be justified', 'sales only', 'the master budget'], 1, 'Nothing is carried on just because it was there last year.'),
 remember('Key factor comes first, often sales', 'Zero-based: justify everything', 'Flexible: only variable cost moves'))

lesson(I4 + 'process-costing-joint-products-and-by-products', 'Process Costing',
 raw('From cane to sugar', ['The product goes through one process after another.', 'The output of the first is the input of the second.', 'Some weight is always lost. This is normal loss, and good units bear it.'],
  [(0, em(34, 56, '🎋', 34) + arr(56, 56, 84, 56, INK, 3) + R(88, 34, 82, 44, BL, 8) + tx(129, 56, 'Process 1', 14, WH)), (1, arr(172, 56, 202, 56, INK, 3) + R(206, 34, 82, 44, GR, 8) + tx(247, 56, 'Process 2', 14, WH) + arr(290, 56, 316, 56, INK, 3) + em(338, 56, '🍚', 32)), (2, arr(129, 80, 129, 112, RD, 3) + tx(129, 128, 'normal loss', 14, RD) + arr(247, 80, 247, 112, RD, 3) + tx(247, 128, 'normal loss', 14, RD))], 150),
 versus('Two kinds of loss', ('🌫️', 'Normal'), ('💥', 'Abnormal'), [('expected', 'by accident or carelessness', 'Normal loss is expected. Abnormal loss is by accident.'), ('good units bear it', 'goes to profit and loss', 'Good units bear normal loss. Abnormal loss goes to profit and loss.')], ca=BL, cb=RD),
 board('Equivalent units', ('200 units are 50% complete', '200 units are only half complete.'), [('200 × 50%', '200 times 50%.'), ('= 100 full units', 'It equals 100 full units.')]),
 versus('Joint product or by-product?', ('👯', 'Joint products'), ('🥥', 'By-product'), [('all are important', 'small extra', 'Joint products are all important. A by-product is a small extra.'), ('petrol, diesel', 'molasses from sugar', 'Petrol and diesel. Molasses from sugar.')]),
 quiz('Abnormal loss is charged to:', ['good units', 'costing profit and loss account', 'next process', 'no one'], 1, 'It must not raise the cost of good units.'),
 remember('Normal loss: only scrap value is credited', 'Equivalent units: units × % done', 'Joint cost: shared at the split-off point'))

lesson(I4 + 'employee-cost-incentive-schemes-and-labour-turnover', 'Halsey and Rowan Plans',
 raw('Finish early, share the gain', ['A job is allowed 10 hours. The worker finishes in 8.', 'Two hours are saved. The worker should get a part of the gain.'],
  [(0, R(20, 30, 320, 34, mix(MU, .7), 6) + R(20, 30, 256, 34, BL, 6) + tx(148, 47, 'worked 8 h', 15, WH)), (1, R(276, 30, 64, 34, GR, 6) + tx(308, 47, '2 h', 15, WH) + tx(290, 86, 'time saved', 14, GR))], 106),
 formula('Two plans', 'Pay = time taken × rate + bonus', [('Halsey', '50% × time saved × rate', 'Halsey: half of the time saved, times the rate.'), ('Rowan', '(saved ÷ allowed) × taken × rate', 'Rowan: time saved by time allowed, times time taken, times the rate.')], 'Both pay for the hours worked, plus a bonus.'),
 board('Compare', ('Allowed 10 h, taken 8 h, ₹50 an hour', 'Allowed 10 hours, taken 8, at 50 an hour.'), [('Basic = 8 × 50 = 400', 'Basic pay is 400.'), ('Halsey bonus = ½ × 2 × 50 = 50', 'The Halsey bonus is 50.'), ('Rowan bonus = 2/10 × 400 = 80', 'The Rowan bonus is 80.')]),
 cards('Labour turnover', [('🚪', 'Separation', 'people who left', 'Separation counts people who left.'), ('🪑', 'Replacement', 'people taken in their place', 'Replacement counts people taken in their place.'), ('🌊', 'Flux', 'both together', 'Flux counts both.')], cols=3),
 quiz('When do Halsey (50%) and Rowan give the same bonus?', ['Never', 'When half the time is saved', 'When no time is taken', 'Always'], 1, 'At 50% time saved the two are equal.'),
 remember('Less than half saved: Rowan pays more', 'Idle time: normal → cost, abnormal → P&L', 'Turnover = ÷ average workers × 100'))

# ------------------------------------------------ AUDIT
lesson(I5 + 'nature-objective-and-scope-of-audit', 'What an Auditor Does',
 raw('A second pair of eyes', ['The company makes its accounts.', 'The auditor checks them. He is free from the company.', 'Then the owners can trust them.'],
  [(0, em(58, 56, '🏢', 44) + tx(58, 98, 'makes accounts', 13, BL)), (1, arr(90, 56, 144, 56, INK, 3) + em(180, 56, '🕵️', 46) + tx(180, 98, 'checks', 13, OR)), (2, arr(214, 56, 268, 56, INK, 3) + em(302, 56, '👥', 44) + tx(302, 98, 'can trust', 13, GR) + tx(180, 136, '“true and fair view”', 18, INK))], 156),
 versus('Reasonable, not absolute', ('✅', 'He gives'), ('🚫', 'He does not'), [('reasonable assurance', 'a 100% guarantee', 'He gives reasonable assurance, not a full guarantee.'), ('an opinion', 'advice to buy shares', 'He gives an opinion, not advice to buy shares.'), ('checks samples', 'check every bill', 'He checks samples, not every bill.')], ca=GR, cb=RD),
 flow('The road of an audit', [('🤝', 'Accept', 'engagement letter, SA 210', 'Accept the work, with an engagement letter.'), ('🗺️', 'Plan', 'strategy first, SA 300', 'Plan it: first the strategy, then the details.'), ('🔎', 'Collect evidence', 'SA 500', 'Collect evidence.'), ('📁', 'Write it down', 'working papers, SA 230', 'Write it in working papers.'), ('📢', 'Report', 'SA 700', 'Give the report.')]),
 quiz('Who prepares the financial statements of a company?', ['The auditor', 'The management', 'The bank', 'The Registrar'], 1, 'Management prepares, the auditor gives an opinion.'),
 remember('Management prepares, auditor opines', 'Reasonable, not absolute assurance', 'Professional scepticism: a questioning mind'), also=[I5 + 'audit-strategy-audit-planning-and-audit-programme', I5 + 'audit-documentation-under-sa-230', I5 + 'code-of-ethics-independence-and-terms-of-audit-engagements'])

lesson(I5 + 'risk-assessment-and-internal-control', 'Audit Risk',
 raw('Three nets for a mistake', ['A mistake can enter the books. How likely? This is inherent risk.', 'The company’s own checks may miss it. This is control risk.', 'The auditor may miss it too. This is detection risk.', 'Only if all three fail, a wrong opinion goes out.'],
  [(0, em(34, 50, '🐛', 32) + arr(54, 50, 84, 50, RD, 3) + R(88, 20, 14, 62, BL, 3) + tx(95, 102, 'Inherent', 13, BL)), (1, arr(106, 50, 158, 50, RD, 3) + R(162, 20, 14, 62, OR, 3) + tx(169, 102, 'Control', 13, OR)), (2, arr(180, 50, 232, 50, RD, 3) + R(236, 20, 14, 62, GR, 3) + tx(243, 102, 'Detection', 13, GR)), (3, arr(254, 50, 296, 50, RD, 3) + em(322, 50, '📢', 32) + tx(320, 86, 'wrong', 13, RD))], 122),
 formula('The formula', 'AR = IR × CR × DR', [('IR', 'the nature of the business', 'Inherent risk comes from the nature of the business.'), ('CR', 'weak internal control', 'Control risk comes from weak internal control.'), ('DR', 'only the auditor can change it', 'Only detection risk is in the auditor’s hands.')], 'Audit risk is the product of the three.'),
 cards('Good internal control', [('👥', 'Divide the work', 'cashier ≠ record keeper', 'Divide work. The cashier must not keep the records.'), ('✍️', 'Approval', 'by the right person', 'The right person approves.'), ('🔒', 'Lock', 'cash, stock, computers', 'Lock cash, stock and computers.'), ('🔁', 'Check', 'compare books and bank', 'Compare the books and the bank often.')]),
 quiz('If inherent and control risk are high, the auditor must:', ['check less', 'check more, to keep detection risk low', 'resign', 'ignore it'], 1, 'More testing brings detection risk down.'),
 remember('IR and CR belong to the company', 'DR belongs to the auditor', 'SA 315: understand, SA 330: respond'))

lesson(I5 + 'audit-evidence-sampling-analytical-procedures-and-confirmations', 'Audit Evidence',
 pyramid('Which proof is stronger?', [('Seen by the auditor', 'he counts', 'Strongest: what the auditor sees himself.'), ('From outside', 'a letter from the bank', 'Next: a letter from outside, like the bank.'), ('From inside, on paper', 'company bills', 'Then: papers of the company.'), ('Spoken words', '“trust me, sir”', 'Weakest: spoken words.')]),
 cards('Ways to collect', [('👀', 'Inspect', 'see papers and assets', 'Inspect papers and assets.'), ('🧍', 'Observe', 'watch the work', 'Observe the work being done.'), ('✉️', 'Confirm', 'ask outsiders in writing', 'Confirm: ask outsiders in writing.'), ('🧮', 'Recalculate', 'do the sum again', 'Recalculate: do the sum again.')]),
 raw('Taste one spoon', ['You do not eat the whole pot to check the salt. One spoon is enough, if you stir well.', 'So the auditor tests a sample. Each item should have a chance to be picked.'],
  [(0, em(80, 60, '🍲', 56) + arr(120, 60, 200, 60, OR, 4) + em(240, 60, '🥄', 44)), (1, tx(180, 122, 'stir well = a fair sample', 17, GR))], 146),
 quiz('Which evidence is most reliable?', ['Oral reply of the manager', 'Bank’s written confirmation sent to the auditor', 'Photocopy from the company', 'Guess from last year'], 1, 'It is written, and from outside.'),
 remember('Enough (quantity) + right (quality)', 'Outside > inside, written > oral', 'SA 500, 505, 520, 530'), also=[I5 + 'audit-of-items-of-financial-statements'])

# ------------------------------------------------ TAX
lesson(I3 + 'income-from-house-property-annual-value-and-deductions', 'Income from House Property',
 flow('Rent to income', [('🏠', 'Gross annual value', 'higher of expected and actual rent', 'Start with the gross annual value, usually the higher of expected and actual rent.'), ('🏛️', 'minus municipal tax', 'only if paid by the owner', 'Take away municipal tax paid by the owner.'), ('🧾', '= Net annual value', '', 'This is the net annual value.'), ('🔧', 'minus 30%', 'for repairs, no bills needed', 'Take away 30% for repairs. No bills are needed.'), ('🏦', 'minus loan interest', 'on the home loan', 'Take away the interest on the loan.')]),
 board('Work it out', ('Rent ₹3,00,000, tax paid ₹20,000, interest ₹90,000', 'The rent is 3 lakh, municipal tax 20,000, and interest 90,000.'), [('NAV = 3,00,000 − 20,000 = 2,80,000', 'The net annual value is 2 lakh 80 thousand.'), ('30% = 84,000', '30% of it is 84,000.'), ('2,80,000 − 84,000 − 90,000', 'Take away both.'), ('= ₹1,06,000', 'The income is 1 lakh 6 thousand.')]),
 quiz('The 30% deduction is on:', ['gross rent', 'net annual value', 'loan', 'municipal tax'], 1, 'It is 30% of the net annual value.'),
 remember('Owner, not tenant, is taxed here', 'Actual repairs do not matter', 'Municipal tax: only if paid'), also=[S7 + 'income-from-house-property'])

lesson(I3 + 'residential-status-and-scope-of-total-income', 'Residential Status',
 raw('Count the days', ['A year has 365 days. How many were you in India?', '182 days or more: you are a resident.', 'Or 60 days this year and 365 days in the last four years. Then also resident, with some exceptions.'],
  [(0, R(20, 40, 320, 34, mix(MU, .7), 6) + tx(180, 24, '365 days', 13, MU)), (1, R(20, 40, 160, 34, GR, 6) + tx(100, 57, '182 days ✓', 15, WH)), (2, R(20, 96, 53, 30, OR, 6) + tx(46, 111, '60', 14, WH) + tx(180, 111, '+ 365 days in the last 4 years', 14, OR) + tx(46, 85, 'or', 13, MU))], 140),
 cards('Three kinds of people', [('🇮🇳', 'Resident', 'ordinarily resident', 'Resident and ordinarily resident.'), ('🧳', 'Not ordinarily', 'just came back', 'Resident but not ordinarily resident: for example, someone who just came back.'), ('✈️', 'Non-resident', 'lives abroad', 'Non-resident: lives abroad.')], cols=3),
 versus('Which income is taxed in India?', ('🇮🇳', 'Resident'), ('✈️', 'Non-resident'), [('income of the whole world', 'only income from India', 'An ordinary resident pays on income of the whole world. A non-resident, only on income from India.'), ('rent in Dubai: taxed', 'rent in Dubai: not taxed', 'Rent from Dubai: taxed for a resident, not for a non-resident.')]),
 quiz('The basic test to be a resident is a stay of:', ['90 days', '120 days', '182 days', '240 days'], 2, '182 days or more in the year.'),
 remember('182 days, or 60 + 365', 'Status is checked every year', 'Citizenship is not the test'))

lesson(I3 + 'set-off-and-carry-forward-of-losses', 'Set-off of Losses',
 raw('Loss here, profit there', ['Shop one lost 2 lakh. Shop two earned 5 lakh.', 'You may take the loss from the profit. Tax is only on 3 lakh.'],
  [(0, em(60, 50, '🏪', 40) + tx(60, 92, '−2 lakh', 17, RD) + em(300, 50, '🏬', 40) + tx(300, 92, '+5 lakh', 17, GR)), (1, arr(96, 50, 262, 50, OR, 4) + tx(180, 34, 'set off', 14, OR) + R(105, 112, 150, 36, INK, 10) + tx(180, 130, 'tax on 3 lakh', 16, WH))], 166),
 flow('The order', [('1️⃣', 'Same head first', 'shop loss from shop profit', 'First, inside the same head.'), ('2️⃣', 'Then other heads', 'in the same year, with limits', 'Then against other heads in the same year, with limits.'), ('3️⃣', 'Then next years', 'carry it forward', 'What is left goes to the next years.')]),
 versus('Some losses stay in their box', ('📦', 'This loss'), ('🎯', 'only against'), [('speculation', 'speculation profit', 'Speculation loss: only against speculation profit.'), ('long-term capital', 'long-term capital gain', 'Long-term capital loss: only against long-term gain.'), ('business loss', 'not against salary', 'Business loss can never be set off against salary.')], ca=RD, cb=GR),
 quiz('A business loss cannot be set off against:', ['house property', 'salary', 'other business', 'other sources'], 1, 'Never against salary.'),
 remember('Same head → other heads → next years', 'File the return on time to carry forward', 'Lottery income: no loss can be set off'), also=[S7 + 'clubbing-set-off-and-carry-forward-of-losses-and-deductions', I3 + 'clubbing-of-income-of-spouse-minor-child-and-others'])

lesson(I3 + 'capital-gains-capital-asset-transfer-and-computation', 'Capital Gains',
 raw('Sell for more than you paid', ['You bought land for 10 lakh.', 'Years later you sold it for 25 lakh.', 'You also paid 1 lakh to the broker. The gain is 14 lakh.'],
  [(0, em(56, 60, '🏞️', 42) + tx(56, 104, '10 lakh', 16, BL)), (1, arr(92, 60, 256, 60, GR, 4) + tx(174, 42, 'years pass', 13, MU) + em(302, 60, '🏞️', 42) + tx(302, 104, '25 lakh', 16, GR)), (2, tx(180, 140, '25 − 1 − 10 = 14 lakh gain', 18, INK))], 162),
 versus('Short or long?', ('⏱️', 'Short term'), ('🗓️', 'Long term'), [('held for a short time', 'held longer', 'It depends on how long you held the asset.'), ('listed shares: up to 12 months', 'more than 12 months', 'For listed shares the line is 12 months.'), ('usually taxed more', 'special lower rate', 'Long-term gains have a special rate.')]),
 flow('Work it out', [('💰', 'Sale price', '', 'Take the sale price.'), ('➖', 'Selling cost', 'broker, stamp', 'Take away the cost of selling.'), ('➖', 'Cost of buying', '', 'Take away the cost of buying.'), ('➖', 'Cost of improvement', 'new floor, wall', 'Take away the cost of improving it.'), ('🎁', 'Exemptions', 'e.g. buy a new house', 'Some people get an exemption, for example on buying a new house.')], arrows=False),
 quiz('Which is NOT a capital asset?', ['Land in a city', 'Shares', 'Stock-in-trade', 'Gold jewellery'], 2, 'Goods kept for sale give business income.'),
 remember('Gain = sale − costs', 'Stock-in-trade is not a capital asset', 'A gift is not a transfer for this tax', 'Rates change: check the year'), also=[S7 + 'capital-gains-gifts-and-residuary-income'])

lesson(I3 + 'tds-tcs-advance-tax-and-return-of-income', 'TDS and Advance Tax',
 raw('Tax at the source', ['The company must pay you 1,00,000.', 'It keeps 10,000 and gives you 90,000.', 'It sends the 10,000 to the government, in your name.', 'When you file your return, that 10,000 is counted as already paid.'],
  [(0, em(50, 50, '🏢', 42) + em(310, 50, '🧑‍💼', 42)), (1, arr(84, 50, 274, 50, GR, 4) + tx(180, 34, '₹90,000', 16, GR)), (2, P('M50 80Q50 140 146 142', RD, 4) + arr(136, 142, 148, 142, RD, 4) + tx(56, 150, '₹10,000', 15, RD) + em(178, 138, '🏛️', 40)), (3, P('M206 142Q306 140 310 82', BL, 3, dash='6 5') + tx(290, 150, 'credit to you', 14, BL))], 176),
 timeline('Advance tax: pay as you earn', [('15 June', '15%', '', 'By 15 June, 15% of the tax.'), ('15 Sept', '45%', '', 'By 15 September, 45%.'), ('15 Dec', '75%', '', 'By 15 December, 75%.'), ('15 March', '100%', '', 'By 15 March, the full tax.')]),
 quiz('By 15 December, how much advance tax should be paid?', ['15%', '45%', '75%', '100%'], 2, '75% in total.'),
 remember('TDS: the payer cuts it', 'TCS: the seller collects it', '15, 45, 75, 100'), also=[S7 + 'tax-deduction-at-source-advance-tax-and-returns'])

lesson(I3B + 'place-of-supply-inter-state-and-intra-state-supplies', 'GST: Which State Gets the Tax?',
 raw('Follow the goods', ['A seller is in Kerala.', 'He sends goods to a buyer in Kerala. Same State: C G S T and S G S T.', 'He sends goods to Tamil Nadu. Another State: I G S T.'],
  [(0, em(54, 88, '🏭', 42) + tx(54, 130, 'Kerala', 14, INK)), (1, arr(88, 76, 226, 42, GR, 4) + em(256, 36, '🏠', 34) + tx(312, 36, 'Kerala', 13, GR) + tx(140, 40, 'CGST + SGST', 13, GR)), (2, arr(88, 100, 226, 136, OR, 4) + em(256, 140, '🏠', 34) + tx(316, 140, 'Tamil Nadu', 12, OR) + tx(148, 146, 'IGST', 14, OR))], 176),
 versus('Goods and services', ('📦', 'Goods'), ('💇', 'Services'), [('where the movement ends', 'where the receiver is', 'Goods: where the movement ends. Services: mostly where the receiver is.'), ('no movement: where they are', 'land or hotel: where it stands', 'If goods do not move, where they are. For land and hotels, where the property is.')]),
 quiz('Seller in Delhi, goods delivered to a buyer in Punjab. The tax is:', ['CGST + SGST', 'IGST', 'only SGST', 'no tax'], 1, 'Two States, so IGST.'),
 remember('Same State: CGST + SGST', 'Two States: IGST', 'GST belongs to the State of use'), also=[S7 + 'time-value-and-place-of-supply', I3B + 'time-of-supply-of-goods-and-services', I3B + 'meaning-and-scope-of-supply'])

# ------------------------------------------------ COMPANY LAW, SECURITIES, OTHER LAWS
lesson(S2 + 'corporate-social-responsibility-under-section-135', 'Corporate Social Responsibility',
 cards('Who must do it? Any one', [('🏦', 'Net worth', '₹500 crore or more', 'Net worth of 500 crore or more.'), ('🛒', 'Turnover', '₹1,000 crore or more', 'Or turnover of 1,000 crore or more.'), ('📈', 'Net profit', '₹5 crore or more', 'Or net profit of 5 crore or more.')], cols=3),
 grid100('Two in a hundred', 2, GR, ['Take the average net profit of the last three years.', 'Spend at least 2% of it for society.'], ['2% of average profit']),
 cards('Where can it go?', [('📚', 'Schools', 'education', 'Education.'), ('🏥', 'Health', 'clean water, hospitals', 'Health and clean water.'), ('🌳', 'Nature', 'trees, rivers', 'Trees and rivers.'), ('🚫', 'Not this', 'own staff, political parties', 'Not for its own staff, and not for political parties.')]),
 quiz('CSR spending must be at least:', ['1% of turnover', '2% of average net profit of 3 years', '5% of profit', '10% of net worth'], 1, 'Section 135.'),
 remember('500, 1,000, 5 crore', '2% of the 3-year average', 'Committee: 3 or more directors'), also=[])

lesson(S2 + 'directors-appointment-disqualification-removal-and-duties', 'Directors',
 cards('How many at least?', [('🔒', 'Private', '2 directors', 'Private company: two.'), ('🌐', 'Public', '3 directors', 'Public company: three.'), ('1️⃣', 'One Person', '1 director', 'One Person Company: one.')], cols=3),
 hub('Kinds of directors', 'Board', [('💼', 'Executive', 'Executive: works full time.'), ('🧐', 'Independent', 'Independent: no money ties with the company.'), ('👩‍💼', 'Woman', 'Some companies must have a woman director.'), ('🏦', 'Nominee', 'Nominee: sent by a bank or investor.'), ('🔄', 'Alternate', 'Alternate: sits for one who is away.')]),
 flow('In and out', [('🆔', 'Get a DIN', 'a number for life', 'First get a D I N, a number for life.'), ('🗳️', 'Elected', 'by members in a general meeting', 'Members elect in a general meeting.'), ('🔁', 'Retire by turn', 'one-third of those who rotate', 'In a public company, one third of the rotating directors retire each year.'), ('🚪', 'Removed', 'ordinary resolution, after a hearing', 'Members can remove one, after hearing him.')]),
 quiz('Listed companies need independent directors of at least:', ['one-fourth', 'one-third', 'half', 'none'], 1, 'One third of the board.'),
 remember('2 private, 3 public, 1 OPC', 'Maximum 15; more by special resolution', 'Work for the company, not yourself'), also=[S2 + 'annual-return-board-s-report-and-key-managerial-personnel'])

lesson(S2 + 'share-capital-issue-of-securities-and-buy-back', 'Shares and Buy-back',
 cards('Four ways to issue shares', [('📣', 'Public issue', 'to everyone', 'Public issue: to everyone.'), ('👨‍👩‍👧', 'Rights issue', 'first to the present members', 'Rights issue: first to present members.'), ('🎁', 'Bonus issue', 'free, from reserves', 'Bonus issue: free shares from reserves.'), ('🤝', 'Private placement', 'to a chosen few', 'Private placement: to a chosen few.')]),
 raw('Buy-back: the company buys itself', ['The company has extra cash.', 'It buys its own shares back, and cancels them.', 'Fewer shares are left. So each one earns more.'],
  [(0, em(60, 56, '🏢', 42) + em(100, 40, '💰', 24)), (1, arr(110, 66, 230, 66, GR, 4) + tx(170, 50, 'cash', 13, GR) + em(290, 56, '👥', 42) + arr(240, 88, 110, 88, OR, 4) + tx(170, 106, 'shares', 13, OR)), (2, tx(180, 140, 'same profit ÷ fewer shares = EPS ↑', 16, BL))], 162),
 bars('The limits', [('Board can approve', 10, 'up to 10%', 'The board alone can approve up to 10% of paid-up equity and free reserves.'), ('Special resolution', 25, 'up to 25%', 'With a special resolution, up to 25% of paid-up capital and free reserves.')], note='After it: debt not more than 2 × capital and free reserves'),
 quiz('Bonus shares can come from:', ['revaluation reserve', 'free reserves or securities premium', 'a bank loan', 'public deposits'], 1, 'Not from revaluation reserve.'),
 remember('Rights: members first', 'Bonus: free, no cash comes in', 'Buy-back: 10% board, 25% members'), also=[I1 + 'buy-back-of-securities', S4 + 'bonus-issue-rights-issue-buy-back-and-redemption-of-preference-shares', S5 + 'delisting-and-buy-back-of-securities', I2 + 'share-capital-and-debentures'])

lesson(S4 + 'issue-forfeiture-and-reissue-of-shares', 'Forfeiture of Shares',
 raw('Pay in parts', ['A share of 10 is paid in parts: 2, then 3, then 3, then 2.', 'One man paid 5 and stopped.', 'The company takes the share back. It also keeps the 5. This is forfeiture.'],
  [(0, ''.join(R(20 + 32 * a, 26, 32 * w - 3, 40, c, 5) + tx(20 + 32 * a + 16 * w, 46, l, 13, WH) for a, w, c, l in [(0, 2, BL, '₹2'), (2, 3, OR, '₹3'), (5, 3, GR, '₹3'), (8, 2, PU, '₹2')])), (1, R(20, 76, 157, 8, GR, 4) + tx(98, 102, 'paid ₹5', 15, GR) + R(180, 76, 157, 8, RD, 4) + tx(260, 102, 'not paid ₹5', 15, RD)), (2, tx(180, 140, 'share taken back, ₹5 kept', 17, INK))], 162),
 board('Sell it again', ('Forfeited: ₹5 kept. Reissued at ₹8, fully paid ₹10', 'The company had kept 5. It sells the share again for 8, as fully paid 10.'), [('Loss on reissue = 10 − 8 = 2', 'It loses 2 on this.'), ('Kept 5 − 2 = 3', 'It takes 2 from the 5 it kept. 3 is left.'), ('₹3 → Capital Reserve', '3 rupees go to capital reserve.')]),
 quiz('Profit on reissue of forfeited shares goes to:', ['general reserve', 'capital reserve', 'profit and loss', 'share capital'], 1, 'It is a capital profit.'),
 remember('Discount on reissue ≤ amount kept', 'Balance → capital reserve', 'Premium already received stays'))

lesson(S5 + 'substantial-acquisition-of-shares-and-takeovers', 'Takeovers',
 bars('Two alarm bells', [('First bell', 25, '25%: offer', 'If you reach 25% of the votes, you must make an open offer.'), ('Creeping', 5, 'above 25%: 5% a year', 'If you have 25% or more, you may add up to 5% in a year. More than that, an open offer.'), ('Open offer size', 26, 'for at least 26%', 'The offer must be for at least 26% of the shares.')]),
 raw('Why an open offer?', ['A new owner comes. Small holders may not like him.', 'So the law says: give them a fair chance to sell and leave.'],
  [(0, em(60, 56, '🦈', 48) + arr(94, 56, 158, 56, RD, 4) + em(196, 56, '🏢', 46)), (1, em(296, 56, '👥', 40) + tx(290, 100, 'fair price to exit', 14, GR))], 122),
 quiz('X holds 22% of a listed company and buys 4% more. X must:', ['do nothing', 'make an open offer', 'sell all', 'pay a fine'], 1, '26% crosses the 25% line.'),
 remember('25% → open offer', '5% a year creeping', '26% minimum offer', 'Taking control also triggers it'))

lesson(S6 + 'money-laundering-fugitive-economic-offenders-and-benami-transactions', 'Money Laundering',
 flow('Washing dirty money', [('💵', 'Placement', 'put the cash into a bank or shop', 'Placement: put the dirty cash into the system.'), ('🌀', 'Layering', 'move it again and again', 'Layering: move it again and again, to hide the trail.'), ('🏡', 'Integration', 'now it looks clean', 'Integration: buy a house or business. Now it looks clean.')]),
 cards('Who fights it?', [('🚔', 'ED', 'Enforcement Directorate: finds and attaches', 'The Enforcement Directorate finds and attaches the property.'), ('📊', 'FIU-IND', 'reads bank reports', 'The Financial Intelligence Unit reads reports from banks.'), ('🏦', 'Banks', 'know your customer', 'Banks must know their customers.'), ('⚖️', 'Special Court', 'tries the case', 'A Special Court tries the case.')]),
 versus('Two more laws', ('🛫', 'Fugitive offender'), ('🎭', 'Benami'), [('ran away from India', 'paid by one, named to another', 'A fugitive ran away from India. Benami: one man pays, and another’s name is used.'), ('₹100 crore or more', 'property can be taken', 'The case is of 100 crore or more. Benami property can be taken away.')]),
 quiz('Moving money through many accounts to hide its source is:', ['placement', 'layering', 'integration', 'auditing'], 1, 'Layer upon layer.'),
 remember('Placement → Layering → Integration', 'PMLA 2002: 3 to 7 years in jail', 'Fugitive: ₹100 crore'))

lesson(S6 + 'competition-act-2002', 'Competition Law',
 cards('Three things it watches', [('🤝', 'Secret deals', 'rivals fix the price: cartel', 'Rivals agree on a price. This is a cartel.'), ('🐘', 'Bullying', 'a big firm misuses its power', 'A big firm misuses its power.'), ('💍', 'Big mergers', 'may kill competition', 'A big merger may kill competition.')], cols=3),
 raw('What a cartel does', ['Three cement makers used to compete. The price was 300.', 'They meet in secret and all charge 400.', 'You have no choice. So the law stops them.'],
  [(0, ''.join(em(60 + 120 * i, 44, '🏭', 36) + tx(60 + 120 * i, 82, v, 15, GR) for i, v in enumerate(['₹300', '₹310', '₹305']))), (1, ''.join(R(26 + 120 * i, 96, 68, 28, RD, 8) + tx(60 + 120 * i, 110, '₹400', 15, WH) for i in range(3))), (2, em(180, 158, '😟', 32))], 184),
 versus('Dominant is not wrong', ('🐘', 'Being big'), ('🥊', 'Abusing it'), [('allowed', 'not allowed', 'To be big is allowed. To abuse it is not.'), ('won by good work', 'unfair price, shutting others out', 'Unfair prices, or shutting others out, is abuse.')], ca=GR, cb=RD),
 quiz('Competition law in India is enforced by:', ['SEBI', 'CCI', 'RBI', 'TRAI'], 1, 'The Competition Commission of India.'),
 remember('Section 3: agreements', 'Section 4: abuse of dominance', 'Sections 5, 6: combinations'))

lesson(S1 + 'interpretation-of-statutes-and-delegated-legislation', 'Reading a Law',
 cards('Three main rules', [('📖', 'Literal', 'plain meaning first', 'Literal rule: take the plain meaning first.'), ('🌟', 'Golden', 'change it if the result is absurd', 'Golden rule: if the result is absurd, change it a little.'), ('🩹', 'Mischief', 'what problem did it cure?', 'Mischief rule: ask what problem the law wanted to cure. Heydon’s case.')], cols=3),
 raw('“No vehicles in the park”', ['The board says: no vehicles in the park.', 'A car? Clearly not allowed.', 'A child’s toy scooter? The plain words say no. But the purpose was safety, so it is allowed.'],
  [(0, R(90, 16, 180, 40, GR, 8) + tx(180, 36, 'No vehicles in the park', 14, WH)), (1, em(90, 100, '🚗', 42) + tx(90, 142, '✗', 24, RD)), (2, em(270, 100, '🛴', 40) + tx(270, 142, '✓', 24, GR))], 166),
 flow('Words in a list', [('🍎', 'Ejusdem generis', '“apples, mangoes and other…” = fruits', 'Ejusdem generis: apples, mangoes and others means other fruits.'), ('👫', 'Noscitur a sociis', 'a word is known by its friends', 'Noscitur a sociis: a word is known by its friends.'), ('☝️', 'Expressio unius', 'one named, others left out', 'Expressio unius: if one is named, the others are left out.')], arrows=False),
 quiz('Heydon’s case (1584) gave the:', ['literal rule', 'golden rule', 'mischief rule', 'harmonious rule'], 2, 'What was the mischief, and what is the remedy?'),
 remember('Literal → Golden → Mischief', 'Harmonious: read parts together', 'Preamble helps, but does not rule'), also=[I2 + 'general-clauses-act-1897-and-interpretation-of-statutes'])

lesson(S1 + 'right-to-information-and-information-technology-law', 'Right to Information',
 flow('Ask, and get an answer', [('✍️', 'Write to the PIO', 'no reason needed', 'Write to the Public Information Officer. You need not give a reason.'), ('📅', 'Answer in 30 days', '48 hours if life or liberty', 'The answer must come in 30 days. In 48 hours if it is about life or liberty.'), ('📤', 'First appeal', 'to a senior officer', 'No answer? Appeal to a senior officer.'), ('🏛️', 'Second appeal', 'Information Commission', 'Still no? Go to the Information Commission.')]),
 raw('Two keys of a digital signature', ['You have a private key. Only you have it. You sign with it.', 'Everyone has your public key. They check the sign with it.'],
  [(0, em(60, 50, '🔐', 42) + tx(60, 94, 'private: signs', 14, BL) + arr(94, 50, 150, 50, INK, 3) + em(180, 50, '📄', 40)), (1, arr(210, 50, 266, 50, INK, 3) + em(300, 50, '🔑', 42) + tx(296, 94, 'public: checks', 14, GR))], 118),
 quiz('If a life is at risk, RTI must be answered in:', ['7 days', '48 hours', '30 days', '24 hours'], 1, '48 hours.'),
 remember('RTI Act 2005', '30 days, or 48 hours', 'Private key signs, public key checks'))

lesson(S3 + 'constitutional-foundations-of-labour-law-and-the-labour-codes', 'Four Labour Codes',
 cards('29 laws became 4 codes', [('💰', 'Wages', '2019: minimum and equal pay', 'Code on Wages, 2019: minimum pay and equal pay.'), ('🤝', 'Industrial Relations', '2020: unions, strikes', 'Industrial Relations Code, 2020: unions and strikes.'), ('🛡️', 'Social Security', '2020: PF, ESI, gratuity', 'Code on Social Security, 2020: P F, E S I and gratuity.'), ('🦺', 'Safety and Health', '2020: safe work place', 'Occupational Safety Code, 2020: a safe work place.')]),
 raw('When?', ['Parliament passed them in 2019 and 2020.', 'They came into force on 21 November 2025.'],
  [(0, L(30, 60, 330, 60, MU, 4) + C(80, 60, 10, BL) + tx(80, 34, '2019–20', 16, BL) + tx(80, 86, 'passed', 13, MU)), (1, C(280, 60, 12, GR) + tx(272, 34, '21 Nov 2025', 16, GR) + tx(280, 86, 'in force', 13, MU))], 108),
 cards('The Constitution behind it', [('⚖️', 'Article 14', 'equal before law', 'Article 14: equality.'), ('👷', 'Article 23', 'no forced labour', 'Article 23: no forced labour.'), ('🧒', 'Article 24', 'no child under 14 in factories', 'Article 24: no child below 14 in factories.'), ('🟰', 'Article 39(d)', 'equal pay for equal work', 'Article 39 d: equal pay for equal work.')]),
 quiz('Provident fund comes under which code?', ['Wages', 'Industrial Relations', 'Social Security', 'Safety'], 2, 'The Code on Social Security, 2020.'),
 remember('Wages, Relations, Security, Safety', 'In force: 21 November 2025', 'Labour is in the Concurrent List'), also=[S3 + 'wage-laws-payment-minimum-wages-bonus-and-equal-remuneration', S3 + 'social-security-laws-and-the-posh-act'])

lesson(S3 + 'choosing-a-business-form-and-incorporating-a-company', 'Which Business Form?',
 cards('Four doors', [('🧍', 'Sole trader', 'easy, but your house is at risk', 'Sole trader: easy to start, but your own house is at risk.'), ('👬', 'Partnership', 'share work and risk', 'Partnership: share the work and the risk.'), ('🛡️', 'LLP', 'partners, limited risk', 'L L P: partners, but with limited risk.'), ('🏢', 'Company', 'separate person, more rules', 'Company: a separate person, with more rules.')]),
 versus('LLP or company?', ('🛡️', 'LLP'), ('🏢', 'Private company'), [('2 partners, no upper limit', '2 to 200 members', 'An L L P has two or more partners. A private company, 2 to 200 members.'), ('LLP agreement', 'memorandum, articles', 'One has an agreement. The other, a memorandum and articles.'), ('fewer meetings and filings', 'board meetings, AGM', 'An L L P has fewer meetings and filings.')]),
 flow('Birth of a company', [('🏷️', 'Name', 'reserve it', 'Reserve a name.'), ('🔏', 'Digital signature, DIN', '', 'Get digital signatures and D I N.'), ('📜', 'SPICe+ form', 'with memorandum and articles', 'File the SPICe plus form.'), ('🎉', 'Certificate', 'the company is born', 'You get the certificate. The company is born.')]),
 quiz('In an LLP, a partner’s risk is:', ['unlimited', 'limited to the agreed contribution', 'zero', 'equal to the company’s debt'], 1, 'Except for his own fraud.'),
 remember('LLP Act 2008', 'LLP: at least 2 designated partners', 'Company: separate person'), also=[S3 + 'limited-liability-partnerships-and-conversion-of-entities', I2 + 'the-limited-liability-partnership-act-2008'])

lesson(I1 + 'consolidated-financial-statements-associates-and-joint-ventures', 'Consolidated Accounts',
 raw('One family, one account', ['H Limited owns 80% of S Limited. H is the parent, S the child.', 'Others own the 20%. They are the minority.', 'The owners want one picture of the family. So we add both, line by line.'],
  [(0, R(110, 12, 140, 44, BL, 10) + tx(180, 34, 'H Ltd (parent)', 15, WH) + arr(180, 58, 180, 96, BL, 4) + tx(206, 78, '80%', 15, BL) + R(110, 100, 140, 44, GR, 10) + tx(180, 122, 'S Ltd (child)', 15, WH)), (1, em(310, 122, '👥', 30) + arr(292, 122, 254, 122, OR, 3) + tx(312, 92, '20%', 15, OR)), (2, R(20, 162, 320, 34, INK, 10) + tx(180, 179, 'H + S − dealings with each other', 15, WH))], 212),
 board('Goodwill', ('H pays ₹100 for 80% of S. Net assets of S are ₹110', 'H pays 100 for 80% of S. The net assets of S are 110.'), [('Share = 80% × 110 = 88', 'H’s share is 88.'), ('100 − 88 = 12', 'It paid 12 more.'), ('Goodwill ₹12, Minority = 20% × 110 = 22', 'Goodwill is 12. The minority share is 22.')]),
 cards('How much do you own?', [('👶', 'Subsidiary', 'more than 50%: add all', 'More than half: a subsidiary. Add everything.'), ('🤝', 'Associate', '20% or more: only your share', '20% or more: an associate. Show only your share, by the equity method.'), ('👬', 'Joint venture', 'control together', 'Joint venture: control together.')], cols=3),
 quiz('H sold goods to S, still in stock, with a profit of ₹5. In consolidation:', ['keep it', 'remove the ₹5 profit', 'double it', 'show it as goodwill'], 1, 'The family has not earned it yet.'),
 remember('Paid more → goodwill, less → capital reserve', 'Remove dealings inside the family', 'AS 21, 23, 27'), also=[S4 + 'consolidated-financial-statements-of-a-group'])

lesson(I1 + 'inventories-property-plant-and-equipment-borrowing-costs-and-investments', 'Stock and Assets: Key AS',
 raw('Value stock at the lower one', ['You bought a phone for 10,000.', 'Today you can sell it for only 8,000.', 'Show it at the lower one, 8,000. Never count a profit before you sell.'],
  [(0, em(180, 46, '📱', 48) + R(20, 96, 140, 36, BL, 8) + tx(90, 114, 'cost ₹10,000', 15, WH)), (1, R(200, 96, 140, 36, OR, 8) + tx(270, 114, 'can sell ₹8,000', 15, WH)), (2, R(198, 94, 144, 40, 'none', 9, GR, 4) + tx(270, 154, 'show this ✓', 15, GR))], 174),
 cards('Which rule for what?', [('📦', 'AS 2', 'stock: lower of cost and NRV', 'A S 2: stock at the lower of cost and net realisable value.'), ('🏭', 'AS 10', 'machines and buildings', 'A S 10: machines and buildings.'), ('💳', 'AS 16', 'loan interest while building', 'A S 16: loan interest while an asset is being built.'), ('📈', 'AS 13', 'investments', 'A S 13: investments.')]),
 versus('Cost of a machine', ('✅', 'Add'), ('🚫', 'Do not add'), [('price, freight, fitting', 'later repairs', 'Add price, freight and fitting. Not later repairs.'), ('test run', 'opening party', 'Add the test run. Not the opening party.')], ca=GR, cb=RD),
 quiz('Closing stock is valued at:', ['cost', 'market price', 'lower of cost and net realisable value', 'higher of the two'], 2, 'AS 2, the rule of prudence.'),
 remember('Lower of cost and NRV', 'Cost = all to make it ready', 'Interest is added only till it is ready'))
