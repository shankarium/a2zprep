from . import Q
RE, QA, EN, GA, CO = 'Reasoning', 'Quantitative Aptitude', 'English', 'General Awareness', 'Computer'

# ======================================================== SBI PO
X = 'SBIPO'
R, N, E_, G = 'Reasoning Ability', 'Quantitative Aptitude', 'English Language', 'General / Economy / Banking Awareness (Mains)'
C8 = ('Eight persons A, B, C, D, E, F, G and H sit around a circular table facing the centre. B sits opposite A. C sits second to the left of A. '
      'H is an immediate neighbour of both C and B. D sits second to the left of B. G sits immediately to the right of A. E is not an immediate neighbour of A.')
EXP = 'Fix A. B is opposite A; C is 2nd to A\'s left; H sits between C and B; D is 2nd to B\'s left; G is to A\'s immediate right. E and F take the two remaining seats, and E cannot be next to A. Going clockwise (each person\'s left): A, F, C, H, B, E, D, G.'
Q(X, RE, R, 'Circular seating arrangement', 'M', C8 + '\n\nWho sits immediately to the left of D?', ['E', 'G', 'A', 'B'], 1, EXP + ' D\'s immediate left is G.', 'Facing the centre: left = clockwise.', '', set='C8')
Q(X, RE, R, 'Circular seating arrangement', 'M', C8 + '\n\nWho sits opposite F?', ['E', 'H', 'D', 'B'], 0, EXP + ' Opposite F (2nd seat) is E (6th seat).', '', '', set='C8')
Q(X, RE, R, 'Circular seating arrangement', 'M', C8 + '\n\nHow many persons sit between A and D, counting clockwise from A?', ['3', '4', '5', '6'], 2, EXP + ' Clockwise from A: F, C, H, B, E, then D: 5 persons.', '', '', set='C8')
Q(X, RE, R, 'Circular seating arrangement', 'M', C8 + '\n\nWhich pair sits next to each other?', ['A and E', 'F and C', 'H and D', 'G and B'], 1, EXP, '', '', set='C8')
Q(X, RE, R, 'Circular seating arrangement', 'M', C8 + '\n\nWho sits third to the right of E?', ['C', 'H', 'G', 'F'], 0, EXP + ' Right = anticlockwise: from E, B (1), H (2), C (3).', '', '', set='C8')
Q(X, RE, R, 'Inequality', 'E', 'Statement: P ≥ Q > R = S ≤ T < U\nConclusions: I. P > S   II. U > S',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 2, 'P ≥ Q > R = S gives P > S. S ≤ T < U gives S < U.', 'A single strict sign (>) in a chain makes the result strict.', '')
Q(X, RE, R, 'Inequality', 'M', 'Statement: A > B ≥ C; D ≤ C < E\nConclusions: I. A > D   II. E > B',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 0, 'A > B ≥ C ≥ D gives A > D. E > C and B ≥ C do not fix E against B.', '', '')
Q(X, QA, N, 'Quadratic equations', 'M', 'I. x² = 64   II. y² − 16y + 64 = 0. Find the relation between x and y.',
  ['x > y', 'x < y', 'x ≤ y', 'x = y'], 2, 'x = ±8; y = 8 (repeated). x is −8 or 8, so x ≤ y.', '', 'x² = 64 has two roots, ±8.')
Q(X, QA, N, 'Number series', 'E', 'Find the wrong number: 3, 7, 15, 31, 64, 127', ['7', '15', '64', '127'], 2, 'Each term is ×2 + 1: after 31 comes 63, not 64.', '', '')
Q(X, QA, N, 'Number series', 'M', 'Find the missing number: 5, 11, 24, 51, ?, 217', ['102', '104', '106', '108'], 2, '×2 + 1, ×2 + 2, ×2 + 3, ×2 + 4, ×2 + 5: 51 × 2 + 4 = 106; 106 × 2 + 5 = 217.', '', '')
DI = ('A bank branch opened 600 accounts last year: savings, current and fixed deposit (FD). Savings accounts were 55% of the total and current accounts were one-third of the savings accounts. '
      'Women opened 40% of the savings accounts, 30% of the current accounts and 50% of the FD accounts.')
