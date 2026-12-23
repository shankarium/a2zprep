from kit import *
I1, I2, I3, I3B, I4, I5, I6A, I6B = ('ca-intermediate-p1/', 'ca-intermediate-p2/', 'ca-intermediate-p3a/', 'ca-intermediate-p3b/', 'ca-intermediate-p4/', 'ca-intermediate-p5/', 'ca-intermediate-p6a/', 'ca-intermediate-p6b/')
S1, S2, S3, S4, S5, S6, S7 = (f'cs-executive-p{i}/' for i in range(1, 8))

# ------------------------------------------------ STRATEGY AND FM
lesson(I6B + 'strategic-intent-vision-mission-objectives-and-levels-of-strategy', 'Vision, Mission, Goals',
 pyramid('From dream to daily work', [('Vision', 'where?', 'Vision: where do we want to be?'), ('Mission', 'why are we here?', 'Mission: why are we here, and for whom?'), ('Objectives', '10% growth in 2 years', 'Objectives: numbers with a date.'), ('Daily work', 'sell, make, serve', 'At the bottom, the daily work.')]),
 layers('Three levels of strategy', [('Corporate', 'which business to be in?', 'Corporate level: which business should we be in?'), ('Business', 'how to win in it?', 'Business level: how do we win in it?'), ('Functional', 'marketing, HR, finance', 'Functional level: marketing, people and money.')]),
 quiz('“To be the most loved shoe brand in India” is a:', ['vision', 'budget', 'policy', 'tactic'], 0, 'It tells where the firm wants to be.'),
 remember('Vision: future, mission: today', 'Objectives: number + date', 'Corporate → business → functional'))

lesson(I6B + 'internal-analysis-resources-capabilities-and-core-competence', 'Core Competence',
 raw('A company is like a tree', ['The fruits are the products you see.', 'The branches are the businesses.', 'But the tree stands on its roots. The roots are the core competence: what it does better than others.'],
  [(1, L(180, 150, 180, 80, BR, 14) + L(180, 100, 110, 56, BR, 8) + L(180, 100, 250, 56, BR, 8) + tx(300, 92, 'businesses', 13, BR)), (0, C(110, 44, 30, GR) + C(180, 40, 36, GR) + C(250, 44, 30, GR) + ''.join(em(x, y, '🍎', 18) for x, y in [(100, 44), (122, 34), (172, 30), (192, 50), (240, 34), (258, 52)]) + tx(320, 30, 'products', 13, RD)), (2, P('M180 150Q150 170 120 186M180 150V192M180 150Q210 170 240 186', OR, 6) + L(20, 150, 340, 150, BR, 2) + tx(300, 180, 'core skill', 14, OR))], 206),
 cards('Is it a real strength? Four tests', [('💎', 'Valuable', 'helps the customer', 'Is it valuable?'), ('🦄', 'Rare', 'others do not have it', 'Is it rare?'), ('🧬', 'Hard to copy', '', 'Is it hard to copy?'), ('🔒', 'No substitute', 'nothing else does the job', 'Is there no substitute?')]),
 quiz('The idea of core competence was given by:', ['Porter', 'Prahalad and Hamel', 'Ansoff', 'Kotler'], 1, 'C. K. Prahalad and Gary Hamel, 1990.'),
 remember('Fruits: products, roots: competence', 'Valuable, rare, hard to copy, no substitute', 'Resource + skill = capability'))

lesson(I6B + 'business-level-generic-strategies-and-functional-level-strategies', 'Porter’s Three Strategies',
 cards('Pick one, do it well', [('💸', 'Cost leader', 'cheapest for all', 'Cost leader: the cheapest, for all.'), ('🌟', 'Different', 'special, costs more', 'Differentiation: something special, and people pay more.'), ('🎯', 'Focus', 'one small group', 'Focus: serve one small group very well.')], cols=3),
 raw('Stuck in the middle', ['One shop is cheap. People go there for the price.', 'One is special. People go there for quality.', 'A shop that is neither cheap nor special gets no one.'],
  [(0, em(60, 50, '🏪', 42) + tx(60, 92, 'cheap ✓', 15, GR)), (1, em(300, 50, '💎', 40) + tx(300, 92, 'special ✓', 15, GR)), (2, em(180, 50, '🏚️', 42) + tx(180, 92, 'neither ✗', 15, RD))], 116),
 quiz('A brand that makes shoes only for nurses follows:', ['cost leadership', 'differentiation', 'focus', 'diversification'], 2, 'One narrow group.'),
 remember('Cost, difference, focus', 'Do not get stuck in the middle', 'Best-cost: good value at a low price'))

lesson(I6B + 'strategy-implementation-strategic-control-and-balanced-scorecard', 'Balanced Scorecard',
 hub('Look at the firm from four sides', 'Strategy', [('💰', 'Money', 'Money: do the owners gain?'), ('😊', 'Customer', 'Customer: is he happy?'), ('⚙️', 'Inside work', 'Inside work: do we do it well?'), ('📚', 'Learning', 'Learning: do our people grow?')]),
 raw('Plan and doing: both must be right', ['A good plan, done well: success.', 'A good plan, done badly: trouble.', 'A bad plan, done well: like a fast car on the wrong road.'],
  [(k, R(20, 10 + 48 * k, 320, 40, c, 10) + tx(36, 30 + 48 * k, a, 14.5, WH, True, 'start') + tx(326, 30 + 48 * k, b, 14.5, WH, True, 'end')) for k, (a, b, c) in enumerate([('good plan + good work', 'success', GR), ('good plan + bad work', 'trouble', OR), ('bad plan + good work', 'wrong road', RD)])], 162),
 cards('McKinsey 7S', [('🧱', 'Hard', 'strategy, structure, systems', 'Three hard S: strategy, structure and systems.'), ('💗', 'Soft', 'style, staff, skills, shared values', 'Four soft S: style, staff, skills and shared values.')]),
 quiz('The Balanced Scorecard was made by:', ['Kaplan and Norton', 'Porter', 'Ansoff', 'Drucker'], 0, 'In 1992.'),
 remember('Money, customer, process, learning', '7S: 3 hard, 4 soft', 'Structure follows strategy: Chandler'))

lesson(I6A + 'scope-and-objectives-of-financial-management', 'Profit or Wealth?',
 versus('Two aims', ('💵', 'Profit'), ('🌳', 'Wealth'), [('this year', 'many years', 'Profit looks at this year. Wealth looks at many years.'), ('forgets time and risk', 'counts time and risk', 'Profit forgets time and risk. Wealth counts both.'), ('EPS', 'price of the share', 'One looks at E P S. The other at the price of the share.')], ca=OR, cb=GR),
 cards('Three big decisions', [('🏭', 'Invest', 'which machine to buy?', 'Investment: which machine to buy?'), ('🏦', 'Finance', 'shares or loan?', 'Financing: shares or loan?'), ('🎁', 'Dividend', 'give or keep the profit?', 'Dividend: give the profit, or keep it?')], cols=3),
 quiz('The better aim of financial management is:', ['maximum sales', 'maximum profit', 'maximum wealth of shareholders', 'minimum tax'], 2, 'It counts time and risk.'),
 remember('Invest, finance, dividend', 'Wealth = NPV of decisions', 'Agency problem: manager versus owner'))

