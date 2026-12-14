"""Karnataka II PUC Commerce full mock papers (80 marks), original by A2Z Prep.
Question tuple: (marks, question html, options or None, answer html)."""
from schoollib import T as TB

MOCKS = {}

MOCKS['accountancy'] = dict(title='Class 12 Accountancy Mock Paper 1', time='3 hours', marks=80, mins=180,
 instr=['The paper has four parts. Part A: 20 one-mark items (multiple choice, fill in the blanks, match the following, one-sentence answers), all compulsory.',
        'Part B: answer any three of five questions (2 marks each). Part C: answer any three of five (6 marks each). Part D: answer any three of five (12 marks each).',
        'Show working notes wherever needed.'],
 sections=[
 dict(name='Part A · I. Choose the correct answer', note='1 × 5 = 5', qs=[
  (1, 'When the partnership deed is silent, interest on a partner\'s loan to the firm is allowed at', ['5% a year', '6% a year', '10% a year', 'nil'], '<b>6% a year</b> (Section 13 of the Indian Partnership Act 1932).'),
  (1, 'Sacrificing ratio is', ['new ratio − old ratio', 'old ratio − new ratio', 'old ratio + new ratio', 'capital ratio'], '<b>Old ratio − new ratio.</b>'),
  (1, 'Securities premium can be used to', ['pay dividend', 'issue fully paid bonus shares', 'pay salaries', 'buy stock'], '<b>Issue fully paid bonus shares</b> (Section 52).'),
  (1, 'Quick assets do not include', ['cash', 'trade receivables', 'inventories', 'marketable securities'], '<b>Inventories</b> (and prepaid expenses).'),
  (1, 'Purchase of long-term investments is a', ['operating activity', 'investing activity', 'financing activity', 'non-cash activity'], '<b>Investing activity.</b>')]),
 dict(name='Part A · II. Fill in the blanks', note='Choose from: Realisation, Capital Reserve, 2 : 1, AS 3, Executor\'s. 1 × 5 = 5', qs=[
  (1, 'The amount due to a deceased partner is transferred to his ________ Account.', None, '<b>Executor\'s</b>'),
  (1, 'The gain on reissue of forfeited shares is transferred to ________.', None, '<b>Capital Reserve</b>'),
  (1, 'The traditional ideal current ratio is ________.', None, '<b>2 : 1</b>'),
  (1, 'A cash flow statement is prepared as per ________.', None, '<b>AS 3</b>'),
  (1, 'On dissolution, assets are transferred at book value to the ________ Account.', None, '<b>Realisation</b>')]),
 dict(name='Part A · III. Match the following', note='1 × 5 = 5', qs=[
  (5, 'Match column A with column B:' + TB([['a. Gaining ratio', 'i. Financing activity'], ['b. Debentures', 'ii. Vertical analysis'], ['c. Common-size statement', 'iii. New share − old share'], ['d. Interest coverage ratio', 'iv. Borrowed capital'], ['e. Dividend paid', 'v. Solvency ratio']], ['A', 'B']), None,
   '<b>a – iii, b – iv, c – ii, d – v, e – i.</b>')]),
 dict(name='Part A · IV. Answer in one word or one sentence', note='1 × 5 = 5', qs=[
  (1, 'What is a partnership deed?', None, 'A written agreement among partners setting out the terms of the partnership.'),
  (1, 'Give the meaning of goodwill.', None, 'The value of a firm\'s reputation that enables it to earn more than normal profits.'),
  (1, 'What are debentures issued as collateral security?', None, 'Debentures given to a lender as additional security for a loan, in addition to the main security.'),
  (1, 'State the formula for operating ratio.', None, '(Cost of revenue from operations + operating expenses) ÷ net revenue from operations × 100.'),
  (1, 'Give one example of a non-cash expense added back in a cash flow statement.', None, 'Depreciation (also amortisation of goodwill or patents).')]),
 dict(name='Part B · Answer any three', note='2 × 3 = 6', qs=[
  (2, 'State any two contents of a partnership deed.', None, 'Any two: profit-sharing ratio; capital contributed by each partner; interest on capital and drawings; salaries or commission to partners; rules for admission, retirement and dissolution.'),
  (2, 'What is a Realisation Account?', None, 'An account opened on dissolution of a firm to record the sale of assets and payment of liabilities, showing the profit or loss on realisation.'),
  (2, 'What are calls in arrears?', None, 'Amounts called up on shares that shareholders have not paid by the due date. They are shown as a deduction from called-up capital.'),
  (2, 'Name any two tools of financial analysis.', None, 'Any two: comparative statements, common-size statements, ratio analysis, cash flow analysis, trend analysis.'),
  (2, 'What are cash equivalents?', None, 'Short-term, highly liquid investments readily convertible into known amounts of cash with insignificant risk of change in value, usually maturing within three months of acquisition.')]),
 dict(name='Part C · Answer any three', note='6 × 3 = 18', qs=[
  (6, 'Profits of a firm for three years were ₹60,000, ₹70,000 and ₹80,000. Capital employed is ₹5,00,000 and the normal rate of return is 10%. Calculate goodwill at three years\' purchase of super profit.', None,
   'Average profit = (60,000 + 70,000 + 80,000) ÷ 3 = ₹70,000.<br>Normal profit = 5,00,000 × 10% = ₹50,000.<br>Super profit = 70,000 − 50,000 = ₹20,000.<br><b>Goodwill = 20,000 × 3 = ₹60,000.</b>'),
  (6, 'A drew ₹5,000 at the beginning of every month and B drew ₹9,000 at the end of every quarter during the year. Interest on drawings is 10% a year. Calculate interest on drawings of A and B.', None,
   'A: total ₹60,000; average period 6½ months. Interest = 60,000 × 10% × 6.5/12 = <b>₹3,250</b>.<br>B: total ₹36,000; end of each quarter, average period 4½ months. Interest = 36,000 × 10% × 4.5/12 = <b>₹1,350</b>.'),
  (6, 'Pass journal entries: (a) 2,000 9% debentures of ₹100 each issued at 5% premium, redeemable at par; (b) 1,000 9% debentures of ₹100 each issued at par, redeemable at 10% premium. Money received in full on issue.', None,
   '(a) Bank A/c Dr 2,10,000; To 9% Debentures A/c 2,00,000; To Securities Premium A/c 10,000.<br>(b) Bank A/c Dr 1,00,000; Loss on Issue of Debentures A/c Dr 10,000; To 9% Debentures A/c 1,00,000; To Premium on Redemption of Debentures A/c 10,000.'),
  (6, 'Prepare a comparative Statement of Profit and Loss: revenue from operations ₹5,00,000 (Year 1) and ₹6,00,000 (Year 2); cost of revenue from operations ₹3,00,000 and ₹3,90,000; other expenses ₹50,000 and ₹60,000; tax rate 30%.', None,
   TB([['Revenue from operations', '5,00,000', '6,00,000', '1,00,000', '20%'], ['Less cost of revenue', '3,00,000', '3,90,000', '90,000', '30%'], ['Gross profit', '2,00,000', '2,10,000', '10,000', '5%'], ['Less other expenses', '50,000', '60,000', '10,000', '20%'], ['Profit before tax', '1,50,000', '1,50,000', '0', '0%'], ['Less tax 30%', '45,000', '45,000', '0', '0%'], ['Profit after tax', '1,05,000', '1,05,000', '0', '0%']], ['Particulars', 'Year 1 ₹', 'Year 2 ₹', 'Change ₹', 'Change %'])
   + 'Revenue grew 20% but costs grew 30%, so profit did not grow.'),
  (6, 'A, B and C share profits 3:2:1. B retires. A and C will share future profits 3:1. Goodwill of the firm is valued at ₹60,000. Calculate the gaining ratio and pass the journal entry for goodwill.', None,
   'A gains 3/4 − 3/6 = 3/12; C gains 1/4 − 1/6 = 1/12. <b>Gaining ratio 3 : 1.</b><br>B\'s share of goodwill = 60,000 × 2/6 = ₹20,000.<br><b>A\'s Capital A/c Dr 15,000; C\'s Capital A/c Dr 5,000; To B\'s Capital A/c 20,000</b> (being B\'s share of goodwill adjusted in the gaining ratio).')]),
 dict(name='Part D · Answer any three', note='12 × 3 = 36', qs=[
  (12, 'A and B share profits 3:2. Their balance sheet: Creditors ₹30,000; General Reserve ₹10,000; Capitals A ₹60,000, B ₹40,000 | Cash ₹15,000; Debtors ₹25,000; Stock ₹30,000; Furniture ₹20,000; Building ₹50,000. C is admitted for 1/5 share on these terms: (i) C brings ₹30,000 capital and ₹10,000 premium for goodwill in cash; (ii) building is appreciated by 10%; (iii) stock is reduced by ₹3,000; (iv) a provision for doubtful debts of ₹1,000 is created. Prepare Revaluation Account, partners\' Capital Accounts and the new Balance Sheet.', None,
   '<b>Revaluation A/c:</b> Dr stock ₹3,000, provision ₹1,000, profit to A ₹600 and B ₹400 | Cr building ₹5,000. (Profit ₹1,000 shared 3:2.)<br>'
   '<b>Goodwill:</b> C\'s premium ₹10,000 to A and B in the sacrificing ratio = old ratio 3:2 (no new ratio given): A ₹6,000, B ₹4,000.<br><b>General Reserve</b> ₹10,000: A ₹6,000, B ₹4,000.<br>'
   + TB([['Balance b/d', '60,000', '40,000', '—'], ['Cash', '—', '—', '30,000'], ['Revaluation profit', '600', '400', '—'], ['Premium for goodwill', '6,000', '4,000', '—'], ['General Reserve', '6,000', '4,000', '—'], ['Balance c/d', '72,600', '48,400', '30,000']], ['Capital A/cs (Cr side)', 'A', 'B', 'C'])
   + '<b>New Balance Sheet:</b> Creditors 30,000; Capitals A 72,600, B 48,400, C 30,000 = <b>₹1,81,000</b> | Cash (15,000 + 30,000 + 10,000) 55,000; Debtors 25,000 − 1,000 = 24,000; Stock 27,000; Furniture 20,000; Building 55,000 = <b>₹1,81,000</b>.'),
  (12, 'X Ltd issued 20,000 equity shares of ₹10 each at ₹2 premium, payable ₹3 on application, ₹5 on allotment (including premium) and ₹4 on first and final call. Applications were received for 25,000 shares; applications for 5,000 shares were rejected and money refunded; the rest were allotted. All money was received except the call on 500 shares held by Ravi. These shares were forfeited, and 300 of them were reissued at ₹9 per share fully paid. Pass journal entries.', None,
   '1. Bank Dr 75,000; To Share Application 75,000.<br>2. Share Application Dr 75,000; To Share Capital 60,000; To Bank 15,000 (refund).<br>3. Share Allotment Dr 1,00,000; To Share Capital 60,000; To Securities Premium 40,000.<br>4. Bank Dr 1,00,000; To Share Allotment 1,00,000.<br>'
   '5. Share First and Final Call Dr 80,000; To Share Capital 80,000.<br>6. Bank Dr 78,000; Calls in Arrears Dr 2,000; To Share First and Final Call 80,000.<br>7. Forfeiture: Share Capital Dr 5,000; To Calls in Arrears 2,000; To Share Forfeiture 3,000 (₹6 per share received on capital).<br>'
   '8. Reissue: Bank Dr 2,700; Share Forfeiture Dr 300; To Share Capital 3,000.<br>9. Share Forfeiture Dr 1,500; To Capital Reserve 1,500 (300 × ₹6 = 1,800 − 300 discount). A balance of ₹1,200 remains on the 200 shares not reissued.'),
  (12, 'From the following, calculate: (a) current ratio, (b) quick ratio, (c) inventory turnover ratio, (d) gross profit ratio, (e) debt-equity ratio, (f) return on investment. Revenue from operations ₹10,00,000; cost of revenue from operations ₹7,00,000; operating expenses ₹1,00,000; opening inventory ₹80,000; closing inventory ₹1,20,000; current assets ₹4,00,000 (including closing inventory and prepaid expenses of ₹10,000); current liabilities ₹2,00,000; shareholders\' funds ₹6,00,000; 10% debentures ₹4,00,000.', None,
   '(a) Current ratio = 4,00,000 ÷ 2,00,000 = <b>2 : 1</b>.<br>(b) Quick assets = 4,00,000 − 1,20,000 − 10,000 = 2,70,000; quick ratio = <b>1.35 : 1</b>.<br>(c) Average inventory = (80,000 + 1,20,000) ÷ 2 = 1,00,000; inventory turnover = 7,00,000 ÷ 1,00,000 = <b>7 times</b>.<br>'
   '(d) Gross profit = 3,00,000; GP ratio = <b>30%</b>.<br>(e) Debt-equity = 4,00,000 ÷ 6,00,000 = <b>0.67 : 1</b>.<br>(f) PBIT = 10,00,000 − 7,00,000 − 1,00,000 = 2,00,000; capital employed = 6,00,000 + 4,00,000 = 10,00,000; ROI = <b>20%</b>.'),
  (12, 'A and B are partners sharing 3:2 with capitals (fluctuating) of ₹2,00,000 and ₹1,50,000 on 1 April. The deed provides: interest on capital 8% a year; B\'s salary ₹2,000 a month; A\'s commission ₹10,000; interest on drawings 10% a year. A drew ₹24,000 and B ₹18,000 evenly during the year (average period 6 months). Net profit is ₹1,60,000. Prepare the Profit and Loss Appropriation Account and partners\' Capital Accounts.', None,
   'Interest on capital: A 16,000; B 12,000. B\'s salary 24,000. A\'s commission 10,000. Interest on drawings: A 24,000 × 10% × 6/12 = 1,200; B 900.<br>'
   '<b>Appropriation A/c:</b> Cr net profit 1,60,000 + interest on drawings 2,100 = 1,62,100. Dr interest on capital 28,000 + salary 24,000 + commission 10,000 = 62,000. Balance <b>₹1,00,100</b>: A 60,060; B 40,040.<br>'
   '<b>Capital A/cs:</b> A = 2,00,000 + 16,000 + 10,000 + 60,060 − 24,000 − 1,200 = <b>₹2,60,860</b>. B = 1,50,000 + 12,000 + 24,000 + 40,040 − 18,000 − 900 = <b>₹2,07,140</b>.'),
  (12, 'Prepare a cash flow statement. Balance sheets (Year 1 → Year 2): equity share capital ₹3,00,000 → ₹4,00,000; surplus (P&L) ₹50,000 → ₹1,10,000; 12% debentures ₹1,00,000 → ₹60,000; trade payables ₹40,000 → ₹55,000 | property, plant and equipment (net) ₹2,60,000 → ₹3,40,000; inventories ₹70,000 → ₹85,000; trade receivables ₹90,000 → ₹80,000; cash ₹70,000 → ₹1,20,000. Additional information: depreciation ₹40,000; debentures were redeemed at par at the start of the year and interest of ₹7,200 was paid on the remainder; dividend paid ₹20,000; ignore tax.', None,
   'Net profit = 1,10,000 − 50,000 + dividend 20,000 = ₹80,000.<br><b>A. Operating:</b> 80,000 + depreciation 40,000 + interest 7,200 = 1,27,200; − increase in inventories 15,000 + decrease in receivables 10,000 + increase in payables 15,000 = <b>₹1,37,200</b>.<br>'
   '<b>B. Investing:</b> purchase of PPE = 3,40,000 − 2,60,000 + 40,000 = 1,20,000 → <b>(₹1,20,000)</b>.<br><b>C. Financing:</b> shares 1,00,000 − debentures redeemed 40,000 − interest 7,200 − dividend 20,000 = <b>₹32,800</b>.<br>'
   'Net increase = 1,37,200 − 1,20,000 + 32,800 = <b>₹50,000</b> = closing cash 1,20,000 − opening 70,000. ✓')])])

