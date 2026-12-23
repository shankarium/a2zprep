from kit import *
S1, S2, S3, S4, S5, S6, S7 = (f'cs-executive-p{i}/' for i in range(1, 8))

# ------------------------------------------------ GENERAL LAWS
lesson(S1 + 'sources-of-law-and-schools-of-jurisprudence', 'Where Does Law Come From?',
 cards('Three springs', [('👣', 'Custom', 'old, certain, fair', 'Custom: an old practice that is certain and fair.'), ('⚖️', 'Precedent', 'what a higher court said', 'Precedent: what a higher court said before.'), ('🏛️', 'Legislation', 'made by Parliament', 'Legislation: made by Parliament.')], cols=3),
 raw('Which part of a judgment binds?', ['A judge says many things.', 'The reason for the decision binds lower courts. This is the ratio decidendi.', 'The extra remarks do not bind. They only guide. This is the obiter dicta.'],
  [(0, em(50, 60, '👨‍⚖️', 42)), (1, R(100, 14, 240, 42, GR, 10) + tx(220, 28, 'ratio decidendi', 15, WH) + tx(220, 46, 'the reason: binds', 12, WH)), (2, R(100, 66, 240, 42, mix(MU, .4), 10) + tx(220, 80, 'obiter dicta', 15, WH) + tx(220, 98, 'by the way: only guides', 12, WH))], 126),
 cards('What is law? Four answers', [('👑', 'Austin', 'command of the sovereign', 'Austin: law is the command of the sovereign.'), ('🌱', 'Savigny', 'grows from the people', 'Savigny: law grows from the people’s spirit.'), ('🏗️', 'Pound', 'social engineering', 'Pound: law is social engineering.'), ('🔺', 'Kelsen', 'a pyramid of norms', 'Kelsen: law is a pyramid of norms.')]),
 quiz('Which part of a judgment binds lower courts?', ['Obiter dicta', 'Ratio decidendi', 'Facts', 'Arguments'], 1, 'The reason for the decision.'),
 remember('Ratio binds, obiter guides', 'Austin: command', 'Supreme Court binds all: Article 141'))

lesson(S1 + 'civil-procedure-limitation-and-specific-relief', 'A Civil Case',
 flow('From paper to payment', [('📄', 'Plaint', 'the complaint', 'Plaint: the written complaint.'), ('✉️', 'Summons', 'court calls the other side', 'Summons: the court calls the other side.'), ('📝', 'Written statement', 'his answer: 30 days, more if allowed', 'Written statement: his answer in 30 days, or more if the court allows.'), ('❓', 'Issues, evidence', 'what is in dispute?', 'Issues and evidence.'), ('⚖️', 'Judgment, decree', '', 'Judgment and decree.'), ('💰', 'Execution', 'make him pay', 'Execution: make him pay.')]),
 versus('Two Latin friends', ('⏸️', 'Res sub judice'), ('🔚', 'Res judicata'), [('same case is still running', 'same case is already decided', 'Res sub judice: the same case is still running. Res judicata: it is already decided.'), ('second case must wait', 'second case is barred', 'So the second case must wait. Or, the second case is barred.')], ca=OR, cb=RD),
 bars('Do not sleep on your right', [('Money due by contract', 3, '3 years', 'Money due by a contract: 3 years.'), ('To get back land', 12, '12 years', 'To get back land: 12 years.'), ('By the government', 30, '30 years', 'A suit by the government: 30 years.')], note='After this time the court will not hear the case'),
 quiz('The same case between the same people is already decided. A new suit is barred by:', ['res sub judice', 'res judicata', 'limitation', 'estoppel'], 1, 'Section 11 of the Code of Civil Procedure.'),
 remember('Section 10: wait, section 11: barred', 'Delay can be excused in appeals, not suits', 'Specific performance: do what you promised'))

lesson(S1 + 'arbitration-conciliation-and-mediation', 'Settle Outside Court',
 cards('Three helpers', [('🧑‍⚖️', 'Arbitrator', 'he decides', 'The arbitrator hears both, and decides.'), ('🤝', 'Conciliator', 'he suggests', 'The conciliator suggests a way.'), ('🕊️', 'Mediator', 'he helps you talk', 'The mediator helps you talk. You decide.')], cols=3),
 flow('Arbitration', [('📜', 'Written agreement', 'a clause in the contract', 'It starts with a written agreement.'), ('🔢', 'Odd number', '1 or 3 arbitrators', 'The number must not be even. One or three.'), ('🗣️', 'Hearing', 'private, faster than court', 'The hearing is private.'), ('🏁', 'Award', 'works like a court decree', 'The award works like a court decree.')]),
 raw('The clause lives on', ['A contract has an arbitration clause.', 'The contract is broken or cancelled.', 'The clause still lives. You must still go to the arbitrator.'],
  [(0, R(60, 20, 110, 90, WH, 8, INK, 2) + ''.join(L(74, 36 + 12 * i, 156, 36 + 12 * i, LINE, 4) for i in range(3)) + R(70, 78, 90, 24, GR, 5) + tx(115, 90, 'arbitration', 12, WH)), (1, L(64, 24, 166, 72, RD, 5)), (2, arr(174, 90, 226, 90, GR, 4) + R(232, 74, 104, 32, GR, 8) + tx(284, 90, 'still alive', 15, WH))], 128),
 quiz('How many arbitrators are NOT allowed?', ['1', '2', '3', '5'], 1, 'The number cannot be even.'),
 remember('Arbitration Act: 1996, Mediation Act: 2023', 'Award set aside: only on narrow grounds', 'Section 34: apply in 3 months'))