lesson(I6A + 'types-of-financing-and-sources-of-funds', 'Sources of Funds',
 bars('For how long?', [('Short term', 1, 'up to 1 year', 'Short term, up to one year: trade credit, bank overdraft, commercial paper.'), ('Medium term', 4, '1 to 5 years', 'Medium term, one to five years: term loan, lease.'), ('Long term', 10, 'more than 5', 'Long term, more than five years: shares, debentures, retained profit.')]),
 versus('Owner’s money, lender’s money', ('👤', 'Equity'), ('🏦', 'Debt'), [('no fixed return', 'fixed interest', 'Equity has no fixed return. Debt has fixed interest.'), ('gets a vote', 'no vote', 'Equity gets a vote. Debt does not.'), ('paid last', 'paid first', 'Equity is paid last. Debt is paid first.')]),
 cards('Special ones', [('🧾', 'Factoring', 'sell your bills to get cash', 'Factoring: sell your bills to get cash today.'), ('📄', 'Commercial paper', 'short promise of a big firm', 'Commercial paper: a short promise by a big firm.'), ('🚀', 'Venture capital', 'for risky new ideas', 'Venture capital: for risky new ideas.'), ('🔑', 'Lease', 'use it, do not buy it', 'Lease: use it, do not buy it.')]),
 quiz('Buying a machine with a bank overdraft is wrong because:', ['banks do not allow it', 'a long-life asset needs long-term money', 'interest is zero', 'it is illegal'], 1, 'Match the life of the money with the life of the asset.'),
 remember('Long asset → long money', 'Equity: vote, no fixed return', 'Debt: interest saves tax'))

# ------------------------------------------------ AUDIT
lesson(I5 + 'audit-of-banks', 'Audit of Banks',
 flow('When a loan goes bad', [('✅', 'Standard', 'pays in time', 'Standard: pays in time.'), ('⚠️', 'Sub-standard', 'NPA for up to 12 months', 'Sub-standard: a bad loan for up to 12 months.'), ('😟', 'Doubtful', 'more than 12 months', 'Doubtful: more than 12 months.'), ('❌', 'Loss', 'cannot be got back', 'Loss: the money will not come back.')]),
 raw('90 days', ['A person must pay every month.', 'If the payment is late for more than 90 days, the loan becomes an N P A.', 'After that the bank counts interest only when it really gets it.'],
  [(0, L(20, 60, 340, 60, LINE, 8) + C(30, 60, 9, BL) + tx(38, 36, 'due', 13, BL)), (1, L(30, 60, 250, 60, OR, 8) + C(250, 60, 11, RD) + tx(250, 34, '90 days', 16, RD) + tx(300, 86, 'NPA', 17, RD)), (2, tx(150, 112, 'interest: only when received', 15, INK))], 134),
 board('How much can he draw?', ('Stock 100, creditors 20, margin 25%, limit 50', 'Stock is 100, creditors 20, margin 25%, and the limit is 50.'), [('Paid stock = 100 − 20 = 80', 'Paid stock is 80.'), ('Drawing power = 75% of 80 = 60', 'Take away 25%: the drawing power is 60.'), ('He can draw 50: the lower one', 'He can draw 50, the lower of the two.')]),
 quiz('A term loan becomes an NPA when overdue for more than:', ['30 days', '60 days', '90 days', '180 days'], 2, 'RBI’s rule.'),
 remember('NPA: more than 90 days', 'LFAR: the long form audit report', 'Lower of drawing power and limit'))

lesson(I5 + 'completion-and-review-subsequent-events-going-concern-and-written-representations', 'After the Year Ends',
 raw('Fire or old illness?', ['The year ends on 31 March.', 'In April a customer goes bankrupt. He was already weak in March. So change the accounts.', 'In April the factory burns. In March it was fine. So do not change the numbers. Only tell it in a note.'],
  [(0, L(20, 40, 340, 40, INK, 3) + C(130, 40, 9, RD) + tx(130, 20, '31 March', 14, RD)), (1, R(16, 66, 158, 74, mix(BL, .8), 12, BL) + em(46, 92, '🤒', 28) + tx(114, 86, 'weak in March', 12.5, INK) + tx(95, 122, 'ADJUST', 16, BL)), (2, R(186, 66, 158, 74, mix(OR, .8), 12, OR) + em(214, 92, '🔥', 28) + tx(284, 86, 'fire in April', 12.5, INK) + tx(265, 122, 'ONLY TELL', 16, OR))], 158),
 cards('Will it live 12 more months?', [('📉', 'Losses', 'again and again', 'Losses, again and again.'), ('🏦', 'Loans', 'cannot be paid back', 'Loans that cannot be paid back.'), ('🚪', 'People leave', 'key persons go', 'Key people leave.'), ('⚖️', 'Court case', 'too big to pay', 'A court case too big to pay.')], 'Going concern: the auditor looks for these signs.'),
 quiz('Stock was burnt in a fire on 10 April. For 31 March accounts this is:', ['adjusting', 'non-adjusting: disclose if big', 'ignored always', 'an error'], 1, 'The condition came after the year end.'),
 remember('SA 560: later events', 'SA 570: going concern, 12 months', 'SA 580: written representation', 'Old condition → adjust, new → disclose'))

lesson(I5 + 'audit-of-government-entities-local-bodies-ngos-cooperatives-and-llps', 'Government Audit',
 cards('The three E', [('💰', 'Economy', 'bought at a fair price?', 'Economy: was it bought at a fair price?'), ('⚙️', 'Efficiency', 'good use, no waste?', 'Efficiency: was it used well?'), ('🎯', 'Effectiveness', 'did it reach the goal?', 'Effectiveness: did it reach the goal?')], cols=3),
 flow('CAG and a government company', [('📝', 'Appoints the auditor', 'within 180 days of the year start', 'The C A G appoints the auditor within 180 days from the start of the year.'), ('📄', 'Gets the report', '', 'He gets the audit report.'), ('🔎', 'May check again', 'supplementary audit, within 60 days', 'He may do a supplementary audit within 60 days.'), ('🏛️', 'To Parliament', '', 'The report goes to Parliament or the State assembly.')]),
 cards('Others', [('🤲', 'NGO', 'where did the grant go?', 'N G O: where did the grant go?'), ('🌾', 'Co-operative', 'loans to members, overdue', 'Co-operative: loans to members, and overdue loans.'), ('🤝', 'LLP', 'no audit if turnover ≤ ₹40 lakh or capital ≤ ₹25 lakh', 'L L P: small ones need no audit.')], cols=3),
 quiz('A bridge was built cheaply and fast, but no road reaches it. Which E failed?', ['Economy', 'Efficiency', 'Effectiveness', 'None'], 2, 'It does not serve its purpose.'),
 remember('Economy, efficiency, effectiveness', 'CAG: Article 148', 'Audit against propriety: was it wise?'))