MOCKS['business-studies'] = dict(title='Class 12 Business Studies Mock Paper 1', time='3 hours', marks=80, mins=180,
 instr=['The paper has four parts. Part A: 20 one-mark items (multiple choice, fill in the blanks, match the following, one-word/one-sentence answers), all compulsory.',
        'Part B: answer any six of ten (2 marks each, two or three sentences). Part C: answer any six of ten (4 marks each, ten to twelve sentences). Part D: answer any three of five (8 marks each, twenty to twenty-five sentences).'],
 sections=[
 dict(name='Part A · I. Choose the correct answer', note='1 × 5 = 5', qs=[
  (1, 'The essence of management is', ['planning', 'coordination', 'staffing', 'controlling'], '<b>Coordination.</b>'),
  (1, '"One boss for each employee" refers to', ['unity of direction', 'unity of command', 'scalar chain', 'order'], '<b>Unity of command.</b>'),
  (1, 'Which of these cannot be delegated?', ['authority', 'responsibility', 'accountability', 'work'], '<b>Accountability.</b>'),
  (1, 'Training given on dummy machines away from the workplace is', ['apprenticeship', 'internship', 'vestibule training', 'induction'], '<b>Vestibule training.</b>'),
  (1, 'Under the 2021 rules, a complaint worth ₹1.5 crore is filed with the', ['District Commission', 'State Commission', 'National Commission', 'Supreme Court'], '<b>State Commission</b> (above ₹50 lakh up to ₹2 crore).')]),
 dict(name='Part A · II. Fill in the blanks', note='Choose from: premises, financial, divisional, 1991, packaging. 1 × 5 = 5', qs=[
  (1, 'Assumptions about the future made in planning are called planning ________.', None, '<b>premises</b>'),
  (1, 'A multi-product company usually adopts a ________ structure.', None, '<b>divisional</b>'),
  (1, 'Bonus is a ________ incentive.', None, '<b>financial</b>'),
  (1, 'The New Industrial Policy was announced in ________.', None, '<b>1991</b>'),
  (1, 'Wrapping and containing a product is called ________.', None, '<b>packaging</b>')]),
 dict(name='Part A · III. Match the following', note='1 × 5 = 5', qs=[
  (5, 'Match column A with column B:' + TB([['a. Esprit de corps', 'i. Semantic barrier'], ['b. Jargon', 'ii. Team spirit'], ['c. Capital budgeting', 'iii. Agricultural products'], ['d. Agmark', 'iv. Key result areas'], ['e. Critical point control', 'v. Investment decision']], ['A', 'B']), None,
   '<b>a – ii, b – i, c – v, d – iii, e – iv.</b>')]),
 dict(name='Part A · IV. Answer in one word or one sentence', note='1 × 5 = 5', qs=[
  (1, 'What is efficiency?', None, 'Doing a task correctly with minimum cost (optimum use of resources).'),
  (1, 'Who is called the father of scientific management?', None, 'F. W. Taylor.'),
  (1, 'What is the first step in the controlling process?', None, 'Setting performance standards.'),
  (1, 'Name the highest need in Maslow\'s hierarchy.', None, 'Self-actualisation need.'),
  (1, 'What is a zero-level channel?', None, 'Direct sale by the manufacturer to the customer, with no middlemen.')]),
 dict(name='Part B · Answer any six', note='2 × 6 = 12', qs=[
  (2, 'State any two features of management.', None, 'Any two: goal-oriented; pervasive; multidimensional; continuous; group activity; dynamic; intangible.'),
  (2, 'What is the scalar chain?', None, 'The formal line of authority from the highest to the lowest rank; Fayol allowed a "gang plank" for quick direct communication between equals.'),
  (2, 'Give two examples of the economic environment.', None, 'Any two: interest rates, inflation, monetary and fiscal policy, per-capita income, stock market conditions.'),
  (2, 'What is a policy? Give an example.', None, 'A general guide to thinking and action that allows discretion, e.g. "we buy only from approved suppliers".'),
  (2, 'Distinguish formal and informal organisation (any one point).', None, 'Formal organisation is deliberately created by management with official rules; informal organisation arises on its own from social interaction.'),
  (2, 'Name any two internal sources of recruitment.', None, 'Transfers and promotions.'),
  (2, 'What is management by exception?', None, 'Only significant deviations beyond an acceptable range are reported to management, so managers focus on important problems.'),
  (2, 'State two factors affecting the dividend decision.', None, 'Any two: amount of earnings, stability of earnings, stability of dividends, growth opportunities, cash flow position, taxation policy, legal constraints.'),
  (2, 'What is a label?', None, 'Information printed on a package or product about the product, its use, price, contents and maker.'),
  (2, 'State any two rights of consumers.', None, 'Any two: right to safety, to be informed, to choose, to be heard, to seek redressal, to consumer education.')]),
 dict(name='Part C · Answer any six', note='4 × 6 = 24', qs=[
  (4, 'Explain management as an art.', None, 'Art is the skilful and personal application of knowledge. Management has: (1) existence of theoretical knowledge, (2) personalised application — each manager applies it in his own way, (3) based on practice and creativity — managers improve through experience. So management is an art.'),
  (4, 'Explain any four of Fayol\'s principles.', None, 'Any four, e.g. division of work (specialisation raises efficiency); unity of command (one boss); unity of direction (one plan for one objective); scalar chain (line of authority with gang plank); equity; stability of tenure; initiative; esprit de corps — each with a one-line explanation.'),
  (4, 'Explain the importance of the business environment (any four).', None, 'Identifying opportunities and first-mover advantage; identifying threats and early warning signals; tapping useful resources; coping with rapid changes; assisting planning and policy; improving performance.'),
  (4, 'Explain any four limitations of planning.', None, 'Leads to rigidity; may not work in a dynamic environment; reduces creativity; involves huge costs; is time-consuming; does not guarantee success.'),
  (4, 'Explain the elements of delegation.', None, 'Authority: the right to command, flows downward. Responsibility: the obligation to perform the assigned task, flows upward. Accountability: answerability for the final result; it cannot be delegated and flows upward.'),
  (4, 'Explain any four methods of training.', None, 'Induction training (introducing new employees); apprenticeship (learning under a master worker); internship (joint programme of an institution and a firm); vestibule training (on dummy equipment away from the shop floor).'),
  (4, 'Explain any four barriers to communication.', None, 'Semantic (jargon, poor translation); psychological (premature evaluation, distrust); organisational (rigid rules, complex structure, status); personal (fear of challenge to authority, lack of incentive) — each with an example.'),
  (4, 'Explain the relationship between planning and controlling.', None, 'Planning sets standards; controlling checks performance against them. Planning without controlling is meaningless and controlling without planning is blind. Planning looks ahead and controlling looks back, but controlling also improves future planning.'),
  (4, 'Explain any four factors affecting working capital requirements.', None, 'Nature of business, scale of operations, business cycle, seasonal factors, production cycle, credit allowed and availed, operating efficiency, availability of raw material, growth prospects, competition, inflation (any four explained).'),
  (4, 'Explain the functions of packaging.', None, 'Product identification; product protection (spoilage, breakage); facilitating use (convenient size and shape); product promotion (attractive design attracts buyers).')]),
 dict(name='Part D · Answer any three', note='8 × 3 = 24', qs=[
  (8, 'Explain the techniques of scientific management.', None, 'Functional foremanship (8 specialists: route clerk, instruction card clerk, time and cost clerk, disciplinarian; speed boss, gang boss, repair boss, inspector); standardisation and simplification of work; method study; motion study; time study; fatigue study; differential piece wage system (higher rate for those who reach the standard) — each explained with its purpose.'),
  (8, 'Explain the steps in the planning process.', None, '1 Setting objectives; 2 developing premises (assumptions); 3 identifying alternative courses of action; 4 evaluating alternatives; 5 selecting an alternative; 6 implementing the plan; 7 follow-up action — each explained.'),
  (8, 'Explain the steps in the selection process.', None, 'Preliminary screening; selection tests (intelligence, aptitude, personality, trade, interest); employment interview; reference and background checks; selection decision; medical examination; job offer; contract of employment — each explained.'),
  (8, 'What is a financial decision? Explain the three financial decisions and the factors affecting any one.', None, 'Investment decision (long-term assets, capital budgeting; factors: cash flows, rate of return, investment criteria); financing decision (debt vs equity; factors: cost, risk, flotation cost, cash flow position, control, market conditions); dividend decision (distribution vs retention; factors: earnings, stability, growth, cash flow, taxation, legal constraints).'),
  (8, 'Explain the rights and responsibilities of consumers.', None, 'Rights: safety, to be informed, to choose, to be heard, to seek redressal, to consumer education. Responsibilities: be aware, buy standardised goods (ISI, Agmark, Hallmark), read labels, ask for a cash memo, file complaints, be honest, form consumer associations, respect the environment.')])])

