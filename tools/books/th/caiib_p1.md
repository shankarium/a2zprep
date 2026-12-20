# CAIIB Paper 1: Advanced Bank Management

This chapter is for bank officers taking CAIIB after JAIIB. Paper 1 mixes number work (statistics, credit appraisal ratios) with concept questions on people management and governance. Expect short case studies with three to five questions each, and plenty of calculations.

## CAIIB Paper 1 Module A: Statistics

- **Measures of central tendency:** mean (sum ÷ count), median (middle value of ordered data), mode (most frequent value). For a moderately skewed distribution, **Mode ≈ 3 Median − 2 Mean**.
- **Dispersion:** range, mean deviation, **standard deviation (σ)** = square root of the average squared deviation from the mean; **variance** = σ²; **coefficient of variation (CV)** = σ ÷ mean × 100, used to compare consistency of two series (lower CV = more consistent).
- **Sampling:** simple random, stratified (population split into groups, sample drawn from each), systematic (every k-th item), cluster (whole groups picked). **Sampling error** falls as sample size rises; **standard error of mean** = σ ÷ √n.
- **Probability:** P(A or B) = P(A) + P(B) − P(A and B); for independent events P(A and B) = P(A) × P(B). **Bayes' theorem** revises a probability after new evidence.
- **Distributions:** binomial (n trials, success probability p; mean np, variance npq), Poisson (rare events; mean = variance = λ), **normal** (bell-shaped; about 68%, 95% and 99.7% of values lie within 1, 2 and 3 σ of the mean).
- **Correlation:** Karl Pearson's r lies between −1 and +1; **Spearman's rank correlation** ρ = 1 − 6Σd² ÷ [n(n² − 1)]. **Coefficient of determination r²** = share of variation in Y explained by X.
- **Regression:** line of Y on X: Y − Ȳ = b(X − X̄), where b = r × σy ÷ σx. The two regression lines cross at (X̄, Ȳ), and r² = byx × bxy.
- **Time series:** components are **trend, seasonal, cyclical and irregular**. Trend is found by moving averages or least squares.
- **Estimation:** a point estimate gives one value; an **interval estimate** gives a range. 95% confidence interval for a mean = x̄ ± 1.96 × σ/√n.
- **Linear programming:** maximise or minimise a linear objective subject to linear constraints; the optimum lies at a **corner point** of the feasible region. Larger problems use the **simplex method**.
- **Simulation:** **Monte Carlo** uses random numbers to imitate an uncertain process (queues at a branch, cash demand at an ATM).

### Worked example 1: standard deviation and CV
Deposits (₹ crore) at five branches: 10, 12, 14, 16, 18. Mean = 70 ÷ 5 = 14. Squared deviations: 16, 4, 0, 4, 16 = 40. Variance = 40 ÷ 5 = 8; σ = √8 ≈ 2.83. CV = 2.83 ÷ 14 × 100 ≈ 20.2%.

### Worked example 2: regression
r = 0.8, σx = 4, σy = 10, X̄ = 20, Ȳ = 50. byx = 0.8 × 10 ÷ 4 = 2. Y − 50 = 2(X − 20), so at X = 25, Y = 60.

### Worked example 3: linear programming
Maximise Z = 3x + 2y subject to x + y ≤ 4, x ≤ 3, x, y ≥ 0. Corners: (0,0) Z=0; (3,0) Z=9; (3,1) Z=11; (0,4) Z=8. Maximum Z = 11 at (3,1).

!!! note "How it is asked"
    Expect direct calculations of mean, σ, CV, r, regression estimates, confidence intervals and LP corner points, plus concept questions on sampling methods and time-series components.

## CAIIB Paper 1 Module B: Human Resource Management