# ------------------------------------------------ COSTING
lesson(I4 + 'service-costing', 'Service Costing',
 cards('What is one unit?', [('🚌', 'Bus', 'passenger-km', 'Bus: one passenger for one kilometre.'), ('🚚', 'Truck', 'tonne-km', 'Truck: one tonne for one kilometre.'), ('🏥', 'Hospital', 'patient-day', 'Hospital: one patient for one day.'), ('🏨', 'Hotel', 'room-day', 'Hotel: one room for one day.'), ('💡', 'Power', 'kilowatt-hour', 'Power: one kilowatt hour.'), ('🎓', 'College', 'student-year', 'College: one student for a year.')], cols=3),
 board('Cost of one passenger-km', ('Bus: 50 seats, 80% full, 100 km. Cost ₹6,000', 'A bus has 50 seats, 80% full, and goes 100 kilometres. The cost is 6,000.'), [('Passengers = 50 × 80% = 40', '80% of 50 is 40 passengers.'), ('40 × 100 = 4,000 passenger-km', '40 times 100 is 4,000 passenger kilometres.'), ('6,000 ÷ 4,000 = ₹1.50', 'The cost is 1 rupee 50.')]),
 cards('Three kinds of cost', [('🧾', 'Standing', 'insurance, tax: even if parked', 'Standing charges: insurance and tax, even if it is parked.'), ('⛽', 'Running', 'diesel: only when it runs', 'Running charges: diesel, only when it runs.'), ('🔧', 'Repairs', 'tyres, service', 'Maintenance: tyres and service.')], cols=3),
 quiz('Insurance of a truck is a:', ['running charge', 'standing charge', 'selling cost', 'loss'], 1, 'You pay it even if the truck does not move.'),
 remember('Unit has two parts: tonne + km', 'Standing: fixed, running: variable', 'Absolute tonne-km: add each trip'))

lesson(I4 + 'integrated-and-non-integrated-accounts-and-reconciliation-of-profits', 'Why Two Profits Differ',
 raw('Two books, two answers', ['The cost book says the profit is 100.', 'The financial book says 90. Why?', 'The financial book has a fine of 25, which the cost book never saw.', 'It also has interest received, 15. So 100 minus 25 plus 15 is 90.'],
  [(0, R(20, 14, 150, 54, BL, 10) + tx(95, 32, 'Cost book', 13, WH) + tx(95, 54, '₹100', 19, WH)), (1, R(190, 14, 150, 54, OR, 10) + tx(265, 32, 'Financial book', 13, WH) + tx(265, 54, '₹90', 19, WH)), (2, tx(180, 96, 'fine paid: − 25', 16, RD)), (3, tx(180, 122, 'interest received: + 15', 16, GR) + tx(180, 152, '100 − 25 + 15 = 90 ✓', 18, INK))], 174),
 versus('Only in the financial book', ('➖', 'Expenses'), ('➕', 'Incomes'), [('fines, donations', 'interest, dividend', 'Fines and donations. Interest and dividend.'), ('loss on sale of a machine', 'profit on sale of a machine', 'Loss or profit on the sale of a machine.'), ('income tax', 'rent received', 'Income tax. Rent received.')], ca=RD, cb=GR),
 quiz('Overheads were over-absorbed in cost books. So cost profit is:', ['more than the financial profit', 'less than the financial profit', 'the same', 'zero'], 1, 'Too much cost was charged, so profit is less. Add it back.'),
 remember('Start from cost profit', 'Take away what cost books missed: expenses', 'Add what they missed: incomes', 'Integrated books: no need to reconcile'))

# ------------------------------------------------ GST
lesson(I3B + 'charge-of-gst-reverse-charge-and-composition-levy', 'Who Pays GST?',
 raw('Forward and reverse', ['Normally the seller takes the tax from the buyer, and pays it to the government.', 'In reverse charge the buyer pays it himself. For example, when a company uses a lawyer or a goods transport agency.'],
  [(0, em(50, 40, '🧑‍💼', 34) + tx(50, 74, 'seller', 13, BL) + em(180, 40, '🧑', 34) + tx(180, 74, 'buyer', 13, OR) + arr(154, 40, 78, 40, GR, 4) + em(310, 40, '🏛️', 34) + P('M56 86Q180 128 300 66', GR, 4) + arr(290, 74, 302, 64, GR, 4) + tx(180, 122, 'seller pays', 13, GR)), (1, arr(206, 40, 280, 40, RD, 5) + tx(244, 24, 'buyer pays', 13, RD))], 142),
 cards('Composition: small and simple', [('🏪', 'Trader, maker', '1%, up to ₹1.5 crore', 'Trader or maker: 1%, for turnover up to 1.5 crore.'), ('🍛', 'Restaurant', '5%', 'Restaurant: 5%.'), ('✂️', 'Services', '6%, up to ₹50 lakh', 'Services: 6%, up to 50 lakh.')], cols=3),
 versus('Give and take', ('✅', 'You get'), ('🚫', 'You lose'), [('one small rate', 'no tax from the buyer', 'You pay one small rate, but you cannot take tax from the buyer.'), ('one return a year', 'no input credit', 'You file one return a year, but get no input credit.'), ('less paper', 'no sale of goods to other States', 'Less paper. But you cannot sell goods to other States.')], ca=GR, cb=RD),
 quiz('Under reverse charge, GST is paid by the:', ['supplier', 'recipient', 'transporter only', 'bank'], 1, 'And he pays it in cash, not from credit.'),
 remember('Reverse charge: the buyer pays, in cash', 'Composition: 1, 5, 6%', 'Composition: bill of supply, no tax invoice'))

lesson(I3B + 'registration-under-gst-liability-aggregate-turnover-and-gstin', 'GST Registration',
 bars('When must you register?', [('Goods (most States)', 40, '₹40 lakh', 'For goods, in most States: above 40 lakh.'), ('Services', 20, '₹20 lakh', 'For services: above 20 lakh.'), ('Services, special States', 10, '₹10 lakh', 'For services in some special States: above 10 lakh.')], note='Limits differ in a few States; selling goods to another State: at any turnover'),
 raw('Read a GSTIN', ['A G S T I N has 15 places. The first two are the State. 32 is Kerala.', 'The next ten are your PAN.', 'Then the number of your registration in that State, the letter Z, and a check digit.'],
  [(0, R(16, 30, 44, 48, BL, 8) + tx(38, 54, '32', 20, WH) + tx(38, 96, 'State', 13, BL)), (1, R(64, 30, 194, 48, OR, 8) + tx(161, 54, 'ABCDE1234F', 20, WH) + tx(161, 96, 'PAN', 13, OR)), (2, R(262, 30, 82, 48, GR, 8) + tx(303, 54, '1 Z 5', 20, WH) + tx(303, 96, 'no., Z, check', 12, GR))], 116),
 quiz('A dealer has shops in Kerala and Tamil Nadu with one PAN. He needs:', ['one GSTIN', 'two GSTINs', 'three', 'none'], 1, 'Registration is State by State.'),
 remember('State-wise registration', 'Turnover: all India, one PAN', 'GSTIN: 15 = 2 + 10 + 3'))

