"""Round 4, set 1: new banking certificate questions (JAIIB, CAIIB). Numbers are computed in code."""
import random, math
R = random.Random(41); ITEMS = []; SEEN = set()
CO, GA, LAW = 'Commerce & Accountancy', 'General Awareness', 'Legal Reasoning'
def rows(ex, s, t, sec, txt, lv='M'):
    for ln in txt.strip().split('\n'):
        p = [x.strip() for x in ln.split('|')]
        if len(p) != 6: raise SystemExit(f'bad row {len(p)}: {ln[:90]}')
        ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5] if p[5][-1] in '.!?)' else p[5] + '.', lv=lv))
def inr(x):
    x = round(x, 2); neg = x < 0; x = abs(x); i = int(x); f = f'{x - i:.2f}'[1:].rstrip('0').rstrip('.'); s = str(i); t = s[-3:]; s = s[:-3]
    while s: t = s[-2:] + ',' + t; s = s[:-2]
    return ('−' if neg else '') + t + f
def num(ex, s, t, sec, q, ans, wrong, m, fmt='{}', lv='M'):
    if q in SEEN: return
    o = [fmt.format(inr(ans))]
    for w in wrong + [ans * 1.1, ans * .9, ans * 1.25, ans + 1]:
        z = fmt.format(inr(w))
        if z not in o and w > 0 and len(o) < 4: o.append(z)
    SEEN.add(q); ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=q, o=o, m=m, lv=lv))
def gen(n, f):
    a = len(ITEMS); k = 0
    while len(ITEMS) < a + n and k < 400: f(); k += 1
C1, C2, C3, C4 = 'Paper 1: Advanced Bank Management', 'Paper 2: Bank Financial Management', 'Paper 3: Advanced Business and Financial Management', 'Paper 4: Banking Regulations and Business Laws'
J1, J2, J3, J4 = 'Paper 1: Indian Economy and Indian Financial System', 'Paper 2: Principles and Practices of Banking', 'Paper 3: Accounting and Financial Management for Bankers', 'Paper 4: Retail Banking and Wealth Management'
c, j = R.choice, R.randint
# ------------------------------------------------ CAIIB paper 1: statistics and credit
X = (['CAIIB'], CO)
def f():
    v = sorted(j(10, 60) for _ in range(5)); num(*X, 'Statistics', C1, f'The number of loan files cleared on five days was {", ".join(map(str, R.sample(v, 5)))}. What is the median?', v[2], [v[1], v[3], round(sum(v) / 5, 1)], f'In order: {", ".join(map(str, v))}. The middle value is {v[2]}.', lv='E')
gen(5, f)
def f():
    r, sx, sy = j(3, 9) / 10, j(2, 6), j(3, 12); num(*X, 'Statistics', C1, f'The correlation between X and Y is {r}. The standard deviations are {sx} for X and {sy} for Y. What is the regression coefficient of Y on X?', r * sy / sx, [r * sx / sy, r * sx * sy, sy / sx], f'b(yx) = r × σy ÷ σx = {r} × {sy} ÷ {sx} = {inr(r * sy / sx)}.')
gen(6, f)
def f():
    a, b = c([(.4, .9), (.5, .72), (.2, .8), (.3, 1.2), (.32, .5), (.6, .6 / .6 * .6), (.45, .8), (.25, .64)]); r = math.sqrt(a * b); num(*X, 'Statistics', C1, f'The two regression coefficients are {a:g} and {b:g}. What is the correlation coefficient?', r, [a * b, (a + b) / 2, r + .1], f'r = √(b(yx) × b(xy)) = √({a:g} × {b:g}) = {inr(r)}.')
gen(6, f)
def f():
    m, sd = j(4, 25) * 10, j(2, 12); cv = sd / m * 100; num(*X, 'Statistics', C1, f'A branch has average daily deposits of ₹{m} lakh with a standard deviation of ₹{sd} lakh. What is the coefficient of variation?', cv, [m / sd, sd, cv * 2], f'CV = σ ÷ mean × 100 = {sd} ÷ {m} × 100 = {inr(cv)}%.', '{}%')
gen(5, f)
def f():
    n, sd = c([16, 25, 36, 49, 64, 100, 144]), j(2, 15) * 6; num(*X, 'Statistics', C1, f'A sample of {n} accounts is drawn from a population with a standard deviation of {sd}. What is the standard error of the mean?', sd / math.sqrt(n), [sd / n, sd * math.sqrt(n) / 10, sd / math.sqrt(n) * 2], f'Standard error = σ ÷ √n = {sd} ÷ {int(math.sqrt(n))} = {inr(sd / math.sqrt(n))}.')
gen(6, f)
def f():
    p = j(1, 6); num(*X, 'Statistics', C1, f'{p}% of cheques at a branch are returned. In a batch of {100 * (k := j(2, 9))} cheques, what number of returns is expected?', p * k, [p * k + 3, p * k * 2, 100 * k - p * k], f'Expected value = n × p = {100 * k} × {p / 100:g} = {p * k}.', lv='E')
gen(4, f)
def f():
    ca, cl, x = j(12, 30) * 10, j(5, 11) * 10, c([25]); b = .75 * ca - cl; b2 = .75 * (ca - cl)
    if b <= 0: return
    if R.random() < .5: num(*X, 'Credit Management', C1, f'Under the second method of lending (Tandon Committee), current assets are ₹{ca} lakh and current liabilities other than bank borrowing are ₹{cl} lakh. What is the maximum permissible bank finance?', b, [b2, ca - cl, .75 * ca], f'Second method: 75% of current assets − other current liabilities = {inr(.75 * ca)} − {cl} = ₹{inr(b)} lakh.', '₹{} lakh')
    else: num(*X, 'Credit Management', C1, f'Under the first method of lending (Tandon Committee), current assets are ₹{ca} lakh and current liabilities other than bank borrowing are ₹{cl} lakh. What is the maximum permissible bank finance?', b2, [b, ca - cl, .75 * ca], f'First method: 75% of the working capital gap = 0.75 × ({ca} − {cl}) = ₹{inr(b2)} lakh.', '₹{} lakh')
gen(8, f)
def f():
    t = j(4, 40) * 50; num(*X, 'Credit Management', C1, f'A small unit projects annual sales of ₹{t} lakh. Under the turnover method (Nayak Committee), what is the minimum working capital limit from the bank?', t * .2, [t * .25, t * .05, t * .3], f'Working capital need is 25% of turnover and the bank funds four-fifths of it, that is 20%: ₹{inr(t * .2)} lakh.', '₹{} lakh')
gen(5, f)
def f():
    pat, dep, i, inst = j(20, 60), j(5, 20), j(6, 20), j(12, 40); d = (pat + dep + i) / (i + inst); num(*X, 'Credit Management', C1, f'For a term loan, profit after tax is ₹{pat} lakh, depreciation ₹{dep} lakh, interest on the term loan ₹{i} lakh and the yearly principal instalment ₹{inst} lakh. What is the debt service coverage ratio?', d, [pat / inst, (pat + dep) / (i + inst), (pat + dep + i) / inst], f'DSCR = (PAT + depreciation + interest) ÷ (interest + instalment) = {pat + dep + i} ÷ {i + inst} = {inr(d)}.')
gen(7, f)
def f():
    st, cr, bd, a, b_ = j(20, 80), j(5, 18), j(20, 60), c([25, 30]), c([40, 50]); dp = (st - cr) * (1 - a / 100) + bd * (1 - b_ / 100); num(*X, 'Credit Management', C1, f'Stock is ₹{st} lakh, creditors for goods ₹{cr} lakh and book debts ₹{bd} lakh (all within the allowed period). Margins are {a}% on paid stock and {b_}% on book debts. What is the drawing power?', dp, [st * (1 - a / 100) + bd * (1 - b_ / 100), st - cr + bd, dp - cr], f'Paid stock = {st - cr}. Drawing power = {st - cr} × {1 - a / 100:g} + {bd} × {1 - b_ / 100:g} = ₹{inr(dp)} lakh.', '₹{} lakh')
