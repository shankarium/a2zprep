"""More topics that show an existing lesson: lesson id -> other study topics."""
import kit
A6, A9, S9, SS, I6 = 'sainik-school-class-6-mathematics/aissee-class-6-maths-', 'sainik-school-class-9-mathematics/aissee-class-9-maths-', 'sainik-school-class-9-science/aissee-class-9-science-', 'sainik-school-class-9-social-science-english-intelligence/aissee-class-9-', 'sainik-school-class-6-intelligence-english-gk/aissee-class-6-'
CP, CM, GA, CT = 'cuet-pg-general-paper-coqp11/cuet-pg-general-', 'cuet-pg-management-coqp12/cuet-pg-management-', 'gate-general-aptitude/gate-ga-', 'cat-quant-dilr-varc-topic-notes/cat-'
CD, FP, JX = 'ca-foundation-business-economics-detailed-notes/', 'ca-foundation-past-papers-2027/ca-foundation-', 'jee-main-past-papers-2027/jee-main-'
AT, A12, B12 = 'accounting-auditing-taxation/', 'accountancy-class-12/', 'business-studies-class-12/'
MORE = {
 'reasoning--reasoning-summary-of-rules': ['ese-general-studies-engineering-aptitude/engineering-aptitude-and-analytical-ability'],
 'general-hindi--sandhi': ['sanskrit-ctet-uptet-reet/sanskrit-sandhi-and-samasa'],
 'criminal-law-bns-bnss-bsa--bharatiya-nyaya-sanhita-2023-general-principles': ['upsc-governance-rights-issues/criminal-law-and-justice-reforms'],
 'cs-executive-p5--structure-of-the-indian-capital-market-and-its-instruments': ['upsc-economy-macro-money-public-finance/financial-markets-and-regulators'],
 'economics-macroeconomics-indian-economic-development--national-income-accounting-circular-flow-gdp-and-methods': ['upsc-economy-macro-money-public-finance/national-income-and-growth'],
 'ca-intermediate-p3b--gst-structure-in-india-cgst-sgst-igst-utgst-and-the-gst-council': ['upsc-economy-macro-money-public-finance/taxation-and-gst'],
 'mathematics--percentage': [GA + 'arithmetic-percentages-ratios-and-averages', 'going-deeper/percentages-inside-other-topics', A6 + 'percentage-and-average'],
 'mathematics--profit-loss-and-discount': [A9 + 'percentage-profit-and-loss-discount-and-interest', CM + 'percentages-profit-and-interest', A6 + 'profit-loss-and-simple-interest'],
 'mathematics--ratio-and-proportion': [A6 + 'ratio-proportion-and-the-unitary-method', A9 + 'ratio-direct-and-inverse-proportion-time-and-work', 'ca-foundation-quantitative-aptitude/ratio-proportion-indices-and-logarithms', CT + 'arithmetic-ratios-mixtures-averages-interest-and-work'],
 'mathematics--time-speed-and-distance': [A6 + 'speed-distance-and-time', A9 + 'average-speed-time-and-distance', CM + 'time-work-and-distance'],
 'mathematics--time-and-work': [GA + 'speed-work-and-rates'],
 'mathematics--hcf-and-lcm': [A6 + 'prime-and-composite-numbers-lcm-and-hcf'],
 'mathematics--number-system': [A9 + 'playing-with-numbers-and-divisibility-tests', CT + 'number-system-divisibility-remainders-factors-and-units-digits', 'going-deeper/more-on-remainders-and-divisibility', 'upsc-csat-paper-2/basic-numeracy'],
 'mathematics--decimals-and-fractions': [A6 + 'fractions-and-arranging-fractions'],
 'mathematics--simplification-and-approximation': [A6 + 'decimal-numbers-and-simplification-bodmas'],
 'mathematics--surds-and-indices': [A9 + 'rational-numbers-exponents-and-powers'],
 'mathematics--elementary-algebra': [A9 + 'algebraic-expressions-identities-and-factorisation', 'advanced-mathematics/algebra-identities-surds-and-graphs-of-linear-equations'],
 'mathematics--geometry': [A9 + 'lines-angles-triangles-quadrilaterals-and-practical-geometry', A6 + 'lines-types-of-angles-complementary-and-supplementary-angles', CT + 'geometry-and-mensuration'],
 'mathematics--mensuration-plane-figures': [A6 + 'plane-figures-circle-perimeter-and-area', GA + 'mensuration-geometry-and-basic-statistics'],
 'mathematics--mensuration-solids': [A9 + 'mensuration-of-plane-figures-and-solids', 'going-deeper/combined-solids-and-changes-of-shape'],
 'mathematics--elementary-statistics': ['maths-trigonometry-statistics-probability/statistics', 'ca-foundation-quantitative-aptitude/statistics-data-central-tendency-and-dispersion', 'cuet-pg-commerce-coqp08/cuet-pg-commerce-statistical-methods-and-applied-statistics'],
 'mathematics--probability-basics': [A9 + 'data-handling-probability-and-introduction-to-graphs'],
 'mathematics--trigonometry': ['maths-trigonometry-statistics-probability/trigonometric-ratios-and-identities'],
 'mathematics--heights-and-distances': ['maths-trigonometry-statistics-probability/properties-of-triangles-and-heights-and-distances'],
 'mathematics--data-interpretation': ['upsc-ese-prelims-past-papers-2027/upsc-ese-prelims-engineering-aptitude-and-data-interpretation-in-depth', CM + 'data-interpretation', 'going-deeper/data-interpretation-formats', 'reasoning/interpretation-of-graphs', 'bank-quant-data-interpretation/data-interpretation-line-graphs-pie-charts-and-mixed-graphs', 'mba-entrance-verbal-reasoning-decision-making/data-interpretation-sets-for-mba-tests', 'upsc-csat-paper-2/data-interpretation-and-data-sufficiency'],
 'reasoning--analogy': [I6 + 'intelligence-analogies-classification-and-series', SS + 'intelligence-analogies-series-classification-patterns-and-family-relations'],
 'reasoning--blood-relations': [I6 + 'intelligence-patterns-visual-reasoning-critical-thinking-and-family-relations'],
 'reasoning--coding-and-decoding': [CM + 'series-coding-analogies-and-relations'],
 'reasoning--seating-arrangement': [CM + 'arrangements-ranking-and-sequencing', CT + 'dilr-choosing-sets-arrangements-games-and-tournaments'],
 'reasoning--puzzles': ['mba-entrance-verbal-reasoning-decision-making/logical-reasoning-sets-for-mba-tests', 'bank-reasoning-puzzles/box-and-stack-puzzles', 'bank-reasoning-puzzles/scheduling-puzzles-days-months-and-years'],
 'reasoning--syllogism': [GA + 'logic-deduction-and-induction', CP + 'logical-reasoning', 'upsc-csat-paper-2/logical-reasoning-and-analytical-ability'],
 'reasoning--venn-diagrams-relationships-between-classes': [CM + 'data-sufficiency-and-venn-diagrams'],
 'reasoning--statement-and-conclusion-assumption-and-course-of-action': [CM + 'statements-assumptions-and-conclusions', 'non-verbal-reasoning/critical-thinking-and-problem-solving'],
 'reasoning--cubes-and-dice': ['non-verbal-reasoning/space-orientation-and-visualisation', GA + 'spatial-aptitude-in-words'],
 'reasoning--counting-figures': ['non-verbal-reasoning/embedded-and-hidden-figures'],
 'english-language--verbs-tenses-and-their-uses': [I6 + 'english-verbs-tenses-subject-verb-agreement-and-joining-words', SS + 'english-tenses-agreement-modals-voice-and-narration'],
 'english-language--spotting-errors-a-method': ['english-language/english-summary-of-rules', CM + 'english-grammar-and-usage', GA + 'grammar-and-usage', 'english-language/sentence-improvement-and-fill-in-the-blanks'],
 'english-language--articles': [I6 + 'english-nouns-pronouns-adjectives-and-articles', SS + 'english-articles-prepositions-conjunctions-clauses-vocabulary-and-comprehension'],
 'english-language--reading-comprehension': ['ctet-language-pedagogy/language-comprehension-in-ctet-unseen-prose-poems-and-discourse', CM + 'reading-comprehension-and-verbal-ability', CP + 'english-comprehension', CT + 'varc-reading-comprehension-question-types-and-verbal-ability'],
 'computer-knowledge--computer-organisation': [CP + 'computer-basics', 'gate-computer-science-it/gate-cs-computer-organization-and-architecture'],
 'computer-knowledge--networking-and-cyber-security': ['computer-knowledge/internet-and-email'],
 'computer-knowledge--ms-excel-in-detail': ['static-gk/ms-office-and-everyday-computer-applications'],
 'general-science--the-cell': [S9 + 'cell-structure-and-functions', 'upsc-science-basics/cell-biology-genetics-and-evolution'],
 'general-science--light-reflection-and-refraction': [S9 + 'sound-and-light', 'physics-optics-modern-electronics/optical-instruments-and-the-eye'],
 'general-science--motion-force-and-laws-of-motion': [S9 + 'force-pressure-and-friction', 'upsc-science-basics/physics-in-everyday-life'],
 'general-science--metals-and-non-metals': [S9 + 'metals-non-metals-synthetic-fibres-plastics-and-electroplating'],
 'general-science--ecology-and-environment-life-science': [S9 + 'conservation-pollution-of-air-and-water-and-global-warming'],
 'general-science--health-disease-and-nutrition': [I6 + 'gk-food-health-animals-plants-senses-farming-tribes-and-forests'],
 'general-science--carbon-and-its-compounds': [S9 + 'coal-petroleum-combustion-flame-and-fuels', 'upsc-science-basics/chemistry-in-everyday-life'],
 'general-science--magnetism-and-electromagnetism': ['physics-electricity-magnetism/magnetism-and-matter'],
 'upsc-geography-physical--the-universe-solar-system-and-earth-s-motions': [I6 + 'gk-solar-system-water-cycle-energy-natural-calamities-pollution-and-inventions', S9 + 'lightning-earthquakes-stars-and-the-solar-system'],
 'polity--fundamental-rights-part-iii-articles-12-35': [SS + 'social-science-the-constitution-parliament-judiciary-and-marginalisation'],
 'geography--indian-geography': [SS + 'social-science-india-s-location-physical-divisions-and-climate'],
 'history--the-revolt-of-1857': [SS + 'social-science-company-rule-rural-life-tribal-societies-and-the-revolt-of-1857'],
 'history--the-national-movement-1885-1919': [SS + 'social-science-crafts-and-industries-education-social-reform-and-the-national-movement'],
 'economy--money-and-banking': ['cuet-pg-commerce-coqp08/cuet-pg-commerce-money-banking-and-development-banking', 'economics-macroeconomics-indian-economic-development/money-banking-and-money-creation'],
 'economy--government-finance-and-taxes': ['upsc-economy-macro-money-public-finance/fiscal-policy-and-the-budget', 'cuet-pg-commerce-coqp08/cuet-pg-commerce-public-finance-and-indian-economic-structure', 'economics-macroeconomics-indian-economic-development/government-budget-and-the-economy', 'banking-awareness-inclusion-markets/budget-economic-survey-and-key-economic-terms'],
 'economy--planning-and-reforms': ['upsc-economy-economic-social-development/planning-and-economic-reforms', 'economics-macroeconomics-indian-economic-development/economic-reforms-since-1991-liberalisation-privatisation-and-globalisation', 'economics-macroeconomics-indian-economic-development/indian-economy-1947-1990-planning-agriculture-industry-and-trade'],
 'physics-mechanics--units-dimensions-and-errors': ['gate-electrical-engineering/gate-ee-electrical-and-electronic-measurements'],
 'physics-electricity-magnetism--electromagnetic-waves': ['gate-electronics-communication/gate-ec-electromagnetics', 'gate-electrical-engineering/gate-ee-electromagnetic-fields'],
 'physics-optics-modern-electronics--semiconductor-electronics': ['gate-electronics-communication/gate-ec-electronic-devices'],
 'maths-algebra--sequences-and-series-ap-gp-means-and-special-sums': ['iit-jam-mathematics/sequences-and-series-of-real-numbers', 'cuet-pg-mathematics-scqp19/cuet-pg-maths-sequences-series-and-topology-of-r'],
 'gate-computer-science-it--gate-cs-digital-logic': [],
 'ca-foundation-business-economics--theory-of-demand-and-supply': [CD + 'theory-of-demand-and-supply', FP + 'business-economics-micro-core-demand-cost-and-markets'],
 'ca-foundation-business-economics--theory-of-production-and-cost': [CD + 'theory-of-production-and-cost'],
 'ca-foundation-business-economics--price-determination-in-different-markets': [CD + 'price-determination-in-different-markets'],
 'ca-foundation-business-economics--business-cycles': [CD + 'business-cycles'],
 'ca-foundation-business-economics--international-trade': [CD + 'international-trade'],
 'mathematics--simple-and-compound-interest': [FP + 'mathematics-of-finance-the-14-mark-block'],
 'maths-algebra--permutations-and-combinations-counting-methods': [FP + 'algebra-counting-sets-and-calculus-for-4-mark-blocks', JX + 'algebra-that-repeats'],
 'reasoning--direction-sense': [FP + 'logical-reasoning-twenty-marks-to-bank'],
 'maths-trigonometry-statistics-probability--probability-conditional-bayes-and-binomial': [FP + 'probability-distributions-correlation-and-index-numbers'],
 'physics-optics-modern-electronics--wave-optics': [JX + 'ray-and-wave-optics-problems-that-repeat'],
 'physics-optics-modern-electronics--experimental-skills': [JX + 'units-errors-experiments-and-modern-physics'],
 'physics-mechanics--centre-of-mass-and-rotational-motion': [JX + 'rotation-fluids-capacitors-and-circuits'],
 'chemistry-physical-2--solutions-and-colligative-properties': [JX + 'physical-chemistry-numericals'],
 'chemistry-inorganic--coordination-compounds': [JX + 'coordination-compounds-periodicity-and-organic-reasoning'],
 'maths-calculus--definite-integration-and-area': [JX + 'calculus-vectors-and-3d-geometry'],
 'ca-foundation-accounting--accounting-process': [AT + 'journal-ledger-and-trial-balance'],
 'ca-foundation-accounting--depreciation-and-amortisation': [AT + 'depreciation-provisions-and-reserves'],
 'ca-foundation-accounting--bank-reconciliation-statement': [AT + 'bank-reconciliation-statement'],
 'ca-foundation-accounting--partnership-and-llp-accounts': [A12 + 'partnership-fundamentals-deed-capital-accounts-and-profit-distribution'],
 'ca-intermediate-p4--cost-concepts-classification-and-the-cost-sheet': [AT + 'basics-of-cost-accounting'],
 'ca-intermediate-p5--nature-objective-and-scope-of-audit': [AT + 'auditing-principles-and-procedures'],
 'ca-intermediate-p6a--financial-analysis-and-ratio-analysis': [A12 + 'analysis-of-financial-statements-and-accounting-ratios'],
 'cs-executive-p4--debentures-issue-interest-and-redemption': [A12 + 'issue-and-redemption-of-debentures'],
 'ca-intermediate-p6a--scope-and-objectives-of-financial-management': [B12 + 'financial-management-decisions-planning-and-capital-structure'],
 'cs-executive-p6--consumer-protection-legal-metrology-and-real-estate-regulation': [B12 + 'consumer-protection'],
}
MORE2 = {   # one lesson, several broad topics
 'economics-macroeconomics-indian-economic-development--national-income-accounting-circular-flow-gdp-and-methods': [CD + 'determination-of-national-income', FP + 'business-economics-macro-income-money-budget-trade-and-india'],
 'economy--government-finance-and-taxes': [CD + 'public-finance'],
 'economy--money-and-banking': [CD + 'money-market', AT + 'banking-and-digital-payments'],
 'ca-intermediate-p3b--gst-structure-in-india-cgst-sgst-igst-utgst-and-the-gst-council': [AT + 'gst-and-income-tax-basics'],
 'cs-executive-p5--structure-of-the-indian-capital-market-and-its-instruments': [B12 + 'financial-markets-money-market-capital-market-and-sebi'],
 'mathematics--elementary-statistics': [FP + 'statistics-scoring-core-data-sampling-averages-and-dispersion'],
 'mathematics--geometry': ['advanced-mathematics/circles-chords-tangents-and-angles'],
 'ca-intermediate-p6b--analysing-the-external-environment-with-pestle-and-porter-s-five-forces': [B12 + 'business-environment'],
}
CM, JB, KB = 'cma-intermediate-p', 'jaiib-paper-', 'caiib-paper-'
U1, U2 = 'ugc-net-paper-1-teaching-research-communication/', 'ugc-net-paper-1-logic-data-ict-environment-higher-education/'
MORE3 = {   # CMA Inter, JAIIB/CAIIB, UGC NET Paper 1, NORCET: topics already explained in another book
 'cs-executive-p1--sources-of-law-and-schools-of-jurisprudence': [CM + '5/constitution-sources-of-law-and-the-indian-legal-system'],
 'ca-foundation-business-laws--the-indian-contract-act-1872': [CM + '5/formation-and-validity-of-contracts-under-the-contract-act'],
 'caiib-paper-4-banking-regulations-business-laws--caiib-paper-4-module-d-commercial-and-other-laws': [CM + '5/indemnity-guarantee-bailment-pledge-and-agency'],
 'ca-foundation-business-laws--the-sale-of-goods-act-1930': [CM + '5/sale-of-goods-act-1930-ownership-conditions-and-unpaid-seller'],
 'ca-foundation-business-laws--the-negotiable-instruments-act-1881': [CM + '5/negotiable-instruments-act-1881-instruments-endorsement-and-dishonour'],
 'ca-foundation-business-laws--the-limited-liability-partnership-act-2008': [CM + '5/partnership-act-1932-and-limited-liability-partnerships'],
 'cs-executive-p3--constitutional-foundations-of-labour-law-and-the-labour-codes': [CM + '5/industrial-laws-and-the-labour-codes'],
 'ca-foundation-business-laws--the-companies-act-2013': [CM + '5/types-of-companies-incorporation-and-share-capital'],
 'cs-executive-p2--directors-appointment-disqualification-removal-and-duties': [CM + '5/meetings-directors-key-managerial-personnel-and-shareholder-rights'],
 'ca-foundation-accounting--theoretical-framework': [CM + '6/accounting-frameworks-concepts-and-capital-versus-revenue', JB + '3-accounting-financial-management/jaiib-paper-3-module-a-accounting-principles-and-processes'],
 'ca-foundation-accounting--accounting-process': [CM + '6/accounting-cycle-subsidiary-books-and-bank-reconciliation'],
 'ca-foundation-accounting--depreciation-and-amortisation': [CM + '6/depreciation-rectification-of-errors-and-provisions-for-debtors'],
 'ca-foundation-accounting--bills-of-exchange-and-promissory-notes': [CM + '6/bills-of-exchange-consignment-and-joint-venture-accounts'],
 'ca-foundation-accounting--preparation-of-final-accounts-of-sole-proprietors': [CM + '6/final-accounts-of-traders-and-not-for-profit-organisations'],
 'ca-foundation-accounting--accounts-from-incomplete-records': [CM + '6/final-accounts-from-incomplete-records'],
 'ca-foundation-accounting--partnership-and-llp-accounts': [CM + '6/admission-retirement-and-death-of-a-partner'],
 'ca-intermediate-p1--accounting-for-branches-including-foreign-branches': [CM + '6/branch-and-departmental-accounts'],
 'ca-intermediate-p1--presentation-and-disclosure-based-accounting-standards': [CM + '6/accounting-standards-as-1-as-10-as-11-as-12-as-16-and-as-22-compared-with-ind-as'],
 'ca-intermediate-p3a--residential-status-and-scope-of-total-income': [CM + '7/basic-concepts-residential-status-and-exempt-income'],
 'ca-intermediate-p3a--income-under-the-head-salaries': [CM + '7/income-from-salaries-and-house-property'],
 'ca-intermediate-p3a--profits-and-gains-of-business-or-profession-expenses-and-depreciation': [CM + '7/profits-and-gains-of-business-or-profession'],
 'ca-intermediate-p3a--capital-gains-capital-asset-transfer-and-computation': [CM + '7/capital-gains-and-income-from-other-sources'],
 'ca-intermediate-p3a--set-off-and-carry-forward-of-losses': [CM + '7/clubbing-set-off-of-losses-and-deductions'],
 'ca-intermediate-p3a--tds-tcs-advance-tax-and-return-of-income': [CM + '7/tax-liability-advance-tax-tds-tcs-and-returns'],
 'ca-intermediate-p3b--gst-structure-in-india-cgst-sgst-igst-utgst-and-the-gst-council': [CM + '7/concept-of-indirect-taxes-and-constitutional-basis-of-gst'],
 'ca-intermediate-p3b--charge-of-gst-reverse-charge-and-composition-levy': [CM + '7/gst-levy-supply-and-composition-scheme'],
 'ca-intermediate-p3b--value-of-taxable-supply-and-transaction-value': [CM + '7/time-and-value-of-supply-under-gst'],
 'ca-intermediate-p3b--registration-under-gst-liability-aggregate-turnover-and-gstin': [CM + '7/gst-registration-tax-invoice-e-way-bill-returns-and-payment'],
 'cs-executive-p7--customs-law-fundamentals': [CM + '7/customs-duties-and-assessable-value'],
 'ca-intermediate-p4--cost-concepts-classification-and-the-cost-sheet': [CM + '8/elements-of-cost-classification-and-cost-sheet-preparation'],
 'ca-intermediate-p4--material-cost-eoq-stock-levels-and-pricing-of-issues': [CM + '8/material-cost-procurement-inventory-control-and-valuation'],
 'ca-intermediate-p4--employee-cost-incentive-schemes-and-labour-turnover': [CM + '8/employee-cost-remuneration-incentives-idle-time-and-labour-turnover'],
 'ca-intermediate-p4--overheads-allocation-apportionment-and-absorption': [CM + '8/direct-expenses-and-overheads-apportionment-and-absorption'],
 'ca-intermediate-p4--integrated-and-non-integrated-accounts-and-reconciliation-of-profits': [CM + '8/cost-book-keeping-integrated-accounts-and-reconciliation'],
 'ca-intermediate-p4--process-costing-joint-products-and-by-products': [CM + '8/process-costing-equivalent-production-and-joint-products'],
 'ca-intermediate-p4--service-costing': [CM + '8/operating-costing-for-transport-hotels-and-hospitals'],
 'ca-intermediate-p4--marginal-costing-and-cost-volume-profit-analysis': [CM + '8/marginal-costing-and-cost-volume-profit-analysis', CM + '12/marginal-costing-break-even-and-cost-volume-profit-analysis'],
 'ca-intermediate-p4--standard-costing-and-variance-analysis': [CM + '8/standard-costing-material-and-labour-variances', CM + '12/standard-costing-material-labour-overhead-and-sales-variances'],
 'ca-intermediate-p4--budgets-and-budgetary-control': [CM + '8/budget-preparation-and-budgetary-control', CM + '12/forecasting-functional-budgets-and-budgetary-control'],
 'ca-intermediate-p6b--strategic-intent-vision-mission-objectives-and-levels-of-strategy': [CM + '9/strategy-vision-and-performance-alignment'],
 'ca-intermediate-p6b--internal-analysis-resources-capabilities-and-core-competence': [CM + '9/strategic-analysis-and-strategic-planning-tools'],
 'ca-intermediate-p6b--strategy-implementation-strategic-control-and-balanced-scorecard': [CM + '9/strategy-formulation-and-implementation'],
 'cs-executive-p4--issue-forfeiture-and-reissue-of-shares': [CM + '10/issue-forfeiture-bonus-and-buy-back-of-shares'],
 'cs-executive-p4--debentures-issue-interest-and-redemption': [CM + '10/redemption-of-preference-shares-debentures-and-underwriting'],
 'ca-intermediate-p1--financial-statements-of-companies-under-schedule-iii': [CM + '10/company-financial-statements-under-schedule-iii'],
 'cs-executive-p4--cash-flow-statement-and-financial-forecasting': [CM + '10/cash-flow-statement-preparation'],
 'jaiib-paper-3-accounting-financial-management--jaiib-paper-3-module-b-financial-statements-and-core-banking-systems': [CM + '10/accounts-of-banking-insurance-and-electricity-companies'],
 'ca-intermediate-p1--foreign-exchange-government-grants-taxes-on-income-and-events-after-the-balance-sheet-date': [CM + '10/ind-as-1-2-10-19-33-and-37-compared-with-as'],
 'ca-intermediate-p5--nature-objective-and-scope-of-audit': [CM + '10/nature-of-auditing-evidence-and-audit-risk'],
 'ca-intermediate-p5--risk-assessment-and-internal-control': [CM + '10/internal-control-internal-audit-and-audit-sampling'],
 'ca-intermediate-p2--accounts-of-companies-audit-and-auditors': [CM + '10/appointment-rights-and-duties-of-company-auditors'],
 'ca-intermediate-p5--audit-report-opinion-types-key-audit-matters-and-caro': [CM + '10/audit-reports-caro-and-nfra'],
 'ca-intermediate-p5--audit-of-banks': [CM + '10/audit-of-banks-co-operatives-and-other-undertakings'],
 'ca-intermediate-p6a--scope-and-objectives-of-financial-management': [CM + '11/objectives-of-financial-management-time-value-of-money-and-capm'],
 'jaiib-paper-1-indian-economy-financial-system--jaiib-paper-1-module-c-indian-financial-architecture': [CM + '11/financial-institutions-and-capital-and-money-market-instruments'],
 'ca-intermediate-p6a--financial-analysis-and-ratio-analysis': [CM + '11/ratio-analysis-financial-scores-and-fund-and-cash-flow-statements'],
 'ca-intermediate-p6a--cost-of-capital-and-weighted-average-cost-of-capital': [CM + '11/sources-of-finance-and-weighted-average-cost-of-capital', KB + '3-advanced-business-financial-management/caiib-paper-3-module-b-advanced-financial-management'],
 'ca-intermediate-p6a--capital-budgeting-and-investment-appraisal-techniques': [CM + '11/capital-budgeting-techniques-payback-npv-irr-and-pi'],
 'ca-intermediate-p6a--working-capital-requirement-and-the-operating-cycle': [CM + '11/working-capital-cycle-estimation-and-financing'],
 'ca-intermediate-p6a--capital-structure-theories-and-leverage': [CM + '11/capital-structure-leverage-ebit-eps-analysis-and-dividend-decisions'],
 'ca-foundation-business-economics-detailed-notes--indian-economy': [JB + '1-indian-economy-financial-system/jaiib-paper-1-module-a-indian-economic-architecture'],
 'mathematics--elementary-statistics': [KB + '1-advanced-bank-management/caiib-paper-1-module-a-statistics'],
 'reasoning--series-numbers-letters-and-mixed': [U1 + 'mathematical-reasoning-for-ugc-net-series-codes-and-relationships'],
 'mathematics--percentage': [U1 + 'mathematical-aptitude-for-ugc-net-arithmetic-quick-reference'],
 'mathematics--data-interpretation': [U2 + 'graphical-representation-and-data-interpretation-sets'],
 'upsc-environment-climate-pollution-conventions--pollution-air-water-soil-and-noise': [U2 + 'environmental-pollution-waste-and-health'],
 'upsc-environment-climate-pollution-conventions--energy-and-the-environment': [U2 + 'natural-and-energy-resources'],
 'upsc-environment-climate-pollution-conventions--environmental-laws-bodies-and-assessment': [U2 + 'environmental-laws-and-international-agreements'],
 'reasoning--coding-and-decoding': ['aiims-norcet-nursing/norcet-general-knowledge-and-aptitude'],
}
# 24 Dec 2026, second batch: lessons that also explain the main idea of topics in other study books.  topic -> lesson
def _m(pre, txt):
    for ln in txt.strip().splitlines():
        t, i = ln.split(' < ')
        MORE4.setdefault(i.strip(), []).append(pre + t.strip())