lesson(I3B + 'value-of-taxable-supply-and-transaction-value', 'Value for GST',
 board('What is the value?', ('Price 1,000, packing 50, late fee 20, discount on bill 70', 'The price is 1,000, packing 50, late fee 20, and a discount of 70 is on the bill.'), [('1,000 + 50 + 20 = 1,070', 'Add packing and the late fee: 1,070.'), ('1,070 − 70', 'Take away the discount shown on the bill.'), ('Value = ₹1,000', 'The value is 1,000. G S T is on this.')]),
 versus('In or out?', ('➕', 'Add'), ('➖', 'Leave out'), [('packing, commission', 'GST itself', 'Add packing and commission. Leave out G S T itself.'), ('interest for late payment', 'discount on the bill', 'Add interest for late payment. Leave out the discount on the bill.'), ('subsidy from a private body', 'subsidy from the government', 'Add a price-linked subsidy from a private body. Leave out one from the government.')], ca=OR, cb=GR),
 quiz('Which is NOT part of the value for GST?', ['Packing charges', 'Late payment interest', 'Government subsidy', 'Commission'], 2, 'Central and State subsidies are left out.'),
 remember('Value = price really paid', 'Buyer and seller not related', 'Other taxes: in, GST: out'))

lesson(I3B + 'tax-invoice-credit-and-debit-notes-accounts-and-e-way-bill', 'Invoice and E-way Bill',
 cards('Which paper?', [('🧾', 'Tax invoice', 'taxable sale', 'Tax invoice: for a taxable sale.'), ('📃', 'Bill of supply', 'exempt goods, composition', 'Bill of supply: for exempt goods, or a composition dealer.'), ('🟢', 'Credit note', 'you charged too much', 'Credit note: you charged too much, or goods came back.'), ('🔴', 'Debit note', 'you charged too little', 'Debit note: you charged too little.')]),
 raw('E-way bill: a ticket for goods', ['Goods worth more than 50,000 go by truck.', 'They need an e-way bill. It is made online before the journey.', 'It is valid for one day for each 200 kilometres.'],
  [(0, em(60, 50, '🚚', 46) + tx(64, 94, 'above ₹50,000', 13, OR)), (1, arr(96, 50, 200, 50, INK, 3) + em(148, 28, '📱', 26) + em(236, 50, '🏁', 34)), (2, tx(230, 94, '200 km = 1 day', 15, GR))], 116),
 quiz('A buyer returns part of the goods. The seller gives a:', ['debit note', 'credit note', 'new tax invoice', 'delivery challan'], 1, 'It lowers the tax.'),
 remember('Goods: 3 copies, services: 2 copies', 'E-way bill: above ₹50,000', 'Keep records for 72 months'))

lesson(I3B + 'payment-of-tax-and-gst-returns', 'Paying GST',
 cards('Three purses', [('💵', 'Cash ledger', 'money you put in', 'Cash ledger: the money you put in.'), ('🎟️', 'Credit ledger', 'tax already paid on purchases', 'Credit ledger: tax you already paid on purchases.'), ('📕', 'Liability', 'what you owe', 'Liability ledger: what you owe.')], cols=3),
 board('How much cash?', ('Tax on sales 18,000, credit 13,000, late fee 100', 'Tax on sales is 18,000, input credit 13,000, and a late fee of 100.'), [('18,000 − 13,000 = 5,000', 'Take away the credit: 5,000 is left.'), ('Late fee 100: only in cash', 'A late fee can be paid only in cash.'), ('Cash = ₹5,100', 'So pay 5,100 in cash.')]),
 timeline('Every month', [('11th', 'GSTR-1', 'list of your sales', 'By the 11th: G S T R 1, the list of sales.'), ('14th', 'GSTR-2B', 'made for you: your credit', 'On the 14th: G S T R 2 B, made by the system, shows your credit.'), ('20th', 'GSTR-3B', 'pay the tax', 'By the 20th: G S T R 3 B, and pay.')]),
 quiz('Interest and late fee can be paid from:', ['credit ledger', 'cash ledger only', 'either', 'bank loan'], 1, 'Credit pays only output tax.'),
 remember('GSTR-1: sales, GSTR-3B: pay', 'Credit: only for output tax', 'Late: 18% interest a year'))

lesson(I3B + 'exemptions-from-gst-and-their-effect-on-credit', 'Exempt and Zero-rated',
 versus('Both have no tax. But…', ('🥬', 'Exempt'), ('✈️', 'Zero-rated'), [('fresh vegetables', 'exports, supply to SEZ', 'Fresh vegetables are exempt. Exports are zero-rated.'), ('no input credit', 'credit comes back', 'Exempt: you get no input credit. Zero-rated: the credit comes back to you.')], ca=OR, cb=GR),
 board('Share the credit', ('Credit 10,000. Sales: taxable 80, exempt 20', 'The common credit is 10,000. Taxable sales are 80 and exempt sales 20.'), [('Exempt share = 20%', 'The exempt share is 20%.'), ('Give up 2,000', 'Give up 2,000.'), ('Usable credit = ₹8,000', 'You can use 8,000.')]),
 cards('Often exempt', [('🏥', 'Health', 'doctor, hospital care', 'Care by a doctor or hospital.'), ('🏫', 'School', 'teaching by a school', 'Teaching by a school.'), ('🌾', 'Farming', 'work on the farm', 'Work on the farm.'), ('🏠', 'House rent', 'for living, to a person', 'A house given on rent for living, to an ordinary person.')]),
 quiz('An exporter pays GST on inputs. He can:', ['forget it', 'get a refund', 'add it to the price only', 'pay it twice'], 1, 'Exports are zero-rated.'),
 remember('Exempt: no tax, no credit', 'Zero-rated: no tax, credit back', 'Rule 42: share the common credit'))

# ------------------------------------------------ INCOME TAX
lesson(I3 + 'income-under-the-head-salaries', 'Income from Salary',
 flow('From payslip to tax', [('💼', 'Basic + DA', 'fully taxed', 'Basic pay and D A: fully taxed.'), ('🏠', 'Allowances', 'some are partly free: HRA', 'Allowances: some are partly free, like H R A in the old regime.'), ('🚗', 'Perks', 'house, car: put a value', 'Perks, like a house or a car: put a value on them.'), ('➖', 'Standard deduction', '₹75,000 new regime, ₹50,000 old', 'Take away the standard deduction: 75,000 in the new regime, 50,000 in the old.')]),
 board('HRA: the lowest of three', ('Basic 40,000, HRA 18,000, rent 15,000, Delhi', 'A month: basic pay 40,000, H R A 18,000, rent 15,000, in Delhi.'), [('Real HRA = 18,000', 'One: the real H R A, 18,000.'), ('50% of basic = 20,000', 'Two: 50% of basic in a big metro city, 20,000.'), ('Rent − 10% of basic = 11,000', 'Three: rent minus 10% of basic, 11,000.'), ('Free = 11,000, taxed = 7,000', 'The lowest is free: 11,000. The other 7,000 is taxed.')]),
 quiz('Pension from a former employer is taxed as:', ['salary', 'other sources', 'capital gain', 'exempt always'], 0, 'Family pension goes under other sources.'),
 remember('No employer–employee, no salary head', 'HRA: least of three, old regime only', 'Taxed when due or received, whichever is first'), also=[S7 + 'exempt-income-and-income-from-salaries'])