gen(7, f)
rows(*X, 'Statistics', C1, """
Which measure of central tendency is most affected by one very large value?|Mean|Median|Mode|Quartile|The mean uses every value, so an extreme value pulls it.
In a normal distribution, about what share of values lies within one standard deviation of the mean?|68%|50%|95%|99.7%|The 68–95–99.7 rule applies to a normal curve.
If the correlation coefficient of two variables is 0, there is:|no linear relationship|a perfect positive relationship|a perfect negative relationship|always complete independence|Zero correlation rules out a linear link only; a curved link may still exist.
Rejecting a true null hypothesis is called:|a Type I error|a Type II error|a sampling error|the power of the test|Type I error is the significance level of the test.
Which probability distribution suits the number of customers arriving at a counter in an hour?|Poisson|Normal|Uniform|Hypergeometric|Poisson describes counts of independent events in a fixed interval.
In a time series, a rise in deposits every March is an example of:|seasonal variation|secular trend|cyclical variation|random variation|It repeats at the same time each year.
Dividing the population into groups and drawing a random sample from each group is called:|stratified sampling|cluster sampling|systematic sampling|quota sampling|Every stratum is represented in the sample.
In linear programming, the region that meets all the constraints is called the:|feasible region|objective function|slack|shadow price|The best solution lies at a corner of the feasible region.
""")
rows(*X, 'Human Resource Management', C1, """
Theory X and Theory Y were put forward by:|Douglas McGregor|Abraham Maslow|Frederick Herzberg|Elton Mayo|Theory X assumes people dislike work; Theory Y assumes they seek responsibility.
In Herzberg's theory, salary and working conditions are:|hygiene factors|motivators|growth needs|self-actualisation needs|Their absence causes dissatisfaction, but their presence alone does not motivate.
The highest level in Maslow's hierarchy of needs is:|self-actualisation|esteem|belonging|safety|It is the need to realise one's full potential.
Feedback collected from superiors, peers, juniors and customers is called:|360-degree appraisal|forced ranking|critical incident method|management by objectives|It gathers views from all around the employee.
Rating an employee high on every trait because of one good trait is the:|halo effect|central tendency error|recency effect|leniency by design|One impression colours the whole rating.
Rating an employee mainly on events of the last few weeks is the:|recency effect|halo effect|horn effect|contrast effect|Older performance in the appraisal period is ignored.
Management by Objectives is associated with:|Peter Drucker|F. W. Taylor|Henri Fayol|Max Weber|Drucker described it in The Practice of Management in 1954.
A written statement of the duties and responsibilities of a post is a:|job description|job specification|job evaluation|job rotation|A job specification lists the qualities needed in the person.
Moving employees through different posts to widen their experience is:|job rotation|job enlargement|job enrichment|job sharing|The person changes jobs; the jobs themselves do not change.
Giving an employee more authority and responsibility in the same job is:|job enrichment|job rotation|job simplification|job analysis|Enrichment adds depth, while enlargement adds similar tasks.
Kirkpatrick's four levels evaluate:|training|recruitment|wages|discipline|The levels are reaction, learning, behaviour and results.
The first step in succession planning is to:|identify the critical positions|announce the successor|raise salaries|close vacancies|The bank must first know which posts it cannot leave empty.
In the Johari window, what is known to others but not to oneself is the:|blind area|open area|hidden area|unknown area|Feedback from others reduces the blind area.
Vroom's expectancy theory links motivation to expectancy, instrumentality and:|valence|equity|hygiene|authority|Valence is the value a person places on the reward.
A trade union's bargaining with management on wages is called:|collective bargaining|arbitration|adjudication|conciliation|Both sides negotiate as groups.
""")
rows(*X, 'Credit Management', C1, """
Which of the five Cs of credit refers to the borrower's willingness to repay?|Character|Capacity|Capital|Collateral|Capacity is the ability to repay; character is the intention.
A current ratio of 1.33 means the borrower's net working capital margin on current assets is about:|25%|33%|10%|50%|If current assets are 1.33 and liabilities 1, the margin is 0.33 ÷ 1.33 = 25%.
A loan account is classified as a non-performing asset when interest or instalment stays overdue for more than:|90 days|30 days|60 days|180 days|This is the norm for term loans; crop loans use crop seasons.
A special mention account of category SMA-1 is overdue for:|more than 30 and up to 60 days|up to 30 days|more than 60 and up to 90 days|more than 90 days|SMA-0 is up to 30 days, SMA-1 is 31 to 60 and SMA-2 is 61 to 90.
An asset that has been non-performing for more than 12 months becomes:|a doubtful asset|a loss asset|a sub-standard asset|a standard asset|It is sub-standard for up to 12 months and doubtful after that.
In consortium lending, the bank that carries out the appraisal and monitoring for all members is the:|lead bank|sponsor bank|nodal branch|custodian bank|Other members normally rely on its assessment.
A letter issued by a bank that promises to pay a third party if the customer fails to perform is a:|bank guarantee|letter of credit|bill of exchange|promissory note|A guarantee works on default, while a letter of credit works on performance.
The gap between current assets and current liabilities other than bank borrowing is the:|working capital gap|net worth|operating cycle|tangible asset base|The bank and the borrower's margin together fund it.
Factoring without recourse means that the risk of bad debts is borne by:|the factor|the seller|the buyer's bank|the insurer in every case|The seller is free of the credit risk once the invoice is sold.
Project finance is repaid mainly from:|the cash flow of the project|the sponsor's personal assets|the sale of land|government grants|Lenders have limited or no recourse to the sponsors.
A credit rating of a borrower given by an outside agency measures mainly:|the probability of default|the market share|the tax paid|the number of employees|Ratings indicate the relative ability to meet debt on time.
Pre-shipment credit is given to an exporter:|to buy, process and pack goods before shipment|after documents are sent|only after payment arrives|to pay import duty of the buyer|Post-shipment credit covers the period after shipment.
""")
rows(*X, 'Compliance and Corporate Governance', C1, """
In the three lines of defence, the compliance function belongs to the:|second line|first line|third line|board only|Business units are the first line and internal audit is the third.
Internal audit reports functionally to the:|Audit Committee of the Board|head of credit|branch managers|statutory auditors|This protects its independence from the management it audits.
Protecting an employee who reports wrongdoing is the purpose of a:|whistle-blower policy|lending policy|dividend policy|transfer policy|It allows disclosures without fear of victimisation.
A transaction with a company in which a director has an interest is a:|related party transaction|sovereign transaction|cash transaction|statutory transaction|It needs disclosure and approval under the set rules.
Risk-based supervision by a regulator means that:|riskier banks get more supervisory attention|every bank is inspected in the same way|only small banks are inspected|inspection is stopped|Resources go where the risk is greater.
The chance of loss from failing to follow laws and rules is called:|compliance risk|market risk|liquidity risk|interest rate risk|It includes penalties and loss of reputation.
""")
# ------------------------------------------------ CAIIB paper 2
def f():
    s, fwd, m = j(8000, 9500) / 100, 0, c([3, 6]); fwd = round(s + j(30, 150) / 100, 2); p = (fwd - s) / s * 12 / m * 100; num(*X, 'International Banking', C2, f'Spot USD/INR is {s:.2f} and the {m}-month forward rate is {fwd:.2f}. What is the annualised forward premium on the dollar?', p, [(fwd - s) / s * 100, (fwd - s) * 12 / m, p / 2 + .1], f'({fwd:.2f} − {s:.2f}) ÷ {s:.2f} × 12/{m} × 100 = {inr(p)}% a year.', '{}%')
gen(8, f)
def f():
    a, b = j(8300, 9400) / 100, j(105, 135) / 100; num(*X, 'International Banking', C2, f'If USD/INR is {a:.2f} and EUR/USD is {b:.2f}, what is the EUR/INR cross rate?', a * b, [a / b, a + b, a * b - 5], f'One euro = {b:.2f} dollars = {b:.2f} × {a:.2f} = ₹{inr(a * b)}.', '₹{}')
gen(6, f)
def f():
    cap, rwa = j(80, 200) * 10, j(8, 16) * 1000; num(*X, 'Balance Sheet Management', C2, f'A bank has total regulatory capital of ₹{cap} crore and risk-weighted assets of ₹{inr(rwa)} crore. What is its CRAR?', cap / rwa * 100, [cap / rwa * 100 + 2, rwa / cap, cap / rwa * 50], f'CRAR = capital ÷ risk-weighted assets × 100 = {inr(cap / rwa * 100)}%.', '{}%')
