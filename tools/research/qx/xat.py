from . import Q
X = 'XAT'
V, DM, A, G = 'Verbal & Logical Ability', 'Decision Making', 'Quantitative Ability & Data Interpretation', 'General Knowledge'
EN, RE, QA, GA = 'English', 'Reasoning', 'Quantitative Aptitude', 'General Awareness'

# ---- Decision Making
Q(X, RE, DM, 'Ethical dilemma', 'E', 'A garment exporter learns that its cheapest fabric supplier employs children at its mill. The supplier\'s prices are 12% lower than any alternative. What is the most appropriate course of action?',
  ['Continue buying, since the supplier\'s labour practices are not the exporter\'s responsibility',
   'Continue buying but keep the information confidential',
   'Stop buying from the supplier, move to a compliant supplier even at higher cost, and report the matter to the authorities',
   'Post about the supplier on social media to pressure it publicly'], 2,
  'Child labour is illegal and unethical; profiting from it knowingly makes the exporter complicit. Moving to a compliant supplier and reporting addresses both the business and the legal duty.',
  'XAT decision questions reward options that are lawful, fair to all stakeholders and practical.',
  'Option D creates noise but does not stop the exporter\'s own complicity or use proper channels.')
Q(X, RE, DM, 'People management', 'E', 'Ravi is the best performer in a team of eight, but for a month he has been arriving late almost every day, and colleagues have started complaining. What should his manager do first?',
  ['Reprimand Ravi in the next team meeting so that others see action being taken',
   'Ignore it, since Ravi\'s output is the highest',
   'Speak to Ravi privately to understand the reason and set clear expectations',
   'Cut Ravi\'s salary for the days he was late'], 2,
  'A sudden change in a good performer often has a cause worth knowing. A private conversation respects Ravi, addresses the team\'s concern and keeps punitive steps for later if needed.',
  'First step questions: choose the least drastic step that still addresses the problem.',
  'Ignoring it (B) signals unequal rules and hurts team morale.')
Q(X, RE, DM, 'Business decision', 'M', 'A café owner has ₹1,00,000 to invest. Option 1: a marketing campaign expected to bring 200 extra customers a month for 3 months, each spending ₹150 at a 40% margin. Option 2: a new coffee machine that will save ₹6,000 a month for the next 2 years. Which statement is correct?',
  ['Option 1 recovers its cost within 3 months',
   'Only Option 2 recovers its cost, in about 17 months',
   'Both options recover their cost within a year',
   'Neither option ever recovers its cost'], 1,
  'Option 1 earns 200 × 150 × 0.4 = ₹12,000 a month for 3 months = ₹36,000, less than ₹1,00,000. Option 2 saves ₹6,000 a month: 1,00,000 / 6,000 ≈ 16.7 months, within its 2-year life.',
  'Compare the total benefit over each option\'s life with the cost.',
  'Using revenue (₹30,000 a month) instead of margin makes Option 1 look better than it is.')
CS = ('Meera leads a 12-member sales team. The company has said that next year only 10 positions will remain in her team, and she must recommend two people to be moved to other departments. '
      'Arjun and Neha have the lowest sales this year. Neha joined only four months ago and her sales have risen every month. Kabir, a senior member, has average sales but trains every new joiner.')
Q(X, RE, DM, 'Caselet', 'M', CS + '\n\nWhat is the most appropriate basis for Meera\'s recommendation?',
  ['The two lowest annual sales figures, without exception',
   'Seniority, so that the most recent joiners are moved',
   'A documented mix of performance trend, total contribution to the team and fit with other departments',
   'Drawing lots, to avoid any accusation of bias'], 2,
  'Raw annual sales would unfairly penalise Neha, who has had only four months and is improving; seniority ignores performance; lots ignore merit. A documented, multi-factor basis is fair and defensible.',
  'Look for criteria that are fair, transparent and relevant to the decision.',
  'Option A looks objective but ignores the different time each person has had.', set='MEERA')
Q(X, RE, DM, 'Caselet', 'M', CS + '\n\nBefore the decision is announced to the team, what should Meera do?',
  ['Inform the two people personally and explain the reasons and the options available to them',
   'Announce it by email to the whole team at once',
   'Ask the team to vote on who should move',
   'Delay the decision until someone volunteers'], 0,
  'Those affected should hear it first, in person, with reasons and next steps. This respects them and reduces rumours.',
  'Communicate sensitive decisions to the affected people before the group.',
  'A team vote (C) turns a manager\'s responsibility into a popularity contest.', set='MEERA')
Q(X, RE, DM, 'Customer issue', 'E', 'A fintech start-up finds that a software bug double-charged 300 customers last week. Only 20 have complained so far. What should the company do?',
  ['Refund only the 20 customers who complained',
   'Refund all 300 customers at once, inform them, fix the bug and review its testing process',
   'Wait for a month to see how many more complain',
   'Tell customers the payment gateway is at fault'], 1,
  'All 300 were wronged, whether or not they noticed. Proactive refunds, honest communication and fixing the cause protect both customers and long-term trust.',
  'Choose the option that fully corrects the harm and prevents a repeat.',
  'Blaming the gateway (D) is dishonest if the bug was the company\'s.')