lesson(S1 + 'stamp-duty-registration-and-transfer-of-property', 'Buying a House: Papers',
 flow('Three steps', [('✍️', 'Write the deed', 'sale deed', 'Write the sale deed.'), ('🏷️', 'Pay stamp duty', 'before or when you sign', 'Pay the stamp duty, before or when you sign.'), ('🏛️', 'Register', 'within 4 months', 'Register it within 4 months.')]),
 versus('Must you register?', ('✅', 'Must'), ('🙂', 'Your choice'), [('sale or gift of a house', 'a will', 'The sale or gift of a house must be registered. A will need not be.'), ('lease of a year or more', 'lease of less than a year', 'A lease of one year or more, yes. A shorter one, your choice.')], ca=RD, cb=GR),
 cards('Ways to transfer', [('💰', 'Sale', 'for a price', 'Sale: for a price.'), ('🏦', 'Mortgage', 'security for a loan', 'Mortgage: security for a loan.'), ('🔑', 'Lease', 'use, for rent', 'Lease: to use, for rent.'), ('🎁', 'Gift', 'no price', 'Gift: no price.')]),
 quiz('A house is in a court case. The owner sells it. The buyer:', ['gets it free of the case', 'is bound by the court’s decision', 'goes to jail', 'wins the case'], 1, 'Lis pendens, section 52.'),
 remember('Stamp duty: on the paper, not the deal', 'No stamp: not void, pay duty + penalty', 'Register within 4 months'))

# ------------------------------------------------ TAX
lesson(S7 + 'taxation-of-entities-individuals-firms-trusts-and-companies', 'Who Pays How Much?',
 cards('One rule for each', [('🧍', 'Person', 'slab: more income, higher rate', 'A person pays by slab.'), ('🤝', 'Firm, LLP', 'flat 30%', 'A firm or L L P: flat 30%.'), ('🏢', 'Company', 'flat rate, some lower options', 'A company: a flat rate, with some lower options.'), ('🛕', 'Trust', 'free, if used for charity', 'A charitable trust: free, if registered and the money is used for charity.')]),
 raw('No double tax for partners', ['The firm earns profit and pays tax on it.', 'The partner gets his share of the profit. It is free in his hands.', 'But the salary and interest he takes from the firm are taxed in his hands.'],
  [(0, em(60, 56, '🏢', 42) + tx(60, 98, 'pays 30%', 14, BL)), (1, arr(94, 40, 250, 40, GR, 4) + tx(172, 24, 'share of profit: free', 13, GR) + em(300, 56, '🧑', 42)), (2, arr(94, 74, 250, 74, OR, 4) + tx(172, 92, 'salary, interest: taxed', 13, OR))], 118),
 cards('MAT: no one goes free', [('📗', 'Book profit', 'high', 'Some companies show a high profit in their books.'), ('📕', 'Taxable income', 'almost zero', 'But by tax rules their income is almost zero.'), ('⚖️', 'MAT', '14% from tax year 2026-27', 'So the law says: pay a minimum tax on the book profit. It is 14% from the tax year 2026-27, with no credit later.')], cols=3),
 quiz('A partner’s share in the profit of the firm is:', ['taxed at 30%', 'exempt in his hands', 'taxed as salary', 'taxed as capital gain'], 1, 'The firm has already paid.'),
 remember('Firm: 30% flat', 'Partner’s share: free', 'MAT: 14%, a final tax from 2026-27', 'Rates change every year: check'))

lesson(S7 + 'customs-law-fundamentals', 'Customs Duty',
 raw('The value at the port', ['The price of the goods abroad is 1,000.', 'Add the freight, 100, and insurance, 20.', 'The assessable value is 1,120. Duty is on this.'],
  [(0, em(46, 50, '📦', 36) + tx(50, 86, '1,000', 15, BL)), (1, em(150, 50, '🚢', 40) + tx(150, 86, '+100', 15, OR) + em(222, 50, '🛡️', 30) + tx(222, 86, '+20', 15, PU)), (2, em(306, 50, '🏛️', 36) + tx(306, 86, '1,120', 17, GR) + tx(180, 116, 'price + freight + insurance = CIF', 14, INK))], 136),
 versus('Two papers', ('📥', 'Import'), ('📤', 'Export'), [('bill of entry', 'shipping bill', 'Import: a bill of entry. Export: a shipping bill.'), ('duty + IGST', 'mostly no duty', 'Import has duty and I G S T. Export mostly has no duty.')], ca=BL, cb=GR),
 cards('Special duties', [('🥊', 'Anti-dumping', 'if sold here too cheap', 'Anti-dumping duty: if goods are sold here too cheap.'), ('⚖️', 'Countervailing', 'if their government gave a subsidy', 'Countervailing duty: if their government gave a subsidy.'), ('🛟', 'Safeguard', 'if too much comes suddenly', 'Safeguard duty: if too much comes suddenly.'), ('↩️', 'Drawback', 'duty comes back on export', 'Drawback: duty comes back when you export.')]),
 quiz('The paper to be filed for imported goods is:', ['shipping bill', 'bill of entry', 'e-way bill', 'letter of credit'], 1, 'Shipping bill is for exports.'),
 remember('Customs Act 1962: how; Tariff Act 1975: how much', 'Value = CIF', 'Drawback: refund for exporters'))