gen(5, f)
def f():
    h, o = j(120, 400), j(90, 300); num(*X, 'Balance Sheet Management', C2, f'High quality liquid assets are ₹{h} crore and net cash outflows over the next 30 days are ₹{o} crore. What is the liquidity coverage ratio?', h / o * 100, [o / h * 100, h - o, h / (h + o) * 100], f'LCR = HQLA ÷ net outflows over 30 days × 100 = {inr(h / o * 100)}%.', '{}%')
gen(5, f)
def f():
    p, w = j(20, 90), c([20, 50, 75, 100, 150]); num(*X, 'Risk Management', C2, f'A loan of ₹{p} crore carries a risk weight of {w}%. At a minimum total capital of 9%, how much capital must the bank hold for it?', p * w / 100 * .09, [p * .09, p * w / 100, p * w / 100 * .08], f'Risk-weighted asset = {p} × {w}% = {inr(p * w / 100)}. Capital at 9% = ₹{inr(p * w / 100 * .09)} crore.', '₹{} crore')
gen(6, f)
def f():
    pd, lgd, e = j(1, 6), c([35, 40, 45, 50, 60]), j(10, 90); num(*X, 'Risk Management', C2, f'Exposure at default is ₹{e} crore, the probability of default is {pd}% and loss given default is {lgd}%. What is the expected loss?', e * pd * lgd / 1e4 * 100, [e * pd, e * lgd, e * pd * lgd / 100 + 5], f'EL = PD × LGD × EAD = {pd / 100:g} × {lgd / 100:g} × {e} crore = ₹{inr(e * pd * lgd / 100)} lakh.', '₹{} lakh')
gen(6, f)
def f():
    v, d = j(2, 9), c([4, 9, 16, 25]); num(*X, 'Risk Management', C2, f'The one-day value at risk of a portfolio is ₹{v} crore. Using the square root of time rule, what is its {d}-day value at risk?', v * math.sqrt(d), [v * d, v + d, v * math.sqrt(d) / 2], f'VaR for {d} days = {v} × √{d} = ₹{inr(v * math.sqrt(d))} crore.', '₹{} crore')
gen(5, f)
def f():
    cp, y, n_ = j(6, 10), j(5, 11), c([2, 3]); 
    if cp == y: return
    P = sum(cp / (1 + y / 100) ** t for t in range(1, n_ + 1)) + 100 / (1 + y / 100) ** n_; num(*X, 'Treasury Management', C2, f'A bond of face value ₹100 pays a {cp}% annual coupon and matures in {n_} years. What is its price at a yield of {y}%?', P, [200 - P, 100 + cp - y, P + 1.5], f'Discount each cash flow at {y}%: the price is ₹{inr(P)}. It is {"above" if cp > y else "below"} par because the coupon is {"higher" if cp > y else "lower"} than the yield.', '₹{}')
gen(7, f)
def f():
    md, dy = j(20, 80) / 10, c([25, 50, 100]); num(*X, 'Treasury Management', C2, f'A bond has a modified duration of {md:g}. If yields rise by {dy} basis points, by about what percentage does its price fall?', md * dy / 100, [md, md * dy / 50, md / 2 + .3], f'Price change ≈ −modified duration × change in yield = {md:g} × {dy / 100:g}% = {inr(md * dy / 100)}%.', '{}%')
gen(6, f)
def f():
    D, y = j(30, 90) / 10, c([5, 6, 7, 8, 10]); num(*X, 'Treasury Management', C2, f'The Macaulay duration of a bond with annual coupons is {D:g} years and its yield is {y}%. What is its modified duration?', D / (1 + y / 100), [D * (1 + y / 100), D - y / 100, D / 2], f'Modified duration = {D:g} ÷ {1 + y / 100:g} = {inr(D / (1 + y / 100))}.')
gen(4, f)
def f():
    a, l = j(40, 90) * 10, j(30, 80) * 10; r = c([25, 50, 100])
    if a == l: return
    num(*X, 'Balance Sheet Management', C2, f'In the one-year bucket a bank has rate-sensitive assets of ₹{a} crore and rate-sensitive liabilities of ₹{l} crore. If rates move by {r} basis points, by how much does net interest income change over a year?', abs(a - l) * r / 1e4 * 100, [a * r / 100, l * r / 100, abs(a - l) * r / 200], f'Gap = {a - l:+d} crore. Change = {abs(a - l)} × {r / 100:g}% = ₹{inr(abs(a - l) * r / 100)} lakh.'.replace('+', '').replace('= -', '= −'), '₹{} lakh')