Q(X, RE, DM, 'Ethical dilemma', 'M', 'Anita, a team manager, finds that her close friend in the team has submitted a false travel claim of ₹2,000. Company policy requires managers to report such claims to the finance department. What should Anita do?',
  ['Ignore it, as the amount is small',
   'Pay ₹2,000 to the company herself to settle it quietly',
   'Report it as the policy requires, without letting the friendship influence the process',
   'Approve the claim, since her friend has been loyal to the company'], 2,
  'Anita\'s role requires her to apply the same rule to everyone. Hiding or covering the claim would compromise her integrity and the policy.',
  'When personal ties conflict with a clear rule, follow the rule fairly.',
  'Paying it herself (B) still hides a dishonest act.')
Q(X, RE, DM, 'Pricing decision', 'M', 'A bus operator runs a 40-seat bus. At a fare of ₹500, 30 seats are filled. For every ₹50 cut in fare, 4 more seats are filled (up to the bus capacity). Which fare gives the highest revenue per trip?',
  ['₹500', '₹450', '₹400', '₹350'], 1,
  '₹500 × 30 = 15,000; ₹450 × 34 = 15,300; ₹400 × 38 = 15,200; ₹350 × 40 (capped) = 14,000. The highest is ₹450.',
  'Revenue = price × quantity; check the capacity cap.', 'At ₹350 demand would be 42, but only 40 seats exist.')

# ---- Verbal and Logical Ability
Q(X, EN, V, 'Critical reasoning', 'M', '"The city should make bus travel free, because this will reduce traffic congestion." This argument assumes that:',
  ['buses are cheaper to run than cars',
   'a significant number of people now driving would switch to buses if they were free',
   'bus fares are the city\'s main source of income',
   'traffic congestion is caused only by buses'], 1,
  'Free buses reduce congestion only if car users switch. If they would not, the conclusion fails.',
  'Negation test: if the assumption is false, the argument collapses.', '')
Q(X, EN, V, 'Critical reasoning', 'H', '"Companies that let employees work from home two days a week report higher productivity than those that do not. So the policy raises productivity." Which of the following most weakens this conclusion?',
  ['Employees say they like working from home',
   'The companies that adopted the policy were already more productive before adopting it',
   'Some companies allow three days of home working',
   'Commuting times have increased in large cities'], 1,
  'If those firms were already more productive, the policy may not be the cause; the correlation has another explanation.',
  'Causal claims are weakened by showing the cause existed before, or another factor explains the result.', '')
Q(X, EN, V, 'Vocabulary', 'E', 'Choose the word that best fills the blank: "The committee\'s report was so ______ that even its supporters found it hard to follow."',
  ['lucid', 'convoluted', 'concise', 'candid'], 1, 'Convoluted means complicated and hard to follow, which fits "hard to follow".',
  '', '"Lucid" means clear, the opposite of what is needed.')
Q(X, EN, V, 'Inference', 'M', '"In the village, every household that owns a tractor also owns at least two cows. Some households that own two cows do not own any land." Which conclusion must be true?',
  ['Every household with two cows owns a tractor',
   'Some households without land own tractors',
   'No household owns a tractor without owning cows',
   'All households without land own cows'], 2,
  'Tractor → at least two cows. So no tractor-owning household lacks cows. The others go beyond the statements.',
  'Draw the sets: tractor-owners sit inside two-cow owners.',
  'Option B may or may not be true; the statements do not link tractors with landless households.')
Q(X, EN, V, 'Grammar', 'M', 'Which sentence is grammatically correct?',
  ['Neither the manager nor the clerks was present.',
   'Neither the manager nor the clerks were present.',
   'Neither the manager or the clerks were present.',
   'Neither of the manager and the clerks were present.'], 1,
  'With "neither … nor", the verb agrees with the nearer subject, "clerks", so "were".',
  'Neither/either … nor/or: verb follows the closer subject.', '"Neither" pairs with "nor", not "or".')
Q(X, EN, V, 'Analogy', 'E', 'Prologue : Epilogue :: ?',
  ['Overture : Finale', 'Chapter : Book', 'Author : Novel', 'Stage : Actor'], 0,
  'A prologue opens a work and an epilogue closes it; an overture opens a musical work and a finale closes it.',
  'State the relationship in a sentence, then test each pair.', '"Chapter : Book" is part-to-whole.')
Q(X, EN, V, 'Paragraph completion', 'M', 'Choose the sentence that best completes the paragraph: "Many towns have tried to revive their markets by building large car parks on the edge of the centre. Shoppers drive in, but they park, buy what they came for, and leave. ______"',
  ['Car parks are expensive to build.',
   'The streets in between, which once lived on people strolling from shop to shop, see no more trade than before.',
   'Online shopping has also grown in recent years.',
   'Most shoppers prefer to drive rather than walk.'], 1,
  'The paragraph sets up a contrast: more visitors, but no wandering. The completion should state the consequence for the market streets.',
  'The last sentence should finish the line of thought, not add a new topic.', '')