# ------------------------------------------------ ECONOMIC LAWS
lesson(S6 + 'foreign-direct-investment-overseas-investment-and-external-commercial-borrowings', 'Money from Abroad',
 versus('Two gates for FDI', ('🚦', 'Automatic route'), ('🛂', 'Government route'), [('just invest, then report', 'ask first', 'Automatic: just invest, and report later. Government route: ask first.'), ('most sectors', 'some sectors, and land-border countries', 'Most sectors are automatic. Some sectors, and companies of land-border countries, must ask.')], ca=GR, cb=OR),
 cards('10% line in a listed company', [('🏭', '10% or more', 'FDI', '10% or more: F D I.'), ('📈', 'Below 10%', 'portfolio investment', 'Below 10%: portfolio investment.')]),
 flow('Tell the RBI', [('🆕', 'New shares: FC-GPR', 'in 30 days', 'New shares given: form F C G P R, in 30 days.'), ('🔄', 'Old shares sold: FC-TRS', 'in 60 days', 'Old shares sold: form F C T R S, in 60 days.')], arrows=False),
 cards('Not open to FDI', [('🎰', 'Gambling, lottery', '', 'Gambling and lottery.'), ('🎲', 'Chit fund, Nidhi', '', 'Chit funds and Nidhi companies.'), ('🚬', 'Cigarette making', '', 'Making cigarettes.'), ('🏘️', 'Real estate business', 'buying and selling land', 'Buying and selling land for profit.')]),
 quiz('A foreigner buys 12% of a listed Indian company. This is:', ['FPI', 'FDI', 'ECB', 'NRI deposit'], 1, '10% or more is FDI.'),
 remember('FC-GPR: issue, FC-TRS: transfer', 'ECB: loan from abroad, not for land deals', 'Land border: government route, but up to 10% without control is automatic (2026)'))

lesson(S6 + 'foreign-trade-policy-and-special-economic-zones', 'Exports and SEZ',
 raw('An island inside India', ['An S E Z is on Indian soil. But for trade it is like a foreign land.', 'Goods that go in come free of duty.', 'If the S E Z sells inside India, it is like an import, and duty is paid.'],
  [(0, R(16, 14, 328, 116, '#e6ecd9', 14) + tx(66, 34, 'India', 16, GR) + R(200, 40, 116, 70, WH, 10, PU, 3) + tx(258, 74, 'SEZ', 22, PU)), (1, arr(100, 64, 192, 64, GR, 4) + tx(146, 48, 'no duty', 13, GR)), (2, arr(192, 94, 100, 94, RD, 4) + tx(146, 112, 'duty', 13, RD))], 144),
 cards('Help for exporters', [('🎫', 'Advance Authorisation', 'raw material free of duty', 'Advance Authorisation: raw material free of duty.'), ('⚙️', 'EPCG', 'machines free of duty', 'E P C G: machines free of duty, if you export enough.'), ('↩️', 'RoDTEP', 'hidden taxes come back', 'Ro D T E P: hidden taxes come back.'), ('🆔', 'IEC', 'needed to import or export', 'I E C: the code you need to import or export. It is linked to your PAN.')]),
 quiz('Which code is needed to start importing or exporting?', ['TAN', 'IEC', 'DIN', 'ISIN'], 1, 'Importer Exporter Code, from DGFT.'),
 remember('FTDR Act 1992, SEZ Act 2005', 'FTP 2023: no end date', 'SEZ must earn net foreign exchange'))

lesson(S6 + 'foreign-contribution-regulation', 'FCRA',
 flow('How foreign gifts come in', [('📝', 'Register', 'valid for 5 years, then renew', 'First register. It is valid for 5 years.'), ('🏦', 'One gate', 'FCRA account, SBI New Delhi', 'Money comes only through one gate: the F C R A account at S B I, New Delhi.'), ('🎯', 'Use it for the stated work', 'office cost: at most 20%', 'Use it for the stated work. Not more than 20% for office cost.'), ('📊', 'Report every year', '', 'Report every year.')]),
 cards('Who cannot take it?', [('🗳️', 'Candidate', 'in an election', 'A candidate in an election.'), ('👨‍⚖️', 'Judge, officer', 'and MPs, MLAs', 'A judge, a government servant, an M P or M L A.'), ('📰', 'News', 'journalist, news company', 'A journalist or a news company.'), ('🚩', 'Political party', '', 'A political party.')]),
 quiz('An NGO gets foreign money. Can it pass it on to another NGO?', ['Yes, always', 'No, not after the 2020 change', 'Yes, up to half', 'Only to a school'], 1, 'Transfer was stopped in 2020.'),
 remember('FCRA: 2010, changed in 2020', 'SBI, New Delhi main branch', 'Office cost: 20%'))