gen(6, f)
rows(*X, 'International Banking', C2, """
In a direct quotation in India, the exchange rate is stated as:|rupees per unit of foreign currency|foreign currency per ₹100|gold per rupee|units of SDR per rupee|A quote of ₹85 per dollar is a direct quote.
An account that an Indian bank keeps with a bank in New York in US dollars is a:|nostro account|vostro account|loro account|escrow account|Nostro means "our account with you".
The rupee account of a foreign bank with an Indian bank is a:|vostro account|nostro account|mirror account|suspense account|Vostro means "your account with us".
A swap in the foreign exchange market is:|a spot deal and an opposite forward deal together|two spot deals|a gift of currency|a loan without repayment|The two legs reverse each other on different dates.
Purchasing power parity links exchange rates to:|relative price levels|bank deposits|stock exchange volume|population|A country with higher inflation tends to see its currency weaken.
The ICC rules for documentary credits in use since 2007 are:|UCP 600|URC 522|Incoterms 2000|ISP 98|URC 522 covers collections and ISP 98 covers standby credits.
Under an FOB contract, the seller's duty ends when the goods are:|loaded on the ship at the port of shipment|delivered at the buyer's door|sold by the buyer|insured by the buyer's bank|The buyer bears cost and risk from then on.
Under a CIF contract the seller pays for:|cost, insurance and freight|cost only|freight only|import duty|The price includes insurance and freight to the named port.
A letter of credit to which a second bank adds its own undertaking is a:|confirmed letter of credit|revocable letter of credit|back-to-back letter of credit|red clause letter of credit|The exporter then has the promise of two banks.
A letter of credit that allows an advance to the exporter before shipment is a:|red clause letter of credit|transferable letter of credit|standby letter of credit|deferred payment letter of credit|The clause was once printed in red ink.
The spot transaction in foreign exchange settles normally in:|two working days|the same day|seven days|one month|Cash is same day and tom is the next working day.
The body that insures Indian exporters against payment risk is:|ECGC|DICGC|SIDBI|CCIL|ECGC Limited is owned by the Government of India.
Foreign currency accounts of residents who earn foreign exchange are:|EEFC accounts|NRE accounts|FCNR(B) accounts|NRO accounts|Exchange earners' foreign currency accounts are for residents.
The rupee account of a non-resident that holds income earned in India is the:|NRO account|NRE account|FCNR(B) account|EEFC account|NRE and FCNR(B) accounts hold money brought from abroad.
""")
rows(*X, 'Risk Management', C2, """
The risk that a borrower fails to pay is:|credit risk|market risk|operational risk|legal risk|It is the largest risk for most banks.
Loss from fraud, system failure or human error is:|operational risk|credit risk|interest rate risk|country risk|The Basel definition also covers external events and legal risk.
The three pillars of Basel norms are minimum capital, supervisory review and:|market discipline|deposit insurance|priority lending|cash reserve|Market discipline works through disclosures.
The minimum Common Equity Tier 1 ratio prescribed by the RBI, without buffers, is:|5.5%|4.5%|7%|9%|The global Basel III minimum is 4.5%; India asks for 5.5%.
The capital conservation buffer is:|2.5% of risk-weighted assets|1% of deposits|5% of total assets|0.5% of advances|It must be held in Common Equity Tier 1.
The purpose of the countercyclical capital buffer is to:|build capital in periods of fast credit growth|raise dividends|cut deposits|replace the CRR|It can be released when the cycle turns down.
The leverage ratio compares Tier 1 capital with:|total exposure without risk weights|deposits only|risk-weighted assets|net profit|It is a simple backstop to the risk-based ratio.
Value at risk states:|the maximum loss at a given confidence level over a period|the average profit|the total capital|the worst loss possible in all cases|Losses can exceed VaR in the remaining small share of cases.
Testing a portfolio against rare but severe events is called:|stress testing|back testing|marking to market|netting|Back testing compares VaR forecasts with real results.
Bankers use a credit default swap to:|transfer credit risk|raise deposits|settle cheques|fix exchange rates only|The buyer pays a premium for protection against default.
Risk that arises when long-term loans are funded by short-term deposits is:|liquidity risk|settlement risk|legal risk|model risk|Deposits may leave before the loans come back.
Risk that all counterparties in one country may be unable to pay is:|country risk|operational risk|basis risk|yield curve risk|Political or currency events can cause it.
""")
rows(*X, 'Treasury Management', C2, """
In the call money market, funds are lent for:|one day|15 days to one year|2 to 14 days|above one year|Notice money is for 2 to 14 days and term money for longer.
A repo transaction is in effect:|borrowing against securities|an outright sale|a gift of bonds|a deposit with the public|The seller agrees to buy the securities back at a fixed price.
Treasury bills in India are issued for:|91, 182 and 364 days|30, 60 and 90 days|2, 5 and 10 years|7 and 14 days|They are issued at a discount and redeemed at par.
Commercial paper is issued by companies as:|an unsecured promissory note|a secured debenture|an equity share|a deposit receipt|Its period is from 7 days to one year.
When market yields rise, the price of an existing bond:|falls|rises|stays the same|doubles|Its fixed coupon becomes less attractive.
A call option gives the buyer:|the right to buy|the duty to buy|the right to sell|the duty to sell|A put option gives the right to sell.
A forward rate agreement helps a borrower to:|fix an interest rate for a future period|buy shares|insure deposits|avoid tax|Only the difference in interest is settled.
In an interest rate swap, the two parties exchange:|interest payments on a notional amount|the principal and shares|currencies always|bank guarantees|The notional principal does not change hands.
The front office of a treasury is responsible for:|dealing|settlement|accounting|audit|The middle office monitors risk and the back office settles deals.
The clearing house for government securities and forex deals in India is:|CCIL|NPCI|CIBIL|NSDL|CCIL acts as central counterparty and removes settlement risk.
The Negotiated Dealing System – Order Matching platform is used for:|government securities|equity shares|gold coins|retail loans|NDS-OM is an anonymous electronic platform.
""")
rows(*X, 'Balance Sheet Management', C2, """
The Asset Liability Management Committee of a bank is called:|ALCO|ACB|RMCB|BFS|It manages liquidity and interest rate risk in the balance sheet.
The net stable funding ratio looks at a period of:|one year|30 days|14 days|five years|The liquidity coverage ratio covers 30 days.
Net interest margin is net interest income divided by:|average earning assets|total deposits|net worth|total expenses|It shows how much a bank earns on its earning assets.
A bank with more rate-sensitive assets than liabilities gains when rates:|rise|fall|stay fixed|become negative|Its assets reprice faster than its liabilities.
Selling a pool of loans to investors through a special vehicle is:|securitisation|factoring|leasing|hypothecation|The vehicle issues pass-through certificates to investors.
Which of these is Tier 2 capital?|Subordinated debt|Paid-up equity|Statutory reserves|Retained earnings|Equity, reserves and retained earnings are Common Equity Tier 1.
Provision coverage ratio compares provisions with:|gross non-performing assets|total deposits|net profit|investments|A higher ratio means bad loans are better covered.
""")
# ------------------------------------------------ CAIIB paper 3
def f():
    c0, a, r = j(8, 40) * 10, 0, c([10, 12, 14]); a = round(c0 * j(35, 55) / 100); n_ = 3; af = sum(1 / (1 + r / 100) ** t for t in range(1, 4)); v = a * af - c0
    if v <= 2: return
    num(['CAIIB', 'JAIIB'], CO, 'Advanced Financial Management', {'CAIIB': C3, 'JAIIB': J3}, f'A project costs ₹{c0} lakh and returns ₹{a} lakh a year for 3 years. At a cost of capital of {r}% (annuity factor {af:.3f}), what is its net present value?', a * round(af, 3) - c0, [3 * a - c0, a * af, c0 * .1], f'NPV = {a} × {af:.3f} − {c0} = ₹{inr(a * round(af, 3) - c0)} lakh.', '₹{} lakh')
gen(8, f)
def f():
    e, d, ke, kd, t = c([50, 60, 70, 40]), 0, j(12, 18), j(8, 12), c([25, 30]); d = 100 - e; w = e / 100 * ke + d / 100 * kd * (1 - t / 100); num(['CAIIB', 'JAIIB'], CO, 'Advanced Financial Management', {'CAIIB': C3, 'JAIIB': J3}, f'A company is funded {e}% by equity and {d}% by debt. The cost of equity is {ke}%, the interest rate on debt is {kd}% and the tax rate is {t}%. What is the weighted average cost of capital?', w, [e / 100 * ke + d / 100 * kd, (ke + kd) / 2, w + 1], f'WACC = {e / 100:g} × {ke} + {d / 100:g} × {kd} × (1 − {t / 100:g}) = {inr(w)}%.', '{}%')
gen(9, f)
def f():
    s, v, fx, i = j(20, 60) * 10, c([50, 60, 70]), j(3, 9) * 10, j(1, 4) * 10; ct = s * (1 - v / 100); eb = ct - fx
    if eb - i <= 5: return
    k = R.randrange(3); lab = ['operating', 'financial', 'combined'][k]; ans = [ct / eb, eb / (eb - i), ct / (eb - i)][k]
    num(['CAIIB', 'JAIIB'], CO, 'Advanced Financial Management', {'CAIIB': C3, 'JAIIB': J3}, f'Sales are ₹{s} lakh, variable cost is {v}% of sales, fixed cost is ₹{fx} lakh and interest is ₹{i} lakh. What is the degree of {lab} leverage?', ans, [ct / eb, eb / (eb - i), ct / (eb - i)], f'Contribution {inr(ct)}, EBIT {inr(eb)}, profit before tax {inr(eb - i)}. Degree of {lab} leverage = {inr(ans)}.')
gen(9, f)
def f():
    fx, p, v = j(4, 30) * 10000, 0, j(20, 80); p = v + c([10, 20, 25, 40]); num(['CAIIB', 'JAIIB'], CO, 'Advanced Financial Management', {'CAIIB': C3, 'JAIIB': 'Paper 3: Accounting and Financial Management for Bankers'}, f'Fixed cost is ₹{inr(fx)}, the selling price is ₹{p} a unit and the variable cost is ₹{v} a unit. What is the break-even point?', fx / (p - v), [fx / p, fx / v, fx / (p - v) + 500], f'Contribution per unit = ₹{p - v}. Break-even = {inr(fx)} ÷ {p - v} = {inr(fx / (p - v))} units.', '{} units')
gen(8, f)
def f():
    d, g_, k = j(2, 12), j(3, 7), 0; k = g_ + j(4, 9); num(*X, 'Valuation, Mergers and Acquisitions', C3, f'A company will pay a dividend of ₹{d} a share next year. Dividends grow at {g_}% a year and investors want a return of {k}%. What is the value of a share under the constant growth model?', d / (k - g_) * 100, [d / k * 100, d * (1 + g_ / 100) / (k - g_) * 100, d * k], f'P = D₁ ÷ (k − g) = {d} ÷ ({k}% − {g_}%) = ₹{inr(d / (k - g_) * 100)}.', '₹{}')
gen(6, f)
def f():
    ea, na, et, nt, r_ = j(20, 60), j(10, 30), j(5, 18), j(4, 12), c([.25, .5, .75, .4]); ns = na + nt * r_; num(*X, 'Valuation, Mergers and Acquisitions', C3, f'Company A earns ₹{ea} crore on {na} crore shares. It takes over company T, which earns ₹{et} crore on {nt} crore shares, giving {r_:g} share of A for each share of T. What is the earnings per share after the merger, with no gain from working together?', (ea + et) / ns, [ea / na, (ea + et) / (na + nt), et / nt], f'Total earnings {ea + et} crore ÷ total shares {inr(ns)} crore = ₹{inr((ea + et) / ns)}.', '₹{}')
gen(6, f)
def f():
    rf, b, rm = j(5, 8), c([.6, .8, 1.1, 1.2, 1.5, 1.8]), 0; rm = rf + j(4, 8); num(*X, 'Valuation, Mergers and Acquisitions', C3, f'The risk-free rate is {rf}%, the market return is {rm}% and a share has a beta of {b:g}. What return does the capital asset pricing model require?', rf + b * (rm - rf), [b * rm, rf + rm * b, rm], f'{rf} + {b:g} × ({rm} − {rf}) = {inr(rf + b * (rm - rf))}%.', '{}%')