lesson(I3 + 'profits-and-gains-of-business-or-profession-expenses-and-depreciation', 'Business Income',
 versus('Can you deduct it?', ('✅', 'Yes'), ('🚫', 'No'), [('rent, wages, repairs of the shop', 'your own house rent', 'Rent and wages of the shop, yes. Your own house rent, no.'), ('interest on a business loan', 'income tax', 'Interest on a business loan, yes. Income tax, no.'), ('paid by bank', 'over ₹10,000 a day in cash to one person', 'Pay by bank. More than 10,000 in cash to one person in a day is not allowed.')], ca=GR, cb=RD),
 raw('A block is one basket', ['Put all machines with the same rate into one basket.', 'Add what you buy. Take away the money from what you sell.', 'Then take the depreciation on what is left in the basket.'],
  [(0, R(110, 40, 140, 70, mix(OR, .7), 14, OR, 3) + ''.join(em(140 + 40 * i, 74, '⚙️', 28) for i in range(3)) + tx(180, 128, 'block: 15%', 14, OR)), (1, arr(40, 56, 102, 66, GR, 4) + tx(52, 38, '+ bought', 14, GR) + arr(258, 66, 320, 56, RD, 4) + tx(306, 38, '− sold', 14, RD)), (2, tx(180, 158, 'depreciation on the balance', 16, INK))], 178),
 board('Half year rule', ('Machine ₹1,00,000 bought and used from 1 December', 'A machine of 1 lakh is bought and used from 1 December.'), [('Used less than 180 days', 'It is used for less than 180 days in the year.'), ('Half the rate: 7.5%', 'So take half the rate: 7.5%.'), ('Depreciation = ₹7,500', 'The depreciation is 7,500.')]),
 quiz('Rate of depreciation on general plant and machinery is:', ['10%', '15%', '25%', '40%'], 1, 'Buildings 10%, computers 40%, intangibles 25%.'),
 remember('Block, not each machine', 'Under 180 days: half', 'No TDS cut → part of the expense is lost'), also=[S7 + 'computing-income-from-business-or-profession'])

lesson(I3 + 'income-from-other-sources-residuary-head-winnings-and-gifts', 'Other Sources and Gifts',
 raw('The last basket', ['An income comes. Is it salary, house, business or capital gain?', 'If it fits none of the four, it goes to the last basket: other sources. Like bank interest, dividend and lottery.'],
  [(0, ''.join(R(12 + 84 * i, 20, 78, 50, c, 9) + tx(51 + 84 * i, 45, a, 13, WH) for i, (a, c) in enumerate([('salary', BL), ('house', OR), ('business', GR), ('gain', PU)]))), (1, R(90, 92, 180, 46, INK, 12) + tx(180, 115, 'other sources', 17, WH) + tx(180, 156, 'interest, dividend, lottery', 14, MU))], 172),
 versus('A gift of money', ('👨‍👩‍👧', 'From a relative'), ('🧑', 'From a friend'), [('never taxed', 'free up to ₹50,000 a year', 'From a relative: never taxed. From friends: free up to 50,000 a year.'), ('any amount', '₹60,000 → all 60,000 taxed', 'From friends 60,000? Then the whole 60,000 is taxed, not only 10,000.')], ca=GR, cb=OR),
 cards('Free from anyone', [('💍', 'Marriage', 'your own', 'Gifts at your own marriage.'), ('📜', 'Will', 'inheritance', 'What you get by a will.')]),
 quiz('Lottery winnings are taxed at:', ['5%', '10%', '20%', '30%'], 3, 'Flat 30% plus cess, with no deduction for tickets.'),
 remember('Residuary head = the last basket', 'Over ₹50,000: the whole amount', 'Lottery: 30% flat'))

lesson(I3 + 'deductions-computation-of-tax-liability-and-choice-of-tax-regime', 'Old or New Regime?',
 versus('Two roads', ('🛣️', 'Old regime'), ('🚄', 'New regime'), [('higher rates', 'lower rates', 'The old one has higher rates. The new one, lower rates.'), ('80C, 80D, HRA allowed', 'most of these not allowed', 'The old one allows 80 C, 80 D and H R A. The new one does not allow most of them.'), ('you must choose it', 'default', 'The new one is the default. You must choose the old one.')], ca=OR, cb=BL),
 flow('How a slab works', [('🪜', 'First step', 'no tax', 'The first part of income: no tax.'), ('🪜', 'Next step', 'small rate, only on that part', 'The next part: a small rate, only on that part.'), ('🪜', 'Higher step', 'higher rate, only on that part', 'The higher part: a higher rate, only on that part.'), ('➕', 'Add 4% cess', 'on the tax', 'Then add 4% cess on the tax.')]),
 cards('Old regime deductions', [('🐷', '80C', 'PF, LIC, tuition: ₹1.5 lakh', '80 C: P F, L I C and tuition fees, up to 1.5 lakh.'), ('🩺', '80D', 'health insurance', '80 D: health insurance.'), ('🎓', '80E', 'interest on education loan', '80 E: interest on an education loan.'), ('🤲', '80G', 'donation', '80 G: donation.')]),
 quiz('If your income goes a little above a slab limit:', ['all income is taxed at the higher rate', 'only the part above is taxed at the higher rate', 'tax becomes zero', 'nothing changes'], 1, 'Each slab taxes only its own part.'),
 remember('Slab: only the part above', 'Deductions cannot make a loss', 'Slabs change by Finance Act: check the year'))

# ------------------------------------------------ COMPANY LAW
lesson(I2 + 'prospectus-and-allotment-of-securities', 'Prospectus and Allotment',
 cards('Kinds of prospectus', [('🐟', 'Red herring', 'price or number not yet fixed', 'Red herring: the price or number of shares is not yet fixed.'), ('🗄️', 'Shelf', 'one paper, many issues in a year', 'Shelf: one paper for many issues in a year.'), ('📄', 'Abridged', 'short form, with the application', 'Abridged: the short form, given with the application.'), ('🔁', 'Deemed', 'shares sold through a middleman', 'Deemed: when shares are sold to the public through a middleman.')]),
 flow('A public issue', [('📜', 'File with the Registrar', 'issue within 90 days', 'File the prospectus, and issue it within 90 days.'), ('💳', 'People apply', 'at least 5% with the form', 'People apply, with at least 5% of the face value.'), ('📊', '90% must come', 'minimum subscription', 'At least 90% of the issue must come.'), ('✉️', 'Allot or refund', '', 'Then allot the shares, or give the money back.')]),
 raw('Private placement', ['Offer to not more than 200 people in a year, for each kind of security.', 'Allot in 60 days.', 'If not, return the money in the next 15 days. After that pay 12% interest.'],
  [(0, em(50, 46, '👥', 40) + tx(50, 88, '≤ 200', 16, BL)), (1, arr(86, 46, 160, 46, INK, 3) + tx(124, 30, '60 days', 13, GR) + em(190, 46, '📜', 34)), (2, arr(214, 46, 276, 46, RD, 3) + tx(246, 30, '+15', 13, RD) + em(310, 46, '💸', 34) + tx(300, 88, 'or 12%', 15, RD))], 108),
 quiz('A prospectus without a fixed price is called:', ['shelf', 'red herring', 'abridged', 'deemed'], 1, 'The price comes by book building.'),
 remember('Prospectus: valid 90 days', 'Minimum subscription: 90%', 'Private placement: 200 people'))