MOCKS['economics'] = dict(title='Class 12 Economics Mock Paper 1', time='3 hours', marks=80, mins=180,
 instr=['Part A: 20 one-mark items, all compulsory. Part B: answer any six of ten (2 marks). Part C: answer any five of nine (4 marks). Part D: answer any three of five (6 marks). Part E: answer any two of three practical-oriented questions (5 marks).',
        'Draw diagrams wherever necessary.'],
 sections=[
 dict(name='Part A · I. Choose the correct answer', note='1 × 5 = 5', qs=[
  (1, 'When marginal utility is zero, total utility is', ['zero', 'minimum', 'maximum', 'negative'], '<b>Maximum.</b>'),
  (1, 'The PPC is concave to the origin because of', ['constant MOC', 'increasing MOC', 'decreasing MOC', 'unlimited resources'], '<b>Increasing marginal opportunity cost.</b>'),
  (1, 'Under perfect competition, a firm is a', ['price maker', 'price taker', 'monopolist', 'cartel member'], '<b>Price taker.</b>'),
  (1, 'If MPC is 0.75, the investment multiplier is', ['3', '4', '0.25', '1.33'], '<b>4</b> = 1/(1 − 0.75).'),
  (1, 'Borrowing by the government is a', ['revenue receipt', 'capital receipt', 'revenue expenditure', 'tax'], '<b>Capital receipt.</b>')]),
 dict(name='Part A · II. Fill in the blanks', note='Choose from: depreciation, repo, 1936, flow, double coincidence of wants. 1 × 5 = 5', qs=[
  (1, 'Keynes\'s General Theory was published in ________.', None, '<b>1936</b>'),
  (1, 'Income is a ________ variable.', None, '<b>flow</b>'),
  (1, 'NDP = GDP − ________.', None, '<b>depreciation</b>'),
  (1, 'The rate at which the RBI lends to commercial banks is the ________ rate.', None, '<b>repo</b>'),
  (1, 'The main difficulty of barter is the lack of ________.', None, '<b>double coincidence of wants</b>')]),
 dict(name='Part A · III. Match the following', note='1 × 5 = 5', qs=[
  (5, 'Match column A with column B:' + TB([['a. Opportunity cost', 'i. Price ceiling'], ['b. Shortage', 'ii. Next best alternative'], ['c. MPC + MPS', 'iii. Current account'], ['d. Export of services', 'iv. 1'], ['e. Shut-down point', 'v. Minimum AVC']], ['A', 'B']), None,
   '<b>a – ii, b – i, c – iv, d – iii, e – v.</b>')]),
 dict(name='Part A · IV. Answer in one word or one sentence', note='1 × 5 = 5', qs=[
  (1, 'What is marginal utility?', None, 'The addition to total utility from consuming one more unit of a good.'),
  (1, 'What is a production function?', None, 'The technical relation showing the maximum output from given quantities of inputs.'),
  (1, 'Define equilibrium price.', None, 'The price at which quantity demanded equals quantity supplied.'),
  (1, 'What is the formula for primary deficit?', None, 'Primary deficit = fiscal deficit − interest payments.'),
  (1, 'What is a managed floating exchange rate?', None, 'A market-determined exchange rate in which the central bank intervenes to limit fluctuations.')]),
 dict(name='Part B · Answer any six', note='2 × 6 = 12', qs=[
  (2, 'Distinguish microeconomics from macroeconomics.', None, 'Microeconomics studies individual units such as a consumer, a firm or a market; macroeconomics studies the economy as a whole: national income, employment, the price level.'),
  (2, 'State the law of diminishing marginal utility.', None, 'As more units of a good are consumed in succession, the marginal utility from each additional unit falls, other things remaining constant.'),
  (2, 'Give two determinants of demand.', None, 'Any two: price of the good, income, prices of related goods, tastes and preferences, expectations.'),
  (2, 'What are returns to scale?', None, 'The change in output when all inputs are changed in the same proportion in the long run: increasing, constant or decreasing.'),
  (2, 'What is break-even point?', None, 'The output at which price = minimum average cost, so the firm earns only normal profit (TR = TC).'),
  (2, 'What is a price floor? Give an example.', None, 'A minimum price fixed above the equilibrium price, e.g. the minimum support price for wheat.'),
  (2, 'Distinguish stock and flow with one example each.', None, 'A stock is measured at a point in time (wealth, capital); a flow over a period of time (income, investment).'),
  (2, 'What is the money multiplier?', None, 'The ratio of total deposits created to the initial deposit; money multiplier = 1 ÷ legal reserve ratio.'),
  (2, 'What are public goods?', None, 'Goods that are non-rival and non-excludable, e.g. national defence, street lighting.'),
  (2, 'What is the balance of trade?', None, 'The difference between the value of exports and imports of goods.')]),
 dict(name='Part C · Answer any five', note='4 × 5 = 20', qs=[
  (4, 'Explain the central problems of an economy.', None, 'What to produce (which goods and how much); how to produce (labour- or capital-intensive technique); for whom to produce (distribution of output among people) — arising from scarcity of resources with alternative uses.'),
  (4, 'Explain consumer equilibrium with the indifference curve approach.', None, 'The consumer reaches the highest indifference curve allowed by the budget line, where the budget line is tangent to the IC: MRS = Px/Py, and the IC is convex at that point. Diagram: budget line touching IC₂ at E.'),
  (4, 'Explain the relationship between MC and AC.', None, 'When MC < AC, AC falls; when MC > AC, AC rises; MC = AC at the minimum point of AC. MC cuts AC from below at its lowest point. Diagram of U-shaped AC and MC.'),
  (4, 'Explain the effect of an increase in demand on equilibrium price and quantity.', None, 'Demand shifts right; at the old price there is excess demand; competition among buyers raises the price until a new equilibrium is reached with higher price and higher quantity. Diagram with D shifting to D′.'),
  (4, 'Explain the three methods of measuring national income.', None, 'Value-added (product) method: sum of value added by all producers; income method: compensation of employees + operating surplus + mixed income; expenditure method: C + I + G + (X − M).'),
  (4, 'Explain any four functions of money.', None, 'Medium of exchange; unit of account; store of value; standard of deferred payment — each explained.'),
  (4, 'Explain the instruments of monetary policy.', None, 'Repo rate, reverse repo rate, bank rate, cash reserve ratio, statutory liquidity ratio, open market operations — how each changes money supply (any four).'),
  (4, 'Distinguish revenue expenditure and capital expenditure with examples.', None, 'Revenue expenditure does not create assets or reduce liabilities (salaries, interest, subsidies); capital expenditure creates assets or reduces liabilities (roads, buildings, loans given, repayment of loans).'),
  (4, 'Explain the components of the current account of the BoP.', None, 'Trade in goods (exports and imports), trade in services (invisibles: transport, software, tourism), primary income (interest, dividends, wages), secondary income/transfers (remittances, gifts).')]),
 dict(name='Part D · Answer any three', note='6 × 3 = 18', qs=[
  (6, 'Explain the law of variable proportions with a schedule and diagram.', None, 'With one variable input and others fixed: Stage I — TP rises at increasing rate, MP rises (better use of fixed factor); Stage II — TP rises at diminishing rate, MP falls but positive; Stage III — TP falls, MP negative. Schedule (e.g. L = 1…6, TP 10, 24, 36, 44, 48, 46) and TP/MP diagram.'),
  (6, 'Explain the conditions of producer\'s equilibrium under perfect competition.', None, '(1) MR = MC (with p = MR); (2) MC must be rising at that output (MC cuts MR from below). Short run: produce if p ≥ minimum AVC. Diagram with horizontal MR and U-shaped MC; equilibrium at the rising part of MC.'),
  (6, 'Explain the process of credit creation by commercial banks.', None, 'A deposit is partly kept as reserves (LRR) and the rest is lent; loans return as deposits in the banking system and are lent again; total deposits = initial deposit × 1/LRR. Example with ₹1,000 and 20% LRR giving ₹5,000. Limits: LRR, demand for loans, leakages.'),
  (6, 'Explain the determination of equilibrium income using AD and AS.', None, 'AD = C + I; AS is the 45° line Y. Equilibrium where AD = AS. If AD > AS, inventories fall and output rises; if AD < AS, inventories pile up and output falls. Diagram: AD line with intercept C̄ + Ī cutting the 45° line at E. Equivalent: S = I.'),
  (6, 'Explain the objectives of the government budget.', None, 'Reallocation of resources (public goods, discouraging harmful goods); reducing inequality of income and wealth (progressive taxes, subsidies); economic stability (controlling inflation and deflation); management of public enterprises; economic growth; reducing regional disparities.')]),
 dict(name='Part E · Answer any two (practical-oriented)', note='5 × 2 = 10', qs=[
  (5, 'A consumer has ₹120. Px = ₹10, Py = ₹20. (a) Write the budget equation. (b) Find the intercepts. (c) What happens to the budget line if income rises to ₹160?', None, '(a) 10x + 20y = 120. (b) x-intercept 12, y-intercept 6. (c) It shifts outward parallel: new intercepts 16 and 8.'),
  (5, 'From qd = 100 − 2p and qs = 20 + 2p, find equilibrium price and quantity. What happens if the government fixes a ceiling of ₹15?', None, 'Equilibrium: 100 − 2p = 20 + 2p → p = ₹20, q = 60. At ₹15: qd = 70, qs = 50 → shortage of 20 units.'),
  (5, 'GDPmp ₹1,000 crore; depreciation ₹80 crore; NFIA ₹20 crore; indirect taxes ₹120 crore; subsidies ₹20 crore. Calculate NDPmp, GNPmp and national income.', None, 'NDPmp = 1,000 − 80 = ₹920 crore. GNPmp = 1,000 + 20 = ₹1,020 crore. Net indirect taxes = 120 − 20 = 100. National income (NNPfc) = 1,000 − 80 + 20 − 100 = <b>₹840 crore</b>.')])])