lesson(S6 + 'consumer-protection-legal-metrology-and-real-estate-regulation', 'Consumer Protection',
 bars('Where to complain?', [('District', 50, 'up to ₹50 lakh', 'District Commission: up to 50 lakh paid.'), ('State', 120, '₹50 lakh–2 crore', 'State Commission: 50 lakh to 2 crore.'), ('National', 200, 'above ₹2 crore', 'National Commission: above 2 crore.')], note='By the price you paid; you can file online, near your home'),
 cards('Your six rights', [('🛡️', 'Safety', '', 'The right to safety.'), ('ℹ️', 'Know', '', 'To know.'), ('✌️', 'Choose', '', 'To choose.'), ('👂', 'Be heard', '', 'To be heard.'), ('💰', 'Redress', '', 'To get redress.'), ('📘', 'Learn', '', 'To consumer education.')], cols=3),
 raw('RERA: your money is locked', ['You pay a builder for a flat.', '70% of the money must stay in a separate bank account.', 'He can use it only for this project, and not for another one.'],
  [(0, em(50, 50, '🧑', 36) + arr(78, 50, 134, 50, GR, 4) + em(106, 30, '💰', 24)), (1, R(144, 24, 84, 52, OR, 10) + tx(186, 42, '🔒 70%', 17, WH) + tx(186, 62, 'locked', 12, WH)), (2, arr(234, 50, 284, 50, INK, 3) + em(314, 48, '🏗️', 40) + tx(290, 92, 'only this project', 13, GR))], 112),
 quiz('A false advertisement is stopped by:', ['RBI', 'CCPA', 'SEBI', 'CCI'], 1, 'Central Consumer Protection Authority. Even the film star can be fined.'),
 remember('Consumer Protection Act: 2019', 'RERA: 2016, 70% in a separate account', 'MRP includes all taxes'))

# ------------------------------------------------ SECURITIES
lesson(S5 + 'sebi-securities-appellate-tribunal-and-investor-grievance-redressal', 'SEBI and SAT',
 cards('Three jobs of SEBI', [('🛡️', 'Protect', 'the investor', 'Protect the investor.'), ('🌱', 'Develop', 'the market', 'Develop the market.'), ('👮', 'Regulate', 'make rules, punish cheats', 'Regulate: make rules and punish cheats.')], cols=3),
 flow('If you do not agree with SEBI', [('🏢', 'SEBI’s order', '', 'S E B I gives an order.'), ('⚖️', 'SAT', 'appeal in 45 days', 'Appeal to S A T in 45 days.'), ('🏛️', 'Supreme Court', 'only on a question of law', 'Then the Supreme Court, only on a question of law.')]),
 flow('A small investor has a complaint', [('🏬', 'Ask the company or broker', '', 'First ask the company or the broker.'), ('💻', 'SCORES', 'SEBI’s online complaint site', 'Then SCORES, the online site of S E B I.'), ('🤝', 'Online dispute resolution', 'SMART ODR', 'Then online dispute resolution.')]),
 quiz('An appeal against SEBI goes first to:', ['High Court', 'SAT', 'NCLT', 'Finance Ministry'], 1, 'Then to the Supreme Court.'),
 remember('SEBI: 1988, got powers in 1992', 'SEBI → SAT → Supreme Court', 'SCORES: complaints'))

lesson(S5 + 'securities-contracts-regulation-act-1956', 'Stock Exchange Rules',
 raw('Players should not own the umpire', ['Long ago, brokers owned the stock exchange. The players were also the umpire.', 'Now ownership, management and trading are separate. This is demutualisation.'],
  [(0, C(100, 66, 46, mix(RD, .8), RD, 3) + tx(100, 58, 'broker =', 14, RD) + tx(100, 76, 'owner', 14, RD) + tx(100, 130, 'before ✗', 14, RD)), (1, ''.join(C(x, y, 28, mix(c, .75), c, 3) + tx(x, y, a, 11.5, INK) for x, y, a, c in [(230, 44, 'owner', BL), (306, 44, 'manager', OR), (268, 98, 'trader', GR)]) + tx(268, 140, 'now ✓', 14, GR))], 156),
 grid100('At least 25 for the public', 25, GR, ['A listed company has 100 shares.', 'At least 25 must be with the public. This is the minimum public shareholding.'], ['25% public']),
 cards('What is a “security”?', [('📈', 'Shares', '', 'Shares.'), ('📄', 'Bonds, debentures', '', 'Bonds and debentures.'), ('🧺', 'Mutual fund units', '', 'Units of mutual funds.'), ('🔮', 'Derivatives', 'futures, options', 'Derivatives: futures and options.')]),
 quiz('Separating ownership from trading rights in an exchange is:', ['delisting', 'demutualisation', 'dematerialisation', 'demerger'], 1, 'Do not mix it with demat.'),
 remember('SCRA: 1956', 'Public holding: 25%', 'Exchange must be recognised', 'A new Securities Markets Code Bill may replace it'))

lesson(S5 + 'secondary-market-trading-clearing-and-surveillance', 'How a Share Trade Works',
 flow('You buy one share', [('📱', 'Order', 'price and time decide who is first', 'You place an order. Best price first, then who came first.'), ('🤝', 'Match', 'the computer finds a seller', 'The computer finds a seller.'), ('🛡️', 'Clearing', 'clearing corporation stands between', 'The clearing corporation stands between you and the seller, so no one can cheat.'), ('✅', 'Settlement: T + 1', 'share comes the next working day', 'The share comes to you the next working day.')]),
 bars('The brakes: index circuit breaker', [('First stop', 10, '10%', 'If the index moves 10%, trading stops for some time.'), ('Second stop', 15, '15%', 'Again at 15%.'), ('Third stop', 20, '20%: day over', 'At 20%, the market closes for the day.')]),
 cards('Two thermometers', [('3️⃣0️⃣', 'Sensex', '30 shares, BSE', 'Sensex: 30 shares of the B S E.'), ('5️⃣0️⃣', 'Nifty 50', '50 shares, NSE', 'Nifty: 50 shares of the N S E.')]),
 quiz('Who guarantees that you get your share even if the seller fails?', ['Broker', 'Clearing corporation', 'SEBI', 'Bank'], 1, 'It is the central counterparty.'),
 remember('T + 1 settlement', 'Breakers: 10, 15, 20%', 'Free float: without promoters’ shares'))

