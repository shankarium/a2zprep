"""Karnataka II PUC Economics (22): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

TE = '#0c8599'
L = {}

PPC = fig(320, 220, plot([(lambda x: (100 - x * x) ** .5 if 0 <= x <= 10 else -99, BL), (lambda x: (144 - x * x) ** .5 if 0 <= x <= 12 else -99, GR)], -0.5, 13, -0.5, 13,
          [(6, 8, 'A (on)', PK), (4, 5, 'B (inside)', OR)]), 'Production possibility curve and its outward shift',
          'Points on the blue PPC use all resources efficiently; B inside shows unemployment. Growth or new technology shifts the curve out (green).')
BUDGET = fig(320, 220, plot([(lambda x: 6 - x / 2 if 0 <= x <= 12 else -99, BL), (lambda x: 8 - x * 8 / 12 if 0 <= x <= 12 else -99, OR)], -0.5, 14, -0.5, 9, [(12, 0, '12', PK), (0, 6, '6', PK)]),
             'Budget line and a rotation after a fall in the price of Y', 'Budget line 10x + 20y = 120 (blue): intercepts 12 and 6. If the price of Y falls to ₹15, the line rotates out on the y-axis to 8 (orange).')
COSTS = fig(320, 220, plot([(lambda q: 20 + (q - 6) ** 2 * 1.2 if q > 0.5 else -99, BL), (lambda q: 10 + (q - 4) ** 2 * 0.9 + 0.2 * q if q > 0.5 else -99, GR), (lambda q: 14 + (q - 5) ** 2 * 2.4 if q > 2 else -99, OR)], 0, 11, 0, 60),
            'U-shaped short-run cost curves', 'Average cost (blue) and average variable cost (green) are U-shaped; marginal cost (orange) cuts both at their minimum points.')
DS = fig(320, 220, plot([(lambda q: 10 - q, BL), (lambda q: q, OR), (lambda q: 12 - q, '#adb5bd')], 0, 12, 0, 12, [(5, 5, 'E', PK), (6, 6, "E'", GR)]),
         'Demand, supply and equilibrium', 'Equilibrium E is where demand (blue) meets supply (orange). If demand increases (grey), price and quantity both rise to E′.')
KEYNES = fig(320, 220, plot([(lambda y: 20 + 0.75 * y, BL), (lambda y: y, '#adb5bd')], 0, 120, 0, 120, [(80, 80, 'E (AD = Y)', PK)]),
             'Keynesian cross: aggregate demand meets the 45° line', 'AD = 20 + 0.75Y (blue) meets the 45° line Y = AD at Y = 80: the equilibrium level of income.')

L['microeconomics-introduction'] = ('Economics studies how scarce resources are used to meet unlimited wants; every choice has an opportunity cost.', lesson(
    'Scarcity forces choice; every economy must decide what, how and for whom to produce, and the production possibility curve shows the choices it can make with its resources.',
    [p('<b>Scarcity and choice.</b> Wants are unlimited but resources (land, labour, capital, entrepreneurship) are limited and have alternative uses. So we must choose, and every choice has an <b>opportunity cost</b>: the value of the next best alternative given up.'),
     p('<b>Central problems of an economy.</b> What to produce and in what quantities; how to produce (labour-intensive or capital-intensive technique); for whom to produce (distribution of output).'),
     PPC,
     p('<b>Production possibility curve (PPC).</b> Shows the combinations of two goods an economy can produce with given resources and technology, fully and efficiently used. It slopes downward (more of one means less of the other) and is concave to the origin because of the increasing <b>marginal opportunity cost</b> (marginal rate of transformation). A point inside means under-use of resources; outside is unattainable. Growth of resources or better technology shifts the PPC outward.'),
     p('<b>Economic systems.</b> Centrally planned (government decides), market (price mechanism decides), mixed (both; India).'),
     p('<b>Positive vs normative economics.</b> Positive: what is (testable). Normative: what ought to be (value judgement). <b>Micro vs macro:</b> microeconomics studies individual units (a consumer, a firm, a market); macroeconomics studies the economy as a whole (national income, employment, price level).')],
    ['Opportunity cost = value of the next best alternative forgone.', 'PPC is concave because MOC rises.', 'Inside PPC: unemployment or inefficiency; outward shift: growth.', 'Micro = parts; macro = whole.'],
    ['MRT (MOC) = units of good Y given up ÷ extra unit of good X'],
    ('A student can either study economics for two hours or earn ₹300 tutoring. If she studies, what is the opportunity cost?',
     'Time is scarce: both cannot be done.', 'The next best alternative is tutoring.', 'Opportunity cost of studying = <b>₹300 of tutoring income</b> forgone.'),
    ['Saying the PPC is convex to the origin.', 'Calling "the government should raise taxes" a positive statement.']))

L['theory-of-consumer-behaviour'] = ('A consumer gets the most satisfaction by spending income so that the last rupee gives equal utility everywhere.', lesson(
    'Consumer behaviour is studied through utility (cardinal), indifference curves (ordinal) and demand; the budget line shows what is affordable and equilibrium is the best affordable bundle.',
    [p('<b>Utility.</b> Total utility (TU) is the total satisfaction; marginal utility (MU) is the addition to TU from one more unit. <b>Law of diminishing marginal utility</b>: MU falls as more units are consumed. When MU = 0, TU is maximum; when MU is negative, TU falls.'),
     p('<b>Consumer equilibrium (one good):</b> MU of the good in money terms = its price (MU<sub>x</sub>/MU<sub>money</sub> = P<sub>x</sub>). <b>Two goods:</b> MU<sub>x</sub>/P<sub>x</sub> = MU<sub>y</sub>/P<sub>y</sub> (law of equi-marginal utility).'),
     BUDGET,
     p('<b>Budget line.</b> P<sub>x</sub>x + P<sub>y</sub>y = M. Slope = −P<sub>x</sub>/P<sub>y</sub>. An income rise shifts it parallel outward; a price change rotates it.'),
     p('<b>Indifference curves.</b> Combinations giving equal satisfaction. They slope downward, are convex to the origin (diminishing MRS), never intersect, and a higher curve means more satisfaction. <b>Equilibrium:</b> the budget line is tangent to the highest attainable indifference curve, where MRS = P<sub>x</sub>/P<sub>y</sub>.'),
     p('<b>Demand.</b> The law of demand: other things equal, quantity demanded falls when price rises. Determinants: own price, income, prices of related goods (substitutes, complements), tastes, expectations. A change in own price moves <i>along</i> the curve; other factors <i>shift</i> it. Normal goods: demand rises with income; inferior goods: demand falls with income.'),
     p('<b>Price elasticity of demand</b> e<sub>d</sub> = (% change in quantity demanded) ÷ (% change in price), taken as a positive number. e<sub>d</sub> &gt; 1 elastic, = 1 unitary, &lt; 1 inelastic. <b>Expenditure method</b>: if price rises and spending falls, demand is elastic.')],
    ['MU falls as consumption rises; TU is maximum when MU = 0.', 'Equilibrium (two goods): MUx/Px = MUy/Py.', 'Budget line slope = −Px/Py.', 'Movement along = own price; shift = other factors.'],
    ['Budget line: Px·x + Py·y = M', 'eₚ = (ΔQ/Q) ÷ (ΔP/P) = (ΔQ/ΔP) × (P/Q)'],
    ('Income ₹120; Px = ₹10, Py = ₹20. Write the budget line and intercepts. Price rises from ₹10 to ₹12 and quantity falls from 50 to 40. Find elasticity.',
     'Budget line: 10x + 20y = 120; x-intercept 12, y-intercept 6.', 'ΔQ/Q = −10/50 = −20%; ΔP/P = 2/10 = 20%.', 'e<sub>d</sub> = 20% ÷ 20% = <b>1 (unitary)</b>.'),
    ['Mixing "change in quantity demanded" with "change in demand".', 'Forgetting to take the elasticity as positive.']))

L['production-and-costs'] = ('Output depends on inputs; costs show how much that output costs at each level.', lesson(
    'In the short run at least one input is fixed and the law of variable proportions applies; in the long run all inputs vary and returns to scale apply. Cost curves follow from these production laws.',
    [p('<b>Production function</b> q = f(L, K): maximum output from given inputs and technology. <b>Total product</b> (TP), <b>average product</b> AP = TP/L, <b>marginal product</b> MP = ΔTP/ΔL.'),
     p('<b>Law of variable proportions</b> (short run): as more of a variable input is added to a fixed input, MP first rises, then falls, and may become negative. TP rises at an increasing rate, then at a diminishing rate, reaches a maximum (MP = 0) and then falls.'),
     p('<b>Returns to scale</b> (long run, all inputs changed in the same proportion): increasing (output rises more than proportionately), constant (same proportion), decreasing (less than proportionately).'),
     COSTS,
     T([['Total fixed cost (TFC)', 'Does not change with output (rent)'], ['Total variable cost (TVC)', 'Changes with output (raw material)'], ['Total cost (TC)', 'TFC + TVC'], ['AFC', 'TFC ÷ q: keeps falling (rectangular hyperbola)'], ['AVC, AC', 'TVC ÷ q, TC ÷ q: U-shaped'], ['Marginal cost (MC)', 'ΔTC ÷ Δq = ΔTVC ÷ Δq']], ['Cost', 'Meaning']),
     p('<b>Relations.</b> MC cuts AVC and AC at their minimum points. When MC &lt; AC, AC falls; when MC &gt; AC, AC rises. The gap between AC and AVC (= AFC) narrows as output rises. MC is not affected by fixed cost.')],
    ['Short run: law of variable proportions; long run: returns to scale.', 'TP is maximum when MP = 0.', 'MC cuts AC and AVC at their minimum.', 'AFC never touches the x-axis.'],
    ['TC = TFC + TVC', 'AC = AFC + AVC', 'MCₙ = TCₙ − TCₙ₋₁'],
    ('TFC = ₹500; TVC = ₹300 at 10 units. Find TC, AFC, AVC, AC.',
     'TC = 500 + 300 = ₹800.', 'AFC = 500/10 = ₹50; AVC = 300/10 = ₹30.', 'AC = 800/10 = <b>₹80</b> (= 50 + 30 ✓).'),
    ['Saying MC depends on fixed cost.', 'Drawing AFC as U-shaped.']))

L['theory-of-the-firm-under-perfect-competition'] = ('A perfectly competitive firm is a price taker and produces where price equals rising marginal cost.', lesson(
    'Under perfect competition price = AR = MR; the firm maximises profit where MR = MC and MC is rising; its supply curve is the rising part of MC above minimum AVC.',
    [p('<b>Features of perfect competition.</b> Very large number of buyers and sellers; homogeneous product; free entry and exit; perfect knowledge; perfect mobility of factors; no transport costs. Each firm is a <b>price taker</b>.'),
     p('<b>Revenue.</b> Total revenue TR = p × q; average revenue AR = TR/q = p; marginal revenue MR = ΔTR/Δq = p. So the firm\'s demand curve is a horizontal line at the market price.'),
     p('<b>Profit maximisation.</b> Conditions: (1) MR (= p) = MC; (2) MC is rising (non-decreasing) at that output. In the short run the firm produces if p ≥ minimum AVC (otherwise it shuts down); in the long run it needs p ≥ minimum AC.'),
     p('<b>Normal profit</b> is the minimum profit needed to stay in business (included in cost). <b>Supernormal profit</b>: p &gt; AC. <b>Break-even point</b>: p = minimum AC (only normal profit). <b>Shut-down point</b>: p = minimum AVC.'),
     p('<b>Supply curve.</b> The firm\'s short-run supply curve is the rising part of MC above minimum AVC; long run: above minimum AC. Supply rises with price and changes with technology, input prices and unit taxes (a tax shifts it left). <b>Price elasticity of supply</b> e<sub>s</sub> = % change in quantity supplied ÷ % change in price.')],
    ['p = AR = MR for a price taker.', 'Profit max: p = MC with MC rising.', 'Shut down if p < minimum AVC.', 'Break-even: p = minimum AC.'],
    ['TR = p × q;  Profit = TR − TC', 'eₛ = (ΔQ/Q) ÷ (ΔP/P)'],
    ('Price ₹20. At q = 8, MC = ₹20 and rising; AC = ₹16. Find profit.',
     'MR = p = ₹20 = MC and MC is rising: profit-maximising output q = 8.', 'TR = 20 × 8 = ₹160; TC = 16 × 8 = ₹128.', 'Profit = <b>₹32</b> (supernormal, since p > AC).'),
    ['Choosing an output where MC is falling.', 'Saying the firm shuts down whenever it makes a loss (it continues if p ≥ AVC).']))

L['market-equilibrium'] = ('Prices settle where demand equals supply; shifts in either move the equilibrium.', lesson(
    'Equilibrium is where quantity demanded equals quantity supplied; shifts in demand or supply change price and quantity, and governments sometimes fix prices with ceilings or floors.',
    [DS,
     p('<b>Equilibrium.</b> At a price above equilibrium there is excess supply, which pushes the price down; below it there is excess demand, which pushes the price up. With a fixed number of firms, solve q<sub>d</sub> = q<sub>s</sub>.'),
     T([['Demand rises', 'rises', 'rises'], ['Demand falls', 'falls', 'falls'], ['Supply rises', 'falls', 'rises'], ['Supply falls', 'rises', 'falls']], ['Shift (other unchanged)', 'Price', 'Quantity']),
     p('<b>Simultaneous shifts.</b> If both demand and supply rise, quantity rises but price may rise, fall or stay the same, depending on which shift is larger.'),
     p('<b>Free entry and exit.</b> In the long run, firms enter when there is supernormal profit and leave when there are losses, so price settles at minimum AC.'),
     p('<b>Price ceiling</b> (maximum price below equilibrium, e.g. on essential goods): creates excess demand, may lead to rationing and black markets. <b>Price floor</b> (minimum price above equilibrium, e.g. minimum support price for farm products): creates excess supply, which the government may buy up.')],
    ['Excess demand raises price; excess supply lowers it.', 'Demand up → price and quantity up.', 'Ceiling below equilibrium → shortage; floor above → surplus.'],
    ['Equilibrium: q_d = q_s'],
    ('q<sub>d</sub> = 100 − 2p and q<sub>s</sub> = 20 + 2p. Find equilibrium price and quantity.',
     'Set 100 − 2p = 20 + 2p.', '80 = 4p, so <b>p = 20</b>.', 'q = 100 − 40 = <b>60 units</b>.'),
    ['Saying a price ceiling creates a surplus.', 'Assuming price always rises when both curves shift right.']))

L['macroeconomics-introduction'] = ('Macroeconomics looks at the whole economy: total output, employment and the price level.', lesson(
    'Macroeconomics studies aggregates such as national income, employment, inflation and growth; the circular flow shows how income moves between households, firms, government and the rest of the world.',
    [p('<b>Why macroeconomics?</b> The Great Depression of 1929 showed that markets alone may not keep everyone employed. J. M. Keynes\'s <i>General Theory</i> (1936) founded modern macroeconomics.'),
     p('<b>Sectors of the economy.</b> Households (own factors, consume), firms (produce), government (taxes, spending) and the external sector (exports and imports).'),
     flowfig(['Households', 'factor|services', 'Firms', 'goods and|services'], None, 'The circular flow of income', 'Households supply factors and receive income; they spend it on firms\' goods, which returns the money to firms. Real flow one way, money flow the other.', bw=74),
     p('<b>Stock and flow.</b> A stock is measured at a point in time (wealth, capital, money supply); a flow over a period (income, investment, consumption).'),
     p('<b>Capitalist economy.</b> Private ownership of means of production; production for profit in the market; wage labour.')],
    ['Macro = economy as a whole.', 'Keynes and the 1929 Depression started modern macro.', 'Stock at a point; flow over a period.'],
    None,
    ('Classify: wealth, income, capital formation, money supply, saving during a year, bank balance on 31 March.',
     'Stocks: wealth, money supply, bank balance on 31 March.', 'Flows: income, capital formation (investment), saving during a year.'),
    ['Calling capital (a stock) a flow.', 'Saying macroeconomics studies one industry.']))

L['national-income-accounting'] = ('National income measures what the economy produces, earns and spends, by three equal methods.', lesson(
    'GDP can be measured by the product (value-added), income or expenditure method; adjusting for depreciation, net factor income from abroad and net indirect taxes gives the other aggregates.',
    [p('<b>Final vs intermediate goods.</b> Final goods are for consumption or investment; intermediate goods are used up in production. Count only final goods (or value added) to avoid <b>double counting</b>.'),
     T([['Value-added (product)', 'Sum of value added = value of output − intermediate consumption'], ['Income', 'Compensation of employees + operating surplus (rent, interest, profit) + mixed income'], ['Expenditure', 'C + I + G + (X − M)']], ['Method', 'What is added']),
     T([['GDP at market price (GDPmp)', 'starting point'], ['NDPmp', 'GDPmp − depreciation'], ['GNPmp', 'GDPmp + net factor income from abroad (NFIA)'], ['NNPmp', 'GNPmp − depreciation'], ['NNP at factor cost = National Income', 'NNPmp − net indirect taxes (indirect taxes − subsidies)']], ['Aggregate', 'How to get it']),
     p('<b>Real vs nominal GDP.</b> Nominal GDP uses current prices; real GDP uses base-year prices. <b>GDP deflator</b> = nominal GDP ÷ real GDP × 100.'),
     p('<b>GDP and welfare.</b> Higher GDP need not mean higher welfare because of unequal distribution, non-monetary exchanges (housework) and externalities (pollution).')],
    ['Count only final goods or value added.', 'GNP = GDP + NFIA.', 'National income = NNP at factor cost.', 'Net indirect taxes = indirect taxes − subsidies.'],
    ['NNPfc = GDPmp − depreciation + NFIA − net indirect taxes', 'GDP deflator = nominal ÷ real × 100'],
    ('GDPmp ₹1,000 crore; depreciation ₹80 crore; NFIA ₹20 crore; net indirect taxes ₹100 crore. Find national income.',
     'NNPfc = GDPmp − depreciation + NFIA − net indirect taxes.', '= 1,000 − 80 + 20 − 100.', '= <b>₹840 crore</b>.'),
    ['Adding intermediate goods to final output.', 'Subtracting NFIA when it is positive.']))

L['money-and-banking'] = ('Money makes exchange easy; banks create credit and the RBI controls it.', lesson(
    'Money removes the problems of barter; commercial banks create credit through deposits and loans, and the Reserve Bank of India controls money supply through its monetary policy tools.',
    [p('<b>Barter and its problems.</b> Lack of double coincidence of wants, no common measure of value, indivisibility, difficulty of storing value.'),
     p('<b>Functions of money.</b> Medium of exchange; unit of account (measure of value); store of value; standard of deferred payment.'),
     p('<b>Money supply.</b> M1 = currency held by the public + demand deposits with banks + other deposits with the RBI (narrow money). M3 = M1 + net time deposits of banks (broad money).'),
     p('<b>Credit creation.</b> Banks keep a fraction of deposits as reserves and lend the rest; loans come back as deposits and are lent again. Money multiplier = 1 ÷ reserve ratio. Total deposits = initial deposit × 1/r. A higher reserve requirement reduces credit creation.'),
     T([['Repo rate', 'Rate at which RBI lends to banks; higher repo → costlier loans'], ['Reverse repo', 'Rate at which RBI borrows from banks'], ['Cash Reserve Ratio (CRR)', 'Share of deposits banks must keep with RBI'], ['Statutory Liquidity Ratio (SLR)', 'Share of deposits banks must keep in liquid assets'], ['Open market operations', 'RBI buys or sells government securities'], ['Bank rate', 'Rate for longer-term lending to banks']], ['RBI tool', 'Meaning']),
     p('<b>Functions of the RBI.</b> Issue of currency, banker to the government, banker\'s bank and lender of last resort, controller of credit, custodian of foreign exchange reserves.')],
    ['Four functions of money: exchange, account, store, deferred payment.', 'Money multiplier = 1/reserve ratio.', 'To reduce inflation, RBI raises repo/CRR or sells securities.'],
    ['Total deposits = initial deposit × 1 ÷ LRR'],
    ('Initial deposit ₹1,000; legal reserve ratio 20%. Find total deposits created and the money multiplier.',
     'Money multiplier = 1 ÷ 0.2 = <b>5</b>.', 'Total deposits = 1,000 × 5 = <b>₹5,000</b>.', 'Credit created = 5,000 − 1,000 = ₹4,000.'),
    ['Saying a higher CRR increases lending.', 'Confusing repo (RBI lends) with reverse repo (RBI borrows).']))

L['determination-of-income-and-employment'] = ('Income settles where aggregate demand equals output; a change in spending is multiplied.', lesson(
    'In the Keynesian model, equilibrium income is where aggregate demand (C + I) equals output; an increase in investment raises income by a multiple of itself.',
    [p('<b>Consumption function</b> C = C̄ + cY, where C̄ is autonomous consumption and c the marginal propensity to consume (MPC = ΔC/ΔY). Saving S = Y − C; MPS = ΔS/ΔY; <b>MPC + MPS = 1</b>. APC = C/Y, APS = S/Y, APC + APS = 1.'),
     KEYNES,
     p('<b>Equilibrium.</b> Aggregate demand AD = C + I. Equilibrium income: Y = AD, or saving = investment (S = I). With C = C̄ + cY and investment Ī: Y = (C̄ + Ī) ÷ (1 − c).'),
     p('<b>Investment multiplier</b> k = ΔY/ΔI = 1/(1 − MPC) = 1/MPS. A higher MPC gives a bigger multiplier.'),
     p('<b>Full employment, excess and deficient demand.</b> Full employment: all willing workers at the going wage have jobs. <b>Excess demand</b> (AD &gt; AS at full employment) causes inflation (inflationary gap). <b>Deficient demand</b> (AD &lt; AS at full employment) causes unemployment (deflationary gap). Remedies: monetary (repo, CRR, open market operations) and fiscal (taxes, government spending) policy.')],
    ['MPC + MPS = 1.', 'Multiplier k = 1/(1 − MPC) = 1/MPS.', 'Equilibrium: AD = Y, or S = I.', 'Inflationary gap = excess demand; deflationary gap = deficient demand.'],
    ['Y = (C̄ + Ī) ÷ (1 − c)', 'ΔY = k × ΔI'],
    ('C = 100 + 0.8Y and I = 50 (₹ crore). Find equilibrium income. If investment rises by 50, find the new income.',
     'Y = (100 + 50) ÷ (1 − 0.8) = 150 ÷ 0.2 = <b>₹750 crore</b>.', 'Multiplier k = 1 ÷ 0.2 = 5.', 'ΔY = 5 × 50 = 250, so new Y = <b>₹1,000 crore</b>.'),
    ['Using MPC instead of MPS in the denominator of the multiplier.', 'Saying the multiplier works without any change in spending.']))

L['government-budget-and-the-economy'] = ('The budget shows government receipts and spending; deficits show how much it must borrow.', lesson(
    'The Union Budget (the Annual Financial Statement under Article 112) lists revenue and capital receipts and expenditure; revenue, fiscal and primary deficits measure the gap.',
    [p('<b>Objectives.</b> Allocation of resources (public goods), redistribution of income, economic stability, managing public enterprises, economic growth, reducing regional disparities.'),
     T([['Revenue receipts', 'Neither create a liability nor reduce assets: tax (direct, indirect) and non-tax (fees, interest, dividends)'], ['Capital receipts', 'Create a liability or reduce assets: borrowings, recovery of loans, disinvestment'], ['Revenue expenditure', 'Does not create assets: salaries, interest, subsidies'], ['Capital expenditure', 'Creates assets or reduces liabilities: roads, buildings, loans given, repayment of loans']], ['Item', 'Meaning']),
     T([['Revenue deficit', 'Revenue expenditure − revenue receipts'], ['Fiscal deficit', 'Total expenditure − (revenue receipts + non-debt capital receipts) = borrowing'], ['Primary deficit', 'Fiscal deficit − interest payments']], ['Deficit', 'Formula']),
     p('<b>Taxes.</b> Direct tax: burden cannot be shifted (income tax, corporation tax). Indirect tax: burden can be shifted (GST). <b>Public goods</b> are non-rival and non-excludable (defence, street lights).'),
     p('<b>Balanced, surplus and deficit budgets.</b> Balanced: receipts = expenditure; surplus: receipts &gt; expenditure; deficit: expenditure &gt; receipts.')],
    ['Borrowing is a capital receipt.', 'Fiscal deficit = government borrowing.', 'Primary deficit removes interest on past debt.', 'GST is an indirect tax.'],
    ['RD = RE − RR', 'FD = TE − (RR + non-debt CR)', 'PD = FD − interest'],
    ('Revenue receipts ₹800 cr; revenue expenditure ₹950 cr; total expenditure ₹1,200 cr; non-debt capital receipts ₹100 cr; interest ₹120 cr. Find RD, FD, PD.',
     'RD = 950 − 800 = <b>₹150 crore</b>.', 'FD = 1,200 − (800 + 100) = <b>₹300 crore</b>.', 'PD = 300 − 120 = <b>₹180 crore</b>.'),
    ['Treating borrowing as a revenue receipt.', 'Subtracting capital expenditure to get the revenue deficit.']))

L['open-economy-macroeconomics'] = ('An open economy trades with the world; the balance of payments records it and the exchange rate prices it.', lesson(
    'An open economy has trade, financial and labour-market links with other countries; the balance of payments records these transactions, and the exchange rate links the currencies.',
    [p('<b>Balance of payments (BoP)</b>: a record of all economic transactions between residents of a country and the rest of the world in a year. <b>Current account</b>: exports and imports of goods (balance of trade) and services, income, transfers. <b>Capital (financial) account</b>: foreign investment (FDI, portfolio), loans, banking capital, changes in reserves.'),
     p('<b>Autonomous and accommodating transactions.</b> Autonomous items are made for their own sake (trade, investment); accommodating items are made to cover the gap (use of reserves). A BoP surplus or deficit refers to autonomous transactions; the overall BoP always balances.'),
     p('<b>Exchange rate</b>: the price of one currency in terms of another (₹ per $). <b>Flexible (floating)</b>: set by demand and supply of foreign exchange. <b>Fixed</b>: set by the government. <b>Managed floating</b>: mostly market-determined with central-bank intervention (India).'),
     p('<b>Depreciation and appreciation.</b> If ₹ per $ rises (₹75 → ₹80), the rupee depreciates: imports cost more in rupees and exports become cheaper for foreign buyers. The final effect on the trade balance depends on demand elasticities and contracts.'),
     p('<b>Demand for foreign exchange</b>: imports, foreign travel, investment abroad. <b>Supply</b>: exports, foreign tourists, foreign investment in India, remittances.')],
    ['Current account: goods, services, income, transfers.', 'Capital account: investment, loans, reserves.', 'Rupee depreciation = more ₹ per $.', 'India follows managed floating.'],
    ['Balance of trade = exports of goods − imports of goods'],
    ('Classify: (a) export of software services, (b) FDI into an Indian firm, (c) remittances from relatives abroad, (d) purchase of foreign shares by an Indian investor.',
     '(a) Current account (services).', '(b) Capital account (investment inflow).', '(c) Current account (transfers).', '(d) Capital account (investment outflow).'),
    ['Putting FDI in the current account.', 'Saying depreciation makes imports cheaper.']))