- **HRM in banks:** acquiring, developing, motivating and retaining people. Banking is a people business, so service quality depends on staff skill and attitude.
- **HR planning:** forecasting demand for and supply of staff, then closing the gap by hiring, redeployment or training. **Succession planning** prepares people for key posts in advance.
- **Recruitment and selection:** internal sources (promotion, transfer) and external sources (open recruitment, lateral hiring of specialists). Selection tools include tests, interviews and assessment centres.
- **Training and development:** need analysis, design, delivery, evaluation. **Kirkpatrick's four levels**: reaction, learning, behaviour, results. Methods: on-the-job (job rotation, coaching), off-the-job (classroom, e-learning, simulation).
- **Performance management:** setting **key result areas (KRAs)** and targets, review, feedback. Tools: rating scales, **management by objectives**, **360-degree feedback** (from superiors, peers, subordinates and customers), **balanced scorecard** (financial, customer, internal process, learning and growth). Common errors: halo effect, recency effect, central tendency, leniency.
- **Motivation theories:**
  - **Maslow:** physiological, safety, social, esteem, self-actualisation.
  - **Herzberg:** **hygiene factors** (pay, working conditions, policy) prevent dissatisfaction; **motivators** (achievement, recognition, responsibility) create satisfaction.
  - **McGregor:** Theory X (people dislike work, need control) versus Theory Y (people seek responsibility).
  - **Vroom's expectancy theory:** motivation = expectancy × instrumentality × valence.
- **Competency mapping:** identifying the knowledge, skills and attitudes a role needs and comparing them with the person's current level; gaps feed training plans.
- **Compensation:** fixed pay plus variable pay linked to performance; employee stock options in some private banks.
- **Employee engagement and retention:** career paths, recognition, fair transfers, work-life balance. **Attrition** of trained specialists is a key risk for banks.
- **HR information system (HRIS):** computerised records of staff data, leave, payroll and training, used for analytics.
- **Grievance and discipline:** a grievance procedure lets staff raise complaints in stages; discipline follows **natural justice** (charge sheet, chance to reply, enquiry, reasoned order).
- **Industrial relations:** collective bargaining between bank managements and unions on wages and service conditions.
- **Ethics and diversity:** equal opportunity, prevention of sexual harassment at the workplace (an internal committee under the 2013 Act), inclusion.

!!! note "How it is asked"
    Questions test motivation theories (which factor is a hygiene factor), Kirkpatrick levels, appraisal errors, 360-degree feedback and natural-justice steps, often through a short branch case.

## CAIIB Paper 1 Module C: Credit Management

- **Financial statement analysis:** ratios read from the balance sheet and profit and loss account.

| Ratio | Formula | Reading |
|---|---|---|
| Current ratio | Current assets ÷ current liabilities | liquidity |
| Quick ratio | (CA − inventory) ÷ CL | acid test |
| Debt-equity | Long-term debt ÷ tangible net worth | solvency |
| TOL/TNW | Total outside liabilities ÷ tangible net worth | leverage |
| Interest coverage | EBIT ÷ interest | ability to pay interest |
| DSCR | (PAT + depreciation + interest on term loan) ÷ (instalment + interest on term loan) | ability to repay term debt |

- **Working capital assessment:** the **working capital gap** = current assets − current liabilities other than bank borrowing. **Tandon Committee** methods for maximum permissible bank finance (MPBF):
  - Method I: 75% of the working capital gap.
  - Method II: 75% of current assets − current liabilities other than bank borrowing.
  - Method III: 75% of (current assets − core current assets) − other current liabilities.