gen(6, f)
rows(*X, 'The Management Process', C3, """
The father of scientific management is:|F. W. Taylor|Henri Fayol|Peter Drucker|Elton Mayo|Taylor studied work methods at the shop floor.
Henri Fayol listed how many principles of management?|14|5|7|10|They include unity of command and the scalar chain.
"One employee should take orders from one superior only" is the principle of:|unity of command|unity of direction|scalar chain|division of work|Unity of direction means one plan for one group of activities.
The Hawthorne studies showed the importance of:|social factors at work|piece rates only|machine speed|office layout only|Attention and group feeling raised output.
The number of subordinates a manager can direct well is the:|span of control|chain of command|line of authority|level of management|A wide span gives a flat organisation.
Comparing results with standards is part of:|controlling|staffing|organising|planning|Control ends with corrective action.
A SWOT analysis studies strengths, weaknesses, opportunities and:|threats|targets|taxes|trends|Threats and opportunities lie outside the organisation.
Michael Porter's model studies:|five competitive forces|four Ps|three lines of defence|seven habits|They include rivals, new entrants, substitutes, buyers and suppliers.
In the BCG matrix, a business with high share in a low-growth market is a:|cash cow|star|question mark|dog|It gives more cash than it needs.
A plan that is used once for a special situation is a:|single-use plan|standing plan|policy|rule|A budget for one project is an example.
Passing authority to a subordinate while keeping final responsibility is:|delegation|abdication|centralisation|departmentation|Accountability cannot be delegated.
A leader who lets the group decide with little guidance follows the:|laissez-faire style|autocratic style|bureaucratic style|paternal style|It suits skilled and self-driven teams.
A matrix organisation combines:|functional and project structures|line and staff only|two companies|zones and branches only|An employee may report to two managers.
A balanced scorecard looks at finance, customers, internal processes and:|learning and growth|taxation|share price|audit|Kaplan and Norton proposed it in 1992.
""")
rows(*X, 'Advanced Financial Management', C3, """
The rate at which the net present value of a project is zero is its:|internal rate of return|cost of equity|accounting rate of return|payback rate|A project is accepted if this rate is above the cost of capital.
The payback period ignores:|cash flows after the payback date|the initial cost|the yearly cash inflow|the project itself|It also ignores the time value of money in its simple form.
When two projects are mutually exclusive and NPV and IRR disagree, one should prefer:|NPV|IRR|payback|the accounting rate of return|NPV measures the rise in wealth directly.
Under the net operating income approach, the value of a firm depends on:|its operating income, not its capital structure|its debt only|its dividend|its share price|The overall cost of capital is taken as constant.
Trading on equity helps shareholders when the return on investment is:|higher than the cost of debt|lower than the cost of debt|zero|equal to the tax rate|The extra return goes to the shareholders.
Holding stock just as it is needed in production is the:|just-in-time system|ABC system|FIFO method|perpetual system|It cuts the cost of carrying stock.
The operating cycle is the stock holding period plus the:|debtors' collection period|creditors' period|loan period|budget period|Subtract the creditors' period to get the cash cycle.
Lease rentals under an operating lease are treated by the lessor as:|income|a loan repaid|capital|a provision|The asset stays in the books of the lessor.
A company with a high degree of operating leverage has a large share of:|fixed costs|variable costs|equity|cash|Profit then moves sharply with sales.
Bridge finance is:|a short-term loan until long-term funds arrive|a loan to build bridges only|equity from the public|a grant|It is repaid from the long-term funds.
""")
rows(*X, 'Valuation, Mergers and Acquisitions', C3, """
A merger between two companies in the same line of business is:|horizontal|vertical|conglomerate|reverse|A vertical merger joins a buyer and its supplier.
A merger of a car maker with a tyre company that supplies it is:|vertical|horizontal|conglomerate|a demerger|They are at different stages of the same chain.
A takeover opposed by the target's management is:|hostile|friendly|a bailout|a spin-off|The bidder goes straight to the shareholders.
The extra value created when two firms combine is called:|synergy|goodwill only|leverage|float|It can come from lower costs or higher sales.
Buying a company mainly with borrowed money is a:|leveraged buyout|management contract|rights issue|joint venture|The target's cash flow repays the debt.
The market price of a share divided by earnings per share is the:|price-earnings ratio|dividend yield|book value|payout ratio|It shows what investors pay for one rupee of earnings.
Free cash flow to the firm is discounted at the:|weighted average cost of capital|cost of equity|risk-free rate|dividend rate|Free cash flow to equity is discounted at the cost of equity.
A friendly bidder invited to save a company from a hostile bid is a:|white knight|poison pill|golden parachute|crown jewel|A poison pill is a step that makes the target less attractive.
""")
rows(*X, 'Emerging Business Solutions', C3, """
In a hybrid financing instrument, features are drawn from:|debt and equity|cash and gold|import and export|tax and duty|A convertible debenture is an example.
Bonds whose money goes only to environment-friendly projects are:|green bonds|junk bonds|zero coupon bonds|perpetual bonds|The issuer reports on how the money is used.
ESG in investing stands for environmental, social and:|governance|growth|guarantee|gearing|Investors use it to judge non-financial risk.
Private equity funds usually invest in:|unlisted companies|treasury bills|savings accounts|post office schemes|They aim to exit through a sale or a public issue.
A special purpose acquisition company raises money to:|buy a private business later|lend to farmers|run a bank branch|pay dividends|It has no business of its own at the time of listing.
Money given to a new company in its first stage by a wealthy individual is:|angel investment|working capital finance|a term deposit|bill discounting|Venture capital funds usually come in at a later stage.
""")
# ------------------------------------------------ CAIIB paper 4: law
rows(['CAIIB'], GA, 'Regulations and Compliance', C4, """
The Reserve Bank of India was nationalised in:|1949|1935|1955|1969|It began in 1935 as a shareholders' bank.
Banking is defined in which section of the Banking Regulation Act, 1949?|Section 5(b)|Section 22|Section 35A|Section 45|It means accepting deposits from the public for lending or investment.
A bank needs a licence from the RBI under which section of the Banking Regulation Act?|Section 22|Section 5|Section 6|Section 21|No company can carry on banking in India without it.
The RBI issues binding directions to banks under:|Section 35A of the Banking Regulation Act|Section 138 of the NI Act|Section 7 of FEMA|Section 25 of the RBI Act|It acts in the public interest or in the interest of depositors.
The forms of business a bank may carry on are listed in:|Section 6 of the Banking Regulation Act|Section 8 of the Companies Act|Section 42 of the RBI Act|Section 3 of PMLA|Section 8 of the same Act bars trading in goods.
The cash reserve ratio of scheduled banks is prescribed under:|Section 42 of the RBI Act|Section 24 of the Banking Regulation Act|Section 6 of FEMA|Section 17 of SARFAESI|The SLR comes under Section 24 of the Banking Regulation Act.
The sole right to issue bank notes in India lies with:|the RBI|the State Bank of India|the Ministry of Finance|SEBI|Section 22 of the RBI Act gives this right. One-rupee notes are issued by the Government.
Deposit insurance in India covers each depositor in a bank up to:|₹5 lakh|₹1 lakh|₹2 lakh|₹10 lakh|DICGC raised the limit from ₹1 lakh in February 2020; it includes principal and interest.
The Banking Ombudsman schemes were merged into one Integrated Ombudsman Scheme in:|2021|2006|2015|2018|It follows the idea of one nation, one ombudsman.
Prompt corrective action by the RBI is triggered by weakness in capital, asset quality and:|leverage|staff strength|branch count|deposit growth|The framework limits what a weak bank may do.
The Board for Financial Supervision works under:|the RBI|SEBI|IRDAI|NABARD|It was set up in 1994 as a committee of the RBI's Central Board.
""")
rows(['CAIIB'], GA, 'Important Acts (Part A)', C4, """
Which Act lets banks enforce security without going to court?|SARFAESI Act, 2002|Negotiable Instruments Act, 1881|Indian Contract Act, 1872|Companies Act, 2013|The secured creditor may take possession after due notice.
The notice period given to a borrower under Section 13(2) of the SARFAESI Act is:|60 days|15 days|30 days|90 days|The bank may act under Section 13(4) if the borrower does not pay.
A borrower may challenge a bank's action under SARFAESI before the:|Debts Recovery Tribunal|Consumer Commission|Sessions Court|Labour Court|The application lies under Section 17 within 45 days.
SARFAESI does not apply to a security interest in:|agricultural land|a factory building|a flat|plant and machinery|Section 31 excludes agricultural land.
Debts Recovery Tribunals deal with debts of at least:|₹20 lakh|₹1 lakh|₹10 lakh|₹1 crore|The limit was raised from ₹10 lakh in 2018.
Appeals from a Debts Recovery Tribunal go to the:|Debts Recovery Appellate Tribunal|District Court|NCLT|Lok Adalat|A deposit of part of the debt is normally needed.
The central registry of security interests is called:|CERSAI|CIBIL|CRILC|CCIL|It prevents several loans on the same property.
The minimum default for starting insolvency of a company under the IBC is:|₹1 crore|₹1 lakh|₹10 lakh|₹5 crore|It was raised from ₹1 lakh in March 2020.
The adjudicating authority for corporate insolvency is the:|National Company Law Tribunal|Debts Recovery Tribunal|Supreme Court|High Court|For individuals and firms the Code names the DRT.
Under the IBC, a resolution plan needs the approval of the committee of creditors with a vote of at least:|66%|51%|75%|90%|Routine decisions need 51%.
Section 138 of the Negotiable Instruments Act deals with:|dishonour of a cheque for lack of funds|crossing of cheques|holder in due course|lost bills|The punishment can be up to two years or a fine of up to twice the amount.
Under Section 138, the payee must send a demand notice within how many days of getting news of the return?|30 days|15 days|45 days|60 days|The drawer then has 15 days to pay.
A cheque crossed "account payee" is to be paid:|only into the account of the payee|in cash to the holder|to any endorsee in cash|only to the drawer|It is an instruction to the collecting bank.
A minor may be admitted in a partnership only:|to its benefits|as a manager|as sole partner|with unlimited liability|Section 30 of the Partnership Act allows this with the consent of all partners.
""")
rows(['CAIIB'], GA, 'Important Acts (Part B)', C4, """
The financial intelligence unit that receives reports under PMLA is:|FIU-IND|ED|CBI|SFIO|Banks send it cash and suspicious transaction reports.
Cash transactions above what amount in a month must be reported to FIU-IND?|₹10 lakh|₹50,000|₹2 lakh|₹1 crore|This includes connected cash transactions that add up to more than ₹10 lakh.
A suspicious transaction report must be sent to FIU-IND within how many days of reaching the conclusion that it is suspicious?|7 working days|15 days|30 days|90 days|The customer must not be told about it.
Records under PMLA must be kept for at least:|5 years|1 year|3 years|10 years|The period runs from the transaction or from the end of the relationship.
FEMA replaced:|FERA|MRTP|COFEPOSA|SICA|FERA, 1973 treated violations as crimes; FEMA treats them as civil matters.
Under FEMA, the powers of investigation rest with the:|Directorate of Enforcement|State Police|SEBI|Income-tax Department|The RBI administers the rules and the Directorate enforces them.
Under the Right to Information Act, information must normally be given within:|30 days|7 days|60 days|90 days|It is 48 hours when life or liberty is involved.
The Limitation Act gives how many years to file a suit on a simple loan?|3 years|1 year|6 years|30 years|A written acknowledgement before expiry starts a fresh period.
The limitation period to enforce a mortgage by sale is:|12 years|3 years|20 years|30 years|It runs from the date the money becomes due.
The Bankers' Books Evidence Act allows banks to produce in court:|certified copies of their books|only original ledgers|oral statements only|affidavits of customers|A certified copy is treated as evidence of the entry.
The Consumer Protection Act now in force is of the year:|2019|1986|2002|2015|It replaced the 1986 Act.
A power of attorney ends on the:|death of the principal|change of bank branch|end of the month|visit of the principal|It also ends on insolvency or unsoundness of mind of the principal.
""")
rows(['CAIIB'], GA, 'Commercial and Other Laws', C4, """
A contract of indemnity involves:|two parties|three parties|four parties|one party|A guarantee has three: creditor, principal debtor and surety.
The liability of a surety is, unless agreed otherwise:|co-extensive with that of the principal debtor|half of the debt|only moral|limited to interest|Section 128 of the Contract Act says so.
Pledge is a bailment of goods as security for:|payment of a debt or performance of a promise|storage|repair|sale only|The person who takes the pledge is the pawnee.
In a hypothecation, possession of the goods stays with the:|borrower|bank|warehouse|court|Only a charge is created in favour of the bank.
The right of a banker to keep goods until all dues are cleared is:|general lien|particular lien|set-off|mortgage|Section 171 of the Contract Act gives it to bankers.
A mortgage made by deposit of title deeds is also called:|an equitable mortgage|an English mortgage|a usufructuary mortgage|a mortgage by conditional sale|It is recognised in notified towns.
An agreement with a minor is:|void from the start|voidable|valid after a year|valid if written|The Privy Council held so in Mohori Bibee v Dharmodas Ghose.
A company comes into being from the date on its:|certificate of incorporation|first balance sheet|bank account opening|prospectus|It is conclusive proof of its existence.
A charge created by a company must normally be registered with the Registrar within:|30 days|7 days|90 days|one year|Extra time is allowed on payment of fees.
A holder in due course must take the instrument:|for value, before maturity and in good faith|after dishonour|as a gift|with knowledge of a defect|He gets a better title than the person who gave it.
Under the Sale of Goods Act, "caveat emptor" means:|let the buyer beware|let the seller beware|goods once sold are returned|payment is due at once|The buyer must check the goods, subject to some exceptions.
Goods sent "on approval" become the buyer's when he:|accepts them or keeps them beyond a reasonable time|sees them|asks for the price|receives the bill|Until then the property stays with the seller.
""")
# ------------------------------------------------ JAIIB
JX = (['JAIIB'], GA)
rows(*JX, 'Indian Economic Architecture', J1, """
Which sector contributes the most to India's gross value added?|Services|Agriculture|Industry|Mining|Services make up more than half of the total.
GDP at constant prices is also called:|real GDP|nominal GDP|potential GDP|green GDP|It removes the effect of price changes.
Gross national product equals GDP plus:|net factor income from abroad|depreciation|indirect taxes|exports|Income earned abroad by residents is added and income of foreigners in India is taken out.
The Finance Commission is set up under which Article of the Constitution?|Article 280|Article 110|Article 324|Article 356|It advises on sharing taxes between the Centre and the states.
The difference between total expenditure and total receipts other than borrowings is the:|fiscal deficit|revenue deficit|primary deficit|trade deficit|The primary deficit is the fiscal deficit less interest payments.
The FRBM Act was passed in the year:|2003|1991|1999|2016|It aims at fiscal discipline of the Central Government.
India launched its economic reforms of liberalisation, privatisation and globalisation in:|1991|1947|1980|2000|A balance of payments crisis led to them.
GST came into force in India on:|1 July 2017|1 April 2017|1 July 2016|1 January 2018|It replaced many central and state indirect taxes.
Disguised unemployment is most common in:|agriculture|banking|software|mining|More people work on the land than are needed.
The headquarters of the World Trade Organization is in:|Geneva|New York|Paris|Washington, D.C.|It began in 1995 and replaced GATT.
""")
rows(*JX, 'Economic Concepts Related to Banking', J1, """
If the price of tea rises and people buy more coffee, the two goods are:|substitutes|complements|inferior goods|free goods|A rise in the price of one raises demand for the other.
Demand is called elastic when the elasticity is:|greater than 1|less than 1|zero|equal to 1|Quantity then changes by a larger percentage than price.
Inflation caused by a rise in the cost of inputs is:|cost-push inflation|demand-pull inflation|deflation|stagflation|Higher oil prices are a common cause.
High inflation together with low growth and high unemployment is:|stagflation|reflation|disinflation|recession only|The two problems appear at the same time.
India's flexible inflation target is measured by the:|consumer price index (combined)|wholesale price index|GDP deflator|index of industrial production|The target is 4% with a band of 2 percentage points on either side.
The Monetary Policy Committee has how many members?|6|5|7|12|Three are from the RBI and three are named by the Government. The Governor has a casting vote.
When the RBI sells government securities in the market, liquidity:|falls|rises|does not change|doubles|Banks and the public pay money to the RBI.
The money multiplier rises when the cash reserve ratio:|falls|rises|is unchanged|is made equal to the SLR|Banks can then lend a larger part of deposits.
The narrow money measure M1 includes currency with the public and:|demand deposits with banks|time deposits|post office savings certificates|shares|Time deposits come in under M3.
Opportunity cost is:|the value of the next best choice given up|the price paid in cash|the tax on a purchase|the cost of raw material|Every choice has one because resources are scarce.
""")
rows(*JX, 'Indian Financial Architecture', J1, """
The regulator of the securities market in India is:|SEBI|RBI|IRDAI|PFRDA|SEBI got statutory powers in 1992.
The regulator of the National Pension System is:|PFRDA|IRDAI|SEBI|EPFO|It was given statutory status by an Act of 2013.
NABARD was set up in the year:|1982|1969|1975|1990|It was formed on the advice of the Shivaraman Committee.
The apex institution for micro, small and medium enterprise finance is:|SIDBI|NHB|EXIM Bank|NABARD|It was set up in 1990.
Payments banks can accept deposits up to what balance for each customer?|₹2 lakh|₹50,000|₹1 lakh|₹5 lakh|They cannot give loans.
Small finance banks must lend what share of adjusted net bank credit to the priority sector under the rule changed in June 2025?|60%|75%|40%|50%|The RBI lowered it from 75% with effect from 2025–26.
A non-banking financial company cannot:|accept demand deposits|give loans|finance vehicles|invest in shares|It also is not part of the payment system and cannot issue cheques on itself.
The first public sector bank created by nationalisation was:|the State Bank of India|Punjab National Bank|Canara Bank|Bank of Baroda|The Imperial Bank became SBI in 1955.
Regional rural banks are owned by the Centre, the state and the:|sponsor bank|RBI|NABARD|public|The shares are 50%, 15% and 35%.
The Financial Stability and Development Council is headed by the:|Union Finance Minister|RBI Governor|Prime Minister|SEBI Chairman|It was set up in 2010 to coordinate the regulators.
""")
rows(*JX, 'Financial Products and Services', J1, """
The document that a company issues to invite the public to buy its shares is a:|prospectus|debenture|memorandum|balance sheet|It gives details of the company and the issue.
Selling shares to the public for the first time is called:|an initial public offering|a rights issue|a bonus issue|a private placement|A rights issue is made to existing shareholders.
A mutual fund's net asset value is:|the value of its assets less liabilities for each unit|the price of its largest share|the fee of the manager|the total number of units|It is announced on every business day.
A debt fund mainly invests in:|bonds and money market instruments|equity shares|gold|real estate|An equity fund invests mainly in shares.
The purpose of a depository is to:|hold securities in electronic form|lend money to brokers|insure deposits|print share certificates|NSDL and CDSL are the two depositories in India.
Leasing lets a business:|use an asset without buying it|own an asset at once|avoid all payments|sell its shares|It pays rent for the use.
A credit rating of AAA shows:|the highest safety|default|moderate risk|no rating|It means the lowest credit risk on the scale.
Certificates of deposit are issued by:|banks and select financial institutions|companies only|the RBI only|individuals|They are negotiable money market instruments.
""")
rows(*JX, 'General Banking Operations', J2, """
The relation between a bank and a customer who has a deposit is that of:|debtor and creditor|bailee and bailor|agent and principal|lessor and lessee|The bank owes the money to the depositor.
When a customer keeps articles in safe custody, the bank is a:|bailee|debtor|trustee of the estate|partner|It must return the same articles.
In a safe deposit locker, the relation is usually that of:|lessor and lessee|debtor and creditor|pledgor and pledgee|buyer and seller|The bank gives the space on hire.
A stop-payment instruction can be given by:|the drawer|the payee|the collecting bank|the paying cashier|Any one of joint account holders may also stop payment.
A cheque in India is valid for how long from its date?|3 months|1 month|6 months|1 year|The RBI cut it from six months in April 2012.
A cheque dated after the day it is presented is:|post-dated|stale|ante-dated|crossed|The bank should not pay it before the date.
On receiving a garnishee order nisi, a bank should:|stop payments from the account and inform the customer|close the branch|pay the creditor at once|ignore it|The money is paid only after the order becomes absolute.
Officially valid documents for KYC include:|passport, driving licence and voter card|a library card|a gas bill only|a school report|Aadhaar and the NREGA job card are also accepted under set conditions.
A person who cannot sign can operate an account with a:|thumb impression|cheque signed by a friend|blank withdrawal slip|telephone call|The bank takes a photograph and witnesses as needed.
The account opened for a person in India with simplified KYC and low limits is a:|small account|current account|NRE account|escrow account|The balance and yearly credits have ceilings.
A nominee of a deposit account receives the money as:|a trustee for the legal heirs|the final owner|a creditor|a guarantor|Nomination lets the bank pay quickly; it does not decide succession.
Periodic updating of KYC for a high-risk customer is needed at least once in:|2 years|5 years|8 years|10 years|It is 8 years for medium risk and 10 years for low risk.
""")
rows(*JX, 'Functions of Banks', J2, """
A cash credit limit is normally given against:|stock and book debts|gold only|salary slips|shares only|The limit works within the drawing power.
Priority sector target for domestic commercial banks is what share of adjusted net bank credit?|40%|18%|25%|60%|Agriculture has a sub-target of 18%.
MSME units are classified by investment in plant and machinery and:|annual turnover|number of employees|number of branches|profit|Both conditions have to be met.
A person with a Kisan Credit Card can get money for:|crop and allied farm needs|buying shares|foreign travel only|speculation|It works as a revolving limit.
Under the Pradhan Mantri Jan Dhan Yojana, the account opened is a:|basic savings bank deposit account|current account|recurring deposit|term deposit|It needs no minimum balance.
A self-help group usually has how many members?|10 to 20|2 to 5|50 to 100|above 200|Members save together and lend among themselves.
Bill discounting means that the bank:|pays the amount less discount before the due date|collects the bill free of cost|cancels the bill|returns the bill to the drawee|The bank recovers the full amount on the due date.
An overdraft secured by a customer's own fixed deposit is charged at:|a margin over the deposit rate|no interest|the repo rate|the call rate|The usual margin is one or two percentage points.
Assignment is the usual way to charge:|a life insurance policy|a stock of goods|land|gold ornaments|Actionable claims are transferred by assignment.
A lock-and-key advance refers to a:|pledge|hypothecation|mortgage|lien on a deposit|The goods stay in the bank's control.
""")
rows(*JX, 'Banking Technology', J2, """
UPI was developed by:|NPCI|RBI|SBI|CCIL|It moves money between accounts using a mobile phone.
RTGS is used for payments of at least:|₹2 lakh|₹1 lakh|₹50,000|₹10 lakh|It settles each payment one by one in real time.
NEFT settles transactions in:|half-hourly batches|real time one by one|one batch a day|weekly batches|It has worked all day, every day since December 2019.
An IFSC has how many characters?|11|9|8|15|The first four letters show the bank and the fifth character is zero.
The MICR code on a cheque has how many digits?|9|6|11|12|It shows the city, the bank and the branch.
A hot listed debit card is:|blocked after a loss or theft report|a card with high limits|a new card|a card for staff|No transaction is then allowed on it.
A white label ATM is owned by:|a non-bank company|the RBI|a public sector bank only|a foreign government|The sponsor bank handles settlement.
In a phishing attack, the fraudster:|tricks a person into giving private details|breaks the ATM|prints notes|steals the cheque book|Fake emails and websites are the usual tools.
Data that is changed into unreadable form for safe sending is:|encrypted|archived|indexed|compressed only|The receiver uses a key to read it.
Core banking lets a customer:|use the account from any branch|open an account without KYC|get loans without appraisal|withdraw more than the balance|All branches work on one central database.
The switch that links bank ATMs across India is the:|National Financial Switch|SWIFT network|SFMS|INFINET only|NPCI runs it.
""")
rows(*JX, 'Ethics in Banks and Financial Institutions', J2, """
Using one's position for personal gain is an example of:|conflict of interest|due diligence|good governance|compliance|The person's private interest clashes with duty.
Selling a customer a product that does not suit his needs is:|mis-selling|cross-selling|up-selling|relationship banking|It breaks fair dealing with customers.
The duty of a bank to keep customer information private may be set aside when:|the law requires disclosure|a friend of the customer asks|a rival bank asks|staff want to know|Consent of the customer or public duty are other exceptions.
A code of conduct for employees mainly gives:|standards of behaviour|salary scales|branch timings|interest rates|It guides choices where rules are silent.
Judging an action by the greatest good of the greatest number is:|utilitarianism|egoism|duty ethics|virtue ethics|Bentham and Mill are linked with this view.
Accepting a costly gift from a borrower is wrong mainly because it can:|affect the officer's judgement|increase deposits|improve service|cut costs|Even the look of bias harms trust.
""")
def f():
    P, r, n_ = j(2, 40) * 100000, c([8, 9, 10, 12]), c([12, 24, 36, 60]); i = r / 1200; emi = P * i * (1 + i) ** n_ / ((1 + i) ** n_ - 1); num(*JX, 'Retail Products and Recovery', J4, f'A personal loan of ₹{inr(P)} is taken at {r}% a year on monthly rests for {n_} months. What is the EMI, to the nearest rupee?', round(emi), [round(P / n_), round(P / n_ + P * i), round(emi * 1.06)], f'EMI = P × i × (1 + i)ⁿ ÷ ((1 + i)ⁿ − 1) with i = {r}/1200. This gives ₹{inr(round(emi))}.', '₹{}')