lesson(I2 + 'foreign-exchange-management-act-1999', 'FEMA',
 versus('Two accounts', ('🛍️', 'Current'), ('🏗️', 'Capital'), [('daily life: trade, travel, study', 'house, shares, loan abroad', 'Current: trade, travel, study. Capital: a house, shares or a loan abroad.'), ('free, unless stopped', 'only as allowed', 'Current is free unless it is stopped. Capital only as allowed.')], ca=GR, cb=OR),
 raw('Who is a resident in India?', ['Count the days in the last financial year. More than 182 days in India: a resident.', 'But if you go abroad for a job, you become a non-resident from the day you leave.'],
  [(0, R(20, 30, 320, 32, mix(MU, .7), 6) + R(20, 30, 162, 32, GR, 6) + tx(100, 46, 'more than 182 days', 13, WH) + tx(100, 80, 'resident', 15, GR)), (1, em(318, 104, '✈️', 32) + tx(170, 108, 'leaves for a job: non-resident', 13, OR))], 134),
 versus('Old law and new law', ('👮', 'FERA 1973'), ('💱', 'FEMA 1999'), [('crime: jail', 'civil: money penalty', 'Under FERA it was a crime, with jail. Under FEMA it is civil: a money penalty.'), ('control', 'manage', 'FERA was to control. FEMA is to manage.')], ca=RD, cb=GR),
 quiz('Under the Liberalised Remittance Scheme a resident person can send abroad in a year up to:', ['$50,000', '$1,00,000', '$2,50,000', 'no limit'], 2, 'For allowed current and capital purposes.'),
 remember('Current: free, capital: controlled', 'Penalty: up to 3 times the sum', 'Only through an authorised person'), also=[S6 + 'foreign-exchange-management-act-current-and-capital-account-transactions'])

lesson(I2 + 'declaration-and-payment-of-dividend', 'Dividend: Dates to Know',
 timeline('Count the days', [('Day 0', 'Declared at the AGM', 'board proposes; members agree', 'Day zero: declared at the A G M.'), ('Day 5', 'Money in a separate bank account', '', 'In 5 days: put the money in a separate bank account.'), ('Day 30', 'Pay all members', '', 'In 30 days: pay all members.'), ('Day 37', 'Unpaid account', 'move what is not claimed', 'In the next 7 days: move what is not claimed to the unpaid account.'), ('7 years', 'IEPF', 'the government’s investor fund', 'After 7 years: it goes to the I E P F.')]),
 flow('From where can it be paid?', [('1️⃣', 'Profit of this year', 'after depreciation and old losses', 'From this year’s profit, after depreciation and old losses.'), ('2️⃣', 'Old profits', 'free reserves, with limits', 'From old profits in free reserves, with limits.'), ('🚫', 'Never from capital', '', 'Never from capital.')], arrows=False),
 quiz('Can members raise the final dividend above what the board proposed?', ['Yes', 'No, they can only lower it', 'Only by special resolution', 'Only with SEBI’s consent'], 1, 'They can reduce it or reject it.'),
 remember('5, 30, +7, 7 years', 'Interim: by the board alone', 'Late: jail up to 2 years, 18% interest'))

lesson(I2 + 'accounts-of-companies-audit-and-auditors', 'The Auditor',
 raw('Five years at a time', ['The auditor is chosen at one A G M, and stays till the end of the sixth A G M. That is five years.', 'In listed and other big companies, one person can do only one term.', 'A firm can do two terms, ten years. Then a rest of five years.'],
  [(0, ''.join(C(30 + 60 * i, 34, 11, BL) + tx(30 + 60 * i, 34, str(i + 1), 12, WH) for i in range(6)) + ''.join(L(42 + 60 * i, 34, 78 + 60 * i, 34, BL, 4) for i in range(5)) + tx(180, 62, '1st AGM → 6th AGM', 14, BL)), (1, em(50, 100, '🧑', 28) + R(80, 86, 90, 28, OR, 6) + tx(125, 100, '5 years', 13, WH)), (2, em(50, 142, '🏢', 28) + R(80, 128, 90, 28, GR, 6) + R(174, 128, 90, 28, GR, 6) + tx(125, 142, '5 years', 13, WH) + tx(219, 142, '5 years', 13, WH) + R(270, 128, 74, 28, mix(MU, .6), 6) + tx(307, 142, 'rest 5', 12, INK))], 172),
 cards('In and out', [('🎂', 'First auditor', 'by the board in 30 days', 'The first auditor: by the board in 30 days.'), ('🚪', 'Removal', 'special resolution + Centre’s approval', 'Removal before time: a special resolution, and approval of the Central Government.'), ('🚨', 'Fraud', '₹1 crore or more: tell the Centre', 'Fraud of one crore or more: tell the Central Government.'), ('📚', 'Books', 'keep for 8 years', 'Books: keep for 8 years.')]),
 quiz('Who cannot be the auditor of a company?', ['A CA in practice', 'An officer of the company', 'A firm of CAs', 'An LLP of CAs'], 1, 'He must be free from the company.'),
 remember('1st to 6th AGM = 5 years', 'Person 1 term, firm 2 terms', 'Limit: 20 companies for one auditor'), also=[S2 + 'dividends-accounts-and-auditors'])

lesson(I2 + 'acceptance-of-deposits-and-registration-of-charges', 'Deposits and Charges',
 versus('Is it a deposit?', ('✅', 'Deposit'), ('🚫', 'Not a deposit'), [('money from the public for interest', 'loan from a bank', 'Money from the public is a deposit. A bank loan is not.'), ('share money kept too long', 'loan from a director, his own money', 'Share money kept too long becomes a deposit. A director’s own money is not.')], ca=OR, cb=GR),
 raw('A charge is a tag on property', ['A company takes a loan, and gives its factory as security.', 'It must tell the Registrar in 30 days. The factory now has a tag, and all can see it.', 'No tag? If the company closes, the bank loses its special right. But the loan is still due.'],
  [(0, em(60, 56, '🏦', 40) + arr(94, 46, 186, 46, GR, 4) + tx(140, 30, 'loan', 13, GR) + em(226, 56, '🏭', 46)), (1, em(262, 30, '🏷️', 28) + tx(294, 92, '30 days: ROC', 13, OR)), (2, tx(180, 122, 'no tag → security lost, debt stays', 15, RD))], 144),
 cards('Fixed or floating', [('📌', 'Fixed', 'on one thing: a building', 'Fixed charge: on one thing, like a building.'), ('🎈', 'Floating', 'on stock that keeps changing', 'Floating charge: on stock that keeps changing. It becomes fixed when the company closes.')]),
 quiz('If a charge is not registered:', ['the loan is cancelled', 'the liquidator can ignore the security', 'the company closes', 'nothing happens'], 1, 'The debt remains, but the security fails.'),
 remember('Charge: tell the ROC in 30 days', 'Share money: 60 days + 15, then a deposit', 'Floating → fixed = crystallisation'), also=[S2 + 'membership-debentures-deposits-and-charges'])