- **Turnover method (Nayak Committee):** working capital need = 25% of projected annual turnover; borrower brings at least 5% of turnover as margin, bank funds up to 20%.
- **Cash budget method:** finance the peak deficit shown in a monthly cash budget (seasonal industries).
- **Term loans:** appraisal covers technical feasibility, economic viability, financial viability (DSCR, NPV, IRR, break-even) and management. **Break-even sales** = fixed costs ÷ contribution margin ratio.
- **Credit monitoring:** stock statements, stock and receivables audit, unit visits, review of account conduct, **early warning signals** (frequent overdrawing, cheque returns, delays in submitting statements), and special mention account categories before an account turns NPA.
- **Credit risk and rating:** internal rating models score borrower, industry, management and financial risk; ratings drive pricing and approval levels.
- **NPA:** a loan with interest or principal overdue for **more than 90 days**; substandard up to 12 months as NPA, then doubtful, and loss when found uncollectable.
- **Restructuring:** changing repayment terms of a stressed but viable account, usually through a resolution plan agreed among lenders.
- **Recovery:** persuasion and compromise settlements, **Lok Adalats**, **Debt Recovery Tribunals**, **SARFAESI Act, 2002** (enforcing security without court intervention), and the **Insolvency and Bankruptcy Code, 2016** (corporate insolvency resolution before the NCLT within 330 days).

### Worked example: MPBF
Current assets ₹400 lakh (core ₹80 lakh), other current liabilities ₹100 lakh. Method I: 0.75 × (400 − 100) = ₹225 lakh. Method II: 0.75 × 400 − 100 = ₹200 lakh. Method III: 0.75 × (400 − 80) − 100 = ₹140 lakh.

### Worked example: DSCR
PAT ₹30 lakh, depreciation ₹10 lakh, term-loan interest ₹10 lakh, instalment ₹25 lakh. DSCR = (30 + 10 + 10) ÷ (25 + 10) = 50 ÷ 35 ≈ 1.43.

!!! note "How it is asked"
    Numerical cases on MPBF, turnover method, DSCR, current ratio and break-even, plus concept questions on early warning signals, NPA ageing, SARFAESI and IBC.

## CAIIB Paper 1 Module D: Compliance and Corporate Governance

- **Compliance:** making sure the bank follows laws, RBI directions, internal policies and codes of conduct. **Compliance risk** is the risk of legal or regulatory penalty, financial loss or loss of reputation from failing to comply.
- **Compliance function:** independent of business lines, headed by a **Chief Compliance Officer (CCO)** who reports to senior management and has direct access to the Board or its Audit Committee. It identifies applicable rules, issues compliance guidance, tests adherence and reports breaches.
- **Three lines of defence:** business units own and manage risk (first line); risk management and compliance oversee (second line); internal audit gives independent assurance (third line).
- **KYC and AML:** customer identification, customer due diligence, ongoing monitoring, risk categorisation of customers. Suspicious transactions and cash transactions above ₹10 lakh are reported to **FIU-IND** under the PMLA.
- **Corporate governance:** the system by which a company is directed and controlled, balancing the interests of shareholders, depositors, employees and society. Pillars: **accountability, transparency, fairness and responsibility**.
- **Milestones:** **Cadbury Committee** (UK, 1992) on financial aspects of corporate governance; in India the **Kumar Mangalam Birla Committee** led to Clause 49 of the listing agreement, later replaced by **SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015**; the **Uday Kotak Committee** (2017) suggested further reforms. The **Ganguly Group** (2002) looked at governance in banks.
- **Board structure:** independent directors bring objective judgement; key committees are **Audit Committee**, **Nomination and Remuneration Committee**, **Risk Management Committee** and **Stakeholders Relationship Committee**. In banks the Board also oversees fraud monitoring and customer service.
- **Fit and proper criteria:** directors and senior management must meet tests of integrity, qualification and track record.
- **Whistle-blower mechanism:** lets staff report wrongdoing confidentially without fear of victimisation.
- **Disclosure:** timely, accurate financial and non-financial disclosure, including related-party transactions and risk exposures (Pillar 3 of Basel).
- **Ethics:** code of conduct, conflict-of-interest rules, prevention of insider trading.
- **Consequences of weak governance:** frauds, mis-selling, regulatory penalties, loss of depositor confidence and, in extreme cases, RBI action such as prompt corrective action or supersession of the board.

!!! note "How it is asked"
    Questions ask who heads compliance and to whom they report, the three lines of defence, board committees, committee names and years, and the reporting threshold to FIU-IND.