# ---- Quantitative Ability & DI
T = 'The table shows a company\'s revenue and cost (₹ crore) by quarter. Q1: revenue 120, cost 90. Q2: revenue 150, cost 105. Q3: revenue 135, cost 108. Q4: revenue 180, cost 117.'
Q(X, QA, A, 'Data interpretation', 'E', T + '\n\nIn which quarter was profit as a percentage of revenue the highest?',
  ['Q1', 'Q2', 'Q3', 'Q4'], 3, 'Profit/revenue: Q1 30/120 = 25%; Q2 45/150 = 30%; Q3 27/135 = 20%; Q4 63/180 = 35%.',
  '', 'Highest absolute profit and highest margin need not be the same quarter; here they happen to be.', set='DI')
Q(X, QA, A, 'Data interpretation', 'M', T + '\n\nFor the whole year, profit as a percentage of cost was approximately:',
  ['28.2%', '35.0%', '39.3%', '41.5%'], 2, 'Revenue 585, cost 420, profit 165. 165/420 ≈ 39.3%.',
  '', '28.2% is profit as a percentage of revenue.', set='DI')
Q(X, QA, A, 'Geometry', 'M', 'In a circle of radius 7 cm, a chord has length 7√3 cm. What angle does the chord subtend at the centre?',
  ['60°', '90°', '120°', '150°'], 2, 'Chord = 2r sin(θ/2): 7√3 = 14 sin(θ/2), so sin(θ/2) = √3/2, θ/2 = 60°, θ = 120°.', '', '')
Q(X, QA, A, 'Functions', 'E', 'If f(x) = 2x + 3 and g(x) = x², find f(g(2)) + g(f(2)).',
  ['52', '58', '60', '64'], 2, 'f(g(2)) = f(4) = 11. g(f(2)) = g(7) = 49. Sum = 60.', 'Work from the inside out.', '')
Q(X, QA, A, 'Simple and compound interest', 'E', 'What is the difference between compound interest and simple interest on ₹10,000 at 10% a year for 2 years?',
  ['₹50', '₹100', '₹150', '₹200'], 1, 'For 2 years, CI − SI = P(r/100)² = 10,000 × 0.01 = ₹100.', 'Two-year difference = P × (r/100)².', '')
Q(X, QA, A, 'Problems on ages', 'E', 'The ages of A and B are in the ratio 5 : 7. After 6 years the ratio will be 3 : 4. What is B\'s present age?',
  ['35', '42', '49', '28'], 1, '(5k + 6)/(7k + 6) = 3/4 → 20k + 24 = 21k + 18 → k = 6. B = 42.', '', '')
Q(X, QA, A, 'Number system', 'E', 'How many three-digit numbers are divisible by 7?',
  ['126', '127', '128', '129'], 2, 'Smallest 105, largest 994. (994 − 105)/7 + 1 = 127 + 1 = 128.', 'Count = (last − first)/d + 1.', 'Forgetting the "+1" gives 127.')

# ---- General Knowledge (static and business)
Q(X, GA, G, 'Business and economy', 'E', 'Which body regulates the securities market in India?',
  ['RBI', 'SEBI', 'IRDAI', 'PFRDA'], 1, 'The Securities and Exchange Board of India (SEBI) regulates stock exchanges, brokers and listed companies.', '', 'IRDAI regulates insurance; PFRDA regulates pensions.')
Q(X, GA, G, 'Business and economy', 'E', 'The headquarters of the World Trade Organization is in:',
  ['New York', 'Geneva', 'Paris', 'Washington, D.C.'], 1, 'The WTO, set up in 1995, is headquartered in Geneva.', '', 'The World Bank and IMF are in Washington, D.C.')
Q(X, GA, G, 'Business and economy', 'E', 'Who chairs the GST Council?',
  ['The Prime Minister', 'The Union Finance Minister', 'The RBI Governor', 'The President'], 1, 'Under Article 279A, the Union Finance Minister chairs the GST Council; state finance ministers are members.', '', '')
Q(X, GA, G, 'Business and economy', 'E', 'The "Make in India" initiative was launched in:',
  ['2012', '2014', '2016', '2019'], 1, 'It was launched in September 2014 to encourage manufacturing in India.', '', '')
Q(X, GA, G, 'Business and economy', 'M', 'Which of these is the holding company of the Tata Group?',
  ['Tata Motors', 'Tata Sons', 'Tata Consultancy Services', 'Tata Steel'], 1, 'Tata Sons is the principal holding company and owner of the Tata brand.', '', 'TCS is the largest listed company, not the holding company.')
Q(X, GA, G, 'Business and economy', 'M', 'A rise in the repo rate by the RBI usually leads to:',
  ['cheaper home loans', 'higher borrowing costs for banks and customers', 'more money supply', 'a fall in deposit rates'], 1,
  'The repo rate is what banks pay to borrow from the RBI. A rise makes funds costlier, which banks pass on as higher loan rates.', '', '')