MORE4 = {}
_m('nda-algebra/', """
sets-relations-and-functions < maths-algebra--sets-relations-and-functions-types-and-counting
complex-numbers < maths-algebra--complex-numbers-polar-form-roots-of-unity-and-loci
quadratic-equations < maths-algebra--quadratic-equations-roots-signs-and-location
sequences-and-series < maths-algebra--sequences-and-series-ap-gp-means-and-special-sums
permutations-and-combinations < maths-algebra--permutations-and-combinations-counting-methods
binomial-theorem < maths-algebra--binomial-theorem-general-term-coefficients-and-remainders
logarithms < maths-algebra--logarithms-and-mathematical-induction-basics""")
_m('nda-matrices-trigonometry/', """
matrices < maths-algebra--matrices-and-determinants
determinants < maths-algebra--matrices-and-determinants
trigonometric-ratios-identities-and-equations < maths-trigonometry-statistics-probability--trigonometric-equations-and-inverse-trigonometric-functions
inverse-trigonometric-functions < maths-trigonometry-statistics-probability--trigonometric-equations-and-inverse-trigonometric-functions""")
_m('nda-coordinate-geometry-vectors/', """
coordinate-geometry-points-and-straight-lines < maths-coordinate-geometry-vectors-3d--points-and-straight-lines
circles-and-conic-sections < maths-coordinate-geometry-vectors-3d--conic-sections-parabola-ellipse-and-hyperbola
vector-algebra < maths-coordinate-geometry-vectors-3d--vector-algebra-products-and-applications""")
_m('nda-calculus/', """
limits-and-continuity < maths-calculus--limits
differentiation < maths-calculus--differentiation-rules-and-methods
applications-of-derivatives < maths-calculus--applications-of-derivatives-tangents-monotonicity-and-extrema
definite-integrals-and-area < maths-calculus--definite-integration-and-area
differential-equations < maths-calculus--differential-equations-forming-and-solving""")
_m('nda-statistics-probability/', """
statistics-measures-of-central-tendency < mathematics--elementary-statistics
probability < maths-trigonometry-statistics-probability--probability-conditional-bayes-and-binomial
random-variables-and-the-binomial-distribution < maths-trigonometry-statistics-probability--probability-conditional-bayes-and-binomial""")
_m('ssc-cgl-statistics-paper-2/', """
measures-of-central-tendency < mathematics--elementary-statistics
probability-theory < maths-trigonometry-statistics-probability--probability-conditional-bayes-and-binomial
random-variables-and-probability-distributions < maths-trigonometry-statistics-probability--probability-conditional-bayes-and-binomial""")
_m('ssc-cgl-finance-economics-paper-3/', """
fundamentals-of-accounting-and-double-entry-bookkeeping < ca-foundation-accounting--theoretical-framework
journal-ledger-trial-balance-and-errors < ca-foundation-accounting--accounting-process
final-accounts-depreciation-and-inventory < ca-foundation-accounting--preparation-of-final-accounts-of-sole-proprietors
accounts-of-non-profit-organisations-and-partnership-basics < ca-foundation-accounting--financial-statements-of-not-for-profit-organisations
microeconomics-demand-supply-production-and-markets < ca-foundation-business-economics--theory-of-demand-and-supply
indian-economy-structure-national-income-and-development < economics-macroeconomics-indian-economic-development--national-income-accounting-circular-flow-gdp-and-methods
money-banking-budget-and-fiscal-responsibility < economy--money-and-banking""")
_m('commerce-accountancy-costing-company-law/', """
accounting-principles-standards-and-final-accounts < ca-foundation-accounting--preparation-of-final-accounts-of-sole-proprietors
ratio-analysis-and-cash-flow-statements < ca-intermediate-p6a--financial-analysis-and-ratio-analysis
cost-accounting-elements-methods-and-marginal-costing < ca-intermediate-p4--marginal-costing-and-cost-volume-profit-analysis
companies-act-2013-incorporation-directors-and-meetings < ca-foundation-business-laws--the-companies-act-2013
securities-market-law-and-sebi-s-powers < cs-executive-p5--sebi-securities-appellate-tribunal-and-investor-grievance-redressal
microeconomics-demand-supply-and-market-structures < ca-foundation-business-economics--price-determination-in-different-markets""")
_m('finance-and-management/', """
financial-system-markets-instruments-and-regulators < jaiib-paper-1-indian-economy-financial-system--jaiib-paper-1-module-c-indian-financial-architecture
corporate-finance-time-value-capital-budgeting-and-cost-of-capital < ca-intermediate-p6a--capital-budgeting-and-investment-appraisal-techniques
risk-management-derivatives-and-basel-norms < caiib-paper-2-bank-financial-management--caiib-paper-2-module-b-risk-management
financial-inclusion-fintech-and-digital-payments < banking-awareness-system-rbi--payment-systems-and-digital-banking
management-functions-planning-and-organisation < business-studies-class-12--nature-and-significance-of-management
leadership-motivation-and-communication < business-studies-class-12--directing-supervision-motivation-leadership-and-communication
human-resource-management-and-corporate-governance < caiib-paper-1-advanced-bank-management--caiib-paper-1-module-b-human-resource-management""")
_m('insurance-and-financial-market-awareness/', """
insurance-basics-principles-risk-and-types-of-insurance < banking-awareness-inclusion-markets--insurance-and-pensions
financial-markets-stock-exchanges-sebi-and-mutual-funds < cs-executive-p5--structure-of-the-indian-capital-market-and-its-instruments""")
_m('economic-and-social-issues/', """
growth-development-and-measuring-the-economy < economics-macroeconomics-indian-economic-development--national-income-accounting-circular-flow-gdp-and-methods
indian-economy-planning-reforms-and-niti-aayog < economy--planning-and-reforms
inflation-monetary-policy-and-fiscal-policy < upsc-economy-macro-money-public-finance--monetary-policy-and-inflation
globalisation-trade-and-the-balance-of-payments < upsc-economy-macro-money-public-finance--external-sector
poverty-unemployment-and-inclusive-growth < upsc-economy-economic-social-development--poverty-inequality-and-inclusion
social-structure-demographics-and-social-justice < upsc-geography-world-economic-social--indian-society-diversity-and-social-issues
social-sectors-education-health-and-welfare-schemes < upsc-economy-economic-social-development--social-sector-initiatives""")
_m('agriculture-and-rural-development/', """
rural-development-institutions-panchayati-raj-and-schemes < polity--local-government
climate-environment-and-sustainable-agriculture < upsc-environment-ecology-biodiversity--agriculture-forests-and-environment""")
_m('cuet-pg-commerce-coqp08/', """
cuet-pg-commerce-management-and-business-organisation < business-studies-class-12--principles-of-management-fayol-and-taylor
cuet-pg-commerce-marketing-selling-and-advertising < business-studies-class-12--marketing-management-and-the-marketing-mix""")
_m('accountancy-class-12/', """
dissolution-of-a-partnership-firm < cma-intermediate-p6--dissolution-amalgamation-and-conversion-of-partnership-firms""")
_m('hindi-literature-teaching/', """
s5 < hindi-ras-chhand-alankar-sahitya--ras-nau-ras-aur-sthayi-bhav""")
_m('rrb-je-electrical-engineering/', """
rrb-je-electrical-circuit-laws-and-network-theorems < gate-electrical-engineering--gate-ee-electric-circuits
rrb-je-electrical-ac-fundamentals-resonance-and-three-phase-circuits < physics-electricity-magnetism--alternating-current-and-transformers
rrb-je-electrical-magnetic-circuits-and-electromagnetic-induction < physics-electricity-magnetism--electromagnetic-induction
rrb-je-electrical-transformer-principles-tests-and-efficiency < gate-electrical-engineering--gate-ee-electrical-machines
rrb-je-electrical-power-generation-and-transmission-lines < electrical-basics-power-company-exams--power-company-basics-generation
rrb-je-electrical-distribution-systems-switchgear-and-protection < gate-electrical-engineering--gate-ee-power-systems""")
_m('rrb-je-electronics-engineering/', """
rrb-je-electronics-semiconductor-diodes-bjts-and-fets < physics-optics-modern-electronics--semiconductor-electronics
rrb-je-electronics-number-systems-codes-and-boolean-algebra < gate-computer-science-it--gate-cs-digital-logic
rrb-je-electronics-network-theory-and-signals-and-systems-basics < gate-electrical-engineering--gate-ee-signals-and-systems""")
_m('rrb-je-mechanical-engineering/', """
rrb-je-mechanical-strength-of-materials-formulas < gate-mechanical-engineering--gate-me-mechanics-of-materials
rrb-je-mechanical-thermodynamics-laws-and-gas-power-cycles < physics-matter-heat-waves--thermodynamics
rrb-je-mechanical-fluid-mechanics-pumps-and-hydraulic-turbines < gate-mechanical-engineering--gate-me-fluid-mechanics
rrb-je-mechanical-theory-of-machines-gears-belts-governors-flywheels-and-cams < gate-mechanical-engineering--gate-me-theory-of-machines
rrb-je-mechanical-machine-design-engineering-materials-and-heat-treatment < ese-general-studies-engineering-aptitude--basics-of-material-science-and-engineering""")
_m('rrb-je-civil-engineering/', """
rrb-je-civil-surveying-chain-compass-levelling-theodolite-and-contours < gate-civil-engineering--gate-ce-surveying-and-geomatics
rrb-je-civil-soil-mechanics-index-properties-compaction-consolidation-shear-and-bearing-capacity < gate-civil-engineering--gate-ce-soil-mechanics
rrb-je-civil-fluid-mechanics-and-hydraulics < gate-mechanical-engineering--gate-me-fluid-mechanics
rrb-je-civil-strength-of-materials-and-structural-analysis < gate-mechanical-engineering--gate-me-mechanics-of-materials
rrb-je-civil-rcc-limit-state-design-is-456-and-steel-structures-is-800 < gate-civil-engineering--gate-ce-concrete-structures
rrb-je-civil-railway-track-and-highway-engineering < gate-civil-engineering--gate-ce-transportation-engineering
rrb-je-civil-water-supply-sanitation-and-estimating-basics < gate-civil-engineering--gate-ce-environmental-engineering""")
_m('rrb-je-computer-science-it/', """
rrb-je-computer-science-computer-fundamentals-pc-hardware-and-peripherals < computer-knowledge--computer-organisation
rrb-je-computer-science-operating-system-processes-scheduling-and-deadlocks < gate-computer-science-it--gate-cs-operating-system
rrb-je-computer-science-dbms-concepts-er-model-and-normalisation < gate-computer-science-it--gate-cs-databases
rrb-je-computer-science-data-structures < gate-computer-science-it--gate-cs-programming-and-data-structures
rrb-je-computer-science-algorithms-sorting-and-complexity < gate-computer-science-it--gate-cs-algorithms
rrb-je-computer-science-computer-networks-and-ip-addressing < gate-computer-science-it--gate-cs-computer-networks
rrb-je-computer-science-information-security-basics < computer-knowledge--networking-and-cyber-security""")
_m('rrb-je-chemical-metallurgical/', """
rrb-je-chemical-and-metallurgical-atomic-structure-periodic-table-and-chemical-bonding < chemistry-physical-1--chemical-bonding-and-molecular-structure
rrb-je-chemical-and-metallurgical-mole-concept-gas-laws-and-solutions < chemistry-physical-1--some-basic-concepts-mole-concept-and-stoichiometry
rrb-je-chemical-and-metallurgical-acids-bases-ph-and-volumetric-analysis < general-science--acids-bases-and-salts
rrb-je-chemical-and-metallurgical-thermodynamics-equilibrium-and-kinetics < chemistry-physical-2--chemical-equilibrium
rrb-je-chemical-and-metallurgical-organic-chemistry-polymers-and-fuels < chemistry-organic-2--polymers-and-chemistry-in-everyday-life-board-and-agniveer-level
rrb-je-chemical-and-metallurgical-fluid-flow-and-mechanical-operations < gate-mechanical-engineering--gate-me-fluid-mechanics
rrb-je-chemical-and-metallurgical-heat-transfer-mass-transfer-and-distillation < gate-mechanical-engineering--gate-me-heat-transfer""")
_m('rrb-je-environment-pollution-control/', """
rrb-je-environment-ecosystems-food-chains-and-biogeochemical-cycles < general-science--ecology-and-environment-life-science
rrb-je-environment-air-pollutants-control-devices-and-aqi < upsc-environment-climate-pollution-conventions--pollution-air-water-soil-and-noise
rrb-je-environment-water-quality-parameters-and-wastewater-treatment < gate-civil-engineering--gate-ce-environmental-engineering
rrb-je-environment-solid-hazardous-e-waste-and-noise-pollution < upsc-environment-climate-pollution-conventions--waste-management
rrb-je-environment-global-issues-environmental-laws-and-conventions < upsc-environment-climate-pollution-conventions--international-conventions-and-organisations""")
_m('railway-basic-science-engineering/', """
work-power-energy-speed-velocity-heat-and-temperature < general-science--work-energy-and-power
basic-electricity < general-science--electricity
it-literacy-for-railway-exams < computer-knowledge--computer-organisation""")
_m('', """
gate-electrical-engineering/gate-ee-engineering-mathematics < ese-general-studies-engineering-aptitude--engineering-mathematics-for-ese-linear-algebra-and-calculus
gate-civil-engineering/gate-ce-engineering-mathematics < ese-general-studies-engineering-aptitude--engineering-mathematics-for-ese-linear-algebra-and-calculus
gate-mechanical-engineering/gate-me-engineering-mathematics < ese-general-studies-engineering-aptitude--engineering-mathematics-for-ese-linear-algebra-and-calculus
gate-electronics-communication/gate-ec-engineering-mathematics < ese-general-studies-engineering-aptitude--engineering-mathematics-for-ese-linear-algebra-and-calculus
gate-engineering-mathematics/gate-maths-numerical-methods < ese-general-studies-engineering-aptitude--engineering-mathematics-for-ese-differential-equations-probability-and-numerical-methods
gate-mechanical-engineering/gate-me-engineering-materials < ese-general-studies-engineering-aptitude--basics-of-material-science-and-engineering
gate-mechanical-engineering/gate-me-production-planning-and-control < cma-intermediate-p9--production-planning-and-control-with-work-study
iit-jam-physics/mathematical-methods < iit-jam-mathematics--vector-calculus
iit-jam-physics/mechanics-and-general-properties-of-matter < physics-mechanics--centre-of-mass-and-rotational-motion
cuet-pg-general-paper-coqp11/cuet-pg-general-general-aptitude-and-logical-reasoning < reasoning--reasoning-summary-of-rules
going-deeper/reasoning-patterns-in-depth < reasoning--reasoning-summary-of-rules
kerala-psc-si-special-topics/information-technology-act-2000 < cs-executive-p1--right-to-information-and-information-technology-law
kerala-gk/right-to-information-act-2005-key-sections < upsc-governance-rights-issues--transparency-and-accountability
kerala-psc-si-past-papers-2027/kerala-psc-si-main-bns-offences-exceptions-and-section-numbers-that-repeat < criminal-law-bns-bnss-bsa--bharatiya-nyaya-sanhita-2023-key-offences
kerala-psc-si-past-papers-2027/kerala-psc-si-main-bnss-arrest-fir-and-investigation-rules < criminal-law-bns-bnss-bsa--bharatiya-nagarik-suraksha-sanhita-2023-criminal-procedure
kerala-psc-si-past-papers-2027/kerala-psc-si-main-bsa-confessions-relevancy-and-expert-opinion < criminal-law-bns-bnss-bsa--bharatiya-sakshya-adhiniyam-2023-the-law-of-evidence
xat-past-papers-2027/xat-decision-making-caselets-the-section-only-xat-has < mba-entrance-verbal-reasoning-decision-making--xat-decision-making
xat-past-papers-2027/xat-calculation-based-decision-making < mba-entrance-verbal-reasoning-decision-making--xat-decision-making
upsssc-pet-data-interpretation-hindi-passage/graph-interpretation-for-upsssc-pet < mathematics--data-interpretation
upsssc-pet-data-interpretation-hindi-passage/table-interpretation-for-upsssc-pet < mathematics--data-interpretation
bank-quant-data-interpretation/arithmetic-data-interpretation-and-bank-level-word-problems < mathematics--data-interpretation
banking-awareness-inclusion-markets/financial-inclusion-and-government-schemes < economy--government-schemes-economic-and-social
sainik-school-class-9-science/aissee-class-9-science-microorganisms-useful-and-harmful < upsc-science-basics--plants-and-microorganisms
sainik-school-class-9-science/aissee-class-9-science-reproduction-in-animals-and-reaching-adolescence < general-science--control-coordination-and-reproduction
sainik-school-class-6-intelligence-english-gk/aissee-class-6-gk-national-symbols-india-at-a-glance-culture-defence-sports-and-organisations < static-gk--static-gk
olympiad-reasoning-achievers-section/olympiad-reasoning-patterns-odd-one-out-and-analogy < reasoning--analogy
olympiad-reasoning-achievers-section/olympiad-reasoning-mirror-and-water-images-embedded-figures-and-paper-folding < reasoning--mirror-images-water-images-paper-folding-and-embedded-figures
olympiad-reasoning-achievers-section/olympiad-reasoning-direction-sense-ranking-and-alphabet-test < reasoning--direction-sense
olympiad-reasoning-achievers-section/olympiad-reasoning-coding-decoding-clock-and-calendar-puzzles < reasoning--coding-and-decoding
olympiad-reasoning-achievers-section/olympiad-reasoning-counting-figures-series-and-logical-order-of-words < reasoning--counting-figures
upsc-capf-internal-security-human-rights/disaster-management-in-india-dm-act-2005-ndma-and-ndrf < ugc-net-paper-1-logic-data-ict-environment-higher-education--natural-hazards-and-disaster-management
cuet-general-aptitude-test/general-knowledge-for-cuet-what-to-prepare < static-gk--static-gk
bank-static-gk-computer-descriptive/static-gk-and-bank-taglines < static-gk--static-gk
geography-human-economic/india-population-migration-and-human-settlements < upsc-geography-world-economic-social--population-migration-and-settlements
geography-human-economic/india-land-use-agriculture-water-minerals-and-energy < upsc-geography-of-india--agriculture-and-irrigation
geography-human-economic/india-planning-transport-trade-and-geographical-issues < upsc-geography-of-india--industries-transport-and-urbanisation
history-themes-indian-history-1-2/bricks-beads-and-bones-the-harappan-civilisation < history--prehistoric-india-and-the-indus-valley-civilisation
history-themes-indian-history-1-2/thinkers-beliefs-and-buildings-buddhism-jainism-and-sanchi < history--buddhism-jainism-and-the-mahajanapadas
history-themes-indian-history-1-2/bhakti-sufi-traditions-changes-in-religious-beliefs < upsc-history-medieval-india--bhakti-and-sufi-movements
history-themes-indian-history-1-2/an-imperial-capital-vijayanagara < upsc-history-medieval-india--vijayanagara-bahmani-and-regional-kingdoms
history-themes-indian-history-1-2/kings-and-chronicles-the-mughal-courts < history--the-mughal-empire
history-themes-indian-history-3/rebels-and-the-raj-the-revolt-of-1857-and-its-representations < history--the-revolt-of-1857
history-themes-indian-history-3/mahatma-gandhi-and-the-nationalist-movement-sources-and-stages < history--the-gandhian-era-1915-1947
history-themes-indian-history-3/framing-the-constitution-debates-in-the-constituent-assembly < polity--making-of-the-constitution
political-science-politics-in-india/challenges-of-nation-building < upsc-history-modern-india-national-movement--integration-of-states-and-post-independence-consolidation
political-science-politics-in-india/politics-of-planned-development < economy--planning-and-reforms
political-science-contemporary-world-politics/international-organisations-and-the-united-nations < static-gk--un-and-world-organisations
neighbours/regional-groupings < static-gk--international-groupings-and-indices
defence/weapons-platforms-and-exercises < upsc-science-technology-in-news--defence-technology
agniveer-special-topics/operations-exercises-and-defence-in-the-news < upsc-current-events-international-relations--military-exercises-and-security-arrangements
defence/gallantry-awards-wars-and-operations < static-gk--awards-and-honours
uttar-pradesh-in-depth/ancient-and-early-medieval-uttar-pradesh-prehistory-to-the-struggle-for-kannauj < uttar-pradesh-gk--history-of-uttar-pradesh
uttar-pradesh-in-depth/art-architecture-music-dance-and-crafts-of-uttar-pradesh < uttar-pradesh-gk--culture-and-tourism-of-uttar-pradesh
uttar-pradesh-in-depth/fairs-festivals-and-literary-heritage-of-uttar-pradesh < uttar-pradesh-gk--culture-and-tourism-of-uttar-pradesh
tamil-nadu-history-culture/pallavas-cholas-and-pandyas < history--early-medieval-south-india-the-cholas
ssc-gd-special-topics/visual-memory-discrimination-and-observation < reasoning--mirror-images-water-images-paper-folding-and-embedded-figures
ctet-language-pedagogy/hindi-language-pedagogy < hindi-literature-teaching--s6""")
_m('', """
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-puzzles-and-seating-the-25-to-30-question-block < reasoning--puzzles
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-coding-syllogism-inequality-direction-and-data-sufficiency < bank-reasoning-other-types--inequality-direct-and-coded
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-data-interpretation-and-caselets < mathematics--data-interpretation
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-arithmetic-approximation-series-and-quadratics < mathematics--simplification-and-approximation
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-rural-banking-and-the-general-awareness-section < agriculture-and-rural-development--nabard-role-functions-and-funds
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-computer-knowledge-in-15-minutes < computer-knowledge--common-keyboard-shortcuts
ibps-rrb-clerk-mains-past-papers-2027/ibps-rrb-office-assistant-mains-english-language-error-detection-and-word-usage < english-language--spotting-errors-a-method
bpsc-prelims-past-papers-2027/bpsc-cce-prelims-bihar-geography-rivers-minerals-wetlands-and-census-data < bihar-gk--geography-of-bihar
bpsc-prelims-past-papers-2027/bpsc-cce-prelims-bihar-in-history-from-magadha-to-quit-india < bihar-gk--ancient-bihar-magadha-mauryas-and-guptas
bpsc-prelims-past-papers-2027/bpsc-cce-prelims-indian-history-questions-that-keep-returning < history--dynasties-founders-and-capitals
bpsc-prelims-past-papers-2027/bpsc-cce-prelims-polity-and-economy-articles-amendments-and-bihar-data < polity--schedules-and-important-amendments
bpsc-prelims-past-papers-2027/bpsc-cce-prelims-current-affairs-and-mental-ability-the-35-40-marks-to-bank < upsc-csat-paper-2--general-mental-ability
kerala-psc-si-past-papers-2027/kerala-psc-si-main-it-act-rti-and-constitution-clauses-asked-by-number < cs-executive-p1--right-to-information-and-information-technology-law
kerala-psc-si-past-papers-2027/kerala-psc-si-main-cyber-forensics-network-identifiers-and-cyber-crimes < computer-knowledge--networking-and-cyber-security
kerala-psc-si-past-papers-2027/kerala-psc-si-main-psychology-theories-experiments-and-stages < psychology-class-12--social-influence-and-group-processes
kerala-psc-si-past-papers-2027/kerala-psc-si-main-gk-blocks-that-repeat-kerala-governance-and-life-science < kerala-gk--kerala-governance-and-system-of-administration
xat-past-papers-2027/xat-reading-comprehension-and-poems < english-language--reading-comprehension
xat-past-papers-2027/xat-verbal-reasoning-grammar-and-para-jumbles < english-language--sentence-rearrangement
xat-past-papers-2027/xat-quantitative-ability-data-interpretation-and-data-sufficiency < reasoning--data-sufficiency
xat-past-papers-2027/xat-general-knowledge-in-ten-minutes < static-gk--international-groupings-and-indices
cmat-past-papers-2027/cmat-quantitative-techniques-arithmetic-first < mathematics--ratio-and-proportion
cmat-past-papers-2027/cmat-logical-reasoning-puzzles-and-verbal-reasoning < reasoning--seating-arrangement
cmat-past-papers-2027/cmat-language-comprehension-vocabulary-and-grammar < english-language--vocabulary-synonyms-and-antonyms
cmat-past-papers-2027/cmat-general-awareness-the-static-gk-core < static-gk--firsts-in-india
mpsc-group-c-past-papers-2027/mpsc-group-c-prelims-maharashtra-geography-that-repeats < maharashtra-gk--maharashtra-at-a-glance
mpsc-group-c-past-papers-2027/mpsc-group-c-prelims-modern-maharashtra-history-reformers-papers-and-organisations < maharashtra-gk--history-of-maharashtra
mpsc-group-c-past-papers-2027/mpsc-group-c-prelims-civics-constitution-state-administration-and-village-administration < polity--local-government
mpsc-group-c-past-papers-2027/mpsc-group-c-prelims-economics-budget-deficits-banking-and-poverty < economy--government-finance-and-taxes
mpsc-group-c-past-papers-2027/mpsc-group-c-prelims-general-science-the-fixed-five-way-split < general-science--scientists-and-discoveries
rajasthan-cet-past-papers-2027/rajasthan-cet-graduation-level-freedom-movement-praja-mandals-and-integration-of-rajasthan < rajasthan-gk--history-of-rajasthan
rajasthan-cet-past-papers-2027/rajasthan-cet-graduation-level-folk-deities-saints-fairs-dances-painting-and-literature < rajasthan-gk--art-culture-and-heritage-of-rajasthan
rajasthan-cet-past-papers-2027/rajasthan-cet-graduation-level-rajasthan-geography-in-numbers-census-soils-climate-rivers-minerals < rajasthan-gk--rajasthan-at-a-glance
rajasthan-cet-past-papers-2027/rajasthan-cet-graduation-level-irrigation-energy-economy-and-administration-of-rajasthan < rajasthan-gk--economy-and-schemes-of-rajasthan
rajasthan-cet-past-papers-2027/rajasthan-cet-graduation-level-reasoning-maths-and-computer-question-types < reasoning--series-numbers-letters-and-mixed
rrb-ntpc-past-papers-2027/rrb-ntpc-cbt-1-percentage-profit-and-interest-the-arithmetic-core < mathematics--percentage
rrb-ntpc-past-papers-2027/rrb-ntpc-cbt-1-number-system-hcf-lcm-and-simplification-drills < mathematics--hcf-and-lcm
rrb-ntpc-past-papers-2027/rrb-ntpc-cbt-1-time-and-work-speed-and-distance-mensuration-and-trigonometry-formula-sheet < mathematics--mathematics-summary-of-rules
rrb-ntpc-past-papers-2027/rrb-ntpc-cbt-1-coding-series-analogy-and-classification-patterns < reasoning--coding-and-decoding
rrb-ntpc-past-papers-2027/rrb-ntpc-cbt-1-puzzles-seating-blood-relations-syllogism-and-direction < reasoning--blood-relations
rrb-ntpc-past-papers-2027/rrb-ntpc-cbt-1-general-science-and-computers-what-is-asked-again-and-again < general-science--common-chemical-names-and-units-at-a-glance
ssc-gd-past-papers-2027/ssc-gd-constable-arithmetic-core-percentage-profit-interest-ratio-and-average < mathematics--percentage
ssc-gd-past-papers-2027/ssc-gd-constable-number-system-simplification-time-work-speed-distance-and-mensuration-formula-sheet < mathematics--mathematics-summary-of-rules
ssc-gd-past-papers-2027/ssc-gd-constable-reasoning-patterns-odd-one-out-series-coding-analogy-and-bodmas < reasoning--analogy
ssc-gd-past-papers-2027/ssc-gd-constable-seating-blood-relations-syllogism-ranking-and-figure-questions < reasoning--seating-arrangement
ssc-gd-past-papers-2027/ssc-gd-constable-general-awareness-facts-that-repeat < static-gk--art-and-culture-in-more-depth
tnpsc-group-4-past-papers-2027/tnpsc-group-4-tamil-nadu-history-and-reform-movements-in-depth < tamil-nadu-history-culture--social-reform-justice-party-self-respect-and-dravidian-movements
tnpsc-group-4-past-papers-2027/tnpsc-group-4-thirukkural-across-the-paper < tamil-nadu-history-culture--thirukkural-and-tiruvalluvar
tnpsc-group-4-past-papers-2027/tnpsc-group-4-polity-articles-amendments-and-bodies-that-repeat < polity--schedules-and-important-amendments
tnpsc-group-4-past-papers-2027/tnpsc-group-4-economy-and-development-administration-essentials < tamil-nadu-geography-economy-administration--welfare-schemes-of-tamil-nadu
tnpsc-group-4-past-papers-2027/tnpsc-group-4-aptitude-and-reasoning-toolkit < mathematics--simple-and-compound-interest
gate-general-aptitude/gate-ga-vocabulary-idioms-and-word-relations < english-language--vocabulary-synonyms-and-antonyms
cuet-english-language-test/factual-literary-and-narrative-passages < english-language--reading-comprehension
cuet-english-language-test/verbal-ability-for-cuet-rearranging-parts-and-choosing-the-right-word < english-language--sentence-rearrangement
upsc-capf-paper-2-essay-comprehension/capf-comprehension-techniques-for-part-b < english-language--reading-comprehension
upsc-capf-paper-2-essay-comprehension/capf-grammar-and-language-skills-rules-for-part-b < english-language--subject-verb-agreement
cuet-general-aptitude-test/quantitative-reasoning-for-cuet-algebra-geometry-mensuration-and-statistics < mathematics--geometry
ssc-cgl-advanced-maths-tier-2/reasoning-extras-for-cgl-tier-1-and-tier-2 < reasoning--venn-diagrams-relationships-between-classes
going-deeper/last-week-summary-of-key-facts < static-gk--important-days-through-the-year
cuet-pg-general-paper-coqp11/cuet-pg-general-general-knowledge-and-awareness < static-gk--awards-and-honours
bank-reasoning-puzzles/mixed-variable-and-uncertain-number-puzzles < reasoning--puzzles
sanskrit-ctet-uptet-reet/sanskrit-teaching-the-language < ctet-language-pedagogy--language-acquisition-and-language-learning
banking-awareness-inclusion-markets/current-affairs-and-rbi-circulars-how-to-prepare < upsc-current-events-international-relations--how-to-study-current-affairs""")
_by = {l['id']: l for l in kit.LESSONS}
for k, v in [*MORE.items(), *MORE2.items(), *MORE3.items(), *MORE4.items()]:
    if k not in _by: continue   # when one file is drawn alone; the full list is checked in vz_build.load()
    _by[k]['also'] += [f'/study/{u}/' for u in v]