Q(X, QA, N, 'Data interpretation (caselet)', 'E', DI + '\n\nHow many FD accounts were opened?', ['110', '140', '160', '180'], 2, 'Savings 330; current 110; FD = 600 − 440 = 160.', '', '', set='DI')
Q(X, QA, N, 'Data interpretation (caselet)', 'M', DI + '\n\nHow many accounts in all were opened by women?', ['225', '245', '262', '270'], 1, '40% of 330 + 30% of 110 + 50% of 160 = 132 + 33 + 80 = 245.', '', '', set='DI')
Q(X, QA, N, 'Data interpretation (caselet)', 'M', DI + '\n\nWhat is the ratio of savings accounts opened by men to FD accounts opened by men?', ['99 : 40', '33 : 16', '3 : 2', '11 : 8'], 0, 'Men: savings 198, FD 80. 198 : 80 = 99 : 40.', '', '', set='DI')
Q(X, QA, N, 'Partnership', 'M', 'A starts a business with ₹40,000 and B with ₹60,000. After 6 months A adds ₹20,000. Out of a year-end profit of ₹66,000, what is A\'s share?',
  ['₹26,400', '₹30,000', '₹33,000', '₹36,000'], 1, 'A: 40,000 × 6 + 60,000 × 6 = 6,00,000. B: 60,000 × 12 = 7,20,000. Ratio 5 : 6, so A gets 66,000 × 5/11 = ₹30,000.', '', '')
Q(X, QA, N, 'Probability', 'M', 'A bag has 5 red, 4 blue and 3 green balls. Two balls are drawn at random. What is the probability that both are red?',
  ['5/33', '5/36', '25/144', '10/33'], 0, '⁵C₂/¹²C₂ = 10/66 = 5/33.', '', '25/144 assumes replacement.')
Q(X, EN, E_, 'Error spotting', 'E', 'Find the part with an error: "Neither of the candidates (a) / have submitted (b) / the required documents (c) / on time. (d)"', ['(a)', '(b)', '(c)', '(d)'], 1, '"Neither of" takes a singular verb: "has submitted".', '', '')
Q(X, EN, E_, 'Double fillers', 'E', 'Choose the pair that fills the blanks: "The RBI ______ the repo rate to ______ rising inflation."', ['cut, boost', 'raised, curb', 'raised, encourage', 'kept, ignore'], 1, 'Raising the policy rate is used to curb inflation.', '', '')

# ======================================================== SBI Clerk
X = 'SBICL'
R, N, E_, G, C = 'Reasoning Ability', 'Numerical Ability', 'English Language', 'General / Financial Awareness (Mains)', 'Computer Aptitude (Mains)'
L6 = ('Six friends P, Q, R, S, T and U sit in a row facing north. T sits at the extreme left end and Q at the extreme right end. R sits immediately to the left of Q. '
      'S sits immediately to the left of U. Only one person sits between P and U.')