lesson(I2 + 'companies-incorporated-outside-india', 'Foreign Companies',
 raw('When does it become a “foreign company”?', ['The company was born outside India.', 'It has a place of work in India, even online.', 'And it does business here. Then the Companies Act rules apply.'],
  [(0, em(60, 50, '🌍', 42) + tx(60, 92, 'born outside', 13, BL)), (1, arr(94, 50, 146, 50, INK, 3) + em(180, 50, '🏢', 40) + tx(180, 92, 'office or website', 13, OR)), (2, arr(212, 50, 264, 50, INK, 3) + em(300, 50, '🛒', 40) + tx(300, 92, 'business here', 13, GR))], 114),
 cards('What must it do?', [('📂', 'File papers', 'in 30 days', 'File its papers with the Registrar in 30 days.'), ('📒', 'Accounts', 'every year', 'File accounts of its Indian business every year.'), ('🏷️', 'Show its name', 'and its country', 'Show its name and its country on its office.'), ('🇮🇳', '50% Indian owned?', 'follow rules like an Indian company', 'If Indians own 50% or more, it follows rules like an Indian company.')]),
 quiz('A foreign company that does not file its papers:', ['has void contracts', 'cannot sue in India on its contracts', 'is closed at once', 'pays no tax'], 1, 'Its contracts are valid, but it cannot go to court on them.'),
 remember('Sections 379 to 393', '30 days to file', 'Place of business: also electronic'))

# ------------------------------------------------ ACCOUNTING
lesson(I1 + 'presentation-and-disclosure-based-accounting-standards', 'AS: What to Show',
 cards('Number and name', [('📜', 'AS 1', 'which methods we used', 'A S 1: which methods we used.'), ('💧', 'AS 3', 'cash flow', 'A S 3: cash flow.'), ('🍰', 'AS 17', 'results by segment', 'A S 17: results by segment.'), ('👪', 'AS 18', 'deals with related parties', 'A S 18: deals with related parties.'), ('💹', 'AS 20', 'earnings per share', 'A S 20: earnings per share.'), ('🚪', 'AS 24', 'a business being closed', 'A S 24: a business being closed.')], cols=3),
 board('EPS', ('Profit ₹90,000, preference dividend ₹10,000. 6,000 shares, 4,000 more after 6 months', 'The profit is 90,000, preference dividend 10,000. There were 6,000 shares, and 4,000 more came after 6 months.'), [('For owners: 90,000 − 10,000 = 80,000', 'For equity owners: 80,000.'), ('Shares: 6,000 + 4,000 × 6/12 = 8,000', 'Average shares: 6,000 plus half of 4,000, that is 8,000.'), ('EPS = ₹10', 'E P S is 10 rupees.')]),
 quiz('Which is a related party?', ['Your bank', 'A company run by the director’s wife', 'A big customer', 'The government'], 1, 'Close relatives of key managers count.'),
 remember('Basic: real shares, diluted: possible shares too', 'Segment: 10% test', 'Going concern, consistency, accrual: AS 1'))

lesson(I1 + 'financial-statements-of-companies-under-schedule-iii', 'Schedule III',
 raw('Current or non-current?', ['Ask one question: will it become cash, or be paid, within 12 months?', 'Yes: current. Like stock, debtors and creditors.', 'No: non-current. Like a building or a five year loan.'],
  [(0, R(60, 10, 240, 42, INK, 12) + tx(180, 32, 'within 12 months?', 17, WH)), (1, arr(130, 56, 92, 86, GR, 4) + tx(96, 66, 'yes', 13, GR) + R(16, 90, 152, 60, GR, 12) + tx(92, 110, 'Current', 16, WH) + tx(92, 132, 'stock, debtors', 12.5, WH)), (2, arr(230, 56, 268, 86, OR, 4) + tx(268, 66, 'no', 13, OR) + R(192, 90, 152, 60, OR, 12) + tx(268, 110, 'Non-current', 16, WH) + tx(268, 132, 'building, long loan', 12.5, WH))], 168),
 layers('Order in the balance sheet', [('Equity', 'share capital, reserves', 'First, equity: share capital and reserves.'), ('Non-current liab.', 'long loans', 'Then long loans.'), ('Current liab.', 'creditors, short loans', 'Then creditors and short loans.'), ('Non-current assets', 'buildings, machines', 'On the other side, buildings and machines.'), ('Current assets', 'stock, debtors, cash', 'And stock, debtors and cash.')]),
 quiz('The part of a long loan payable next year is shown as:', ['non-current', 'current liability', 'equity', 'asset'], 1, 'It is due within 12 months.'),
 remember('12 months or the operating cycle', 'Statement of profit and loss: Part II', 'Expenses over 1% of revenue: show apart'))

lesson(I1 + 'leases-intangible-assets-and-impairment-of-assets', 'Lease, Brand, Impairment',
 versus('Rent or buy in disguise?', ('🔑', 'Operating lease'), ('🏷️', 'Finance lease'), [('use for some time', 'use for most of its life', 'Operating: you use it for some time. Finance: for most of its life.'), ('asset in the owner’s books', 'asset in the user’s books', 'In an operating lease it stays in the owner’s books. In a finance lease, in the user’s.'), ('hotel room', 'machine for its whole life', 'Like a hotel room. Like a machine for its whole life.')]),
 board('Has it lost value?', ('Book value 100. Sell now 70, use it 80', 'A machine is 100 in the books. You can sell it for 70. If you use it, it will earn 80.'), [('Take the higher: 80', 'Take the higher of the two: 80.'), ('100 − 80', 'Compare with 100.'), ('Impairment loss = 20', 'The loss is 20.')]),
 flow('Making a new medicine', [('🔬', 'Research', 'looking for ideas: expense', 'Research: looking for ideas. Write it off as an expense.'), ('🧪', 'Development', 'it works, we can sell it: asset', 'Development: it works, and we can sell it. Now it can be an asset.')]),
 quiz('Money spent to build a brand inside the company is:', ['an asset', 'an expense', 'a reserve', 'a loan'], 1, 'AS 26 does not allow self-made brands as assets.'),
 remember('AS 19 lease, AS 26 intangibles, AS 28 impairment', 'Recoverable = higher of the two', 'Research: expense'))

lesson(I1 + 'employee-benefits-provisions-and-contingencies', 'Provision or Contingency?',
 flow('Three questions', [('1️⃣', 'Is there a duty now?', 'from something past', 'One: is there a duty now, from something past?'), ('2️⃣', 'Will money probably go out?', '', 'Two: will money probably go out?'), ('3️⃣', 'Can you estimate it?', 'yes to all: PROVISION', 'Three: can you estimate it? If yes to all three, make a provision.')]),
 bars('How likely is it?', [('Probable', 80, 'provision', 'Probable: make a provision.'), ('Possible', 45, 'only a note', 'Possible: only tell it in a note. This is a contingent liability.'), ('Remote', 8, 'nothing', 'Remote: do nothing.')]),
 versus('Two kinds of retirement plans', ('🐷', 'Defined contribution'), ('🎯', 'Defined benefit'), [('company pays a fixed sum: PF', 'company promises the end sum: gratuity', 'P F: the company pays a fixed sum. Gratuity: it promises the final sum.'), ('risk on the worker', 'risk on the company', 'In the first the risk is on the worker. In the second, on the company.')]),
 quiz('A court case may be lost, but the lawyer says it is only possible. The company should:', ['make a provision', 'disclose it in a note', 'ignore it', 'record income'], 1, 'Possible means disclosure only.'),
 remember('AS 29: provision; AS 15: employees', 'Probable → provision, possible → note', 'Contingent asset: do not record'))

