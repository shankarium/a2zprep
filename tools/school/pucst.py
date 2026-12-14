"""Karnataka II PUC Statistics (31): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *
import math

TE = '#0c8599'
L = {}

NORMAL = fig(320, 200, plot([(lambda x: 5 * math.exp(-x * x / 2), BL)], -3.5, 3.5, -0.3, 5.5) + ''.join(
    f'<path d="M{20 + (x + 3.5) / 7 * 280:.1f} 180V{200 - 20 - (5 * math.exp(-x * x / 2) + .3) / 5.8 * 160:.1f}" stroke="{GR}" stroke-opacity=".35" stroke-width="5"/>' for x in [i / 5 - 1 + .1 for i in range(10)]),
    'Normal curve with the middle area shaded', 'The normal curve is bell-shaped and symmetric about the mean. About 68.27% of the area lies within 1σ of the mean (shaded), 95.45% within 2σ and 99.73% within 3σ.')

L['vital-statistics'] = ('Vital statistics measure births, deaths and population change with rates per thousand.', lesson(
    'Vital statistics record births, deaths, marriages and migration; mortality and fertility rates and the life table summarise a population\'s health and growth.',
    [p('<b>Methods of obtaining vital statistics.</b> Registration method (compulsory registration of births and deaths), census method (counting every person, every ten years in India), survey (sample) method, and analytical method.'),
     p('<b>Population estimate</b> for a non-census year: P<sub>t</sub> = P<sub>0</sub> + B − D + I − E, where B births, D deaths, I immigrants and E emigrants since the census.'),
     T([['Crude death rate (CDR)', 'D ÷ P × 1,000'], ['Age-specific death rate', 'Deaths in an age group ÷ population of that group × 1,000'], ['Standardised death rate (direct)', 'Σ(ASDR × standard population) ÷ Σ standard population'], ['Crude birth rate (CBR)', 'B ÷ P × 1,000'], ['General fertility rate (GFR)', 'B ÷ women aged 15–49 × 1,000'], ['Age-specific fertility rate (ASFR)', 'Births to women of an age group ÷ women of that group × 1,000'], ['Total fertility rate (TFR)', 'class width × Σ ASFR (per 1,000 women)']], ['Rate', 'Formula']),
     p('<b>Why standardise?</b> CDR depends on the age structure: a town with many old people can show a higher CDR though it is healthier. The standardised death rate uses the same standard population for both, so comparisons are fair.'),
     p('<b>Reproduction rates.</b> Gross reproduction rate (GRR) counts female births only (TFR × proportion of female births). Net reproduction rate (NRR) also allows for mortality of mothers: NRR &gt; 1 means the population is growing, = 1 stationary, &lt; 1 declining.'),
     p('<b>Life table.</b> Follows a cohort (usually 1,000 or 1,00,000 births) to death. Columns: l<sub>x</sub> (number alive at age x), d<sub>x</sub> = l<sub>x</sub> − l<sub>x+1</sub>, q<sub>x</sub> = d<sub>x</sub>/l<sub>x</sub> (probability of dying), p<sub>x</sub> = 1 − q<sub>x</sub>, L<sub>x</sub> = (l<sub>x</sub> + l<sub>x+1</sub>)/2, T<sub>x</sub> = sum of L from age x onwards, e<sub>x</sub> = T<sub>x</sub>/l<sub>x</sub> (expectation of life).')],
    ['Rates are usually per 1,000 population.', 'GFR uses women aged 15–49, not the whole population.', 'STDR removes the effect of age structure.', 'eₓ = Tₓ ÷ lₓ.'],
    ['CDR = D/P × 1000;  CBR = B/P × 1000', 'Lₓ = (lₓ + lₓ₊₁)/2;  eₓ = Tₓ/lₓ'],
    ('A town has 2,400 live births and 360 deaths in a year; mid-year population 1,20,000. Find CBR and CDR.',
     'CBR = 2,400 ÷ 1,20,000 × 1,000 = <b>20 per thousand</b>.', 'CDR = 360 ÷ 1,20,000 × 1,000 = <b>3 per thousand</b>.'),
    ['Using total population in the GFR.', 'Forgetting to multiply by 1,000.', 'Adding lₓ values instead of Lₓ to get Tₓ.']))

L['index-numbers'] = ('An index number measures relative change in prices or quantities over time.', lesson(
    'Index numbers compare a current period with a base period; weighted formulas by Laspeyres, Paasche and Fisher are the most used, and Fisher\'s index passes both reversal tests.',
    [p('<b>Uses.</b> Measure changes in price level (inflation), help frame economic policy, deflate money values (real wages), act as economic barometers, and compare trends.'),
     p('<b>Simple indices.</b> Price relative = p<sub>1</sub>/p<sub>0</sub> × 100. Simple aggregative index = Σp<sub>1</sub>/Σp<sub>0</sub> × 100 (fails the unit test). Simple average of relatives = Σ(p<sub>1</sub>/p<sub>0</sub> × 100)/n.'),
     T([['Laspeyres', 'Σp₁q₀ ÷ Σp₀q₀ × 100', 'base-year quantities'], ['Paasche', 'Σp₁q₁ ÷ Σp₀q₁ × 100', 'current-year quantities'], ['Dorbish–Bowley', '(L + P) ÷ 2', 'arithmetic mean of L and P'], ['Fisher', '√(L × P)', 'geometric mean of L and P; "ideal"'], ['Marshall–Edgeworth', 'Σp₁(q₀ + q₁) ÷ Σp₀(q₀ + q₁) × 100', 'sum of both quantities'], ['Kelly', 'Σp₁q ÷ Σp₀q × 100', 'fixed quantities']], ['Index', 'Formula', 'Weights']),
     p('<b>Tests of adequacy.</b> <i>Unit test</i>: the index should not depend on units (all except the simple aggregative pass). <i>Time reversal test</i>: P<sub>01</sub> × P<sub>10</sub> = 1. <i>Factor reversal test</i>: P<sub>01</sub> × Q<sub>01</sub> = Σp<sub>1</sub>q<sub>1</sub>/Σp<sub>0</sub>q<sub>0</sub>. Fisher\'s index satisfies both TRT and FRT, so it is called the ideal index.'),
     p('<b>Cost of living (consumer price) index.</b> <i>Aggregative expenditure method</i>: Σp<sub>1</sub>q<sub>0</sub>/Σp<sub>0</sub>q<sub>0</sub> × 100. <i>Family budget method</i>: ΣPW/ΣW, where P = p<sub>1</sub>/p<sub>0</sub> × 100 and W = p<sub>0</sub>q<sub>0</sub>. Uses: wage negotiation and dearness allowance; <b>real wage</b> = money wage ÷ CLI × 100; purchasing power of money = 1 ÷ CLI.')],
    ['Base-year index = 100.', 'Laspeyres uses base quantities; Paasche current.', 'Fisher = √(L × P) and passes TRT and FRT.', 'Real wage = money wage ÷ CLI × 100.'],
    ['P₀₁ (Fisher) = √[(Σp₁q₀/Σp₀q₀)(Σp₁q₁/Σp₀q₁)] × 100'],
    ('Σp₀q₀ = 200, Σp₁q₀ = 240, Σp₀q₁ = 250, Σp₁q₁ = 300. Find Laspeyres, Paasche and Fisher indices.',
     'Laspeyres = 240/200 × 100 = <b>120</b>.', 'Paasche = 300/250 × 100 = <b>120</b>.', 'Fisher = √(120 × 120) = <b>120</b>.'),
    ['Mixing up q₀ and q₁ in Paasche.', 'Saying Laspeyres satisfies the time reversal test.']))

L['time-series-analysis'] = ('A time series is data over time; we separate it into trend, seasonal, cyclical and irregular parts.', lesson(
    'A time series has four components; the trend can be measured by freehand, semi-averages, moving averages or least squares, and seasonal variation by simple averages.',
    [p('<b>Components.</b> <i>Secular trend</i>: long-term direction. <i>Seasonal variation</i>: regular pattern within a year (festival sales). <i>Cyclical variation</i>: booms and depressions over several years. <i>Irregular variation</i>: unpredictable (floods, strikes). Additive model Y = T + S + C + I; multiplicative Y = T × S × C × I.'),
     p('<b>Method of semi-averages.</b> Split the data into two equal halves (drop the middle year if the number is odd), find the average of each half, plot each at the middle of its half and join.'),
     p('<b>Moving averages.</b> For a 3-year moving average, average years 1–3, 2–4, 3–5… and place each against the middle year. For an even period (4-year), the averages fall between years, so <b>centre</b> them by averaging pairs.'),
     p('<b>Method of least squares.</b> Fit y = a + bx. Normal equations: Σy = na + bΣx; Σxy = aΣx + bΣx². Shortcut: code time so that Σx = 0 (x = year − middle year); then a = Σy/n and b = Σxy/Σx². Trend values = a + bx; use the line to forecast.'),
     p('<b>Seasonal indices (simple averages).</b> Average each season over the years, find the grand average, and seasonal index = season average ÷ grand average × 100.')],
    ['Four components: trend, seasonal, cyclical, irregular.', 'Even-period moving averages must be centred.', 'With Σx = 0: a = Σy/n, b = Σxy/Σx².'],
    ['y = a + bx;  a = Σy/n,  b = Σxy/Σx² (when Σx = 0)'],
    ('Sales (₹ lakh) 2021–2025: 10, 12, 15, 17, 21. Fit a straight-line trend and estimate 2026.',
     'x = year − 2023: −2, −1, 0, 1, 2; Σx = 0, Σx² = 10, Σy = 75, Σxy = −20 − 12 + 0 + 17 + 42 = 27.', 'a = 75/5 = 15; b = 27/10 = 2.7.', 'Trend: y = 15 + 2.7x (origin 2023).', '2026 → x = 3: y = 15 + 8.1 = <b>₹23.1 lakh</b>.'),
    ['Not centring a 4-year moving average.', 'Using Σx ≠ 0 with the shortcut formulas.']))

L['interpolation-and-extrapolation'] = ('Interpolation estimates missing values inside the data; extrapolation goes beyond it.', lesson(
    'Interpolation estimates a value within the given range and extrapolation one outside it; with equal intervals we use Newton\'s advancing difference formula or the binomial expansion method.',
    [p('<b>Assumptions.</b> No sudden jumps or falls in the data; the data change smoothly (can be represented by a polynomial); periodicity is not present unless stated.'),
     p('<b>Uses.</b> Estimating population in a non-census year, missing figures in a series, values between tabulated entries.'),
     p('<b>Binomial expansion method</b> (equal intervals, one or two missing values). With n known values, assume the nth leading difference is zero. Example: four known and one missing among five → Δ⁴y<sub>0</sub> = 0, i.e. y<sub>4</sub> − 4y<sub>3</sub> + 6y<sub>2</sub> − 4y<sub>1</sub> + y<sub>0</sub> = 0. (Coefficients are binomial: 1, 4, 6, 4, 1 with alternating signs.)'),
     p('<b>Newton\'s advancing (forward) difference formula</b> for equal intervals h: y<sub>x</sub> = y<sub>0</sub> + uΔy<sub>0</sub> + u(u − 1)/2! Δ²y<sub>0</sub> + u(u − 1)(u − 2)/3! Δ³y<sub>0</sub> + …, where u = (x − x<sub>0</sub>)/h. Build a difference table: Δy<sub>0</sub> = y<sub>1</sub> − y<sub>0</sub>, Δ²y<sub>0</sub> = Δy<sub>1</sub> − Δy<sub>0</sub>, and so on.'),
     p('<b>Lagrange\'s method</b> is used when the x-values are not equally spaced.')],
    ['Interpolation inside the range; extrapolation outside.', 'Known values n → nth difference = 0.', 'u = (x − x₀) ÷ h in Newton\'s formula.'],
    ['Δ³ = 0: y₃ − 3y₂ + 3y₁ − y₀ = 0', 'Δ⁴ = 0: y₄ − 4y₃ + 6y₂ − 4y₁ + y₀ = 0'],
    ('Values for 2020, 2021, 2022, 2023: 10, 14, ?, 30 (missing 2022). Estimate it.',
     'Three known values → Δ³y₀ = 0: y₃ − 3y₂ + 3y₁ − y₀ = 0.', '30 − 3y₂ + 42 − 10 = 0 → 3y₂ = 62.', 'y₂ = <b>20.67</b> (approximately 21).'),
    ['Using Δ⁴ = 0 when only three values are known.', 'Wrong signs in the binomial coefficients.']))

L['theoretical-distributions'] = ('Theoretical distributions model random outcomes: Bernoulli, binomial, Poisson, hypergeometric and normal.', lesson(
    'A probability distribution lists outcomes and their probabilities; for standard distributions, memorise the probability formula, mean and variance and the conditions under which each applies.',
    [T([['Bernoulli', 'P(x) = pˣq¹⁻ˣ, x = 0, 1', 'p', 'pq'], ['Binomial', 'P(x) = ⁿCₓ pˣ qⁿ⁻ˣ, x = 0…n', 'np', 'npq'], ['Poisson', 'P(x) = e⁻ᵐ mˣ ÷ x!', 'm', 'm'], ['Hypergeometric', 'P(x) = ᵃCₓ ᵇCₙ₋ₓ ÷ ᵃ⁺ᵇCₙ', 'na ÷ (a + b)', '—'], ['Normal', 'continuous, bell-shaped', 'μ', 'σ²']], ['Distribution', 'Probability', 'Mean', 'Variance']),
     p('<b>Binomial conditions.</b> Fixed number of independent trials n; each trial has two outcomes; probability of success p is the same in every trial. Variance &lt; mean because q &lt; 1. Mode is the integer part of (n + 1)p (two modes if (n + 1)p is an integer).'),
     p('<b>Poisson</b> is the limit of the binomial when n is large and p small (m = np), e.g. misprints per page, accidents per day. Mean = variance = m.'),
     p('<b>Hypergeometric</b>: sampling <i>without replacement</i> from a finite population of a successes and b failures; n items drawn.'),
     NORMAL,
     p('<b>Normal distribution properties.</b> Bell-shaped and symmetric; mean = median = mode; total area 1; tails approach but never touch the x-axis; quartiles equidistant from the mean. Standard normal variable Z = (X − μ)/σ has mean 0 and SD 1; use the normal table for areas.')],
    ['Binomial: mean np, variance npq.', 'Poisson: mean = variance = m.', 'Hypergeometric = without replacement.', 'Normal: mean = median = mode; 68.27–95.45–99.73.'],
    ['Z = (X − μ) ÷ σ'],
    ('For a binomial with n = 4, p = 0.5, find P(X = 2), the mean and the variance.',
     'P(X = 2) = ⁴C₂ (0.5)²(0.5)² = 6/16 = <b>0.375</b>.', 'Mean = np = <b>2</b>.', 'Variance = npq = 4 × 0.5 × 0.5 = <b>1</b>.'),
    ['Saying binomial variance can exceed the mean.', 'Using the Poisson when n is small and p large.']))

L['statistical-inference'] = ('Statistical inference uses a sample to estimate population values and test claims about them.', lesson(
    'Inference has two parts: estimation (point and interval) and testing of hypotheses (Z, t and chi-square tests), always with a stated level of significance.',
    [p('<b>Terms.</b> Population and sample; <i>parameter</i> (a population constant such as μ) and <i>statistic</i> (computed from a sample, such as x̄); <i>sampling distribution</i> of a statistic; <b>standard error</b> = SD of the sampling distribution (SE of x̄ = σ/√n).'),
     p('<b>Estimation.</b> A point estimate gives one value (x̄ for μ). An interval estimate gives a range: for a large sample, the 95% confidence interval for μ is x̄ ± 1.96 SE; 99% uses 2.58.'),
     p('<b>Testing a hypothesis.</b> State H<sub>0</sub> (null: no difference) and H<sub>1</sub> (alternative: two-tailed ≠, or one-tailed &lt; / &gt;); choose the level of significance α (usually 5% or 1%); compute the test statistic; compare with the critical value; reject H<sub>0</sub> if it falls in the critical region. <b>Type I error</b>: rejecting a true H<sub>0</sub> (probability α). <b>Type II error</b>: accepting a false H<sub>0</sub>.'),
     T([['Large sample mean (Z test)', 'Z = (x̄ − μ) ÷ (σ/√n)', 'n ≥ 30'], ['Large sample proportion', 'Z = (p − P) ÷ √(PQ/n)', 'n large'], ['Small sample mean (t test)', 't = (x̄ − μ) ÷ (s/√(n − 1)), with s the sample SD (divisor n); n − 1 degrees of freedom', 'n < 30, σ unknown'], ['Chi-square test of independence', 'χ² = Σ(O − E)² ÷ E, E = row total × column total ÷ grand total; d.f. = (r − 1)(c − 1)', 'contingency tables']], ['Test', 'Statistic', 'When']),
     p('<b>Critical values (two-tailed)</b>: Z = 1.96 at 5% and 2.58 at 1%; one-tailed: 1.645 at 5% and 2.33 at 1%.')],
    ['Parameter = population; statistic = sample.', 'Type I error = rejecting a true H₀.', '95% CI: x̄ ± 1.96 SE.', 'Small samples use the t test with n − 1 d.f.'],
    ['SE(x̄) = σ ÷ √n'],
    ('A sample of 100 has mean 52; population SD 10. Test H₀: μ = 50 against μ ≠ 50 at 5%.',
     'SE = 10/√100 = 1.', 'Z = (52 − 50)/1 = 2.', '|Z| = 2 &gt; 1.96, so <b>reject H₀</b>: the mean differs significantly from 50.'),
    ['Using a one-tailed critical value for a two-tailed test.', 'Calling the sample mean a parameter.']))

L['statistical-quality-control'] = ('SQC uses control charts to keep a process steady and sampling to accept or reject lots.', lesson(
    'Variation has chance causes (unavoidable) and assignable causes (can be found and removed); control charts with 3σ limits show whether a process is in control.',
    [p('<b>Causes of variation.</b> <i>Chance (random) causes</i>: many small, unavoidable causes; a process with only these is in statistical control. <i>Assignable causes</i>: identifiable, such as a faulty machine setting, a bad material batch or an untrained operator.'),
     p('<b>Process control vs product control.</b> Process control monitors the process during production using control charts. Product control (acceptance sampling) decides whether to accept or reject a finished lot by inspecting a sample.'),
     T([['X̄ chart (mean)', 'CL = x̿; UCL/LCL = x̿ ± A₂R̄', 'variables'], ['R chart (range)', 'CL = R̄; UCL = D₄R̄, LCL = D₃R̄', 'variables'], ['p chart (fraction defective)', 'p̄ ± 3√(p̄(1 − p̄)/n)', 'attributes'], ['np chart (number defective)', 'np̄ ± 3√(np̄(1 − p̄))', 'attributes'], ['c chart (defects per unit)', 'c̄ ± 3√c̄', 'attributes']], ['Chart', 'Control limits', 'Type']),
     p('<b>Reading a chart.</b> A point outside the control limits signals an assignable cause; investigate it (machine, material, operator, method). A negative LCL is taken as 0.'),
     p('<b>Advantages.</b> Reduces waste and inspection cost, improves quality, gives early warning, helps meet specifications and builds customer confidence.')],
    ['Chance causes: tolerate; assignable causes: find and remove.', 'Control limits are usually at 3σ.', 'Variables charts: X̄ and R; attribute charts: p, np, c.'],
    ['c chart: c̄ ± 3√c̄'],
    ('Ten cloth pieces have 40 defects in total. Find the control limits of the c chart.',
     'c̄ = 40/10 = 4; √4 = 2.', 'UCL = 4 + 3 × 2 = <b>10</b>; LCL = 4 − 6 = −2 → <b>0</b>.', 'CL = 4.'),
    ['Leaving a negative LCL as it is.', 'Using an X̄ chart for the number of defects.']))

L['operations-research'] = ('Operations research uses models such as LPP, transportation, games and inventory to make the best decision.', lesson(
    'OR finds the best decision under constraints: linear programming optimises a linear objective, transportation minimises shipping cost, game theory finds best strategies, and EOQ minimises inventory cost.',
    [p('<b>Linear programming.</b> Decision variables, a linear objective (maximise profit or minimise cost) and linear constraints with non-negativity. <b>Graphical method</b>: plot each constraint as a line, find the feasible region, list its corner points and evaluate the objective at each; the best corner is optimal.'),
     p('<b>Transportation problem.</b> Ship from m sources to n destinations at minimum cost. <i>Balanced</i> if total supply = total demand (otherwise add a dummy row or column with zero cost). Initial basic feasible solution: North-West Corner Rule, Matrix Minima (least cost) method, or Vogel\'s Approximation Method (VAM). A basic feasible solution has m + n − 1 allocations.'),
     p('<b>Game theory</b> (two-person zero-sum). Row player picks maximin (largest of row minima); column player picks minimax (smallest of column maxima). If maximin = minimax, the game has a <b>saddle point</b>; that common value is the <b>value of the game</b> and both play pure strategies.'),
     p('<b>Inventory.</b> Economic order quantity EOQ = √(2AO/C), where A = annual demand, O = ordering cost per order, C = carrying cost per unit per year. Number of orders = A/EOQ.'),
     p('<b>Replacement</b>: replace an item when its average annual cost (purchase cost spread over years + maintenance) is minimum.')],
    ['LPP optimum lies at a corner of the feasible region.', 'Balanced transportation: supply = demand; allocations = m + n − 1.', 'Saddle point: maximin = minimax.', 'EOQ = √(2AO/C).'],
    ['EOQ = √(2AO ÷ C)'],
    ('Annual demand 1,000 units, ordering cost ₹50 per order, carrying cost ₹4 per unit per year. Find EOQ and the number of orders.',
     'EOQ = √(2 × 1,000 × 50 ÷ 4) = √25,000 ≈ <b>158 units</b>.', 'Number of orders = 1,000 ÷ 158 ≈ <b>6.3</b> a year.'),
    ['Checking the objective only at intercepts, not all corners.', 'Calling a game without equal maximin and minimax "strictly determined".']))