MOCKS['statistics'] = dict(title='Class 12 Statistics Mock Paper 1', time='3 hours', marks=80, mins=180,
 instr=['Section A: 20 one-mark items, all compulsory. Section B: answer any five of eight (2 marks). Section C: answer any four of seven (5 marks) and any two of four (5 marks). Section D: answer any two of three (10 marks).',
        'Statistical tables and graph sheets may be used. Scientific calculators are allowed. Show all working.'],
 sections=[
 dict(name='Section A · I. Choose the correct answer', note='1 × 5 = 5', qs=[
  (1, 'The index number that satisfies both time reversal and factor reversal tests is', ['Laspeyres', 'Paasche', 'Fisher', 'Kelly'], '<b>Fisher\'s index.</b>'),
  (1, 'For a Poisson distribution', ['mean > variance', 'mean = variance', 'mean < variance', 'variance = 0'], '<b>Mean = variance.</b>'),
  (1, 'Rejecting a true null hypothesis is', ['Type I error', 'Type II error', 'standard error', 'sampling error'], '<b>Type I error.</b>'),
  (1, 'The chart used for the number of defects per unit is the', ['X̄ chart', 'R chart', 'p chart', 'c chart'], '<b>c chart.</b>'),
  (1, 'A transportation problem is balanced when', ['supply > demand', 'supply = demand', 'demand > supply', 'costs are equal'], '<b>Total supply = total demand.</b>')]),
 dict(name='Section A · II. Fill in the blanks', note='Choose from: 15–49, seasonal, 1.96, saddle point, Δ⁴. 1 × 5 = 5', qs=[
  (1, 'GFR is calculated per 1,000 women in the age group ________.', None, '<b>15–49</b>'),
  (1, 'A rise in sales every festival season is ________ variation.', None, '<b>seasonal</b>'),
  (1, 'The two-tailed critical value of Z at 5% is ________.', None, '<b>1.96</b>'),
  (1, 'When maximin equals minimax, the game has a ________.', None, '<b>saddle point</b>'),
  (1, 'With four known values, we assume ________y₀ = 0 to find a missing value.', None, '<b>Δ⁴</b>')]),
 dict(name='Section A · III. Match the following', note='1 × 5 = 5', qs=[
  (5, 'Match column A with column B:' + TB([['a. eₓ', 'i. √(2AO/C)'], ['b. Binomial variance', 'ii. Tₓ ÷ lₓ'], ['c. EOQ', 'iii. npq'], ['d. Real wage', 'iv. (r − 1)(c − 1)'], ['e. Chi-square d.f.', 'v. Money wage ÷ CLI × 100']], ['A', 'B']), None,
   '<b>a – ii, b – iii, c – i, d – v, e – iv.</b>')]),
 dict(name='Section A · IV. Answer in one sentence', note='1 × 5 = 5', qs=[
  (1, 'What is a vital event?', None, 'A demographic event such as a birth, death, marriage, divorce or migration.'),
  (1, 'Define a time series.', None, 'A set of observations of a variable arranged in chronological order.'),
  (1, 'What is a statistic?', None, 'A numerical value computed from sample observations, such as the sample mean.'),
  (1, 'What are assignable causes?', None, 'Identifiable causes of variation (faulty machine, bad material, untrained operator) that can be found and removed.'),
  (1, 'What is a feasible solution in LPP?', None, 'A set of values of the decision variables that satisfies all the constraints and non-negativity conditions.')]),
 dict(name='Section B · Answer any five', note='2 × 5 = 10', qs=[
  (2, 'Births 2,400 and population 1,20,000. Find CBR.', None, 'CBR = 2,400 ÷ 1,20,000 × 1,000 = <b>20 per thousand</b>.'),
  (2, 'State any two uses of index numbers.', None, 'Any two: measure price changes (inflation); deflate money values (real wages); help frame policy; economic barometers; compare trends.'),
  (2, 'Mention the components of a time series.', None, 'Secular trend, seasonal variation, cyclical variation, irregular variation.'),
  (2, 'State two assumptions of interpolation.', None, 'No sudden jumps or falls in the data; the data change smoothly (polynomial form); periodicity absent.'),
  (2, 'Write the mean and variance of a binomial distribution.', None, 'Mean = np; variance = npq.'),
  (2, 'Define standard error.', None, 'The standard deviation of the sampling distribution of a statistic; SE of the mean = σ/√n.'),
  (2, 'Distinguish process control and product control.', None, 'Process control monitors the process during production with control charts; product control inspects finished lots by sampling to accept or reject them.'),
  (2, 'Write the formula for EOQ.', None, 'EOQ = √(2AO/C), A annual demand, O ordering cost per order, C carrying cost per unit per year.')]),
 dict(name='Section C · VI. Answer any four', note='5 × 4 = 20', qs=[
  (5, 'From Σp₀q₀ = 200, Σp₁q₀ = 242, Σp₀q₁ = 250, Σp₁q₁ = 250, compute Laspeyres, Paasche and Fisher price indices.', None, 'Laspeyres = 242/200 × 100 = <b>121</b>. Paasche = 250/250 × 100 = <b>100</b>. Fisher = √(121 × 100) = <b>110</b>.'),
  (5, 'Compute 3-year moving averages for: 4, 6, 8, 10, 9, 11, 13.', None, '(4+6+8)/3 = 6; (6+8+10)/3 = 8; (8+10+9)/3 = 9; (10+9+11)/3 = 10; (9+11+13)/3 = 11. Placed against years 2 to 6.'),
  (5, 'Estimate the missing value: x 1, 2, 3, 4, 5; y 7, ?, 13, 21, 37 (assume Δ⁴y₀ = 0).', None, 'y₄ − 4y₃ + 6y₂ − 4y₁ + y₀ = 0 → 37 − 84 + 78 − 4y₁ + 7 = 0 → 4y₁ = 38 → <b>y₁ = 9.5</b>.'),
  (5, 'For a binomial distribution with n = 5 and p = 0.2, find the mean, variance and P(X = 0).', None, 'Mean = 1; variance = 0.8; P(X = 0) = (0.8)⁵ = <b>0.32768</b>.'),
  (5, 'A sample of 100 has mean 52; population SD 10. Test H₀: μ = 50 at 5% (two-tailed).', None, 'SE = 1; Z = 2; |Z| = 2 > 1.96, so <b>reject H₀</b>.'),
  (5, 'Ten pieces of cloth showed 40 defects in all. Find the control limits for the c chart.', None, 'c̄ = 4; UCL = 4 + 3√4 = <b>10</b>; CL = 4; LCL = 4 − 6 = −2 → <b>0</b>.'),
  (5, 'Annual demand 1,000 units; ordering cost ₹50; carrying cost ₹4 per unit per year. Find EOQ and the number of orders.', None, 'EOQ = √(2 × 1,000 × 50 ÷ 4) = √25,000 ≈ <b>158 units</b>; orders ≈ 1,000 ÷ 158 ≈ <b>6.3</b> a year.')]),
 dict(name='Section C · VII. Answer any two', note='5 × 2 = 10', qs=[
  (5, 'Find the standardised death rates of towns A and B (direct method) and compare. Standard population (thousands): 0–30: 50, 30+: 50. ASDR per 1,000 — A: 4 and 20; B: 5 and 18.', None, 'STDR A = (4 × 50 + 20 × 50) ÷ 100 = 12. STDR B = (5 × 50 + 18 × 50) ÷ 100 = 11.5. <b>Town B is healthier</b> (lower STDR).'),
  (5, 'Fit a straight-line trend to: 2021 10, 2022 12, 2023 15, 2024 17, 2025 21, and estimate 2026.', None, 'x = year − 2023; Σy = 75, Σxy = 27, Σx² = 10. a = 15, b = 2.7; y = 15 + 2.7x; 2026 (x = 3): <b>23.1</b>.'),
  (5, 'Find the value of the game and the optimal strategies: A\'s payoffs [[4, 2, 5], [6, 3, 7], [1, 0, 2]].', None, 'Row minima: 2, 3, 0 → maximin 3. Column maxima: 6, 3, 7 → minimax 3. Saddle point at (row 2, column 2): <b>value 3</b>; A plays row 2, B plays column 2.'),
  (5, 'Solve graphically: maximise Z = 3x + 2y subject to x + y ≤ 4, x ≤ 2, y ≤ 3, x, y ≥ 0.', None, 'Corners (0,0), (2,0), (2,2), (1,3), (0,3) give Z = 0, 6, 10, 9, 6. <b>Max Z = 10 at x = 2, y = 2.</b>')]),
 dict(name='Section D · Answer any two', note='10 × 2 = 20', qs=[
  (10, 'Construct a life table from: x = 0, 1, 2, 3; lₓ = 1,000, 960, 950, 945, with l₄ = 940 and T₄ = 30,000. Find dₓ, qₓ, Lₓ, Tₓ and eₓ for x = 0 to 3.', None,
   TB([['0', '1,000', '40', '0.0400', '980', '33,825', '33.83'], ['1', '960', '10', '0.0104', '955', '32,845', '34.21'], ['2', '950', '5', '0.0053', '947.5', '31,890', '33.57'], ['3', '945', '5', '0.0053', '942.5', '30,942.5', '32.74']], ['x', 'lₓ', 'dₓ', 'qₓ', 'Lₓ', 'Tₓ', 'eₓ'])
   + 'dₓ = lₓ − lₓ₊₁; qₓ = dₓ/lₓ; Lₓ = (lₓ + lₓ₊₁)/2; T₃ = L₃ + T₄ = 942.5 + 30,000, and each earlier Tₓ adds Lₓ; eₓ = Tₓ/lₓ.'),
  (10, '(a) Explain the properties of the normal distribution. (b) X is normal with μ = 50 and σ = 5. Find Z for X = 60 and state the area between 40 and 60.', None, '(a) Bell-shaped, symmetric; mean = median = mode; total area 1; asymptotic tails; 68.27% within 1σ, 95.45% within 2σ, 99.73% within 3σ; quartiles equidistant. (b) Z = (60 − 50)/5 = 2; 40 to 60 is μ ± 2σ, area ≈ <b>95.45%</b>.'),
  (10, 'Find an initial basic feasible solution by the North-West Corner Rule and its cost. Costs (₹): S1 → D1 4, D2 6, D3 8; S2 → D1 5, D2 3, D3 7. Supply: S1 50, S2 70. Demand: D1 30, D2 40, D3 50.', None, 'Balanced: 120 = 120. NWCR: S1D1 = 30; S1D2 = 20 (S1 used up); S2D2 = 20; S2D3 = 50. Allocations = 4 = m + n − 1 ✓. Cost = 30×4 + 20×6 + 20×3 + 50×7 = 120 + 120 + 60 + 350 = <b>₹650</b>.')])])