lesson(S5 + 'prohibition-of-insider-trading-and-unfair-trade-practices', 'Insider Trading',
 raw('A secret that makes money', ['The finance head knows: profit has doubled. The public does not know.', 'He quietly buys shares today. Tomorrow the news comes, and the price jumps.', 'He used a secret. This is insider trading. It is a crime.'],
  [(0, em(50, 60, '🤫', 40) + tx(54, 100, 'knows a secret', 13, RD)), (1, arr(84, 60, 136, 60, INK, 3) + em(168, 60, '🛒', 36) + tx(168, 100, 'buys today', 13, OR) + arr(200, 60, 250, 60, INK, 3) + em(290, 60, '📈', 40) + tx(290, 100, 'news tomorrow', 13, GR)), (2, tx(180, 132, 'price-sensitive + unpublished = UPSI', 14, INK))], 152),
 cards('Other dirty tricks', [('🏃', 'Front running', 'buys before his big client', 'Front running: the broker buys before his big client.'), ('🔄', 'Circular trading', 'friends buy and sell among themselves', 'Circular trading: friends buy and sell among themselves to show false demand.'), ('🎈', 'Pump and dump', 'raise the price, then sell', 'Pump and dump: raise the price with false news, then sell.')], cols=3),
 cards('How to stay safe', [('🪟', 'Trading window', 'closed near results', 'The trading window closes near the results.'), ('✅', 'Pre-clearance', 'ask before you trade', 'Ask before you trade.'), ('🗃️', 'Database', 'who got the secret, and when', 'Keep a list of who got the secret, and when.')], cols=3),
 quiz('Which is UPSI?', ['A result already in the newspaper', 'A merger not yet announced', 'The price of the share', 'The address of the office'], 1, 'Unpublished, and it can move the price.'),
 remember('PIT Regulations: 2015', 'UPSI: not public + moves the price', 'Even a friend who gets the tip is caught'))

lesson(S5 + 'non-convertible-securities-and-listing-obligations-lodr', 'Duties of a Listed Company',
 hub('What must it do?', 'Listed company', [('📊', 'Results: 45 days', 'Quarterly results in 45 days.'), ('📢', 'Tell big news', 'Tell big news to the exchange quickly.'), ('🧑‍⚖️', 'Audit committee', 'Have an audit committee.'), ('👩‍💼', 'Woman director', 'Have a woman director.'), ('🧑‍💼', 'CS as officer', 'A company secretary is the compliance officer.')]),
 raw('No vote on your own deal', ['A listed company wants to buy land from its promoter’s brother.', 'It is a related party deal. If it is big, members must vote.', 'But related parties cannot vote yes. Only the others decide.'],
  [(0, em(60, 50, '🏢', 40) + arr(94, 50, 156, 50, INK, 3) + em(190, 50, '👨‍👦', 36) + tx(190, 88, 'brother’s land', 13, OR)), (1, em(290, 50, '🗳️', 38)), (2, tx(180, 116, 'related party ✗     others ✓', 16, GR))], 136),
 quiz('Who must be the compliance officer of a listed company?', ['Any manager', 'A qualified company secretary', 'The auditor', 'The chairman'], 1, 'LODR says so.'),
 remember('LODR: 2015', 'Results: 45 days, yearly: 60 days', 'Board: at least 4 meetings a year'))

lesson(S5 + 'issue-of-capital-and-disclosure-requirements-icdr', 'Road to an IPO',
 flow('Private company to public', [('🏦', 'Merchant banker', 'manages the issue', 'Choose a merchant banker.'), ('📄', 'Draft paper to SEBI', 'DRHP; SEBI gives comments', 'Send the draft to S E B I. It gives comments.'), ('💰', 'Price band, bids', 'open for 3 to 10 days', 'Fix a price band. People bid for 3 to 10 days.'), ('🎟️', 'Allotment', 'money was only blocked: ASBA', 'Shares are given. Your money was only blocked till now.'), ('🔔', 'Listing', '3 working days after closing', 'Listing, three working days after the issue closes.')]),
 pie('Who gets the shares?', [('Big institutions', 50, 'up to 50%', 'Big institutions: up to 50%.'), ('Rich investors', 15, 'at least 15%', 'Big individual investors: at least 15%.'), ('Small investors', 35, 'at least 35%', 'Small investors: at least 35%.')], 'If the company has a profit record:', 'IPO'),
 raw('ASBA: money stays with you', ['You apply for shares of 15,000.', 'The bank only blocks 15,000. You still earn interest on it.', 'If you get the shares, the money goes. If not, the block is removed.'],
  [(0, em(50, 46, '🧑', 36) + tx(50, 82, '₹15,000', 13, BL)), (1, arr(78, 46, 130, 46, INK, 3) + em(170, 46, '🏦', 36) + em(196, 24, '🔒', 22) + tx(170, 82, 'blocked', 13, OR)), (2, arr(206, 40, 262, 26, GR, 3) + tx(312, 24, 'got: paid', 13, GR) + arr(206, 54, 262, 70, BL, 3) + tx(308, 72, 'no: 🔓 free', 13, BL))], 102),
 quiz('ASBA means that at the time of applying, your money is:', ['paid to the company', 'blocked in your own account', 'given to SEBI', 'sent to the broker'], 1, 'Application Supported by Blocked Amount.'),
 remember('DRHP → SEBI → RHP → bids → listing', 'No profit record: institutions get 75%', 'Listing: T + 3'))