gen(12, f)
def f():
    v, l = j(20, 120), c([70, 75, 80, 90]); num(*JX, 'Retail Products and Recovery', J4, f'A house is valued at ₹{v} lakh and the bank allows a loan-to-value ratio of {l}%. What is the largest loan?', v * l / 100, [v, v * (100 - l) / 100, v * l / 100 - 2], f'{v} × {l}% = ₹{inr(v * l / 100)} lakh. The rest is the borrower\'s margin.', '₹{} lakh', 'E')
gen(6, f)
def f():
    P, r, n_ = j(1, 20) * 10000, j(6, 9), c([2, 3]); num(*JX, 'Wealth Management', J4, f'₹{inr(P)} is kept in a deposit at {r}% a year, compounded yearly, for {n_} years. What is the maturity value?', P * (1 + r / 100) ** n_, [P * (1 + r * n_ / 100), P * (1 + r / 100), P * (1 + r / 100) ** (n_ + 1)], f'{inr(P)} × (1 + {r}/100)^{n_} = ₹{inr(P * (1 + r / 100) ** n_)}.', '₹{}', 'E')
gen(8, f)
def f():
    a, b = j(80, 300), j(5, 40); d = j(2, 12); g_ = (b + d) / a * 100; num(*JX, 'Wealth Management', J4, f'A share bought at ₹{a} is sold after a year at ₹{a + b}. A dividend of ₹{d} was received. What is the holding period return?', g_, [b / a * 100, d / a * 100, (b + d) / (a + b) * 100], f'({b} + {d}) ÷ {a} × 100 = {inr(g_)}%.', '{}%')
