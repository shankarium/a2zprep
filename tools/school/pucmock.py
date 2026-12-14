"""Karnataka II PUC Commerce full mock papers (80 marks), original by A2Z Prep.
Question tuple: (marks, question html, options or None, answer html)."""
from schoollib import T as TB

MOCKS = {}

MOCKS['accountancy'] = dict(title='II PUC Accountancy Mock Paper 1', time='3 hours', marks=80, mins=180,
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