lesson(S5 + 'mutual-funds-and-collective-investment-schemes', 'Mutual Funds',
 raw('Many small drops, one big pot', ['Many people put in small sums.', 'An expert buys many shares with the big pot.', 'The gain and the loss are shared by all, by their units.'],
  [(0, ''.join(em(24 + 26 * (i % 4), 28 + 30 * (i // 4), '🧑', 22) for i in range(8)) + arr(126, 46, 166, 60, GR, 4)), (1, em(200, 66, '🏺', 52) + ''.join(em(286 + 30 * (i % 2), 34 + 36 * (i // 2), e, 24) for i, e in enumerate(['🏭', '🏦', '💊', '🚗'])) + arr(232, 60, 266, 54, BL, 4)), (2, tx(180, 122, 'gain ÷ units', 18, INK))], 144),
 tree('Who does what', 'Mutual fund = a trust', [('🌱', 'Sponsor', 'starts it', 'The sponsor starts it.'), ('👀', 'Trustee', 'watches for investors', 'The trustee watches for the investors.'), ('🧠', 'AMC', 'buys and sells', 'The A M C buys and sells.'), ('🔐', 'Custodian', 'keeps the shares safe', 'The custodian keeps the shares safe.')], e='🏺'),
 board('NAV', ('Assets ₹1,050, liabilities ₹50, 100 units', 'The assets are 1,050, liabilities 50, and there are 100 units.'), [('1,050 − 50 = 1,000', 'Take away liabilities: 1,000.'), ('1,000 ÷ 100', 'Divide by 100 units.'), ('NAV = ₹10', 'The N A V is 10 rupees.')]),
 quiz('In a mutual fund the money is managed by the:', ['sponsor', 'trustee', 'AMC', 'custodian'], 2, 'Asset Management Company.'),
 remember('Fund = trust, AMC = manager', 'NAV = net assets ÷ units', 'Independent trustees: at least two-thirds'))

lesson(S5 + 'market-intermediaries-and-ifsca', 'Helpers of the Market',
 cards('Who helps with what?', [('🏦', 'Merchant banker', 'runs the IPO', 'Merchant banker: runs the I P O.'), ('📇', 'Registrar', 'list of holders, allotment', 'Registrar: the list of holders, and allotment.'), ('📞', 'Broker', 'buys and sells for you', 'Broker: buys and sells for you.'), ('🧊', 'Depository participant', 'your demat account', 'Depository participant: your demat account.'), ('🛡️', 'Debenture trustee', 'guards lenders', 'Debenture trustee: guards the debenture holders.'), ('⭐', 'Rating agency', 'AAA to D', 'Rating agency: gives marks from triple A to D.')]),
 raw('GIFT City: a foreign money town in Gujarat', ['GIFT City near Gandhinagar is an international financial centre.', 'For money rules, it works like a place outside India. Deals are in dollars.', 'One regulator does it all: I F S C A.'],
  [(0, em(70, 52, '🏙️', 50) + tx(70, 98, 'GIFT City', 14, BL)), (1, em(180, 52, '💵', 38) + tx(180, 98, 'deals in $', 14, GR)), (2, em(290, 52, '👮', 40) + tx(290, 98, 'IFSCA', 14, OR))], 118),
 quiz('Who protects the people who hold debentures?', ['Merchant banker', 'Debenture trustee', 'Broker', 'Registrar'], 1, 'He can act if the company does not pay.'),
 remember('All need SEBI registration', 'NSDL, CDSL: depositories', 'IFSCA: one regulator for GIFT City'))

# ------------------------------------------------ ACCOUNTS AND COMPANY LAW
lesson(S4 + 'debentures-issue-interest-and-redemption', 'Debentures',
 board('Loss on issue', ('Face ₹100, issued at ₹95, pay back ₹105', 'The face value is 100. It is issued at 95, and will be paid back at 105.'), [('Discount = 5', 'The discount is 5.'), ('Extra on paying back = 5', 'The extra on paying back is 5.'), ('Loss on issue = ₹10', 'The loss on issue is 10.')]),
 cards('Ways to pay back', [('💵', 'All at once', 'at the end', 'All at once, at the end.'), ('🪜', 'In parts', 'every year some', 'In parts, some every year.'), ('🛒', 'Buy them', 'from the market', 'Buy them from the market.'), ('🔄', 'Change into shares', 'conversion', 'Change them into shares.')]),
 board('Conversion', ('Due ₹1,05,000. New shares of ₹10 at ₹25', '1 lakh 5 thousand is due. New shares of 10 are given at 25.'), [('1,05,000 ÷ 25', 'Divide by the issue price, 25.'), ('= 4,200 shares', '4,200 shares.')]),
 quiz('Profit when a company buys and cancels its own debentures is a:', ['revenue profit', 'capital profit', 'loss', 'dividend'], 1, 'It goes to capital reserve.'),
 remember('Interest: on face value', 'Interest is paid even in loss', 'Loss on issue = discount + premium on redemption'))

lesson(S2 + 'restructuring-oppression-dormant-companies-and-investigation', 'When Things Go Wrong',
 cards('Small holders can fight', [('👥', '100 members', 'or', '100 members together, or'), ('🔟', 'One-tenth of members', 'or', 'one tenth of the members, or'), ('💰', 'One-tenth of capital', 'any one is enough', 'holders of one tenth of the capital. Any one is enough to go to the Tribunal.')], 'The big owners run the company unfairly. Who can complain?', cols=3),
 flow('Joining two companies', [('📄', 'Make a scheme', '', 'Make a scheme.'), ('🗳️', 'Three-fourths in value agree', 'of those who vote', 'Three fourths in value of those who vote must agree.'), ('⚖️', 'NCLT says yes', '', 'The Tribunal says yes.'), ('🏁', 'All are bound', 'even those who said no', 'Now all are bound, even those who said no.')]),
 cards('Two more words', [('😴', 'Dormant', 'a sleeping company: no business now', 'Dormant: a sleeping company, with no business now.'), ('🕵️', 'SFIO', 'police for big company frauds', 'S F I O: it looks into big company frauds.')]),
 quiz('A case of oppression goes to the:', ['High Court', 'NCLT', 'SEBI', 'Registrar'], 1, 'Sections 241 and 242.'),
 remember('Scheme: 75% in value + NCLT', 'Oppression: 100 members or 1/10', 'Appeal from NCLT: NCLAT'))

# ------------------------------------------------ SETTING UP AND LABOUR
lesson(S3 + 'startups-msmes-and-non-corporate-entities', 'MSME and Startup',
 raw('How big is it?', ['Look at two things: money in machines, and turnover for the year.', 'Micro: machines up to 2.5 crore, turnover up to 10 crore.', 'Small: up to 25 crore, and 100 crore.', 'Medium: up to 125 crore, and 500 crore.'],
  [(0, tx(176, 16, 'machines', 13, MU) + tx(292, 16, 'turnover', 13, MU)), *[(k + 1, R(16, 32 + 46 * k, 84, 38, c, 9) + tx(58, 51 + 46 * k, a, 14, WH) + R(108, 32 + 46 * k, 236, 38, mix(c, .85), 9) + tx(176, 51 + 46 * k, b, 15, INK) + tx(292, 51 + 46 * k, d, 15, INK)) for k, (a, b, d, c) in enumerate([('Micro', '₹2.5 cr', '₹10 cr', GR), ('Small', '₹25 cr', '₹100 cr', OR), ('Medium', '₹125 cr', '₹500 cr', BL)])]], 176),
 raw('Pay the small man in 45 days', ['A big company buys from a small one.', 'It must pay in 45 days at the most.', 'If late, it pays compound interest, at three times the bank rate.'],
  [(0, em(60, 46, '🏢', 40) + em(300, 46, '🧰', 38)), (1, arr(94, 46, 266, 46, GR, 4) + tx(180, 28, '45 days', 16, GR)), (2, tx(180, 92, 'late → 3 × bank rate', 16, RD))], 114),
 cards('Startup India', [('🏷️', 'Recognised by DPIIT', 'company, LLP or firm', 'Recognised by D P I I T: a company, L L P or registered firm.'), ('💡', 'New idea', 'not made by splitting an old business', 'It must have a new idea, and not be made by splitting an old business.')]),
 quiz('Udyam registration costs:', ['₹5,000', '₹1,000', 'nothing', '1% of turnover'], 2, 'It is free, online, with Aadhaar.'),
 remember('Limits from 1 April 2025', 'Both tests: investment and turnover', 'MSME payment: 45 days'))

lesson(S3 + 'financial-services-entities-and-foreign-business-presence', 'NBFC and Foreign Offices',
 versus('Bank or NBFC?', ('🏦', 'Bank'), ('💼', 'NBFC'), [('savings account, cheque', 'no savings account or cheque', 'A bank gives a savings account and cheques. An N B F C does not.'), ('part of the payment system', 'gives loans, invests', 'A bank is part of the payment system. An N B F C gives loans and invests.')]),
 raw('The 50–50 test', ['Is it an N B F C? Ask two questions.', 'Is more than half of its property in financial assets?', 'Is more than half of its income from them? If both are yes, it needs R B I registration.'],
  [(0, tx(180, 16, 'two tests', 15, INK)), (1, R(20, 34, 150, 36, mix(MU, .7), 8) + R(20, 34, 90, 36, BL, 8) + tx(65, 52, '> 50%', 15, WH) + tx(95, 86, 'assets', 14, BL)), (2, R(190, 34, 150, 36, mix(MU, .7), 8) + R(190, 34, 90, 36, OR, 8) + tx(235, 52, '> 50%', 15, WH) + tx(265, 86, 'income', 14, OR))], 104),
 cards('A foreign company in India can open', [('👋', 'Liaison office', 'only talk: no income', 'Liaison office: only to talk. It cannot earn.'), ('🏢', 'Branch office', 'can do business', 'Branch office: can do business.'), ('🏗️', 'Project office', 'for one project', 'Project office: for one project only.')], cols=3),
 quiz('Which office cannot earn income in India?', ['Branch', 'Liaison', 'Project', 'Subsidiary'], 1, 'It is only a link with the head office.'),
 remember('NBFC: more than 50% assets and income', 'Payments bank: deposits yes, loans no', 'Liaison: no income'))

lesson(S3 + 'initial-registrations-licences-and-industry-specific-compliances', 'First Papers of a Business',
 flow('A new factory: in this order', [('🆔', 'PAN and TAN', 'TAN: to cut TDS', 'PAN, and TAN to cut T D S.'), ('🧾', 'GST', 'if above the limit', 'G S T, if above the limit.'), ('👷', 'EPF and ESI', '20 workers; 10 workers', 'E P F with 20 workers, E S I with 10.'), ('🏭', 'Consent to Establish', 'before you build', 'Consent to Establish, before you build.'), ('▶️', 'Consent to Operate', 'before you start', 'Consent to Operate, before you start.')]),
 cards('Ask the right officer', [('🍛', 'Food', 'FSSAI', 'Food: F S S A I.'), ('💊', 'Medicine', 'drug licence', 'Medicine: a drug licence.'), ('📡', 'Telecom', 'DoT', 'Telecom: D o T.'), ('🛡️', 'Insurance', 'IRDAI', 'Insurance: I R D A I.')]),
 quiz('Which consent is needed before building a factory?', ['Consent to Operate', 'Consent to Establish', 'Consent to Sell', 'No consent'], 1, 'First establish, then operate.'),
 remember('Establish → build → operate', 'TAN: only for those who cut TDS', 'FSSAI number on every food pack'))

lesson(S3 + 'factories-contract-labour-and-child-labour-laws', 'Work in a Factory',
 cards('Hours', [('🕗', '8 hours a day', '', 'Eight hours a day.'), ('📅', '48 hours a week', '', '48 hours a week.'), ('💰', 'Overtime', 'double pay', 'Overtime: double pay.'), ('🛌', 'One day off', 'every week', 'One day off every week.')]),
 raw('Who must pay the contract worker?', ['The company gives work to a contractor. He brings the workers.', 'The contractor must pay them.', 'If he does not, the company must pay.'],
  [(0, em(50, 44, '🏭', 38) + tx(50, 80, 'company', 13, BL) + arr(82, 44, 142, 44, INK, 3) + em(176, 44, '🧔', 36) + tx(176, 80, 'contractor', 13, OR)), (1, arr(206, 44, 264, 44, GR, 4) + em(304, 44, '👷', 36) + tx(304, 80, 'worker', 13, GR)), (2, P('M50 92Q180 146 296 94', RD, 4) + arr(286, 100, 298, 92, RD, 4) + tx(180, 142, 'if he fails, the company pays', 14, RD))], 162),
 bars('Age and work', [('Below 14', 14, 'no job at all', 'Below 14: no job at all.'), ('14 to 18', 18, 'no dangerous work', '14 to 18: no dangerous work.'), ('18 and above', 24, 'any lawful work', '18 and above: any lawful work.')]),
 quiz('Overtime is paid at:', ['the same rate', 'one and a half times', 'twice the rate', 'three times'], 2, 'Double the ordinary rate.'),
 remember('8 hours, 48 hours, double overtime', 'Factories Act is now in the OSH Code, 2020', 'Main employer pays if the contractor fails'))

lesson(S3 + 'industrial-disputes-and-standing-orders', 'Strike, Lay-off, Retrenchment',
 cards('Four words', [('✊', 'Strike', 'workers stop work', 'Strike: workers stop work.'), ('🔒', 'Lock-out', 'owner shuts the gate', 'Lock-out: the owner shuts the gate.'), ('⏸️', 'Lay-off', 'no work for some days', 'Lay-off: no work for some days, like no power or no raw material.'), ('👋', 'Retrenchment', 'job ends, no fault', 'Retrenchment: the job ends, but not for a fault.')]),
 board('How much on retrenchment?', ('6 years of work, daily pay ₹600', 'He worked for 6 years. His daily pay is 600.'), [('15 days’ pay for each year', '15 days’ pay for each year.'), ('15 × 600 × 6', '15 times 600 times 6.'), ('= ₹54,000 + 1 month’s notice', '54,000, and one month’s notice or pay.')]),
 raw('Lay-off: half pay', ['The machine broke. There is no work for 10 days.', 'He gets half of basic pay and D A.'],
  [(0, em(80, 46, '⚙️', 40) + tx(80, 84, 'no work', 13, MU)), (1, arr(116, 46, 190, 46, INK, 3) + R(204, 26, 60, 40, GR, 8) + R(266, 26, 60, 40, mix(MU, .7), 8) + tx(234, 46, '50%', 17, WH) + tx(264, 84, 'half pay', 13, GR))], 104),
 quiz('Last come, first go is a rule of:', ['strike', 'retrenchment', 'lock-out', 'lay-off'], 1, 'The newest worker goes first.'),
 remember('Lay-off: 50% of basic + DA', 'Retrenchment: 15 days a year + 1 month', 'Now in the Industrial Relations Code, 2020', 'Industry: Bangalore Water Supply case'))