MOCKS['basic-mathematics'] = dict(title='Class 12 Basic Mathematics Mock Paper 1', time='3 hours 15 minutes', marks=80, mins=195,
 instr=['Original practice paper by A2Z Prep following the KSEAB 2025-26 part-wise mark split (A 20, B 12, C 18, D 20, E 10). Not an official KSEAB paper.',
        'Part A is compulsory. Answer the stated number of questions in Parts B to E.', 'Show all working.'],
 sections=[
 dict(name='Part A · I. Choose the correct answer', note='1 × 10 = 10', qs=[
  (1, '|2 3; 4 5| =', ['−2', '22', '2', '−22'], '−2'),
  (1, '⁵C₂ =', ['10', '20', '5', '25'], '10'),
  (1, 'Two dice are thrown. Number of outcomes:', ['36', '12', '21', '6'], '36'),
  (1, 'Number of terms in (x + a)⁸:', ['9', '8', '7', '16'], '9'),
  (1, 'Days of grace on a bill:', ['3', '2', '5', '7'], '3'),
  (1, 'Dividend is calculated on the…', ['face value', 'market value', 'investment', 'brokerage'], 'face value'),
  (1, 'tan 60° =', ['√3', '1/√3', '1', '√3/2'], '√3'),
  (1, 'Centre of x² + y² + 2gx + 2fy + c = 0:', ['(−g, −f)', '(g, f)', '(−f, −g)', '(2g, 2f)'], '(−g, −f)'),
  (1, 'lim (x→0) sin x / x =', ['1', '0', '∞', 'undefined'], '1'),
  (1, '∫eˣ dx =', ['eˣ + C', 'x eˣ + C', 'log x + C', 'eˣ⁺¹ + C'], 'eˣ + C')]),
 dict(name='Part A · II. Fill in the blanks', note='1 × 5 = 5', qs=[
  (1, 'A matrix whose determinant is zero is called ______.', None, 'singular'),
  (1, 'The contrapositive of p → q is ______.', None, '~q → ~p'),
  (1, 'Mean proportional between 4 and 9 is ______.', None, '6'),
  (1, 'The focus of y² = 4ax is ______.', None, '(a, 0)'),
  (1, 'd/dx (log x) = ______.', None, '1/x')]),
 dict(name='Part A · III. Answer in one word or sentence', note='1 × 5 = 5', qs=[
  (1, 'What is 0!?', None, '1'),
  (1, 'Write the duplicate ratio of 2:3.', None, '4:9'),
  (1, 'Where does the optimum of an LPP lie?', None, 'At a corner point of the feasible region.'),
  (1, 'Write the formula for VAT payable.', None, 'Output tax − input tax.'),
  (1, 'Write sin 2A in terms of sin A and cos A.', None, '2 sin A cos A')]),
 dict(name='Part B · Answer any six', note='2 × 6 = 12', qs=[
  (2, 'Find the inverse of A = [3 1; 2 1].', None, '|A| = 1; A⁻¹ = <b>[1 −1; −2 3]</b>.'),
  (2, 'How many committees of 3 can be formed from 7 people?', None, '⁷C₃ = <b>35</b>.'),
  (2, 'One card is drawn from 52. Find P(king or queen).', None, '8/52 = <b>2/13</b>.'),
  (2, 'Resolve 1/[(x − 1)(x − 2)] into partial fractions.', None, '<b>−1/(x − 1) + 1/(x − 2)</b>.'),
  (2, 'Write the truth table of p ∧ q.', None, 'TT → T; TF → F; FT → F; FF → F.'),
  (2, 'Find the fourth proportional to 3, 5 and 12.', None, '5 × 12 ÷ 3 = <b>20</b>.'),
  (2, 'A ₹100 share paying 10% dividend is bought at ₹80. Find the yield.', None, '10/80 × 100 = <b>12.5%</b>.'),
  (2, 'Find the focus and directrix of y² = 12x.', None, 'a = 3: focus <b>(3, 0)</b>, directrix <b>x = −3</b>.'),
  (2, 'Evaluate lim (x→3) (x² − 9)/(x − 3).', None, '(x + 3) → <b>6</b>.')]),
 dict(name='Part C · Answer any six', note='3 × 6 = 18', qs=[
  (3, 'Solve by Cramer\'s rule: 2x + 3y = 8, x − y = −1.', None, 'Δ = −5, Δx = −5, Δy = −10 → <b>x = 1, y = 2</b>.'),
  (3, 'Find the middle term of (x + 2)⁴.', None, 'T₃ = ⁴C₂ x² 2² = <b>24x²</b>.'),
  (3, 'A bill of ₹15,000 is discounted 2 months before the legal due date at 12% p.a. Find BD and the proceeds.', None, 'BD = 15,000 × 0.12 × 2/12 = <b>₹300</b>; proceeds <b>₹14,700</b>.'),
  (3, 'The first unit takes 100 hours; learning rate 80%. Find the total time for 4 units.', None, 'Average for 4 = 64 h; total = <b>256 h</b>.'),
  (3, 'A dealer buys goods for ₹20,000 and sells for ₹25,000. VAT 5%. Find VAT payable.', None, 'Output 1,250 − input 1,000 = <b>₹250</b>.'),
  (3, 'From a point 30 m from a tower\'s foot, the elevation of the top is 60°. Find the height.', None, 'h = 30 tan 60° = <b>30√3 ≈ 51.96 m</b>.'),
  (3, 'Find the centre and radius of x² + y² + 8x − 2y − 8 = 0.', None, 'Centre <b>(−4, 1)</b>; r = √(16 + 1 + 8) = <b>5</b>.'),
  (3, 'Differentiate y = (x² + 1)³.', None, '<b>6x(x² + 1)²</b>.'),
  (3, 'Evaluate ∫(4x³ + 2x − 5) dx.', None, '<b>x⁴ + x² − 5x + C</b>.')]),
 dict(name='Part D · Answer any four', note='5 × 4 = 20', qs=[
  (5, 'A committee of 3 is formed from 5 men and 4 women. In how many ways if it has (a) exactly 2 women, (b) at least 2 women?', None, '(a) ⁴C₂ × ⁵C₁ = <b>30</b>. (b) 30 + ⁴C₃ = 30 + 4 = <b>34</b>.'),
  (5, 'Find the term independent of x in (x + 1/x)⁶ and the coefficient of x² in (2x + 1)⁴.', None, 'r = 3: ⁶C₃ = <b>20</b>. In (2x + 1)⁴, x² term: ⁴C₂ (2x)² = <b>24</b>x².'),
  (5, 'A ₹100 share paying 8% is bought at ₹125. Find the yield and the investment needed for an annual income of ₹2,000.', None, 'Yield = 8/125 × 100 = <b>6.4%</b>. Shares = 250; investment = <b>₹31,250</b>.'),
  (5, 'Maximise Z = 5x + 4y subject to x + y ≤ 6, x ≤ 4, y ≤ 5, x, y ≥ 0.', None, 'Corners (0,0), (4,0), (4,2), (1,5), (0,5): Z = 0, 20, 28, 25, 20. <b>Max 28 at (4, 2)</b>.'),
  (5, 'Prove that sin 75° = (√3 + 1)/(2√2) and find tan 75°.', None, 'sin(45° + 30°) = (1/√2)(√3/2) + (1/√2)(1/2) = (√3 + 1)/(2√2). tan 75° = (1 + 1/√3)/(1 − 1/√3) = <b>2 + √3</b>.'),
  (5, 'Cost C = x² − 8x + 100. Find the output for minimum cost, the minimum cost and the marginal cost at x = 6.', None, 'C′ = 2x − 8 = 0 → <b>x = 4</b>; C″ = 2 > 0; C(4) = <b>₹84</b>; MC at 6 = <b>4</b>.')]),
 dict(name='Part E · Answer any one', note='10 × 1 = 10', qs=[
  (10, '(a) Find the area under y = 3x² from x = 0 to x = 2. (b) Two dice are thrown: find P(sum = 8) and P(doublet). (c) Evaluate lim (x→2) (x⁵ − 32)/(x − 2).', None, '(a) [x³]₀² = <b>8 sq units</b> (4 marks). (b) <b>5/36</b> and <b>1/6</b> (4 marks). (c) 5 × 2⁴ = <b>80</b> (2 marks).'),
  (10, '(a) R = 100x − x² and C = 20x + 100. Find the output for maximum profit and the maximum profit. (b) Find the equation of the circle with ends of a diameter (1, 2) and (3, 4).', None, '(a) P = 80x − x² − 100; P′ = 80 − 2x = 0 → <b>x = 40</b>; P″ = −2 < 0; P = <b>₹1,500</b> (6 marks). (b) (x − 1)(x − 3) + (y − 2)(y − 4) = 0 → <b>x² + y² − 4x − 6y + 11 = 0</b> (4 marks).')])])