lesson(I1 + 'revenue-recognition-and-construction-contracts', 'When is it a Sale?',
 raw('Three moments. Which one?', ['The order comes. Not yet a sale.', 'The goods go, and the risk goes with them. Now it is a sale.', 'The money may come later. It does not matter, if you are sure to get it.'],
  [(0, em(50, 50, '📞', 34) + tx(50, 86, 'order', 13, MU) + tx(50, 108, '✗', 18, RD)), (1, arr(78, 50, 144, 50, INK, 3) + em(180, 50, '🚚', 38) + tx(180, 86, 'risk passes', 13, GR) + tx(180, 108, '✓ sale', 17, GR)), (2, arr(214, 50, 280, 50, INK, 3) + em(312, 50, '💵', 34) + tx(312, 86, 'money', 13, MU))], 126),
 board('A bridge half done', ('Price 100. Spent 40. Still to spend 40', 'The price of the bridge is 100. We have spent 40. Another 40 is still needed.'), [('Done = 40 ÷ 80 = 50%', 'The work done is 40 by 80, that is 50%.'), ('Revenue = 50% of 100 = 50', 'So revenue is 50.'), ('Profit now = 50 − 40 = 10', 'The profit now is 10.')]),
 cards('Other incomes', [('🏦', 'Interest', 'day by day', 'Interest: day by day.'), ('📈', 'Dividend', 'when you get the right to it', 'Dividend: when you get the right to it.'), ('📚', 'Royalty', 'as the agreement says', 'Royalty: as the agreement says.')], cols=3),
 quiz('A contract will surely make a loss. You should record the loss:', ['at the end', 'bit by bit', 'fully, at once', 'never'], 2, 'AS 7: expected loss at once.'),
 remember('AS 9 revenue, AS 7 contracts', 'Risk passes = sale', 'Expected loss: at once'))

lesson(I1 + 'foreign-exchange-government-grants-taxes-on-income-and-events-after-the-balance-sheet-date', 'Foreign Exchange and Deferred Tax',
 board('A bill in dollars', ('Bought for $1,000 at ₹80. On 31 March: ₹85', 'You buy goods for 1,000 dollars, when a dollar is 80. On 31 March it is 85.'), [('First: 1,000 × 80 = 80,000', 'First you write 80,000.'), ('Now you owe: 1,000 × 85 = 85,000', 'Now you owe 85,000.'), ('Exchange loss = ₹5,000', 'The loss is 5,000.')]),
 raw('Why deferred tax?', ['Your books show a profit of 100. The tax office sees only 60, because it allows more depreciation now.', 'So you pay less tax today. But later you will pay more.', 'Keep this in mind in the books. It is a deferred tax liability.'],
  [(0, R(20, 20, 150, 50, BL, 10) + tx(95, 36, 'my books', 13, WH) + tx(95, 56, '100', 18, WH) + R(190, 20, 150, 50, OR, 10) + tx(265, 36, 'tax office', 13, WH) + tx(265, 56, '60', 18, WH)), (1, tx(180, 98, 'less tax now, more later', 16, INK)), (2, R(70, 116, 220, 38, RD, 10) + tx(180, 136, 'tax on 40 = DTL', 16, WH))], 172),
 cards('Government grant for a machine', [('➖', 'Way 1', 'cut it from the cost', 'Way one: take it away from the cost of the machine.'), ('📅', 'Way 2', 'keep it, show a part each year', 'Way two: keep it as deferred income, and show a part each year.')]),
 quiz('Which is a monetary item?', ['Building', 'Stock', 'A debtor in dollars', 'Machine'], 2, 'Money to be received: use the closing rate.'),
 remember('AS 11 forex, AS 12 grants, AS 22 taxes, AS 4 later events', 'Monetary: closing rate', 'Permanent difference: no deferred tax'))

lesson(I1 + 'amalgamation-and-internal-reconstruction', 'Amalgamation',
 versus('Two kinds', ('💍', 'Merger'), ('🛒', 'Purchase'), [('two become one, like a marriage', 'one buys the other', 'A merger is like a marriage. In a purchase, one buys the other.'), ('all assets at book value', 'can be at fair value', 'In a merger, book values. In a purchase, fair values can be used.'), ('no goodwill', 'goodwill or capital reserve', 'No goodwill in a merger. In a purchase, goodwill or capital reserve.')], ca=GR, cb=OR),
 board('Purchase: goodwill', ('Pays 500. Assets 700, liabilities 260', 'It pays 500. The assets are worth 700, and liabilities 260.'), [('Net assets = 700 − 260 = 440', 'Net assets are 440.'), ('500 − 440', 'It pays 500.'), ('Goodwill = 60', 'Goodwill is 60. If it paid less, it would be capital reserve.')]),
 raw('Internal reconstruction: a wound and a bandage', ['The company has big old losses. No one trusts its shares.', 'Owners agree to cut a 10 rupee share to 4.', 'The money saved wipes out the old losses. The company starts fresh, with no new company.'],
  [(0, em(60, 50, '🏚️', 42) + tx(60, 92, 'old losses', 13, RD)), (1, arr(94, 50, 150, 50, INK, 3) + tx(200, 42, '₹10 → ₹4', 20, OR) + tx(200, 68, 'per share', 12, MU)), (2, arr(248, 50, 278, 50, INK, 3) + em(312, 50, '🏢', 42) + tx(306, 92, 'fresh start', 13, GR))], 114),
 quiz('In a merger, holders of at least what share of equity must join the new company?', ['50%', '75%', '90%', '100%'], 2, 'One of the five conditions of AS 14.'),
 remember('AS 14: 5 conditions for a merger', 'Merger: pooling, purchase: purchase method', 'Paid more → goodwill'))

lesson(I1 + 'accounting-for-branches-including-foreign-branches', 'Branch Accounts',
 raw('Head office sends goods at a higher price', ['The cost is 100. Head office adds 25 and sends it at 125.', 'The branch thinks the cost is 125.', 'If this stock is not sold, the 25 is not real profit. Take it out. It is one fifth of 125.'],
  [(0, em(50, 50, '🏢', 40) + tx(50, 90, 'cost 100', 13, BL) + arr(84, 50, 160, 50, INK, 3) + tx(122, 34, '+25', 14, OR)), (1, em(200, 50, '🏪', 40) + tx(200, 90, 'price 125', 13, OR)), (2, R(244, 30, 100, 44, RD, 10) + tx(294, 46, 'loading', 12, WH) + tx(294, 63, '25/125 = 1/5', 13, WH))], 112),
 cards('Kinds of branches', [('🧒', 'Dependent', 'head office keeps the books', 'Dependent: head office keeps the books.'), ('🧑', 'Independent', 'keeps its own books', 'Independent: keeps its own books.'), ('🌍', 'Foreign', 'books in another money', 'Foreign: its books are in another money.')], cols=3),
 board('Goods on the way', ('Head office sent 50. Branch got only 42', 'Head office sent goods worth 50. The branch has got only 42 so far.'), [('Difference = 8', 'The difference is 8.'), ('Goods in transit = 8', 'Show 8 as goods in transit.')]),
 quiz('Goods are sent at cost plus 25%. The loading in the invoice price is:', ['1/4', '1/5', '1/3', '1/6'], 1, '25 on 125.'),
 remember('Cost + x% → x/(100 + x) of invoice', 'Goods in transit: received less than sent', 'Integral foreign branch: assets at old rate'))