LEXP = 'T is 1st and Q 6th; R is 5th. P, S, U take seats 2–4 with S just left of U. If S–U are 2–3, P is 4th, next to U (no one between). So S 3rd, U 4th, P 2nd. Order: T, P, S, U, R, Q.'
Q(X, RE, R, 'Linear seating arrangement', 'E', L6 + '\n\nWho sits third from the left end?', ['P', 'S', 'U', 'R'], 1, LEXP, '', '', set='L6')
Q(X, RE, R, 'Linear seating arrangement', 'E', L6 + '\n\nWho sits between S and R?', ['P', 'U', 'Q', 'T'], 1, LEXP, '', '', set='L6')
Q(X, RE, R, 'Linear seating arrangement', 'E', L6 + '\n\nHow many persons sit to the right of P?', ['2', '3', '4', '5'], 2, LEXP + ' To P\'s right: S, U, R, Q.', '', '', set='L6')
Q(X, RE, R, 'Linear seating arrangement', 'E', L6 + '\n\nWho sits second to the right of S?', ['U', 'R', 'Q', 'P'], 1, LEXP, '', '', set='L6')
Q(X, RE, R, 'Syllogism', 'E', 'Statements: Some books are pens. All pens are erasers.\nConclusions: I. Some books are erasers. II. All erasers are pens.',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 0, 'The books that are pens are erasers, so I follows. "All pens are erasers" does not reverse to "all erasers are pens".', '', '')
Q(X, RE, R, 'Syllogism', 'M', 'Statements: No cup is a plate. All plates are bowls.\nConclusions: I. No cup is a bowl. II. Some bowls are not cups.',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 1, 'Plates are bowls and no plate is a cup, so those bowls are not cups: II follows. Cups may still be bowls, so I does not follow.', '', '')
Q(X, RE, R, 'Coding-decoding', 'E', 'In a code, "bank loan rate" is "ka pi ze", "loan is low" is "pi mo ra" and "rate is high" is "ze mo lu". What is the code for "bank"?',
  ['pi', 'ze', 'ka', 'mo'], 2, 'loan = pi (common to 1 and 2), rate = ze (1 and 3), is = mo (2 and 3). So bank = ka.', '', '')
Q(X, QA, N, 'Simplification', 'E', '45% of 640 + 25% of 480 = ?', ['388', '398', '408', '418'], 2, '288 + 120 = 408.', '', '')
Q(X, QA, N, 'Simplification', 'E', '1260 ÷ 15 × 4 − 36 = ?', ['300', '264', '336', '20'], 0, '1260 ÷ 15 = 84; 84 × 4 = 336; 336 − 36 = 300.', 'Division and multiplication left to right.', '')
Q(X, QA, N, 'Approximation', 'E', '39.97 × 25.02 − 299.9 ≈ ?', ['600', '700', '750', '800'], 1, '≈ 40 × 25 − 300 = 700.', 'Round to the nearest whole numbers first.', '')
Q(X, QA, N, 'Number series', 'E', 'Find the next number: 8, 12, 20, 36, 68, ?', ['100', '124', '132', '136'], 2, 'Differences 4, 8, 16, 32, then 64: 68 + 64 = 132.', '', '')
Q(X, QA, N, 'Number series', 'E', 'Find the next number: 120, 60, 40, 30, 24, ?', ['18', '20', '22', '12'], 1, '120 ÷ 1, ÷ 2, ÷ 3, ÷ 4, ÷ 5, ÷ 6 = 20.', '', '')
Q(X, QA, N, 'Simple interest', 'E', 'Find the simple interest on ₹6,000 at 9% a year for 4 years.', ['₹1,860', '₹2,160', '₹2,400', '₹540'], 1, '6,000 × 9 × 4 / 100 = ₹2,160.', '', '')
Q(X, QA, N, 'Problems on ages', 'E', 'A father is three times as old as his son. After 12 years he will be twice as old as the son. What is the father\'s present age?',
  ['30', '36', '42', '48'], 1, '3s + 12 = 2(s + 12) gives s = 12, so the father is 36.', '', '')
Q(X, QA, N, 'Time and work', 'M', 'A can finish a job in 20 days and B in 30 days. A works alone for 5 days and leaves. How many days will B take to finish the rest?',
  ['20', '22.5', '25', '15'], 1, 'A does 5/20 = 1/4. Remaining 3/4 takes B 3/4 × 30 = 22.5 days.', '', '')