gen(8, f)
def f():
    i, r = c([5000, 10000, 2000]), c([6, 8, 9, 12]); num(*JX, 'Wealth Management', J4, f'By the rule of 72, in about how many years does money double at {r}% a year?', 72 / r, [100 / r, 72 / r + 2, 72 / r - 2], f'72 ÷ {r} = {inr(72 / r)} years.', '{} years', 'E')
gen(4, f)
rows(*JX, 'Retail Banking', J4, """
Retail banking mainly serves:|individuals and small businesses|large companies only|governments|other banks|Its products are standard and sold in large numbers.
The main benefit of retail loans for a bank is:|risk spread over many borrowers|a single large borrower|no paperwork|freedom from KYC|One default hurts little.
CASA stands for:|current account and savings account|cash and securities account|credit and savings advice|central account system of assets|It is a low-cost source of funds.
Offering an insurance policy to a savings account holder is:|cross-selling|mis-selling|down-selling|outsourcing|A second product is sold to an existing customer.
Sale of insurance through bank branches is known as:|bancassurance|reinsurance|underwriting|annuity|The bank earns commission.
A credit score in India given by TransUnion CIBIL ranges from:|300 to 900|0 to 100|1 to 10|500 to 1,000|A higher score shows a better record.
A customer's total worth to the bank over the whole relationship is the:|customer lifetime value|net asset value|book value|brand equity|It guides how much to spend on keeping the customer.
Process centralisation at a back office mainly helps branches to:|spend more time with customers|stop taking deposits|close accounts|avoid audits|Routine work moves out of the branch.
""")
rows(*JX, 'Retail Products and Recovery', J4, """
A home loan in which the interest changes with an external benchmark is a:|floating rate loan|fixed rate loan|bullet loan|balloon loan|New floating retail loans by banks are linked to a benchmark such as the repo rate.
In a reverse mortgage, the payments go from the:|bank to a senior citizen who owns the house|borrower to the bank each month|buyer to the builder|tenant to the owner|The loan is recovered from the house later.
Education loans usually have a break from repayment during the study period, called the:|moratorium|margin|foreclosure|grace mark|Repayment starts after the course and a set time.
A credit card bill paid only in part attracts:|interest on the unpaid amount|no charge|a lower credit limit for life|a refund|The interest-free period is lost.
A Lok Adalat award is:|final and binding|open to appeal in every court|only advice|valid for one month|It has the force of a civil court decree.
Recovery agents of a bank must:|follow the code and carry identity and authority letters|visit at any hour|contact friends of the borrower to shame him|seize goods by force|Harassment is not allowed.
Settling a bad loan for less than the full dues by agreement is a:|compromise settlement|write-back|top-up|rollover|It gives faster recovery than a long case.
Technical write-off of a loan means that:|the bank removes it from the books but keeps the right to recover|the borrower owes nothing|the guarantor is freed|the loan is sold|Recovery efforts continue at the branch.
Pre-payment charges on floating rate home loans to individuals are:|not allowed|2%|1%|5%|The RBI barred them for individual borrowers for non-business purposes.
""")
rows(*JX, 'Marketing of Banking Services', J4, """
The four Ps of marketing are product, price, place and:|promotion|people|process|profit|Services marketing adds people, process and physical evidence.
A service cannot be seen or touched before purchase. This feature is:|intangibility|perishability|inseparability|variability|Banks use brand and staff conduct to build trust.
A bank counter hour that goes unused cannot be stored. This feature is:|perishability|intangibility|ownership|heterogeneity|Services are lost if not used.
Dividing customers by age and income is:|demographic segmentation|geographic segmentation|psychographic segmentation|behavioural segmentation|Lifestyle belongs to psychographic segmentation.
Setting a high price for a new product at first is:|price skimming|penetration pricing|cost-plus pricing|loss leading|Penetration pricing starts low to gain share.
The stages of the product life cycle are introduction, growth, maturity and:|decline|recall|launch|design|Sales fall in the last stage.
How a bank wants customers to see its brand compared with others is:|positioning|sampling|merchandising|pricing|It follows from the choice of target segment.
A customer relationship management system mainly helps a bank to:|know customer needs from data|print passbooks|count cash|value property|It brings all customer data to one place.
""")
rows(*JX, 'Wealth Management', J4, """
Spreading money across shares, bonds and gold is called:|asset allocation|speculation|arbitrage|leverage|It lowers risk because assets do not move together.
Investing a fixed sum in a mutual fund every month is a:|systematic investment plan|systematic withdrawal plan|new fund offer|lump-sum plan|It averages the purchase cost.
Risk that can be reduced by holding many different shares is:|unsystematic risk|systematic risk|inflation risk|interest rate risk|Market-wide risk stays even in a large portfolio.
A term insurance plan pays:|only if the insured person dies during the term|a bonus every year|on maturity in all cases|for hospital bills only|It gives high cover at a low premium.
An annuity gives:|regular income for a period or for life|a single payment on death|a loan|free insurance|People buy it for income after retirement.
A will takes effect:|after the death of the person who made it|on the day it is signed|after registration|after one year|It can be changed at any time during life.
Beta measures a share's:|movement compared with the market|total return|dividend|book value|A beta above 1 means bigger swings than the market.
A young investor with a long time horizon can usually hold more:|equity|cash|short-term deposits|treasury bills|There is time to recover from falls.
""")