Q(X, EN, E_, 'Error spotting', 'E', 'Find the error: "He is one of the best player (a) / in the team (b) / this season. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 0, '"One of the" takes a plural noun: "players".', '', '')
Q(X, EN, E_, 'Vocabulary', 'E', '"The officer was diligent in checking every file." "Diligent" means:', ['careless', 'hardworking and careful', 'slow', 'angry'], 1, 'Diligent means showing care and effort.', '', '')
Q(X, EN, E_, 'Antonyms', 'E', 'Choose the antonym of LENIENT.', ['Kind', 'Strict', 'Gentle', 'Mild'], 1, 'Lenient means tolerant; strict is the opposite.', '', '')
Q(X, GA, G, 'Banking awareness', 'M', 'Deposit insurance by the DICGC covers a depositor up to how much per bank?', ['₹1 lakh', '₹2 lakh', '₹5 lakh', '₹10 lakh'], 2, 'The limit was raised to ₹5 lakh (principal plus interest) in 2020.', '', '₹1 lakh was the earlier limit.')
Q(X, CO, C, 'Computer basics', 'E', 'Which keyboard shortcut copies selected text in Windows?', ['Ctrl + X', 'Ctrl + C', 'Ctrl + V', 'Ctrl + Z'], 1, 'Ctrl + C copies; Ctrl + X cuts; Ctrl + V pastes; Ctrl + Z undoes.', '', '')

# ======================================================== IBPS PO
X = 'IBPSPO'
R, N, E_, G = 'Reasoning Ability', 'Quantitative Aptitude', 'English Language', 'General / Economy / Banking Awareness (Mains)'
F7 = ('Seven persons J, K, L, M, N, O and P live on different floors of a 7-storey building (floor 1 is the lowest, floor 7 the top). '
      'L lives on the middle floor. M lives on the lowest floor and J lives immediately above M. N lives immediately above K. Only one person lives between K and L. P lives on a lower floor than O.')
FEXP = 'L 4, M 1, J 2. K is on floor 2 or 6 (one floor between K and L); floor 2 is J\'s, so K 6 and N 7. P and O take 3 and 5 with P lower: P 3, O 5.'
Q(X, RE, R, 'Floor puzzle', 'M', F7 + '\n\nWho lives on the fifth floor?', ['K', 'O', 'P', 'N'], 1, FEXP, '', '', set='F7')
Q(X, RE, R, 'Floor puzzle', 'M', F7 + '\n\nHow many persons live between J and K?', ['2', '3', '4', '1'], 1, FEXP + ' Between floors 2 and 6: P, L, O.', '', '', set='F7')
Q(X, RE, R, 'Floor puzzle', 'M', F7 + '\n\nWho lives immediately below L?', ['J', 'P', 'O', 'M'], 1, FEXP, '', '', set='F7')
Q(X, RE, R, 'Floor puzzle', 'E', F7 + '\n\nOn which floor does N live?', ['5', '6', '7', '3'], 2, FEXP, '', '', set='F7')
Q(X, RE, R, 'Inequality', 'E', 'Statement: J > K ≥ L = M; N < L\nConclusions: I. J > N   II. K > N', ['Only I', 'Only II', 'Both', 'Neither'], 2, 'J > K ≥ L > N and K ≥ L > N, so both hold.', '', '')
Q(X, RE, R, 'Syllogism', 'M', 'Statements: Only a few doctors are engineers. All engineers are artists.\nConclusions: I. Some doctors are artists. II. All doctors are engineers.',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 0, '"Only a few" means some are and some are not. The doctors who are engineers are artists, so I follows; II contradicts "only a few".', '', '')
Q(X, RE, R, 'Data sufficiency', 'M', 'What is Ravi\'s age?\nI. Ravi is 5 years older than Sunil.\nII. Sunil\'s age is half of Ravi\'s age.',
  ['I alone is sufficient', 'II alone is sufficient', 'Both together are needed', 'Even both together are not sufficient'], 2, 'Together: R = S + 5 and S = R/2 give R = 10. Each alone has two unknowns.', '', '')
Q(X, QA, N, 'Approximation', 'E', '24.98% of 801.2 + 15.02 × 11.99 ≈ ?', ['340', '360', '380', '400'], 2, '≈ 25% of 800 + 15 × 12 = 200 + 180 = 380.', '', '')
Q(X, QA, N, 'Quadratic equations', 'M', 'I. 2x² − 7x + 6 = 0   II. y² − 5y + 6 = 0. Find the relation.', ['x > y', 'x ≥ y', 'x ≤ y', 'x < y'], 2, 'x = 1.5, 2; y = 2, 3. Every x ≤ every y (2 = 2 possible).', '', '')
T5 = 'Loans disbursed (₹ crore) by five branches. 2023: A 120, B 90, C 150, D 80, E 60. 2024: A 150, B 108, C 135, D 100, E 84.'
Q(X, QA, N, 'Data interpretation (table)', 'E', T5 + '\n\nWhich branch had the highest percentage increase from 2023 to 2024?', ['A', 'B', 'D', 'E'], 3, 'A 25%, B 20%, C −10%, D 25%, E 40%.', '', 'Largest absolute increase (A, D: 30, 20) is not the largest percentage increase.', set='T5')
Q(X, QA, N, 'Data interpretation (table)', 'M', T5 + '\n\nBy what percentage did total loans of the five branches rise from 2023 to 2024?', ['12.5%', '15.4%', '17.2%', '20%'], 1, '2023 total 500; 2024 total 577. Increase 77/500 = 15.4%.', '', '', set='T5')
Q(X, QA, N, 'Data interpretation (table)', 'E', T5 + '\n\nWhat was the average loan disbursed per branch in 2024?', ['₹100 crore', '₹115.4 crore', '₹120 crore', '₹108 crore'], 1, '577 ÷ 5 = 115.4.', '', '', set='T5')
Q(X, QA, N, 'Compound interest', 'M', 'A sum grows to ₹13,310 in 3 years at 10% compound interest a year. What is the sum?', ['₹9,000', '₹10,000', '₹10,500', '₹11,000'], 1, 'P × 1.331 = 13,310, so P = ₹10,000.', '1.1³ = 1.331.', '')
Q(X, QA, N, 'Time, speed and distance', 'M', 'A train crosses a 300 m platform in 30 seconds and a pole in 12 seconds. What is its length?', ['150 m', '200 m', '240 m', '250 m'], 1, 'Speed = L/12 = (L + 300)/30, so 30L = 12L + 3,600 and L = 200 m.', '', '')
Q(X, EN, E_, 'Para jumbles', 'E', 'Arrange in order:\nA. Digital payments have grown rapidly in India over the past decade.\nB. UPI, launched in 2016, now handles billions of transactions every month.\nC. This growth, however, has also brought a rise in online fraud.\nD. Banks are therefore investing heavily in fraud-detection systems.',
  ['ABCD', 'BACD', 'ACBD', 'ABDC'], 0, 'General statement (A), example (B), problem (C, "This growth, however"), response (D, "therefore").', '', '')
Q(X, EN, E_, 'Error spotting', 'E', 'Find the error: "The number of applicants (a) / have increased (b) / sharply this year. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 1, '"The number of" is singular: "has increased".', '"A number of" is plural; "the number of" is singular.', '')
Q(X, EN, E_, 'Vocabulary', 'E', 'Choose the meaning of UBIQUITOUS.', ['Rare', 'Found everywhere', 'Dangerous', 'Ancient'], 1, 'Ubiquitous means present everywhere.', '', '')
Q(X, GA, G, 'Banking awareness', 'E', 'The Banking Regulation Act was enacted in:', ['1935', '1949', '1969', '1991'], 1, 'The Banking Regulation Act, 1949 governs banking companies in India.', '', '')
Q(X, GA, G, 'Banking awareness', 'M', 'For domestic scheduled commercial banks, the overall priority sector lending target is:', ['18% of ANBC', '30% of ANBC', '40% of ANBC', '50% of ANBC'], 2, 'The overall target is 40% of Adjusted Net Bank Credit (or credit equivalent of off-balance-sheet exposure, whichever is higher).', '', '18% is the agriculture sub-target.')

# ======================================================== IBPS Clerk
X = 'IBPSCL'
R, N, E_, G, C = 'Reasoning Ability', 'Numerical Ability', 'English Language', 'General / Financial Awareness (Mains)', 'Computer Aptitude (Mains)'
M6 = ('Six persons A, B, C, D, E and F attend a training programme in six different months from January to June. '
      'A attends in a month that has 30 days. Only one person attends between B and A, and B attends before A. C attends immediately after A. E attends in the last month. D attends before F.')
MEXP = 'E is in June. A must be in April (June is E\'s), so C is in May and B in February. D and F take January and March with D first. Order: Jan D, Feb B, Mar F, Apr A, May C, Jun E.'
Q(X, RE, R, 'Month-based puzzle', 'E', M6 + '\n\nWho attends in March?', ['D', 'F', 'B', 'C'], 1, MEXP, '', '', set='M6')
Q(X, RE, R, 'Month-based puzzle', 'E', M6 + '\n\nWho attends in January?', ['B', 'D', 'F', 'A'], 1, MEXP, '', '', set='M6')
Q(X, RE, R, 'Month-based puzzle', 'E', M6 + '\n\nHow many persons attend between D and C?', ['2', '3', '4', '1'], 1, MEXP + ' Between January and May: B, F, A.', '', '', set='M6')
Q(X, RE, R, 'Month-based puzzle', 'E', M6 + '\n\nIn which month does B attend?', ['January', 'February', 'March', 'May'], 1, MEXP, '', '', set='M6')
Q(X, RE, R, 'Alphanumeric series', 'E', 'In the series 7 K # 3 M @ 9 P % 2 Q, how many numbers are immediately followed by a letter?', ['2', '3', '4', '5'], 2, '7K, 3M, 9P, 2Q: all four numbers are followed by a letter.', '', '')
Q(X, RE, R, 'Blood relations', 'E', 'A is the father of B. B is the brother of C. C is the daughter of D. How is D related to A?', ['Sister', 'Wife', 'Mother', 'Daughter'], 1, 'B and C are siblings, so their parents are A and D. D is A\'s wife.', '', '')
Q(X, RE, R, 'Direction sense', 'E', 'Prakash walks 10 m west, turns right and walks 5 m, then turns right again and walks 10 m. Where is he now from his starting point?', ['5 m north', '5 m south', '10 m east', 'At the start'], 0, 'West 10, north 5, east 10: he is 5 m north of the start.', '', '')
Q(X, QA, N, 'Simplification', 'E', '3/5 of 450 + 2/3 of 360 = ?', ['480', '500', '510', '540'], 2, '270 + 240 = 510.', '', '')
Q(X, QA, N, 'Simplification', 'E', '18² − 12² = ?', ['36', '144', '180', '216'], 2, '(18 + 12)(18 − 12) = 30 × 6 = 180.', 'a² − b² = (a + b)(a − b).', '')
Q(X, QA, N, 'Number series', 'M', 'Find the next number: 2, 3, 7, 16, 32, ?', ['48', '52', '57', '64'], 2, 'Differences are squares: 1, 4, 9, 16, then 25: 32 + 25 = 57.', '', '')
Q(X, QA, N, 'Average', 'E', 'The average marks of 30 students are 60. Ten more students with average marks of 80 join. What is the new average?', ['65', '70', '68', '62'], 0, '(1,800 + 800)/40 = 65.', '', '70 is the simple average of 60 and 80, ignoring group sizes.')
Q(X, QA, N, 'Discount', 'E', 'An item marked ₹1,200 is sold at a 15% discount. What is the selling price?', ['₹1,000', '₹1,020', '₹1,050', '₹1,080'], 1, '1,200 × 0.85 = ₹1,020.', '', '')
Q(X, QA, N, 'Mixture and alligation', 'E', 'Rice at ₹40 per kg and ₹60 per kg is mixed in the ratio 3 : 2. What is the price of the mixture per kg?', ['₹48', '₹50', '₹52', '₹45'], 0, '(3 × 40 + 2 × 60)/5 = 240/5 = ₹48.', '', '')
Q(X, EN, E_, 'Error spotting', 'E', 'Find the error: "Each of the boys (a) / were given (b) / a prize. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 1, '"Each of" is singular: "was given".', '', '')
Q(X, EN, E_, 'Phrasal verbs', 'E', 'Fill in the blank: "The meeting was called ___ because of heavy rain."', ['up', 'off', 'on', 'in'], 1, '"Call off" means cancel.', '', '')
Q(X, EN, E_, 'Synonyms', 'E', 'Choose the synonym of PRUDENT.', ['Foolish', 'Wise', 'Rude', 'Lazy'], 1, 'Prudent means acting with care and good judgement.', '', '')
Q(X, GA, G, 'Banking awareness', 'E', 'In banking, KYC stands for:', ['Keep Your Cash', 'Know Your Customer', 'Know Your Credit', 'Key Yield Control'], 1, 'KYC is the process of verifying a customer\'s identity and address.', '', '')
Q(X, GA, G, 'Banking awareness', 'M', 'What is the minimum amount that can be sent through RTGS?', ['No minimum', '₹1 lakh', '₹2 lakh', '₹5 lakh'], 2, 'RTGS is meant for large-value transfers, with a minimum of ₹2 lakh; NEFT has no minimum.', '', '')
Q(X, CO, C, 'Computer memory', 'E', 'Which of these is volatile memory (loses data when power is off)?', ['ROM', 'RAM', 'Hard disk', 'Pen drive'], 1, 'RAM is volatile.', '', '')

# ======================================================== IBPS RRB
X = 'IBPSRRB'
R, N, E_, G, C = 'Reasoning', 'Numerical / Quantitative Aptitude', 'English Language', 'General Awareness (Mains)', 'Computer Knowledge (Mains)'
B5 = 'Five boxes V, W, X, Y and Z are kept one above another (position 1 is the bottom). X is at the top. Two boxes are kept between X and W. Y is kept below W. V is kept immediately above Z.'
BEXP = 'X is 5th; W is 2nd (two boxes between). Y below W is 1st. Z and V take 3rd and 4th with V just above Z. Bottom to top: Y, W, Z, V, X.'
Q(X, RE, R, 'Box puzzle', 'E', B5 + '\n\nWhich box is in the middle?', ['W', 'Z', 'V', 'Y'], 1, BEXP, '', '', set='B5')
Q(X, RE, R, 'Box puzzle', 'E', B5 + '\n\nWhich box is immediately below X?', ['V', 'Z', 'W', 'Y'], 0, BEXP, '', '', set='B5')
Q(X, RE, R, 'Box puzzle', 'E', B5 + '\n\nHow many boxes are between Y and V?', ['1', '2', '3', '0'], 1, BEXP + ' W and Z.', '', '', set='B5')
Q(X, RE, R, 'Box puzzle', 'E', B5 + '\n\nWhich box is at the bottom?', ['W', 'Y', 'Z', 'V'], 1, BEXP, '', '', set='B5')
Q(X, RE, R, 'Inequality', 'E', 'Statement: M > N = O ≥ P; Q < O\nConclusions: I. M > P   II. Q < N', ['Only I', 'Only II', 'Both', 'Neither'], 2, 'M > N = O ≥ P gives M > P. Q < O = N gives Q < N.', '', '')
Q(X, RE, R, 'Coding-decoding', 'E', 'If FARM is coded as 6-1-18-13, how is CROP coded?', ['3-18-15-16', '3-17-15-16', '4-18-15-16', '3-18-14-16'], 0, 'Each letter is replaced by its position in the alphabet: C 3, R 18, O 15, P 16.', '', '')
Q(X, RE, R, 'Order and ranking', 'E', 'Rohan is 12th from the top and 18th from the bottom in his class. How many students are in the class?', ['28', '29', '30', '31'], 1, '12 + 18 − 1 = 29.', '', '30 counts Rohan twice.')
Q(X, QA, N, 'Number series', 'E', 'Find the next number: 4, 9, 19, 39, 79, ?', ['149', '158', '159', '160'], 2, 'Each term is ×2 + 1.', '', '')
Q(X, QA, N, 'Number series', 'E', 'Find the missing number: 1, 8, 27, 64, ?, 216', ['100', '120', '125', '144'], 2, 'Cubes: 5³ = 125.', '', '')
Q(X, QA, N, 'Simplification', 'E', '25 × 16 ÷ 8 + 44 = ?', ['84', '94', '104', '50'], 1, '25 × 16 = 400; ÷ 8 = 50; + 44 = 94.', '', '')
Q(X, QA, N, 'Approximation', 'E', '799.8 ÷ 20.1 + 14.9 × 6.02 ≈ ?', ['110', '120', '130', '140'], 2, '≈ 800 ÷ 20 + 15 × 6 = 40 + 90 = 130.', '', '')
Q(X, QA, N, 'Percentage', 'M', 'A farmer sells 40% of his harvest and then 50% of what is left. He still has 600 kg. How much did he harvest?', ['1,500 kg', '2,000 kg', '2,400 kg', '1,200 kg'], 1, 'Left = H × 0.6 × 0.5 = 0.3H = 600, so H = 2,000 kg.', '', '')
Q(X, QA, N, 'Simple interest', 'E', 'A farmer takes a crop loan of ₹50,000 at 7% simple interest a year. What interest does he pay for one year?', ['₹3,000', '₹3,500', '₹4,000', '₹7,000'], 1, '50,000 × 7/100 = ₹3,500.', '', '')
Q(X, QA, N, 'Speed', 'E', 'A tractor moves at 18 km/h. What is its speed in metres per second?', ['3 m/s', '5 m/s', '6 m/s', '10 m/s'], 1, '18 × 5/18 = 5 m/s.', '', '')
Q(X, EN, E_, 'Antonyms', 'E', 'Choose the antonym of FERTILE.', ['Rich', 'Barren', 'Green', 'Wet'], 1, 'Barren land produces little; fertile land produces much.', '', '')
Q(X, EN, E_, 'Error spotting', 'E', 'Find the error: "The farmers was (a) / happy with the (b) / good monsoon. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 0, '"Farmers" is plural: "were".', '', '')
Q(X, EN, E_, 'Prepositions', 'E', 'Fill in the blank: "The crops were damaged ___ the floods."', ['with', 'by', 'from', 'of'], 1, 'The agent in a passive sentence takes "by".', '', '')
Q(X, GA, G, 'Rural banking', 'E', 'NABARD was established in:', ['1969', '1975', '1982', '1991'], 2, 'NABARD was set up on 12 July 1982 for agriculture and rural development finance.', '', '1975 is when the first Regional Rural Banks were set up.')
Q(X, GA, G, 'Rural banking', 'E', 'The first Regional Rural Banks were set up in:', ['1969', '1975', '1982', '2000'], 1, 'The first RRBs were set up on 2 October 1975; the RRB Act followed in 1976.', '', '')
Q(X, GA, G, 'Rural banking', 'M', 'The Kisan Credit Card scheme was introduced in:', ['1991', '1998', '2004', '2014'], 1, 'KCC was introduced in 1998 to give farmers timely short-term credit.', '', '')
Q(X, CO, C, 'Internet', 'E', 'URL stands for:', ['Uniform Resource Locator', 'Universal Reference Link', 'Unified Routing Line', 'User Resource Locator'], 0, 'A URL is the address of a resource on the web.', '', '')
